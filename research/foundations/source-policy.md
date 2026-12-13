# Application source attribution and intended-use decisions

Refs #72 (APP-F03.01). This partial guidance and its test fixture describe how
to document public attribution and decide which uses need permission. The live
source inventory (#104), intended-use assessment (#105), review of actual
decisions and any receiving decisions remain open. Production adoption requires
its own review. Research #41 and #60 are informational links to canonical source,
rights and freshness guidance. Research #509 defines the application scope,
while T1, T4 and market research retain their respective model, component and
market records. The local Applications contract governs application records,
with shared component types governed by research's frozen `contracts/v1`.
[Organization alignment](../../docs/ORGANIZATION_ALIGNMENT.md) · [Application contract](../../docs/APPLICATION_CONTRACT.md)

## What each source can support

| Source class | Evidence to seek and scope to record |
| --- | --- |
| Official documentation | Use the publisher's versioned guide, release notes or applicable plan terms for the field it controls. Record edition, release, platform, region, language and date as applicable. Grade capability and performance statements according to the evidence. |
| App stores | Identify the storefront, listing publisher, region, platform and listing revision or check date. Assess published listing facts and copied listing material separately. |
| Repositories | Pin the release or commit and relevant path. Check which files the license covers and review documentation, data and brand assets under their own terms. Bind implementation evidence to the application release before drawing a product conclusion. |
| Directories | Treat entries as discovery leads and follow their provenance to primary material. Review compiled listing data and reuse terms separately. |
| Reviews | Attribute the reviewer and distinguish an opinion, an observed condition and an independently reproducible result. Check rights for review text, excerpts and associated media. |
| Vendor submissions | Identify the submitting party and material affiliation where relevant. Use the submission to locate public evidence and grade each claim separately. Review any supplied asset against the submitted grant and the submitter's authority. |
| Permitted public registries | Pin the entry, revision and publisher. Check access terms and the scope of the registry's authority for the exact field, including any different terms for bulk retrieval or reuse. |

Record the publisher and stable public locator, exact document or asset and
revision, section or item, actual check date and access outcome, and the exact
field path and claim scope. Distinguish primary documentation, vendor claims,
independent measurement and estimates. A failed, gated or withdrawn source
leaves a gap. Record what happened and what needs rechecking. Missing evidence
leaves the claim Unknown. A source check establishes what was inspected on
that date. Independent verification has its own evidence and receipt.
[Research workflow](../../docs/RESEARCH_WORKFLOW.md) · [Claim attribution](claim-attribution.md)

## What each decision covers

Record one decision for each exact source, material, revision, field and
intended use. Keep retrieval and internal research distinct, including manual
and automated access where applicable. Review public display, caching,
download/export, API delivery, commercial use and redistribution separately.
The application contract names `display`, `cache`, `export`, `api` and
`commercial`. Record retrieval, internal research and redistribution
separately in research guidance or evidence notes pending any contract
decision. For a field supported by multiple sources, check each admitted
source for the proposed use. Public access and a software license each have
their own scope.
[Application contract](../../docs/APPLICATION_CONTRACT.md) · [Third-party rights](../../THIRD_PARTY_RIGHTS.md)

Record the decision and its basis in the applicable terms, license clause
or scoped grant. Record the basis check date and any effective or end date,
the reviewer and exact reviewed revision and receipt when available, the
credit and link to retain, applicable notices and retention limits, and
conditions for withdrawal or correction. Treat logos,
screenshots and benchmark material as separate items with their own revision,
rights basis and conditions. Benchmark evidence also needs its own method,
conditions and limitations. Pending review or Unknown, unclear, expired,
denied or withdrawn permission keeps the affected use withheld. Retain a
sanitized account of the gap and recheck after a changed source, revision or
terms. On withdrawal, pause the affected use, preserve permitted history and
coordinate correction or removal with any affected receiving owner.
[Third-party rights](../../THIRD_PARTY_RIGHTS.md) · [Review policy](../../docs/REVIEW_POLICY.md) · [Handoffs](../../docs/HANDOFFS.md)

Public Git is itself publication. Use original factual summaries and stable
public citations where permitted. Keep private or gated material, credentials,
identifying details from restricted evidence, and unapproved copied content
outside public Git. A source citation credits the publisher and identifies
the evidence. Reusing its material needs a decision for that material and use.
[Research workflow](../../docs/RESEARCH_WORKFLOW.md) · [Contributing](../../CONTRIBUTING.md)

## Offline example and review

The [standalone test fixture](../../tests/fixtures/synthetic_source_use_decisions.json)
uses `identity.name` from a fictional guide. Display is allowed only for the
guide's example, and export is withheld. Display of the separate marketplace
title remains pending. The dates and attribution credit are synthetic and all
rights decisions are illustrative. The fixture is for tests only.
[Contributing](../../CONTRIBUTING.md)

```sh
python3 -m unittest discover -s tests -p 'test_source_use_decisions.py' -v
```

At the fixed example cutoff, the tests check the stable source locator and
exact source, field and use match, reject the expired decision on the following
day, and confirm that ordinary intake rejects the fixture. Actual source
access, application behavior, permission, fulfillment of attribution
conditions and release require their own evidence. Obtain non-author review
at the exact revision and record any affected receiving owner's decision with
the immutable artifact and revision, reviewer, date, fields, uses, retained
conditions and correction procedure.
Keep missing decisions pending. This example sits outside the coverage ledger,
application intake and consumer delivery.
[Review policy](../../docs/REVIEW_POLICY.md) · [Handoffs](../../docs/HANDOFFS.md)
