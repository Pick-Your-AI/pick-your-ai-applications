# Governance, risk, compliance and assurance

[APP-C31 · #46][issue] · Research note dated 2026-12-12 UTC

## Survey scope

Which licensed IRM workflow gives a risk or compliance reviewer an AI-drafted summary, and what must the reviewer still check before using it as evidence? This pass revisits one existing lead, ServiceNow Now Assist for Integrated Risk Management (IRM). It uses the public English (en-US) Store version history and three publisher help pages linked below. The cutoff and access date are 2026-12-12 UTC. The survey ends at those four documents. The Brazil and Australia labels identify release families. Country entitlements, other locales, other operators and marketplace discovery were outside this pass.

Include an identifiable application or module when public evidence ties AI to a task an end user performs. Standards, legal interpretations, base models, connectors and guardrail components belong in their canonical research and reference records. GRC records, workspaces and AI skills identify inputs, interfaces and features. They do not each establish a product. A vendor badge provides no evidence of an independent assessment for a particular offering. [Research workflow][workflow], [research scope][parent].

## ServiceNow IRM identity and workflow

- **Store delivery and name changed at different versions.** ServiceNow's Store history records the Australia 22.4.0 (July 2026) move to a hidden platform dependency, with customer-facing AI workflows delivered through IRM Native SKU applications and the former stand-alone tile removed. Store entries for Australia 22.5.0 and Zurich 22.0.2 (August 2026) document the rename from Now Assist for IRM to ServiceNow Otto for Integrated Risk Management. Keep the former and current labels in the same unresolved ServiceNow lead, with versioned delivery relations to the host offers. Exact tenant SKU, patch, model and availability remain Unknown. [Store history][store].
- **Issue summaries in Risk Workspace.** In the Brazil documentation, entitled staff with both required roles (`sn_grc_genai.issue_user` and `sn_irm_gen_ai.user`) can generate a summary from issue details, activity and remediation work. ServiceNow warns that drafts can omit important details and advises checking accuracy and completeness. The user can edit the draft before choosing to save it in the issue's work notes. Field-level citations, completeness, an immutable audit history and exception approval remain Unknown. [Issue summarization][issue-summary].
- **Risk assessment summaries in Risk Workspace.** The Brazil help page describes a summary using inherent, residual and target risk data and control-effectiveness data. ServiceNow documents the skill as enabled by default once the IRM AI component and workspace are installed, subject to deactivation. This is an assessor and approver aid. Evidence integrity, output accuracy and approval of the underlying risk remain Unknown. The documentation describes the Brazil release family without identifying the installed Store patch or a customer's entitlement. [Risk Management help][risk].
- **Processing and access.** The Brazil IRM overview says use requires transfer to a centralized ServiceNow environment that can be in another region and may involve a third-party cloud provider. ServiceNow says it collects inputs, outputs and edits for technology improvement and offers an opt-out from future collection. The opt-out statement concerns collection for improvement. Documented access limits vary by license and region. Actual processing location, provider and subprocessors, retention, deletion, security effectiveness, contract terms, accessibility conformance and quoted pricing for either workflow remain Unknown. The research used public documentation for this proprietary product. Its implementation and tenant records were outside scope. [IRM overview][overview].

The [November reconciliation][prior] reported failed reads for two Zurich locators. This pass could not retrieve those exact URLs or open the risk-assessment procedure linked from the Risk Management overview. The note uses the dated Store entries and the three Brazil help articles. The Store article displayed an update of 2026-10-08 and the help articles displayed 2026-09-10. These are mutable publisher pages. Product identity and revision labels come from the article bodies. Product behavior, processing and availability statements are vendor claims graded Documented and unverified. Independent assessment and product exercise remain unexamined.

## Six research territories

| Territory | Coverage in this pass |
| --- | --- |
| APP-C31.01 · AI governance and inventory | Unexamined. Earlier VerifyWise and OneTrust leads remain in the [November reconciliation][prior]. |
| APP-C31.02 · Policy and control mapping | Risk assessment summaries use existing control-effectiveness data. Standards editions, jurisdiction, policy-to-control mapping and coverage remain unexamined. [Risk Management help][risk]. |
| APP-C31.03 · Compliance evidence management | Issue summary inputs and optional work-note persistence documented. Provenance export and retention remain Unknown. [Issue summarization][issue-summary]. |
| APP-C31.04 · Audit assistance | Issue and assessment summaries give reviewers context. ServiceNow directs users to evaluate outputs, provide human oversight and use additional evidence for decisions. Independent assessor acceptance, audit trail completeness and exceptions remain unexamined. [Issue summarization][issue-summary], [Risk Management help][risk], [IRM overview][overview]. |
| APP-C31.05 · Privacy and data governance | IRM processing is scoped above. Dedicated privacy and data governance workflows remain unexamined. [IRM overview][overview]. |
| APP-C31.06 · Sustainability and assurance reporting | Unexamined. The earlier [Workiva supplement][workiva] retains leads for a later source pass. |

## Candidate and handoff state

The denominator for this note is one existing lead checked against four documents. Canonical product and offer reconciliation is open. The [coverage ledger][ledger] has zero structured APP-C31 sightings and zero admitted products. Reconcile the November packet and the ServiceNow delivery history in the candidate manifest and ledger together. T1, T4 and market cross-links remain unexamined.

Only original factual summaries and source links were retained for research review. Source reuse decisions for each material, field and intended use remain unassessed. Consumer export and website delivery remain pending, including separate exact-revision decisions by the relevant receiving owners. The remaining category work includes offer reconciliation and research of the unexamined territories and comparison fields.

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/46
[parent]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509
[prior]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/46#issuecomment-6969709615
[workiva]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/46#issuecomment-7016638626
[workflow]: ../../docs/RESEARCH_WORKFLOW.md
[ledger]: ../../coverage/ledger.json
[store]: https://www.servicenow.com/docs/r/store-release-notes/store-grc-rn-now-assist-irm.html
[issue-summary]: https://www.servicenow.com/docs/r/governance-risk-compliance/grc-common-functions/summarize-an-issue.html
[risk]: https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/ai-in-risk-management.html
[overview]: https://www.servicenow.com/docs/r/governance-risk-compliance/grc-common-functions/now-assist-for-irm.html
