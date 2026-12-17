# APP-C23 — Customer support and contact centers

Partial decision record for [applications #38](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/38) under [APP-D04](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/5). Use it to compare AI support workflows by channel, human handoff, and the event the provider meters. Keep the subcategory definitions and the application contract as the basis for admission.

## Survey scope

The survey covers three previously identified product families: Intercom, Zendesk, and Amazon Connect Customer. It is a purposive follow-up to the November notes, bounded to publisher-controlled English-language help, administration, security, and pricing pages available without signing in. Access and cutoff were **2026-12-12 UTC**. The English pages include US-English Zendesk help and AWS's public pricing page. Country-specific availability, contracts, currencies, and behavior in other languages remain Unknown. The survey stops at these three families and the cited pages. Extend it by sampling additional families and locales against these same fields, starting with the historical leads listed below.

An identifiable product or independently discoverable module qualifies for inspection when the source describes a material AI-assisted service workflow. Plain messaging, a knowledge base used without AI, and a generic model or connector on its own fall outside this scope. Amazon Bedrock is a disclosed model service behind Connect's AI agents. Route it to the existing [T1 model/provider research](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/research/T1-model-selection) and route separately identifiable tooling or integrations to [T4](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/research/T4-agents-integrations). No exact component record or [market-workstream](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/49) evidence was matched for import in this pass. [AWS AI agent overview][A1].

## Candidate relationships

| Product family and operator | Scoped surfaces | Identity work pending |
| --- | --- | --- |
| Intercom Helpdesk and Fin AI Agent, operated by Intercom | Fin handles customer-facing service. Copilot assists support teammates. Fin Voice has separately documented usage controls. | The survey groups these surfaces under one family. Standalone Fin deployments, SKU relationships, effective workspace entitlement, and release pins remain unresolved. [Intercom feature overview][I1], [Intercom usage guide][I4]. |
| Zendesk Suite or Support, operated by Zendesk | The current Zendesk AI agents experience covers customer-facing service. Copilot intelligent triage classifies incoming tickets. Each configured AI agent in the new experience is single-channel. | Keep legacy Essential agents, current AI agents, Copilot entitlements, and the Voice and Contact Center configurations distinct. The separately described Forethought suite is outside this survey and needs its own identity check. [Zendesk AI agent overview][Z1], [Zendesk migration guide][Z2], [Zendesk intelligent triage announcement][Z3], [Zendesk voice AI guide][Z4]. |
| Amazon Connect Customer, operated by AWS | AI agents support self-service and assist human agents. Conversational analytics is a capability of the contact-center product. Configured agents and agent versions belong to that product. | Preserve the distinction between Customer Basic and the documented commercial Customer offering. Effective instance configuration, agent version, regions, and older Amazon Q in Connect identities need separate reconciliation. [AWS AI agent overview][A1], [AWS agent version guide][A2], [AWS analytics guide][A4], [AWS pricing][A6]. |

## Six research territories

| Territory | Included workflow and checked lead | Boundary or next evidence |
| --- | --- | --- |
| APP-C23.01 Support chat assistants | Customer-facing AI support answers and handoff. Fin chat, Zendesk messaging, and Connect Customer chat self-service appear in the checked documentation. [Intercom escalation guide][I3], [Zendesk AI agent overview][Z1], [AWS AI agent overview][A1]. | Omnichannel continuity, queue availability, and completed handoff rates are Unknown. |
| APP-C23.02 Voice service agents | A caller can interact with an AI agent where the voice offering and routing are configured. Zendesk Voice and Contact Center and AWS voice self-service are documented. [Zendesk voice AI guide][Z4], [AWS AI agent overview][A1]. | Carrier, region, configured language, and the accessibility and quality of the handoff remain Unknown. Basic call routing alone is outside scope. |
| APP-C23.03 Agent assist and quality review | In-workspace AI recommendations for human agents qualify. Intercom Copilot uses separately controlled knowledge sources. AWS documents reference links and tool authorization in agent assist. [Intercom knowledge guide][I2], [AWS AI agent overview][A1], [AWS permissions guide][A3]. | Review model-scored quality evaluations separately from recommendations. Human agreement with scores and access to supporting evidence remain Unknown. |
| APP-C23.04 Ticket triage and response | Classification or AI-assisted response inside ticket work qualifies. Zendesk distinguishes classifying incoming tickets from using classifications in routing rules. [Zendesk intelligent triage announcement][Z3]. | Routing accuracy, reply acceptance, and when a reviewer must intervene remain Unknown. A classification alone does not establish any response or assignment. |
| APP-C23.05 Help-center self-service | Grounded customer service answers qualify. Fin and Zendesk AI agents document answers based on configured sources. [Intercom knowledge guide][I2], [Zendesk AI agent overview][Z1]. | End-user citations, freshness by connector, and access-filter behavior across languages and channels remain Unknown. A static help center is outside scope. |
| APP-C23.06 Contact-center analytics | AI analysis of contacts qualifies. AWS documents conversational analytics and generative summaries under configured contact flows. [AWS analytics guide][A4]. | Benchmark accuracy and like-for-like comparisons across transferred contacts remain Unknown. Plain volume reporting is outside scope. |

## Comparison findings

Capability, configuration, and metering below are **Documented, primary publisher documentation, source checked, unverified**. The Intercom security page contains a **vendor claim**, graded separately. The stated conditions identify the documented feature or configuration. Exact tenant versions and entitlements remain Unknown.

| Field | Scoped finding and decision implication |
| --- | --- |
| Channel and escalation | Intercom's Fin chat describes an escalation offer and separate behavior when the deployment has no human routing target. Fin Voice follows its configured voice escalation path. Zendesk documents messaging, email/web form, and voice at the product level, with one channel per agent in the new experience. In Zendesk Voice, Talk Partner Edition is an explicit exception to voice AI availability. AWS describes voice/chat customer self-service separately from human agent assistance on calls, chats, tasks, and emails. Compare the configured workflow and channel when evaluating coverage. [Intercom escalation guide][I3], [Zendesk AI agent overview][Z1], [Zendesk migration guide][Z2], [Zendesk voice AI guide][Z4], [AWS AI agent overview][A1]. |
| Knowledge grounding and citations | For Fin, Intercom describes near-immediate indexing for native articles and snippets and weekly refresh for content synced from public URLs. Macros are documented as a Copilot source with their own eligibility conditions. AWS describes links to documents and articles in responses shown to human agents. Zendesk describes answers from connected knowledge. End-user citation visibility and the correctness or freshness of a specific answer remain Unknown. [Intercom knowledge guide][I2], [AWS AI agent overview][A1], [Zendesk AI agent overview][Z1]. |
| Action permissions and human handoff | Zendesk's July 2026 rollout adds intelligent triage classifications to Suite and Support Professional and above after setup. Using those classifications in workflows requires the Copilot add-on. AWS says that human agent assistance checks tool invocations against both the configured AI agent and human agent permissions. Business context retrieved before reasoning uses the current contact and session identity for the underlying data. The source documents these as separate controls. Evidence for autonomous self-service approval requirements and action effectiveness remains Unknown. [Zendesk intelligent triage announcement][Z3], [AWS permissions guide][A3]. |
| Customer-data retention and isolation | AWS distinguishes redacted output from any original analysis artifacts retained by the selected redaction configuration. AWS describes redaction as fallible and documents Amazon S3 access to stored outputs. Intercom says its contracts prohibit external AI providers from training on customer data and reports that those providers retain no customer data after generating an output. The same page describes separately scoped Fin fine-tuning with anonymized customer data and an opt-out. These Intercom statements are vendor claims. Workspace retention and deletion, Zendesk's AI-agent retention terms, and tenant-isolation evidence for the three families remain Unknown. [AWS redaction guide][A5], [Intercom security page][I5]. |
| Pricing meters and operational limits | Intercom's Fin outcome meter counts full resolutions and human handoffs made under a configured Procedure. A usage alert only notifies. A hard limit routes new conversations to configured handover and existing conversations on the next customer interaction, with possible threshold variance and a contractual minimum. The Fin Voice cap applies to outcomes. Telephony charges are separate. Zendesk documents traditional billing per automated resolution, a tiered resolution allowance for eligible AI-enabled Suite subscriptions purchased or renewed after May 18, 2026, and early-access Outcome AI Platform pricing. Traditional billing counts qualifying AI resolutions without human escalation. Only the *Verified resolution* tier draws from the tiered allowance. To qualify, the interaction must end without a request for further assistance and pass Zendesk's model review. Zendesk tracks contained resolutions and assisted escalations in separate tiers. Voice charges depend on the voice product and configuration. AWS's published Connect Customer pricing uses voice service time plus communications charges and charges for chat messages sent or received. These units do not share a denominator. Actual plan, regional charges, currency, taxes, contractual allowances, and total cost remain Unknown. [Intercom usage guide][I4], [Zendesk AI agent overview][Z1], [Zendesk pricing model guide][Z5], [Zendesk resolution-tier guide][Z6], [Zendesk Outcome AI Platform guide][Z7], [Zendesk voice AI guide][Z4], [AWS pricing][A6], [AWS pricing appendix][A7]. |

For Connect Customer analytics, AWS documents that a transfer can create a second contact ID. Analytics on the transferred contact depends on the transfer configuration. The guide specifically says that queue-to-queue transfers copy the analytics configuration. For flows that execute multiple analytics blocks, AWS documents first-block selection for real-time analytics and last-block selection for post-call analytics. Its Customer Basic exception limits analytics for automated interactions to post-contact. Keep conversation, contact segment, and handoff as distinct units when defining a denominator. The documents do not measure deflection, satisfaction, or end-to-end resolution. [AWS analytics guide][A4].

## Coverage and receiving decisions

This pass checked **three of three preselected families**, each with a documented AI workflow. These are provisional family groupings. This note contributes **zero admitted product records** and **zero machine-linked candidate sightings**. It provides no reviewed pricing record, independent product measurement, approved projection, or publication receipt. The category still needs a deduplicated candidate manifest and coordinated coverage entry. Multiple surfaces in one family and overlap among the six territories cannot be summed as products.

Earlier evidence remains at its original date and scope. The [November 18 Chatwoot/Captain packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/38#issuecomment-6964667611), [November 19 Intercom/Zendesk/Genesys note](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/38#issuecomment-7003850540), [November 19 analytics comparison](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/38#issuecomment-7015565813), [November 22 AWS controls note](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/38#issuecomment-7082805247), and [November 23 Gorgias/Fin comparison](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/38#issuecomment-7093393542) are separate evidence frames. Reconcile them by operator, product, feature, and effective offering before adding sightings. Chatwoot, Genesys, Gorgias, NiCE, Talkdesk, and Five9 were not rechecked in this pass.

Collection was limited to public documentation reads and original summaries with source links. Intercom's help identifies its fuller AI legal and security guide as workspace-only. That guide and customer-specific terms were not accessed. Field-by-field permission for public display, caching, export, and redistribution remains unresolved, including for source text, prices, logos, and media. Product checks, customer data, and channel-specific accessibility testing were outside the survey. [Intercom AI Engine help][I6], [repository source-use policy](../../THIRD_PARTY_RIGHTS.md).

The category researcher can next reconcile source dates and identities into a manifest and coordinate its ledger row. The factual review, field-specific source-use review, and actual receiving decisions stay separate. This note changes no contract or consumer artifact and supplies no evidence of a catalog, export, or website handoff. Keep #38 open pending the remaining acceptance criteria.

## Primary source register

All links below were read on **2026-12-12 UTC**. These are living documentation pages. The named product and experience identify scope where a numerical release was not published or not determined.

| Ref | Publisher and document | Relevant scope |
| --- | --- | --- |
| I1 | [Intercom feature overview][I1] | Intercom Helpdesk, Fin, Copilot, and workflow distinctions |
| I2 | [Intercom knowledge guide][I2] | Knowledge source access and refresh by surface |
| I3 | [Intercom escalation guide][I3] | Fin chat and voice escalation configuration |
| I4 | [Intercom usage guide][I4] | Fin outcomes and Fin Voice usage controls |
| I5 | [Intercom security page][I5] | Vendor statements on provider retention and Fin fine-tuning |
| I6 | [Intercom AI Engine help][I6] | Scope and public access limit of the linked AI legal and security guide |
| Z1 | [Zendesk AI agent overview][Z1] | Current AI agents and legacy distinctions |
| Z2 | [Zendesk migration guide][Z2] | New per-channel AI agent experience and legacy migration |
| Z3 | [Zendesk intelligent triage announcement][Z3] | Professional-and-above classification rollout, announced June 3, 2026 |
| Z4 | [Zendesk voice AI guide][Z4] | Zendesk Voice and Contact Center configurations and billing qualifications |
| Z5 | [Zendesk pricing model guide][Z5] | Account scope for traditional automated resolutions, resolution tiers, and outcome pricing |
| Z6 | [Zendesk resolution-tier guide][Z6] | Allowance deductions and conversation classification in the tiered model |
| Z7 | [Zendesk Outcome AI Platform guide][Z7] | Early-access status and outcome pricing scope |
| A1 | [AWS AI agent overview][A1] | Customer self-service and human agent assist |
| A2 | [AWS agent version guide][A2] | Configured AI agents and agent versions |
| A3 | [AWS permissions guide][A3] | Human agent workspace authorization and business context access |
| A4 | [AWS analytics guide][A4] | Conversational analytics by contact, flow, and channel |
| A5 | [AWS redaction guide][A5] | Optional redaction and stored analytics artifacts |
| A6 | [AWS pricing][A6] | Published Connect Customer rates and units |
| A7 | [AWS pricing appendix][A7] | Conditions on channel meters and communications charges |

[I1]: https://www.intercom.com/help/en/articles/9638929-leveraging-ai-and-automation
[I2]: https://www.intercom.com/help/en/articles/9440354-knowledge-sources-to-power-ai-agents-and-self-serve-support
[I3]: https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules
[I4]: https://www.intercom.com/help/en/articles/8991894-how-to-see-and-manage-your-usage
[I5]: https://www.intercom.com/security
[I6]: https://www.intercom.com/help/en/articles/9929230-the-fin-ai-engine
[Z1]: https://support.zendesk.com/hc/en-us/articles/6970583409690-About-AI-agents
[Z2]: https://support.zendesk.com/hc/en-us/articles/10543162665242-Migrating-to-the-new-AI-agents-experience
[Z3]: https://support.zendesk.com/hc/en-us/articles/10745493624730-Announcing-Copilot-intelligent-triage-for-Professional-plans-and-above
[Z4]: https://support.zendesk.com/hc/en-us/articles/10169333291290-About-voice-AI-agents
[Z5]: https://support.zendesk.com/hc/en-us/articles/11504709759898-How-can-I-tell-which-pricing-model-I-have
[Z6]: https://support.zendesk.com/hc/en-us/articles/9570369117338-About-automated-resolution-tiers
[Z7]: https://support.zendesk.com/hc/en-us/articles/11212432066330-About-Outcome-AI-Platform-plans-EAP
[A1]: https://docs.aws.amazon.com/connect/latest/adminguide/connect-ai-agent.html
[A2]: https://docs.aws.amazon.com/connect/latest/adminguide/create-ai-agents.html
[A3]: https://docs.aws.amazon.com/connect/latest/adminguide/ai-agent-security-profile-permissions.html
[A4]: https://docs.aws.amazon.com/connect/latest/adminguide/enable-analytics.html
[A5]: https://docs.aws.amazon.com/connect/latest/adminguide/sensitive-data-redaction.html
[A6]: https://aws.amazon.com/products/connect/customer/pricing/
[A7]: https://aws.amazon.com/products/connect/customer/pricing/appendix/
