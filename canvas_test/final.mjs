
import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox","--allow-file-access-from-files"], headless: "new" });
const out = {};
for (const [w,h,tag] of [[1440,900,"d"],[390,844,"m"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  const errs=[]; p.on("pageerror", e=>errs.push(String(e))); p.on("console", m=>{ if(m.type()==="error") errs.push(m.text()); });
  await p.goto("file://" + process.cwd() + "/index.html", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1500));
  const res = {};
  const txt = async () => p.evaluate(() => document.body.innerText);
  res.unverifiedVisible = ((await txt()).match(/unverified|not verified|†/gi) || []).length;
  const inp = await p.$("input");
  for (const q of ["Muhammad Aman Jaami", "Muhammad Adam Ithiopi"]) {
    await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await inp.type(q); await new Promise(r => setTimeout(r, 250));
    const t = await txt();
    res["q:" + q] = { count: (t.match(/(\d+) of \d+/) || [null])[0], jami: /Muḥammad Amān al-Jāmī/.test(t), ith: /al-Ithyūbī/.test(t) };
  }
  await inp.click({ clickCount: 3 }); await p.keyboard.press("Backspace"); await new Promise(r => setTimeout(r, 200));
  await p.evaluate(() => window.scrollTo(0, 0));
  await p.screenshot({ path: "shots/final_" + tag + ".png" });
  // Harar visible?
  res.harar = await p.evaluate(() => { const s=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")); const sr=s.getBoundingClientRect(); const g=s.querySelector('[data-city="harar"]'); if(!g) return "no marker"; const r=g.getBoundingClientRect(); return { inFrame: r.x>=sr.x && r.right<=sr.right && r.y>=sr.y && r.bottom<=sr.bottom }; });
  const vb = async () => p.evaluate(() => [...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getAttribute("viewBox"));
  const box = await p.evaluate(() => { const r=[...document.querySelectorAll("svg")].find(s=>s.querySelector("[data-city]")).getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; });
  const cx=box.x+box.w/2, cy=Math.max(5, box.y+box.h/2);
  const v0 = await vb();
  await p.mouse.move(cx, cy); await p.mouse.down();
  for (let i=1;i<=8;i++){ await p.mouse.move(cx+i*10, cy+i*5); await new Promise(r=>setTimeout(r,15)); }
  await p.mouse.up(); await new Promise(r=>setTimeout(r,200));
  const v1 = await vb();
  await p.mouse.move(cx, cy);
  for (let i=0;i<8;i++){ await p.mouse.wheel({deltaY:-200}); await new Promise(r=>setTimeout(r,30)); }
  await new Promise(r=>setTimeout(r,300));
  const v2 = await vb();
  res.pan = v0 !== v1; res.zoom = v1 !== v2; res.vb = [v0, v1, v2];
  // profile of an "unverified" scholar
  await p.evaluate(() => [...document.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="Show the whole map")?.click());
  await inp.click({ clickCount: 3 }); await inp.type("Albaani"); await new Promise(r=>setTimeout(r,250));
  await p.evaluate(() => { const el=[...document.querySelectorAll("[role=button]")].find(e=>/al-Albānī/.test(e.textContent)); el && el.click(); });
  await new Promise(r=>setTimeout(r,900));
  const t = await txt();
  const i = t.indexOf("SOURCE");
  res.albaniProfile = { unverified: /unverified|not verified|†/i.test(t), sourceExcerpt: t.slice(i, i+260).replace(/\n+/g," | ") };
  res.errs = errs;
  out[tag] = res; await p.close();
}
console.log(JSON.stringify(out,null,1));
await b.close();
