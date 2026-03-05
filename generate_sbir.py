"""
Generate SBIR Specific Aims Page PDF and 3-Slide Deck PDF
Spiral Steward, Inc. — SpiralCAD Platform
"""

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfgen import canvas
import os

BASE = "/mnt/c/Users/SajcS/Desktop/sbir Spiral steward"

# ─────────────────────────────────────────────────────────────────
# SHARED PALETTE
# ─────────────────────────────────────────────────────────────────
DARK_GREEN   = colors.HexColor("#1B4332")
MID_GREEN    = colors.HexColor("#2D6A4F")
LIGHT_GREEN  = colors.HexColor("#52B788")
CREAM        = colors.HexColor("#F8F4EE")
ACCENT_GOLD  = colors.HexColor("#D4A017")
TEXT_BLACK   = colors.HexColor("#1A1A1A")
RULE_COLOR   = colors.HexColor("#52B788")

# ─────────────────────────────────────────────────────────────────
# 1.  SPECIFIC AIMS PAGE  (single 8.5 × 11 page)
# ─────────────────────────────────────────────────────────────────
def build_aims_page():
    path = os.path.join(BASE, "SpiralSteward_SBIR_SpecificAims.pdf")
    doc = SimpleDocTemplate(
        path,
        pagesize=LETTER,
        leftMargin=0.9*inch, rightMargin=0.9*inch,
        topMargin=0.7*inch,  bottomMargin=0.7*inch,
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        "Title", parent=styles["Normal"],
        fontName="Helvetica-Bold", fontSize=13,
        textColor=DARK_GREEN, alignment=TA_CENTER,
        spaceAfter=2,
    )
    subtitle_style = ParagraphStyle(
        "Subtitle", parent=styles["Normal"],
        fontName="Helvetica", fontSize=10,
        textColor=MID_GREEN, alignment=TA_CENTER,
        spaceAfter=4,
    )
    section_head = ParagraphStyle(
        "SectionHead", parent=styles["Normal"],
        fontName="Helvetica-Bold", fontSize=9.5,
        textColor=DARK_GREEN, spaceBefore=6, spaceAfter=2,
    )
    body = ParagraphStyle(
        "Body", parent=styles["Normal"],
        fontName="Helvetica", fontSize=9,
        leading=13, alignment=TA_JUSTIFY,
        textColor=TEXT_BLACK, spaceAfter=4,
    )
    aim_label = ParagraphStyle(
        "AimLabel", parent=styles["Normal"],
        fontName="Helvetica-Bold", fontSize=9,
        textColor=MID_GREEN, spaceBefore=5, spaceAfter=1,
    )
    aim_body = ParagraphStyle(
        "AimBody", parent=styles["Normal"],
        fontName="Helvetica", fontSize=9,
        leading=13, alignment=TA_JUSTIFY,
        leftIndent=12, textColor=TEXT_BLACK, spaceAfter=2,
    )
    deliverable = ParagraphStyle(
        "Deliverable", parent=styles["Normal"],
        fontName="Helvetica-Oblique", fontSize=8.5,
        leading=12, alignment=TA_JUSTIFY,
        leftIndent=12, textColor=MID_GREEN, spaceAfter=4,
    )
    impact_style = ParagraphStyle(
        "Impact", parent=styles["Normal"],
        fontName="Helvetica", fontSize=9,
        leading=13, alignment=TA_JUSTIFY,
        textColor=TEXT_BLACK,
    )

    story = []

    # ── Header ──
    story.append(Paragraph("SPECIFIC AIMS", title_style))
    story.append(Paragraph(
        "Spiral Steward, Inc. &nbsp;|&nbsp; SpiralCAD: A Grammar-Based Design Platform for Living Systems",
        subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=RULE_COLOR, spaceAfter=6))

    # ── Opening ──
    story.append(Paragraph(
        "<b>Background and Significance.</b> "
        "Living systems do not follow blueprints — they emerge from grammar-like rules of ecological "
        "relationship: competition, mutualism, syntrophy, niche partitioning, and feedback. "
        "Yet every modern biological design tool treats organisms as machines: fixed molecular parts "
        "arranged into static blueprints. Benchling, the SBOL suite, and metabolic flux platforms "
        "all begin with sequences and genetic parts and work forward to predicted function. At the "
        "single-organism scale this is powerful. At the community and ecosystem scale it fails "
        "catastrophically, because emergent ecosystem function is not encoded in any individual "
        "genome — it is encoded in the <i>relationships between organisms</i>. "
        "Soil restoration, gut microbiome engineering, and decentralized biomanufacturing all require "
        "designing at the community scale, yet no commercial tool exists that inverts the blueprint "
        "logic and instead lets designers specify the ecological grammar — the relationship rules "
        "and environmental constraints — that a target community must satisfy.",
        body))

    story.append(Paragraph(
        "<b>Competitive Gap.</b> "
        "State-of-the-art tools such as KEGG, Cytoscape, NetLogo, and constraint-based metabolic "
        "modeling (COBRA) analyze or simulate existing communities but do not provide a "
        "grammar-first design interface. AlphaFold and protein-structure tools operate at the "
        "molecular scale. No platform today allows a soil ecologist or biomanufacturing engineer "
        "to begin with a desired community-level function — nitrogen fixation stability, "
        "pathogen suppression, continuous product synthesis — and computationally discover "
        "which ecological grammars and microbial compositions can produce it. "
        "<b>Spiral Steward, Inc. will fill this gap.</b>",
        body))

    story.append(Paragraph(
        "<b>Long-Term Objective.</b> "
        "The long-term objective is to commercialize SpiralCAD, the first grammar-based design "
        "platform for living systems. In Phase II, SpiralCAD will integrate wet-lab validation "
        "pipelines and serve soil restoration firms, synthetic biology research labs, and "
        "decentralized biomanufacturing consortia. <b>Phase I establishes technical feasibility</b> "
        "of the three core components: a formal ecological grammar model (EcoGrammar), a "
        "machine learning prediction engine, and a prototype design interface.",
        body))

    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE_COLOR, spaceAfter=4))
    story.append(Paragraph("SPECIFIC AIMS", section_head))

    # ── Aim 1 ──
    story.append(Paragraph(
        "Specific Aim 1.  Develop and validate a formal Ecological Grammar Model (EcoGrammar) "
        "that encodes the relationship rules governing microbial community self-organization.",
        aim_label))
    story.append(Paragraph(
        "Current knowledge of microbial interaction types (mutualism, competition, syntrophy, "
        "niche differentiation, keystone taxa) is scattered across thousands of published studies "
        "with no shared formal representation. We will build EcoGrammar: a structured, "
        "machine-readable schema encoding these relationship rules, parameterized by environmental "
        "context and taxonomic scope. EcoGrammar rules will be curated from published multi-omics "
        "datasets and encoded in an ontology-compatible format. Completeness and consistency of "
        "the schema will be validated against three independent benchmark community datasets "
        "(including Earth Microbiome Project reference samples and published synthetic community "
        "studies).",
        aim_body))
    story.append(Paragraph(
        "Deliverable: An annotated EcoGrammar schema representing ≥90% of known relationship "
        "types in the soil restoration literature, validated against three reference community datasets "
        "with kappa agreement ≥0.80.",
        deliverable))

    # ── Aim 2 ──
    story.append(Paragraph(
        "Specific Aim 2.  Train and benchmark a machine learning model that predicts emergent "
        "community-level functions from EcoGrammar specifications.",
        aim_label))
    story.append(Paragraph(
        "We hypothesize that EcoGrammar-encoded relationship configurations contain sufficient "
        "information to predict community-level functional outcomes. Using publicly available soil "
        "microbiome datasets (Earth Microbiome Project, NCBI SRA, GOLD database), we will train a "
        "graph neural network (GNN) in which nodes represent microbial taxa and edges represent "
        "EcoGrammar-specified relationship types and strengths. The GNN will be trained to predict "
        "three ecologically and commercially relevant community functions: nitrogen cycling "
        "efficiency, carbon sequestration rate, and pathogen suppression index. Prediction accuracy "
        "will be benchmarked against state-of-the-art constraint-based metabolic flux models "
        "(COBRA) and against null (shuffled-grammar) controls.",
        aim_body))
    story.append(Paragraph(
        "Deliverable: A validated GNN model achieving ≥75% accuracy (F1) in predicting "
        "functional community outcomes from EcoGrammar inputs across held-out test datasets, "
        "outperforming flux-balance null models by a statistically significant margin (p < 0.05).",
        deliverable))

    # ── Aim 3 ──
    story.append(Paragraph(
        "Specific Aim 3.  Build and evaluate a prototype SpiralCAD interface for "
        "grammar-based community design.",
        aim_label))
    story.append(Paragraph(
        "We will develop SpiralCAD alpha: a web-based design interface in which users specify "
        "target ecological conditions and relationship constraints via EcoGrammar, and the "
        "system returns computationally ranked candidate community compositions with predicted "
        "functional outcomes and uncertainty estimates. The interface will expose the Aim 2 "
        "prediction engine through an API and present results in an interactive network "
        "visualization. Usability and scientific validity will be evaluated in a structured study "
        "with 10 domain experts (5 soil ecologists, 5 synthetic biologists), using a "
        "comparative task protocol that pits SpiralCAD alpha against the user's current "
        "sequence-first workflow.",
        aim_body))
    story.append(Paragraph(
        "Deliverable: A functional SpiralCAD alpha prototype with documented usability results "
        "showing ≥70% expert preference for grammar-based over blueprint-based design approaches "
        "for community-scale problems, with ≥80% of submitted designs containing at least one "
        "novel testable hypothesis not identified by conventional tools.",
        deliverable))

    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE_COLOR, spaceAfter=4))

    # ── Impact ──
    story.append(Paragraph(
        "<b>Expected Outcomes and Overall Impact.</b> "
        "Completion of these three aims will establish the technical and commercial feasibility of "
        "grammar-based living system design, delivering (1) an open, extensible EcoGrammar schema "
        "that the field can build upon, (2) a predictive ML engine benchmarked against gold-standard "
        "comparators, and (3) a validated prototype demonstrating that practitioners prefer and "
        "benefit from a grammar-first design paradigm. These results will directly support a Phase II "
        "application to build SpiralCAD v1.0 — the first commercial platform for designing living "
        "systems the way life designs itself. By enabling engineers to work <i>within</i> nature's "
        "logic rather than against it, SpiralCAD will unlock a new generation of robust, self-"
        "maintaining biological systems across soil restoration, gut microbiome engineering, and "
        "decentralized biomanufacturing — markets collectively exceeding $40 billion annually.",
        impact_style))

    doc.build(story)
    print(f"Aims page written → {path}")
    return path


# ─────────────────────────────────────────────────────────────────
# 2.  SLIDE DECK  (3 landscape slides as PDF pages)
# ─────────────────────────────────────────────────────────────────
SLIDE_W = 10 * inch
SLIDE_H = 5.625 * inch   # 16:9

def draw_slide_bg(c, slide_num):
    """Dark-green header bar + cream body."""
    c.setFillColor(DARK_GREEN)
    c.rect(0, SLIDE_H - 1.1*inch, SLIDE_W, 1.1*inch, fill=1, stroke=0)
    c.setFillColor(CREAM)
    c.rect(0, 0, SLIDE_W, SLIDE_H - 1.1*inch, fill=1, stroke=0)
    # thin gold accent line under header
    c.setStrokeColor(ACCENT_GOLD)
    c.setLineWidth(2)
    c.line(0, SLIDE_H - 1.1*inch, SLIDE_W, SLIDE_H - 1.1*inch)
    # bottom footer bar
    c.setFillColor(MID_GREEN)
    c.rect(0, 0, SLIDE_W, 0.28*inch, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica", 7)
    c.drawString(0.2*inch, 0.09*inch, "Spiral Steward, Inc.  |  SpiralCAD  |  SBIR Phase I")
    c.drawRightString(SLIDE_W - 0.2*inch, 0.09*inch, f"Slide {slide_num} / 3")

def wrap_text(text, max_chars=90):
    """Simple word-wrap returning list of lines."""
    words = text.split()
    lines, line = [], ""
    for w in words:
        if len(line) + len(w) + 1 <= max_chars:
            line = (line + " " + w).lstrip()
        else:
            if line:
                lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines

def draw_header(c, aim_num, aim_title):
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(0.35*inch, SLIDE_H - 0.38*inch,
                 f"Specific Aim {aim_num}")
    c.setFont("Helvetica-Bold", 13)
    c.drawString(0.35*inch, SLIDE_H - 0.72*inch, aim_title)

def draw_body_text(c, x, y, text, font="Helvetica", size=9, color=TEXT_BLACK,
                   max_chars=72, line_h=14, max_w=None):
    """Draw wrapped paragraph, return final y."""
    c.setFillColor(color)
    c.setFont(font, size)
    lines = wrap_text(text, max_chars)
    for ln in lines:
        c.drawString(x, y, ln)
        y -= line_h
    return y

def draw_box(c, x, y, w, h, bg, border=None):
    c.setFillColor(bg)
    if border:
        c.setStrokeColor(border)
        c.setLineWidth(1)
        c.rect(x, y, w, h, fill=1, stroke=1)
    else:
        c.rect(x, y, w, h, fill=1, stroke=0)

def draw_label(c, x, y, text, font="Helvetica-Bold", size=8.5, color=DARK_GREEN):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(x, y, text)

def build_slide_deck():
    path = os.path.join(BASE, "SpiralSteward_SBIR_SlideDeck.pdf")
    c = canvas.Canvas(path, pagesize=(SLIDE_W, SLIDE_H))

    # ── SLIDE 1: Aim 1 ── EcoGrammar
    draw_slide_bg(c, 1)
    draw_header(c, 1,
        "Develop the Ecological Grammar Model (EcoGrammar)")

    # Left column: the what & why
    lx, ly = 0.35*inch, SLIDE_H - 1.45*inch

    draw_label(c, lx, ly, "THE PROBLEM")
    ly -= 13
    problem = (
        "Microbial interaction knowledge — who eats whom, who inhibits whom, "
        "who depends on whom — exists across thousands of papers but in no "
        "shared formal language. Without a grammar, machines cannot reason "
        "about ecological relationships and designers cannot specify them."
    )
    ly = draw_body_text(c, lx, ly, problem, max_chars=52, line_h=13)

    ly -= 10
    draw_label(c, lx, ly, "OUR APPROACH")
    ly -= 13
    approach = (
        "We will build EcoGrammar: a machine-readable ontology-compatible "
        "schema encoding six primary relationship types (mutualism, competition, "
        "syntrophy, niche partitioning, keystone control, cross-feeding) "
        "parameterized by environmental context and taxonomic scope. "
        "Rules will be curated from published multi-omics studies and "
        "validated against Earth Microbiome Project reference communities."
    )
    ly = draw_body_text(c, lx, ly, approach, max_chars=52, line_h=13)

    ly -= 10
    draw_label(c, lx, ly, "HOW IT ADVANCES THE PROJECT")
    ly -= 13
    advance = (
        "EcoGrammar is the foundation of SpiralCAD. Every downstream module — "
        "the ML prediction engine and the design interface — operates in "
        "EcoGrammar space. Without it, there is no shared language between "
        "the user's intent and the machine's reasoning. Completing this Aim "
        "de-risks all subsequent development."
    )
    draw_body_text(c, lx, ly, advance, max_chars=52, line_h=13)

    # Right column: deliverable box + competitive edge
    rx = 5.4*inch
    box_y = SLIDE_H - 4.5*inch
    draw_box(c, rx, box_y, 4.3*inch, 2.8*inch, DARK_GREEN)
    draw_label(c, rx+0.15*inch, box_y+2.8*inch-0.3*inch,
               "DELIVERABLE", color=ACCENT_GOLD, size=8)
    dy = box_y + 2.8*inch - 0.52*inch
    deliverable_lines = [
        "Annotated EcoGrammar schema representing",
        "≥90% of known soil-microbiome relationship",
        "types (curated from literature).",
        "",
        "Validated against 3 benchmark datasets",
        "(kappa agreement ≥ 0.80).",
        "",
        "COMPETITIVE EDGE",
        "No existing tool provides a formal,",
        "machine-readable grammar of ecological",
        "relationships. EcoGrammar will be",
        "open and extensible — a field standard.",
    ]
    c.setFont("Helvetica", 8.5)
    for ln in deliverable_lines:
        if ln == "COMPETITIVE EDGE":
            c.setFont("Helvetica-Bold", 8.5)
            c.setFillColor(ACCENT_GOLD)
        elif ln == "":
            pass
        else:
            c.setFillColor(colors.white)
        c.drawString(rx+0.15*inch, dy, ln)
        dy -= 13
        c.setFont("Helvetica", 8.5)

    c.showPage()

    # ── SLIDE 2: Aim 2 ── GNN Prediction Engine
    draw_slide_bg(c, 2)
    draw_header(c, 2,
        "Train an ML Model to Predict Emergent Community Function")

    lx, ly = 0.35*inch, SLIDE_H - 1.45*inch

    draw_label(c, lx, ly, "THE PROBLEM")
    ly -= 13
    problem = (
        "Even when the grammar rules of a community are known, predicting "
        "which combinations of organisms and relationships will produce a "
        "desired function (nitrogen fixation, pathogen suppression, product "
        "synthesis) requires reasoning over thousands of interacting variables. "
        "Current flux-balance models are deterministic and single-organism; "
        "they cannot scale to community-level emergence."
    )
    ly = draw_body_text(c, lx, ly, problem, max_chars=52, line_h=13)

    ly -= 10
    draw_label(c, lx, ly, "OUR APPROACH")
    ly -= 13
    approach = (
        "We will train a Graph Neural Network (GNN) on public soil "
        "microbiome datasets (Earth Microbiome Project, NCBI SRA, GOLD). "
        "Nodes = taxa; edges = EcoGrammar relationship type + strength. "
        "Outputs = three community functions: nitrogen cycling efficiency, "
        "carbon sequestration rate, pathogen suppression index. "
        "Benchmarked against COBRA flux models and shuffled-grammar nulls."
    )
    ly = draw_body_text(c, lx, ly, approach, max_chars=52, line_h=13)

    ly -= 10
    draw_label(c, lx, ly, "HOW IT ADVANCES THE PROJECT")
    ly -= 13
    advance = (
        "This Aim turns EcoGrammar from a vocabulary into a predictive engine. "
        "A validated GNN proves that grammar-based specifications contain "
        "enough information to forecast emergent function — the scientific "
        "claim at the core of SpiralCAD's value proposition."
    )
    draw_body_text(c, lx, ly, advance, max_chars=52, line_h=13)

    # Right column
    rx = 5.4*inch
    box_y = SLIDE_H - 4.5*inch
    draw_box(c, rx, box_y, 4.3*inch, 2.8*inch, DARK_GREEN)
    draw_label(c, rx+0.15*inch, box_y+2.8*inch-0.3*inch,
               "DELIVERABLE", color=ACCENT_GOLD, size=8)
    dy = box_y + 2.8*inch - 0.52*inch
    lines2 = [
        "Validated GNN model achieving ≥75%",
        "accuracy (F1) predicting functional",
        "outcomes from EcoGrammar inputs.",
        "",
        "Statistically outperforms flux-balance",
        "null models (p < 0.05) on held-out",
        "test datasets.",
        "",
        "COMPETITIVE EDGE",
        "First ML model trained in EcoGrammar",
        "space. Directly embeds ecological",
        "intelligence — not just sequence data.",
        "Generates testable hypotheses at scale.",
    ]
    c.setFont("Helvetica", 8.5)
    for ln in lines2:
        if ln == "COMPETITIVE EDGE":
            c.setFont("Helvetica-Bold", 8.5)
            c.setFillColor(ACCENT_GOLD)
        elif ln == "":
            pass
        else:
            c.setFillColor(colors.white)
        c.drawString(rx+0.15*inch, dy, ln)
        dy -= 13
        c.setFont("Helvetica", 8.5)

    c.showPage()

    # ── SLIDE 3: Aim 3 ── SpiralCAD Prototype
    draw_slide_bg(c, 3)
    draw_header(c, 3,
        "Build & Evaluate the SpiralCAD Prototype Design Interface")

    lx, ly = 0.35*inch, SLIDE_H - 1.45*inch

    draw_label(c, lx, ly, "THE PROBLEM")
    ly -= 13
    problem = (
        "Even the best predictive model is worthless without a usable interface. "
        "Current bioinformatics tools require sequence-level expertise to operate "
        "and return molecular outputs that community-scale practitioners — "
        "soil engineers, ecological restoration scientists — cannot act on. "
        "There is no design tool that speaks the language of ecology."
    )
    ly = draw_body_text(c, lx, ly, problem, max_chars=52, line_h=13)

    ly -= 10
    draw_label(c, lx, ly, "OUR APPROACH")
    ly -= 13
    approach = (
        "SpiralCAD alpha: a web-based interface where users specify ecological "
        "goals (e.g., 'high nitrogen fixation, pathogen-suppressive, drought-"
        "tolerant') and relationship constraints via EcoGrammar. The system "
        "returns ranked candidate community compositions with predicted "
        "function scores and uncertainty bounds, displayed as interactive "
        "network visualizations. Evaluated with 10 domain experts "
        "(5 soil ecologists + 5 synthetic biologists) vs. sequence-first workflow."
    )
    ly = draw_body_text(c, lx, ly, approach, max_chars=52, line_h=13)

    ly -= 10
    draw_label(c, lx, ly, "HOW IT ADVANCES THE PROJECT")
    ly -= 13
    advance = (
        "This Aim closes the loop: a working prototype proves commercial "
        "viability and user-need, not just scientific feasibility. Expert "
        "preference data and novel-hypothesis generation rates from the "
        "usability study will be the central evidence for Phase II funding "
        "and early customer acquisition."
    )
    draw_body_text(c, lx, ly, advance, max_chars=52, line_h=13)

    # Right column
    rx = 5.4*inch
    box_y = SLIDE_H - 4.5*inch
    draw_box(c, rx, box_y, 4.3*inch, 2.8*inch, DARK_GREEN)
    draw_label(c, rx+0.15*inch, box_y+2.8*inch-0.3*inch,
               "DELIVERABLE", color=ACCENT_GOLD, size=8)
    dy = box_y + 2.8*inch - 0.52*inch
    lines3 = [
        "Functional SpiralCAD alpha prototype",
        "with documented usability study:",
        "",
        "≥70% expert preference for grammar-",
        "based over blueprint-based design",
        "for community-scale problems.",
        "",
        "≥80% of designs contain ≥1 novel",
        "testable hypothesis not identified",
        "by conventional tools.",
        "",
        "COMPETITIVE EDGE",
        "First design tool where the user",
        "specifies ecological intent, not",
        "molecular sequence.",
    ]
    c.setFont("Helvetica", 8.5)
    for ln in lines3:
        if ln == "COMPETITIVE EDGE":
            c.setFont("Helvetica-Bold", 8.5)
            c.setFillColor(ACCENT_GOLD)
        elif ln == "":
            pass
        else:
            c.setFillColor(colors.white)
        c.drawString(rx+0.15*inch, dy, ln)
        dy -= 13
        c.setFont("Helvetica", 8.5)

    c.showPage()
    c.save()
    print(f"Slide deck written → {path}")
    return path


if __name__ == "__main__":
    aims = build_aims_page()
    deck = build_slide_deck()
    print("\nDone. Files created:")
    print(" •", aims)
    print(" •", deck)
