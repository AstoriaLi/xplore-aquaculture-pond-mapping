from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT = "/Users/astoriali/Documents/ChatGPT/Xplore/output/ICME_Xplore_Aquaculture_Revised_Proposal.docx"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=90, start=110, bottom=90, end=110):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_cell_borders(cell, color="D9D9D9", size="6"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), size)
        element.set(qn("w:color"), color)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def prevent_row_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    cant_split = OxmlElement("w:cantSplit")
    tr_pr.append(cant_split)


def set_run_font(run, name, size=None, bold=None, italic=None, color="000000"):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)


def add_body(doc, text, first_line=True, keep_with_next=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.08
    p.paragraph_format.keep_with_next = keep_with_next
    if first_line:
        p.paragraph_format.first_line_indent = Inches(0.22)
    r = p.add_run(text)
    set_run_font(r, "Times New Roman", 11)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.28)
    p.paragraph_format.first_line_indent = Inches(-0.18)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(text)
    set_run_font(r, "Times New Roman", 11)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Heading {level}")
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    set_run_font(r, "Arial", 14 if level == 1 else 11.5, bold=True)
    return p


doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.top_margin = Inches(0.72)
section.bottom_margin = Inches(0.68)
section.left_margin = Inches(0.88)
section.right_margin = Inches(0.88)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Times New Roman"
normal._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
normal.font.size = Pt(11)
normal.font.color.rgb = RGBColor(0, 0, 0)

for style_name in ("Title", "Subtitle", "Heading 1", "Heading 2"):
    style = styles[style_name]
    style.font.color.rgb = RGBColor(0, 0, 0)
    p_pr = style._element.get_or_add_pPr()
    p_bdr = p_pr.find(qn("w:pBdr"))
    if p_bdr is not None:
        p_pr.remove(p_bdr)

title = doc.add_paragraph(style="Title")
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after = Pt(5)
run = title.add_run("Mapping Aquaculture Ponds with Satellite Imagery and Machine Learning")
set_run_font(run, "Arial", 19, bold=True)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.paragraph_format.space_after = Pt(4)
run = subtitle.add_run("ICME Xplore Fall 2026 Revised Proposal")
set_run_font(run, "Arial", 11.5, bold=True)

authors = doc.add_paragraph()
authors.alignment = WD_ALIGN_PARAGRAPH.CENTER
authors.paragraph_format.space_after = Pt(2)
run = authors.add_run("Dakota Lin, Iris Li, Astoria Li")
set_run_font(run, "Times New Roman", 11)

date = doc.add_paragraph()
date.alignment = WD_ALIGN_PARAGRAPH.CENTER
date.paragraph_format.space_after = Pt(11)
run = date.add_run("September 2026")
set_run_font(run, "Times New Roman", 10.5)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(5)
r = p.add_run("Mentors. ")
set_run_font(r, "Times New Roman", 10.5, bold=True)
r = p.add_run(
    "Alex Wiebe, Postdoctoral Scholar, and Sebastian Heilpern, Assistant Professor, "
    "Department of Earth System Science, Stanford Doerr School of Sustainability. "
    "Their work connects global change, food systems, biodiversity, and environmental sustainability."
)
set_run_font(r, "Times New Roman", 10.5)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
r = p.add_run("Group meeting. ")
set_run_font(r, "Times New Roman", 10.5, bold=True)
r = p.add_run("Weekly at [time TBD], in person at [location TBD].")
set_run_font(r, "Times New Roman", 10.5)

add_heading(doc, "1 Introduction", 1)
add_body(
    doc,
    "Aquaculture supplies a growing share of the world's aquatic food and plays an important role in food security and livelihoods. Land-based ponds account for much of this production, but their global spatial distribution remains poorly documented. Without consistent, high-resolution spatial data, researchers cannot reliably assess where aquaculture is expanding or evaluate its relationships with land-use change, biodiversity, water resources, and surrounding ecosystems.",
)
add_body(
    doc,
    "Existing remote-sensing studies provide an important foundation but remain incomplete in geographic coverage, temporal extent, or spatial resolution. Wang et al. (2022) produced a global map of clusters of aquaculture ponds from 2020 Sentinel-2 imagery, while Ottinger et al. (2022) mapped individual ponds across the coastal zone of Asia using Sentinel-1 and Sentinel-2 time series. Jiang et al. (2024) reconstructed changes in coastal aquaculture ponds in China and Southeast Asia between 1990 and 2020 using Landsat imagery. These studies demonstrate the feasibility of large-scale aquaculture mapping, but no existing study combines broad geographic coverage, consistent pond-level delineation, and systematic validation across diverse regions.",
)
add_body(
    doc,
    "This project will develop and evaluate a scalable machine-learning workflow for detecting aquaculture ponds from satellite imagery. The primary outcome for the quarter will be a validated proof of concept across several geographically distinct study regions. If data access, computing resources, and model performance permit, we will extend the best-performing workflow to broader regional or global mapping.",
)

add_heading(doc, "2 Research Questions and Deliverables", 1)
add_body(doc, "The project will address two linked research questions:", first_line=False)
add_bullet(doc, "How accurately can a satellite-imagery workflow detect aquaculture ponds across geographically distinct regions?")
add_bullet(doc, "Does multimodal large-language-model validation reduce false positives or improve identification of uncertain cases relative to unvalidated and rule-based baselines?")
add_body(doc, "The primary deliverables for the quarter are:", first_line=False)
add_bullet(doc, "A harmonized training and evaluation dataset drawn from existing aquaculture maps and Sentinel imagery.")
add_bullet(doc, "A reproducible baseline detection or segmentation pipeline and an Earth foundation model comparison.")
add_bullet(doc, "A geographically held-out evaluation, including an ablation of the multimodal validation stage.")
add_bullet(doc, "Pond maps and confidence estimates for the selected study regions, with code and documentation sufficient to reproduce the workflow.")
add_body(
    doc,
    "A larger-scale or global map, historical mapping, and classification by production group will be treated as stretch goals rather than required quarter deliverables.",
    first_line=False,
)

add_heading(doc, "3 Methodology", 1)
add_heading(doc, "3.1 Data Collection and Preprocessing", 2)
add_body(
    doc,
    "We will assemble existing aquaculture maps and corresponding Sentinel-1 and Sentinel-2 imagery. Initial study regions will be selected to balance label availability, geographic diversity, and contrasting pond landscapes. Inputs will be harmonized to common coordinate systems, spatial resolutions, and observation windows. We will document each source's geographic and temporal coverage so that differences among products are not treated as ground truth agreement by default.",
)

add_heading(doc, "3.2 Training Data Development", 2)
add_body(
    doc,
    "Existing aquaculture products will serve as preliminary labels for candidate pond locations. Where products overlap, pixel-level agreement will define initial confidence strata: unanimous positive or negative agreement will receive higher confidence, while disagreements will be flagged for review. We will manually inspect a stratified sample of agreements and disagreements rather than assuming that consensus is always correct. The training set will also include hard negative examples such as rice fields, salt pans, reservoirs, and natural water bodies.",
)

add_heading(doc, "3.3 Aquaculture Pond Detection", 2)
add_body(
    doc,
    "We will first establish an interpretable baseline using spectral, temporal, and geometric features. We will then evaluate whether representations from an Earth foundation model improve pond detection or segmentation. Models will be trained on selected regions and evaluated on geographically distinct holdout regions to measure transfer rather than memorization of local conditions.",
)

add_heading(doc, "3.4 Multimodal Validation", 2)
add_body(
    doc,
    "A multimodal large language model will review a defined subset of candidate detections using satellite imagery and relevant geographic context. We will compare three post-processing conditions on the same candidate set: no additional validation, rule-based geometric filtering, and multimodal validation. A manually reviewed sample will provide a common reference for comparing changes in precision, recall, cost, and the number of cases deferred for human review. This comparison will determine whether the LLM stage adds enough value to justify its computational and financial cost.",
)

add_heading(doc, "3.5 Model Evaluation and Mapping", 2)
add_body(
    doc,
    "Evaluation will use geographically separated training, validation, and test regions. Metrics will include precision, recall, F1 score, intersection over union, and performance by region and landscape type. We will also examine confidence calibration and common failure modes. The best-performing feasible workflow will be used to generate maps for the selected study regions; expansion to larger areas will depend on the available imagery, computing budget, and observed generalization performance.",
)

schedule_heading = add_heading(doc, "4 Schedule and Milestones", 1)
schedule_heading.paragraph_format.page_break_before = True
table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
widths = [Inches(0.9), Inches(2.2), Inches(3.5)]
headers = ["Weeks", "Focus", "Expected output"]
for idx, cell in enumerate(table.rows[0].cells):
    cell.width = widths[idx]
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_shading(cell, "3F4A5A")
    set_cell_margins(cell)
    set_cell_borders(cell)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(headers[idx])
    set_run_font(r, "Arial", 9.5, bold=True, color="FFFFFF")
set_repeat_table_header(table.rows[0])
prevent_row_split(table.rows[0])

schedule = [
    ("1", "Scope and setup", "Confirm study regions, available datasets, computing constraints, and evaluation protocol with mentors."),
    ("2-3", "Data preparation", "Create a harmonized dataset; document source coverage; assemble positive, negative, and disagreement samples."),
    ("4", "Label review", "Complete stratified quality checks and freeze the initial training, validation, and geographic test splits."),
    ("5-6", "Baseline modeling", "Train the conventional baseline and produce initial held-out results and an error analysis."),
    ("7", "Foundation model", "Evaluate an Earth foundation model using the same splits and metrics."),
    ("8", "Validation comparison", "Compare no validation, rule-based filtering, and multimodal validation on a common candidate set."),
    ("9", "Mapping and analysis", "Generate study-region maps, confidence estimates, ablations, and failure-mode summaries."),
    ("10", "Final delivery", "Complete the report, reproducible pipeline, presentation, and recommendations for scaling."),
]

for row_index, values in enumerate(schedule, start=1):
    row = table.add_row()
    prevent_row_split(row)
    cells = row.cells
    for col_index, (cell, value) in enumerate(zip(cells, values)):
        cell.width = widths[col_index]
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_margins(cell)
        set_cell_borders(cell)
        if row_index % 2 == 0:
            set_cell_shading(cell, "F3F5F7")
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if col_index == 0 else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(value)
        set_run_font(r, "Times New Roman", 9.5, bold=(col_index == 0))

add_heading(doc, "5 References", 1)
references = [
    "Jiang, Y., Li, J., Zhang, Z., and Li, Y. (2024). Dynamics of coastal land-based aquaculture pond in China and Southeast Asia from 1990 to 2020. International Journal of Applied Earth Observation and Geoinformation, 127, 103654.",
    "Ottinger, M., Bachofer, F., Uth, J., and Kuenzer, C. (2022). Mapping aquaculture ponds for the coastal zone of Asia with Sentinel-1 and Sentinel-2 time series. Remote Sensing, 14(1), 153.",
    "Wang, Z., Zhang, J., Yang, X., Huang, C., Su, F., Liu, X., Liu, Y., and Zhang, Y. (2022). Global mapping of the landside clustering of aquaculture ponds from dense time-series 10 m Sentinel-2 images on Google Earth Engine. International Journal of Applied Earth Observation and Geoinformation, 115, 103100.",
]
for index, reference in enumerate(references, start=1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(f"[{index}] {reference}")
    set_run_font(r, "Times New Roman", 9.5)

footer = section.footer
footer_p = footer.paragraphs[0]
footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer_p.add_run("ICME Xplore Fall 2026 Aquaculture Proposal")
set_run_font(run, "Arial", 8.5, color="666666")

doc.core_properties.title = "Mapping Aquaculture Ponds with Satellite Imagery and Machine Learning"
doc.core_properties.subject = "ICME Xplore Fall 2026 revised research proposal"
doc.core_properties.author = "Dakota Lin, Iris Li, Astoria Li"
doc.core_properties.keywords = "aquaculture, satellite imagery, machine learning, remote sensing"

doc.save(OUTPUT)
print(OUTPUT)
