
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const out = {};
async function run(w, h, tag) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  const errs = []; p.on("pageerror", e => errs.push(String(e))); p.on("console", m => { if (m.type()==="error") errs.push(m.text()); });
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1200));
  await p.screenshot({ path: "shots/" + tag + "_home.png" });
  await p.screenshot({ path: "shots/" + tag + "_full.png", fullPage: true });
  const fonts = await p.evaluate(async () => { await document.fonts.ready; return ["Atlas Cormorant","Atlas Cormorant SC","Atlas Amiri"].map(f => f + ":" + document.fonts.check("16px '" + f + "'")); });
  const txt = async () => p.evaluate(() => document.body.innerText);
  const clickText = async (t, sel="[role=button],button") => p.evaluate((t, sel) => { const el = [...document.querySelectorAll(sel)].find(e => e.textContent.includes(t)); if (el) { el.click(); return true; } return false; }, t, sel);
  const res = { fonts, errs };
  // search
  const inp = await p.$("input"); 
  for (const q of ["albani", "ابن تيمية", "Baghdad", "ghudayyan", "zzzz"]) { await inp.click({ clickCount: 3 }); await inp.type(q); await new Promise(r => setTimeout(r, 150)); res["q:" + q] = (await txt()).match(/(\d+) of 147|147 names/)?.[0] ?? "none"; }
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace");
  // periods
  for (const t of ["Early", "Middle", "Later", "All periods"]) { await p.evaluate((t) => { const el = [...document.querySelectorAll("nav button")].find(e => e.textContent.includes(t)); el && el.click(); }, t); await new Promise(r => setTimeout(r, 200)); res["p:" + t] = (await txt()).match(/(\d+) of 147|147 names/)?.[0]; }
  // select scholar
  res.sel = await clickText("Aḥmad ibn Ḥanbal");
  await new Promise(r => setTimeout(r, 1300));
  res.selText = (await txt()).includes("Places named in the entry");
  res.paths = await p.evaluate(() => document.querySelectorAll("svg path[stroke-dasharray]").length);
  await p.evaluate(() => window.scrollTo(0,0));
  await p.screenshot({ path: "shots/" + tag + "_sel.png" });
  if (w < 900) await p.screenshot({ path: "shots/" + tag + "_selfull.png", fullPage: true });
  await clickText("Next ›"); await new Promise(r => setTimeout(r, 900)); res.next = (await txt()).match(/Places named/) ? "ok" : "fail";
  await clickText("← Directory"); await new Promise(r => setTimeout(r, 900));
  // select a modern with many places
  await clickText("Muḥammad ibn ʿAbd Allāh al-Ṣūmālī"); await new Promise(r => setTimeout(r, 1300));
  await p.screenshot({ path: "shots/" + tag + "_sel2.png" });
  await clickText("← Directory"); await new Promise(r => setTimeout(r, 900));
  // click a city marker (Baghdad)
  res.city = await p.evaluate(() => { const g = [...document.querySelectorAll("svg g")].find(e => e.querySelector("title")?.textContent.startsWith("Baghdād")); if (!g) return false; g.dispatchEvent(new MouseEvent("click", { bubbles: true })); return true; });
  await new Promise(r => setTimeout(r, 900)); res.cityPanel = (await txt()).match(/(\d+) scholars linked to the city/)?.[0];
  await p.screenshot({ path: "shots/" + tag + "_city.png" });
  // Later period + Najd zoom
  await clickText("← Directory"); await p.evaluate(() => { const el = [...document.querySelectorAll("nav button")].find(e => e.textContent.includes("Later")); el && el.click(); }); await new Promise(r => setTimeout(r, 400));
  for (let i=0;i<0;i++){}
  await p.screenshot({ path: "shots/" + tag + "_later.png" });
  res.errs = errs;
  out[tag] = res; await p.close();
}
import fs from "fs"; fs.mkdirSync("shots", { recursive: true });
await run(1440, 900, "d"); await run(390, 844, "m");
console.log(JSON.stringify(out, null, 1));
await b.close();
