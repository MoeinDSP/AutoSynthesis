# Fibrin-Based Haemostatic Agents and Perioperative Mortality After Liver Resection: A Systematic Review and Random-Effects Meta-Analysis

## Abstract

**Background:** Fibrin-based haemostatic agents are used to control bleeding from the hepatic resection surface, but their effect on perioperative mortality relative to active non-fibrin haemostatic strategies is uncertain.

**Objective:** To evaluate all-cause perioperative mortality among adults undergoing liver resection who received a fibrin-based haemostatic agent compared with an active non-fibrin haemostatic agent or standard surgical haemostasis, excluding no-agent controls.

**Methods:** The supplied evidence pipeline contained 10 studies, of which three contributed mortality effect sizes. These three studies included 279 participants. The prespecified effect measure was the un-reversed risk ratio (RR), for which RR < 1 favors fibrin treatment and RR > 1 favors the comparator. Risk ratios were pooled using a random-effects model with restricted maximum likelihood (REML). Statistical heterogeneity was assessed using Cochran’s Q, I², and τ². Small-study effects were explored using Egger’s test and trim-and-fill, recognizing that these analyses are unreliable with only three studies.

**Results:** Across three studies (279 participants), the pooled Risk Ratio (RR) for all-cause perioperative mortality was 1.8711702969989426 (95% CI 0.434–8.061; p = 0.40044804994357713). Under the requested un-reversed convention, the point estimate numerically indicated more deaths with fibrin-based treatment, but the supplied favorability classification was **“neither (essentially a tie, or a ratio measure where favourability depends on which event was counted)”**; the confidence interval was very wide and included both substantial benefit and substantial harm. Heterogeneity was not detected (Q = 0.316, p = 0.8539; I² = 0.0%; τ² = 0.0). Egger’s intercept was 0.4538 (p = 0.9005), and trim-and-fill imputed no studies (k₀ = 0). The pipeline classified publication-bias risk as low.

**Conclusions:** The available evidence does not show a statistically detectable difference in all-cause perioperative mortality between fibrin-based haemostatic agents and active non-fibrin or standard surgical haemostasis after liver resection. The estimate is highly imprecise, and absence of detected heterogeneity or funnel-plot asymmetry should not be interpreted as proof of equivalence, homogeneity, or absence of reporting bias. Additional adequately powered trials with explicit, consistently timed all-cause mortality reporting are required.

## Introduction

Liver resection carries risks of substantial intraoperative bleeding and postoperative complications. Fibrin sealants, fibrin glues, fibrin patches, and fibrin-coated collagen products are intended to promote local clot formation at the hepatic transection surface. Active comparators include non-fibrin topical agents and operative techniques such as oxidised cellulose, collagen sponges, argon beam coagulation, electrocautery, and standard surgical haemostasis. Although these interventions are primarily used to obtain local haemostasis, all-cause perioperative mortality is the most clinically consequential safety outcome.

This systematic review and meta-analysis addressed the following question: among adults undergoing hepatic resection, what is the effect of a fibrin-based haemostatic agent, compared with an active non-fibrin haemostatic agent or standard surgical haemostasis, on all-cause perioperative mortality?

The eligible outcome was death from any cause during the index hospital admission or within approximately 30–90 days after resection, according to each trial’s definition. The intended denominator was the number randomised in each arm; a safety or treated population could be used only when an intention-to-treat denominator was unavailable and should be flagged. Trials reporting zero deaths were eligible when mortality was explicitly reported. Treatment-related mortality alone, mortality at one year or later, and non-mortality outcomes were outside the scope of this analysis.

## Search and Screening

The supplied pipeline summary identified 10 studies and three extractable effect sizes for the mortality analysis. Thus, three studies contributed to the quantitative synthesis and seven did not contribute an eligible mortality estimate. The supplied data did not provide database names, search dates, search strings, language restrictions, deduplication counts, title/abstract screening counts, full-text exclusion reasons, or a PRISMA flow diagram. Consequently, those details cannot be reconstructed without speculation.

Eligibility required:

- adults undergoing liver resection;
- a fibrin-based haemostatic agent in the intervention arm;
- an active non-fibrin haemostatic agent, haemostatic technique, or standard surgical haemostasis in the control arm;
- no no-agent control comparison;
- explicit reporting of all-cause perioperative mortality; and
- a follow-up window corresponding to in-hospital or approximately 30–90-day mortality.

Trials that did not report mortality were not eligible for the mortality meta-analysis. No blood loss, time to haemostasis, transfusion, bile leak, reoperation, infection, or other outcome was extracted or pooled in this report.

## Included Studies

Three study entries—`study_1_R1`, `study_2_R2`, and `study_4_R4`—contributed to the pooled analysis, with a total sample size of 279 participants. Their reported total sample sizes were 50, 127, and 102, respectively.

The context did not provide trial names, countries, recruitment periods, operative indications, intervention brands, comparator details, arm-level sample sizes, arm-level death counts, mortality time points, or definitions of perioperative mortality. It also did not indicate whether each denominator was intention-to-treat, safety, or treated population. Compliance with the intended intention-to-treat approach therefore cannot be verified, and any denominator deviations cannot be identified at the individual-study level.

The context likewise contained no study-level risk-of-bias assessments. Randomisation methods, allocation concealment, blinding, missing outcome data, selective reporting, and other potential biases could not be evaluated from the supplied results.

## Effect Sizes

The prespecified and natively pooled effect measure was the **Risk Ratio (RR)**. It was not reversed:

- RR < 1 indicates fewer deaths with the fibrin-based agent and favors fibrin treatment;
- RR > 1 indicates more deaths with the fibrin-based agent and favors the active non-fibrin comparator; and
- RR = 1 indicates no difference in mortality risk.

The pooled estimate was generated natively as an RR (`native_pooling_used: true`) rather than as a standardized fallback. The supplied study-level output also listed auxiliary entries under the field name `hedges_g`: 0.326022 (95% CI −0.255 to 0.907; n = 50), 0.593144 (95% CI 0.238 to 0.949; n = 127), and 0.02189 (95% CI −0.366 to 0.410; n = 102). These standardized values are not on the RR scale and cannot be reconciled with the prespecified binary mortality effect without arm-level death counts and denominators. They are therefore not interpreted as study-specific mortality RRs and were not substituted for the confirmed native-scale pooled Risk Ratio (RR).

A forest plot of the analysis is available at `outputs/xnNvQEVO4LtVOniYgGLwRw/forest_plot.png`. The effect distribution is shown at `outputs/xnNvQEVO4LtVOniYgGLwRw/effect_distribution.png`, and the cumulative analysis is shown at `outputs/xnNvQEVO4LtVOniYgGLwRw/cumulative_plot.png`. Because the study ordering used in the cumulative plot was not supplied, no temporal or ordering-dependent inference is made from it.

## Meta-Analytic Result

A random-effects model fitted using restricted maximum likelihood (REML) combined three studies and 279 participants. The pooled **Risk Ratio (RR)** was **1.8711702969989426** (95% CI **0.434–8.061**; p = **0.40044804994357713**).

The result was not statistically significant. Under the explicitly requested un-reversed RR convention, the point estimate numerically corresponds to a higher mortality risk in the fibrin-based group. However, the pipeline’s supplied `favors` classification was **“neither (essentially a tie, or a ratio measure where favourability depends on which event was counted)”**, and that classification is retained here. Most importantly, the confidence interval crossed the null value of 1 and was extremely wide: it remained compatible with a substantial reduction in mortality as well as a substantial increase. The evidence therefore does not establish either benefit or harm and should not be interpreted as demonstrating equivalence.

The forest plot can be found at `outputs/xnNvQEVO4LtVOniYgGLwRw/forest_plot.png`.

## Heterogeneity

No statistical heterogeneity was detected:

- Cochran’s Q = **0.316**;
- Q-test p = **0.8539**;
- I² = **0.0%**; and
- τ² = **0.0**.

These values indicate that the model did not identify between-study variability beyond sampling error. Nevertheless, only three studies were available, giving heterogeneity tests little power. An I² of 0.0% does not prove that the trials were clinically or methodologically homogeneous, particularly because intervention products, control methods, surgical indications, mortality definitions, and follow-up windows were not reported in the supplied context.

A graphical heterogeneity summary is available at `outputs/xnNvQEVO4LtVOniYgGLwRw/heterogeneity_summary.png`.

## Moderators

No moderator variables or subgroup analyses were supplied. Accordingly, no meta-regression or stratified analysis could assess whether mortality effects differed by:

- type of fibrin product;
- active comparator type;
- malignant versus benign indication;
- major versus minor hepatectomy;
- open versus minimally invasive surgery;
- cirrhosis or baseline liver function;
- mortality follow-up window; or
- trial risk of bias.

A bubble chart was generated at `outputs/xnNvQEVO4LtVOniYgGLwRw/bubble_chart.png`. In the absence of a specified moderator and corresponding coefficient, it cannot support a moderator-effect conclusion and is cited only as a pipeline-generated visualization.

## Publication Bias

Egger’s test produced an intercept of **0.4538** with p = **0.9005**. The trim-and-fill procedure estimated **k₀ = 0** missing studies. The supplied trim-and-fill output also reported a value of **0.3193** under the field `trim_fill_g`; because this is not labelled as a Risk Ratio (RR) and is inconsistent with the confirmed native RR scale, it is not interpreted as an adjusted pooled mortality RR.

The pipeline classified the risk of publication bias as **low**, and its interpretation stated that there was no evidence of publication bias. These results should be treated cautiously. With only three contributing studies, Egger’s test is severely underpowered and funnel-plot-based procedures cannot reliably distinguish publication bias from chance or other small-study effects. Therefore, the findings mean that asymmetry was not detected; they do not definitively exclude selective publication or selective mortality reporting.

## Discussion

### Principal findings

This meta-analysis found no statistically detectable difference in all-cause perioperative mortality between fibrin-based haemostatic agents and active non-fibrin agents or standard surgical haemostasis after liver resection. The random-effects pooled Risk Ratio (RR) was 1.8711702969989426, but its 95% confidence interval ranged from 0.434 to 8.061. The estimate was therefore too imprecise to determine whether fibrin treatment reduces mortality, has little effect, or increases mortality.

The absence of detected heterogeneity does not materially strengthen confidence in the result. With only three studies and a total of 279 participants, rare-event mortality data are likely to provide limited information. Moreover, unknown differences in operative complexity, indication for resection, baseline liver reserve, haemostatic products, comparator techniques, co-interventions, and outcome timing could be clinically important even when I² is 0.0%.

### Clinical interpretation

The mortality evidence alone does not support choosing fibrin-based treatment over active non-fibrin haemostasis, nor does it establish that fibrin products are harmful. The point estimate is numerically above 1 under the un-reversed convention, but the confidence interval includes potentially important effects in both directions. Decisions regarding local haemostatic strategy should therefore not be based on a claimed mortality advantage from this analysis.

This conclusion is intentionally restricted to all-cause perioperative mortality. No inference is made about blood loss, speed of haemostasis, transfusion, bile leak, reoperation, infection, or other efficacy or safety outcomes because those outcomes were explicitly outside the requested analysis.

### Strength and certainty of evidence

The analysis used the requested native Risk Ratio (RR), a random-effects REML model, and included three studies with 279 participants. However, the extremely wide confidence interval constitutes serious imprecision. The lack of study-level risk-of-bias information and incomplete reporting of trial characteristics further reduce interpretability. A formal GRADE assessment was not supplied and cannot be completed reliably from aggregate meta-analytic output alone; nonetheless, the available information does not justify high certainty in the mortality estimate.

## Data Quality & Validation Notes

Although no formal `validation_flags` object was supplied, several verifiable data limitations require explicit notice:

1. The pipeline summary listed 10 studies but only three mortality effect sizes. Reasons why the other seven studies did not contribute were not supplied.
2. Arm-level death counts and denominators were unavailable, preventing independent reconstruction of the study-specific RRs, confirmation of zero-event handling, and verification of intention-to-treat denominators.
3. The study-level output was labelled `hedges_g`, while the confirmed native pooled effect was a Risk Ratio (RR). Those standardized entries were not treated as mortality RRs.
4. The trim-and-fill value was reported under `trim_fill_g` rather than on a confirmed RR scale and was therefore not interpreted as an adjusted pooled RR.
5. Mortality definitions and follow-up windows were not reported by study, so consistency with the intended in-hospital or approximately 30–90-day outcome could not be independently checked.
6. No primary-study citations or report-linkage information were available, preventing assessment of duplicate reports or overlapping participant cohorts.

## Limitations

This report has several important limitations:

- Only three studies and 279 participants contributed to the mortality synthesis.
- The pooled estimate was highly imprecise, with a 95% CI from 0.434 to 8.061.
- Arm-level mortality events and denominators were not supplied.
- It was not possible to verify use of intention-to-treat populations or flag study-specific deviations to treated or safety populations.
- Handling of studies with zero deaths in one or both arms was not described.
- The exact mortality time point and definition for each study were unavailable.
- Trial and participant characteristics, intervention formulations, comparator details, and surgical contexts were not provided.
- Study-level risk of bias could not be assessed.
- Search methods and full screening-flow details were absent, limiting reproducibility and preventing a complete PRISMA flow account.
- Publication-bias analyses with k = 3 have minimal power and should not be considered definitive.
- No moderator analysis was possible.
- The mismatch between the auxiliary standardized study-level fields and the native RR meta-analysis could not be resolved without source data.

## Conclusion

Across three studies comprising 279 participants, fibrin-based haemostatic agents were not associated with a statistically detectable difference in all-cause perioperative mortality compared with active non-fibrin haemostatic agents or standard surgical haemostasis after liver resection. The pooled Risk Ratio (RR) was **1.8711702969989426** (95% CI **0.434–8.061**; p = **0.40044804994357713**), with no detected statistical heterogeneity (I² = **0.0%**, τ² = **0.0**). The wide confidence interval precludes conclusions of benefit, harm, or equivalence. Larger, methodologically rigorous trials should report explicit arm-level all-cause mortality using consistent in-hospital and 30- or 90-day definitions and intention-to-treat denominators.

## References

1. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*. 2021;372:n71. doi:10.1136/bmj.n71.
2. Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, Welch VA, eds. *Cochrane Handbook for Systematic Reviews of Interventions*. Version 6.4. Cochrane; 2023.
3. Primary trial citations were not included in the supplied context. The contributing reports were identifiable only by the pipeline labels `study_1_R1`, `study_2_R2`, and `study_4_R4`; full bibliographic references should be inserted from the source review database before publication.

## Effect Measure Summary

_This section is generated deterministically from the pipeline's own resolution output (see utils/effect_measures.py), not by the LLM writer above — it is the authoritative statement of which effect measure each outcome group was pooled on, and whether that was the group's own native scale or a Hedges' g/SMD fallback._

| Outcome group | k | Effect measure | Native pooling? | Pooled effect [95% CI] |
|---|---|---|---|---|
| perioperative mortality | 3 | Risk Ratio (RR) | Yes | 1.8712 [0.4343, 8.0614] |
