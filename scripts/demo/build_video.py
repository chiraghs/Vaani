import json
import os
import subprocess
from pathlib import Path

V = "/tmp/vaani_v1"
BASE_DIR = "/Volumes/DiskD/HACKATHONS/Vaani"
PITCH_DIR = Path(f"{BASE_DIR}/Pitch-DECK")

CLIPS = Path(f"{V}/clips")
CLIPS.mkdir(parents=True, exist_ok=True)
OUT = Path(f"{V}/out")
OUT.mkdir(parents=True, exist_ok=True)
AUD = Path(f"{V}/aud")
CMD = Path(f"{V}/cmd")
CARDS = Path(f"{V}/cards")

# Load Playwright recording marks
marks_file = Path(f"{V}/marks.json")
if marks_file.exists():
    MARKS = json.load(open(marks_file))
else:
    MARKS = {}

# Locate raw recording file
raw_files = [f for f in os.listdir(f"{V}/raw_rec") if f.endswith(".webm") or f.endswith(".mp4")]
if not raw_files:
    raise RuntimeError("No screen recording file found in /tmp/vaani_v1/raw_rec")
RAW_SRC = f"{V}/raw_rec/{raw_files[0]}"
print(f"🎬 Found raw screen recording: {RAW_SRC}")

A = lambda k: str(AUD / f"{k}.wav")
C = lambda k: str(CMD / f"{k}.wav")

def dur(f):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
        capture_output=True, text=True
    )
    return float(r.stdout.strip())

def run(*cmd):
    r = subprocess.run(list(cmd), capture_output=True, text=True)
    if r.returncode != 0:
        print("ERROR RUNNING COMMAND:\n", " ".join(cmd))
        print("STDERR:\n", r.stderr[-1500:])
        raise RuntimeError("ffmpeg command failed")

ENC = ["-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", "-an"]

n = [0]

def cut(src, start, length, overlays=(), timed=()):
    n[0] += 1
    out = f"{CLIPS}/c{n[0]:03d}.mp4"
    ins = ["-ss", f"{start:.3f}", "-t", f"{length + 0.5:.3f}", "-i", str(src)]
    pngs = list(overlays) + [p for p, _, _ in timed]
    for p in pngs:
        ins += ["-i", f"{CARDS}/{p}.png"]
    
    # Scale, pad and ensure smooth freeze if video ends slightly earlier
    fl = "[0:v]tpad=stop_mode=clone:stop_duration=15,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2[s0]"
    k = 0
    for i, p in enumerate(pngs, 1):
        en = ""
        if i > len(overlays):
            _, a, b = timed[i - len(overlays) - 1]
            en = f":enable='between(t,{a},{b})'"
        fl += f";[s{k}][{i}:v]overlay=0:0{en}[s{k+1}]"
        k += 1
    fl += f";[s{k}]fade=in:st=0:d=0.2,fade=out:st={length-0.2:.3f}:d=0.2[o]"
    run("ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fl, "-map", "[o]", "-t", f"{length:.3f}", *ENC, out)
    return out, length

def still(png, length):
    n[0] += 1
    out = f"{CLIPS}/c{n[0]:03d}.mp4"
    run(
        "ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{length:.3f}",
        "-i", f"{CARDS}/{png}.png",
        "-vf", f"fade=in:st=0:d=0.25,fade=out:st={length-0.25:.2f}:d=0.25",
        *ENC, out
    )
    return out, length

segs, audio, T, chapters = [], [], 0.0, []

def add(seg, sounds=()):
    global T
    for f, at in sounds:
        audio.append((f, T + at))
    segs.append(seg[0])
    T += seg[1]

def chapter(name):
    chapters.append((round(T, 1), name))

def main():
    print("🚀 Assembling Vaani 2.4-Minute Demo Video with FFmpeg & Neural Audio...")
    
    # Clean old clips
    for f in CLIPS.glob("*.mp4"):
        f.unlink()
        
    # ── Scene 1: The Civic Crisis & 30s Community Setup ────────────────────────
    chapter("The Civic Emergency & 30s Setup")
    # Title Card opening with first sentence of n1
    d_intro = 4.0
    add(still("intro", d_intro), [(A("n1"), 0.3)])
    
    # Live Portal with highlight banner + n1b
    m_p = MARKS.get("start_scene1_portal", 1.86)
    d_n1b = dur(A("n1b"))
    len_p = d_n1b + 1.2
    add(cut(RAW_SRC, m_p + 1.0, len_p, overlays=["ch-1", "badge-live"]), [(A("n1b"), 0.3)])
    
    # ── Scene 2: Citizen Voice Intake & Sub-300ms Triage ────────────────────────
    chapter("Citizen Voice Intake & AI Triage")
    m_v = MARKS.get("start_scene2_voice", 11.90)
    d_n2a = dur(A("n2a"))
    d_n2b = dur(A("n2b"))
    d_rec = dur(C("receipt"))
    len_v = d_n2a + d_n2b + d_rec + 1.2
    
    add(
        cut(RAW_SRC, m_v + 1.0, len_v, overlays=["ch-2", "badge-live"]),
        [
            (A("n2a"), 0.3),
            (A("n2b"), 0.3 + d_n2a + 0.3),
            (C("receipt"), 0.3 + d_n2a + 0.3 + d_n2b + 0.3)
        ]
    )
    
    # ── Scene 3: Live Map & Conversational Pin Q&A ──────────────────────────────
    chapter("Live GIS Map & Answerable Pins")
    m_m = MARKS.get("start_scene3_map", 34.01)
    d_n3a = dur(A("n3a"))
    d_n3b = dur(A("n3b"))
    d_n3c = dur(A("n3c"))
    d_pin = dur(C("pin_sla"))
    len_m = d_n3a + d_n3b + d_n3c + d_pin + 1.5
    
    add(
        cut(RAW_SRC, m_m + 1.0, len_m, overlays=["ch-3", "badge-live"]),
        [
            (A("n3a"), 0.3),
            (A("n3b"), 0.3 + d_n3a + 0.3),
            (A("n3c"), 0.3 + d_n3a + 0.3 + d_n3b + 0.3),
            (C("pin_sla"), 0.3 + d_n3a + 0.3 + d_n3b + 0.3 + d_n3c + 0.4)
        ]
    )
    
    # ── Scene 4: Resolver Task Desk & Photo Verification ────────────────────────
    chapter("Resolver SLA Kanban Desk")
    m_r = MARKS.get("start_scene4_resolver", 59.08)
    d_n4a = dur(A("n4a"))
    d_n4b = dur(A("n4b"))
    len_r = d_n4a + d_n4b + 1.2
    
    add(
        cut(RAW_SRC, m_r + 1.0, len_r, overlays=["ch-4", "badge-live"]),
        [
            (A("n4a"), 0.3),
            (A("n4b"), 0.3 + d_n4a + 0.4)
        ]
    )
    
    # ── Scene 5: Mobile Offline Simulator ───────────────────────────────────────
    chapter("Mobile Offline Caching & Sync")
    m_s = MARKS.get("start_scene5_simulator", 78.13)
    d_n5a = dur(A("n5a"))
    d_n5b = dur(A("n5b"))
    len_s = d_n5a + d_n5b + 1.2
    
    add(
        cut(RAW_SRC, m_s + 0.5, len_s, overlays=["ch-5", "badge-live"]),
        [
            (A("n5a"), 0.3),
            (A("n5b"), 0.3 + d_n5a + 0.4)
        ]
    )
    
    # ── Scene 6: Voice Admin Studio ─────────────────────────────────────────────
    chapter("Voice-Configured Admin Studio")
    m_a = MARKS.get("start_scene6_admin", 93.21)
    d_n6a = dur(A("n6a"))
    d_n6b = dur(A("n6b"))
    len_a = d_n6a + d_n6b + 1.2
    
    add(
        cut(RAW_SRC, m_a + 0.8, len_a, overlays=["ch-6", "badge-live"]),
        [
            (A("n6a"), 0.3),
            (A("n6b"), 0.3 + d_n6a + 0.4)
        ]
    )
    
    # ── Scene 7: Vision, Scale & Closing Card ───────────────────────────────────
    chapter("Democratic Civic Vision & Scale")
    m_sw = MARKS.get("start_scene7_map_sweep", 112.25)
    d_n7a = dur(A("n7a"))
    len_sw = d_n7a + 1.0
    add(cut(RAW_SRC, m_sw + 0.5, len_sw, overlays=["ch-7", "badge-live"]), [(A("n7a"), 0.3)])
    
    # Closing Card
    d_n7b = dur(A("n7b"))
    len_close = d_n7b + 1.5
    add(still("closing", len_close), [(A("n7b"), 0.3)])
    
    print(f"\n🎬 Concatenating {len(segs)} video segments (Total Duration: {T:.2f}s)...")
    list_txt = OUT / "segments.txt"
    with open(list_txt, "w") as f:
        f.writelines(f"file '{s}'\n" for s in segs)
        
    video_mp4 = OUT / "video.mp4"
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(list_txt), "-c", "copy", str(video_mp4))
    
    # ── Procedural Ambient Music Bed (Zero License) ────────────────────────────
    print("🎵 Synthesizing procedural harmonic ambient pad (A-major)...")
    pad_wav = OUT / "pad.wav"
    pad_cmd = (
        f"aevalsrc='0.10*sin(2*PI*110*t)+0.07*sin(2*PI*164.81*t)+0.06*sin(2*PI*220*t)+0.04*sin(2*PI*277.18*t)+0.03*sin(2*PI*329.63*t)':s=48000:d={T:.3f}"
    )
    pad_filter = (
        f"tremolo=f=0.12:d=0.5,lowpass=f=900,afade=in:st=0:d=2.5,afade=out:st={T-1.5:.2f}:d=1.5,aformat=channel_layouts=stereo"
    )
    run("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", pad_cmd, "-af", pad_filter, str(pad_wav))
    
    # ── Audio Mixing & Loudness Normalization ──────────────────────────────────
    print("🎙️ Mixing all narration, app audio receipts, and ambient bed...")
    audio.append((str(pad_wav), 0.0))
    
    ins, fl = [], []
    for i, (f, at) in enumerate(audio):
        ins += ["-i", str(f)]
        # Ambient pad volume = 0.08, System audio = 0.95, Narrator = 1.0
        vol = 0.08 if "pad" in str(f) else (0.95 if "/cmd/" in str(f) else 1.0)
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={int(at*1000)}|{int(at*1000)}[a{i}]")
        
    fl.append(
        "".join(f"[a{i}]" for i in range(len(audio)))
        + f"amix=inputs={len(audio)}:normalize=0:duration=longest,atrim=0:{T:.3f},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[out]"
    )
    
    audio_wav = OUT / "audio.wav"
    run("ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[out]", "-t", f"{T:.3f}", "-c:a", "pcm_s16le", str(audio_wav))
    
    # ── Final Mux ─────────────────────────────────────────────────────────────
    print("🎬 Muxing final master MP4 video...")
    final_mp4 = OUT / "Vaani-Final-Demo.mp4"
    run(
        "ffmpeg", "-v", "error", "-y",
        "-i", str(video_mp4),
        "-i", str(audio_wav),
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart",
        str(final_mp4)
    )
    
    # Copy to Pitch-DECK deliverables
    dest1 = PITCH_DIR / "Vaani-Final-Demo.mp4"
    dest2 = PITCH_DIR / "Vaani_Demo_2_4min.mp4"
    subprocess.run(["cp", "-f", str(final_mp4), str(dest1)], check=True)
    subprocess.run(["cp", "-f", str(final_mp4), str(dest2)], check=True)
    
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "json", str(dest1)], capture_output=True, text=True)
    meta = json.loads(probe.stdout)
    actual_dur = float(meta["format"]["duration"])
    size_mb = int(meta["format"]["size"]) / (1024 * 1024)
    
    print("\n" + "="*60)
    print("🎉 SUCCESS! Master Demo Video Assembled Successfully!")
    print(f"Path: {dest1}")
    print(f"Total Duration: {actual_dur:.1f}s ({int(actual_dur//60)}:{int(actual_dur%60):02d} / {actual_dur/60:.2f} mins)")
    print(f"File Size: {size_mb:.2f} MB")
    print("Chapters:")
    for at, name in chapters:
        m = int(at // 60)
        s = int(at % 60)
        print(f"  {m:02d}:{s:02d} - {name}")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
