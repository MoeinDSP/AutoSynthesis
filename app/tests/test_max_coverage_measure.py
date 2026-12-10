"""agents/meta_analysis_agent.py::_prefer_max_coverage_ratio -- a ratio-measure outcome group is pooled on the
ratio measure that can be computed for the MOST rows. Regression case from the CD008986 end-to-end audit: three
papers reported a hazard ratio for mortality, the other eleven only death counts, and the group was pooled as HR
on 3 of 14 studies although a risk ratio was computable for 13. Uses the real metafor escalc path."""

import pipeline_graph  # noqa: F401  (agents import it back)
from agents.meta_analysis_agent import _resolve_and_populate_native
from models import EffectMeasure, EffectSizeRecord, MetaAnalysisPlan


def _plan(**kwargs):
    d = dict(research_question="q", treatment_label="t", control_label="c", outcome_description="o",
             positive_direction="p", search_queries=[], inclusion_criteria=[], exclusion_criteria=[],
             moderators_to_extract=[])
    d.update(kwargs)
    return MetaAnalysisPlan(**d)


def _es(i, counts=None, hr=None, reported=None):
    inp = {}
    if counts:
        inp.update(events_treatment=counts[0], n_treatment=counts[1], events_control=counts[2], n_control=counts[3])
    if hr:
        inp.update(reported_ratio=hr[0], reported_ratio_ci_lower=hr[1], reported_ratio_ci_upper=hr[2],
                   reported_ratio_measure="HR")
    return EffectSizeRecord(study_id=f"s{i}", report_id="mortality", cohens_d=0.1, hedges_g=0.1, variance=0.02,
                            se=0.14, ci_lower=-0.2, ci_upper=0.4, n_total=200, computation_method="counts",
                            outcome_name="mortality", reported_effect_measure=reported, raw_measure_inputs=inp)


def _group():
    # 2 rows report an HR AND give counts, 1 reports an HR only, 4 give counts only
    return ([_es(0, counts=(42, 493, 50, 498), hr=(0.84, 0.53, 1.32), reported="hazard ratio"),
             _es(1, counts=(234, 922, 227, 892), hr=(0.98, 0.81, 1.18), reported="hazard ratio"),
             _es(2, hr=(0.66, 0.48, 0.90), reported="hazard ratio")]
            + [_es(3 + k, counts=c) for k, c in enumerate([(25, 187, 35, 182), (11, 200, 16, 200),
                                                           (44, 212, 34, 217), (10, 75, 17, 121)])])


def test_switches_to_the_ratio_measure_computable_for_most_rows():
    measure, scale, source, conflict, usable = _resolve_and_populate_native("mortality", _group(), _plan())
    assert scale == EffectMeasure.RR and source == "max_coverage"
    assert len(usable) == 6 and "s2" not in {e.study_id for e in usable}      # the HR-only row is the one left out
    assert "HR" in conflict and "6/7" in conflict


def test_explicit_user_request_is_never_overridden():
    _, scale, source, _, usable = _resolve_and_populate_native("mortality", _group(),
                                                                _plan(target_effect_measure=EffectMeasure.HR))
    assert scale == EffectMeasure.HR and source == "explicit_user_request" and len(usable) == 3


def test_measure_kept_when_it_already_covers_the_most_rows():
    rows = [_es(i, hr=(0.8 + i / 100, 0.6, 1.1), reported="hazard ratio") for i in range(4)] + \
           [_es(9, counts=(10, 100, 12, 100))]
    _, scale, source, _, usable = _resolve_and_populate_native("mortality", rows, _plan())
    assert scale == EffectMeasure.HR and source == "explicit_paper_reported" and len(usable) == 4
