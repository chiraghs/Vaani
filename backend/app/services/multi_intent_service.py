import re
from typing import List, Dict, Any
from app.services.voice_service import classify_and_extract_heuristics

class MultiIntentService:
    """
    SOLID Principle: Single Responsibility Principle (SRP) & Open-Closed Principle (OCP).
    Analyzes complex code-mixed Indian utterances that conflate multiple civic infrastructure
    breakdowns into a single utterance, decomposing them into distinct sub-intents.
    """

    CONJUNCTION_PATTERN = re.compile(
        r'\b(aur\s+bhi|aur|tatha|saath\s+me|saath\s+hi|and\s+also|and|along\s+with|plus|as\s+well\s+as)\b',
        re.IGNORECASE
    )

    @classmethod
    def decompose_intents(cls, text: str) -> Dict[str, Any]:
        """
        Decomposes an utterance into sub-intents if multiple civic complaints are detected.
        Returns metadata including whether multi-intent was present and the decomposed segments.
        """
        raw_text = (text or "").strip()
        segments = cls.CONJUNCTION_PATTERN.split(raw_text)

        # Clean segments and filter out conjunction words themselves
        cleaned_segments: List[str] = []
        for s in segments:
            s_clean = s.strip()
            if len(s_clean) > 8 and not cls.CONJUNCTION_PATTERN.fullmatch(s_clean):
                cleaned_segments.append(s_clean)

        if len(cleaned_segments) <= 1:
            # Single intent
            primary = classify_and_extract_heuristics(raw_text)
            return {
                "has_multiple_intents": False,
                "primary_intent": primary,
                "intents": [primary]
            }

        # Analyze each segment's category
        extracted_intents: List[Dict[str, Any]] = []
        seen_categories = set()

        for seg in cleaned_segments:
            parsed = classify_and_extract_heuristics(seg)
            parsed["segment_text"] = seg
            cat = parsed["category"]
            if cat not in seen_categories:
                seen_categories.add(cat)
                extracted_intents.append(parsed)

        # If distinct categories were discovered across segments, we have multi-intent!
        is_multi = len(extracted_intents) > 1

        return {
            "has_multiple_intents": is_multi,
            "count": len(extracted_intents) if is_multi else 1,
            "primary_intent": extracted_intents[0] if extracted_intents else classify_and_extract_heuristics(raw_text),
            "intents": extracted_intents if is_multi else [classify_and_extract_heuristics(raw_text)]
        }
