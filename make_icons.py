"""Draws the honey pot app icons (icon-180/192/512.png). Run: python make_icons.py"""
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
S = 1024  # draw big, then shrink for smooth edges


def pot(size):
    img = Image.new("RGB", (S, S), "#F5C04A")
    d = ImageDraw.Draw(img)
    # honeycomb hint in the background
    for cx, cy in [(170, 170), (860, 200), (150, 860), (880, 850)]:
        r = 90
        pts = [(cx + r * dx, cy + r * dy) for dx, dy in [(1, 0), (0.5, 0.87), (-0.5, 0.87), (-1, 0), (-0.5, -0.87), (0.5, -0.87)]]
        d.polygon(pts, fill="#FFE59A")
    # pot body
    d.ellipse((222, 330, 802, 900), fill="#C98A2E")
    # rim
    d.rounded_rectangle((250, 270, 774, 380), radius=50, fill="#E9A21B")
    # dripping honey
    drip = [(260, 360), (764, 360), (764, 400), (700, 400), (690, 520), (650, 520), (640, 410), (520, 410), (510, 470),
            (470, 470), (460, 410), (360, 410), (350, 560), (310, 560), (300, 400), (260, 400)]
    d.polygon(drip, fill="#F5C04A")
    d.ellipse((310, 530, 350, 580), fill="#F5C04A")
    d.ellipse((650, 495, 690, 545), fill="#F5C04A")
    # label
    d.rounded_rectangle((360, 600, 664, 760), radius=36, fill="#FFF6E0")
    d.text((0, 0), "")
    # A on the label
    d.polygon([(512, 625), (585, 740), (555, 740), (512, 670), (469, 740), (439, 740)], fill="#4A2F17")
    d.rectangle((480, 700, 544, 718), fill="#4A2F17")
    return img.resize((size, size), Image.Resampling.LANCZOS)


for n in (180, 192, 512):
    pot(n).save(HERE / f"icon-{n}.png")
print("icons written")
