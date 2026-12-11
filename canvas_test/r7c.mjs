import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 1000, deviceScaleFactor: 1 });
const errs=[]; p.on("pageerror", e=>errs.push(String(e)));
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" }); await sleep(1500);
const tabs = await p.$$("nav.atl-nav button");
await tabs[1].click(); await sleep(300);
for (const q of ["Sijistani","Rabi ibn Hadi"]) {
  const inp = await p.$("input");
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await sleep(250);
  await p.evaluate(()=>document.querySelector(".atl-row").click()); await sleep(700);
  const t = await p.evaluate(()=>{ const el=document.querySelector("aside"); return el?el.innerText:""; });
  console.log("PROFILE", q, "\n", t.slice(0,1500), "\n-----");
  await p.screenshot({ path: "shots/r7_"+q.replace(/\W/g,"_")+".png" });
  await p.evaluate(()=>{ const b=[...document.querySelectorAll("button")].find(x=>/Directory/.test(x.textContent||"")); if(b) b.click(); }); await sleep(400);
}
console.log("ERRS", errs);
await b.close();
