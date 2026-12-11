
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const out = {};
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
for (const [w,h,tag] of [[1440,900,"d"],[1000,800,"n"],[390,844,"m"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  const errs=[]; p.on("pageerror", e=>errs.push(String(e))); p.on("console", m=>{ if(m.type()==="error") errs.push(m.text()); });
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await sleep(1800);
  const res = {};
  const txt = async () => p.evaluate(() => document.body.innerText);
  const svgOf = () => document.querySelector("[data-city]").ownerSVGElement;
  // + to max
  const plus = await p.$('button[aria-label="Zoom in"]');
  for (let i=0;i<12;i++){ await plus.click(); await sleep(60); }
  res.plusVB = await p.evaluate(() => { const s=document.querySelector("[data-city]").ownerSVGElement; return s.getAttribute("viewBox"); });
  await p.screenshot({ path: "shots/f3_plus_" + tag + ".png" });
  await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click());
  await sleep(500);
  // drag then tap a city
  const box = await p.evaluate(() => { const r=document.querySelector("[data-city]").ownerSVGElement.parentElement.parentElement.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
  const cx=box.x+box.w/2, cy=box.y+box.h/2;
  await p.mouse.move(cx, cy); await p.mouse.down();
  for (let i=1;i<=20;i++){ await p.mouse.move(cx+i*8, cy+i*3); await sleep(10); }
  res.duringTransform = await p.evaluate(() => document.querySelector("[data-city]").ownerSVGElement.parentElement.style.transform);
  await p.mouse.up(); await sleep(500);
  res.afterTransform = await p.evaluate(() => document.querySelector("[data-city]").ownerSVGElement.parentElement.style.transform);
  // tap marker
  const tapped = await p.evaluate(() => { const g=document.querySelector('[data-city="makkah"]'); if(!g) return null; const r=g.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2}; });
  if (tapped) { await p.mouse.click(tapped.x, tapped.y); await sleep(500); }
  res.cityOpened = /scholars linked to/i.test(await txt());
  await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>/Directory/.test(b.textContent))?.click());
  await sleep(300);
  // hover a directory row
  if (w >= 900) {
    const row = await p.$(".atl-row");
    await row.hover(); await sleep(300);
    res.hover = await p.evaluate(() => { const g=document.querySelector("g[style*='display']"); const flags=[...document.querySelectorAll("svg text")].filter(t=>/, d\. \d+/.test(t.textContent)).map(t=>t.textContent); return { flags, pulses: document.querySelectorAll("circle[style*='pulse']").length }; });
    await p.mouse.move(5,5); await sleep(200);
  }
  // select al-Somali
  const inp = await p.$("input"); await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type("Somali"); await sleep(300);
  await p.evaluate(() => { const el=[...document.querySelectorAll("[role=button]")].find(e=>/al-Ṣūmālī/.test(e.textContent)); el && el.click(); });
  await sleep(1300);
  res.ogaden = await p.evaluate(() => { const s=document.querySelector("[data-city]").ownerSVGElement; const g=s.querySelector('[data-city="ogaden"]'); if(!g) return "no marker"; const r=g.getBoundingClientRect(); const vp=s.parentElement.parentElement.getBoundingClientRect(); return r.x>=vp.x && r.right<=vp.right && r.y>=vp.y && r.bottom<=vp.bottom; });
  // legend vs buttons overlap
  res.overlap = await p.evaluate(() => {
    const btn=document.querySelector('button[aria-label="Zoom in"]').parentElement.getBoundingClientRect();
    const leg=[...document.querySelectorAll("div")].find(d=>getComputedStyle(d).position==="absolute" && /^Key/.test(d.textContent) && d.children.length<=2 && d.textContent.length<200);
    if(!leg) return "no legend (collapsed)";
    const l=leg.getBoundingClientRect();
    const hit = !(l.right<btn.left||l.left>btn.right||l.bottom<btn.top||l.top>btn.bottom);
    return { hit, legend:[Math.round(l.left),Math.round(l.top),Math.round(l.right),Math.round(l.bottom)], buttons:[Math.round(btn.left),Math.round(btn.top),Math.round(btn.right),Math.round(btn.bottom)] };
  });
  res.gapWord = ((await txt()).match(/\bgaps?\b/gi)||[]).length;
  res.overflowX = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
  await p.evaluate(() => window.scrollTo(0,0)); await sleep(300);
  await p.screenshot({ path: "shots/final3_" + tag + ".png" });
  // all-periods legend state too
  await p.evaluate(() => { [...document.querySelectorAll("button")].find(b=>/Directory/.test(b.textContent))?.click(); });
  await sleep(500);
  res.overlapAll = await p.evaluate(() => {
    const btn=document.querySelector('button[aria-label="Zoom in"]').parentElement.getBoundingClientRect();
    const leg=[...document.querySelectorAll("div")].find(d=>getComputedStyle(d).position==="absolute" && /^Key/.test(d.textContent) && d.textContent.length<200);
    if(!leg) return "no legend (collapsed)";
    const l=leg.getBoundingClientRect();
    return { hit: !(l.right<btn.left||l.left>btn.right||l.bottom<btn.top||l.top>btn.bottom) };
  });
  res.errs = errs; out[tag]=res; await p.close();
}
console.log(JSON.stringify(out,null,1));
await b.close();
