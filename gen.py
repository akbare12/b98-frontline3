#!/usr/bin/env python3
"""Render the 3 December 2026 world-news broadsheet (frontline geometry)."""
import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (246, 239, 221)
PAPER = (255, 252, 244)
NAVY = (18, 32, 61)
INK = (17, 17, 17)
RED = (179, 35, 42)
GOLD = (201, 151, 0)
TEAL = (23, 126, 122)
SKY = (183, 205, 224)
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANSB = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def waves(d, x, y, w, color, n=3):
    for i in range(n):
        pts = [(x + j * 8, y + i * 7 + 3 * math.sin(j / 2.2 + i)) for j in range(int(w) // 8)]
        d.line(pts, fill=color, width=2)


def scene(d, x, y, w, h, sid):
    skies = [(183, 205, 224), (214, 196, 160), (240, 205, 170), (190, 200, 215),
             (250, 225, 170), (205, 205, 200), (16, 28, 58), (250, 214, 150),
             (175, 190, 205), (225, 205, 175), (195, 215, 225), (170, 195, 210),
             (200, 210, 220)]
    d.rectangle([x, y, x + w, y + h], fill=skies[sid - 1])
    cx, gy = x + w // 2, y + h - 6
    if sid == 1:
        d.rectangle([cx - 55, y + 14, cx + 45, gy], fill=(120, 110, 100))
        for r in range(3):
            for c in range(5):
                d.rectangle([cx - 46 + c * 18, y + 20 + r * 13, cx - 36 + c * 18, y + 28 + r * 13], fill=(240, 220, 150))
        d.line([x + 8, y + 4, cx + 30, y + 16], fill=RED, width=3)
        for i in range(4):
            d.ellipse([cx + 28 + i * 9, y + 2 + i * 3, cx + 46 + i * 9, y + 16 + i * 3], fill=(90, 90, 90))
    elif sid == 2:
        d.polygon([(x + 6, gy), (cx - 30, y + 6), (cx + 16, gy)], fill=(240, 240, 245))
        d.polygon([(cx - 6, gy), (cx + 42, y + 12), (x + w - 6, gy)], fill=(210, 218, 230))
        d.rectangle([x, gy - 9, x + w, y + h], fill=(70, 130, 180))
        for tx in (x + 24, cx + 52):
            d.polygon([(tx, gy - 8), (tx + 13, gy - 24), (tx + 26, gy - 8)], fill=RED)
    elif sid == 3:
        d.polygon([(x + 18, gy - 12), (x + w - 34, gy - 12), (x + w - 52, gy), (x + 34, gy)], fill=NAVY)
        d.rectangle([cx - 40, gy - 30, cx + 28, gy - 12], fill=(200, 90, 60))
        mx, my = x + w - 26, gy - 26
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=INK)
        for a in range(0, 360, 45):
            d.line([mx, my, mx + 14 * math.cos(math.radians(a)), my + 14 * math.sin(math.radians(a))], fill=INK, width=2)
        waves(d, x + 6, gy - 4, w - 12, TEAL, 1)
    elif sid == 4:
        d.rectangle([x + 14, gy - 30, x + w - 20, gy - 8], fill=(60, 70, 60))
        for i in range(6):
            d.rectangle([x + 24 + i * ((w - 60) // 6), gy - 25, x + 40 + i * ((w - 60) // 6), gy - 15], fill=(250, 230, 160))
        d.line([x + 6, gy - 3, x + w - 6, gy - 3], fill=INK, width=3)
        d.line([x + 6, gy + 2, x + w - 6, gy + 2], fill=INK, width=2)
    elif sid == 5:
        d.ellipse([cx - 62, y + 5, cx - 14, y + h - 5], fill=GOLD, outline=(140, 100, 0), width=3)
        d.text((cx - 50, y + 9), "B", font=font(SERIF, 30), fill=(90, 60, 0))
        pts = [(cx - 2, y + 8), (cx + 22, y + 16), (cx + 38, y + 12), (cx + 58, y + h - 12)]
        d.line(pts, fill=RED, width=4)
        d.polygon([(cx + 58, y + h - 6), (cx + 48, y + h - 16), (cx + 66, y + h - 18)], fill=RED)
    elif sid == 6:
        d.polygon([(cx - 58, y + 16), (cx, y + 4), (cx + 58, y + 16)], fill=NAVY)
        for i in range(5):
            d.rectangle([cx - 50 + i * 24, y + 18, cx - 40 + i * 24, gy - 6], fill=PAPER)
        d.rectangle([cx - 62, gy - 6, cx + 62, gy], fill=NAVY)
        d.line([cx + 34, gy - 22, cx + 58, gy - 34], fill=(120, 80, 40), width=5)
        d.rectangle([cx + 52, gy - 40, cx + 68, gy - 30], fill=(120, 80, 40))
    elif sid == 7:
        d.ellipse([x + 16, gy - 34, x + 52, gy + 2], fill=(60, 120, 200))
        d.arc([x + 10, y + 2, x + w - 14, y + h + 26], 180, 330, fill=GOLD, width=3)
        d.rectangle([cx + 26, y + 10, cx + 46, y + 22], fill=(220, 220, 220))
        d.polygon([(cx + 46, y + 16), (cx + 66, y + 8), (cx + 66, y + 24)], fill=GOLD)
        for sx, sy in [(cx - 30, y + 8), (cx + 6, y + 18), (x + w - 24, y + 30)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=PAPER)
    elif sid == 8:
        d.ellipse([cx - 58, y + 4, cx - 18, y + 40], fill=(245, 170, 30))
        for i, col in enumerate([(30, 110, 170), (200, 80, 50), (30, 140, 160)]):
            waves(d, x + 8, gy - 20 + i * 8, w - 16, col, 1)
    elif sid == 9:
        for i in range(5):
            tx = x + 12 + i * ((w - 40) // 5)
            d.polygon([(tx, gy - 8), (tx + 16, gy - 30), (tx + 32, gy - 8)], fill=(235, 230, 215), outline=(150, 140, 120))
        d.rectangle([x, gy - 8, x + w, y + h], fill=(90, 140, 185))
        waves(d, x + 6, gy - 5, w - 12, PAPER, 1)
    elif sid == 10:
        d.pieslice([cx - 26, y + 4, cx + 26, y + 38], 180, 360, fill=(170, 90, 60))
        d.rectangle([cx - 62, gy - 18, cx + 62, gy], fill=(215, 180, 140))
        for i in range(6):
            d.rectangle([cx - 54 + i * 20, gy - 14, cx - 46 + i * 20, gy - 3], fill=NAVY)
        d.line([cx, y + 2, cx, y - 2], fill=INK, width=2)
    elif sid == 11:
        d.pieslice([cx - 48, y + 1, cx + 48, y + 42], 180, 360, fill=RED)
        d.line([cx, y + 22, cx, gy - 4], fill=INK, width=3)
        d.arc([cx, gy - 14, cx + 18, gy + 2], 0, 180, fill=INK, width=3)
        for dx, dy in [(-44, 8), (-20, 2), (4, 6), (28, 0), (-32, 14), (16, 13)]:
            d.ellipse([cx + dx, gy - dy - 6, cx + dx + 5, gy - dy - 1], fill=NAVY)
    elif sid == 12:
        d.polygon([(cx - 26, y + 6), (cx + 26, y + 6), (cx + 26, y + 26), (cx, y + h - 4), (cx - 26, y + 26)], fill=NAVY)
        d.rectangle([cx - 12, y + h - 20, cx + 12, y + h - 7], fill=GOLD)
        d.arc([cx - 9, y + h - 30, cx + 9, y + h - 12], 180, 360, fill=GOLD, width=4)
        d.ellipse([cx - 3, y + h - 16, cx + 3, y + h - 10], fill=NAVY)
    else:
        d.polygon([(x + 14, gy - 10), (x + w - 44, gy - 10), (x + w - 24, gy - 22), (x + 30, gy)], fill=(90, 100, 110))
        d.rectangle([cx - 16, gy - 34, cx + 22, gy - 10], fill=(120, 130, 140))
        d.line([cx + 34, gy - 36, cx + 34, gy - 8], fill=INK, width=3)
        ax = x + w - 30
        d.line([ax, y + 8, ax, gy - 6], fill=NAVY, width=3)
        d.arc([ax - 12, gy - 20, ax + 12, gy + 2], 20, 160, fill=NAVY, width=3)
        waves(d, x + 6, gy - 2, w - 70, TEAL, 1)


CARDS = {
 1: ("UKRAINE · WAR", "CONFIRMED", "Russian missile hits Kyiv mall roof",
     "4 dead Thursday; Wednesday barrage killed 25, hit German embassy + Opera, 90+ wounded.",
     "BBC · Reuters", "The capital under fire again."),
 2: ("NEPAL · DISASTER", "OFFICIAL", "Nepal declares 3,915 missing dead",
     "Glacial-flood toll 5,366 dead, 1,370 missing, 33,000 affected; rebuild $4.77bn.",
     "Reuters · AP", "A disaster's true scale, confirmed."),
 3: ("IRAN · ENERGY", "CLAIM", "Tanker mine claim at Hormuz",
     "IRGC claims mining; US denies any ship hit, lane clear. Oil −2.6% to $84.72.",
     "Reuters", ""),
 4: ("CHINA · NORTH KOREA", "REPORTED", "Kim ends rare China state visit",
     "Armoured train home after tea with Xi in Tianjin.", "Yonhap · Reuters", ""),
 5: ("MARKETS · CRYPTO", "CONFIRMED", "Bitcoin plunges 14% in a day",
     "Crypto value falls below $2 trillion after NSA warning that AI + quantum could break today's encryption.",
     "Reuters · BBC", "One warning repriced a market."),
 6: ("S. KOREA · COURTS", "CONFIRMED", "Kim Keon Hee's 5 years upheld",
     "Supreme Court ruling Thursday; 9 years in total.", "Reuters · AP", ""),
 7: ("SPACE · SCIENCE", "TODAY", "Europa Clipper swings by Earth",
     "20:14 UTC, ~3,200 km over the Atlantic off W. Africa, stealing speed for Jupiter.",
     "NASA JPL · BBC", ""),
 8: ("GLOBAL · CLIMATE", "OFFICIAL", "Strongest El Niño since 1950",
     "WMO: under way, lasting to March; heat + flood risk worldwide.", "Reuters · UN", ""),
 9: ("GAZA · AID", "REPORTED", "Winter storm floods Gaza tents",
     "20,000+ tents flooded, 4,902 families; five children drowned; 1.4m in tents.",
     "UN OCHA · CARE", ""),
 10: ("INDIA · POLITICS", "CONFIRMED", "India passes 850-seat delimitation",
      "Won 177–65; 33% women's quota for the 2029 election.", "Hindu BusinessLine · ANI", ""),
 11: ("EUROPE · DEFENCE", "OFFICIAL", "Denmark joins French nuclear umbrella",
      "Signed in Paris; no French weapons in Denmark, Paris keeps control.",
      "Reuters · Élysée", ""),
 12: ("BRITAIN · CYBER", "OFFICIAL", "UK bans ransom payments",
      "Hospitals + schools must not pay; public bodies barred, big firms report attacks in 72h.",
      "Reuters · BBC", ""),
 13: ("SAUDI ARABIA · SYRIA", "REPORTED", "Syrian navy chief dies at Saudi base",
      "Training accident, joint probe; sources blame Houthi strike, 4 hurt in Riyadh.",
      "AP · Reuters", ""),
}

ALSO = [
 "El Salvador forces move on gangs — France 24",
 "Pope condemns West Bank church arson — AP",
 "Nvidia's Huang faces Senate on AI chips — AP",
 "Gaza force: Morocco/Kosovo/Albania — Reuters",
 "Vatican report blames Church on abuse — Reuters",
 "Yamal out to 2027, hamstring — Reuters",
 "Nobel peace chair removed, first in 125y — BBC",
 "Sudan: 19m acutely hungry, UN warns — UN",
 "Japan rejects China sea claim — SCMP",
 "Eisenkot coalition talks snag on rabbis — AP",
 "Brent settles at $95.53 — Markets",
 "Sri Lanka flood toll 355 — Wires",
 "Chess: Gukesh–Sindarov 4.5–2.5 — Chess Wires",
 "Fort Hood execution path cleared — AP",
 "Mackay quake M5.3, 02:21 UTC — 9 News",
 "Haaland 100th home goal; Arsenal 1–1 — Reuters",
 "Dončić 45-pt triple-double, Lakers win — FLM",
 "Hyland 0.6s buzzer-beater, Wolves comeback — FLM",
 "Snooker: Trump 6–2; Wu 6–5 Ding — Sportradar",
 "Knight Riders chase 155, beat Giants — Sportradar",
 "Dow +322, seventh straight rise — Reuters",
 "Gold +1.6% to $3,662/oz — Reuters",
 "Sensex −263 ahead of RBI decision — Hindu BL",
 "Safran buys Theon control, €3.9bn — Reuters",
 "Hershey buys BUILT Brands, $2.8bn — Reuters",
 "Tech Mahindra: Gemini AI for 50,000 staff — PRN",
 "Brain-protein ageing + APOE study — Mayo",
 "Colorado blizzard warning, 5–10in — NWS",
]

LAND = [
 [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-70, 62), (-65, 50), (-70, 44), (-74, 39), (-76, 35), (-81, 31), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-87, 21), (-87, 16), (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-97, 16), (-105, 20), (-110, 24), (-114, 30), (-117, 33), (-122, 37), (-124, 46), (-130, 55), (-150, 60), (-162, 61)],
 [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -15), (-40, -22), (-48, -26), (-52, -33), (-58, -39), (-62, -41), (-65, -45), (-67, -50), (-68, -55), (-71, -54), (-73, -46), (-73, -37), (-71, -30), (-70, -20), (-75, -15), (-77, -12), (-80, -5), (-80, 1), (-77, 4)],
 [(-17, 15), (-16, 21), (-10, 29), (-6, 35), (3, 37), (10, 37), (11, 34), (20, 32), (30, 31), (33, 28), (35, 24), (38, 21), (40, 15), (43, 12), (48, 11), (51, 12), (48, 5), (41, -2), (40, -10), (36, -20), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10), (9, -1), (9, 4), (4, 6), (-3, 5), (-8, 5), (-13, 8)],
 [(-9, 37), (-9, 43), (-2, 44), (0, 46), (-5, 48), (0, 50), (5, 53), (8, 55), (8, 57), (18, 56), (21, 60), (25, 66), (31, 70), (45, 68), (60, 69), (75, 72), (95, 76), (110, 74), (130, 72), (150, 70), (170, 67), (178, 65), (162, 60), (156, 51), (142, 50), (141, 42), (135, 35), (129, 33), (122, 31), (120, 25), (114, 22), (108, 15), (107, 9), (104, 2), (101, 6), (99, 10), (97, 16), (92, 16), (89, 22), (86, 20), (80, 13), (77, 8), (73, 16), (68, 23), (61, 25), (57, 27), (51, 28), (48, 30), (44, 29), (43, 12 + 24), (39, 36), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38), (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37)],
 [(95, 5), (103, 1), (110, -2), (118, -3), (126, -2), (132, -4), (141, -3), (147, -6), (146, -9), (138, -8), (130, -8), (122, -10), (114, -8), (106, -6), (98, 0)],
 [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25), (150, -22), (146, -19), (143, -15), (142, -11), (141, -17), (136, -15), (135, -12), (132, -11), (126, -14), (122, -17), (118, -20)],
 [(-45, 60), (-30, 68), (-22, 70), (-20, 76), (-30, 82), (-50, 80), (-58, 76), (-55, 70), (-52, 64)],
]
PINS = {1: (30.5, 50.4), 2: (84, 28), 3: (56, 26.5), 4: (117, 39), 5: (-74, 40),
        6: (127, 37.5), 7: (-25, 5), 8: (-150, 0), 9: (34.3, 31.5), 10: (77, 28.6),
        11: (8, 52), 12: (-0.1, 51.5), 13: (45, 24)}


def inside(lon, lat, poly):
    hit = False
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def card(d, x, y, w, h, sid, lead=False):
    kicker, badge, head, body, src, why = CARDS[sid]
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=(190, 180, 155), width=1)
    sh = 50 if lead else 34
    scene(d, x + 1, y + 1, w - 2, sh, sid)
    d.ellipse([x + 6, y + sh - 12, x + 30, y + sh + 12], fill=RED)
    num = str(sid)
    d.text((x + 18 - d.textlength(num, font=font(SANSB, 13)) / 2, y + sh - 8), num,
           font=font(SANSB, 13), fill=PAPER)
    ty = y + sh + 12
    d.text((x + 8, ty), kicker, font=font(SANSB, 9 if not lead else 10), fill=RED)
    bw = d.textlength(badge, font=font(SANSB, 8)) + 8
    d.rectangle([x + w - bw - 6, ty - 1, x + w - 6, ty + 12], fill=NAVY if badge != "CLAIM" else RED)
    d.text((x + w - bw - 2, ty + 1), badge, font=font(SANSB, 8), fill=PAPER)
    ty += 14
    hf = font(SERIF, 17 if lead else 12.5)
    for line in wrap(d, head, hf, w - 16)[:3]:
        d.text((x + 8, ty), line, font=hf, fill=INK)
        ty += 20 if lead else 15
    bf = font(SANS, 11 if lead else 10)
    for line in wrap(d, body, bf, w - 16)[:3]:
        d.text((x + 8, ty), line, font=bf, fill=(45, 45, 45))
        ty += 13.5 if lead else 11.5
    if lead and why:
        d.text((x + 8, y + h - 32), "WHY IT MATTERS — " + why, font=font(SANSB, 10), fill=NAVY)
    d.text((x + 8, y + h - 16), src, font=font(SANSB, 9), fill=(110, 100, 80))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((14, 5), "THE FRONTLINE", font=font(SANSB, 13), fill=GOLD)
    mid = "THURSDAY · WORLD NEWS IN ONE PAGE"
    d.text(((W - d.textlength(mid, font=font(SANSB, 12))) / 2, 6), mid, font=font(SANSB, 12), fill=CREAM)
    d.text((W - 104, 5), "41 STORIES", font=font(SANSB, 13), fill=CREAM)
    d.rectangle([14, 34, 22, 108], fill=RED)
    d.text((32, 30), "3 DECEMBER 2026", font=font(SERIF, 58), fill=INK)
    d.text((34, 94), "KYIV · HORMUZ · NEPAL · GAZA · ORBIT — ONE DAY, EVERY FRONT",
           font=font(SANSB, 13), fill=NAVY)
    d.rectangle([838, 32, 1010, 110], fill=NAVY)
    d.text((862, 36), "41", font=font(SERIF, 44), fill=CREAM)
    d.text((934, 48), "STORIES", font=font(SANSB, 15), fill=GOLD)
    d.text((934, 70), "13 MAPPED", font=font(SANSB, 12), fill=CREAM)
    d.rectangle([0, 116, W, 140], fill=RED)
    tick = "KYIV MALL HIT  ◆  NEPAL TOLL 5,366  ◆  BITCOIN −14%  ◆  CLIPPER SWINGS BY EARTH 20:14 UTC  ◆  GAZA TENTS FLOOD"
    d.text(((W - d.textlength(tick, font=font(SANSB, 13))) / 2, 121), tick, font=font(SANSB, 13), fill=PAPER)
    kpis = [("5,366", "NEPAL DEAD"), ("25 + 4", "KYIV DEAD WED+THU"), ("−14%", "BITCOIN IN A DAY"),
            ("20,000+", "GAZA TENTS FLOODED"), ("850", "INDIA SEATS VOTED"), ("20:14", "UTC CLIPPER FLYBY")]
    kw = (W - 28 - 5 * 6) / 6
    for i, (num, lab) in enumerate(kpis):
        x = 14 + i * (kw + 6)
        d.rectangle([x, 146, x + kw, 190], fill=PAPER, outline=(190, 180, 155))
        d.text((x + 8, 150), num, font=font(SERIF, 24), fill=RED if i % 2 else NAVY)
        d.text((x + 8, 178), lab, font=font(SANSB, 8.5), fill=(90, 85, 70))
    d.rectangle([14, 196, 1010, 214], fill=(232, 220, 190))
    tl = "02:21 UTC Mackay M5.3  →  daytime: Kyiv · Nepal declaration · markets  →  20:14 UTC Europa Clipper"
    d.text((22, 199), tl, font=font(SANSB, 11), fill=NAVY)
    segs = [("ASIA 7", 7, TEAL), ("EUROPE 3", 3, RED), ("GLOBAL · SPACE · MARKETS 3", 3, NAVY)]
    sx = 14
    for lab, n, col in segs:
        sw = (W - 28) * n / 13
        d.rectangle([sx, 218, sx + sw, 232], fill=col)
        d.text((sx + 8, 220), lab, font=font(SANSB, 9), fill=PAPER)
        sx += sw
    lead_w = (W - 28 - 16) / 3
    for i, sid in enumerate([2, 1, 5]):
        card(d, 14 + i * (lead_w + 8), 238, lead_w, 176, sid, lead=True)
    small_w = (W - 28 - 32) / 5
    for i, sid in enumerate([9, 3, 7, 11, 8]):
        card(d, 14 + i * (small_w + 8), 420, small_w, 138, sid)
    for i, sid in enumerate([4, 10, 6, 13, 12]):
        card(d, 14 + i * (small_w + 8), 564, small_w, 138, sid)
    # map panel
    mx, my, mw, mh = 14, 708, 372, 206
    d.rectangle([mx, my, mx + mw, my + mh], fill=NAVY)
    d.text((mx + 10, my + 6), "WHERE IT HAPPENED", font=font(SANSB, 12), fill=GOLD)
    d.text((mx + 190, my + 7), "pins = card numbers", font=font(SANS, 10), fill=CREAM)
    gx, gy, gw, gh = mx + 8, my + 28, mw - 16, mh - 38
    for row in range(30):
        lat = 78 - row * (138 / 29)
        for col in range(64):
            lon = -180 + col * (360 / 63)
            if any(inside(lon, lat, p) for p in LAND):
                px = gx + col * gw / 63
                py = gy + row * gh / 29
                d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6], fill=(150, 180, 210))
    off = {1: (11, -2), 9: (-10, -5), 10: (11, 3), 11: (3, -11), 12: (-11, -7), 13: (7, 10)}
    for sid, (lon, lat) in PINS.items():
        px = gx + (lon + 180) / 360 * gw + off.get(sid, (0, 0))[0]
        py = gy + (78 - lat) / 138 * gh + off.get(sid, (0, 0))[1]
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=PAPER, width=1)
        t = str(sid)
        d.text((px - d.textlength(t, font=font(SANSB, 9)) / 2, py - 5), t, font=font(SANSB, 9), fill=PAPER)
    # date check
    dy = 920
    d.rectangle([14, dy, 386, 1010], fill=(252, 240, 235), outline=RED, width=2)
    d.text((24, dy + 6), "DATE CHECK — NOT 3 DEC, LEFT OUT", font=font(SANSB, 11), fill=RED)
    dc = ["Mauritania migrant boat 30 Nov · Copernicus Nov heat 2 Dec",
          "Spotify Wrapped 2 Dec · Buffett + Caine deaths 1 Dec",
          "Kim arrives Beijing 1 Dec · FAO food prices 2 Dec"]
    for i, line in enumerate(dc):
        d.text((24, dy + 26 + i * 17), "✕ " + line, font=font(SANS, 10.5), fill=INK)
    # also panel
    ax, ay, aw = 394, 708, 616
    d.rectangle([ax, ay, ax + aw, 1010], fill=PAPER, outline=(190, 180, 155))
    d.rectangle([ax, ay, ax + aw, ay + 26], fill=NAVY)
    d.text((ax + 10, ay + 5), "ALSO TODAY — STORIES 14 TO 41", font=font(SANSB, 13), fill=CREAM)
    d.text((ax + aw - 218, ay + 7), "sources named per line", font=font(SANS, 10), fill=GOLD)
    col_w = (aw - 24) / 2
    for i, line in enumerate(ALSO):
        col, row = divmod(i, 14)
        x = ax + 10 + col * (col_w + 6)
        y = ay + 33 + row * 17.2
        d.text((x, y), str(14 + i), font=font(SANSB, 10.5), fill=RED)
        d.text((x + 24, y), line, font=font(SANS, 10.5), fill=INK)
    d.text((ax + 10, 990), "Claims labelled · times UTC · every story dated Thursday 3 December 2026",
           font=font(SANSB, 10), fill=NAVY)
    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
