import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" }); await sleep(1800);
for (const k of ["makkah","harar","ogaden","karachi"]) {
  const mk = await p.evaluate((k) => { const g=document.querySelector('[data-city="'+k+'"]'); if(!g) return null; const c=g.querySelector('circle:nth-of-type(3)').getBoundingClientRect(); return {x:c.x+c.width/2,y:c.y+c.height/2}; }, k);
  if(!mk){console.log(k,'none');continue;}
  await p.mouse.move(mk.x+1, mk.y+1); await sleep(80);
  const r = await p.evaluate((k,x,y) => { const el=document.elementFromPoint(x,y); const g=el&&el.closest('[data-city]'); return { under: g&&g.getAttribute('data-city'), ring: getComputedStyle(document.querySelector('[data-city="'+k+'"] .atl-ring')).opacity }; }, k, mk.x+1, mk.y+1);
  const t0=Date.now(); await p.mouse.click(mk.x+1, mk.y+1);
  await p.waitForFunction(() => /scholars linked to/i.test(document.body.innerText), {timeout:3000}); const ms=Date.now()-t0;
  const title = await p.evaluate(()=>document.querySelector('aside h2')?.textContent);
  console.log(k, JSON.stringify(r), 'clickMs', ms, 'opened', title);
  await p.evaluate(() => [...document.querySelectorAll('button')].find(b=>/Directory/.test(b.textContent))?.click()); await sleep(300);
}
await b.close();
