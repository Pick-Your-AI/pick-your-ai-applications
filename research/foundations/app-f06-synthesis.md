# APP-F06 synthesis: consumer contracts and publication handoff

Refs [APP-F06 parent #15](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/15),
under the [applications program](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/1)
and [research #509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509).
This readback was refreshed on 2026-12-17 against
[`main` at `9cd439b`](https://github.com/Pick-Your-AI/pick-your-ai-applications/commit/9cd439b06636a4dad3ec762febe966d4ac8c96c6).
CompleteDotTech's [November 17 synthesis packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/70#issuecomment-6964026588)
records independent offline review of the earlier local revision `3a7bb02`.
That review applies to the historical revision. This readback records the
partial artifacts and outstanding acceptance evidence visible now.

## Outcome by native work package

| Work package | Available outcome | Remaining acceptance |
| --- | --- | --- |
| [#84](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/84), versioned export | [#194](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/194) merged the standalone [export 0.1.0 proposal](../../contracts/applications/v0/README.md), [consumer contract](../../docs/CONSUMER_CONTRACT.md), offline validator and synthetic producer fixtures. #128 and #129 are open. | Accept the exact format and fixtures, review the real producer and intake binding, and record H09 receiving acceptance and receiver-side transition evidence. |
| [#85](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/85), publication and withdrawal | [#195](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/195) merged on 2026-12-16 the offline [publication gates proposal 0.1.0](../../docs/PUBLICATION_GATES.md), its decision schema, offline validator and synthetic fixtures. The proposal says it still needs requalification on current `main` before separate integration. #130 and #131 are open. | Integrate and accept the projection policy. Record actual rights at the exact scope, release and archive provenance, and evidence that affected consumers applied withdrawals. |
| [#86](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/86), directory and correction | [#193](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/193) merged the [website handoff](../../docs/WEBSITE_HANDOFF.md) and [18 proposed consumer cases](../../planning/consumer-requirements.json), all `not_run`. #132 and #133 are open. | Record a scoped H10 decision at exact producer and consumer revisions and obtain observed results for the accepted cases. |
| [#87](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/87), end-to-end pilot | [#196](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/196) merged the [pilot protocol](../pilot/README.md) and [acceptance matrix](../pilot/acceptance-matrix.json). The proposed bound is three eligible products and the selection is empty. #134 and #135 are open. | Establish eligible real product, evidence and rights inputs and accountable reviewers. Record the actual stage results, producer and consumer revisions, and both receiving receipts for the same projection. |

## Combined meaning and limits

The export carries scoped evidence and exact plan, release, platform, region and
other applicable conditions. Unknown values retain their explicit state. A
source check, independent verification, field-level source-use decision,
consumer acceptance and observed delivery each require their own evidence.
Synthetic fixtures exercise candidate structure. Actual publication requires an
authorized release and observed delivery, with corrections and withdrawals
propagated to the affected uses and consumers.

The [ownership matrix](../../docs/OWNERSHIP_HANDOFFS.md) keeps model, component,
and market evidence with their research owners and keeps pipeline runtime and
the directory UI with their respective consumers. The standalone applications
contract preserves [frozen research `contracts/v1`](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/fef30de5428bf166f179ba3a9260c1a0348b880c/contracts/v1).
H01 and H14 govern their recorded scope decisions. H06 and H20 are informational
links. Actual source, field and intended-use permissions come from scoped
source-use decisions, including the APP-F03.01 work under
[#72](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/72).

The [handoff ledger](../../planning/handoffs.json) records H09 and H10 separately.
H09 gates #84 and remains pending, with [catalog-pipeline #1](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline/issues/1)
as a candidate venue whose receiving responsibility is unresolved. H10 gates
#86 and remains pending. [Website #15](https://github.com/Pick-Your-AI/pick-your-ai-website/issues/15)
tracks the component catalog and pricebook scope. Application-directory
acceptance still requires an actual decision covering the proposed expansion.
Both entries lack a reviewer, authority, decision URL/date and producer and
consumer pins. A real pilot also needs the artifacts and observed results
listed in its matrix.

## Acceptance and evidence boundary

All four native work packages remain open. Their issue histories are the records
for the scoped outcomes, exact revisions, reviews and unresolved questions.

Before closing APP-F06, verify each native child against its scoped criteria and
independent review, record the exact receiving decisions and retained conditions,
and merge a non-author-reviewed parent decision record through the protected
process. Updated synthesis revisions should cite the accepted child revisions
and decision receipts. [Parent closure policy](../../docs/ADMISSION_POLICY.md#parent-closure-task-95)
and [receiving receipt requirements](../../docs/OWNERSHIP_HANDOFFS.md#receiving-receipt-task-91)
define the evidence to retain.

OpenAI model assistance was used to prepare this synthesis. Anthropic model assistance was used for the 2026-12-17 refresh of the readback pin and the [#85](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/85) row.
