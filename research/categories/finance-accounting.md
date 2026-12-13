# Finance, accounting and business planning (APP-C26)

**Status** — Incomplete research note for [Applications #41]. Evidence corrections cover two known identities in APP-C26.06.

## User decision

Compare where automation acts, what a bookkeeper can review or correct, and who finishes the reconciliation. Matching an incoming bank-feed line to a ledger record and completing a statement-period reconciliation are different tasks.

## Scope and identity

Include identifiable applications with a documented AI-assisted accounting, financial operations, planning or reporting workflow. Underlying financial models and generic extraction components remain with their component owners. The sample has two product identities. It supports workflow comparisons within APP-C26.06. Tax, accounting and fiduciary suitability remain Unknown.

| Product | Operator | Feature and offering | Version or channel |
| --- | --- | --- | --- |
| Xero | Xero | JAX-powered automatic bank reconciliation is an embedded feature. The US product page lists Growing and above for this feature, with a subscriber or admin enabling it for each bank account. [Xero US] | Xero announced a worldwide beta in November 2025 and said the rollout would continue gradually over the following weeks. The current US product page is undated. Current release channel, build and entitlement for specific accounts remain Unknown. [Xero launch], [Xero US] |
| QuickBooks Online (QBO) | Intuit | AI Powered Reconciliation and AI bank-feed suggestions are distinct features within QBO. Intuit lists Plus and Advanced for AI Powered Reconciliation in QBO. Its article also lists Intuit Enterprise Suite, outside this sample. The AI features shown in the bank feed can vary by QBO plan. Intuit also describes intended matching behavior in Intuit Accountant Suite, outside this sample. [Intuit workflow], [Intuit bank feed] | Current build and account-level rollout remain Unknown. |

Feature names and plan names do not add product identities to the sample. Underlying models, integration component identities and client-specific availability remain Unknown.

## Candidate options and discovery method

This is a correction pass over the two identities already identified in the issue history. The earlier C26–C28 prepared packet remains a separate historical artifact. The linked comments give the provenance for the earlier work. [Prior scope], [Prepared packet part 1], [Prepared packet part 2], [Tax follow-up], [FP&A follow-up], [Bookkeeping and AP follow-up]

The selection was limited to public English-language primary material for the US-facing workflows checked on 2026-12-12. The source families were Xero's US feature page, its dated launch post for release history, and Intuit's US workflow and support articles for statement reconciliation and bank feeds. Direct Xero Central reads in the earlier source check returned no readable text and supply no evidence here. The pass stopped after checking the relevant workflow boundary, conditions and review steps for both identities against the readable sources. A broader survey would require a separately bounded source, region and language plan. No saturation claim follows from this stop rule.

| Research territory | Within this pass and remaining gap |
| --- | --- |
| APP-C26.01 Bookkeeping and close assistance | Ledger matching is relevant background. Close checklists, journals and period-close assistance remain unexamined. |
| APP-C26.02 Expense and invoice operations | Matching sourced transactions is relevant background. Expense capture, invoice intake and approvals remain unexamined. |
| APP-C26.03 FP&A and scenario planning | Forecasting, budgeting and sensitivity analysis remain unexamined. |
| APP-C26.04 Financial reporting | QBO documents a saved reconciliation report for the APP-C26.06 workflow. Financial statements and reporting standards remain unexamined. [Intuit completion] |
| APP-C26.05 Tax workflow assistance | Jurisdiction-specific tax preparation, filing and professional review remain unexamined. |
| APP-C26.06 Payments and reconciliation operations | Bank-feed and statement reconciliation workflows were checked for two identities. Payment initiation, approvals, settlement and exceptions outside the documented reconciliation paths remain unexamined. |

## Comparison fields and evidence

The rows give publisher, source and scoped conditions through the linked sources and offering details above. All source reads below were on **2026-12-12**. Xero's US page shows no update date. Xero's blog post was published 2025-11-20 and updated 2025-11-26. Intuit's workflow, completion and bank-feed articles show updates on 2026-11-18, 2026-08-05 and 2026-11-04 respectively. [Xero US], [Xero launch], [Intuit workflow], [Intuit completion], [Intuit bank feed]

| Decision axis | Xero | QuickBooks Online |
| --- | --- | --- |
| Workflow and ledger integration | **Documented, vendor claim.** On Growing and above, a subscriber or admin opts in per bank account. JAX automatically reconciles newly imported lines it judges high-confidence. Xero describes leaving lower-confidence lines for review, with suggestions where available. Other integrations and input limits are Unknown. [Xero US] | **Documented, primary documentation.** On QBO Plus and Advanced the AI statement workflow extracts data from an uploaded statement or, where enrolled, an auto-imported statement, then compares it with QBO records. Separately, the bank feed suggests matches or categories for connected account transactions. Intuit describes the user reviewing and posting these suggestions. Connector completeness and separate auto-post behavior are Unknown in this sample. [Intuit workflow], [Intuit completion], [Intuit bank feed] |
| Review, approval and audit trails | **Documented, vendor claim.** A user can inspect a match and correct it by editing the account code or using remove and redo. Approval delegation and audit-log completeness and retention are Unknown. [Xero US] | **Documented, primary documentation.** Statement insights can flag bank-feed items awaiting review and QBO records absent from the statement. For the documented period workflow, the accounting user finishes the reconciliation and QBO saves a report. Audit-log contents, approval delegation and retention are Unknown. [Intuit workflow], [Intuit completion] |
| Calculation and source traceability | **Documented, vendor claim.** Xero describes a reason label for each reconciled transaction, with Rule, Match, Memory or Prediction for automated matches and Manual for manual reconciliation. Numeric thresholds, error and override rates, and completeness of exported provenance are Unknown. [Xero US] | **Documented, primary documentation.** The statement workflow uses extracted statement details and shows the comparison with accounting records. The bank feed uses Review Signals for category and payee suggestions and separate confidence badges for match suggestions. Extraction error, calibration and completeness of exported provenance are Unknown. [Intuit workflow], [Intuit completion], [Intuit bank feed] |
| Jurisdiction and reporting scope | **Documented, vendor claim** for the US-facing workflow and a bank reconciliation summary. Other jurisdictions, supported UI languages and suitability for any reporting obligation are Unknown. [Xero US] | **Documented, primary documentation** for the US-facing workflow and saved account reconciliation report. Other jurisdictions, supported UI languages and suitability for any reporting obligation are Unknown. [Intuit workflow], [Intuit completion] |
| Data controls and commercial terms | **Documented, vendor claim** for the per-account switch, permitted roles and plan band on the US page. Privacy, retention, training controls, accessibility, pricing and contract terms are Unknown in this pass. [Xero US] | **Documented, primary documentation** for the scoped statement workflow's plan eligibility and for plan-dependent feed options. Privacy, retention, training controls, accessibility, pricing and contract terms are Unknown in this pass. [Intuit workflow], [Intuit bank feed] |

## Tradeoffs and scoped findings

For users choosing where to review automation, the Xero page describes JAX acting on individual incoming lines under per-account opt-in. The Intuit sources describe review signals during bank-feed matching and an operator finishing a statement-period reconciliation after the statement comparison. The bank-feed evidence here covers its suggestion workflow. Both comparisons rely on publisher descriptions. Independent corroboration, exercise results, performance measurements and estimates are absent. [Xero US], [Intuit workflow], [Intuit completion], [Intuit bank feed]

## Source-use and publication decisions

This note records original summaries and links to public publisher pages. For each source and exact field, intended-use decisions for display, caching, export and redistribution remain open, including the workflow, controls and offering fields summarized above. Vendor text, images, screenshots, price offers and raw captures are outside the evidence packet. Applications [#104] and [#105] and [research #509] remain separate decision and handoff references. Publication eligibility is pending the applicable source/material/field/use decision.

## Open questions and follow-ups

Recheck current release and account conditions with dated documentation, and carry forward Unknowns for independent reproduction, unsupported-feature decisions, pricing, access, privacy and reporting obligations. Later category work needs to reconcile candidates and coverage against an explicit denominator and review the five other territories. Two source-checked identities here describe the size of the correction sample.

## Review and disclosure

The contributing agent has no material affiliations with Xero or Intuit. AI assisted the draft. The review receipt belongs on the exact submitted revision.

## Consumer handoff

This category note is an incomplete research artifact. Exact artifact revision, eligible field projection, withheld-field decisions and receiver acceptance for catalog-pipeline and website use remain pending under the applicable review and handoff issues. [#104], [#105], [research #509]

[Applications #41]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41
[Prior scope]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41#issuecomment-6964163284
[Prepared packet part 1]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41#issuecomment-6964412317
[Prepared packet part 2]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41#issuecomment-6964413896
[Tax follow-up]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41#issuecomment-7021372831
[FP&A follow-up]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41#issuecomment-7059334354
[Bookkeeping and AP follow-up]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41#issuecomment-7064226177
[Xero US]: https://www.xero.com/us/accounting-software/reconcile-bank-transactions/
[Xero launch]: https://blog.xero.com/product-updates/automatic-bank-reconciliation-jax-beta/
[Intuit workflow]: https://quickbooks.intuit.com/learn-support/en-us/help-article/reconciliation-reports/learn-reconcile-workflow-quickbooks/L8ZibUuVE_US_en_US
[Intuit completion]: https://quickbooks.intuit.com/learn-support/en-us/help-article/statement-reconciliation/reconcile-account-quickbooks-online/L3XzsllsK_US_en_US
[Intuit bank feed]: https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-transactions/ai-suggestions-help-match-categorize-bank/L8FHOh4AD_US_en_US
[#104]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/104
[#105]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/105
[research #509]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509
