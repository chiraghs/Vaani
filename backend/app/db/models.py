from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base

class Community(Base):
    __tablename__ = "communities"

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String(50), unique=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50), default="Apartment RWA") # Apartment RWA, University Campus, Gram Panchayat, City Ward, Tech Park
    latitude = Column(Float, nullable=False, default=12.9716)
    longitude = Column(Float, nullable=False, default=77.5946)
    radius_meters = Column(Integer, default=2000)
    created_at = Column(DateTime, default=datetime.utcnow)

    grievances = relationship("Grievance", back_populates="community", cascade="all, delete-orphan")


class Grievance(Base):
    __tablename__ = "grievances"

    id = Column(Integer, primary_key=True, index=True)
    community_id = Column(Integer, ForeignKey("communities.id"), nullable=False)
    
    # Spoken audio & content
    audio_url = Column(String(255), nullable=True)
    spoken_language = Column(String(50), default="Hinglish")
    content = Column(Text, nullable=False)
    translated_content = Column(Text, nullable=True)
    
    # Categorization & AI metrics
    category = Column(String(50), default="General") # Water, Electrical, Sanitation, Roads, Safety, Infrastructure
    urgency = Column(String(20), default="Medium") # Low, Medium, High, Critical
    urgency_score = Column(Integer, default=50) # 0 to 100
    landmarks = Column(String(200), nullable=True)
    
    # Location
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    
    # User & Proofs
    citizen_phone = Column(String(20), nullable=True)
    before_image_url = Column(String(255), nullable=True)
    after_image_url = Column(String(255), nullable=True)
    resolver_note = Column(Text, nullable=True)
    
    # Lifecycle Status
    status = Column(String(30), default="Reported") # Reported, In Progress, Resolved, Escalated
    upvotes_count = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)

    community = relationship("Community", back_populates="grievances")
    upvotes = relationship("Upvote", back_populates="grievance", cascade="all, delete-orphan")


class Upvote(Base):
    __tablename__ = "upvotes"

    id = Column(Integer, primary_key=True, index=True)
    grievance_id = Column(Integer, ForeignKey("grievances.id"), nullable=False)
    spoken_note = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    grievance = relationship("Grievance", back_populates="upvotes")
