# APP-F03.01.T01 public source-class inventory

Refs [#104](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/104).
This bounded inventory reconciles previously recorded public references on
2026-12-12 UTC. It records which material can answer each research question and
where the earlier inspection stopped. All publisher access dates below belong
to the cited receipts. Selection for a future check conveys no permission to
collect, reproduce, cache, export or serve material.

The source-use decisions for specific materials, fields and operations belong
to APP-F03.01.T02. The application contract governs record and claim fields.
Shared evidence and source-rights decisions retain their original scope.
See the [application contract](../../docs/APPLICATION_CONTRACT.md),
[research workflow](../../docs/RESEARCH_WORKFLOW.md),
[research #41](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/41),
[research #60](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/60),
and [applications #105](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/105).

## Which source to select

| Class | Primary material and fields to look for | Scope to retain and limits |
| --- | --- | --- |
| Official product documentation and release notes | The operator's canonical product page for identity and documented workflow. Use versioned release notes and plan-specific documentation for release, platform and entitlement. | Record product versus module, release/channel, platform, plan, territory and date. Keep performance and capability assertions attributable to the vendor. |
| Publisher pricing and billing | The exact offer or plan selector for listed amounts and inclusions. Use the publisher's billing guide for meters, commitments, allowances, quota and overage mechanics. | Record currency, billing period, taxes, geography, effective date and cohort or promotion. Record quote-only or custom pricing when documented and leave the amount Unknown. A plan comparison can identify advertised plans without supplying a price. |
| Publisher terms and permissions | The operative product terms, addendum, license or material-specific notice for the selected artifact. A legal index can help identify the document. | Identify controller, document date or revision, region, account/role, covered material and clause. Separate site terms, service terms, branding, open-source code and third-party assets. Leave unreviewed linked agreements Unknown. |
| App store or marketplace | The listing for the exact publisher, app identifier, storefront, platform and date. Use publisher documentation for product claims and marketplace policy for the listing and its materials. | Keep store metadata, publisher description, store branding, developer artwork and user reviews distinct. A storefront says nothing about entitlement in another locale. |
| Publisher repository | The maintainer's versioned README, release/tag, license and notices. Inspect the exact path for the name, distribution or documented release it covers. | Preserve revision or blob ID when available. Assess docs, code, assets, release artifacts and third-party notices separately. Distinguish an end-user application from a library or integration. |
| Directory or catalog | The directory's own entry for discovery, including operator and listing date where available. Follow the lead to the original publisher for each product field. | Directory inclusion, ranking and compiled descriptions cannot establish product identity, functionality or reuse terms. |
| Review or evaluation write-up | The original author's dated account is primary for their reported experience and method. Identify the product, release, plan, platform and test conditions. | Record sponsorship and independence if established. Keep user text and images outside the inventory. A rating or unscoped experience provides no reproducible measurement. |
| Vendor submission or correction | A public submission can identify a candidate or correction and point to publisher materials. Select a primary reference for each resulting product claim. | Preserve the submitter's relationship and scope. A submission supplies neither independent evidence nor permission for the materials it mentions. |
| Public registry or model hub | The operator's exact entry/release for identifier and version. Use the publisher's repository and applicable package or asset notices for content and licensing. | Separate registry metadata, publisher declarations, distributions, application code, models and datasets. A verified link or displayed license remains a locator or declaration within its documented scope. |
| Benchmark publication | The original report and versioned protocol for the result it reports. Track the exact app/release, dataset/task, environment, metric and evaluator. | Keep vendor results, independent measurements and estimates distinct. Dataset/code/result reuse and applicability to other conditions each require separate evidence. |

## Selected references and retained gaps

This sample covers source selection using existing work. Every row retains
Unknown for applicable source-use permission. The two commercial examples
remain research leads with unresolved canonical application and offering IDs.
Each historical observation carries its own date and scope.

| Candidate or material | Previously recorded inspection and remaining scope | Original locators and receipt |
| --- | --- | --- |
| TaxGPT Research | CompleteDotTech's 2026-11-19 record identifies the Research product page for the described workflow, pricing for advertised plan differences, and Terms for service-specific clauses. The Terms showed a 2026-09-18 update date. The amount and price unit remain Unknown. The research page's geographic scope and the service-specific terms require separate review. Current terms and plan applicability are Unknown. | [Product](https://www.taxgpt.com/ai-tax-research), [plan comparison](https://www.taxgpt.com/pricing), [terms](https://www.taxgpt.com/legal/terms), [#41 receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/41#issuecomment-7021372831) |
| UiPath Delegate standalone | CompleteDotTech recorded a 2026-11-24 public read of release notes for Delegate 1.6.9 with Assistant 2026.10.0 on Windows and a separate usage/limits guide. The notes carry a 2026-11-12 date. The usage guide is a lead for allowance and metering. Price, currency and actual entitlement remain Unknown. The legal index was readable and the underlying agreement remained unread. | [Release notes](https://docs.uipath.com/delegate/standalone/2026.10/release-notes/2026-10-0), [usage and limits](https://docs.uipath.com/delegate/standalone/2026.10/user-guide/usage-and-limits), [legal index](https://www.uipath.com/legal/trust-and-security/legal-terms), [#35 receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/35#issuecomment-7132985547) |
| Jupyter AI repository | CompleteDotTech recorded a partial 2026-11-18 inspection for `sighting:d06-science-research-20261117`. The README heading bears on `identity.name`. The root LICENSE supports follow-up on the exact material. The receipt pins both blobs at commit `5b2d808cd04b32cef3309bcf71502e5a76c0c53f`. Canonical app ID, downstream provider terms, offering, price and rights decision remain Unknown. | [Pinned README](https://github.com/jupyterlab/jupyter-ai/blob/5b2d808cd04b32cef3309bcf71502e5a76c0c53f/README.md), [pinned LICENSE](https://github.com/jupyterlab/jupyter-ai/blob/5b2d808cd04b32cef3309bcf71502e5a76c0c53f/LICENSE), [#104 receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/104#issuecomment-6994131595) |
| Mobile marketplace branding | CompleteDotTech's 2026-11-20 policy scan distinguishes marketplace artwork, listing identity, developer-uploaded material and terms audience. No specific app listing, storefront, icon or screenshot was selected. Its applicability to this directory remains Unknown. | [Apple marketing guidelines](https://developer.apple.com/app-store/marketing/guidelines/), [Google Play branding guidance](https://developer.android.com/distribute/marketing-tools/brand-guidelines), [#104 receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/104#issuecomment-7045017255) |
| Public registry policy and metadata | CompleteDotTech's 2026-11-23 US Eastern scan separates service terms, registry metadata and release-specific material. The reviewed PyPI policy displayed a 2025-02-25 effective date. No individual release was selected. Application operator and material license remain Unknown for any candidate package. | [PyPI terms](https://policies.python.org/pypi.org/Terms-of-Service/), [PyPI metadata](https://docs.pypi.org/project_metadata/), [#104 receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/104#issuecomment-7122204084) |
| Immaculate SDK Agent Builder submission | PossumXI's 2026-12-01 research note and `app:immaculate-sdk-agent-builder` intake preserve the submitter's vendor relationship, documentary source references and pending non-author review. The submission and vendor benchmark numbers remain attributed vendor materials. Product classification, independent benchmark evidence and rights remain unresolved. | [Pinned note](https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/9a1deaf3d2b14561979b129d72899b74f82024ed/research/notes/immaculate-sdk-agent-builder.md), [pinned intake](https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/9a1deaf3d2b14561979b129d72899b74f82024ed/data/applications/immaculate-sdk-agent-builder.json) |

The prior general documentation and repository-policy scan supplies context
for distinguishing page notices from repository, platform and asset terms. The
sample contains no selected independent benchmark, specialist directory entry
or user review. Those classes remain unattempted for this inventory.
[CompleteDotTech's 2026-11-18 receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/104#issuecomment-6989164186).

## Recording access and choosing the next source

1. State the research question and select the publisher or operator who controls
   the fact. Choose separate product, pricing and governing-material locators
   when the checks concern different facts. Record a stable public URL without
   query parameters, the publisher, class, artifact and exact field, plus product,
   release/channel, plan, platform, region and language where relevant.
2. For any separately authorized future public read, retain its actual attempt
   date, method, access outcome, and a revision or effective date if verified.
   Record which sections were read when access was partial. Gated, failed and
   unattempted items have no checked date for the unread material. Use the notes
   boundary and leave affected facts Unknown. Permission for any proposed use is
   a separate question for the qualified reviewer.
3. Keep the original access result if the publisher links a different page or
   makes a correction later. Evaluate an alternative under its own locator,
   date and applicability. Preserve a conflict when two sources disagree within
   the same scope. Keep copied extracts, artifacts and personal data outside the
   inventory. See [third-party rights](../../THIRD_PARTY_RIGHTS.md) and the
   [proposed observation method](provenance-contract.md).

| Historical access record | Inventory treatment |
| --- | --- |
| The 2026-11-24 UiPath general-terms locator yielded a PDF download wrapper. The receipt says the agreement itself was unread. | Keep the index and wrapper as locators. Agreement contents and applicable clauses remain Unknown. [Wrapper locator](https://www.uipath.com/assets/downloads/general-terms-of-use), [#35 receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/35#issuecomment-7132985547) |
| PossumXI's 2026-12-01 intake records HTTP 404 for `source:ullumii-try`, `source:ullumii-api` and `source:ullumii-health`. It separately records documentary access at `source:sdk-api`. | Preserve the failures for those exact paths and the separate documentation locator. The failed paths support only the dated access observation. Present access and associated product behavior remain Unknown. [Pinned source records](https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/9a1deaf3d2b14561979b129d72899b74f82024ed/data/applications/immaculate-sdk-agent-builder.json#L618-L689) |

Exact-revision documentary review should check that each locator, original
researcher, date, checked section and Unknown boundary matches its receipt.
This inventory proposes no consumer interface or projection. Qualified
field/use decisions and any affected receiving acceptance remain separate.
[Review policy](../../docs/REVIEW_POLICY.md).
