# Accessibility and assistive applications

APP-C44 · Partial research · Sources checked 2026-12-12 · [Issue #59][issue]

## User decision

Choose an authoring or remediation workflow based on what the software drafts,
where it processes the input, and what a reviewer still has to check in the
delivered document. APP-C44.06 was a gap in the prior category investigation.
This pass covers image descriptions in Microsoft 365 and PDF structure in Adobe
Acrobat. [Prior reconnaissance][reconnaissance] · [Historical survey packet][packet]

## Scope and discovery

The sample consists of two publisher workflows and W3C techniques for checking
their outputs where applicable. The source frame is public English-language
support, release and standards documentation. The Microsoft Support locale is
US English. Actual country, tenant and channel availability are Unknown unless
a cited release explicitly bounds the claim. The pass stopped after checking
both workflows for the five comparison fields below. It establishes no market
denominator. Source access was documentary through 2026-12-12.

Microsoft 365 is the offering context for the Word and PowerPoint authoring
features. The on-device and on-demand paths are deployment variants of the
feature. Copilot+ PC hardware, the separate Copilot license and any underlying
models are separate entities. Acrobat is the host application for PDF
remediation. Its cloud and local taggers are processing paths within the
desktop workflow. Acrobat Services APIs belong to a separate API workflow and
would need their own evidence for entitlements and behavior. Manual editing and
automated checking can accompany either workflow. AI involvement is documented
for the Microsoft generator and Adobe's AI-powered tagging.
[Microsoft feature FAQ][microsoft-faq] · [Adobe accessibility overview][adobe-overview]

## APP-C44.06 comparison

The product claims below are **Documented** from publisher sources dated or
accessed as indicated. Statements about processing, data use and publisher
testing are vendor claims. Independent measurement and actual user testing in
this survey are Unknown.

| Comparison field | Microsoft 365 Word and PowerPoint | Adobe Acrobat desktop |
| --- | --- | --- |
| Access need and supported workflow | Drafts alternative text for static images. The publisher's Windows Insider posts describe the on-demand update for Microsoft 365 Version 2511, build 19426.20168 or later, and the automatic insertion-time update for Copilot+ PCs at Version 2512, build 19530.20006 or later. These are the conditions documented for the respective updates. The author can review and edit the suggestion or identify decorative content. [Feature FAQ][microsoft-faq] · [On-demand release][microsoft-on-demand] · [Copilot+ release][microsoft-local] | The accessibility tool can apply structural PDF tags, including for headings, lists, tables and reading order. Adobe describes a cloud setting and checks document suitability before using it. The help shows Windows and macOS preferences. The precise cloud-feature minimum build, track and entitlement are Unknown in these sources. [Accessibility overview][adobe-overview] · [Cloud tagging help][adobe-tagging] |
| Assistive technology interoperability | Alternative text is intended for screen-reader users. Actual interoperability depends on how the saved or exported artifact represents the image and its description. No screen-reader, viewer or export combination was checked here. [Alt text guide][microsoft-alt] · [W3C PDF1][w3c-alt] | Tags provide structure that PDF assistive technology can use. Document order, keyboard focus and the availability of meaningful image alternatives still need to be checked on the delivered artifact. No Acrobat/viewer/assistive-technology combination was checked here. [Acrobat Pro checker help][adobe-checker] · [W3C PDF3][w3c-order] · [W3C PDF1][w3c-alt] |
| User testing and conformance evidence | Microsoft describes human and automated model evaluation and warns that individual suggestions may be incomplete or inaccurate. The publisher's account provides no conformance result for an authored document. [Feature FAQ][microsoft-faq] | Adobe's checker can flag cases for manual review. Its Pro guide specifically calls for manually verifying logical reading order. An auto-tagging success message and a checker's reported results are inputs to document review. Artifact-level WCAG and PDF/UA conformance remain Unknown. [Cloud tagging help][adobe-tagging] · [Acrobat Pro checker help][adobe-checker] · [W3C PDF3][w3c-order] |
| Offline, latency and failure behavior | Microsoft describes local generation on eligible Copilot+ PCs and a requested generation path that sends the image to its cloud model on other devices. The local statement covers that generation path. First-time provisioning, failure behavior and latency were unmeasured. [Feature FAQ][microsoft-faq] | With cloud tagging enabled, Adobe documents local tagging for PDFs that Acrobat finds unsuitable for the cloud path. The help leaves network-outage behavior, fallback tag quality and latency Unknown. [Cloud tagging help][adobe-tagging] |
| Privacy, language and affordability | Microsoft describes on-device processing for the Copilot+ path and says image content sent for requested generation is neither retained nor used for model training. The local generation path is currently documented as English only. The online language list is separate. The FAQ requires a Microsoft 365 subscription and says a separate Copilot license is unnecessary. Actual price, tenant eligibility and regional activation are Unknown. [Feature FAQ][microsoft-faq] | Adobe says the cloud tagging feature does not save the PDF in the cloud. Processing retention, training use, data residency and language coverage remain Unknown from that statement. Current plan prices, trial treatment and regional access are Unknown. [Cloud tagging help][adobe-tagging] |

The Microsoft FAQ and alt-text guide were read on 2026-12-12. The cited
on-demand post was updated 2025-12-02, and the Copilot+ post was published
2025-12-22. Adobe's tagging and checker guides were both updated 2026-02-26.
W3C PDF1 was updated 2026-11-16 and PDF3 on 2025-07-15. The W3C techniques
describe ways to check the artifact. They supply no product-specific test result.

## Evidence needed for artifact acceptance

These are proposed checks for synthetic fixtures. Execution and results are pending.

| Case | Evidence to record |
| --- | --- |
| A chart where its conclusion matters to the surrounding document | Check that the alternative conveys the relevant meaning in context, then verify that assistive technology exposes the intended alternative in the exact exported artifact. Record authoring build, format, viewer and assistive technology. [W3C PDF1][w3c-alt] |
| A two-column PDF with a table and a focusable link | Compare logical reading order and keyboard focus order with the intended sequence after tagging and correction. Record file revision, tagging path, any manual repairs and the tool or assistive technology used. [W3C PDF3][w3c-order] |
| A local generation path versus a cloud-dependent path | Record the actual build, language, prerequisites and connectivity for each path. Distinguish an explicit cloud-eligibility fallback from failure when the network is unavailable. [Microsoft feature FAQ][microsoft-faq] · [Adobe tagging help][adobe-tagging] |

## Other C44 territories

| Territory | Evidence available for follow-up |
| --- | --- |
| APP-C44.01 Visual assistance and description | Historical visual assistance leads and the Envision lifecycle qualification are in the issue. Current eligibility and measured behavior remain Unknown for this pass. [Reconnaissance][reconnaissance] · [Envision follow-up][envision] |
| APP-C44.02 Hearing and caption assistance | Earlier issue evidence scopes embedded Apple and Microsoft features. Current release-specific availability and conformance remain Unknown for this pass. [Captioning follow-up][captions] |
| APP-C44.03 Augmentative communication | Earlier issue evidence distinguishes board authoring from personal voice synthesis. Plan and compatibility boundaries still need reconciliation. [Communication follow-up][communication] |
| APP-C44.04 Reading and cognitive assistance | The earlier reconnaissance notes overlapping document assistance. Dedicated evidence remains Unknown. [Reconnaissance][reconnaissance] |
| APP-C44.05 Motor access and alternative interaction | Dedicated evidence remains Unknown. [Reconnaissance][reconnaissance] |
| APP-C44.06 Accessible authoring and remediation | Two embedded publisher workflows have a scoped comparison above. Artifact checks and exact channel, region and plan coverage remain open. |

## Source use and handoff

This note contains original summaries and links. Permission to reuse individual
source fields, copied materials and assets for display, caching, export or
redistribution is unresolved. The vendor terms and WAI permissions are review
inputs. Product and pricing intake still require reconciled candidate identities
and category coverage, including the historical issue packet. Independent
review of this note and any applicable source-use and receiving decisions are
pending. There is no consumer projection in this research pass.
[Microsoft site terms][microsoft-terms] · [Adobe terms index][adobe-terms] · [WAI material permissions][wai-rights]

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/59
[reconnaissance]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/59#issuecomment-6964105266
[packet]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/59#issuecomment-7088502989
[envision]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/59#issuecomment-7101184148
[communication]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/59#issuecomment-7113356840
[captions]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/59#issuecomment-7152036911
[microsoft-faq]: https://support.microsoft.com/en-us/accessibility/copilot/frequently-asked-questions-about-ai-generated-alt-text
[microsoft-alt]: https://support.microsoft.com/en-us/accessibility/office-accessibility/everything-you-need-to-know-to-write-effective-alt-text
[microsoft-on-demand]: https://techcommunity.microsoft.com/blog/Microsoft365InsiderBlog/richer-alt-text-in-word-and-powerpoint-powered-by-generative-ai/4466593
[microsoft-local]: https://techcommunity.microsoft.com/blog/Microsoft365InsiderBlog/automatic-alt-text-generation-in-word-and-powerpoint-on-copilot-pcs/4479186
[adobe-overview]: https://business.adobe.com/products/acrobat-business/pdf-accessibility
[adobe-tagging]: https://helpx.adobe.com/acrobat/desktop/make-pdfs-accessible/create-and-check-accessible-pdfs/cloud-auto-tagging-accessibility-pdfs.html
[adobe-checker]: https://helpx.adobe.com/acrobat/desktop/make-pdfs-accessible/create-and-check-accessible-pdfs/create-verify-pdf-accessibility.html
[w3c-alt]: https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF1.html
[w3c-order]: https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF3.html
[microsoft-terms]: https://www.microsoft.com/en-us/legal/terms-of-use
[adobe-terms]: https://www.adobe.com/legal/terms.html
[wai-rights]: https://www.w3.org/WAI/about/using-wai-material/
