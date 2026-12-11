import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await new Promise(r => setTimeout(r, 1500));
const vb = async () => p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const w=s.parentElement; return s.getAttribute("viewBox")+" | svg "+s.getBoundingClientRect().width.toFixed(0)+"x"+s.getBoundingClientRect().height.toFixed(0)+" | wrap "+w.style.transform; });
console.log("home", await vb());
const plus = await p.$('button[aria-label="Zoom in"]');
for (let i=0;i<6;i++){ await plus.click(); await new Promise(r=>setTimeout(r,150)); console.log(i+1, await vb()); }
await b.close();
