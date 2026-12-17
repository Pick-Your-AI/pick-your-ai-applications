# Travel, hospitality, home and consumer services

APP-C46, [issue #61][issue]. Bounded travel-planning research checked on December 12, 2026 UTC, with sources refreshed on December 17, 2026 UTC.

## Scope and method

The user decision is whether software can help plan a trip, how the traveler controls the itinerary, and what they can take to another tool. Include identifiable applications with publisher evidence of material AI assistance in a user workflow. Route ordinary directories and underlying models, SDKs and integrations to their existing owners. Assess named features within their host product unless evidence supports a distinct application.

This pass sampled one family, Roadtrippers, after checking the prior APP-C46 reports and recovering the two earlier category-note diffs. The search used English-language public publisher help, the media center and linked policy pages. The source queries covered Autopilot's AI description, new and existing trips, country scope and GPX/PDF export. The pass stopped when each comparison field had a source or an explicit Unknown. The feature's North American road-trip guidance bounds the geographic comparison. Research used public documents from the search index. Product execution, accounts, personal records, shopping, booking and live inventory were outside the session's scope. [Initial survey packet][initial], [Reconciliation packet][reconciliation].

## Roadtrippers Autopilot

Roadtrippers is the trip-planning application. Autopilot is an itinerary feature within its Premium membership. The Roadpass terms place Roadtrippers LLC in the Roadpass Digital group and identify the Roadtrippers web and mobile service. The publisher's media-center index lists an April 18, 2024 launch release whose summary calls the feature the only AI-powered road trip planner for both cars and RVs. The help guides, in revisions dated December 15, 2026, document interactive suggestions on the website and in the mobile app. The cited materials establish a plan and platform scope. Exact app builds, model version and regional entitlements are Unknown. Treat Roadtrippers as one documentary lead pending canonical identity review. [Roadpass terms][terms], [Media-center launch entry][launch], [New-trip guide][new-trip], [Existing-trip guide][existing-trip].

All sources below were first checked on December 12, 2026 UTC. The two Autopilot guides, the publisher article and the media-center index were re-read through a public web reader in copies retrieved December 16 and 17, 2026 UTC. Dates in the table are the dates those pages display. **Documented** capabilities come from first-party help. AI implementation and recommendation provenance are **vendor claims**. Independent measurement and runtime behavior remain unverified.

| Comparison field | Dated evidence and limits |
| --- | --- |
| Recommendation and inventory provenance | The December 15, 2026 new-trip guide documents suggestions based on the trip route, the traveler's answers and stops already entered. The December 15, 2026 existing-trip guide documents suggestions along a saved route, with an optional day selection. A publisher article that displays the date December 10, 2026, read on December 17, 2026 UTC, says the recommendations are informed by insights from more than 42 million trips. Separate observation: the same article address appeared in the public index with an April 16, 2024 date, so the address predates its current revision. The text cited here is the December 10, 2026 revision. The launch release's own address was reported as returning HTTP 404 in the repository's December 17 review and could not be reached from this pass's workspace, so this row does not rely on the release's full text. The recommendation inputs are partly disclosed. Ranking logic, model training sources, supplier feeds and current inventory accuracy are Unknown. [New-trip guide][new-trip], [Existing-trip guide][existing-trip], [Publisher explanation][recommendations]. |
| Booking/action authority and approvals | The December 15, 2026 guides describe a traveler choosing which suggestions to add and then editing or rearranging those waypoints. The documented action is an itinerary edit. Transaction authority, approval flow and reversibility are Unknown for this feature. [New-trip guide][new-trip], [Existing-trip guide][existing-trip]. |
| Current pricing and availability conditions | The December 15, 2026 help identifies Premium as the plan for Autopilot. Exact localized subscription price, taxes, current account entitlement and venue availability were unexamined. [New-trip guide][new-trip]. |
| Consumer data and portability | The May 8, 2026 export guide documents GPX route and routed-waypoint exports on web, iOS and Android for Basic, Pro and Premium. Unrouted waypoints are omitted. The guide documents PDF itinerary export for those same paid tiers on web and iOS and explicitly excludes Android for PDF. Full account migration, recommendation history export and Autopilot-specific retention or training use are Unknown. The Roadpass policy, modified May 13, 2025 and reviewed August 14, 2026, covers the listed Roadtrippers services and describes purpose-based retention. [Export guide][exports], [Roadpass privacy policy][privacy]. |
| Geography, accessibility and support | The October 25, 2024 Autopilot guide recommends use for road trips in the United States and Canada and explicitly excludes flight and other transport planning from its workflow. The August 17, 2023 general Roadtrippers help also lists Australia and New Zealand for places and map content. Exact Autopilot entitlement by country, interface languages, accessibility conformance and support commitments are Unknown. [Autopilot trip scope][feature-region], [General map coverage][map-region]. |

## Prior evidence and remaining territory coverage

The November 17 TREK survey scoped its claims to README commit `2bcfc1bfcbbff0affd097c0f789c835396389572` and its accompanying license. It reported an administrator-enabled assistant that was off by default and treated the assistant, parser and MCP integration as features or components of one travel-planning application. Its source checks retain their original date. The next packet reconciled the KAYAK, Expedia Group, Booking.com and Layla reports as unresolved leads. Those packets retain their source attempts, candidate accounting and review receipts. [TREK survey and packet][trek], [Pinned TREK README][trek-readme], [Earlier lead report][early-leads], [Reconciliation packet][reconciliation].

| Territory | Current scope and previous reports |
| --- | --- |
| APP-C46.01 Travel discovery and itinerary planning | Fresh documentation covers Roadtrippers route-based suggestions and itinerary exports. Earlier reports cover TREK, marketplace tools, Google Maps, Trip.com, Mindtrip and Wanderlog at their original dates. Product verification and canonical identity reconciliation are open. [TREK survey][trek], [Earlier lead report][early-leads], [Maps report][maps], [Trip.com report][trip-com], [Mindtrip and Wanderlog report][itineraries]. |
| APP-C46.02 Hospitality service applications | Earlier research recorded Booking.com and Expedia Group features, hotel-facing Canary and HiJiffy workflows, and an Airbnb report. Property-level access and permissions remain Unknown in this pass. [Earlier lead report][early-leads], [Canary and HiJiffy report][hospitality], [Airbnb report][maps]. |
| APP-C46.03 Home and interior planning | Prior issue reports cover visualization, editable scenes and product-name collisions. Home and interior evidence stays at its earlier scope and dates. [Combined territory survey][consumer], [Interior planning report][interior], [Identity and editing report][interior-identities]. |
| APP-C46.04 Local and professional service discovery | Prior reporting concerns home-project intake. Roadtrippers place suggestions belong to trip planning. Professional-service matching in the current sample remains Unknown. [Combined territory survey][consumer]. |
| APP-C46.05 Personal shopping and lifestyle planning | Outside the current travel sample. The earlier issue report retains this territory's discovery history. [Combined territory survey][consumer]. |
| APP-C46.06 Consumer transaction assistance | Earlier reports cover marketplace features and trip or guest support. This pass documents only how a suggested stop enters an itinerary. Evidence of transaction authority remains open. [Earlier lead report][early-leads], [Hospitality report][hospitality], [Trip.com report][trip-com], [Mindtrip and Wanderlog report][itineraries]. |

## Rights and review

This note retains original summaries and source locators. The August 7, 2026 Roadpass terms describe an end-user license limited to personal, noncommercial use and restrict automated access and unauthorized copying of the services. Rights for reusing the sources, maps, place data, screenshots or exported content in a catalog remain unresolved for each material and intended use. The December 12 sample is one unresolved documentary lead. Product admission, independent product verification and receiving decisions remain pending. [Roadpass terms][terms], [Research workflow][workflow].

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61
[initial]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/59#issuecomment-6964638590
[trek]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-6964735551
[trek-readme]: https://github.com/liketrek/TREK/blob/2bcfc1bfcbbff0affd097c0f789c835396389572/README.md
[early-leads]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-6972047800
[reconciliation]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-6980451690
[consumer]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-6986594557
[interior]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-7007985421
[hospitality]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-7030552447
[maps]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-7089115374
[trip-com]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-7103214474
[itineraries]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-7121249376
[interior-identities]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/61#issuecomment-7159963547
[launch]: https://roadtrippers.com/media-center/
[new-trip]: https://support.roadtrippers.com/hc/en-us/articles/24995143275412-Using-Autopilot-to-Plan-a-Trip
[existing-trip]: https://support.roadtrippers.com/hc/en-us/articles/31569473913620-Using-Autopilot-to-Find-More-Stops-for-Your-Trip
[recommendations]: https://roadtrippers.com/magazine/whats-the-best-ai-trip-planner/
[exports]: https://support.roadtrippers.com/hc/en-us/articles/10941513564692-Exporting-Your-Trip
[feature-region]: https://support.roadtrippers.com/hc/en-us/articles/31575600411668-What-kind-of-trips-can-I-plan-with-Autopilot
[map-region]: https://support.roadtrippers.com/hc/en-us/articles/6512029695252-What-countries-does-Roadtrippers-support
[terms]: https://roadpass.com/terms-of-service/
[privacy]: https://roadpass.com/privacy-policy/
[workflow]: ../../docs/RESEARCH_WORKFLOW.md
