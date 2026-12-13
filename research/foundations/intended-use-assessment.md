# APP-F03.01.T02 — Intended-use assessment

This partial proposal uses fictional materials, terms and reviewer receipts for
`app:synthetic-intended-use-assessment`, release `3.2.0`, stable channel, team
plan, web, US, `en-US`, as of `2026-10-24`. All source access and review dates
are illustrative. Actual source access, product verification and release evidence
are pending. The example follows the material-by-use questions in CompleteDotTech's
decision docket. [Applications #105](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/105) · [Earlier decision docket](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/105#issuecomment-7071692783) · [Synthetic fixture](../../tests/fixtures/intended_use_assessment.json)

## Decisions by material and operation

Each decision applies to the named source, material revision, field and use within
that scope. **Allowed** carries the recorded conditions. **Denied** records an
explicit exclusion under the fictional terms. **Unclear** records an unresolved
interpretation. **Unknown** records a pending question or a missing decision.
Both unresolved states withhold the requested use. [Application contract](../../docs/APPLICATION_CONTRACT.md)

| Material, source and field | Manual retrieval | Automated retrieval | Internal research | Public repository |
| --- | --- | --- | --- | --- |
| Guide name `guide-name` · `source:guide` `guide-r3` · `identity.name` | Allowed | Unknown | Allowed | Unknown (#60) |
| Guide capability `guide-capability` · `source:guide` `guide-r3` · `capability.document_summary` | Unknown | Unknown | Unknown | Unknown |
| Listing name `listing-name` · `source:listing` `listing-r2` · `identity.name` | Unknown | Unknown | Unknown | Unknown |
| Listing screenshot `listing-screenshot` · `source:listing` `listing-r2` · `assets.screenshot` | Unknown | Unknown | Unknown | Unknown |
| Benchmark result `benchmark-result` · `source:benchmark` `benchmark-r4` · `benchmark.summary_latency` | Unknown | Unknown | Allowed | Unknown |

| Material | Display | Cache | Export | API | Commercial | Redistribution |
| --- | --- | --- | --- | --- | --- | --- |
| Guide name | Allowed | Allowed through `2026-10-24` | Unknown (#60) | Denied | Unknown | Unknown |
| Guide capability | Unknown (#41) | Unknown | Unknown | Unknown | Unknown | Unknown |
| Listing name | Unclear (#60) | Unknown | Denied | Unknown | Unknown | Unknown |
| Listing screenshot | Denied | Unknown | Unknown | Unknown | Unknown | Denied |
| Benchmark result | Unknown | Unknown | Unknown | Unknown | Unknown (#41 and #60) | Unknown |

Display of the guide name alone has a fictional decision. A name claim using both
the guide and listing stays withheld until both sources have applicable display
decisions. The guide's capability needs its own evidence and use decision. The
screenshot and benchmark have their own decisions. A listing claim still needs
review of its evidence, and a verified benchmark needs its own verification
receipt.

The guide name's display decision carries Example Guide credit with its source
locator, a publisher-authored notice, a retained correction record and a direction
to stop the affected display on withdrawal. Its cache decision carries its own
conditions, including removal after 24 hours or at decision expiry, whichever
comes first. The screenshot and benchmark stay in the assessment as material
locators without an asset copy or measured value. Withdrawal applies to the
affected material and use. Public repository publication has its own decision
because a repository can be cloned. [Research workflow](../../docs/RESEARCH_WORKFLOW.md)

## Review and verification

Use Research #41 for shared evidence and freshness questions, such as which
capability evidence or benchmark run applies to the scoped release. Use Research
#60 for shared rights questions, such as onward use of the guide or listing text
and commercial use of a benchmark result. These closed issues are policy
references. Each unresolved application-specific question needs its own scoped
decision. [Research #41](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/41) · [Research #60](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/60)

Record the actual material and source revision, access date, authority, applicable
terms and exact field and use. The independent review receipt needs the reviewed
revision, reviewer, date, disposition, scope and retained conditions. Actual rights
and any receiving-owner and release receipts remain pending. [Review policy](../../docs/REVIEW_POLICY.md)

The offline test exercises the structural example. The application metadata
validator recognizes `display`, `cache`, `export`, `api` and `commercial`.
Retrieval, internal research, public repository use and redistribution therefore
have separate assessment entries. [Application contract](../../docs/APPLICATION_CONTRACT.md)

```sh
python3 -m unittest discover -s tests -p 'test_intended_use_assessment.py' -v
```
