# Cochrane benchmark

AutoSynthesis was run on **100 Cochrane intervention reviews** across 26 clinical topics. For each review, one meta-analysis (one comparison and one outcome) was selected, and the pooled result of AutoSynthesis is compared with the one reported by Cochrane. There are two evaluations:

* **Cochrane study set**: AutoSynthesis was given the full texts of the studies included by Cochrane and run with three LLM backbones (GPT-5.6 Sol, Gemini 3.8 Flash, and Claude Opus 5). Files: `data/`, `runs/`.
* **End-to-end**: AutoSynthesis ran without any human input, from the research question to the pooled estimate (search, screening, automatic full-text retrieval, extraction, meta-analysis), with GPT-5.6 Sol. The search combined the keyword queries, the LLM web search and the Cochrane-style PubMed search. Two settings: evidence up to the year of each review's last search, and all evidence. Files: `data/end_to_end/`, `runs_end_to_end/`; see [End-to-end evaluation](#end-to-end-evaluation).

```bash
pip install -r requirements.txt
bash reproduce.sh          # about one minute, no API key needed
```

## Folder layout

```
benchmark/
├── data/              inputs: Cochrane values, AutoSynthesis values, review list and prompts
├── runs/              AutoSynthesis outputs per review and model (study-level data)
├── runs_end_to_end/   outputs of the end-to-end runs per review (GPT-5.6 Sol)
├── scripts/           analysis and figure scripts
├── figures/           generated figures (PDF)
└── results/           generated tables
```

## Data

| File | Content |
|---|---|
| `data/reviews.csv` | The 100 reviews: Cochrane ID, title, Cochrane topic, subfield, publication years, and the **prompt** given to AutoSynthesis |
| `data/cochrane_ground_truth.csv` | Pooled result reported by Cochrane for the selected meta-analysis: effect measure, effect, 95% CI, k, N, p-value, I² |
| `data/autosynthesis_{gpt,gemini,claude}.csv` | The same fields as produced by AutoSynthesis with each backbone |
| `data/repooled_results.csv` | Rows re-pooled from the run's own study-level data (see [Harmonization](#harmonization)); made by `scripts/repool_from_runs.py` |
| `data/cochrane_pooling_models.csv` | The model of each selected Cochrane analysis (fixed or random effects) and its statistical method, read from the review's "Data and analyses" table (matched on effect, CI and k; 8 rows checked by hand) |
| `data/prisma_counts.json` | Papers per pipeline stage (in pipeline, document type, extraction, effect size), from each run's `paper_tracking.csv` |

`runs/<review>/<model>/` contains the saved outputs of each run:

| File | Content |
|---|---|
| `plan.json` | Structured plan made from the prompt (outcome, comparison, effect measure, criteria) |
| `paper_tracking.csv`, `study_screening.csv` | Every paper and the reason it was kept or excluded |
| `meta_ready_results.json` | Extracted statistics per study (means, SDs, counts, reported effects) with the source text |
| `effect_sizes.json` | Per-study effect size and variance, with the raw inputs used to compute them |
| `meta_analysis_result.json` | Pooled estimate, CI, k, heterogeneity, publication-bias tests |
| `rob_assessments.json` | Risk-of-bias judgments per study and domain (RoB 2 / ROBINS-I), with rationale and quotes |
| `meta_analysis_report.md` | The final report |
| `search_agent/` | Search queries and search summary (records found, time) |

For the 12 earliest reviews (CD007078, CD007130, CD007674, CD008754, CD008986, CD010395, CD010592, CD010668, CD013508, CD013591, CD014428, CD015331) the run folders hold the study-level files only (`plan.json`, `meta_ready_results.json`, `effect_sizes.json`, `meta_analysis_result.json`). For two of them (CD007078 and CD008986, GPT) the saved study data no longer reproduce the reported result and are not included.

The full texts of the included papers are not distributed (copyright). `runs/CD011044_rerun/` is a rerun of one review whose original run saved no study-level data (same prompt and PDFs).

## Comparison with Cochrane

### Harmonization

Each AutoSynthesis result is compared with Cochrane on Cochrane's effect measure:

* RR, OR and HR are compared on the log scale.
* SMD and log OR are converted with the Chinn (2000) formula, ln OR = SMD · π/√3.
* When the two analyses use a mean difference and a standardized mean difference, the run's own study-level data are re-pooled in Cochrane's measure (DerSimonian–Laird random effects, as in RevMan).

Nothing is re-extracted: the inputs come from `effect_sizes.json` and `meta_ready_results.json`. The column `conversion` in `results/benchmark_audit_per_review.csv` records what was done for each row.

### Metrics

| Metric | Reviews | Definition |
|---|---|---|
| Absolute agreement | 76 reviews with a standardized measure (SMD, RR, OR, HR) | \|Δ\| = \|θ_AutoSynthesis − θ_Cochrane\| on the null-at-0 scale (log for ratios); share within ±0.05 (strict) and ±0.20 (broad), with Wilson 95% CIs |
| Unit-free agreement | all 100 reviews | \|Δ\| divided by the width of Cochrane's 95% CI |
| Correlation | 76 reviews | Pearson r between AutoSynthesis and Cochrane effects |
| Conclusion | all 100 reviews | Same direction and same statistical significance as Cochrane |

### Sensitivity to the pooling model

`scripts/sensitivity_pooling_models.py` re-pools every run's own study data, rebuilt in Cochrane's effect measure, with five models: REML (the AutoSynthesis default), DerSimonian–Laird, fixed effect, UWLS (unrestricted weighted least squares), and the model of the Cochrane analysis itself (DerSimonian–Laird for random effects, as in RevMan; fixed effect otherwise; see `data/cochrane_pooling_models.csv`). Each result is compared with Cochrane using the metrics above. No LLM is called. The pooling functions are plain numpy; they agree with R `metafor` to within 10⁻⁴.

## Scripts and figures

| Script | Output |
|---|---|
| `benchmark_metrics.py` | `results/benchmark_audit_per_review.csv`, `results/benchmark_summary.json` |
| `repool_from_runs.py` | `data/repooled_results.csv` |
| `generate_tolerance_bars.py` | `effect_tolerance_bars.pdf` |
| `generate_double_whisker.py` | `effect_double_whisker*.pdf` |
| `generate_paper_style_figures.py` | `paper_fig2_*.pdf`, `paper_figS12_agreement.pdf` |
| `generate_unitfree_figures.py`, `generate_topic_breakdown.py` | `unitfree_*.pdf`, `topic_breakdown_*.pdf` |
| `generate_funnel_flow.py` | `funnel_flow_gpt.pdf` |
| `end_to_end_metrics.py` | `results/end_to_end_summary.json` (search recall, study flow, agreement of the end-to-end runs) |
| `generate_end_to_end_figures.py` | `end_to_end_agreement_flow.pdf`, `end_to_end_concordance.pdf`, `venn_search_vs_truth_gpt.pdf` |
| `repool_cutoff.py` | Optional: re-creates `runs_end_to_end/*/cutoff/` (the analysis restricted to the Cochrane search date). Needs the app and R `metafor`. |
| `export_end_to_end.py` | Provenance only: made `data/end_to_end/` and `runs_end_to_end/` from the raw run folders and the PDFs of the included studies, which are not distributed. |
| `sensitivity_pooling_models.py` | Sensitivity analysis: re-pools each run's study data with REML, DL, fixed effect, UWLS and the model Cochrane used, and compares each with Cochrane. `results/sensitivity_pooling_models*.csv`, `sensitivity_pooling_models.pdf` |
| `audit_statistics.py` | Optional independent check: recomputes each study's effect from the raw inputs and re-pools with R `metafor` (REML and DL). Needs `rpy2` and R. |

Shared helpers: `paths.py` (folder layout), `bench_load.py` (reads the CSVs), `tol_data.py` and `rel_data.py` (per-review comparison tables).

## End-to-end evaluation

AutoSynthesis ran on the research questions of all 100 reviews with GPT-5.6 Sol and without any human input: the study set was not aligned with Cochrane and no full texts were uploaded. Each research question names the effect measure Cochrane used. Besides the keyword queries and the web search, the search agent ran the Cochrane-style PubMed search (`app/utils/deep_pubmed_search.py`; up to 20,000 records per review), an LLM screened all records by title and abstract, and at most 100 full texts were read per review. The same runs give both settings:

* **All evidence**: the pooled estimate of the run.
* **Cochrane search date**: the run's extracted rows, restricted to papers published up to the year of the last search reported in the review (`data/end_to_end/cochrane_search_dates.json`), re-pooled with the same deterministic code (`scripts/repool_cutoff.py`; no LLM).

| File | Content |
|---|---|
| `data/end_to_end/search.csv` | Per review: records retrieved (the Cochrane review itself removed), records from the Cochrane-style PubMed search, Cochrane-included studies, and studies found |
| `data/end_to_end/studies.csv` | One row per Cochrane-included study (863): found by the search, and the furthest stage any of its records reached (Screening, Full-Text Fetch, Eligibility, Extraction, Effect Size Computation, Included), with the matched record |
| `data/end_to_end/pooled.csv` | Per review and setting: pooled estimate, 95% CI and k of the largest outcome group |
| `data/end_to_end/cochrane_search_dates.json` | Date of the last search reported in each review (latest date in its search methods) |
| `data/end_to_end/embase_queries.csv` | The Cochrane-style Embase query for each review (embase.com syntax). Not run: Embase needs a subscription. |
| `runs_end_to_end/<review>/` | `plan.json`, the search queries (`search_queries.json`, `deep_pubmed_query.json`, `embase_query.json`), `paper_tracking.csv.gz` (every record found and where it left the pipeline), `mapped_results.json`, `meta_ready_results.json`, `effect_sizes.json`, `meta_analysis_results_by_group.json`, `meta_analysis_report.md`, and `cutoff/` (search-date setting) |

Recall counts a Cochrane-included study as found when a retrieved record matches one of its PDFs by DOI or by title (the same rule as for the Cochrane study set); records of the Cochrane review itself are removed first. Ten reviews were run before the full-text limit was lowered from 150 to 100; their results are the re-analysis of the first 100 full texts (exactly what a limit-100 run reads), and `effect_sizes.json` and `meta_analysis_report.md` are not included for them.

