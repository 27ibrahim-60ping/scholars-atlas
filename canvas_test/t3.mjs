import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const res = {};
for (const [w,h,tag] of [[1440,900,"d"],[390,844,"m"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 3, hasTouch: true, isMobile: w<900 });
  const errs=[]; p.on("pageerror", e=>errs.push(String(e))); p.on("console", m=>{ if(m.type()==="error") errs.push(m.text()); });
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1500));
  const vb = async () => p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); return s.getAttribute("viewBox"); });
  const box = await p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const r=s.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
  if (w<900) { await p.evaluate((y)=>window.scrollTo(0,y), box.y - 10); await new Promise(r=>setTimeout(r,400)); }
  const box2 = await p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const r=s.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
  const cx=box2.x+box2.w/2, cy=box2.y+box2.h/2;
  const r0 = await vb();
  // pinch via CDP touch
  const cdp = await p.target().createCDPSession();
  const touch = async (type, pts) => cdp.send("Input.dispatchTouchEvent", { type, touchPoints: pts });
  await touch("touchStart", [{x: cx-30, y: cy, id:1},{x: cx+30, y: cy, id:2}]);
  for (let i=1;i<=10;i++){ await touch("touchMove", [{x: cx-30-i*12, y: cy, id:1},{x: cx+30+i*12, y: cy, id:2}]); await new Promise(r=>setTimeout(r,20)); }
  await touch("touchEnd", []);
  await new Promise(r=>setTimeout(r,300));
  const r1 = await vb();
  // touch drag
  await touch("touchStart", [{x: cx, y: cy, id:1}]);
  for (let i=1;i<=10;i++){ await touch("touchMove", [{x: cx+i*10, y: cy+i*5, id:1}]); await new Promise(r=>setTimeout(r,20)); }
  await touch("touchEnd", []);
  await new Promise(r=>setTimeout(r,300));
  const r2 = await vb();
  res[tag] = { before: r0, afterPinch: r1, afterTouchDrag: r2, errs };
  await p.screenshot({ path: "shots/" + tag + "_pinch.png" });
  // max zoom via wheel
  await p.mouse.move(cx, cy);
  for (let i=0;i<30;i++){ await p.mouse.wheel({deltaY:-300}); await new Promise(r=>setTimeout(r,20)); }
  await new Promise(r=>setTimeout(r,400));
  res[tag].maxZoom = await vb();
  await p.screenshot({ path: "shots/" + tag + "_maxzoom.png" });
  await p.close();
}
console.log(JSON.stringify(res,null,1));
await b.close();
