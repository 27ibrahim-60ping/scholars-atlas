
import puppeteer from "puppeteer-core";
import fs from "fs";
const tag = process.argv[2] || "run";
const rate = +(process.argv[3] || 6);
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files","--enable-precise-memory-info"], headless: "new" });
const p = await b.newPage();
await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
const errs=[]; p.on("pageerror", e=>errs.push(String(e)));
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await new Promise(r => setTimeout(r, 2500));
const cdp = await p.createCDPSession();
await cdp.send("Emulation.setCPUThrottlingRate", { rate });
await p.evaluate(() => {
  const sc = document.createElement("script");
  sc.textContent = "window.__f=[];window.__ev=[];window.__lag=[];window.__rec=false;var last=performance.now();(function loop(t){ if(window.__rec){window.__f.push(t-last); if(window.__ev.length){ var e=window.__ev; window.__lag.push(t-e[0]); window.__ev=[]; }} last=t; requestAnimationFrame(loop)})(performance.now()); document.addEventListener('pointermove',function(e){ if(window.__rec) window.__ev.push(e.timeStamp)},true); document.addEventListener('wheel',function(e){ if(window.__rec) window.__ev.push(e.timeStamp)},true);";
  document.body.appendChild(sc);
});
const box = await p.evaluate(() => { const r=document.querySelector("[data-city]").ownerSVGElement.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
const cx=box.x+box.w/2, cy=box.y+box.h/2;
const stats = (a) => { a=a.slice().sort((x,y)=>x-y); const n=a.length; if(!n) return null; const q=(f)=>+a[Math.min(n-1,Math.floor(n*f))].toFixed(1); return { n, median:q(0.5), p90:q(0.9), max:+a[n-1].toFixed(1), mean:+(a.reduce((s,x)=>s+x,0)/n).toFixed(1) }; };
async function traced(fn) {
  await cdp.send("Tracing.start", { traceConfig: { includedCategories: ["devtools.timeline","disabled-by-default-devtools.timeline","cc","viz","gpu","benchmark"], recordMode:"recordAsMuchAsPossible" } });
  const events=[]; cdp.on("Tracing.dataCollected", d=>events.push(...d.value));
  const done = new Promise(r=>cdp.once("Tracing.tracingComplete", r));
  await p.evaluate(()=>{window.__f=[];window.__lag=[];window.__ev=[];window.__rec=true;});
  const t0=Date.now();
  await fn();
  const wall=Date.now()-t0; globalThis.__lastEvents=events;
  await new Promise(r=>setTimeout(r,200));
  const res = await p.evaluate(()=>{window.__rec=false; return {f:window.__f.slice(1), lag:window.__lag.slice()}});
  await cdp.send("Tracing.end"); await done; cdp.removeAllListeners("Tracing.dataCollected");
  const sum=(name, pred)=>{ let s=0,n=0; for(const e of events){ if(e.name===name && e.ph==="X" && (!pred||pred(e))){ s+=e.dur||0; n++; } } return {n, ms:+(s/1000).toFixed(0)}; };
  const draws = events.filter(e=>e.name==="DrawFrame" || e.name==="Display::DrawAndSwap").length;
  const frames = events.filter(e=>e.name==="DrawFrame").length;
  return { wallMs: wall, rAF: stats(res.f), inputToRafLagMs: stats(res.lag), trace: { drawFrames: frames, drawAndSwap: events.filter(e=>e.name==="Display::DrawAndSwap").length, raster: sum("RasterTask"), paint: sum("Paint"), layerize: sum("Layerize"), commit: sum("Commit"), updateLayoutTree: sum("UpdateLayoutTree"), layout: sum("Layout"), evalScript: sum("FunctionCall"), imgDecode: sum("ImageDecodeTask"), prePaint: sum("PrePaint") } };
}
const out = { tag, rate };
out.drag = await traced(async () => {
  await p.mouse.move(cx, cy); await p.mouse.down();
  for (let i=1;i<=90;i++){ await p.mouse.move(cx+Math.sin(i/9)*140 - i*1.5, cy+Math.cos(i/9)*60 + i*0.5); await new Promise(r=>setTimeout(r,16)); }
  await p.mouse.up();
});
await new Promise(r=>setTimeout(r,500));
out.wheel = await traced(async () => {
  await p.mouse.move(cx, cy);
  for (let i=0;i<40;i++){ await p.mouse.wheel({deltaY: i<20 ? -60 : 60}); await new Promise(r=>setTimeout(r,16)); }
});
await new Promise(r=>setTimeout(r,600));
// gesture-end cost: time for state to commit after mouseup
out.endCommit = await p.evaluate(async () => {
  const svg=document.querySelector("[data-city]").ownerSVGElement; const r=svg.getBoundingClientRect();
  const t0=performance.now();
  svg.parentElement.dispatchEvent(new WheelEvent("wheel",{deltaY:-200,clientX:r.x+r.width/2,clientY:r.y+r.height/2,bubbles:true,cancelable:true}));
  return await new Promise(res=>{ let n=0; const chk=()=>{ n++; if(n>200) return res(-1); const vb=document.querySelector("[data-city]").ownerSVGElement.getAttribute("viewBox"); if(window.__vb0===undefined){window.__vb0=vb;} requestAnimationFrame(chk); }; chk(); setTimeout(()=>res(performance.now()-t0),600); });
});
out.errs=errs; fs.writeFileSync("/tmp/ev_"+tag+".json", JSON.stringify(globalThis.__lastEvents.map(e=>({n:e.name,ph:e.ph,d:e.dur,t:e.tid,c:e.cat}))));
console.log(JSON.stringify(out,null,1));
fs.writeFileSync("/tmp/perf_"+tag+".json", JSON.stringify(out));
await b.close();
