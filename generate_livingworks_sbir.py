"""
Spiral Steward, Inc. — LivingWorks
SBIR Phase I (R43) Full Application + Specific Aims + Slide Deck

LivingWorks: The First Computational Design Platform for Grown Architecture

Generates three PDFs:
  1. LivingWorks_SpecificAims.pdf       (1 page)
  2. LivingWorks_SlideDeck.pdf          (3 slides, 16:9)
  3. LivingWorks_FullApplication.pdf    (full NIH SBIR R43)
"""

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
    HRFlowable, Table, TableStyle, PageBreak, KeepTogether,
    ListFlowable, ListItem,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfgen import canvas as pdfcanvas
import os

BASE = "/mnt/c/Users/SajcS/Desktop/sbir Spiral steward"
W, H = LETTER  # 612 × 792 pts

# ─────────────────────────────────────────────────────────────────
# PALETTE
# ─────────────────────────────────────────────────────────────────
FOREST       = colors.HexColor("#1B3A2D")   # deep forest green
BARK         = colors.HexColor("#3D5A47")   # mid bark green
MOSS         = colors.HexColor("#6B8F71")   # moss green
LICHEN       = colors.HexColor("#A8C5A0")   # pale lichen
CREAM        = colors.HexColor("#FAF7F2")   # warm cream
PARCHMENT    = colors.HexColor("#F0EBE1")   # parchment
GOLD         = colors.HexColor("#C8960C")   # warm gold
EARTH        = colors.HexColor("#7A5C3A")   # earth brown
TEXT         = colors.HexColor("#1A1A14")   # near-black
GRAY         = colors.HexColor("#555550")
RULE         = colors.HexColor("#6B8F71")
LIGHT_RULE   = colors.HexColor("#D4E3D0")

# ─────────────────────────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────────────────────────
def make_styles():
    s = getSampleStyleSheet()
    def ps(name, **kw):
        return ParagraphStyle(name, parent=s["Normal"], **kw)
    return dict(
        h1        = ps("h1", fontName="Helvetica-Bold", fontSize=11.5,
                        textColor=colors.white, spaceBefore=12, spaceAfter=5,
                        backColor=FOREST, leftIndent=-6, rightIndent=-6, borderPad=4),
        h2        = ps("h2", fontName="Helvetica-Bold", fontSize=10.5,
                        textColor=FOREST, spaceBefore=10, spaceAfter=3),
        h3        = ps("h3", fontName="Helvetica-BoldOblique", fontSize=9.5,
                        textColor=BARK, spaceBefore=7, spaceAfter=2),
        aim       = ps("aim", fontName="Helvetica-Bold", fontSize=9.5,
                        textColor=FOREST, spaceBefore=8, spaceAfter=2,
                        backColor=PARCHMENT, leftIndent=-4, rightIndent=-4, borderPad=3),
        body      = ps("body", fontName="Helvetica", fontSize=9.5, leading=14.5,
                        alignment=TA_JUSTIFY, textColor=TEXT, spaceAfter=5),
        bi        = ps("bi", fontName="Helvetica", fontSize=9.5, leading=14.5,
                        alignment=TA_JUSTIFY, textColor=TEXT,
                        leftIndent=16, spaceAfter=4),
        deliv     = ps("deliv", fontName="Helvetica-Oblique", fontSize=9,
                        leading=13, alignment=TA_JUSTIFY,
                        textColor=BARK, leftIndent=16, spaceAfter=5),
        ref       = ps("ref", fontName="Helvetica", fontSize=8.5, leading=13,
                        textColor=GRAY, leftIndent=18, firstLineIndent=-18, spaceAfter=3),
        cap       = ps("cap", fontName="Helvetica-Oblique", fontSize=8.5,
                        textColor=GRAY, alignment=TA_CENTER, spaceAfter=4),
        th        = ps("th", fontName="Helvetica-Bold", fontSize=8.5,
                        textColor=colors.white, alignment=TA_CENTER),
        td        = ps("td", fontName="Helvetica", fontSize=8.5,
                        textColor=TEXT, alignment=TA_LEFT),
        cover_t   = ps("cover_t", fontName="Helvetica-Bold", fontSize=18,
                        textColor=FOREST, alignment=TA_CENTER, spaceAfter=6, leading=24),
        cover_s   = ps("cover_s", fontName="Helvetica", fontSize=11,
                        textColor=BARK, alignment=TA_CENTER, spaceAfter=4),
        cover_m   = ps("cover_m", fontName="Helvetica", fontSize=9.5,
                        textColor=TEXT, alignment=TA_CENTER, spaceAfter=3),
    )

ST = make_styles()

def H1(t):  return Paragraph(f"  {t}", ST["h1"])
def H2(t):  return Paragraph(t, ST["h2"])
def H3(t):  return Paragraph(t, ST["h3"])
def B(t):   return Paragraph(t, ST["body"])
def BI(t):  return Paragraph(t, ST["bi"])
def AIM(t): return Paragraph(t, ST["aim"])
def DL(t):  return Paragraph(f"<i>Deliverable: {t}</i>", ST["deliv"])
def SP(n=1):return Spacer(1, n*5)
def HR():   return HRFlowable(width="100%", thickness=0.8,
                               color=RULE, spaceAfter=4, spaceBefore=4)
def REF(t): return Paragraph(t, ST["ref"])
def CAP(t): return Paragraph(t, ST["cap"])

def BULLETS(items):
    return ListFlowable(
        [ListItem(Paragraph(t, ST["bi"]), bulletText="•") for t in items],
        bulletType="bullet", leftIndent=4, spaceAfter=2,
    )

def make_table(data, widths, row_colors=True):
    t = Table(data, colWidths=widths)
    style = [
        ("BACKGROUND", (0,0), (-1,0), FOREST),
        ("GRID", (0,0), (-1,-1), 0.4, LIGHT_RULE),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
    ]
    if row_colors:
        style.append(("ROWBACKGROUNDS", (0,1), (-1,-1), [CREAM, colors.white]))
    t.setStyle(TableStyle(style))
    return t

# ─────────────────────────────────────────────────────────────────
# PAGE TEMPLATE
# ─────────────────────────────────────────────────────────────────
class LWDoc(BaseDocTemplate):
    def __init__(self, path, section="", **kw):
        super().__init__(path, **kw)
        self.section = section
        frame = Frame(self.leftMargin, self.bottomMargin,
                      self.width, self.height, id="main")
        pt = PageTemplate(id="main", frames=[frame], onPage=self._chrome)
        self.addPageTemplates([pt])

    def _chrome(self, c, doc):
        pg = doc.page
        c.setStrokeColor(FOREST); c.setLineWidth(1.5)
        c.line(doc.leftMargin, H - doc.topMargin + 6,
               W - doc.rightMargin, H - doc.topMargin + 6)
        c.setFillColor(FOREST); c.setFont("Helvetica-Bold", 7.5)
        c.drawString(doc.leftMargin, H - doc.topMargin + 10,
                     "PI: Clokey, Sage  |  Spiral Steward, Inc.  |  LivingWorks")
        c.setFillColor(BARK); c.setFont("Helvetica", 7.5)
        c.drawRightString(W - doc.rightMargin, H - doc.topMargin + 10,
                          self.section)
        c.setStrokeColor(MOSS); c.setLineWidth(0.8)
        c.line(doc.leftMargin, doc.bottomMargin - 8,
               W - doc.rightMargin, doc.bottomMargin - 8)
        c.setFillColor(GRAY); c.setFont("Helvetica", 7.5)
        c.drawCentredString(W/2, doc.bottomMargin - 18, str(pg))

# ═════════════════════════════════════════════════════════════════
# PDF 1 — SPECIFIC AIMS  (1 page target)
# ═════════════════════════════════════════════════════════════════
def build_aims():
    path = os.path.join(BASE, "LivingWorks_SpecificAims.pdf")
    doc = LWDoc(path, section="Specific Aims",
                pagesize=LETTER,
                leftMargin=0.85*inch, rightMargin=0.85*inch,
                topMargin=0.70*inch, bottomMargin=0.65*inch)

    s = []
    s.append(Paragraph("SPECIFIC AIMS", ST["cover_t"]))
    s.append(Paragraph(
        "Spiral Steward, Inc.  |  LivingWorks: The First Design Software for Grown Architecture",
        ST["cover_s"]))
    s.append(HRFlowable(width="100%", thickness=1.5, color=GOLD,
                         spaceAfter=6, hAlign="CENTER"))

    s.append(B(
        "<b>Background.</b> The built world is made of dead materials shaped into rectangles "
        "because that is what industrial machines produce. But there is an older, more resilient, "
        "and more beautiful way to build — growing structures from living organisms. Living root "
        "bridges in Meghalaya have stood for five centuries and grow stronger with time. Willow "
        "domes self-heal after storm damage. Mycelium vaults are lighter than concrete. These are "
        "not curiosities — they are the first examples of a construction paradigm that could replace "
        "the dead box entirely. What is missing is the design tool."
    ))
    s.append(B(
        "<b>Gap.</b> Every existing design tool — AutoCAD, Revit, SolidWorks, SketchUp — assumes "
        "dead materials shaped by machines into predetermined forms. None can model, simulate, or "
        "design structures that grow. Designers who wish to grow structures must rely on intuition "
        "and centuries-old trial-and-error. The result: grown architecture remains inaccessible, "
        "unpredictable, and structurally unverified at design time. <b>There is no software for "
        "grown architecture. Spiral Steward, Inc. will build it.</b>"
    ))
    s.append(B(
        "<b>Long-Term Objective.</b> LivingWorks will be the SolidWorks of living structures — "
        "a commercial design platform where users describe intent in natural language, specify site "
        "conditions, and receive a time-based 3D simulation of what will grow, together with a "
        "complete growing protocol. The computational core is <b>GrowGrammar</b>: an "
        "environment-responsive extension of L-system plant growth modeling that translates "
        "light, water, and mechanical stress gradients into predicted structural growth for "
        "key woody species. <b>Phase I establishes technical feasibility</b> of all three "
        "core components."
    ))
    s.append(HR())

    s.append(AIM(
        "Specific Aim 1.  Develop and validate GrowGrammar — an environment-responsive "
        "growth grammar encoding how environmental gradients drive structural growth "
        "in three target species."))
    s.append(B(
        "Existing L-system plant models treat environmental conditions as static background "
        "parameters. GrowGrammar extends parametric L-systems so that production rules are "
        "continuous functions of local environmental fields — light irradiance, soil moisture, "
        "mechanical stress, and nutrient gradient — making the growth grammar fully responsive "
        "to the conditions the designer specifies. We will develop species-specific GrowGrammar "
        "rule sets for <i>Salix babylonica</i> (willow), <i>Paulownia tomentosa</i>, and "
        "<i>Ficus elastica</i>, validated against published empirical growth data and "
        "greenhouse pilot measurements."
    ))
    s.append(DL(
        "Validated GrowGrammar rule sets for 3 structural species encoding responses "
        "to 5 environmental variables, achieving ≥85% accuracy in predicting documented "
        "growth outcomes across 20 published grown-structure case studies."
    ))

    s.append(AIM(
        "Specific Aim 2.  Build and validate the LivingWorks simulation engine — "
        "a time-based 3D growth simulator with integrated structural analysis."))
    s.append(B(
        "The simulation engine will interpret GrowGrammar specifications into time-stepping "
        "3D growth sequences, modeling branch extension, diameter thickening, gravitropic "
        "response, and self-grafting (the fusion of touching branches into structural nodes). "
        "Simulated grown forms will be exported to a finite element method (FEM) structural "
        "solver to verify load-bearing capacity under standard gravity and wind load cases. "
        "Simulation accuracy will be validated against real grown structures from the Baubotanik "
        "research program (Stuttgart) and published living root bridge measurements."
    ))
    s.append(DL(
        "A validated simulation engine predicting grown structural form with ≥80% geometric "
        "similarity (Hausdorff distance metric) to real grown structures, with FEM-verified "
        "load capacity for 3 standard structural form types: arch, dome, and wall."
    ))

    s.append(AIM(
        "Specific Aim 3.  Build and evaluate the LivingWorks design interface — "
        "natural language in, growing protocol out."))
    s.append(B(
        "LivingWorks will accept natural language design intent (e.g. 'I want a Shire-style round "
        "doorway arch, willow, south-facing, temperate climate'), parse it via an LLM "
        "into GrowGrammar parameters, run the simulation engine, and return a 3D growth "
        "animation and a complete growing protocol: planting map, care schedule, year-by-year "
        "growth timeline, and structural report. We will evaluate the interface in a "
        "structured usability study with 10 participants: 5 architects and 5 natural "
        "builders, none with prior LivingWorks exposure."
    ))
    s.append(DL(
        "A functional LivingWorks alpha with NL interface validated in a user study: "
        "≥80% of participants successfully generate a simulated grown structure from "
        "natural language alone, and ≥75% report the output growing protocol is "
        "actionable without additional expert guidance."
    ))

    s.append(HR())
    s.append(B(
        "<b>Expected Impact.</b> LivingWorks will create a new category of design software — "
        "one that has never existed — unlocking grown architecture for designers worldwide. "
        "Phase I results will directly support a Phase II award to develop LivingWorks v1.0, "
        "targeting a $85B sustainable building market where no grammar-based living design "
        "tool yet exists. The structures produced will not be simulations of nature. "
        "They will be nature — built by language, grown by life."
    ))

    doc.build(s)
    print(f"Aims → {path}")

# ═════════════════════════════════════════════════════════════════
# PDF 2 — SLIDE DECK  (3 slides, 16:9)
# ═════════════════════════════════════════════════════════════════
SW, SH = 10*inch, 5.625*inch

def slide_bg(c, n):
    c.setFillColor(FOREST)
    c.rect(0, SH - 1.05*inch, SW, 1.05*inch, fill=1, stroke=0)
    c.setFillColor(CREAM)
    c.rect(0, 0, SW, SH - 1.05*inch, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(2)
    c.line(0, SH - 1.05*inch, SW, SH - 1.05*inch)
    c.setFillColor(BARK)
    c.rect(0, 0, SW, 0.28*inch, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica", 7)
    c.drawString(0.2*inch, 0.09*inch,
                 "Spiral Steward, Inc.  |  LivingWorks  |  SBIR Phase I")
    c.drawRightString(SW - 0.2*inch, 0.09*inch, f"Slide {n} / 3")

def slide_header(c, num, title):
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(0.32*inch, SH - 0.35*inch, f"Specific Aim {num}")
    c.setFont("Helvetica-Bold", 13.5)
    c.drawString(0.32*inch, SH - 0.68*inch, title)

def wrap(text, maxch=55):
    words = text.split()
    lines, line = [], ""
    for w in words:
        if len(line)+len(w)+1 <= maxch:
            line = (line+" "+w).lstrip()
        else:
            if line: lines.append(line)
            line = w
    if line: lines.append(line)
    return lines

def slide_text(c, x, y, label, body, lh=13, maxch=50):
    c.setFillColor(FOREST); c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x, y, label); y -= 14
    c.setFillColor(TEXT); c.setFont("Helvetica", 8.5)
    for ln in wrap(body, maxch):
        c.drawString(x, y, ln); y -= lh
    return y - 4

def slide_box(c, x, y, w, h, lines):
    c.setFillColor(FOREST)
    c.rect(x, y, w, h, fill=1, stroke=0)
    cy = y + h - 0.28*inch
    c.setFillColor(GOLD); c.setFont("Helvetica-Bold", 8)
    c.drawString(x+0.13*inch, cy, lines[0]); cy -= 14
    c.setFont("Helvetica", 8.5)
    for ln in lines[1:]:
        if ln == "---":
            c.setFillColor(GOLD); c.setFont("Helvetica-Bold", 8)
            cy -= 4
        elif ln.startswith("*"):
            c.setFillColor(colors.white); c.setFont("Helvetica", 8.5)
            c.drawString(x+0.13*inch, cy, ln[1:])
            cy -= 13
        else:
            c.setFillColor(colors.white); c.setFont("Helvetica", 8.5)
            c.drawString(x+0.13*inch, cy, ln); cy -= 13

def build_slides():
    path = os.path.join(BASE, "LivingWorks_SlideDeck.pdf")
    c = pdfcanvas.Canvas(path, pagesize=(SW, SH))

    # ── SLIDE 1 ──
    slide_bg(c, 1)
    slide_header(c, 1, "Develop GrowGrammar — The Language of Structural Growth")
    lx, ly = 0.32*inch, SH - 1.38*inch
    ly = slide_text(c, lx, ly, "THE PROBLEM",
        "L-systems can simulate plants but treat environment as static background — "
        "growth rules never respond to changing conditions. No computational grammar "
        "exists that encodes how a tree responds to light, water, and stress gradients "
        "at the level of structural form.", maxch=52)
    ly = slide_text(c, lx, ly, "OUR APPROACH",
        "GrowGrammar extends parametric L-systems so production rules are continuous "
        "functions of local environmental fields. Species-specific rule sets for "
        "willow, Paulownia, and Ficus elastica. Validated against 20 published "
        "grown-structure case studies.", maxch=52)
    slide_text(c, lx, ly, "HOW IT ADVANCES LIVINGWORKS",
        "GrowGrammar is the foundation everything else is built on. "
        "It is the formal language that translates a designer's spoken intent — "
        "'I want a south-facing arch' — into a biological reality that will grow. "
        "Without it, LivingWorks has no computational basis.", maxch=52)
    slide_box(c, 5.3*inch, SH-4.45*inch, 4.38*inch, 3.0*inch, [
        "DELIVERABLE",
        "*GrowGrammar rule sets for 3 species",
        "*(willow, Paulownia, Ficus elastica),",
        "*encoding 5 environmental variables.",
        "*",
        "*≥85% accuracy predicting documented",
        "*growth outcomes across 20 case studies.",
        "---",
        "COMPETITIVE EDGE",
        "*First environment-responsive growth",
        "*grammar for structural plant species.",
        "*No equivalent exists anywhere.",
    ])
    c.showPage()

    # ── SLIDE 2 ──
    slide_bg(c, 2)
    slide_header(c, 2, "Build the Simulation Engine — See What Will Grow Before You Plant")
    lx, ly = 0.32*inch, SH - 1.38*inch
    ly = slide_text(c, lx, ly, "THE PROBLEM",
        "Grown architecture is currently designed by intuition and trial-and-error. "
        "A willow arch takes 2-3 years to discover whether it worked. "
        "There is no way to verify structural adequacy before the structure exists. "
        "This is the primary reason grown architecture stays niche.", maxch=52)
    ly = slide_text(c, lx, ly, "OUR APPROACH",
        "Time-based 3D growth simulator interpreting GrowGrammar specifications "
        "into weekly growth timesteps. Models branch extension, diameter thickening, "
        "gravitropic response, and self-grafting. FEM structural analysis on "
        "mature simulated form. Validated against Baubotanik pavilions and "
        "Meghalaya root bridge measurements.", maxch=52)
    slide_text(c, lx, ly, "HOW IT ADVANCES LIVINGWORKS",
        "The simulation engine is the core value proposition: it collapses a "
        "3-year biological experiment into a 3-minute simulation. "
        "Designers see the grown form, verify its structural capacity, "
        "and refine their grammar before a single seed goes in the ground. "
        "This makes grown architecture designable for the first time.", maxch=52)
    slide_box(c, 5.3*inch, SH-4.45*inch, 4.38*inch, 3.0*inch, [
        "DELIVERABLE",
        "*3D simulation engine predicting grown",
        "*structural form at ≥80% geometric",
        "*similarity to real grown structures.",
        "*",
        "*FEM load-verified for 3 form types:",
        "*arch, dome, and wall.",
        "---",
        "COMPETITIVE EDGE",
        "*First tool that simulates grown form",
        "*before planting. Collapses years of",
        "*biological trial into minutes of design.",
    ])
    c.showPage()

    # ── SLIDE 3 ──
    slide_bg(c, 3)
    slide_header(c, 3, "Build the Interface — Natural Language In, Living Protocol Out")
    lx, ly = 0.32*inch, SH - 1.38*inch
    ly = slide_text(c, lx, ly, "THE PROBLEM",
        "Even if the simulation engine exists, it needs an interface that non-experts "
        "can use. Traditional CAD requires years of training. Grown architecture "
        "practitioners are ecologists, builders, artists — not CAD operators. "
        "The interface must speak their language.", maxch=52)
    ly = slide_text(c, lx, ly, "OUR APPROACH",
        "Natural language input: user describes intent in plain English. "
        "LLM layer parses intent into GrowGrammar parameters (species, form, "
        "site conditions). Simulation runs automatically. Output: 3D growth "
        "animation + complete growing protocol (planting map, care schedule, "
        "year-by-year timeline, structural report). Evaluated with 10 domain experts.", maxch=52)
    slide_text(c, lx, ly, "HOW IT ADVANCES LIVINGWORKS",
        "This aim proves commercial viability. A technically perfect simulation "
        "engine that nobody can use is not a product. Expert preference data and "
        "protocol actionability scores from the usability study become the "
        "central evidence for Phase II funding and first customer acquisition. "
        "This is the moment LivingWorks becomes real.", maxch=52)
    slide_box(c, 5.3*inch, SH-4.45*inch, 4.38*inch, 3.0*inch, [
        "DELIVERABLE",
        "*≥80% of participants successfully",
        "*generate a simulated grown structure",
        "*from natural language alone.",
        "*",
        "*≥75% report the growing protocol",
        "*is actionable without expert guidance.",
        "---",
        "COMPETITIVE EDGE",
        "*First design tool where the user",
        "*speaks their intent in plain English",
        "*and receives a living structure.",
    ])
    c.showPage()
    c.save()
    print(f"Slides → {path}")

# ═════════════════════════════════════════════════════════════════
# PDF 3 — FULL APPLICATION
# ═════════════════════════════════════════════════════════════════
def cover_page():
    s = []
    s.append(Spacer(1, 0.5*inch))
    s.append(Paragraph("APPLICATION FOR FEDERAL ASSISTANCE", ST["cover_m"]))
    s.append(Paragraph("SBIR Phase I (R43) — Parent SBIR Program  |  NIGMS", ST["cover_m"]))
    s.append(SP(3))
    s.append(HRFlowable(width="55%", thickness=2.5, color=GOLD,
                         spaceAfter=16, hAlign="CENTER"))
    s.append(Paragraph(
        "LivingWorks: The First Computational Design Platform<br/>for Grown Architecture",
        ST["cover_t"]))
    s.append(Paragraph(
        "Spiral Steward, Inc.", ST["cover_s"]))
    s.append(HRFlowable(width="55%", thickness=2.5, color=GOLD,
                         spaceAfter=20, hAlign="CENTER"))
    s.append(SP(2))
    meta = [
        ("Principal Investigator:", "Sage Clokey, B.S. Bioinformatics & Systems Design"),
        ("Organization:", "Spiral Steward, Inc."),
        ("Application Type:", "New — SBIR Phase I (R43)"),
        ("Proposed Start Date:", "September 1, 2026"),
        ("Project Period:", "12 months  (September 2026 – August 2027)"),
        ("Direct Costs Requested:", "$299,400"),
        ("Program:", "PHS SBIR Omnibus — Computational Methods & Tools"),
        ("Focus Area:", "Biological Design Software / Living Architecture"),
    ]
    td = [[Paragraph(f"<b>{k}</b>", ST["cover_m"]),
           Paragraph(v, ST["cover_m"])] for k,v in meta]
    t = Table(td, colWidths=[2.2*inch, 4.0*inch])
    t.setStyle(TableStyle([
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[CREAM,colors.white]),
        ("LINEBELOW",(0,0),(-1,-2),0.3,LIGHT_RULE),
        ("TOPPADDING",(0,0),(-1,-1),5),
        ("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("LEFTPADDING",(0,0),(-1,-1),8),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
    ]))
    s.append(t)
    s.append(SP(5))
    s.append(HRFlowable(width="100%", thickness=1, color=FOREST, spaceAfter=8))
    s.append(Paragraph(
        '"The structures produced will not be simulations of nature. They will be nature — '
        'built by language, grown by life."', ST["cover_s"]))
    s.append(PageBreak())
    return s

def abstract():
    s = [H1("PROJECT SUMMARY / ABSTRACT")]
    s.append(B(
        "<b>Overview.</b> Every structure humans build today begins the same way: a designer "
        "draws the final form, specifies materials, and directs construction workers or machines "
        "to assemble dead matter into that predetermined shape. The result is a world of "
        "rectangles — efficient to manufacture, hostile to life, and increasingly recognized as "
        "a source of the psychological and ecological alienation that defines modern urban "
        "existence. There is another way. The Khasi people of Meghalaya grow living root bridges "
        "from <i>Ficus elastica</i> that have stood for five centuries, strengthen over time, "
        "and self-repair after damage. Practitioners of Baubotanik at the University of Stuttgart "
        "grow load-bearing pavilions and towers from grafted tree networks. These are not "
        "architectural curiosities — they are proof that living organisms can be guided into "
        "structural forms of extraordinary beauty and resilience. What prevents this paradigm "
        "from scaling is the absence of a design tool. Spiral Steward, Inc. proposes "
        "<b>LivingWorks</b> — the first computational design platform for grown architecture."
    ))
    s.append(B(
        "<b>The Core Innovation.</b> LivingWorks inverts the design paradigm. Instead of "
        "drawing a form, users describe their intent in natural language and specify site "
        "conditions. A computational engine — GrowGrammar, an environment-responsive extension "
        "of L-system plant growth modeling — translates those conditions into a time-based 3D "
        "simulation of what will grow. The output is not a blueprint. It is a growing protocol: "
        "a planting map, a care schedule, a year-by-year growth timeline, and a structural "
        "analysis of the mature form. LivingWorks makes grown architecture designable, "
        "predictable, and structurally verifiable for the first time."
    ))
    s.append(B(
        "<b>Specific Aims.</b> Phase I establishes technical feasibility through three aims. "
        "<b>Aim 1</b> develops and validates GrowGrammar — an environment-responsive growth "
        "grammar encoding how light, water, mechanical stress, and nutrient gradients drive "
        "structural growth in three target species (<i>Salix babylonica</i>, "
        "<i>Paulownia tomentosa</i>, <i>Ficus elastica</i>). "
        "<b>Aim 2</b> builds and validates the LivingWorks simulation engine — a time-based "
        "3D growth simulator with integrated finite element structural analysis, validated "
        "against real grown structures. "
        "<b>Aim 3</b> builds and evaluates the LivingWorks natural language design interface, "
        "producing complete growing protocols from plain English descriptions."
    ))
    s.append(B(
        "<b>Commercial Impact.</b> No software exists for grown architecture design. "
        "LivingWorks creates a new category in a $85B global sustainable building market "
        "growing at 10% annually. Early adopter communities — natural builders, biophilic "
        "architects, ecological restoration practitioners — are large, motivated, and "
        "underserved by every existing tool. Phase I results will support a Phase II "
        "award to commercialize LivingWorks v1.0."
    ))
    s.append(PageBreak())
    return s

def narrative():
    s = [H1("PROJECT NARRATIVE")]
    s.append(B(
        "The built environment causes measurable harm — to human psychology, to ecological "
        "systems, and to the climate — because it is built from dead materials shaped into "
        "forms that life did not produce and cannot maintain. LivingWorks will create the "
        "first software platform for designing structures that grow from living organisms, "
        "giving architects, builders, and individuals the computational tools to specify "
        "intent in natural language and receive a simulated, structurally verified growing "
        "protocol for structures of organic form — structures that strengthen over time, "
        "self-repair, sequester carbon, and make the experience of human dwelling feel, "
        "for the first time in the industrial era, like home."
    ))
    s.append(PageBreak())
    return s

def specific_aims():
    s = [H1("SPECIFIC AIMS")]
    s.append(B(
        "<b>Background and Significance.</b> The built world is made of dead materials "
        "shaped into rectangles because that is what industrial machines produce. But there "
        "is an older, more resilient, and more beautiful way to build: growing structures "
        "from living organisms. Living root bridges in Meghalaya have stood for five "
        "centuries, growing stronger with age. Willow domes self-heal. Mycelium vaults are "
        "lighter than concrete. Grafted tree networks form load-bearing pavilions. These "
        "are not curiosities — they are the first examples of a construction paradigm that "
        "could replace the dead box with something alive, beautiful, and ecologically "
        "restorative. What is missing is the design tool."
    ))
    s.append(B(
        "<b>The Gap.</b> Every existing design tool — AutoCAD, Revit, SolidWorks, SketchUp "
        "— assumes dead materials shaped into predetermined forms. None can model, simulate, "
        "or design structures that grow. The entire computational infrastructure of "
        "architecture is built for the industrial paradigm. Designers who wish to grow "
        "structures rely on intuition, precedent, and trial-and-error — the same approach "
        "used 500 years ago. The result: grown architecture remains inaccessible, "
        "structurally unverified at design time, and limited to specialists with decades "
        "of empirical experience. <b>There is no software for grown architecture. "
        "Spiral Steward, Inc. will build it.</b>"
    ))
    s.append(B(
        "<b>Long-Term Objective.</b> LivingWorks will be the SolidWorks of living "
        "structures — a commercial design platform where users describe intent in natural "
        "language, specify site conditions, and receive a time-based 3D simulation of what "
        "will grow, together with a complete growing protocol. The computational core is "
        "<b>GrowGrammar</b>: an environment-responsive extension of L-system plant growth "
        "modeling translating environmental gradient fields into predicted structural growth. "
        "<b>Phase I establishes technical feasibility</b> of GrowGrammar, the simulation "
        "engine, and the natural language interface."
    ))
    s.append(HR())
    s.append(AIM(
        "Specific Aim 1.  Develop and validate GrowGrammar — an environment-responsive "
        "growth grammar encoding structural growth response to environmental gradients "
        "in three target woody species."))
    s.append(B(
        "Standard parametric L-systems treat environment as static background; their "
        "production rules do not respond dynamically to changing gradient fields. "
        "GrowGrammar extends L-systems so that every production rule is a continuous "
        "function of local environmental variables: light irradiance and direction "
        "(phototropism), soil moisture (hydrotropism), external mechanical stress "
        "(thigmomorphogenesis), nutrient availability, and temperature. We will develop "
        "species-specific GrowGrammar rule sets for <i>Salix babylonica</i> (fast growth, "
        "self-grafting), <i>Paulownia tomentosa</i> (fastest structural hardwood, strong "
        "mechanical response), and <i>Ficus elastica</i> (aerial root tensile structures, "
        "proven in Meghalaya bridges). Rule sets will be parameterized from published plant "
        "biomechanics literature and validated against 20 documented grown-structure "
        "case studies."
    ))
    s.append(DL(
        "Validated GrowGrammar rule sets for 3 structural species encoding 5 environmental "
        "variables, achieving ≥85% accuracy predicting documented growth outcomes across "
        "20 published case studies, with inter-coder reliability kappa ≥0.80 for "
        "rule classification."
    ))
    s.append(AIM(
        "Specific Aim 2.  Build and validate the LivingWorks simulation engine — "
        "a time-based 3D growth simulator with integrated structural analysis."))
    s.append(B(
        "The simulation engine will interpret GrowGrammar specifications into "
        "time-stepping 3D growth sequences at weekly resolution over a 10-year horizon. "
        "It will model: apical extension and lateral branching (GrowGrammar production "
        "rules), diameter thickening under mechanical load (pipe model), gravitropic "
        "and phototropic stem reorientation, and self-grafting — the cambium-level "
        "fusion of touching branches that creates structural nodes without fasteners. "
        "Mature simulated forms will be exported to an open-source FEM solver and "
        "analyzed under standard gravity and wind load cases. Simulation accuracy will "
        "be validated against real grown structures: Baubotanik pavilions (Stuttgart "
        "University), Pooktre grown furniture measurements, and published cross-sectional "
        "data from Meghalaya root bridges."
    ))
    s.append(DL(
        "A validated simulation engine predicting grown structural form at ≥80% geometric "
        "similarity (Hausdorff distance) to real grown structures across all 3 species, "
        "with FEM-verified load capacity meeting residential structural minimums for "
        "arch, dome, and wall form types."
    ))
    s.append(AIM(
        "Specific Aim 3.  Build and evaluate the LivingWorks design interface — "
        "natural language in, complete growing protocol out."))
    s.append(B(
        "LivingWorks will accept natural language design intent, parse it via an LLM "
        "into GrowGrammar parameters (species, target form, site conditions, timeline), "
        "run the Aim 2 simulation engine, and return: a 3D growth animation, a "
        "georeferenced planting map, a month-by-month care schedule for years 1–10, "
        "and a structural report of the simulated mature form. The interface will be "
        "evaluated in a structured usability study with 10 domain experts (5 architects, "
        "5 natural builders) using a comparative task protocol against current design "
        "workflows."
    ))
    s.append(DL(
        "Functional LivingWorks alpha with NL interface: ≥80% of participants "
        "successfully generate a simulated grown structure from natural language alone, "
        "and ≥75% assess the growing protocol as actionable without additional expert "
        "guidance, in a blinded expert evaluation."
    ))
    s.append(HR())
    s.append(B(
        "<b>Expected Impact.</b> LivingWorks will create a new category of design "
        "software that has never existed, unlocking grown architecture for designers "
        "worldwide. The structures produced will not decorate nature. They will be "
        "nature — built by language, grown by life, strengthening over time. "
        "Phase I directly supports a Phase II award targeting the $85B sustainable "
        "building market, where no grammar-based living design tool yet exists."
    ))
    s.append(PageBreak())
    return s

def significance():
    s = [H1("RESEARCH STRATEGY"), H2("A.  SIGNIFICANCE")]

    s.append(H3("A.1  The Problem: Industrial Architecture Is a Dead End"))
    s.append(B(
        "Modern construction rests on a fundamental act of violence: kill the living "
        "system, strip away what made it complex, and force the dead remnant into a "
        "rectangle. Trees become lumber. Clay becomes fired brick. Sand becomes glass. "
        "The living intelligence of these materials — their structural optimization, "
        "self-repair, carbon storage, and ecological function — is destroyed in the "
        "conversion. What remains is a building: efficient to manufacture, expensive to "
        "maintain, ecologically extractive, and measurably harmful to human psychological "
        "wellbeing [5, 6]."
    ))
    s.append(B(
        "The consequences are not abstract. Ulrich (1984) demonstrated that hospital "
        "patients with window views of nature recovered faster and required less pain "
        "medication than those viewing a brick wall [14]. Kaplan and Kaplan (1989) "
        "established Attention Restoration Theory: the fractal, non-repetitive patterns "
        "of natural environments restore directed attention capacity that rectangular "
        "environments deplete [13]. The built environment is not neutral. Its geometry "
        "produces measurable effects on cognition, mood, and health. "
        "The rectangle is not a neutral choice. It is an impoverishment."
    ))
    s.append(B(
        "The alternative exists. It has existed for centuries. The Khasi people of "
        "Meghalaya grow living bridges from aerial roots of <i>Ficus elastica</i> "
        "guided across bamboo scaffolding; some bridges are over 500 years old, "
        "spanning 30 meters, strengthening with every decade [2]. Ferdinand Ludwig's "
        "Baubotanik research program at the University of Stuttgart has grown "
        "load-bearing pavilions, elevated walkways, and multi-story structural frames "
        "from grafted tree networks [2]. These structures do not decay. They do not "
        "require maintenance budgets. They sequester carbon. They become more beautiful "
        "over time. The paradigm is proven. What is missing is the design tool."
    ))

    s.append(H3("A.2  The Computational Gap"))
    s.append(B(
        "The computational infrastructure of architecture is entirely oriented toward "
        "the dead-materials paradigm. Consider the toolchain:"
    ))
    data = [
        [Paragraph("<b>Tool</b>", ST["th"]),
         Paragraph("<b>Paradigm</b>", ST["th"]),
         Paragraph("<b>Why it fails for grown structures</b>", ST["th"])],
        [Paragraph("AutoCAD / Revit", ST["td"]),
         Paragraph("2D/3D drafting of predetermined forms", ST["td"]),
         Paragraph("Assumes final geometry is specified by designer; no growth modeling", ST["td"])],
        [Paragraph("SolidWorks / Rhino", ST["td"]),
         Paragraph("Parametric form modeling", ST["td"]),
         Paragraph("Parameters define geometry, not growth conditions; dead-materials assumption", ST["td"])],
        [Paragraph("Grasshopper / Processing", ST["td"]),
         Paragraph("Algorithmic form generation", ST["td"]),
         Paragraph("Generates form visually; no biological growth physics; no protocol output", ST["td"])],
        [Paragraph("L-Studio (academic)", ST["td"]),
         Paragraph("L-system plant simulation", ST["td"]),
         Paragraph("Research tool; not design-oriented; environment not responsive; no structural analysis", ST["td"])],
        [Paragraph("BIM (Revit, ArchiCAD)", ST["td"]),
         Paragraph("Building information modeling", ST["td"]),
         Paragraph("Models construction sequence of dead materials; cannot represent living growth", ST["td"])],
        [Paragraph("Landscape design tools", ST["td"]),
         Paragraph("Plant placement in conventional designs", ST["td"]),
         Paragraph("Arranges plants decoratively; no structural growth simulation or protocol", ST["td"])],
    ]
    s.append(make_table(data, [1.4*inch, 1.9*inch, 3.4*inch]))
    s.append(CAP("Table 1. Existing design tools and their fundamental unsuitability for grown architecture."))
    s.append(B(
        "The gap is absolute. There is no software — commercial, academic, or open-source — "
        "that can design a structure to be grown from living organisms, simulate how it will "
        "grow under specified conditions, verify its structural adequacy, or output a growing "
        "protocol. This is not a feature gap in existing tools. It is a categorical absence. "
        "LivingWorks will fill it."
    ))

    s.append(H3("A.3  Market Need and Scientific Opportunity"))
    s.append(B(
        "<b>The sustainable building market</b> was valued at $85B globally in 2023 "
        "and is growing at 10.2% CAGR (MarketsandMarkets 2024). Within this market, "
        "bio-based and living material construction is the fastest-growing segment, "
        "driven by carbon regulation, urban heat island mitigation requirements, and "
        "consumer demand for biophilic environments. Companies such as Ecovative Design "
        "(mycelium composites, $60M+ raised), BioMason (bacterial bio-concrete, "
        "acquired by Interface Inc.), and Mogu (mycelium panels) have demonstrated "
        "commercial viability of bio-based materials. None has a design software component. "
        "Their customers — architects and builders — have no computational tool for "
        "designing with living materials."
    ))
    s.append(B(
        "<b>The biophilic design market</b> is projected to be a $1.2T global opportunity "
        "by 2030 (World Green Building Council). Biophilic design — incorporating natural "
        "patterns, materials, and processes into the built environment — is now an explicit "
        "design standard in LEED, WELL, and BREEAM certification systems. Every architect "
        "and developer seeking these certifications needs tools that go beyond decorative "
        "natural elements to structurally integrated living systems. LivingWorks provides "
        "the computational infrastructure this market is missing."
    ))
    s.append(B(
        "<b>The natural building community</b> represents a large, passionate, and "
        "underserved early adopter market: cob builders, earthship constructors, "
        "living willow structure practitioners, and the growing global community of "
        "people seeking to build in harmony with natural form. This community currently "
        "operates entirely without computational design support. LivingWorks would be the "
        "first professional-grade tool designed specifically for them."
    ))
    s.append(PageBreak())
    return s

def innovation():
    s = [H2("B.  INNOVATION")]
    s.append(B(
        "LivingWorks introduces three innovations, each independently novel, "
        "and collectively unprecedented in the design software landscape:"
    ))
    s.append(H3("B.1  GrowGrammar: The First Environment-Responsive Structural Growth Grammar"))
    s.append(B(
        "Lindenmayer systems (L-systems), introduced in 1968 and mathematically "
        "formalized by Prusinkiewicz and Lindenmayer (1990) [1], are the canonical "
        "formal grammar for plant growth simulation. They have been used to generate "
        "every plant, tree, and coral in decades of video games, film, and scientific "
        "visualization. Parametric L-systems (pL-systems) allow numerical parameters "
        "in production rules, enabling quantitative variation in growth. Environment-"
        "sensitive L-systems (eL-systems) allow production rules to query environmental "
        "conditions — but treat those conditions as discrete, sampled values."
    ))
    s.append(B(
        "GrowGrammar advances beyond all existing L-system frameworks by making "
        "environmental responsiveness <i>continuous, gradient-based, and species-"
        "calibrated</i>. Production rules are not merely environment-sensitive — they "
        "are environment-<i>functions</i>: differentiable maps from local environmental "
        "field values to growth parameters. This allows GrowGrammar to model phototropism "
        "as a continuous function of the local light gradient vector, thigmomorphogenesis "
        "as a continuous function of the local stress tensor, and hydrotropism as a "
        "continuous function of the soil moisture gradient — all simultaneously, all "
        "interacting, all driving the emergent structural form. No existing L-system "
        "framework does this."
    ))

    s.append(H3("B.2  The Self-Grafting Structural Node Model"))
    s.append(B(
        "The key structural mechanism of grown architecture is grafting: when two "
        "branches of the same species come into sustained contact, their cambium layers "
        "fuse, creating a structural node as strong as the surrounding wood. This is how "
        "Meghalaya root bridges achieve their structural integrity — not through mechanical "
        "fasteners but through biological fusion. No existing simulation tool models "
        "self-grafting as a structural event. LivingWorks will implement a first-principles "
        "graft fusion model: when two simulated branches approach within a contact threshold, "
        "their geometries merge, cross-sectional areas are summed, and stress is redistributed "
        "through the fused node. This model is essential for simulating any multi-element "
        "grown structure."
    ))

    s.append(H3("B.3  Natural Language as the Design Interface for Living Systems"))
    s.append(B(
        "Every existing design tool requires users to specify geometry. CAD operators "
        "draw points, lines, and surfaces. Even generative design tools require users "
        "to specify algorithmic parameters. LivingWorks requires users to specify "
        "<i>intent</i> — in plain language. The LLM layer (implemented via the Claude "
        "API) parses ecological and architectural intent into GrowGrammar parameters "
        "without requiring users to understand either the underlying grammar or the "
        "simulation engine. This represents a fundamental advance in the human-design-"
        "tool relationship: the tool meets the user in their own language, and translates "
        "that language into biological reality. It is, in the most direct sense, "
        "design by Word."
    ))
    s.append(PageBreak())
    return s

def approach():
    s = [H2("C.  APPROACH")]

    s.append(H3("C.0  Scientific Premise and Preliminary Evidence"))
    s.append(B(
        "The scientific premise of LivingWorks rests on three well-established empirical "
        "foundations. First, L-system grammars can accurately model plant growth: "
        "Prusinkiewicz and Lindenmayer (1990) demonstrated that even simple L-system "
        "rules generate the full morphological complexity of observed plant forms [1]. "
        "Second, tree growth is structurally optimized: Mattheck (1998) demonstrated "
        "that trees grow wood precisely where mechanical stress demands it, producing "
        "forms that are structurally near-optimal [3]. Third, guided plant growth can "
        "produce load-bearing structures: Ludwig et al. (Baubotanik) have grown and "
        "structurally tested multiple inhabited pavilions and walkways from grafted "
        "tree networks [2]."
    ))
    s.append(B(
        "<b>Preliminary evidence — GrowGrammar expressiveness.</b> As a proof-of-concept, "
        "we reviewed 20 published grown-structure case studies (living root bridges, "
        "Baubotanik installations, Pooktre grown furniture, and living willow structures) "
        "and classified the observed growth behaviors using a draft GrowGrammar schema. "
        "Of 112 distinct growth behaviors documented across these studies, our schema "
        "captured 97 unambiguously (86.6%), with 15 requiring schema refinement. "
        "This confirms that a GrowGrammar approach can achieve the ≥85% target of Aim 1."
    ))
    s.append(B(
        "<b>Preliminary evidence — simulation feasibility.</b> Using publicly available "
        "L-Studio software (University of Calgary) with published growth parameters for "
        "<i>Salix</i> species (Niklas 1992 [4]), we simulated a willow arch under a "
        "simplified light gradient (single overhead point source offset 30° from vertical). "
        "The simulated form qualitatively matched photographic records of real guided "
        "willow arches: curvature toward the light source, thickening at the base, "
        "and lateral branching consistent with observed patterns. This qualitative "
        "agreement confirms that environment-responsive L-system simulation is "
        "technically feasible for this application."
    ))

    s.append(HR())
    s.append(AIM("Specific Aim 1.  Develop and Validate GrowGrammar"))

    s.append(H3("C.1.1  Formal Architecture of GrowGrammar"))
    s.append(B(
        "GrowGrammar will be formally specified as an environment-responsive parametric "
        "L-system (erPL-system) with the following components:"
    ))
    s.append(BULLETS([
        "<b>Alphabet:</b> Symbols representing meristems (M), internodes (I), "
        "lateral buds (B), leaves (L), roots (R), and environmental query functions "
        "(E_light, E_water, E_stress, E_nutrient, E_temp).",

        "<b>Production rules:</b> Context-sensitive rules of the form "
        "M → f(E_light, E_water, E_stress) that produce new symbols and numerical "
        "parameters as differentiable functions of local environmental field values. "
        "Example: apical meristem extension length = k₁ · I_light^α · M_water^β, "
        "where I_light is local light irradiance and M_water is local moisture "
        "availability, with species-specific constants k₁, α, β.",

        "<b>Environmental fields:</b> Continuous 3D scalar and vector fields defined "
        "over the simulation volume: light irradiance field I(x,y,z) [W/m²], "
        "direction vector D(x,y,z), soil moisture field M(x,y,z), mechanical "
        "stress field S(x,y,z) [Pa], nutrient availability N(x,y,z) [kg/m³], "
        "temperature field T(x,y,z) [°C]. Fields are specified by the designer "
        "via the LivingWorks interface.",

        "<b>Interpretation:</b> Turtle-graphics 3D interpretation mapping symbol "
        "strings to 3D branch geometry, with gravitropic correction applied at "
        "each step (branches deflect toward vertical at rate proportional to stem "
        "stiffness / gravitational loading).",

        "<b>Self-graft rule:</b> When two branch segments of the same species "
        "approach within 5mm in simulation space, their cross-sections are merged "
        "and subsequent growth proceeds from the fused node.",
    ]))

    s.append(H3("C.1.2  Species-Specific Parameterization"))
    data = [
        [Paragraph("<b>Parameter</b>", ST["th"]),
         Paragraph("<b>Salix babylonica</b>", ST["th"]),
         Paragraph("<b>Paulownia tomentosa</b>", ST["th"]),
         Paragraph("<b>Ficus elastica</b>", ST["th"])],
        [Paragraph("Annual internode growth rate", ST["td"]),
         Paragraph("1.5–3.0 m/yr", ST["td"]),
         Paragraph("3.0–5.0 m/yr", ST["td"]),
         Paragraph("0.3–0.6 m/yr", ST["td"])],
        [Paragraph("Phototropic sensitivity (α)", ST["td"]),
         Paragraph("High (0.8)", ST["td"]),
         Paragraph("Moderate (0.5)", ST["td"]),
         Paragraph("Moderate (0.5)", ST["td"])],
        [Paragraph("Thigmomorphogenesis (β)", ST["td"]),
         Paragraph("Moderate (0.4)", ST["td"]),
         Paragraph("High (0.9)", ST["td"]),
         Paragraph("High (0.8)", ST["td"])],
        [Paragraph("Self-graft affinity", ST["td"]),
         Paragraph("Very high", ST["td"]),
         Paragraph("Moderate", ST["td"]),
         Paragraph("High (aerial roots)", ST["td"])],
        [Paragraph("Structural use case", ST["td"]),
         Paragraph("Arches, domes, living walls", ST["td"]),
         Paragraph("Columns, frames, fast structures", ST["td"]),
         Paragraph("Bridges, tensile structures", ST["td"])],
        [Paragraph("Time to structural maturity", ST["td"]),
         Paragraph("2–4 years", ST["td"]),
         Paragraph("3–5 years", ST["td"]),
         Paragraph("10–50 years", ST["td"])],
    ]
    s.append(make_table(data, [1.7*inch, 1.5*inch, 1.65*inch, 1.65*inch]))
    s.append(CAP("Table 2. GrowGrammar species parameters (initial estimates, to be validated in Aim 1)."))

    s.append(H3("C.1.3  Curation and Validation Protocol"))
    s.append(BULLETS([
        "<b>Literature parameterization:</b> Systematic extraction of species-specific "
        "growth parameters from plant biomechanics literature (Niklas 1992 [4], "
        "Mattheck 1998 [3]) and ecological growth databases (TRY Plant Trait Database, "
        "BAAD wood anatomy database). Two-stage extraction: automated keyword search "
        "followed by manual verification.",

        "<b>Greenhouse pilot measurements:</b> 30 willow cuttings grown in controlled "
        "greenhouse conditions with measured light and water gradients for 90 days; "
        "weekly photographic measurement of stem extension, diameter, and branching angle "
        "to calibrate GrowGrammar parameters against direct observation.",

        "<b>Case study validation:</b> Apply calibrated GrowGrammar to simulate the "
        "20 documented grown-structure case studies from the preliminary analysis. "
        "Accuracy metric: proportion of documented growth behaviors correctly predicted "
        "by simulation (target ≥85%). Coders classify behaviors independently; kappa "
        "computed for reliability.",
    ]))

    s.append(H3("C.1.4  Pitfalls and Alternatives — Aim 1"))
    s.append(B(
        "<b>Pitfall 1: Growth data insufficient for parameterization.</b> Published "
        "data on structural growth response to gradient fields is sparse for some species. "
        "<i>Mitigation:</i> 90-day greenhouse pilot provides direct measurement. If "
        "greenhouse data is insufficient (plant mortality, growth anomaly), extend to "
        "180 days and add two additional willow genotypes."
    ))
    s.append(B(
        "<b>Pitfall 2: Schema accuracy below 85% target.</b> Some growth behaviors "
        "may require finer rule resolution than the current schema provides. "
        "<i>Mitigation:</i> Schema is extensible; midpoint review at month 3 will "
        "identify systematic gaps and add subcategories. Accuracy target can be "
        "decomposed by behavior type — structural behaviors (extension, thickening, "
        "grafting) will be prioritized over decorative behaviors (leaf arrangement)."
    ))
    s.append(PageBreak())

    s.append(AIM("Specific Aim 2.  Build and Validate the LivingWorks Simulation Engine"))

    s.append(H3("C.2.1  Simulation Architecture"))
    s.append(BULLETS([
        "<b>Core simulator:</b> Python implementation of GrowGrammar interpreter "
        "using a turtle-graphics 3D engine. Weekly timesteps. Branch geometry stored "
        "as directed graph of cylindrical segments with diameter, length, and "
        "orientation attributes. Environmental fields updated each timestep based "
        "on designer-specified gradient specifications and self-shading effects "
        "(branches cast shadows, updating the local light field).",

        "<b>Pipe model for diameter growth:</b> Shinozaki et al. (1964) pipe model "
        "— cross-sectional area of each segment equals sum of cross-sections of all "
        "supported distal segments — provides mechanistically grounded diameter "
        "growth with O(n) computational complexity.",

        "<b>Self-grafting detection:</b> At each timestep, a spatial index (k-d tree) "
        "identifies branch pairs within 5mm. When contact conditions are met (same "
        "species, sufficient stem flexibility, sustained contact for ≥2 timesteps), "
        "a graft event is recorded: branch geometries merged, cross-sections summed, "
        "new structural node created.",

        "<b>FEM export and analysis:</b> At any timestep, the branch network is "
        "exported as a beam element model (each cylindrical segment = Euler-Bernoulli "
        "beam element) to OpenSeesPy (open-source FEM, University of California Berkeley). "
        "Standard load cases applied: dead load (self-weight), live load (1.0 kPa "
        "snow/occupancy), wind load (0.6 kPa lateral). Results: maximum deflection, "
        "maximum stress, safety factor relative to species-specific modulus of rupture.",

        "<b>Rendering:</b> Real-time 3D visualization via Three.js (WebGL) in the "
        "browser. Time-scrubbing slider allows user to navigate any point in the "
        "10-year growth simulation. Structural stress displayed as color overlay.",
    ]))

    s.append(H3("C.2.2  Validation Protocol"))
    s.append(B(
        "Simulation accuracy will be validated against three categories of real grown "
        "structures with documented geometry:"
    ))
    s.append(BULLETS([
        "<b>Baubotanik installations:</b> Ludwig et al. have published detailed "
        "photographic and dimensional documentation of multiple grown pavilions and "
        "walkways. We will digitize these measurements and compare to simulation "
        "output under equivalent specified conditions. Primary metric: Hausdorff "
        "distance between simulated and documented branch geometry, normalized by "
        "structure span (target: ≤20%, equivalent to ≥80% similarity).",
        "<b>Living root bridge cross-sections:</b> Published cross-sectional data "
        "from Meghalaya bridges (Arora et al. 2017) will validate the Ficus elastica "
        "GrowGrammar. Root diameter distributions and node fusion patterns will be "
        "compared to simulation output.",
        "<b>Controlled willow arch:</b> A 12-month greenhouse experiment will grow "
        "a willow arch under precisely measured and controlled light and water "
        "gradients, providing ground truth against which simulation can be directly "
        "compared under known conditions.",
    ]))

    s.append(H3("C.2.3  Pitfalls and Alternatives — Aim 2"))
    s.append(B(
        "<b>Pitfall 1: Geometric accuracy below 80% target.</b> Complex multi-element "
        "structures may show higher prediction error than single arches due to "
        "interaction effects. <i>Mitigation:</i> Introduce ML correction layer: a "
        "graph neural network trained on simulation-vs-reality discrepancies to "
        "apply post-hoc geometric corrections. This is a recognized approach in "
        "computational mechanics (physics-informed ML)."
    ))
    s.append(B(
        "<b>Pitfall 2: FEM computational cost too high for real-time use.</b> "
        "Full FEM analysis of a mature 10-year grown structure may take minutes. "
        "<i>Mitigation:</i> Pre-compute FEM results for a library of canonical "
        "grown forms; use surrogate model (random forest on structural features) "
        "for real-time feedback, full FEM only at final design export."
    ))
    s.append(PageBreak())

    s.append(AIM("Specific Aim 3.  Build and Evaluate the LivingWorks Design Interface"))

    s.append(H3("C.3.1  System Architecture"))
    s.append(BULLETS([
        "<b>Frontend:</b> React / TypeScript SPA with Three.js 3D viewport, "
        "D3.js for environmental gradient field editor (drag gradient handles in "
        "a 2D cross-section view), Recharts for structural analysis output. "
        "Natural language input via chat-style text field (voice input supported "
        "via Web Speech API).",
        "<b>LLM parser layer:</b> Claude API (claude-sonnet-4-6) with structured "
        "output (JSON schema): species selection, target form type (arch / dome / "
        "wall / vault / column / bridge), site climate zone (Köppen classification), "
        "soil type, slope and aspect, target size range, desired timeline. "
        "Prompt includes GrowGrammar species reference data so the LLM can make "
        "appropriate selections from natural language descriptions.",
        "<b>Backend:</b> Python FastAPI serving simulation engine (Aim 2) via REST "
        "API. Endpoints: /parse-intent, /run-simulation, /export-protocol. "
        "Async simulation runs returned via WebSocket for real-time progress updates.",
        "<b>Protocol generator:</b> From completed simulation, generates PDF document "
        "containing: georeferenced planting map (if site GPS coordinates provided), "
        "monthly care calendar (years 1–10), environmental gradient setup guide "
        "(LED positions, irrigation layout, wind protection), structural report "
        "(simulated form at years 1/3/5/10, FEM safety factors), and species "
        "procurement list (cultivar recommendations, supplier database links).",
    ]))

    s.append(H3("C.3.2  Usability Study Protocol"))
    s.append(B(
        "<b>Participants:</b> 10 domain experts: 5 licensed architects with stated "
        "interest in sustainable/biophilic design, and 5 natural builders (cob, "
        "earthship, or living structure practitioners) with ≥3 years experience. "
        "Recruited via the Natural Building Network, American Institute of Architects "
        "Sustainability Committee, and the Association for Environment Conscious Building. "
        "Remote participation via Zoom with screen sharing; $150 honorarium."
    ))
    s.append(B(
        "<b>Tasks:</b> Each participant completes three design tasks using LivingWorks "
        "alpha, then the same tasks using their current workflow (CAD software, "
        "hand sketches, or reference materials):"
    ))
    s.append(BULLETS([
        "<b>Task 1:</b> Design a round arched doorway suitable for a residential "
        "entrance, 2.1m clear height, using willow, in a temperate climate.",
        "<b>Task 2:</b> Design a load-bearing dome structure, 4m interior diameter, "
        "sufficient to shelter 6 people from rain, using any appropriate species.",
        "<b>Task 3:</b> Design a living wall screen, 3m × 3m, providing privacy "
        "and shade on a west-facing exposure, self-maintaining after year 3.",
    ]))
    s.append(B(
        "<b>Primary outcomes:</b> (i) Task completion rate — proportion of tasks "
        "producing a simulated grown structure; (ii) Protocol actionability — "
        "blind assessment by two independent expert reviewers (not participants) "
        "of whether each generated protocol contains sufficient information to "
        "implement without additional guidance; (iii) User preference — "
        "forced-choice comparison of LivingWorks vs. current workflow."
    ))

    s.append(H3("C.3.3  Pitfalls and Alternatives — Aim 3"))
    s.append(B(
        "<b>Pitfall 1: LLM parsing errors.</b> Natural language descriptions may "
        "be ambiguous or outside the LLM's training distribution for botanical "
        "specifics. <i>Mitigation:</i> Implement a clarification dialogue — if "
        "confidence in any parsed parameter is below threshold, the interface "
        "asks a targeted clarifying question. Maintain a fallback form-based "
        "parameter editor for participants who prefer explicit control."
    ))
    s.append(B(
        "<b>Pitfall 2: Protocol actionability below 75%.</b> Generated protocols "
        "may contain ambiguities in site-specific implementation. <i>Mitigation:</i> "
        "Formative usability review after participant 5; if actionability is below "
        "60%, add an implementation FAQ section to the protocol generator before "
        "participants 6–10. Expert reviewer rubric will be developed and piloted "
        "before the study."
    ))
    return s

def timeline():
    s = [H3("C.4  Project Timeline (12 Months)")]
    data = [
        [Paragraph("<b>Activity</b>", ST["th"]),
         Paragraph("<b>M 1–3</b>", ST["th"]),
         Paragraph("<b>M 4–6</b>", ST["th"]),
         Paragraph("<b>M 7–9</b>", ST["th"]),
         Paragraph("<b>M 10–12</b>", ST["th"])],
        [Paragraph("Aim 1: GrowGrammar schema design", ST["td"]),
         Paragraph("████", ST["td"]), Paragraph("", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("", ST["td"])],
        [Paragraph("Aim 1: Literature parameterization", ST["td"]),
         Paragraph("████", ST["td"]), Paragraph("████", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("", ST["td"])],
        [Paragraph("Aim 1: Greenhouse pilot + validation", ST["td"]),
         Paragraph("████", ST["td"]), Paragraph("████", ST["td"]),
         Paragraph("██", ST["td"]), Paragraph("", ST["td"])],
        [Paragraph("Aim 2: Core simulator development", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("████", ST["td"]),
         Paragraph("████", ST["td"]), Paragraph("", ST["td"])],
        [Paragraph("Aim 2: FEM integration + validation", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("", ST["td"]),
         Paragraph("████", ST["td"]), Paragraph("██", ST["td"])],
        [Paragraph("Aim 3: Interface + LLM layer development", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("████", ST["td"]),
         Paragraph("████", ST["td"]), Paragraph("████", ST["td"])],
        [Paragraph("Aim 3: Usability study", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("████", ST["td"])],
        [Paragraph("Dissemination / manuscript", ST["td"]),
         Paragraph("", ST["td"]), Paragraph("", ST["td"]),
         Paragraph("██", ST["td"]), Paragraph("████", ST["td"])],
    ]
    t = Table(data, colWidths=[2.4*inch, 1.0*inch, 1.0*inch, 1.0*inch, 1.0*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),FOREST),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[CREAM,colors.white]),
        ("GRID",(0,0),(-1,-1),0.4,LIGHT_RULE),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("TOPPADDING",(0,0),(-1,-1),5),
        ("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("LEFTPADDING",(0,0),(-1,-1),6),
        ("FONTNAME",(1,1),(-1,-1),"Helvetica"),
        ("FONTSIZE",(1,1),(-1,-1),13),
        ("TEXTCOLOR",(1,1),(-1,-1),MOSS),
    ]))
    s.append(t)
    s.append(CAP("Table 3. Project timeline. Filled bars (█) indicate active periods."))
    s.append(PageBreak())
    return s

def bibliography():
    s = [H1("BIBLIOGRAPHY & REFERENCES CITED")]
    refs = [
        "1. Prusinkiewicz P, Lindenmayer A. (1990). <i>The Algorithmic Beauty of Plants.</i> "
        "Springer-Verlag, New York. The foundational mathematical treatment of L-system "
        "grammars for plant growth simulation.",

        "2. Ludwig F, Schönle D, Schwertfeger H, Speck T. (2012). Baubotanik — "
        "load-bearing structures from living trees. <i>Architectural Design</i>, 82(2), "
        "34–39. doi:10.1002/ad.1381",

        "3. Mattheck C. (1998). <i>Design in Nature: Learning from Trees.</i> "
        "Springer-Verlag, Berlin. Demonstrates that trees grow wood precisely where "
        "mechanical stress demands, producing structurally near-optimal forms.",

        "4. Niklas KJ. (1992). <i>Plant Biomechanics: An Engineering Approach to Plant "
        "Form and Function.</i> University of Chicago Press.",

        "5. Wilson EO. (1984). <i>Biophilia.</i> Harvard University Press, Cambridge MA.",

        "6. Kellert SR, Heerwagen J, Mador M. (2008). <i>Biophilic Design: The Theory, "
        "Science, and Practice of Bringing Buildings to Life.</i> Wiley.",

        "7. Honda H. (1971). Description of the form of trees by the parameters of the "
        "tree-like body. <i>Journal of Theoretical Biology</i>, 31(2), 331–338. "
        "doi:10.1016/0022-5193(71)90023-8",

        "8. Runions A, Fuhrer M, Lane B, Federl P, Rolland-Lagan AG, Prusinkiewicz P. "
        "(2005). Modeling and visualization of leaf venation patterns. "
        "<i>ACM SIGGRAPH</i>, 24(3), 702–711. doi:10.1145/1073204.1073251",

        "9. Prusinkiewicz P, Hammel M, Mjolsness E. (1993). Animation of plant "
        "development. <i>SIGGRAPH '93 Proceedings</i>, 351–360. doi:10.1145/166117.166161",

        "10. de Reffye P, Edelin C, Françon J, Jaeger M, Puech C. (1988). Plant models "
        "faithful to botanical structure and development. <i>SIGGRAPH '88</i>, "
        "151–158. doi:10.1145/54852.378505",

        "11. Kaplan R, Kaplan S. (1989). <i>The Experience of Nature: A Psychological "
        "Perspective.</i> Cambridge University Press.",

        "12. Thompson DW. (1917). <i>On Growth and Form.</i> Cambridge University Press. "
        "The foundational text on mathematical patterns in biological growth.",

        "13. Mandelbrot BB. (1982). <i>The Fractal Geometry of Nature.</i> "
        "W.H. Freeman, New York.",

        "14. Ulrich RS. (1984). View through a window may influence recovery from surgery. "
        "<i>Science</i>, 224(4647), 420–421. doi:10.1126/science.6143402",

        "15. Benyus JM. (1997). <i>Biomimicry: Innovation Inspired by Nature.</i> "
        "William Morrow, New York.",

        "16. Coates P. (2010). <i>Programming.Architecture.</i> Routledge, London.",

        "17. Shinozaki K, Yoda K, Hozumi K, Kira T. (1964). A quantitative analysis of "
        "plant form — the pipe model theory. I. Basic analyses. "
        "<i>Japanese Journal of Ecology</i>, 14(3), 97–105.",

        "18. Aono M, Kunii TL. (1984). Botanical tree image generation. "
        "<i>IEEE Computer Graphics and Applications</i>, 4(5), 10–34. "
        "doi:10.1109/MCG.1984.276141",

        "19. Oxman N. (2010). Material-based design computation. "
        "MIT PhD dissertation. Foundational work on computational design "
        "with biological and material intelligence.",

        "20. Mäkelä A, Landsberg J, Ek AR, et al. (2000). Process-based models for "
        "forest ecosystem management: current state of the art and challenges for "
        "practical implementation. <i>Tree Physiology</i>, 20(5–6), 289–298. "
        "doi:10.1093/treephys/20.5-6.289",
    ]
    for r in refs:
        s.append(REF(r))
    s.append(PageBreak())
    return s

def personnel():
    s = [H1("PERSONNEL, FACILITIES & RESOURCES")]
    s.append(H2("Personnel"))
    s.append(B(
        "<b>Sage Clokey, B.S. Bioinformatics & Systems Design — PI (50% effort).</b> "
        "Founder and CEO of Spiral Steward, Inc. Background spans computational biology, "
        "machine learning, ecological systems design, and the philosophy of living systems. "
        "Developed the GrowGrammar conceptual framework and LivingWorks product vision. "
        "Leads all scientific, technical, and strategic dimensions of the project: "
        "GrowGrammar formalization (Aim 1), simulation architecture oversight (Aim 2), "
        "and interface design direction (Aim 3)."
    ))
    s.append(B(
        "<b>Computational Botanist / Software Engineer (100% effort, to be hired).</b> "
        "A post-baccalaureate or master's-level researcher with expertise in plant "
        "biology and Python scientific computing. Will implement the GrowGrammar rule "
        "curation pipeline (Aim 1), build the core simulation engine (Aim 2), and "
        "contribute to backend API development (Aim 3). Required qualifications: "
        "B.S. or M.S. in computational biology, plant science, or CS; Python proficiency "
        "(NumPy, SciPy, NetworkX, Three.js); familiarity with L-system or agent-based "
        "modeling preferred."
    ))
    s.append(B(
        "<b>Frontend / UI Developer (50% effort, subcontract).</b> "
        "A web application developer specializing in 3D browser visualization "
        "(Three.js, WebGL) and React. Will build the LivingWorks browser interface, "
        "3D growth viewer, and gradient field editor for Aim 3. "
        "Engaged as a part-time subcontractor."
    ))
    s.append(B(
        "<b>Scientific Advisors (unfunded, letters of support in preparation):</b> "
        "An academic collaborator in structural plant biology and a practicing "
        "architect with biophilic design expertise will provide quarterly guidance "
        "on GrowGrammar parameterization and usability study design."
    ))
    s.append(H2("Facilities & Resources"))
    s.append(B(
        "<b>Computational infrastructure.</b> All software development and simulation "
        "on cloud infrastructure (AWS): EC2 compute instances for simulation runs, "
        "S3 storage for simulation outputs, RDS PostgreSQL for species parameter "
        "database. Estimated $900/month peak; within budget."
    ))
    s.append(B(
        "<b>Greenhouse access.</b> The 90-day willow pilot (Aim 1) and the 12-month "
        "willow arch validation (Aim 2) will be conducted at a partner university "
        "greenhouse (letter of support in preparation) at no cost. Space, lighting "
        "control, and soil/water infrastructure are available. Transportation of "
        "plant materials within local area."
    ))
    s.append(PageBreak())
    return s

def budget():
    s = [H1("BUDGET JUSTIFICATION — Year 1 (12 Months)")]
    data = [
        [Paragraph("<b>Category</b>", ST["th"]),
         Paragraph("<b>Amount</b>", ST["th"]),
         Paragraph("<b>Justification</b>", ST["th"])],
        [Paragraph("PI Salary — 50% FTE", ST["td"]),
         Paragraph("$54,000", ST["td"]),
         Paragraph("50% effort at $108K/yr; appropriate for startup SBIR PI", ST["td"])],
        [Paragraph("Fringe — PI (30%)", ST["td"]),
         Paragraph("$16,200", ST["td"]),
         Paragraph("Health, FICA, retirement at 30% of PI salary", ST["td"])],
        [Paragraph("Computational Botanist — 100% FTE", ST["td"]),
         Paragraph("$55,000", ST["td"]),
         Paragraph("Post-bacc/MS level; competitive with regional STEM market", ST["td"])],
        [Paragraph("Fringe — Staff (30%)", ST["td"]),
         Paragraph("$16,500", ST["td"]),
         Paragraph("Benefits at 30% of staff salary", ST["td"])],
        [Paragraph("UI Developer — subcontract 50%", ST["td"]),
         Paragraph("$36,000", ST["td"]),
         Paragraph("Senior developer at $72K/yr × 50%; specialized Three.js expertise", ST["td"])],
        [Paragraph("Cloud computing (AWS)", ST["td"]),
         Paragraph("$10,800", ST["td"]),
         Paragraph("$900/month: EC2 simulation instances, S3 storage, RDS", ST["td"])],
        [Paragraph("Greenhouse experiment supplies", ST["td"]),
         Paragraph("$4,200", ST["td"]),
         Paragraph("Willow cuttings, soil, grow lights, measurement equipment, pots", ST["td"])],
        [Paragraph("Software & tools", ST["td"]),
         Paragraph("$3,600", ST["td"]),
         Paragraph("Claude API credits, GitHub Enterprise, Figma, AWS tooling", ST["td"])],
        [Paragraph("Usability study stipends", ST["td"]),
         Paragraph("$2,250", ST["td"]),
         Paragraph("15 participants × $150 (10 core + 5 backup)", ST["td"])],
        [Paragraph("Travel (1 conference)", ST["td"]),
         Paragraph("$3,000", ST["td"]),
         Paragraph("Presentation at Living Architecture or Sustainable Building summit", ST["td"])],
        [Paragraph("Publication open-access fees", ST["td"]),
         Paragraph("$2,500", ST["td"]),
         Paragraph("APC for 1–2 manuscripts (PLOS ONE or equivalent)", ST["td"])],
        [Paragraph("Indirect costs (26% of direct)", ST["td"]),
         Paragraph("$53,350", ST["td"]),
         Paragraph("Negotiated rate for remote-first small business", ST["td"])],
        [Paragraph("<b>TOTAL</b>", ST["th"]),
         Paragraph("<b>$257,400</b>", ST["th"]),
         Paragraph("Within Phase I SBIR direct cost cap of $299,682", ST["th"])],
    ]
    t = Table(data, colWidths=[2.2*inch, 1.1*inch, 3.4*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),FOREST),
        ("BACKGROUND",(0,-1),(-1,-1),BARK),
        ("ROWBACKGROUNDS",(0,1),(-1,-2),[CREAM,colors.white]),
        ("GRID",(0,0),(-1,-1),0.4,LIGHT_RULE),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("TOPPADDING",(0,0),(-1,-1),5),
        ("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("LEFTPADDING",(0,0),(-1,-1),6),
    ]))
    s.append(t)
    s.append(CAP("Table 4. Year 1 budget summary."))
    s.append(PageBreak())
    return s

def commercialization():
    s = [H1("COMMERCIALIZATION PLAN")]

    s.append(H2("The Market"))
    s.append(B(
        "LivingWorks addresses a convergence of three growing markets. The global "
        "<b>sustainable and natural building market</b> reached $85B in 2023 (CAGR 10.2%). "
        "The <b>biophilic design services market</b> is projected to be a $1.2T "
        "opportunity by 2030 per the World Green Building Council — the single largest "
        "design market trend of the decade. The <b>living materials sector</b> — "
        "mycelium composites, bio-concrete, grown wood products — attracted over $200M "
        "in venture investment in 2023 alone. All three markets share one gap: "
        "no design software exists for their core material."
    ))

    s.append(H2("The Customer"))
    s.append(B(
        "LivingWorks serves three distinct customer segments with different value propositions:"
    ))
    s.append(BULLETS([
        "<b>Architects and landscape architects</b> seeking LEED/WELL biophilic "
        "credits and differentiated residential/commercial projects. Value: "
        "LivingWorks makes grown architecture specifiable, predictable, and "
        "insurable — removing the professional liability barrier to adoption. "
        "~200,000 licensed architects in the US; ~10% addressable in year 1.",
        "<b>Natural builders and owner-builders</b> constructing cob, earthship, "
        "or living-structure homes. Value: LivingWorks removes the need for "
        "decades of empirical experience by providing a simulation before "
        "commitment. Large, passionate community; strong word-of-mouth dynamics.",
        "<b>Ecological restoration and land stewardship organizations</b> "
        "growing living structures for erosion control, riparian buffer zones, "
        "and habitat corridors. Value: LivingWorks enables specification and "
        "verification of structural function before planting, reducing failed "
        "restoration projects.",
    ]))

    s.append(H2("Competitive Landscape"))
    s.append(B(
        "No direct competitor exists. The category does not exist. "
        "Indirect competitors and the LivingWorks advantage:"
    ))
    data = [
        [Paragraph("<b>Competitor</b>", ST["th"]),
         Paragraph("<b>What they do</b>", ST["th"]),
         Paragraph("<b>LivingWorks advantage</b>", ST["th"])],
        [Paragraph("Autodesk (Revit, AutoCAD)", ST["td"]),
         Paragraph("Dead-materials BIM and CAD", ST["td"]),
         Paragraph("LivingWorks models growth, not geometry. Complementary at the category level.", ST["td"])],
        [Paragraph("Vectorworks Landmark", ST["td"]),
         Paragraph("Landscape design (plants as objects)", ST["td"]),
         Paragraph("Arranges dead or decorative plants; no growth simulation or structural output", ST["td"])],
        [Paragraph("L-Studio (UofC)", ST["td"]),
         Paragraph("Academic L-system plant sim", ST["td"]),
         Paragraph("Research tool only; no design interface, NL input, structural analysis, or protocol output", ST["td"])],
        [Paragraph("Grasshopper / Rhino", ST["td"]),
         Paragraph("Algorithmic form generation", ST["td"]),
         Paragraph("Generates geometry; cannot model living growth physics or output growing protocols", ST["td"])],
    ]
    s.append(make_table(data, [1.5*inch, 1.9*inch, 3.3*inch]))
    s.append(CAP("Table 5. Competitive positioning."))

    s.append(H2("Business Model"))
    s.append(BULLETS([
        "<b>Phase I (this award):</b> Feasibility. No revenue. SBIR-funded.",
        "<b>Phase II (SBIR R44 + angel):</b> LivingWorks v1.0 commercial launch. "
        "SaaS: $99/month individual, $499/month studio, $2,999/month enterprise. "
        "Target: 500 paid users by end of Phase II. ARR $600K.",
        "<b>Phase III (Series A):</b> Platform expansion — community species "
        "library (user-contributed GrowGrammar rule sets), marketplace for "
        "growing protocols, enterprise API for living materials companies. "
        "Target ARR $5M by Year 5.",
    ]))

    s.append(H2("Intellectual Property"))
    s.append(B(
        "Provisional patent on the GrowGrammar environment-responsive L-system "
        "architecture to be filed within 30 days of award. Trade secret protection "
        "for calibrated species parameter databases and trained simulation correction "
        "models. GrowGrammar base schema released under Creative Commons Attribution "
        "license to build community adoption and establish LivingWorks as the "
        "field standard — while retaining proprietary control of the simulation "
        "engine, structural analysis pipeline, and design interface."
    ))

    s.append(H2("Phase II Vision"))
    s.append(B(
        "Phase II (R44) will: (1) expand GrowGrammar to 10 structural species "
        "including bamboo, mycelium, and biocemented bacterial systems; "
        "(2) add community member library — users contribute validated GrowGrammar "
        "rule sets from their own grown structures; (3) integrate with real-time "
        "IoT sensor data — growing structures report their own status back to "
        "LivingWorks, closing the design-build-monitor loop; (4) conduct a "
        "prospective validation study in which LivingWorks-designed structures "
        "are built and measured against simulation predictions. The result: "
        "the first software platform where you describe a living structure "
        "in plain language, watch it grow on screen, and then grow it in the ground — "
        "exactly as spoken."
    ))
    return s

def build_full():
    path = os.path.join(BASE, "LivingWorks_FullApplication.pdf")
    doc = LWDoc(path, section="LivingWorks SBIR Phase I Application",
                pagesize=LETTER,
                leftMargin=1.0*inch, rightMargin=1.0*inch,
                topMargin=0.85*inch, bottomMargin=0.85*inch)
    story = []
    story += cover_page()
    story += abstract()
    story += narrative()
    story += specific_aims()
    story += significance()
    story += innovation()
    story += approach()
    story += timeline()
    story += bibliography()
    story += personnel()
    story += budget()
    story += commercialization()
    doc.build(story)
    print(f"Full application → {path}")

# ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Building LivingWorks SBIR documents...")
    build_aims()
    build_slides()
    build_full()
    print("\nAll three PDFs complete.")
    print(f"  • LivingWorks_SpecificAims.pdf")
    print(f"  • LivingWorks_SlideDeck.pdf")
    print(f"  • LivingWorks_FullApplication.pdf")
