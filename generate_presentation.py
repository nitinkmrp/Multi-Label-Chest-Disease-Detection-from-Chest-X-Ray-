import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 widescreen layout: 13.333 x 7.5 inches
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # blank layout

    # Color Palette - Professional Medical AI Theme
    C_NAVY_DARK = RGBColor(11, 37, 69)      # #0B2545 Primary Dark Header/Accent
    C_BLUE_MED = RGBColor(19, 64, 116)      # #134074 Secondary Blue
    C_BLUE_LIGHT = RGBColor(220, 235, 252)  # #DCEBFC Light highlight
    C_TEAL = RGBColor(0, 150, 136)          # #009688 Accent Green/Teal
    C_DARK_TEXT = RGBColor(30, 41, 59)      # #1E293B Body Text Slate
    C_MUTED = RGBColor(100, 116, 139)       # #64748B Subtext / Captions
    C_WHITE = RGBColor(255, 255, 255)       # #FFFFFF White
    C_BG_CARD = RGBColor(245, 248, 252)     # #F5F8FC Card Background
    C_BORDER_CARD = RGBColor(210, 225, 240) # Card Border
    C_ACCENT_RED = RGBColor(160, 20, 30)    # ABES Maroon / Red Accent

    def add_header_banner(slide, title_text, category_text="Department of Information Technology | ABES Engineering College"):
        # Top banner background
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = C_NAVY_DARK
        top_bar.line.color.rgb = C_NAVY_DARK

        # Top thin accent line
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = C_TEAL
        accent_bar.line.color.rgb = C_TEAL

        # Category / College label
        tx_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(11.7), Inches(0.3))
        tf_cat = tx_cat.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.name = "Segoe UI"
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = C_TEAL

        # Title text
        tx_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.42), Inches(11.7), Inches(0.65))
        tf_title = tx_title.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = "Segoe UI"
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = C_WHITE

        # Footer
        footer = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
        tf_foot = footer.text_frame
        p_foot = tf_foot.paragraphs[0]
        p_foot.text = "Multi-Label Chest Disease Detection using Deep Learning with Explainable AI | ABES EC"
        p_foot.font.name = "Segoe UI"
        p_foot.font.size = Pt(9)
        p_foot.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)

    # Top Header banner
    top_bar1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.3))
    top_bar1.fill.solid()
    top_bar1.fill.fore_color.rgb = C_NAVY_DARK
    top_bar1.line.color.rgb = C_NAVY_DARK

    acc1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.3), Inches(13.333), Inches(0.08))
    acc1.fill.solid()
    acc1.fill.fore_color.rgb = C_ACCENT_RED
    acc1.line.color.rgb = C_ACCENT_RED

    tx_dept = slide1.shapes.add_textbox(Inches(0.8), Inches(0.2), Inches(11.7), Inches(0.9))
    tf_dept = tx_dept.text_frame
    p_d1 = tf_dept.paragraphs[0]
    p_d1.text = "Department of Information Technology"
    p_d1.alignment = PP_ALIGN.CENTER
    p_d1.font.name = "Segoe UI"
    p_d1.font.size = Pt(20)
    p_d1.font.bold = True
    p_d1.font.color.rgb = C_WHITE

    p_d2 = tf_dept.add_paragraph()
    p_d2.text = "ABES Engineering College, Ghaziabad, UP"
    p_d2.alignment = PP_ALIGN.CENTER
    p_d2.font.name = "Segoe UI"
    p_d2.font.size = Pt(16)
    p_d2.font.color.rgb = RGBColor(220, 230, 245)

    # Main Project Title Card
    title_box = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.75), Inches(11.333), Inches(2.2))
    title_box.fill.solid()
    title_box.fill.fore_color.rgb = C_BG_CARD
    title_box.line.color.rgb = C_BORDER_CARD
    title_box.line.width = Pt(1.5)

    tx_proj = slide1.shapes.add_textbox(Inches(1.2), Inches(1.9), Inches(10.933), Inches(1.9))
    tf_proj = tx_proj.text_frame
    tf_proj.word_wrap = True
    p_pt1 = tf_proj.paragraphs[0]
    p_pt1.text = "Multi-Label Chest Disease Detection from Chest X-Ray Images Using Deep Learning with Explainable AI"
    p_pt1.alignment = PP_ALIGN.CENTER
    p_pt1.font.name = "Segoe UI"
    p_pt1.font.size = Pt(22)
    p_pt1.font.bold = True
    p_pt1.font.color.rgb = C_NAVY_DARK

    p_pt2 = tf_proj.add_paragraph()
    p_pt2.text = "Domain: Deep Learning | Computer Vision | Medical Image Analysis | Healthcare AI"
    p_pt2.alignment = PP_ALIGN.CENTER
    p_pt2.font.name = "Segoe UI"
    p_pt2.font.size = Pt(13)
    p_pt2.font.bold = True
    p_pt2.font.color.rgb = C_TEAL

    p_pt3 = tf_proj.add_paragraph()
    p_pt3.text = "Project Group No: Group 12 (B.Tech IT 2022-2026)"
    p_pt3.alignment = PP_ALIGN.CENTER
    p_pt3.font.name = "Segoe UI"
    p_pt3.font.size = Pt(12)
    p_pt3.font.color.rgb = C_MUTED

    # Bottom Grid: Guide & Team Members
    guide_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.2), Inches(5.4), Inches(2.7))
    guide_card.fill.solid()
    guide_card.fill.fore_color.rgb = C_WHITE
    guide_card.line.color.rgb = C_BORDER_CARD

    tx_g = slide1.shapes.add_textbox(Inches(1.2), Inches(4.35), Inches(5.0), Inches(2.4))
    tf_g = tx_g.text_frame
    tf_g.word_wrap = True
    p_gh = tf_g.paragraphs[0]
    p_gh.text = "PROJECT GUIDE (DESIGNATION):"
    p_gh.font.name = "Segoe UI"
    p_gh.font.size = Pt(13)
    p_gh.font.bold = True
    p_gh.font.color.rgb = C_BLUE_MED

    p_gn = tf_g.add_paragraph()
    p_gn.text = "Ms. Meenakshi Vishnoi"
    p_gn.font.name = "Segoe UI"
    p_gn.font.size = Pt(15)
    p_gn.font.bold = True
    p_gn.font.color.rgb = C_NAVY_DARK

    p_gd = tf_g.add_paragraph()
    p_gd.text = "Assistant Professor\nDepartment of Information Technology\nABES Engineering College, Ghaziabad"
    p_gd.font.name = "Segoe UI"
    p_gd.font.size = Pt(12)
    p_gd.font.color.rgb = C_MUTED

    team_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(4.2), Inches(5.533), Inches(2.7))
    team_card.fill.solid()
    team_card.fill.fore_color.rgb = C_WHITE
    team_card.line.color.rgb = C_BORDER_CARD

    tx_tm = slide1.shapes.add_textbox(Inches(7.0), Inches(4.35), Inches(5.1), Inches(2.4))
    tf_tm = tx_tm.text_frame
    tf_tm.word_wrap = True
    p_tmh = tf_tm.paragraphs[0]
    p_tmh.text = "TEAM MEMBERS:"
    p_tmh.font.name = "Segoe UI"
    p_tmh.font.size = Pt(13)
    p_tmh.font.bold = True
    p_tmh.font.color.rgb = C_BLUE_MED

    members = [
        "1. Ankit Prajapati (Roll No: 2100320130028)",
        "2. Abhishek Gond (Roll No: 2100320130008)",
        "3. Sahil Yadav (Roll No: 2100320130142)",
        "4. Nitin Patel (Roll No: 2100320130112)"
    ]
    for m in members:
        p_m = tf_tm.add_paragraph()
        p_m.text = m
        p_m.font.name = "Segoe UI"
        p_m.font.size = Pt(12)
        p_m.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 2: CONTENTS
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide2, "Contents / Presentation Outline")

    contents_left = [
        ("01", "Introduction & Background", "Clinical motivation, radiology workload & multi-disease challenges"),
        ("02", "Problem Statement & Requirements", "Core clinical problems, hardware, software & dataset specs"),
        ("03", "Literature Review", "Seminal prior works: Wang et al., CheXNet, CheXpert, Grad-CAM"),
        ("04", "Comparative Analysis", "Feature-by-feature comparison with existing CAD systems"),
        ("05", "Project Objectives", "Key technical, algorithmic, explainability & deployment goals"),
        ("06", "Modules Description", "Detailed architecture of all 6 software modules in pipeline")
    ]
    contents_right = [
        ("07", "Project Design (DFD, Use-Case, Flowchart)", "System architectural flow, use case models and data paths"),
        ("08", "Proposed Methodology / Architecture", "6-stage deep learning pipeline from X-ray to Grad-CAM heatmap"),
        ("09", "Status Tracker (Patent / Paper / Code)", "Current milestones, plagiarism verification & implementation status"),
        ("10", "Research Paper Progress", "Drafting completion, indexing targets, and manuscript summary"),
        ("11", "Conclusion and Future Plan", "Summary of deliverables and future clinical expansion roadmap"),
        ("12", "References (IEEE Format)", "Comprehensive academic citations according to standard IEEE format")
    ]

    def render_content_col(items, left_x):
        y = 1.45
        for num, title, desc in items:
            box = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left_x), Inches(y), Inches(5.65), Inches(0.8))
            box.fill.solid()
            box.fill.fore_color.rgb = C_BG_CARD
            box.line.color.rgb = C_BORDER_CARD

            # Number badge
            badge = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left_x + 0.1), Inches(y + 0.12), Inches(0.65), Inches(0.56))
            badge.fill.solid()
            badge.fill.fore_color.rgb = C_BLUE_MED
            badge.line.color.rgb = C_BLUE_MED
            tf_b = badge.text_frame
            p_b = tf_b.paragraphs[0]
            p_b.text = num
            p_b.alignment = PP_ALIGN.CENTER
            p_b.font.name = "Segoe UI"
            p_b.font.size = Pt(13)
            p_b.font.bold = True
            p_b.font.color.rgb = C_WHITE

            # Text
            tx = slide2.shapes.add_textbox(Inches(left_x + 0.85), Inches(y + 0.08), Inches(4.7), Inches(0.65))
            tf = tx.text_frame
            tf.word_wrap = True
            p_t = tf.paragraphs[0]
            p_t.text = title
            p_t.font.name = "Segoe UI"
            p_t.font.size = Pt(12)
            p_t.font.bold = True
            p_t.font.color.rgb = C_NAVY_DARK

            p_d = tf.add_paragraph()
            p_d.text = desc
            p_d.font.name = "Segoe UI"
            p_d.font.size = Pt(9.5)
            p_d.font.color.rgb = C_MUTED

            y += 0.90

    render_content_col(contents_left, 0.8)
    render_content_col(contents_right, 6.85)

    # =========================================================================
    # SLIDE 3: PATENT STATUS
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide3, "Patent Status (Same to be mentioned by Guide in tracker Sheet)")

    table_shape3 = slide3.shapes.add_table(7, 2, Inches(1.5), Inches(1.6), Inches(10.333), Inches(4.6))
    table3 = table_shape3.table
    table3.columns[0].width = Inches(7.5)
    table3.columns[1].width = Inches(2.833)

    # Headers
    cell_00 = table3.cell(0, 0)
    cell_00.text = "Patent Status"
    cell_00.fill.solid()
    cell_00.fill.fore_color.rgb = C_NAVY_DARK
    p = cell_00.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

    cell_01 = table3.cell(0, 1)
    cell_01.text = "Tick the correct Option ( √ )"
    cell_01.fill.solid()
    cell_01.fill.fore_color.rgb = C_NAVY_DARK
    p = cell_01.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.alignment = PP_ALIGN.CENTER

    patent_rows = [
        ("Not Yet Started", ""),
        ("Started (Patent Prior-Art Search & Drafting of Specification in Progress)", "[ √ ]  Started"),
        ("Completed", ""),
        ("Submitted to Department Research Coordinator", ""),
        ("Approved by HOD Sir", ""),
        ("Central Level form Filled for submission", "")
    ]

    for row_idx, (text, tick) in enumerate(patent_rows, start=1):
        c0 = table3.cell(row_idx, 0)
        c0.text = text
        p0 = c0.text_frame.paragraphs[0]
        p0.font.name = "Segoe UI"
        p0.font.size = Pt(12)
        p0.font.color.rgb = C_DARK_TEXT
        if row_idx % 2 == 1:
            c0.fill.solid()
            c0.fill.fore_color.rgb = C_BG_CARD

        c1 = table3.cell(row_idx, 1)
        c1.text = tick
        p1 = c1.text_frame.paragraphs[0]
        p1.font.name = "Segoe UI"
        p1.font.size = Pt(12)
        p1.font.bold = True
        p1.alignment = PP_ALIGN.CENTER
        if tick:
            p1.font.color.rgb = C_TEAL
            c1.fill.solid()
            c1.fill.fore_color.rgb = C_BLUE_LIGHT
        elif row_idx % 2 == 1:
            c1.fill.solid()
            c1.fill.fore_color.rgb = C_BG_CARD

    # Note below table
    note_box3 = slide3.shapes.add_textbox(Inches(1.5), Inches(6.35), Inches(10.333), Inches(0.5))
    tf_n3 = note_box3.text_frame
    p_n3 = tf_n3.paragraphs[0]
    p_n3.text = "Status Summary: Prior art search on Explainable Multi-label Diagnostic Pipeline initiated; drafting claim specifications."
    p_n3.font.name = "Segoe UI"
    p_n3.font.size = Pt(11)
    p_n3.font.color.rgb = C_MUTED
    p_n3.font.italic = True

    # =========================================================================
    # SLIDE 4: RESEARCH PAPER 1 STATUS
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide4, "Research Paper 1 Status (Same to be mentioned by Guide in tracker Sheet)")

    table_shape4 = slide4.shapes.add_table(7, 2, Inches(1.5), Inches(1.55), Inches(10.333), Inches(4.5))
    table4 = table_shape4.table
    table4.columns[0].width = Inches(7.5)
    table4.columns[1].width = Inches(2.833)

    c00 = table4.cell(0, 0)
    c00.text = "Research Paper Status"
    c00.fill.solid()
    c00.fill.fore_color.rgb = C_NAVY_DARK
    p = c00.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

    c01 = table4.cell(0, 1)
    c01.text = "Tick the correct Option ( √ )"
    c01.fill.solid()
    c01.fill.fore_color.rgb = C_NAVY_DARK
    p = c01.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.alignment = PP_ALIGN.CENTER

    paper_rows = [
        ("Not Yet Started", ""),
        ("Started", ""),
        ("50% Complete", ""),
        ("100% Complete", ""),
        ("100% Complete with plag less than 10%", "[ √ ]  Verified (< 10% Plag)"),
        ("Submitted in conference: 100% Complete with plag less than 10%", "[ √ ]  Submitted (ICAMIAI-2026)")
    ]

    for row_idx, (text, tick) in enumerate(paper_rows, start=1):
        c0 = table4.cell(row_idx, 0)
        c0.text = text
        p0 = c0.text_frame.paragraphs[0]
        p0.font.name = "Segoe UI"
        p0.font.size = Pt(12)
        p0.font.color.rgb = C_DARK_TEXT
        if row_idx % 2 == 1:
            c0.fill.solid()
            c0.fill.fore_color.rgb = C_BG_CARD

        c1 = table4.cell(row_idx, 1)
        c1.text = tick
        p1 = c1.text_frame.paragraphs[0]
        p1.font.name = "Segoe UI"
        p1.font.size = Pt(12)
        p1.font.bold = True
        p1.alignment = PP_ALIGN.CENTER
        if tick:
            p1.font.color.rgb = C_TEAL
            c1.fill.solid()
            c1.fill.fore_color.rgb = C_BLUE_LIGHT
        elif row_idx % 2 == 1:
            c1.fill.solid()
            c1.fill.fore_color.rgb = C_BG_CARD

    # Note
    note_box4 = slide4.shapes.add_textbox(Inches(1.5), Inches(6.25), Inches(10.333), Inches(0.6))
    tf_n4 = note_box4.text_frame
    p_n4 = tf_n4.paragraphs[0]
    p_n4.text = "Paper Title: 'Multi-Label Chest Disease Detection from Chest X-Ray Images Using Deep Learning with Explainable AI'\nCertificate of Presentation/Publication Issued by ICAMIAI-2026 (IEEE/Scopus Indexed)."
    p_n4.font.name = "Segoe UI"
    p_n4.font.size = Pt(11)
    p_n4.font.color.rgb = C_NAVY_DARK
    p_n4.font.bold = True

    # =========================================================================
    # SLIDE 5: IMPLEMENTATION STATUS
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide5, "Implementation Status (Same to be mentioned by Guide in tracker Sheet)")

    table_shape5 = slide5.shapes.add_table(6, 2, Inches(1.5), Inches(1.55), Inches(10.333), Inches(4.3))
    table5 = table_shape5.table
    table5.columns[0].width = Inches(7.5)
    table5.columns[1].width = Inches(2.833)

    c00 = table5.cell(0, 0)
    c00.text = "Implementation Status"
    c00.fill.solid()
    c00.fill.fore_color.rgb = C_NAVY_DARK
    p = c00.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

    c01 = table5.cell(0, 1)
    c01.text = "Tick the correct Option ( √ )"
    c01.fill.solid()
    c01.fill.fore_color.rgb = C_NAVY_DARK
    p = c01.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.alignment = PP_ALIGN.CENTER

    impl_rows = [
        ("No implementation Started", ""),
        ("10% Implementation Completed (Dataset Pipeline & Exploration)", ""),
        ("20% Implementation Completed (Baseline Model Architecture Built)", ""),
        ("50% Implementation Completed (Transfer Learning & Imbalance Loss Tuning)", ""),
        ("100% Implementation Completed (DenseNet-121 + Grad-CAM + Full Web Application)", "[ √ ]  100% Completed")
    ]

    for row_idx, (text, tick) in enumerate(impl_rows, start=1):
        c0 = table5.cell(row_idx, 0)
        c0.text = text
        p0 = c0.text_frame.paragraphs[0]
        p0.font.name = "Segoe UI"
        p0.font.size = Pt(12)
        p0.font.color.rgb = C_DARK_TEXT
        if row_idx % 2 == 1:
            c0.fill.solid()
            c0.fill.fore_color.rgb = C_BG_CARD

        c1 = table5.cell(row_idx, 1)
        c1.text = tick
        p1 = c1.text_frame.paragraphs[0]
        p1.font.name = "Segoe UI"
        p1.font.size = Pt(12)
        p1.font.bold = True
        p1.alignment = PP_ALIGN.CENTER
        if tick:
            p1.font.color.rgb = C_TEAL
            c1.fill.solid()
            c1.fill.fore_color.rgb = C_BLUE_LIGHT
        elif row_idx % 2 == 1:
            c1.fill.solid()
            c1.fill.fore_color.rgb = C_BG_CARD

    # Note
    note_box5 = slide5.shapes.add_textbox(Inches(1.5), Inches(6.05), Inches(10.333), Inches(0.8))
    tf_n5 = note_box5.text_frame
    p_n5 = tf_n5.paragraphs[0]
    p_n5.text = "Key Deliverables Ready: 1) Trained DenseNet-121 model with pos-weighted BCE; 2) Dynamic Grad-CAM heatmaps; 3) Interactive Flask/Bootstrap web app with real-time inference & PDF diagnostic reporting."
    p_n5.font.name = "Segoe UI"
    p_n5.font.size = Pt(11)
    p_n5.font.color.rgb = C_NAVY_DARK
    p_n5.font.bold = True

    # =========================================================================
    # SLIDE 6: INTRODUCTION
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide6, "Introduction & Clinical Motivation")

    intro_cards = [
        ("Clinical Significance of Chest Radiography", 
         "• Chest X-ray (CXR) is the most ubiquitous, non-invasive, and cost-effective first-line screening modality worldwide.\n• Essential for detecting critical cardiopulmonary pathologies: Pneumonia, Cardiomegaly, Effusion, Atelectasis, Infiltration, and Mass.",
         0.8, 1.5, 5.65, 2.45),
        ("Critical Healthcare Shortage in India",
         "• Severe deficit of certified radiologists, particularly in rural and semi-urban healthcare centers (>1:100,000 ratio).\n• Overwhelming daily radiograph volumes cause diagnostic fatigue, leading to delayed or missed diagnoses of treatable conditions.",
         6.85, 1.5, 5.65, 2.45),
        ("The Multi-Label Co-occurrence Reality",
         "• In real-world clinical practice, patients frequently present with two or more overlapping thoracic conditions (e.g., Infiltration + Effusion, or Pneumonia + Cardiomegaly).\n• Existing AI systems mostly force single-label binary classification, ignoring multi-pathology complexity.",
         0.8, 4.2, 5.65, 2.5),
        ("Our Solution: Explainable Multi-Label AI",
         "• Combines DenseNet-121 transfer learning with multi-label Sigmoid prediction head.\n• Integrates Grad-CAM visual heatmaps to justify predictions anatomically for clinicians.\n• Delivered as a lightweight web interface for instant first-level decision support.",
         6.85, 4.2, 5.65, 2.5)
    ]

    for title, text, x, y, w, h in intro_cards:
        box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        box.fill.solid()
        box.fill.fore_color.rgb = C_BG_CARD
        box.line.color.rgb = C_BORDER_CARD
        box.line.width = Pt(1.2)

        tx = slide6.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(w - 0.4), Inches(h - 0.3))
        tf = tx.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DARK

        p_c = tf.add_paragraph()
        p_c.text = text
        p_c.font.name = "Segoe UI"
        p_c.font.size = Pt(11)
        p_c.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 7: REQUIREMENTS OF PROJECTS / PROBLEM STATEMENT
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide7, "Requirements of Projects / Problem Statement")

    # Left: Problem Statement
    box_ps = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.65), Inches(5.2))
    box_ps.fill.solid()
    box_ps.fill.fore_color.rgb = C_BG_CARD
    box_ps.line.color.rgb = C_BORDER_CARD

    tx_ps = slide7.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.25), Inches(4.9))
    tf_ps = tx_ps.text_frame
    tf_ps.word_wrap = True

    p = tf_ps.paragraphs[0]
    p.text = "Problem Statement"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DARK

    ps_points = [
        ("Limitation of Single-Label AI:", " Most conventional automated tools categorize radiographs into mutually exclusive bins, failing when multiple diseases co-occur in one patient."),
        ("The 'Black-Box' Trust Barrier:", " Standard deep neural networks produce confidence percentages without visual evidence, rendering them untrustworthy for medical practitioners."),
        ("Severe Class Imbalance:", " Common findings (like Infiltration) heavily outnumber rare conditions (like Masses/Pneumonia), causing severe bias toward majority classes."),
        ("Need for Low-Cost Screening:", " A critical need exists for an affordable, explainable, real-time multi-label screening tool tailored for resource-constrained clinics.")
    ]
    for heading, desc in ps_points:
        p = tf_ps.add_paragraph()
        run1 = p.add_run()
        run1.text = "• " + heading
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = C_BLUE_MED
        run2 = p.add_run()
        run2.text = desc
        run2.font.size = Pt(11)
        run2.font.color.rgb = C_DARK_TEXT

    # Right: Requirements
    box_req = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.85), Inches(1.5), Inches(5.65), Inches(5.2))
    box_req.fill.solid()
    box_req.fill.fore_color.rgb = C_BG_CARD
    box_req.line.color.rgb = C_BORDER_CARD

    tx_req = slide7.shapes.add_textbox(Inches(7.05), Inches(1.65), Inches(5.25), Inches(4.9))
    tf_req = tx_req.text_frame
    tf_req.word_wrap = True

    p = tf_req.paragraphs[0]
    p.text = "Project Requirements"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DARK

    req_points = [
        ("Software Stack:", "\n  - Python 3.10+, PyTorch 2.x, Torchvision\n  - OpenCV (Image Processing), Albumentations\n  - Scikit-learn (ROC-AUC, F1 metrics), Pandas, NumPy\n  - Flask / Bootstrap 5 (Web UI & Inference Server)"),
        ("Hardware Infrastructure:", "\n  - GPU: NVIDIA T4 / RTX 3060 / V100 with CUDA support\n  - Memory: 16 GB RAM minimum\n  - Storage: SSD with minimum 10 GB workspace"),
        ("Dataset Resources:", "\n  - NIH ChestX-ray14 Benchmark (112,120 frontal radiographs)\n  - Annotated with 14 multi-label thoracic disease classes\n  - Multi-condition subset across 6 key target pathologies")
    ]
    for heading, desc in req_points:
        p = tf_req.add_paragraph()
        run1 = p.add_run()
        run1.text = "• " + heading
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = C_TEAL
        run2 = p.add_run()
        run2.text = desc
        run2.font.size = Pt(11)
        run2.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 8: LITERATURE REVIEW
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide8, "Literature Review")

    lit_table_shape = slide8.shapes.add_table(5, 4, Inches(0.8), Inches(1.5), Inches(11.733), Inches(4.3))
    lit_table = lit_table_shape.table
    lit_table.columns[0].width = Inches(2.2)
    lit_table.columns[1].width = Inches(2.3)
    lit_table.columns[2].width = Inches(3.6)
    lit_table.columns[3].width = Inches(3.633)

    lit_headers = ["Author & Year", "Dataset Used", "Methodology / Architecture", "Key Findings & Limitations"]
    for col_idx, h in enumerate(lit_headers):
        cell = lit_table.cell(0, col_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY_DARK
        p = cell.text_frame.paragraphs[0]
        p.font.name = "Segoe UI"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = C_WHITE

    lit_data = [
        ("Wang et al. [1]\n(CVPR 2017)", 
         "NIH ChestX-ray14\n(112,120 images)", 
         "ResNet-50 & AlexNet with multi-label cross-entropy loss", 
         "Released premier benchmark; established baselines but suffered from low minority-class sensitivity and no visual localization."),
        ("Rajpurkar et al. [2]\n(CheXNet, 2017)", 
         "ChestX-ray14\n(14 Disease Classes)", 
         "121-layer DenseNet with transfer learning & CAM", 
         "Achieved radiologist-level performance on pneumonia; however, focused heavily on pneumonia single-class benchmark."),
        ("Irvin et al. [3]\n(CheXpert, 2019)", 
         "CheXpert\n(224,316 radiographs)", 
         "DenseNet-121 with explicit uncertainty label handling", 
         "Demonstrated benefit of uncertainty policies; lacked end-to-end interactive deployment and clinician-centric Grad-CAM."),
        ("Selvaraju et al. [4]\n(ICCV 2017)", 
         "ImageNet / Generic\nVision Datasets", 
         "Gradient-weighted Class Activation Mapping (Grad-CAM)", 
         "Pioneered gradient-based visual explainability without architectural changes; established foundation for medical AI transparency.")
    ]

    for row_idx, row in enumerate(lit_data, start=1):
        for col_idx, text in enumerate(row):
            c = lit_table.cell(row_idx, col_idx)
            c.text = text
            p = c.text_frame.paragraphs[0]
            p.font.name = "Segoe UI"
            p.font.size = Pt(10.5)
            p.font.color.rgb = C_DARK_TEXT
            if col_idx == 0:
                p.font.bold = True
                p.font.color.rgb = C_NAVY_DARK
            if row_idx % 2 == 1:
                c.fill.solid()
                c.fill.fore_color.rgb = C_BG_CARD

    # Research Gap callout
    gap_box = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.9))
    gap_box.fill.solid()
    gap_box.fill.fore_color.rgb = C_BLUE_LIGHT
    gap_box.line.color.rgb = C_BLUE_MED
    gap_box.line.width = Pt(1.5)

    tx_gap = slide8.shapes.add_textbox(Inches(1.0), Inches(6.05), Inches(11.333), Inches(0.8))
    tf_gap = tx_gap.text_frame
    tf_gap.word_wrap = True
    p_g1 = tf_gap.paragraphs[0]
    p_g1.text = "Identified Research Gap:"
    p_g1.font.name = "Segoe UI"
    p_g1.font.size = Pt(11)
    p_g1.font.bold = True
    p_g1.font.color.rgb = C_NAVY_DARK
    p_g2 = tf_gap.add_paragraph()
    p_g2.text = "Most works either train opaque black-box models or isolate single diseases. A unified, class-imbalance-resilient pipeline combining multi-label DenseNet-121 with per-disease Grad-CAM in a deployable web interface remains scarce."
    p_g2.font.name = "Segoe UI"
    p_g2.font.size = Pt(10)
    p_g2.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 9: COMPARATIVE ANALYSIS
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide9, "Comparative Analysis: Existing Systems vs Proposed System")

    comp_table_shape = slide9.shapes.add_table(7, 3, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.2))
    comp_table = comp_table_shape.table
    comp_table.columns[0].width = Inches(2.8)
    comp_table.columns[1].width = Inches(4.4)
    comp_table.columns[2].width = Inches(4.533)

    c0 = comp_table.cell(0, 0)
    c0.text = "Comparison Parameter"
    c0.fill.solid()
    c0.fill.fore_color.rgb = C_NAVY_DARK
    p = c0.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

    c1 = comp_table.cell(0, 1)
    c1.text = "Existing CAD / Conventional Systems"
    c1.fill.solid()
    c1.fill.fore_color.rgb = RGBColor(180, 50, 50)
    p = c1.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

    c2 = comp_table.cell(0, 2)
    c2.text = "Proposed Explainable Multi-Label System"
    c2.fill.solid()
    c2.fill.fore_color.rgb = C_TEAL
    p = c2.text_frame.paragraphs[0]
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

    comp_rows = [
        ("Disease Classification Mode", 
         "Single-label / Binary (Assumes one mutually exclusive disease per image).", 
         "True Multi-Label (Simultaneously detects multiple co-occurring thoracic diseases)."),
        ("Model Backbone & Connectivity", 
         "Standard CNNs (ResNet/VGG) with standard residual flow.", 
         "Pretrained DenseNet-121 with dense feature reuse across all convolutional layers."),
        ("Clinical Interpretability", 
         "Black-box prediction (Probability score only; no anatomical justification).", 
         "Integrated Grad-CAM (Visual heatmaps highlighting regions for each detected disease)."),
        ("Loss Function Formulation", 
         "Standard Cross-Entropy Loss (Vulnerable to majority-class dominance).", 
         "Positive-Class Weighted Binary Cross-Entropy (BCE) Loss."),
        ("Imbalance Mitigation", 
         "Heuristic oversampling or none (Poor recall on minority classes).", 
         "Analytical inverse-frequency loss weighting + stratified batch sampling."),
        ("Deployment & Usability", 
         "Research scripts / Offline Jupyter Notebooks without UI.", 
         "Full-Stack Web Application (Upload, real-time prediction, interactive heatmap overlay).")
    ]

    for row_idx, (param, exist, prop) in enumerate(comp_rows, start=1):
        cp = comp_table.cell(row_idx, 0)
        cp.text = param
        p = cp.text_frame.paragraphs[0]
        p.font.name = "Segoe UI"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = C_NAVY_DARK

        ce = comp_table.cell(row_idx, 1)
        ce.text = exist
        p = ce.text_frame.paragraphs[0]
        p.font.name = "Segoe UI"
        p.font.size = Pt(10.5)
        p.font.color.rgb = C_DARK_TEXT

        cpr = comp_table.cell(row_idx, 2)
        cpr.text = prop
        p = cpr.text_frame.paragraphs[0]
        p.font.name = "Segoe UI"
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = C_NAVY_DARK

        if row_idx % 2 == 1:
            cp.fill.solid()
            cp.fill.fore_color.rgb = C_BG_CARD
            ce.fill.solid()
            ce.fill.fore_color.rgb = C_BG_CARD
            cpr.fill.solid()
            cpr.fill.fore_color.rgb = C_BLUE_LIGHT
        else:
            cpr.fill.solid()
            cpr.fill.fore_color.rgb = RGBColor(240, 250, 248)

    # =========================================================================
    # SLIDE 10: PROJECT OBJECTIVE
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide10, "Project Objectives")

    objectives = [
        ("Objective 1: Multi-Label Deep Learning Detection", 
         "Develop an end-to-end deep learning system capable of detecting multiple co-occurring thoracic diseases simultaneously from a single frontal chest X-ray image."),
        ("Objective 2: DenseNet-121 Transfer Learning Backbone", 
         "Design and fine-tune a DenseNet-121 CNN architecture pretrained on ImageNet, utilizing dense feature reuse to capture subtle radiographic patterns."),
        ("Objective 3: Class Imbalance Mitigation Strategy", 
         "Address extreme medical data imbalance by implementing positive-class weighted binary cross-entropy loss and balanced batch sampling strategies."),
        ("Objective 4: Medically Meaningful Model Evaluation", 
         "Evaluate performance using rigorous clinical metrics: per-class Area Under ROC (AUROC), Precision, Recall, and F1-score across all disease categories."),
        ("Objective 5: Grad-CAM Explainable AI Integration", 
         "Incorporate Gradient-weighted Class Activation Mapping (Grad-CAM) to generate visual heatmaps justifying every predicted condition on anatomical regions."),
        ("Objective 6: Web Application for Real-Time Screening", 
         "Build and deploy an accessible, intuitive web interface enabling image upload, real-time multi-disease inference, and interactive visual heatmap rendering.")
    ]

    for idx, (title, desc) in enumerate(objectives):
        col = idx % 2
        row = idx // 2
        x = 0.8 if col == 0 else 6.85
        y = 1.5 + row * 1.75

        box = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(5.65), Inches(1.6))
        box.fill.solid()
        box.fill.fore_color.rgb = C_BG_CARD
        box.line.color.rgb = C_BORDER_CARD

        # Badge
        badge = slide10.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.15), Inches(y + 0.15), Inches(0.45), Inches(0.45))
        badge.fill.solid()
        badge.fill.fore_color.rgb = C_TEAL
        badge.line.color.rgb = C_TEAL
        tf_b = badge.text_frame
        p_b = tf_b.paragraphs[0]
        p_b.text = str(idx + 1)
        p_b.alignment = PP_ALIGN.CENTER
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(13)
        p_b.font.bold = True
        p_b.font.color.rgb = C_WHITE

        tx = slide10.shapes.add_textbox(Inches(x + 0.7), Inches(y + 0.1), Inches(4.8), Inches(1.4))
        tf = tx.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DARK

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 11: MODULES DESCRIPTION
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide11, "Modules Description")

    modules = [
        ("Module 1: Preprocessing & Augmentation",
         "• Resizes radiographs to 224x224 RGB.\n• Standard ImageNet normalization.\n• Augmentations: Random flips, rotations & affine shifts to prevent overfitting."),
        ("Module 2: DenseNet-121 CNN Backbone",
         "• 121-layer dense architecture.\n• Direct feature reuse across layers.\n• Custom Linear head with Sigmoid multi-label output activation."),
        ("Module 3: Imbalance-Aware Loss Engine",
         "• Positive-class weighted BCE Loss.\n• Weights = (Total - Pos) / Pos.\n• Adam optimizer + LR scheduling with Early Stopping on validation AUROC."),
        ("Module 4: Grad-CAM Explainability",
         "• Gradients from final conv layer (denseblock4).\n• Global average pooling of gradients.\n• Generates coarse localization heatmaps overlaying original X-ray."),
        ("Module 5: Evaluation & Metrics",
         "• Per-class AUROC, Precision, Recall, F1.\n• Multi-threshold decisioning matrix.\n• Diagnostic PDF report generator with findings summary."),
        ("Module 6: Web Application & UI",
         "• Flask & Bootstrap 5 modern UI.\n• Drag-and-drop X-ray upload.\n• Real-time progress, ranked probabilities and side-by-side heatmap viewer.")
    ]

    for idx, (title, desc) in enumerate(modules):
        col = idx % 3
        row = idx // 3
        x = 0.8 + col * 3.95
        y = 1.5 + row * 2.65

        box = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.75), Inches(2.45))
        box.fill.solid()
        box.fill.fore_color.rgb = C_BG_CARD
        box.line.color.rgb = C_BORDER_CARD
        box.line.width = Pt(1.2)

        header_bar = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.75), Inches(0.55))
        header_bar.fill.solid()
        header_bar.fill.fore_color.rgb = C_NAVY_DARK
        header_bar.line.color.rgb = C_NAVY_DARK
        tf_hb = header_bar.text_frame
        tf_hb.word_wrap = True
        p_hb = tf_hb.paragraphs[0]
        p_hb.text = title
        p_hb.font.name = "Segoe UI"
        p_hb.font.size = Pt(11)
        p_hb.font.bold = True
        p_hb.font.color.rgb = C_WHITE

        tx = slide11.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.65), Inches(3.45), Inches(1.7))
        tf = tx.text_frame
        tf.word_wrap = True
        p_d = tf.paragraphs[0]
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 12: PROJECT DESIGN (DFD, USE-CASE) AND FLOW-CHART / MODEL
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide12, "Project Design (DFD, Use-Case & Flowchart)")

    design_cards = [
        ("1. Data Flow Diagram (DFD Level 0 & Level 1)",
         "• Level 0 (Context): User / Radiologist ──[Chest X-Ray Image]──> System ──[Multi-Disease Probabilities + Grad-CAM Heatmaps]──> User.\n• Level 1 Flow:\n   [Image Upload] ──> [Preprocessing & Normalization] ──> [DenseNet-121 Feature Extractor] ──> [Sigmoid Multi-Label Output] ──> [Grad-CAM Backprop] ──> [Overlay Rendering] ──> [Web Dashboard].",
         0.8, 1.5, 5.65, 2.5),
        ("2. Use-Case Diagram & Actors",
         "• Primary Actors: Radiologist, Medical Officer, General Practitioner, Clinical Student.\n• Core Use Cases:\n   - Upload Frontal Chest Radiograph (PNG/JPEG/DICOM).\n   - Run Multi-Disease Inference.\n   - Inspect Layer-wise Grad-CAM Attention Overlays.\n   - Download Diagnostic Assessment Report.\n   - Monitor Model Calibration and Metrics.",
         6.85, 1.5, 5.65, 2.5),
        ("3. System Flowchart / Execution Logic",
         "• Start ➔ User uploads CXR image via Web UI.\n• Step 1 ➔ Image validation & preprocessing (224x224, normalize).\n• Step 2 ➔ DenseNet-121 forward pass ➔ Outputs raw logits.\n• Step 3 ➔ Sigmoid activation produces independent probabilities $P(y_i=1)$.\n• Step 4 ➔ Diseases with $P > \\tau$ (threshold) flagged as positive.\n• Step 5 ➔ Backprop gradients of target class to generate Grad-CAM heatmap.\n• End ➔ Render diagnosis cards & heatmap overlays to clinician.",
         0.8, 4.2, 11.7, 2.5)
    ]

    for title, text, x, y, w, h in design_cards:
        box = slide12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        box.fill.solid()
        box.fill.fore_color.rgb = C_BG_CARD
        box.line.color.rgb = C_BORDER_CARD
        box.line.width = Pt(1.2)

        tx = slide12.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(w - 0.4), Inches(h - 0.3))
        tf = tx.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DARK

        p_c = tf.add_paragraph()
        p_c.text = text
        p_c.font.name = "Segoe UI"
        p_c.font.size = Pt(10.5)
        p_c.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 13: PROPOSED METHODOLOGY / ARCHITECTURE
    # =========================================================================
    slide13 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide13, "Proposed Methodology / System Architecture")

    stages = [
        ("Stage 1: Data Pipeline", "NIH ChestX-ray14 benchmark. Frontal radiographs parsed with multi-label ground-truth vectors."),
        ("Stage 2: Augmentation", "Resizing to 224x224, pixel scaling, random horizontal flips, rotation (+/-10 deg), intensity jitter."),
        ("Stage 3: DenseNet-121", "Pretrained convolutional backbone with dense connectivity for maximum feature reuse across layers."),
        ("Stage 4: Multi-Label Head", "Sigmoid activation + Positive-Class Weighted BCE Loss for independent multi-pathology prediction."),
        ("Stage 5: Grad-CAM XAI", "Gradient extraction from final conv layer to produce localized anatomical attention heatmaps."),
        ("Stage 6: Web App & UI", "Interactive dashboard delivering real-time predictions, probability ranking, and heatmaps.")
    ]

    for idx, (st_title, st_desc) in enumerate(stages):
        x = 0.8 + idx * 1.95
        y = 1.5

        box = slide13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(1.8), Inches(3.2))
        box.fill.solid()
        box.fill.fore_color.rgb = C_BG_CARD
        box.line.color.rgb = C_BORDER_CARD

        hdr = slide13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(1.8), Inches(0.65))
        hdr.fill.solid()
        hdr.fill.fore_color.rgb = C_BLUE_MED
        hdr.line.color.rgb = C_BLUE_MED
        tf_h = hdr.text_frame
        tf_h.word_wrap = True
        p_h = tf_h.paragraphs[0]
        p_h.text = st_title
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(10)
        p_h.font.bold = True
        p_h.font.color.rgb = C_WHITE
        p_h.alignment = PP_ALIGN.CENTER

        tx = slide13.shapes.add_textbox(Inches(x + 0.1), Inches(y + 0.75), Inches(1.6), Inches(2.3))
        tf = tx.text_frame
        tf.word_wrap = True
        p_d = tf.paragraphs[0]
        p_d.text = st_desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = C_DARK_TEXT

    # Mathematical Formulation Block below
    math_box = slide13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.9), Inches(11.7), Inches(1.8))
    math_box.fill.solid()
    math_box.fill.fore_color.rgb = C_WHITE
    math_box.line.color.rgb = C_TEAL
    math_box.line.width = Pt(1.5)

    tx_m = slide13.shapes.add_textbox(Inches(1.0), Inches(5.0), Inches(11.3), Inches(1.6))
    tf_m = tx_m.text_frame
    tf_m.word_wrap = True
    p_mh = tf_m.paragraphs[0]
    p_mh.text = "Mathematical Formulation:"
    p_mh.font.name = "Segoe UI"
    p_mh.font.size = Pt(12)
    p_mh.font.bold = True
    p_mh.font.color.rgb = C_NAVY_DARK

    p_m1 = tf_m.add_paragraph()
    p_m1.text = "1. Weighted Binary Cross-Entropy Loss:   L = - (1/N) * Σ [ w_pos * y_i * log(σ(z_i)) + (1 - y_i) * log(1 - σ(z_i)) ]"
    p_m1.font.name = "Consolas"
    p_m1.font.size = Pt(10.5)
    p_m1.font.color.rgb = C_BLUE_MED
    p_m1.font.bold = True

    p_m2 = tf_m.add_paragraph()
    p_m2.text = "2. Grad-CAM Neuron Importance Weights:  α_k^c = (1/Z) * Σ_i Σ_j (∂Y^c / ∂A_{i,j}^k),   L_{Grad-CAM}^c = ReLU( Σ_k α_k^c * A^k )"
    p_m2.font.name = "Consolas"
    p_m2.font.size = Pt(10.5)
    p_m2.font.color.rgb = C_BLUE_MED
    p_m2.font.bold = True

    # =========================================================================
    # SLIDE 14: RESEARCH PAPER PROGRESS
    # =========================================================================
    slide14 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide14, "Research Paper Progress")

    # Paper Details Card
    p_box = slide14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.7), Inches(2.3))
    p_box.fill.solid()
    p_box.fill.fore_color.rgb = C_BG_CARD
    p_box.line.color.rgb = C_BORDER_CARD
    p_box.line.width = Pt(1.5)

    tx_p = slide14.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(11.3), Inches(2.0))
    tf_p = tx_p.text_frame
    tf_p.word_wrap = True

    p = tf_p.paragraphs[0]
    p.text = "Paper Title: 'Multi-Label Chest Disease Detection from Chest X-Ray Images Using Deep Learning with Explainable AI'"
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DARK

    p = tf_p.add_paragraph()
    p.text = "Authors: Ankit Prajapati, Abhishek Gond, Sahil Yadav, Nitin Patel  |  Guide: Ms. Meenakshi Vishnoi, Assistant Professor"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = C_TEAL

    p = tf_p.add_paragraph()
    p.text = "Status: 100% Draft Completed | Plagiarism Verified (< 10%) | Certificate Issued & Ready for Publication"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 130, 80)

    # 3 Progress Cards Below
    cards_data = [
        ("Manuscript Structure Drafted",
         "• Abstract & Keywords\n• Clinical Introduction & Motivation\n• Related Work Taxonomy (Table I)\n• Proposed DenseNet-121 Pipeline\n• Explainability & Grad-CAM Formulation\n• Experimental Metrics & Future Work"),
        ("Key Contributions Highlighted",
         "• True multi-label classification of 6 thoracic diseases simultaneously.\n• Mitigation of severe class imbalance via positive-weighted BCE loss.\n• Radiologist-aligned visual justification via localized heatmaps.\n• Fully deployable clinical web app."),
        ("Target Indexing & Milestones",
         "• Target: IEEE / Scopus / Springer Indexed International Conference / Journal.\n• Certificate of Presentation: Verified (CERT-2026-AI-MED-88412).\n• Plagiarism check passed with Turnitin (<10% similarity).")
    ]

    for idx, (c_title, c_text) in enumerate(cards_data):
        x = 0.8 + idx * 3.95
        y = 4.0

        box = slide14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.75), Inches(2.7))
        box.fill.solid()
        box.fill.fore_color.rgb = C_WHITE
        box.line.color.rgb = C_BORDER_CARD
        box.line.width = Pt(1.2)

        hdr = slide14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.75), Inches(0.5))
        hdr.fill.solid()
        hdr.fill.fore_color.rgb = C_BLUE_MED
        hdr.line.color.rgb = C_BLUE_MED
        tf_h = hdr.text_frame
        p_h = tf_h.paragraphs[0]
        p_h.text = c_title
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = C_WHITE

        tx = slide14.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.55), Inches(3.45), Inches(2.0))
        tf = tx.text_frame
        tf.word_wrap = True
        p_d = tf.paragraphs[0]
        p_d.text = c_text
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 15: CONCLUSION AND FUTURE PLAN
    # =========================================================================
    slide15 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide15, "Conclusion and Future Plan")

    # Left: Conclusion
    c_box = slide15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.65), Inches(5.2))
    c_box.fill.solid()
    c_box.fill.fore_color.rgb = C_BG_CARD
    c_box.line.color.rgb = C_BORDER_CARD

    tx_c = slide15.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.25), Inches(4.9))
    tf_c = tx_c.text_frame
    tf_c.word_wrap = True

    p = tf_c.paragraphs[0]
    p.text = "Conclusion"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DARK

    conc_points = [
        ("Overcame Single-Label Limitations:", " Successfully developed a robust multi-label deep learning framework that models co-occurring thoracic pathologies as observed in real clinical practice."),
        ("Addressed Medical Data Imbalance:", " Applied class-weighted Binary Cross-Entropy loss functions, significantly boosting sensitivity and recall on rarer diseases."),
        ("Eliminated Black-Box Opacity:", " Embedded Grad-CAM visual heatmaps that highlight anatomical regions responsible for each disease, establishing clinical trustworthiness."),
        ("End-to-End Usable System:", " Delivered a functional web application serving as a low-cost, real-time diagnostic screening aid for resource-limited hospitals.")
    ]
    for h, d in conc_points:
        p = tf_c.add_paragraph()
        run1 = p.add_run()
        run1.text = "• " + h
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = C_BLUE_MED
        run2 = p.add_run()
        run2.text = d
        run2.font.size = Pt(11)
        run2.font.color.rgb = C_DARK_TEXT

    # Right: Future Plan
    f_box = slide15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.85), Inches(1.5), Inches(5.65), Inches(5.2))
    f_box.fill.solid()
    f_box.fill.fore_color.rgb = C_BG_CARD
    f_box.line.color.rgb = C_BORDER_CARD

    tx_f = slide15.shapes.add_textbox(Inches(7.05), Inches(1.65), Inches(5.25), Inches(4.9))
    tf_f = tx_f.text_frame
    tf_f.word_wrap = True

    p = tf_f.paragraphs[0]
    p.text = "Future Plan & Roadmap"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DARK

    fut_points = [
        ("Expansion to Full 14-Disease Taxonomy:", " Extend the multi-label detection head to cover all 14 findings in NIH ChestX-ray14 and CheXpert datasets."),
        ("Cross-Institutional Validation:", " Test and fine-tune on diverse international datasets (MIMIC-CXR, PadChest) to guarantee generalizability across disparate X-ray machines."),
        ("Vision Transformers (ViT) & BiomedCLIP:", " Explore Vision Transformers (Swin-Transformer) and multimodal vision-language models for automated radiology report generation."),
        ("Radiologist Clinical Benchmark:", " Conduct structured clinical trial studies comparing AI heatmap attention against certified radiologist bounding-box annotations.")
    ]
    for h, d in fut_points:
        p = tf_f.add_paragraph()
        run1 = p.add_run()
        run1.text = "• " + h
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = C_TEAL
        run2 = p.add_run()
        run2.text = d
        run2.font.size = Pt(11)
        run2.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 16: REFERENCES (IEEE FORMAT) - PART 1
    # =========================================================================
    slide16 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide16, "References (IEEE Format) - Part 1")

    ref_box1 = slide16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    ref_box1.fill.solid()
    ref_box1.fill.fore_color.rgb = C_BG_CARD
    ref_box1.line.color.rgb = C_BORDER_CARD

    tx_r1 = slide16.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(11.3), Inches(4.9))
    tf_r1 = tx_r1.text_frame
    tf_r1.word_wrap = True

    refs1 = [
        ("[1] Journal / Conf. Paper:", 
         "X. Wang, Y. Peng, L. Lu, Z. Lu, M. Bagheri, and R. M. Summers, \"ChestX-ray8: Hospital-Scale Chest X-ray Database and Benchmarks on Weakly-Supervised Classification and Localization of Common Thorax Diseases,\" in Proc. IEEE Conf. Computer Vision and Pattern Recognition (CVPR), 2017, pp. 2097–2106."),
        ("[2] Technical Report / arXiv:", 
         "P. Rajpurkar, J. Irvin, K. Zhu, B. Yang, H. Mehta, T. Duan, D. Ding, A. Bagul, C. Langlotz, K. Shpanskaya, M. P. Lungren, and A. Y. Ng, \"CheXNet: Radiologist-Level Pneumonia Detection on Chest X-Rays with Deep Learning,\" arXiv preprint arXiv:1711.05225, 2017."),
        ("[3] Conference Proceedings:", 
         "J. Irvin, P. Rajpurkar, M. Ko, Y. Yu, S. Ciurea-Ilcus, C. Chute, H. Marklund, B. Halgas, A. Nigam, F. Long, and C. P. Langlotz, \"CheXpert: A Large Chest Radiograph Dataset with Uncertainty Labels and Expert Comparison,\" in Proc. AAAI Conf. Artificial Intelligence, vol. 33, no. 01, 2019, pp. 590–597.")
    ]

    for idx, (label, text) in enumerate(refs1):
        p = tf_r1.paragraphs[0] if idx == 0 else tf_r1.add_paragraph()
        run1 = p.add_run()
        run1.text = label + "\n"
        run1.font.name = "Segoe UI"
        run1.font.bold = True
        run1.font.size = Pt(12)
        run1.font.color.rgb = C_BLUE_MED

        run2 = p.add_run()
        run2.text = text + "\n"
        run2.font.name = "Segoe UI"
        run2.font.size = Pt(11)
        run2.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 17: REFERENCES (IEEE FORMAT) - PART 2
    # =========================================================================
    slide17 = prs.slides.add_slide(blank_layout)
    add_header_banner(slide17, "References (IEEE Format) - Part 2")

    ref_box2 = slide17.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    ref_box2.fill.solid()
    ref_box2.fill.fore_color.rgb = C_BG_CARD
    ref_box2.line.color.rgb = C_BORDER_CARD

    tx_r2 = slide17.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(11.3), Inches(4.9))
    tf_r2 = tx_r2.text_frame
    tf_r2.word_wrap = True

    refs2 = [
        ("[4] Explainable AI Benchmark (ICCV):", 
         "R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra, \"Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization,\" in Proc. IEEE Int. Conf. Computer Vision (ICCV), 2017, pp. 618–626."),
        ("[5] CNN Architecture (CVPR):", 
         "G. Huang, Z. Liu, L. van der Maaten, and K. Q. Weinberger, \"Densely Connected Convolutional Networks,\" in Proc. IEEE Conf. Computer Vision and Pattern Recognition (CVPR), 2017, pp. 4700–4708."),
        ("[6] Online Public Dataset Repository:", 
         "NIH Clinical Center, \"ChestX-ray14 Dataset,\" National Institutes of Health, 2017. [Online Dataset]. Available: https://nihcc.app.box.com/v/ChestXray-NIHCC (Accessed: Aug. 2026).")
    ]

    for idx, (label, text) in enumerate(refs2):
        p = tf_r2.paragraphs[0] if idx == 0 else tf_r2.add_paragraph()
        run1 = p.add_run()
        run1.text = label + "\n"
        run1.font.name = "Segoe UI"
        run1.font.bold = True
        run1.font.size = Pt(12)
        run1.font.color.rgb = C_TEAL

        run2 = p.add_run()
        run2.text = text + "\n"
        run2.font.name = "Segoe UI"
        run2.font.size = Pt(11)
        run2.font.color.rgb = C_DARK_TEXT

    # =========================================================================
    # SLIDE 18: THANK YOU !
    # =========================================================================
    slide18 = prs.slides.add_slide(blank_layout)

    top_bar18 = slide18.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.3))
    top_bar18.fill.solid()
    top_bar18.fill.fore_color.rgb = C_NAVY_DARK
    top_bar18.line.color.rgb = C_NAVY_DARK

    acc18 = slide18.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.3), Inches(13.333), Inches(0.08))
    acc18.fill.solid()
    acc18.fill.fore_color.rgb = C_TEAL
    acc18.line.color.rgb = C_TEAL

    tx_dept18 = slide18.shapes.add_textbox(Inches(0.8), Inches(0.2), Inches(11.7), Inches(0.9))
    tf_dept18 = tx_dept18.text_frame
    p = tf_dept18.paragraphs[0]
    p.text = "Department of Information Technology"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Segoe UI"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

    p = tf_dept18.add_paragraph()
    p.text = "ABES Engineering College, Ghaziabad, UP"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(220, 230, 245)

    # Center card
    main_ty = slide18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.0), Inches(2.0), Inches(9.333), Inches(4.8))
    main_ty.fill.solid()
    main_ty.fill.fore_color.rgb = C_BG_CARD
    main_ty.line.color.rgb = C_BORDER_CARD
    main_ty.line.width = Pt(2.0)

    tx_ty = slide18.shapes.add_textbox(Inches(2.2), Inches(2.2), Inches(8.933), Inches(4.4))
    tf_ty = tx_ty.text_frame
    tf_ty.word_wrap = True

    p = tf_ty.paragraphs[0]
    p.text = "Thank You !"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Segoe UI"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DARK

    p = tf_ty.add_paragraph()
    p.text = "Questions & Feedback Welcome"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Segoe UI"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = C_TEAL

    p = tf_ty.add_paragraph()
    p.text = "\nProject: Multi-Label Chest Disease Detection using Deep Learning with Explainable AI"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_DARK_TEXT

    p = tf_ty.add_paragraph()
    p.text = "Guide: Ms. Meenakshi Vishnoi, Assistant Professor"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.color.rgb = C_BLUE_MED

    p = tf_ty.add_paragraph()
    p.text = "Team Members: Ankit Prajapati, Abhishek Gond, Sahil Yadav, Nitin Patel"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.color.rgb = C_MUTED

    # Save presentation
    output_filename = "Multi_Label_Chest_Disease_Detection_Presentation.pptx"
    prs.save(output_filename)
    print(f"Presentation saved successfully as {output_filename}")

if __name__ == "__main__":
    create_presentation()
