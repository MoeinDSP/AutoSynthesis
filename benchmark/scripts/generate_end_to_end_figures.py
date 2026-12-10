"""Figures of the end-to-end evaluation (GPT-5.6 Sol), from data/end_to_end/ and results/end_to_end_summary.json
(run end_to_end_metrics.py first).

  end_to_end_agreement_flow.pdf   Fig. 6: a, agreement with Cochrane for the Cochrane study set and both end-to-end
                                  settings; b, Cochrane-included studies at each stage of the end-to-end workflow
  end_to_end_concordance.pdf      Supplementary Fig.: pooled estimates vs Cochrane for both end-to-end settings
  venn_search_vs_truth_gpt.pdf    Fig. 5b: records found by the search vs the 863 Cochrane-included studies
"""
import csv, json, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Patch

from bench_load import family, load, to_null_scale
from paths import DATA, FIG, RESULTS

E2E = os.path.join(DATA, "end_to_end")
S = json.load(open(os.path.join(RESULTS, "end_to_end_summary.json")))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.linewidth": .8, "pdf.fonttype": 42})
BLUES = ["#1F3864", "#6C8EBF", "#C9D6EA"]; NOEST = "#E6E6E6"


def study_set_bar():
    """GPT-5.6 Sol on the Cochrane study set (main benchmark): within 0.05 / within 0.20 / beyond / no estimate."""
    from tol_data import rows
    rr = [r for r in rows if r["model"] == "GPT"]
    ok = [r for r in rr if r["status"] == "ok"]
    s = sum(r["delta"] <= .05 for r in ok); b = sum(r["delta"] <= .20 for r in ok)
    return len(rr), s, b, len(rr) - b, 0


def e2e_bar(setting):
    a = S[setting]
    return a["reviews_standardized"], a["within_0.05"], a["within_0.20"], a["beyond_0.20"], a["no_pooled_estimate"]


def agreement_flow():
    bars = [("Cochrane\nstudy set",) + study_set_bar(),
            ("End-to-end,\nCochrane\nsearch date",) + e2e_bar("cochrane_search_date"),
            ("End-to-end,\nall evidence",) + e2e_bar("all_evidence")]
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1, 1.45], "wspace": .35})
    for i, (lab, n, s, br, out, no) in enumerate(bars):
        y0 = 0
        for v, c, h, tc in [(s, BLUES[0], None, "white"), (br - s, BLUES[1], None, "white"),
                            (out, BLUES[2], None, "#222222"), (no, NOEST, "////", "#222222")]:
            p = 100 * v / n
            if v:
                a.bar(i, p, bottom=y0, width=.62, color=c, hatch=h, edgecolor="white" if h is None else "#9A9A9A", lw=.8)
            if p >= 7:
                a.text(i, y0 + p / 2, f"{p:.0f}%", ha="center", va="center", fontsize=8.5, fontweight="bold", color=tc)
            y0 += p
    a.set_xticks(range(3)); a.set_xticklabels([x[0] for x in bars], fontsize=8)
    a.set_ylim(0, 100); a.set_ylabel("Reviews (%)")
    for sp in ("top", "right"):
        a.spines[sp].set_visible(False)
    a.legend(handles=[Patch(fc=BLUES[0], label="within ±0.05"), Patch(fc=BLUES[1], label="within ±0.20 (beyond ±0.05)"),
                      Patch(fc=BLUES[2], label="beyond ±0.20"), Patch(fc=NOEST, hatch="////", ec="#9A9A9A", label="no pooled estimate")],
             loc="upper center", bbox_to_anchor=(.5, -.22), ncol=2, frameon=False, fontsize=8)
    a.text(-.14, 1.03, "a", transform=a.transAxes, fontweight="bold", fontsize=11)

    f = S["study_flow"]["funnel"]
    labels = ["Included\nby\nCochrane", "Found\nby\nsearch", "Passed\ntitle/\nabstract", "Full\ntext\nobtained", "Eligible",
              "Statistics\nextracted", "Effect\nsize\ncomputed"]
    vals = list(f.values()); n0 = vals[0]
    cols = ["#EEE6D8", "#E6D6C8", "#DEC5B8", "#D6B3A6", "#CFA194", "#C79183", "#C08272"]
    for i, v in enumerate(vals):
        b.bar(i, v, width=.7, color=cols[i], edgecolor="white", lw=.8)
        b.text(i, v + 50, f"{v}", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#1F1F2E")
        b.text(i, v + 12, f"({100 * v / n0:.0f}%)", ha="center", va="bottom", fontsize=7.5, color="#666666")
    b.set_xticks(range(len(vals))); b.set_xticklabels(labels, fontsize=7.5)
    b.set_ylim(0, 1000); b.set_ylabel("Cochrane-included studies")
    for sp in ("top", "right"):
        b.spines[sp].set_visible(False)
    b.text(-.1, 1.03, "b", transform=b.transAxes, fontweight="bold", fontsize=11)
    fig.savefig(os.path.join(FIG, "end_to_end_agreement_flow.pdf"), bbox_inches="tight")
    plt.close(fig)


def concordance():
    gt = {c: d for (c, k), d in load().items() if k == "GT"}
    pooled = {}
    for r in csv.DictReader(open(os.path.join(E2E, "pooled.csv"), encoding="utf-8")):
        if r["pooled"]:
            m = r["effect_measure"]
            pooled[(r["review_id"], r["setting"])] = dict(fam="SMD" if m in ("SMD", "HEDGES_G") else family(m),
                                                          eff=float(r["pooled"]), lo=float(r["ci_lower"]), hi=float(r["ci_upper"]))
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4.6), sharex=True, sharey=True)
    for ax, (setting, title) in zip(axs, (("cochrane_search_date", "End-to-end, Cochrane search date"),
                                          ("all_evidence", "End-to-end, all evidence"))):
        X, Y = [], []
        for rid, g in gt.items():
            o = pooled.get((rid, setting))
            if g["fam"] not in ("SMD", "RR", "OR", "HR") or not o or o["fam"] != g["fam"]:
                continue
            gs, os_ = to_null_scale(g), to_null_scale(o)
            if not gs or not os_:
                continue
            X.append(gs[0]); Y.append(os_[0])
            ax.plot([gs[1], gs[2]], [os_[0]] * 2, color="#9DB3D6", lw=.7, zorder=1)
            ax.plot([gs[0]] * 2, [os_[1], os_[2]], color="#E3B7A8", lw=.7, zorder=1)
        lim = (-2.6, 2.6); xs = np.linspace(*lim, 10)
        ax.fill_between(xs, xs - .2, xs + .2, color="#E9E9E9", zorder=0); ax.plot(lim, lim, color="#777777", lw=.7, ls="--", zorder=0)
        ax.scatter(X, Y, s=16, color="#C4725A", edgecolor="white", lw=.5, zorder=3)
        ax.text(.04, .95, f"$N$ = {len(X)}\nr = {np.corrcoef(X, Y)[0, 1]:.2f}", transform=ax.transAxes, va="top", fontsize=9, style="italic")
        ax.set_xlim(lim); ax.set_ylim(lim); ax.set_title(title, loc="left", fontsize=10, fontweight="bold")
        ax.set_xlabel("Cochrane estimate (SMD or log ratio)")
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    axs[0].set_ylabel("AutoSynthesis estimate (SMD or log ratio)")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "end_to_end_concordance.pdf"), bbox_inches="tight")
    plt.close(fig)


def venn():
    s = S["search"]; found, gt, ov = s["records"], s["cochrane_studies"], s["found"]
    col, grey = "#0072B2", "#7A7A7A"
    fig, ax = plt.subplots(figsize=(5, 5.4))
    for x, c in ((-.65, col), (.65, grey)):
        ax.add_patch(Circle((x, 0), 1.25, fc=c, ec=c, alpha=.28, lw=0)); ax.add_patch(Circle((x, 0), 1.25, fc="none", ec=c, lw=2))
    for x, v in ((-1.25, found - ov), (0, ov), (1.25, gt - ov)):
        ax.text(x, 0, f"{v:,}", ha="center", va="center", fontsize=18 if v < 100000 else 15, fontweight="bold", color="#1F1F2E")
    ax.text(-.95, 1.45, "AutoSynthesis", ha="center", va="bottom", fontsize=12, fontweight="bold", color=col)
    ax.text(.95, 1.45, "Benchmark", ha="center", va="bottom", fontsize=12, fontweight="bold", color=grey)
    ax.text(0, -1.6, f"{100 * ov / gt:.1f}% of the benchmark found", ha="center", va="top", fontsize=11.5, color="#444444")
    ax.set_title("GPT", fontsize=15, fontweight="bold", color=col, pad=8)
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-1.9, 2.3); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "venn_search_vs_truth_gpt.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    agreement_flow(); concordance(); venn()
    print("end_to_end_agreement_flow.pdf, end_to_end_concordance.pdf, venn_search_vs_truth_gpt.pdf")
