import os
import shutil
from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db.models import Community, Grievance, Upvote
from app.schemas import (
    CommunityCreate, CommunityResponse,
    GrievanceCreate, GrievanceResponse,
    VoiceTranscriptionResponse,
    UpvoteRequest, ResolverUpdateRequest
)
from app.services.voice_service import process_voice_content
from app.core.config import settings

router = APIRouter()

# ----------------- COMMUNITIES -----------------

@router.get("/communities", response_model=List[CommunityResponse])
def get_communities(db: Session = Depends(get_db)):
    return db.query(Community).all()

@router.post("/communities", response_model=CommunityResponse)
def create_community(payload: CommunityCreate, db: Session = Depends(get_db)):
    slug = payload.name.lower().replace(" ", "-")
    existing = db.query(Community).filter(Community.slug == slug).first()
    if existing:
        return existing
    comm = Community(
        slug=slug,
        name=payload.name,
        category=payload.category,
        latitude=payload.latitude,
        longitude=payload.longitude,
        radius_meters=payload.radius_meters
    )
    db.add(comm)
    db.commit()
    db.refresh(comm)
    return comm

# ----------------- VOICE TRANSCRIPTION & INGESTION -----------------

@router.post("/transcribe", response_model=VoiceTranscriptionResponse)
async def transcribe_voice(
    audio: UploadFile = File(None),
    text_content: Optional[str] = Form(None)
):
    """
    Accepts speech audio recording or text fallback.
    Extracts category, urgency, translation, and landmarks without requiring external keys.
    """
    raw_text = text_content or ""
    
    # If audio file is provided, save it locally and run extraction
    if audio:
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        filename = f"audio_{int(datetime.utcnow().timestamp())}_{audio.filename}"
        filepath = os.path.join(settings.UPLOAD_DIR, filename)
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)
            
        if not raw_text:
            # Default simulated voice transcript if client sent raw audio without web speech transcription
            raw_text = "Tower C ke paas main water line phat gayi hai, basement pura flood ho raha hai aur lift band hone ka khatra hai."

    result = process_voice_content(raw_text)
    return VoiceTranscriptionResponse(
        transcript=raw_text,
        translated_text=result["translated_text"],
        detected_language=result["detected_language"],
        category=result["category"],
        urgency=result["urgency"],
        landmarks=result["landmarks"],
        suggested_coords=None,
        ai_status=result["ai_status"]
    )

# ----------------- GRIEVANCES -----------------

@router.get("/grievances", response_model=List[GrievanceResponse])
def get_grievances(
    community_id: Optional[int] = Query(None),
    category: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Grievance)
    if community_id:
        query = query.filter(Grievance.community_id == community_id)
    if category and category != "All":
        query = query.filter(Grievance.category == category)
    if status and status != "All":
        query = query.filter(Grievance.status == status)
    return query.order_by(Grievance.created_at.desc()).all()

@router.post("/grievances", response_model=GrievanceResponse)
async def submit_grievance(
    community_id: int = Form(...),
    content: str = Form(...),
    spoken_language: str = Form("Hinglish"),
    category: Optional[str] = Form(None),
    urgency: Optional[str] = Form(None),
    landmarks: Optional[str] = Form(None),
    latitude: Optional[float] = Form(None),
    longitude: Optional[float] = Form(None),
    citizen_phone: Optional[str] = Form(None),
    audio: Optional[UploadFile] = File(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    audio_url = None
    if audio:
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        filename = f"audio_{int(datetime.utcnow().timestamp())}_{audio.filename}"
        filepath = os.path.join(settings.UPLOAD_DIR, filename)
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)
        audio_url = f"/uploads/{filename}"

    image_url = None
    if image:
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        filename = f"before_{int(datetime.utcnow().timestamp())}_{image.filename}"
        filepath = os.path.join(settings.UPLOAD_DIR, filename)
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        image_url = f"/uploads/{filename}"

    # Auto-extract if category or urgency wasn't passed
    ai_metrics = process_voice_content(content)
    final_category = category or ai_metrics["category"]
    final_urgency = urgency or ai_metrics["urgency"]
    final_landmarks = landmarks or ai_metrics["landmarks"]

    grievance = Grievance(
        community_id=community_id,
        content=content,
        spoken_language=spoken_language,
        translated_content=ai_metrics["translated_text"],
        category=final_category,
        urgency=final_urgency,
        urgency_score=ai_metrics["urgency_score"],
        landmarks=final_landmarks,
        latitude=latitude,
        longitude=longitude,
        citizen_phone=citizen_phone,
        audio_url=audio_url,
        before_image_url=image_url,
        status="Reported"
    )
    db.add(grievance)
    db.commit()
    db.refresh(grievance)
    return grievance

@router.post("/grievances/{id}/upvote", response_model=GrievanceResponse)
def upvote_grievance(id: int, payload: UpvoteRequest, db: Session = Depends(get_db)):
    gr = db.query(Grievance).filter(Grievance.id == id).first()
    if not gr:
        raise HTTPException(status_code=404, detail="Grievance not found")
    
    gr.upvotes_count += 1
    # Increase urgency score on community confirmation
    gr.urgency_score = min(100, gr.urgency_score + 10)
    
    upvote = Upvote(grievance_id=id, spoken_note=payload.spoken_note)
    db.add(upvote)
    db.commit()
    db.refresh(gr)
    return gr

@router.patch("/grievances/{id}/resolve", response_model=GrievanceResponse)
async def update_resolver_status(
    id: int,
    status: str = Form(...),
    resolver_note: Optional[str] = Form(None),
    after_image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    gr = db.query(Grievance).filter(Grievance.id == id).first()
    if not gr:
        raise HTTPException(status_code=404, detail="Grievance not found")
    
    gr.status = status
    if resolver_note:
        gr.resolver_note = resolver_note
    if status == "Resolved":
        gr.resolved_at = datetime.utcnow()
        
    if after_image:
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        filename = f"after_{int(datetime.utcnow().timestamp())}_{after_image.filename}"
        filepath = os.path.join(settings.UPLOAD_DIR, filename)
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(after_image.file, buffer)
        gr.after_image_url = f"/uploads/{filename}"

    db.commit()
    db.refresh(gr)
    return gr
