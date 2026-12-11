import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await new Promise(r => setTimeout(r, 1500));
const vb = async () => p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const r=s.getBoundingClientRect(); return s.getAttribute("viewBox") + " rect=" + [r.x,r.y,r.width,r.height].map(Math.round).join(","); });
console.log("start", await vb(), "scroll", await p.evaluate(()=>scrollY));
await p.mouse.move(500, 550);
for (let i=0;i<12;i++){ await p.mouse.wheel({deltaY:-200}); await new Promise(r=>setTimeout(r,40)); }
await new Promise(r=>setTimeout(r,300));
console.log("wheel", await vb(), "scroll", await p.evaluate(()=>scrollY));
// plus button
for (let i=0;i<6;i++){ await p.evaluate(()=>{ const b=[...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Zoom in"); b.click(); }); await new Promise(r=>setTimeout(r,150)); }
console.log("plus", await vb());
await p.screenshot({path:"shots/d_plus.png"});
await b.close();
