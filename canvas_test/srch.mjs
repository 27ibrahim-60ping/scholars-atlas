
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
const errs=[]; p.on("pageerror", e=>errs.push(String(e)));
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" }); await sleep(1500);
const inp = await p.$("input");
const out = {};
for (const q of ["Dhahabi","Ibn Kathir","Kathir","Sijistani","Sijistaani","Ibn Aqeel","Aqeel","Aqil","Ibn Aqil","Qurtubi","Qurtuby"]) {
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await sleep(250);
  out[q] = await p.evaluate(() => [...document.querySelectorAll(".atl-row")].map(r=>(r.textContent||"").slice(0,60)));
}
console.log(JSON.stringify(out,null,0)); console.log(errs);
await b.close();
