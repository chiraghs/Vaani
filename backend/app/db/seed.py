from datetime import datetime
from app.db.session import SessionLocal, engine, Base
from app.db.models import Community, Grievance, RoutingRule

def seed_default_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Community).count() > 0:
            c1 = db.query(Community).filter(Community.slug == "city-ward-14").first()
            if c1 and db.query(RoutingRule).filter(RoutingRule.community_id == c1.id).count() == 0:
                seed_routing_rules(db, c1.id)
            return

        # 1. Create Default Communities with Public Infrastructure / Municipal Ward as Prime
        c1 = Community(
            slug="city-ward-14",
            name="City Municipal Ward 14 (Public Infrastructure)",
            category="City Municipal Ward",
            latitude=12.9784,
            longitude=77.6408,
            radius_meters=3500
        )
        c2 = Community(
            slug="greenwood-rwa",
            name="Greenwood Heights RWA",
            category="Apartment RWA",
            latitude=12.9716,
            longitude=77.5946,
            radius_meters=1500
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

        # 2. Seed Routing Rules for City Municipal Ward 14
        seed_routing_rules(db, c1.id)

        # 3. Preload Realistic Civic Grievances (Roads, Waste, Water, Streetlights, Footpath, Dogs)
        g1 = Grievance(
            community_id=c1.id,
            content="Deep dangerous pothole on 100 Feet Road junction, two-wheelers slipping and heavy traffic congestion.",
            spoken_language="English",
            translated_content="Verified civic report: Critical road asphalt damage and pothole hazard near Metro Pillar 42.",
            category="Roads",
            urgency="Critical",
            urgency_score=95,
            landmarks="100 Feet Road Metro Pillar 42",
            latitude=12.9790,
            longitude=77.6415,
            assigned_resolver="PWD Road Infrastructure Division / Contractor Verma",
            escalation_contact="Assistant Executive Engineer (AEE) PWD (+91 9822334455)",
            citizen_phone="9988776655",
            before_image_url="https://images.unsplash.com/photo-1515162816999-a0c47dc192f7?auto=format&fit=crop&w=600&q=80",
            status="Reported",
            upvotes_count=24
        )

        g2 = Grievance(
            community_id=c1.id,
            content="All streetlights on Ring Road bus stop and underpass are non-functional, pitch darkness and severe safety hazard.",
            spoken_language="English",
            translated_content="Verified civic report: Electrical luminaire outage across bus stop and underpass corridor.",
            category="Streetlights",
            urgency="High",
            urgency_score=85,
            landmarks="Ring Road Bus Stop Pole #18",
            latitude=12.9772,
            longitude=77.6385,
            assigned_resolver="City Electrical Inspectorate / Wireman Suresh",
            escalation_contact="Executive Engineer Electrical (+91 9845054321)",
            citizen_phone="9811223344",
            before_image_url="https://images.unsplash.com/photo-1509391365360-2e959784a276?auto=format&fit=crop&w=600&q=80",
            after_image_url="https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?auto=format&fit=crop&w=600&q=80",
            resolver_note="Replaced 6 burnt LED luminaires, restored junction box feeder, and confirmed illumination levels.",
            status="Resolved",
            upvotes_count=18,
            resolved_at=datetime.utcnow()
        )

        g3 = Grievance(
            community_id=c1.id,
            content="Municipal waste dump overflowing for 4 consecutive days near vegetable market corner, foul smell and rotting debris.",
            spoken_language="English",
            translated_content="Verified civic report: Uncollected solid waste accumulation blocking pedestrian access.",
            category="Waste",
            urgency="High",
            urgency_score=80,
            landmarks="Market Corner Junction",
            latitude=12.9778,
            longitude=77.6395,
            assigned_resolver="Solid Waste Management (SWM) / Health Inspector Mohan",
            escalation_contact="Chief Health Officer (CHO) Municipal Corp (+91 9811002233)",
            citizen_phone="9744332211",
            before_image_url="https://images.unsplash.com/photo-1605600659908-0ef719419d41?auto=format&fit=crop&w=600&q=80",
            status="In Progress",
            upvotes_count=11
        )

        g4 = Grievance(
            community_id=c1.id,
            content="Major underground drinking water pipeline ruptured, flooding 5th Main Road and disrupting residential water supply.",
            spoken_language="English",
            translated_content="Verified civic report: High-pressure potable water main leak requiring emergency valve shutoff.",
            category="Water",
            urgency="Critical",
            urgency_score=92,
            landmarks="5th Main Road Pipeline Valve",
            latitude=12.9798,
            longitude=77.6425,
            assigned_resolver="Municipal Water Supply & Sewerage Board / Engineer Ramesh",
            escalation_contact="Executive Engineer Water Supply (+91 9845012345)",
            citizen_phone="9876543210",
            before_image_url="https://images.unsplash.com/photo-1542013936693-884638332954?auto=format&fit=crop&w=600&q=80",
            status="In Progress",
            upvotes_count=15
        )

        g5 = Grievance(
            community_id=c1.id,
            content="Pedestrian footpath completely broken opposite Government Model School, forcing children into heavy oncoming traffic.",
            spoken_language="English",
            translated_content="Verified civic report: Damaged pedestrian sidewalk infrastructure creating high safety risk.",
            category="Footpath",
            urgency="High",
            urgency_score=78,
            landmarks="Opposite Govt Model School",
            latitude=12.9765,
            longitude=77.6432,
            assigned_resolver="Pedestrian Infrastructure Cell / Contractor Sharma",
            escalation_contact="Ward Infrastructure Committee (+91 9833445566)",
            citizen_phone="9988112233",
            before_image_url="https://images.unsplash.com/photo-1578991624414-276ef23a534f?auto=format&fit=crop&w=600&q=80",
            status="Reported",
            upvotes_count=19
        )

        g6 = Grievance(
            community_id=c1.id,
            content="Aggressive pack of 8-10 stray dogs near Metro Station Gate 2 and public park, chasing commuters and delivery riders.",
            spoken_language="English",
            translated_content="Verified civic report: High density animal control incident near mass transit entrance.",
            category="Stray Animals",
            urgency="High",
            urgency_score=88,
            landmarks="Metro Station Gate 2 Park Exit",
            latitude=12.9810,
            longitude=77.6380,
            assigned_resolver="Municipal Animal Control & Rabies Squad / Dr. Khan",
            escalation_contact="Chief Veterinary Officer (+91 9900112233)",
            citizen_phone="9911223344",
            before_image_url="https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=600&q=80",
            status="In Progress",
            upvotes_count=32
        )

        db.add_all([g1, g2, g3, g4, g5, g6])
        db.commit()
        print("[Vaani Seed] Successfully initialized Public Infrastructure & Civic Services demo data.")
    except Exception as e:
        print(f"[Vaani Seed] Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

def seed_routing_rules(db, community_id: int):
    rules = [
        RoutingRule(
            community_id=community_id,
            category="Roads",
            assigned_resolver="PWD Road Infrastructure Division / Contractor Verma",
            resolver_role="Civil Highway Contractor",
            resolver_phone="+91 9822334455",
            escalation_contact="Assistant Executive Engineer (AEE) PWD",
            escalation_hours=24,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Waste",
            assigned_resolver="Solid Waste Management (SWM) / Health Inspector Mohan",
            resolver_role="Waste Management Supervisor",
            resolver_phone="+91 9811002233",
            escalation_contact="Chief Health Officer (CHO) Municipal Corp",
            escalation_hours=12,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Water",
            assigned_resolver="Municipal Water Supply & Sewerage Board / Engineer Ramesh",
            resolver_role="Water Works Engineer",
            resolver_phone="+91 9845012345",
            escalation_contact="Executive Engineer (Water Supply)",
            escalation_hours=8,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Streetlights",
            assigned_resolver="City Electrical Inspectorate / Wireman Suresh",
            resolver_role="Municipal Electrician",
            resolver_phone="+91 9845054321",
            escalation_contact="Executive Engineer Electrical / Ward Nodal",
            escalation_hours=12,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Footpath",
            assigned_resolver="Pedestrian Infrastructure Cell / Contractor Sharma",
            resolver_role="Sidewalk & Pavement Engineer",
            resolver_phone="+91 9833445566",
            escalation_contact="Ward Infrastructure Safety Committee",
            escalation_hours=24,
            is_active=True
        ),
        RoutingRule(
            community_id=community_id,
            category="Stray Animals",
            assigned_resolver="Municipal Animal Control & Rabies Squad / Dr. Khan",
            resolver_role="Veterinary Field Officer",
            resolver_phone="+91 9900112233",
            escalation_contact="Chief Veterinary Officer BBMP",
            escalation_hours=6,
            is_active=True
        ),
    ]
    db.add_all(rules)
    db.commit()

if __name__ == "__main__":
    seed_default_data()
    print("Database seeded successfully with clean English civic grievances!")
