---
name: build-simple-research-ppt
description: Build a local research or weekly-update PowerPoint from a user-provided page-by-page outline. Use the user's preferred simple white template with concise English text, LaTeX source formulas, figures, tables, and embedded videos. Applies to local PPTX creation, not native Google Slides editing.
---

# Simple research PowerPoint

Create a finished local `.pptx` following the user's page-by-page content and order. The style defaults and bundled helper are self-contained; no private template or prior deck is required. Treat these as defaults and follow the user's explicit design and language choices.

## Established preferences

- Preserve the requested slide count, sequence, and content. Do not add an agenda, cover, conclusion, or references slide unless requested. Future decks need not have seven slides.
- Default to concise English on slides even when the outline is Chinese. Keep technical meaning, units, and experimental scope.
- White background, near-black Arial text, 16:9 canvas (13.333 × 7.5 inches). No decorative gradients, colored cards, or stock illustrations.
- Titles around 29 pt; normal prose 20–25 pt; technical prose 16–19 pt; table cells 14–16 pt; source/footer text 10–12 pt. Prefer shortening wording over shrinking text further.
- Keep approximately 0.5-inch outer margins, generous whitespace, and consistent alignment. Use two columns for implementation vs. integration; a 2×2 grid for four results videos; text left / large photograph right for hardware and capture setup.
- Formulas stay editable as literal LaTeX inside `\[...\]` text boxes by default. This is the user's chosen workflow, not a claim that all PowerPoint versions auto-render LaTeX. PDF previews show source text. If the user requests rendered or native equations, adapt accordingly.
- Embed requested MP4 videos into the PPTX, with representative poster frames and short captions. Preserve originals without re-encoding unless compatibility or file size requires it. Do not substitute external links for embedded videos.
- Use compact tables for speed comparisons and experiment results; use provided plots and photos wherever relevant.

## Evidence and composition

Read the supplied reports, JSON/CSV metrics, code, and media before writing factual claims. Resolve approximate paths by searching the supplied directory. Inspect pictures and representative video frames. Select legible figures and poster frames.

Distinguish measured results from analytical references, frozen-state profiles from full-rollout throughput, and actual experimental configs from the latest intended settings. If the user explicitly supplies a revised parameter, use it for the described setup; document a historical media mismatch in slide notes or a compact caption without relabeling that media. Keep sources, full paths, detailed settings, and qualifications in speaker notes when they are useful but would clutter the slide. Do not invent a mapping between unnamed videos and experimental surfaces.

For speed tables, state hardware, time step, timing scope, and precision when available. Define real-time ratio explicitly (simulated duration / wall time). Do not imply that contact vs. no-contact timing proves acceleration, or compare incompatible benchmarks as a speedup.

## Local production

Use Python 3.10+ with `python-pptx` and Pillow (see [requirements.txt](requirements.txt)). FFmpeg is needed only for embedded-video poster frames. LibreOffice and `pdftoppm` are optional preview tools. Check the active environment before installing anything. A reusable style helper is provided in [scripts/simple_ppt.py](scripts/simple_ppt.py). Load it with `importlib.util.spec_from_file_location` or add its directory to `sys.path`.

For a runnable starter and API usage, see [scripts/example_deck.py](scripts/example_deck.py). Run it with `--help` for output and optional video arguments. Resolve bundled scripts relative to this skill directory, not the current project directory.

Typical usage:

```python
from simple_ppt import SimpleDeck

deck = SimpleDeck(footer='Project | Weekly update | Date', work_dir=task_scratch)
slide = deck.slide('Slide title')
deck.text(slide, .55, 1.1, 12.2, 1.0, 'Concise English content.', size=22)
deck.pic(slide, image_path, 5.1, 2.2, 7.0, 4.0)
deck.movie(slide, video_path, .55, 2.2, 4.2, 2.8, 'Result | click to play')
slide.notes_slide.notes_text_frame.text = 'Verified source and settings.'
deck.save(output_path, expected_videos=1)
```

Work in the user's requested destination. Keep an editable task-specific builder beside the PPTX when useful. Use a uniquely created task-only scratch directory for posters, render images, and the isolated LibreOffice profile. Respect the active project's interpreter/environment instructions. Do not install dependencies or modify environments implicitly.

## Verification and delivery

- Confirm slide count and page-by-page coverage, formulas, units, image/video placement, and all requested assets.
- Check PPTX archive integrity, count embedded movie shapes and media relationships, and ensure every shape fits the canvas. Do not equate unique media-file count with movie count when the same video is reused.
- If LibreOffice is available, export a PDF using an isolated task-only profile. Wait for export completion before reading the output. Render the PDF with `pdftoppm`, inspect all pages, and fix clipping, overlap, tiny text, or stretched images. Keep the PDF as a useful preview unless the user wants PPTX only.
- Embedding checks and static previews do not prove playback on the user's PowerPoint; do not claim interactive playback was tested without actually testing it.
- Remove exact verified task-only scratch paths after verification, including failed-attempt artifacts. Preserve original media and intended deliverables.
- Return concise clickable links to the PPTX and optional PDF. Mention raw LaTeX in PDF or material media/config differences if relevant.
