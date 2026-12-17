# Personal wellness, fitness and sports

Refs #60 · APP-C45 · Partial research note for repository review · 2026-12-12 UTC, receipts refreshed 2026-12-17 UTC

## User decision and scope

Identify end-user software for nonclinical wellbeing, fitness, coaching and sports analysis where an identifiable AI feature materially assists a workflow. Clinical care routes to APP-C33. Devices and sensors are separate assets. Model providers and integration packages are related components outside the end-user product count.

This pass asks whether public publisher documentation can establish an AI-assisted outdoor planning workflow inside a single product family. Focusing on APP-C45.06 is this pass's own scoping choice. No comment in the [issue history](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/60) names a priority territory. APP-C45.06 was picked because it is the only territory with no dated follow-up read after the November 18 discovery and reconciliation comments, while later comments add reads for APP-C45.01 to APP-C45.05. Its historical AllTrails record was a single link-only lead with open questions about integration routing and Trip Assistant's AI qualification. [Historical discovery](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/60#issuecomment-6972283197), [historical reconciliation](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/60#issuecomment-6980450927).

| Territory | Prior leads and gap for this pass |
| --- | --- |
| APP-C45.01 Fitness and training planning | Fitbod and Garmin appear in the issue history. Training plan scope and entitlement were unexamined in this pass. |
| APP-C45.02 Nutrition and meal planning | Lifesum appears in the issue history. Nutrition workflow and evidence were unexamined in this pass. |
| APP-C45.03 Wellbeing and reflection | Headspace Ebb appears in the issue history. Feature scope and escalation were unexamined in this pass. |
| APP-C45.04 Sports coaching and performance analysis | SwingVision appears in the issue history. Offering scope and performance evidence were unexamined in this pass. |
| APP-C45.05 Sleep and habit assistance | Oura and Garmin appear in the issue history. Device and offering scope were unexamined in this pass. |
| APP-C45.06 Recreation and outdoor activity support | AllTrails remains a historical link-only lead. Trail Tracker is the sole newly reviewed lead. Coverage beyond this lead remains open. |

## Discovery method and identity

A public web search for AI hiking route planners with accessible terms and privacy policies surfaced Trail Tracker. This purposive sample covers one new operator family and two English-language public publisher documents. The pass stopped after mapping those documents to the five comparison axes on 2026-12-12 UTC. Product language and regional availability are **Unknown**. Research consisted of public document reading and offline checks.

[Trail Tracker](https://trailtracker.plus/) is the public service identity. The terms cover one service with web, iOS and Android channels, an embedded AI planning feature powered by Anthropic's Claude, and an optional Premium offering. Treat the three channels, the Premium offering, the planning feature and the upstream model provider as distinct identity layers within this single lead. The accountable legal operator identity, exact app release, Claude model version and planning entitlement by channel, account and plan are **Unknown**. [Terms §§1–3, 8–10](https://trailtracker.plus/terms).

The public reader used for the 2026-12-12 preflight reported a robots block at the [AllTrails terms locator](https://www.alltrails.com/terms) and yielded no usable terms body. A separate reader surfaced an older indexed copy that was left out of this pass. Applicable terms, integration routing and Trip Assistant AI qualification remain **Unknown** for this pass.

## Evidence across the five comparison axes

Both sources are Trail Tracker publisher documents first checked on 2026-12-12 UTC. The earlier search index showed terms dated 2026-10-21. A fresh public-reader view of the terms URL showed a 2026-12-08 revision, and a direct read from the review workspace returned HTTP 403. The comparison was built from the public reader's 2026-12-08 terms revision and the privacy notice dated 2026-12-08. On 2026-12-17 UTC a public web reader showed both documents marked "Last updated: December 14, 2026". Each cited statement was re-read in that revision and still holds under the same section numbers, so the findings below apply to the December 14 revision. **Documented** applies to the publisher statements below. The terms and privacy notice are primary documentation for the operator's stated conditions. Descriptions of product behavior remain unverified vendor claims. Scope is the Trail Tracker service as described, with channel, feature and account conditions noted where the sources give them. Exact releases, regions and plan-specific entitlements remain **Unknown** unless specified.

| Comparison axis | Scoped finding and source | Evidence gap |
| --- | --- | --- |
| User/activity and intended use | Trail Tracker describes planning and logging long-distance hikes, including a Claude-backed assistant within the service. It documents offline maps for the mobile apps. [Terms §§1–2, 9–10](https://trailtracker.plus/terms). | AI operation offline and AI availability by channel or plan are **Unknown**. |
| Evidence and limits of recommendations | The operator presents assistant responses as informational, warns of errors and omissions, and places medical, safety and navigation advice outside the feature's intended use. It describes the limits of GPS and excludes emergency-device use. [Terms §§7, 10](https://trailtracker.plus/terms). | Independent planning accuracy, safety, accessibility and efficacy are **Unknown**. |
| Wearable and health-data integrations | The mobile apps describe user-started phone GPS recording that can continue in the background and can sync a recorded track to the user's account. [Terms §§2, 7](https://trailtracker.plus/terms), [Privacy §2](https://trailtracker.plus/privacy). | Wearable support, health-data integrations and actual data flows are **Unknown**. |
| Human support and escalation | The operator describes automated screening of community messages and listings and operator review of submitted reports. The terms list posts among the items users can report and describe in-app blocking. It excludes emergency monitoring from the location feature's intended use. [Terms §§6–7, 9](https://trailtracker.plus/terms), [Privacy §§3–4, 6](https://trailtracker.plus/privacy). | Actual moderation response, staffing and escalation performance are **Unknown**. |
| Privacy, age and commercial terms | Publisher policy describes optional public sharing of the latest recorded position, with sharing off by default. Planning chat text and community messages and listings are sent to Anthropic for assistance or screening. The operator says chat history is stored with the account and deleted with it, with a 30-day database backup window and limited retention exceptions. Account creation requires age 13 or above. Premium is optional, with Stripe on web and Apple or Google store billing on mobile. [Privacy §§2–7](https://trailtracker.plus/privacy), [Terms §§3, 7–9](https://trailtracker.plus/terms). | Control and deletion behavior, Anthropic retention or training for these requests, exact price, local terms and feature entitlements are **Unknown**. |

Trail Tracker's terms describe automatic renewal and separate cancellation for mobile-store purchases. Deleting an account ends the provider-billed web subscription according to the privacy notice. A mobile-store subscription requires cancellation through its store. Exact rates, billing intervals and trial availability remain **Unknown**. [Terms §8](https://trailtracker.plus/terms), [Privacy §7](https://trailtracker.plus/privacy).

## Source-use and publication decisions

| Source and exact material | Use and disposition |
| --- | --- |
| Trail Tracker terms §§1–3 and 6–10, for service identity, channels, AI planning scope, location, support, minimum age and billing | Public reading, citation links and original paraphrase in this repository review note. Permission to reuse the terms text or republish these fields to consumers is unresolved. |
| Trail Tracker terms §4 (Acceptable Use), which bars using automated tools to scrape or extract data from the service | Read for source-use review only. No product facts are drawn from it. It is the publisher's stated condition on automated retrieval, so any automated retrieval, caching, export or API delivery of Trail Tracker material stays withheld until a source-use decision addresses it. |
| Trail Tracker privacy notice §§2–7, for location and chat handling, provider roles, moderation and retention representations | Public reading, citation links and original paraphrase in this repository review note. Permission to reuse the policy text or republish these fields to consumers is unresolved. |
| Trail Tracker home, issue comments and AllTrails terms locator | Identity link, historical provenance links and failed-access receipt for repository review. No AllTrails product facts were imported. |
| Trail Tracker source bodies, copied data or maps, screenshots and user content | Withheld. Caching, copying, redistribution, export, API delivery and consumer publication remain unresolved for the affected sources and fields. |

## Accounting, review and handoff

One newly reviewed operator-family lead, one historical C45.06 lead preserved outside that denominator, zero application admissions, zero ledger decisions and zero receiving decisions. The source evidence supports a partial category note. Full issue acceptance remains open.

The next source pass should check the released planning feature's platform, plan and region against public publisher release or help documentation. Category and source-use reviewers can then decide candidate identity and eligible fields before a structured proposal. Any material catalog, pipeline or website receiving decision remains pending.

The contribution used OpenAI model assistance. The 2026-12-17 revision used Anthropic model assistance; Anthropic is also the upstream model provider for Trail Tracker's planning feature, which this note describes but does not rate. No other material affiliation was identified for this contribution. Exact-revision review receipts belong on the pull request.
