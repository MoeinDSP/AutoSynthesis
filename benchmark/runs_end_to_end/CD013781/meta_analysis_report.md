# Perioperative Levosimendan Versus Placebo for All-Cause Mortality After Cardiac Surgery: A Systematic Review and Meta-analysis

## Abstract

**Background:** The effect of perioperative levosimendan on all-cause mortality among adults undergoing cardiac surgery remains clinically important. **Objective:** To compare perioperative levosimendan with placebo using mortality at each trial’s selected follow-up. **Methods:** The supplied analysis specified risk ratio (RR) as the native effect measure and used random-effects restricted maximum likelihood (REML) pooling. The longest complete reported mortality follow-up was to be selected when several time points were available. Trials with no deaths in either arm were prespecified as non-estimable and excluded without continuity correction. **Results:** The pipeline represented 15 studies, but only 4 effect estimates (420 participants) contributed to the pooled analysis. The pooled risk ratio was 0.2967009912097807 (95% CI 0.135 to 0.654; p = 0.0025842799336269163). The supplied direction field classified this result as favoring neither arm because event coding and therefore ratio favorability were not confirmed; consequently, despite the numerical RR being below 1, a levosimendan mortality benefit cannot be asserted from the supplied directional metadata alone. Heterogeneity was absent statistically (Q = 0.266, p = 0.9663; I² = 0.0%; τ² = 0.0). Egger’s intercept was −0.6158 (p = 0.6271), and trim-and-fill estimated no missing studies (k₀ = 0); these analyses have very low power with four studies. **Conclusions:** The pooled estimate differed statistically from the RR null value of 1, with no detected heterogeneity. However, unresolved event-direction metadata, incomplete reporting of study-level mortality counts and follow-up times, and the discrepancy between 15 represented studies and 4 pooled estimates prevent a definitive clinical conclusion about whether levosimendan reduces all-cause mortality.

## Introduction

Adults undergoing cardiac surgery remain at risk of perioperative low cardiac output, organ dysfunction, and death. Levosimendan is a calcium sensitizer and potassium-channel opener with inotropic and vasodilatory effects that may improve perioperative hemodynamics without a proportionate increase in myocardial oxygen demand. Whether these physiological effects translate into lower all-cause mortality than placebo requires synthesis of randomized trial evidence.

The review question was: **Among adults undergoing cardiac surgery, what is the effect of perioperative levosimendan compared with placebo on all-cause mortality?** The prespecified native effect measure was the risk ratio (RR), for which an RR below 1 would ordinarily indicate benefit when the event is death and levosimendan is the numerator group. Nevertheless, the supplied analysis metadata did not confirm the event orientation and explicitly designated the pooled result as favoring neither arm. That supplied designation is retained throughout this report rather than inferring direction from the numerical RR.

## Search/Screening

The supplied pipeline summary represented **15 studies**. Search dates, databases, search terms, language restrictions, registry searches, deduplication procedures, numbers screened at title/abstract and full-text stages, and full-text exclusion reasons were not provided. A complete PRISMA flow diagram therefore cannot be reconstructed from the available material.

Eligibility was defined by the clinical question: adults undergoing cardiac surgery; perioperative levosimendan; placebo control; and reported all-cause mortality. Mortality was to be selected once per trial according to a prespecified hierarchy favoring the longest complete reported follow-up when multiple time points were available. Trial-specific follow-up times and documentation showing application of this hierarchy were not supplied.

The analysis plan specified use of reported deaths and randomized totals in each arm. Trials with zero deaths in both groups were to be treated as non-estimable and excluded from pooling without a continuity correction. The supplied data do not identify whether any of the 11 studies not represented in the pooled estimate were double-zero-event trials; their existence, number, and identities therefore cannot be verified.

## Included Studies

Four study-level estimates, comprising **420 participants**, entered the meta-analysis. They were labeled `study_1_R1`, `study_4_R4`, `study_5_R5`, and `study_6_R6`. Individual trial names, countries, surgical procedures, participant characteristics, levosimendan dosing and timing, placebo regimens, mortality follow-up durations, arm-specific randomized denominators, and death counts were not available.

The discrepancy between the 15 studies represented in the pipeline and the 4 studies included in the quantitative synthesis is material. The supplied material does not give study-level reasons for the remaining 11 studies’ non-contribution, so they cannot be categorized as ineligible, duplicate reports, missing mortality data, non-estimable double-zero-event trials, or exclusions made for another reason.

## Effect Sizes

The confirmed native pooled statistic was the **Risk Ratio (RR)** (`native_pooling_used = true`). The supplied study-level effect-size list additionally contained standardized values labeled as Hedges’ *g*:

| Study label | Hedges’ *g* | 95% CI | Total n |
|---|---:|---:|---:|
| `study_1_R1` | −0.701286 | −0.956 to −0.447 | 252 |
| `study_4_R4` | −0.643402 | −1.212 to −0.075 | 50 |
| `study_5_R5` | −0.651091 | −1.184 to −0.118 | 58 |
| `study_6_R6` | −1.115247 | −1.659 to −0.571 | 60 |

These standardized values should not be interpreted as study-specific RRs, and they were not used to relabel the native RR meta-analysis. Under the direction convention specified for standardized effects, a positive Hedges’ *g* would indicate lower mortality with levosimendan; all four listed standardized estimates were negative. This contrasts with the numerical pooled RR being below 1 and reinforces that direction and coding cannot be reconciled confidently without the arm-specific mortality counts.

The study-level and pooled results are displayed in the forest plot at `outputs/ollISW3yeeyL4hnWOqb2ZQ/forest_plot.png`. The supplied effect-size distribution is shown at `outputs/ollISW3yeeyL4hnWOqb2ZQ/effect_distribution.png`.

## Meta-Analytic Result(s)

A random-effects model fitted by restricted maximum likelihood (REML) included **k = 4** estimates and **N = 420** participants. The **pooled risk ratio was 0.2967009912097807** (95% CI **0.135 to 0.654**; **p = 0.0025842799336269163**). Thus, the pooled estimate was statistically different from the RR null value of 1.

The analysis metadata classified the result as **“neither (essentially a tie, or a ratio measure where favourability depends on which event was counted).”** In accordance with that explicit direction field, the estimate is not described as favoring levosimendan or placebo. Although an RR below 1 would indicate levosimendan benefit if the modeled event were confirmed as death in the levosimendan arm relative to placebo, that orientation was not confirmed in the supplied result. Clinical direction should therefore be resolved against the original 2 × 2 mortality data before drawing a treatment-benefit conclusion.

A cumulative synthesis is available at `outputs/ollISW3yeeyL4hnWOqb2ZQ/cumulative_plot.png`. Because the ordering variable used for that plot was not supplied, it cannot be interpreted as necessarily chronological.

## Heterogeneity

Statistical heterogeneity was not detected:

- Cochran’s **Q = 0.266**;
- Q-test **p = 0.9663**;
- **I² = 0.0%**; and
- REML **τ² = 0.0**.

These results indicate that the observed dispersion was compatible with within-study sampling error under the fitted model. They do not prove clinical homogeneity, particularly because only four estimates were pooled and trial characteristics and follow-up times were unavailable. With so few studies, both Q and I² have limited ability to detect genuine between-study variation. A graphical heterogeneity summary is provided at `outputs/ollISW3yeeyL4hnWOqb2ZQ/heterogeneity_summary.png`.

## Moderators

No moderator coefficients, subgroup analyses, or meta-regression results were supplied. Potential modifiers—including surgical procedure, baseline ventricular function, timing and dose of levosimendan, urgency of surgery, cardiopulmonary bypass use, and mortality follow-up duration—could not be evaluated.

A bubble chart was generated at `outputs/ollISW3yeeyL4hnWOqb2ZQ/bubble_chart.png`, but the moderator represented on its axes and its model output were not provided. It therefore cannot support an inferential moderator conclusion.

## Publication Bias

Egger’s regression yielded an intercept of **−0.6158** with **p = 0.6271**, providing no statistically significant evidence of funnel-plot asymmetry or small-study effects. Trim-and-fill estimated **k₀ = 0** missing studies. The supplied trim-and-fill standardized estimate was **−0.7423**, and the pipeline classified publication-bias risk as low.

These findings require substantial caution. With only four pooled studies, Egger’s test is severely underpowered and is generally not reliable for excluding small-study effects. Trim-and-fill is likewise unstable with such a small evidence base. Moreover, the reported trim-and-fill value is on a standardized-effect scale and must not be interpreted as an adjusted RR. “No evidence of asymmetry” is therefore not equivalent to evidence that reporting bias is absent.

## Discussion

This synthesis found a pooled RR of 0.2967009912097807, with a 95% CI excluding 1 and no detected statistical heterogeneity. Numerically, this is a large ratio-scale association. However, the supplied `favors` field did not establish which group benefited because the coded event orientation was uncertain. Accordingly, the analysis demonstrates a statistically non-null pooled ratio but does not, in its present validated form, establish that perioperative levosimendan lowers all-cause mortality.

The lack of detected heterogeneity might suggest consistency, but this interpretation is constrained by the inclusion of only four estimates and the absence of clinical descriptors. Mortality risks after cardiac surgery may differ according to procedure, urgency, ventricular function, perioperative risk, dosing strategy, and follow-up duration. None could be examined. Pooling mortality assessed at each trial’s longest complete follow-up is reasonable for capturing deaths comprehensively, but differing follow-up windows can introduce clinical heterogeneity even when statistical heterogeneity is estimated as zero.

The available standardized effects also raise an internal consistency concern: under the supplied convention, their negative signs point away from levosimendan benefit, whereas the pooled RR is below 1. This may reflect differing coding conventions or transformations rather than a true analytical contradiction, but it cannot be resolved without trial-level deaths and randomized denominators. Verification against the original trial reports is essential before clinical application.

## Data Quality & Validation Notes

- The pipeline represented **15 studies**, but only **4 effect estimates** were pooled; reasons for the other 11 studies’ non-contribution were not provided.
- Arm-specific death counts and randomized denominators—the requested inputs for RR calculation—were not included in the supplied context and therefore could not be audited.
- The native pooled measure was confirmed as **Risk Ratio (RR)**, but the accompanying study-level list and trim-and-fill result were expressed on a standardized Hedges’ *g* scale. These metrics must not be conflated.
- The supplied direction field classified the pooled result as favoring neither arm because event coding was unresolved. This conflicts with any automatic interpretation of an RR below 1 as treatment benefit and must be corrected from source data before a directional conclusion is made.
- The available information did not identify double-zero-event trials. It is therefore impossible to report how many were excluded under the prespecified no-continuity-correction rule.
- Trial-specific mortality follow-up times were unavailable, so adherence to the longest-complete-follow-up hierarchy could not be independently checked.
- No risk-of-bias assessment, duplicate-publication assessment, or report-linkage decisions were supplied.

## Limitations

First, the search and screening record was insufficient for full PRISMA reconstruction, including database coverage, dates, screening counts, and exclusion reasons. Second, only four of 15 represented studies contributed to pooling, with no explanation for the attrition. Third, the absence of trial-level death counts prevents independent RR calculation, confirmation of allocation denominators, identification of zero-event trials, and verification of event direction. Fourth, follow-up durations and clinical characteristics were unavailable, precluding assessment of clinical comparability and effect modification. Fifth, no study-level risk-of-bias judgments or certainty-of-evidence assessment was provided. Sixth, heterogeneity and publication-bias methods have poor operating characteristics with only four studies. Finally, the coexistence of native RRs and standardized Hedges’ *g* values creates a direction and scale inconsistency that requires source-data validation.

## Conclusion

Across four estimates and 420 participants, the REML **pooled risk ratio was 0.2967009912097807 (95% CI 0.135 to 0.654; p = 0.0025842799336269163)**, with **I² = 0.0%** and **τ² = 0.0**. The ratio was statistically different from 1, but the supplied directional metadata classified it as favoring neither arm because event orientation was not confirmed. The evidence provided is therefore insufficient to conclude reliably that perioperative levosimendan reduces all-cause mortality compared with placebo. Trial-level mortality counts, randomized denominators, follow-up times, and coding direction should be verified before this estimate is used for clinical or guideline decisions.

## References

No bibliographic details for the 15 represented studies or the 4 quantitatively synthesized studies were supplied. A publication-ready reference list cannot be generated without trial citations. The generated analytical figures are available at the paths cited in the relevant sections:

1. Forest plot: `outputs/ollISW3yeeyL4hnWOqb2ZQ/forest_plot.png`
2. Cumulative plot: `outputs/ollISW3yeeyL4hnWOqb2ZQ/cumulative_plot.png`
3. Effect-size distribution: `outputs/ollISW3yeeyL4hnWOqb2ZQ/effect_distribution.png`
4. Bubble chart: `outputs/ollISW3yeeyL4hnWOqb2ZQ/bubble_chart.png`
5. Heterogeneity summary: `outputs/ollISW3yeeyL4hnWOqb2ZQ/heterogeneity_summary.png`

## Effect Measure Summary

_This section is generated deterministically from the pipeline's own resolution output (see utils/effect_measures.py), not by the LLM writer above — it is the authoritative statement of which effect measure each outcome group was pooled on, and whether that was the group's own native scale or a Hedges' g/SMD fallback._

| Outcome group | k | Effect measure | Native pooling? | Pooled effect [95% CI] |
|---|---|---|---|---|
| all-cause mortality | 4 | Risk Ratio (RR) | Yes | 0.2967 [0.1346, 0.6539] |
