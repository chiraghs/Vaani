import fs from "node:fs";
import path from "node:path";
import { chromium } from "/Volumes/DiskD/HACKATHONS/TWIN META/node_modules/@playwright/test/index.mjs";

const REC_DIR = "/tmp/vaani_v1/raw_rec";
fs.mkdirSync(REC_DIR, { recursive: true });

// Clean old recordings
for (const f of fs.readdirSync(REC_DIR)) {
  if (f.endsWith(".webm") || f.endsWith(".mp4")) {
    fs.unlinkSync(path.join(REC_DIR, f));
  }
}

console.log("🚀 Launching Chromium for Automated Screen Capture of Vaani...");
const browser = await chromium.launch({
  headless: true,
  args: [
    "--enable-webgl",
    "--ignore-gpu-blocklist",
    "--use-gl=angle",
    "--window-size=1920,1080"
  ]
});

const context = await browser.newContext({
  viewport: { width: 1920, height: 1080 },
  recordVideo: { dir: REC_DIR, size: { width: 1920, height: 1080 } }
});

const page = await context.newPage();
const pageCreatedTime = Date.now();
const marks = {};

const recordMark = (name) => {
  const elapsed = (Date.now() - pageCreatedTime) / 1000;
  marks[name] = elapsed;
  console.log(`⏱️ [${name}] at ${elapsed.toFixed(3)}s`);
};

try {
  // Warmup page
  console.log("Navigating to http://localhost:3000/#portal...");
  await page.goto("http://localhost:3000/#portal", { waitUntil: "networkidle" });
  await page.waitForTimeout(1000);

  // 1. SCENE 1: PORTAL & BANNER (18s)
  recordMark("start_scene1_portal");
  const banner = await page.$("text=Have Your Own Community Public Grievances Application in 30 Seconds");
  if (banner) {
    await banner.hover();
  }
  await page.waitForTimeout(6000);

  // Switch community dropdown
  const communitySelect = await page.$("select");
  if (communitySelect) {
    await communitySelect.selectOption({ index: 1 });
    await page.waitForTimeout(4000);
    await communitySelect.selectOption({ index: 0 });
    await page.waitForTimeout(4000);
  }
  await page.waitForTimeout(4000);

  // 2. SCENE 2: VOICE INTAKE ACTION (24s)
  recordMark("start_scene2_voice");
  const textarea = await page.$("textarea");
  if (textarea) {
    await textarea.click();
    await textarea.fill("On 100ft road near Metro Gate 2 there is a deep dangerous pothole causing accidents.");
    await page.waitForTimeout(6000);
  }

  // Click Submit / Analyze
  const submitBtn = await page.$("button:has-text('Submit'), button:has-text('Record'), button:has-text('Simulate')");
  if (submitBtn) {
    await submitBtn.click();
    await page.waitForTimeout(7000);
  }
  await page.waitForTimeout(9000);

  // 3. SCENE 3: LIVE GIS MAP & CONVERSATIONAL PIN (26s)
  recordMark("start_scene3_map");
  await page.goto("http://localhost:3000/#map", { waitUntil: "networkidle" });
  await page.waitForTimeout(5000);

  // Click on a pin or first grievance card to open drawer
  const pinOrCard = await page.$(".leaflet-marker-icon, button:has-text('View Details'), [data-testid='pin-marker']");
  if (pinOrCard) {
    await pinOrCard.click({ force: true });
    await page.waitForTimeout(4000);
  }

  // Ask question in drawer
  const askInput = await page.$("input[placeholder*='When will this be fixed']");
  if (askInput) {
    await askInput.fill("When will this be fixed?");
    await page.waitForTimeout(2000);
    const askBtn = await page.$("button:has-text('Ask')");
    if (askBtn) {
      await askBtn.click();
      await page.waitForTimeout(6000);
    }
  }
  await page.waitForTimeout(8000);

  // 4. SCENE 4: RESOLVER TASK DESK (20s)
  recordMark("start_scene4_resolver");
  await page.goto("http://localhost:3000/#resolver", { waitUntil: "networkidle" });
  await page.waitForTimeout(5000);

  const taskCard = await page.$("button:has-text('Inspect'), button:has-text('Update Status'), .cursor-pointer");
  if (taskCard) {
    await taskCard.hover();
    await page.waitForTimeout(5000);
  }
  await page.waitForTimeout(9000);

  // 5. SCENE 5: MOBILE OFFLINE SIMULATOR (20s)
  recordMark("start_scene5_simulator");
  await page.goto("http://localhost:3000/#simulator", { waitUntil: "networkidle" });
  await page.waitForTimeout(4000);

  // Toggle offline switch
  const offlineToggle = await page.$("input[type='checkbox'], button:has-text('Offline'), label:has-text('Offline')");
  if (offlineToggle) {
    await offlineToggle.click();
    await page.waitForTimeout(4000);
  }

  // Click submit in simulator
  const simSubmit = await page.$("button:has-text('Submit'), button:has-text('Queue Offline')");
  if (simSubmit) {
    await simSubmit.click();
    await page.waitForTimeout(4000);
  }

  // Toggle back online
  if (offlineToggle) {
    await offlineToggle.click();
    await page.waitForTimeout(4000);
  }
  await page.waitForTimeout(3000);

  // 6. SCENE 6: VOICE ADMIN STUDIO (20s)
  recordMark("start_scene6_admin");
  await page.goto("http://localhost:3000/#admin", { waitUntil: "networkidle" });
  await page.waitForTimeout(4000);

  const cmdChip = await page.$("button:has-text('Route Water'), button:has-text('SLA'), button:has-text('Ramesh')");
  if (cmdChip) {
    await cmdChip.click();
    await page.waitForTimeout(6000);
  }
  await page.waitForTimeout(9000);

  // 7. SCENE 7: MAP SWEEP OVERVIEW (12s)
  recordMark("start_scene7_map_sweep");
  await page.goto("http://localhost:3000/#map", { waitUntil: "networkidle" });
  await page.waitForTimeout(11000);

  recordMark("end_recording");
} catch (err) {
  console.error("Recording error:", err);
} finally {
  await page.waitForTimeout(500);
  fs.writeFileSync("/tmp/vaani_v1/marks.json", JSON.stringify(marks, null, 2));
  console.log("Saved marks to /tmp/vaani_v1/marks.json");

  await page.close();
  await context.close();
  await browser.close();
  console.log("Browser closed. Raw screen recording captured in", REC_DIR);
}
