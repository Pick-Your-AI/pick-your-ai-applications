"""Exercise the bounded assessment rubric with synthetic observations.

These cases build on CompleteDotTech's route accounting and sampling proposals
for APP-F05.03.T02. No product, assistive tool, or participant is exercised.
https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/125#issuecomment-7123898652
https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/125#issuecomment-7145202678
"""

from typing import NamedTuple
import unittest


class RouteResult(NamedTuple):
    outcome: str
    steps: dict[str, str]
    reason: str | None


def assess_route(mandatory_steps, observed_steps, *, readiness, completion_observed=False,
                 stop=None, readiness_recheck=None):
    """Classify one synthetic attempt against its predeclared route."""
    if readiness != "passed":
        reason = "environment" if readiness == "failed" else "readiness untested"
        return RouteResult("not run", dict.fromkeys(mandatory_steps, "untested"), reason)

    steps = {step: observed_steps.get(step, "untested") for step in mandatory_steps}
    if stop == "suspected environment failure":
        stop = "environment" if readiness_recheck == "failed" else "unresolved"

    if all(outcome == "untested" for outcome in steps.values()):
        return RouteResult("not run", steps, stop or "no task steps observed")
    if stop is not None:
        return RouteResult("blocked", steps, stop)
    if any(outcome != "succeeded" for outcome in steps.values()):
        return RouteResult("partial", steps, "mandatory steps incomplete")
    if not completion_observed:
        return RouteResult("partial", steps, "completion predicate unobserved")
    return RouteResult("completed", steps, None)


class PlannedAttempt(NamedTuple):
    environment: str
    protocol_revision: str
    route: str
    attempt: int
    fixture_revision: str


def account_for_attempts(plan, results):
    """Retain each planned attempt slot and count within its fixed conditions."""
    recorded = {}
    totals = {}
    missing = RouteResult("Unknown", {}, "missing record")
    for attempt in plan:
        result = results.get(attempt, missing)
        recorded[attempt] = result
        scope = (attempt.environment, attempt.protocol_revision)
        counts = totals.setdefault(scope, {"planned": 0, "attempted": 0, "completed": 0})
        counts["planned"] += 1
        counts["attempted"] += result.outcome in ("partial", "blocked", "completed")
        counts["completed"] += result.outcome == "completed"
    return recorded, totals


class RuleTrace(NamedTuple):
    target: str
    rule: str
    criterion: str
    mapping: str
    applicable: bool | None
    observation: str | None = None


def assess_sample(inventory, inspected_states, traces, criterion_findings):
    """Keep planned states, rule traces, and target-specific criteria visible."""
    omitted = tuple(state for state in inventory if state not in inspected_states)
    rule_results = {}
    criteria = {}
    for trace in traces:
        inspected = trace.target in inspected_states
        if not inspected:
            outcome = "untested"
        elif trace.applicable is None:
            outcome = "uncertain applicability"
        elif not trace.applicable:
            outcome = "inapplicable"
        else:
            outcome = trace.observation or "untested"
        rule_results[trace.target, trace.rule, trace.mapping] = outcome

        criterion = (trace.target, trace.criterion)
        criteria[criterion] = criterion_findings.get(criterion, "Unknown") if inspected else "Unknown"

    return {
        "omitted_states": omitted,
        "rule_results": rule_results,
        "criterion_findings": criteria,
        "whole_product_conformance": "Unknown",
    }


class BoundedRouteTests(unittest.TestCase):
    steps = ("open", "correct", "preview")

    def test_failed_readiness_control_leaves_task_untested(self):
        result = assess_route(self.steps, {}, readiness="failed")

        self.assertEqual(RouteResult("not run", dict.fromkeys(self.steps, "untested"),
                                     "environment"), result)

    def test_recheck_does_not_turn_suspected_environment_failure_into_product_barrier(self):
        observed = {"open": "succeeded", "correct": "inconclusive"}
        for recheck, reason in (("failed", "environment"), ("passed", "unresolved"),
                                ("untested", "unresolved")):
            with self.subTest(recheck=recheck):
                result = assess_route(self.steps, observed, readiness="passed",
                                      stop="suspected environment failure", readiness_recheck=recheck)

                self.assertEqual(RouteResult("blocked", {**observed, "preview": "untested"},
                                             reason), result)

    def test_authorization_stop_leaves_final_step_untested(self):
        observed = {"open": "succeeded", "correct": "succeeded"}
        result = assess_route(("open", "correct", "send"), observed, readiness="passed",
                              stop="authorization")

        self.assertEqual(RouteResult("blocked", {**observed, "send": "untested"},
                                     "authorization"), result)

    def test_alternate_success_does_not_replace_planned_route_failure(self):
        primary = PlannedAttempt("synthetic-desktop", "protocol-1", "keyboard", 1, "fixture-1")
        alternate = primary._replace(route="alternate")
        blocked = assess_route(self.steps, {"open": "failed"}, readiness="passed",
                               stop="product barrier")
        passed = assess_route(self.steps, dict.fromkeys(self.steps, "succeeded"),
                              readiness="passed", completion_observed=True)
        recorded, totals = account_for_attempts(
            (primary, alternate), {primary: blocked, alternate: passed}
        )

        self.assertEqual(("blocked", "product barrier"),
                         (recorded[primary].outcome, recorded[primary].reason))
        self.assertEqual("completed", recorded[alternate].outcome)
        self.assertEqual({("synthetic-desktop", "protocol-1"):
                          {"planned": 2, "attempted": 2, "completed": 1}}, totals)

    def test_generation_retries_keep_both_failures_and_success(self):
        first = PlannedAttempt("synthetic-desktop", "protocol-1", "generate", 1, "fixture-1")
        second = first._replace(attempt=2)
        third = first._replace(attempt=3)
        failed_steps = {"open": "succeeded", "generate": "failed"}
        passed_steps = {**failed_steps, "generate": "succeeded"}
        required = ("open", "generate")
        failed = assess_route(required, failed_steps, readiness="passed")
        passed = assess_route(required, passed_steps, readiness="passed", completion_observed=True)
        recorded, totals = account_for_attempts(
            (first, second, third), {first: failed, second: failed, third: passed}
        )

        self.assertEqual([(first, "partial"), (second, "partial"), (third, "completed")],
                         [(attempt, result.outcome) for attempt, result in recorded.items()])
        self.assertEqual(["failed", "failed", "succeeded"],
                         [result.steps["generate"] for result in recorded.values()])
        self.assertEqual({("synthetic-desktop", "protocol-1"):
                          {"planned": 3, "attempted": 3, "completed": 1}}, totals)

    def test_completion_needs_all_mandatory_steps_and_observed_predicate(self):
        successful_steps = dict.fromkeys(self.steps, "succeeded")
        cases = (
            (successful_steps, False, "completion predicate unobserved"),
            ({**successful_steps, "correct": "failed"}, True, "mandatory steps incomplete"),
        )
        for steps, predicate, reason in cases:
            with self.subTest(steps=steps, predicate=predicate):
                result = assess_route(self.steps, steps, readiness="passed",
                                      completion_observed=predicate)

                self.assertEqual(RouteResult("partial", steps, reason), result)

    def test_changed_environment_keeps_previous_revision_and_unrun_slots(self):
        desktop = PlannedAttempt("synthetic-desktop", "protocol-1", "keyboard", 1, "fixture-1")
        unrun = desktop._replace(attempt=2)
        missing = desktop._replace(attempt=3)
        mobile = desktop._replace(environment="synthetic-mobile", protocol_revision="protocol-2",
                                  fixture_revision="fixture-2")
        partial = assess_route(self.steps, {"open": "succeeded"}, readiness="passed")
        stopped = assess_route(self.steps, {}, readiness="passed", stop="attempt limit")
        passed = assess_route(self.steps, dict.fromkeys(self.steps, "succeeded"),
                              readiness="passed", completion_observed=True)
        recorded, totals = account_for_attempts(
            (desktop, unrun, missing, mobile), {desktop: partial, unrun: stopped, mobile: passed}
        )

        self.assertEqual({desktop: "partial", unrun: "not run", missing: "Unknown", mobile: "completed"},
                         {attempt: result.outcome for attempt, result in recorded.items()})
        self.assertEqual("attempt limit", recorded[unrun].reason)
        self.assertEqual("missing record", recorded[missing].reason)
        self.assertEqual({
            ("synthetic-desktop", "protocol-1"): {"planned": 3, "attempted": 1, "completed": 0},
            ("synthetic-mobile", "protocol-2"): {"planned": 1, "attempted": 1, "completed": 1},
        }, totals)

    def test_time_limit_preserves_inconclusive_step_and_untested_remainder(self):
        observed = {"open": "succeeded", "correct": "inconclusive"}
        result = assess_route(self.steps, observed, readiness="passed", stop="time limit")

        self.assertEqual(RouteResult("blocked", {**observed, "preview": "untested"},
                                     "time limit"), result)


class BoundedSampleTests(unittest.TestCase):
    def test_omitted_critical_state_remains_in_the_planned_sample(self):
        trace = RuleTrace("start", "synthetic-label", "criterion-a", "primary", True, "passed")
        omitted = RuleTrace("error-recovery", "synthetic-error", "criterion-b", "primary", None)
        result = assess_sample(("start", "error-recovery"), {"start"}, (trace, omitted), {})

        self.assertEqual(("error-recovery",), result["omitted_states"])
        self.assertEqual({
            ("start", "synthetic-label", "primary"): "passed",
            ("error-recovery", "synthetic-error", "primary"): "untested",
        }, result["rule_results"])
        self.assertEqual("Unknown", result["criterion_findings"]["error-recovery", "criterion-b"])
        self.assertEqual("Unknown", result["whole_product_conformance"])

    def test_rule_pass_needs_same_target_criterion_evidence_to_resolve_unknown(self):
        trace = RuleTrace("dialog", "synthetic-focus", "criterion-a", "primary", True, "passed")
        key = ("dialog", "criterion-a")
        other_target = {("main", "criterion-a"): "satisfied"}
        unassessed = assess_sample(("dialog",), {"dialog"}, (trace,), other_target)
        assessed = assess_sample(("dialog",), {"dialog"}, (trace,), {key: "satisfied"})

        self.assertEqual("passed", unassessed["rule_results"]["dialog", "synthetic-focus", "primary"])
        self.assertEqual({key: "Unknown"}, unassessed["criterion_findings"])
        self.assertEqual({key: "satisfied"}, assessed["criterion_findings"])
        self.assertEqual((), assessed["omitted_states"])
        self.assertEqual("Unknown", assessed["whole_product_conformance"])

    def test_inapplicable_uncertain_and_untested_are_distinct_rule_outcomes(self):
        traces = (
            RuleTrace("missing-control", "synthetic-rule", "criterion-a", "primary", False),
            RuleTrace("unresolved-control", "synthetic-rule", "criterion-a", "primary", None),
            RuleTrace("pending-check", "synthetic-rule", "criterion-a", "primary", True),
        )
        states = tuple(trace.target for trace in traces)
        result = assess_sample(states, set(states), traces, {})

        self.assertEqual({
            ("missing-control", "synthetic-rule", "primary"): "inapplicable",
            ("unresolved-control", "synthetic-rule", "primary"): "uncertain applicability",
            ("pending-check", "synthetic-rule", "primary"): "untested",
        }, result["rule_results"])

    def test_secondary_rule_failure_does_not_set_criterion_outcome(self):
        trace = RuleTrace("dialog", "synthetic-error", "criterion-b", "secondary", True, "failed")
        result = assess_sample(("dialog",), {"dialog"}, (trace,), {})

        self.assertEqual({("dialog", "synthetic-error", "secondary"): "failed"}, result["rule_results"])
        self.assertEqual({("dialog", "criterion-b"): "Unknown"}, result["criterion_findings"])
