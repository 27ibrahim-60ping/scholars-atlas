
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const out = {};
for (const [w,h,tag] of [[1440,900,"d"],[390,844,"m"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1500));
  const res = {};
  await p.evaluate(() => { const sc = document.createElement("script"); sc.textContent = "document.documentElement.__f=[];var last=performance.now();(function loop(t){document.documentElement.__f.push(t-last);last=t;requestAnimationFrame(loop)})(performance.now());"; document.body.appendChild(sc); });
  const vb = async () => p.evaluate(() => [...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getAttribute("viewBox"));
  const frames = async () => p.evaluate(() => { const arr = document.documentElement.__f || []; const f = arr.slice(2).sort((a,b)=>a-b); arr.length = 0; return { n: f.length, median: f.length? +f[Math.floor(f.length/2)].toFixed(1):null, p90: f.length? +f[Math.floor(f.length*0.9)].toFixed(1):null, max: f.length? +f[f.length-1].toFixed(1):null }; });
  const box = await p.evaluate(() => { const r=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
  const cx=box.x+box.w/2, cy=box.y+box.h/2;
  await new Promise(r=>setTimeout(r,300)); await frames();
  await p.mouse.move(cx, cy); await p.mouse.down();
  for (let i=1;i<=40;i++){ await p.mouse.move(cx-i*3, cy-i*1.5); await new Promise(r=>setTimeout(r,8)); }
  res.dragFrames = await frames();
  await p.mouse.up(); await new Promise(r=>setTimeout(r,300));
  await p.mouse.move(cx, cy);
  for (let i=0;i<10;i++){ await p.mouse.wheel({deltaY:-150}); await new Promise(r=>setTimeout(r,16)); }
  res.wheelFrames = await frames();
  await new Promise(r=>setTimeout(r,400));
  // home then + to max
  await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click());
  await new Promise(r=>setTimeout(r,400));
  res.homeVB = await vb();
  const plus = await p.$('button[aria-label="Zoom in"]');
  for (let i=0;i<12;i++){ await plus.click(); await new Promise(r=>setTimeout(r,80)); }
  res.plusMaxVB = await vb();
  await p.screenshot({ path: "shots/r5b_plus_" + tag + ".png" });
  res.nav = await p.evaluate(() => { const n = document.querySelector("nav.atl-nav"); return { scrollW: n.scrollWidth, clientW: n.clientWidth }; });
  out[tag] = res; await p.close();
}
console.log(JSON.stringify(out,null,1));
await b.close();
