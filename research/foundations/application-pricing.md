# APP-F03.03 — application pricing and conditional total cost (proposal)

Method first recorded 2026-11-17. The offer and meter method and the conditioned comparison method have scoped internal acceptance. **Parent acceptance remains pending.** [#74](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74), [#108](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/108), [#109](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/109)

## Decision and existing contracts

The consumer asks: *what would I pay for a particular application offering, under my actual seat, usage, region, commitment and BYOK/BYOM conditions, and which components cannot be priced from the available evidence?*

The authoritative local `0.1.0` structures are [`schemas/pricing.schema.json`](../../schemas/pricing.schema.json), [`schemas/pricing-record.schema.json`](../../schemas/pricing-record.schema.json) and [`docs/APPLICATION_CONTRACT.md`](../../docs/APPLICATION_CONTRACT.md). A standalone `data/pricing/*.json` observation is tied to an existing `app:` identity and exactly one declared `offering:`, contains an evidence-bearing pricing claim, rights decisions and a separate publication manifest. An embedded application pricing claim is an alternative; do not count the same observation twice. All claims and terms are scoped to their documented product/plan/version/region/platform/currency and actual checked/effective dates.

The existing pricing value captures `offering_id`, `plan_name`, `amount_status`, `amount`, `currency`, `regions`, `billing_period`, `meter`, `commitment`, `tax_treatment`, `minimum_seats`, `included_allowance`, `overage_terms`, `promotion_conditions` and `effective_on`. An amount is a decimal **string**, not a float. `amount_status: known` with `amount: "0"` represents only a *sourced, scoped zero charge*; `unknown`, `contact_sales` or `custom` require `amount: null`. Missing currency, an unpublished quote or unreported tax is not zero. An Enterprise label is not an entitlement or a price.

## Pricing observation types and what cannot be inferred

| Commercial form | Minimum observation | Critical unknowns to preserve |
| --- | --- | --- |
| Subscription | Charge, currency, time basis, billed/renewal period, applicable seats and plan scope | Whether billed annually, prepaid, commitment length, mid-term cancellation and taxes |
| Per-seat / per-user | Seat definition, minimum seats, unit price and billed period | Active vs named seats, annual true-up, guest charges and volume bands |
| Credits / pooled capacity | Purchased credits, currency, validity, included allowance and exact **source-defined** debit units | Conversion of one credit to tokens, messages or requests, per-feature debits, shared-pool exhaustion, rollover and refunds |
| Metered consumption | Unit, rate, billing increment, allowance, overage/tiers and measurement scope | Overages, burst/peak rules, min spend and vendor vs underlying model meter |
| Outcome / transaction | Precisely defined billable event, charge, eligibility and dispute/return rules | Refund/reversal treatment, attribution, minimum billing and invalid-event handling |
| Trial / promotional | Trial length, eligible population, start/end trigger, promotional price and subsequent ordinary price | Card requirement, auto-conversion, renewal, cancellation timing and access after expiry |
| Bundle / add-on | Product/feature inclusions, independent fee and whether charges stack | Which features or limits are excluded, license/seat bundling and upgrade or downgrade impacts |
| Enterprise quote / custom | Exact offering identity, `contact_sales`/`custom`, source/check date and requested quote fields | **All unquoted monetary values**; never derive a number from plan name or comparable vendors |
| BYOK / BYOM or externally metered provider | Which encryption key, model endpoint or API key the customer brings and which party bills each unit | Separate provider/API usage, token/call volume, egress, hosting, support and vendor add-on charges |

A trial, temporary promotional tier, free allowance, free-to-start account, free software license and a permanently zero-priced paid-equivalent subscription are distinct propositions. Record each without turning one into another. Open-source license terms are not proof of zero operating or hosting cost.

If one provider includes credits that cover different modalities or models, log *each published conversion* separately. A product page saying "1,000 credits" without a conversion table does not support normalizing credits to dollars per request, tokens, images or minutes. A single shared meter cannot be converted from another product's model/runtime assumptions; keep its normalized cost **unknown** and flag a receiving question to research #39.

## Conditioned evidence checklist

A researcher must identify **actual** dated primary material for each populated fact, not a generic product homepage or secondhand aggregator. Log the source URL, publisher, checked date, effective date or version of the pricing terms, source access outcome and known update/correction history. Tie evidence to the exact offering, region, currency, applicable sales channel, price unit and tax/discount conditions. Validate the original source's permission for each intended display/cache/export/API/commercial use separately under [source-use and publication policy](../../docs/APPLICATION_CONTRACT.md); publicly accessible price pages do not grant bulk copying rights.

For each applicable offering, record these questions in its claim evidence or incomplete research notes:

- **Price and terms:** Is the charge base, seat minimum, invoice period, commitment, renewal type, promotion eligibility and upgrade/downgrade treatment stated? Are charges pre- or post-tax and is a region/currency exchange assumed?
- **Quota and usage:** Are included units, usage window, resets, pooled/individual credits, add-ons, overage tiers, burst behavior and expiry/rollover/refunds stated? Identify who publishes the meter and whether product usage differs from provider usage.
- **Trial and cancellation:** How is trial start triggered; is a card required; does it auto-convert; what are cancellation deadlines, renewal terms, refundable balances or charges, and access/deletion at expiry? **Unknown** is an acceptable outcome when these terms are not available.
- **External dependencies:** When an app uses a separately priced model/API, does a user pay the app, the model provider, a cloud host or several parties? Mark BYOK/BYOM external costs unquantified unless applicable, source-linked rates and compatible units are actually observed.
- **Risk and change:** Note potential transfer fees, data egress, hosting, seat true-ups, minimum bills, taxes and third-party support; date the observation and identify conditions that would trigger a new check. An old price is a dated price, not a forecast or a current guarantee.

For source access failures, missing rates, restricted or individualized quotes, note the **attempt and limitation**, not a fictional check date or a false `unsupported` status. Record an actual primary-source read as `source_status: checked`. Keep `verification_status: unverified` until independent evidence supports a change. The original method used synthetic inputs. The historical notes below retain their own check dates and source scopes.

## Calculation contract for comparisons (proposed, not yet an implemented validator)

Make assumptions first; do not silently compute a universal "monthly cost" from unrelated plans. Each comparison scenario declares:

1. **Workload and eligibility:** user role, region, currency, platform, seat count/type, term length, model/provider choice, expected usage by *original published meter*, and plan eligibility.
2. **Input price observation IDs and dates:** source IDs, actual check/effective dates, relevant offering IDs and exact unit prices with rate tier/billing treatment; explicitly flag a quote requirement.
3. **Arithmetic:** use decimal arithmetic for money. For a seat-based subscription with a source-supported minimum, `billable_seats = max(requested_seats, minimum_seats)`; `base = unit_price_per_billing_period × billable_seats × number_of_billing_periods`. An annual discount is an alternative plan rate, not twelve times an unverified monthly rate.
4. **Usage:** calculate overage **only** if allowance, conversion, rate schedule and time-window semantics are sourced and in compatible units. For a simple published flat meter, `overage = max(0, billable_units - included_units) × observed_overage_rate`. Tiered/pooled meters require the documented actual allocation and tier rules instead of this shortcut.
5. **Separated cost buckets:** identify base subscription, minimum/seat true-up, vendor usage, vendor add-ons, external model/provider/API fees, deployment/hosting, egress, support and tax. An absent bucket is **Unknown**, not `0`, unless actual evidence establishes no charge.
6. **Scenario result:** show subtotal of *priced buckets*, unpriced buckets, calculation date, each source condition, eligibility caveats, any estimates and assumptions. Do not label a partial subtotal "total cost". If a required bucket is unknown, a comprehensive TCO is **not calculable**; it is not a point estimate, a zero or a comparable score.
7. **Review and receiving:** require a non-author exact-revision calculation review; the research #39 cost owner and actual downstream consumers must resolve shared normalization or projections before accepted cross-repository semantics are claimed.

The worked comparisons for a workspace allowance and an annual seat minimum are in the [synthetic pricing fixture](../../tests/fixtures/synthetic_plan_pricing.json). Both are priced-bucket subtotals. A comparison of real offers still requires comparable workloads, entitlements, eligibility and cost coverage.

## Limitations, schema follow-ups and receiving questions

The live local `0.1.0` pricing schema is an **observation**, not a complete billing engine. In particular it has no typed fields for trial auto-conversion, recurring renewal/cancellation/refund terms, credit unit conversions and rollover, tier schedules, seat definitions, BYOK/BYOM pass-through charges or multiple external-billing parties. Do not stuff invented uniform units into `meter` or invent a zero rate to make this shape pass. Keep actual source language in scoped notes until a separately reviewed and versioned schema/validator extension is accepted. Do **not** change this application's `0.1.0` pricing schema or the frozen research builder contract in this documentation PR.

Explicit decisions required before adopting a shared normalized bill/price schema:

- **research #39:** canonical price/currency/unit/term semantics, conversion and meter ownership, precision and rounding, promotion/discount precedence, external provider double-counting and the meaning of unknown partial TCO;
- **APP-F03.01 / rights owner:** permissions for exact price/source fields and intended uses, including copies of terms or tables;
- **catalog-pipeline and website owners:** acceptance of the application-specific `pricing-record.schema.json` envelope, conditional display and unavailable-quote/Unknown presentation; a technical readback is not an acceptance receipt.

## Dated commercial-plan limitations

CompleteDotTech reported reading public publisher material on 2026-11-21 and 2026-11-22 (UTC). The entries retain the scope of those documentary checks. Current rates and terms, independently verified behavior and field-specific reuse permission remain unconfirmed by these notes.

- **Cursor and OpenAI, 2026-11-21.** The note records provider-billed BYOK outside Cursor allowances for eligible individual plans and a possible separate Cursor token charge for supported Teams/Enterprise usage. Keep legacy and newer allowances and the model surface separate. Local Chat/Agent, the IDE extension and hosted surfaces have distinct entitlements. The proposed OpenAI transition had an unconfirmed end date at that check. [Billing-regime and BYOK note](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74#issuecomment-7070148047)
- **GitHub Copilot, 2026-11-21.** The note records organization AI credits and policy-controlled overages separately from premium requests for eligible legacy annual individual subscribers after 2026-06-01. Keep the payer, billing cohort, meter and reset period with each observation. [Billing-regime and BYOK note](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74#issuecomment-7070148047)
- **Cline, 2026-11-21.** The note's free-client description covers the client license. Provider-billed inference and Cline credits are separate, and self-hosted hardware and operating costs remain Unknown. [Billing-regime and BYOK note](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74#issuecomment-7070148047)
- **ElevenLabs, 2026-11-21.** The note distinguishes recurring subscriptions, limited promotions, prepaid self-service top-ups and eligible legacy or Enterprise postpaid usage. Retain each balance's reset and expiry terms and the UI or API meter. Conflicting promotion banners leave eligibility unresolved. Match tax, renewal, cancellation and refunds to the offer and jurisdiction. The non-EEA terms dated 2026-10-09 and the separate EEA/UK/Swiss terms have different scopes. [Subscription and usage note](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74#issuecomment-7070325342)
- **Claude Code and Claude API, 2026-11-21.** The note separates interactive subscription limits, purchased extra usage and Console API billing. Console credits apply to eligible developer API activity in this observation. Record authentication scope and payer. The described single-seat Enterprise offer charges separately for access and consumption. Legacy seat terms have their own scope. The reported 2026-12-07 credit expiry was future at the check. Later applicability and regional exceptions remain Unknown here. [Payer and credit-ledger note](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74#issuecomment-7070837105)
- **FurhatAI Creator, 2026-11-22.** The Creator request page and the broader feature page reported different annual figures for USD and SEK. Preserve both source scopes while offer identity, license entitlement, region, tax and applicable dates are unresolved. The normalized price remains Unknown. [Page-scope discrepancy](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74#issuecomment-7079953343)

## APP-F03.03 acceptance synthesis

This section carries forward CompleteDotTech's 2026-11-17 synthesis. The original contribution proposed the internal method using the two existing `0.1.0` schemas. [Original local synthesis](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/74#issuecomment-6962543549)

Merged PR #165 delivered the bounded offer and meter method (#108) and conditioned comparison method (#109). Non-author reviewer PossumXI approved head `ce22c616a5716edb3655b11d2fd0074b1920a224`, which merged as `27c3a486b709f0b09750dbfd04febcd88a81bb0d`. Both children were accepted and closed on 2026-11-17. [Merged PR #165](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/165), [exact-head approval](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/165#pullrequestreview-5946786801), [#108 closure receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/108#issuecomment-6962204145), [#109 closure receipt](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/109#issuecomment-6962205855)

The accepted method uses decimal amounts, exact offering and source conditions, effective and checked dates, and explicit Unknowns. It distinguishes subscriptions, seat minimums, credits, consumption, outcome charges, bundles, trials and quote requirements. Record renewal, cancellation, refunds, trial conversion and external model costs at that same scope or leave them Unknown. Unsupported shared meters stay in application research. The synthetic comparisons yield partial subtotals only. They make no contribution to product counts.

This synthesis documents the internal method. H07 / research #39 is informational (`native_blocker: false`, `required_for: []`), so the method has no required external receiving decision. Shared semantics, source-field-use permissions and a consumer projection each require a separately documented decision if proposed. [Handoff register](../../planning/handoffs.json)

Parent #74 remains open pending acceptance and merge of an exact parent revision after independent non-author review and required checks. The dated vendor notes and synthetic fixture supply provenance and method examples. Product pricing verification, source-use approval and consumer acceptance remain separate outcomes. [Admission policy](../../docs/ADMISSION_POLICY.md)

Relevant local policies: [contributor instructions](../../CONTRIBUTING.md), [research workflow](../../docs/RESEARCH_WORKFLOW.md), [review/admission policy](../../docs/ADMISSION_POLICY.md), [source rights](../../THIRD_PARTY_RIGHTS.md), [research identity/evidence](../../docs/APPLICATION_CONTRACT.md).
