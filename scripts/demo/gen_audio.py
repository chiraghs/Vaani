import asyncio
import os
import subprocess
from pathlib import Path
import edge_tts

OUT = Path("/tmp/vaani_v1")
AUD = OUT / "aud"
CMD = OUT / "cmd"
AUD.mkdir(parents=True, exist_ok=True)
CMD.mkdir(parents=True, exist_ok=True)

# Neural Voice models:
# Narrator: en-US-ChristopherNeural (authoritative, clear, documentary/executive presentation tone)
# System Voice: en-US-AriaNeural (clear, natural synthesized assistant voice for live audio receipts & map pin telemetry)
NARRATOR_VOICE = "en-US-ChristopherNeural"
SYSTEM_VOICE = "en-US-AriaNeural"

NARRATION = {
    # Scene 1: The Civic Crisis & 30s Community Setup (0:00 - 0:18)
    "n1": "Every single day, millions of citizens face broken roads, water bursts, and dark streets. But filing a complaint takes twelve dropdown fields, or drowns in chaotic WhatsApp groups.",
    "n1b": "Introducing Vaani: The universal, voice-first civic grievance and mapping network where any community can deploy its own desk in thirty seconds.",
    
    # Scene 2: Citizen Voice Intake & Sub-300ms AI Triage (0:18 - 0:42)
    "n2a": "On the Citizen Portal, reporting takes just ten seconds of natural speech. Our engine analyzes the voice note in sub-300 milliseconds.",
    "n2b": "It automatically extracts category, urgency, and landmarks with zero typing required, and speaks back an instant audio confirmation receipt.",
    
    # Scene 3: Interactive Civic Map & Conversational Pin Q&A (0:42 - 1:06)
    "n3a": "On the live GIS map, duplicate reports within eighty meters automatically merge into upvotes.",
    "n3b": "Even better, map pins are conversational. Citizens click any pin and ask: When will this be fixed?",
    "n3c": "Vaani evaluates live SLA timers and technician logs, answering instantly aloud with remaining hours.",
    
    # Scene 4: Resolver Task Desk & Mandatory Photo Proof (1:06 - 1:28)
    "n4a": "For field workers, the Resolver Task Desk features a four-column SLA Kanban with live countdown timers. Tickets auto-escalate if breached.",
    "n4b": "Resolvers cannot close tickets on paper; they must upload photographic proof-of-work, eliminating ghost fixes completely.",
    
    # Scene 5: Mobile Offline Simulator & StreetMapper (1:28 - 1:48)
    "n5a": "In basements or network blackouts, Vaani never halts. Our mobile simulator demonstrates full offline caching.",
    "n5b": "Audio notes and GPS coordinates queue in local storage, and the moment connectivity returns, background workers sync every ticket idempotently.",
    
    # Scene 6: Voice-Configured Admin Studio (1:48 - 2:08)
    "n6a": "Administrators govern purely through voice. Speaking 'Route Water tickets to Engineer Ramesh with 4 hours SLA' instantly compiles into an active database rule.",
    "n6b": "Anyone can provision a new community desk for an RWA or campus in thirty seconds.",
    
    # Scene 7: Production Reality & Democratic Vision (2:08 - 2:24)
    "n7a": "Vaani is production-ready today, built on SOLID principles with zero API keys required and an infrastructure cost under half a cent per ticket.",
    "n7b": "Because democracy works best when every citizen has a voice, and every community has the power to fix its world."
}

SYSTEM_AUDIO = {
    "receipt": "Civic grievance for Roads recorded near Metro Gate 2. Routing to maintenance team.",
    "pin_sla": "Reported zero point two hours ago. Maximum SLA turnaround is twenty-four hours with twenty-three hours remaining before escalation."
}

async def generate(text: str, voice: str, out_wav: Path, rate: str = "+5%"):
    mp3 = out_wav.with_suffix(".mp3")
    comm = edge_tts.Communicate(text, voice, rate=rate)
    await comm.save(str(mp3))
    # Convert to 48kHz stereo wav with clean broadcast normalization
    cmd = [
        "ffmpeg", "-y", "-i", str(mp3),
        "-ar", "48000", "-ac", "2",
        "-af", "loudnorm=I=-16:TP=-1.5",
        str(out_wav)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    if mp3.exists():
        mp3.unlink()
    # probe duration
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out_wav)],
        capture_output=True, text=True, check=True
    )
    dur = float(res.stdout.strip())
    print(f"Generated {out_wav.name:15} ({dur:5.2f}s) [{voice}]: {text[:60]}...")
    return dur

async def main():
    print("=== 🎙️ Generating Vaani Narrator Audio (Neural Christopher) ===")
    total_dur = 0.0
    for key, text in NARRATION.items():
        dur = await generate(text, NARRATOR_VOICE, AUD / f"{key}.wav", rate="+6%")
        total_dur += dur
    
    print("\n=== 🔊 Generating Live App System Audio Receipts (Neural Aria) ===")
    for key, text in SYSTEM_AUDIO.items():
        dur = await generate(text, SYSTEM_VOICE, CMD / f"{key}.wav", rate="+4%")
        total_dur += dur
        
    print(f"\n✅ All Neural Audio Cues Generated! Total Spoken Duration: {total_dur:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())
