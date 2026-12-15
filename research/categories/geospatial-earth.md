# APP-C43 · Geospatial, earth observation and surveying

This partial decision record helps a survey or reconstruction team assess whether a tool can classify an existing point cloud while preserving reviewed labels. Positional accuracy and fitness for a particular survey remain open. [Research issue #58][issue]

## Bounded source pass

On 2026-12-12 UTC, this pass read three public English-language Esri ArcGIS Pro 3.6 help pages. It started with the classification tool and followed the versioned workflow and evaluation references. The denominator is one publisher family and one classification workflow, with discovery ending after those three pages. The other territories below use historical leads only. Region, market availability, interface languages and exact patch or distribution channel are Unknown. Claims below use primary publisher documentation with the evidence state **Documented**. Runtime results and independent measurements are Unknown. [Tool reference][classifier] · [Workflow overview][workflow] · [Evaluation reference][evaluation]

Include identifiable end-user software with documented material AI assistance. For this pass, ArcGIS Pro is the candidate application, Esri is the publisher, 3.6 is the documented release and 3D Analyst is the licensed extension. The point-cloud tool and the earlier ArcGIS Pro raster lead are workflows within that product. The named Survey123 field-collection lead warrants separate identity review. Route input datasets and model packages to their respective evidence owners. [Tool reference][classifier] · [Historical raster lead][raster] · [Historical Survey123 lead][survey123] · [Canonical boundaries](../../docs/ORGANIZATION_ALIGNMENT.md#canonical-boundaries-and-handoffs)

## ArcGIS Pro 3.6 comparison

| Comparison field | Documented behavior and open questions |
| --- | --- |
| Spatial and temporal resolution and coverage | The tool uses a trained deep-learning model to assign class codes to points in a LAS dataset layer. Esri specifies matching input attributes and recommends point density and distribution similar to the model's training data. A processing boundary limits which points are evaluated. When a reference raster supplies relative height, points outside its coverage are also omitted. Ground resolution, time coverage and fitness for other inputs are Unknown. [Tool reference][classifier] |
| Coordinate and reference-system behavior | For input without a projected coordinate system, Esri documents an environment setting to select a projected system for classification. Models trained with relative height require a compatible reference surface. The stored output coordinate system, vertical datum and coordinate fidelity are Unknown for this pass. [Tool reference][classifier] |
| Source and licensing provenance | The tool accepts a model definition or deep-learning package alongside the LAS input. A particular package's version and training provenance, the point cloud's provenance and the rights for each input and intended use remain Unknown. [Tool reference][classifier] |
| Accuracy, uncertainty and review | All input points in the processing scope are eligible for relabeling by default. An operator can limit changes to selected class codes or preserve selected codes. This controls which labels can change; it is distinct from excluding classes from model evaluation to match the training setup. A preserved label is not evidence that the model independently confirmed it. Esri's separate evaluation tool compares label predictions with a classified reference cloud and reports per-class statistics. That comparison concerns agreement on labels. Survey positional error, uncertainty and the results of human review on any particular data are Unknown. [Tool reference][classifier] · [Evaluation reference][evaluation] |
| Access, export and use restrictions | Basic, Standard and Advanced editions each require the 3D Analyst extension and the tool requires compatible deep-learning libraries. License fees, regional entitlements, export behavior, permitted output reuse, privacy and security terms, and accessibility are Unknown. [Tool reference][classifier] · [Workflow overview][workflow] |

## Research territories

| Territory | Evidence lead and gap |
| --- | --- |
| APP-C43.01 Earth-observation analysis | Historical Picterra and UP42 leads await offer-specific AI workflow and imagery-rights evidence. [November 17 evidence][raster] |
| APP-C43.02 Mapping and GIS assistance | Historical ArcGIS Pro raster extraction and Earth Engine Code Editor leads await consistent release and entitlement evidence. [November 17 evidence][raster] · [November 22 evidence][earth-engine] |
| APP-C43.03 Surveying and reconstruction workflows | The 3.6 point-cloud classification workflow is the focus of this pass. Historical Survey123 field collection awaits separate reconciliation. Applicable positional accuracy remains open. [Tool reference][classifier] · [November 23 evidence][survey123] |
| APP-C43.04 Location intelligence | Historical MapBrowser and Mapillary leads await offer-level coverage and data-reuse evidence. [November 23 evidence][location] |
| APP-C43.05 Disaster and change monitoring | Historical leads cover ICEYE flood events and SkyFi site change. Coverage and independent validation remain open for both. Evidence for ICEYE disaster-response use is also pending. [November 19 evidence][change] |
| APP-C43.06 Spatial planning and geospatial search | Historical Forma Site Design and UrbanFootprint Analyst leads await exact offering and user-facing AI workflow evidence. [November 25 evidence][planning] |

## Review and handoff

The historical packet preserves its own provenance and candidate dispositions. The next research pass should reconcile those sightings and subsequent leads before proposing a candidate manifest and shared ledger revision. Product admission, field-by-use rights, formal non-author review and receiving decisions remain pending. This model-assisted documentary research uses original summaries and source links. Record material contributor affiliations at PR intake. Reviewers should record rights for the intended use of each field and tie any consumer acceptance to the exact artifact revision. [November offline packet][packet] · [Third-party source policy](../../THIRD_PARTY_RIGHTS.md) · [Consumer handoffs](../../docs/HANDOFFS.md)

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58
[classifier]: https://pro.arcgis.com/en/pro-app/3.6/tool-reference/3d-analyst/classify-point-cloud-using-trained-model.htm
[workflow]: https://pro.arcgis.com/en/pro-app/3.6/help/data/las-dataset/introduction-to-deep-learning-and-point-clouds.htm
[evaluation]: https://pro.arcgis.com/en/pro-app/3.6/tool-reference/3d-analyst/evaluate-point-cloud-classification-model.htm
[packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58#issuecomment-6969718266
[raster]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58#issuecomment-6968156124
[earth-engine]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58#issuecomment-7082244474
[survey123]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58#issuecomment-7099871183
[location]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58#issuecomment-7105515012
[change]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58#issuecomment-7006495493
[planning]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58#issuecomment-7156029626
