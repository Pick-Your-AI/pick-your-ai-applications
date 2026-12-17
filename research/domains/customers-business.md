# Customer and business operations

APP-D04 is a partial research decision record for teams choosing AI-assisted
workflows across sales, marketing, support, commerce and project management.
The five category decisions remain open. [Applications #5][domain]

## Source scope

On 2026-12-12 UTC, the survey used public English-language publisher help for
HubSpot, Google Ads, Zendesk, Shopify and Asana. The sample was chosen to
compare who controls sending, publishing, routing and changing records. Its
cutoff is the access date. Source edit dates, where visible, are given separately.
The survey covers documentation for hosted workflows, with desktop or mobile
scope stated when the cited page distinguishes it. Offer eligibility by country,
local-language coverage and output quality remain Unknown where the pages give
insufficient evidence. A help page's language is evidence of the documentation
locale only. The findings are publisher-documented and unexercised. [Application contract][contract]

## Documented workflow differences

- **Sales and revenue operations.** HubSpot's prospecting agent configuration
  lists Sales Hub Starter, Professional and Enterprise among eligible
  subscriptions. It ties configuration to an authorized admin and generation
  of personalized outreach to HubSpot Credits. The play's email-review setting
  selects either approval of each message or sending without review. The guide
  documents a preferred-contact-language setting with a fallback. Exact language
  and country entitlements remain Unknown. The guide was updated 2026-11-16.
  [HubSpot configuration guide][hubspot-sales]
- **Marketing and growth.** HubSpot documents saving an editable blog draft
  with Breeze Assistant on Marketing Hub or Content Hub Professional or
  Enterprise after the required AI settings are enabled. The guide was updated
  2026-10-02. In Google Ads, the English (UK) Performance Max guide documents
  generating and selecting text assets during asset-group setup. It lists
  eligible interface languages and ties generated text to the language of the
  landing page. Account and URL criteria plus a staged rollout limit this
  workflow. Launch, serving eligibility and campaign results require separate
  evidence. The Google guide had no visible edit date. [HubSpot blog guide][hubspot-marketing], [Google Ads asset guide][google-ads]
- **Customer support.** Zendesk documents a messaging handoff through the
  account's routing flow, after which the human agent becomes first responder
  for the conversation. The channel guide distinguishes messaging, email and
  voice and excludes customers who purchased AI agents Advanced before
  2026-03-10 from that guide's scope. It also describes plan-dependent
  automated-resolution allowances. Other channels, tenant routing and actual
  resolution rates need their own evidence. The handoff and channel guides
  show edits on 2026-05-01 and 2026-10-29 respectively. [Zendesk handoff guide][zendesk-handoff], [Zendesk channel guide][zendesk-channels]
- **Commerce and retail.** Shopify documents product-description drafting in
  merchant admin through Sidekick, with review before a live store change. It
  describes a daily, plan-dependent limit shared by the store and explicitly
  excludes conducting customer support conversations from this workflow.
  Desktop admin and mobile paths are documented separately. Staff-role,
  market and language conditions for specific catalog actions remain Unknown.
  The guides had no visible edit date. [Shopify Sidekick overview][shopify-overview], [Shopify setup guide][shopify-setup]
- **Project, product and portfolio management.** Asana documents AI Studio as
  a configurable rules add-on available to Starter, Advanced, Enterprise and
  Enterprise+ customers. A rule can compose a task comment when the action is
  configured, with access scoped to referenced work objects and the rule's data
  settings. Exact workspace allowances, approval authority, locale support and
  portfolio planning quality remain Unknown. The help page had no visible edit
  date. [Asana Smart workflows guide][asana]

## Category decisions still to make

| Category and audience | What to compare | Evidence needed next |
| --- | --- | --- |
| APP-C21 Sales, CRM and revenue operations. Sales rep and revenue-operations admin. | Compare prospecting and outreach (.01–.02) by source traceability, send approval, sender role, language fallback and credit unit. For forecasts, record the forecast period and estimate method before comparing error. | CRM hygiene, conversation and deal intelligence, proposal workflows and forecasting (.03–.06) need separate source and offer checks. Find country-specific entitlement and distinguish CRM changes from outbound sends. [#36][sales] |
| APP-C22 Marketing, advertising and growth. Editor and campaign operator. | Track draft, approval and campaign publication as separate events. For ad creative (.03), compare landing-page language, asset review and advertiser eligibility. Compare campaign results only with a defined attribution window and baseline. | Campaign planning, SEO, social publishing/listening, audience analytics and lifecycle marketing (.01–.02, .04–.06) need scoped sources. Verify region and channel eligibility separately from documentation language. [#37][marketing] |
| APP-C23 Customer support and contact centers. Agent and contact-center manager. | Compare chat and ticket handoff (.01, .04) by first-responder ownership, queue and transcript continuity. Record a resolved case, abandoned contact and human transfer distinctly when defining any rate. | Voice, agent assist, help-center self-service and analytics (.02–.03, .05–.06) require their own evidence. Check hours, locale, entitlement and channel-specific routing or fallback. [#38][support] |
| APP-C24 Commerce, retail and merchandising. Merchant and catalog operator. | For catalog work (.02), compare which product fields are drafted, who can approve changes and when changes become visible. Keep merchant controls distinct from shopper outcomes. | The [APP-C24 category note][commerce-note] (#222, merged 2026-12-16 UTC, review pending) now holds one documented operator sample per territory: Etsy (.01), Shopify (.02, .04), Constructor (.03, .04), Walmart Marketplace Seller Center (.05) and Google Try-On (.06). Each still needs review at its own revision, wider sampling and market-specific plans and limits for both sides of the merchant/shopper workflow. [#39][commerce] |
| APP-C25 Project, product and portfolio management. Project lead and workspace admin. | For task coordination (.01), compare rule triggers, allowed work objects, edit authority and task history. A generated comment is limited evidence for collaboration (.05). | Requirements, roadmaps, feedback, status reporting and delivery/resource planning (.02–.06) need separate comparisons. Check workspace tier, language support, export and dated assumptions for any forecast. [#40][projects] |

## Identity and coverage accounting

Use one provisional HubSpot suite group for this comparison. The prospecting
agent gives it primary APP-C21 membership in this sample. Breeze Assistant's
blog workflow gives the same group secondary APP-C22 membership. The two
workflows have different offer conditions and share the HubSpot identity for
this comparison. Keep Google Ads with APP-C22, Zendesk with APP-C23, Shopify
with APP-C24 and Asana with APP-C25. Performance Max, Zendesk AI agents,
Sidekick and AI Studio are the respective workflow surfaces for these leads.
Canonical product, module and offering IDs still need the category decisions.

After this note's 2026-12-12 read, `main` gained partial category notes for
APP-C21 ([sales and revenue][sales-note], #220), APP-C23
([customer support][support-note], #226) and APP-C24
([commerce and retail][commerce-note], #222). Each is review pending and
leaves its category decision open.

The 2026-12-01 ledger at the inspected `main` revision has five `not_started`
APP-D04 rows, each with zero recorded sightings and zero admitted-product or
later-stage counts. The earlier partial synthesis reported six unresolved
sightings in a separate prepared packet. Keep those observations at that
packet's source dates and revision. Future accounting must use exact merged
category manifests and deduplicate by canonical product ID across memberships.
The 2026-12-12 ledger snapshot at `main` `9cd439b` ([ledger at 9cd439b][ledger-now]), read on 2026-12-17, still
shows the same five rows unchanged. The five provisional groups establish a comparison sample only. [Pinned ledger][ledger], [Prior synthesis and review][history]

## Review and receiving decisions

Resolve the open category questions at their exact decision revisions before
accepting APP-D04. Review of the synthesis, independent verification of a
workflow, rights for the exact source/material/use, and consumer acceptance of
an eligible artifact each require their own evidence. These findings are
original summaries of help pages with source links. Rights for later display,
caching, redistribution and export remain unassessed. [Third-party rights][rights]

Research #509 provides the parent scope. The handoff ledger at `main` `9cd439b`
records H14 and H01 accepted with conditions. #256 recorded the H01 receipt
on 2026-12-16; its conditions accept only the G12 application scope
boundaries and grant no rights, admission or publishing approval. H09 and H10
remain pending for their export and directory scopes. This note supplies
research context. Record an actual receiving decision at its exact artifact
revision when a future change affects that consumer's interface or intended
use. [Research #509][research], [Handoff ledger][handoffs]

[domain]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/5
[sales]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/36
[marketing]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/37
[support]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/38
[commerce]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/39
[projects]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/40
[hubspot-sales]: https://knowledge.hubspot.com/prospecting/configure-prospecting-agent
[hubspot-marketing]: https://knowledge.hubspot.com/blog/create-blog-posts-with-breeze-assistant
[google-ads]: https://support.google.com/google-ads/answer/14150602?hl=en-GB
[zendesk-handoff]: https://support.zendesk.com/hc/en-us/articles/4408824482586-Managing-conversation-handoff-and-handback
[zendesk-channels]: https://support.zendesk.com/hc/en-us/articles/10563002554394-Connecting-an-AI-agent-to-channels-to-interact-with-customers
[shopify-overview]: https://help.shopify.com/en/manual/ai-powered-tools/sidekick/index
[shopify-setup]: https://help.shopify.com/en/manual/ai-powered-tools/sidekick/set-up
[asana]: https://help.asana.com/s/article/ai-studio-smart-workflows
[ledger]: https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/9a1deaf3d2b14561979b129d72899b74f82024ed/coverage/ledger.json
[ledger-now]: https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/9cd439b06636a4dad3ec762febe966d4ac8c96c6/coverage/ledger.json
[history]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/5#issuecomment-6964822468
[contract]: ../../docs/APPLICATION_CONTRACT.md
[rights]: ../../THIRD_PARTY_RIGHTS.md
[research]: https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509
[handoffs]: https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/9cd439b06636a4dad3ec762febe966d4ac8c96c6/planning/handoffs.json
[sales-note]: ../categories/sales-revenue.md
[support-note]: ../categories/customer-support.md
[commerce-note]: ../categories/commerce-retail.md
