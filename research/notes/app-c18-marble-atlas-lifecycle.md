# Atlas API scene workflow distinctions

Partial documentary research for [APP-C18 issue #33](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/33). This supplements the [November 22 lifecycle and identity evidence](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/33#issuecomment-7081472842).

## Workflow and output

World Labs' English-language Developer API documentation, checked on 2026-12-14 UTC, describes separate operations with different inputs and outputs. These are documented workflows, with runtime and account entitlement unverified.

- The posed-image splat workflow uses views with depth and camera information to reconstruct an SPZ Gaussian splat. The guide asks users to inspect coverage and agreement among input views before reconstruction. Unseen areas may be invented or blurry. [Make splats](https://docs.atlas.worldlabs.ai/scene-to-splats).
- The splats2Mesh API accepts an SPZ scene and derives a surface from selected camera renders. Its documented options include a face-count target and optional collision boxes returned as a separate GLB asset. Geometry outside the selected views is not meshed. A collision-box asset and a reconstructed mesh serve different purposes. [Mesh task reference](https://docs.atlas.worldlabs.ai/api-reference/splats2-mesh).
- The AtlasChisel tutorial describes image generation and editing using target-camera, depth and mask inputs. Its blockout example uses depth to guide layout, with no guarantee of exact geometric reproduction. This image-generation workflow does not establish editable parametric CAD output. [AtlasChisel tutorial](https://docs.atlas.worldlabs.ai/atlas-chisel-tutorial).

Viewfinder and Chisel web export menus, editable CAD solids, dimensional accuracy and preservation through a CAD round trip remain Unknown. No API task or product was exercised.

## Source use and remaining scope

The [repository source policy](../../THIRD_PARTY_RIGHTS.md) calls for decisions on each source, field, artifact and intended use. The links and original summaries here do not establish permission to reuse documentation assets or to include a field in a downstream projection. Those decisions remain open.

The [category plan](../../planning/issue-bodies/APP-C18.md) also requires a bounded six-territory survey, reconciled candidate identities and coverage, scoped evidence and receiving decisions. This note is one partial input to that work.
