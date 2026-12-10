# Structured Exercise Training and Timed Sit-to-Stand Performance in Adults Receiving Maintenance Dialysis: A Systematic Review and Random-Effects Meta-analysis

## Abstract

## Abstract

**Background:** Lower-limb functional impairment is common among adults receiving maintenance dialysis. Timed sit-to-stand performance provides an objective measure of functional lower-limb strength and mobility.

**Objective:** To estimate the effect of structured exercise training, delivered during or between dialysis sessions, versus usual care, no exercise, or placebo/sham exercise on the time required to complete an eligible five-to-ten-repetition timed sit-to-stand test at the end of the intervention.

**Methods:** The supplied review dataset contained 38 study records, of which five effect sizes from 507 participants contributed to the quantitative synthesis. Eligible interventions included structured aerobic, resistance, combined, or other exercise training. The prespecified outcome was sit-to-stand completion time in seconds; lower times indicate better performance. A random-effects model fitted using restricted maximum likelihood (REML) pooled mean differences calculated as exercise minus control. Statistical heterogeneity was assessed using Cochran’s Q, I², and τ². Small-study effects were examined using Egger’s test and trim-and-fill, recognizing the very small number of studies.

**Results:** Five comparisons were pooled. Structured exercise favored improved sit-to-stand performance, with a pooled mean difference of −2.4692426335674162 seconds (95% CI −4.040 to −0.898; p = 0.0020678874078281836). Heterogeneity was substantial (Q = 16.368, p = 0.0026; I² = 74.59%; τ² = 2.297646). Egger’s intercept was −0.341 (p = 0.5984), and trim-and-fill imputed no studies (k₀ = 0); the supplied publication-bias assessment classified risk as low. However, these diagnostics have limited power with only five studies. The supplied study-level records were expressed as Hedges’ g, whereas the confirmed native pooled statistic was a mean difference in seconds; this reporting mismatch prevents direct numerical reconciliation of the displayed study-level effects with the pooled result.

**Conclusions:** Structured exercise training was associated with a statistically significant reduction of approximately 2.47 seconds in timed sit-to-stand completion time compared with control, favoring exercise. The result should be interpreted cautiously because heterogeneity was substantial, only five effects were available, and study-level raw arm data and bibliographic details were not supplied.

## Introduction

Adults receiving maintenance haemodialysis or peritoneal dialysis frequently experience reduced muscle strength, impaired physical functioning, and difficulty performing activities requiring repeated transfers from sitting to standing. Structured exercise may mitigate these limitations through aerobic conditioning, resistance training, or combined approaches delivered either during dialysis or between dialysis sessions.

This review addressed the following question: among adults receiving maintenance dialysis, what is the effect of structured exercise training compared with usual care, no exercise, or placebo/sham exercise on lower-limb functional strength, measured as the time required to complete a five-repetition—or otherwise eligible five-to-ten-repetition—timed sit-to-stand test at the end of the exercise program? Because faster completion indicates better performance, a negative raw mean difference calculated as exercise minus control favors structured exercise.

## Search and Screening

The supplied pipeline summary contained 38 study records and five effect sizes eligible for quantitative synthesis. No database names, search dates, search strings, language restrictions, deduplication counts, full-text exclusion reasons, or PRISMA flow counts were provided. Consequently, the search could not be reproduced and a complete PRISMA flow diagram could not be reconstructed.

Eligibility was defined by the review question as follows:

- **Population:** Adults receiving maintenance haemodialysis or peritoneal dialysis.
- **Intervention:** Structured aerobic, resistance, combined, or other exercise training delivered during or between dialysis sessions.
- **Comparator:** Usual care, no exercise, or placebo/sham exercise, including stretching when used as a control.
- **Outcome:** Time in seconds to complete an eligible five-to-ten-repetition timed sit-to-stand test at the end of the exercise program.
- **Excluded outcomes:** Fixed-duration repetition-count tests, including 30- and 60-second sit-to-stand tests, and all outcomes not based on a timed sit-to-stand task.

The intended extraction rules were to use end-of-intervention arm means, standard deviations, and participant numbers; use change scores only when reported for both arms and keep those analyses separate from endpoint values; convert all times to seconds; and convert standard errors to standard deviations using \(SD=SE\sqrt{n}\). For multi-arm or factorial trials, eligible arms were to be combined using pooled means and standard deviations or a uniquely relevant arm selected, with shared controls counted only once. The context did not provide arm-level extracted values, endpoint-versus-change classifications, multi-arm decisions, or conversion logs, so adherence to these rules could not be independently verified.

## Included Studies

Five study comparisons, identified only by internal labels, contributed 507 participants in total:

| Internal study label | Participants | Supplied study-level Hedges’ g | 95% CI |
|---|---:|---:|---:|
| study_2_R2 | 22 | −0.275410 | −1.176 to 0.625 |
| study_3_R3 | 296 | −0.329184 | −0.559 to −0.100 |
| study_8_R8 | 33 | −0.409819 | −1.102 to 0.282 |
| study_10_R10 | 41 | −1.634863 | −2.342 to −0.928 |
| study_14_R14 | 115 | −0.574205 | −0.948 to −0.200 |

The individual effects ranged from −1.634863 to −0.275410 on the supplied standardized scale. Confidence intervals excluded the null for study_3_R3, study_10_R10, and study_14_R14, but crossed the null for study_2_R2 and study_8_R8.

The supplied data did not identify study authors, publication years, countries, dialysis modality, intervention type, exercise dose, intervention duration, comparator details, sit-to-stand repetition count, or whether each value represented an endpoint or change score. It also did not provide group-specific sample sizes, means, or standard deviations. Therefore, clinical characteristics, intervention fidelity, denominator selection, arm combination, unit conversion, and the possibility of overlapping trial reports could not be evaluated from the available information.

## Effect Sizes

The requested and confirmed native-scale meta-analytic statistic was the **Mean Difference (MD)** in seconds, calculated as structured exercise minus control. Thus:

- an MD below zero represents a shorter completion time and favors structured exercise;
- an MD above zero represents a longer completion time and favors control.

The pooled model used native mean-difference scaling (`native_pooling_used = true`). However, the supplied individual-study records were labeled **Hedges’ g**, not mean differences in seconds. These standardized study-level estimates should not be interpreted as seconds and cannot be directly combined with, or used to reproduce, the reported native-scale pooled MD. Accordingly, the study-level Hedges’ g values are presented descriptively only, while inferential conclusions use the confirmed pooled mean difference.

The forest plot is available at `outputs/AdxCAaqB04oBypWbytuGOw/forest_plot.png`. The effect-size distribution plot is available at `outputs/AdxCAaqB04oBypWbytuGOw/effect_distribution.png`.

## Meta-Analytic Result

A REML random-effects model incorporating five comparisons and 507 participants produced a **pooled mean difference of −2.4692426335674162 seconds** (95% CI −4.040 to −0.898; p = 0.0020678874078281836). According to the supplied direction field, this result favors **structured exercise training during or between dialysis sessions**.

In clinically direct terms, participants assigned to structured exercise completed the eligible timed sit-to-stand task approximately 2.47 seconds faster at the end of the intervention than participants assigned to usual care, no exercise, or placebo/sham exercise. The confidence interval indicates an estimated average benefit between 0.898 and 4.040 seconds. Statistical significance does not by itself establish clinical importance, and no minimally important difference for this population and test configuration was supplied.

A cumulative meta-analysis plot was generated at `outputs/AdxCAaqB04oBypWbytuGOw/cumulative_plot.png`. The ordering criterion used for that cumulative analysis was not reported, so the plot should be interpreted descriptively rather than as evidence of chronological stabilization.

## Heterogeneity

Between-study heterogeneity was substantial:

- **Cochran’s Q:** 16.368
- **Q-test p value:** 0.0026
- **I²:** 74.59%
- **τ²:** 2.297646

The significant Q test and I² of 74.59% indicate that much of the observed variation was not attributable to sampling error alone. The estimated between-study variance was 2.297646 on the mean-difference scale used by the pooled model. A prediction interval was not supplied and cannot be calculated reliably from the rounded confidence interval and aggregate information alone.

Potential clinical sources of heterogeneity include dialysis modality, intradialytic versus interdialytic delivery, aerobic versus resistance or combined training, intervention duration and intensity, comparator activity, sit-to-stand protocol, baseline impairment, and use of endpoint versus change data. None of these characteristics was available for formal assessment.

A graphical heterogeneity summary is available at `outputs/AdxCAaqB04oBypWbytuGOw/heterogeneity_summary.png`.

## Moderators

No subgroup analyses or meta-regression coefficients were supplied. Therefore, there was no evidential basis for determining whether the effect varied by exercise modality, delivery timing, dialysis modality, program duration, training dose, comparator, sit-to-stand repetition count, or participant characteristics.

A bubble chart was generated at `outputs/AdxCAaqB04oBypWbytuGOw/bubble_chart.png`, but the underlying moderator, regression estimate, uncertainty, and p value were not reported. The figure cannot support a formal moderator conclusion without those accompanying data.

## Publication Bias

The supplied small-study-effect diagnostics were:

- **Egger’s intercept:** −0.341
- **Egger’s test p value:** 0.5984
- **Trim-and-fill imputed studies:** k₀ = 0
- **Trim-and-fill estimate:** −0.6175, labeled in the supplied data as `trim_fill_g`
- **Supplied risk classification:** low

Egger’s test was not statistically significant, and trim-and-fill did not impute missing studies. These results provide little evidence of funnel-plot asymmetry in the available dataset. Nevertheless, with only five studies, Egger’s test has low power and trim-and-fill may be unstable; absence of detected asymmetry does not rule out publication bias or selective outcome reporting.

The trim-and-fill estimate was explicitly supplied as a standardized `g` value, whereas the primary pooled analysis used a native mean difference in seconds. It therefore cannot be interpreted as an adjusted mean difference or compared numerically with the pooled MD of −2.4692426335674162 seconds.

## Discussion

### Principal findings

This random-effects meta-analysis found that structured exercise training improved timed sit-to-stand performance among adults receiving maintenance dialysis. The pooled mean difference was −2.4692426335674162 seconds, and its 95% confidence interval excluded no effect. The direction supplied with the analysis indicates that the result favors structured exercise.

The finding is consistent with the physiological rationale that repeated aerobic or resistance exercise may improve lower-limb force production, neuromuscular coordination, balance, and transfer efficiency. Timed sit-to-stand testing is relevant to everyday function because standing from a chair is integral to mobility and independent living.

### Interpretation of inconsistency

The substantial heterogeneity indicates that the average effect should not be assumed to apply uniformly across all exercise programs or dialysis populations. The particularly large standardized estimate reported for study_10_R10 may contribute to variation, although direct influence diagnostics were not provided and the individual standardized values cannot be reconciled numerically with the native-scale pooled MD. Differences in exercise content, supervision, adherence, control conditions, participant frailty, and test protocols are plausible explanations.

### Certainty and applicability

The pooled estimate was statistically precise enough to exclude the null, but certainty cannot be fully graded because risk-of-bias assessments, allocation methods, missing-data information, outcome measurement procedures, intervention adherence, and selective-reporting evaluations were absent. Applicability also remains uncertain because dialysis modality and intervention setting were not reported by study. The result is most directly applicable to adults receiving maintenance dialysis who can participate in a structured exercise program and complete a timed sit-to-stand assessment.

### Implications

The findings support considering structured exercise as a strategy to improve functional lower-limb performance in maintenance dialysis care. Program selection should account for cardiovascular stability, musculoskeletal limitations, vascular access, falls risk, and dialysis-related symptoms. Future trials should report raw endpoint means and standard deviations in seconds, clearly specify the sit-to-stand protocol, retain randomized denominators where appropriate, report adherence and adverse events, and distinguish immediate end-of-program assessment from later follow-up.

## Data Quality & Validation Notes

- The pipeline contained 38 study records but only five effect sizes; reasons for exclusion of the remaining records were not supplied.
- The five included records were identified only by internal labels, preventing bibliographic verification and assessment of duplicate or companion reports.
- Study-level effects were supplied as Hedges’ g, while the meta-analysis was explicitly and natively pooled as a Mean Difference in seconds. The two scales cannot be numerically reconciled from the available information.
- The trim-and-fill result was also labeled as a standardized `g`, so it is not a trim-and-fill-adjusted mean difference in seconds.
- Raw arm means, standard deviations, arm-level sample sizes, and endpoint-versus-change classifications were unavailable. Conversion of SEM to SD, conversion to seconds, arm pooling, denominator choice, and avoidance of mixed endpoint/change analyses could not be validated.
- No information was supplied to confirm whether the timed tests used five repetitions or another eligible five-to-ten-repetition protocol, although all five effects were treated as eligible by the analysis pipeline.
- No risk-of-bias judgments or certainty-of-evidence assessment was provided.

## Limitations

This report is limited by the aggregate and incomplete nature of the supplied dataset. First, the search strategy and screening history were unavailable, preventing assessment of review comprehensiveness and full PRISMA flow reporting. Second, only five studies contributed to the synthesis, limiting the reliability of heterogeneity estimates, publication-bias tests, and any potential moderator analysis. Third, substantial heterogeneity reduces confidence that the pooled average represents every exercise program and clinical setting.

Fourth, the mismatch between standardized study-level effects and the native pooled mean difference prevents independent replication of the pooled result. Fifth, absent arm-level data made it impossible to verify extraction, unit conversions, endpoint timing, handling of change scores, or multi-arm trial procedures. Sixth, study-level risk of bias, adverse events, and intervention adherence were not reported. Finally, no minimally important difference was provided, so the clinical importance of an average 2.47-second reduction cannot be definitively judged.

## Conclusion

Among adults receiving maintenance haemodialysis or peritoneal dialysis, structured exercise training delivered during or between dialysis sessions was associated with faster completion of an eligible timed sit-to-stand test than usual care, no exercise, or placebo/sham exercise. The REML random-effects **pooled mean difference was −2.4692426335674162 seconds** (95% CI −4.040 to −0.898; p = 0.0020678874078281836), favoring structured exercise. Heterogeneity was substantial (I² = 74.59%), and small-study-effect tests were underpowered despite showing little evidence of publication bias. The result is encouraging but should be interpreted cautiously pending transparently reported trials and a fully reproducible study-level synthesis using raw values in seconds.

## References

1. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*. 2021;372:n71.
2. Higgins JPT, Thomas J, Chandler J, et al., editors. *Cochrane Handbook for Systematic Reviews of Interventions*. 2nd ed. Chichester: Wiley; 2019.
3. Individual trial citations were not included in the supplied context. The five contributing records were available only under the internal labels study_2_R2, study_3_R3, study_8_R8, study_10_R10, and study_14_R14.

## Effect Measure Summary

_This section is generated deterministically from the pipeline's own resolution output (see utils/effect_measures.py), not by the LLM writer above — it is the authoritative statement of which effect measure each outcome group was pooled on, and whether that was the group's own native scale or a Hedges' g/SMD fallback._

| Outcome group | k | Effect measure | Native pooling? | Pooled effect [95% CI] |
|---|---|---|---|---|
| timed five-repetition sit-to-stand performance | 5 | Mean Difference (MD) | Yes | -2.4692 [-4.0404, -0.8981] |
