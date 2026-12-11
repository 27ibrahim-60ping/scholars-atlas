
import puppeteer from "puppeteer-core";
import fs from "fs";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 1000, deviceScaleFactor: 1 });
const errs=[]; p.on("pageerror", e=>errs.push(String(e))); p.on("console", m=>{ if(m.type()==="error") errs.push(m.text()); });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" }); await sleep(1500);
const header = await p.evaluate(()=>document.body.innerText.split("\n").filter(l=>/places|sources|Siyar|imams/i.test(l)).slice(0,6));
console.log("HEADER", header);
const tabs = await p.$$("nav.atl-nav button");
await tabs[3].click(); await sleep(300);
const qs = JSON.parse(fs.readFileSync("qs.json","utf8"));
const inp = await p.$("input");
for (const [q, want] of qs) {
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await sleep(200);
  const rows = await p.evaluate(() => [...document.querySelectorAll(".atl-row")].map(r=>(r.textContent||"").replace(/\s+/g," ").slice(0,40)));
  const ok = rows.some(r=>r.includes(want));
  console.log(ok?"OK ":"MISS", q, "->", rows.length, JSON.stringify(rows.slice(0,4)));
}
await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await sleep(200);
// profiles
for (const q of ["Ibn Aqeel","Qurtuby","Sijistani","Rabee"]) {
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await sleep(250);
  await p.click(".atl-row"); await sleep(700);
  const t = await p.evaluate(()=>{ const el=document.querySelector("aside"); return el?el.innerText:""; });
  console.log("PROFILE", q, "\n", t.slice(0,1400));
  const back = await p.$("[aria-label='Back'], button.atl-back"); if (back) { await back.click(); await sleep(400); }
  else { await p.keyboard.press("Escape"); await sleep(300); }
}
console.log("ERRS", errs);
await p.screenshot({ path: "shots/r7_d.png" });
await b.close();
