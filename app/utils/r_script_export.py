"""Standalone, auditable R script for a run (output_dir/analysis.R).

The pipeline calls metafor from Python (statistics/metafor_engine.py). This module
writes the same analyses as plain R code, with the study-level data that was
actually pooled, so anyone can rerun and check the statistics in R without
AutoSynthesis:

  * meta_analysis_node writes the header and one section per pooled outcome group
    (data, model, heterogeneity, prediction interval, forest plot);
  * bias_node appends the publication-bias section with the exact data its tests used
    (Egger, Begg rank test, trim-and-fill, PET-PEESE, funnel plot).

Only text is produced here; nothing in the pipeline reads the script back, so
results are unaffected. Numbers are written with repr(), i.e. at full double
precision, so the R output matches the pipeline's JSON results.
"""
import datetime
import os
from typing import Dict, List, Optional, Sequence

SCRIPT_NAME = "analysis.R"

# rma.uni() methods; UWLS is lm(yi ~ 1, weights = 1/vi) and uses FE for heterogeneity
_RMA_METHODS = {"REML", "DL", "ML", "HE", "HS", "SJ", "PM", "EB", "FE"}
_RATIO = {"OR", "RR", "PETO_OR", "HR"}


def _num(x) -> str:
    if x is None:
        return "NA"
    x = float(x)
    if x != x:
        return "NA"
    return repr(x)


def _str(s) -> str:
    s = "" if s is None else str(s)
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def _vec(items, fmt) -> str:
    items = list(items)
    lines, line = [], []
    for it in items:
        line.append(fmt(it))
        if len(line) == 6:
            lines.append(", ".join(line)); line = []
    if line:
        lines.append(", ".join(line))
    return "c(" + (",\n      ".join(lines)) + ")"


def _measure_value(m) -> str:
    return getattr(m, "value", m) or ""


def script_path(output_dir: str) -> str:
    return os.path.join(output_dir, SCRIPT_NAME)


def header(method: str, engine_info: Optional[Dict[str, str]], title: str = "") -> str:
    method = (method or "REML").upper()
    ver = ""
    if engine_info:
        ver = (f"# Pipeline ran: {engine_info.get('r_version', 'R ?')}, "
               f"metafor {engine_info.get('metafor_version', '?')}\n")
    model = ("unrestricted weighted least squares, lm(yi ~ 1, weights = 1/vi)" if method == "UWLS"
             else f'metafor::rma(method = "{method}")')
    return (
        "# =====================================================================\n"
        "# AutoSynthesis -- reproducible meta-analysis script\n"
        + (f"# Review: {title.strip()}\n" if title and title.strip() else "")
        + f"# Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        + ver
        + f"# Pooling model: {model}\n"
        "#\n"
        "# This script contains the study-level data the pipeline pooled and the same\n"
        "# metafor calls it made. Run it in R (install.packages(\"metafor\") once);\n"
        "# the printed results should match meta_analysis_results_by_group.json and\n"
        "# bias_result.json of this run.\n"
        "#\n"
        "# Columns: yi = effect size, vi = its sampling variance (both on the analysis\n"
        "# scale: log scale for ratio measures OR/RR/HR, which are back-transformed\n"
        "# with exp() for reporting); n = total sample size of the study arm(s) compared.\n"
        "# =====================================================================\n\n"
        "library(metafor)\n\n"
    )


def group_section(idx: int, label: str, group_key: str, effect_measure, computation_scale,
                  method: str, rows: Sequence, values: List[float], variances: List[float],
                  is_primary: bool = False) -> str:
    """One pooled outcome group. `rows` are the EffectSizeRecords whose
    `values`/`variances` (native scale) were pooled, in the same order."""
    method = (method or "REML").upper()
    scale = _measure_value(computation_scale)
    measure = _measure_value(effect_measure)
    ratio = scale in _RATIO
    d, r = f"dat{idx}", f"res{idx}"
    studies = [f"{getattr(es, 'study_id', '')}_{getattr(es, 'report_id', '')}" for es in rows]
    out = [
        "# ---------------------------------------------------------------------\n",
        f"# Outcome group {idx}{' (primary)' if is_primary else ''}: {label}\n",
        f"# key: {group_key}; effect measure: {measure}; analysis scale: "
        f"{('log ' + scale) if ratio else scale}; k = {len(values)}\n",
        "# ---------------------------------------------------------------------\n",
        f"{d} <- data.frame(\n",
        f"  study = {_vec(studies, _str)},\n",
        f"  yi = {_vec(values, _num)},\n",
        f"  vi = {_vec(variances, _num)},\n",
        f"  n = {_vec([getattr(es, 'n_total', None) for es in rows], _num)}\n",
        ")\n\n",
    ]
    if method == "UWLS":
        out += [
            f"# UWLS: same point estimate as the fixed-effect model, SE scaled by the residual SE\n",
            f"uwls{idx} <- lm(yi ~ 1, weights = 1 / vi, data = {d})\n",
            f"summary(uwls{idx})$coefficients\n",
            f"confint(uwls{idx})" + (f"\nexp(c(estimate = unname(coef(uwls{idx})), confint(uwls{idx})))  # ratio scale" if ratio else "") + "\n\n",
            f"# heterogeneity (Q, I2, H2) from the fixed-effect fit, as in the pipeline\n",
            f'{r} <- rma(yi, vi, data = {d}, method = "FE", slab = study)\n',
            f"{r}\n",
        ]
    else:
        m = method if method in _RMA_METHODS else "REML"
        out += [
            f'{r} <- rma(yi, vi, data = {d}, method = "{m}", slab = study)\n',
            f"summary({r})   # pooled estimate, 95% CI, tau^2, Q, I^2, H^2\n",
            (f"predict({r}, transf = exp)   # pooled ratio, 95% CI and prediction interval\n" if ratio
             else f"predict({r})   # pooled estimate, 95% CI and prediction interval\n"),
            f"weights({r})   # study weights (%)\n",
        ]
    out.append(f"forest({r}{', atransf = exp' if ratio else ''}, header = TRUE)\n\n")
    return "".join(out)


def not_pooled_section(groups: Sequence) -> str:
    if not groups:
        return ""
    lines = ["# Outcome groups NOT pooled (fewer usable studies than the minimum, or failed):\n"]
    for g in groups:
        lines.append(f"#   {getattr(g, 'label', '')} (key {getattr(g, 'outcome_group_key', '')}, k = {getattr(g, 'k', '?')})\n")
    return "".join(lines) + "\n"


def bias_section(method: str, effects: List[float], variances: List[float], studies: List[str],
                 scale_label: str, ratio: bool) -> str:
    """Publication-bias tests exactly as bias_node ran them (same data, same calls)."""
    method = (method or "REML").upper()
    m = "FE" if method == "UWLS" else (method if method in _RMA_METHODS else "REML")
    return (
        "# ---------------------------------------------------------------------\n"
        f"# Small-study effects / publication bias (primary outcome group; {scale_label})\n"
        "# ---------------------------------------------------------------------\n"
        "bias <- data.frame(\n"
        f"  study = {_vec(studies, _str)},\n"
        f"  yi = {_vec(effects, _num)},\n"
        f"  vi = {_vec(variances, _num)}\n"
        ")\n"
        f'bias_fit <- rma(yi, vi, data = bias, method = "{m}", slab = study)\n'
        'regtest(bias_fit, model = "rma", predictor = "sei")   # Egger\'s test\n'
        "ranktest(bias_fit)                                     # Begg & Mazumdar rank test\n"
        f"trimfill(bias_fit){'  # estimates on the log scale; exp() for ratios' if ratio else ''}\n"
        "# PET-PEESE (weighted least squares, weights 1/vi); PEESE is used when the PET\n"
        "# intercept is significant (p < 0.05)\n"
        "pet   <- lm(yi ~ sqrt(vi), weights = 1 / vi, data = bias)\n"
        "peese <- lm(yi ~ vi,       weights = 1 / vi, data = bias)\n"
        "summary(pet)$coefficients\n"
        "summary(peese)$coefficients\n"
        f"funnel(bias_fit{', atransf = exp' if ratio else ''})\n\n"
    )


def write(output_dir: str, text: str, append: bool = False) -> str:
    path = script_path(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "a" if append else "w", encoding="utf-8") as f:
        f.write(text)
    return path
