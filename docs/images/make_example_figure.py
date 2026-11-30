r"""
make_example_figure.py - the labeled example frame used in the README.

    python docs\make_example_figure.py "path\to\frame.png"

Writes docs\images\example_frame.jpg (the frame as it is) and
docs\images\example_frame_labeled.jpg (with each part of the setup
outlined and named). The box positions are for the ECKO_o4b5 example
frame (1080 x 1920); edit BOXES if you swap in a different frame.
Needs Pillow.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "images")

# (label, box x0, y0, x1, y1, where the label goes, colour)
BOXES = [
    ("1  Color standard", (2, 535, 250, 1185), (270, 470), "#ff2d95"),
    ("2  Scale bar (mm)", (2, 1190, 258, 1236), (270, 1268), "#ffb000"),
    ("3  Label", (622, 722, 968, 842), (640, 660), "#00b4ff"),
    ("4  Animal, side view", (440, 935, 722, 1068), (420, 1085), "#22d36b"),
]
CIRCLE = ((540, 905), 648)              # lightbox edge: centre, radius


def font(size):
    for name in ("arialbd.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    source = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    frame = Image.open(source).convert("RGB")
    frame.save(os.path.join(OUT, "example_frame.jpg"), quality=88)

    labeled = frame.copy()
    draw = ImageDraw.Draw(labeled)
    text = font(40)
    (cx, cy), r = CIRCLE
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline="#c9a0ff", width=6)
    draw.text((60, 1600), "5  Lightbox (even white background)", font=text,
              fill="#c9a0ff", stroke_width=4, stroke_fill="black")
    for label, box, where, colour in BOXES:
        draw.rectangle(box, outline=colour, width=7)
        draw.text(where, label, font=text, fill=colour, stroke_width=4, stroke_fill="black")
    labeled.save(os.path.join(OUT, "example_frame_labeled.jpg"), quality=88)
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
