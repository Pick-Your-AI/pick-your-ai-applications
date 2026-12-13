# APP-C07 office suites, spreadsheets and presentations

Incomplete category research for [applications #22](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/22). The decision is whether a team can create, check and hand off an AI-assisted office artifact while keeping its source data, editability and review requirements visible.

## Survey scope

This pass checked English-language public publisher help, training, product, policy and lifecycle pages on **2026-12-12 UTC**. It followed the six leads already named in #22, comprising Microsoft, Google, Gamma, Miro, Sourcetable and historical Rows. Those six leads form the denominator for this follow-up. Five have publisher documentation for comparison and one is historical. The tally measures the scope of this pass. The pass stopped after checking the cited workflows and conditions for each lead. A follow-up can add candidates within a declared language, territory and source set and record gated and failed reads separately.

The scope covers the English pages cited below, including US English Microsoft and Miro support, the UK English PowerPoint topic guide, and Google Drive help in English (India). These are documentation locales. Product availability by country, non-English behavior, education or government entitlements, account-specific rollout and tenant configuration remain **Unknown** except for conditions the cited workflow explicitly identifies. The evidence comes from public pages read without sign-in, trials, uploads or product operation.

Include identifiable end-user software with a documented AI workflow for creating, editing or analyzing an office artifact. Keep each workflow attached to its host product, module, offering and channel. Route underlying language models to [T1 model selection][t1] and standalone charting libraries, integration packages or connector infrastructure to [T4 agents and integrations][t4] when applicable. Use the [market method][market] and [competitive feature matrix][matrix] for candidate reconciliation. A specific record match and its claim dates and review status remain **Unknown**.

### Territories

| Territory | What counts in this pass | What still needs evidence |
| --- | --- | --- |
| APP-C07.01 Spreadsheet analysis and formulas | AI-assisted workbook analysis, formula authoring or sheet edits in Excel, Sheets and Sourcetable. Rows is historical context. | Recalculation, errors, formula preservation across formats and cell-level provenance. |
| APP-C07.02 Presentation drafting and design | Deck or section creation in PowerPoint and Gamma. | Round trips with slide masters, accessible reading order, linked data and brand enforcement. |
| APP-C07.03 Office suite assistants | In-app Word, Excel and PowerPoint Copilot and Gemini side panels in Workspace. | Cross-app entitlement, regional availability, desktop/mobile parity and admin policy behavior. |
| APP-C07.04 Diagramming and mind mapping | AI generation and editing of office diagrams on a Miro board. | Editable export, connector or edge preservation and recipient role behavior. |
| APP-C07.05 Report and proposal generation | Referenced or templated document drafting in Word and report or proposal authoring in Gamma. | Other dedicated report products, factual accuracy, approval trails and editable Word handoff from Gamma. |
| APP-C07.06 Cross-document office workflows | Source-file drafting and section creation, Gemini source selection, and data or file imports into Gamma. | Cell-to-artifact citations, source isolation, permission changes and repeatable approval or automation. |

### Identity boundaries

| Lead and operator | Product, module, offering and version boundary |
| --- | --- |
| Microsoft | Microsoft 365 is the suite context. Excel, Word and PowerPoint are host apps with Copilot experiences. The use cases below belong to those apps and their license, channel and build conditions. An underlying model, consumer Copilot and an organizational license remain separate identities. |
| Google | Google Workspace is the suite context. Gemini in Sheets and the Workspace side panels are app-integrated experiences. Docs, Drive, Sheets and Slides are source or host apps according to the workflow. An eligible Workspace or Google AI offering and admin controls are distinct from the model and app identities. |
| Gamma | Gamma is the platform. Gamma 5 and the classic generator name documented experiences within it. Deck and report/proposal workflows stay with Gamma. Keep the web and mobile export paths and the workspace plan distinct. |
| Miro | Miro is the board product. Miro AI diagram and mind-map creation is a feature in that product. Its model providers and integrations are adjacent identities. |
| Sourcetable | Sourcetable, Inc. operates the Sourcetable platform. Its AI Spreadsheet Assistant is an in-product feature. Pricing tiers and usage meters are offering attributes. The checked workflow page gives no pinned release build. [Sourcetable terms][sourcetable-terms], [AI assistant][sourcetable-assistant] |
| Rows | Rows is a historical spreadsheet product with an AI Analyst feature. The operator announcement describes the Superhuman acquisition and the team's planned work on Coda. A continuing AI Analyst entitlement in Coda or Superhuman Docs remains **Unknown**. [Rows announcement][rows-announcement], [AI Analyst help][rows-ai] |

## Evidence and practical limits

Every row below uses first-party pages accessed **2026-12-12 UTC**. **Primary documentation** describes publisher-specified conditions, controls or lifecycle. **Vendor claim** describes the publisher's stated behavior. Both may be **Documented** in the feature matrix. **Unsupported** marks a publisher's explicit exclusion in the described scope. **Unknown** marks absent or untested evidence. This pass has zero exercised product workflows, independent measurements or estimates.

| Field and workflow | Checked evidence and conditions | Decision limit |
| --- | --- | --- |
| **Native file-format fidelity** · Copilot in Excel | Primary documentation, **Documented**. Microsoft’s Microsoft 365 screen-reader tutorial scopes the workflow to eligible `.xlsx`, `.xlsb` or `.xlsm` workbooks in OneDrive or SharePoint and expressly excludes Strict Open XML. Workbook editing requires automatic calculation. License eligibility, connected experiences and update channel/build still matter. The July 2026 release announced support for eligible cloud workbooks with AutoSave off rolling out on Windows and Mac. [Excel tutorial][excel-tutorial], [July Excel release][excel-july] | The separate pane-activation guide directs users to enable AutoSave when saving to OneDrive. The July release says unsaved edits can trigger a prompt to enable AutoSave, with an option to continue with it off. Availability by installed build, AutoSave-off support on other clients, local-file support and round-trip fidelity remain **Unknown**. [Pane-activation guide][excel-activation], [July Excel release][excel-july] |
| **Native file-format fidelity** · Gemini in Sheets | Primary documentation, **Documented**. For the documented computer workflow on an eligible Workspace or Google AI plan or through the named tester program, Google directs users to save an imported `.xlsx` as Google Sheets before using Gemini. [Sheets support][sheets] | Re-export of formulas, references and formatting to `.xlsx` remains **Unknown**. If the source file must stay in its native format during AI editing, conversion is a material workflow difference. |
| **Native file-format fidelity** · Gamma 5 | Vendor claim, **Documented**. Gamma describes reconstructing PowerPoint imports as editable layouts in Gamma 5. Its import guide distinguishes this workflow from the classic text-only import and flags static charts and font substitution as possible import limits. [Gamma import][gamma-import] | Visual similarity, editability of every object and the result of exporting and importing the same deck remain **Unknown**. |
| **Calculation and citation traceability** · Excel, Sheets and Sourcetable | Vendor claims, **Documented**. Microsoft describes formula generation and workbook analysis in Copilot in Excel. Google describes formula generation and analysis in its Sheets computer workflow. Sourcetable advertises formula assistance, imports and `.xlsx` export on its AI Spreadsheet Assistant page. [Excel FAQ][excel-faq], [Sheets support][sheets], [Sourcetable assistant][sourcetable-assistant] | Correct calculations, reproducible totals, cell-level evidence and intact native formulas on export remain **Unknown**. Sourcetable's feature documentation leaves specific plan, locale and release scope **Unknown**. |
| **Calculation and citation traceability** · Workspace sources | Primary documentation, **Documented**. Google shows a list of files that contributed to a response and warns that the list can omit used sources or attach sources unrelated to a particular claim. [Workspace sources][google-sources] | A numeric claim needs a reference to the relevant data. Claim-to-range traceability and completeness remain **Unknown**. |
| **Collaboration and permissions** · Workspace sources and Gamma sharing | Primary documentation, **Documented**. Google says a candidate Drive source must be viewable by the user. Added files receive priority in a conversation. App data enabled by the admin, Workspace activity, enabled search sources and earlier turns also matter. Gamma documents workspace settings that override individual sharing settings and plan-dependent controls for viewing, commenting and editing. [Workspace sources][google-sources], [Gamma sharing settings][gamma-share] | Isolation to a single selected file, behavior after permission revocation and export of collaborator roles or comments remain **Unknown**. The Google page governs its described source workflow. The Gamma page governs hosted sharing. |
| **Template and brand controls** · Word, PowerPoint and Gamma | Vendor claims and primary documentation, **Documented**. For Word for Microsoft 365 and Word for Microsoft 365 for Mac, Microsoft describes starting from a template or drafting from a referenced file. Microsoft describes organizational branding in licensed Copilot in PowerPoint with the relevant organizational setup. Gamma describes workspace templates and separate themes for fonts, colors and logos. [Word drafting][word], [PowerPoint FAQ][ppt-faq], [PowerPoint creation][ppt-create], [Gamma import][gamma-import] | Strict brand compliance, template fidelity and document layout through the recipient's editor remain **Unknown**. |
| **Portability, automation and review** · PowerPoint | Primary documentation, **Documented**. The creation FAQ describes one source file for a new deck, with one Word file for Copilot Pro at home and PDF also described for the work license. The October 2026 guide for **Add a topic** describes a separate workflow with up to four reference files in preview and some file types rolling out to Microsoft 365 Insiders. [PowerPoint FAQ][ppt-faq], [Add a topic][ppt-topic] | Record the workflow, license, file type and rollout separately when evaluating a handoff. Availability of the preview in any specific tenant remains **Unknown**. |
| **Portability, automation and review** · Gamma | Primary documentation and vendor claims, **Documented**. The current guide offers web export to PPTX, PDF, PNG and Google Slides. Gamma describes editable PPTX tables by default and slide-level styling without a reusable slide master. Imported Google Sheets charts become static images in PowerPoint or Google Slides exports. Native `.docx` export is **Unsupported** across plans per that guide. Reports and proposals use Gamma’s document workflow. [Gamma export][gamma-export], [Gamma orientation][gamma-start] | The November recap described Google Slides via PPTX. The checked guide presents a Google Slides option on the web. Its underlying transfer path, end-to-end editability, comments and automated approval rules remain **Unknown**. |
| **Portability, automation and review** · Miro | Vendor claim, **Documented**. Miro says the named AI creation workflow produces editable diagrams on its board and supports edits there. Its article identifies browser, desktop and mobile and names Free, Starter, Business, Enterprise and Education plans. The AI reference describes usage metering. [Miro diagrams][miro-diagrams], [Miro AI reference][miro-reference] | Portability as editable objects, edit-history transfer and equivalent behavior between clients remain **Unknown**. |

### Rows lifecycle correction

Rows dated its transition announcement **2026-02-22** and named **2026-05-31** as the planned Rows.com wind-down. Its legacy pricing and AI Analyst help pages still carried the Superhuman transition banner at the cutoff. This is primary documentation about the announced transition and surviving pages. Treat the pricing and AI Analyst descriptions as historical and keep Rows out of the current-offering comparison. Actual service shutdown, customer migration results and whether the feature persists in a successor product remain **Unknown**. [Rows announcement][rows-announcement], [legacy pricing][rows-pricing], [AI Analyst help][rows-ai]

### Proposed offline calculation and source check

Use two invented sheets for the same reporting period. `budget-v1` dated 2026-12-01 has inputs 8 and 5 in B2:B3 and a draft line reporting 13. The approved fixture version `budget-v2` dated 2026-12-08 retains 8 and changes the second input to 7. Its expected total is 15. The comparison must cite the version and input cells behind each total, flag the stale 13 when validating the current draft, and report **Unknown** if the applicable version or input cells are withheld. A matching number with only an undated filename fails the provenance check. This is a proposed offline test design with invented data and no product execution.

## Source use, terms and handoff

The [November 17 offline packet][offline] and [November 19 reconciliation][import-history] retain material-use holds for Microsoft and Gamma. The [November 18 triage][prior-triage], [November 20 supplement][prior-supplement] and [November 22 lifecycle check][prior-lifecycle] are historical issue records. This pass uses original summaries and references. Rights to reproduce publisher text, prices, screenshots, assets or outputs, or to cache or redistribute those fields, remain unresolved for each source and intended use under the [application research workflow][workflow].

- **Privacy and security.** Miro describes collection of Free-plan AI interactions for feature improvement from 2025-02-03 and an admin preference to disable collection. Its published statement distinguishes this use from model training. The scope is Miro's stated policy for that plan, with retention, configuration enforcement and enterprise handling untested here. Sourcetable's privacy notice dated 2024-07-12 describes handling spreadsheet contents as a processor or service provider for business customers. Its terms page shows 2023-05-12. Current customer contracts, product-specific data use and source reuse rights remain **Unknown**. [Miro quality improvements][miro-quality], [Sourcetable privacy][sourcetable-privacy], [Sourcetable terms][sourcetable-terms]
- **Accessibility.** Microsoft publishes screen-reader guidance for its described Excel workflow. Assistive-technology testing, recipient-file accessibility and cross-product conformance remain **Unknown**. [Excel tutorial][excel-tutorial]
- **Pricing.** Sourcetable's page advertises credit-metered offerings. No purchase terms or priced observation were established. Billing unit, country/currency, taxes, quotas, renewal and any dated access restrictions need field-specific review before use. The Rows lifecycle evidence rules out treating its still-readable price list as a current offer in this survey. [Sourcetable pricing][sourcetable-pricing], [Rows announcement][rows-announcement], [Rows legacy pricing][rows-pricing]

The next research pass can reconcile a category candidate manifest and its matching APP-C07 [coverage ledger][ledger] row under the [coverage rules][coverage], preserving the historical Rows mapping and **Unknown** conditions. A source-use reviewer needs the exact source, fields and proposed use. Independent research review belongs to the submitted revision. A catalog-pipeline or website handoff still needs a versioned eligible projection and the affected receiving owner's recorded decision. This note supplies survey evidence only and leaves item acceptance open. [Handoff policy][handoffs]

[excel-tutorial]: https://support.microsoft.com/en-us/accessibility/copilot/copilot-with-excel-tutorial-for-screen-reader-users
[excel-july]: https://techcommunity.microsoft.com/blog/excelblog/whats-new-in-excel-july-2026/4523403
[excel-activation]: https://support.microsoft.com/en-us/accessibility/copilot/use-copilot-in-excel-with-a-screen-reader
[excel-faq]: https://support.microsoft.com/en-us/excel/copilot/frequently-asked-questions-about-copilot-in-excel
[word]: https://support.microsoft.com/en-us/word/copilot/start-from-exist
[ppt-faq]: https://support.microsoft.com/en-us/powerpoint/frequently-asked-questions-about-copilot-in-powerpoint
[ppt-create]: https://support.microsoft.com/en-us/powerpoint/copilot/create-a-new-presentation-with-copilot-in-powerpoint
[ppt-topic]: https://support.microsoft.com/en-gb/office/add-topics-to-your-existing-powerpoint-presentation-with-copilot
[sheets]: https://support.google.com/docs/answer/14356410
[google-sources]: https://support.google.com/drive/answer/16813283?hl=en-in
[gamma-import]: https://help.gamma.app/en/articles/11047840-how-can-i-import-slides-or-content-into-gamma
[gamma-export]: https://help.gamma.app/en/articles/8022861-what-s-the-easiest-way-to-export-my-gamma
[gamma-start]: https://help.gamma.app/en/articles/18343586-what-is-gamma-and-how-do-i-get-started
[gamma-share]: https://help.gamma.app/en/articles/11047226-how-do-collaboration-and-sharing-settings-work-in-gamma
[miro-diagrams]: https://help.miro.com/hc/en-us/articles/28782102127890-Miro-AI-with-Diagrams-and-mindmaps
[miro-reference]: https://help.miro.com/hc/en-us/articles/20970362792210-Miro-AI-reference
[miro-quality]: https://help.miro.com/hc/en-us/articles/22874000865554-Miro-AI-quality-improvements
[sourcetable-assistant]: https://sourcetable.com/ai-spreadsheet-assistant
[sourcetable-pricing]: https://sourcetable.com/pricing
[sourcetable-privacy]: https://sourcetable.com/privacy
[sourcetable-terms]: https://sourcetable.com/terms
[rows-announcement]: https://rows.com/blog/post/rows-is-joining-superhuman
[rows-pricing]: https://rows.com/pricing
[rows-ai]: https://rows.com/docs/using-the-rows-ai-analyst
[t1]: https://github.com/Pick-Your-AI/pick-your-ai-research/blob/713d22060594552e6d541aa086af9079e22427d0/research/T1-model-selection/README.md
[t4]: https://github.com/Pick-Your-AI/pick-your-ai-research/blob/713d22060594552e6d541aa086af9079e22427d0/research/T4-agents-integrations/README.md
[market]: https://github.com/Pick-Your-AI/pick-your-ai-research/blob/713d22060594552e6d541aa086af9079e22427d0/docs/market-research/research-methodology.md
[matrix]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/49
[offline]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/22#issuecomment-6962704575
[prior-triage]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/22#issuecomment-6993700177
[import-history]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/22#issuecomment-6996929681
[prior-supplement]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/22#issuecomment-7038393849
[prior-lifecycle]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/22#issuecomment-7079264359
[workflow]: ../../docs/RESEARCH_WORKFLOW.md
[ledger]: ../../coverage/ledger.json
[coverage]: ../../docs/COVERAGE.md
[handoffs]: ../../docs/HANDOFFS.md
