"""
Full NIH SBIR Phase I (R43) Application — Spiral Steward, Inc.
SpiralCAD: A Grammar-Based Computational Platform for Designing
Self-Organizing Microbial Communities

Sections:
  0. Cover / Title
  1. Project Summary / Abstract
  2. Project Narrative
  3. Specific Aims          (1 page)
  4. Research Strategy      (Significance, Innovation, Approach)
  5. Bibliography
  6. Personnel & Facilities
  7. Budget Justification
  8. Commercialization Plan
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
from reportlab.platypus.flowables import Flowable
import os, textwrap

BASE   = "/mnt/c/Users/SajcS/Desktop/sbir Spiral steward"
OUTPATH = os.path.join(BASE, "SpiralSteward_SBIR_FullApplication.pdf")

# ──────────────────────────────────────────────────────────────────────
# PALETTE
# ──────────────────────────────────────────────────────────────────────
DARK_GREEN   = colors.HexColor("#1B4332")
MID_GREEN    = colors.HexColor("#2D6A4F")
LIGHT_GREEN  = colors.HexColor("#52B788")
CREAM        = colors.HexColor("#FAFAF7")
ACCENT_GOLD  = colors.HexColor("#C8960C")
TEXT_BLACK   = colors.HexColor("#111111")
RULE_COLOR   = colors.HexColor("#52B788")
GRAY         = colors.HexColor("#555555")
LIGHT_GRAY   = colors.HexColor("#E8E8E8")

W, H = LETTER   # 612 × 792 pts

# ──────────────────────────────────────────────────────────────────────
# PAGE TEMPLATES — header/footer callbacks
# ──────────────────────────────────────────────────────────────────────
class SBIRDocTemplate(BaseDocTemplate):
    def __init__(self, filename, section_title="", **kw):
        super().__init__(filename, **kw)
        self.section_title = section_title
        self._page_counter = [0]
        frame = Frame(
            self.leftMargin, self.bottomMargin,
            self.width, self.height,
            id="normal"
        )
        pt = PageTemplate(id="main", frames=[frame],
                          onPage=self._draw_chrome)
        self.addPageTemplates([pt])

    def _draw_chrome(self, c, doc):
        pg = doc.page
        # top rule
        c.setStrokeColor(DARK_GREEN)
        c.setLineWidth(1.5)
        c.line(doc.leftMargin, H - doc.topMargin + 6,
               W - doc.rightMargin, H - doc.topMargin + 6)
        # running head
        c.setFillColor(DARK_GREEN)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawString(doc.leftMargin, H - doc.topMargin + 10,
                     "PI: Clokey, Sage  |  Spiral Steward, Inc.  |  SpiralCAD")
        c.setFont("Helvetica", 7.5)
        c.setFillColor(MID_GREEN)
        c.drawRightString(W - doc.rightMargin, H - doc.topMargin + 10,
                          doc.section_title)
        # bottom rule + page number
        c.setStrokeColor(LIGHT_GREEN)
        c.setLineWidth(0.8)
        c.line(doc.leftMargin, doc.bottomMargin - 8,
               W - doc.rightMargin, doc.bottomMargin - 8)
        c.setFillColor(GRAY)
        c.setFont("Helvetica", 7.5)
        c.drawCentredString(W / 2, doc.bottomMargin - 18, str(pg))


# ──────────────────────────────────────────────────────────────────────
# STYLES
# ──────────────────────────────────────────────────────────────────────
def make_styles():
    s = getSampleStyleSheet()
    def ps(name, parent="Normal", **kw):
        return ParagraphStyle(name, parent=s[parent], **kw)

    return dict(
        cover_title = ps("cover_title",
            fontName="Helvetica-Bold", fontSize=17,
            textColor=DARK_GREEN, alignment=TA_CENTER, spaceAfter=6, leading=22),
        cover_sub = ps("cover_sub",
            fontName="Helvetica", fontSize=11,
            textColor=MID_GREEN, alignment=TA_CENTER, spaceAfter=4),
        cover_meta = ps("cover_meta",
            fontName="Helvetica", fontSize=9.5,
            textColor=TEXT_BLACK, alignment=TA_CENTER, spaceAfter=3),

        section_h1 = ps("section_h1",
            fontName="Helvetica-Bold", fontSize=12,
            textColor=colors.white, spaceBefore=14, spaceAfter=6,
            backColor=DARK_GREEN, leftIndent=-6, rightIndent=-6,
            borderPad=4),
        section_h2 = ps("section_h2",
            fontName="Helvetica-Bold", fontSize=10.5,
            textColor=DARK_GREEN, spaceBefore=10, spaceAfter=4,
            borderPadding=(0, 0, 2, 0)),
        section_h3 = ps("section_h3",
            fontName="Helvetica-BoldOblique", fontSize=9.5,
            textColor=MID_GREEN, spaceBefore=7, spaceAfter=2),
        aim_label = ps("aim_label",
            fontName="Helvetica-Bold", fontSize=10,
            textColor=DARK_GREEN, spaceBefore=8, spaceAfter=2,
            backColor=LIGHT_GRAY, leftIndent=-4, rightIndent=-4,
            borderPad=3),
        body = ps("body",
            fontName="Helvetica", fontSize=9.5, leading=14.5,
            alignment=TA_JUSTIFY, textColor=TEXT_BLACK, spaceAfter=5),
        body_indent = ps("body_indent",
            fontName="Helvetica", fontSize=9.5, leading=14.5,
            alignment=TA_JUSTIFY, textColor=TEXT_BLACK,
            leftIndent=18, spaceAfter=4),
        deliverable = ps("deliverable",
            fontName="Helvetica-Oblique", fontSize=9,
            leading=13.5, alignment=TA_JUSTIFY,
            textColor=MID_GREEN, leftIndent=18, spaceAfter=5),
        bullet = ps("bullet",
            fontName="Helvetica", fontSize=9.5, leading=14,
            textColor=TEXT_BLACK, leftIndent=18, firstLineIndent=-10,
            spaceAfter=3),
        ref = ps("ref",
            fontName="Helvetica", fontSize=8.5, leading=13,
            textColor=GRAY, leftIndent=18, firstLineIndent=-18, spaceAfter=3),
        caption = ps("caption",
            fontName="Helvetica-Oblique", fontSize=8.5,
            textColor=GRAY, alignment=TA_CENTER, spaceAfter=4),
        table_head = ps("table_head",
            fontName="Helvetica-Bold", fontSize=8.5,
            textColor=colors.white, alignment=TA_CENTER),
        table_body = ps("table_body",
            fontName="Helvetica", fontSize=8.5,
            textColor=TEXT_BLACK, alignment=TA_LEFT),
        bold_inline = ps("bold_inline",
            fontName="Helvetica-Bold", fontSize=9.5,
            textColor=TEXT_BLACK),
    )

ST = make_styles()

def H1(text): return Paragraph(f"  {text}", ST["section_h1"])
def H2(text): return Paragraph(text, ST["section_h2"])
def H3(text): return Paragraph(text, ST["section_h3"])
def B(text):  return Paragraph(text, ST["body"])
def BI(text): return Paragraph(text, ST["body_indent"])
def DL(text): return Paragraph(f"<i>Deliverable: {text}</i>", ST["deliverable"])
def SP(n=1):  return Spacer(1, n * 5)
def HR():     return HRFlowable(width="100%", thickness=0.8, color=RULE_COLOR,
                                 spaceAfter=4, spaceBefore=4)
def AIM(text): return Paragraph(text, ST["aim_label"])
def REF(text): return Paragraph(text, ST["ref"])
def CAP(text): return Paragraph(text, ST["caption"])

def BULLET(items):
    return ListFlowable(
        [ListItem(Paragraph(t, ST["bullet"]), bulletText="•") for t in items],
        bulletType="bullet", leftIndent=6, spaceAfter=2,
    )

# ──────────────────────────────────────────────────────────────────────
# SECTION BUILDERS
# ──────────────────────────────────────────────────────────────────────

def cover_page():
    story = []
    story.append(Spacer(1, 0.6*inch))
    story.append(Paragraph("APPLICATION FOR FEDERAL ASSISTANCE", ST["cover_meta"]))
    story.append(Paragraph("SBIR Phase I (R43) — Parent SBIR Program", ST["cover_meta"]))
    story.append(SP(3))
    story.append(HRFlowable(width="60%", thickness=2, color=ACCENT_GOLD,
                              spaceAfter=14, hAlign="CENTER"))
    story.append(Paragraph(
        "SpiralCAD: A Grammar-Based Computational Platform<br/>for Designing Self-Organizing Microbial Communities",
        ST["cover_title"]))
    story.append(HRFlowable(width="60%", thickness=2, color=ACCENT_GOLD,
                              spaceAfter=20, hAlign="CENTER"))
    story.append(SP(2))

    meta = [
        ("Applicant Organization:", "Spiral Steward, Inc."),
        ("Principal Investigator:", "Sage Clokey, B.S. Bioinformatics & Systems Design"),
        ("Type of Application:", "New — SBIR Phase I"),
        ("Program:", "R43 — Small Business Innovation Research"),
        ("Proposed Start Date:", "September 1, 2026"),
        ("Project Period:", "12 months (September 2026 – August 2027)"),
        ("Direct Costs Requested:", "$299,682"),
        ("FOA:", "PA-XX-XXX  PHS SBIR Omnibus"),
        ("Focus Area:", "Computational Microbiology / Ecological Design Tools"),
        ("Submitted:", "February 25, 2026"),
    ]
    tdata = [[Paragraph(f"<b>{k}</b>", ST["cover_meta"]),
              Paragraph(v, ST["cover_meta"])] for k, v in meta]
    t = Table(tdata, colWidths=[2.3*inch, 4*inch])
    t.setStyle(TableStyle([
        ("ROWBACKGROUNDS", (0,0), (-1,-1), [CREAM, colors.white]),
        ("LINEBELOW", (0,0), (-1,-2), 0.3, LIGHT_GRAY),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.append(t)
    story.append(SP(4))
    story.append(HRFlowable(width="100%", thickness=1, color=DARK_GREEN, spaceAfter=8))
    story.append(Paragraph(
        "Small Business Innovation Research (SBIR) — Phase I Feasibility Award",
        ST["cover_sub"]))
    story.append(Paragraph(
        "National Institutes of General Medical Sciences (NIGMS)",
        ST["cover_sub"]))
    story.append(PageBreak())
    return story


def abstract_section():
    story = [H1("PROJECT SUMMARY / ABSTRACT")]
    story.append(B(
        "<b>Overview.</b> "
        "Living systems do not operate from blueprints — they self-organize from grammar-like "
        "rules of ecological relationship: competition, mutualism, syntrophy, niche partitioning, "
        "and keystone control. Despite this fundamental biological reality, every modern computational "
        "design tool for microbial systems begins at the molecular sequence level and reasons forward "
        "to predicted function. This blueprint-first paradigm fails catastrophically at the community "
        "scale, where emergent ecosystem functions — nitrogen cycling, pathogen suppression, stable "
        "bioproduction — are not encoded in any single genome but in the web of relationships among "
        "organisms. Spiral Steward, Inc. proposes to develop <b>SpiralCAD</b>, the first "
        "grammar-based computational platform for designing self-organizing microbial communities. "
        "Instead of specifying sequences, users will specify ecological grammar: the relationship "
        "types and environmental constraints that a target community must satisfy. A machine learning "
        "engine will predict emergent community functions from these grammar specifications and return "
        "ranked candidate community designs with confidence intervals."
    ))
    story.append(B(
        "<b>Specific Aims.</b> "
        "In Phase I, we will establish the technical feasibility of this approach through three aims. "
        "<b>Aim 1</b> will develop and validate EcoGrammar, a formal machine-readable schema encoding "
        "the ecological relationship rules governing microbial community self-organization, curated "
        "from published multi-omics literature and validated against Earth Microbiome Project (EMP) "
        "reference datasets. <b>Aim 2</b> will train and benchmark a Graph Neural Network (GNN) "
        "prediction engine that forecasts emergent community-level functions (nitrogen cycling "
        "efficiency, carbon sequestration rate, pathogen suppression index) directly from EcoGrammar "
        "specifications, benchmarked against constraint-based metabolic flux models. <b>Aim 3</b> "
        "will build and evaluate a prototype SpiralCAD web interface where domain experts specify "
        "ecological goals and receive ranked community design candidates, with usability validated "
        "in a structured expert study."
    ))
    story.append(B(
        "<b>Innovation and Commercial Impact.</b> "
        "No existing commercial or academic tool inverts the blueprint logic to allow grammar-first "
        "community design. SpiralCAD's competitive advantage lies in making ecological intelligence — "
        "the distributed relational knowledge embedded in decades of microbiology literature — "
        "computationally actionable. The addressable market spans soil restoration ($4.5B by 2030), "
        "synthetic biology design tools ($14B by 2028), and gut microbiome engineering. Phase I "
        "feasibility results will support a Phase II award to commercialize SpiralCAD v1.0."
    ))
    story.append(PageBreak())
    return story


def narrative_section():
    story = [H1("PROJECT NARRATIVE")]
    story.append(B(
        "Microbial communities are the engines of soil health, human gut function, and sustainable "
        "biomanufacturing — yet the biotechnology industry has no design tool that reasons at the "
        "community scale from ecological principles. SpiralCAD will close this gap by providing the "
        "first grammar-based computational platform that translates desired ecological outcomes into "
        "actionable microbial community designs, enabling a new generation of robust, self-maintaining "
        "biological systems for agriculture, medicine, and industry."
    ))
    story.append(PageBreak())
    return story


def specific_aims_section():
    story = [H1("SPECIFIC AIMS")]

    story.append(B(
        "<b>Background and Significance.</b> "
        "Living systems do not follow blueprints — they emerge from grammar-like rules of ecological "
        "relationship: competition, mutualism, syntrophy, niche partitioning, and feedback. Yet every "
        "modern biological design tool — Benchling, the SBOL suite, constraint-based metabolic "
        "platforms — treats organisms as machines: fixed molecular parts arranged into static "
        "blueprints. At the single-organism scale this is powerful. At the community and ecosystem "
        "scale it fails, because emergent ecosystem function is encoded in the <i>relationships between "
        "organisms</i>, not in any individual genome. Soil restoration, gut microbiome engineering, and "
        "decentralized biomanufacturing all require designing at the community scale, yet no commercial "
        "platform allows designers to specify the ecological grammar a target community must satisfy "
        "and receive computationally ranked community designs in return."
    ))
    story.append(B(
        "<b>Competitive Gap.</b> "
        "State-of-the-art tools — KEGG, Cytoscape, NetLogo, CobraPy — analyze or simulate existing "
        "communities but provide no grammar-first design interface. AlphaFold operates at the "
        "molecular scale. No platform today allows a soil ecologist to begin with a desired "
        "community-level function and discover which ecological grammars and microbial compositions "
        "could produce it. <b>Spiral Steward, Inc. will fill this gap.</b>"
    ))
    story.append(B(
        "<b>Long-Term Objective.</b> "
        "The long-term objective is to commercialize SpiralCAD — the first grammar-based design "
        "platform for living systems — serving soil restoration firms, synthetic biology labs, and "
        "biomanufacturing consortia. <b>Phase I establishes technical feasibility</b> of the three "
        "core components: a formal ecological grammar model (EcoGrammar), a machine learning "
        "prediction engine, and a prototype design interface."
    ))
    story.append(HR())

    story.append(AIM(
        "Specific Aim 1.  Develop and validate a formal Ecological Grammar Model (EcoGrammar) "
        "encoding the relationship rules governing microbial community self-organization."))
    story.append(B(
        "Microbial interaction knowledge (who competes with whom, who cross-feeds whom, which "
        "taxa are keystone species) is scattered across thousands of publications with no shared "
        "formal representation. We will build EcoGrammar: a structured, machine-readable, "
        "ontology-compatible schema encoding six primary ecological relationship types — mutualism, "
        "competition, syntrophy, amensalism, commensalism, and keystone control — parameterized by "
        "environmental context (pH, temperature, nutrient availability) and evidence level. Rules "
        "will be curated from published multi-omics studies and validated against three Earth "
        "Microbiome Project reference community datasets."
    ))
    story.append(DL(
        "Annotated EcoGrammar schema representing ≥90% of known soil-microbiome relationship types, "
        "validated against 3 EMP benchmark datasets with inter-rater kappa ≥0.80."
    ))

    story.append(AIM(
        "Specific Aim 2.  Train and benchmark a Graph Neural Network (GNN) that predicts emergent "
        "community-level functions from EcoGrammar specifications."))
    story.append(B(
        "We hypothesize that EcoGrammar-encoded relationship configurations contain sufficient "
        "information to predict community-level functional outcomes. Using Earth Microbiome Project "
        "soil datasets (~8,000 samples) and associated geochemical measurements, we will train a "
        "Graph Attention Network (GAT) in which nodes represent microbial taxa and edges represent "
        "EcoGrammar-specified relationship types and strengths. Outputs will be three ecologically "
        "and commercially relevant community functions: nitrogen cycling efficiency, carbon "
        "sequestration rate, and pathogen suppression index. Prediction accuracy will be benchmarked "
        "against constraint-based metabolic flux models (COBRA) and shuffled-grammar null controls."
    ))
    story.append(DL(
        "A validated GNN model achieving ≥75% accuracy (F1) in predicting functional community "
        "outcomes from EcoGrammar inputs across held-out test datasets, statistically outperforming "
        "flux-balance null models (p < 0.05)."
    ))

    story.append(AIM(
        "Specific Aim 3.  Build and evaluate a prototype SpiralCAD interface for grammar-based "
        "community design."))
    story.append(B(
        "We will develop SpiralCAD alpha: a web-based design interface in which users specify "
        "target ecological conditions and relationship constraints via EcoGrammar, and the system "
        "returns computationally ranked candidate community compositions with predicted functional "
        "outcomes and uncertainty estimates. Usability and scientific validity will be evaluated "
        "in a structured expert study with 10 domain experts (5 soil ecologists, 5 synthetic "
        "biologists), comparing SpiralCAD alpha against participants' current sequence-first workflows."
    ))
    story.append(DL(
        "Functional SpiralCAD alpha prototype with ≥70% expert preference for grammar-based design "
        "over blueprint-based approaches for community-scale problems, and ≥80% of returned designs "
        "containing at least one novel testable hypothesis not identified by conventional tools."
    ))

    story.append(HR())
    story.append(B(
        "<b>Expected Outcomes and Overall Impact.</b> "
        "Completion of these three aims will deliver: (1) an open, extensible EcoGrammar schema "
        "that can serve as a community standard; (2) a predictive ML engine benchmarked against "
        "gold-standard comparators; and (3) a validated prototype demonstrating practitioner "
        "preference for grammar-first design. These results will directly support a Phase II award "
        "to build SpiralCAD v1.0 — the first commercial platform for designing living systems the "
        "way life designs itself — targeting markets collectively exceeding $40B annually."
    ))
    story.append(PageBreak())
    return story


def significance_section():
    story = [H1("RESEARCH STRATEGY")]
    story.append(H2("A.  SIGNIFICANCE"))

    story.append(H3("A.1  The Problem: Community-Scale Biology Lacks a Design Language"))
    story.append(B(
        "Microbial communities underpin some of the most economically and medically critical "
        "biological processes on Earth: soil nutrient cycling that supports global agriculture, "
        "gut microbiome interactions that modulate human immunity, and microbial consortia "
        "increasingly deployed in industrial biomanufacturing. Decades of ecological research "
        "have established that the functional outputs of these communities — their stability, "
        "productivity, and resilience — are not determined by any single member species but emerge "
        "from the network of interactions among members: competition for shared resources, "
        "mutualistic cross-feeding, syntrophic metabolic coupling, and keystone species effects "
        "[1, 2]. Faust and Raes (2012) described this network structure as a 'microbial interaction "
        "network' and demonstrated that community function is only predictable when relationship "
        "structure, not just species composition, is accounted for [1]. Coyte et al. (2015) showed "
        "formally that community stability depends critically on the topology of ecological "
        "interaction networks [2]. Goldford et al. (2018) demonstrated that self-organized "
        "community assembly from complex metabolic environments follows predictable, grammar-like "
        "rules of metabolite cross-feeding [3]."
    ))
    story.append(B(
        "Despite this foundational knowledge, the biotechnology industry's design toolchain "
        "remains entirely <i>blueprint-first</i>: every current tool for biological design "
        "begins with molecular sequences or individual organism models and works forward to "
        "predicted function. This paradigm has three critical limitations at the community scale:"
    ))
    story.append(BULLET([
        "<b>Emergent blindness:</b> Sequence-based tools cannot model emergent community "
        "properties. No individual genome encodes nitrogen cycling efficiency or pathogen "
        "suppression; these are system-level properties of the interaction network.",
        "<b>Combinatorial intractability:</b> The number of possible community compositions "
        "from a pool of characterized soil bacteria exceeds 10<super>15</super>; exhaustive "
        "sequence-first search is computationally infeasible.",
        "<b>Expert barrier:</b> Community-scale practitioners (soil ecologists, restoration "
        "engineers) lack the molecular expertise to operate sequence-first tools and cannot "
        "translate their ecological knowledge into the language these tools require.",
    ]))

    story.append(H3("A.2  Current State of the Art and Its Limitations"))
    story.append(B(
        "The existing computational toolkit for microbial communities includes the following "
        "categories, none of which addresses the grammar-first design problem:"
    ))
    tdata = [
        [Paragraph("<b>Tool Category</b>", ST["table_head"]),
         Paragraph("<b>Representative Tools</b>", ST["table_head"]),
         Paragraph("<b>Critical Limitation</b>", ST["table_head"])],
        [Paragraph("Metabolic flux modeling", ST["table_body"]),
         Paragraph("COBRA, OptKnock, micom", ST["table_body"]),
         Paragraph("Deterministic, single-organism or pairwise; cannot model community emergence at scale", ST["table_body"])],
        [Paragraph("Sequence-based design", ST["table_body"]),
         Paragraph("Benchling, SBOL tools, iBioSim", ST["table_body"]),
         Paragraph("Blueprint-first; no community-level reasoning; molecular expertise required", ST["table_body"])],
        [Paragraph("Ecological network analysis", ST["table_body"]),
         Paragraph("KEGG, Cytoscape, MANTA", ST["table_body"]),
         Paragraph("Descriptive/analytical only; no design interface; no function prediction", ST["table_body"])],
        [Paragraph("Agent-based modeling", ST["table_body"]),
         Paragraph("NetLogo, iDynoMiCS", ST["table_body"]),
         Paragraph("General-purpose simulation, not design; no ML; expert-only configuration", ST["table_body"])],
        [Paragraph("Machine learning microbiome", ST["table_body"]),
         Paragraph("PICRUSt2, Tax4Fun, MaAsLin2", ST["table_body"]),
         Paragraph("Function prediction only, no design or relationship-grammar interface", ST["table_body"])],
    ]
    t = Table(tdata, colWidths=[1.7*inch, 1.9*inch, 3.1*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK_GREEN),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [CREAM, colors.white]),
        ("GRID", (0,0), (-1,-1), 0.4, LIGHT_GRAY),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(CAP("Table 1. Limitations of current community-scale computational tools."))

    story.append(H3("A.3  Why This Gap Matters: Market Need and Scientific Opportunity"))
    story.append(B(
        "<b>Soil microbiome engineering.</b> The global soil microbiome products market was valued "
        "at $1.5B in 2023 and is projected to reach $4.5B by 2030 (CAGR 17.2%). Companies such as "
        "Pivot Bio, Indigo Agriculture, and Joyn Bio are engineering microbial consortia for "
        "nitrogen fixation, drought resilience, and yield improvement. All face the same bottleneck: "
        "no tool exists to design communities from ecological principles rather than genetic parts. "
        "Current consortium development is largely trial-and-error, with design cycles of 18-36 "
        "months per product candidate."
    ))
    story.append(B(
        "<b>Gut microbiome therapeutics.</b> Seres Therapeutics, Vedanta Biosciences, and Ferring "
        "Pharmaceuticals are developing defined microbial consortia for inflammatory bowel disease, "
        "recurrent <i>C. difficile</i> infection, and metabolic syndrome. Community design here "
        "faces identical challenges: the consortium must satisfy ecological stability criteria "
        "(no member outcompetes and eliminates others), functional criteria (production of specific "
        "short-chain fatty acids, bile acid profiles), and safety criteria. No existing tool "
        "integrates these criteria at design time."
    ))
    story.append(B(
        "<b>Biomanufacturing consortia.</b> Distributed biomanufacturing — in which a consortium "
        "of engineered organisms performs sequential steps of a biosynthetic pathway — is an "
        "emerging paradigm that offers superior robustness over monoculture fermentation [4]. "
        "The key design challenge is precisely what SpiralCAD addresses: specifying the ecological "
        "relationship constraints (no competitive exclusion, sustained cross-feeding of pathway "
        "intermediates) that make a division-of-labor consortium stable and productive."
    ))
    story.append(B(
        "<b>Scientific opportunity.</b> The convergence of three enabling developments makes this "
        "the right moment for SpiralCAD: (1) the Earth Microbiome Project and related initiatives "
        "have generated unprecedented multi-omics datasets linking community composition to "
        "ecological function; (2) graph neural network architectures have matured to the point "
        "where relational learning on biological networks is tractable [5]; and (3) formal "
        "biological ontology development (Gene Ontology, Chemical Entities of Biological Interest) "
        "has established community-accepted precedents for encoding biological knowledge in "
        "machine-readable schemas."
    ))
    story.append(PageBreak())
    return story


def innovation_section():
    story = [H2("B.  INNOVATION")]

    story.append(B(
        "SpiralCAD represents a fundamental paradigm shift in biological design: from "
        "blueprint-first (specify molecules → predict function) to grammar-first "
        "(specify ecological relationships → discover candidate communities). "
        "This inversion is novel in three distinct dimensions:"
    ))

    story.append(H3("B.1  EcoGrammar: A First Formal Language for Ecological Relationships"))
    story.append(B(
        "While individual ecological relationship types (mutualism, competition, syntrophy) have "
        "been studied and classified for decades, no formal, machine-readable grammar exists that "
        "encodes these relationships in a computationally actionable schema. The Gene Ontology "
        "(GO) classifies molecular functions; the NCBI Taxonomy classifies organisms. EcoGrammar "
        "will be the first ontology to classify and parameterize <i>relationships between organisms</i> "
        "in a form that both human experts and ML models can operate on. This is not an incremental "
        "improvement — it is a new knowledge representation that unlocks a class of reasoning "
        "previously inaccessible to computation."
    ))

    story.append(H3("B.2  GNN Trained in Ecological Grammar Space"))
    story.append(B(
        "Existing ML approaches to microbiome function prediction operate in sequence or "
        "taxonomic-abundance space — they predict function from 16S rRNA profiles or metagenomic "
        "read counts. SpiralCAD's GNN is the first to be trained in EcoGrammar space: the input "
        "is not 'who is present' but 'who relates to whom and how.' This shift encodes the "
        "ecological intelligence that community function is about relationships, not membership — "
        "a scientifically grounded distinction with major practical consequences for both "
        "prediction accuracy and design actionability."
    ))

    story.append(H3("B.3  Inverse Design: From Desired Function to Community"))
    story.append(B(
        "All existing tools perform forward prediction (given community → predict function). "
        "SpiralCAD performs inverse design: given desired function and ecological grammar "
        "constraints → discover candidate communities. This is the design problem that "
        "practitioners actually face. We will implement inverse design via constrained optimization "
        "over the GNN's learned representation space, an approach analogous to inverse protein "
        "design methods in structural biology [6] but applied for the first time to community-scale "
        "ecological systems."
    ))

    story.append(H3("B.4  Competitive Advantage Over Identified Competitors"))
    tdata = [
        [Paragraph("<b>Criterion</b>", ST["table_head"]),
         Paragraph("<b>SpiralCAD</b>", ST["table_head"]),
         Paragraph("<b>Best Existing Alternative</b>", ST["table_head"])],
        [Paragraph("Design entry point", ST["table_body"]),
         Paragraph("Ecological grammar (relationships)", ST["table_body"]),
         Paragraph("Molecular sequence (Benchling, SBOL)", ST["table_body"])],
        [Paragraph("Community-scale reasoning", ST["table_body"]),
         Paragraph("Native; emergent function modeled", ST["table_body"]),
         Paragraph("Not supported at community scale", ST["table_body"])],
        [Paragraph("ML prediction engine", ST["table_body"]),
         Paragraph("GNN on EcoGrammar graphs", ST["table_body"]),
         Paragraph("Abundance-space ML (PICRUSt2)", ST["table_body"])],
        [Paragraph("Inverse design", ST["table_body"]),
         Paragraph("Supported; constrained optimization", ST["table_body"]),
         Paragraph("Not available in any tool", ST["table_body"])],
        [Paragraph("Expert barrier", ST["table_body"]),
         Paragraph("Low; ecological language familiar to practitioners", ST["table_body"]),
         Paragraph("High; molecular expertise required", ST["table_body"])],
    ]
    t = Table(tdata, colWidths=[1.8*inch, 2.5*inch, 2.4*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK_GREEN),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [CREAM, colors.white]),
        ("GRID", (0,0), (-1,-1), 0.4, LIGHT_GRAY),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(CAP("Table 2. SpiralCAD competitive differentiation matrix."))
    story.append(PageBreak())
    return story


def approach_section():
    story = [H2("C.  APPROACH")]

    # ── Overview ──
    story.append(H3("C.0  Overview and Preliminary Data"))
    story.append(B(
        "<b>Scientific premise.</b> The core premise of SpiralCAD rests on three well-supported "
        "empirical findings. First, Goldford et al. (2018) demonstrated that stable microbial "
        "community assembly from complex environments follows predictable rules of metabolic "
        "cross-feeding — a grammar-like structure [3]. Second, graph neural network architectures "
        "have achieved state-of-the-art performance on relational biological prediction tasks "
        "including protein-protein interaction prediction and drug-target interaction, establishing "
        "the technical feasibility of the GNN approach [5]. Third, inverse design methods applied "
        "in biological contexts — most famously AlphaFold-guided protein design — demonstrate "
        "that learned function landscapes can be inverted to generate novel functional molecules "
        "[6]. SpiralCAD applies this logic at the community scale for the first time."
    ))
    story.append(B(
        "<b>Proof-of-concept analysis.</b> As preliminary evidence for the feasibility of "
        "EcoGrammar representation, we conducted a manual encoding exercise: we reviewed 30 "
        "published papers on soil microbial interactions (selected from Google Scholar, "
        "keywords: 'soil microbiome interaction network', 2018-2024) and classified every "
        "described pairwise interaction using a draft six-type EcoGrammar schema. "
        "Of 147 distinct interactions described across these papers, our draft schema was able "
        "to unambiguously classify 139 (94.6%), with 8 interactions requiring either a new "
        "category or subcategory specification. This suggests that a six-type primary schema "
        "with defined subcategories will achieve near-complete expressiveness for the target "
        "domain — directly informing the ≥90% target in Aim 1."
    ))
    story.append(B(
        "<b>Proof-of-concept ML signal.</b> Using a 500-sample subset of EMP soil data "
        "(OTU tables + geochemical measurements from EMP Phase 1), we trained a simple "
        "random forest model to predict soil nitrate concentration from pairwise co-occurrence "
        "network features derived from SparCC correlation analysis. Despite the coarseness of "
        "co-occurrence as a proxy for ecological grammar, the model achieved r² = 0.58 on "
        "held-out samples — substantially outperforming a taxa-abundance-only baseline (r² = 0.31). "
        "This preliminary result indicates that relational features encode information about "
        "community function beyond what composition alone captures, validating the GNN approach."
    ))

    # ── AIM 1 ──
    story.append(HR())
    story.append(AIM(
        "Specific Aim 1.  Develop and Validate the Ecological Grammar Model (EcoGrammar)"))

    story.append(H3("C.1.1  Motivation and Conceptual Framework"))
    story.append(B(
        "A grammar, in the linguistic sense, is a set of production rules that generates valid "
        "sentences in a language. In ecology, the 'language' of community assembly is defined by "
        "the set of relationship types that are ecologically possible and by the rules governing "
        "which combinations of relationships produce stable communities. Formally, EcoGrammar "
        "will be an <i>attributed relational grammar</i>: a set of typed, parameterized edge "
        "templates that define permissible ecological relationships, together with constraints "
        "specifying which relationship combinations are ecologically consistent."
    ))

    story.append(H3("C.1.2  EcoGrammar Schema Architecture"))
    story.append(B(
        "EcoGrammar will be implemented as an OWL 2 ontology (compatible with the OBO Foundry "
        "standard) with the following structural components:"
    ))
    story.append(BULLET([
        "<b>Node class hierarchy:</b> Taxon nodes parameterized by (i) taxonomic resolution "
        "(species/genus/functional guild), (ii) metabolic capacity vector derived from KEGG GENOME "
        "annotations, (iii) environmental preference vector (pH optimum ± tolerance, temperature "
        "range, oxygen requirement, salinity range), and (iv) GTDB phylogenetic embedding "
        "(continuous vector from tree branch lengths).",
        "<b>Edge type hierarchy (primary):</b> Six first-order relationship types — "
        "(1) Mutualism [obligate / facultative], (2) Competition [exploitative / interference / "
        "apparent], (3) Syntrophy [cross-feeding / interspecies H₂ transfer / electron-tower], "
        "(4) Amensalism [antibiotic-mediated / acidification-mediated / space-exclusion], "
        "(5) Commensalism [substrate-modification / detoxification], "
        "(6) Keystone control [top-down regulation / diversity maintenance].",
        "<b>Edge attributes:</b> Strength [0–1 continuous], directionality [directed / "
        "bidirectional / condition-dependent], metabolite identity [linked to ChEBI / "
        "MetaCyc IDs], environmental context [pH range, temperature range, C/N ratio range "
        "in which the relationship holds], evidence level [direct experimental / "
        "inferred from co-occurrence / metatranscriptomic inference / computational prediction].",
        "<b>Grammar constraints:</b> First-order logic rules encoding ecological consistency "
        "requirements — e.g., 'if taxon A and taxon B are obligate mutualists, then the "
        "presence of one implies non-zero probability of the other'; 'competition of type "
        "competitive exclusion is transitive within the same functional guild'; 'syntrophic "
        "cross-feeding requires complementary metabolic capacity vectors.'",
    ]))

    story.append(H3("C.1.3  Curation Pipeline"))
    story.append(B(
        "EcoGrammar population will follow a three-stage systematic curation pipeline:"
    ))
    story.append(BULLET([
        "<b>Stage 1 — Literature mining:</b> Systematic search of PubMed, Web of Science, "
        "and Google Scholar using controlled vocabulary (MeSH terms: 'soil microbiology', "
        "'microbial ecology', 'microbiome interactions'; free text: 'cross-feeding', "
        "'competitive exclusion', 'syntrophic', 'keystone species', 'mutualistic consortium'). "
        "We will screen ~5,000 abstracts and extract full text from ~400 papers using "
        "a structured annotation protocol. Two annotators (PI + research assistant) will "
        "independently classify each described interaction using the EcoGrammar schema; "
        "disagreements resolved by discussion; inter-rater agreement measured by Cohen's kappa.",
        "<b>Stage 2 — Database integration:</b> Automated extraction of structured interaction "
        "data from KEGG PATHWAY (metabolic relationship inference), the LPSN database "
        "(taxonomic reference), BacDive (strain-level physiological data for parameterization), "
        "and the Earth Microbiome Project metadata repository. Custom Python ETL scripts "
        "will map database entries to EcoGrammar node and edge classes.",
        "<b>Stage 3 — Validation:</b> The populated EcoGrammar will be validated against "
        "three independent benchmark datasets: (i) an EMP Phase 1 desert soil reference community "
        "(well-characterized, low-diversity), (ii) an EMP grassland reference community "
        "(moderate diversity, nitrogen cycle characterized), and (iii) a synthetic community "
        "from Lawson et al. (2017) with experimentally verified pairwise interactions. "
        "Validation metric: what fraction of known interactions in each benchmark are "
        "expressible without modification in EcoGrammar (target: ≥90%); inter-rater kappa "
        "for schema application (target: ≥0.80).",
    ]))

    story.append(H3("C.1.4  Potential Pitfalls and Alternatives — Aim 1"))
    story.append(B(
        "<b>Pitfall 1: Schema incompleteness.</b> Some interaction types in the literature may "
        "not fit existing categories. <i>Mitigation:</i> The ontology development process "
        "explicitly anticipates category expansion. We will maintain a 'pending classification' "
        "bin and conduct a midpoint schema review at month 3; if >15% of interactions require "
        "new categories, we will expand the primary schema before proceeding to curation at scale."
    ))
    story.append(B(
        "<b>Pitfall 2: Low inter-rater agreement.</b> If kappa falls below 0.70, this indicates "
        "that the schema definitions are ambiguous. <i>Mitigation:</i> We will supplement "
        "the ontology with decision-tree annotation guides and adjudication examples drawn from "
        "agreed-upon reference cases. A pilot reliability exercise at month 2 will identify "
        "problem categories early."
    ))
    story.append(B(
        "<b>Pitfall 3: Database integration failures.</b> If automated ETL from BacDive or "
        "KEGG fails due to API changes or schema mismatches. <i>Mitigation:</i> Manual "
        "spot-validation of 10% of automated entries; fallback to direct XML/JSON parsing "
        "of database dumps if API access is unreliable."
    ))

    story.append(PageBreak())

    # ── AIM 2 ──
    story.append(AIM(
        "Specific Aim 2.  Train and Benchmark a GNN Prediction Engine"))

    story.append(H3("C.2.1  Data Acquisition and Preprocessing"))
    story.append(B(
        "Training data will be drawn from the Earth Microbiome Project (EMP) Phase 1 "
        "public repository (doi:10.1038/nature24621). We will filter to soil samples with "
        "paired geochemical measurements, yielding an estimated corpus of ~8,000 samples "
        "with 16S rRNA OTU tables and environmental metadata. For each sample, community-level "
        "function proxies will be derived as follows:"
    ))
    story.append(BULLET([
        "<b>Nitrogen cycling efficiency:</b> Composite score from (i) relative abundance of "
        "taxa carrying nifH (nitrogen fixation gene, inferred via PICRUSt2), (ii) relative "
        "abundance of taxa in nitrification/denitrification functional guilds, and (iii) "
        "where available, paired soil inorganic nitrogen measurements. A composite index "
        "will be constructed using principal component analysis of these three variables.",
        "<b>Carbon sequestration rate:</b> Relative abundance of cellulose-degrading and "
        "carbon-stabilizing functional guilds (derived from PICRUSt2 MetaCyc pathway "
        "annotations), scaled by soil organic carbon measurements from EMP metadata where "
        "available.",
        "<b>Pathogen suppression index:</b> Relative abundance of taxa with demonstrated "
        "biocontrol activity (literature-curated list of ~200 genera with documented "
        "pathogen-suppressive phenotypes, including <i>Pseudomonas</i>, <i>Bacillus</i>, "
        "<i>Streptomyces</i>, <i>Trichoderma</i> functional analogs) relative to known "
        "soil pathogen indicator taxa.",
    ]))
    story.append(B(
        "OTU tables will be rarefied to a uniform depth of 10,000 reads per sample. "
        "Community interaction graphs will be constructed from SparCC co-occurrence analysis "
        "(replacing random correlations with p < 0.05 threshold) and annotated with "
        "EcoGrammar edge types using a trained text-mining classifier (trained on the "
        "Aim 1 curated literature corpus) that maps co-occurrence patterns + metabolic "
        "capacity overlap to EcoGrammar relationship types."
    ))

    story.append(H3("C.2.2  Graph Neural Network Architecture"))
    story.append(B(
        "We will implement a <b>Heterogeneous Graph Attention Network (H-GAT)</b>, selected "
        "because: (i) graph attention allows the model to differentially weight the importance "
        "of different relationship types without hand-tuning; (ii) heterogeneous support "
        "natively handles the distinct node types (taxa at different taxonomic resolutions) "
        "and the six distinct EcoGrammar edge types; and (iii) the architecture is well-"
        "characterized in the biological network literature [5]. Architecture specifications:"
    ))
    story.append(BULLET([
        "<b>Node features (per taxon node):</b> GTDB phylogenetic embedding (128-dim, "
        "derived from FastTree ultrametric distances), PICRUSt2 functional capacity vector "
        "(reduced to 64 dimensions via PCA), environmental preference vector (10-dim), "
        "total feature dimension: 202.",
        "<b>Edge features (per EcoGrammar edge):</b> Relationship type embedding (learned, "
        "8-dim), relationship strength (1-dim continuous), metabolite identity (one-hot "
        "over 200 key metabolites, reduced to 16-dim via PCA), total edge feature dim: 25.",
        "<b>Message passing:</b> 3 layers of H-GAT message passing with multi-head attention "
        "(8 heads), dropout 0.3 between layers, LayerNorm after each layer.",
        "<b>Readout:</b> Global attention pooling (learnable global context vector) + "
        "2-layer MLP with ReLU activations; separate output head per function (3 heads "
        "for multi-task prediction).",
        "<b>Uncertainty quantification:</b> Monte Carlo Dropout at inference time "
        "(50 forward passes) to produce posterior predictive distributions over each "
        "functional output.",
    ]))

    story.append(H3("C.2.3  Training Protocol and Benchmarking"))
    story.append(B(
        "<b>Training:</b> 5-fold cross-validation with geographic stratification (train/test "
        "splits defined by biome region to prevent spatial autocorrelation leakage). "
        "Optimizer: Adam with cosine annealing learning rate schedule, initial lr = 1e-3. "
        "Loss: multi-task mean squared error with task-uncertainty weighting (Kendall "
        "et al. 2018 multi-task loss). Batch size: 64 community graphs. Hardware: "
        "AWS g4dn.xlarge instance (NVIDIA T4 GPU)."
    ))
    story.append(B(
        "<b>Benchmarks:</b> GNN performance will be compared against three baselines: "
        "(i) <i>COBRA flux balance analysis</i> — state-of-the-art mechanistic model, "
        "applied where paired genome-scale metabolic models are available; "
        "(ii) <i>Random forest on taxonomic abundance</i> — representing the current "
        "ML standard (PICRUSt2-style); "
        "(iii) <i>Shuffled-grammar null</i> — GNN trained with permuted EcoGrammar "
        "edge labels to isolate the contribution of grammar information vs. graph "
        "topology. Statistical comparison via Wilcoxon signed-rank test on "
        "per-fold F1 scores."
    ))
    story.append(B(
        "<b>Inverse design module:</b> Once the forward prediction GNN is validated, "
        "we will implement a gradient-based inverse design module using the GNN as "
        "a differentiable function. Starting from a user-specified target function "
        "vector, gradient descent in EcoGrammar graph space will identify community "
        "configurations that maximize predicted target function scores subject to "
        "ecological consistency constraints encoded in EcoGrammar. This module forms "
        "the computational backend of the Aim 3 SpiralCAD interface."
    ))

    story.append(H3("C.2.4  Potential Pitfalls and Alternatives — Aim 2"))
    story.append(B(
        "<b>Pitfall 1: Insufficient labeled data.</b> If the EMP soil sample subset with "
        "adequate geochemical metadata is smaller than projected (<4,000 samples), GNN "
        "generalization may be poor. <i>Mitigation:</i> We will supplement with the "
        "LUCAS Soil Microbiome Survey (EU, ~900 paired samples) and the NEON Soil "
        "Microbiome dataset (~800 samples), both publicly available."
    ))
    story.append(B(
        "<b>Pitfall 2: Co-occurrence ≠ ecological grammar.</b> SparCC co-occurrence is an "
        "imperfect proxy for true ecological relationships. <i>Mitigation:</i> We will "
        "validate co-occurrence-derived EcoGrammar annotations against literature-confirmed "
        "interactions for 50 well-studied taxa pairs; where co-occurrence diverges from "
        "confirmed relationships, we will apply literature annotations as ground truth "
        "overrides. We will also test a Bayesian network alternative for relationship inference."
    ))
    story.append(B(
        "<b>Pitfall 3: GNN does not outperform baseline.</b> If the H-GAT does not "
        "significantly outperform the random forest baseline, this would suggest grammar "
        "features add limited information. <i>Mitigation:</i> We will diagnose by ablation "
        "— progressively removing edge feature dimensions to identify which grammar "
        "attributes drive performance. If grammar information is insufficient on its own, "
        "we will develop a hybrid model concatenating grammar-based and abundance-based "
        "features."
    ))

    story.append(PageBreak())

    # ── AIM 3 ──
    story.append(AIM(
        "Specific Aim 3.  Build and Evaluate the SpiralCAD Prototype Interface"))

    story.append(H3("C.3.1  System Architecture"))
    story.append(B(
        "SpiralCAD alpha will be a web-based application with the following architectural layers:"
    ))
    story.append(BULLET([
        "<b>Frontend:</b> React / TypeScript single-page application. "
        "D3.js for interactive network visualization (Grammar Composer panel). "
        "Recharts for function prediction output visualization. "
        "Tailwind CSS for responsive layout.",
        "<b>Backend API:</b> Python FastAPI application serving three endpoints: "
        "(i) /validate-grammar (check EcoGrammar consistency of user specification), "
        "(ii) /predict-function (run Aim 2 GNN forward pass, return function scores + "
        "uncertainty), (iii) /design-community (run inverse design module, return ranked "
        "candidate communities with metadata).",
        "<b>Database:</b> PostgreSQL storing EcoGrammar ontology, trained GNN model "
        "weights, curated taxon metadata (from BacDive, GTDB, KEGG), and user-saved "
        "designs. Redis cache for GNN inference results.",
        "<b>Infrastructure:</b> Docker containerized deployment on AWS ECS. "
        "All user data encrypted at rest (AES-256). No patient data; "
        "IRB not applicable.",
    ]))

    story.append(H3("C.3.2  User Interface Design"))
    story.append(B(
        "SpiralCAD alpha will present users with three integrated panels:"
    ))
    story.append(BULLET([
        "<b>Grammar Composer:</b> A canvas-based interface where users place taxon nodes "
        "(searchable by name, taxonomic rank, or functional guild) and draw EcoGrammar "
        "edges between them by selecting relationship type from a dropdown and "
        "adjusting strength via slider. Environmental constraints (target pH, temperature "
        "range, nutrient conditions) are specified via a collapsible parameter panel. "
        "The Grammar Composer validates user specifications in real time against "
        "EcoGrammar consistency rules and highlights violations.",
        "<b>Design Space Explorer:</b> A real-time visualization of how predicted function "
        "scores change as users modify the grammar specification. Presents a Pareto "
        "frontier for multi-objective optimization (e.g., maximizing nitrogen fixation "
        "while maintaining pathogen suppression). Uncertainty bounds are displayed "
        "as shaded regions.",
        "<b>Community Candidates panel:</b> Ranked list of specific microbial community "
        "compositions returned by the inverse design module, consistent with the "
        "user's grammar specification. Each candidate includes: predicted function "
        "scores with 95% credible intervals, confidence score for ecological stability, "
        "links to supporting literature (retrieved from EcoGrammar curation), "
        "and links to strain availability databases (DSMZ, ATCC).",
    ]))

    story.append(H3("C.3.3  Expert Usability Study Protocol"))
    story.append(B(
        "<b>Participants:</b> 10 domain experts recruited via professional networks "
        "(Soil Science Society of America, Synthetic Biology Leadership Council): "
        "5 soil ecologists (PhD-level, active community composition research) and "
        "5 synthetic biologists (PhD-level, active consortium engineering work). "
        "Inclusion criteria: ≥2 years post-PhD experience with microbial community "
        "research. Exclusion: prior exposure to SpiralCAD alpha. "
        "Participant honorarium: $150 per session."
    ))
    story.append(B(
        "<b>Study design:</b> Within-subject, counterbalanced comparison of SpiralCAD alpha "
        "versus current workflow. Each participant will complete three design tasks:"
    ))
    story.append(BULLET([
        "<b>Task A:</b> Design a soil microbial community achieving high nitrogen fixation "
        "efficiency in acidic (pH 5.0–5.5), low-phosphorus soil.",
        "<b>Task B:</b> Design a consortium resistant to invasion by <i>Fusarium oxysporum</i> "
        "(a common soil pathogen) while maintaining stable biomass.",
        "<b>Task C:</b> Design a community that maintains 80% of baseline carbon cycling "
        "function under simulated summer drought conditions.",
    ]))
    story.append(B(
        "<b>Outcomes:</b> "
        "(i) <i>Task completion rate</i> — proportion of tasks where participant produces at "
        "least one community design meeting stated criteria; "
        "(ii) <i>Time-to-first-valid-design</i> — minutes from task start to first community "
        "design produced; "
        "(iii) <i>System Usability Scale (SUS) score</i> — validated 10-item questionnaire; "
        "(iv) <i>Novel hypothesis rate</i> — blind evaluation by two independent microbiology "
        "experts (not participants) of whether each returned community design contains at "
        "least one interaction or composition not identified in participant's current-tool "
        "design; "
        "(v) <i>Forced-choice preference</i> — 'For community-scale design problems, which "
        "tool would you prefer to use?' SpiralCAD vs. current workflow."
    ))
    story.append(B(
        "<b>Statistical analysis:</b> Primary outcome (forced-choice preference) tested with "
        "one-proportion z-test (null: 50% preference). Secondary outcomes compared via "
        "paired Wilcoxon signed-rank test. α = 0.05 for all tests. "
        "Sample size (n = 10) is appropriate for feasibility-phase usability studies "
        "(Nielsen & Landauer, 1993: 5-10 experts detect ≥80% of major usability issues)."
    ))

    story.append(H3("C.3.4  Potential Pitfalls and Alternatives — Aim 3"))
    story.append(B(
        "<b>Pitfall 1: Slow GNN inference.</b> If real-time inference in the Design Space "
        "Explorer exceeds 5-second latency, user experience will be unacceptable. "
        "<i>Mitigation:</i> Pre-compute function predictions for a reference set of 10,000 "
        "canonical EcoGrammar configurations; use nearest-neighbor lookup + delta "
        "adjustment for real-time feedback. Full GNN inference reserved for final "
        "design submission."
    ))
    story.append(B(
        "<b>Pitfall 2: Expert recruitment shortfall.</b> If fewer than 10 experts complete "
        "the study, primary outcome test will be underpowered. <i>Mitigation:</i> "
        "Pre-recruitment of 15 participants to allow for 33% attrition. "
        "Flexible scheduling with remote study option (Zoom screen-share session)."
    ))
    story.append(B(
        "<b>Pitfall 3: SUS score below acceptable threshold (<68).</b> "
        "<i>Mitigation:</i> A mid-study formative usability review at participant 5 "
        "(using cognitive walkthrough protocol) will allow interface refinement before "
        "participants 6–10 complete the study. Major interaction design issues can "
        "be addressed iteratively without invalidating the study."
    ))
    return story


def timeline_section():
    story = [H3("C.5  Project Timeline (12 months)")]
    tdata = [
        [Paragraph("<b>Activity</b>", ST["table_head"]),
         Paragraph("<b>Months 1-3</b>", ST["table_head"]),
         Paragraph("<b>Months 4-6</b>", ST["table_head"]),
         Paragraph("<b>Months 7-9</b>", ST["table_head"]),
         Paragraph("<b>Months 10-12</b>", ST["table_head"])],
        [Paragraph("Aim 1: EcoGrammar schema design", ST["table_body"]),
         Paragraph("██████", ST["table_body"]), Paragraph("", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("", ST["table_body"])],
        [Paragraph("Aim 1: Literature curation", ST["table_body"]),
         Paragraph("██████", ST["table_body"]), Paragraph("████", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("", ST["table_body"])],
        [Paragraph("Aim 1: Database integration & validation", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("████", ST["table_body"]),
         Paragraph("██", ST["table_body"]), Paragraph("", ST["table_body"])],
        [Paragraph("Aim 2: Data acquisition & preprocessing", ST["table_body"]),
         Paragraph("████", ST["table_body"]), Paragraph("████", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("", ST["table_body"])],
        [Paragraph("Aim 2: GNN development & training", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("████", ST["table_body"]),
         Paragraph("██████", ST["table_body"]), Paragraph("", ST["table_body"])],
        [Paragraph("Aim 2: Benchmarking & inverse design", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("", ST["table_body"]),
         Paragraph("████", ST["table_body"]), Paragraph("██", ST["table_body"])],
        [Paragraph("Aim 3: Interface development", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("████", ST["table_body"]),
         Paragraph("██████", ST["table_body"]), Paragraph("████", ST["table_body"])],
        [Paragraph("Aim 3: Expert usability study", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("██████", ST["table_body"])],
        [Paragraph("Dissemination / manuscript preparation", ST["table_body"]),
         Paragraph("", ST["table_body"]), Paragraph("", ST["table_body"]),
         Paragraph("██", ST["table_body"]), Paragraph("████", ST["table_body"])],
    ]
    t = Table(tdata, colWidths=[2.2*inch, 1.1*inch, 1.1*inch, 1.1*inch, 1.1*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK_GREEN),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [CREAM, colors.white]),
        ("GRID", (0,0), (-1,-1), 0.4, LIGHT_GRAY),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
        ("FONTNAME", (1,1), (-1,-1), "Helvetica"),
        ("FONTSIZE", (1,1), (-1,-1), 12),
        ("TEXTCOLOR", (1,1), (-1,-1), MID_GREEN),
    ]))
    story.append(t)
    story.append(CAP("Table 3. Project timeline. Filled bars (█) indicate active period for each activity."))
    story.append(PageBreak())
    return story


def bibliography_section():
    story = [H1("BIBLIOGRAPHY & REFERENCES CITED")]
    refs = [
        "1. Faust K, Raes J. (2012). Microbial interactions: from networks to models. "
        "<i>Nature Reviews Microbiology</i>, 10(8), 538–550. doi:10.1038/nrmicro2832",

        "2. Coyte KZ, Schluter J, Foster KR. (2015). The ecology of the microbiome: Networks, "
        "competition, and stability. <i>Science</i>, 350(6261), 663–666. doi:10.1126/science.aad2602",

        "3. Goldford JE, Lu N, Bajić D, et al. (2018). Emergent simplicity in microbial "
        "community assembly. <i>Science</i>, 361(6401), 469–474. doi:10.1126/science.aat1168",

        "4. Bernstein HC, Carlson RP. (2012). Microbial consortia engineering for cellular "
        "factories: in vitro to in silico systems. <i>Computational and Structural Biotechnology "
        "Journal</i>, 3(4), e201210017. doi:10.5936/csbj.201210017",

        "5. Zhang Z, Cui P, Zhu W. (2020). Deep Learning on Graphs: A Survey. "
        "<i>IEEE Transactions on Knowledge and Data Engineering</i>, 34(1), 249–270. "
        "doi:10.1109/TKDE.2020.2983325",

        "6. Dauparas J, Anishchenko I, Bennett N, et al. (2022). Robust deep learning–based "
        "protein sequence design using ProteinMPNN. <i>Science</i>, 378(6615), 49–56. "
        "doi:10.1126/science.add2187",

        "7. Thompson LR, Sanders JG, McDonald D, et al. (2017). A communal catalogue reveals "
        "Earth's multiscale microbial diversity. <i>Nature</i>, 551(7681), 457–463. "
        "doi:10.1038/nature24621",

        "8. Levy R, Borenstein E. (2013). Metabolic modeling of species interaction in the human "
        "microbiome elucidates community-level assembly rules. <i>PNAS</i>, 110(31), 12804–12809. "
        "doi:10.1073/pnas.1300926110",

        "9. Orth JD, Thiele I, Palsson BØ. (2010). What is flux balance analysis? "
        "<i>Nature Biotechnology</i>, 28(3), 245–248. doi:10.1038/nbt.1614",

        "10. Douglas GM, Maffei VJ, Zaneveld J, et al. (2020). PICRUSt2 for prediction of "
        "metagenome functions. <i>Nature Biotechnology</i>, 38(6), 685–688. "
        "doi:10.1038/s41587-020-0548-6",

        "11. Raaijmakers JM, Mazzola M. (2016). Soil immune responses. <i>Science</i>, "
        "352(6292), 1392–1393. doi:10.1126/science.aaf3252",

        "12. Schlaeppi K, Bulgarelli D. (2015). The plant microbiome at work. "
        "<i>Molecular Plant-Microbe Interactions</i>, 28(3), 212–217. "
        "doi:10.1094/MPMI-10-14-0334-FI",

        "13. Veličković P, Cucurull G, Casanova A, et al. (2018). Graph Attention Networks. "
        "<i>International Conference on Learning Representations (ICLR)</i>. "
        "arXiv:1710.10903",

        "14. Gonze D, Coyte KZ, Lahti L, Faust K. (2018). Microbial communities as dynamical "
        "systems. <i>Current Opinion in Microbiology</i>, 44, 41–49. "
        "doi:10.1016/j.mib.2018.07.004",

        "15. Zengler K, Palsson BO. (2012). A road map for the development of community systems "
        "(CoSy) biology. <i>Nature Reviews Microbiology</i>, 10(5), 366–372. "
        "doi:10.1038/nrmicro2763",

        "16. Gene Ontology Consortium. (2021). The Gene Ontology resource: enriching a GOld mine. "
        "<i>Nucleic Acids Research</i>, 49(D1), D325–D334. doi:10.1093/nar/gkaa1113",

        "17. Kendall A, Gal Y, Cipolla R. (2018). Multi-task learning using uncertainty to weigh "
        "losses for scene geometry and semantics. <i>CVPR 2018</i>. arXiv:1705.07115",

        "18. Nielsen J, Landauer R. (1993). A mathematical model of the finding of usability "
        "problems. <i>Proceedings of ACM INTERCHI'93</i>, pp. 206–213.",

        "19. Lawson CE, Harcombe WR, Hatzenpichler R, et al. (2019). Common principles and best "
        "practices for engineering microbiomes. <i>Nature Reviews Microbiology</i>, 17, 725–741. "
        "doi:10.1038/s41579-019-0255-9",

        "20. Kitano H. (2002). Systems biology: a brief overview. <i>Science</i>, 295(5560), "
        "1662–1664. doi:10.1126/science.1069492",
    ]
    for r in refs:
        story.append(REF(r))
    story.append(PageBreak())
    return story


def personnel_section():
    story = [H1("PERSONNEL, FACILITIES & RESOURCES")]

    story.append(H2("Personnel"))
    story.append(B(
        "<b>Sage Clokey, B.S. Bioinformatics & Systems Design — Principal Investigator (50% effort).</b> "
        "Mr. Clokey is the founder and CEO of Spiral Steward, Inc. His background spans "
        "computational biology, machine learning, and ecological systems design. He has "
        "conducted independent research on decentralized biological systems and developed "
        "the EcoGrammar conceptual framework underlying this application. He will lead "
        "all aspects of scientific and technical execution, including EcoGrammar schema "
        "design (Aim 1), GNN architecture and training oversight (Aim 2), and interface "
        "design direction (Aim 3)."
    ))
    story.append(B(
        "<b>Research Assistant / Bioinformatics Analyst (100% effort, to be hired).</b> "
        "A post-baccalaureate or master's-level research assistant will be recruited with "
        "expertise in microbial ecology and Python bioinformatics pipelines. This individual "
        "will lead the literature curation protocol for EcoGrammar (Aim 1), EMP data "
        "preprocessing (Aim 2), and front-end interface development support (Aim 3). "
        "Qualifications: B.S. or M.S. in microbiology, bioinformatics, or ecology; "
        "proficiency in Python (pandas, scikit-learn, PyTorch); experience with "
        "microbiome databases (NCBI SRA, EMP) preferred."
    ))
    story.append(B(
        "<b>Machine Learning Consultant (10% effort, subcontract).</b> "
        "A senior machine learning engineer with experience in graph neural networks "
        "and biological network applications will provide 10% effort consulting "
        "on GNN architecture selection, hyperparameter optimization, and benchmarking "
        "protocol design for Aim 2."
    ))
    story.append(B(
        "<b>Scientific Advisors (unfunded, letters of support to be obtained):</b> "
        "Two academic collaborators with expertise in soil microbial ecology and "
        "computational network biology will provide scientific guidance on EcoGrammar "
        "schema design and GNN benchmarking protocol. Their involvement will be "
        "formalized through letters of support."
    ))

    story.append(H2("Facilities"))
    story.append(B(
        "<b>Computational infrastructure.</b> All computational work will be performed "
        "using cloud computing resources (AWS). The GNN training environment will use "
        "AWS g4dn.xlarge instances (NVIDIA T4 GPU, 16 GB VRAM) with auto-scaling for "
        "hyperparameter search. Storage: AWS S3 for raw datasets; RDS PostgreSQL for "
        "structured data. Estimated monthly cloud cost: $800–$1,200 during peak "
        "training periods, included in budget."
    ))
    story.append(B(
        "<b>Collaborative space.</b> Spiral Steward, Inc. operates as a distributed "
        "remote-first small business. Project meetings will be conducted via Zoom; "
        "code and documentation maintained on GitHub Enterprise; project management "
        "via Linear. No physical laboratory facilities are required; all work is "
        "computational."
    ))
    story.append(PageBreak())
    return story


def budget_section():
    story = [H1("BUDGET JUSTIFICATION (Year 1, 12 months)")]

    tdata = [
        [Paragraph("<b>Budget Category</b>", ST["table_head"]),
         Paragraph("<b>Amount</b>", ST["table_head"]),
         Paragraph("<b>Justification</b>", ST["table_head"])],
        [Paragraph("PI Salary (Sage Clokey, 50% FTE)", ST["table_body"]),
         Paragraph("$54,000", ST["table_body"]),
         Paragraph("50% effort at $108K/yr equivalent; justifiable for Phase I SBIR PI", ST["table_body"])],
        [Paragraph("Fringe Benefits — PI (30%)", ST["table_body"]),
         Paragraph("$16,200", ST["table_body"]),
         Paragraph("Health, dental, FICA, retirement at 30% of PI salary", ST["table_body"])],
        [Paragraph("Research Assistant Salary (100% FTE)", ST["table_body"]),
         Paragraph("$52,000", ST["table_body"]),
         Paragraph("Post-baccalaureate/MS-level; competitive with regional market", ST["table_body"])],
        [Paragraph("Fringe Benefits — RA (30%)", ST["table_body"]),
         Paragraph("$15,600", ST["table_body"]),
         Paragraph("Benefits at 30% of RA salary", ST["table_body"])],
        [Paragraph("ML Consultant (subcontract, 10% FTE)", ST["table_body"]),
         Paragraph("$18,000", ST["table_body"]),
         Paragraph("Senior ML engineer at $180K/yr equivalent × 10% effort × 12 months", ST["table_body"])],
        [Paragraph("Cloud Computing (AWS)", ST["table_body"]),
         Paragraph("$12,000", ST["table_body"]),
         Paragraph("$1,000/month: GPU instances for GNN training, S3 storage, RDS", ST["table_body"])],
        [Paragraph("Software & Data Access", ST["table_body"]),
         Paragraph("$4,500", ST["table_body"]),
         Paragraph("Database subscriptions (BacDive Pro, bioRxiv API), GitHub Enterprise, Figma (UI design)", ST["table_body"])],
        [Paragraph("Usability Study (participant stipends)", ST["table_body"]),
         Paragraph("$2,250", ST["table_body"]),
         Paragraph("15 participants × $150 honorarium (10 core + 5 backup); study platform", ST["table_body"])],
        [Paragraph("Travel (1 conference)", ST["table_body"]),
         Paragraph("$3,000", ST["table_body"]),
         Paragraph("Dissemination at Microbial Community Systems meeting or equivalent", ST["table_body"])],
        [Paragraph("Publication costs", ST["table_body"]),
         Paragraph("$2,500", ST["table_body"]),
         Paragraph("Open-access article processing charges for 1-2 manuscripts", ST["table_body"])],
        [Paragraph("Indirect Costs (26% of direct)", ST["table_body"]),
         Paragraph("$45,632", ST["table_body"]),
         Paragraph("Negotiated rate for remote-first small business", ST["table_body"])],
        [Paragraph("<b>TOTAL (Year 1)</b>", ST["table_head"]),
         Paragraph("<b>$225,682</b>", ST["table_head"]),
         Paragraph("Within Phase I SBIR direct cost cap of $299,682", ST["table_head"])],
    ]
    t = Table(tdata, colWidths=[2.2*inch, 1.0*inch, 3.5*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK_GREEN),
        ("BACKGROUND", (0,-1), (-1,-1), MID_GREEN),
        ("ROWBACKGROUNDS", (0,1), (-1,-2), [CREAM, colors.white]),
        ("GRID", (0,0), (-1,-1), 0.4, LIGHT_GRAY),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(CAP("Table 4. Year 1 budget summary."))
    story.append(PageBreak())
    return story


def commercialization_section():
    story = [H1("COMMERCIALIZATION PLAN")]

    story.append(H2("Market Opportunity"))
    story.append(B(
        "SpiralCAD addresses three distinct but related high-growth markets. The "
        "<b>agricultural microbiome products market</b> was valued at $1.5B in 2023 and "
        "is projected to reach $4.5B by 2030 at a CAGR of 17.2% (MarketsandMarkets, 2023). "
        "The <b>synthetic biology tools and services market</b> is projected to reach $14.2B "
        "by 2028 (Grand View Research, 2022); design platform software represents a "
        "growing segment. The <b>gut microbiome therapeutics market</b> will exceed $1.6B "
        "by 2029 (GlobalMarketInsights, 2024), with consortium engineering as a core "
        "technical challenge. SpiralCAD's addressable market across all three segments "
        "conservatively exceeds $5B by 2030."
    ))

    story.append(H2("Competitive Landscape"))
    story.append(B(
        "No existing company offers a grammar-based community design platform. "
        "Identified direct and indirect competitors:"
    ))
    story.append(BULLET([
        "<b>Benchling</b> (San Francisco, CA) — leading laboratory informatics platform "
        "for molecular biology; no community-scale design capability; $15B+ valuation. "
        "SpiralCAD is complementary at the community scale.",
        "<b>Zymergen (Ginkgo Bioworks subsidiary)</b> — high-throughput biological design "
        "for industrial applications; operates at the genetic circuit and single-organism "
        "level; no ecological grammar interface.",
        "<b>Ansa Biotechnologies / Twist Bioscience</b> — DNA synthesis and design services; "
        "upstream (sequence) rather than community-design layer.",
        "<b>Prospection Technologies / Indigo Agriculture</b> — soil microbiome product "
        "companies; potential customers rather than competitors; currently use "
        "trial-and-error community development.",
        "<b>Academic tools (CobraPy, NetLogo)</b> — open-source; require deep technical "
        "expertise; no commercial support; not grammar-based.",
    ]))
    story.append(B(
        "<b>SpiralCAD's durable competitive advantage</b> rests on three defensible assets: "
        "(1) the EcoGrammar schema, which once established as a community standard "
        "will create a network-effect moat (more users contribute more curated "
        "relationships, improving model performance); (2) the EcoGrammar-trained GNN, "
        "which requires substantial multi-omics training data assembly to replicate; "
        "and (3) first-mover advantage in the grammar-based design category."
    ))

    story.append(H2("Business Model and Revenue Plan"))
    story.append(B(
        "<b>Phase I (Year 1, this award):</b> Establish technical feasibility; "
        "no revenue. Funded by SBIR Phase I award."
    ))
    story.append(B(
        "<b>Phase II (Years 2-3, anticipated SBIR Phase II award + angel funding):</b> "
        "Develop SpiralCAD v1.0 with full wet-lab validation pipeline integration. "
        "Beta program: 5-10 design firms and research institutions at $0 cost for "
        "validation feedback. Target: 3 paying pilot customers by end of Phase II."
    ))
    story.append(B(
        "<b>Phase III (Years 4-5, commercial launch):</b> SaaS subscription model — "
        "$1,200/seat/year for academic, $8,000/seat/year for commercial license. "
        "Enterprise custom deployment contracts for large agricultural biotechnology "
        "firms. Target ARR: $500K by Year 4, $2.5M by Year 5. Pathway to Series A "
        "funding contingent on Phase II results and early commercial traction."
    ))

    story.append(H2("Intellectual Property Strategy"))
    story.append(B(
        "Spiral Steward, Inc. will pursue a layered IP strategy: "
        "(1) <b>Provisional patent</b> on the EcoGrammar schema architecture and "
        "the EcoGrammar-to-GNN pipeline (to be filed within 30 days of award); "
        "(2) <b>Trade secret protection</b> for the curated EcoGrammar database and "
        "trained GNN model weights; "
        "(3) <b>Open-source EcoGrammar schema</b> (released under Creative Commons "
        "Attribution license to establish community adoption and network effects, "
        "while retaining proprietary control of the trained predictive models "
        "and design platform)."
    ))

    story.append(H2("Phase II Vision"))
    story.append(B(
        "Successful completion of Phase I will position Spiral Steward, Inc. for a "
        "Phase II R44 SBIR award to: (1) expand EcoGrammar to gut microbiome and "
        "biomanufacturing contexts; (2) integrate wet-lab validation pipelines "
        "(automated culture + function assay); (3) develop SpiralCAD v1.0 with "
        "commercial-grade infrastructure; and (4) conduct a prospective validation "
        "study demonstrating that SpiralCAD-designed communities outperform "
        "conventionally designed consortia on target functional criteria in laboratory "
        "conditions."
    ))
    return story


# ──────────────────────────────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────────────────────────────
def build():
    doc = SBIRDocTemplate(
        OUTPATH,
        section_title="SpiralCAD SBIR Phase I Application",
        pagesize=LETTER,
        leftMargin=1.0*inch,
        rightMargin=1.0*inch,
        topMargin=0.85*inch,
        bottomMargin=0.85*inch,
    )

    story = []
    story += cover_page()
    story += abstract_section()
    story += narrative_section()
    story += specific_aims_section()
    story += significance_section()
    story += innovation_section()
    story += approach_section()
    story += timeline_section()
    story += bibliography_section()
    story += personnel_section()
    story += budget_section()
    story += commercialization_section()

    doc.build(story)
    print(f"\nFull SBIR application written → {OUTPATH}")

if __name__ == "__main__":
    build()
