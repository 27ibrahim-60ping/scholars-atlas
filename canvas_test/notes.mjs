import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
for (const [w,h,tag] of [[1440,900,"d"],[390,844,"m"]]) {
const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
await new Promise(r => setTimeout(r, 1200));
await p.evaluate(() => { const el=[...document.querySelectorAll("div")].find(d=>d.children.length===0 && /How to read this atlas/i.test(d.textContent)); el && el.scrollIntoView({block:"start"}); window.scrollBy(0,-30); });
await new Promise(r => setTimeout(r, 400));
await p.screenshot({ path: "shots/r5_notes_" + tag + ".png" });
}
await b.close();
