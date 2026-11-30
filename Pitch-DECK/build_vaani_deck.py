import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_deck():
    base_template = "/Volumes/DiskD/HACKATHONS/smart-health/Pitch-DECK/Sanjeevini-Pitch-Deck.pptx"
    out_dir = "/Volumes/DiskD/HACKATHONS/Vaani/Pitch-DECK"
    out_path = os.path.join(out_dir, "Vaani-Pitch-Deck.pptx")
    screenshots_dir = os.path.join(out_dir, "screenshots")
    
    prs = Presentation(base_template)
    
    COLOR_BG = RGBColor(255, 255, 255)
    COLOR_DARK_TEXT = RGBColor(15, 23, 42)      # Slate 900
    COLOR_MUTED_TEXT = RGBColor(100, 116, 139)   # Slate 500
    COLOR_BODY_TEXT = RGBColor(30, 41, 59)       # Slate 800
    COLOR_PRIMARY_BLUE = RGBColor(29, 78, 216)   # Blue 700
    COLOR_EMERALD = RGBColor(5, 150, 105)        # Emerald 600
    COLOR_SAFFRON = RGBColor(234, 88, 12)        # Orange 600
    COLOR_RED = RGBColor(220, 38, 38)            # Red 600
    COLOR_AMBER = RGBColor(217, 119, 6)          # Amber 600
    COLOR_PURPLE = RGBColor(124, 58, 237)        # Violet 600
    COLOR_INDIGO = RGBColor(67, 56, 202)         # Indigo 700
    
    COLOR_CARD_FILL = RGBColor(248, 250, 252)    # Slate 50
    COLOR_CARD_BORDER = RGBColor(226, 232, 240)  # Slate 200
    COLOR_BORDER_RED = RGBColor(254, 202, 202)
    COLOR_BORDER_AMBER = RGBColor(254, 215, 170)
    COLOR_BORDER_BLUE = RGBColor(191, 219, 254)
    COLOR_BORDER_GREEN = RGBColor(167, 243, 208)
    COLOR_BORDER_PURPLE = RGBColor(233, 213, 255)

    FONT_NAME = "Segoe UI"

    def clear_slide(slide):
        shapes_to_remove = [s for s in slide.shapes]
        for s in shapes_to_remove:
            sp = s._element
            sp.getparent().remove(sp)

    def add_header(slide, tag_text, title_text, tag_color=COLOR_PRIMARY_BLUE):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.73), Inches(0.85))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_tag = tf.paragraphs[0]
        p_tag.text = tag_text.upper()
        p_tag.font.name = FONT_NAME
        p_tag.font.size = Pt(10)
        p_tag.font.bold = True
        p_tag.font.color.rgb = tag_color

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.name = FONT_NAME
        p_title.font.size = Pt(21)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_DARK_TEXT

    def add_footer(slide, current_slide, total_slides=11):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.73), Inches(0.35))
        tf = tb.text_frame
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = f"Vaani | Universal Voice-First Civic Grievance & Mapping Network   •   Slide {current_slide} of {total_slides}"
        p.font.name = FONT_NAME
        p.font.size = Pt(9)
        p.font.color.rgb = COLOR_MUTED_TEXT

    def create_card(slide, left, top, width, height, border_color=COLOR_CARD_BORDER, fill_color=COLOR_CARD_FILL):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)
        return card

    card_top = Inches(1.4)
    split_w = Inches(5.55)
    split_h1 = Inches(2.55)
    split_top1 = Inches(1.4)
    split_h2 = Inches(2.65)
    split_top2 = Inches(4.1)
    img_left = Inches(6.75)
    img_w = Inches(5.78)
    img_h = Inches(5.35)

    card_top4 = Inches(1.4)
    card_h4 = Inches(5.35)
    card_w4 = Inches(2.68)
    card_gap4 = Inches(0.33)

    # -------------------------------------------------------------------------
    # SLIDE 1: COVER
    # -------------------------------------------------------------------------
    s1 = prs.slides[0]
    clear_slide(s1)

    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = RGBColor(15, 23, 42)
    bg.line.fill.background()

    # Top Title Block
    tb_top = s1.shapes.add_textbox(Inches(1.5), Inches(0.85), Inches(10.333), Inches(2.4))
    tf_top = tb_top.text_frame
    tf_top.word_wrap = True

    p = tf_top.paragraphs[0]
    p.text = "CIVIC INFRASTRUCTURE & COMMUNITY GOVERNANCE TRACK • OFFICIAL PITCH DECK"
    p.font.name = FONT_NAME
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = RGBColor(245, 158, 11)

    p = tf_top.add_paragraph()
    p.text = "Vaani"
    p.font.name = FONT_NAME
    p.font.size = Pt(50)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    p = tf_top.add_paragraph()
    p.text = "Universal Voice-First Civic Grievance & Autonomous Resolution Network"
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RGBColor(226, 232, 240)

    # Highlight Callout Box: "Have Your Own Community Civic Public Grievances Application"
    callout = s1.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1.5), Inches(3.35), Inches(10.333), Inches(1.2)
    )
    callout.fill.solid()
    callout.fill.fore_color.rgb = RGBColor(30, 41, 59)
    callout.line.color.rgb = RGBColor(56, 189, 248)
    callout.line.width = Pt(1.5)

    c_tf = callout.text_frame
    c_tf.word_wrap = True
    c_tf.margin_left = Inches(0.3)
    c_tf.margin_right = Inches(0.3)
    c_tf.margin_top = Inches(0.18)
    c_tf.margin_bottom = Inches(0.18)

    cp1 = c_tf.paragraphs[0]
    cp1.text = "🚀 HAVE YOUR OWN COMMUNITY CIVIC PUBLIC GRIEVANCES APPLICATION IN 30 SECONDS"
    cp1.font.name = FONT_NAME
    cp1.font.size = Pt(13)
    cp1.font.bold = True
    cp1.font.color.rgb = RGBColor(56, 189, 248)

    cp2 = c_tf.add_paragraph()
    cp2.text = "Instant Self-Serve Deployment for Apartment RWAs, University Campuses, Tech Parks & Municipal Wards"
    cp2.font.name = FONT_NAME
    cp2.font.size = Pt(11)
    cp2.font.color.rgb = RGBColor(226, 232, 240)

    # Bottom Pillars & Tech Stack
    tb_bot = s1.shapes.add_textbox(Inches(1.5), Inches(4.75), Inches(10.333), Inches(1.8))
    tf_bot = tb_bot.text_frame
    tf_bot.word_wrap = True

    p = tf_bot.paragraphs[0]
    p.text = (
        "Decentralized Voice Ingestion • Autonomous Spatial Deduplication (<80m) • "
        "Verifiable Proof-of-Work • Zero-Secret Architecture"
    )
    p.font.name = FONT_NAME
    p.font.size = Pt(12)
    p.font.color.rgb = RGBColor(148, 163, 184)

    p = tf_bot.add_paragraph()
    p.text = (
        "Stack: React 18 • TypeScript • Tailwind • Leaflet GIS • FastAPI • Python 3.12 • "
        "SQLite Edge / Cloud PostgreSQL • Web Speech API • Gemini 1.5 Flash Fallback"
    )
    p.font.name = FONT_NAME
    p.font.size = Pt(10.5)
    p.font.color.rgb = RGBColor(100, 116, 139)

    tb_foot = s1.shapes.add_textbox(Inches(1.5), Inches(6.7), Inches(10.333), Inches(0.4))
    tf_foot = tb_foot.text_frame
    p_foot = tf_foot.paragraphs[0]
    p_foot.text = "Team: Vaani Core  •  Lead: Chirag H S  •  Repository: chiraghs/Vaani  •  Slide 1 of 11"
    p_foot.font.name = FONT_NAME
    p_foot.font.size = Pt(9.5)
    p_foot.font.color.rgb = RGBColor(148, 163, 184)

    # -------------------------------------------------------------------------
    # SLIDE 2: THE PROBLEM (SPLIT SCREENSHOT + BULLETS)
    # -------------------------------------------------------------------------
    s2 = prs.slides[1]
    clear_slide(s2)
    add_header(s2, "THE CORE PROBLEM", "The Civic Emergency: Why Everyday Infrastructure Stays Broken", COLOR_RED)

    # Card 1: Form Fatigue
    create_card(s2, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_RED)
    tb = s2.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "FORM FATIGUE & DIGITAL DIVIDE"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_RED
    p = tf.add_paragraph()
    p.text = "78% Form Abandonment"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("78% Drop-Off:", "12 mandatory dropdown fields cause citizens to abandon reports before submitting."),
        ("Senior Exclusion:", "Elderly and non-technical residents cannot navigate bureaucratic mobile menus."),
        ("10-Second Voice Fix:", "Natural speech provides an instant on-ramp with zero typing barriers.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    # Card 2: Chaotic Chats & Duplication
    create_card(s2, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_AMBER)
    tb = s2.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CHAOTIC CHATS & DUPLICATION"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p = tf.add_paragraph()
    p.text = "WhatsApp Noise & Ghost Fixes"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("WhatsApp Blackhole:", "Unstructured group chat complaints drown without tracking IDs or SLAs."),
        ("40x Duplicate Storms:", "A single pipe burst triggers 40 redundant tickets, paralyzing dispatchers."),
        ("Zero Ghost Fixes:", "Replaces unverified sign-offs with mandatory photographic proof-of-work.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s2.shapes.add_picture(
        os.path.join(screenshots_dir, "problem_feed_view.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s2, 2, 11)

    # -------------------------------------------------------------------------
    # SLIDE 3: OUR USERS (SPLIT SCREENSHOT + BULLETS)
    # -------------------------------------------------------------------------
    s3 = prs.slides[2]
    clear_slide(s3)
    add_header(s3, "OUR USERS", "Who Vaani Serves: Complete Alignment Across the Civic Spectrum", COLOR_PRIMARY_BLUE)

    # Card 1: Citizens & Resolvers
    create_card(s3, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_BLUE)
    tb = s3.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CITIZENS & RESOLVER CREWS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p = tf.add_paragraph()
    p.text = "Frontline Operational Alignment"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Frontline Citizens:", "Speak a 10s audio note; bypass all text forms; track live status on map."),
        ("Field Resolvers:", "Structured task desk; listen to citizen audio notes; 1-tap After photo upload.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    # Card 2: Admins & Nodal Officers
    create_card(s3, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_GREEN)
    tb = s3.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ADMINS & NODAL LEADERS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tf.add_paragraph()
    p.text = "Supervisory Governance Alignment"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Community Admins:", "Unified dashboard; spoken routing rule creation; automated SLA escalations."),
        ("Nodal Officers:", "Real-time infrastructure heatmaps; automated supervisory triggers; data-driven budgets.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s3.shapes.add_picture(
        os.path.join(screenshots_dir, "multi_user_roles.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s3, 3, 11)

    # -------------------------------------------------------------------------
    # SLIDE 4: WHAT IT DEPENDS ON (SPLIT SCREENSHOT + BULLETS)
    # -------------------------------------------------------------------------
    s4 = prs.slides[3]
    clear_slide(s4)
    add_header(s4, "SYSTEM ARCHITECTURE", "What Vaani Depends On: Technical, Geospatial & Operational Layers", COLOR_INDIGO)

    # Card 1: Speech & Open Geospatial
    create_card(s4, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_PURPLE)
    tb = s4.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPEECH & OPEN GEOSPATIAL"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PURPLE
    p = tf.add_paragraph()
    p.text = "Native Web & Open GIS Foundation"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Web Speech & MediaRecorder:", "Client-side voice recognition + compressed WebM audio archival."),
        ("Local Heuristics Engine:", "150+ civic keywords regex dictionary for sub-10ms offline fallback."),
        ("OpenStreetMap & Leaflet:", "Watermark-free GIS tiles with Haversine <80m deduplication.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    # Card 2: Dual DB & Offline Resilience
    create_card(s4, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_AMBER)
    tb = s4.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "STORAGE & OFFLINE RESILIENCE"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p = tf.add_paragraph()
    p.text = "Dual Database & Local Storage Queue"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Dual-Database Engine:", "SQLite for instant edge evaluation + PostgreSQL for municipal scale."),
        ("IndexedDB Offline Cache:", "Browser storage queues audio and GPS during network blackouts."),
        ("Idempotent Sync Worker:", "Automatically flushes queue upon reconnecting with zero data loss.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s4.shapes.add_picture(
        os.path.join(screenshots_dir, "system_architecture_gis.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s4, 4, 11)

    # -------------------------------------------------------------------------
    # SLIDE 5: PAGE 1 - CITIZEN VOICE PORTAL (#portal)
    # -------------------------------------------------------------------------
    s5 = prs.slides[4]
    clear_slide(s5)
    add_header(s5, "PAGE 1: CITIZEN INGESTION INTERFACE", "Citizen Voice Portal: One-Tap Ingestion & Instant AI Triage", COLOR_PRIMARY_BLUE)

    create_card(s5, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_BLUE)
    tb = s5.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "FEATURE HIGHLIGHTS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p = tf.add_paragraph()
    p.text = "Voice Recording & AI Extraction"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Active Mic Ingestion:", "Hold or tap to record spoken civic grievances via MediaRecorder."),
        ("Sub-300ms Extraction:", "Automatically classifies Category (Roads, Water, Electrical, Waste)."),
        ("Severity & Landmarks:", "Computes Urgency score (0-100) and extracts location landmarks.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    create_card(s5, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_PURPLE)
    tb = s5.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "COMPOUND EXTRACTION"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PURPLE
    p = tf.add_paragraph()
    p.text = "Multi-Intent Splitting & Audio Receipts"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Multi-Intent Splitting:", "Automatically splits compound statements into separate sub-tickets."),
        ("Audio Receipt Synthesis:", "Speaks back confirmation: 'Roads problem registered near your location.'"),
        ("Verified Ticket Queue:", "Real-time ticket list with status chips, priority, and audio player.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s5.shapes.add_picture(
        os.path.join(screenshots_dir, "portal_view.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s5, 5, 11)

    # -------------------------------------------------------------------------
    # SLIDE 6: PAGE 2 - INTERACTIVE CIVIC GIS MAP (#map)
    # -------------------------------------------------------------------------
    s6 = prs.slides[5]
    clear_slide(s6)
    add_header(s6, "PAGE 2: GEOSPATIAL INTELLIGENCE", "Interactive Civic Map: Geospatial Telemetry & Deduplication", COLOR_EMERALD)

    create_card(s6, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_GREEN)
    tb = s6.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MAP HIGHLIGHTS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tf.add_paragraph()
    p.text = "Full-Viewport GIS Visualization"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("OpenStreetMap Canvas:", "High-performance vector tiles with responsive pan/zoom."),
        ("Categorized Pins:", "Distinct color-coded pins for Roads, Water, Electrical, Waste, etc."),
        ("Jurisdiction Geofence:", "Visualizes municipal ward boundaries (3.5km radius circle).")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    create_card(s6, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_BLUE)
    tb = s6.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPATIAL DEDUPLICATION"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p = tf.add_paragraph()
    p.text = "80-Meter Proximity Clustering"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Complaint Storm Blocker:", "Auto-groups reports within 80m into one canonical master ticket."),
        ("Voice 'Me Too' Upvotes:", "Neighbors increment upvote counter, dynamically elevating urgency."),
        ("Category Filter Pills:", "Instant filtering by category (All, Water, Electrical, Roads, Waste).")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s6.shapes.add_picture(
        os.path.join(screenshots_dir, "live_map_view.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s6, 6, 11)

    # -------------------------------------------------------------------------
    # SLIDE 7: PAGE 3 - CONVERSATIONAL ANSWERABLE PIN (#map?issue=1)
    # -------------------------------------------------------------------------
    s7 = prs.slides[6]
    clear_slide(s7)
    add_header(s7, "PAGE 3: CONVERSATIONAL MAP PINS", "Answerable Pin Q&A Drawer: Conversational Telemetry Inquiry", COLOR_PURPLE)

    create_card(s7, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_PURPLE)
    tb = s7.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PIN Q&A HIGHLIGHTS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PURPLE
    p = tf.add_paragraph()
    p.text = "Talking Map Pins & Live Status"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Conversational Q&A:", "Citizens tap any pin and ask spoken questions: 'When will this be fixed?'."),
        ("Telemetry Synthesis:", "Evaluates elapsed SLA hours, remaining time, and technician logs."),
        ("Voice Readout:", "Speaks answer aloud: 'Assigned to Contractor Verma. 23.8h remaining.'")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    create_card(s7, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_GREEN)
    tb = s7.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ACCOUNTABILITY"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tf.add_paragraph()
    p.text = "Resolver Contact & Escalation Ladder"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Direct Ownership:", "Displays assigned field engineer name, department, and phone number."),
        ("Escalation Target:", "Lists supervisory authority for automated escalation if SLA breaches."),
        ("Interactive Audio Note:", "Allows citizens and resolvers to replay the original voice note.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s7.shapes.add_picture(
        os.path.join(screenshots_dir, "answerable_pin_view.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s7, 7, 11)

    # -------------------------------------------------------------------------
    # SLIDE 8: PAGE 4 - RESOLVER SLA KANBAN BOARD (#resolver)
    # -------------------------------------------------------------------------
    s8 = prs.slides[7]
    clear_slide(s8)
    add_header(s8, "PAGE 4: FIELD RESOLUTION DESK", "Resolver Task Desk: 4-Column SLA Kanban & Proof-of-Work", COLOR_RED)

    create_card(s8, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_BLUE)
    tb = s8.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "KANBAN HIGHLIGHTS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p = tf.add_paragraph()
    p.text = "4-Column Verifiable Workflow"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Structured Columns:", "Reported ➔ In Progress ➔ Escalated (SLA Breached) ➔ Resolved."),
        ("Live SLA Countdown Clocks:", "Displays ticking hours remaining or overdue badge."),
        ("1-Tap Status Updates:", "Seamless drag-and-drop or button click to progress maintenance.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    create_card(s8, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_RED)
    tb = s8.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "VERIFICATION & AUDIT"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_RED
    p = tf.add_paragraph()
    p.text = "Mandatory Proof-of-Work & Audio Brief"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("No Paper Ghost Fixes:", "Resolvers must upload verified 'After' photo and work notes."),
        ("Spoken Shift Brief:", "1-click audio generator reads aloud critical daily hazards for work crews."),
        ("Audit Logging:", "Public timestamped record of all dispatches, transitions, and repairs.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s8.shapes.add_picture(
        os.path.join(screenshots_dir, "resolver_kanban_view.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s8, 8, 11)

    # -------------------------------------------------------------------------
    # SLIDE 9: PAGE 5 - MOBILE OFFLINE SIMULATOR (#simulator)
    # -------------------------------------------------------------------------
    s9 = prs.slides[8]
    clear_slide(s9)
    add_header(s9, "PAGE 5: OFFLINE RESILIENCE", "Mobile Simulator: Draggable GPS Pin & Offline Sync Queue", COLOR_AMBER)

    create_card(s9, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_AMBER)
    tb = s9.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SIMULATOR HIGHLIGHTS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p = tf.add_paragraph()
    p.text = "Field Phone Shell & StreetMapper"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Draggable StreetMapper Pin:", "Drag marker across map to instantly update GPS coordinates."),
        ("Current Location Button:", "1-click GPS lock for field workers and walking citizens."),
        ("Preset Civic Scenarios:", "Fast one-click testing of Potholes, Water Leaks, Garbage, Dogs.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    create_card(s9, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_GREEN)
    tb = s9.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "OFFLINE QUEUEING"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tf.add_paragraph()
    p.text = "Encrypted Storage & Replay Worker"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Offline Toggle:", "Simulate field network drops and basements with instant UI toggle."),
        ("Local Cache Storage:", "Audio notes and geotagged issues queue in browser storage."),
        ("Idempotent Auto-Sync:", "Automatically replays queue upon reconnecting with zero data loss.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s9.shapes.add_picture(
        os.path.join(screenshots_dir, "mobile_simulator_view.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s9, 9, 11)

    # -------------------------------------------------------------------------
    # SLIDE 10: PAGE 6 - VOICE ADMIN STUDIO (#admin)
    # -------------------------------------------------------------------------
    s10 = prs.slides[9]
    clear_slide(s10)
    add_header(s10, "PAGE 6: GOVERNANCE & AUTOMATION", "Voice Admin Studio: Spoken Rule Creation & Escalations", COLOR_PURPLE)

    create_card(s10, Inches(0.8), split_top1, split_w, split_h1, COLOR_BORDER_PURPLE)
    tb = s10.shapes.add_textbox(Inches(1.05), split_top1 + Inches(0.18), split_w - Inches(0.5), split_h1 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "STUDIO HIGHLIGHTS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_PURPLE
    p = tf.add_paragraph()
    p.text = "Spoken Command Console"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Voice-Driven Config:", "Speak: 'Route Water tickets to Engineer Ramesh with 4 hours SLA'."),
        ("Auto-Rule Generation:", "Parses spoken command into a live database routing rule."),
        ("Spoken Provisioning:", "Speak: 'Create community desk Palm Heights category Tech Park'.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    create_card(s10, Inches(0.8), split_top2, split_w, split_h2, COLOR_BORDER_RED)
    tb = s10.shapes.add_textbox(Inches(1.05), split_top2 + Inches(0.18), split_w - Inches(0.5), split_h2 - Inches(0.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "RULES & AUDITS"
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_RED
    p = tf.add_paragraph()
    p.text = "Routing Rules Matrix & SLA Escalator"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Active Routing Matrix:", "View category, assigned resolver, phone, and SLA limit."),
        ("1-Click SLA Escalator:", "Instant button audits all open tickets and escalates overdue ones."),
        ("Live System Logs:", "Real-time streaming log of voice commands, parses, and dispatches.")
    ]:
        p = tf.add_paragraph()
        p.text = f"• {bt} "
        p.font.name = FONT_NAME
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        r = p.add_run()
        r.text = bd
        r.font.bold = False
        r.font.color.rgb = COLOR_BODY_TEXT

    s10.shapes.add_picture(
        os.path.join(screenshots_dir, "admin_studio_view.jpg"),
        img_left, card_top, img_w, img_h
    )
    add_footer(s10, 10, 11)

    # -------------------------------------------------------------------------
    # SLIDE 11: LAUNCH PLAN & IMPACT (BULLETS)
    # -------------------------------------------------------------------------
    s11 = prs.slides[10]
    clear_slide(s11)
    add_header(s11, "LAUNCH PLAN & UNIT ECONOMICS", "Phased Rollout Plan, Sustainable Economics & Civic Vision", COLOR_EMERALD)

    phases = [
        ("PHASE 1 (M1–M3)", "Closed Pilots", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Target:", "10 Apartment RWAs & 2 University Campuses in urban centers."),
            ("Validation:", "Voice accuracy, 80m deduplication, and offline queue sync."),
            ("Operations:", "Calibrate initial SLA turnaround hours per category.")
        ]),
        ("PHASE 2 (M4–M8)", "Municipal Ward Pilot", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Target:", "Pilot in City Municipal Ward 14 with BBMP ward committee."),
            ("Integration:", "4 municipal cells: Roads, Water, Electrical, Sanitation."),
            ("Enforcement:", "Activate automated SLA breach escalations & photo proof.")
        ]),
        ("PHASE 3 (M9–M15)", "City-Wide Scaling", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Target:", "Scale across 50 municipal wards and community clusters."),
            ("Fine-Tuning:", "Fine-tune speech recognition models for regional dialects."),
            ("Gateways:", "Deploy SMS & WhatsApp notification alerts for non-smartphones.")
        ]),
        ("ECONOMICS & VISION", "Sustainable Civic Impact", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("$0.003 / Ticket:", "Blended client-side compute keeps ticket costs below 25 paise."),
            ("82% Gross Margin:", "Self-sustaining model for community & municipal SaaS."),
            ("Democratic Vision:", "'Democracy works best when every citizen has a voice.'")
        ])
    ]

    for idx, (p_tag, p_title, p_color, p_border, p_bullets) in enumerate(phases):
        c_left = Inches(0.8) + idx * (card_w4 + card_gap4)
        create_card(s11, c_left, card_top4, card_w4, card_h4, p_border)
        tb = s11.shapes.add_textbox(c_left + Inches(0.2), card_top4 + Inches(0.25), card_w4 - Inches(0.4), card_h4 - Inches(0.5))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = p_tag
        p.font.name = FONT_NAME
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = p_color
        p = tf.add_paragraph()
        p.text = p_title
        p.font.name = FONT_NAME
        p.font.size = Pt(13.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        for bt, bd in p_bullets:
            p = tf.add_paragraph()
            p.text = f"• {bt} "
            p.font.name = FONT_NAME
            p.font.size = Pt(9)
            p.font.bold = True
            p.font.color.rgb = COLOR_DARK_TEXT
            r = p.add_run()
            r.text = bd
            r.font.bold = False
            r.font.color.rgb = COLOR_BODY_TEXT
    add_footer(s11, 11, 11)

    prs.save(out_path)
    print(f"Successfully generated clean 11-Slide Pitch Deck: {out_path}")

if __name__ == "__main__":
    build_deck()
