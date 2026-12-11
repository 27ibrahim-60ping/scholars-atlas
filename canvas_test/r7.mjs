import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" }); await sleep(1500);
const tabs = await p.$$("nav.atl-nav button");
for (const ti of [0,1,2,3]) {
  await tabs[ti].click(); await sleep(300);
  const inp = await p.$("input");
  for (const q of ["Dhahabi","Ibn Kathir","Kathir","Qurtubi","Qurtuby","Ibn Aqeel","Aqeel","Aqil","Ibn Aqil","Sijistani","Sijistaani","Muammar","Atiq","Bukhari","Nawawi","Ibn Taymiyyah","Albani","Ibn Baz","Shawkani","Suyuti","Ibn Hajar","Tabari","Ibn Qudamah","Ibn Rajab","Ibn Salah","Baghawi"]) {
    await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await sleep(250);
    console.log('tab',ti,q, await p.evaluate(() => [...document.querySelectorAll(".atl-row")].map(r=>(r.textContent||"").slice(0,30))));
  }
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace");
}
await b.close();
