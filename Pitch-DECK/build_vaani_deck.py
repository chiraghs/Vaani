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

    card_top3 = Inches(1.4)
    card_h3 = Inches(5.35)
    card_w3 = Inches(3.64)
    card_gap3 = Inches(0.4)

    card_top4 = Inches(1.4)
    card_h4 = Inches(5.35)
    card_w4 = Inches(2.68)
    card_gap4 = Inches(0.33)

    # Split layout metrics
    split_w = Inches(5.55)
    split_h1 = Inches(2.55)
    split_top1 = Inches(1.4)
    split_h2 = Inches(2.65)
    split_top2 = Inches(4.1)
    img_left = Inches(6.75)
    img_w = Inches(5.78)
    img_h = Inches(5.35)

    # -------------------------------------------------------------------------
    # SLIDE 1: COVER
    # -------------------------------------------------------------------------
    s1 = prs.slides[0]
    clear_slide(s1)

    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = RGBColor(15, 23, 42)
    bg.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.5), Inches(1.3), Inches(10.333), Inches(4.8))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "CIVIC INFRASTRUCTURE & COMMUNITY GOVERNANCE TRACK • OFFICIAL PITCH DECK"
    p.font.name = FONT_NAME
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = RGBColor(245, 158, 11)

    p = tf.add_paragraph()
    p.text = "Vaani"
    p.font.name = FONT_NAME
    p.font.size = Pt(56)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    p = tf.add_paragraph()
    p.text = "Universal Voice-First Civic Grievance & Autonomous Resolution Network"
    p.font.name = FONT_NAME
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(226, 232, 240)

    p = tf.add_paragraph()
    p.text = (
        "Decentralized Voice Ingestion • Autonomous Spatial Deduplication (<80m) • "
        "Verifiable Proof-of-Work • Zero-Secret Architecture"
    )
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.color.rgb = RGBColor(148, 163, 184)

    p = tf.add_paragraph()
    p.text = (
        "Stack: React 18 • TypeScript • Tailwind • Leaflet GIS • FastAPI • Python 3.12 • "
        "SQLite Edge / Cloud PostgreSQL • Web Speech API • Gemini 1.5 Flash Fallback"
    )
    p.font.name = FONT_NAME
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(100, 116, 139)

    tb_foot = s1.shapes.add_textbox(Inches(1.5), Inches(6.6), Inches(10.333), Inches(0.5))
    tf_foot = tb_foot.text_frame
    p_foot = tf_foot.paragraphs[0]
    p_foot.text = "Team: Vaani Core  •  Lead: Chirag H S  •  Repository: chiraghs/Vaani  •  Slide 1 of 11"
    p_foot.font.name = FONT_NAME
    p_foot.font.size = Pt(10)
    p_foot.font.color.rgb = RGBColor(148, 163, 184)

    # -------------------------------------------------------------------------
    # SLIDE 2: THE PROBLEM (BULLETS)
    # -------------------------------------------------------------------------
    s2 = prs.slides[1]
    clear_slide(s2)
    add_header(s2, "THE CORE PROBLEM", "The Civic Emergency: Why Everyday Infrastructure Stays Broken", COLOR_RED)

    cards_s2 = [
        ("FORM FATIGUE", "Digital Form Exclusion", COLOR_RED, COLOR_BORDER_RED, [
            ("78% Drop-Off Rate:", "12 mandatory dropdown fields cause citizens to abandon reports before submitting."),
            ("Senior Exclusion:", "Elderly and non-technical residents cannot navigate bureaucratic mobile menus."),
            ("Voice Solution:", "Natural speech provides an instant, universal on-ramp without requiring typing literacy.")
        ]),
        ("INFORMAL CHANNELS", "WhatsApp Noise Blackhole", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Zero Tracking:", "Civic complaints posted in chat groups drown in casual messaging scrolls."),
            ("No Structured SLAs:", "Informal reports lack assigned resolver ownership, timestamps, and accountability."),
            ("Lost Accountability:", "Ward supervisors have no structured record to verify maintenance progress.")
        ]),
        ("DUPLICATION CHAOS", "Redundant Storms & Ghost Fixes", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Duplicate Storms:", "A single pipe burst triggers 40 identical tickets, paralyzing dispatchers."),
            ("Paper Ghost Fixes:", "Contractors mark complaints completed on paper without photographic evidence."),
            ("Eroded Public Faith:", "Citizens receive black-hole reference numbers with zero transparency.")
        ])
    ]

    for idx, (tag, title, tag_c, border_c, bullets) in enumerate(cards_s2):
        c_left = Inches(0.8) + idx * (card_w3 + card_gap3)
        create_card(s2, c_left, card_top3, card_w3, card_h3, border_c)
        tb = s2.shapes.add_textbox(c_left + Inches(0.25), card_top3 + Inches(0.25), card_w3 - Inches(0.5), card_h3 - Inches(0.5))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = tag
        p.font.name = FONT_NAME
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = tag_c
        p = tf.add_paragraph()
        p.text = title
        p.font.name = FONT_NAME
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK_TEXT
        for bt, bd in bullets:
            p = tf.add_paragraph()
            p.text = f"• {bt} "
            p.font.name = FONT_NAME
            p.font.size = Pt(9.5)
            p.font.bold = True
            p.font.color.rgb = COLOR_DARK_TEXT
            r = p.add_run()
            r.text = bd
            r.font.bold = False
            r.font.color.rgb = COLOR_BODY_TEXT
    add_footer(s2, 2, 11)

    # -------------------------------------------------------------------------
    # SLIDE 3: OUR USERS (BULLETS)
    # -------------------------------------------------------------------------
    s3 = prs.slides[2]
    clear_slide(s3)
    add_header(s3, "OUR USERS", "Who Vaani Serves: Complete Alignment Across the Civic Spectrum", COLOR_PRIMARY_BLUE)

    personas = [
        ("USER 1", "Frontline Citizens", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Demographics:", "Commuters, delivery riders, senior citizens, and residential neighbors."),
            ("Pain Point:", "Frustrated by complex dropdown forms and lack of response updates."),
            ("Vaani Fix:", "Speak naturally for 10 seconds, get audio confirmation, track on map.")
        ]),
        ("USER 2", "Community Admins", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Demographics:", "Apartment RWA presidents, ward committee members, campus wardens."),
            ("Pain Point:", "Overwhelmed by WhatsApp chat noise with no audit trails for contractor tasks."),
            ("Vaani Fix:", "Unified dashboard, spoken rule creation, automated SLA escalations.")
        ]),
        ("USER 3", "Field Resolvers", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Demographics:", "Road repair crews, electricians, plumbers, sanitation health teams."),
            ("Pain Point:", "Vague location descriptions, duplicate dispatches, paperwork overhead."),
            ("Vaani Fix:", "Structured task queue, original audio notes, 1-tap After photo upload.")
        ]),
        ("USER 4", "Nodal Officers", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Demographics:", "Executive engineers, municipal health heads, ward commissioners."),
            ("Pain Point:", "Delayed visibility into overdue hazards and unmonitored contractor delays."),
            ("Vaani Fix:", "Automated multi-tier escalation triggers, SLA heatmaps, capital budgeting data.")
        ])
    ]

    for idx, (p_tag, p_title, p_color, p_border, p_bullets) in enumerate(personas):
        c_left = Inches(0.8) + idx * (card_w4 + card_gap4)
        create_card(s3, c_left, card_top4, card_w4, card_h4, p_border)
        tb = s3.shapes.add_textbox(c_left + Inches(0.2), card_top4 + Inches(0.25), card_w4 - Inches(0.4), card_h4 - Inches(0.5))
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
    add_footer(s3, 3, 11)

    # -------------------------------------------------------------------------
    # SLIDE 4: WHAT IT DEPENDS ON (BULLETS)
    # -------------------------------------------------------------------------
    s4 = prs.slides[3]
    clear_slide(s4)
    add_header(s4, "SYSTEM ARCHITECTURE", "What Vaani Depends On: Technical, Geospatial & Operational Layers", COLOR_INDIGO)

    deps = [
        ("SPEECH LAYER", "Web & AI Ingestion", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Web Speech API:", "Native client-side speech recognition with zero cloud billing."),
            ("MediaRecorder:", "Captures compressed WebM audio chunks for verifiable archival proof."),
            ("Local Heuristics:", "150+ civic keywords dictionary for sub-10ms offline fallback."),
            ("Gemini 1.5 Flash:", "High-precision cloud multimodal model for deep normalization.")
        ]),
        ("GEOSPATIAL", "Open GIS Infrastructure", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("OpenStreetMap:", "Watermark-free, zero-key vector base tiles styled for clarity."),
            ("Leaflet Engine:", "Lightweight client-side GIS managing pins, filters, and geofence circles."),
            ("Haversine Formula:", "Real-time distance calculation auto-merging duplicates within 80m."),
            ("Soft Geolocation:", "Non-blocking GPS positioning with manual pin drag override.")
        ]),
        ("DATA STORAGE", "Dual-Database Engine", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("SQLite (Edge):", "Zero-config embedded relational database for instant evaluation."),
            ("PostgreSQL (Cloud):", "ACID cloud database with spatial indexing and connection pools."),
            ("SQLAlchemy 2.0:", "Typed ORM with cascade deletions, indexing, and migration schema."),
            ("Pydantic v2:", "Strict runtime validation enforcing typed API schemas and models.")
        ]),
        ("RESILIENCE", "Offline-First Design", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("IndexedDB Storage:", "Browser storage caches audio, photos, and GPS during blackouts."),
            ("Idempotent Sync:", "Background worker auto-flushes queued tickets once signal returns."),
            ("Zero Packet Loss:", "Guarantees no dropped complaints in basements or remote wards."),
            ("Contractor Cells:", "Structured routing rules enforce departmental resolution timers.")
        ])
    ]

    for idx, (p_tag, p_title, p_color, p_border, p_bullets) in enumerate(deps):
        c_left = Inches(0.8) + idx * (card_w4 + card_gap4)
        create_card(s4, c_left, card_top4, card_w4, card_h4, p_border)
        tb = s4.shapes.add_textbox(c_left + Inches(0.2), card_top4 + Inches(0.25), card_w4 - Inches(0.4), card_h4 - Inches(0.5))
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
        img_left, card_top3, img_w, img_h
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
        img_left, card_top3, img_w, img_h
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
        img_left, card_top3, img_w, img_h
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
        img_left, card_top3, img_w, img_h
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
        img_left, card_top3, img_w, img_h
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
        img_left, card_top3, img_w, img_h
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
