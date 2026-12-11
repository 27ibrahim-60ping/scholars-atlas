import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await new Promise(r => setTimeout(r, 1500));
const info = async () => p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const r=s.getBoundingClientRect(); const img=s.parentElement.querySelector("img"); const ir=img?img.getBoundingClientRect():null; return { vb: s.getAttribute("viewBox"), svg:[r.x,r.y,r.width,r.height].map(Math.round), img: ir?[ir.x,ir.y,ir.width,ir.height].map(Math.round):null, src: img? img.getAttribute("src"):null }; });
const box = await info();
const cx=box.svg[0]+box.svg[2]/2, cy=box.svg[1]+box.svg[3]/2;
const log=[await info()];
for (let k=0;k<6;k++){ for (let i=0;i<5;i++){ await p.mouse.wheel({deltaY:-300}); await new Promise(r=>setTimeout(r,20)); } await new Promise(r=>setTimeout(r,200)); log.push(await info()); }
console.log(JSON.stringify(log,null,0));
await b.close();
