from datetime import datetime
from app.db.session import SessionLocal, engine, Base
from app.db.models import Community, Grievance, RoutingRule

def seed_default_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Community).count() > 0:
            # Check if routing rules are seeded
            if db.query(RoutingRule).count() == 0:
                c1 = db.query(Community).filter(Community.slug == "greenwood-rwa").first()
                if c1:
                    seed_routing_rules(db, c1.id)
            return

        # 1. Create Default Communities
        c1 = Community(
            slug="greenwood-rwa",
            name="Greenwood Heights RWA",
            category="Apartment RWA",
            latitude=12.9716,
            longitude=77.5946,
            radius_meters=1500
        )
        c2 = Community(
            slug="indiranagar-ward-14",
            name="Indiranagar Ward 14",
            category="City Ward",
            latitude=12.9784,
            longitude=77.6408,
            radius_meters=3000
        )
        c3 = Community(
            slug="iit-campus-zone",
            name="Green Valley University Campus",
            category="University Campus",
            latitude=12.9249,
            longitude=77.6780,
            radius_meters=2500
        )
        db.add_all([c1, c2, c3])
        db.commit()
        db.refresh(c1)
        db.refresh(c2)
        db.refresh(c3)

        # 2. Seed Routing Rules for Greenwood RWA
        seed_routing_rules(db, c1.id)

        # 3. Preload Realistic Grievances with Before/After proofs
        g1 = Grievance(
            community_id=c1.id,
            content="Tower B basement water main leak ho gaya hai, parking me pani bhar raha hai.",
            spoken_language="Hinglish",
            translated_content="[Translated]: Water main leak in Tower B basement, flooding parking area.",
            category="Water",
            urgency="Critical",
            urgency_score=90,
            landmarks="Tower B Basement Parking",
            latitude=12.9720,
            longitude=77.5950,
            assigned_resolver="Jal Seva Plumbing Team / Ramesh K",
            escalation_contact="RWA Estate Manager (+91 9988001122)",
            citizen_phone="9876543210",
            before_image_url="https://images.unsplash.com/photo-1542013936693-884638332954?auto=format&fit=crop&w=600&q=80",
            status="In Progress",
            upvotes_count=8
        )

        g2 = Grievance(
            community_id=c1.id,
            content="Gate number 2 ke paas street light connection spark ho raha hai raat me.",
            spoken_language="Hinglish",
            translated_content="[Translated]: Streetlight connection near Gate 2 is sparking at night.",
            category="Electrical",
            urgency="High",
            urgency_score=80,
            landmarks="Near Gate Number 2 Security Post",
            latitude=12.9712,
            longitude=77.5941,
            assigned_resolver="Power Grid / Wireman Suresh",
            escalation_contact="Chief Electrical Inspector",
            citizen_phone="9811223344",
            before_image_url="https://images.unsplash.com/photo-1509391365360-2e959784a276?auto=format&fit=crop&w=600&q=80",
            after_image_url="https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?auto=format&fit=crop&w=600&q=80",
            resolver_note="Electrician replaced damaged insulation sleeve and tested load. Safe now.",
            status="Resolved",
            upvotes_count=14,
            resolved_at=datetime.utcnow()
        )

        g3 = Grievance(
            community_id=c2.id,
            content="Main 100ft road pe bada pothole ban gaya hai, barish me dikh nahi raha.",
            spoken_language="Hinglish",
            translated_content="[Translated]: Dangerous large pothole formed on main 100ft road, hidden in rain.",
            category="Roads",
            urgency="Critical",
            urgency_score=95,
            landmarks="Opposite Metro Pillar 42",
            latitude=12.9790,
            longitude=77.6415,
            assigned_resolver="PWD Roads Division / Contractor Verma",
            escalation_contact="Ward 14 Councillor Desk",
            citizen_phone="9988776655",
            before_image_url="https://images.unsplash.com/photo-1515162816999-a0c47dc192f7?auto=format&fit=crop&w=600&q=80",
            status="Reported",
            upvotes_count=21
        )

        g4 = Grievance(
            community_id=c2.id,
            content="Community dustbins overflowing since 3 days near vegetable market corner.",
            spoken_language="English",
            translated_content="Community dustbins overflowing since 3 days near vegetable market corner.",
            category="Sanitation",
            urgency="Medium",
            urgency_score=60,
            landmarks="Market Corner Junction",
            latitude=12.9778,
            longitude=77.6395,
            assigned_resolver="Solid Waste Health Inspector",
            escalation_contact="Zonal Commissioner",
            citizen_phone="9744332211",
            before_image_url="https://images.unsplash.com/photo-1605600659908-0ef719419d41?auto=format&fit=crop&w=600&q=80",
            status="In Progress",
            upvotes_count=5
        )

        db.add_all([g1, g2, g3, g4])
        db.commit()
        print("[Vaani Seed] Successfully initialized demo communities, routing rules & grievances.")
    except Exception as e:
        print(f"[Vaani Seed] Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

def seed_routing_rules(db, community_id: int):
    rules = [
        RoutingRule(
            community_id=community_id,
            category="Water",
            assigned_resolver="Jal Seva / Plumber Ramesh",
            resolver_role="Plumbing Technician",
            resolver_phone="+91 9845012345",
            escalation_contact="RWA Estate Manager / Ward Water Engineer",
            escalation_hours=12,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Electrical",
            assigned_resolver="Power Grid / Wireman Suresh",
            resolver_role="Electrician",
            resolver_phone="+91 9845054321",
            escalation_contact="Chief Electrical Officer",
            escalation_hours=8,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Sanitation",
            assigned_resolver="CleanCare Sanitation / Supervisor Mohan",
            resolver_role="Waste Management Supervisor",
            resolver_phone="+91 9811002233",
            escalation_contact="Health Inspector / RWA Secretary",
            escalation_hours=24,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Roads",
            assigned_resolver="Infrastructure Civil Crew / Contractor Verma",
            resolver_role="Civil Works Contractor",
            resolver_phone="+91 9822334455",
            escalation_contact="Ward Road Safety Committee",
            escalation_hours=48,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Safety",
            assigned_resolver="Community Security Desk / Inspector Khan",
            resolver_role="Security Chief",
            resolver_phone="+91 9900112233",
            escalation_contact="Local Police Station / RWA President",
            escalation_hours=4,
            is_active=True
        ),
    ]
    db.add_all(rules)
    db.commit()
