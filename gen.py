# gen.py — renders entry.png for news-image-20261126 (b247, Trio A, numbers variant)
# Front-page newspaper "THE WORLD IN ONE DAY", Thursday 26 November 2026.
# All facts from KANON-20261126.md (26 Nov 2026 only; older stories live in DATE CHECK).
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
NAVY = (16, 34, 64)
RED = (178, 34, 34)
GOLD = (176, 141, 60)
INK = (24, 24, 24)
MUTED = (90, 86, 76)
TAN = (216, 192, 138)
TAN_DARK = (150, 122, 70)
SEA = (222, 232, 228)
RULE = (120, 110, 90)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FDIR, name), size)
    except Exception:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

TITLE_SIZE = 60  # largest text on the page (asserted)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_c(draw, x, y, s, fnt, fill, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def tag_pill(draw, x, y, tag):
    # Literal C / R / CL badge, top-right of the art panel.
    wdt = 26 if tag == "CL" else 18
    draw.rounded_rectangle([x, y, x + wdt, y + 16], radius=3, fill=RED, outline=None)
    draw.text((x + wdt / 2, y + 8), tag, font=SANS_B(10), fill=(255, 255, 255),
              anchor="mm")


def num_badge(draw, x, y, n):
    draw.ellipse([x, y, x + 20, y + 20], fill=NAVY, outline=(255, 255, 255), width=2)
    draw.text((x + 10, y + 10), str(n), font=SANS_B(11), fill=(255, 255, 255),
              anchor="mm")


# ---------------------------------------------------------------- data
HEROES = [
    dict(n=1, region="AMERICAS", tag="C", kicker="NEW YORK  |  THANKSGIVING",
         head="MACY'S 100TH PARADE POSTPONED — FIRST TIME EVER FOR WEATHER",
         deck="The Thanksgiving parade in New York is delayed by a huge East Coast "
              "storm. Gusts to 60 mph ground the giant balloons; it moves to "
              "Sat 28 Nov, 08:30 ET.",
         why="WHY IT MATTERS: The 100th parade, never before postponed for "
             "weather — Thanksgiving Day itself reshaped.",
         src="Reuters  |  CNN", scene="macys"),
    dict(n=2, region="MIDDLE EAST", tag="CL", kicker="STRAIT OF HORMUZ",
         head="IRGC CLAIMS TWO TANKERS HIT BY MINES IN HORMUZ",
         deck="Iran's Guards say two tankers — one a supertanker with 2m "
              "barrels — exploded north of Khasab. The claim is unverified; "
              "UKMTO confirms a blast near a tanker.",
         why="WHY IT MATTERS: The Iran war widens at the world's busiest oil "
             "chokepoint — Brent holds near $94.",
         src="Reuters  |  UKMTO", scene="hormuz"),
    dict(n=3, region="BUSINESS", tag="C", kicker="GLOBAL MARKETS",
         head="MARKETS REBOUND AS TRUMP TARIFF SALVO LANDS SOFTER THAN FEARED",
         deck="Europe and Asia rally — STOXX 600 +1.6%, MSCI +0.4% — as the new "
              "US tariffs on 14 partners will not stack on July's, with no "
              "nasty surprise.",
         why="WHY IT MATTERS: The biggest economic policy shock of the week "
             "looks modest — for now.",
         src="Reuters", scene="markets"),
]

CARDS = [
    dict(n=4, region="MIDDLE EAST", tag="C", place="DEIR AL-BALAH, GAZA",
         head="ISRAEL STRIKE KILLS HAMAS EDUCATION DEPUTY",
         deck="Khaled Abu Nada and his wife die overnight; 9 killed in Gaza, "
              "the third night running.",
         src="Reuters", scene="gaza"),
    dict(n=5, region="EUROPE", tag="C", place="KYIV",
         head="RUSSIAN MISSILE HITS KYIV MALL; 7 HURT",
         deck="A ballistic missile and 113 drones hit Kyiv; Ukraine drones "
              "damage 5 aircraft at Savasleyka base.",
         src="Reuters", scene="kyiv"),
    dict(n=6, region="ASIA-PACIFIC", tag="C", place="BOGOR, INDONESIA",
         head="ILLEGAL GOLD MINE FLOOD: 13 DEAD, 13 MISSING",
         deck="The flooded mine traps workers about 100 metres underground "
              "after heavy rain.",
         src="AP  |  Reuters", scene="bogor"),
    dict(n=7, region="MIDDLE EAST", tag="R", place="JERUSALEM",
         head="JUDGE URGES PROSECUTORS TO DROP NETANYAHU BRIBERY CHARGE",
         deck="The judge in the PM's corruption trial recommends dropping "
              "Case 4000 — the only bribery count.",
         src="Al Jazeera", scene="court"),
    dict(n=8, region="ASIA-PACIFIC", tag="R", place="PYONGYANG",
         head="KIM TOURS NUCLEAR PLANT, URGES TACTICAL NUKES",
         deck="North Korea's leader visits a nuclear-materials plant and calls "
              "for wider use of tactical nuclear weapons.",
         src="KCNA  |  AP", scene="nk"),
    dict(n=9, region="AMERICAS", tag="C", place="WASHINGTON",
         head="FCC CLEARS SPACEX 'STARMIND': 1M ORBITAL DATA SATELLITES",
         deck="Approved 25 Nov: the first US authorisation for space-based "
              "data centres with AI chips in orbit.",
         src="NPR  |  BBC", scene="space"),
    dict(n=10, region="EUROPE", tag="C", place="LONDON",
         head="UK NET MIGRATION FALLS TO 77,000 — LOWEST SINCE 1997",
         deck="Net migration in the year to June 2026 drops to its lowest outside "
              "the pandemic, ONS figures show.",
         src="ONS", scene="uk"),
    dict(n=11, region="EUROPE", tag="R", place="MOSCOW",
         head="RUSSIA APPROVES RECORD POST-SOVIET MILITARY BUDGET",
         deck="Moscow signs off its biggest military budget since the Soviet era "
              "as the war grinds on.",
         src="10things.news", scene="russia"),
    dict(n=12, region="ASIA-PACIFIC", tag="C", place="BANGKOK",
         head="BANGKOK OIL DEPOT BLAST INJURES 7",
         deck="An explosion at an oil depot hurts seven and triggers an "
              "evacuation warning; the fire is out in about 30 minutes.",
         src="Civitas Times", scene="bangkok"),
    dict(n=13, region="EUROPE", tag="C", place="COLOGNE, GERMANY",
         head="2 HELD OVER PLOT TO ATTACK SYNAGOGUE",
         deck="Two Iraqi suspects are held in Cologne and Heidelberg over a "
              "plot to attack a synagogue.",
         src="WORLD NOW briefing", scene="germany"),
    dict(n=14, region="EUROPE", tag="C", place="MADRID",
         head="SPAIN HEADS TO SNAP ELECTION ON SUNDAY",
         deck="Voters go to the polls on Sunday; a Reuters explainer sets out "
              "why it matters and who might win.",
         src="Reuters", scene="spain"),
    dict(n=15, region="BUSINESS", tag="R", place="WASHINGTON",
         head="NVIDIA HALTS AI-SERVER SHIPMENTS TO 4 COUNTRIES",
         deck="Nvidia reports it has stopped shipping AI servers to four "
              "countries, in news first reported on Thursday.",
         src="FT  |  Reuters", scene="nvidia"),
]

ALSO = [  # (text, tag, source, region) — 22 items, each a different story
    ("Trump demands probe into GDP data", "C", "Reuters", "AMERICAS"),
    ("Saudi-led coalition hits 50 Houthi targets", "C", "Coalition", "MIDDLE EAST"),
    ("Iraq PM cracks down on two armed factions", "C", "Reuters", "MIDDLE EAST"),
    ("Australia-Fiji treaties enter into force", "C", "Fiji MFA", "ASIA-PACIFIC"),
    ("US + Qatar to help Venezuela clear bank arrears", "R", "Reuters", "AMERICAS"),
    ("Schaeffler sells 6.5% stake in Indian unit, $330m", "C", "Reuters", "BUSINESS"),
    ("Bitcoin funds in US hit record $4.94bn", "R", "Reuters", "AMERICAS"),
    ("Norse Atlantic suspends all flights, warns of bankruptcy", "R", "Airline", "EUROPE"),
    ("Poundland enters administration; 11,000 jobs at risk", "C", "Company", "EUROPE"),
    ("Malaysia sues Google for $146m over harmful content", "C", "Reuters", "ASIA-PACIFIC"),
    ("Kenya court halts US-backed Ebola facility", "R", "Court", "AFRICA"),
    ("Eisenkot seals first Israel coalition deal", "R", "10things", "MIDDLE EAST"),
    ("Merz warns Russia's ambitions go beyond Ukraine", "R", "Chancellery", "EUROPE"),
    ("Kushner calls Putin a 'grandmaster of politics'", "R", "Interview", "AMERICAS"),
    ("Copernicus confirms longest stretch above 2C warming", "C", "Copernicus", "EUROPE"),
    ("Philadelphia's Thanksgiving parade also cancelled", "C", "City", "AMERICAS"),
    ("Brent $93.8, up 0.9% on Thursday", "C", "Reuters", "MIDDLE EAST"),
    ("OPEC+ meets 29 Nov on 2027 output", "R", "Reuters", "MIDDLE EAST"),
    ("S&P 500 futures +0.5% as Wall St shuts for Thanksgiving", "R", "Reuters", "AMERICAS"),
    ("UKMTO: blast near tanker 50nm west of Dubai, crew safe", "C", "UKMTO", "MIDDLE EAST"),
    ("QBE premiums rise 9% in nine months", "C", "Reuters", "BUSINESS"),
    ("Gold $3,572/oz, down 0.2% on Thursday", "C", "Reuters", "BUSINESS"),
]

UTC_STRIP = [
    ("00:40", "Riyadh defences down 2 missiles"),
    ("03:10", "Kyiv mall hit; 7 hurt"),
    ("06:15", "Gaza strike kills Hamas official"),
    ("09:00", "Europe markets open higher"),
    ("10:00", "NYC high-wind warning begins"),
    ("12:30", "UK migration 77,000 published"),
    ("16:00", "Spain election explainer published"),
    ("19:45", "Starmind approval reported"),
]

NUM_STRIP = [
    ("60 MPH", "NYC wind gusts"),
    ("100TH", "Macy's parade"),
    ("STOXX +1.6%", "Europe rebound"),
    ("20% CHINA", "Top new tariff rate"),
    ("5 AIRCRAFT", "Damaged at Savasleyka"),
    ("$3,572", "Gold per ounce"),
]

DATE_CHECK = [
    "COP31 failed — 22 Nov",
    "Cartagena hostages freed — 25 Nov",
    "Huawei convicted — 24 Nov",
    "Belgium general strike — 23 Nov",
    "Nvidia shares -3.91% — Wed close, 25 Nov",
]

HOW_SURE = [
    ("OFFICIAL", "authority"),
    ("CONFIRMED", "2+ outlets"),
    ("REPORTED", "1 outlet"),
    ("CLAIM", "one side, unverified"),
]

REGION_COLORS = {
    "EUROPE": (58, 90, 140), "MIDDLE EAST": (178, 34, 34),
    "AMERICAS": (36, 110, 90), "ASIA-PACIFIC": (176, 141, 60),
    "BUSINESS": (110, 70, 130), "AFRICA": (200, 120, 40),
}

# Map pins: story number -> (label, lon, lat) — coordinates checked vs the city.
PINS = {
    1: ("New York", -74.0, 40.7), 2: ("Khasab", 56.2, 26.2),
    4: ("Gaza", 34.45, 31.5), 5: ("Kyiv", 30.5, 50.45),
    6: ("Bogor", 106.8, -6.6), 8: ("Pyongyang", 125.75, 39.03),
    10: ("London", -0.13, 51.5), 12: ("Bangkok", 100.5, 13.75),
    13: ("Cologne", 6.96, 50.94), 14: ("Madrid", -3.7, 40.42),
}

# Simplified but recognisable continent polygons (lon, lat).
CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 72),
                  (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
                  (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
                  (-125, 49), (-140, 60), (-165, 60)],
    "Greenland": [(-55, 60), (-45, 60), (-30, 68), (-22, 70), (-30, 76),
                  (-55, 76), (-60, 70)],
    "S America": [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-35, -8),
                  (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52),
                  (-73, -37), (-70, -20), (-77, -12), (-80, -5)],
    "Africa": [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (32, 31),
               (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
               (32, -29), (20, -35), (15, -27), (12, -18), (9, -1), (9, 4),
               (-8, 4), (-13, 8)],
    "Europe": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57),
               (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
               (30, 70), (20, 70), (12, 65), (5, 60), (5, 58), (-2, 55),
               (-5, 50), (-10, 43)],
    "UK": [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    "Asia": [(30, 70), (40, 68), (60, 69), (80, 73), (100, 77), (120, 73),
             (140, 72), (160, 70), (178, 66), (170, 60), (162, 56),
             (158, 52), (142, 50), (140, 40), (135, 35), (127, 35),
             (122, 30), (120, 22), (110, 20), (105, 10), (100, 8),
             (98, 15), (92, 21), (88, 22), (80, 15), (77, 8), (72, 20),
             (66, 25), (60, 25), (57, 26), (52, 28), (48, 30), (43, 12),
             (40, 20), (38, 30), (35, 36), (30, 36)],
    "Australia": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
                  (135, -35), (140, -38), (147, -39), (150, -37), (153, -27),
                  (150, -22), (146, -19), (142, -11), (136, -12), (132, -11),
                  (126, -14), (122, -17), (118, -20)],
}

# ---------------------------------------------------------------- scenes
def scene(draw, kind, x, y, w, h):
    """Flat recognisable scene per story, clipped to its own art box."""
    sky = {"macys": (168, 205, 225), "hormuz": (196, 178, 150),
           "markets": (214, 228, 214), "gaza": (206, 190, 168),
           "kyiv": (180, 196, 214), "bogor": (150, 130, 100),
           "court": (206, 200, 182), "nk": (190, 180, 168),
           "space": (20, 30, 60), "uk": (186, 206, 222),
           "russia": (200, 186, 170), "bangkok": (214, 190, 150),
           "germany": (196, 200, 214), "spain": (222, 200, 160),
           "nvidia": (30, 40, 30)}.get(kind, (200, 200, 200))
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    cx, cy = x + w // 2, y + h // 2
    if kind == "macys":
        for bx in (x + 8, x + w - 40):
            draw.rectangle([bx, y + h - 34, bx + 32, y + h], fill=(70, 80, 95))
            for wy in range(y + h - 30, y + h - 4, 8):
                draw.rectangle([bx + 5, wy, bx + 12, wy + 4], fill=(240, 220, 120))
        draw.ellipse([cx - 52, y + 6, cx + 52, y + 46], fill=(178, 34, 34))
        draw.ellipse([cx - 30, y + 14, cx + 30, y + 40], fill=(240, 200, 90))
        draw.text((cx, y + 26), "100", font=SANS_B(16), fill=NAVY, anchor="mm")
        for wy in (y + 52, y + 62):
            draw.line([x + 6, wy, x + w - 6, wy], fill=(255, 255, 255), width=2)
    elif kind == "hormuz":
        draw.rectangle([x, y + h * 2 // 3, x + w, y + h], fill=(40, 90, 120))
        draw.rectangle([x + 18, y + h // 2, x + w - 18, y + h * 2 // 3 + 8],
                       fill=(40, 40, 44))
        draw.rectangle([x + w // 2 - 6, y + h // 3, x + w // 2 + 6, y + h // 2],
                       fill=(40, 40, 44))
        # Blast starburst above the tanker deck (orange outer, yellow core).
        fx, fy = cx, y + 20
        star = []
        for k in range(16):
            ang = math.pi * k / 8
            rr = 18 if k % 2 == 0 else 8
            star.append((fx + rr * math.cos(ang), fy + rr * math.sin(ang)))
        draw.polygon(star, fill=(230, 120, 20))
        core = []
        for k in range(12):
            ang = math.pi * k / 6
            rr = 9 if k % 2 == 0 else 4
            core.append((fx + rr * math.cos(ang), fy + rr * math.sin(ang)))
        draw.polygon(core, fill=(240, 200, 60))
        # Spiked naval mine in the water (circle + 8 spikes, not a "+" sign).
        mx_, my_ = x + w - 43, y + h - 17
        for k in range(8):
            ang = math.pi * k / 4
            draw.line([(mx_ + 8 * math.cos(ang), my_ + 8 * math.sin(ang)),
                       (mx_ + 13 * math.cos(ang), my_ + 13 * math.sin(ang))],
                      fill=(30, 30, 30), width=2)
        draw.ellipse([mx_ - 8, my_ - 8, mx_ + 8, my_ + 8], fill=(30, 30, 30))
    elif kind == "markets":
        draw.line([x + 8, y + h - 14, x + w - 8, y + h - 14], fill=NAVY, width=2)
        pts = [(x + 10, y + h - 26), (x + w // 4, y + h - 34),
               (x + w // 2, y + h - 22), (x + 3 * w // 4, y + h - 40),
               (x + w - 12, y + 12)]
        draw.line(pts, fill=(36, 110, 60), width=4)
        draw.polygon(pts + [(x + w - 12, y + h - 14), (x + 10, y + h - 14)],
                     fill=(36, 110, 60, 60))
        for i, bh in enumerate((14, 20, 12, 26)):
            draw.rectangle([x + 16 + i * 18, y + h - 14 - bh,
                            x + 28 + i * 18, y + h - 14], fill=GOLD)
    elif kind == "gaza":
        for i, bh in enumerate((30, 44, 26, 38)):
            bx = x + 8 + i * (w // 4)
            draw.rectangle([bx, y + h - bh, bx + w // 4 - 6, y + h], fill=(120, 105, 88))
        draw.ellipse([cx - 14, y + 4, cx + 26, y + 34], fill=(120, 118, 110))
        draw.ellipse([cx + 6, y + 12, cx + 34, y + 30], fill=(150, 148, 140))
    elif kind == "kyiv":
        draw.rectangle([x + 14, y + h - 40, x + w - 14, y + h], fill=(90, 100, 120))
        draw.rectangle([x + w // 2 - 18, y + h - 22, x + w // 2 + 18, y + h],
                       fill=(240, 220, 120))
        draw.line([x + 8, y + 10, cx, y + h - 30], fill=(230, 120, 20), width=3)
        draw.ellipse([cx - 5, y + h - 36, cx + 5, y + h - 26], fill=(230, 120, 20))
    elif kind == "bogor":
        draw.rectangle([x, y + h // 2, x + w, y + h], fill=(90, 70, 45))
        draw.ellipse([cx - 30, y + h // 2 - 8, cx + 30, y + h - 6], fill=(30, 22, 14))
        draw.rectangle([x, y + h // 2 + 12, x + w, y + h // 2 + 22],
                       fill=(60, 140, 190))
        draw.ellipse([cx - 12, y + 8, cx + 12, y + 30], fill=(240, 200, 60))
        draw.arc([cx - 12, y + 8, cx + 12, y + 30], 180, 360, fill=NAVY, width=3)
    elif kind == "court":
        for i in range(4):
            bx = x + 12 + i * (w - 24) // 4
            draw.rectangle([bx, y + 18, bx + 8, y + h - 8], fill=(240, 235, 220))
        draw.polygon([(x + 4, y + 18), (cx, y + 2), (x + w - 4, y + 18)],
                     fill=(178, 34, 34))
        draw.rectangle([x + 8, y + h - 8, x + w - 8, y + h], fill=(120, 110, 95))
    elif kind == "nk":
        draw.rectangle([x + 10, y + h - 34, x + w - 10, y + h], fill=(110, 110, 115))
        draw.polygon([(x + w // 2 - 8, y + 6), (x + w // 2 + 8, y + 6),
                      (x + w // 2 + 4, y + h - 34), (x + w // 2 - 4, y + h - 34)],
                     fill=(200, 200, 205))
        draw.ellipse([cx - 20, y + h - 30, cx + 20, y + h + 10], outline=GOLD,
                     width=3)
        draw.ellipse([cx - 4, y + h - 14, cx + 4, y + h - 6], fill=GOLD)
    elif kind == "space":
        import random as _r
        _r.seed(7)
        for _ in range(24):
            px, py = x + _r.randint(2, w - 2), y + _r.randint(2, h - 2)
            draw.ellipse([px, py, px + 2, py + 2], fill=(255, 255, 255))
        draw.ellipse([cx - 26, cy - 12, cx + 26, cy + 12], fill=(200, 210, 220))
        draw.rectangle([cx - 40, cy - 4, cx - 26, cy + 4], fill=(60, 90, 160))
        draw.rectangle([cx + 26, cy - 4, cx + 40, cy + 4], fill=(60, 90, 160))
        draw.text((cx, cy), "1M", font=SANS_B(11), fill=NAVY, anchor="mm")
    elif kind == "uk":
        draw.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 140, 120))
        draw.polygon([(x + 12, cy - 6), (x + w - 12, cy - 6), (x + w - 22, cy + 2),
                      (x + 12, cy + 2)], fill=(240, 240, 240))
        draw.polygon([(x + w - 30, cy - 18), (x + w - 12, cy - 6),
                      (x + w - 30, cy - 2)], fill=(178, 34, 34))
        draw.text((cx, y + 8), "77,000", font=SANS_B(15), fill=NAVY, anchor="ma")
    elif kind == "russia":
        draw.rectangle([x + 12, y + h - 30, x + w - 12, y + h], fill=(150, 60, 50))
        for i in range(3):
            bx = x + 22 + i * (w - 44) // 3
            draw.polygon([(bx, y + 22), (bx + 10, y + 4), (bx + 20, y + 22)],
                         fill=GOLD)
        draw.ellipse([x + 12, y + h - 18, x + 30, y + h - 2], fill=GOLD)
        draw.ellipse([x + 24, y + h - 22, x + 42, y + h - 6], fill=(220, 180, 80))
    elif kind == "bangkok":
        draw.ellipse([cx - 30, y + 4, cx + 30, y + 30], fill=(230, 120, 20))
        draw.ellipse([cx - 16, y + 14, cx + 16, y + 34], fill=(240, 180, 40))
        draw.rectangle([x + 12, y + h - 30, x + w - 12, y + h], fill=(90, 95, 105))
        draw.ellipse([x + 16, y + h - 42, x + 34, y + h - 26], fill=(150, 148, 140))
    elif kind == "germany":
        draw.rectangle([x + 14, y + h - 34, x + w - 14, y + h], fill=(150, 140, 120))
        draw.ellipse([cx - 18, y + 8, cx + 18, y + 34], fill=(90, 110, 150))
        draw.polygon([(cx - 2, y + 2), (cx + 2, y + 2), (cx + 2, y + 12),
                      (cx - 2, y + 12)], fill=GOLD)
        draw.ellipse([x + w - 34, y + h - 26, x + w - 14, y + h - 6],
                     outline=NAVY, width=3)
    elif kind == "spain":
        draw.rectangle([x, y, x + w, y + h // 3], fill=(178, 34, 34))
        draw.rectangle([x, y + h // 3, x + w, y + 2 * h // 3], fill=(240, 210, 60))
        draw.rectangle([x, y + 2 * h // 3, x + w, y + h], fill=(178, 34, 34))
        draw.rectangle([cx - 22, cy - 6, cx + 22, cy + 16], fill=(60, 60, 70))
        draw.rectangle([cx - 26, cy - 12, cx + 26, cy - 6], fill=(40, 40, 50))
    elif kind == "nvidia":
        draw.rectangle([cx - 26, cy - 20, cx + 26, cy + 20], fill=(40, 60, 40))
        draw.rectangle([cx - 14, cy - 10, cx + 14, cy + 10], fill=(120, 180, 90))
        for dx in (-32, 32):
            draw.line([cx + dx, cy - 12, cx + dx, cy + 12], fill=GOLD, width=3)
        # Halt badge at bottom-left: the old top-right spot sat under the
        # card's R tag pill and read as a red blob.
        draw.ellipse([x + 8, y + h - 24, x + 30, y + h - 2], fill=RED)
        draw.text((x + 19, y + h - 13), "X", font=SANS_B(12),
                  fill=(255, 255, 255), anchor="mm")

# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    MX = 14
    CW = W - 2 * MX

    # (1) kicker
    d.text((W // 2, 10), "T H E   W O R L D   I N   O N E   D A Y",
           font=SANS_B(12), fill=NAVY, anchor="ma")
    # (2) giant serif date title — largest text on the page
    title_a, title_b = "Thursday ", "26 November 2026"
    fa, fb = SERIF_B(TITLE_SIZE), SERIF_B(TITLE_SIZE)
    wa = d.textlength(title_a, font=fa)
    wb = d.textlength(title_b, font=fb)
    tx = (W - wa - wb) // 2
    d.text((tx, 26), title_a, font=fa, fill=NAVY)
    d.text((tx + wa, 26), title_b, font=fb, fill=RED)
    d.line([MX, 102, W - MX, 102], fill=RULE, width=2)
    d.line([MX, 105, W - MX, 105], fill=RULE, width=1)

    # (3) strip of 6 big numbers
    ny, nh = 110, 56
    bw = (CW - 5 * 6) // 6
    for i, (num, lab) in enumerate(NUM_STRIP):
        bx = MX + i * (bw + 6)
        d.rectangle([bx, ny, bx + bw, ny + nh], fill=(253, 248, 238),
                    outline=RULE, width=1)
        d.text((bx + bw // 2, ny + 6), num, font=SANS_B(20), fill=NAVY,
               anchor="ma")
        d.text((bx + bw // 2, ny + 32), lab, font=SANS(9), fill=MUTED,
               anchor="ma")

    # (4) region bar with counts (computed from the stories)
    stories = ([(h["region"], h) for h in HEROES] + [(c["region"], c) for c in CARDS]
               + [(a[3], a) for a in ALSO])
    counts = {}
    for reg, _ in stories:
        counts[reg] = counts.get(reg, 0) + 1
    total_stories = len(stories)
    assert 36 <= total_stories <= 40, total_stories
    assert sum(counts.values()) == total_stories
    ry, rh = 172, 24
    order = ["EUROPE", "MIDDLE EAST", "AMERICAS", "ASIA-PACIFIC", "BUSINESS",
             "AFRICA"]
    # Segment widths proportional to story counts, but no segment may be
    # narrower than 58px: a 26px AFRICA slice left its label ("AFRICA 1",
    # 51.5px wide) spilling past the page margin, half-unreadable.
    raw = [(reg, CW * counts[reg] / total_stories) for reg in order
           if reg in counts]
    segs = [[reg, max(58.0, w)] for reg, w in raw]
    excess = sum(w for _, w in segs) - CW
    if excess > 0:
        big = [s for s in segs if s[1] > 58.0]
        tot_big = sum(s[1] for s in big)
        for s in big:
            s[1] -= excess * s[1] / tot_big
    # Largest-remainder rounding so the widths sum to exactly CW and no
    # segment drops below its 58px floor.
    widths = [int(w) for _, w in segs]
    rem = CW - sum(widths)
    frac = sorted(range(len(segs)),
                  key=lambda i: segs[i][1] - widths[i], reverse=True)
    for k in range(rem):
        widths[frac[k % len(frac)]] += 1
    widths = [(segs[i][0], widths[i]) for i in range(len(segs))]
    assert sum(w for _, w in widths) == CW
    assert all(w >= 58 for _, w in widths)
    rx = MX
    for reg, segw in widths:
        d.rectangle([rx, ry, rx + segw, ry + rh], fill=REGION_COLORS[reg])
        lab = "%s %d" % (reg, counts[reg])
        assert d.textlength(lab, font=SANS_B(10)) <= segw - 4, lab
        d.text((rx + segw // 2, ry + rh // 2), lab,
               font=SANS_B(10), fill=(255, 255, 255), anchor="mm")
        rx += segw

    # (5) THE DAY IN UTC — 8 timestamps, unique labels
    uy = 202
    d.text((MX, uy), "THE DAY IN UTC", font=SANS_B(10), fill=RED)
    for row in range(2):
        for col in range(4):
            tm, ev = UTC_STRIP[row * 4 + col]
            ix = MX + 130 + col * 225
            iy = uy + row * 15
            d.text((ix, iy), tm, font=SANS_B(9), fill=NAVY)
            d.text((ix + 42, iy), ev, font=SANS(9), fill=INK)
    d.line([MX, 240, W - MX, 240], fill=RULE, width=1)

    # (6) hero trio — 3 equal columns, art on top
    hy, hh = 246, 228
    hw = (CW - 16) // 3
    art_h = 100
    assert art_h >= 0.40 * hh
    for i, hero in enumerate(HEROES):
        hx = MX + i * (hw + 8)
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=(253, 248, 238),
                    outline=RULE, width=1)
        scene(d, hero["scene"], hx + 1, hy + 1, hw - 2, art_h)
        num_badge(d, hx + 6, hy + 6, hero["n"])
        tag_pill(d, hx + hw - 32, hy + 6, hero["tag"])
        ycur = hy + art_h + 5
        d.text((hx + 8, ycur), hero["kicker"], font=SANS_B(9), fill=RED)
        ycur += 13
        for ln in wrap(d, hero["head"], SANS_B(13), hw - 16)[:2]:
            d.text((hx + 8, ycur), ln, font=SANS_B(13), fill=INK)
            ycur += 16
        ycur += 2
        for ln in wrap(d, hero["deck"], SANS(10), hw - 16)[:3]:
            d.text((hx + 8, ycur), ln, font=SANS(10), fill=INK)
            ycur += 12
        ycur += 3
        for ln in wrap(d, hero["why"], SANS(9), hw - 16)[:2]:
            d.text((hx + 8, ycur), ln, font=SANS(9), fill=NAVY)
            ycur += 11
        d.text((hx + 8, hy + hh - 12), "Source: " + hero["src"],
               font=SANS(8), fill=MUTED)

    # (7) 12 cards, 4 cols x 3 rows, art ~45% of card height.
    # Text budget is tight on purpose: place(9) + head(2x12) + deck(2x9)
    # = 51px from the art edge, deck ends 2px above the Source line.
    # The old spacing (10/13/10) let deck line 2 print ON TOP of Source.
    cy0, ch, cgap = 482, 108, 6
    cw = (CW - 3 * 8) // 4
    cart_h = 44
    assert cart_h >= 0.40 * ch
    for i, card in enumerate(CARDS):
        cx = MX + (i % 4) * (cw + 8)
        cy = cy0 + (i // 4) * (ch + cgap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=(253, 248, 238),
                    outline=RULE, width=1)
        scene(d, card["scene"], cx + 1, cy + 1, cw - 2, cart_h)
        num_badge(d, cx + 5, cy + 5, card["n"])
        tag_pill(d, cx + cw - 31, cy + 5, card["tag"])
        ycur = cy + cart_h + 2
        d.text((cx + 6, ycur), card["place"], font=SANS_B(8), fill=RED)
        ycur += 9
        for ln in wrap(d, card["head"], SANS_B(11), cw - 12)[:2]:
            d.text((cx + 6, ycur), ln, font=SANS_B(11), fill=INK)
            ycur += 12
        for ln in wrap(d, card["deck"], SANS(8), cw - 12)[:2]:
            d.text((cx + 6, ycur), ln, font=SANS(8), fill=MUTED)
            ycur += 9
        assert ycur <= cy + ch - 11, (card["n"], ycur, cy)
        d.text((cx + 6, cy + ch - 10), "Source: " + card["src"],
               font=SANS(7), fill=MUTED)

    # (8) map + ALSO band. Cards end at 482 + 3*108 + 2*6 = 818, so the
    # band starts at 822 (the old y=808 painted over the cards' bottoms).
    by, bh = 822, 110
    mw_, mh_ = 320, bh
    d.rectangle([MX, by, MX + mw_, by + bh], fill=SEA, outline=RULE, width=1)
    d.text((MX + 6, by + 3), "THE WORLD — WHERE IT HAPPENED",
           font=SANS_B(9), fill=NAVY)
    mapx, mapy, mapw, maph = MX, by + 16, mw_, bh - 16
    mask = Image.new("L", (mapw, maph), 0)
    md = ImageDraw.Draw(mask)
    for poly in CONTINENTS.values():
        pts = [(mapx - MX + (lon + 180) / 360 * mapw,
                (90 - lat) / 180 * maph) for lon, lat in poly]
        d.polygon([(px + MX, py + mapy) for px, py in pts], fill=TAN,
                  outline=TAN_DARK)
        md.polygon(pts, fill=255)
    for gy in range(2, maph, 5):
        for gx in range(2, mapw, 5):
            if mask.getpixel((gx, gy)):
                d.point((mapx + gx, mapy + gy), fill=TAN_DARK)
    # Pin centres: London/Madrid/Cologne sit ~3-6px apart at this scale,
    # so they get a small cartographic nudge (<=4px, still inside the
    # right country) and staggered labels with leader lines — the old
    # version stacked the circles and the labels into one unreadable blob
    # that even invented phantom numbers (a "3"/"7" from overlapped rims).
    NUDGE = {10: (-3, 0), 13: (3, 0), 14: (-2, 4)}
    LAB_OFF = {  # (dx, dy, anchor) relative to the pin centre
        1: (9, -4, "la"), 2: (9, -4, "la"), 4: (9, 8, "la"),
        5: (9, -12, "la"), 6: (9, -4, "la"), 8: (9, -4, "la"),
        10: (-9, -12, "ra"), 12: (9, -4, "la"), 13: (0, -15, "ma"),
        14: (-9, 8, "ra"),
    }
    pin_xy = {}
    for n, (label, lon, lat) in sorted(PINS.items()):
        px = mapx + (lon + 180) / 360 * mapw
        py = mapy + (90 - lat) / 180 * maph
        dx0, dy0 = NUDGE.get(n, (0, 0))
        pin_xy[n] = (px + dx0, py + dy0)
    _ns = sorted(pin_xy)
    for a in range(len(_ns)):
        for b in range(a + 1, len(_ns)):
            xa, ya = pin_xy[_ns[a]]
            xb, yb = pin_xy[_ns[b]]
            assert ((xa - xb) ** 2 + (ya - yb) ** 2) ** 0.5 >= 9.5, \
                (_ns[a], _ns[b])
    for n, (label, lon, lat) in sorted(PINS.items()):
        px, py = pin_xy[n]
        dx, dy, anch = LAB_OFF[n]
        lx, ly = px + dx, py + dy
        d.line([px, py, lx + (2 if dx >= 0 else -2), ly + 3],
               fill=NAVY, width=1)
    for n, (label, lon, lat) in sorted(PINS.items()):
        px, py = pin_xy[n]
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px, py), str(n), font=SANS_B(8), fill=(255, 255, 255),
               anchor="mm")
        dx, dy, anch = LAB_OFF[n]
        d.text((px + dx, py + dy), label, font=SANS(7), fill=NAVY,
               anchor=anch)
    ax = MX + mw_ + 12
    aw = W - MX - ax
    d.text((ax, by + 2), "ALSO TODAY", font=SANS_B(11), fill=RED)
    assert len(ALSO) <= 22, len(ALSO)
    for i, (txt, tag, src, _reg) in enumerate(ALSO):
        col, row = divmod(i, 11)
        ix = ax + col * (aw // 2 + 6)
        iy = by + 14 + row * 8.5
        line = "[%s] %s — %s" % (tag, txt, src)
        assert d.textlength(line, font=SANS(8)) <= aw // 2 + 6, line
        d.text((ix, iy), line, font=SANS(8), fill=INK)

    # (9) DATE CHECK — red-bordered box. 3 columns x 2 rows: the old
    # 2-column layout stacked 3 items in the left column and the third
    # ("Huawei convicted — 24 Nov") spilled BELOW the box border.
    dy, dh = 934, 64
    dw = 660
    d.rectangle([MX, dy, MX + dw, dy + dh], fill=(253, 248, 238),
                outline=RED, width=2)
    d.text((MX + 8, dy + 4), "DATE CHECK — NOT 26 NOVEMBER",
           font=SANS_B(11), fill=RED)
    d.text((MX + 8, dy + 20),
           "These stories are from other days — NOT today's news:",
           font=SANS(9), fill=INK)
    for i, item in enumerate(DATE_CHECK):
        col, row = divmod(i, 2)
        ix = MX + 8 + col * 220
        iy = dy + 34 + row * 13
        line = "✕ " + item
        assert d.textlength(line, font=SANS(9)) <= 212, line
        assert iy + 9 <= dy + dh - 3, line
        d.text((ix, iy), line, font=SANS(9), fill=INK)
    # (10) HOW SURE legend
    hx0 = MX + dw + 8
    hw2 = W - MX - hx0
    d.rectangle([hx0, dy, hx0 + hw2, dy + dh], fill=(253, 248, 238),
                outline=RULE, width=1)
    d.text((hx0 + 8, dy + 4), "HOW SURE ARE WE?", font=SANS_B(10), fill=NAVY)
    for i, (k, v) in enumerate(HOW_SURE):
        d.text((hx0 + 8, dy + 18 + i * 11), "%s = %s" % (k, v),
               font=SANS(9), fill=INK)

    # (11) footer sources
    d.text((W // 2, 1000),
           "Sources: Reuters  ·  AP  ·  BBC  ·  CNN  ·  AFP  ·  KCNA  ·  ONS  ·  "
           "UKMTO  ·  FCC  ·  Al Jazeera  —  Thursday 26 November 2026",
           font=SANS(9), fill=MUTED, anchor="ma")

    # ---------------------------------------------------------------- asserts
    all_text = " ".join([h["head"] + " " + h["deck"] + " " + h["why"]
                         for h in HEROES]
                        + [c["head"] + " " + c["deck"] for c in CARDS]
                        + [a[0] for a in ALSO]
                        + DATE_CHECK + [u[1] for u in UTC_STRIP])
    for bad in ("NATO AWACS", "Brazil WTO", "Australia gas law",
                "UK drone alert", "Estonia", "Canary Islands", "Belarus",
                "Bangchak", "DART", "Spain snap election after",
                "Nvidia AI-server halt 25 Nov", "Shenzhou", "Cairo",
                "Solomon", "UK energy"):
        assert bad.lower() not in all_text.lower(), bad
    for num in ("186", "161", "720"):
        assert num not in all_text.split(), num
    assert all_text.count("COP31") == 1
    assert all_text.count("Cartagena") == 1
    assert all_text.count("Huawei") == 1
    assert all(h["src"] and c["src"] for h, c in zip(HEROES, CARDS[:3]))
    assert all(c["src"] for c in CARDS)
    assert TAN == (216, 192, 138)  # dotted/tan map, not green schematic
    assert PINS[13] == ("Cologne", 6.96, 50.94)
    assert PINS[6] == ("Bogor", 106.8, -6.6)
    assert len(HOW_SURE) == 4 and len(NUM_STRIP) == 6
    assert TITLE_SIZE >= 60
    assert d.textlength(title_a, font=fa) + d.textlength(title_b, font=fb) <= CW
    assert len(UTC_STRIP) == 8 and len(set(u[0] for u in UTC_STRIP)) == 8

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    assert img.size == (1024, 1024)
    assert size <= 1048576, size
    print("entry.png %d bytes %s stories=%d regions=%s"
          % (size, img.size, total_stories, counts))


if __name__ == "__main__":
    build()
