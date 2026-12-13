# APP-C17 audio, voice and music creation

## Audacity editing with the Intel OpenVINO plug-ins

The earlier [APP-C17 packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/32#issuecomment-6964653124) retained OpenVINO AI Plugins for Audacity as an unresolved lead. This pass asks which desktop host release supports the documented editing workflow and what that workflow delivers inside the editor. The research disposition is partial.

### Survey boundary

On 2026-12-12 UTC, this pass inspected public English-language documentation from Audacity and Intel. Discovery used the queries `site:audacityteam.org Intel OpenVINO AI plugins Audacity Noise Suppression Music Separation release editing offline official` and `site:github.com intel openvino-plugins-ai-audacity stable release Audacity OpenVINO AI plugins Audacity Windows exact version release license`, then followed the product and release links. The denominator is one pre-existing lead and one Intel Windows installer release. Its comparison points are the host versions named in the release and the current version shown by Audacity on the access date. The pass stops at those sources. Country-specific distribution, other languages, other plug-in releases and other platform packages remain unexamined.

### Product and version decision

| Entity | Research disposition and source |
| --- | --- |
| Audacity desktop | Host application and the product candidate for APP-C17.04. The Audacity Team product site documents the OpenVINO effects as add-ons for the editor. The canonical product ID and legal operator are Unknown. [Audacity plug-in page](https://www.audacityteam.org/download/openvino/) |
| Intel OpenVINO AI Plugins for Audacity | Intel publishes the versioned plug-in bundle. Its editing workflows run inside Audacity. Record an integration relationship to the host, with zero additional standalone products from the bundle. [Intel release](https://github.com/intel/openvino-plugins-ai-audacity/releases/tag/v3.7.1-R4.2), [pinned Intel README](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/README.md) |
| OpenVINO runtime and Demucs v4 | Proposed cross-references are OpenVINO runtime to T2 `inference_engine` and Demucs v4 to T1 `model`. The Intel README links both upstream entities and identifies Demucs v4 as the model used for separation. Canonical component IDs are Unknown. [Pinned Intel README](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/README.md), [pinned research contract mapping](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/713d22060594552e6d541aa086af9079e22427d0/docs/CONTRACT_MAPPING.md) |

Intel's `v3.7.1-R4.2` release page points to commit `87d5d4dea03a53b9a91893e20e7c10224e50109f`. The compatibility section names 64-bit Audacity 3.7.1 on Windows as the installer target. The notice above it also names 3.7.3 as compatible and describes an upgrade from 3.7.1 or 3.7.2 with the plug-ins already installed. A fresh installation of the package on 3.7.2 or 3.7.3 remains Unknown in this pass. Release note wording is dated to the source check. The underlying code and feature documentation are pinned to the commit. Evidence grade `primary_documentation`, source checked 2026-12-12, installation unverified. [Intel R4.2 release](https://github.com/intel/openvino-plugins-ai-audacity/releases/tag/v3.7.1-R4.2), [Audacity 3.7.3 release](https://github.com/audacity/audacity/releases/tag/Audacity-3.7.3)

Audacity's download page listed 4.0.2 on 2026-12-12. Its plug-in page warned that OpenVINO plug-ins were incompatible with the latest host. Treat that as a dated publisher compatibility warning for the advertised distribution and host. Evidence grade `primary_documentation`, source checked 2026-12-12, compatibility unverified. [Audacity download](https://www.audacityteam.org/download/), [Audacity plug-in page](https://www.audacityteam.org/download/openvino/)

### APP-C17.04 comparison

The documented workflow below applies to the pinned Intel bundle in the 64-bit Windows Audacity 3.7.1 host scope. Capability statements are `vendor_claim`, checked 2026-12-12 and unverified. Plan, account entitlement, region and locale are Unknown where applicable.

| Comparison field | Finding and evidence |
| --- | --- |
| Creation and editing controls | Documented. Music Separation takes a selection from a mono or stereo track, gives the user a choice of two- or four-stem separation and creates the resulting tracks in the Audacity workspace. Noise Suppression exposes a noise model and inference-device selection. Intel describes the plug-in inference as running on the user's computer. Installation traffic, any host telemetry, performance and accessibility remain Unknown. [Pinned separation documentation](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/doc/feature_doc/music_separation/README.md), [pinned suppression documentation](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/doc/feature_doc/noise_suppression/README.md), [pinned Intel README](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/README.md) |
| Supported audio formats and delivery | Music Separation creates two or four new tracks inside the project. Noise Suppression directly modifies the selected tracks. Encoded file formats, batch export behavior and limits for this stack remain Unknown. [Pinned separation documentation](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/doc/feature_doc/music_separation/README.md), [pinned suppression documentation](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/doc/feature_doc/noise_suppression/README.md) |
| Consent and voice-use controls | Unknown for imported voice and separated vocal tracks. The workflow documentation describes track separation. Consent, authorization and permitted reuse of the underlying recording require separate evidence. [Pinned separation documentation](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/doc/feature_doc/music_separation/README.md) |
| Commercial and output licensing conditions | Intel identifies GPL v3 for the plug-in repository, a `primary_documentation` finding checked on 2026-12-12. Rights in input recordings, individual bundled models, extracted tracks and source material used for downstream display or export remain Unknown. [Pinned Intel README](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/README.md), [pinned repository license](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/LICENSE.txt) |
| Metering, credits and media limits | Unknown. The pinned guides identify local processing controls. Price, usage quotas, supported input duration and hardware-specific limits need separate evidence. [Pinned Intel README](https://raw.githubusercontent.com/intel/openvino-plugins-ai-audacity/87d5d4dea03a53b9a91893e20e7c10224e50109f/README.md) |

### Coverage and review

| Territory | Coverage in this pass |
| --- | --- |
| APP-C17.01 Speech generation and narration | Unexamined. The TTS WebUI lead remains in the earlier packet. |
| APP-C17.02 Voice design and authorized conversion | Unexamined. |
| APP-C17.03 Music generation and composition | Unexamined. This pass covers audio editing and treats stem separation as editing. |
| APP-C17.04 Audio editing and enhancement | One prior lead scoped to one plug-in release, with documented host compatibility, editing controls and in-project delivery. |
| APP-C17.05 Sound design and effects | Unexamined. |
| APP-C17.06 Podcast and broadcast production | Unexamined. |

The other documentary leads remain recorded in [the November 19 survey](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/32#issuecomment-7001849553), [the November 22 survey](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/32#issuecomment-7078509113) and [the November 23 supplement](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/32#issuecomment-7102613032). This pass accounts for one examined lead, zero admitted products or offerings and zero independently reproduced claims. It carries no market denominator. Evidence collection consisted of reading and citing public documentation. Installation, audio processing and device measurements are unperformed.

The [source-use decision register](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/72) is the route for exact source, field and intended-use review. Terms for inclusion in a future consumer export or display remain Unknown. This evidence note proposes no contract, data or consumer projection change. Category acceptance remains pending the broader survey, canonical identity and candidate/ledger reconciliation, independent exact-revision review and any required source-use and receiving decisions. [Review policy](../../docs/REVIEW_POLICY.md), [consumer handoffs](../../docs/HANDOFFS.md)

Preparation used OpenAI model assistance. The independent documentary review of this revision is pending in the review record.
