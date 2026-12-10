"""End-to-end evaluation, first setting: re-pool each end-to-end run using only the papers published up to the year of
the last search reported in the Cochrane review (year granularity, because the years of the retrieved records are
year-only). Search dates: data/end_to_end/cochrane_search_dates.json.

For each review: take the extracted + mapped rows of the run (runs_end_to_end/<review>/mapped_results.json), keep the rows
whose paper was published in or before the cut-off year (year from paper_tracking.csv, matched by title), and re-run
the deterministic steps: converter (Handbook conversions on), effect sizes, meta-analysis. No LLM calls: the outcome
mapping of the full run is kept. Papers with unknown year are kept and counted.
Results go to runs_end_to_end/<review>/cutoff/ (they are already there; this script re-creates them).
Needs the AutoSynthesis app and its R dependencies (metafor), not part of reproduce.sh:
    cd benchmark/scripts && AUTOSYN_HANDBOOK_CONVERSIONS=1 python repool_cutoff.py [review ...]"""
import csv, gzip, json, os, re, shutil, sys, tempfile, logging
HERE = os.path.dirname(os.path.abspath(__file__))
BENCH = os.path.dirname(HERE)
APP = os.path.join(os.path.dirname(BENCH), "app")
sys.path.insert(0, APP); os.chdir(APP)
logging.disable(logging.WARNING)
from unittest.mock import MagicMock, patch
import pipeline_graph  # noqa: F401
from models import MetaAnalysisPlan
from utils.paper_results_converter import convert_paper_results
import agents.effect_size_agent as esa
import agents.meta_analysis_agent as maa

fake = MagicMock(); fake.invoke.return_value = MagicMock(content="")
norm = lambda t: re.sub(r"\W+", " ", (t or "").lower()).strip()


def repool(root, rid, cutoff_year):
    src = os.path.join(root, rid)
    base = src
    out = os.path.join(src, "cutoff"); os.makedirs(out, exist_ok=True)
    years = {}
    for t in csv.DictReader(gzip.open(os.path.join(src, "paper_tracking.csv.gz"), "rt", encoding="utf-8")):
        y = re.match(r"\d{4}", t.get("year") or "")
        years[norm(t["title"])] = int(y.group(0)) if y else None
    mp = os.path.join(base, "mapped_results.json")
    if not os.path.exists(mp):   # some runs keep the mapped rows only in paper_results.json
        mp = os.path.join(base, "paper_results.json")
    rows = json.load(open(mp)) if os.path.exists(mp) else []   # no file: nothing was extracted in the run
    rows = rows if isinstance(rows, list) else rows.get("rows", rows)
    kept, dropped, unknown = [], set(), set()
    for r in rows:
        y = years.get(norm(r.get("paper_title")))
        if y is None:
            y = r.get("publication_year") if isinstance(r.get("publication_year"), int) else None
        if y is None:
            unknown.add(r.get("paper_title")); kept.append(r)
        elif y <= cutoff_year:
            kept.append(r)
        else:
            dropped.add((y, r.get("paper_title")))
    plan = MetaAnalysisPlan(**json.load(open(os.path.join(src, "plan.json"))))
    tmp = tempfile.mkdtemp(prefix="cutoff_")
    try:
        json.dump(kept, open(os.path.join(tmp, "paper_results.json"), "w"))
        if kept:
            convert_paper_results(input_path=os.path.join(tmp, "paper_results.json"), output_dir=tmp)
            with patch.object(maa, "llm", fake), patch.object(maa, "_generate_plots", lambda *a, **k: {}):
                es = esa.effect_size_node({"output_dir": tmp, "plan": plan, "validation_flags": []})
                maa.meta_analysis_node({"output_dir": tmp, "plan": plan, "effect_sizes": es.get("effect_sizes", []),
                                        "validation_flags": []})
        for f in ("paper_results.json", "meta_ready_results.json", "effect_sizes.json", "meta_analysis_results_by_group.json"):
            if os.path.exists(os.path.join(tmp, f)):
                shutil.copy(os.path.join(tmp, f), out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    info = dict(review=rid, cutoff_year=cutoff_year, source=os.path.relpath(base, root), rows_in_run=len(rows),
                rows_kept=len(kept), papers_dropped_after_cutoff=sorted(dropped), papers_unknown_year=sorted(unknown))
    json.dump(info, open(os.path.join(out, "cutoff_info.json"), "w"), indent=1, default=str)
    f = os.path.join(out, "meta_analysis_results_by_group.json")
    g = json.load(open(f)) if os.path.exists(f) else []
    g = g if isinstance(g, list) else [g]
    rs = [x.get("result") or {} for x in g] or [{}]
    r = max(rs, key=lambda r: r.get("k") or 0)
    return {"review": rid, "cutoff": cutoff_year, "rows": [len(rows), len(kept)], "papers_dropped": len(dropped),
            "unknown_year": len(unknown),
            "pooled": [r.get("k"), r.get("effect_measure"), r.get("pooled_effect"), r.get("ci_lower"), r.get("ci_upper")]}


if __name__ == "__main__":
    root = os.path.join(BENCH, "runs_end_to_end")
    dates = json.load(open(os.path.join(BENCH, "data", "end_to_end", "cochrane_search_dates.json")))
    for rid in (sys.argv[1:] or sorted(dates)):
        if dates.get(rid):
            print(json.dumps(repool(root, rid, int(dates[rid][:4])), default=str), flush=True)
