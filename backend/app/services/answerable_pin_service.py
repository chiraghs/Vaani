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

        # 1. Who is assigned? / Resolver inquiry (Checked first to avoid 'solve' in 'resolver')
        if any(w in q_lower for w in ["kaun", "who", "assign", "resolver", "technician", "officer", "kisko", "responsible"]):
            ans_en = f"Assigned on-ground team: {resolver}. If unaddressed, escalation officer is {escalation}."
            ans_hi = f"Niyukt resolver: {resolver}. Zarurat padne par escalation contact: {escalation}."

        # 2. Timeline / When will this be fixed?
        elif any(w in q_lower for w in ["kab", "when", "time", "sla", "delay", "ghante", "hours", "expect", "complete", "solved", "solution"]):
            ans_hi = f"Niyukt resolver: {resolver}. Zarurat padne par escalation contact: {escalation}."

        # 3. Status / What is happening?
        elif any(w in q_lower for w in ["status", "halat", "kya chal raha", "progress", "update", "shuru", "started"]):
            if status == "Resolved":
                ans_en = f"Status is RESOLVED. After-proof photo uploaded. Resolver notes: '{grievance.resolver_note or 'Inspected and verified'}'."
                ans_hi = f"Status: HAL HO GAYA (Resolved). Before/After photo verify ho chuki hai."
            elif status == "In Progress":
                ans_en = f"Status is IN PROGRESS. Assigned to {resolver}. Work team is active at the landmark: {grievance.landmarks or 'Ward site'}."
                ans_hi = f"Status: KAAM CHALU HAI (In Progress). {resolver} sthal par kaam kar rahe hain."
            elif status == "Escalated":
                ans_en = f"Status is ESCALATED due to SLA breach. Assigned authority: {escalation}."
                ans_hi = f"Status: ESCALATED. SLA samay seema paar hone par uchh adhikari ko bhej diya gaya hai."
            else:
                ans_en = f"Status is REPORTED ({grievance.upvotes_count} community confirmations). Awaiting field dispatch by {resolver}."
                ans_hi = f"Status: REPORTED ({grievance.upvotes_count} logo ne confirm kiya). Jaldi hi team dispatch hogi."

        # 4. General query fallback
        else:
            ans_en = f"Ticket #{grievance.id} ({category}): Status is '{status}', assigned to {resolver}. Community confirmations: {grievance.upvotes_count}. Escalation window: {sla_hours}h."
            ans_hi = f"Ticket #{grievance.id} ({category}): Status '{status}' hai, {resolver} ko saunpa gaya hai. {grievance.upvotes_count} community upvotes hain."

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
