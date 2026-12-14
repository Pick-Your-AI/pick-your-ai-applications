# Issue 98: synthetic category coverage worksheet

Status: **proposal for review**, 2026-12-13. This bounded thought experiment uses invented workflows and identities only; it is not product research, an admitted corpus, a market survey, a taxonomy adoption decision, or a consumer deliverable. It addresses part of [#98](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/98); keep the issue open.

## Basis and decision rules

The primary local evidence is [taxonomy 0.1.0](../../taxonomy/taxonomy.json), at main `432bc90f0b46137bdcb7cf39c259ae8c2df3be1c`, and its [scope and counting method](../../docs/TAXONOMY_AND_COVERAGE.md). These describe a proposed structure, not product facts. C03 covers written editorial work; C22 covers marketing work; C13 covers analytics and prediction. A usable application needs material AI involvement; models and datasets alone are distinct entities. For this exercise, propose one main workflow as the primary category and other supported workflows as secondary memberships; the current structured contract does not establish a primary-category field. Facets do not create new product identities.

The following hypothetical facts are stipulated for this exercise, not independently measured or vendor claims. No real source, release, plan, region, or access has been checked.

| Synthetic candidate | Hypothetical workflow and decision | Category memberships | Illustrative facets and unknowns |
| --- | --- | --- | --- |
| A | One identifiable application drafts campaign text and provides a campaign planning and evaluation workflow. Its main user task is marketing. Include one product; the editorial workflow is a secondary membership, not a second product. | Primary APP-C22; secondary APP-C03 | `audience=small_business`, `access_surface=web`, `ai_role=generative` are stipulated for this scenario only. Industry, language, geography, release and plan are Unknown. |
| B | One identifiable analytics application uses a predictive model to forecast a synthetic operational metric in a user-facing decision workflow. Include as a non-generative application. | Primary APP-C13 | `audience=enterprise`, `access_surface=web`, `ai_role=predictive` are stipulated only. Industry, language, geography, release and plan are Unknown. |
| X | A standalone prediction model and dataset offered without an identifiable user-facing application workflow. Exclude from application product counts; retain as a component/discovery lead for the appropriate existing research owner. | No admitted category | Its use inside an application is Unknown; do not infer an application or a negative capability claim. |

## Accounting check

Consider four category-specific synthetic sightings: A in C03, A in C22, B in C13, and X considered for C13. They are separate sighting IDs in this example. C03 has one sighting and product set `{A}`; C22 has one and `{A}`; C13 has two and `{B}`, with X excluded. Thus the three category membership counts sum to **3**, but their set union `{A, B}` contains **2 distinct admitted products**. Four sightings are not four products; X contributes one sighting and zero admitted products. No offerings are established by this thought experiment. These are worksheet calculations, not ledger counters or coverage percentages.

A is reachable by either job category and once in an unfiltered distinct-product result. The stipulated audience and web surface can filter A without making extra entries. No industry is asserted for either product, and the current taxonomy has no industry facet; an industry filter is not demonstrated by this exercise. Platform here is the access-surface facet, not a separate product identity. This demonstrates a proposed classification and union rule; it does not prove a deployed browse interface or behavior when real data is incomplete.

## Review and acceptance still needed

Check the categories and stipulated memberships against the exact taxonomy revision, and assess whether the assumptions and exclusion make sense. For real products, resolve identity, material AI involvement and each scoped workflow and facet using dated primary evidence, retaining Unknown and source conditions; reconcile included and excluded sightings against actual records. Structural validator success is separate from factual review. Independent review of the exact revision, the broader acceptance matrix, taxonomy adoption and any receiving decisions remain pending. Source-use permission, publication and delivery require separate evidence and approval. No real-world coverage, completeness or usability conclusion follows from this worksheet.
