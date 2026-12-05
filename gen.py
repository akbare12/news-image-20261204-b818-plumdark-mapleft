#!/usr/bin/env python3
"""Render the Friday 4 December 2026 news plate (build-time, Pillow)."""
import math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    try:
        return ImageFont.truetype(FD + name, size)
    except Exception:
        return ImageFont.load_default()
B = lambda s: F("DejaVuSans-Bold.ttf", s)
R = lambda s: F("DejaVuSans.ttf", s)
C = lambda s: F("DejaVuSans-Bold.ttf", max(9, int(s * 0.92)))
CR = lambda s: F("DejaVuSans.ttf", max(9, int(s * 0.88)))

PLUM = (42, 14, 48); PLUM2 = (66, 22, 72); PANEL = (58, 26, 66)
CREAM = (250, 240, 222); GOLD = (242, 183, 84); PINK = (240, 130, 170)
TEAL = (96, 210, 198); SKY = (130, 190, 240); RED = (238, 96, 84)
MUT = (216, 196, 220); INK = (34, 16, 40)

img = Image.new("RGB", (W, H), PLUM)
d = ImageDraw.Draw(img, "RGBA")
for y in range(H):  # plum gradient
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(46 + 26 * t), int(14 + 8 * t), int(54 + 22 * t)))
for x in range(0, W, 64):  # faint diagonal weave
    d.line([(x, 0), (x - 300, H)], fill=(255, 255, 255, 10), width=1)

def rr(box, fill, outline=None, rad=12, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, fill, width, lead=None, max_lines=9):
    lead = lead or int(font.size * 1.18)
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += lead
    return y

def tag(x, y, text, fill):
    w = d.textlength(text, font=C(12)) + 14
    rr([x, y, x + w, y + 19], fill, rad=5)
    d.text((x + 7, y + 3), text, font=C(12), fill=INK)
    return x + w + 6

def num_badge(cx, cy, n, fill=GOLD, r=13):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=PLUM, width=2)
    t = str(n); f = B(13 if n < 10 else 11)
    d.text((cx - d.textlength(t, font=f) / 2, cy - 8), t, font=f, fill=INK)

# ---------- masthead + ticker ----------
d.text((18, 12), "WORLD IN ONE DAY", font=B(30), fill=CREAM)
d.text((20, 50), "31 STORIES  ·  VERIFIED FRIDAY DEVELOPMENTS  ·  CLAIM + DATE CHECK INSIDE",
       font=C(15), fill=GOLD)
date = "Friday 4 December 2026"
d.text((W - 18 - d.textlength(date, font=B(27)), 16), date, font=B(27), fill=PINK)
sub = "Every date claim checked against Thursday"
d.text((W - 18 - d.textlength(sub, font=CR(15)), 52), sub, font=CR(15), fill=MUT)
rr([14, 84, W - 14, 116], GOLD, rad=8)
ticker = ("TICKER  PAPUA TOLL 64  •  HORMUZ CLAIM UNVERIFIED  •  US PAYROLLS -6,000  •  "
          "RBI +50BP TO 6.00%  •  BITCOIN TESTS $50,000")
d.text((26, 93), ticker, font=C(15), fill=INK)

# ---------- world map, left ----------
MX0, MY0, MX1, MY1 = 14, 126, 356, 452
rr([MX0, MY0, MX1, MY1], (196, 222, 214), outline=TEAL, rad=14, width=2)
d.text((MX0 + 14, MY0 + 10), "WHERE IT HAPPENED", font=B(16), fill=INK)
d.text((MX0 + 14, MY0 + 32), "Pins 1-13 = main stories", font=CR(13), fill=(30, 90, 80))
# simplified continents as dot clusters (lon/lat -> map px)
def mp(lon, lat):
    return (MX0 + 18 + (lon + 170) / 340 * (MX1 - MX0 - 36),
            MY0 + 62 + (78 - lat) / 140 * (MY1 - MY0 - 84))
LAND = [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),
        (-85,50),(-95,49),(-105,50),(-118,48),(-124,42),(-120,34),(-110,29),(-102,22),
        (-94,18),(-86,13),(-79,9),(-77,4),(-72,-4),(-78,-12),(-72,-22),(-66,-32),
        (-62,-40),(-68,-50),(-74,-44),(-73,-30),(-58,-24),(-46,-14),(-38,-6),(-50,0),
        (-60,6),(-72,11),(-84,16),(-92,15),(-98,20),(-105,24),(-114,31),(-122,38),
        (-17,15),(-10,5),(2,6),(9,4),(13,-6),(17,-18),(20,-32),(28,-30),(33,-22),
        (36,-10),(40,0),(46,6),(51,12),(44,15),(38,22),(33,28),(22,33),(11,34),
        (0,36),(-6,35),(-16,21),(-9,31),(-2,44),(-9,44),(-2,49),(3,52),(8,55),
        (12,56),(18,56),(21,60),(25,66),(32,70),(45,68),(60,69),(75,72),(95,76),
        (115,73),(135,72),(155,70),(172,66),(178,65),(162,60),(150,59),(141,52),
        (135,44),(128,38),(122,31),(114,22),(108,13),(103,5),(99,8),(96,16),
        (91,22),(86,20),(80,14),(76,9),(72,19),(66,25),(58,26),(52,27),(48,30),
        (43,34),(36,36),(30,36),(27,37),(22,37),(15,38),(8,44)]
CONTINENTS = [
    [(-168,66),(-140,70),(-120,72),(-100,69),(-85,66),(-80,60),(-76,50),(-70,44),
     (-74,39),(-80,32),(-81,25),(-87,21),(-94,18),(-97,16),(-92,14),(-83,9),(-79,9),
     (-86,13),(-94,17),(-102,20),(-110,24),(-117,33),(-124,42),(-124,48),(-132,56),(-152,60)],
    [(-79,9),(-72,12),(-62,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-48,-26),
     (-56,-35),(-62,-41),(-68,-50),(-71,-54),(-74,-44),(-73,-32),(-70,-20),(-76,-14),(-80,-5)],
    [(-17,15),(-10,5),(0,5),(9,4),(13,-8),(15,-22),(19,-34),(27,-34),(32,-27),
     (35,-18),(40,-8),(42,2),(51,11),(44,15),(39,21),(34,28),(22,33),(11,34),(0,36),(-7,34),(-16,24)],
    [(-9,44),(-2,49),(2,51),(8,55),(12,56),(18,56),(21,60),(25,66),(32,70),(48,68),
     (68,70),(90,75),(112,73),(135,72),(158,70),(178,66),(170,60),(156,52),(142,50),
     (136,44),(129,38),(122,32),(115,23),(108,12),(103,4),(99,8),(95,16),(90,22),
     (85,19),(79,10),(73,18),(66,25),(57,27),(50,29),(44,32),(36,36),(28,37),(20,40),
     (12,44),(3,43),(-2,37),(-9,37)],
    [(113,-22),(122,-17),(132,-11),(136,-12),(142,-11),(146,-19),(150,-22),(153,-28),
     (150,-37),(144,-38),(138,-36),(132,-32),(124,-33),(116,-34),(113,-26)],
    [(131,-1),(137,-2),(143,-4),(147,-7),(150,-10),(145,-8),(139,-7),(133,-4)],
]
for poly in CONTINENTS:
    d.polygon([mp(lon, lat) for lon, lat in poly], fill=(52, 120, 96, 255),
              outline=(30, 80, 64, 255))
PINS = {1:(140,-4), 2:(43,56), 3:(44,57), 4:(34,31), 5:(56,26), 6:(12,50),
        7:(-96,39), 8:(79,22), 9:(-74,41), 10:(-122,37), 11:(128,37),
        12:(127,40), 13:(47,24)}
# nudge crowded pins apart for legibility
NUDGE = {2:(-13,-6), 3:(13,-4), 4:(-12,4), 5:(13,6), 6:(-4,-12), 11:(12,9),
         12:(12,-10), 13:(-13,9), 9:(11,-8), 7:(-11,9), 10:(-10,-9), 1:(6,-12)}
for n, (lon, lat) in PINS.items():
    x, y = mp(lon, lat); dx, dy = NUDGE.get(n, (0, 0))
    num_badge(x + dx, y + dy, n, fill=GOLD if n <= 3 else TEAL, r=11)
d.text((MX0 + 14, MY1 - 24), "Gold pins 1-3 are the heroes at right.", font=CR(12), fill=(40, 70, 66))

# ---------- DATE CHECK, left ----------
DY0, DY1 = 462, 642
rr([MX0, DY0, MX1, DY1], (88, 26, 70), outline=PINK, rad=14, width=2)
d.text((MX0 + 14, DY0 + 10), "DATE CHECK — NOT FRIDAY NEWS", font=B(15), fill=GOLD)
checks = [
    "Hormuz 1-tanker claim = Thu; 3-tanker = Fri CLAIM.",
    "Gaza 22,500 tents figure announced Thu, not Fri.",
    "Riyadh debris injuring 4 = Thu; Fri intercept only.",
    "Sarov blast Thu night, disclosed Fri.",
    "Papua unrest 1-2 Dec; toll announced Fri.",
]
y = DY0 + 38
for c in checks:
    d.text((MX0 + 14, y), "• " + c, font=CR(14), fill=CREAM)
    y += 21
d.text((MX0 + 14, y + 2), "Excluded Thursday stories stay out of the count.",
       font=C(13), fill=PINK)

# ---------- ALSO strip, left ----------
AY0 = 652
rr([MX0, AY0, MX1, 1008], (246, 226, 196), outline=GOLD, rad=14, width=2)
d.text((MX0 + 14, AY0 + 9), "ALSO FRIDAY  ·  14-31", font=B(15), fill=(120, 30, 80))
ALSO = [
    (14, "OECD: world growth 3.2% in 2026, 3.3% 2027-28"),
    (15, "EU: China tyres 23.89-24.01%, paper 28.8-70.5%"),
    (16, "Mercosur leaders in Montevideo; Milei-Lula tension"),
    (17, "Abby Choi ex-husband + 2 ex-in-laws: life terms"),
    (18, "Ethiopia amended constitution effective 8 Dec"),
    (19, "France-UK Paris talks, ~40 nations, shadow fleet"),
    (20, "Estonia FM: close Baltic to Russia if EU/NATO hit"),
    (21, "Kyiv mourning; sometimes 700 of 1,600MW available"),
    (22, "4 Syrian officers' bodies reach Damascus; died Thu"),
    (23, "Trump: Putin not expected at G20 Florida 14-15 Dec"),
    (24, "Bolton sentencing Fri; prosecutors seek 5y + $2.25m"),
    (25, "Japan weighs 70tn yen ($439bn) defence vs 43tn plan"),
    (26, "France backs EU Tesla assisted-driving approval"),
    (27, "Six EU public banks plan EUR500m+ defence funds"),
    (28, "Tesla sends assisted-driving upgrade to some China cars"),
    (29, "Kioxia files US listing draft; buyback up to 25%"),
    (30, "AirAsia carbon surcharge RM2-RM15 from 15 Jan"),
    (31, "Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90"),
]
y = AY0 + 36
for n, t in ALSO:
    d.text((MX0 + 12, y), str(n), font=B(11), fill=(170, 40, 70))
    para(MX0 + 34, y - 1, t, CR(12), INK, MX1 - MX0 - 44, lead=14, max_lines=1)
    y += 17.4

# ---------- heroes, right ----------
HX0, HX1 = 368, 1010
HEROES = [
    (1, "INDONESIA · PAPUA", "OFFICIAL", GOLD,
     "Papua toll announced: 64 dead",
     "Police said Friday 62 died in Papua plus 2 in Kendari, 69 were injured and "
     "11,111 displaced; Wamena alone counted 39 dead. The unrest itself was 1-2 Dec.",
     "Reuters · AP", "papua"),
    (5, "IRAN · HORMUZ", "CLAIM — UNVERIFIED", RED,
     "IRGC claims 3 tankers hit mines",
     "Tehran claims three tankers struck mines overnight and burned — two north of "
     "Khasab, one near Musandam. No ship names or casualties; not independently verified.",
     "AP · Arab News", "tanker"),
    (2, "RUSSIA · NUCLEAR SITE", "OFFICIAL", TEAL,
     "5 dead at Sarov weapons centre",
     "A powder charge self-exploded Thu night at a conventional-ammunition facility, "
     "disclosed Friday. Fire put out, radiation normal, no public threat, officials said.",
     "Reuters · AP", "plant"),
]

def scene(kind, box):
    x0, y0, x1, y1 = box
    rr(box, (24, 30, 58), rad=10)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if kind == "papua":  # ridge + flood band + sun
        d.ellipse([x1 - 52, y0 + 12, x1 - 18, y0 + 46], fill=GOLD)
        d.polygon([(x0 + 8, y1 - 34), (cx - 30, y0 + 34), (cx + 6, y1 - 34)], fill=(70, 140, 110))
        d.polygon([(cx - 16, y1 - 34), (cx + 34, y0 + 22), (x1 - 8, y1 - 34)], fill=(96, 175, 130))
        d.rectangle([x0 + 6, y1 - 32, x1 - 6, y1 - 8], fill=(70, 150, 210))
        for i in range(4):
            yy = y1 - 27 + i * 6
            d.arc([x0 + 14 + i * 34, yy - 5, x0 + 44 + i * 34, yy + 5], 0, 180, fill=CREAM, width=2)
    elif kind == "tanker":  # hull, flames, mine
        d.polygon([(x0 + 16, cy + 22), (x1 - 16, cy + 22), (x1 - 34, cy + 44), (x0 + 34, cy + 44)], fill=(200, 90, 70))
        d.rectangle([cx - 34, cy - 2, cx + 30, cy + 22], fill=(230, 220, 200))
        d.rectangle([cx + 34, cy - 22, cx + 58, cy + 22], fill=CREAM)
        for fx, fh in [(cx - 26, 44), (cx - 4, 58), (cx + 16, 38)]:
            d.polygon([(fx - 11, cy - 2), (fx, cy - fh), (fx + 11, cy - 2)], fill=(245, 140, 50))
            d.polygon([(fx - 5, cy - 2), (fx, cy - fh * 0.6), (fx + 5, cy - 2)], fill=GOLD)
        d.ellipse([x0 + 22, y1 - 34, x0 + 46, y1 - 10], fill=(40, 40, 52), outline=RED, width=2)
        for a in range(0, 360, 45):
            d.line([(x0 + 34, y1 - 22), (x0 + 34 + 17 * math.cos(math.radians(a)),
                    y1 - 22 + 17 * math.sin(math.radians(a)))], fill=RED, width=3)
        d.rectangle([x0 + 6, y1 - 9, x1 - 6, y1 - 4], fill=(70, 150, 210))
    elif kind == "plant":  # cooling towers, no radiation burst
        for tx in (x0 + 34, cx + 8):
            d.polygon([(tx, y1 - 16), (tx + 12, y0 + 34), (tx + 46, y0 + 34), (tx + 58, y1 - 16)],
                      fill=(190, 200, 215))
            d.ellipse([tx + 10, y0 + 26, tx + 48, y0 + 42], fill=(230, 238, 248))
        d.rectangle([x0 + 8, y1 - 18, x1 - 8, y1 - 10], fill=(90, 160, 120))
        d.text((cx - 34, y0 + 8), "RADIATION: NORMAL", font=C(12), fill=TEAL)
    elif kind == "drone":
        d.rectangle([x0 + 18, cy + 8, x1 - 18, y1 - 12], fill=(150, 120, 170))
        d.polygon([(x0 + 14, cy + 10), (cx, y0 + 26), (x1 - 14, cy + 10)], fill=(110, 84, 140))
        d.line([(cx - 34, y0 + 20), (cx + 34, y0 + 20)], fill=CREAM, width=3)
        d.ellipse([cx - 9, y0 + 14, cx + 9, y0 + 28], fill=GOLD)
        for dx in (-40, 40):
            d.ellipse([cx + dx - 13, y0 + 10, cx + dx + 13, y0 + 18], outline=TEAL, width=3)
    elif kind == "tents":
        for tx in (x0 + 12, cx - 2):
            d.polygon([(tx, y1 - 14), (tx + 24, y0 + 16), (tx + 48, y1 - 14)], fill=(225, 215, 190))
            d.polygon([(tx + 17, y1 - 14), (tx + 24, y0 + 28), (tx + 31, y1 - 14)], fill=INK)
        d.rectangle([x0 + 6, y1 - 13, x1 - 6, y1 - 5], fill=(70, 150, 210))
        for i in range(7):
            rx = x0 + 14 + i * 15
            d.line([(rx, y0 + 5), (rx - 5, y0 + 18)], fill=SKY, width=2)
    elif kind == "phone":
        d.rounded_rectangle([cx - 26, y0 + 12, cx + 26, y1 - 12], radius=9, fill=CREAM)
        for i, wln in enumerate((34, 26, 34, 18)):
            d.rectangle([cx - 17, y0 + 30 + i * 15, cx - 17 + wln, y0 + 36 + i * 15],
                        fill=(150, 60, 80) if i == 1 else (120, 110, 140))
        d.line([(cx - 30, y1 - 16), (cx + 30, y0 + 16)], fill=RED, width=5)
    elif kind == "chart":
        d.line([(x0 + 18, y0 + 16), (x0 + 18, y1 - 16), (x1 - 14, y1 - 16)], fill=MUT, width=2)
        pts = [(x0 + 24, cy - 26), (cx - 16, cy - 12), (cx + 8, cy + 2), (x1 - 24, cy + 30)]
        d.line(pts, fill=RED, width=5)
        d.polygon([(x1 - 24, cy + 40), (x1 - 36, cy + 20), (x1 - 12, cy + 22)], fill=RED)
        d.text((cx - 6, y0 + 6), "-6,000", font=B(16), fill=PINK)
    elif kind == "gauge":
        d.pieslice([cx - 46, y0 + 4, cx + 46, y1 + 34], 180, 360, fill=(70, 60, 110))
        d.pieslice([cx - 46, y0 + 4, cx + 46, y1 + 34], 300, 360, fill=RED)
        a = math.radians(318)
        d.line([(cx, cy + 16), (cx + 38 * math.cos(a), cy + 16 + 38 * math.sin(a))], fill=GOLD, width=5)
        d.text((cx - 24, y1 - 24), "6.00%", font=B(17), fill=CREAM)
    elif kind == "coin":
        d.ellipse([cx - 46, y0 + 5, cx - 10, y1 - 5], fill=(245, 170, 50), outline=GOLD, width=3)
        d.text((cx - 36, y0 + 9), "B", font=B(24), fill=INK)
        d.text((cx - 4, cy - 8), "$50k", font=B(16), fill=GOLD)
    elif kind == "chip":
        rr([cx - 30, y0 + 8, cx + 30, y1 - 8], (40, 90, 130), outline=TEAL, rad=7, width=3)
        d.text((cx - 14, cy - 13), "AI", font=B(24), fill=CREAM)
        for i in range(5):
            px = cx - 24 + i * 12
            d.line([(px, y0 + 8), (px, y0 + 2)], fill=TEAL, width=3)
            d.line([(px, y1 - 8), (px, y1 - 2)], fill=TEAL, width=3)
    elif kind == "court":
        d.polygon([(x0 + 14, y0 + 20), (cx, y0 + 6), (x1 - 14, y0 + 20)], fill=CREAM)
        for i in range(4):
            px = x0 + 22 + i * ((x1 - x0 - 55) / 3)
            d.rectangle([px, y0 + 24, px + 9, y1 - 20], fill=(210, 200, 220))
        d.rectangle([x0 + 14, y1 - 18, x1 - 14, y1 - 11], fill=CREAM)
        d.text((cx - 30, y1 - 34), "30 → 23 YRS", font=C(14), fill=(30, 16, 40))
    elif kind == "sub":
        d.rounded_rectangle([x0 + 12, cy - 8, x1 - 12, cy + 14], radius=11, fill=(70, 90, 120))
        d.rectangle([cx - 12, cy - 22, cx + 14, cy - 6], fill=(90, 115, 150))
        for i in range(5):
            px = x0 + 28 + i * ((x1 - x0 - 62) / 4)
            d.ellipse([px, cy, px + 8, cy + 8], fill=GOLD)
        d.text((cx - 30, y0 + 3), "8,700t?", font=C(13), fill=SKY)
    elif kind == "shield":
        d.polygon([(cx, y0 + 5), (cx + 30, y0 + 13), (cx + 27, cy + 12), (cx, y1 - 5),
                   (cx - 27, cy + 12), (cx - 30, y0 + 13)], fill=(60, 140, 120), outline=TEAL)
        d.line([(cx - 14, cy), (cx - 3, cy + 11), (cx + 16, cy - 13)], fill=CREAM, width=5)
        d.line([(x0 + 12, y0 + 10), (cx - 30, cy - 6)], fill=RED, width=4)

hy = 126
for n, region, status, accent, head, deck, src, kind in HEROES:
    rr([HX0, hy, HX1, hy + 164], PANEL, outline=accent, rad=14, width=2)
    scene(kind, [HX0 + 12, hy + 12, HX0 + 212, hy + 152])
    num_badge(HX0 + 26, hy + 26, n, fill=accent, r=14)
    tx = HX0 + 230
    ex = tag(tx, hy + 11, region, accent)
    tag(ex, hy + 11, status, CREAM)
    yy = para(tx, hy + 36, head, B(23), CREAM, HX1 - tx - 16, lead=25, max_lines=2)
    yy = para(tx, yy + 2, deck, CR(15.5), MUT, HX1 - tx - 16, lead=16.5, max_lines=3)
    d.text((tx, hy + 146), src, font=C(13), fill=TEAL)
    hy += 176

# ---------- 10 scene cards, bottom right ----------
CARDS = [
    (3, "UKRAINE · WAR", "Ukraine hits explosives site",
     "Kyiv: Sverdlov plant hit overnight into Fri; 2 sites damaged.",
     "Reuters · Ukraine GS", "drone"),
    (4, "GAZA · AID", "Gaza 'disaster zones'",
     "Winter committee Fri urged move to higher ground. Tents figure: Thu, see check.",
     "Anadolu · ANTARA", "tents"),
    (6, "RUSSIA · UK/FRANCE", "Transcript row escalates",
     "UK envoy: Burnham-Macron transcript fake. France summoned Russian official.",
     "Reuters · AP", "phone"),
    (7, "USA · JOBS", "Payrolls fall 6,000 in Nov",
     "Forecast was +90,000. Jobless 4.1% to 4.0%; Oct revised +144,000.",
     "Reuters · BLS", "chart"),
    (8, "INDIA · RATES", "RBI hikes 50bp to 6.00%",
     "MPC 5-1. Oct inflation 6.09% vs 6% cap; tightening stance.",
     "RBI · Reuters", "gauge"),
    (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
     "Fri snapshot ~$51,100, lowest since Aug 2024. ETFs lost $715.6m Thu.",
     "CoinDesk · Reuters", "coin"),
    (10, "TECH · OPENAI", "Revenue flat near $50bn",
     "WSJ: ~$50bn to Nov, flat ~2 months, ~20% under Q4 target.",
     "WSJ · Investopedia", "chip"),
    (11, "S.KOREA · COURTS", "Yoon term cut 30 to 23 yrs",
     "Seoul appeal, drone-to-North case. Kim 23 yrs; Yeo 10 yrs.",
     "Reuters · Yonhap", "court"),
    (12, "N.KOREA · SUB", "Nuclear sub 'final stage'",
     "Seoul intel disclosed Fri: 8,700t exterior. Reactor unclear.",
     "Reuters · Yonhap", "sub"),
    (13, "SAUDI · HOUTHI", "Missile to Riyadh stopped",
     "Houthi cruise missile intercepted Fri, 2nd night. 4 hurt was Thu.",
     "Al Jazeera · SPA", "shield"),
]
CY0 = 654; cw = (HX1 - HX0 - 4 * 8) / 5; chh = 172
for i, (n, region, head, deck, src, kind) in enumerate(CARDS):
    cx0 = HX0 + (i % 5) * (cw + 8); cy0 = CY0 + (i // 5) * (chh + 8)
    rr([cx0, cy0, cx0 + cw, cy0 + chh], (250, 240, 222), rad=11)
    scene(kind, [cx0 + 7, cy0 + 6, cx0 + cw - 7, cy0 + 54])
    num_badge(cx0 + 18, cy0 + 17, n, fill=GOLD, r=11)
    d.text((cx0 + 8, cy0 + 57), region, font=C(11), fill=(150, 30, 80))
    yy = para(cx0 + 8, cy0 + 71, head, C(15), INK, cw - 16, lead=15, max_lines=2)
    yy = para(cx0 + 8, yy + 1, deck, CR(12.5), (70, 50, 80), cw - 16, lead=12.5, max_lines=4)
    d.text((cx0 + 8, cy0 + chh - 16), src, font=C(10), fill=(110, 80, 130))

d.text((HX0, 1000), "", font=CR(10), fill=MUT)
img.save(OUT, optimize=True)
print(OUT, img.size, os.path.getsize(OUT))
