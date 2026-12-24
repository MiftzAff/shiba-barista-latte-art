"""Shiba Barista Latte Art Sprint: a focused Shiba pouring latte art."""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main() -> None:
    img = Image.new("RGB", (W, H), (74, 52, 44))
    d = ImageDraw.Draw(img, "RGBA")
    # cafe backdrop: shelves with cups and jars
    d.rectangle([0, 0, W, 700], fill=(96, 68, 54))
    for y in (210, 380):
        d.rectangle([60, y, 964, y + 18], fill=(60, 40, 30))
        for x in range(110, 920, 130):
            d.rounded_rectangle([x, y - 78, x + 72, y], 12, fill=(232, 220, 200))
            d.rectangle([x, y - 78, x + 72, y - 58], fill=(120, 82, 54))
    d.rounded_rectangle([330, 36, 694, 138], 24, fill=(44, 32, 26))
    d.text((512, 72), "SHIBA ROASTERY", font=font(42), fill=(250, 228, 180), anchor="mm")
    d.text((512, 112), "latte art while you wait", font=font(26), fill=(226, 200, 160), anchor="mm")
    # counter
    d.rectangle([0, 760, W, H], fill=(122, 84, 56))
    d.rectangle([0, 760, W, 796], fill=(150, 106, 70))
    # Shiba body in apron
    d.ellipse([300, 540, 724, 1010], fill=(216, 140, 72))
    d.polygon([(392, 620), (632, 620), (690, 1010), (334, 1010)], fill=(52, 88, 92))  # apron
    d.rectangle([392, 620, 632, 676], fill=(40, 70, 74))
    d.rounded_rectangle([548, 880, 648, 968], 16, outline=(240, 230, 205), width=6)
    d.text((598, 924), "PAWS", font=font(30), fill=(240, 230, 205), anchor="mm")
    # head with pointy ears, cream cheeks
    d.polygon([(352, 330), (330, 130), (480, 250)], fill=(216, 140, 72))
    d.polygon([(672, 330), (694, 130), (544, 250)], fill=(216, 140, 72))
    d.polygon([(366, 300), (356, 190), (440, 258)], fill=(250, 226, 196))
    d.polygon([(658, 300), (668, 190), (584, 258)], fill=(250, 226, 196))
    d.ellipse([322, 230, 702, 620], fill=(226, 152, 80))
    d.ellipse([392, 420, 632, 620], fill=(252, 236, 210))  # muzzle / cheeks
    d.ellipse([478, 470, 546, 522], fill=(48, 36, 32))  # nose
    d.arc([472, 500, 552, 572], 20, 160, fill=(110, 74, 46), width=7)
    for cx in (430, 594):  # focused eyes, angled brows, looking down at cup
        d.ellipse([cx - 34, 382, cx + 34, 442], fill=(255, 255, 255))
        d.ellipse([cx - 14, 404, cx + 16, 438], fill=(42, 30, 24))
        d.line([cx - 44, 368, cx + 40, 388], fill=(140, 88, 44), width=11)
    d.ellipse([338, 452, 402, 500], fill=(244, 170, 140, 160))  # blush
    d.ellipse([622, 452, 686, 500], fill=(244, 170, 140, 160))
    # barista cap
    d.pieslice([372, 168, 652, 380], 180, 360, fill=(52, 88, 92))
    d.rounded_rectangle([360, 252, 664, 292], 18, fill=(40, 70, 74))
    # arms: one holding the cup steady, one pouring the jug
    d.line([360, 700, 250, 850], fill=(216, 140, 72), width=74)
    d.line([664, 700, 800, 800], fill=(216, 140, 72), width=74)
    d.ellipse([206, 812, 292, 892], fill=(252, 236, 210))  # paw on saucer
    # cup with latte art heart, front centre-left
    d.ellipse([196, 902, 560, 962], fill=(236, 230, 218))  # saucer
    d.polygon([(250, 800), (506, 800), (472, 930), (284, 930)], fill=(250, 248, 244))
    d.arc([486, 820, 578, 912], 270, 90, fill=(250, 248, 244), width=22)  # handle
    d.ellipse([250, 772, 506, 832], fill=(150, 96, 58))  # coffee surface
    d.ellipse([272, 782, 484, 824], fill=(176, 120, 74))
    heart = []
    for t in range(0, 360, 6):
        a = math.radians(t)
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        heart.append((378 + x * 3.4, 800 - y * 1.55))
    d.polygon(heart, fill=(252, 240, 218))
    # milk jug tilted above the cup, stream pouring in
    d.polygon([(700, 640), (852, 690), (812, 830), (668, 790)], fill=(196, 202, 208))
    d.polygon([(700, 640), (640, 700), (700, 716)], fill=(170, 178, 186))  # spout
    d.arc([812, 690, 906, 800], 270, 90, fill=(170, 178, 186), width=20)
    d.ellipse([752, 776, 838, 852], fill=(252, 236, 210))  # pouring paw
    for i in range(9):  # milk stream
        x = 652 - i * 24
        y = 706 + i * 11
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 252, 244))
    d.line([648, 708, 452, 796], fill=(255, 252, 244), width=9)
    # steam curls
    for x in (320, 420):
        pts = [(x + int(18 * math.sin((y - 620) / 26)), y) for y in range(760, 620, -12)]
        d.line(pts, fill=(255, 255, 255, 150), width=8)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
