
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const out = {};
for (const [w,h,tag] of [[1440,900,"d"],[390,844,"m"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  const errs=[]; p.on("pageerror", e=>errs.push(String(e))); p.on("console", m=>{ if(m.type()==="error") errs.push(m.text()); });
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1500));
  const res = {};
  const txt = async () => p.evaluate(() => document.body.innerText);
  const t0 = await txt();
  res.gapWord = (t0.match(/\bgaps?\b/gi) || []).length;
  res.howToRead = /HOW TO READ THIS ATLAS/i.test(t0);
  await p.evaluate(() => {
    const sc = document.createElement("script");
    sc.textContent = "window.__f=[];document.documentElement.__f=window.__f;var last=performance.now();(function loop(t){window.__f.push(t-last);last=t;requestAnimationFrame(loop)})(performance.now());";
    document.body.appendChild(sc);
  });
  const box = await p.evaluate(() => { const r=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
  const cx=box.x+box.w/2, cy=box.y+box.h/2;
  const vb = async () => p.evaluate(() => [...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getAttribute("viewBox"));
  const frames = async () => p.evaluate(() => { const arr = document.documentElement.__f || []; const f = arr.slice(3).sort((a,b)=>a-b); arr.length = 0; return { n: f.length, raw: arr.length, median: +(f[Math.floor(f.length/2)]||0).toFixed(1), p90: +(f[Math.floor(f.length*0.9)]||0).toFixed(1), max: +(f[f.length-1]||0).toFixed(1) }; });
  await frames();
  const v0 = await vb();
  await p.mouse.move(cx, cy); await p.mouse.down();
  for (let i=1;i<=40;i++){ await p.mouse.move(cx+i*4, cy+i*2); await new Promise(r=>setTimeout(r,8)); }
  const dragFrames = await frames();
  await p.mouse.up(); await new Promise(r=>setTimeout(r,300));
  const v1 = await vb();
  await p.mouse.move(cx, cy);
  for (let i=0;i<12;i++){ await p.mouse.wheel({deltaY:-120}); await new Promise(r=>setTimeout(r,16)); }
  const wheelFrames = await frames();
  await new Promise(r=>setTimeout(r,400));
  const v2 = await vb();
  res.drag = { moved: v0!==v1, frames: dragFrames }; res.wheel = { zoomed: v1!==v2, frames: wheelFrames };
  // + button to max
  await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click());
  await new Promise(r=>setTimeout(r,300));
  const plus = await p.$('button[aria-label="Zoom in"]');
  for (let i=0;i<14;i++){ await plus.click(); await new Promise(r=>setTimeout(r,60)); }
  res.plusMaxVB = await vb();
  // land under viewport centre? sample relief pixel colour
  res.plusCentre = await p.evaluate(() => {
    const img = document.querySelector('img[src*="relief"]'); const ir = img.getBoundingClientRect();
    const sv = [...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getBoundingClientRect();
    const c = document.createElement("canvas"); c.width = img.naturalWidth; c.height = img.naturalHeight; const g = c.getContext("2d"); g.drawImage(img, 0, 0);
    const px = (sx, sy) => { const x = Math.round((sx - ir.left) / ir.width * img.naturalWidth), y = Math.round((sy - ir.top) / ir.height * img.naturalHeight); const d = g.getImageData(Math.max(0,Math.min(c.width-1,x)), Math.max(0,Math.min(c.height-1,y)), 1, 1).data; return [d[0],d[1],d[2]]; };
    const mx = sv.left + sv.width/2, my = sv.top + sv.height/2;
    const pts = [[mx,my],[mx-sv.width*0.3,my],[mx+sv.width*0.3,my],[mx,my-sv.height*0.3],[mx,my+sv.height*0.3]];
    return pts.map(q => px(q[0],q[1]));
  });
  await p.screenshot({ path: "shots/r5_plus_" + tag + ".png" });
  // somali birthplace
  await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click());
  const inp = await p.$("input"); await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type("Somali"); await new Promise(r=>setTimeout(r,300));
  await p.evaluate(() => { const el=[...document.querySelectorAll("[role=button]")].find(e=>/al-Ṣūmālī/.test(e.textContent)); el && el.click(); });
  await new Promise(r=>setTimeout(r,1200));
  res.ogaden = await p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const sr=s.getBoundingClientRect(); const g=s.querySelector('[data-city="ogaden"]'); if(!g) return "no marker"; const r=g.getBoundingClientRect(); return { inFrame: r.x>=sr.x && r.right<=sr.right && r.y>=sr.y && r.bottom<=sr.bottom }; });
  const t1 = await txt();
  const i = t1.search(/PLACES NAMED/i);
  res.places = t1.slice(i, i+200).replace(/\n+/g," | ");
  res.gapWordAfter = (t1.match(/\bgaps?\b/gi) || []).length;
  res.overflowX = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
  await p.evaluate(() => window.scrollTo(0, 0)); await new Promise(r=>setTimeout(r,200));
  await p.screenshot({ path: "shots/final2_" + tag + ".png" });
  res.errs = errs;
  out[tag] = res; await p.close();
}
console.log(JSON.stringify(out,null,1));
await b.close();
