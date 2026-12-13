# APP-F04 coverage, discovery and maintenance

Bound breadth to documented survey frames. Report freshness for the exact claims
and versions checked. The total population of AI applications remains Unknown.

Readback of [#13][epic] on 2026-12-12 against [base 9a1deaf][base]. This revisits
the [November 17 prepared synthesis][prepared] using records present on the
default branch. The four native work packages remain open.

| Work package | Evidence at the readback | Remaining acceptance |
| --- | --- | --- |
| [#76][coverage] Coverage denominators | [Coverage method], delivered with [#160][membership], and date bounds from [#191][dates]. Native tasks #112 and #113 are closed. | Accept the package synthesis and reconcile each dated snapshot to actual members. |
| [#77][discovery] Discovery and deduplication | [Discovery playbook] and [discovery log] from [#157][playbook]. Native tasks #114 and #115 are closed. | Accept the package synthesis and retain actual frames, open identity decisions and sampling blind spots. |
| [#78][maintenance] Freshness, retirement and corrections | [Research workflow] and [admission policy] describe rechecks, withdrawals and preservation of history. The [maintenance specification packet][maintenance-packet] remains proposed. | Review and integrate the scoped method, event schema and correction template. Native tasks #116 and #117 remain open. |
| [#79][intake] Community and vendor contributions | The [review policy] and [correction form] provide the current baseline. The [intake specification packet][intake-packet] remains proposed. | Review and integrate the remaining intake and moderation decisions. Native tasks #118 and #119 remain open. |

The [2026-12-01 ledger][ledger] has 48 category rows. The planning validator at
the readback found two sightings and one distinct admitted product with one
offering. It found zero reviewed, independently measured, publication-eligible
or published products. The same product belongs to two categories. These counts
describe the local corpus at the ledger's snapshot and leave global market
coverage unknown. See the [coverage method] for the membership rules.

## Use the checklist

Use the [checklist](app-f04-checklist.json) when preparing a bounded survey,
assessing an identity match, triaging a change, or receiving a submission. Each
check cites repository-relative sources, which resolve at the revision being
reviewed. Record the evidence link, exact scope and decision date with each
completed step in the corresponding work package. Retain Unknown, the reason,
and a next action for unresolved steps.

Run the standalone offline schema check from the repository root.

~~~sh
python3 -m unittest discover -s tests -p test_app_f04_checklist.py -v
~~~

The check verifies the checklist structure and the existence of its cited local
files. A researcher and reviewer assess the claims, source access, rights and
receiving decisions using the [research workflow] and [review policy].

## Acceptance and handoffs

Keep the scope boundary in [research #509 / G12][g12]. T1 retains underlying
model and provider research, T4 retains tool and integration research, and the
market team retains its commercial research. Follow the
[ownership handoff map] for any affected projection or consumer. This is an
internal research decision record. A correction or withdrawal that affects a
consumer needs a scoped receiving decision at the affected revision.

Before closing #13, record each native work package's accepted revision and
independent review in this synthesis. Record applicable receiving decisions
with the actual reviewer, authority, reviewed revision, scope and conditions.
Keep remaining decisions pending under the [parent closure rules][closure].
The [handoff register] lists H05 for evidence grades and freshness as
informational.

OpenAI assisted with this synthesis and its offline check.

[base]: https://github.com/Pick-Your-AI/pick-your-ai-applications/commit/9a1deaf3d2b14561979b129d72899b74f82024ed
[epic]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/13
[prepared]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/13#issuecomment-6964039233
[coverage]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/76
[discovery]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/77
[maintenance]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/78
[intake]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/79
[membership]: https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/160
[dates]: https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/191
[playbook]: https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/157
[maintenance-packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/116#issuecomment-6960727922
[intake-packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/79#issuecomment-6962708986
[g12]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509
[coverage method]: ../../docs/COVERAGE.md
[discovery playbook]: ../../docs/DISCOVERY_PLAYBOOK.md
[discovery log]: ../../templates/discovery-log.md
[research workflow]: ../../docs/RESEARCH_WORKFLOW.md
[admission policy]: ../../docs/ADMISSION_POLICY.md
[review policy]: ../../docs/REVIEW_POLICY.md
[correction form]: ../../.github/ISSUE_TEMPLATE/correction.yml
[ledger]: ../../coverage/ledger.json
[ownership handoff map]: ../../docs/OWNERSHIP_HANDOFFS.md
[closure]: ../../docs/ADMISSION_POLICY.md#parent-closure-task-95
[handoff register]: ../../planning/handoffs.json
