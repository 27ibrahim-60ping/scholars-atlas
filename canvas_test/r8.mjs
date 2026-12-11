import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 1000, deviceScaleFactor: 1 });
const errs=[]; p.on("pageerror", e=>errs.push(String(e)));
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" }); await sleep(1500);
console.log("TABS", await p.evaluate(()=>[...document.querySelectorAll("nav.atl-nav button")].map(x=>x.textContent.trim().slice(0,24))));
console.log("counts", await p.evaluate(()=>{const t=document.body.innerText; const k=t.indexOf("in Siyar"); return t.slice(k-30,k+60).replace(/\n/g," | ");}));
const tabs = await p.$$("nav.atl-nav button");
for (const ti of [1,3]) {
  await tabs[ti].click(); await sleep(300);
  const inp = await p.$("input");
  for (const q of ["Luhaidan","Luhaydan","Lehaidan","Luhaidaan","Dhahabi","Ibn Kathir"]) {
    await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await sleep(250);
    console.log('tab',ti,q, await p.evaluate(() => [...document.querySelectorAll(".atl-row")].map(r=>(r.textContent||"").replace(/\s+/g," ").slice(0,40))));
  }
}
const inp = await p.$("input");
await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type("Luhaidan"); await sleep(300);
await p.evaluate(()=>document.querySelector(".atl-row").click()); await sleep(1000);
const t = await p.evaluate(()=>{ const el=document.querySelector("aside"); return el?el.innerText:""; });
console.log(t.slice(0,3000));
await p.screenshot({ path: "shots/r8_luhaydan.png" });
const body = await p.evaluate(()=>document.body.innerText);
console.log("added-at-request present:", /at the user.s (explicit )?request/i.test(body));
console.log("ERRS", errs);
await b.close();
