import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" }); await sleep(1500);
// select a later scholar
await p.evaluate(()=>{ const r=[...document.querySelectorAll('.atl-row')][0]; r.click(); }); await sleep(800);
const inp = await p.$("input");
console.log('input present after select', !!inp);
for (const q of ["Dhahabi","Ibn Kathir","Kathir"]) {
  const inp2 = await p.$("input"); if(!inp2) break;
  await inp2.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp2.type(q); await sleep(300);
  console.log(q, await p.evaluate(() => [...document.querySelectorAll(".atl-row")].map(r=>(r.textContent||"").slice(0,40))), await p.evaluate(()=>document.querySelector('aside')?.innerText.slice(0,200).replace(/\n/g,' | ')));
}
await b.close();
