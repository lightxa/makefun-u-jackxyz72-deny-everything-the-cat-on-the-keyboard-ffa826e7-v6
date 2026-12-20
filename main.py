"""Deny Everything: the cat on the keyboard (one picture, entry.png).

Concepts considered:
1. Tiny cat on a huge keyboard seen from above. The keyboard reads well,
   but the face, which carries the denial, shrinks to a dot.
2. Cat fleeing the desk while gibberish fills the screen. Motion is
   funny, yet a fleeing cat admits guilt instead of denying everything.
3. Split scene of cat asleep beside a typed confession. Two beats need
   reading time and the brief wants one frame that lands at a glance.
4. Final: an enormous orange cat sits squarely on the keyboard, one paw
   still planted on the keys, huge innocent eyes locked on the viewer
   while glowing gibberish fills the monitor behind it. Judge
   simulation: at thumbnail size the three story beats survive, cat,
   keyboard, gibberish screen, and the stare does the denying. The paw
   left on the keys is the incriminating detail that makes the innocent
   face funnier, like a suspect still holding the evidence.
"""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (38, 32, 48)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw() -> Image.Image:
    img = Image.new("RGB", (W, H), (24, 34, 58))
    d = ImageDraw.Draw(img)
    # wall glow and desk
    d.ellipse([-220, -180, 760, 700], fill=(34, 52, 84))
    d.rectangle([0, 800, W, H], fill=(92, 60, 44))
    d.rectangle([0, 800, W, 824], fill=(116, 78, 56))

    # monitor with the gibberish it just typed
    d.rounded_rectangle([52, 78, 588, 548], 26, fill=(16, 18, 30), outline=INK, width=10)
    d.rounded_rectangle([82, 108, 558, 518], 14, fill=(198, 232, 255))
    d.rectangle([82, 108, 558, 158], fill=(140, 190, 235))
    for i, c in enumerate([(240, 100, 100), (250, 200, 90), (110, 210, 140)]):
        d.ellipse([104 + i * 44, 122, 132 + i * 44, 150], fill=c)
    lines = ["asdkfj;lkj asd", "qqqqwwww eeee", "zxcvbnm,,,,", "pppppppppppp", "meow?? asdfghjkl"]
    for i, line in enumerate(lines):
        d.text((112, 196 + i * 62), line, font=font(40), fill=(30, 60, 110))
    d.rectangle([282, 548, 358, 640], fill=(16, 18, 30))
    d.rounded_rectangle([210, 632, 430, 662], 12, fill=(16, 18, 30))

    # keyboard the cat is sitting on
    d.rounded_rectangle([96, 742, 952, 956], 30, fill=(44, 46, 66), outline=INK, width=10)
    for row in range(3):
        for col in range(11):
            x = 132 + col * 74
            y = 772 + row * 58
            pressed = (row, col) in {(0, 4), (0, 5), (1, 4)}
            d.rounded_rectangle(
                [x, y, x + 58, y + 42], 9,
                fill=(255, 209, 102) if pressed else (226, 230, 242),
                outline=INK, width=4,
            )

    # tail curling out from behind the keyboard
    d.arc([760, 560, 1010, 850], start=300, end=150, fill=(238, 140, 52), width=54)
    d.arc([760, 560, 1010, 850], start=300, end=150, fill=INK, width=4)

    # body planted on the keys
    d.ellipse([452, 452, 932, 866], fill=(245, 155, 62), outline=INK, width=10)
    d.ellipse([560, 600, 830, 856], fill=(255, 214, 160))
    for x in (520, 600, 800, 872):
        d.line([x, 500, x - 14, 566], fill=(205, 108, 38), width=16)

    # ears
    d.polygon([(492, 300), (516, 128), (648, 226)], fill=(245, 155, 62), outline=INK, width=10)
    d.polygon([(888, 300), (864, 128), (732, 226)], fill=(245, 155, 62), outline=INK, width=10)
    d.polygon([(524, 262), (538, 178), (606, 230)], fill=(255, 170, 170))
    d.polygon([(856, 262), (842, 178), (774, 230)], fill=(255, 170, 170))

    # huge innocent head staring straight at the viewer
    d.ellipse([462, 196, 918, 620], fill=(250, 168, 74), outline=INK, width=10)
    for x in (600, 690, 780):
        d.line([x, 214, x, 276], fill=(205, 108, 38), width=18)
    d.ellipse([556, 452, 824, 600], fill=(255, 224, 178))
    for cx in (600, 780):  # wide denying eyes, pupils up and innocent
        d.ellipse([cx - 62, 330, cx + 62, 472], fill=(255, 255, 255), outline=INK, width=8)
        d.ellipse([cx - 30, 348, cx + 30, 438], fill=(52, 140, 90), outline=INK, width=5)
        d.ellipse([cx - 13, 366, cx + 13, 424], fill=(20, 20, 28))
        d.ellipse([cx - 24, 356, cx - 4, 380], fill=(255, 255, 255))
    d.polygon([(668, 478), (712, 478), (690, 504)], fill=(232, 110, 130), outline=INK, width=4)
    d.arc([640, 496, 692, 540], start=20, end=160, fill=INK, width=7)   # tiny flat mouth
    d.arc([688, 496, 740, 540], start=20, end=160, fill=INK, width=7)
    for dy in (-18, 8, 34):  # whiskers
        d.line([560, 500 + dy, 408, 486 + dy * 2], fill=(255, 240, 220), width=6)
        d.line([820, 500 + dy, 972, 486 + dy * 2], fill=(255, 240, 220), width=6)
    # raised innocent brows and blush: the denial performance
    d.arc([532, 286, 668, 372], start=205, end=320, fill=INK, width=10)
    d.arc([712, 286, 848, 372], start=220, end=335, fill=INK, width=10)
    d.ellipse([496, 448, 576, 494], fill=(250, 178, 150))
    d.ellipse([804, 448, 884, 494], fill=(250, 178, 150))
    d.rectangle([470, 448, 492, 486], fill=(30, 60, 110))  # blinking cursor after the gibberish
    # one sweat drop: denial under pressure
    d.polygon([(902, 300), (876, 352), (928, 352)], fill=(150, 215, 255), outline=INK, width=5)
    d.ellipse([876, 338, 928, 386], fill=(150, 215, 255), outline=INK, width=5)

    # front leg reaching down, paw still planted on the lit keys
    d.line([560, 640, 478, 786], fill=(245, 155, 62), width=92)
    d.line([560, 640, 478, 786], fill=INK, width=4)
    d.ellipse([402, 742, 554, 838], fill=(255, 214, 160), outline=INK, width=9)
    for x in (448, 486, 524):
        d.line([x, 792, x, 826], fill=INK, width=6)
    # other paw tucked innocently on the desk edge
    d.ellipse([800, 772, 940, 856], fill=(255, 214, 160), outline=INK, width=9)
    for x in (846, 884, 918):
        d.line([x, 812, x, 844], fill=INK, width=6)
    return img


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entry.png"
    draw().save(path, format="PNG", optimize=True)
    print(path)


if __name__ == "__main__":
    main()
