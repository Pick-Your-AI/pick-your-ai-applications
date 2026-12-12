# APP-C28 Legal work, contracts and e-discovery

Revision 0.1 · Partial category research · Source cutoff 2026-12-12 UTC. [Issue #43][issue]

## User decision and survey scope

Compare AI-assisted legal research, contracting, discovery, matter work, intellectual property and legal operations. Identify which sources the tool works from, what a person can inspect or revise, which actions can affect matter data, and what the selected offering allows.

Include a recognizable end-user product or independently identifiable module when the publisher describes material AI assistance for a legal task. Group rebrands, entry points and embedded features with their working product identity. A hosted plan, software release, operator, underlying model and integration adapter each need their own evidence. Route models and adapters to existing T1 and T4 records where an exact match is sourced. The market research retains its own evidence and dates. [Application contract][contract] · [T1][t1] · [T4][t4] · [Market feature matrix][market]

The fixed sample uses seven product leads from the November issue history and one public corpus as an exclusion check. On 2026-12-12 UTC we read English-language publisher help, product and terms pages, a public project README and the U.S. Government Publishing Office collection description. The frame is primarily U.S.-facing documentation, with Canada and the EU recorded only where a cited document specifies them. Page language and access give no evidence of interface locale, product entitlement or legal jurisdiction. The sample stops at these eight entries and their cited documents. Expand with a dated round when a named jurisdiction, language or deployment is material to the comparison, and retain any unavailable document with its access outcome. [November pilot][pilot] · [Four-lead packet][packet] · [Patent workflow supplement][ip-history] · [Matter and operations supplement][matter-history]

## Territory and identity decisions

These are working identities. Build numbers, current tenant entitlement and legal operator details are Unknown where the sources do not specify them. Multiple rows can reference a single candidate.

| Territory | Lead and identity boundary | Remaining scope |
| --- | --- | --- |
| APP-C28.01 Legal research | Thomson Reuters offers **CoCounsel Legal** as a bundle that includes Westlaw Advantage, Practical Law Dynamic Tool Set and CoCounsel Essentials. Essentials is also offered separately for document work. Treat the suite and its separate offerings as relationships within this working entry. [CoCounsel plans][tr-plans] | Which courts, authorities and dates each offering covers, and how an account can verify whether a cited authority is current. |
| APP-C28.02 Contract drafting and review | **Ironclad Contract Review Agent** is the renamed **Jurist**, a specialized agent reachable from several Ironclad surfaces. **LQ.AI** is a separate self-hostable project from LegalQuants. Its README distinguishes shipped contract playbooks and tabular review from deferred in-Word editing features. [Ironclad overview][iron-review] · [LQ.AI README at source commit][lq] | Export fidelity, tracked-change acceptance, audit retention and applicable contract terms. |
| APP-C28.03 E-discovery and investigations | **Relativity aiR** is the renamed **RelativityOne** platform. **aiR Review**, formerly **aiR for Review**, and **Privilege**, formerly **aiR for Privilege**, are separately documented within that platform. Track module and entitlement separately in one working Relativity entry. [Relativity release notes][rel-release] · [aiR Review guide][rel-review] · [Privilege guide][rel-priv] | Collection, preservation holds, production of documents and defensibility remain outside this sample. |
| APP-C28.04 Matter and case assistance | **Clio Work** can run on its own or within **Clio Manage**. **Vincent AI** is the assistant in Work. The in-Manage route requires administrator activation and an assigned Work license. **LOIS** is Filevine's AI assistant and is documented in both the Console and a Filevine side panel. [Clio Work overview][clio-work] · [Clio Manage integration][clio-manage] · [Filevine LOIS guide][fv-lois] | Account-specific action permissions, confirmation, undo and desktop accessibility. |
| APP-C28.05 Intellectual property workflows | **IPRally** documents **Smart Search** as a feature of its patent-work product. It replaced **Image Search** on 2025-12-16. Its guide describes an editable AI-generated search query and requires AI Assistants to be enabled. Count the feature and its predecessor within one working IPRally entry. [IPRally Smart Search guide][ip-search] | Patent-office and language coverage, record-level traceability and search relevance. Trademark workflows and prosecution or filing assistance were unexamined. |
| APP-C28.06 Legal operations | Ironclad documents a distinct **Intake Agent** for extracting uploaded contract details into intake fields. Filevine describes **LOIS** project updates alongside reporting and information requests. These workflows extend the Ironclad and Filevine entries above. [Ironclad credit guide][iron-credits] · [Filevine LOIS guide][fv-lois] | Matter-spend, outside counsel management and legal billing comparisons were unexamined. Tenant-level write permissions and export remain Unknown. |

**Excluded from application intake.** GovInfo's U.S. Courts Opinions collection provides access to opinions from selected courts. It is a reference corpus in this survey. Standalone legal texts and patent records belong with their source collections. Base models and connectors can supply evidence for a product relationship under the local contract. [GovInfo collection guide][govinfo] · [Application contract][contract]

## Comparison evidence

Each row was checked on 2026-12-12 UTC. Source dates below refer to visible document metadata or the dated event the document describes. Undated and relative-update pages are mutable. **Primary documentation** means a publisher description of its own workflow, offer or policy. **Vendor claim** marks publisher representations about security or behavior that would require independent evidence. Runtime results, independent measurements and estimates are absent from this sample.

| Comparison field | Scoped observation and evidence grade | What remains Unknown |
| --- | --- | --- |
| Jurisdiction and source coverage | **Primary documentation.** Thomson Reuters' undated U.S.-facing plans and in-house research pages name Westlaw and Practical Law for the CoCounsel Legal bundle. The separate Essentials listing describes AI document analysis and drafting. IPRally's 2025-12-22 guide documents patent search within Smart Search for accounts with AI Assistants enabled. [CoCounsel plans][tr-plans] · [CoCounsel research workflow][tr-research] · [IPRally Smart Search guide][ip-search] | Exact court or patent-office coverage, historical depth, language coverage and account-specific access. |
| Citation and authority traceability | **Primary documentation of the workflow.** Thomson Reuters describes links to legal research sources in CoCounsel Legal. Relativity's 2026-12-11 aiR Review guide describes citations to the documents under review and comparison with human review results. These refer to different evidence objects. The same Relativity guide says the product itself was tested primarily on English-language documents. [CoCounsel research workflow][tr-research] · [aiR Review guide][rel-review] | Citation accuracy, source currency, completeness of supporting passages, and performance on other languages. |
| Privilege and confidential-data controls | **Primary documentation.** On 2026-12-11, the aiR Review guide limits its phased Confidential Business Information analysis to U.S. and EU data zones. The 2026-12-09 Privilege guide describes a separate workflow that suggests privilege classifications and draft log entries for human review. The 2026-11-20 Clio guide describes the Manage/Grow firm-level AI setting in the unified interface, which rolls out in stages. It says the setting stays enabled when the firm's license includes AI features. Clio Work sits outside that setting. **Vendor claim.** Clio's 2026-07-21 Canadian Work guide distinguishes Canadian storage at rest for firms on that server from temporary processing of Vincent requests, which may occur outside the account region. [aiR Review guide][rel-review] · [Privilege guide][rel-priv] · [Clio AI controls][clio-controls] · [Clio Work Canadian residency][clio-ca] | Legal privilege, tenant-specific region and retention, applicable data-processing agreements and independently tested confidentiality controls. |
| Review, redlining and audit trail | **Primary documentation.** The current Ironclad guide describes reviewer-evaluated first-pass edits informed by a playbook or precedent and organization-dependent Word access. Filevine's 2026-11-18 LOIS guide says actions appear as generic API entries excluded from the default audit report. It lists firm-wide questions, document searches and the conversations themselves as outside the audit log. Clio's 2026-11-20 guide describes a rolling 90-day audit view for administrators on select plans. [Ironclad overview][iron-review] · [Filevine LOIS guide][fv-lois] · [Clio AI controls][clio-controls] | Final redline fidelity, completeness and integrity of exported audit evidence, and action confirmation or rollback for a specific account. |
| Matter/contract integrations and terms | **Primary documentation.** Clio's 2026-12-04 integration guide describes connecting Work to Manage matter data after activation and license assignment. Filevine's 2026-11-18 guide describes Filevine project roles and separate access rules for LOIS for Word. Ironclad's current guide limits pooled AI credits and usage reporting to production. In that scope, Contract Review Agent deducts credits once a year per user with access. Intake Agent deducts credits per completed action. Demo and sandbox usage consumes zero credits. Failed actions and actions stopped before completion consume zero task credits. IPRally's additional terms effective 2025-03-14 apply where generative AI is included in the subscription or enabled by opt-in and identify conditions for sending selected data to external services. [Clio Manage integration][clio-manage] · [Filevine LOIS guide][fv-lois] · [Ironclad credit guide][iron-credits] · [IPRally generative AI terms][ip-terms] | Exact integration versions, external processing configuration, effective price and included quotas for each applicable offering, tax and renewal terms, and portability of case or contract exports. |

The Relativity guide points to a signed-in Community article for detailed unit thresholds and included products. Those terms were outside the public read. Ironclad's former help locators redirected to the current guides cited here. The older issue entries retain their original dates. Accessibility conformance, supported assistive technology, prices in a specific currency and tested output quality remain Unknown for all surveyed offerings. [aiR Review guide][rel-review] · [November publisher reads][nov-read] · [Matter and operations supplement][matter-history]

## Coverage, source use and receiving decisions

The note's denominator is eight manually reviewed entries, comprising seven unresolved product-family leads and one excluded reference collection. No market denominator was established. The APP-C28 row on the inspected base reports zero structured sightings and zero admitted products or offerings. Adding structured sightings requires the scoped candidate manifest and a reconciled ledger row together. The November offline packet records an earlier four-sighting denominator with different evidence dates. [Coverage ledger][ledger] · [Four-lead packet][packet]

The note contains original factual summaries and public reference links. Source-use decisions for commercial display, caching, export, API use and redistribution remain pending per source and field. Vendor descriptions, screenshots, case documents, patent-result compilations and prices are withheld from future projections pending the applicable decisions. The cited product terms describe service use and belong in that assessment. [Research workflow][workflow] · [Application contract][contract]

The next research pass needs a per-offering source and jurisdiction inventory, evidence for applicable document review and privilege controls, and an accountable reviewer for field-level use. Revise the provisional identities when release, subscription and operator evidence supports a decision. Record the separate non-author documentary review on the exact submitted commit. A later catalog-pipeline or website handoff needs an eligible projection, a pinned artifact and contract version, withheld-field reasons and an actual receiving decision. The present revision is documentary input to that process. [Review policy][review] · [Receiving handoffs][handoffs] · [Issue #43][issue]

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/43
[pilot]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/43#issuecomment-6964687543
[nov-read]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/43#issuecomment-6965159635
[packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/43#issuecomment-6969706841
[ip-history]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/43#issuecomment-7024008460
[matter-history]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/43#issuecomment-7086179780
[workflow]: ../../docs/RESEARCH_WORKFLOW.md
[contract]: ../../docs/APPLICATION_CONTRACT.md
[ledger]: ../../coverage/ledger.json
[review]: ../../docs/REVIEW_POLICY.md
[handoffs]: ../../docs/HANDOFFS.md
[t1]: https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/research/T1-model-selection/README.md
[t4]: https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/research/T4-agents-integrations/README.md
[market]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/49
[tr-plans]: https://legal.thomsonreuters.com/en/products/cocounsel-legal/plans
[tr-research]: https://legal.thomsonreuters.com/en/legal/research-corp
[iron-review]: https://support.ironcladapp.com/en-us/articles/18170681-contract-review-agent-overview
[iron-credits]: https://support.ironcladapp.com/en-us/articles/18170936-what-consumes-ai-credits
[lq]: https://github.com/LegalQuants/lq-ai/blob/2473577e884eafb76cbceb17d243e359c78b9f45/README.md
[rel-release]: https://help.relativity.com/RelativityaiR/Content/What_s_New/What_s_new_in_Relativity_aiR.htm
[rel-review]: https://help.relativity.com/RelativityaiR/Content/Relativity/aiR_Review/aiR_Review.htm
[rel-priv]: https://help.relativity.com/RelativityaiR/Content/Relativity/Privilege/Privilege.htm
[clio-work]: https://help.clio.com/hc/en-us/articles/48791655710235-Understand-Clio-Work
[clio-manage]: https://help.clio.com/hc/en-us/articles/49678282675099-Use-Clio-Work-From-Within-Clio-Manage
[clio-controls]: https://help.clio.com/hc/en-us/articles/58405816075547-Understand-AI-Data-Security-and-Compliance
[clio-ca]: https://help.clio.com/hc/en-us/articles/53337803186715-Understand-Clio-Work-Data-Residency-in-Canada
[ip-search]: https://help.iprally.com/en/articles/13104548-smart-search
[ip-terms]: https://www.iprally.com/legal/generative-ai-terms
[fv-lois]: https://support.filevine.com/hc/en-us/articles/51146162307611-Welcome-to-LOIS
[govinfo]: https://www.govinfo.gov/help/uscourts
