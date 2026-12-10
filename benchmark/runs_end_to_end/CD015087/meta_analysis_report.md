# Perioperative Diclofenac Versus Opioid Analgesia for Postoperative Rescue Analgesic Requirements in Children: A Systematic Review and Random-Effects Meta-analysis

## Abstract

**Background:** The comparative effect of perioperative diclofenac and opioid analgesia on children’s need for postoperative rescue or supplementary analgesia is uncertain.

**Objective:** To estimate, among children younger than 18 years undergoing surgery under general anaesthesia, the effect of perioperative diclofenac versus an opioid on receipt of any rescue or supplementary analgesic during the first 24 postoperative hours.

**Methods:** Eligible comparisons evaluated diclofenac administered by any perioperative route or timing against an opioid administered by any route. The prespecified outcome was a dichotomous child-level indicator of any rescue or supplementary analgesic use, assessed at the longest reported postoperative interval up to 24 hours. Risk ratios (RRs) were pooled using a random-effects restricted maximum-likelihood (REML) model. An RR below 1 was prespecified to indicate fewer rescue-analgesia events with diclofenac. The supplied pipeline contained seven studies, but only two effect sizes (140 participants) contributed to the meta-analysis.

**Results:** The pooled Risk Ratio (RR) was 0.6095751033407936 (95% CI 0.182 to 2.038; p = 0.4215928038200204; k = 2; n = 140). Heterogeneity was moderate (I² = 52.3%; τ² = 0.456853; Cochran’s Q = 2.096, p = 0.1476). Although the point estimate was below 1, the supplied favourability metadata classified the result as favouring neither group because event-direction coding could not be confirmed. The confidence interval was wide and included both potentially important benefit and harm. Moderator and publication-bias analyses were not supportable with only two studies.

**Conclusions:** The available pooled evidence does not demonstrate a statistically significant difference between perioperative diclofenac and opioid analgesia in children’s risk of requiring postoperative rescue or supplementary analgesia within 24 hours. The estimate is highly imprecise, and uncertainty about outcome coding and incomplete availability of study-level binary data limit confidence in its interpretation.

## Introduction

Effective perioperative analgesia is an essential component of paediatric surgical care. Opioids are widely used but may produce nausea, vomiting, pruritus, sedation, and respiratory depression. Diclofenac, a non-steroidal anti-inflammatory drug, may reduce reliance on opioid analgesia, but its comparative ability to prevent postoperative rescue-analgesic use in children requires quantitative evaluation.

This review addressed the following question: among children younger than 18 years undergoing any surgical procedure under general anaesthesia, what is the effect of perioperative diclofenac, administered by any route before, during, or after surgery, compared with an opioid analgesic administered by any route, on the risk of receiving any rescue or supplementary analgesic medication during the first 24 postoperative hours?

The treatment of interest was perioperative diclofenac administered rectally, intravenously, intramuscularly, orally, or by another eligible route. Eligible comparators included systemic, caudal, or epidural morphine, fentanyl, sufentanil, pethidine/meperidine, papaveretum, nalbuphine, or another opioid. The outcome was the number of children receiving at least one rescue or supplementary analgesic, rather than pain scores, time to first rescue, rescue dose, total opioid consumption, or adverse events.

## Search/Screening

The supplied results did not report the bibliographic databases, registry sources, search dates, complete search strategies, language restrictions, duplicate-removal procedures, reviewer methods, or reasons for exclusion. Consequently, these elements cannot be reconstructed without speculation.

The analysis pipeline recorded seven studies and two extractable effect sizes. Two studies, comprising 140 participants in total, contributed to the quantitative synthesis. The disposition of the other five studies was not provided; it is therefore unclear whether they lacked the prespecified dichotomous outcome, used an ineligible observation interval or comparator, were duplicate reports, or were excluded for another reason. A complete PRISMA flow diagram cannot be produced from the available information.

Eligibility for the target synthesis required:

- participants younger than 18 years undergoing surgery under general anaesthesia;
- perioperative diclofenac administered by any route before, during, or after surgery;
- comparison with an opioid analgesic administered by any route;
- a dichotomous count of children receiving any postoperative rescue or supplementary analgesia within 24 hours; and
- use of the longest eligible postoperative observation window reported, up to 24 hours.

For multi-arm trials, the intended approach was to retain the diclofenac arm, combine eligible opioid arms by summing events and totals, and omit placebo/no-analgesia, local-anaesthetic-only, paracetamol, and other-NSAID arms. The supplied data do not show whether any included trial required this procedure.

## Included Studies

Two studies were included in the pooled analysis:

- `study_1_R1`, with 40 participants;
- `study_3_R3`, with 100 participants.

Thus, the meta-analysis included 140 participants overall. Study names, publication years, countries, surgical procedures, participant ages, diclofenac doses and routes, opioid comparators, timing of administration, follow-up windows, arm-level sample sizes, and arm-level event counts were not supplied. These clinical and methodological characteristics therefore could not be tabulated or used to assess applicability.

No risk-of-bias assessments were provided. In particular, there was insufficient information to judge random-sequence generation, allocation concealment, masking, missing outcome data, selective reporting, outcome ascertainment, or deviations from intended interventions.

## Effect Sizes

The requested and pooled native effect measure was the **Risk Ratio (RR)**. For the prespecified event—receipt of rescue or supplementary analgesia—an RR below 1 would conventionally represent fewer events with diclofenac, provided the event coding is confirmed.

The supplied study-level `effect_sizes` records were labelled as Hedges’ g rather than RR:

- `study_1_R1`: 0.24999 (95% CI −0.372 to 0.872; n = 40);
- `study_3_R3`: −0.75844 (95% CI −1.164 to −0.353; n = 100).

These standardized values are not risk ratios and cannot be interpreted as the requested binary effect measure. In particular, a negative value cannot be an RR. The meta-analysis metadata nevertheless explicitly identify the pooled computation as native RR pooling (`native_pooling_used = true`) based on the user-requested effect measure. Because the underlying event counts and study-specific RRs were not supplied, the study-level standardized records cannot be reconciled independently with the pooled RR. They are reported here solely to document the provided results and are not treated as study-specific RRs.

## Meta-Analytic Result(s)

Using a random-effects restricted maximum-likelihood model, the pooled **Risk Ratio (RR)** was **0.6095751033407936** (95% CI **0.182 to 2.038**; p = **0.4215928038200204**; k = **2**; n = **140**).

The result was not statistically significant at a two-sided α of 0.05. The confidence interval crossed the null value of RR = 1 and ranged from a potentially substantial reduction to a potentially important increase in the risk of rescue-analgesic use. Accordingly, the evidence is compatible with materially different clinical conclusions.

Although the point estimate is below 1 under the prespecified RR convention, the supplied `favors` field classifies the pooled result as **“neither (essentially a tie, or a ratio measure where favourability depends on which event was counted)”**. Following that supplied classification, the result is reported as favouring neither arm because the direction of the coded event was not independently confirmed from arm-level data. No claim of benefit for diclofenac is therefore made.

The principal forest plot is available at:

- `outputs/Q_6ejfPB7FK73s33bhF5qQ/forest_plot.png`

Additional generated visualizations are available at:

- cumulative plot: `outputs/Q_6ejfPB7FK73s33bhF5qQ/cumulative_plot.png`;
- effect-distribution plot: `outputs/Q_6ejfPB7FK73s33bhF5qQ/effect_distribution.png`.

Because only two studies were included and their study-specific native RRs were not supplied in the context, these plots should be interpreted cautiously.

## Heterogeneity

Between-study heterogeneity was moderate:

- I² = **52.3%**;
- τ² = **0.456853**;
- Cochran’s Q = **2.096**;
- Q-test p = **0.1476**.

The I² estimate suggests that approximately half of the observed variability may reflect between-study differences rather than sampling error. However, heterogeneity statistics are unstable when estimated from only two studies. The non-significant Q test does not establish homogeneity because the test has very low power with k = 2. The estimated between-study standard deviation was approximately τ = 0.676, based on the supplied interpretation, although τ² is the directly reported model parameter.

Potential sources of clinical heterogeneity could include surgical procedure, diclofenac route and dose, opioid type and route, timing of administration, criteria for rescue analgesia, and duration of observation. None could be evaluated from the supplied study-level information.

A generated heterogeneity summary is available at:

- `outputs/Q_6ejfPB7FK73s33bhF5qQ/heterogeneity_summary.png`.

## Moderators

No valid subgroup analysis or meta-regression was possible with only two included studies and no reported study-level covariates. Therefore, the analysis could not examine whether effects varied by:

- age group;
- type of surgery;
- diclofenac dose, route, or timing;
- opioid agent, dose, or route;
- regional versus systemic opioid administration;
- rescue-analgesia definition; or
- postoperative observation duration.

A bubble chart was generated at `outputs/Q_6ejfPB7FK73s33bhF5qQ/bubble_chart.png`, but no moderator estimate or associated statistical test was supplied. It should not be interpreted as evidence of a moderator effect.

## Publication Bias

Publication bias and small-study effects could not be evaluated reliably. Funnel-plot asymmetry tests and regression-based tests are not informative with only two studies. No publication-bias statistic was supplied, and the absence of such a test must not be interpreted as evidence that publication bias is absent.

Selective outcome reporting is also a concern because only two effect sizes were available from seven studies recorded by the pipeline. Without protocols, registrations, reports, and explicit exclusion reasons, it is not possible to determine whether the prespecified binary outcome was unavailable, unreported, or excluded for methodological reasons in the remaining studies.

## Discussion

This random-effects synthesis of two studies involving 140 children did not demonstrate a statistically significant difference between perioperative diclofenac and opioid analgesia in the risk of receiving rescue or supplementary analgesic medication within the first 24 postoperative hours. The pooled RR was 0.6095751033407936, but its 95% confidence interval was wide (0.182 to 2.038), and the corresponding p value was 0.4215928038200204. The result therefore provides insufficient evidence to conclude that either strategy reduces rescue-analgesia requirements relative to the other.

The observed imprecision is clinically important. The lower confidence limit is compatible with a large reduction in rescue-analgesic use, whereas the upper limit is compatible with approximately a doubling of risk. The pooled point estimate alone should consequently not guide clinical practice.

Moderate estimated heterogeneity (I² = 52.3%; τ² = 0.456853) indicates potentially meaningful variation between studies, but the source and reliability of that variation cannot be established with k = 2. Differences in surgical context, drug delivery, opioid comparator, and rescue criteria are plausible explanations. These features are especially important in paediatric analgesia, where age, procedure, regional techniques, and institutional rescue thresholds can materially influence observed event rates.

There is also a material reporting inconsistency in the supplied results. The pooled analysis is explicitly designated as a native Risk Ratio analysis, while the listed study-level values are standardized Hedges’ g values, including one negative estimate that cannot represent an RR. In addition, the direction of event coding was not independently verifiable. This inconsistency prevents reconstruction of the synthesis from arm-level events and totals and limits confidence in direction-of-benefit statements. The supplied favourability designation of neither arm was therefore retained.

The findings should not be generalized to outcomes that were outside the review question. They do not establish equivalence in pain intensity, time to first rescue medication, total rescue dose, opioid consumption, adverse effects, recovery quality, or safety. A non-significant difference in rescue-medication incidence is also not evidence that the interventions are clinically equivalent or non-inferior.

Future trials should report randomized and analysed denominators and the number of children receiving any rescue analgesia at prespecified postoperative intervals, including the longest assessment through 24 hours. Trial reports should clearly distinguish the number of children treated from the number of doses administered. Prospective registration, standardised rescue criteria, transparent reporting of missing observations, and direct reporting of route-, dose-, and timing-specific comparisons would improve future synthesis.

## Data Quality & Validation Notes

Although no formal `validation_flags` object was supplied, the provided data reveal several validation concerns:

1. Seven studies were recorded in the pipeline, but only two effect sizes were available for pooling; reasons for non-inclusion of the other five studies were not reported.
2. The arm-level event counts and randomized or analysed totals required to verify the dichotomous outcome were unavailable.
3. The pooled analysis was labelled as a native Risk Ratio analysis, but the two supplied study-level effect records were labelled Hedges’ g and cannot serve as study-specific RRs.
4. Outcome-event coding could not be confirmed from the available data, so the supplied classification that the result favoured neither arm was retained.
5. Search, screening, risk-of-bias, and study-characteristic data were insufficient for full independent PRISMA verification.

## Limitations

This report has several important limitations:

- Only two studies and 140 participants contributed to the pooled estimate, resulting in low precision and unstable heterogeneity estimates.
- The search strategy, search dates, information sources, screening process, and exclusion reasons were unavailable.
- Study identifiers were generic, and no bibliographic details were supplied.
- Arm-level rescue-analgesia events and denominators were unavailable, preventing independent verification or recalculation of study-specific and pooled RRs.
- The supplied standardized study-level effects were inconsistent with the native binary measure used for pooling.
- The direction of event coding and therefore the direction of benefit could not be independently verified.
- Risk of bias could not be assessed.
- Clinical characteristics—including age, procedure, doses, administration routes, timing, rescue criteria, and follow-up duration—were unavailable.
- Moderator analyses, sensitivity analyses, influence analyses, prediction intervals, and credible publication-bias assessments were not feasible or not supplied.
- A non-significant pooled result cannot establish equivalence, non-inferiority, or absence of a clinically relevant effect.

## Conclusion

Among children undergoing surgery under general anaesthesia, the available meta-analysis did not show a statistically significant difference between perioperative diclofenac and opioid analgesia in the risk of receiving any postoperative rescue or supplementary analgesic within 24 hours. The random-effects pooled Risk Ratio was 0.6095751033407936 (95% CI 0.182 to 2.038; p = 0.4215928038200204), with moderate estimated heterogeneity (I² = 52.3%; τ² = 0.456853). The supplied favourability metadata classified the result as favouring neither intervention because event-direction coding was not confirmed.

The evidence is too sparse and imprecise to support a definitive comparative-effectiveness conclusion. Complete arm-level binary data, transparent study selection, verified outcome coding, detailed risk-of-bias assessment, and additional adequately powered trials are required.

## References

No bibliographic references for the included studies or review methods were supplied in the context data. Accordingly, references cannot be listed without inventing citation details.

## Effect Measure Summary

_This section is generated deterministically from the pipeline's own resolution output (see utils/effect_measures.py), not by the LLM writer above — it is the authoritative statement of which effect measure each outcome group was pooled on, and whether that was the group's own native scale or a Hedges' g/SMD fallback._

| Outcome group | k | Effect measure | Native pooling? | Pooled effect [95% CI] |
|---|---|---|---|---|
| receipt of postoperative rescue analgesia within 24 hours | 2 | Risk Ratio (RR) | Yes | 0.6096 [0.1823, 2.0385] |
