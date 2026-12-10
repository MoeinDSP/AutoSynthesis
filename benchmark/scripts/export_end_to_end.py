"""Export the fully automatic end-to-end runs (GPT-5.6 Sol, 100 reviews) into this repository.

Not part of reproduce.sh: it needs the raw run folders and the PDFs of the Cochrane-included studies, which are not
distributed (size, copyright). It was run once to create everything under data/end_to_end/ and runs_end_to_end/;
the analysis scripts (end_to_end_metrics.py, generate_end_to_end_figures.py) work from those files only.

Usage: E2E_SOURCE=<folder with one run folder per review> COCHRANE_RUNS=<folder with runs/<review>/Included studies>
       python export_end_to_end.py

Written per review to runs_end_to_end/<review>/:
  plan.json, search_queries.json, deep_pubmed_query.json, embase_query.json (query only, not run),
  mapped_results.json (or paper_results.json), the extracted rows used by repool_cutoff.py,
  paper_tracking.csv.gz (every record found by the search and the stage where it left the pipeline),
  meta_ready_results.json, effect_sizes.json, meta_analysis_results_by_group.json, meta_analysis_report.md
  and cutoff/ (the same analysis restricted to papers published up to the year of the Cochrane search).
Ten reviews were run before the full-text limit was lowered from 150 to 100. For them the analysis files come from the
run's limit100/ re-analysis (only the first 100 full texts, which is exactly what a limit-100 run reads), and in
paper_tracking.csv.gz the papers after the first 100 are marked as not attempted (loss stage Full-Text Fetch);
effect_sizes.json and meta_analysis_report.md are not included for these ten, because they belong to the 150 run.

Written to data/end_to_end/:
  studies.csv   one row per Cochrane-included study: found by the search, and the furthest stage any of its records
                reached (Screening, Full-Text Fetch, Eligibility, Extraction, Effect Size Computation, Included)
  search.csv    per review: records retrieved (Cochrane review itself removed), Cochrane studies, studies found
  pooled.csv    per review and setting (all_evidence, cochrane_search_date): pooled estimate of the largest outcome group
  cochrane_search_dates.json, embase_queries.csv
"""
import csv, glob, gzip, json, os, shutil, sys

from paths import BENCH, DATA

SRC = os.environ["E2E_SOURCE"]
sys.path.insert(0, os.environ["DEV_REPO"])          # for cochrane_benchmark.score_search_overlap (study matching)
from cochrane_benchmark import score_search_overlap as sso

_real_glob = sso.glob.glob
# run folders of a separate search-only test must not take part in grouping the included PDFs into studies
sso.glob.glob = lambda p, *a, **k: [x for x in _real_glob(p, *a, **k) if "deepsearch" not in x]

OUT_RUNS = os.path.join(BENCH, "runs_end_to_end")
OUT = os.path.join(DATA, "end_to_end")
STAGES = ["Screening", "Full-Text Fetch", "Eligibility", "Extraction", "Effect Size Computation", "Included"]
COPY = ["plan.json", "search_queries.json", "deep_pubmed_query.json"]
COPY_ANALYSIS = ["mapped_results.json", "meta_ready_results.json", "effect_sizes.json",
                 "meta_analysis_results_by_group.json", "meta_analysis_report.md"]


BUDGET_REASON = "full-text fetch budget exhausted before attempt (limit 100)"


def limit100(rid):
    """limit100/ info of a review run with the earlier limit of 150 full texts, else None."""
    f = os.path.join(SRC, rid, "limit100", "limit100_info.json")
    return json.load(open(f)) if os.path.exists(f) else None


def tracking(rid):
    """paper_tracking rows as a limit-100 run would have them."""
    rows = list(csv.DictReader(open(os.path.join(SRC, rid, "paper_tracking.csv"), encoding="utf-8")))
    info = limit100(rid)
    dropped = set(info.get("dropped_paper_titles") or []) if info else set()
    for r in rows:
        if r["title"] in dropped:
            r.update(retrieval_status="Not Attempted", eligibility_status="N/A", final_status="Not Included",
                     loss_stage="Full-Text Fetch", loss_reason=BUDGET_REASON)
    return rows


def stage_of(row):
    return "Included" if row["final_status"] == "Included" else row["loss_stage"]


def all_matches(study, rows, by_doi):
    """Every record that matches the study (all DOIs of its PDFs, then title matches), in a fixed order."""
    hits = [by_doi[d] for d in sorted(study["dois"]) if d in by_doi]
    hits += [r for r in rows if any(sso._title_match(r["title"], w) for w in study["wordsets"])]
    return hits


def largest_group(path):
    g = json.load(open(path)) if os.path.exists(path) else []
    g = g if isinstance(g, list) else [g]
    res = [x.get("result") or {} for x in g]
    r = max(res, key=lambda r: r.get("k") or 0) if res else {}
    if (r.get("k") or 0) < 2 or r.get("pooled_effect") is None:
        return dict(effect_measure="", pooled="", ci_lower="", ci_upper="", k=r.get("k") or 0)
    return dict(effect_measure=(r.get("effect_measure") or "").upper(), pooled=r["pooled_effect"],
                ci_lower=r["ci_lower"], ci_upper=r["ci_upper"], k=r["k"])


def main():
    os.makedirs(OUT, exist_ok=True)
    rids = sorted(d for d in os.listdir(SRC) if d.startswith("CD") and os.path.isdir(os.path.join(SRC, d)))
    studies, search, pooled = [], [], []
    for rid in rids:
        src = os.path.join(SRC, rid)
        info = limit100(rid)
        ana = os.path.join(src, "limit100") if info else src
        dst = os.path.join(OUT_RUNS, rid)
        os.makedirs(os.path.join(dst, "cutoff"), exist_ok=True)
        for f in COPY:
            if os.path.exists(os.path.join(src, f)):
                shutil.copy(os.path.join(src, f), dst)
        for f in COPY_ANALYSIS:
            if info and f in ("effect_sizes.json", "meta_analysis_report.md"):
                continue
            if os.path.exists(os.path.join(ana, f)):
                shutil.copy(os.path.join(ana, f), dst)
        if not os.path.exists(os.path.join(ana, "mapped_results.json")) and os.path.exists(os.path.join(ana, "paper_results.json")):
            shutil.copy(os.path.join(ana, "paper_results.json"), dst)   # some runs keep the mapped rows only here
        for f in ("cutoff_info.json", "effect_sizes.json", "meta_analysis_results_by_group.json"):
            if os.path.exists(os.path.join(src, "cutoff", f)):
                shutil.copy(os.path.join(src, "cutoff", f), os.path.join(dst, "cutoff"))
        eq = os.path.join(SRC, "_embase_queries", "json", rid + ".json")
        if os.path.exists(eq):
            shutil.copy(eq, os.path.join(dst, "embase_query.json"))
        rows_all = tracking(rid)
        with gzip.open(os.path.join(dst, "paper_tracking.csv.gz"), "wt", newline="", encoding="utf-8") as fo:
            w = csv.DictWriter(fo, fieldnames=list(rows_all[0]))
            w.writeheader(); w.writerows(rows_all)

        rows = [r for r in rows_all if not sso._is_review_itself({"title": r["title"], "doi": r["doi"] or ""}, rid)]
        rr = [{"id": str(i), "title": r["title"], "doi": r["doi"] or ""} for i, r in enumerate(rows)]
        by_doi = {}
        for r in rr:
            if r["doi"]:
                by_doi.setdefault(sso._clean_doi(r["doi"]), r)
        n_found = 0
        for s in sso._shared_included(rid):
            hits = [rows[int(h["id"])] for h in all_matches(s, rr, by_doi)]
            best = max(hits, key=lambda r: STAGES.index(stage_of(r))) if hits else None
            n_found += best is not None
            studies.append(dict(review_id=rid, study_files=s["file"], found=int(best is not None),
                                stage_reached=stage_of(best) if best else "Not found",
                                loss_reason=(best["loss_reason"] if best and stage_of(best) != "Included" else ""),
                                matched_title=best["title"] if best else "", matched_doi=best["doi"] if best else "",
                                matched_source=best["source"] if best else "", matched_year=best["year"] if best else ""))
        search.append(dict(review_id=rid, records=len(rows), records_review_itself=len(rows_all) - len(rows),
                           records_cochrane_style_pubmed=sum(r["source"] == "pubmed_deep" for r in rows),
                           cochrane_studies=sum(1 for s in studies if s["review_id"] == rid), studies_found=n_found))
        for setting, path in (("all_evidence", os.path.join(ana, "meta_analysis_results_by_group.json")),
                              ("cochrane_search_date", os.path.join(src, "cutoff", "meta_analysis_results_by_group.json"))):
            pooled.append(dict(review_id=rid, setting=setting, **largest_group(path)))

    def write(name, rows):
        with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader(); w.writerows(rows)
    write("studies.csv", studies); write("search.csv", search); write("pooled.csv", pooled)
    shutil.copy(os.path.join(SRC, "_cochrane_search_dates.json"), os.path.join(OUT, "cochrane_search_dates.json"))
    shutil.copy(os.path.join(SRC, "_embase_queries", "embase_queries.csv"), os.path.join(OUT, "embase_queries.csv"))
    print(f"{len(rids)} reviews, {len(studies)} Cochrane studies, {sum(s['found'] for s in studies)} found")


if __name__ == "__main__":
    main()
