# APP-C25 project, product and portfolio management

Partial documentary research for APP-C25. [Applications #40][issue] · [APP-D04 parent #5][domain] · [Research #509 / G12][program].

## User decision and survey

Choose a workflow for turning product input into delivery work, coordinating that work, and sharing progress. Check where the AI operates, what the user can review before a change, and which inputs and records survive a handoff.

This purposive comparison covers Microsoft Planner and Atlassian Jira Product Discovery. Publisher help, administration, licensing and legal pages were consulted on 2026-12-12 UTC. The sample uses public English-language documentation, with `en-us` where offered. That locale describes the page. Tenant geography, other locales, rollout cohorts and exact service builds are Unknown unless a claim specifies otherwise. The denominator is the two product hosts and the six declared territories below. This pass ends at the first-party pages needed to check the workflow and entitlement boundaries. Expand it when a named tenant scope, territory gap or source change requires a new documented claim.

Include AI assistance bound to an idea, task, plan or comparable project record. A general chat summary alone falls outside this scope. Jira delivery links, Microsoft Loop and SharePoint are integrations in this comparison. Rovo writing is a capability of Jira Product Discovery in this workflow. The earlier Jira/Rovo agent lead remains a separate integration context. The Planner experiences below share one Planner product host. Subscription tiers, AI surfaces and underlying models each need their own identity. The exact model for a given operation is Unknown. Model, component and market research keep their canonical owners. [T1 model selection][t1], [T4 tools and agents][t4], [market #47][market].

## Product and offering boundaries

- **Microsoft Planner, operated by Microsoft.** The agent built into a Microsoft 365 group-shared plan is documented for Basic and Premium plans with a Microsoft Copilot license. Microsoft documents separate Planner subscriptions for premium functionality. Task generation from goals is Premium-only. The agent in Microsoft Copilot chat instead lists private tasks, personal Basic plans and recently opened meeting and shared Basic plans. Its FAQ explicitly excludes Premium plans from that chat surface. Microsoft Learn also identifies a Premium in-plan chat, previously called Copilot in Planner. Record the surface and plan separately wherever the Planner Agent name is used. [Agent inside a plan][ms-in-plan], [agent in Copilot chat][ms-chat], [chat limitations][ms-chat-limits], [Microsoft Learn admin article, updated 2026-06-05][ms-admin].
- **Jira Product Discovery, operated by Atlassian.** Atlassian documents a standalone Cloud product. Its product-specific Rovo editing guide lists Jira Product Discovery Premium with AI enabled by an organization administrator. The general Rovo administration guide covers Standard, Premium and Enterprise apps. The editing workflow below follows the product-specific scope. Availability of those controls on Jira Product Discovery Standard is Unknown in this comparison. Jira Data Center can be a linked delivery system for Premium users. [Product licensing][jpd-license], [specific AI guide][jpd-ai], [general AI administration][jpd-admin], [delivery links][jpd-delivery].

## Comparison and evidence

The publisher pages below are primary documentation for described availability, controls and workflows as accessed on 2026-12-12. The service builds are unpinned. Documented behavior remains unverified through runtime or independent corroboration. This survey makes no estimate or measured performance claim.

| Category comparison field | Microsoft Planner | Jira Product Discovery |
| --- | --- | --- |
| Work tracking and integration scope | Copilot chat documents task and plan creation and supported edits via draft cards. The group-plan agent separately supports goal-to-task generation on Premium. [Chat limitations][ms-chat-limits], [agent inside a plan][ms-in-plan]. | With Premium and AI enabled, users can draft or revise idea text and review it before adding it. A creator or admin with Jira permissions can separately link a delivery item. Cross-site Cloud links and the Premium Data Center path have their own setup. [AI guide][jpd-ai], [delivery links][jpd-delivery]. |
| Decision and source traceability | The in-plan agent can use supplied resources as context for Premium goal-to-task generation. Source-to-task citation, completeness and reproducibility are Unknown. [Agent inside a plan][ms-in-plan]. | An idea can retain an insight with an optional source link, and the Premium AI guide covers summarizing insight descriptions. Preservation of source links in AI output and traceability from that output to a prioritization decision are Unknown. [Insights][jpd-insights], [AI guide][jpd-ai]. |
| Planning assumptions and uncertainty | Microsoft lists People view and critical path under Premium Planner. People view helps people inspect allocation. The documented AI workflow generates tasks from goals. Forecast accuracy, uncertainty bounds and AI-based capacity allocation are Unknown. [Plan comparison][ms-plans], [agent inside a plan][ms-in-plan]. | Formula fields calculate values from selected inputs such as insight and vote counts. Atlassian describes a separate delivery progress field driven by linked Jira work. Treat those as configured calculations. Capacity planning, automatic AI prioritization and forecast accuracy are Unknown. [Formulas][jpd-formulas], [field reference][jpd-fields]. |
| Team permissions and collaboration | Microsoft documents administrator restrictions for the in-plan agent and premium chat. In a shared plan, people without a Copilot license can collaborate but cannot interact with the in-plan agent. Copilot-chat draft cards support review before applying changes. Tenant enforcement is Unknown. [Admin article][ms-admin], [agent inside a plan][ms-in-plan], [chat limitations][ms-chat-limits]. | The Premium view controls further restrict space permissions. Creator or contributor role and underlying space access still matter. Atlassian documents that restricted views behave as Open on a downgrade to Free or Standard. AI access is a separate organization control. Tenant enforcement is Unknown. [View permissions][jpd-views], [AI administration][jpd-admin]. |
| Export, history and change audit | Reports in group-shared Basic or Premium plans require at least 10 tasks in the cited in-plan workflow. Reports appear in Loop and the group's SharePoint site stores the resulting Loop files. The plan comparison lists Excel plan export in both tiers and task history in Premium. AI-action audit retention, rollback and source-preserving export are Unknown. [Agent inside a plan][ms-in-plan], [plan comparison][ms-plans]. | Creators can export list views to CSV, with reactions and Atlas fields outside that documented export. The separate Excel workflow omits delivery progress, delivery status and custom formulas. Complete insight, decision and AI-action history portability is Unknown. [Export documentation][jpd-export]. |

## Six territories

| Territory | Inclusion decision and remaining gap |
| --- | --- |
| APP-C25.01 Project and task coordination | Include AI drafts and edits attached to work records. Documented for Planner in the scoped surfaces above. Third-party sync behavior is Unknown. [Planner chat limitations][ms-chat-limits]. |
| APP-C25.02 Product discovery and requirements | Include AI-assisted drafting in the idea or requirements workflow. Jira Product Discovery documents draft generation on ideas. Formal requirements validation and approval are Unknown. [Jira Product Discovery AI][jpd-ai]. |
| APP-C25.03 Roadmapping and portfolio planning | Include AI tied to scoped roadmap or portfolio decisions. Jira Product Discovery documents plan-conditioned roadmapping and formula fields. AI roadmap generation and cross-project portfolio optimization are unexamined. [Product licensing][jpd-license], [formulas][jpd-formulas]. |
| APP-C25.04 User feedback synthesis | Include scoped summaries connected to product feedback. The Jira Product Discovery guide documents summaries of insight descriptions. Coverage across an entire feedback corpus and source retention are Unknown. [AI guide][jpd-ai], [insights][jpd-insights]. |
| APP-C25.05 Team collaboration and status reporting | Include plan-scoped AI status synthesis. Planner documents reports for the group-shared workflow above. External audience access and report completeness are Unknown. [Agent inside a plan][ms-in-plan]. |
| APP-C25.06 Resource and delivery planning | Include AI-assisted allocation or forecasting when the input, method and scope are evidenced. The current leads establish workload views and delivery progress calculations. AI resourcing and calibrated delivery predictions are unexamined. [Planner plan comparison][ms-plans], [Jira Product Discovery field reference][jpd-fields]. |

## Source use, access and pricing

These are original short factual paraphrases with links under the research source policy. The Microsoft terms page inspected here is dated 2022-02-07. Atlassian's support footer points to its Customer Agreement. The 2026-12-12 reads leave source, field and intended-use decisions pending for public directory display, export, redistribution, automated collection and reuse of text, images or product outputs. Hold the corresponding projections until the responsible source-use reviewer records the exact material, applicable terms and intended use. [Research source policy][source-policy], [Microsoft Terms of Use][ms-terms], [Atlassian Customer Agreement][jpd-terms].

The Planner license condition and Jira Product Discovery creator billing unit describe eligibility and the billing unit respectively. Current amounts, currency, billing interval for a selected offer and regional access remain Unknown. The permission and storage observations above apply to the specified operation. Retention, residency, full data flow and assistive-technology behavior for each scoped operation remain Unknown. [Planner license and storage][ms-in-plan], [Jira Product Discovery licensing][jpd-license], [AI administration][jpd-admin].

## Prior evidence and receiving work

The two product hosts in this sample are unresolved category leads. Zero products are admitted, independently measured, cleared for publication or delivered by this note. The coverage ledger holds the canonical count. The separate category manifest and matching APP-C25 ledger row need an atomic integration, with checked dates and current evidence distinguished from earlier sightings. [Coverage ledger][ledger].

The November 18 GanttReady and Leantime packet, its six-sighting reconciliation, the earlier Asana/Rovo/Linear/monday.com leads, the Aha!/Productboard entitlement and rights conflicts, and the ClickUp forecast and permissions report remain historical evidence at their recorded dates. Resolve aliases and source-use gaps before counting any of those sightings alongside this sample. The Productboard rights flag remains open. [Initial packet][old-packet], [survey supplement][old-survey], [reconciled packet][old-reconciled], [Aha! and Productboard report][old-roadmap], [ClickUp report][old-clickup].

The next research pass needs tenant, plan and role conditions and dated entitlement evidence for the high-impact unknowns, especially restricted-view downgrade and agent-surface selection. Record the exact factual and source-use decisions before proposing eligible fields or exports. Any future Catalog Pipeline or website handoff needs the immutable category revision, canonical IDs, withheld fields and receiving decision. Consumer receipt remains pending. [Handoff policy][handoffs].

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/40
[domain]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/5
[program]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509
[t1]: https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/research/T1-model-selection
[t4]: https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/research/T4-agents-integrations
[market]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/47
[ms-in-plan]: https://support.microsoft.com/en-us/planner/copilot/access-planner-agent
[ms-chat]: https://support.microsoft.com/en-us/planner/what-is-planner-agent-in-copilot
[ms-chat-limits]: https://support.microsoft.com/en-us/planner/planner-agent-limitation
[ms-admin]: https://learn.microsoft.com/en-us/Planner/turn-off-planner-agent
[ms-plans]: https://support.microsoft.com/en-us/planner/compare-microsoft-planner-basic-vs-premium-plans
[ms-terms]: https://www.microsoft.com/en-us/legal/terms-of-use
[jpd-license]: https://www.atlassian.com/licensing/jira-product-discovery
[jpd-ai]: https://support.atlassian.com/jira-product-discovery/docs/explore-atlassian-intelligence-in-jira-product-discovery/
[jpd-admin]: https://support.atlassian.com/organization-administration/docs/manage-rovo-access/
[jpd-delivery]: https://support.atlassian.com/jira-product-discovery/docs/link-an-idea-to-a-jira-issue/
[jpd-insights]: https://support.atlassian.com/jira-product-discovery/docs/what-are-insights/
[jpd-formulas]: https://support.atlassian.com/jira-product-discovery/docs/expression-based-formulas/
[jpd-fields]: https://support.atlassian.com/jira-product-discovery/docs/jira-product-discovery-fields-reference/
[jpd-views]: https://support.atlassian.com/jira-product-discovery/docs/view-permissions/
[jpd-export]: https://support.atlassian.com/jira-product-discovery/docs/export-jira-product-discovery-data/
[jpd-terms]: https://www.atlassian.com/legal/atlassian-customer-agreement
[source-policy]: https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/research/T0-configuration/catalog-data-sources.md
[ledger]: ../../coverage/ledger.json
[handoffs]: ../../docs/HANDOFFS.md
[old-packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/40#issuecomment-6964669089
[old-survey]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/40#issuecomment-6977505287
[old-reconciled]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/40#issuecomment-6980285641
[old-roadmap]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/40#issuecomment-7028525682
[old-clickup]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/40#issuecomment-7083651381
