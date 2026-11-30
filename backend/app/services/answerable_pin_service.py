from datetime import datetime
from typing import Dict, Any, Optional
from app.db.models import Grievance, RoutingRule

class AnswerablePinService:
    """
    SOLID Principle: Single Responsibility Principle (SRP).
    Transforms passive Leaflet map pins into conversational nodes that answer citizen
    questions regarding SLA, assigned resolvers, progress, and escalation paths in real-time.
    """

    @classmethod
    def answer_inquiry(
        cls,
        grievance: Grievance,
        routing_rule: Optional[RoutingRule],
        question: str
    ) -> Dict[str, Any]:
        q_lower = (question or "").lower()

        # Compute SLA timing
        now = datetime.utcnow()
        created_at = grievance.created_at or now
        elapsed_hours = max(0, (now - created_at).total_seconds() / 3600.0)
        sla_hours = routing_rule.escalation_hours if routing_rule else 24
        remaining_hours = max(0, sla_hours - elapsed_hours)

        resolver = grievance.assigned_resolver or "Assigned Municipal Cell"
        escalation = grievance.escalation_contact or "Ward Secretariat"
        status = grievance.status or "Reported"
        category = grievance.category or "Public Infrastructure"

        # 1. Who is assigned? / Resolver inquiry
        if any(w in q_lower for w in ["who", "assign", "resolver", "technician", "officer", "responsible", "kaun"]):
            ans_en = f"Assigned on-ground team: {resolver}. If unaddressed, escalation officer is {escalation}."
            ans_hi = ans_en

        # 2. Timeline / When will this be fixed?
        elif any(w in q_lower for w in ["when", "time", "sla", "delay", "hours", "expect", "complete", "solved", "fixed", "kab"]):
            if status == "Resolved":
                ans_en = f"This issue was resolved on {grievance.resolved_at.strftime('%d %b %H:%M') if grievance.resolved_at else 'recently'}. Verified resolution note: {grievance.resolver_note or 'Work completed by assigned team'}."
            elif status == "Escalated":
                ans_en = f"This ticket breached the {sla_hours}-hour SLA window and has been automatically escalated to {escalation}. High-priority dispatch is in motion."
            elif status == "In Progress":
                ans_en = f"Work is actively in progress by {resolver}. Estimated completion within {round(remaining_hours, 1)} hours under the {sla_hours}-hour SLA."
            else:
                ans_en = f"Reported {round(elapsed_hours, 1)}h ago. Maximum SLA turnaround is {sla_hours} hours ({round(remaining_hours, 1)}h remaining before escalation)."
            ans_hi = ans_en

        # 3. Status / What is happening?
        elif any(w in q_lower for w in ["status", "progress", "update", "started", "happening"]):
            if status == "Resolved":
                ans_en = f"Status is RESOLVED. Verified After-proof photo uploaded. Resolver notes: '{grievance.resolver_note or 'Inspected and verified'}'."
            elif status == "In Progress":
                ans_en = f"Status is IN PROGRESS. Assigned to {resolver}. Work team is active at {grievance.landmarks or 'the site'}."
            elif status == "Escalated":
                ans_en = f"Status is ESCALATED due to SLA breach. Assigned nodal authority: {escalation}."
            else:
                ans_en = f"Status is REPORTED ({grievance.upvotes_count} community confirmations). Awaiting field dispatch by {resolver}."
            ans_hi = ans_en

        # 4. General query fallback
        else:
            ans_en = f"Ticket #{grievance.id} ({category}): Status is '{status}', assigned to {resolver}. Community confirmations: {grievance.upvotes_count}. Escalation window: {sla_hours}h."
            ans_hi = ans_en

        return {
            "grievance_id": grievance.id,
            "status": status,
            "category": category,
            "assigned_resolver": resolver,
            "escalation_contact": escalation,
            "sla_hours": sla_hours,
            "elapsed_hours": round(elapsed_hours, 1),
            "remaining_hours": round(remaining_hours, 1),
            "answer_en": ans_en,
            "answer_hi": ans_hi,
            "voice_synthesis_text": ans_en
        }
