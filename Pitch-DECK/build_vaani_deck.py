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
    
    # Color Palette matching Vaani & Sanjeevini
    COLOR_BG = RGBColor(255, 255, 255)
    COLOR_DARK_TEXT = RGBColor(15, 23, 42)      # Slate 900
    COLOR_MUTED_TEXT = RGBColor(100, 116, 139)   # Slate 500
    COLOR_BODY_TEXT = RGBColor(30, 41, 59)       # Slate 800
    COLOR_PRIMARY_BLUE = RGBColor(29, 78, 216)   # Blue 700 (Vaani Primary)
    COLOR_EMERALD = RGBColor(5, 150, 105)        # Emerald 600 (Verified)
    COLOR_SAFFRON = RGBColor(234, 88, 12)        # Orange 600 (Civic Warmth)
    COLOR_RED = RGBColor(220, 38, 38)            # Red 600 (Hazard / Critical)
    COLOR_AMBER = RGBColor(217, 119, 6)          # Amber 600 (Warning)
    COLOR_PURPLE = RGBColor(124, 58, 237)        # Violet 600 (Escalated)
    COLOR_INDIGO = RGBColor(67, 56, 202)         # Indigo 700 (Conversational AI)
    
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
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.73), Inches(0.9))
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
        p_title.font.size = Pt(22)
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

    card_top3 = Inches(1.45)
    card_h3 = Inches(5.3)
    card_w3 = Inches(3.64)
    card_gap3 = Inches(0.4)

    card_top4 = Inches(1.45)
    card_h4 = Inches(5.3)
    card_w4 = Inches(2.68)
    card_gap4 = Inches(0.33)

    # -------------------------------------------------------------------------
    # SLIDE 1: TITLE / COVER SLIDE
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
    # SLIDE 2: THE CORE PROBLEM (COVER THE PROBLEM)
    # -------------------------------------------------------------------------
    s2 = prs.slides[1]
    clear_slide(s2)
    add_header(s2, "THE PROBLEM & GOVERNANCE BREAKDOWN", "The Civic Emergency: Why Everyday Infrastructure Stays Broken", COLOR_RED)

    cards_s2 = [
        ("THE DIGITAL DIVIDE", "Digital Form Exclusion", COLOR_RED, COLOR_BORDER_RED, [
            ("Form Fatigue Barrier:", "Complex portals with 12 mandatory dropdown fields cause an immediate 78% drop-off rate among citizens."),
            ("Senior Citizen Disenfranchisement:", "Elderly residents and non-tech citizens cannot file online tickets and must travel physically to ward offices."),
            ("Voice as a Universal Right:", "Democratic participation must not depend on typing literacy; native speech is the only universal on-ramp.")
        ]),
        ("CHAOTIC NOISE CHANNELS", "The WhatsApp Group Blackhole", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Unstructured Dumps:", "Complaints arrive via chaotic WhatsApp groups and paper ledgers where critical safety hazards drown in chatter."),
            ("Zero Structured SLAs:", "Informally posted complaints lack unique tracking IDs, assigned contractor accountability, and resolution timers."),
            ("Lost Accountability:", "Ward administrators have no verifiable mechanism to track which contractor owns which repair.")
        ]),
        ("COMPLAINT STORMS", "Redundant Chaos & Zero Proof", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Duplication Crisis:", "A single burst water pipe triggers 40 redundant complaints, overwhelming municipal dispatcher bandwidth."),
            ("Paper Ghost Fixes:", "Contractors routinely close open tickets on paper without verifiable proof of physical repairs."),
            ("Erosion of Public Faith:", "Citizens receive opaque ticket numbers with zero updates, destroying trust in civic governance.")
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
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = tag_c

        p = tf.add_paragraph()
        p.text = title
        p.font.name = FONT_NAME
        p.font.size = Pt(15)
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
    # SLIDE 3: 4 PILLARS OF VAANI (THE SOLUTION)
    # -------------------------------------------------------------------------
    s3 = prs.slides[2]
    clear_slide(s3)
    add_header(s3, "HOLISTIC PLATFORM STRATEGY", "The Vaani Ecosystem: 4 Pillars of Resilient Community Governance", COLOR_EMERALD)

    pillars = [
        ("PILLAR 1", "Voice-First Ingestion", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Natural Voice Speech:", "One-tap spoken intake supporting natural voice and regional dialects with 200ms heuristic extraction."),
            ("Multi-Intent Decomposition:", "Splits compound complaints (e.g. pothole + dark street) into discrete, independent sub-tickets."),
            ("Conversational Receipts:", "Spoken audio playback reads back confirmations in plain, conversational language.")
        ]),
        ("PILLAR 2", "Spatial Deduplication", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Haversine Proximity:", "Automatically groups reports within 80m into a single canonical master ticket."),
            ("Voice 'Me Too' Upvotes:", "Neighbors confirm existing issues with voice notes, dynamically boosting urgency score."),
            ("Answerable Map Pins:", "Conversational pins answer citizen questions directly from live telemetry.")
        ]),
        ("PILLAR 3", "Verifiable Proof-of-Work", COLOR_SAFFRON, COLOR_BORDER_AMBER, [
            ("Side-by-Side Proof:", "Resolvers must upload verified 'After' photos alongside original 'Before' reports."),
            ("Technician Work Notes:", "Mandatory work logs (e.g. replaced 6 luminaires) recorded in public audit trails."),
            ("Zero Ghost Fixes:", "Completely prevents bureaucratic paper-closing of unresolved civic hazards.")
        ]),
        ("PILLAR 4", "Universal Plug-and-Play", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Rapid Provisioning:", "Self-serve setup for Apartment RWAs, Campuses, and Wards in 30 seconds."),
            ("Routing Matrix:", "Configurable SLA hours and assigned resolver desks for Water, Roads, Sanitation, etc."),
            ("Voice Admin Studio:", "Admins configure routing and audit overdue SLAs simply by speaking commands.")
        ])
    ]

    for idx, (p_tag, p_title, p_color, p_border, p_bullets) in enumerate(pillars):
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
        p.font.size = Pt(14)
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
    # SLIDE 4: USERS & STAKEHOLDERS (COVER YOUR USERS)
    # -------------------------------------------------------------------------
    s4 = prs.slides[3]
    clear_slide(s4)
    add_header(s4, "USER PERSONAS & STAKEHOLDERS", "Who Vaani Serves: Complete Alignment Across the Civic Spectrum", COLOR_PRIMARY_BLUE)

    personas = [
        ("PERSONA 1", "Frontline Citizens", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Core Demographics:", "Commuters, senior citizens, delivery riders, daily pedestrians, and residential neighbors."),
            ("Primary Pain Points:", "Form fatigue, frustration with bureaucratic dropdowns, lack of updates on reported issues."),
            ("How Vaani Empowers Them:", "Tap mic, speak naturally, receive spoken confirmation, and track real-time progress on map.")
        ]),
        ("PERSONA 2", "Community Admins", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Core Demographics:", "Apartment RWA Presidents, Ward Committee members, Community Leaders, Campus Wardens."),
            ("Primary Pain Points:", "Overwhelmed by WhatsApp message noise, no audit trail for contractor spending, inability to enforce SLAs."),
            ("How Vaani Empowers Them:", "Unified governance console, voice-driven rule configuration, automated SLA breach escalations.")
        ]),
        ("PERSONA 3", "Field Resolvers", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Core Demographics:", "PWD road contractors, municipal wiremen/electricians, water supply plumbers, sanitation health workers."),
            ("Primary Pain Points:", "Ambiguous complaint descriptions, redundant duplicate dispatches, lack of clear landmark directions."),
            ("How Vaani Empowers Them:", "Structured mobile task queue, voice note playback, landmark GPS coordinates, 1-tap photo proof upload.")
        ]),
        ("PERSONA 4", "Municipal Nodal Officers", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Core Demographics:", "Assistant Executive Engineers (AEE), Chief Health Officers (CHO), Municipal Commissioners, Ward Officers."),
            ("Primary Pain Points:", "Delayed visibility into chronic infrastructure failures, lack of accountability for contractor delays."),
            ("How Vaani Empowers Them:", "Automated multi-tier escalation triggers, SLA compliance telemetry, capital budgeting heatmaps.")
        ])
    ]

    for idx, (p_tag, p_title, p_color, p_border, p_bullets) in enumerate(personas):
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
        p.font.size = Pt(14)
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
    # SLIDE 5: WHAT IT DEPENDS ON (TECHNICAL DEPENDENCIES)
    # -------------------------------------------------------------------------
    s5 = prs.slides[4]
    clear_slide(s5)
    add_header(s5, "SYSTEM ARCHITECTURE & FOUNDATIONS", "What Vaani Depends On: Technical, Geospatial & Operational Layers", COLOR_INDIGO)

    deps = [
        ("SPEECH & AUDIO LAYER", "Native Web & AI Ingestion", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("W3C Web Speech API:", "Native browser speech recognition providing zero-latency client-side voice-to-text without external billing."),
            ("MediaRecorder Audio API:", "Captures compressed WebM audio blobs for direct playback and archival audit verification."),
            ("Zero-Secret Heuristic Fallback:", "Rule-based NLP regex dictionary parsing 150+ civic keywords when offline or unauthenticated."),
            ("Google Gemini 1.5 Flash:", "High-precision cloud multimodal model used dynamically for deep dialect normalization when API key is set.")
        ]),
        ("GEOSPATIAL & MAPPING", "Open GIS Infrastructure", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("OpenStreetMap Vector Tiles:", "Zero-key, watermark-free vector base tiles styled with modern civic contrast and desaturation filters."),
            ("Leaflet & React-Leaflet:", "Lightweight GIS rendering engine managing pins, boundary circles, and responsive pan/zoom."),
            ("CARTO Positron Fallback:", "Optional enterprise vector tile support via VITE_CARTO_KEY configuration."),
            ("Haversine Proximity:", "Spherical geometry algorithms computing real-time distance for deduplication.")
        ]),
        ("PERSISTENCE & SCHEMAS", "Dual-Database Architecture", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("SQLite Local Edge Engine:", "Zero-config embedded relational DB ensuring instant evaluation out of the box."),
            ("PostgreSQL Production:", "ACID-compliant cloud database with foreign key integrity, indexation, and connection pooling."),
            ("SQLAlchemy 2.0 ORM:", "Strict typed ORM with cascade deletions, automated migrations, and schema integrity."),
            ("Pydantic v2 Contracts:", "Strict runtime schema validation enforcing typed API request and response data models.")
        ]),
        ("NETWORK & RESILIENCE", "Offline-First Design", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Mobile Broadband (4G/5G):", "Primary transport for live telemetry, spatial streaming, and dispatch routing."),
            ("IndexedDB Offline Cache:", "Browser storage queueing voice notes, photos, and coordinates during connectivity blackouts."),
            ("Idempotent Sync Worker:", "Background processor guaranteeing zero packet loss upon cellular reconnection."),
            ("Workforce Operations:", "Reliance on municipal contractor dispatch cells and escalation enforcement.")
        ])
    ]

    for idx, (p_tag, p_title, p_color, p_border, p_bullets) in enumerate(deps):
        c_left = Inches(0.8) + idx * (card_w4 + card_gap4)
        create_card(s5, c_left, card_top4, card_w4, card_h4, p_border)
        tb = s5.shapes.add_textbox(c_left + Inches(0.2), card_top4 + Inches(0.25), card_w4 - Inches(0.4), card_h4 - Inches(0.5))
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
        p.font.size = Pt(14)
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
    add_footer(s5, 5, 11)

    # -------------------------------------------------------------------------
    # SLIDE 6: FRONTLINE VOICE AI + SCREENSHOT (PORTAL VIEW)
    # -------------------------------------------------------------------------
    s6 = prs.slides[5]
    clear_slide(s6)
    add_header(s6, "FRONTLINE NATURAL LANGUAGE PROCESSING", "Voice-First Ingestion & Real-Time AI Telemetry Extraction", COLOR_PRIMARY_BLUE)

    split_card_w = Inches(5.6)
    split_card_top1 = Inches(1.45)
    split_card_h1 = Inches(2.55)
    split_card_top2 = Inches(4.15)
    split_card_h2 = Inches(2.6)

    # Card 1: Zero-Typing Intake
    create_card(s6, Inches(0.8), split_card_top1, split_card_w, split_card_h1, COLOR_BORDER_BLUE)
    tb = s6.shapes.add_textbox(Inches(1.05), split_card_top1 + Inches(0.2), split_card_w - Inches(0.5), split_card_h1 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ZERO-TYPING INTAKE"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p = tf.add_paragraph()
    p.text = "Sub-300ms Speech & Entity Extraction"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Conversational Speech:", "Citizens speak naturally (e.g. 'On 100 Feet Road there is a deep dangerous pothole near the school')."),
        ("Automated Entity Extraction:", "Automatically extracts category (Roads), severity score (0-100), urgency (Critical), and spatial landmarks."),
        ("Zero-Secret Determinism:", "Local heuristic parser runs in under 5ms with zero cloud dependencies, ensuring 100% evaluation uptime.")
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

    # Card 2: Multi-Intent & Spoken Receipts
    create_card(s6, Inches(0.8), split_card_top2, split_card_w, split_card_h2, COLOR_BORDER_PURPLE)
    tb = s6.shapes.add_textbox(Inches(1.05), split_card_top2 + Inches(0.2), split_card_w - Inches(0.5), split_card_h2 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MULTI-INTENT & SPOKEN AUDIO RECEIPTS"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_PURPLE
    p = tf.add_paragraph()
    p.text = "Compound Splitting & Spoken Feedback"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Compound Complaint Dissection:", "MultiIntentService detects conjunctions ('and', 'as well as') and extracts separate civic categories."),
        ("Multi-Department Dispatch:", "Splices compound utterance into sub-tickets, dispatching Roads to PWD and Streetlights to Electrical cell."),
        ("Spoken Feedback:", "Speaks back confirmations via Web Speech Synthesis: 'Roads problem registered near your location. Dispatch team alerted.'")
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

    # Right: Screenshot (Portal View)
    s6.shapes.add_picture(
        os.path.join(screenshots_dir, "portal_view.jpg"),
        Inches(6.8), Inches(1.45), Inches(5.73), Inches(5.3)
    )
    add_footer(s6, 6, 11)

    # -------------------------------------------------------------------------
    # SLIDE 7: SPATIAL DEDUPLICATION & ANSWERABLE MAP + SCREENSHOT
    # -------------------------------------------------------------------------
    s7 = prs.slides[6]
    clear_slide(s7)
    add_header(s7, "GEOSPATIAL INTELLIGENCE & INTERACTIVITY", "Spatial Deduplication & Conversational 'Answerable Map' Pins", COLOR_EMERALD)

    # Card 1: Autonomous Deduplication
    create_card(s7, Inches(0.8), split_card_top1, split_card_w, split_card_h1, COLOR_BORDER_GREEN)
    tb = s7.shapes.add_textbox(Inches(1.05), split_card_top1 + Inches(0.2), split_card_w - Inches(0.5), split_card_h1 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "AUTONOMOUS DEDUPLICATION"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tf.add_paragraph()
    p.text = "80m Proximity Clustering"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Complaint Storm Solution:", "When a major breakdown occurs, DeduplicationService checks active tickets within an 80-meter Haversine radius."),
        ("Voice 'Me Too' Upvotes:", "Subsequent reports auto-attach as witness confirmations, raising urgency score without creating duplicate pins."),
        ("Single Source of Truth:", "Field resolvers manage one canonical master ticket with community upvotes rather than fragmented duplicate tickets.")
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

    # Card 2: Conversational Map Pins
    create_card(s7, Inches(0.8), split_card_top2, split_card_w, split_card_h2, COLOR_BORDER_BLUE)
    tb = s7.shapes.add_textbox(Inches(1.05), split_card_top2 + Inches(0.2), split_card_w - Inches(0.5), split_card_h2 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CONVERSATIONAL MAP PINS"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_INDIGO
    p = tf.add_paragraph()
    p.text = "Answerable Pin Q&A Service"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Talking Map Pins:", "Citizens tap any pin and ask spoken or typed questions: 'When will this be fixed?' or 'Who is the assigned resolver?'."),
        ("Telemetry Synthesis:", "AnswerablePinService evaluates SLA timers, remaining hours, and technician notes to respond with voice synthesis."),
        ("Full-Viewport GIS Canvas:", "Full-screen Leaflet canvas with category filter pills, status toggles, and ward boundary geofencing.")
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

    # Right: Screenshot (Answerable Pin View)
    s7.shapes.add_picture(
        os.path.join(screenshots_dir, "answerable_pin_view.jpg"),
        Inches(6.8), Inches(1.45), Inches(5.73), Inches(5.3)
    )
    add_footer(s7, 7, 11)

    # -------------------------------------------------------------------------
    # SLIDE 8: DYNAMIC ROUTING & RESOLVER KANBAN + SCREENSHOT
    # -------------------------------------------------------------------------
    s8 = prs.slides[7]
    clear_slide(s8)
    add_header(s8, "AUTONOMOUS OPERATIONS & ACCOUNTABILITY", "Dynamic Domain Routing & Automated SLA Escalation Engine", COLOR_RED)

    # Card 1: Domain Routing Matrix
    create_card(s8, Inches(0.8), split_card_top1, split_card_w, split_card_h1, COLOR_BORDER_BLUE)
    tb = s8.shapes.add_textbox(Inches(1.05), split_card_top1 + Inches(0.2), split_card_w - Inches(0.5), split_card_h1 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DOMAIN ROUTING MATRIX"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p = tf.add_paragraph()
    p.text = "Category-to-Resolver Dispatch"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Automated Work Allocation:", "Every ticket matches an active RoutingRule in the database based on category and community ID."),
        ("Pre-Configured Teams:", "Roads ➔ PWD (Contractor Verma); Water ➔ Water Cell (Engineer Ramesh); Electrical ➔ Wireman Suresh."),
        ("Contact Transparency:", "Citizens view direct technician desk details and nodal escalation contacts directly on the issue drawer.")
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

    # Card 2: Dynamic SLA Escalation & Proof-of-Work
    create_card(s8, Inches(0.8), split_card_top2, split_card_w, split_card_h2, COLOR_BORDER_RED)
    tb = s8.shapes.add_textbox(Inches(1.05), split_card_top2 + Inches(0.2), split_card_w - Inches(0.5), split_card_h2 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DYNAMIC SLA ESCALATION & PROOF"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_RED
    p = tf.add_paragraph()
    p.text = "Automated Breach Elevation & Verification"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("SLA Timer Auditing:", "EscalationService monitors elapsed time against category SLA limits (Water: 4h, Electrical: 12h, Roads: 24h)."),
        ("Automated Transition:", "Overdue tickets automatically advance status from 'Reported' or 'In Progress' to 'Escalated'."),
        ("Mandatory Proof-of-Work:", "Resolvers must upload verified 'After' photos and technician work notes before completing any ticket.")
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

    # Right: Screenshot (Resolver Kanban View)
    s8.shapes.add_picture(
        os.path.join(screenshots_dir, "resolver_kanban_view.jpg"),
        Inches(6.8), Inches(1.45), Inches(5.73), Inches(5.3)
    )
    add_footer(s8, 8, 11)

    # -------------------------------------------------------------------------
    # SLIDE 9: OFFLINE RESILIENCE & VOICE ADMIN + SCREENSHOT
    # -------------------------------------------------------------------------
    s9 = prs.slides[8]
    clear_slide(s9)
    add_header(s9, "RESILIENCE & LOW-CONNECTIVITY SCALING", "Offline-First Queueing & Voice-Driven Admin Command Studio", COLOR_INDIGO)

    # Card 1: Zero-Connectivity Resilience
    create_card(s9, Inches(0.8), split_card_top1, split_card_w, split_card_h1, COLOR_BORDER_AMBER)
    tb = s9.shapes.add_textbox(Inches(1.05), split_card_top1 + Inches(0.2), split_card_w - Inches(0.5), split_card_h1 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ZERO-CONNECTIVITY RESILIENCE"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p = tf.add_paragraph()
    p.text = "Encrypted Offline Queueing & Replay"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Network Blackouts:", "When mobile connectivity cuts out, Vaani remains 100% functional via browser LocalStorage and IndexedDB."),
        ("Local Audio & Geotag Caching:", "Spoken voice recordings, photos, and GPS pins are cached locally with pending sync badges."),
        ("Idempotent Batch Sync:", "The moment cellular signal returns, an automatic background worker flushes the offline queue cleanly.")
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

    # Card 2: Voice Admin Studio
    create_card(s9, Inches(0.8), split_card_top2, split_card_w, split_card_h2, COLOR_BORDER_PURPLE)
    tb = s9.shapes.add_textbox(Inches(1.05), split_card_top2 + Inches(0.2), split_card_w - Inches(0.5), split_card_h2 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "VOICE ADMIN STUDIO"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_PURPLE
    p = tf.add_paragraph()
    p.text = "Spoken App Configuration & Auditing"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Voice-Driven Governance:", "Community admins configure the system purely through natural spoken commands."),
        ("Natural Language Rules:", "Speak: 'Route Water tickets to Engineer Ramesh with 4 hours SLA' ➔ Automatically compiles into a database rule."),
        ("Voice Desk Provisioning:", "Speak: 'Create community desk Palm Heights category Tech Park' ➔ Provisions slug and database boundary.")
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

    # Right: Screenshot (Admin Studio View)
    s9.shapes.add_picture(
        os.path.join(screenshots_dir, "admin_studio_view.jpg"),
        Inches(6.8), Inches(1.45), Inches(5.73), Inches(5.3)
    )
    add_footer(s9, 9, 11)

    # -------------------------------------------------------------------------
    # SLIDE 10: LAUNCH PLAN & ROADMAP (COVER YOUR LAUNCH PLAN)
    # -------------------------------------------------------------------------
    s10 = prs.slides[9]
    clear_slide(s10)
    add_header(s10, "GO-TO-MARKET & DEPLOYMENT STRATEGY", "The Phased Launch Plan: From Gated Communities to National Grid", COLOR_PRIMARY_BLUE)

    phases = [
        ("PHASE 1 (M1–M3)", "Closed Community Pilots", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Target Onboarding:", "10 Apartment RWAs & 2 University Campuses in urban centers (Greenwood Heights, Bellandur ORR)."),
            ("Validation Metrics:", "Verify voice transcription accuracy, offline queue replay, and 80m spatial deduplication."),
            ("Operational Feedback:", "Refine facility manager task boards and calibrate initial SLA turnaround hours.")
        ]),
        ("PHASE 2 (M4–M8)", "Municipal Ward Pilot", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Target Onboarding:", "Pilot in City Municipal Ward 14 in partnership with local ward committee representatives."),
            ("Contractor Integration:", "Onboard 4 municipal cells: PWD Roads, Municipal Water, Electrical Inspectorate, and Sanitation."),
            ("Enforcement & Audits:", "Activate automated SLA breach escalations and mandate Before/After photo proof-of-work.")
        ]),
        ("PHASE 3 (M9–M15)", "City-Wide & Regional", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Target Scaling:", "Scale across 50 municipal wards and community clusters."),
            ("Dialect Fine-Tuning:", "Incorporate regional fine-tuned speech models for regional spoken dialects."),
            ("Gateway Expansion:", "Deploy SMS and messaging app notifications for feature-phone accessibility.")
        ]),
        ("PHASE 4 (M16–M24)", "National Civic Grid", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("National Integration:", "Interface with National Smart Cities missions, centralized grievance portals, and open civic protocols."),
            ("Capital Budgeting AI:", "City-wide heatmaps analyzing recurrent breakdown corridors to guide municipal budget allocation."),
            ("Sovereign Deployments:", "Deploy on state government cloud datacenters with full privacy compliance.")
        ])
    ]

    for idx, (p_tag, p_title, p_color, p_border, p_bullets) in enumerate(phases):
        c_left = Inches(0.8) + idx * (card_w4 + card_gap4)
        create_card(s10, c_left, card_top4, card_w4, card_h4, p_border)
        tb = s10.shapes.add_textbox(c_left + Inches(0.2), card_top4 + Inches(0.25), card_w4 - Inches(0.4), card_h4 - Inches(0.5))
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
        p.font.size = Pt(14)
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
    add_footer(s10, 10, 11)

    # -------------------------------------------------------------------------
    # SLIDE 11: CONCLUSION & IMPACT + MOBILE SIMULATOR SCREENSHOT
    # -------------------------------------------------------------------------
    s11 = prs.slides[10]
    clear_slide(s11)
    add_header(s11, "PRODUCTION READINESS & THE CIVIC COMMITMENT", "Vaani: Production-Ready Full Stack Platform for Democratic Governance", COLOR_EMERALD)

    # Card 1: Full-Stack Reality
    create_card(s11, Inches(0.8), split_card_top1, split_card_w, split_card_h1, COLOR_BORDER_BLUE)
    tb = s11.shapes.add_textbox(Inches(1.05), split_card_top1 + Inches(0.2), split_card_w - Inches(0.5), split_card_h1 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "FULL-STACK REALITY"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p = tf.add_paragraph()
    p.text = "Production Working Architecture"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("Fully Operational Stack:", "Complete FastAPI + React 18 + Leaflet application running live on port 3000."),
        ("Zero-Secret Compliance:", "Boots out of the box with zero secret keys, zero watermarks, and zero cloud lock-in."),
        ("SOLID Principles Architecture:", "Decoupled services for deduplication, multi-intent parsing, answerable pin Q&A, and escalation.")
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

    # Card 2: Quantifiable Impact & The Vision
    create_card(s11, Inches(0.8), split_card_top2, split_card_w, split_card_h2, COLOR_BORDER_GREEN)
    tb = s11.shapes.add_textbox(Inches(1.05), split_card_top2 + Inches(0.2), split_card_w - Inches(0.5), split_card_h2 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "QUANTIFIABLE IMPACT & THE COMMITMENT"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tf.add_paragraph()
    p.text = "Transforming Civic Turnaround Time"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT
    for bt, bd in [
        ("70% Faster Intake:", "Reduces complaint reporting time from 4 minutes on digital forms to 15 seconds of natural speech."),
        ("85% Duplicate Reduction:", "Haversine clustering eliminates redundant complaint noise, saving hundreds of wasted contractor hours."),
        ("The Democratic Vision:", "'Democracy works best when every citizen has a voice, and every community has the power to fix its own world.'")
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

    # Right: Screenshot (Mobile Simulator View)
    s11.shapes.add_picture(
        os.path.join(screenshots_dir, "mobile_simulator_view.jpg"),
        Inches(6.8), Inches(1.45), Inches(5.73), Inches(5.3)
    )
    add_footer(s11, 11, 11)

    prs.save(out_path)
    print(f"Successfully generated 11-Slide Official Pitch Deck: {out_path}")

if __name__ == "__main__":
    build_deck()
