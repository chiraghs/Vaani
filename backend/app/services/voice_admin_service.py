import re
from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from app.db.models import Community, RoutingRule, Grievance
from app.services.escalation_service import EscalationService

class VoiceAdminService:
    """
    SOLID Principle: Single Responsibility Principle (SRP).
    Empowers non-technical community administrators to provision desks,
    configure category routing rules, and execute operational workflows via natural spoken commands.
    """

    @classmethod
    def execute_spoken_command(cls, db: Session, command_text: str) -> Dict[str, Any]:
        text = (command_text or "").strip()
        lower = text.lower()

        # 1. Action: Escalate / Show Overdue Issues
        if any(w in lower for w in ["overdue", "escalate", "breach", "pending sla", "sla breach"]):
            escalated_tickets = EscalationService.check_and_escalate_overdue_grievances(db)
            return {
                "action": "ESCALATE_OVERDUE",
                "success": True,
                "message": f"Evaluated SLAs across all communities. {len(escalated_tickets)} ticket(s) updated to Escalated status.",
                "details": escalated_tickets
            }

        # 2. Action: Create Community Desk
        # e.g., "Create community desk Palm Heights category Apartment RWA" or "Naya community desk banao Lotus Valley"
        if any(w in lower for w in ["naya community", "create community", "new community", "banao community", "desk banao"]):
            # Extract name
            name = "New Community Desk"
            name_match = re.search(r"(?:community|desk|banao)\s+([A-Za-z0-9\s]+?)(?:\s+category|\s+ward|\s+rwa|$)", text, re.IGNORECASE)
            if name_match:
                extracted_name = name_match.group(1).replace("banao", "").replace("desk", "").strip()
                if extracted_name:
                    name = extracted_name.title()

            category = "Apartment RWA"
            if "campus" in lower or "university" in lower or "college" in lower:
                category = "University Campus"
            elif "ward" in lower or "municipal" in lower:
                category = "City Municipal Ward"
            elif "tech park" in lower or "sez" in lower:
                category = "Tech Park"
            elif "panchayat" in lower or "village" in lower:
                category = "Gram Panchayat"

            slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:45]
            # Verify uniqueness
            counter = 1
            base_slug = slug
            while db.query(Community).filter(Community.slug == slug).first():
                slug = f"{base_slug}-{counter}"
                counter += 1

            new_comm = Community(
                name=name,
                slug=slug,
                category=category,
                latitude=12.9716,
                longitude=77.5946,
                radius_meters=2000
            )
            db.add(new_comm)
            db.commit()
            db.refresh(new_comm)

            return {
                "action": "CREATE_COMMUNITY",
                "success": True,
                "message": f"Successfully launched Community Desk '{name}' ({category}) with slug '{slug}'.",
                "community": {
                    "id": new_comm.id,
                    "name": new_comm.name,
                    "category": new_comm.category,
                    "slug": new_comm.slug
                }
            }

        # 3. Action: Configure Routing Rule
        # e.g., "Route Water to Engineer Ramesh with 6 hours SLA" or "Assign Roads tickets to Contractor Verma"
        categories = ["Roads", "Waste", "Water", "Streetlights", "Footpath", "Stray Animals", "Safety"]
        target_category = None
        for cat in categories:
            if cat.lower() in lower or (cat == "Waste" and any(k in lower for k in ["kachra", "sanitation"])) or (cat == "Water" and "paani" in lower):
                target_category = cat
                break

        if target_category and any(w in lower for w in ["bhejo", "assign", "route", "resolver", "rule"]):
            # Extract resolver name
            resolver = "Assigned Field Officer"
            res_match = re.search(r"(?:to|resolver|technician)\s+([A-Za-z0-9\s]+?)(?:\s+with|\s+ko|\s+having|\s+sla|$)", text, re.IGNORECASE)
            if not res_match:
                res_match = re.search(r"(?:tickets|issues)?\s*([A-Za-z0-9\s]+?)\s+ko\s+(?:bhejo|assign|route)", text, re.IGNORECASE)

            if res_match:
                raw_extracted = res_match.group(1).replace("bhejo", "").replace("assign", "").replace("tickets", "").replace("issues", "").strip()
                extracted_res = re.sub(r'^(?:water|roads|waste|streetlights|footpath|safety|stray animals)\s*', '', raw_extracted, flags=re.IGNORECASE).strip()
                if extracted_res:
                    resolver = extracted_res.title()

            # Extract SLA
            sla = 12
            sla_match = re.search(r"(\d+)\s*(?:ghante|hour|hours|hr|hrs)", lower)
            if sla_match:
                sla = int(sla_match.group(1))

            # Pick default community (first community or active)
            comm = db.query(Community).first()
            if not comm:
                return {"action": "ROUTING_RULE", "success": False, "message": "No community exists to attach routing rule."}

            rule = db.query(RoutingRule).filter(
                RoutingRule.community_id == comm.id,
                RoutingRule.category == target_category
            ).first()

            if rule:
                rule.assigned_resolver = resolver
                rule.escalation_hours = sla
            else:
                rule = RoutingRule(
                    community_id=comm.id,
                    category=target_category,
                    assigned_resolver=resolver,
                    escalation_hours=sla,
                    is_active=True
                )
                db.add(rule)

            db.commit()
            return {
                "action": "CONFIGURE_ROUTING",
                "success": True,
                "message": f"Configured {target_category} routing: Assigned to '{resolver}' with an SLA window of {sla} hours.",
                "rule": {
                    "category": target_category,
                    "assigned_resolver": resolver,
                    "sla_hours": sla
                }
            }

        # Fallback explanation
        return {
            "action": "UNKNOWN_VOICE_COMMAND",
            "success": False,
            "message": f"Could not interpret admin command: '{text}'. Supported voice commands include: 'Create community desk <Name>', 'Route <Category> to <Resolver> with <N> hours SLA', or 'Escalate overdue tickets'."
        }
