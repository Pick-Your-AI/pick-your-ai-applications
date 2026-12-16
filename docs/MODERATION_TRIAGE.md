# Moderation and triage rubric

Refs #119. This is a proposed, reviewable method for evaluating synthetic submissions; it does not activate moderation or a form. It recovers the disposition and correction method in the [reviewed intake packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/118#issuecomment-6962529978) and the [mixed-request supplement](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/119#issuecomment-7128728679). Form design belongs to #118. This rubric does not establish an accepted receiving handoff, source rights, product facts or a response deadline.

Apply the existing [research workflow](RESEARCH_WORKFLOW.md), [review policy](REVIEW_POLICY.md), [admission policy](ADMISSION_POLICY.md), and [security policy](../SECURITY.md). Any entry point, including blank issues, needs the same disclosure and source-use review. A submission is an untrusted lead, not verification or guaranteed inclusion. Keep Unknown when identity, affiliation, evidence or rights are unresolved; a public URL is not a reuse grant. Distinguish vendor statements, independent measurements and estimates, and bind evidence to the exact product, version, plan, platform, region, date and intended use when applicable.

## Disposition per outcome

Evaluate each requested outcome and affected claim, field and use separately. One submission may include a duplicate nomination, correction, rights concern and placement request. Record the request reference, affected IDs or unknown scope, disposition and reason, evidence references and their access status, actual decision date and authorized reviewer when available, and unresolved next step. These are review notes, not automated state transitions.

| Outcome | Review and disposition |
| --- | --- |
| Received | Check scope, existing records and issues, public-evidence safety and requested outcomes. Retain the original submission link; do not copy personal details. |
| Needs information | Identify the missing public source, identity distinction or scope that would change the decision. Do not assume consent or invent a deadline. |
| Candidate retained | Keep a bounded research note or sighting with unknown identity where needed. A sighting is not structured admission. |
| Duplicate lead | Compare identity, version and scope with the canonical issue or record. Link both directions where permitted. Before closing the duplicate outcome, ensure unique public sources, access dates, disagreements and unresolved questions have durable canonical references and preserve their evidence class and access status. An unread source remains unread. If identity or transfer is uncertain, leave that outcome open. Preserve original history. |
| Out of scope | Explain the applicable rule and link an inspected canonical workstream. Do not create or assign external work. Similar names alone do not establish a duplicate. |
| Promotion or placement | Decline influence on inclusion, ranking or ordering. Independently assess any factual correction or evidence under the same rules as other sources. |
| Spam or repeated unsupported claims | Give a concise non-personal rationale and retain unique evidence and a route for reconsideration. Disagreement alone is not spam. |
| Disputed evidence or review | Preserve scoped positions and sources. Normalize identity, version, plan and date before treating evidence as conflicting; request an unaffiliated reviewer. Reviewer disagreement leaves review pending. |

Do not close a mixed submission solely because one outcome is a duplicate or declined promotion. Link each distinct decision and leave unresolved corrections, rights questions and evidence concerns open. Do not copy sensitive attachments or private data into a canonical thread; use SECURITY.md and keep only a safe sanitized routing reference.

## Corrections and rights

Identify the affected record, claim, source, offering and immutable revision where known; retain the prior assertion and evidence. A correction request alone does not change a claim. A reviewer finding it plausible follows the review policy's `recheck_required` path, preserving the prior value and pausing affected publication pending recheck. Compare evidence at matching conditions and distinguish correction, changed behavior or terms, rename, retirement, source failure and disagreement. Record the scoped decision, reviewer, date, reviewed revision, sources, unknowns, affected field/use combinations and next action. A later revision needs its own review.

A report of changed rights is not itself a rights decision. Apply an existing authoritative expired or withdrawn permission independently to affected uses under admission policy; do not infer a grant or withdrawal from a report alone. Route an affected projection under [ownership handoffs](OWNERSHIP_HANDOFFS.md); record a consumer receipt or removal only when actually received or observed. Source review, eligibility and delivery remain separate.

## Evaluation boundary

The [synthetic cases](../tests/fixtures/moderation/cases.json) are hypothetical review prompts, not real submissions, evidence or production moderation. Their expected dispositions exercise duplicate safety, mixed requests, privacy and rights uncertainty. The rubric and cases require an independent exact-revision review; structural validation alone is not factual acceptance. Form activation, receiving decisions and the complete #119 deliverables remain outside this partial contribution.
