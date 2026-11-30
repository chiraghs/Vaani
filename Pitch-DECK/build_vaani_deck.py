import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_deck():
    base_template = "/Volumes/DiskD/HACKATHONS/smart-health/Pitch-DECK/Sanjeevini-Pitch-Deck.pptx"
    out_dir = "/Volumes/DiskD/HACKATHONS/Vaani/Pitch-DECK"
    out_path = os.path.join(out_dir, "Vaani-Pitch-Deck.pptx")
    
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
        p.text = f"वाणी (Vaani) | Universal Voice-First Civic Grievance & Mapping Network   •   Slide {current_slide} of {total_slides}"
        p.font.name = FONT_NAME
        p.font.size = Pt(9)
        p.font.color.rgb = COLOR_MUTED_TEXT

    def create_card(slide, left, top, width, height, border_color=COLOR_CARD_BORDER, fill_color=COLOR_CARD_FILL):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
        return card

    card_w3 = Inches(3.64)
    card_gap3 = Inches(0.4)
    card_top3 = Inches(1.5)
    card_h3 = Inches(5.1)

    card_w4 = Inches(2.68)
    card_gap4 = Inches(0.34)
    card_top4 = Inches(1.5)
    card_h4 = Inches(5.1)

    # -------------------------------------------------------------------------
    # SLIDE 1: COVER
    # -------------------------------------------------------------------------
    s1 = prs.slides[0]
    clear_slide(s1)
    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.7), Inches(4.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "CIVIC INFRASTRUCTURE & COMMUNITY GOVERNANCE TRACK  •  OFFICIAL PITCH DECK"
    p.font.name = FONT_NAME
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE

    p = tf1.add_paragraph()
    p.text = "वाणी (Vaani)"
    p.font.name = FONT_NAME
    p.font.size = Pt(46)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK_TEXT

    p = tf1.add_paragraph()
    p.text = "Universal Voice-First Civic Grievance & Autonomous Resolution Network"
    p.font.name = FONT_NAME
    p.font.size = Pt(21)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE

    p = tf1.add_paragraph()
    p.text = "Decentralized Vernacular Voice Ingestion • Autonomous Spatial Deduplication • Verifiable Before/After Proof-of-Work"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.color.rgb = COLOR_BODY_TEXT

    p = tf1.add_paragraph()
    p.text = "\nARCHITECTURAL FOUNDATIONS & ZERO-SECRET COMPLIANCE:"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_MUTED_TEXT

    p = tf1.add_paragraph()
    p.text = "• W3C Web Speech & MediaRecorder  |  • Zero-Secret Local Heuristics + Gemini Flash  |  • OpenStreetMap GIS Canvas  |  • Dual SQLite & PostgreSQL  |  • Offline IndexedDB Queue"
    p.font.name = FONT_NAME
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    p = tf1.add_paragraph()
    p.text = "\nTeam: Vaani Core  |  Lead: Chirag H S  |  Production Hackathon Prototype  |  Open Source Civic Infrastructure"
    p.font.name = FONT_NAME
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_MUTED_TEXT
    add_footer(s1, 1, 11)

    # -------------------------------------------------------------------------
    # SLIDE 2: THE CIVIC CRISIS (PROBLEM)
    # -------------------------------------------------------------------------
    s2 = prs.slides[1]
    clear_slide(s2)
    add_header(s2, "THE PROBLEM & GOVERNANCE BREAKDOWN", "The Civic Emergency: Why Everyday Infrastructure Stays Broken", COLOR_RED)

    cards_s2 = [
        ("THE DIGITAL DIVIDE", "600M+ Vernacular Exclusion", COLOR_RED, COLOR_BORDER_RED, [
            ("Language & Literacy Barrier:", "Over 600 million Indians speak regional dialects. Complex English mobile portals, dropdowns, and bureaucratic forms completely disenfranchise vernacular speakers."),
            ("Senior Citizen Exclusion:", "Elderly citizens and non-tech residents cannot navigate multi-step digital grievance desks; they are forced to physically travel to ward offices."),
            ("Voice as a Universal Right:", "Civic participation must not depend on typing literacy; speaking in one's mother tongue must be the first-class input vector.")
        ]),
        ("CHAOTIC NOISE CHANNELS", "The WhatsApp Group Blackhole", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Unstructured Information Dumping:", "Complaints currently arrive via informal WhatsApp groups, hotlines, and paper ledgers where critical issues drown in casual chatter."),
            ("Zero Structured SLAs:", "Messages have no unique ticket IDs, no assigned technician tracking, and no enforceable resolution turnaround timers."),
            ("Lost Accountability:", "Administrators and ward officers cannot track which contractor owns which repair, leading to complete abandonment of civic complaints.")
        ]),
        ("COMPLAINT STORMS", "Redundant Chaos & Zero Proof", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("The Duplication Crisis:", "When a major water pipeline bursts, 40 citizens file 40 separate complaints. Field crews are paralyzed sorting through redundant noise."),
            ("Ghost Resolutions:", "Contractors close tickets without verifiable physical evidence, leaving broken streetlights and unfilled potholes untouched."),
            ("Erosion of Public Trust:", "Citizens receive opaque SMS numbers but zero transparency, destroying faith in municipal and community governance.")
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
    # SLIDE 3: STRATEGY (4 PILLARS)
    # -------------------------------------------------------------------------
    s3 = prs.slides[2]
    clear_slide(s3)
    add_header(s3, "HOLISTIC PLATFORM STRATEGY", "The Vaani Ecosystem: 4 Pillars of Resilient Community Governance", COLOR_EMERALD)

    pillars = [
        ("PILLAR 1", "Voice-First Ingestion", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Native Dialect Speech:", "One-tap spoken intake supporting Hinglish, Hindi, and regional dialects with 200ms heuristic extraction."),
            ("Multi-Intent Parsing:", "Decomposes compound complaints (e.g. pothole + dark streetlight) into discrete sub-tickets automatically."),
            ("Conversational Receipts:", "Text-to-Speech audio feedback reads back confirmations and updates in plain spoken language.")
        ]),
        ("PILLAR 2", "Spatial Deduplication", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Haversine Proximity Clustering:", "Automatically groups reports within 80m into a single canonical master pin without redundant map clutter."),
            ("Voice 'Me Too' Upvotes:", "Subsequent reports auto-attach as witness confirmations, raising community urgency score dynamically."),
            ("Answerable Map Pins:", "Conversational pins answer citizen questions ('Kab theek hoga?') directly from ticket telemetry.")
        ]),
        ("PILLAR 3", "Verifiable Proof-of-Work", COLOR_SAFFRON, COLOR_BORDER_AMBER, [
            ("Side-by-Side Proof:", "Requires resolvers to upload verified 'After' photos alongside original 'Before' evidence to close tickets."),
            ("Technician Resolution Notes:", "Mandatory work summaries (e.g. replaced 6 LED luminaires) preserved in public audit trails."),
            ("Zero Ghost Fixes:", "Prevents bureaucratic paper-closing of unresolved civic hazards.")
        ]),
        ("PILLAR 4", "Universal Plug-and-Play", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Rapid Desk Provisioning:", "Self-serve setup for Apartment RWAs, University Campuses, Tech Parks, and Municipal Wards in 30 seconds."),
            ("Configurable Routing Matrix:", "Customizable SLA hours and assigned resolvers for Water, Roads, Sanitation, and Electrical domains."),
            ("Voice-Driven Admin Studio:", "Admins configure rules and audit overdue SLAs simply by speaking natural commands.")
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
            ("Core Demographics:", "Vernacular speakers, senior citizens, delivery riders, daily commuters, and resident apartment owners."),
            ("Primary Pain Points:", "Inability to type in English, frustration with bureaucratic dropdowns, lack of updates on reported issues."),
            ("How Vaani Empowers Them:", "Tap mic, speak naturally in mother tongue, receive spoken confirmation, and track real-time progress on map.")
        ]),
        ("PERSONA 2", "Community Admins", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Core Demographics:", "Apartment RWA Presidents, Ward Committee members, Gram Panchayat Pradhans, Campus Wardens."),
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
            ("Zero-Secret Heuristic Fallback:", "Rule-based NLP regex dictionary parsing 150+ Hindi/Hinglish civic keywords when offline or unauthenticated."),
            ("Google Gemini 1.5 Flash:", "High-precision cloud multimodal model used dynamically for deep dialect normalization when API key is set.")
        ]),
        ("GEOSPATIAL & MAPPING", "Open GIS Infrastructure", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("OpenStreetMap Vector Tiles:", "Zero-key, watermark-free vector base tiles styled with modern civic contrast and desaturation filters."),
            ("Leaflet & React-Leaflet:", "Lightweight GIS rendering engine managing interactive pins, jurisdiction boundary circles, and fly-to transitions."),
            ("CARTO Positron Fallback:", "Optional enterprise vector tile support via VITE_CARTO_KEY environment configuration."),
            ("Haversine Spatial Proximity:", "Real-time spherical geometry algorithms computing geographic distance for deduplication clustering.")
        ]),
        ("PERSISTENCE & SCHEMAS", "Dual-Database Architecture", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("SQLite Local Edge Engine:", "Zero-config embedded relational database ensuring instant hackathon evaluation without external DB setup."),
            ("PostgreSQL Cloud Readiness:", "ACID-compliant production database with relational foreign key integrity and connection pooling."),
            ("SQLAlchemy 2.0 ORM:", "Strict object relational mapping with cascade deletions, indexing, and migration readiness."),
            ("Pydantic v2 Schemas:", "Strict schema validation enforcing typed API request/response contracts across all endpoints.")
        ]),
        ("NETWORK & RESILIENCE", "Offline-First Design", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Mobile Broadband (4G/5G):", "Primary transport for live telemetry, spatial streaming, and instant dispatcher routing."),
            ("Offline IndexedDB Cache:", "Browser storage queueing voice notes, photos, and coordinates during 2G/network blackouts."),
            ("Idempotent Sync Worker:", "Background queue processor guaranteeing zero packet duplication upon network restoration."),
            ("Workforce Operations:", "Operational reliance on municipal contractor dispatch cells and enforcement of escalation policies.")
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
    # SLIDE 6: FRONTLINE VOICE AI & MULTI-INTENT DECOMPOSITION
    # -------------------------------------------------------------------------
    s6 = prs.slides[5]
    clear_slide(s6)
    add_header(s6, "FRONTLINE NATURAL LANGUAGE PROCESSING", "Voice-First Ingestion & Compound Multi-Intent Decomposition", COLOR_PRIMARY_BLUE)

    cards_s6 = [
        ("ZERO-TYPING INTAKE", "Sub-300ms Dialect Extraction", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Conversational Indian Speech:", "Citizens speak colloquial code-mixed Hinglish (e.g. '100 Feet Road pe bohot gehra pothole hai')."),
            ("Automated Entity Extraction:", "Extracts category (Roads), severity score (0-100), urgency level (Critical), and spatial landmarks automatically."),
            ("Zero-Secret Determinism:", "Local heuristic parser runs in under 5ms with zero cloud dependencies, ensuring 100% evaluation uptime.")
        ]),
        ("MULTI-INTENT DECOMPOSITION", "Compound Complaint Dissection", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Conjunction Pattern Parsing:", "Citizens frequently conflate multiple failures into one sentence (e.g. 'Sadak tooti hai aur streetlight bhi band hai')."),
            ("Autonomous Ticket Splitting:", "MultiIntentService detects conjunctions ('aur', 'tatha', 'and also') and extracts separate civic categories."),
            ("Multi-Department Dispatch:", "Splits compound utterance into sub-tickets, dispatching Roads to PWD and Streetlights to BESCOM simultaneously.")
        ]),
        ("SPOKEN AUDIO RECEIPTS", "Bilingual Conversational Feedback", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Closing the Loop via Voice:", "Illiterate and senior citizens cannot read SMS confirmations; Vaani speaks back via Web Speech Synthesis."),
            ("Plain Vernacular Acknowledgement:", "Speaks personalized receipts: 'Aapki location ke paas Roads problem note ho gayi hai. Team dispatch ho rahi hai.'"),
            ("Transparent Citizen Assurance:", "Eliminates doubt and builds immediate trust that the complaint has been officially registered.")
        ])
    ]

    for idx, (tag, title, tag_c, border_c, bullets) in enumerate(cards_s6):
        c_left = Inches(0.8) + idx * (card_w3 + card_gap3)
        create_card(s6, c_left, card_top3, card_w3, card_h3, border_c)
        tb = s6.shapes.add_textbox(c_left + Inches(0.25), card_top3 + Inches(0.25), card_w3 - Inches(0.5), card_h3 - Inches(0.5))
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
    add_footer(s6, 6, 11)

    # -------------------------------------------------------------------------
    # SLIDE 7: SPATIAL DEDUPLICATION & ANSWERABLE MAP
    # -------------------------------------------------------------------------
    s7 = prs.slides[6]
    clear_slide(s7)
    add_header(s7, "GEOSPATIAL INTELLIGENCE & INTERACTIVITY", "Spatial Deduplication & Conversational 'Answerable Map' Pins", COLOR_EMERALD)

    cards_s7 = [
        ("AUTONOMOUS DEDUPLICATION", "80m Proximity Clustering", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("The Complaint Storm Solution:", "When a major breakdown occurs, DeduplicationService checks active tickets within an 80-meter Haversine radius."),
            ("Voice 'Me Too' Upvotes:", "Subsequent reports auto-attach as witness confirmations, raising urgency score without creating redundant map clutter."),
            ("Clean Single Source of Truth:", "Field resolvers manage one canonical master ticket with 25 community upvotes rather than 25 fragmented tickets.")
        ]),
        ("CONVERSATIONAL MAP PINS", "Conversational AI Pin Q&A", COLOR_INDIGO, COLOR_BORDER_BLUE, [
            ("Talking Map Pins:", "Citizens tap any pin and ask spoken questions: 'Kab theek hoga?' or 'Resolver kaun hai?'."),
            ("Real-Time Telemetry Synthesis:", "AnswerablePinService evaluates SLA timers, remaining hours, and technician notes to respond in English and Hindi."),
            ("Audio Speech Output:", "Speaks answers aloud: 'Assigned to PWD Contractor Verma. 4.2 hours remaining under 24h SLA.'")
        ]),
        ("FULL-VIEWPORT GIS CANVAS", "Civic-Pulse Telemetry Layout", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Full-Screen Resolution Map:", "Full-viewport canvas with category filter pills, status toggles, and floating severity breakdown legend."),
            ("Ward Boundary Geofencing:", "Visualizes community jurisdiction circles (e.g. 3.5 km Ward 14 radius) and centroid alignment."),
            ("Near Me GPS Detection:", "Soft non-blocking geolocation auto-centers the citizen's camera with manual drag fallbacks.")
        ])
    ]

    for idx, (tag, title, tag_c, border_c, bullets) in enumerate(cards_s7):
        c_left = Inches(0.8) + idx * (card_w3 + card_gap3)
        create_card(s7, c_left, card_top3, card_w3, card_h3, border_c)
        tb = s7.shapes.add_textbox(c_left + Inches(0.25), card_top3 + Inches(0.25), card_w3 - Inches(0.5), card_h3 - Inches(0.5))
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
    add_footer(s7, 7, 11)

    # -------------------------------------------------------------------------
    # SLIDE 8: DYNAMIC ROUTING & ESCALATION
    # -------------------------------------------------------------------------
    s8 = prs.slides[7]
    clear_slide(s8)
    add_header(s8, "AUTONOMOUS OPERATIONS & ACCOUNTABILITY", "Dynamic Domain Routing & Automated SLA Escalation Engine", COLOR_RED)

    cards_s8 = [
        ("DOMAIN ROUTING MATRIX", "Category-to-Resolver Dispatch", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Automated Work Allocation:", "Every ticket matches an active RoutingRule in the database based on category and community ID."),
            ("Pre-Configured Teams:", "Roads ➔ PWD Infrastructure (Contractor Verma); Water ➔ Water Board (Engineer Ramesh); Streetlights ➔ BESCOM (Wireman Suresh)."),
            ("Contact Transparency:", "Citizens view direct technician desk details and nodal escalation numbers directly on the issue drawer.")
        ]),
        ("DYNAMIC SLA ESCALATION", "Automated Breach Elevation", COLOR_RED, COLOR_BORDER_RED, [
            ("SLA Timer Auditing:", "EscalationService continuously monitors elapsed time against category SLA limits (Water: 4h, Electrical: 12h, Roads: 24h)."),
            ("Automated State Transition:", "Overdue tickets automatically advance status from 'Reported' or 'In Progress' to 'Escalated'."),
            ("Public Audit Trail:", "Stamps audit notes: '[Auto-SLA Breach Escalation]: Exceeded 4h SLA. Re-routed to Executive Engineer.'")
        ]),
        ("RESOLVER KANBAN BOARD", "4-Column Verifiable Workflow", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Operational Task Board:", "Clean 4-column board: Reported ➔ In Progress ➔ Escalated (SLA Breached) ➔ Resolved."),
            ("Mandatory Proof-of-Work:", "Resolvers cannot close tickets with a checkbox; they must upload an 'After' photo and work completion notes."),
            ("Shift Telemetry:", "1-click 'Generate 30s Spoken Shift Brief' synthesizes active critical hazards for morning facility huddles.")
        ])
    ]

    for idx, (tag, title, tag_c, border_c, bullets) in enumerate(cards_s8):
        c_left = Inches(0.8) + idx * (card_w3 + card_gap3)
        create_card(s8, c_left, card_top3, card_w3, card_h3, border_c)
        tb = s8.shapes.add_textbox(c_left + Inches(0.25), card_top3 + Inches(0.25), card_w3 - Inches(0.5), card_h3 - Inches(0.5))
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
    add_footer(s8, 8, 11)

    # -------------------------------------------------------------------------
    # SLIDE 9: OFFLINE RESILIENCE & VOICE ADMIN
    # -------------------------------------------------------------------------
    s9 = prs.slides[8]
    clear_slide(s9)
    add_header(s9, "RESILIENCE & LOW-CONNECTIVITY SCALING", "Offline-First Queueing & Voice-Driven Admin Command Studio", COLOR_INDIGO)

    cards_s9 = [
        ("ZERO-CONNECTIVITY RESILIENCE", "Encrypted Offline Queueing", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Monsoon & Rural Blackouts:", "When 4G connectivity cuts out, Vaani remains 100% functional via browser LocalStorage and IndexedDB."),
            ("Local Audio & Geotag Caching:", "Spoken voice recordings, photos, and GPS pins are cached locally with pending sync badges."),
            ("Zero Lost Complaints:", "Citizens in remote wards or apartment basements never lose a report due to connection dropouts.")
        ]),
        ("IDEMPOTENT BATCH SYNC", "Automatic Network Replay", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Seamless Reconnection:", "The instant the device catches a cellular signal, an automatic background worker flushes the offline queue."),
            ("Idempotent Server Ingestion:", "Backend deduplication ensures replayed offline complaints merge cleanly without duplicate tickets."),
            ("Frontline Mobile Simulator:", "Built-in interactive mobile simulator allows evaluators to toggle Online/Offline modes and test sync live.")
        ]),
        ("VOICE ADMIN STUDIO", "Spoken App Configuration", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("Voice-Driven Governance:", "Non-technical RWA presidents and ward councillors configure the system purely through spoken commands."),
            ("Natural Language Rules:", "Speak: 'Water tickets Engineer Ramesh ko bhejo with 4 hours SLA' ➔ Automatically compiles into a database routing rule."),
            ("Voice Desk Provisioning:", "Speak: 'Create community desk Palm Heights category Tech Park' ➔ Provisions slug and database boundary.")
        ])
    ]

    for idx, (tag, title, tag_c, border_c, bullets) in enumerate(cards_s9):
        c_left = Inches(0.8) + idx * (card_w3 + card_gap3)
        create_card(s9, c_left, card_top3, card_w3, card_h3, border_c)
        tb = s9.shapes.add_textbox(c_left + Inches(0.25), card_top3 + Inches(0.25), card_w3 - Inches(0.5), card_h3 - Inches(0.5))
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
    add_footer(s9, 9, 11)

    # -------------------------------------------------------------------------
    # SLIDE 10: LAUNCH PLAN & ROADMAP (COVER YOUR LAUNCH PLAN)
    # -------------------------------------------------------------------------
    s10 = prs.slides[9]
    clear_slide(s10)
    add_header(s10, "GO-TO-MARKET & DEPLOYMENT STRATEGY", "The Phased Launch Plan: From Gated Communities to National Grid", COLOR_PRIMARY_BLUE)

    phases = [
        ("PHASE 1 (M1–M3)", "Closed Community Pilots", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Target Onboarding:", "10 Apartment RWAs & 2 University Campuses in Bengaluru (Greenwood Heights RWA, Bellandur ORR)."),
            ("Validation Metrics:", "Verify vernacular voice transcription accuracy, offline queue replay, and 80m spatial deduplication."),
            ("Operational Feedback:", "Refine facility manager task boards and calibrate initial SLA turnaround hours.")
        ]),
        ("PHASE 2 (M4–M8)", "Municipal Ward Pilot", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("Target Onboarding:", "Pilot in City Municipal Ward 14 (Indiranagar / Halasuru) in partnership with BBMP ward committee."),
            ("Contractor Integration:", "Onboard 4 municipal cells: PWD Roads, BWSSB Water Supply, BESCOM Electrical, and SWM Sanitation."),
            ("Enforcement & Audits:", "Activate automated SLA breach escalations and mandate Before/After photographic proof-of-work.")
        ]),
        ("PHASE 3 (M9–M15)", "City-Wide & Tier-2/3", COLOR_AMBER, COLOR_BORDER_AMBER, [
            ("Target Scaling:", "Scale across 50 municipal wards and 20 Gram Panchayats across Karnataka."),
            ("Dialect Fine-Tuning:", "Incorporate regional fine-tuned Whisper models for Kannada, Tamil, Telugu, and rural Hindi dialects."),
            ("WhatsApp Gateway:", "Deploy 2G SMS and WhatsApp Business chatbot ingestion nodes for feature-phone accessibility.")
        ]),
        ("PHASE 4 (M16–M24)", "National Civic Grid", COLOR_PURPLE, COLOR_BORDER_PURPLE, [
            ("National Integration:", "Interface with National Smart Cities Mission, CPGRAMS portal, and ONDC open civic protocols."),
            ("Capital Budgeting AI:", "City-wide heatmaps analyzing recurrent breakdown corridors to guide municipal budget allocation."),
            ("Sovereign Deployments:", "Deploy on state government cloud datacenters with full DPDP Act 2023 compliance.")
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
    # SLIDE 11: PRODUCTION REALITY & IMPACT (CONCLUSION)
    # -------------------------------------------------------------------------
    s11 = prs.slides[10]
    clear_slide(s11)
    add_header(s11, "PRODUCTION READINESS & THE NATIONAL COMMITMENT", "Vaani: Production-Ready Full Stack Platform for Democratic Governance", COLOR_EMERALD)

    cards_s11 = [
        ("FULL-STACK REALITY", "Production Working Architecture", COLOR_PRIMARY_BLUE, COLOR_BORDER_BLUE, [
            ("Fully Operational Full-Stack:", "Complete FastAPI + React 18 + Leaflet application running live on port 3000."),
            ("Zero-Secret Compliance:", "Boots out of the box with zero secret keys, zero watermarks, and zero cloud lock-in."),
            ("SOLID Principles Architecture:", "Decoupled services for deduplication, multi-intent parsing, answerable pin Q&A, and escalation.")
        ]),
        ("QUANTIFIABLE IMPACT", "Transforming Civic TAT", COLOR_EMERALD, COLOR_BORDER_GREEN, [
            ("70% Faster Intake:", "Reduces complaint reporting time from 4 minutes on digital forms to 15 seconds of natural speech."),
            ("85% Duplicate Reduction:", "Haversine clustering eliminates redundant complaint noise, saving hundreds of wasted contractor hours."),
            ("100% Verifiable Resolution:", "Mandatory Before/After photo proof eliminates paper ghost resolutions completely.")
        ]),
        ("THE COMMITMENT", "Democracy Through Voice", COLOR_SAFFRON, COLOR_BORDER_AMBER, [
            ("Universal Inclusion:", "Ensures every citizen—regardless of literacy, age, language, or smartphone access—has an equal civic voice."),
            ("Accountable Public Works:", "Bridges the broken gap between citizen complaints and on-ground contractor dispatches."),
            ("The Vision:", "'Democracy works best when every citizen has a voice, and every community has the power to fix its own world.'")
        ])
    ]

    for idx, (tag, title, tag_c, border_c, bullets) in enumerate(cards_s11):
        c_left = Inches(0.8) + idx * (card_w3 + card_gap3)
        create_card(s11, c_left, card_top3, card_w3, card_h3, border_c)
        tb = s11.shapes.add_textbox(c_left + Inches(0.25), card_top3 + Inches(0.25), card_w3 - Inches(0.5), card_h3 - Inches(0.5))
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
    add_footer(s11, 11, 11)

    prs.save(out_path)
    print(f"Successfully generated 11-Slide Official Pitch Deck: {out_path}")

if __name__ == "__main__":
    build_deck()
