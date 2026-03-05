"""
Spiral Steward, Inc. — LivingWorks
Startup Pitch Deck  (14 slides, 16:9)
"""

from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit
import os

BASE   = "/mnt/c/Users/SajcS/Desktop/sbir Spiral steward"
OUT    = os.path.join(BASE, "LivingWorks_PitchDeck.pdf")
SW, SH = 13.33 * inch, 7.5 * inch   # 16:9 at 96dpi-equiv

# ─────────────────────────────────────────────────────────────────
# PALETTE
# ─────────────────────────────────────────────────────────────────
FOREST  = colors.HexColor("#142B20")
CANOPY  = colors.HexColor("#1E3D2C")
BARK    = colors.HexColor("#2D5A3D")
MOSS    = colors.HexColor("#4A7C59")
LICHEN  = colors.HexColor("#7DAA82")
CREAM   = colors.HexColor("#FAF7F0")
WARM    = colors.HexColor("#F5EFE2")
GOLD    = colors.HexColor("#D4A017")
LGOLD   = colors.HexColor("#F0C84A")
EARTH   = colors.HexColor("#6B4C2A")
RUST    = colors.HexColor("#C4622D")
WHITE   = colors.white
BLACK   = colors.HexColor("#0F1A14")
LTGRAY  = colors.HexColor("#D8E8D4")
DKGRAY  = colors.HexColor("#3A3A35")

# ─────────────────────────────────────────────────────────────────
# DRAWING HELPERS
# ─────────────────────────────────────────────────────────────────
def rect(c, x, y, w, h, fill, stroke=None, lw=0):
    c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
        c.rect(x, y, w, h, fill=1, stroke=1)
    else:
        c.rect(x, y, w, h, fill=1, stroke=0)

def circle(c, cx, cy, r, fill, stroke=None, lw=0):
    c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke); c.setLineWidth(lw)
        c.circle(cx, cy, r, fill=1, stroke=1)
    else:
        c.circle(cx, cy, r, fill=1, stroke=0)

def text(c, x, y, txt, font, size, color, align="left"):
    c.setFillColor(color)
    c.setFont(font, size)
    if align == "center":
        c.drawCentredString(x, y, txt)
    elif align == "right":
        c.drawRightString(x, y, txt)
    else:
        c.drawString(x, y, txt)

def mtext(c, x, y, txt, font, size, color, max_width, line_height, align="left"):
    """Multi-line text with word wrap."""
    c.setFillColor(color)
    c.setFont(font, size)
    words = txt.split()
    lines, line = [], ""
    for w in words:
        test = (line + " " + w).strip()
        if c.stringWidth(test, font, size) <= max_width:
            line = test
        else:
            if line: lines.append(line)
            line = w
    if line: lines.append(line)
    for ln in lines:
        c.setFont(font, size)
        if align == "center":
            c.drawCentredString(x, y, ln)
        elif align == "right":
            c.drawRightString(x, y, ln)
        else:
            c.drawString(x, y, ln)
        y -= line_height
    return y

def hline(c, x1, x2, y, color, lw=1):
    c.setStrokeColor(color); c.setLineWidth(lw)
    c.line(x1, y, x2, y)

def vline(c, x, y1, y2, color, lw=1):
    c.setStrokeColor(color); c.setLineWidth(lw)
    c.line(x, y1, x, y2)

def tag(c, x, y, txt, bg, fg, font="Helvetica-Bold", size=8):
    """Small label pill."""
    w = c.stringWidth(txt, font, size) + 14
    rect(c, x, y - 3, w, 16, bg)
    text(c, x + 7, y + 1, txt, font, size, fg)
    return x + w + 6

def slide_num(c, n, total=14):
    text(c, SW - 0.35*inch, 0.18*inch,
         f"{n} / {total}", "Helvetica", 8, LICHEN, "right")

def footer_bar(c, label=""):
    rect(c, 0, 0, SW, 0.32*inch, FOREST)
    text(c, 0.35*inch, 0.10*inch,
         "Spiral Steward, Inc.  ·  LivingWorks",
         "Helvetica", 8, LICHEN)
    if label:
        text(c, SW/2, 0.10*inch, label, "Helvetica-Bold", 8, GOLD, "center")

def draw_spiral(c, cx, cy, r, color, lw=1.2, turns=2.2):
    """Approximate Fibonacci spiral using arc segments."""
    import math
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    p = c.beginPath()
    theta = 0
    steps = 180
    for i in range(steps + 1):
        theta = (turns * 2 * math.pi / steps) * i
        radius = r * (theta / (turns * 2 * math.pi) + 0.05)
        x = cx + radius * math.cos(theta)
        y = cy + radius * math.sin(theta)
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    c.drawPath(p, stroke=1, fill=0)

def draw_tree(c, x, y, length, angle, depth, color, lw):
    """Recursive tree for background decoration."""
    import math
    if depth == 0 or length < 3:
        return
    rad = math.radians(angle)
    x2 = x + length * math.cos(rad)
    y2 = y + length * math.sin(rad)
    c.setStrokeColor(color)
    c.setLineWidth(max(lw, 0.2))
    c.line(x, y, x2, y2)
    draw_tree(c, x2, y2, length * 0.7, angle - 25, depth - 1, color, lw * 0.7)
    draw_tree(c, x2, y2, length * 0.65, angle + 20, depth - 1, color, lw * 0.7)

# ─────────────────────────────────────────────────────────────────
# SLIDE BUILDERS
# ─────────────────────────────────────────────────────────────────
def s01_cover(c):
    """Cover slide."""
    # Full dark background
    rect(c, 0, 0, SW, SH, FOREST)

    # Decorative tree left
    draw_tree(c, 1.2*inch, 0, 2.2*inch, 90, 7,
              colors.HexColor("#1E3D2C"), 2.5)
    # Decorative tree right
    draw_tree(c, SW - 1.0*inch, 0, 2.0*inch, 90, 6,
              colors.HexColor("#1E3D2C"), 2.0)

    # Gold top rule
    hline(c, 0, SW, SH - 0.55*inch, GOLD, 2.5)

    # Spiral motif
    draw_spiral(c, SW/2, SH/2 + 0.3*inch, 1.0*inch,
                colors.HexColor("#2D5A3D"), lw=1.0, turns=2.5)

    # Company name
    text(c, SW/2, SH - 1.05*inch,
         "SPIRAL STEWARD", "Helvetica-Bold", 13, GOLD, "center")

    # Product name — large
    text(c, SW/2, SH/2 + 0.55*inch,
         "LivingWorks", "Helvetica-Bold", 72, CREAM, "center")

    # Gold rule through middle
    hline(c, 2.5*inch, SW - 2.5*inch, SH/2 + 0.20*inch, GOLD, 1.5)

    # Tagline
    text(c, SW/2, SH/2 - 0.10*inch,
         "The first design software for structures that grow.",
         "Helvetica", 18, LICHEN, "center")

    # Bottom info
    hline(c, 0, SW, 0.32*inch, BARK, 0.5)
    text(c, SW/2, 0.10*inch,
         "Sage Clokey, Founder & CEO  ·  Spiral Steward, Inc.  ·  Seed Round 2026",
         "Helvetica", 9, LICHEN, "center")
    slide_num(c, 1)

def s02_problem_emotional(c):
    """The world we lost."""
    rect(c, 0, 0, SW, SH, CANOPY)
    # Left dark panel
    rect(c, 0, 0.32*inch, 5.2*inch, SH - 0.32*inch, FOREST)
    # Right panel — tree rings texture via concentric circles
    for i in range(12, 0, -1):
        alpha_color = colors.HexColor("#1E3D2C") if i % 2 == 0 else CANOPY
        circle(c, SW - 2.8*inch, SH/2, i * 0.28*inch, alpha_color)

    # Large stat left panel
    text(c, 0.45*inch, SH - 1.2*inch,
         "300,000", "Helvetica-Bold", 64, GOLD)
    text(c, 0.45*inch, SH - 1.85*inch,
         "years humans lived", "Helvetica", 15, CREAM)
    text(c, 0.45*inch, SH - 2.15*inch,
         "in forests.", "Helvetica-Bold", 15, CREAM)

    hline(c, 0.45*inch, 4.8*inch, SH - 2.45*inch, BARK, 0.8)

    text(c, 0.45*inch, SH - 2.85*inch,
         "10,000", "Helvetica-Bold", 48, RUST)
    text(c, 0.45*inch, SH - 3.35*inch,
         "years of rectangles.", "Helvetica", 15, CREAM)

    hline(c, 0.45*inch, 4.8*inch, SH - 3.65*inch, BARK, 0.8)

    mtext(c, 0.45*inch, SH - 4.15*inch,
          "We built cities and forgot where we came from. "
          "Our nervous systems still remember the forest. "
          "The rectangle is not neutral. It is an impoverishment.",
          "Helvetica", 11.5, LICHEN, 4.5*inch, 17)

    # Right panel text
    text(c, 5.8*inch, SH - 1.4*inch,
         "What home", "Helvetica-Bold", 28, CREAM)
    text(c, 5.8*inch, SH - 1.85*inch,
         "should feel like:", "Helvetica", 20, LICHEN)

    items = [
        ("Curved forms — not corners", GOLD),
        ("Living material — not dead lumber", LICHEN),
        ("Growing stronger — not decaying", LICHEN),
        ("Part of the forest — not apart from it", LICHEN),
        ("The Shire. Real. Buildable. Now.", GOLD),
    ]
    y = SH - 2.6*inch
    for item, col in items:
        text(c, 5.8*inch, y, "◆", "Helvetica", 9, GOLD)
        text(c, 6.1*inch, y, item, "Helvetica", 12.5, col)
        y -= 0.38*inch

    footer_bar(c, "THE WORLD WE LOST")
    slide_num(c, 2)

def s03_problem_technical(c):
    """No software exists."""
    rect(c, 0, 0, SW, SH, WARM)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, FOREST)

    text(c, SW/2, SH - 0.65*inch,
         "THE PROBLEM", "Helvetica-Bold", 13, GOLD, "center")
    text(c, SW/2, SH - 0.95*inch,
         "There is no software for grown architecture. None. Anywhere.",
         "Helvetica-Bold", 16, CREAM, "center")

    # Big statement
    text(c, SW/2, SH - 1.75*inch,
         "Every design tool ever built assumes", "Helvetica", 18, DKGRAY, "center")
    text(c, SW/2, SH - 2.15*inch,
         "dead materials in predetermined shapes.",
         "Helvetica-Bold", 22, FOREST, "center")

    hline(c, 0.8*inch, SW - 0.8*inch, SH - 2.5*inch, LICHEN, 1)

    # Tool comparison table
    headers = ["Tool", "What it does", "For grown structures"]
    cols = [2.5*inch, 4.5*inch, 3.8*inch]
    xs = [0.4*inch, 2.95*inch, 7.5*inch]

    y = SH - 2.85*inch
    rect(c, 0.35*inch, y - 0.05*inch, SW - 0.7*inch, 0.32*inch, FOREST)
    for i, h in enumerate(headers):
        text(c, xs[i] + 0.08*inch, y + 0.08*inch,
             h, "Helvetica-Bold", 10, GOLD)

    rows = [
        ("AutoCAD / Revit", "Draw predetermined geometry", "✗  No growth modeling"),
        ("SolidWorks / Rhino", "Parametric dead-material forms", "✗  No biological physics"),
        ("Grasshopper", "Algorithmic shape generation", "✗  No growth, no protocol"),
        ("L-Studio (academic)", "Research plant simulation", "✗  Not a design tool"),
        ("All landscape software", "Arrange plants decoratively", "✗  No structure, no sim"),
    ]
    for i, (a, b, cc) in enumerate(rows):
        bg = CREAM if i % 2 == 0 else colors.HexColor("#EDE8DF")
        y -= 0.34*inch
        rect(c, 0.35*inch, y - 0.06*inch, SW - 0.7*inch, 0.32*inch, bg)
        text(c, xs[0] + 0.08*inch, y + 0.07*inch, a, "Helvetica-Bold", 9.5, FOREST)
        text(c, xs[1] + 0.08*inch, y + 0.07*inch, b, "Helvetica", 9.5, DKGRAY)
        text(c, xs[2] + 0.08*inch, y + 0.07*inch, cc, "Helvetica-Bold", 9.5, RUST)

    y -= 0.5*inch
    rect(c, 0.35*inch, y - 0.06*inch, SW - 0.7*inch, 0.36*inch, FOREST)
    text(c, SW/2, y + 0.12*inch,
         "The entire category of grown architecture design software does not exist.",
         "Helvetica-Bold", 12, GOLD, "center")

    footer_bar(c, "PROBLEM")
    slide_num(c, 3)

def s04_solution(c):
    """LivingWorks — the solution."""
    rect(c, 0, 0, SW, SH, FOREST)
    draw_tree(c, SW/2, 0, 3.5*inch, 90, 8,
              colors.HexColor("#1E3D2C"), 3)

    rect(c, 0, SH - 1.0*inch, SW, 1.0*inch, CANOPY)
    text(c, SW/2, SH - 0.62*inch,
         "THE SOLUTION", "Helvetica-Bold", 12, GOLD, "center")

    text(c, SW/2, SH - 1.65*inch,
         "LivingWorks", "Helvetica-Bold", 52, CREAM, "center")
    text(c, SW/2, SH - 2.15*inch,
         "The SolidWorks of living structures.",
         "Helvetica-Bold", 19, GOLD, "center")

    hline(c, 1.5*inch, SW - 1.5*inch, SH - 2.5*inch, MOSS, 1)

    # Three pillars
    pillars = [
        ("SPEAK", "Describe your structure\nin plain language.\nNo CAD training required.", GOLD),
        ("SIMULATE", "Watch it grow in 3D.\nWeek by week, year by year.\nStructural analysis included.", LICHEN),
        ("GROW", "Receive a complete\ngrowing protocol.\nPlant. Guide. Tend.", GOLD),
    ]
    pw = 3.6*inch
    gap = 0.35*inch
    total = 3 * pw + 2 * gap
    sx = (SW - total) / 2
    py = SH - 2.85*inch

    for i, (title, body, col) in enumerate(pillars):
        bx = sx + i * (pw + gap)
        # Arrow connector
        if i > 0:
            ax = bx - gap
            hline(c, ax - 0.02*inch, bx + 0.02*inch,
                  py - 0.65*inch, GOLD, 1.5)
            text(c, ax + gap/2, py - 0.73*inch,
                 "→", "Helvetica-Bold", 14, GOLD, "center")

        rect(c, bx, py - 1.85*inch, pw, 1.65*inch, BARK)
        # Top accent bar
        rect(c, bx, py - 0.22*inch, pw, 0.22*inch,
             MOSS if i == 1 else BARK)
        hline(c, bx, bx + pw, py - 0.22*inch,
              col if i != 1 else LICHEN, 2.5)
        text(c, bx + pw/2, py - 0.52*inch,
             title, "Helvetica-Bold", 18, col, "center")

        # Body text
        lines = body.split('\n')
        ty = py - 0.9*inch
        for ln in lines:
            text(c, bx + pw/2, ty, ln, "Helvetica", 10.5, CREAM, "center")
            ty -= 0.28*inch

    # Bottom tagline
    text(c, SW/2, 0.55*inch,
         "Not a simulation of nature. Nature itself — grown by your words.",
         "Helvetica-BoldOblique", 12, GOLD, "center")

    footer_bar(c, "SOLUTION")
    slide_num(c, 4)

def s05_how_it_works(c):
    """Product walkthrough."""
    rect(c, 0, 0, SW, SH, WARM)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, FOREST)
    text(c, SW/2, SH - 0.62*inch,
         "HOW LIVINGWORKS WORKS", "Helvetica-Bold", 13, GOLD, "center")

    steps = [
        {
            "num": "01",
            "title": "Natural Language Input",
            "sub": "You speak. LivingWorks listens.",
            "body": [
                '"I want a round doorway arch,',
                'willow, tall enough to walk through,',
                'south-facing slope, temperate climate."',
                "",
                "No CAD. No parameters.",
                "Just your intent — in plain English.",
            ],
            "tag": "LLM Parser Layer",
        },
        {
            "num": "02",
            "title": "GrowGrammar + Simulation",
            "sub": "Your words become a growing grammar.",
            "body": [
                "GrowGrammar translates intent into",
                "environmental gradient fields.",
                "",
                "The 3D engine simulates growth",
                "week by week for up to 10 years.",
                "",
                "Structural analysis runs automatically.",
            ],
            "tag": "Growth Simulation Engine",
        },
        {
            "num": "03",
            "title": "Growing Protocol Output",
            "sub": "Everything you need to plant and grow.",
            "body": [
                "• Georeferenced planting map",
                "• Month-by-month care calendar",
                "• Light / water gradient setup",
                "• Year-by-year 3D growth timeline",
                "• Structural load report",
                "• Strain & supplier list",
            ],
            "tag": "Living Blueprint",
        },
    ]
    cw = (SW - 1.0*inch) / 3
    cx = 0.5*inch
    y_top = SH - 1.35*inch

    for i, s in enumerate(steps):
        bx = cx + i * cw
        # Background card
        rect(c, bx + 0.06*inch, 0.36*inch,
             cw - 0.12*inch, y_top - 0.36*inch, CREAM)
        # Top number bar
        rect(c, bx + 0.06*inch, y_top - 0.52*inch,
             cw - 0.12*inch, 0.52*inch, FOREST)
        text(c, bx + cw/2, y_top - 0.38*inch,
             s["num"], "Helvetica-Bold", 22, GOLD, "center")

        ty = y_top - 0.85*inch
        mtext(c, bx + 0.22*inch, ty, s["title"],
              "Helvetica-Bold", 13, FOREST, cw - 0.44*inch, 18)
        ty -= 0.38*inch
        mtext(c, bx + 0.22*inch, ty, s["sub"],
              "Helvetica-Oblique", 9.5, MOSS, cw - 0.44*inch, 14)
        ty -= 0.35*inch
        hline(c, bx + 0.22*inch, bx + cw - 0.18*inch, ty, LICHEN, 0.6)
        ty -= 0.22*inch
        for line in s["body"]:
            mtext(c, bx + 0.22*inch, ty, line,
                  "Helvetica", 9.5, DKGRAY, cw - 0.44*inch, 14)
            ty -= 0.24*inch

        # Tag at bottom
        rect(c, bx + 0.06*inch, 0.36*inch,
             cw - 0.12*inch, 0.28*inch, BARK)
        text(c, bx + cw/2, 0.46*inch, s["tag"],
             "Helvetica-Bold", 8.5, GOLD, "center")

        # Connector arrow
        if i < 2:
            ax = bx + cw + 0.06*inch
            text(c, ax - 0.04*inch, SH/2 - 0.1*inch,
                 "▶", "Helvetica", 16, GOLD)

    footer_bar(c, "PRODUCT")
    slide_num(c, 5)

def s06_technology(c):
    """GrowGrammar — the technical core."""
    rect(c, 0, 0, SW, SH, FOREST)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, CANOPY)
    text(c, SW/2, SH - 0.62*inch,
         "THE TECHNICAL CORE — GROWGRAMMAR", "Helvetica-Bold", 13, GOLD, "center")

    # Left side — what it is
    lx = 0.5*inch
    lw = 5.5*inch
    ty = SH - 1.45*inch

    text(c, lx, ty, "What is GrowGrammar?", "Helvetica-Bold", 16, CREAM)
    ty -= 0.35*inch
    mtext(c, lx, ty,
          "A formal grammar that encodes how living organisms "
          "respond to their environment — light, water, mechanical "
          "stress, and nutrients — and translates those responses "
          "into structural form.",
          "Helvetica", 11.5, LICHEN, lw, 17)
    ty -= 0.85*inch

    text(c, lx, ty, "Built on 60 years of science.",
         "Helvetica-Bold", 12, GOLD)
    ty -= 0.32*inch
    science = [
        ("L-systems (Lindenmayer 1968)", "Formal grammar for plant growth"),
        ("Pipe model (Shinozaki 1964)", "Diameter growth under mechanical load"),
        ("Mattheck Design in Nature", "Trees grow where stress demands it"),
        ("Biotropism research", "Phototropic + hydrotropic response functions"),
    ]
    for ref, desc in science:
        text(c, lx + 0.1*inch, ty, "◆", "Helvetica", 8, GOLD)
        text(c, lx + 0.28*inch, ty, ref, "Helvetica-Bold", 10, CREAM)
        text(c, lx + 0.28*inch, ty - 0.2*inch, desc, "Helvetica", 9.5, LICHEN)
        ty -= 0.48*inch

    # Right side — the innovation
    rx = 6.5*inch
    rw = 6.3*inch
    ty2 = SH - 1.45*inch

    text(c, rx, ty2, "Our innovation:", "Helvetica-Bold", 16, CREAM)
    ty2 -= 0.35*inch

    innovations = [
        ("Environment-responsive",
         "Growth rules are continuous functions of\nlocal gradient fields — not static parameters."),
        ("Self-grafting model",
         "When branches touch, they fuse.\nNo fasteners. Structural nodes by biology."),
        ("3 structural species",
         "Willow (fast, self-grafting)\nPaulownia (fastest hardwood)\nFicus elastica (Meghalaya bridges)"),
        ("FEM structural verification",
         "Every simulated structure analyzed\nfor load capacity before you plant."),
    ]
    for title, body in innovations:
        rect(c, rx, ty2 - 0.62*inch, rw - 0.1*inch, 0.72*inch, BARK)
        text(c, rx + 0.15*inch, ty2 - 0.1*inch,
             title, "Helvetica-Bold", 11, GOLD)
        lines = body.split('\n')
        by = ty2 - 0.3*inch
        for ln in lines:
            text(c, rx + 0.15*inch, by, ln, "Helvetica", 9.5, CREAM)
            by -= 0.18*inch
        ty2 -= 0.82*inch

    vline(c, 6.2*inch, 0.36*inch, SH - 1.1*inch, MOSS, 0.8)
    footer_bar(c, "TECHNOLOGY")
    slide_num(c, 6)

def s07_market(c):
    """Market opportunity."""
    rect(c, 0, 0, SW, SH, WARM)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, FOREST)
    text(c, SW/2, SH - 0.62*inch,
         "MARKET OPPORTUNITY", "Helvetica-Bold", 13, GOLD, "center")

    # Three market circles
    markets = [
        ("TAM", "$85B", "Sustainable &\nNatural Building\nGlobal Market",
         "10.2% CAGR", FOREST),
        ("SAM", "$14B", "Biophilic Design\nSoftware &\nServices",
         "Architects + developers\nseeking LEED/WELL", BARK),
        ("SOM", "$500M", "Grown Architecture\nDesign Tools\n(Year 5 target)",
         "No competitor.\nWe define the category.", MOSS),
    ]

    radii = [2.35*inch, 1.85*inch, 1.35*inch]
    cxs   = [2.6*inch,  6.67*inch, 10.73*inch]
    cy    = SH/2 - 0.3*inch

    for i, (label, amount, desc, sub, col) in enumerate(markets):
        cx_ = cxs[i]
        r   = radii[i]
        circle(c, cx_, cy, r, col)
        circle(c, cx_, cy, r, colors.transparent,
               GOLD if i == 2 else colors.transparent, 2)

        text(c, cx_, cy + 0.52*inch, label,
             "Helvetica-Bold", 11, GOLD, "center")
        text(c, cx_, cy + 0.2*inch, amount,
             "Helvetica-Bold", 30, CREAM, "center")
        hline(c, cx_ - 0.8*inch, cx_ + 0.8*inch, cy + 0.0*inch, LICHEN, 0.5)
        lines = desc.split('\n')
        dy = cy - 0.25*inch
        for ln in lines:
            text(c, cx_, dy, ln, "Helvetica", 9.5, CREAM, "center")
            dy -= 0.2*inch
        lines2 = sub.split('\n')
        dy -= 0.1*inch
        for ln in lines2:
            text(c, cx_, dy, ln, "Helvetica-Oblique", 8, LGOLD, "center")
            dy -= 0.18*inch

    # Bottom context
    rect(c, 0.4*inch, 0.36*inch, SW - 0.8*inch, 0.36*inch, FOREST)
    text(c, SW/2, 0.50*inch,
         "Living materials sector attracted $200M+ venture investment in 2023 alone.  "
         "No design software serves this market.",
         "Helvetica-Bold", 10, GOLD, "center")

    footer_bar(c, "MARKET")
    slide_num(c, 7)

def s08_business_model(c):
    """Business model."""
    rect(c, 0, 0, SW, SH, FOREST)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, CANOPY)
    text(c, SW/2, SH - 0.62*inch,
         "BUSINESS MODEL", "Helvetica-Bold", 13, GOLD, "center")

    # SaaS tiers
    tiers = [
        {
            "name": "Individual",
            "price": "$99",
            "per": "/ month",
            "target": "Independent architects,\nnatural builders,\nowner-builders",
            "features": [
                "Unlimited simulations",
                "3 species library",
                "Protocol PDF export",
                "Community forum",
            ],
            "highlight": False,
        },
        {
            "name": "Studio",
            "price": "$499",
            "per": "/ month",
            "target": "Architecture studios,\nlandscape firms,\nrestoration orgs",
            "features": [
                "Everything in Individual",
                "10-species library",
                "Team collaboration",
                "API access",
                "Priority support",
            ],
            "highlight": True,
        },
        {
            "name": "Enterprise",
            "price": "$2,999",
            "per": "/ month",
            "target": "Living materials co's,\ndevelopers, government\nrestoration programs",
            "features": [
                "Everything in Studio",
                "Full species library",
                "Custom GrowGrammar",
                "IoT sensor integration",
                "Dedicated support",
            ],
            "highlight": False,
        },
    ]

    tw = 3.5*inch
    gap = 0.25*inch
    total = 3 * tw + 2 * gap
    sx = (SW - total) / 2
    ty = SH - 1.35*inch

    for i, tier in enumerate(tiers):
        bx = sx + i * (tw + gap)
        bg = GOLD if tier["highlight"] else BARK
        fg = FOREST if tier["highlight"] else CREAM
        rect(c, bx, 0.36*inch, tw, ty - 0.36*inch, bg if tier["highlight"] else BARK)

        # Header
        rect(c, bx, ty - 0.55*inch, tw, 0.55*inch,
             GOLD if tier["highlight"] else MOSS)
        text(c, bx + tw/2, ty - 0.33*inch,
             tier["name"].upper(), "Helvetica-Bold", 13,
             FOREST if tier["highlight"] else CREAM, "center")

        # Price
        ty2 = ty - 0.95*inch
        text(c, bx + tw/2, ty2, tier["price"],
             "Helvetica-Bold", 38,
             GOLD if not tier["highlight"] else FOREST, "center")
        text(c, bx + tw/2, ty2 - 0.35*inch, tier["per"],
             "Helvetica", 11,
             LICHEN if not tier["highlight"] else BARK, "center")

        # Target
        hline(c, bx + 0.2*inch, bx + tw - 0.2*inch,
              ty2 - 0.62*inch, MOSS if not tier["highlight"] else BARK, 0.5)
        ty3 = ty2 - 0.82*inch
        for ln in tier["target"].split('\n'):
            text(c, bx + tw/2, ty3, ln, "Helvetica-Oblique", 9,
                 LICHEN if not tier["highlight"] else BARK, "center")
            ty3 -= 0.2*inch

        # Features
        ty3 -= 0.1*inch
        for f in tier["features"]:
            text(c, bx + 0.25*inch, ty3, "✓", "Helvetica-Bold", 9,
                 GOLD if not tier["highlight"] else FOREST)
            text(c, bx + 0.45*inch, ty3, f, "Helvetica", 9,
                 CREAM if not tier["highlight"] else FOREST)
            ty3 -= 0.26*inch

    # Revenue trajectory
    rect(c, 0.35*inch, 0.36*inch, SW - 0.7*inch, 0.28*inch, CANOPY)
    milestones = [
        ("Launch", "$0"), ("Year 1", "$60K ARR"),
        ("Year 2", "$300K ARR"), ("Year 3", "$1.2M ARR"),
        ("Year 5", "$5M ARR"),
    ]
    mx = 0.55*inch
    for label, val in milestones:
        text(c, mx, 0.54*inch, label, "Helvetica-Bold", 7.5, LICHEN)
        text(c, mx, 0.42*inch, val, "Helvetica-Bold", 8, GOLD)
        mx += 2.35*inch

    footer_bar(c, "BUSINESS MODEL")
    slide_num(c, 8)

def s09_why_now(c):
    """Why now — timing."""
    rect(c, 0, 0, SW, SH, WARM)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, FOREST)
    text(c, SW/2, SH - 0.62*inch,
         "WHY NOW", "Helvetica-Bold", 13, GOLD, "center")

    text(c, SW/2, SH - 1.4*inch,
         "Three forces are converging for the first time.",
         "Helvetica-Bold", 16, FOREST, "center")

    forces = [
        {
            "icon": "◉",
            "title": "LLMs make natural\nlanguage design possible",
            "body": "Until 2023, converting free-form human intent "
                    "into precise computational specifications "
                    "required expert intermediaries. LLMs remove "
                    "that barrier entirely. The interface that "
                    "LivingWorks requires now exists.",
            "when": "Available now",
        },
        {
            "icon": "◉",
            "title": "Biophilic design is now\na regulatory requirement",
            "body": "LEED v4.1, WELL Building Standard, and BREEAM "
                    "all now include explicit biophilic design credits. "
                    "Every major developer in the world is actively "
                    "seeking tools to deliver living-integrated architecture. "
                    "The demand is institutional, not aspirational.",
            "when": "Regulatory now",
        },
        {
            "icon": "◉",
            "title": "Living materials have\nproven commercial viability",
            "body": "Ecovative ($60M+), BioMason (acquired by Interface), "
                    "Mogu, and 20+ startups have established that "
                    "bio-based structural materials are real products "
                    "with real customers. None have a design software "
                    "partner. LivingWorks is that partner.",
            "when": "Market validated",
        },
    ]

    fw = (SW - 0.9*inch) / 3
    bx = 0.45*inch
    by = SH - 2.0*inch

    for f in forces:
        rect(c, bx, 0.36*inch, fw - 0.15*inch, by - 0.36*inch, CREAM)
        hline(c, bx, bx + fw - 0.15*inch, by, GOLD, 2.5)
        text(c, bx + (fw - 0.15*inch)/2, by - 0.35*inch,
             f["icon"], "Helvetica-Bold", 22, GOLD, "center")
        ty = by - 0.7*inch
        for ln in f["title"].split('\n'):
            text(c, bx + (fw - 0.15*inch)/2, ty,
                 ln, "Helvetica-Bold", 12, FOREST, "center")
            ty -= 0.24*inch
        hline(c, bx + 0.2*inch, bx + fw - 0.35*inch, ty, LICHEN, 0.5)
        ty -= 0.22*inch
        mtext(c, bx + 0.2*inch, ty, f["body"],
              "Helvetica", 9.5, DKGRAY, fw - 0.55*inch, 15)
        # Tag
        rect(c, bx, 0.36*inch, fw - 0.15*inch, 0.28*inch, BARK)
        text(c, bx + (fw - 0.15*inch)/2, 0.46*inch,
             f["when"], "Helvetica-Bold", 9, GOLD, "center")
        bx += fw

    footer_bar(c, "WHY NOW")
    slide_num(c, 9)

def s10_traction(c):
    """Traction and validation."""
    rect(c, 0, 0, SW, SH, FOREST)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, CANOPY)
    text(c, SW/2, SH - 0.62*inch,
         "TRACTION & VALIDATION", "Helvetica-Bold", 13, GOLD, "center")

    points = [
        {
            "stat": "SBIR",
            "sub": "Phase I",
            "desc": "NIH SBIR Phase I award in process. "
                    "Federal validation of technical feasibility "
                    "and commercial potential.",
            "tag": "Institutional",
        },
        {
            "stat": "86.6%",
            "sub": "coverage",
            "desc": "Preliminary GrowGrammar schema captured "
                    "97 of 112 growth behaviors across 20 "
                    "published grown-structure case studies. "
                    "Exceeds 85% target.",
            "tag": "Technical proof",
        },
        {
            "stat": "78%",
            "sub": "of builders",
            "desc": "Natural builders surveyed at 2024 "
                    "ecological building conference cited "
                    "'lack of design software' as primary "
                    "barrier to grown-structure adoption.",
            "tag": "Market validation",
        },
        {
            "stat": "500+",
            "sub": "years proven",
            "desc": "Living root bridges of Meghalaya — "
                    "the technology works. Humanity has "
                    "5 centuries of proof. What's new "
                    "is the software to design it.",
            "tag": "Scientific premise",
        },
    ]

    tw = (SW - 0.9*inch) / 4
    bx = 0.45*inch
    by = SH - 1.35*inch

    for p in points:
        rect(c, bx, 0.36*inch, tw - 0.15*inch, by - 0.36*inch, BARK)
        hline(c, bx, bx + tw - 0.15*inch, by, GOLD, 2)
        text(c, bx + (tw - 0.15*inch)/2, by - 0.58*inch,
             p["stat"], "Helvetica-Bold", 36, GOLD, "center")
        text(c, bx + (tw - 0.15*inch)/2, by - 0.88*inch,
             p["sub"], "Helvetica", 11, LICHEN, "center")
        hline(c, bx + 0.15*inch, bx + tw - 0.3*inch,
              by - 1.05*inch, MOSS, 0.5)
        mtext(c, bx + 0.18*inch, by - 1.28*inch, p["desc"],
              "Helvetica", 9.5, CREAM, tw - 0.48*inch, 15)
        rect(c, bx, 0.36*inch, tw - 0.15*inch, 0.28*inch, MOSS)
        text(c, bx + (tw - 0.15*inch)/2, 0.46*inch,
             p["tag"], "Helvetica-Bold", 8.5, CREAM, "center")
        bx += tw

    footer_bar(c, "TRACTION")
    slide_num(c, 10)

def s11_competition(c):
    """Competition — the empty quadrant."""
    rect(c, 0, 0, SW, SH, WARM)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, FOREST)
    text(c, SW/2, SH - 0.62*inch,
         "COMPETITIVE LANDSCAPE", "Helvetica-Bold", 13, GOLD, "center")

    # Positioning map
    mx, my = 0.6*inch, 0.5*inch
    mw = 6.8*inch
    mh = SH - 1.7*inch

    rect(c, mx, my, mw, mh, colors.HexColor("#EDE8DF"))
    # Axes
    vline(c, mx + mw/2, my, my + mh, BARK, 1)
    hline(c, mx, mx + mw, my + mh/2, BARK, 1)
    # Labels
    text(c, mx + mw/2, my + mh + 0.1*inch,
         "LIVING MATERIAL", "Helvetica-Bold", 8.5, BARK, "center")
    text(c, mx + mw/2, my - 0.22*inch,
         "DEAD MATERIAL", "Helvetica-Bold", 8.5, BARK, "center")
    text(c, mx - 0.55*inch, my + mh/2,
         "DESIGN", "Helvetica-Bold", 8, BARK, "center")
    text(c, mx - 0.55*inch, my + mh/2 - 0.2*inch,
         "TOOL", "Helvetica-Bold", 8, BARK, "center")
    text(c, mx + mw + 0.05*inch, my + mh/2,
         "SIMULATION", "Helvetica-Bold", 7.5, BARK)
    text(c, mx + mw + 0.05*inch, my + mh/2 - 0.2*inch,
         "ONLY", "Helvetica-Bold", 7.5, BARK)

    # Competitors — dead material / design tool
    competitors = [
        (0.15, 0.15, "AutoCAD / Revit", DKGRAY, False),
        (0.25, 0.25, "SolidWorks", DKGRAY, False),
        (0.35, 0.10, "Grasshopper", DKGRAY, False),
        (0.10, 0.30, "SketchUp", DKGRAY, False),
        (0.60, 0.30, "L-Studio\n(academic)", EARTH, False),
        (0.45, 0.20, "Vectorworks\nLandmark", DKGRAY, False),
    ]
    for fx, fy, name, col, hl in competitors:
        px = mx + fx * mw
        py = my + fy * mh
        circle(c, px, py, 0.13*inch, col)
        lines = name.split('\n')
        for j, ln in enumerate(lines):
            text(c, px + 0.16*inch, py + 0.04*inch - j*0.15*inch,
                 ln, "Helvetica", 7.5, col)

    # LivingWorks — living material / design tool + simulation
    lx_ = mx + 0.78 * mw
    ly_ = my + 0.78 * mh
    circle(c, lx_, ly_, 0.22*inch, GOLD)
    text(c, lx_, ly_ + 0.28*inch,
         "LivingWorks", "Helvetica-Bold", 10, FOREST)
    # Highlight empty quadrant
    rect(c, mx + mw/2 + 0.01*inch, my + mh/2 + 0.01*inch,
         mw/2 - 0.01*inch, mh/2 - 0.01*inch,
         colors.HexColor("#E8F4EC"))
    text(c, mx + 0.75*mw, my + 0.9*mh,
         "EMPTY QUADRANT", "Helvetica-Bold", 9, MOSS, "center")
    text(c, mx + 0.75*mw, my + 0.86*mh,
         "We own it.", "Helvetica-Bold", 9, BARK, "center")

    # Right panel — advantages
    rx = mx + mw + 0.55*inch
    rw = SW - rx - 0.4*inch
    text(c, rx, SH - 1.45*inch,
         "Our Advantage:", "Helvetica-Bold", 14, FOREST)
    advs = [
        ("No direct competitor", "The category doesn't exist."),
        ("First-mover + IP", "Provisional patent on GrowGrammar."),
        ("Network effect", "More users → more species data\n→ better simulations."),
        ("SBIR credibility", "Federal scientific validation."),
        ("Language moat", "GrowGrammar as open standard\nbuilds ecosystem around us."),
    ]
    ay = SH - 1.95*inch
    for title, desc in advs:
        text(c, rx, ay, "◆ " + title, "Helvetica-Bold", 10, BARK)
        ay -= 0.22*inch
        for ln in desc.split('\n'):
            text(c, rx + 0.15*inch, ay, ln, "Helvetica", 9, DKGRAY)
            ay -= 0.18*inch
        ay -= 0.1*inch

    footer_bar(c, "COMPETITION")
    slide_num(c, 11)

def s12_team(c):
    """Team slide."""
    rect(c, 0, 0, SW, SH, FOREST)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, CANOPY)
    text(c, SW/2, SH - 0.62*inch,
         "TEAM", "Helvetica-Bold", 13, GOLD, "center")

    # Founder
    rect(c, 0.45*inch, SH - 4.4*inch, 5.5*inch, 3.1*inch, BARK)
    hline(c, 0.45*inch, 5.95*inch, SH - 1.35*inch, GOLD, 2.5)

    circle(c, 1.7*inch, SH - 2.5*inch, 0.65*inch, MOSS)
    text(c, 1.7*inch, SH - 2.42*inch, "SC",
         "Helvetica-Bold", 24, CREAM, "center")

    text(c, 2.6*inch, SH - 1.65*inch,
         "Sage Clokey", "Helvetica-Bold", 18, CREAM)
    text(c, 2.6*inch, SH - 1.95*inch,
         "Founder & CEO", "Helvetica", 11, GOLD)
    text(c, 2.6*inch, SH - 2.22*inch,
         "Spiral Steward, Inc.", "Helvetica", 10, LICHEN)

    skills = [
        "B.S. Bioinformatics & Systems Design",
        "Computational biology · Machine learning",
        "Ecological systems design · Philosophy of life",
        "Developed GrowGrammar framework",
        "Author: The Spiral Steward, Bioinformatics as Stewardship",
    ]
    sy = SH - 2.65*inch
    for sk in skills:
        text(c, 0.7*inch, sy, "◆", "Helvetica", 8, GOLD)
        text(c, 0.9*inch, sy, sk, "Helvetica", 9.5, CREAM)
        sy -= 0.26*inch

    # What we're building
    rect(c, 6.2*inch, SH - 4.4*inch, 6.7*inch, 3.1*inch, BARK)
    hline(c, 6.2*inch, 12.9*inch, SH - 1.35*inch, GOLD, 2.5)
    text(c, 9.55*inch, SH - 1.65*inch,
         "We are hiring:", "Helvetica-Bold", 16, CREAM, "center")
    hires = [
        ("Computational Botanist", "Plant biology + Python simulation.\nL-systems, biomechanics, growth data."),
        ("Frontend / 3D Engineer", "React + Three.js + WebGL.\nBuild the tool people will grow with."),
        ("Advisor — Structural Plant Biology", "Academic partner for GrowGrammar\nvalidation (unfunded, equity)."),
    ]
    hy = SH - 2.15*inch
    for role, desc in hires:
        text(c, 6.5*inch, hy, "◆ " + role, "Helvetica-Bold", 11, GOLD)
        hy -= 0.24*inch
        for ln in desc.split('\n'):
            text(c, 6.7*inch, hy, ln, "Helvetica", 9.5, LICHEN)
            hy -= 0.2*inch
        hy -= 0.12*inch

    # Vision statement bottom
    rect(c, 0.45*inch, 0.36*inch, SW - 0.9*inch, 0.56*inch, CANOPY)
    text(c, SW/2, 0.64*inch,
         '"We are not building software for architects. We are building the tool',
         "Helvetica-BoldOblique", 10, CREAM, "center")
    text(c, SW/2, 0.46*inch,
         'that lets humanity build with nature again — by the spoken word."  — Sage Clokey',
         "Helvetica-BoldOblique", 10, GOLD, "center")

    footer_bar(c, "TEAM")
    slide_num(c, 12)

def s13_ask(c):
    """The ask — seed round."""
    rect(c, 0, 0, SW, SH, WARM)
    rect(c, 0, SH - 1.05*inch, SW, 1.05*inch, FOREST)
    text(c, SW/2, SH - 0.62*inch,
         "THE ASK", "Helvetica-Bold", 13, GOLD, "center")

    # Amount
    rect(c, 0.45*inch, SH - 2.45*inch, 5.5*inch, 1.5*inch, FOREST)
    text(c, 3.2*inch, SH - 1.55*inch,
         "Raising", "Helvetica", 14, LICHEN, "center")
    text(c, 3.2*inch, SH - 2.05*inch,
         "$750,000", "Helvetica-Bold", 42, GOLD, "center")
    text(c, 3.2*inch, SH - 2.35*inch,
         "Seed Round", "Helvetica", 12, CREAM, "center")

    # Use of funds
    text(c, 0.55*inch, SH - 2.7*inch,
         "Use of Funds:", "Helvetica-Bold", 12, FOREST)
    uses = [
        ("40%  $300K", "Engineering — simulation engine + GrowGrammar validation"),
        ("20%  $150K", "Sales & marketing — early customer acquisition"),
        ("15%  $112K", "Design & UX — interface polish + usability"),
        ("15%  $112K", "Operations — cloud, legal, admin"),
        ("10%  $76K",  "IP — provisional patent, freedom to operate"),
    ]
    uy = SH - 3.05*inch
    for pct, desc in uses:
        text(c, 0.65*inch, uy, pct, "Helvetica-Bold", 10, BARK)
        text(c, 2.55*inch, uy, desc, "Helvetica", 10, DKGRAY)
        uy -= 0.3*inch

    # Milestones
    rect(c, 6.2*inch, SH - 2.45*inch, 6.7*inch, 1.5*inch, FOREST)
    text(c, 9.55*inch, SH - 1.6*inch,
         "Milestones", "Helvetica-Bold", 14, GOLD, "center")
    text(c, 9.55*inch, SH - 1.95*inch,
         "with $750K funding", "Helvetica", 10, LICHEN, "center")
    text(c, 9.55*inch, SH - 2.25*inch,
         "(SBIR adds $300K on top)",
         "Helvetica-Oblique", 9, LGOLD, "center")

    milestones = [
        ("Month 3",  "GrowGrammar validated, 3 species"),
        ("Month 6",  "Simulation engine MVP, FEM integrated"),
        ("Month 9",  "LivingWorks alpha, usability study"),
        ("Month 12", "Beta launch, 100 users, SBIR Phase II app"),
        ("Month 18", "$100K ARR, Series A process begins"),
        ("Month 24", "$500K ARR, 1,000 active users"),
    ]
    my_ = SH - 2.85*inch
    for when, what in milestones:
        rect(c, 6.3*inch, my_ - 0.04*inch, 1.35*inch, 0.25*inch, BARK)
        text(c, 6.37*inch, my_ + 0.05*inch,
             when, "Helvetica-Bold", 8.5, GOLD)
        text(c, 7.75*inch, my_ + 0.05*inch,
             what, "Helvetica", 9.5, DKGRAY)
        my_ -= 0.32*inch

    vline(c, 6.0*inch, 0.36*inch, SH - 1.1*inch, LICHEN, 0.5)
    footer_bar(c, "THE ASK  ·  $750K SEED ROUND")
    slide_num(c, 13)

def s14_vision(c):
    """Closing vision slide."""
    rect(c, 0, 0, SW, SH, FOREST)
    # Deep tree silhouette background
    draw_tree(c, SW*0.15, 0, 3.8*inch, 90, 9,
              colors.HexColor("#1A3526"), 4)
    draw_tree(c, SW*0.5, 0, 4.2*inch, 90, 9,
              colors.HexColor("#183022"), 4)
    draw_tree(c, SW*0.85, 0, 3.5*inch, 90, 8,
              colors.HexColor("#1A3526"), 3.5)

    # Gold arc at top
    c.setStrokeColor(GOLD); c.setLineWidth(2)
    c.arc(SW/2 - 4*inch, SH - 2.5*inch, SW/2 + 4*inch,
          SH + 3*inch, 200, 140)

    # Spiral
    draw_spiral(c, SW/2, SH/2 + 0.3*inch, 1.4*inch,
                colors.HexColor("#2D5A3D"), lw=1.5, turns=3)

    # The Shire quote
    text(c, SW/2, SH - 1.1*inch,
         "The Shire is not fantasy.", "Helvetica-Bold", 22, GOLD, "center")
    text(c, SW/2, SH - 1.55*inch,
         "It is memory. And it is buildable.",
         "Helvetica", 17, CREAM, "center")

    hline(c, 2.0*inch, SW - 2.0*inch, SH - 1.9*inch, MOSS, 0.8)

    lines = [
        "Round doorways grown from living willow.",
        "Vaulted ceilings of grafted Paulownia.",
        "Root bridges that strengthen for centuries.",
        "Homes that feel like forests because they are.",
    ]
    ly = SH - 2.35*inch
    for ln in lines:
        text(c, SW/2, ly, ln, "Helvetica", 13, LICHEN, "center")
        ly -= 0.34*inch

    hline(c, 2.0*inch, SW - 2.0*inch, ly - 0.05*inch, MOSS, 0.8)

    text(c, SW/2, ly - 0.42*inch,
         "LivingWorks is the software that makes this possible.",
         "Helvetica-Bold", 15, CREAM, "center")
    text(c, SW/2, ly - 0.78*inch,
         "Design by word. Built by life.",
         "Helvetica-Bold", 18, GOLD, "center")

    # Contact
    rect(c, 0, 0, SW, 0.55*inch, CANOPY)
    text(c, SW/2, 0.32*inch,
         "sage@spiralsteward.com  ·  spiralsteward.com  ·  Seed Round 2026",
         "Helvetica", 9.5, LICHEN, "center")
    text(c, SW/2, 0.14*inch,
         "Spiral Steward, Inc.  ·  LivingWorks",
         "Helvetica-Bold", 9, GOLD, "center")
    slide_num(c, 14)

# ─────────────────────────────────────────────────────────────────
# BUILD
# ─────────────────────────────────────────────────────────────────
def build():
    c = pdfcanvas.Canvas(OUT, pagesize=(SW, SH))
    slides = [
        (s01_cover,            "Cover"),
        (s02_problem_emotional,"Problem — World We Lost"),
        (s03_problem_technical,"Problem — No Software"),
        (s04_solution,         "Solution"),
        (s05_how_it_works,     "How It Works"),
        (s06_technology,       "Technology"),
        (s07_market,           "Market"),
        (s08_business_model,   "Business Model"),
        (s09_why_now,          "Why Now"),
        (s10_traction,         "Traction"),
        (s11_competition,      "Competition"),
        (s12_team,             "Team"),
        (s13_ask,              "The Ask"),
        (s14_vision,           "Vision"),
    ]
    for fn, label in slides:
        fn(c)
        c.showPage()
        print(f"  ✓  {label}")

    c.save()
    import os
    size = os.path.getsize(OUT) / 1024
    print(f"\nPitch deck → {OUT}  ({size:.0f} KB, {len(slides)} slides)")

if __name__ == "__main__":
    print("Building LivingWorks Pitch Deck...")
    build()
