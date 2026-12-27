"""Create a small, editable deck without requiring private assets."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

from simple_ppt import SimpleDeck


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="Destination .pptx")
    parser.add_argument("--video", type=Path, help="Optional MP4 to embed on a third slide")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".pptx":
        parser.error("--output must end in .pptx")
    if args.video is not None and not args.video.is_file():
        parser.error(f"video does not exist: {args.video}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="ppt-posters-", dir=args.output.parent) as scratch:
        deck = SimpleDeck(footer="Research update | Example", work_dir=scratch)
        slide = deck.slide("Method overview")
        deck.text(slide, .55, 1.2, 5.6, 1.3,
                  "Replace this text with verified project findings.\n"
                  "Use speaker notes for sources and settings.", size=22)
        deck.text(slide, .55, 3.1, 5.6, .8,
                  r"\[ L = \|x - \hat{x}\|_2^2 \]", size=22)
        figure = Path(scratch) / "diagram.png"
        with Image.new("RGB", (800, 480), "white") as img:
            draw = ImageDraw.Draw(img)
            draw.rectangle((40, 150, 300, 320), outline="black", width=4)
            draw.rectangle((500, 150, 760, 320), outline="black", width=4)
            draw.line((300, 235, 500, 235), fill="black", width=4)
            draw.polygon([(500, 235), (480, 225), (480, 245)], fill="black")
            img.save(figure)
        deck.pic(slide, figure, 6.6, 1.4, 6.1, 4.7)
        slide.notes_slide.notes_text_frame.text = (
            "Illustrative diagram and formula only; no experimental claims. "
            "The formula is editable LaTeX source text."
        )

        slide = deck.slide("Results table")
        deck.table(slide, .55, 1.4, 12.2, 2.2,
                   [["Item", "Value", "Evidence"],
                    ["Slide count", "2 (3 with video)", "Generated example"],
                    ["Results", "User supplied", "Replace with measured data"]],
                   widths=[3, 3.2, 6], size=18)
        slide.notes_slide.notes_text_frame.text = "Example content; not measured results."

        if args.video is not None:
            slide = deck.slide("Embedded video")
            deck.movie(slide, args.video, .55, 1.25, 12.2, 5.1,
                       "User-provided MP4 | click to play")
            slide.notes_slide.notes_text_frame.text = str(args.video.resolve())
        result = deck.save(args.output, expected_videos=int(args.video is not None))
    print(result.resolve())


if __name__ == "__main__":
    main()
