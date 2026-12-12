# APP-C48 · Robotics, autonomy and physical-agent software

Partial research decision record for [issue #63][issue]. Source access date
2026-12-12 UTC.

## User decision

A warehouse inventory analyst needs to explain a discrepancy between an observed
pallet location and a warehouse management system (WMS) record. A retail merchant
needs to distinguish an observed shelf gap or misplaced item from a deviation
against a planned shelf layout. Both are civilian inventory workflows that use
robot observations. They compare different kinds of records and support different
decisions. [DexoryView Adapt][dexory-adapt], [Simbe for Merchants][simbe-merchants].

## Scope and discovery

This pass followed two publisher source families: Dexory's prior Adapt lead and
Simbe's shelf inventory software. It covers English-language public product
pages, a FAQ and dated publisher announcements. Place references apply to the
named events or customer examples. Commercial availability by market and
interface language remain Unknown. The source cutoff was 2026-12-12 UTC. The
pass stopped after checking the AI role, software identity, data comparison,
user decision and deployment evidence for each family. This is a purposive
two-family sample. The market denominator is Unknown.

In scope are identifiable software experiences that materially use AI to turn
robot-derived inventory observations into information for end users. The
hardware supplying observations and the recognition or reasoning components
belong to separate entity types. Product and offering identity decisions follow
the [application workflow][workflow] and [identity guidance][identity].

## Identity and evidence

All references below were read on 2026-12-12 UTC. **Documented** denotes a
first-party description, including publisher-reported deployments where marked.
The research contains zero independently reproduced product claims. An undated
page has an access date only. Exact software builds and account entitlements
remain Unknown for both families.

| Software and publisher | Bounded document finding | Identity or offering decision |
| --- | --- | --- |
| DexoryView and DexoryView Adapt, Dexory | The 2026-04-13 announcement describes Adapt as a capability within DexoryView. The current Adapt FAQ describes it as a distinct product that uses DexoryView modules and requires Dexory physical capture at the site. Its AI compares observed pallet locations with WMS records and surfaces evidence for discrepancies. [April announcement][dexory-launch], [current Adapt page and FAQ][dexory-adapt]. | Retain both descriptions with their dates. Adapt is a named application lead linked to DexoryView and the site capture dependency. The effective packaging change, separate ordering, plan, qualifying sites and version boundary remain Unknown. |
| Simbe Store Intelligence and Simbe for Merchants, Simbe | The 2025-09-29 announcement places Simbe for Merchants within the Store Intelligence platform as a premium suite. The current pages describe Simbe Vision's machine learning for detecting shelf gaps and misplaced inventory and the Merchants interfaces for reading the results. [Merchants announcement][simbe-launch], [Merchants page][simbe-merchants], [Simbe Vision][simbe-vision]. | Retain the Merchants suite as a named application lead within Store Intelligence. Tally is upstream robot hardware. Simbe Vision is the described analysis component. Separate acquisition and entitlement for the suite or individual dashboards remain Unknown. |

## Comparison fields

| Field | DexoryView Adapt | Simbe for Merchants |
| --- | --- | --- |
| Embodiment and operational design domain | Warehouse inventory analysis depends on site-level Dexory capture. The discrepancy view compares physical observations with the WMS record, with scan timestamps and records supporting the finding. [Adapt product page][dexory-adapt]. | The review surface concerns stock and placement on retail shelves. A realogram depicts the observed shelf and can be viewed without an existing planogram. Planogram Insights reports deviation against an expected layout. [Merchants announcement][simbe-launch], [Merchants page][simbe-merchants]. |
| Operator oversight and emergency controls | Dexory assigns review, adjustment, approval and assignment of the drafted actions to the team. Exact permissions and physical emergency controls are Unknown in this evidence. [Adapt product page][dexory-adapt]. | Simbe describes merchandising teams reviewing observed gaps and layout differences in dashboards. Roles for approving inventory updates and physical emergency controls are Unknown in this evidence. [Merchants page][simbe-merchants]. |
| Simulation versus deployed evidence | The digital twin represents observed inventory. Dexory's 2026-10-14 account reports a customer's use of Adapt to investigate missing inventory and location histories. This is a publisher-reported use example. Simulation and independent outcomes remain Unknown. [April announcement][dexory-launch], [October update][dexory-update]. | The 2026-11-10 press release describes Store Intelligence deployment at a regional grocer in New York and Connecticut and integration with its existing systems. The specific Merchants entitlement at those sites and independently measured outcomes remain Unknown. [Deployment announcement][simbe-deployment]. |
| Safety, certification and geographic scope | Site safety and certification are Unknown. The April announcement described worldwide availability as a future plan. The later customer account supports specific reported use. Present regional entitlement remains Unknown. [April announcement][dexory-launch], [October update][dexory-update]. | The documented locations apply to the reported grocer example. Safety certification, supported jurisdictions and approved site conditions remain Unknown. [Deployment announcement][simbe-deployment]. |
| Version, integration and data boundaries | The current page describes a WMS connection and findings tied to physical observations and system records. Connector support, write authority, data residency and retention remain Unknown. [Adapt product page][dexory-adapt]. | The FAQ describes an API for feeding data to retailer systems. The deployment announcement reports API-based integration at one customer. Supported endpoints, write authority, data residency and retention remain Unknown. [Simbe FAQ][simbe-faq], [deployment announcement][simbe-deployment]. |

For these decisions, a location mismatch is an observation-to-record comparison.
A missing shelf facing is an observation about the display. Its cause and the
quantity available elsewhere require separate evidence. The sourced workflow
supports surfacing either type of finding for human review. Pricing units,
contract terms, accessibility conformance and the applicable security and
privacy terms remain Unknown for the offerings compared.

## Territory coverage

| Territory | Disposition for this pass |
| --- | --- |
| APP-C48.01 Robot task and fleet applications | Outside this pass. The two leads enter through inventory review rather than fleet workflow evidence. |
| APP-C48.02 Autonomous vehicle operations software | Outside this pass. |
| APP-C48.03 Drone mission applications | Outside this pass. |
| APP-C48.04 Warehouse and service robot workspaces | Two source-linked application leads. Dexory covers warehouse inventory review. Simbe covers the related store shelf inventory review. |
| APP-C48.05 Embodied simulation and training applications | Outside this pass. Dexory's observed inventory representation supplies the comparison evidence. |
| APP-C48.06 Human-robot interaction interfaces | Outside this pass. The cited interfaces are for inventory findings. |

The [earlier reviewed offline packet][prior-packet] and [November Dexory
reconnaissance][prior-dexory] remain historical evidence at their recorded
revisions and dates. This pass supplies one updated family and one new family
for future reconciliation. The [coverage ledger][coverage] derives its counts
from structured records. This note records zero admitted products, offers or
publication-eligible fields.

## Source use and receiving decisions

The evidence here consists of links and original summaries of public publisher
text. Per-field decisions for automated retrieval, source storage, quotations,
imagery, product data and downstream display or export remain pending under
[source terms][rights-terms] and [field-use review][rights-fields]. The next
identity decision is whether Adapt and Simbe for Merchants each have a separately
confirmed offering tied to the documented workflow. Reconcile the answer with
the historical packet and any overlapping logistics and retail records before
updating structured membership and coverage.

The exact-revision research review and any affected receiving decision remain
pending. A future consumer handoff needs a reviewed identity, source-use
decision and named eligible artifact. Model assistance was used for research and
drafting. Material affiliations for Dexory or Simbe are recorded as none reported.

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/63
[workflow]: ../../docs/RESEARCH_WORKFLOW.md
[identity]: ../foundations/application-identity.md
[coverage]: ../../coverage/README.md
[prior-packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/63#issuecomment-6969719163
[prior-dexory]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/63#issuecomment-7000625410
[rights-terms]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/104
[rights-fields]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/105
[dexory-launch]: https://www.dexory.com/en-us/insights/dexory-unveils-dexoryview-adapt-for-warehouse-operations-that-act-not-just-watch
[dexory-adapt]: https://www.dexory.com/dexoryview-adapt
[dexory-update]: https://www.dexory.com/insights/from-visibility-to-intelligence-to-action-the-next-chapter-for-dexory
[simbe-launch]: https://www.simberobotics.com/about/newsroom/simbe-introduces-simbe-for-merchants-purpose-built-to-help-merchandising-teams-achieve-flawless-execution-across-every-store
[simbe-merchants]: https://www.simberobotics.com/store-intelligence/simbe-for-merchants
[simbe-vision]: https://www.simberobotics.com/store-intelligence/simbe-vision
[simbe-faq]: https://www.simberobotics.com/faqs
[simbe-deployment]: https://www.simberobotics.com/about/newsroom/decicco-and-sons-expands-simbe-chainwide-building-a-physical-ai-foundation-for-smarter-store-operations
