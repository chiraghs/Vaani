import os
import subprocess
import json
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = "/Volumes/DiskD/HACKATHONS/Vaani"
PITCH_DIR = os.path.join(BASE_DIR, "Pitch-DECK")
SCREENSHOTS_DIR = os.path.join(PITCH_DIR, "screenshots")
OUTPUT_DIR = os.path.join(PITCH_DIR, "video_production")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SCENES = [
    {
        "id": 1,
        "title": "Scene 1: The Civic Crisis & 30-Second Community Setup",
        "tag": "PROBLEM & INSTANT ONBOARDING",
        "duration": 18.0,
        "screenshot": os.path.join(SCREENSHOTS_DIR, "portal_view.png"),
        "callout": "🚀 HAVE YOUR OWN COMMUNITY GRIEVANCES DESK IN 30 SECONDS",
        "subcallout": "Zero complex forms • Self-serve onboarding for RWAs, Campuses & Municipal Wards",
        "narration": [
            ("Samantha", 168, "Every single day, millions of citizens face broken roads, water bursts, and dark streets. But filing a complaint takes twelve dropdown fields, or drowns in chaotic WhatsApp groups."),
            ("Samantha", 170, "Introducing Vaani: The universal, voice-first civic grievance and mapping network where any community can deploy its own desk in thirty seconds.")
        ]
    },
    {
        "id": 2,
        "title": "Scene 2: Citizen Voice Intake & Sub-300ms AI Triage",
        "tag": "VOICE-FIRST CITIZEN PORTAL",
        "duration": 24.0,
        "screenshot": os.path.join(SCREENSHOTS_DIR, "portal_view.png"),
        "callout": "🎙️ 10-SECOND NATURAL SPEECH REPORTING",
        "subcallout": "Sub-300ms classification • Automatic landmark extraction • Instant spoken voice receipt",
        "narration": [
            ("Samantha", 170, "On the Citizen Portal, reporting takes just ten seconds of natural speech. Our engine analyzes the voice note in sub-300 milliseconds."),
            ("Samantha", 170, "It automatically extracts category, urgency, and landmarks with zero typing required, and speaks back an instant audio confirmation receipt."),
            ("Daniel", 165, "Civic grievance for Roads recorded near Metro Gate 2. Routing to maintenance.")
        ]
    },
    {
        "id": 3,
        "title": "Scene 3: Interactive Civic Map & Conversational Pin Q&A",
        "tag": "LIVE GIS & ANSWERABLE PINS",
        "duration": 24.0,
        "screenshot": os.path.join(SCREENSHOTS_DIR, "answerable_pin_view.png"),
        "callout": "🗺️ LIVE MAP WITH CONVERSATIONAL ANSWERABLE PINS",
        "subcallout": "80m spatial deduplication • Click any pin and ask: 'When will this be fixed?'",
        "narration": [
            ("Samantha", 170, "On the live GIS map, duplicate reports within eighty meters automatically merge into upvotes."),
            ("Samantha", 170, "Even better, map pins are conversational. Citizens click any pin and ask: When will this be fixed?"),
            ("Samantha", 170, "Vaani evaluates live SLA timers and technician logs, answering instantly aloud with remaining hours."),
            ("Daniel", 165, "Reported zero point two hours ago. Maximum SLA turnaround is twenty-four hours with twenty-three hours remaining before escalation.")
        ]
    },
    {
        "id": 4,
        "title": "Scene 4: Resolver SLA Task Desk & Mandatory Photo Proof",
        "tag": "FIELD RESOLVER KANBAN",
        "duration": 22.0,
        "screenshot": os.path.join(SCREENSHOTS_DIR, "resolver_kanban_view.png"),
        "callout": "⏱️ 4-COLUMN KANBAN & REAL-TIME SLA COUNTDOWN",
        "subcallout": "Automated breach escalations • Mandatory photographic proof-of-work eliminates ghost fixes",
        "narration": [
            ("Samantha", 170, "For field workers, the Resolver Task Desk features a four-column SLA Kanban with live countdown timers. Tickets auto-escalate if breached."),
            ("Samantha", 170, "Resolvers cannot close tickets on paper; they must upload photographic proof-of-work, eliminating ghost fixes completely.")
        ]
    },
    {
        "id": 5,
        "title": "Scene 5: Mobile Offline Simulator & StreetMapper",
        "tag": "OFFLINE FIRST & RESILIENT",
        "duration": 20.0,
        "screenshot": os.path.join(SCREENSHOTS_DIR, "mobile_simulator_view.png"),
        "callout": "📱 OFFLINE LOCAL CACHING & BACKGROUND SYNC",
        "subcallout": "Report without internet • Draggable GPS pin • Idempotent auto-flush when online",
        "narration": [
            ("Samantha", 170, "In basements or network blackouts, Vaani never halts. Our mobile simulator demonstrates full offline caching."),
            ("Samantha", 170, "Audio notes and GPS coordinates queue in local storage, and the moment connectivity returns, background workers sync every ticket idempotently.")
        ]
    },
    {
        "id": 6,
        "title": "Scene 6: Voice-Configured Admin Studio",
        "tag": "VOICE-GOVERNED ADMINISTRATION",
        "duration": 20.0,
        "screenshot": os.path.join(SCREENSHOTS_DIR, "admin_studio_view.png"),
        "callout": "🎙️ NATURAL LANGUAGE ROUTING & INSTANT PROVISIONING",
        "subcallout": "Speak routing commands • Dynamic policy matrix • 1-click overdue SLA audits",
        "narration": [
            ("Samantha", 170, "Administrators govern purely through voice. Speaking 'Route Water tickets to Engineer Ramesh with 4 hours SLA' instantly compiles into an active database rule."),
            ("Samantha", 170, "Anyone can provision a new community desk for an RWA or campus in thirty seconds.")
        ]
    },
    {
        "id": 7,
        "title": "Scene 7: Architecture, Economics & Democratic Vision",
        "tag": "PRODUCTION READY & SCALABLE",
        "duration": 16.0,
        "screenshot": os.path.join(SCREENSHOTS_DIR, "system_architecture_gis.jpg"),
        "callout": "🌐 $0.003 PER TICKET • ZERO-SECRET READY • 100% AUDITABLE",
        "subcallout": "FastAPI + React + SQLite/PostGIS • Democratic civic power for every community",
        "narration": [
            ("Samantha", 170, "Vaani is production-ready today, built on SOLID principles with zero API keys required and an infrastructure cost under half a cent per ticket."),
            ("Samantha", 168, "Because democracy works best when every citizen has a voice, and every community has the power to fix its world.")
        ]
    }
]

def make_audio_for_scene(scene):
    scene_id = scene["id"]
    target_dur = scene["duration"]
    parts = []
    for idx, (voice, rate, text) in enumerate(scene["narration"]):
        aiff_path = os.path.join(OUTPUT_DIR, f"scene_{scene_id}_part_{idx}.aiff")
        wav_path = os.path.join(OUTPUT_DIR, f"scene_{scene_id}_part_{idx}.wav")
        cmd = ["say", "-v", voice, "-r", str(rate), "-o", aiff_path, text]
        subprocess.run(cmd, check=True)
        # convert to wav
        subprocess.run(["ffmpeg", "-y", "-i", aiff_path, "-ar", "44100", "-ac", "2", wav_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        parts.append(wav_path)
    
    # Concatenate parts with 0.4s silence between parts
    silence_wav = os.path.join(OUTPUT_DIR, "silence_0.4s.wav")
    subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "0.4", silence_wav], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    concat_list = os.path.join(OUTPUT_DIR, f"scene_{scene_id}_list.txt")
    with open(concat_list, "w") as f:
        for i, p in enumerate(parts):
            f.write(f"file '{p}'\n")
            if i < len(parts) - 1:
                f.write(f"file '{silence_wav}'\n")
                
    raw_audio = os.path.join(OUTPUT_DIR, f"scene_{scene_id}_raw.wav")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_list, "-c", "copy", raw_audio], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    # Get duration of raw_audio
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", raw_audio], capture_output=True, text=True)
    actual_dur = float(probe.stdout.strip())
    print(f"Scene {scene_id}: Spoken audio duration = {actual_dur:.2f}s (Target: {target_dur}s)")
    
    # Pad with silence to match exact target duration
    pad_needed = target_dur - actual_dur
    final_audio = os.path.join(OUTPUT_DIR, f"scene_{scene_id}_final.wav")
    if pad_needed > 0:
        subprocess.run(["ffmpeg", "-y", "-i", raw_audio, "-af", f"apad=pad_dur={pad_needed:.3f}", "-t", str(target_dur), final_audio], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    else:
        # If slightly longer, time-stretch or trim to target_dur
        subprocess.run(["ffmpeg", "-y", "-i", raw_audio, "-t", str(target_dur), final_audio], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        
    return final_audio

def render_frame_for_scene(scene):
    scene_id = scene["id"]
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H), color=(10, 15, 29)) # #0A0F1D deep dark navy
    draw = ImageDraw.Draw(im)
    
    # Fonts
    font_bold = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32)
    font_sub = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
    font_tag = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
    font_banner_title = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
    font_banner_sub = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
    font_time = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
    
    # Top Header Bar (0 to 70px)
    draw.rectangle([(0, 0), (W, 70)], fill=(15, 23, 42))
    draw.line([(0, 70), (W, 70)], fill=(30, 41, 59), width=2)
    
    # Logo & Brand
    draw.rectangle([(30, 15), (75, 55)], fill=(37, 99, 235))
    draw.text((42, 20), "V", fill=(255, 255, 255), font=font_bold)
    draw.text((90, 22), "VAANI", fill=(255, 255, 255), font=font_bold)
    draw.text((195, 27), "•  Universal Civic Grievance & Mapping Network", fill=(148, 163, 184), font=font_sub)
    
    # Community switcher pill on top right
    draw.rounded_rectangle([(1400, 15), (1890, 55)], radius=6, fill=(30, 41, 59), outline=(51, 65, 85))
    draw.text((1420, 24), "🏛️ Community: Greenwood Heights RWA / Ward 14", fill=(226, 232, 240), font=font_sub)
    
    # Screenshot display area (Y: 85 to 940)
    # Available area: W: 1860, H: 855
    ss_path = scene["screenshot"]
    if os.path.exists(ss_path):
        ss_img = Image.open(ss_path)
        # Target bounding box inside frame: (60, 85, 1860, 940)
        max_w, max_h = 1800, 840
        ss_img.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
        
        # Center the screenshot
        paste_x = (W - ss_img.width) // 2
        paste_y = 85 + (855 - ss_img.height) // 2
        
        # Draw soft shadow / window border behind screenshot
        draw.rectangle([(paste_x - 4, paste_y - 4), (paste_x + ss_img.width + 4, paste_y + ss_img.height + 4)], fill=(30, 41, 59))
        im.paste(ss_img, (paste_x, paste_y))
        
    # Bottom Banner (Y: 955 to 1065)
    banner_y1 = 955
    banner_y2 = 1065
    draw.rounded_rectangle([(30, banner_y1), (W - 30, banner_y2)], radius=12, fill=(15, 23, 42), outline=(37, 99, 235), width=2)
    
    # Tag badge
    draw.rounded_rectangle([(50, banner_y1 + 15), (280, banner_y1 + 45)], radius=6, fill=(30, 58, 138))
    draw.text((65, banner_y1 + 22), scene["tag"], fill=(147, 197, 253), font=font_tag)
    
    # Title & Subcallout
    draw.text((300, banner_y1 + 18), scene["callout"], fill=(255, 255, 255), font=font_banner_title)
    draw.text((55, banner_y1 + 65), scene["subcallout"], fill=(148, 163, 184), font=font_banner_sub)
    
    # Scene counter and duration pill on right
    draw.rounded_rectangle([(1660, banner_y1 + 25), (1860, banner_y1 + 85)], radius=8, fill=(30, 41, 59), outline=(51, 65, 85))
    draw.text((1680, banner_y1 + 35), f"Scene {scene_id} of 7", fill=(255, 255, 255), font=font_time)
    draw.text((1680, banner_y1 + 58), f"⏱️ {int(scene['duration'])}s duration", fill=(56, 189, 248), font=font_time)
    
    out_img = os.path.join(OUTPUT_DIR, f"scene_{scene_id}_frame.png")
    im.save(out_img, quality=95)
    return out_img

def main():
    print("🚀 Starting Automated 2.4-Minute (144s) Video Production for Vaani...")
    audio_files = []
    frame_files = []
    video_segments = []
    
    for scene in SCENES:
        print(f"\n--- Processing Scene {scene['id']}: {scene['title']} ---")
        audio_file = make_audio_for_scene(scene)
        frame_file = render_frame_for_scene(scene)
        audio_files.append(audio_file)
        frame_files.append(frame_file)
        
        # Build individual video clip
        clip_file = os.path.join(OUTPUT_DIR, f"scene_{scene['id']}.mp4")
        dur = scene["duration"]
        # Encode with h264 and aac
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1", "-i", frame_file,
            "-i", audio_file,
            "-c:v", "libx264", "-tune", "stillimage", "-c:a", "aac", "-b:a", "192k",
            "-pix_fmt", "yuv420p", "-shortest", "-t", str(dur),
            clip_file
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        video_segments.append(clip_file)
        print(f"✅ Scene {scene['id']} MP4 rendered ({dur}s)")
        
    # Concatenate all 7 video segments
    print("\n🎬 Concatenating all 7 scenes into final 144s Video...")
    concat_txt = os.path.join(OUTPUT_DIR, "video_segments.txt")
    with open(concat_txt, "w") as f:
        for clip in video_segments:
            f.write(f"file '{clip}'\n")
            
    final_output = os.path.join(PITCH_DIR, "Vaani_Demo_2_4min.mp4")
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_txt,
        "-c", "copy",
        final_output
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    # Inspect final file
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size,bit_rate", "-of", "json", final_output], capture_output=True, text=True)
    meta = json.loads(probe.stdout)
    duration_s = float(meta["format"]["duration"])
    size_mb = int(meta["format"]["size"]) / (1024 * 1024)
    print(f"\n🎉 SUCCESS! Rendered Final Video:")
    print(f"Path: {final_output}")
    print(f"Duration: {duration_s:.2f} seconds ({duration_s/60:.2f} minutes)")
    print(f"Size: {size_mb:.2f} MB")

if __name__ == "__main__":
    main()
