
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const out = {};
for (const [w,h,tag] of [[1440,900,"d"],[390,844,"m"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  const errs=[]; p.on("pageerror", e=>errs.push(String(e)));
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1500));
  const res = {};
  const txt = async () => p.evaluate(() => document.body.innerText);
  const vb = async () => p.evaluate(() => [...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getAttribute("viewBox"));
  const plus = await p.$('button[aria-label="Zoom in"]');
  for (let i=0;i<12;i++){ await plus.click(); await new Promise(r=>setTimeout(r,70)); }
  res.plusMaxVB = await vb();
  const v = res.plusMaxVB.split(" ").map(Number);
  res.centre = [+(v[0]+v[2]/2).toFixed(1), +(v[1]+v[3]/2).toFixed(1)];
  res.plusShotLand = await p.evaluate(() => {
    const img = document.querySelector('img[src*="relief"]'); const ir = img.getBoundingClientRect();
    const sv = [...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getBoundingClientRect();
    const c = document.createElement("canvas"); c.width = img.naturalWidth; c.height = img.naturalHeight; const g = c.getContext("2d"); g.drawImage(img, 0, 0);
    const x = Math.round((sv.left + sv.width/2 - ir.left) / ir.width * img.naturalWidth), y = Math.round((sv.top + sv.height/2 - ir.top) / ir.height * img.naturalHeight);
    const d = g.getImageData(x, y, 1, 1).data; return [d[0],d[1],d[2]];
  });
  await p.screenshot({ path: "shots/r5c_plus_" + tag + ".png" });
  await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click());
  const inp = await p.$("input"); await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type("Somali"); await new Promise(r=>setTimeout(r,300));
  await p.evaluate(() => { const el=[...document.querySelectorAll("[role=button]")].find(e=>/al-Ṣūmālī/.test(e.textContent)); el && el.click(); });
  await new Promise(r=>setTimeout(r,1200));
  res.ogaden = await p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const sr=s.getBoundingClientRect(); const g=s.querySelector('[data-city="ogaden"]'); if(!g) return "no marker"; const r=g.getBoundingClientRect(); return r.x>=sr.x && r.right<=sr.right && r.y>=sr.y && r.bottom<=sr.bottom; });
  const t = await txt();
  res.approx = /born \(approximate\)/i.test(t);
  res.gapWord = (t.match(/\bgaps?\b/gi) || []).length;
  res.howToRead = /how to read this atlas/i.test(t);
  res.nav = await p.evaluate(() => { const n = document.querySelector("nav.atl-nav"); return [n.scrollWidth, n.clientWidth]; });
  res.overflowX = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
  await p.evaluate(() => window.scrollTo(0, 0)); await new Promise(r=>setTimeout(r,300));
  await p.screenshot({ path: "shots/final2_" + tag + ".png" });
  res.errs = errs;
  out[tag] = res; await p.close();
}
console.log(JSON.stringify(out));
await b.close();
