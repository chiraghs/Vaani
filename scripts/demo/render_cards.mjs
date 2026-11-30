import fs from "node:fs";
import path from "node:path";
import { chromium } from "/Volumes/DiskD/HACKATHONS/TWIN META/node_modules/@playwright/test/index.mjs";

const OUT_DIR = "/tmp/vaani_v1/cards";
fs.mkdirSync(OUT_DIR, { recursive: true });

const font = `@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');`;
const base = `${font} *{box-sizing:border-box;margin:0;padding:0} body{font-family:'Inter',system-ui,-apple-system,sans-serif;color:#f8fafc;-webkit-font-smoothing:antialiased;width:1920px;height:1080px;position:relative;overflow:hidden;background:#060911;}`;
const bg = `background:radial-gradient(1200px 700px at 70% 15%, #0f2552 0%, #060911 75%);`;

const logo = (s = 48) => `
<div style="display:flex;align-items:center;gap:${s * 0.3}px">
  <div style="width:${s}px;height:${s}px;border-radius:${s * 0.25}px;background:linear-gradient(135deg,#38bdf8,#2563eb);display:grid;place-items:center;font-weight:900;font-size:${s * 0.55}px;color:#fff;box-shadow:0 4px 20px rgba(56,189,248,0.35)">V</div>
  <div style="font-weight:800;font-size:${s * 0.65}px;color:#fff;letter-spacing:-0.02em">VAANI <span style="color:#38bdf8;font-weight:600;font-size:${s * 0.45}px;margin-left:6px;padding:3px 8px;border-radius:6px;background:rgba(56,189,248,0.12);border:1px solid rgba(56,189,248,0.25)">CIVIC OS</span></div>
</div>`;

const cards = {
  // Intro Slide Card
  "intro": `
  <body style="${bg}">
    <div style="position:absolute;left:100px;top:60px;right:100px;display:flex;align-items:center;justify-content:space-between;padding-bottom:20px;border-bottom:1px solid rgba(255,255,255,0.08)">
      ${logo(54)}
      <div style="display:inline-flex;align-items:center;gap:10px;padding:8px 20px;border-radius:999px;background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.4);color:#34d399;font-weight:700;font-size:15px;letter-spacing:0.04em;text-transform:uppercase">
        <span style="width:10px;height:10px;border-radius:50%;background:#10b981;box-shadow:0 0 10px #10b981"></span>Production Ready Civic Network
      </div>
    </div>

    <!-- Main Callout Banner -->
    <div style="position:absolute;left:100px;top:160px;right:100px;padding:32px 48px;background:rgba(15,23,42,0.85);border:1.5px solid rgba(56,189,248,0.5);border-radius:24px;box-shadow:0 20px 60px rgba(0,0,0,0.6);backdrop-filter:blur(20px)">
      <div style="display:flex;align-items:center;gap:12px;font-size:14px;font-weight:800;letter-spacing:0.1em;color:#38bdf8;text-transform:uppercase;margin-bottom:12px">
        <span>🚀</span>
        <span>Instant Civic Onboarding</span>
      </div>
      <div style="font-size:42px;font-weight:900;line-height:1.2;color:#ffffff;letter-spacing:-0.02em">
        Have Your Own Community Public Grievances Application in <span style="color:#38bdf8">30 Seconds</span>
      </div>
      <div style="font-size:20px;color:#94a3b8;margin-top:14px;line-height:1.5">
        Zero complex form fatigue. Self-serve deployment for Apartment RWAs, University Campuses, Tech Parks & Municipal Wards.
      </div>
    </div>

    <!-- 3 Pillars Grid -->
    <div style="position:absolute;left:100px;top:440px;right:100px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px">
      <div style="background:rgba(15,23,42,0.65);border:1px solid rgba(255,255,255,0.08);border-radius:20px;padding:32px;box-shadow:0 12px 30px rgba(0,0,0,0.3)">
        <div style="font-size:32px;margin-bottom:14px">🎙️</div>
        <div style="font-size:22px;font-weight:800;color:#fff;margin-bottom:8px">10s Voice Intake</div>
        <div style="font-size:16px;color:#94a3b8;line-height:1.5">Sub-300ms classification, landmark extraction, and automated spoken voice receipts.</div>
      </div>
      <div style="background:rgba(15,23,42,0.65);border:1px solid rgba(255,255,255,0.08);border-radius:20px;padding:32px;box-shadow:0 12px 30px rgba(0,0,0,0.3)">
        <div style="font-size:32px;margin-bottom:14px">🗺️</div>
        <div style="font-size:22px;font-weight:800;color:#fff;margin-bottom:8px">Conversational Map</div>
        <div style="font-size:16px;color:#94a3b8;line-height:1.5">80-meter spatial clustering. Citizens click any pin and ask aloud: <i>"When will this be fixed?"</i></div>
      </div>
      <div style="background:rgba(15,23,42,0.65);border:1px solid rgba(255,255,255,0.08);border-radius:20px;padding:32px;box-shadow:0 12px 30px rgba(0,0,0,0.3)">
        <div style="font-size:32px;margin-bottom:14px">⏱️</div>
        <div style="font-size:22px;font-weight:800;color:#fff;margin-bottom:8px">SLA & Photo Proof</div>
        <div style="font-size:16px;color:#94a3b8;line-height:1.5">4-column resolver Kanban with live ticking clocks and mandatory after-repair photo verification.</div>
      </div>
    </div>

    <!-- Bottom Footer Meta -->
    <div style="position:absolute;left:100px;bottom:60px;right:100px;display:flex;align-items:center;justify-content:space-between;padding-top:20px;border-top:1px solid rgba(255,255,255,0.08)">
      <div style="display:flex;gap:12px">
        ${["FastAPI + React", "OpenStreetMap GIS", "SQLite / PostGIS", "Zero Secret Ready"].map(t => `<span style="padding:6px 16px;border-radius:999px;background:rgba(56,189,248,0.1);border:1px solid rgba(56,189,248,0.25);color:#7dd3fc;font-size:14px;font-weight:600">${t}</span>`).join("")}
      </div>
      <div style="font-size:16px;font-weight:700;color:#e2e8f0">Unit Cost: <span style="color:#34d399">$0.003 / ticket</span></div>
    </div>
  </body>
  `,

  // Closing Slide Card
  "closing": `
  <body style="${bg}">
    <div style="position:absolute;left:100px;top:60px;right:100px;display:flex;align-items:center;justify-content:space-between;padding-bottom:20px;border-bottom:1px solid rgba(255,255,255,0.08)">
      ${logo(54)}
      <div style="display:inline-flex;align-items:center;gap:10px;padding:8px 20px;border-radius:999px;background:rgba(56,189,248,0.12);border:1px solid rgba(56,189,248,0.4);color:#38bdf8;font-weight:700;font-size:15px;letter-spacing:0.04em;text-transform:uppercase">
        Open Source Civic Network
      </div>
    </div>

    <div style="position:absolute;left:100px;top:200px;width:1100px">
      <div style="font-size:18px;font-weight:800;color:#38bdf8;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:16px">Democratic Civic Empowerment</div>
      <div style="font-size:56px;font-weight:900;color:#fff;line-height:1.15;letter-spacing:-0.03em;margin-bottom:24px">
        Every citizen has a voice.<br/>
        Every community can <span style="color:#38bdf8">fix its world</span>.
      </div>
      <div style="font-size:22px;color:#94a3b8;line-height:1.6;margin-bottom:36px;max-width:960px">
        Vaani eliminates the bureaucratic barrier between public grievance and real-world resolution. Deploy in 30 seconds for your apartment RWA, campus, or city ward.
      </div>

      <div style="display:flex;gap:24px;align-items:center">
        <div style="padding:16px 28px;background:rgba(15,23,42,0.85);border:1.5px solid rgba(56,189,248,0.4);border-radius:16px">
          <div style="font-size:13px;color:#94a3b8;font-weight:600;text-transform:uppercase">Unit Economics</div>
          <div style="font-size:28px;font-weight:900;color:#34d399">$0.003 <span style="font-size:16px;color:#94a3b8;font-weight:500">/ ticket</span></div>
        </div>
        <div style="padding:16px 28px;background:rgba(15,23,42,0.85);border:1.5px solid rgba(56,189,248,0.4);border-radius:16px">
          <div style="font-size:13px;color:#94a3b8;font-weight:600;text-transform:uppercase">Open GitHub</div>
          <div style="font-size:24px;font-weight:800;color:#ffffff">github.com/chiraghs/Vaani</div>
        </div>
      </div>
    </div>
  </body>
  `,

  // Corner Live App Overlay Badge (for active recordings)
  "badge-live": `
  <body style="background:transparent;width:1920px;height:1080px">
    <div style="position:absolute;top:28px;right:36px;display:flex;align-items:center;gap:12px;padding:10px 22px;border-radius:999px;background:rgba(15,23,42,0.92);border:1.5px solid rgba(56,189,248,0.5);box-shadow:0 8px 32px rgba(0,0,0,0.5);backdrop-filter:blur(16px)">
      <span style="width:10px;height:10px;border-radius:50%;background:#ef4444;box-shadow:0 0 12px #ef4444"></span>
      <span style="color:#ffffff;font-size:14px;font-weight:800;letter-spacing:0.06em;text-transform:uppercase">LIVE DEMO · LOCALHOST:3000</span>
      <span style="color:#64748b">|</span>
      <span style="color:#38bdf8;font-size:14px;font-weight:700">WARD 14 / RWA</span>
    </div>
  </body>
  `
};

// Chapter titles overlay cards (lower-third style cards)
const chapters = [
  { id: 1, tag: "SCENE 1 · THE CIVIC EMERGENCY", title: "Instant 30s Community Setup", sub: "Eliminating form fatigue with instant self-serve onboarding" },
  { id: 2, tag: "SCENE 2 · CITIZEN PORTAL", title: "Sub-300ms Voice Intake", sub: "Natural voice notes with automated classification and spoken audio receipts" },
  { id: 3, tag: "SCENE 3 · INTERACTIVE MAP", title: "Conversational Answerable Pins", sub: "80m spatial deduplication + ask aloud: 'When will this be fixed?'" },
  { id: 4, tag: "SCENE 4 · RESOLVER DESK", title: "SLA Kanban & Photo Proof", sub: "Real-time countdown clocks with mandatory photo verification" },
  { id: 5, tag: "SCENE 5 · MOBILE SIMULATOR", title: "Offline Local Caching", sub: "Basement and blackout resilience with background auto-flush" },
  { id: 6, tag: "SCENE 6 · ADMIN STUDIO", title: "Voice-Configured Policies", sub: "Speak routing rules directly into active database workflows" },
  { id: 7, tag: "SCENE 7 · VISION & SCALE", title: "Open Architecture & $0.003 Economics", sub: "Democracy works best when every community has the power to fix its world" }
];

for (const ch of chapters) {
  cards[`ch-${ch.id}`] = `
  <body style="background:transparent;width:1920px;height:1080px">
    <div style="position:absolute;left:48px;bottom:36px;right:48px;padding:24px 36px;border-radius:20px;background:rgba(10,15,29,0.92);border:1.5px solid rgba(56,189,248,0.5);box-shadow:0 16px 48px rgba(0,0,0,0.6);backdrop-filter:blur(20px);display:flex;align-items:center;justify-content:space-between">
      <div>
        <div style="display:inline-flex;align-items:center;gap:8px;padding:4px 12px;border-radius:6px;background:rgba(56,189,248,0.15);border:1px solid rgba(56,189,248,0.3);color:#7dd3fc;font-size:13px;font-weight:800;letter-spacing:0.08em;margin-bottom:8px">
          ${ch.tag}
        </div>
        <div style="font-size:30px;font-weight:800;color:#ffffff;letter-spacing:-0.02em;margin-bottom:4px">
          ${ch.title}
        </div>
        <div style="font-size:16px;color:#94a3b8;font-weight:500">
          ${ch.sub}
        </div>
      </div>
      <div style="padding:12px 24px;border-radius:12px;background:rgba(15,23,42,0.9);border:1px solid rgba(255,255,255,0.1);text-align:right">
        <div style="font-size:12px;color:#64748b;font-weight:700;text-transform:uppercase">Scene</div>
        <div style="font-size:26px;font-weight:900;color:#38bdf8">${ch.id} <span style="font-size:16px;color:#64748b">/ 7</span></div>
      </div>
    </div>
  </body>
  `;
}

async function render() {
  console.log("🎨 Launching Chromium for High-DPI Cards Rendering...");
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const page = await context.newPage();

  for (const [key, html] of Object.entries(cards)) {
    const fullHtml = `<!doctype html><html><head><meta charset="utf-8"/><style>${base}</style></head>${html}</html>`;
    await page.setContent(fullHtml, { waitUntil: "networkidle" });
    await page.waitForTimeout(50);
    const outPath = path.join(OUT_DIR, `${key}.png`);
    await page.screenshot({ path: outPath, omitBackground: key.startsWith("badge") || key.startsWith("ch-") });
    console.log(`Rendered card: ${key}.png`);
  }

  await browser.close();
  console.log("✅ All High-DPI Cards Rendered Successfully!");
}

render().catch(console.error);
