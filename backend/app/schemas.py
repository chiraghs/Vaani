from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class CommunityCreate(BaseModel):
    name: str
    category: str = "Apartment RWA"
    latitude: float = 12.9716
    longitude: float = 77.5946
    radius_meters: int = 2000

class CommunityResponse(CommunityCreate):
    id: int
    slug: str
    created_at: datetime
    class Config:
        from_attributes = True

class GrievanceCreate(BaseModel):
    community_id: int
    content: str
    spoken_language: Optional[str] = "Hinglish"
    category: Optional[str] = "General"
    urgency: Optional[str] = "Medium"
    landmarks: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    citizen_phone: Optional[str] = None

class GrievanceResponse(BaseModel):
    id: int
    community_id: int
    audio_url: Optional[str] = None
    spoken_language: str
    content: str
    translated_content: Optional[str] = None
    category: str
    urgency: str
    urgency_score: int
    landmarks: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    citizen_phone: Optional[str] = None
    before_image_url: Optional[str] = None
    after_image_url: Optional[str] = None
    resolver_note: Optional[str] = None
    status: str
    upvotes_count: int
    created_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class VoiceTranscriptionResponse(BaseModel):
    transcript: str
    translated_text: str
    detected_language: str
    category: str
    urgency: str
    landmarks: Optional[str]
    suggested_coords: Optional[List[float]]
    ai_status: str

class UpvoteRequest(BaseModel):
    spoken_note: Optional[str] = None

class ResolverUpdateRequest(BaseModel):
    status: str
    resolver_note: Optional[str] = None
    after_image_url: Optional[str] = None
