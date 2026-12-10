<div align="center">

# AutoSynthesis

**An agentic system for automated meta-analysis**

From a research question to a PRISMA-aligned meta-analysis report: literature search, screening,<br>
full-text eligibility, statistical extraction, effect sizes, pooling, heterogeneity,<br>
publication bias and risk-of-bias assessment.

[![Paper](https://img.shields.io/badge/arXiv-2607.15247-b31b1b.svg)](https://arxiv.org/abs/2607.15247)
[![Live demo](https://img.shields.io/badge/demo-auto--synthesis.com-2ea44f.svg)](https://auto-synthesis.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.11-3776AB.svg)

<img src="docs/overview.png" alt="AutoSynthesis pipeline" width="100%">

</div>

---

## Overview

This repository contains the code and data for the paper *AutoSynthesis: An agentic system for automated meta-analysis*:

* **AutoSynthesis** ([`app/`](app)) is a system of LLM agents, built with LangGraph, that carries out a meta-analysis from a research question to a report. The statistics are computed with R `metafor`.
* **The benchmark** ([`benchmark/`](benchmark)) compares AutoSynthesis with the pooled results of 100 Cochrane reviews, both when given the studies included by Cochrane and in fully automatic end-to-end runs. It includes all saved model outputs, so every benchmark number and figure can be reproduced **in about a minute, without an API key and without any LLM calls**.
* **The case studies** ([`case_studies/`](case_studies)) are the three example meta-analyses shown in the paper.

**New here?** Follow the [**Tutorial**](TUTORIAL.md). It covers reproducing the benchmark, following one review from the prompt to the pooled estimate, browsing the demo, and running your own meta-analysis.

### Quick start

```bash
git clone https://github.com/MoeinDSP/AutoSynthesis.git && cd AutoSynthesis

# Reproduce the benchmark (Python 3.11, ~1 minute)
pip install -r benchmark/requirements.txt
bash benchmark/reproduce.sh

# Run the system (Docker; an OpenRouter API key is only needed for new analyses)
cd app && cp .env.example .env && docker compose up --build -d   # then open http://localhost:8000
```

---

## Repository structure

```
AutoSynthesis/
├── README.md               this file
├── TUTORIAL.md             step-by-step guide
├── LICENSE                 MIT
├── app/                    the AutoSynthesis system
│   ├── agents/             one module per LLM agent (planning, search, screening, extraction, ...)
│   ├── statistics/         effect sizes, pooling (fixed effect, random effects, UWLS), heterogeneity, publication bias (R metafor via rpy2)
│   ├── utils/  caching/  persistence/
│   ├── pipeline_graph.py   the LangGraph workflow that connects the agents
│   ├── dashboard.py        web app (FastAPI)
│   ├── demo/               the three case studies, pre-computed for the Demo button
│   ├── tests/              unit and integration tests (all LLM calls mocked)
│   ├── Dockerfile, docker-compose.yml, requirements.txt, .env.example
├── benchmark/              Cochrane benchmark (see benchmark/README.md)
│   ├── data/               inputs: Cochrane values, AutoSynthesis values, review list and prompts
│   ├── runs/               AutoSynthesis outputs per review and model (Cochrane study set)
│   ├── runs_end_to_end/    outputs of the fully automatic end-to-end runs (GPT-5.6 Sol)
│   ├── scripts/            analysis and figure scripts
│   ├── figures/  results/  outputs (re-created by reproduce.sh)
│   └── reproduce.sh        runs everything
├── case_studies/           the paper's three example meta-analyses
└── docs/                   overview figure
```

---

## Data availability and provenance

| Data | Source | Provided | Location |
|---|---|---|---|
| Pooled results of 100 Cochrane reviews (effect measure, effect, 95% CI, k, N, p-value, I²) | Extracted by the authors from the published reviews in the *Cochrane Database of Systematic Reviews* (one meta-analysis per review) | Yes | `benchmark/data/cochrane_ground_truth.csv` |
| Review list: Cochrane ID, title, Cochrane topic, subfield, year, and the prompt given to AutoSynthesis | Titles and topics from the Cochrane Library; subfield and prompts written by the authors | Yes | `benchmark/data/reviews.csv` |
| AutoSynthesis results per review and model | Produced by AutoSynthesis | Yes | `benchmark/data/autosynthesis_{gpt,gemini,claude}.csv`, `benchmark/runs/` |
| Study-level outputs (plans, screening decisions, extracted statistics, effect sizes, risk of bias, reports) | Produced by AutoSynthesis | Yes | `benchmark/runs/<review>/<model>/`, `case_studies/` |
| Full texts (PDFs) of the primary studies | Publishers | **No** (copyright) | Listed in each review's reference list on the Cochrane Library |

**Rights.** The authors had legitimate access to all data used. The repository contains only numerical summary results and bibliographic information (titles) from the Cochrane reviews, together with outputs generated by the authors. Short quotations from the primary studies appear in the extraction outputs as evidence for the extracted numbers. The PDFs of the primary studies and of the Cochrane reviews are not redistributed. With them, the pipeline can be rerun (see [Instructions](#instructions-to-replicators)). None of the paper's results needs them, because all model outputs are included.

---

## Computational requirements

### Software

**Benchmark reproduction** (`benchmark/requirements.txt`): Python 3.11, numpy 2.4.6, scipy 1.17.1 and matplotlib 3.11.2. It was tested on a clean `python:3.11-slim` image. *Optional:* the Liberation Sans font (`fonts-liberation`) gives figure fonts identical to the paper's; without it, matplotlib falls back to DejaVu Sans. *Optional:* `scripts/audit_statistics.py` needs rpy2 3.5.16 and R with `metafor`.

**AutoSynthesis.** The `Dockerfile` installs everything: it uses a pinned base image and installs from `app/requirements-lock.txt`, which pins every Python package. The main components, in the versions tested:

| Component | Version |
|---|---|
| Python | 3.11.18 (Debian 13 base image) |
| R / `metafor` | 4.5.0 / 4.8.0 (all meta-analytic statistics) |
| rpy2 | 3.5.16 (Python–R bridge; rpy2 ≥ 3.6 does not work with R 4.3) |
| LangGraph / LangChain core / LangChain OpenAI | 1.2.24 / 1.8.4 / 1.8.5 |
| openai (client for OpenRouter) | 3.57.0 |
| numpy / scipy / pandas / statsmodels / matplotlib | 2.4.6 / 1.17.1 / 3.1.1 / 0.15.0 / 3.11.2 |
| PyMuPDF / pypdf / Playwright (Chromium) | 2.1 / 7.1.1 / 1.65.2 |
| FastAPI / uvicorn | 0.165.0 / 0.54.0 |

The direct dependencies are listed with comments in `app/requirements.txt`. To run without Docker, install R and `metafor` first (`install.packages("metafor")` in R), then `pip install -r app/requirements-lock.txt`.

Supporting services, all started by `docker compose`: PostgreSQL 16 for run history and Redis 7 for caching. Both are optional when running without Docker.

**LLMs.** All agents call models through [OpenRouter](https://openrouter.ai). The paper used `openai/gpt-5.6-sol`, `google/gemini-3.8-flash` and `anthropic/claude-opus-5`, selectable in the web app. An OpenRouter API key is needed only to run new analyses.

### Randomness

The statistical computations (effect sizes, pooling, heterogeneity, bias tests, and all benchmark scripts) are deterministic and use no random numbers. The LLM agents are not deterministic: rerunning a review can give slightly different extraction decisions. For this reason, the outputs of every run used in the paper are saved in `benchmark/runs/`, and all reported results are computed from these saved outputs.

### Memory, runtime and storage

| Task | Runtime | Hardware used | Storage |
|---|---|---|---|
| `benchmark/reproduce.sh` | ~50 seconds | 4-core CPU, 8 GB RAM, Ubuntu 24.04 | < 60 MB (repository) |
| App tests (`pytest`) | ~10 minutes | same | — |
| Docker image build | ~5–10 minutes | same | ~4 GB image |
| One AutoSynthesis run (10–15 studies, manual mode) | ~30–70 minutes | same; most of the time is spent waiting for LLM responses | ~10–100 MB per run |

No GPU is needed.

---

## Instructions to replicators

**Reproduce the paper's benchmark results** (no API key needed):

1. `pip install -r benchmark/requirements.txt`
2. `bash benchmark/reproduce.sh`

This runs, in order:

* `scripts/repool_from_runs.py`: re-pools the reviews whose effect measure differs from Cochrane's and cannot be converted by a formula, using the saved study-level data. Output: `data/repooled_results.csv`.
* `scripts/benchmark_metrics.py`: compares every review and model with Cochrane. Output: `results/`.
* `scripts/sensitivity_pooling_models.py`: the same comparison after re-pooling each run's study data with REML, DerSimonian–Laird, fixed effect, UWLS and the model Cochrane used. Output: `results/sensitivity_pooling_models*.csv`.
* the figure scripts. Output: `figures/`.

`BENCH_HARMONIZE=1` (set in the script) compares every result on Cochrane's effect measure. See [`benchmark/README.md`](benchmark/README.md#harmonization).

**Rerun AutoSynthesis on a review** (needs an OpenRouter key and the PDFs of the included studies):

1. Start the app (see the [Tutorial](TUTORIAL.md#3-open-the-web-app-with-the-demo)).
2. Paste the review's prompt from `benchmark/data/reviews.csv`, choose the model, upload the PDFs, and start the run (manual mode).
3. At each review gate, click **Continue**.

Because of the LLM randomness described above, the result can differ slightly from the saved run.

**Run the tests:** `cd app && OPENROUTER_API_KEY=dummy python -m pytest tests -q`. All LLM calls are mocked.

---

## List of figures and programs

All benchmark figures are written to `benchmark/figures/` by the scripts in `benchmark/scripts/`.

| Figure (file) | Content | Program |
|---|---|---|
| `paper_fig2_grid.pdf`, `paper_fig2_<model>_<strict\|broad>.pdf` | AutoSynthesis vs Cochrane effect per review, and the share within ±0.05 / ±0.20 | `generate_paper_style_figures.py` |
| `effect_tolerance_bars.pdf` | Share of reviews within ±0.05 and ±0.20, per model | `generate_tolerance_bars.py` |
| `effect_double_whisker.pdf` | Cochrane vs AutoSynthesis effects with 95% CIs, and Pearson *r* | `generate_double_whisker.py` |
| `paper_figS12_agreement.pdf` | Agreement between models (within/outside tolerance) | `generate_paper_style_figures.py` |
| `unitfree_breakdown_year_topic_025.pdf` | Unit-free agreement by publication year and topic | `generate_topic_breakdown.py` |
| `funnel_flow_gpt.pdf` | Papers per pipeline stage | `generate_funnel_flow.py` |
| `sensitivity_pooling_models.pdf` | Share of reviews within ±0.20 and ±0.05 of Cochrane under five pooling models | `sensitivity_pooling_models.py` |
| `venn_search_vs_truth_gpt.pdf` | Records found by the search (keyword queries, web search, Cochrane-style PubMed search) vs the studies included by Cochrane | `generate_end_to_end_figures.py` |
| `end_to_end_agreement_flow.pdf` | End-to-end evaluation: agreement with Cochrane and Cochrane-included studies at each stage | `generate_end_to_end_figures.py` |
| `end_to_end_concordance.pdf` | End-to-end evaluation: pooled estimates vs Cochrane | `generate_end_to_end_figures.py` |
| Numbers in the text (agreement counts, direction, significance, CI overlap) | — | `benchmark_metrics.py` → `results/benchmark_summary.json`, `results/benchmark_audit_per_review.csv` |
| Numbers of the end-to-end evaluation (search recall, study flow, agreement in both settings) | — | `end_to_end_metrics.py` → `results/end_to_end_summary.json` |
| Case-study figures (forest, funnel, cumulative, heterogeneity, PRISMA, risk of bias) | — | Produced by AutoSynthesis itself; saved in `case_studies/<review>/figures/` |

---

## How it works

AutoSynthesis is a graph of specialised LLM agents. Every agent writes its decisions and intermediate results to the run folder, so each step can be audited.

| Stage | Agents | Main outputs |
|---|---|---|
| **a. Planning and retrieval** | planning, query reformulation, search | `plan.json`, search queries, found records |
| **b. Eligibility and study mapping** | screening, paper reading, eligibility, research-question and study detection | `study_screening.csv`, `paper_tracking.csv` |
| **c. Statistical extraction and validation** | statistical result extractor, statistical result checker, relevance filter | `meta_ready_results.json` |
| **d. Analysis and report** | analysis (effect sizes and pooling), moderator, bias (publication bias, RoB 2 / ROBINS-I), report, PRISMA | `effect_sizes.json`, `meta_analysis_result.json`, figures, `meta_analysis_report.md` |

The language models do not calculate the statistics. Pooling, heterogeneity and the publication-bias tests are computed in R with [`metafor`](https://www.metafor-project.org), in [`app/statistics/`](app/statistics):

* **Pooling model**, chosen in the web app's *Pooling model* menu or named in the question: fixed effect; random effects with any of metafor's τ² estimators (REML, DerSimonian–Laird, ML, Hedges, Hunter–Schmidt, Sidik–Jonkman, Paule–Mandel, empirical Bayes); or unrestricted weighted least squares (UWLS; Stanley & Doucouliagos 2015). The default is random effects with REML.
* **Publication bias and small-study effects**: Egger's regression test, Begg's rank test, trim-and-fill, and PET-PEESE (Stanley & Doucouliagos 2014), next to the funnel plot.

The search has two optional, more exhaustive parts. **Exhaustive search** (checkbox in the web app, or `DEEP_PUBMED_SEARCH=1`) adds a Cochrane-style PubMed search ([`app/utils/deep_pubmed_search.py`](app/utils/deep_pubmed_search.py)): the LLM writes one sensitive query (population AND intervention AND the Cochrane RCT filter, with MeSH terms and synonyms), all its records (up to 20,000) are screened by title and abstract, and at most 100 full texts are read. **Embase** ([`app/utils/embase_search.py`](app/utils/embase_search.py)) runs the same kind of query in embase.com syntax through the Elsevier Embase API when an Embase API key is given (box in the web app, or `EMBASE_API_KEY`); the key is used only for that run and is not stored. Embase needs a subscription and was not used in the benchmark.

---

## Citation

```bibtex
@misc{taherinezhad2026autosynthesis,
  title     = {AutoSynthesis: An agentic system for automated meta-analysis},
  author    = {Taherinezhad, Moein and Maier, Sebastian and Vitagliano, Gerardo and Pierri, Francesco and Feuerriegel, Stefan},
  year      = {2026},
  publisher = {arXiv},
  doi       = {10.48550/arXiv.2607.15247},
  url       = {https://arxiv.org/abs/2607.15247}
}
```

## License

Code: [MIT](LICENSE). The Cochrane summary results are cited from the *Cochrane Database of Systematic Reviews*; the Cochrane review IDs in `benchmark/data/reviews.csv` identify each source.
