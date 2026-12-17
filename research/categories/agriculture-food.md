# APP-C42 Agriculture, food and natural-resource operations

Partial research for [#57](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/57). This pass asks whether a food-service team can distinguish waste weighed by a device from waste weight estimated from a photo when both feed the same reporting platform.

## Survey boundary

This pass inspected English-language public product pages, a launch announcement, and published service terms on 2026-12-12 UTC. It revisits one operator family from the [November food-service research](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/57#issuecomment-7085302551). The sample ends at two capture workflows feeding Leanpath Online. Country-level availability, interface language, seasonal coverage, and a market denominator remain Unknown.

Include an identifiable software workflow with documentary evidence of material AI assistance. Keep the capture device, model, named workflow, purchased offering, release, and reporting platform distinct. The review of public documents provides evidence for two workflow leads in one family. Canonical product IDs and separate commercial entitlement remain unresolved.

| Territory | Scope and disposition |
| --- | --- |
| APP-C42.01 Crop and agronomy assistance | Crop observation and decision-support software. Review of crop, region, and season scope remains open. |
| APP-C42.02 Farm planning and precision operations | Farm planning and monitoring software. The [historical FarmBot, CropX, and Taranis packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/57#issuecomment-6971107387) retains unresolved workflow, identity, and device boundaries. |
| APP-C42.03 Livestock and aquaculture support | Software that supports herd or stock operations. Species and site coverage remain unexamined in this pass. |
| APP-C42.04 Food quality and safety assistance | Software supporting quality inspection or safety management. The waste-capture workflows supply no evidence for this territory. |
| APP-C42.05 Forestry and land management | Software for forest or land operations. Region, observation provenance, and field validation remain unexamined in this pass. |
| APP-C42.06 Food-service and supply planning | Two food-waste capture workflows examined. Menu forecasting, procurement, and other operators fall outside this pass. |

## Documentary evidence checked 2026-12-12 UTC

Both workflow descriptions are vendor documentation and independently unverified. Software build, subscribed plan, and country-specific entitlement are Unknown for both.

| Named workflow | Observation and AI output | Operator and integration boundary |
| --- | --- | --- |
| **Leanpath Floor Scale AI** | An integrated floor scale supplies the weight reading. Machine vision classifies the photographed waste. [Product page](https://www.leanpath.com/products/food-waste-tracking/) | Leanpath's 2025-10-21 launch describes automatic capture in high-volume kitchens and integration with Leanpath Online dashboards for staff to act on. Availability of a per-event reviewer or correction log is Unknown. [Launch announcement](https://blog.leanpath.com/leanpath-launches-floor-scale-ai) |
| **Leanpath Snap AI** | A staff member photographs serving dishes on a tablet at the end of an event. Leanpath describes image-derived weight estimates without a scale and AI food classification. [Snap AI workflow and FAQ](https://info.leanpath.com/snap-ai) | The publisher describes sending the results to Leanpath Online. Supported tablet versions, offline behavior, and review or correction of the inferred weight are Unknown. [Snap AI workflow and FAQ](https://info.leanpath.com/snap-ai) |

For reporting, retain the origin of the weight and the classification separately. A scale-origin reading has a different provenance from an image-derived estimate, even when both are displayed in Leanpath Online. Check whether exports retain the capture method before comparing combined kitchen and event figures. Export fields, scale calibration, estimate error across dish types, classification error, and independent field results remain Unknown.

## Data ownership, access, and cost

Leanpath's public Online terms, effective 2019-08-10, describe Leanpath Online and Tracker 2.0 and allow separate signed agreements to govern. Sections 4.1–4.3 distinguish provider-owned Waste Data from customer-owned Customer Descriptive Data. They describe a customer download right subject to bulk-export policies and a separate provider license for specified uses of customer descriptive data. Section 3.1 treats service internals and report formats as proprietary. Applicability to the current Floor Scale AI and Snap AI offerings remains Unknown. [Leanpath Online terms](https://www.leanpath.com/wp-content/uploads/2018/10/LP-TOU-360-1001.pdf#page=1)

The inspected product pages invite demos. Current prices, billing units, exact offer rights, security controls, accessibility, and retention or deletion of waste images remain Unknown. This note uses original descriptions and links. Source-use decisions for product visuals, reports, event images, and export data remain pending for each material and intended use. [Product page](https://www.leanpath.com/products/food-waste-tracking/), [Snap AI page](https://info.leanpath.com/snap-ai)

## Remaining acceptance

Reconcile these leads with the historical candidate identities before proposing membership. The shared coverage ledger records zero APP-C42 candidate sightings and products at the inspected baseline. Candidate membership and count changes require a coordinated update with the manifest and ledger. [Coverage ledger](../../coverage/ledger.json)

Exact contract terms, capture-method export evidence, and independent field evaluation are open. No product, device, or account was exercised. Publication of affected materials and fields depends on a source-use decision, and release depends on the affected receiving owners' acceptance of the exact handoff. OpenAI Codex assisted with this note. No material vendor affiliation is asserted.
