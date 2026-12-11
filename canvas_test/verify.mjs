
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
const errs=[]; p.on("pageerror", e=>errs.push(String(e)));
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await sleep(1800);
const out = {};
const stageT = () => p.evaluate(() => { const st=document.querySelector("[data-city]").ownerSVGElement.parentElement; const t=st.style.transform; const m=t.match(/translate3d\((-?[\d.e-]+)px, ?(-?[\d.e-]+)px, 0px\) scale\((-?[\d.e-]+)\)/); return m? {x:+m[1], y:+m[2], k:+m[3]} : {x:0,y:0,k:1}; });
const vpBox = await p.evaluate(() => { const r=document.querySelector("[data-city]").ownerSVGElement.parentElement.parentElement.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
const cx=vpBox.x+vpBox.w/2, cy=vpBox.y+vpBox.h/2;
// (a)+(b) 1:1 and no threshold
await p.mouse.move(cx, cy); await p.mouse.down();
await p.mouse.move(cx+1, cy); await sleep(40); const t1 = await stageT();
await p.mouse.move(cx+30, cy+12); await sleep(40); const t2 = await stageT();
await p.mouse.move(cx+120, cy-45); await sleep(40); const t3 = await stageT();
out.drag = { after1px: t1, after30_12: t2, after120_m45: t3 };
await p.mouse.up(); await sleep(400);
const vb1 = await p.evaluate(() => document.querySelector("[data-city]").ownerSVGElement.getAttribute("viewBox"));
out.afterRelease = { stageTransform: await stageT(), viewBox: vb1 };
// map-unit shift check: viewBox origin shift * scale = 120 css px?
// (c) wheel
async function wheel(dy, mode){
  const before = await stageT();
  await p.evaluate((x,y,dy,mode)=>{ const el=document.querySelector("[data-city]").ownerSVGElement.parentElement.parentElement; el.dispatchEvent(new WheelEvent("wheel",{deltaY:dy,deltaMode:mode,clientX:x,clientY:y,bubbles:true,cancelable:true})); }, cx+150, cy-60, dy, mode);
  await sleep(40);
  const t = await stageT();
  // fixed point: cursor in viewport coords
  const px = 150 + vpBox.w/2, py = -60 + vpBox.h/2;
  return { k: +t.k.toFixed(4), expected: +Math.exp(-dy*(mode===1?33:1)*0.002).toFixed(4), anchorErr: [ +(t.k*px + t.x - px).toFixed(2), +(t.k*py + t.y - py).toFixed(2) ] };
}
await sleep(300);
out.wheelPixels = await wheel(-100, 0); await sleep(400);
out.wheelLines = await wheel(-3, 1); await sleep(400);
// (e) + button
await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click()); await sleep(400);
const w0 = await p.evaluate(() => +document.querySelector("[data-city]").ownerSVGElement.getAttribute("viewBox").split(" ")[2]);
const plus = await p.$('button[aria-label="Zoom in"]'); await plus.click(); await sleep(60);
const w1 = await p.evaluate(() => +document.querySelector("[data-city]").ownerSVGElement.getAttribute("viewBox").split(" ")[2]);
const anim = await p.evaluate(() => { const st=document.querySelector("[data-city]").ownerSVGElement.parentElement; return { stageTransition: getComputedStyle(st).transitionDuration, reliefTransition: getComputedStyle(st.firstElementChild).transitionDuration }; });
out.plus = { ratio: +(w0/w1).toFixed(3), msUntilApplied: "<=60 (read 60ms after click)", ...anim };
await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click()); await sleep(400);
// (d) marker click latency + hover
const mk = await p.evaluate(() => { const g=document.querySelector('[data-city="makkah"]'); const r=g.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2}; });
await p.mouse.move(mk.x, mk.y); await sleep(100);
out.markerHoverRing = await p.evaluate(() => getComputedStyle(document.querySelector('[data-city="makkah"] .atl-ring')).opacity);
const t0 = Date.now();
await p.mouse.click(mk.x, mk.y);
await p.waitForFunction(() => /scholars linked to/i.test(document.body.innerText), {timeout:3000});
out.markerClickMs = Date.now()-t0;
await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>/Directory/.test(b.textContent))?.click()); await sleep(300);
const row = await p.$(".atl-row"); await row.hover();
const t2h = Date.now();
await p.waitForFunction(() => [...document.querySelectorAll("svg text")].some(t=>/, d\. \d+/.test(t.textContent)), {timeout:2000});
out.rowHoverFlagMs = Date.now()-t2h;
out.errs = errs;
console.log(JSON.stringify(out,null,1));
await b.close();
