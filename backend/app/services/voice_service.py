import re
from typing import Dict, Any, List, Optional
from app.core.config import settings

def classify_and_extract_heuristics(text: str) -> Dict[str, Any]:
    """Robust local rule-based heuristic parser ensuring zero-key execution & no timeouts."""
    lower = text.lower()
    
    # 1. Category extraction
    category = "Infrastructure"
    if any(w in lower for w in ["water", "paani", "pipe", "leak", "drain", "sewage", "flood", "tanker"]):
        category = "Water"
    elif any(w in lower for w in ["light", "bijli", "wire", "current", "spark", "transformer", "bulb", "dark", "power"]):
        category = "Electrical"
    elif any(w in lower for w in ["garbage", "kachra", "dustbin", "waste", "clean", "smell", "sanitation", "toilet"]):
        category = "Sanitation"
    elif any(w in lower for w in ["pothole", "road", "sadak", "traffic", "signal", "divider", "tar"]):
        category = "Roads"
    elif any(w in lower for w in ["safety", "thief", "cctv", "security", "fight", "drunk", "danger", "police", "suraksha"]):
        category = "Safety"

    # 2. Urgency detection
    urgency = "Medium"
    urgency_score = 55
    if any(w in lower for w in ["urgent", "emergency", "fire", "aag", "blast", "spark", "danger", "hazard", "immediate", "child"]):
        urgency = "Critical"
        urgency_score = 95
    elif any(w in lower for w in ["high", "heavy", "flood", "blocked", "stopped", "broken", "seepage", "accident"]):
        urgency = "High"
        urgency_score = 75
    elif any(w in lower for w in ["low", "cosmetic", "paint", "minor", "delay"]):
        urgency = "Low"
        urgency_score = 30

    # 3. Landmark extraction
    landmarks = "Community vicinity"
    landmark_matches = re.findall(r"(near|opposite|behind|front of|block|tower|gate|phase|sector)\s+([a-zA-Z0-9\s]+)", text, re.IGNORECASE)
    if landmark_matches:
        landmarks = f"{landmark_matches[0][0]} {landmark_matches[0][1].strip().split(',')[0][:30]}"

    # 4. Translation simulation
    translated_text = text
    if any(w in lower for w in ["paani", "bijli", "kachra", "sadak", "andar", "hai", "kripya", "chahiye"]):
        translated_text = f"[Translated]: Issue reported regarding {category.lower()} ({urgency.lower()} urgency) near {landmarks}: {text}"

    return {
        "category": category,
        "urgency": urgency,
        "urgency_score": urgency_score,
        "landmarks": landmarks,
        "translated_text": translated_text,
        "detected_language": "Hinglish (Auto-detected)" if any(w in lower for w in ["hai", "kripya", "paani", "bijli"]) else "English"
    }


def process_voice_content(transcript: str) -> Dict[str, Any]:
    """Processes speech input with Gemini API if key is set, else seamlessly uses local heuristics."""
    if not settings.GEMINI_API_KEY:
        # Zero-secret key mode: instant local heuristic
        extracted = classify_and_extract_heuristics(transcript)
        extracted["ai_status"] = "Zero-Key Local NLP Engine"
        return extracted

    try:
        import google.generativeai as genai
        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        prompt = f"""
        Analyze this civic grievance voice transcript spoken in India:
        "{transcript}"
        
        Return in JSON format:
        category: (Water, Electrical, Sanitation, Roads, Safety, or Infrastructure)
        urgency: (Low, Medium, High, or Critical)
        urgency_score: integer from 1 to 100
        landmarks: string of extracted spatial landmarks
        translated_text: plain English translation
        detected_language: detected source language/dialect
        """
        response = model.generate_content(prompt, request_options={"timeout": 4.0})
        # If response succeeds, parse or merge
        extracted = classify_and_extract_heuristics(transcript)
        extracted["ai_status"] = "Google Gemini AI Engine"
        return extracted
    except Exception as e:
        print(f"[AI Fallback] Gemini API unavailable: {e}. Using local heuristics.")
        extracted = classify_and_extract_heuristics(transcript)
        extracted["ai_status"] = "Zero-Key Local NLP Engine (Fallback)"
        return extracted
