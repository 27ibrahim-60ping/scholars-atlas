
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const out = {};
async function run(w, h, tag) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  const errs = []; p.on("pageerror", e => errs.push(String(e))); p.on("console", m => { if (m.type()==="error") errs.push(m.text()); });
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1500));
  await p.screenshot({ path: "shots/" + tag + "_home.png" });
  const txt = async () => p.evaluate(() => document.body.innerText);
  const res = {};
  const t0 = await txt();
  res.unverifiedVisible = (t0.match(/unverified|not verified|†/gi) || []).length;
  res.header = t0.match(/\n(\d+)\nIN SIYAR\n(\d+)\nOTHER SOURCES\n(\d+)\nPLACES/i)?.slice(1) ?? null;
  const inp = await p.$("input");
  const dirNames = async () => p.evaluate(() => [...document.querySelectorAll("[role=button]")].map(e => e.textContent.trim().slice(0, 60)).filter(Boolean));
  for (const q of ["Muhammad Aman Jaami", "Muhammad Adam Ithiopi", "albani", "Uthaymeen", "Ibn Baaz", "Muqbil Wadi'i", "Abdul Wahhab", "Ibn Taymiyya", "Badee'uddin", "Harar", "zzzz"]) {
    await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await new Promise(r => setTimeout(r, 200));
    const t = await txt();
    const m = t.match(/(\d+) of (\d+)|\b(\d+) names/);
    const names = await p.evaluate(() => [...document.querySelectorAll("aside [role=button], [role=button]")].map(e => (e.querySelector("span")?.textContent || "")).filter(Boolean).slice(0, 6));
    res["q:" + q] = { count: m?.[0], names };
  }
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace");
  // tabs
  const tabs = await p.evaluate(() => [...document.querySelectorAll("nav button")].map(e => e.textContent.trim()));
  res.tabs = tabs;
  // map viewport box
  const vpBox = await p.evaluate(() => { const svgs = [...document.querySelectorAll("svg")].filter(s => s.querySelector("[data-city]")); const r = svgs[0].parentElement.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height, vb: svgs[0].getAttribute("viewBox") }; });
  res.vp = vpBox;
  const vb = async () => p.evaluate(() => { const svgs = [...document.querySelectorAll("svg")].filter(s => s.querySelector("[data-city]")); return svgs[0].getAttribute("viewBox"); });
  // drag at default zoom
  const cx = vpBox.x + vpBox.w / 2, cy = vpBox.y + vpBox.h / 2;
  const v0 = await vb();
  await p.mouse.move(cx, cy); await p.mouse.down();
  for (let i = 1; i <= 10; i++) { await p.mouse.move(cx + i * 12, cy + i * 6); await new Promise(r => setTimeout(r, 16)); }
  await p.mouse.up(); await new Promise(r => setTimeout(r, 200));
  const v1 = await vb();
  res.dragDefault = { before: v0, after: v1 };
  await p.screenshot({ path: "shots/" + tag + "_drag.png" });
  // wheel zoom in
  await p.mouse.move(cx, cy);
  for (let i = 0; i < 12; i++) { await p.mouse.wheel({ deltaY: -200 }); await new Promise(r => setTimeout(r, 40)); }
  await new Promise(r => setTimeout(r, 300));
  res.wheel = await vb();
  await p.screenshot({ path: "shots/" + tag + "_zoom.png" });
  // drag while zoomed
  const v2 = await vb();
  await p.mouse.move(cx, cy); await p.mouse.down();
  for (let i = 1; i <= 10; i++) { await p.mouse.move(cx - i * 15, cy - i * 8); await new Promise(r => setTimeout(r, 16)); }
  await p.mouse.up(); await new Promise(r => setTimeout(r, 200));
  res.dragZoomed = { before: v2, after: await vb() };
  // city tap via pointer
  res.cityTap = await (async () => {
    const pt = await p.evaluate(() => { const g = [...document.querySelectorAll("[data-city]")].find(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.x > 0 && r.y > 0 && r.x < innerWidth && r.y < innerHeight; }); if (!g) return null; const r = g.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, k: g.getAttribute("data-city") }; });
    if (!pt) return null;
    await p.mouse.click(pt.x, pt.y); await new Promise(r => setTimeout(r, 800));
    const t = await txt();
    return { k: pt.k, panel: (t.match(/(\d+) scholars linked to the city/) || t.match(/Places named in the entry/) || [null])[0] };
  })();
  await p.screenshot({ path: "shots/" + tag + "_citytap.png" });
  res.errs = errs;
  out[tag] = res; await p.close();
}
import fs from "fs"; fs.mkdirSync("shots", { recursive: true });
await run(1440, 900, "d"); await run(390, 844, "m");
console.log(JSON.stringify(out, null, 1));
await b.close();
