# Generated art provenance

## assets/icon.png

- Date (UTC): 2026-12-18
- Tool and model: Codex CLI `0.178.0`, model `gpt-6.2-astra` (exact model reported in session rollout JSONL)
- Seed: not supported
- Reference images: none
- Reason for replacement: the prior 2026-10-30 icon (`sha256 59220200a0557fb096aec062ad6ab9fb904b0675f999ea2c3bc78b1eb47eaa24`) failed strict QA (`contrast-on-card`: `#068E82` on `#F0FDFA` = `3.87:1 < 4.5:1`; `no-text`: OCR false positives `000, OO, U4`).
- Prompt (verbatim, Option A):

```text
Use your image generation capability to create ONE image. Do not modify any other files.

NEON NIGHT REPO ICON · Pick-Your-AI/pick-your-ai-applications

Create one square 1024 × 1024 px image of a single repository glyph.
Use a simple geometric silhouette with crisp flat outlines and one accent spark.
Fill the entire background with one perfectly flat #F0FDFA colour: no vignette, texture, gradient, shadow or glow in the background. Keep the glyph inside the central 688 × 688 px square.
Size class SQUARE: a squarish glyph about 600 to 660 px on each side.

GLYPH: Modular application directory frame with index bookmark. A bold flat geometric outline of a rounded square application window divided asymmetrically into one tall left sidebar panel and two stacked right bento tiles of unequal height, with a short angled ribbon bookmark notch extending from the lower-right corner. Every tile is an empty geometric outline drawn with thick, uniform-width continuous strokes and generous spacing, with no repeating circles, no chain links, no letters, no numbers, no UI text, and no interior icons.
SPARK PLACEMENT: One small filled four-point diamond spark centred inside the upper-right bento tile.
PALETTE: solid flat outline #0F766E only; one small filled spark in #B45309.
The spark is the only filled shape and the only element in #B45309; keep every stroke solid #0F766E so the glyph stays high-contrast and distinct at 48 px.

No text, letters, numbers, words, logos, brand marks, human figures, robots, brains, purple, violet, or third-party IP.

Produce one image. Do not render the repository name in the image.

SURFACE RULES (strict): the background is ONE flat solid #F0FDFA, perfectly uniform edge to edge: no vignette, texture, gradient, shadow, glow or noise. Draw the glyph with flat, uniform-width bold strokes in #0F766E only, no fills except exactly one small filled spark in #B45309. Use no other colours. One single glyph, centred, nothing near the edges. No text, letters, numbers, logos or marks.
```

- Candidates: requested 1 image × 4 serial slots (round 1):
  - Slot 1 (selected; session `01a286dc-0dc2-71f3-9169-27a46896131f`, source `$CODEX_HOME/generated_images/01a286dc-0dc2-71f3-9169-27a46896131f/exec-192360a8-f777-42e9-8ada-7a13e3d6256c.png`): passed all 12/12 strict checks (`5.13:1` contrast on `#F0FDFA`, nearest family ink ΔE `5.3`, OCR clean, crisp uniform strokes and single `#B45309` spark legible at 48 px and 200%); selected as first survivor in generation order.
  - Slot 2 (session `01a286dc-6778-7f92-b6fa-b433ea08e46e`, source `$CODEX_HOME/generated_images/01a286dc-6778-7f92-b6fa-b433ea08e46e/exec-33997474-5bdf-493b-a1ea-4d6181b823c4.png`): passed 12/12 strict checks (`5.40:1`, OCR clean); not selected because slot 1 passed first in generation order.
  - Slot 3 (session `01a286dc-e280-7722-90bb-5475712c884c`, source `$CODEX_HOME/generated_images/01a286dc-e280-7722-90bb-5475712c884c/exec-fead5bda-195c-45d4-b20d-446d9b1587cc.png`): passed 12/12 strict checks (`5.40:1`, OCR clean); not selected because slot 1 passed first in generation order.
  - Slot 4 (session `01a286dd-3ec5-7681-bc7f-0facd7a05f7c`, source `$CODEX_HOME/generated_images/01a286dd-3ec5-7681-bc7f-0facd7a05f7c/exec-0cf32b0e-ec5f-4879-9d60-a1e9a1394600.png`): passed 12/12 strict checks (`5.34:1`, OCR clean); not selected because slot 1 passed first in generation order.
- Post-processing: `github-showcase-skill` `showcase.py 1.0.0` `content icon normalize --ground auto --strict --min-contrast 4.5 --ocr` (keyed from `#E6FAF8`, Lanczos resample, trimmed `[226, 228, 1027, 1121]` to 1024 × 1024 transparent RGBA inside live area `[168..856]`); output sha256 `9e5698735942d7ea5ec1b26b6b3faee7b8fa294159b897520c375935d6a5a097`; size `199,456` bytes (`194.8 KB`).
- Alt text: Illustration: flat teal outline of a modular application directory frame with a ribbon bookmark notch and one amber four-point spark in the upper-right tile.

## Deterministic showcase surfaces (`docs/images/banner.png`, `docs/images/card.svg`, `assets/social-preview.png`)

- Generated deterministically by `github-showcase-skill` `showcase.py 1.0.0` (`ct-std-v1`) using the single-amber Pick Your AI brand configuration (`config_sha256: 300b5450ece5975a6c6b35a7550fd3e8921fad5cd5d31a727fdd69af2f4db4e1`) and `assets/icon.png` above; exact digests and layout boxes are recorded in `docs/images/.showcase.json`.
- Original code and documentation are licensed under the MIT License (`LICENSE`); third-party material remains subject to `THIRD_PARTY_RIGHTS.md`.
