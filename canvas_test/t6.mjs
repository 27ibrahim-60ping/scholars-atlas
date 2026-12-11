import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await new Promise(r => setTimeout(r, 1500));
const info = async () => p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const img=s.parentElement.querySelector("img"); const ir=img.getBoundingClientRect(); const sr=s.getBoundingClientRect(); const cs=getComputedStyle(img); return { vb: s.getAttribute("viewBox"), img:[ir.x-sr.x, ir.y-sr.y, ir.width, ir.height].map(Math.round), attrW: img.getAttribute("width"), styleW: img.style.width, nat: img.naturalWidth+"x"+img.naturalHeight, complete: img.complete }; });
console.log("start", JSON.stringify(await info()));
await p.mouse.move(500, 550);
for (let i=0;i<8;i++){ await p.mouse.wheel({deltaY:-200}); await new Promise(r=>setTimeout(r,40)); }
await new Promise(r=>setTimeout(r,300));
console.log("wheel", JSON.stringify(await info()));
for (let i=0;i<3;i++){ await p.evaluate(()=>{ const b=[...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Zoom in"); b.click(); }); await new Promise(r=>setTimeout(r,150)); }
console.log("plus", JSON.stringify(await info()));
await b.close();
