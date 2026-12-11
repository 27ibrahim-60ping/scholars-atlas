
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage();
await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
await p.evaluateOnNewDocument(() => { window.__draws=0; const o=CanvasRenderingContext2D.prototype.clearRect; CanvasRenderingContext2D.prototype.clearRect=function(...a){window.__draws++; return o.apply(this,a)}; });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await new Promise(r => setTimeout(r, 2500));
const cdp = await p.createCDPSession();
await cdp.send("Emulation.setCPUThrottlingRate", { rate: 6 });
const box = await p.evaluate(() => { const r=document.querySelector("[data-city]").ownerSVGElement.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height, tr: document.querySelector("[data-city]").ownerSVGElement.parentElement.style.transform}; });
console.log(JSON.stringify(box));
const cx=box.x+box.w/2, cy=box.y+box.h/2;
await p.evaluate(()=>{window.__draws=0});
await p.mouse.move(cx, cy); await p.mouse.down();
for (let i=1;i<=90;i++){ await p.mouse.move(cx+Math.sin(i/9)*140 - i*1.5, cy+Math.cos(i/9)*60 + i*0.5); await new Promise(r=>setTimeout(r,16)); }
console.log("draws during drag", await p.evaluate(()=>window.__draws), await p.evaluate(()=>document.querySelector("[data-city]").ownerSVGElement.parentElement.style.transform));
await p.mouse.up(); await new Promise(r=>setTimeout(r,800));
console.log("draws after up", await p.evaluate(()=>window.__draws));
await b.close();
