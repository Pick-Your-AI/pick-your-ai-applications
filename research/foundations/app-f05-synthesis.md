# APP-F05 evidence checklist

Use this checklist to decide whether application evidence supports a workflow
observation, a comparison for a stated user decision, or a suitability claim.
This checklist is a partial decision record for [issue #14](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/14).
Follow the [application contract](../../docs/APPLICATION_CONTRACT.md),
[research workflow](../../docs/RESEARCH_WORKFLOW.md), and
[review policy](../../docs/REVIEW_POLICY.md) when recording a result.

## Evidence and scope

- [ ] Identify the user decision, task, affected population and proposed use.
  Pin each claim to the exact app, product release or channel, plan and account
  entitlement, platform and version, region, locale, and observation date. Record
  relevant settings, dependencies and rollouts. Keep unknown conditions visible.
- [ ] Record each primary source's publisher, claim locator, and actual access
  date and outcome. Keep primary documentation, vendor capability or
  performance claims, independent measurements, and estimates distinct.
  Document assumptions for estimates.
- [ ] Apply the [feature-matrix states](../../docs/RESEARCH_METHOD.md#feature-matrix-states).
  Use **Exercised** for the conditions and result an actual run observed,
  **Documented** for an applicable statement checked in the vendor's own
  material, **Unsupported** for checked, explicit negative evidence in scope,
  and **Unknown** for silence, inconclusive results, or missing evidence. Record
  conflicting evidence and when an observation needs recheck. Independent
  verification requires its own evidence and receipt.

## Reproducible workflow evaluation

- [ ] Before a run, pin the protocol, input or fixture revisions, setup, steps,
  expected outputs, success criteria, measures and units, and planned
  repetitions. Document known limitations and include ordinary success, failure
  and recovery cases. Use approved access and benign, reproducible inputs.
  Record any variable service or model behavior that affects reproduction, and
  capture artifacts permitted for the intended use.
- [ ] Record run IDs, observation times, actual conditions and deviations,
  outputs, failures, trial counts, variability, and sanitized artifact locators.
  Link each conclusion to the relevant run. For independent verification, record
  the verifier and either a pinned protocol and reproduction receipt or the
  scoped independent source and claim locator for corroboration.
- [ ] Limit the conclusion to the end-user task that was observed. Treat
  results for an underlying model, runtime, benchmark harness or integration as
  separate evidence owned by the corresponding research workstream.

## Comparison and ranking

- [ ] Match task, expectation, workload, access conditions, time window, and
  measurement definitions across the compared apps. Pin each app's version,
  and explain known differences and uncertainty. Withhold a comparison when
  the differences could change the conclusion and their effect is unmeasured.
- [ ] Keep capability, account entitlement, measured quality, and price as
  separate dimensions. Compare prices only within evidenced billing, usage,
  currency and effective-date conditions.
- [ ] Define the eligible cohort and required criteria before scoring. Publish
  any weights, normalization, sample sizes, caveats, and how missing fields
  affect eligibility. Keep missing results Unknown. If a required dimension is
  missing, leave the affected option unranked for that decision. Show only
  evidence-matched dimensions with eligible source use in a narrower comparison.
- [ ] Scope any ordering to the user decision, matched evidence and stated
  preferences. Keep sponsorship and affiliate arrangements out of inclusion,
  field values, weights and ordering. Exclude marketing completeness from
  quality and security scores. Preserve evidence class, date, source and
  caveats beside each displayed claim and in any derivative or recommendation.

## Accessibility, language and platform

- [ ] Separate advertised accessibility or language support from observed use.
  Specify the app surface, task, OS/browser/device, input mode and assistive
  technology version. Record which checks were manual, automated, or observed
  with participants, along with the sample, conditions and observed barriers.
  Include relevant keyboard, screen-reader, caption and cognitive-access checks
  for the scoped workflow.
- [ ] Record UI locale, accepted input languages, output languages and observed
  quality, documentation language, and language support for accessibility
  features separately. Account for relevant plan, regional and low-connectivity
  or offline limits. Keep untested combinations Unknown and scope each finding
  to the exercised workflow and version.

## Consequential-use suitability

- [ ] Identify the proposed decision, jurisdiction, affected people and the
  app's role. Separate assistance, recommendations and actions with effects.
  Record the supplier's intended use and restrictions, scoped performance
  evidence, input sensitivity, foreseeable errors and consequences of relying
  on the result under those exact conditions.
- [ ] For any claim about permission, standards, or controls, record dated,
  authoritative evidence and scoped review. Identify interpretations awaiting
  review separately. Record who checks the output, who authorizes an action,
  and what evidence supports oversight, correction or escalation. Keep
  suitability pending while required domain, privacy, safety or authorization
  evidence is missing. Use directory entries to describe scoped evidence and
  limitations. Reserve professional advice, regulatory authorization and suitability
  decisions for the qualified, accountable parties.

## Review, use and receiving evidence

- [ ] Record the date, exact revision, non-author reviewer, scope and decision
  receipt. Record retrieval, research, display, caching, export and
  redistribution permissions for each affected source, field and intended use.
  Withhold fields whose permissions are missing or restricted. Record source
  checking, independent verification, research review, source-use eligibility
  and consumer delivery separately.
- [ ] In public Git, use original summaries, permitted public citations and
  sanitized artifact locators. Keep restricted material and private locators in
  approved access-controlled evidence locations. [Source-use rules](../../THIRD_PARTY_RIGHTS.md)
- [ ] When a proposed change affects a receiving owner, record the actual
  decision and its link, reviewer and authority, producer revision and any
  applicable consumer revision, date, scope and retained conditions. Consult the
  [handoff policy](../../docs/OWNERSHIP_HANDOFFS.md) and
  [parent closure criteria](../../docs/ADMISSION_POLICY.md#parent-closure-task-95)
  before closing the epic.

This checklist guides evidence decisions within the Applications repository.
[H08 and H18](../../planning/handoffs.json) provide evaluation context as
informational links.

## Worked examples

These fictional, offline cases illustrate the checklist decisions.

| Evidence in the case | Checklist disposition |
| --- | --- |
| A reviewer checks a vendor guide that describes a report-export step. No run receipt is available. | Documented for the guide's scope. Independent verification is pending. |
| A checked, dated plan guide explicitly excludes mobile import for one plan. The other plans lack evidence. | Unsupported for the named plan and surface. Other plans remain Unknown. |
| A scoped run completes a report export. The other app has only a run from a different entitlement and latency is a deciding criterion. | The first result is Exercised. Withhold the latency ordering until equivalent access conditions are evidenced. |
| Two scoped receipts support a comparison. Permission to display one required result is pending. | Withhold the affected field and any ordering that relies on it. |
| A keyboard walkthrough covers one browser and locale. A screen reader and an offline mobile path were outside the protocol. | Retain the scoped keyboard result. Screen reader and offline mobile outcomes remain Unknown. |
| An app can draft a schedule. The proposed use would automatically change a person's assignment, and authority and oversight have yet to be evidenced. | Keep the draft observation in scope. The proposed use's suitability is pending. |

## Acceptance for issue #14

At the 2026-12-12 readback of `main` (`9a1deaf3d2b14561979b129d72899b74f82024ed`),
all four native work packages were open. The
[earlier synthesis packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/70#issuecomment-6964026588)
records review and offline structural results for a local candidate on a
different base. Use the linked native work packages for current status, scoped
decisions and accepted revisions.

| Native work package | Evidence required for acceptance |
| --- | --- |
| [#80 — workflow evaluation](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/80) | Accepted protocol and evidence specification, plus actual scoped run artifacts for any exercised claim. |
| [#81 — comparison and ranking](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/81) | Accepted eligibility and caveat methods, plus comparable evidence and applicable decisions for any proposed comparison. |
| [#82 — accessibility, language and platform](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/82) | Accepted assessment method and actual scoped accessibility, language or platform evidence for any observed claim. |
| [#83 — consequential use](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/83) | Accepted limits and presentation criteria, plus authoritative evidence and applicable decisions for any specific use. |

Synthesize accepted child outcomes, preserved evidence rules and limitations
in this record. Link the exact child revisions, their review decisions and any
reviewed scope dispositions. Record the required receiving decisions, obtain
a non-author review of the exact parent revision, and merge the reviewed
synthesis before closing issue #14.
