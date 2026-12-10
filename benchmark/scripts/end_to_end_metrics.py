"""Numbers of the end-to-end evaluation (Section 2.6 of the paper) from data/end_to_end/.

Agreement with Cochrane for both settings (evidence up to the year of the Cochrane search; all evidence), using the
same metrics as the main benchmark: |delta| on the SMD / log-ratio scale for the 76 reviews with a standardized
Cochrane measure (reviews without a pooled estimate count as outside the tolerance), Wilson 95% CIs, Pearson's r,
and the unit-free criterion (|delta| <= 0.25 x width of the Cochrane 95% CI) for all 100 reviews.
Also the search recall and the stage reached by each Cochrane-included study.
Output: results/end_to_end_summary.json (and printed).
"""
import collections, csv, json, math, os

from bench_load import family, load, to_null_scale
from paths import DATA, RESULTS

E2E = os.path.join(DATA, "end_to_end")
STD = ("SMD", "RR", "OR", "HR")
STAGES = ["Not found", "Screening", "Full-Text Fetch", "Eligibility", "Extraction", "Effect Size Computation", "Included"]


def wilson(x, n, z=1.959964):
    p = x / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(100 * (c - h), 1), round(100 * (c + h), 1)]


def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))


def pooled(setting):
    out = {}
    for r in csv.DictReader(open(os.path.join(E2E, "pooled.csv"), encoding="utf-8")):
        if r["setting"] != setting or not r["pooled"]:
            continue
        m = r["effect_measure"]
        out[r["review_id"]] = dict(fam="SMD" if m in ("SMD", "HEDGES_G") else family(m), eff=float(r["pooled"]),
                                   lo=float(r["ci_lower"]), hi=float(r["ci_upper"]), k=int(r["k"]))
    return out


def agreement(gt, ours):
    c = collections.Counter(); xs, ys = [], []; unit_free = 0
    for rid, g in gt.items():
        o = ours.get(rid)
        gs = to_null_scale(g)
        os_ = to_null_scale(o) if o and o["fam"] == g["fam"] else None
        if os_ and gs and gs[1] is not None and gs[2] is not None and abs(os_[0] - gs[0]) <= 0.25 * (gs[2] - gs[1]):
            unit_free += 1
        if g["fam"] not in STD:
            continue
        c["n"] += 1
        if not os_:
            c["no_estimate"] += 1
            continue
        d = abs(os_[0] - gs[0]); c["estimate"] += 1; xs.append(gs[0]); ys.append(os_[0])
        c["within_0.05"] += d <= 0.05
        c["within_0.20"] += d <= 0.20
    n = c["n"]
    return {"reviews_standardized": n, "with_pooled_estimate": c["estimate"], "no_pooled_estimate": c["no_estimate"],
            "within_0.20": c["within_0.20"], "within_0.20_pct": round(100 * c["within_0.20"] / n, 1),
            "within_0.20_ci": wilson(c["within_0.20"], n),
            "within_0.05": c["within_0.05"], "within_0.05_pct": round(100 * c["within_0.05"] / n, 1),
            "within_0.05_ci": wilson(c["within_0.05"], n),
            "beyond_0.20": c["estimate"] - c["within_0.20"],
            "pearson_r": round(pearson(xs, ys), 2), "unit_free_reproduced_of_100": unit_free}


def main():
    gt = {cid: d for (cid, k), d in load().items() if k == "GT"}
    summary = {"all_evidence": agreement(gt, pooled("all_evidence")),
               "cochrane_search_date": agreement(gt, pooled("cochrane_search_date"))}

    search = list(csv.DictReader(open(os.path.join(E2E, "search.csv"), encoding="utf-8")))
    studies = list(csv.DictReader(open(os.path.join(E2E, "studies.csv"), encoding="utf-8")))
    n, found = len(studies), sum(int(s["found"]) for s in studies)
    recs = sorted(int(r["records"]) for r in search)
    summary["search"] = {"records": sum(recs), "records_median_per_review": (recs[49] + recs[50]) / 2,
                         "records_range": [recs[0], recs[-1]],
                         "cochrane_review_itself_removed": sum(int(r["records_review_itself"]) for r in search),
                         "reviews_where_review_itself_found": sum(int(r["records_review_itself"]) > 0 for r in search),
                         "cochrane_studies": n, "found": found, "recall_pct": round(100 * found / n, 1),
                         "recall_ci": wilson(found, n)}
    reached = collections.Counter(s["stage_reached"] for s in studies)
    lost_ft = collections.Counter(s["loss_reason"].startswith("full-text fetch budget") for s in studies
                                  if s["stage_reached"] == "Full-Text Fetch")
    left = n; funnel = {"Included by Cochrane": n}
    for label, stage in (("Found by search", "Not found"), ("Passed title/abstract", "Screening"),
                         ("Full text obtained", "Full-Text Fetch"), ("Eligible", "Eligibility"),
                         ("Statistics extracted", "Extraction"), ("Effect size computed (pooled)", "Effect Size Computation")):
        left -= reached[stage]; funnel[label] = left
    summary["study_flow"] = {"funnel": funnel, "lost_per_stage": {s: reached[s] for s in STAGES[:-1]},
                             "full_text_not_available": lost_ft[False], "full_text_not_attempted_limit_100": lost_ft[True]}
    os.makedirs(RESULTS, exist_ok=True)
    json.dump(summary, open(os.path.join(RESULTS, "end_to_end_summary.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
