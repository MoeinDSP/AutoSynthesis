# Fluoropyrimidine-Based Combination Chemotherapy Versus Gemcitabine Plus Nab-Paclitaxel for Overall Survival in Advanced Pancreatic Cancer: A Systematic Review and Meta-Analysis

## Abstract

### Background
Fluoropyrimidine-containing combinations are used in advanced pancreatic cancer, but their comparative effect on overall survival relative to gemcitabine plus nab-paclitaxel remains uncertain.

### Objective
To assess overall survival among adults with advanced pancreatic cancer treated with fluoropyrimidine-based combination chemotherapy versus gemcitabine plus nab-paclitaxel.

### Methods
The supplied review pipeline identified six studies, of which three contributed analyzable effect sizes representing 818 participants. Overall survival was the sole outcome of interest. Although the prespecified target was a time-to-event risk ratio derived from each paper’s Cox proportional-hazards or survival analysis, the effect measure could not be confirmed consistently: only one of three analyzed rows reportedly had raw inputs for the requested risk ratio, while papers explicitly reported hazard ratios. The pipeline therefore used a standardized fallback and pooled Hedges’ g with a random-effects restricted maximum-likelihood model. This is not a confirmed native-scale time-to-event analysis.

### Results
Across three effect sizes, the pooled Hedges’ g was -0.09261742456870843 (95% CI -0.231 to 0.046; p = 0.18931338921381877), favoring gemcitabine plus nab-paclitaxel according to the supplied effect-direction classification. Heterogeneity was absent in the analyzed set (Q = 0.33, p = 0.8481; I² = 0.0%; τ² = 0.0). Egger’s intercept was -0.0109 (p = 0.5827), although the test had very low power with only three effects. Trim-and-fill estimated two potentially missing studies and produced an adjusted Hedges’ g of -0.0704. Publication-bias risk was classified as moderate.

### Conclusions
The standardized fallback analysis did not show a statistically significant overall-survival difference and was oriented toward gemcitabine plus nab-paclitaxel. However, it does not provide a valid pooled risk ratio or hazard ratio on the requested time-to-event scale. The small analyzable evidence base, unresolved effect-measure conflict, unavailable study-level bibliographic and design details, and possible reporting bias substantially limit inference. A definitive analysis requires extraction and separate pooling of compatible log hazard ratios with standard errors or consistently defined risk ratios with 95% confidence intervals.

## Introduction

Advanced pancreatic cancer has a poor prognosis, and systemic combination chemotherapy is central to treatment. Gemcitabine plus nab-paclitaxel is an established regimen, while fluoropyrimidine-based combinations—including regimens containing S-1, capecitabine, or 5-fluorouracil/leucovorin with agents such as gemcitabine or nab-paclitaxel—represent alternative treatment strategies. Direct comparative evidence is therefore clinically relevant.

This review addressed the following question: among adults with advanced pancreatic cancer, what is the effect of fluoropyrimidine-based combination chemotherapy on overall survival compared directly with gemcitabine plus nab-paclitaxel? Overall survival was the only outcome in scope. The intended estimand was a time-to-event effect from each study’s survival analysis, expressed as the requested risk ratio with a 95% confidence interval or derived from an extractable log effect and standard error. A positively oriented effect was prespecified to indicate longer survival with the fluoropyrimidine-based regimen.

## Search and Screening

The supplied pipeline summary reported six studies and three extracted effect sizes. No databases, search dates, search strings, language restrictions, deduplication procedures, reviewer arrangements, protocol registration, or detailed screening counts were provided. Consequently, the reproducibility and completeness of the literature search cannot be evaluated, and a full PRISMA flow diagram cannot be reconstructed.

Three of the six studies contributed an analyzable effect size. The supplied data did not identify why the other three studies failed to contribute to the quantitative synthesis—for example, whether they lacked a compatible overall-survival estimate, represented overlapping reports, or were excluded for another reason. No progression-free survival, response, or adverse-event findings were considered because these outcomes were outside the review scope.

## Included Studies

The quantitative synthesis included three study-level comparisons labeled `study_1_R1`, `study_2_R2`, and `study_3_R3`, with a combined reported sample size of 818 participants:

| Study label | Sample size | Extracted fallback effect | 95% CI |
|---|---:|---:|---:|
| `study_1_R1` | 117 | -0.179930 | -0.565 to 0.205 |
| `study_2_R2` | 611 | -0.070391 | -0.229 to 0.088 |
| `study_3_R3` | 90 | -0.142866 | -0.557 to 0.271 |

All three supplied confidence intervals crossed the null. `study_2_R2` accounted for 611 of 818 participants and had a substantially narrower confidence interval than the other comparisons.

The context did not provide author names, publication years, countries, recruitment settings, disease-stage definitions, line of treatment, exact fluoropyrimidine regimens, follow-up durations, trial designs, covariate adjustment sets, or study-level risk-of-bias assessments. These omissions prevent a detailed clinical and methodological comparison of the included studies.

## Effect Sizes

The prespecified outcome was overall survival analyzed as a time-to-event endpoint. The requested statistic was described as a risk ratio reported from each paper’s Cox proportional-hazards or survival analysis, using an extractable log effect with its standard error or a reported risk ratio with a 95% confidence interval.

The supplied analysis did **not** achieve native-scale pooling. Its validation information states that papers explicitly reported hazard ratios, while the user-requested risk ratio was retained as authoritative; only one of the three analyzed rows had raw inputs for a risk ratio, with such inputs missing for `study_2` and `study_3`. The pipeline consequently pooled standardized fallback values. In accordance with the supplied `measure_label`, these values must be described as **Hedges’ g**, not as risk ratios or hazard ratios.

Thus, the individual estimates and pooled estimate below are standardized fallback effects. They must not be interpreted as relative hazards, relative risks, or multiplicative survival effects. Under the supplied direction classification, negative effects favored gemcitabine plus nab-paclitaxel, whereas a positive oriented effect would favor fluoropyrimidine-based combination chemotherapy.

The study-level effects are displayed in the forest plot at:

`outputs/PFZIqbS_8A3_ZoE8MKuy9Q/forest_plot.png`

The effect-size distribution is shown at:

`outputs/PFZIqbS_8A3_ZoE8MKuy9Q/effect_distribution.png`

## Meta-Analytic Result

A random-effects model estimated by restricted maximum likelihood (REML) pooled three effects from 818 participants. The pooled **Hedges’ g** was **-0.09261742456870843** (95% CI **-0.231 to 0.046**; p = **0.18931338921381877**). According to the supplied `favors` field, the result favored **gemcitabine plus nab-paclitaxel**, but the confidence interval included the null and the result was not statistically significant.

This pooled value is a standardized fallback because `native_pooling_used` was false. It is not a confirmed native-scale result and does not answer the clinical question as a pooled risk ratio or pooled hazard ratio. In particular, no statement such as a percentage reduction in mortality hazard or risk can be derived from this estimate.

A cumulative meta-analysis plot was generated at:

`outputs/PFZIqbS_8A3_ZoE8MKuy9Q/cumulative_plot.png`

Because study chronology and cumulative numerical estimates were not supplied, no temporal trend is inferred from that plot in this report.

## Heterogeneity

Statistical heterogeneity was negligible in the analyzed set:

- Cochran’s Q = **0.33**;
- Q-test p = **0.8481**;
- I² = **0.0%**; and
- τ² = **0.0**.

The supplied heterogeneity summary figure is available at:

`outputs/PFZIqbS_8A3_ZoE8MKuy9Q/heterogeneity_summary.png`

These values indicate that the observed dispersion among the three fallback estimates did not exceed that expected from sampling error. Nevertheless, only three effects were available, so heterogeneity statistics had limited power to detect real between-study differences. Statistical homogeneity also does not establish clinical or methodological comparability, particularly because regimen details, treatment lines, designs, and adjustment methods were unavailable.

## Moderators

No valid moderator or subgroup analysis was reported. The context did not provide study-level variables suitable for meta-regression, such as fluoropyrimidine agent, companion drug, treatment line, study design, geographic region, age, performance status, metastatic versus locally advanced disease, or adjusted versus unadjusted survival estimates.

A bubble chart was generated at:

`outputs/PFZIqbS_8A3_ZoE8MKuy9Q/bubble_chart.png`

However, the moderator represented, its coding, regression coefficient, uncertainty, and statistical test were not supplied. The figure therefore cannot support a substantive moderator conclusion. Moreover, any meta-regression based on only three effects would be severely underpowered and unstable.

## Publication Bias

Egger’s regression produced an intercept of **-0.0109** with p = **0.5827**. This was not statistically significant and therefore supplied no statistical evidence of funnel-plot asymmetry or small-study effects. However, with k = 3, Egger’s test is markedly underpowered and should not be treated as evidence that reporting bias is absent.

Trim-and-fill estimated **two** potentially missing studies and yielded an adjusted Hedges’ g of **-0.0704**. The pipeline classified publication-bias risk as **moderate**. Trim-and-fill is also unreliable with so few studies and in the presence of any unmodeled clinical differences; its adjusted result should therefore be considered exploratory rather than corrective evidence.

Taken together, publication bias cannot be excluded. The nonsignificant Egger test and the two imputed trim-and-fill studies provide mixed signals, with neither method sufficiently reliable in this very small evidence base.

## Discussion

### Principal findings

The available quantitative synthesis comprised three comparisons and 818 participants. The REML model produced a pooled Hedges’ g of -0.09261742456870843 (95% CI -0.231 to 0.046), classified as favoring gemcitabine plus nab-paclitaxel, but without statistical significance (p = 0.18931338921381877). The three individual fallback estimates were all negative, and all confidence intervals included the null. No statistical heterogeneity was detected (I² = 0.0%; τ² = 0.0), although the evidence base was too small to exclude clinically important heterogeneity reliably.

### Clinical interpretation

The central interpretive issue is that the pooled statistic is not the requested time-to-event measure. Hedges’ g ordinarily summarizes a standardized difference in a continuous outcome and does not directly preserve the meaning of a Cox-model hazard ratio or a risk ratio. Accordingly, the pooled value cannot be translated into a mortality-risk reduction, hazard reduction, survival-time gain, or number needed to treat.

The analysis therefore offers, at most, an exploratory standardized summary indicating no clear difference and an orientation toward gemcitabine plus nab-paclitaxel under the supplied coding. It does not establish comparative equivalence or noninferiority, because failure to reject the null is not evidence of equivalence and no equivalence margin was prespecified.

### Implications for evidence synthesis

A clinically interpretable reanalysis should retrieve the original study reports and extract a consistent time-to-event statistic. If hazard ratios are reported, log hazard ratios and their standard errors should be pooled as hazard ratios. Risk ratios should be pooled separately only when they refer to consistently defined risks at comparable time horizons. Hazard ratios and fixed-time risk ratios should not be treated as interchangeable. If multiple publications report the same trial population, a single nonoverlapping estimate should be selected according to prespecified rules.

Future analyses should also document study design, regimen and dose, line of therapy, disease extent, follow-up, proportional-hazards assumptions, and covariate adjustment. These factors may influence both effect estimates and their comparability.

## Data Quality & Validation Notes

- The pipeline reported six studies but only three analyzable effect sizes. Reasons that the remaining three studies did not contribute were not provided.
- The requested effect measure was a risk ratio, but papers reportedly used hazard ratios. These are distinct estimands and should ordinarily be pooled separately rather than relabeled.
- Only one of three analyzed rows reportedly had raw risk-ratio inputs; risk-ratio inputs were missing for `study_2` and `study_3`.
- Native-scale pooling was not used. The reported synthesis is a standardized Hedges’ g fallback and is not a confirmed risk-ratio or hazard-ratio result.
- Bibliographic, design, treatment, follow-up, and risk-of-bias information was not supplied, preventing verification of eligibility, independence, and internal validity.
- Publication-bias procedures were applied to only three effects; both Egger’s regression and trim-and-fill are unreliable at this evidence-base size.

## Limitations

First, the most important limitation is effect-measure incompatibility. The analysis did not pool the requested time-to-event risk ratios and did not provide a pooled hazard ratio, despite reports that the papers explicitly presented hazard ratios. The standardized fallback lacks direct clinical interpretation for overall survival.

Second, only three of six reported studies contributed quantitative estimates. Without reasons for noncontribution, outcome-reporting bias and selective availability cannot be assessed.

Third, the evidence base was small. Heterogeneity tests, random-effects variance estimation, Egger’s regression, trim-and-fill, and any moderator analysis are unstable or underpowered with three effects.

Fourth, no formal risk-of-bias judgments were supplied. Potential concerns involving randomization, confounding, treatment crossover, deviations from intended therapy, missing outcome data, survival-model specification, proportional-hazards assumptions, and selective reporting therefore remain unassessed.

Fifth, insufficient study characteristics were available to evaluate clinical heterogeneity or applicability. In particular, exact regimens, doses, treatment lines, disease extent, performance status, geographic settings, and follow-up were not reported in the context.

Sixth, the search and screening methods were not documented. Search completeness, duplicate handling, independent screening, and protocol adherence could not be evaluated.

Finally, references were not supplied, so the study labels and extracted statistics could not be checked against original publications.

## Conclusion

In a REML random-effects synthesis of three standardized fallback effects involving 818 participants, the pooled Hedges’ g was -0.09261742456870843 (95% CI -0.231 to 0.046; p = 0.18931338921381877), favoring gemcitabine plus nab-paclitaxel according to the supplied direction classification but not reaching statistical significance. Statistical heterogeneity was absent (Q = 0.33, p = 0.8481; I² = 0.0%; τ² = 0.0), while publication-bias risk was classified as moderate.

Because the effect measure was not confirmed and native pooling was not used, this finding should not be presented as a pooled risk ratio or hazard ratio and cannot support a definitive conclusion about comparative overall survival. A valid answer to the research question requires re-extraction and pooling of compatible survival estimates—preferably log hazard ratios with standard errors—while keeping fundamentally different time-to-event estimands separate.

## References

Complete bibliographic references were not included in the supplied context. The analyzed reports were available only under the identifiers `study_1_R1`, `study_2_R2`, and `study_3_R3`; therefore, publication details should be retrieved and verified before journal submission.

## Effect Measure Summary

_This section is generated deterministically from the pipeline's own resolution output (see utils/effect_measures.py), not by the LLM writer above — it is the authoritative statement of which effect measure each outcome group was pooled on, and whether that was the group's own native scale or a Hedges' g/SMD fallback._

| Outcome group | k | Effect measure | Native pooling? | Pooled effect [95% CI] |
|---|---|---|---|---|
| overall survival | 3 | Hedges' g (fallback — Risk Ratio (RR) intended, but not computable natively for enough studies) | No | -0.0926 [-0.2309, 0.0457] |
| | | ⚠ user requested RR, but the paper(s) explicitly report HR -- user request kept as authoritative; only 1/3 row(s) had raw inputs for RR (missing: ['study_2', 'study_3']) -- falling back to Hedges' g pooling for the whole group | | |
