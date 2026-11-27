#!/usr/bin/env python3
"""Draw the 27 November 2026 front page (1024x1024 PNG) with Pillow.

Layout: masthead with the date, a lead banner with a hand-drawn scene of a
drone over Kuwait at night, six story cards, and a footer ticker of briefs.
Deterministic: no randomness, no timestamps, no network. Re-running this
script reproduces the identical PNG bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, max_w, text, fnt, fill, leading=None):
    """Draw wrapped text; return the y just below the last line."""
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), (247, 243, 234))  # newsprint cream
    d = ImageDraw.Draw(img)
    ink = (18, 18, 18)
    red = (178, 34, 28)
    navy = (24, 52, 96)
    grey = (90, 88, 82)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 96], fill=navy)
    d.text((512, 14), "THE WORLD TODAY", font=font(SERIF_B, 58),
           fill=(255, 255, 255), anchor="ma")
    d.text((512, 74), "FRIDAY, 27 NOVEMBER 2026  •  ONE DAY, ONE PAGE",
           font=font(SANS_B, 17), fill=(214, 222, 235), anchor="ma")
    d.line([24, 104, W - 24, 104], fill=red, width=4)

    # ---- lead story ----------------------------------------------------
    d.text((24, 118), "A DRONE OVER KUWAIT",
           font=font(SERIF_B, 46), fill=red)
    d.text((24, 168), "Two Italians killed as Kuwait says it downed an Iranian drone",
           font=font(SERIF_B, 23), fill=ink)

    # Scene: night sky over Kuwait City, a drone, tracer fire, city lights.
    sx, sy, sw, sh = 24, 204, 976, 190
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(16, 24, 48))  # night sky
    # stars
    for stx, sty, r in [(60, 30, 2), (150, 55, 2), (260, 24, 3), (380, 48, 2),
                        (520, 28, 2), (640, 52, 3), (820, 26, 2), (920, 58, 2),
                        (450, 70, 2), (740, 70, 2), (100, 80, 2), (330, 80, 2)]:
        d.ellipse([sx + stx - r, sy + sty - r, sx + stx + r, sy + sty + r],
                  fill=(220, 220, 230))
    # moon
    d.ellipse([sx + 850, sy + 18, sx + 906, sy + 74], fill=(240, 238, 220))
    d.ellipse([sx + 868, sy + 30, sx + 884, sy + 46], fill=(210, 208, 190))
    # city skyline along the bottom
    d.rectangle([sx, sy + 118, sx + sw, sy + sh], fill=(10, 14, 30))
    for bx, bw, bh in [(40, 60, 58), (120, 44, 78), (180, 70, 50), (270, 52, 66),
                       (340, 60, 44), (420, 46, 72), (500, 66, 54), (600, 50, 68),
                       (680, 74, 48), (780, 52, 62), (860, 66, 52), (940, 30, 40)]:
        d.rectangle([sx + bx, sy + 118 - bh, sx + bx + bw, sy + 118],
                    fill=(30, 36, 58))
    # lit windows
    for wx, wy in [(52, 88), (70, 100), (132, 60), (150, 78), (196, 90),
                   (286, 70), (306, 86), (352, 96), (432, 62), (448, 80),
                   (516, 84), (548, 96), (616, 66), (640, 82), (700, 90),
                   (796, 72), (812, 88), (876, 78), (900, 92)]:
        d.rectangle([sx + wx, sy + wy, sx + wx + 7, sy + wy + 9],
                    fill=(255, 200, 90))
    # Kuwait Towers silhouette (three spheres on spires)
    for tx, th in [(240, 96), (300, 78), (350, 62)]:
        d.rectangle([sx + tx - 3, sy + 118 - th, sx + tx + 3, sy + 118],
                    fill=(52, 58, 82))
        d.ellipse([sx + tx - 14, sy + 118 - th - 22, sx + tx + 14,
                   sy + 118 - th + 6], fill=(52, 58, 82))
    # the drone: dark silhouette with red navigation lights
    dx, dy = 560, 52
    d.polygon([(sx + dx - 70, sy + dy), (sx + dx - 30, sy + dy - 8),
               (sx + dx + 30, sy + dy - 8), (sx + dx + 70, sy + dy),
               (sx + dx + 30, sy + dy + 8), (sx + dx - 30, sy + dy + 8)],
              fill=(8, 8, 10))
    d.ellipse([sx + dx - 8, sy + dy - 8, sx + dx + 8, sy + dy + 8],
              fill=(8, 8, 10))
    d.ellipse([sx + dx - 74, sy + dy - 4, sx + dx - 66, sy + dy + 4],
              fill=(255, 40, 30))
    d.ellipse([sx + dx + 66, sy + dy - 4, sx + dx + 74, sy + dy + 4],
              fill=(255, 40, 30))
    # interceptor burst: orange explosion where the drone is hit
    d.polygon([(sx + dx + 96, sy + dy - 26), (sx + dx + 116, sy + dy - 6),
               (sx + dx + 142, sy + dy - 22), (sx + dx + 132, sy + dy + 2),
               (sx + dx + 150, sy + dy + 14), (sx + dx + 124, sy + dy + 20),
               (sx + dx + 118, sy + dy + 38), (sx + dx + 100, sy + dy + 16),
               (sx + dx + 82, sy + dy + 26), (sx + dx + 92, sy + dy + 2)],
              fill=(255, 120, 20))
    d.polygon([(sx + dx + 108, sy + dy - 8), (sx + dx + 122, sy + dy + 2),
               (sx + dx + 132, sy + dy + 12), (sx + dx + 114, sy + dy + 16),
               (sx + dx + 104, sy + dy + 8)], fill=(255, 200, 60))
    # tracer fire arcing up from the ground
    d.line([sx + 180, sy + 118, sx + 620, sy + 66], fill=(255, 180, 60), width=3)
    d.line([sx + 300, sy + 118, sx + 640, sy + 70], fill=(255, 140, 40), width=2)
    d.line([sx + 760, sy + 118, sx + 660, sy + 62], fill=(255, 180, 60), width=2)
    # smoke trail behind the drone
    for cx, cy, r in [(470, 48, 16), (440, 44, 20), (410, 38, 24), (378, 32, 26)]:
        d.ellipse([sx + cx - r, sy + cy - r, sx + cx + r, sy + cy + r],
                  fill=(120, 118, 112))
    d.text((sx + 8, sy + sh - 26), "KUWAIT CITY, OVERNIGHT",
           font=font(SANS_B, 14), fill=(255, 255, 255))

    lead_body = (
        "Kuwait says it intercepted an Iranian drone that killed two "
        "Italian defence technicians; Iran denies responsibility. The "
        "strike lands as the Gulf's uneasy calm frays — and as Gaza's "
        "ceasefire strains under a new round of deadly Israeli strikes."
    )
    draw_text_block(d, 24, 406, 976, lead_body, font(SERIF, 20), ink)

    # ---- story cards ---------------------------------------------------
    cards = [
        ("GAZA CEASEFIRE STRAINS",
         "Israeli strikes kill 10 Palestinians in Gaza, including a "
         "Hamas political official and his wife. Hamas weighs its "
         "response as the fragile truce frays."),
        ("STORM RUINS THANKSGIVING",
         "A massive storm snarls Thanksgiving travel: 800,000+ homes "
         "without power, 1,000+ flights cancelled or delayed, and the "
         "100th Macy's parade postponed for the first time."),
        ("ZELENSKY WARNS THE WEST",
         "Zelensky tells the BBC the US is too focused on the Middle "
         "East and questions the \"strange\" Trump-Putin friendship, as "
         "Russia hits Kyiv with Zircon hypersonic missiles."),
        ("BANGKOK REFINERY BLAZE",
         "Nine injured, three critically, in a fire at a Bangkok oil "
         "refinery. Operator Bangchak shuts all units."),
        ("TANKER CAPSIZES OFF IBIZA",
         "A diesel tanker carrying up to 7,000 tonnes capsizes near "
         "Ibiza, killing one crew member."),
        ("CHESS MARATHON DRAW",
         "Gukesh and Sindarov play a marathon draw in Game 3 of the "
         "World Chess Championship."),
    ]
    cw, chh = 476, 128
    x0, y0 = 24, 500
    for i, (title, body) in enumerate(cards):
        cx = x0 + (i % 2) * (cw + 24)
        cy = y0 + (i // 2) * (chh + 14)
        d.rectangle([cx, cy, cx + cw, cy + chh], outline=(150, 146, 138), width=2)
        d.rectangle([cx, cy, cx + 8, cy + chh], fill=red)
        d.text((cx + 20, cy + 10), title, font=font(SANS_B, 20), fill=navy)
        draw_text_block(d, cx + 20, cy + 40, cw - 36, body,
                        font(SANS, 16), ink, leading=21)

    # ---- footer ticker -------------------------------------------------
    fy = 500 + 3 * chh + 2 * 14 + 16
    d.line([24, fy, W - 24, fy], fill=red, width=3)
    d.text((24, fy + 10), "ALSO TODAY", font=font(SANS_B, 18), fill=red)
    briefs = (
        "UK net migration falls to its lowest since 1997  •  "
        "UK train knifeman guilty of trying to murder 14  •  "
        "Gérard Depardieu to stand trial over alleged 2018 rape  •  "
        "Kim Jong Un vows more nuclear weapons  •  Musk: every US child "
        "will get two SpaceX shares  •  Trump seeks probe into \"fake\" "
        "GDP figures after growth revised to 4.3%  •  Black Friday sales "
        "begin  •  Ebola in Congo passes 12,000 cases  •  Ramaphosa wins "
        "court bid to overturn impeachment report"
    )
    draw_text_block(d, 24, fy + 36, 976, briefs, font(SANS, 16), grey, leading=22)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
