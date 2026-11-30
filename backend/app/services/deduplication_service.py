import math
from typing import Optional, Tuple, List, Dict, Any
from sqlalchemy.orm import Session
from app.db.models import Grievance, Upvote

class DeduplicationService:
    """
    SOLID Principle: Single Responsibility Principle (SRP).
    Responsible solely for calculating spatial distance and semantic similarity
    to cluster duplicate reports and auto-attach them as voice upvotes.
    """

    DEFAULT_RADIUS_METERS: float = 80.0  # Proximity window for duplicate detection

    @staticmethod
    def haversine_distance_meters(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Computes great-circle distance between two GPS coordinates in meters."""
        R = 6371000.0  # Earth radius in meters
        phi1 = math.radians(lat1)
        phi2 = math.radians(lat2)
        delta_phi = math.radians(lat2 - lat1)
        delta_lambda = math.radians(lon2 - lon1)

        a = math.sin(delta_phi / 2.0) ** 2 + \
            math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2.0) ** 2
        c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
        return R * c

    @classmethod
    def find_duplicate_master(
        cls,
        db: Session,
        community_id: int,
        category: str,
        lat: Optional[float],
        lon: Optional[float],
        radius_meters: float = DEFAULT_RADIUS_METERS
    ) -> Optional[Tuple[Grievance, float]]:
        """
        Finds an existing active (Reported / In Progress) grievance of the same category
        within the geographic radius.
        Returns (master_grievance, distance_in_meters) if found, else None.
        """
        if lat is None or lon is None:
            return None

        # Fetch active open tickets in the same community and category
        candidates = db.query(Grievance).filter(
            Grievance.community_id == community_id,
            Grievance.category == category,
            Grievance.status.in_(["Reported", "In Progress", "Escalated"])
        ).all()

        closest_candidate: Optional[Grievance] = None
        min_distance = float("inf")

        for c in candidates:
            if c.latitude is not None and c.longitude is not None:
                dist = cls.haversine_distance_meters(lat, lon, c.latitude, c.longitude)
                if dist <= radius_meters and dist < min_distance:
                    min_distance = dist
                    closest_candidate = c

        if closest_candidate:
            return closest_candidate, round(min_distance, 1)

        return None

    @classmethod
    def attach_as_duplicate_witness(
        cls,
        db: Session,
        master: Grievance,
        witness_content: str,
        witness_phone: Optional[str] = None,
        distance_meters: float = 0.0
    ) -> Dict[str, Any]:
        """
        Attaches the new report as an automated witness/upvote to the master ticket,
        increasing community urgency and upvote count without creating a redundant pin.
        """
        master.upvotes_count = (master.upvotes_count or 1) + 1
        # Increase urgency score with community confirmations, capped at 100
        master.urgency_score = min(100, (master.urgency_score or 50) + 5)
        
        # Log witness in upvotes relation
        witness_note = f"[Auto-Deduplicated Witness ({distance_meters}m away)]: {witness_content}"
        upvote = Upvote(grievance_id=master.id, spoken_note=witness_note)
        db.add(upvote)
        db.commit()
        db.refresh(master)

        return {
            "is_duplicate": True,
            "master_id": master.id,
            "master_category": master.category,
            "distance_meters": distance_meters,
            "updated_upvotes": master.upvotes_count,
            "updated_urgency_score": master.urgency_score,
            "message": f"Automatically merged into existing Ticket #{master.id} located {distance_meters}m away. Community urgency boosted to {master.urgency_score}."
        }
