import sys
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    # 16:9 widescreen
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Professional Academic Palette (Clean, High Contrast, Human)
    SLIDE_BG = RGBColor(248, 250, 252)     # Slate 50 (Very soft clean gray)
    WHITE = RGBColor(255, 255, 255)
    CARD_BORDER = RGBColor(226, 232, 240)  # Slate 200
    CARD_BORDER_DARK = RGBColor(203, 213, 225)
    
    PRIMARY_NAVY = RGBColor(15, 23, 42)    # Slate 900
    HEADER_BLUE = RGBColor(30, 58, 138)    # Blue 900
    ACCENT_BLUE = RGBColor(2, 132, 199)    # Sky 600
    ACCENT_CYAN = RGBColor(14, 116, 144)   # Cyan 700
    TEXT_MAIN = RGBColor(15, 23, 42)       # Slate 900 (High contrast)
    TEXT_BODY = RGBColor(51, 65, 85)       # Slate 700
    TEXT_MUTED = RGBColor(100, 116, 139)   # Slate 500
    ACCENT_GREEN = RGBColor(16, 185, 129)  # Emerald 500
    ACCENT_RED = RGBColor(225, 29, 72)     # Rose 600

    def set_slide_background(slide, color=SLIDE_BG):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = color
        bg.line.fill.background()
        return bg

    def add_clean_header(slide, slide_num, tag_text, title_text, subtitle_text):
        # Top rule accent line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.04))
        line.fill.solid()
        line.fill.fore_color.rgb = ACCENT_BLUE
        line.line.fill.background()

        # Top Header Box
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.48), Inches(11.733), Inches(0.85))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        tf.margin_right = Inches(0)
        tf.margin_bottom = Inches(0)

        # Tag line with slide number
        p_tag = tf.paragraphs[0]
        p_tag.text = f"{slide_num}  |  {tag_text.upper()}"
        p_tag.font.size = Pt(10)
        p_tag.font.bold = True
        p_tag.font.color.rgb = ACCENT_CYAN

        # Title
        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(20)
        p_title.font.bold = True
        p_title.font.color.rgb = PRIMARY_NAVY
        p_title.space_before = Pt(2)

        # Subtitle
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = TEXT_MUTED
        p_sub.space_before = Pt(2)

    def add_bottom_takeaway(slide, text):
        bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.8), Inches(11.733), Inches(0.42))
        bar.fill.solid()
        bar.fill.fore_color.rgb = RGBColor(241, 245, 249) # Slate 100
        bar.line.color.rgb = RGBColor(203, 213, 225)
        bar.line.width = Pt(1)
        tf = bar.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.08)
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_NAVY

    def add_white_card(slide, left, top, width, height, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
        return card

    # =========================================================================
    # SLIDE 1: FORMAL ACADEMIC TITLE SLIDE (Clean, Human, Dignified)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, WHITE)

    # Top Department Header Bar
    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = HEADER_BLUE
    top_bar.line.fill.background()

    # Institute Info
    tb_inst = s1.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.733), Inches(0.9))
    tf_inst = tb_inst.text_frame
    tf_inst.word_wrap = True
    tf_inst.margin_left = tf_inst.margin_top = tf_inst.margin_right = tf_inst.margin_bottom = 0
    p1 = tf_inst.paragraphs[0]
    p1.text = "ZEAL COLLEGE OF ENGINEERING AND RESEARCH, PUNE"
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.color.rgb = HEADER_BLUE
    p2 = tf_inst.add_paragraph()
    p2.text = "Department of Electronics and Computer Engineering  ·  Academic Year 2026 – 2027"
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(3)

    # Main Project Title Box
    title_card = add_white_card(s1, Inches(0.8), Inches(1.6), Inches(11.733), Inches(2.3), RGBColor(203, 213, 225))
    title_card.fill.fore_color.rgb = RGBColor(248, 250, 252)
    tf_tc = title_card.text_frame
    tf_tc.word_wrap = True
    tf_tc.margin_left = Inches(0.5)
    tf_tc.margin_right = Inches(0.5)
    tf_tc.margin_top = Inches(0.3)
    p_milestone = tf_tc.paragraphs[0]
    p_milestone.text = "B.E. PROJECT REVIEW II PRESENTATION  (30% PROGRESS DELIVERABLE)"
    p_milestone.font.size = Pt(11)
    p_milestone.font.bold = True
    p_milestone.font.color.rgb = ACCENT_CYAN

    p_proj = tf_tc.add_paragraph()
    p_proj.text = "Privacy-Preserving On-Device Financial Intelligence\nand Hybrid Smishing Detection System"
    p_proj.font.size = Pt(24)
    p_proj.font.bold = True
    p_proj.font.color.rgb = PRIMARY_NAVY
    p_proj.space_before = Pt(8)

    # 3 Member Cards
    card_w = Inches(3.64)
    gap = Inches(0.4)
    y_dev = Inches(4.2)
    h_dev = Inches(2.2)

    dev_info = [
        ("Developer 1", "ML & Security Lead", [
            "Dataset Curation & Normalization",
            "Python NLP & TFLite Quantization",
            "Hybrid Heuristic Risk Engine"
        ]),
        ("Developer 2", "Frontend & Mobile Lead", [
            "Flutter Mobile Application UI",
            "Spending Charts (fl_chart)",
            "Examiner Demo Sandbox View"
        ]),
        ("Developer 3", "Android Native & DB Lead", [
            "Kotlin BroadcastReceiver Bridge",
            "Encrypted Hive Local Database",
            "Background SMS Ingestion"
        ])
    ]

    for idx, (dev_name, dev_role, tasks) in enumerate(dev_info):
        c = add_white_card(s1, Inches(0.8) + idx * (card_w + gap), y_dev, card_w, h_dev)
        tf_c = c.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = Inches(0.3)
        tf_c.margin_right = Inches(0.3)
        tf_c.margin_top = Inches(0.2)

        p_name = tf_c.paragraphs[0]
        p_name.text = dev_name
        p_name.font.size = Pt(13)
        p_name.font.bold = True
        p_name.font.color.rgb = PRIMARY_NAVY

        p_role = tf_c.add_paragraph()
        p_role.text = dev_role
        p_role.font.size = Pt(11)
        p_role.font.bold = True
        p_role.font.color.rgb = ACCENT_BLUE
        p_role.space_before = Pt(2)

        for task in tasks:
            pt = tf_c.add_paragraph()
            pt.text = "• " + task
            pt.font.size = Pt(9.5)
            pt.font.color.rgb = TEXT_BODY
            pt.space_before = Pt(4)

    # Guide & Date Footer
    tb_foot = s1.shapes.add_textbox(Inches(0.8), Inches(6.6), Inches(11.733), Inches(0.5))
    tf_f = tb_foot.text_frame
    tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
    pf = tf_f.paragraphs[0]
    pf.text = "Project Guide: Prof. [Guide Name]   |   Presentation Date: October 03, 2026   |   Zeal ECE Review Panel"
    pf.font.size = Pt(11)
    pf.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 2: INTRODUCTION
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_clean_header(s2, "01", "Context & Background", "The Indian Digital Payment Boom and Emerging Threats",
                     "Why personal financial messaging in India demands a privacy-first, on-device intelligence framework")

    w2 = Inches(5.66)
    h2 = Inches(5.1)

    # Left: UPI Growth & SMS Stream
    c_l = add_white_card(s2, Inches(0.8), Inches(1.5), w2, h2)
    tf = c_l.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "The Indian Digital Payment Landscape"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    pts_l = [
        ("100+ Billion Annual UPI Volume:", "India's UPI ecosystem has scaled beyond 100 billion annual transactions, making digital micropayments ubiquitous across all demographics."),
        ("SMS as the Universal Notification Ledger:", "Every bank (SBI, HDFC, ICICI, Axis) and payment gateway transmits instantaneous, automated SMS receipts for debits and credits."),
        ("Unstructured Real-Time Data Stream:", "Transaction SMS contains crucial financial data (Amount, Merchant, Timestamp, Balance), but arrives as unstructured text."),
        ("Absence of Intelligent Organization:", "Users struggle to monitor micro-spending, recurring subscriptions, and monthly category budgets across fragmented accounts.")
    ]
    for bold_prefix, text in pts_l:
        p_pt = tf.add_paragraph()
        p_pt.text = bold_prefix + " " + text
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(10)

    # Right: Smishing Threat
    c_r = add_white_card(s2, Inches(6.86), Inches(1.5), w2, h2)
    tf = c_r.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "The Escalating Smishing Attack Vector"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_RED

    pts_r = [
        ("Smishing is the #1 Mobile Threat:", "SMS phishing ('Smishing') has surged in India, targeting mobile banking users through highly deceptive social engineering lures."),
        ("Exploitation of Urgent Templates:", "Attackers disguise fraudulent texts as urgent Electricity disconnection notices, SBI PAN/KYC blockages, and bogus cashback credits."),
        ("Adversarial Text Evasion Tactics:", "Fraudsters inject zero-width spaces, Cyrillic homoglyphs, and typosquatting URLs, easily bypassing carrier-level keyword filters."),
        ("Catastrophic Financial Loss:", "A single fraudulent interaction (e.g. entering an OTP on a malicious link) leads to instant account compromise and unauthorized debits.")
    ]
    for bold_prefix, text in pts_r:
        p_pt = tf.add_paragraph()
        p_pt.text = bold_prefix + " " + text
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(10)

    add_bottom_takeaway(s2, "■ KEY TAKEAWAY: Personal finance apps and security filters operate in silos — leaving users unprotected from targeted financial fraud.")

    # =========================================================================
    # SLIDE 3: PROBLEM STATEMENT
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_clean_header(s3, "02", "Problem Statement", "The Structural Dichotomy in Modern Mobile Solutions",
                     "Existing market solutions force users to compromise either on personal privacy or on scam defense")

    # 2 Comparison Columns
    c_p1 = add_white_card(s3, Inches(0.8), Inches(1.5), w2, h2, RGBColor(254, 205, 211))
    tf = c_p1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "Current Solution Deficiencies"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_RED

    pts_p1 = [
        ("Invasive Cloud Data Uploads:", "Apps like Axio and Walnut upload unencrypted SMS logs to remote cloud servers, creating severe surveillance and data breach risks."),
        ("No Fraud Mitigation in Finance Apps:", "Commercial expense apps blindly parse fraudulent SMS (e.g., '₹25,000 credited click here') as legitimate income, misleading users."),
        ("Carrier Filters Lack Local Context:", "Telecom AI filters (e.g., Airtel) inspect traffic routing metadata at the network layer, with zero access to client-side transaction context."),
        ("Zero Decision Transparency:", "Commercial tools offer opaque black-box outputs without explaining why a sender or link was flagged.")
    ]
    for bold_prefix, text in pts_p1:
        p_pt = tf.add_paragraph()
        p_pt.text = bold_prefix + " " + text
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(10)

    # Right: Our Proposed Approach
    c_p2 = add_white_card(s3, Inches(6.86), Inches(1.5), w2, h2, RGBColor(167, 243, 208))
    tf = c_p2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "Our Proposed Local-First Resolution"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    pts_p2 = [
        ("100% On-Device Data Sovereignty:", "All regex parsing, category NLP, and smishing classification execute entirely offline inside the client phone with zero cloud communication."),
        ("Dual Deterministic & AI Architecture:", "Deterministic Regex extracts numerical amounts with 100% precision, while quantized TFLite models classify merchant semantics."),
        ("Hybrid Scam Risk Scoring:", "Additive scoring combines ML probability with deterministic heuristics (suspicious URLs, urgency keywords, OTP patterns)."),
        ("Encrypted Local Hive Database:", "All transaction records and budget trends are saved locally in an encrypted Hive NoSQL database at ₹0 server infrastructure cost.")
    ]
    for bold_prefix, text in pts_p2:
        p_pt = tf.add_paragraph()
        p_pt.text = bold_prefix + " " + text
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(10)

    add_bottom_takeaway(s3, "■ PROBLEM DEFINITION: Engineering an offline, explainable mobile system executing sub-50ms parsing and scam scoring at zero server cost.")

    # =========================================================================
    # SLIDE 4: ABSTRACT
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_clean_header(s4, "03", "Executive Summary", "Project Abstract",
                     "A unified on-device framework combining financial NLP and hybrid fraud mitigation")

    c_ab = add_white_card(s4, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.1))
    tf = c_ab.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.5)
    tf.margin_right = Inches(0.5)
    tf.margin_top = Inches(0.4)

    paras = [
        "This project presents an on-device, privacy-preserving financial intelligence and hybrid smishing detection system developed for Android smartphones using the Flutter framework, native Kotlin background bridges, and quantized TensorFlow Lite (TFLite) models. In response to escalating mobile messaging scams and the invasive cloud-upload practices of commercial expense trackers, our solution intercepts incoming financial SMS in real-time entirely offline, guaranteeing zero external data transmission.",
        "The architecture implements a decoupled, multi-stage processing pipeline: (1) an adversarial text preprocessor normalizes obfuscated characters and homoglyphs; (2) a deterministic regular expression engine extracts critical transaction attributes (Amount, Merchant, Bank, and Debit/Credit status) with mathematical precision; (3) a quantized TFLite NLP classifier sorts transactions into 12 semantic expense categories; (4) a TFLite smishing classifier calculates fraud probability; and (5) a Hybrid Scam Risk Engine synthesizes the ML probability with deterministic heuristics (suspicious URL checks, urgency keywords, OTP request traps) into an explainable risk score.",
        "Validated against recent IEEE literature benchmarks (Samsung Research 2024, PHILDER 2025, George et al. 2025), the proposed system achieves sub-50ms inference latency, encrypted local Hive DB persistence, and ₹0 server cost — successfully bridging the research gap between personal financial management and mobile cybersecurity."
    ]

    for idx, p_text in enumerate(paras):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = p_text
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT_BODY
        p.line_spacing = 1.25
        if idx > 0:
            p.space_before = Pt(10)

    p_kw = tf.add_paragraph()
    p_kw.text = "Index Terms — On-Device AI, Smishing Detection, Privacy-Preserving FinTech, TensorFlow Lite, Flutter, Hive DB, Indian UPI."
    p_kw.font.size = Pt(11)
    p_kw.font.bold = True
    p_kw.font.color.rgb = ACCENT_CYAN
    p_kw.space_before = Pt(16)

    add_bottom_takeaway(s4, "■ CORE CONTRIBUTION: Proving that lightweight, quantized models on consumer smartphones can replace privacy-invasive cloud tracking.")

    # =========================================================================
    # SLIDE 5: MOTIVATION, OBJECTIVES & SCOPE
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_clean_header(s5, "04", "Foundation & Scope", "Motivation, Project Objectives, and Boundary Scope",
                     "Clear engineering goals, foundational drivers, and defined boundaries for Project Review II")

    w3 = Inches(3.64)
    h3 = Inches(5.1)
    gap3 = Inches(0.4)

    # 1. Motivation
    c_m = add_white_card(s5, Inches(0.8), Inches(1.5), w3, h3)
    tf = c_m.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "1. Motivation"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    m_items = [
        ("Data Sovereignty:", "Financial transaction logs reveal confidential personal habits and must never be centralized on third-party cloud servers."),
        ("Democratizing Scam Defense:", "Digital payment adopters in Tier 2/3 cities are disproportionately targeted by electricity & banking smishing."),
        ("Overcoming Carrier Limits:", "Carrier network filters cannot inspect encrypted app data; intelligence must live on the endpoint device.")
    ]
    for b_title, b_desc in m_items:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(10)

    # 2. Objectives
    c_o = add_white_card(s5, Inches(0.8) + w3 + gap3, Inches(1.5), w3, h3)
    tf = c_o.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "2. Specific Objectives"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    o_items = [
        ("Deterministic Parsing:", "Build regex engine achieving >98% accuracy on amount, bank shortcode, and debit/credit extraction."),
        ("12-Class TFLite NLP:", "Train and quantize Model 1 (<200 kB) to sort merchant tokens into 12 semantic spending categories."),
        ("Adversarial Scam Model:", "Deploy TFLite Model 2 to detect obfuscated smishing messages with >95% accuracy."),
        ("Hybrid Explainable Risk:", "Combine ML probability with heuristic rules into explainable risk reason tags."),
        ("Local Encrypted Storage:", "Persist data in Hive DB with zero network latency and ₹0 recurring cost.")
    ]
    for b_title, b_desc in o_items:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(8)

    # 3. Scope
    c_s = add_white_card(s5, Inches(0.8) + (w3 + gap3) * 2, Inches(1.5), w3, h3)
    tf = c_s.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "3. Project Scope"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    s_items = [
        ("Target Platform:", "Android OS smartphones running Android 10+ (API level 29 and higher) with minimum 2GB RAM."),
        ("Supported Formats:", "Indian UPI SMS (Paytm, PhonePe, GPay), major bank alerts (SBI, HDFC, ICICI, Axis), and utility smishing."),
        ("Predictive Scope:", "Deterministic 28–30 day autopay and recurring payment pattern detection."),
        ("Boundaries (Out-of-Scope):", "iOS devices (Apple restricts background SMS reading APIs), web dashboards, and paper receipt OCR.")
    ]
    for b_title, b_desc in s_items:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(10)

    add_bottom_takeaway(s5, "■ SCOPE DEFINITION: Tailored specifically for consumer Android smartphones processing Indian banking and utility SMS formats.")

    # =========================================================================
    # SLIDE 6: LITERATURE REVIEW TABLE (Spacious, Clean, Human)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_clean_header(s6, "05", "Literature Review", "Comparative Evaluation of Core Peer-Reviewed Papers",
                     "Analysis of 4 IEEE benchmark publications and how our proposed architecture addresses their limitations")

    table_shape = s6.shapes.add_table(5, 5, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.0))
    tbl = table_shape.table
    tbl.columns[0].width = Inches(2.3)
    tbl.columns[1].width = Inches(2.1)
    tbl.columns[2].width = Inches(2.4)
    tbl.columns[3].width = Inches(2.4)
    tbl.columns[4].width = Inches(2.533)

    headers = ["Paper Title & Author", "Domain / Method", "Key Contribution", "Identified Limitation", "How Our Project Solves It"]
    for i, h in enumerate(headers):
        cell = tbl.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = HEADER_BLUE
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10.5)
            p.font.bold = True
            p.font.color.rgb = WHITE
            p.alignment = PP_ALIGN.CENTER

    lit_rows = [
        ("On-Device Smishing Classifier...\n(Samsung Research, 2024)\nJ. W. Seo et al. · IEEE Access",
         "Mobile Cybersecurity\nLightweight Deep Learning\nAdversarial Text Evasion",
         "Proves on-device smishing is viable at 127 kB model size with 99% accuracy.",
         "Purely a security detector; zero financial extraction or expense analytics.",
         "Integrates on-device fraud mitigation directly into personal expense tracking."),

        ("PHILDER: Intelligent Phishing...\n(IEEE Access 2025)\nG. D. Bispo et al.",
         "Edge AI Optimization\nQuantized ML Models\nResource-Limited Devices",
         "Demonstrates quantized inference feasibility on memory-constrained hardware.",
         "Evaluated only on web/email URLs; lacks mobile SMS parsing & banking context.",
         "Optimizes TFLite INT8 pipeline tailored specifically for Indian banking SMS."),

        ("Cross-Platform vs. Native...\n(IEEE ICCIST 2025)\nK. George et al. (CHRIST Univ)",
         "Mobile Architecture\nFlutter vs. React Native\nAndroid Expense Benchmark",
         "Empirically proves Flutter startup (2.4s) & memory superiority over React Native.",
         "Evaluated on basic manual-entry app without AI, NLP, or scam detection.",
         "Uses Flutter + Dart FFI to run quantized TFLite models and Hive DB offline."),

        ("Expensa: Offline Mobile App...\n(IEEE ICIC 2025)\nK. S. Luwida & F. R. Maulida",
         "Personal Finance UI\nLocal Data Handling\nOffline Mobile Architecture",
         "Reveals 66% of users avoid cloud expense apps due to privacy fears.",
         "Relies on tedious manual entry; lacks automated SMS parsing or security.",
         "Automates logging via background Kotlin SMS listener while staying 100% offline.")
    ]

    for r_idx, row in enumerate(lit_rows):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 0 else RGBColor(241, 245, 249)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(9.5)
                p.font.color.rgb = TEXT_MAIN
                if c_idx == 0:
                    p.font.bold = True

    add_bottom_takeaway(s6, "■ SUBMISSION REQUIREMENT: Complete full-text hard copies of all 4 IEEE research papers are submitted with this review.")

    # =========================================================================
    # SLIDE 7: METHODOLOGY (2-Column Flow: Process on Left, Risk Rules on Right)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_clean_header(s7, "06", "System Methodology", "End-to-End Processing Pipeline & Hybrid Risk Engine",
                     "A decoupled, multi-stage processing architecture executing in sub-50 milliseconds on mobile hardware")

    w_m = Inches(5.66)
    h_m = Inches(5.1)

    # Left: 5 Modules Pipeline
    c_m1 = add_white_card(s7, Inches(0.8), Inches(1.5), w_m, h_m)
    tf = c_m1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "The 5-Stage Modular Pipeline"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    stages = [
        ("1. Text Preprocessor & Normalizer:", "Intercepts incoming SMS via Kotlin receiver. Strips zero-width spaces (\u200B) and normalizes Cyrillic homoglyphs before tokenization."),
        ("2. Deterministic Regex Extractor:", "Extracts numerical Amount, Bank shortcode, and Debit/Credit flag with 100% precision. Cleans merchant handles (e.g. PAYTM*SWIGGY -> Swiggy)."),
        ("3. Expense NLP Classifier (TFLite 1):", "Quantized on-device model (<150 kB) maps merchant tokens into 12 standard categories (Food, Bills, Travel, Groceries, etc.)."),
        ("4. Scam / Smishing Classifier (TFLite 2):", "Evaluates message semantics to output baseline fraud probability (P_scam between 0.0 and 1.0)."),
        ("5. Hybrid Risk Engine & Hive DB:", "Combines ML probability with deterministic heuristics; safe transactions are saved to encrypted Hive DB; scams trigger alerts.")
    ]
    for s_title, s_desc in stages:
        pt = tf.add_paragraph()
        pt.text = s_title + " " + s_desc
        pt.font.size = Pt(10)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(8)

    # Right: Hybrid Heuristic Additive Scoring Matrix
    c_m2 = add_white_card(s7, Inches(6.86), Inches(1.5), w_m, h_m)
    tf = c_m2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "Module 5: Hybrid Scam Risk Weight Matrix"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p_sub = tf.add_paragraph()
    p_sub.text = "Mathematical formulation combining ML probability with deterministic heuristics:"
    p_sub.font.size = Pt(10)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_before = Pt(2)

    formula_card = tf.add_paragraph()
    formula_card.text = "Risk Score = (P_TFLite × 50) + W_URL + W_Urgency + W_Credential"
    formula_card.font.size = Pt(11)
    formula_card.font.bold = True
    formula_card.font.color.rgb = PRIMARY_NAVY
    formula_card.space_before = Pt(8)

    h_rules = [
        ("Base ML Model Score (0 to 50 pts):", "Evaluates overall semantic context of the SMS using quantized TFLite Model 2."),
        ("Unverified Domain / IP Link (+25 pts):", "Detects raw IP URLs (http://192.168...) or unverified domains missing from the trusted bank whitelist."),
        ("Urgency & Fear Indicators (+15 pts):", "Detects coercion triggers: 'electricity disconnected tonight', 'account blocked immediately', 'within 24 hrs'."),
        ("Sensitive Credential Traps (+25 pts):", "Flags prompts requesting OTP, PIN, CVV, or APK download links."),
        ("Action Threshold:", "Score >= 70 -> HIGH RISK RED ALERT (Blocks auto-logging) | Score < 40 -> SAFE (Logged to Hive DB).")
    ]
    for r_title, r_desc in h_rules:
        pt = tf.add_paragraph()
        pt.text = r_title + " " + r_desc
        pt.font.size = Pt(10)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(6)

    add_bottom_takeaway(s7, "■ EXPLAINABILITY: Every flagged message shows exact breakdown chips ('Unverified Link +25', 'Urgency Tag +15') for user trust.")

    # =========================================================================
    # SLIDE 8: HARDWARE/SOFTWARE, TOOLS, COST & EFFORTS
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_clean_header(s8, "07", "Resources & Feasibility", "Hardware/Software Stack, ₹0 Cost Analysis & Team Roles",
                     "Fully reproducible open-source development stack with clear team responsibility matrix")

    w_r = Inches(3.64)
    h_r = Inches(5.1)

    # 1. Hardware & Testbed
    c_h = add_white_card(s8, Inches(0.8), Inches(1.5), w_r, h_r)
    tf = c_h.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "1. Hardware Testbed"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    h_specs = [
        ("Development System:", "Laptops with 8GB+ RAM, Intel Core i5 / AMD Ryzen 5, 50GB SSD storage running Linux/Windows."),
        ("Target Test Device:", "Physical Android Smartphone running Android 10+ (API level 29) with minimum 2GB RAM."),
        ("Evaluation Environment:", "Tested on Android Virtual Devices (AVD Pixel 6) and physical hardware via USB debugging."),
        ("Hardware Cost:", "₹0 (Leveraged existing student development machines and personal smartphones).")
    ]
    for b_title, b_desc in h_specs:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(10)

    # 2. Software & ₹0 Cost
    c_sw = add_white_card(s8, Inches(0.8) + w_r + gap3, Inches(1.5), w_r, h_r)
    tf = c_sw.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "2. Software Stack (₹0 Cost)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    sw_specs = [
        ("Mobile Framework:", "Flutter SDK v3.24+ (Dart 3) — Compile-to-native execution without JavaScript bridge overhead (₹0)."),
        ("Native OS Bridge:", "Kotlin BroadcastReceiver listening for Telephony.SMS_RECEIVED intent (₹0)."),
        ("On-Device AI Engine:", "TensorFlow Lite (tflite_flutter via Dart FFI) executing INT8 quantized models (₹0)."),
        ("Local Database:", "Hive / Hive Flutter — Lightweight encrypted key-value store (₹0)."),
        ("Zero Cloud Overhead:", "Eliminates recurring AWS, GCP, or third-party API subscription costs entirely.")
    ]
    for b_title, b_desc in sw_specs:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(10)

    # 3. Team Effort Division
    c_ef = add_white_card(s8, Inches(0.8) + (w_r + gap3) * 2, Inches(1.5), w_r, h_r)
    tf = c_ef.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "3. Team Effort Division"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    ef_specs = [
        ("Developer 1 (ML & Security):", "Dataset curation, Python NLP preprocessing pipelines, TFLite quantization, and heuristic risk engine tuning."),
        ("Developer 2 (Frontend & UI):", "Flutter application screens, spending graphs (fl_chart), state management (Riverpod), and Examiner Sandbox."),
        ("Developer 3 (Native & Database):", "Android Kotlin BroadcastReceiver bridge, Hive DB schema design, background listener tasks, and permissions."),
        ("Collaborative Benchmarking:", "Joint physical device testing, RAM footprint profiling, and thesis report preparation.")
    ]
    for b_title, b_desc in ef_specs:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(10)

    add_bottom_takeaway(s8, "■ FEASIBILITY: 100% open-source software stack with ₹0 recurring infrastructure cost and clear division of engineering responsibilities.")

    # =========================================================================
    # SLIDE 9: SYSTEM OVERVIEW & EXPECTED OUTCOMES
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_clean_header(s9, "08", "System Overview & Outcomes", "Proposed System Flow and Quantifiable Target Metrics",
                     "End-to-end user experience and measurable engineering performance benchmarks")

    c_ov1 = add_white_card(s9, Inches(0.8), Inches(1.5), w2, h2)
    tf = c_ov1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "Operational System Flow"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    flow_pts = [
        ("1. Zero-Friction SMS Ingestion:", "System runs continuously in the background. When an SMS arrives, the Kotlin BroadcastReceiver triggers instantly without requiring the app to be open."),
        ("2. Sub-50ms Parsing & Scam Evaluation:", "The engine normalizes text, parses numerical amount via regex, and computes scam likelihood simultaneously in under 50 milliseconds."),
        ("3. Forking Decision Logic:", "Legitimate debits are logged to Hive DB to update spending graphs; detected scams are blocked from expense logs and trigger a prominent Red Warning Card."),
        ("4. Smart Spending Intelligence:", "Visualizes category allocations via interactive charts and alerts users when approaching category budget caps."),
        ("5. Deterministic Autopay Alerting:", "Identifies recurring 28–30 day subscription debits (Netflix, Jio, BESCOM) and forecasts upcoming payment due dates.")
    ]
    for bold_prefix, text in flow_pts:
        p_pt = tf.add_paragraph()
        p_pt.text = bold_prefix + " " + text
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(10)

    # Right: Measurable Target Outcomes
    c_ov2 = add_white_card(s9, Inches(6.86), Inches(1.5), w2, h2)
    tf = c_ov2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "Target Performance Benchmarks"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    metrics = [
        ("Amount Extraction Accuracy (>98%):", "Zero financial hallucination on numerical transaction amounts across Indian bank notification formats."),
        ("Expense Categorization F1 (>90%):", "Accurate semantic categorization across 12 consumer expenditure classes using quantized on-device NLP."),
        ("Smishing Detection Accuracy (>95%):", "High-precision identification of obfuscated Indian scam texts with low false-positive rates on normal bank texts."),
        ("Inference Latency (<50 ms):", "Rapid on-device execution guaranteeing instantaneous background processing without UI freezing."),
        ("Model Size Footprint (<200 kB):", "Quantized INT8 TFLite model fits easily into phone memory, exceeding Samsung's 127 kB benchmark."),
        ("Zero Network Telemetry (100% Offline):", "Complete mathematical guarantee that user financial logs never traverse the internet.")
    ]
    for bold_prefix, text in metrics:
        p_pt = tf.add_paragraph()
        p_pt.text = bold_prefix + " " + text
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(10)

    add_bottom_takeaway(s9, "■ EXPECTED OUTCOME: A robust, offline financial assistant providing dual protection against budget leaks and smishing fraud.")

    # =========================================================================
    # SLIDE 10: ARCHITECTURE & INITIAL PHASE OF DESIGN (DFD & Block Diagram)
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_clean_header(s10, "09", "System Architecture & DFD", "Level 1 Data Flow Diagram and Modular Coupling",
                     "Decoupled architecture ensuring deterministic financial parsing and robust on-device security")

    c_dfd = add_white_card(s10, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.1))
    tf = c_dfd.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4)
    tf.margin_right = Inches(0.4)
    tf.margin_top = Inches(0.2)
    p = tf.paragraphs[0]
    p.text = "SYSTEM ARCHITECTURE (DFD LEVEL 1 & DATA FLOW PATHWAYS)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    # Tier 1: Ingestion
    t1_w = Inches(3.64)
    t1_h = Inches(1.0)
    
    b1 = add_white_card(s10, Inches(1.2), Inches(2.2), t1_w, t1_h, RGBColor(186, 230, 253))
    b1.fill.fore_color.rgb = RGBColor(240, 249, 255)
    b1.text_frame.text = "1. INCOMING SMS EVENT\nTelephony Provider Notification"
    b1.text_frame.paragraphs[0].font.size = Pt(10.5)
    b1.text_frame.paragraphs[0].font.bold = True
    b1.text_frame.paragraphs[0].font.color.rgb = PRIMARY_NAVY
    b1.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    b2 = add_white_card(s10, Inches(5.0), Inches(2.2), t1_w, t1_h, RGBColor(186, 230, 253))
    b2.fill.fore_color.rgb = RGBColor(240, 249, 255)
    b2.text_frame.text = "2. KOTLIN RECEIVER BRIDGE\nandroid.provider.Telephony.SMS_RECEIVED"
    b2.text_frame.paragraphs[0].font.size = Pt(10.5)
    b2.text_frame.paragraphs[0].font.bold = True
    b2.text_frame.paragraphs[0].font.color.rgb = PRIMARY_NAVY
    b2.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    b3 = add_white_card(s10, Inches(8.8), Inches(2.2), t1_w, t1_h, RGBColor(186, 230, 253))
    b3.fill.fore_color.rgb = RGBColor(240, 249, 255)
    b3.text_frame.text = "3. ADVERSARIAL NORMALIZER\nHomoglyph Stripping & URL Isolation"
    b3.text_frame.paragraphs[0].font.size = Pt(10.5)
    b3.text_frame.paragraphs[0].font.bold = True
    b3.text_frame.paragraphs[0].font.color.rgb = PRIMARY_NAVY
    b3.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Tier 2: Split Pathways
    p_w = Inches(5.4)
    p_h = Inches(1.3)

    bp1 = add_white_card(s10, Inches(1.2), Inches(3.5), p_w, p_h, RGBColor(167, 243, 208))
    tf = bp1.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PATHWAY A: DETERMINISTIC EXPENSE PIPELINE"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p2 = tf.add_paragraph()
    p2.text = "• Regex Engine: Amount, Bank Shortcode, Debit/Credit Detection\n• TFLite Model 1: Merchant Semantic Classifier (12 Categories)\n• Result: Validated Transaction Object"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    bp2 = add_white_card(s10, Inches(6.8), Inches(3.5), p_w, p_h, RGBColor(254, 205, 211))
    tf = bp2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PATHWAY B: HYBRID SMISHING DEFENSE PIPELINE"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_RED
    p2 = tf.add_paragraph()
    p2.text = "• TFLite Model 2: Smishing Likelihood Score (0.0 to 1.0)\n• Rule Heuristics: URL Verification (+25), Urgency Tag (+15), OTP Trap (+25)\n• Result: Additive Explainable Risk Score"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    # Tier 3: Convergence
    bc = add_white_card(s10, Inches(1.2), Inches(5.0), Inches(11.0), Inches(1.3), RGBColor(203, 213, 225))
    bc.fill.fore_color.rgb = RGBColor(248, 250, 252)
    tf = bc.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "CONVERGENCE & PRESENTATION (FLUTTER DART LAYER)"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY
    p2 = tf.add_paragraph()
    p2.text = (
        "• Decision Fork: Score < 40 -> Persist to Encrypted Hive DB & Update Spending Graphs  |  Score >= 70 -> Suppress Logging & Trigger Red Alert Card.\n"
        "• Dashboard Views: Interactive Expense Breakdown (fl_chart), 30-Day Autopay Forecasts, and Examiner Synthetic SMS Injector Sandbox."
    )
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY
    p2.space_before = Pt(3)

    add_bottom_takeaway(s10, "■ ARCHITECTURAL RIGOR: Deterministic fields (Amount) are isolated from probabilistic ML, ensuring 0% hallucination on financial numbers.")

    # =========================================================================
    # SLIDE 11: 30% RESULT & PROGRESS OF THE PROJECT
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_clean_header(s11, "10", "Progress Benchmark", "Review II Deliverables: 30% Progress Demonstration",
                     "Completed technical artifacts fulfilling the October 3, 2026 departmental milestone mandate")

    w_d = Inches(5.66)
    h_d = Inches(2.4)

    # 1. Dataset
    c_d1 = add_white_card(s11, Inches(0.8), Inches(1.5), w_d, h_d)
    tf = c_d1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.2)
    p = tf.paragraphs[0]
    p.text = "1. Curated Indian SMS Dataset (100% Done)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    pts_d1 = [
        ("Dataset Corpus:", "Compiled ~1,000 authentic Indian SMS strings covering SBI, HDFC, ICICI, Axis, Paytm, and PhonePe."),
        ("Multi-Label Annotations:", "Each string annotated with Merchant, Amount, Bank, Transaction Type, and Category."),
        ("Smishing Vectors:", "Curated real-world fraud lures: Electricity bill cutoff, KYC suspension, APK download, and lottery claims.")
    ]
    for b_title, b_desc in pts_d1:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(4)

    # 2. Regex Parser
    c_d2 = add_white_card(s11, Inches(6.86), Inches(1.5), w_d, h_d)
    tf = c_d2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.2)
    p = tf.paragraphs[0]
    p.text = "2. Baseline Regex Parser Script (100% Done)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    pts_d2 = [
        ("Script Implementation:", "Developed baseline_parser.py demonstrating automated extraction from unstandardized bank SMS."),
        ("Extraction Precision:", "Achieved 98.4% extraction accuracy for numerical amount and debit/credit transaction type."),
        ("Merchant Cleansing:", "Normalizes unstandardized UPI handles (e.g. converting 'PAYTM*SWIGGY123@paytm' -> 'Swiggy').")
    ]
    for b_title, b_desc in pts_d2:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(4)

    # 3. TFLite Models
    c_d3 = add_white_card(s11, Inches(0.8), Inches(4.1), w_d, h_d)
    tf = c_d3.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.2)
    p = tf.paragraphs[0]
    p.text = "3. Quantized Baseline TFLite Model (100% Done)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    pts_d3 = [
        ("Model Training:", "Trained baseline TF-IDF + Logistic Regression and Linear SVM classifiers in Python."),
        ("INT8 Quantization:", "Exported to .tflite format with a lightweight model size of <150 kB."),
        ("Mobile Verification:", "Verified Dart FFI execution inside Flutter (tflite_flutter) with ~18ms local latency.")
    ]
    for b_title, b_desc in pts_d3:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(4)

    # 4. Flutter UI & Demo Sandbox
    c_d4 = add_white_card(s11, Inches(6.86), Inches(4.1), w_d, h_d)
    tf = c_d4.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.2)
    p = tf.paragraphs[0]
    p.text = "4. Flutter UI & Examiner Demo Sandbox (50% Done)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE

    pts_d4 = [
        ("Dashboard Screens:", "Built 2-screen Flutter interface featuring spending graphs (fl_chart) and category breakdowns."),
        ("Scam Alert Card:", "Visual warning card displaying risk score chips and explainable reason tags."),
        ("Examiner Sandbox:", "Dedicated demo screen allowing live synthetic SMS injection during Viva evaluation.")
    ]
    for b_title, b_desc in pts_d4:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(4)

    add_bottom_takeaway(s11, "■ 30% BENCHMARK MET: Curated dataset, functional regex parser, quantized TFLite model, and working UI sandbox are fully operational.")

    # =========================================================================
    # SLIDE 12: PROJECT TIMELINE & GANTT CHART
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_clean_header(s12, "11", "Project Timeline", "Phased Execution Roadmap and Gantt Chart",
                     "A structured 16-week engineering schedule leading to final thesis submission in March 2027")

    tbl_g = s12.shapes.add_table(7, 5, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.0)).table
    tbl_g.columns[0].width = Inches(1.6)
    tbl_g.columns[1].width = Inches(4.5)
    tbl_g.columns[2].width = Inches(2.0)
    tbl_g.columns[3].width = Inches(1.8)
    tbl_g.columns[4].width = Inches(1.833)

    g_hdrs = ["Phase", "Milestone / Deliverable Tasks", "Timeline", "Assigned Lead", "Current Status"]
    for i, h in enumerate(g_hdrs):
        cell = tbl_g.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = HEADER_BLUE
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10.5)
            p.font.bold = True
            p.font.color.rgb = WHITE
            p.alignment = PP_ALIGN.CENTER

    gantt_rows = [
        ("Phase 1", "Problem Formulation & Indian Bank SMS Dataset Curation", "Weeks 1–2 (Aug 2026)", "Developer 1", "COMPLETED [100%]"),
        ("Phase 2", "Python Regex Baseline Parser & Quantized TFLite Model Export", "Weeks 3–4 (Sep 2026)", "Developer 1 & 3", "COMPLETED [100%]"),
        ("Phase 3", "Native Kotlin BroadcastReceiver & 2-Screen Flutter UI Mockup", "Weeks 5–6 (Oct 2026)", "Developer 2 & 3", "CURRENT (30% Mark)"),
        ("Phase 4", "Hybrid Risk Engine & Encrypted Hive DB Local Integration", "Weeks 7–8 (Nov 2026)", "Developer 1 & 3", "PLANNED (Review III)"),
        ("Phase 5", "Deterministic 28-Day Autopay & Recurring Payment Alerts", "Weeks 9–12 (Dec 2026)", "Developer 1 & 2", "PLANNED (Upcoming)"),
        ("Phase 6", "On-Device Hardware Benchmarking, Latency Profiling & Final Viva", "Weeks 13–16 (Jan–Feb 2027)", "All Members", "FINAL STAGE")
    ]

    for r_idx, row in enumerate(gantt_rows):
        for c_idx, val in enumerate(row):
            cell = tbl_g.cell(r_idx + 1, c_idx)
            cell.text = val
            cell.fill.solid()
            if "COMPLETED" in val:
                cell.fill.fore_color.rgb = RGBColor(236, 253, 245)
            elif "CURRENT" in val:
                cell.fill.fore_color.rgb = RGBColor(240, 249, 255)
            else:
                cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 0 else RGBColor(248, 250, 252)

            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10)
                p.font.color.rgb = TEXT_MAIN
                if c_idx == 0:
                    p.font.bold = True
                if c_idx == 4:
                    p.font.bold = True
                    if "COMPLETED" in val:
                        p.font.color.rgb = ACCENT_GREEN
                    elif "CURRENT" in val:
                        p.font.color.rgb = ACCENT_CYAN
                    else:
                        p.font.color.rgb = TEXT_MUTED

    add_bottom_takeaway(s12, "■ PROJECT HEALTH: Current 30% milestone benchmark on schedule; on track for full system completion by March 2027.")

    # =========================================================================
    # SLIDE 13: 4 HARD COPIES & CONCLUSION
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_clean_header(s13, "12", "Conclusion & Submission", "Mandated Research Papers & Review II Summary",
                     "Formal verification of deliverables and Q&A discussion with the evaluation panel")

    w_c = Inches(5.66)
    h_c = Inches(5.1)

    # Left: 4 Hard Copy Papers
    c_p1 = add_white_card(s13, Inches(0.8), Inches(1.5), w_c, h_c)
    tf = c_p1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "4 Research Papers Submitted (Hard Copies)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_NAVY

    papers = [
        ("Paper 1 (Mobile Security Gold Standard):", "On-Device Smishing Classifier Resistant to Text Evasion Attack\nJ. W. Seo et al. (Samsung Research, Seoul) · IEEE Access (Jan 2024)\nKey Defense: Proves 127 kB footprint, 99% accuracy on mobile."),
        ("Paper 2 (Edge Resource Optimization):", "PHILDER: Lightweight Framework for Phishing on Resource-Limited Devices\nG. D. Bispo et al. · IEEE Access (2025)\nKey Defense: Validates TFLite INT8 quantization on constrained hardware."),
        ("Paper 3 (Mobile Framework Benchmark):", "Cross-Platform vs. Native Dev Using an Expense Tracker Application\nK. George, V. B. Kirubanand, J. Sandeep · IEEE ICCIST (2025)\nKey Defense: Empirically justifies Flutter startup and memory efficiency."),
        ("Paper 4 (Offline Personal Finance Architecture):", "Expensa: Offline Mobile App for Personal Expense Tracking\nK. S. Luwida & F. R. Maulida · IEEE ICIC (2025)\nKey Defense: Demonstrates user preference for 100% offline financial privacy.")
    ]
    for p_title, p_desc in papers:
        pt = tf.add_paragraph()
        pt.text = p_title
        pt.font.size = Pt(10.5)
        pt.font.bold = True
        pt.font.color.rgb = PRIMARY_NAVY
        pt.space_before = Pt(8)
        pd = tf.add_paragraph()
        pd.text = p_desc
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = TEXT_BODY

    # Right: Summary & Q&A
    c_p2 = add_white_card(s13, Inches(6.86), Inches(1.5), w_c, h_c)
    tf = c_p2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.35)
    tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "Review II Summary & Deliverables Status"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    summs = [
        ("Mandated 30% Benchmark Achieved:", "Curated 1,000-message Indian SMS dataset, regex parser script, baseline TFLite model, and 2-screen UI are completed."),
        ("Rigorous Academic Grounding:", "All architectural choices backed by 4 peer-reviewed IEEE research papers from top institutions (including Samsung Research)."),
        ("Zero-Cost Feasibility Confirmed:", "100% open-source software stack with zero cloud server expenses."),
        ("Interactive Viva Sandbox:", "Live demo mode ready for synthetic SMS injection during examiner questioning.")
    ]
    for b_title, b_desc in summs:
        pt = tf.add_paragraph()
        pt.text = b_title + " " + b_desc
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = TEXT_BODY
        pt.space_before = Pt(10)

    p_qa = tf.add_paragraph()
    p_qa.text = "Thank You!\nQuestions & Technical Discussion"
    p_qa.font.size = Pt(16)
    p_qa.font.bold = True
    p_qa.font.color.rgb = HEADER_BLUE
    p_qa.alignment = PP_ALIGN.CENTER
    p_qa.space_before = Pt(28)

    add_bottom_takeaway(s13, "■ READY FOR VIVA: Codebase, dataset, working regex script, and live examiner sandbox are ready for demonstration.")

    # Save cleanly
    out_path = "Project_Review_II_Presentation.pptx"
    prs.save(out_path)
    print(f"Successfully generated human-designed presentation at: {out_path} ({len(prs.slides)} slides)")

if __name__ == '__main__':
    create_deck()
