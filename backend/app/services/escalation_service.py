from datetime import datetime
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from app.db.models import Grievance, RoutingRule

class EscalationService:
    """
    SOLID Principle: Single Responsibility Principle (SRP) & Dependency Inversion Principle (DIP).
    Monitors SLA performance, flags overdue community grievances, and advances tickets
    through the automatic escalation hierarchy to nodal authorities.
    """

    @classmethod
    def check_and_escalate_overdue_grievances(
        cls,
        db: Session,
        community_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        query = db.query(Grievance).filter(
            Grievance.status.in_(["Reported", "In Progress"])
        )
        if community_id is not None:
            query = query.filter(Grievance.community_id == community_id)

        open_grievances = query.all()
        now = datetime.utcnow()
        escalated_records: List[Dict[str, Any]] = []

        for g in open_grievances:
            created_at = g.created_at or now
            elapsed_hours = (now - created_at).total_seconds() / 3600.0

            # Match rule for SLA hours
            rule = db.query(RoutingRule).filter(
                RoutingRule.community_id == g.community_id,
                RoutingRule.category == g.category,
                RoutingRule.is_active == True
            ).first()

            sla_hours = rule.escalation_hours if rule else 24
            escalation_contact = (rule.escalation_contact if rule else None) or g.escalation_contact or "Municipal Nodal Officer"

            if elapsed_hours >= sla_hours:
                # Breached SLA! Advance status to Escalated
                prev_status = g.status
                g.status = "Escalated"
                escalation_note = f"[Auto-SLA Breach Escalation]: Exceeded {sla_hours}h SLA ({round(elapsed_hours, 1)}h elapsed). Re-routed to {escalation_contact}."
                if g.resolver_note:
                    g.resolver_note = f"{g.resolver_note} | {escalation_note}"
                else:
                    g.resolver_note = escalation_note

                escalated_records.append({
                    "grievance_id": g.id,
                    "category": g.category,
                    "previous_status": prev_status,
                    "new_status": "Escalated",
                    "elapsed_hours": round(elapsed_hours, 1),
                    "sla_limit_hours": sla_hours,
                    "escalated_to": escalation_contact,
                    "landmarks": g.landmarks
                })

        if escalated_records:
            db.commit()

        return escalated_records
