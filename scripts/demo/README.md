# 🎬 Vaani Automated Video Assembly Pipeline

Adopted from the high-throughput FFmpeg & Playwright pipeline architecture (`/Volumes/DiskD/HACKATHONS/TWIN META/scripts/demo/quest/`).

## Architecture & Technical Components

```
                        ┌───────────────────────────────┐
                        │   gen_audio.py (Edge TTS)    │
                        │ Neural Christopher + Aria     │
                        └──────────────┬────────────────┘
                                       │ (.wav files @ 48kHz loudnorm)
┌────────────────────────┐             │             ┌────────────────────────┐
│   render_cards.mjs     │             │             │    record_app.mjs      │
│ Playwright 1920x1080   │             │             │ Playwright Video Rec   │
│ High-DPI Glass Cards   │             │             │ Chromium WebGL 1080p   │
└───────────┬────────────┘             │             └───────────┬────────────┘
            │ (.png overlays)          │                         │ (.webm raw rec)
            └──────────────────┐       │       ┌─────────────────┘
                               ▼       ▼       ▼
                        ┌───────────────────────────────┐
                        │       build_video.py          │
                        │ • Dynamic ffprobe duration    │
                        │ • 9 cut segments + crossfades │
                        │ • A-major harmonic pad synth  │
                        │ • adelay + amix + loudnorm    │
                        │ • Lossless concat & muxing    │
                        └──────────────┬────────────────┘
                                       │
                                       ▼
                        ┌───────────────────────────────┐
                        │ Vaani-Final-Demo.mp4 (143.6s) │
                        │ Pitch-DECK/Vaani-Final-Demo   │
                        └───────────────────────────────┘
```

---

### 1. Neural Audio Generation (`gen_audio.py`)
- **Engine**: Microsoft Neural TTS via `edge-tts`.
- **Voices**: `en-US-ChristopherNeural` (Narrator) & `en-US-AriaNeural` (App Live Assistant).
- **Pacing**: `rate="+5%"` to `"+6%"` for crisp delivery.
- **Output**: 48kHz stereo WAV files normalized with `loudnorm=I=-16:TP=-1.5`.

### 2. High-DPI Title & Overlay Cards (`render_cards.mjs`)
- **Engine**: Playwright Headless Chromium (`1920x1080`).
- **Styling**: Google Font `Inter`, radial gradient `#0f2552` ➔ `#060911`, glassmorphism borders (`rgba(56,189,248,0.5)`).
- **Cards Rendered**:
  - `intro.png` (Title card with 30-second onboarding hook)
  - `closing.png` (Democratic vision card & unit economics)
  - `badge-live.png` (Live localhost:3000 indicator)
  - `ch-1.png` to `ch-7.png` (Lower-third scene identifiers)

### 3. Automated Browser Screen Capture (`record_app.mjs`)
- **Engine**: Playwright `recordVideo` with flags `--enable-webgl`, `--ignore-gpu-blocklist`, `--use-gl=angle`.
- **Execution**: Deterministic page walkthrough across `#portal`, `#map`, `#resolver`, `#simulator`, and `#admin`.
- **Telemetry**: Records event marks in `marks.json`.

### 4. Master FFmpeg Composition Script (`build_video.py`)
- **Dynamic Audio Probing**: `ffprobe` duration queries for segment lengths.
- **Filter Pipeline**: `libx264 -crf 17`, `tpad` freeze-extension, crossfades (`fade=in:st=0:d=0.2,fade=out:st=L-0.2:d=0.2`).
- **Procedural Ambient Music Bed (Zero License)**:
  Continuous A-major harmonic pad generated with `aevalsrc` + `tremolo=f=0.12:d=0.5,lowpass=f=900,afade`.
- **Audio Mixing**: `adelay` speech placement, `amix=inputs=N:normalize=0`, and `loudnorm=I=-16:TP=-1.5:LRA=11`.
- **Concat**: Lossless stream copy muxed with 192k AAC audio.

---

## Running the Pipeline

```bash
# 1. Generate neural audio cues
/Volumes/DiskD/HACKATHONS/Vaani/venv/bin/python3 scripts/demo/gen_audio.py

# 2. Render high-DPI cards & badges
node scripts/demo/render_cards.mjs

# 3. Capture deterministic browser walkthrough
node scripts/demo/record_app.mjs

# 4. Assemble final video with music bed & voiceover
python3 scripts/demo/build_video.py
```
