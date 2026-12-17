# Supply chain, logistics and transport operations

[APP-C39](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54) · Partial documentary research · 2026-12-12 UTC

## User decision and survey

Compare AI-assisted freight software for finding a load, monitoring a shipment and acting on an exception. Include identifiable software, modules or software-delivered services with public evidence of a material end-user AI workflow. Route standalone models, solvers, telematics sensors and vehicles through the component scope. Treat transport booking as a logistics workflow and route general sourcing and supplier management to APP-C29. [Application scope](../../docs/SCOPE.md) · [Taxonomy](../../taxonomy/taxonomy.json)

The survey revisits two leads from the November freight supplement. On 2026-12-12 UTC, it checked public English-language publisher pages for Transporeon and Shippeo covering freight search and visibility, plus the linked site and service terms. The source set stops at these two publisher families. Europe and North America apply to the dated Transporeon carrier launch claim. Country-specific access, product interface languages and Shippeo AI regions are Unknown. The two provisional families are the denominator for this note. Wider market coverage is Unknown. [November 25 freight supplement](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54#issuecomment-7154939037)

## Identity and evidence

| Provisional family and offering | Documented workflow and conditions | Evidence |
| --- | --- | --- |
| Transporeon, a Trimble company. Natural Language Search is a feature within the carrier side of Autonomous Procurement. | The April 28, 2026 announcement describes generative AI interpreting a carrier's plain-language search by lane, equipment or pickup window. The search integrates with Buy-It-Now offers. The carrier accepts one of those offers to book. The release names carrier users in Europe and North America. Exact build, tier, account roles, country and language entitlements are Unknown. | Publisher launch and vendor workflow claim, accessed 2026-12-12. [Transporeon launch](https://www.transporeon.com/en/company/press/transporeon-natural-language-search) |
| The same Transporeon family. Shipper Visibility is a separate workflow and entitlement question. | The shipper page describes AI and predictive models using connected carrier, telematics and terminal data for shipment status and estimated arrival times. Provider connections, event completeness and tenant coverage are Unknown. The source gives no release identifier or plan. | Undated publisher product page and vendor workflow claim, accessed 2026-12-12. [Visibility for Shippers](https://www.transporeon.com/en/platform/transport-execution-visibility-hub/visibility/shipper) |
| Shippeo. The publisher describes Shippeo AI as built into the Shippeo platform. | The publisher describes natural-language questions over transport data, delay investigation and follow-up actions such as sending email or tagging orders. Separate commercial identity, release, plan, entitlements and supported integrations are Unknown. | Undated publisher product page and vendor workflow claim, accessed 2026-12-12. [Shippeo AI](https://www.shippeo.com/platform/shippeo-ai) |

Workflow statements are Documented at the cited surface. Independent verification and tenant configuration remain Unknown. No product workflow was exercised in this survey. Canonical product IDs, contracting operators by region, and module-to-offer relationships need identity review. Trimble is the parent relationship in the launch source, and the shipper and carrier workflows belong to the same provisional family.

## Comparison for operations teams

| Required comparison field | Decision and evidence limits |
| --- | --- |
| Network and workflow coverage | Autonomous Procurement search is carrier-facing. Shipper Visibility monitors connected shipment flows. Shippeo AI describes an operations workspace for investigating exceptions. Check the eligible users, modes, lanes and network coverage for the intended offering. |
| Constraint and uncertainty handling | Lane, equipment and pickup windows are documented search inputs. Matching accuracy under conflicting requirements is Unknown. For shipment visibility, record carrier milestones and predicted arrival times separately. Any ETA comparison needs a defined actual-arrival event, forecast horizon, error distribution, sample count and missing-event handling. |
| Operational data and integrations | Transporeon names connected carriers, telematics and terminals for shipper visibility. Shippeo AI describes analysis over shipment, carrier, lane and site data. Exact connectors, versions, required fields, access controls and customer data processing are Unknown. |
| Action approval and human override | The dated Transporeon carrier flow describes user acceptance of a Buy-It-Now offer. Shippeo describes actions available through the conversation, including sending email and tagging orders. Approval defaults, recipient scope, role enforcement, cancellation and override behavior are Unknown. |
| Performance, cost and region conditions | Transporeon reports search-intent and conversion results from its own pilot or early data. These are vendor reports. Shippeo refers to contractual accuracy and completeness commitments. Exact SLA conditions, independent performance, price units, accessibility and current tenant availability remain Unknown for both families. |

## Territory coverage

| Territory | Status in this pass |
| --- | --- |
| APP-C39.01 Demand and inventory planning | Unexamined. Revisit demand signals, forecast horizon and inventory constraints. [Planning discovery history](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54#issuecomment-6974467959) |
| APP-C39.02 Route and dispatch planning | Adjacent freight booking evidence above. Route generation, dispatch execution and constraint handling remain unexamined. [Routing discovery history](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54#issuecomment-7087707839) |
| APP-C39.03 Warehouse operations | Unexamined. Revisit warehouse software workflow, site controls and any separate robotics components. [Warehouse discovery history](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54#issuecomment-7044747931) |
| APP-C39.04 Freight and shipment visibility | Two provisional families have checked publisher evidence for shipment monitoring or exception investigation. Plan, coverage and validation gaps remain above. |
| APP-C39.05 Supply-chain risk analysis | Shipment exceptions appear in the visibility slice. Supplier and network risk analysis remain unexamined. [Risk discovery history](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54#issuecomment-7111813000) |
| APP-C39.06 Fleet and transport administration | Unexamined for fleet administration, vehicle data and driver workflow. [Fleet discovery history](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54#issuecomment-7044747931) |

## Source use and remaining acceptance

Shippeo's October 14, 2026 service terms address service database extraction in section 6. Trimble's February 23, 2025 site terms address reuse of site content and refer to separate offering and customer terms. Which terms apply to each Transporeon offering remains Unknown. Both pages were read on 2026-12-12. This note uses original research summaries and links. Field-level display, caching, export and redistribution decisions are pending for publisher text, imagery, platform data and derived operational material. Tenant retention, training, security terms and privacy controls remain Unknown. [Shippeo service terms](https://www.shippeo.com/legal-documents/terms-of-use) · [Trimble site terms](https://www.trimble.com/en/legal/terms-and-conditions/terms-of-use)

Reconcile the historical candidate sightings and the two provisional families in `research/candidates/logistics-supply-chain.json`. Update the APP-C39 ledger row from that manifest and any admitted structured records in the same follow-up. This pass admits zero products and supplies no market coverage estimate. Resolve offering and territory gaps, document field-level source-use decisions and record exact-revision independent review and any affected receiving decisions before issue acceptance. No consumer packet is ready. [Historical reconciliation](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/54#issuecomment-6980443164) · [Coverage ledger](../../coverage/ledger.json) · [Research workflow](../../docs/RESEARCH_WORKFLOW.md)
