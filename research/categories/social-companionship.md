# APP-C47 — Social, companionship and community applications

Status: partial research for [issue #62][issue].

## Decision and survey

Include an identifiable product, discoverable module or software-delivered service when primary evidence describes an AI-assisted workflow for social interaction, community, companionship or personal expression. Record the application and its operator, features, offering, release and model relationships separately. Route model components and avatar assets to their own research. Cross-link game-centered workflows to APP-C19 and wellness claims to APP-C45. Simulated relationships leave human identity, therapeutic effectiveness and emotional safety Unknown. [Category taxonomy][taxonomy]

On **2026-12-12 UTC**, this pass inspected topic summarization in self-hosted Discourse `v2026.11.0`. The Git tag resolves to commit `d452f325649fb2daae49cdc103180b10a3bd0f14`. The source set includes the publisher’s English-language plugin files at that commit and the pinned handoff notice in the former plugin repository. The original raw-file retrieval returned HTTP 403. The source checks used the publisher’s Git objects. The survey stopped after checking application identity, the member-facing summary, and the deployment and data boundaries the release documents. Country availability, localized behavior, hosted offerings and site-specific settings remain Unknown. [Pinned plugin tree][release] · [Former repository notice][migration]

## Research territories

| Territory | Evidence and remaining gap |
| --- | --- |
| APP-C47.01 · AI companions | Earlier reports preserve Replika and Kindroid leads and distinguish the two Nomi-branded services. This pass leaves companion identity disclosure and age controls unexamined. [Companion report][companions] · [Earlier source restrictions][reconciliation] |
| APP-C47.02 · Character and roleplay chat | The original packet records SillyTavern as an LLM frontend. The publisher supplement preserves a separate Character.AI lead. The roleplay workflow, product/module boundaries and current creator controls need separate checks. [Original packet][packet] · [Publisher supplement][publishers] |
| APP-C47.03 · Community assistance and moderation | This pass documents a Discourse topic-reading workflow below. Earlier reports retain Discord AutoMod’s unresolved AI qualification, the ToxMod and GGWP leads, and the distinction between moderation interfaces and detection APIs. Effectiveness and appeals remain open. [Prior reconciliation][reconciliation] · [Voice and managed moderation][managed] · [Moderation software report][moderation] |
| APP-C47.04 · Social communication assistance | The earlier report records Poised’s publisher-reported retirement, the separately branded Saga workflow and Yoodli’s practice features. Present offers, consent behavior and outcome evidence remain open in this pass. [Communication report][communication] |
| APP-C47.05 · Virtual identity and expression | The earlier Lensa and Reface report distinguishes personal-expression features and feature-specific retention disclosures. Current mobile policy applicability and output rights remain open. [Expression report][expression] |
| APP-C47.06 · Family and relationship organization | Earlier notes retain Ohai.ai, the FamilyWall integration and a Maple lifecycle lead. Module identity, current availability and household-data controls remain open. [Family-organization report][family] |

The November receipts retain their original observation dates, failed or deferred reads, and review scopes. Treat them as prior leads for reconciliation. [Original packet][packet] · [Publisher supplement][publishers] · [Historical review receipt][historical] · [Prior reconciliation][reconciliation]

## APP-C47.03 · Discourse topic summaries

**Identity and evidence grade.** The former Discourse AI repository points to the plugin shipped with Discourse core. The provisional identity is the Discourse forum application with its bundled AI topic-summary workflow. The former repository, configured summarization agent and model are linked to that workflow as distribution history and components. Independent offering or module identity remains pending under the local inclusion method. The claims below are **Documented** in publisher files, checked on 2026-12-12 for the pinned self-hosted release. Independent measurement and deployment-specific verification remain pending. [Former repository notice][migration] · [Plugin overview][plugin] · [Generation source][generation] · [Inclusion issue][identity]

| Comparison field | Documented finding and limits |
| --- | --- |
| Interaction and identity disclosure | A summarizable forum topic can show a control that opens a generated topic summary. The summary panel’s English footer identifies the summary as AI-generated when the summary date is available. Disclosure in other locales and surfaces remains Unknown. [Topic interface][trigger] · [Summary panel][panel] · [English interface labels][labels] |
| Age, moderation and safety controls | The shipped settings default the plugin and topic summarization to off. Generation requires a configured summarization agent and an available model. The controller checks topic visibility and permission to see the summary. Age-specific controls, moderation accuracy and the safety of generated summaries remain Unknown. [Release settings][settings] · [Generation source][generation] · [Summary controller][controller] |
| Memory, consent and deletion behavior | The generation path can reuse an outdated cached summary created within the preceding hour. Some edits to already summarized posts can prompt earlier regeneration. Consent, processor retention, removal of stored summaries and backup deletion remain Unknown. [Summary cache][cache] |
| Community and human escalation options | The summary opens in the forum topic’s interface. This is evidence of a community reading aid. Staff escalation, appeal handling and response commitments remain Unknown. [Topic interface][trigger] · [Summary panel][panel] |
| Content rights and monetization design | The topic interface checks feature-credit status for signed-in readers outside embedded views. A reported hard limit can disable the summary button when the topic has no cached summary. Billing units, hosted plan entitlements, self-hosting and inference costs, and rights to inputs, summaries or their reuse remain Unknown. [Topic interface][trigger] |

## Rights, accounting and next decision

The record contains original summaries and source locators. Source-use decisions for display, caching, export and redistribution remain pending for each field and intended use. Privacy and accessibility outcomes remain Unknown. [Research workflow][workflow]

This pass records one unresolved workflow lead from one release and admits zero distinct products. Market coverage remains Unknown. Full issue acceptance still needs identity reconciliation with the November receipts, the candidate manifest and coverage ledger, a scoped source-use decision, and any affected receiving decision. Review applies to the exact submitted revision. [Issue #62][issue] · [Coverage ledger][ledger] · [Receiving handoffs][handoffs]

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62
[identity]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/64
[taxonomy]: ../../taxonomy/README.md#consumer-assistive-and-autonomous-applications
[packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-6964639877
[publishers]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-6974641525
[historical]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-6980293529
[reconciliation]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-6980452587
[companions]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-7089294264
[managed]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-7030375166
[moderation]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-7120324686
[communication]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-7103923472
[expression]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-7158512067
[family]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/62#issuecomment-6987812689
[release]: https://github.com/discourse/discourse/tree/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai
[migration]: https://github.com/discourse/discourse-ai/blob/05f827644cb6841a3a8e086383f94ca77457f726/README.md
[plugin]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai/README.md
[generation]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai/lib/summarization.rb#L6-L20
[trigger]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai/assets/javascripts/discourse/connectors/topic-map-expanded-after/ai-summary-trigger.gjs#L44-L109
[labels]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/config/locales/client.en.yml#L3115-L3130
[settings]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai/config/settings.yml
[controller]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai/app/controllers/discourse_ai/summarization/summary_controller.rb#L8-L37
[cache]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai/app/services/discourse_ai/topic_summarization.rb#L24-L84
[panel]: https://github.com/discourse/discourse/blob/d452f325649fb2daae49cdc103180b10a3bd0f14/plugins/discourse-ai/assets/javascripts/discourse/components/modal/ai-summary-modal.gjs#L184-L247
[workflow]: ../../docs/RESEARCH_WORKFLOW.md
[ledger]: ../../coverage/ledger.json
[handoffs]: ../../docs/HANDOFFS.md
