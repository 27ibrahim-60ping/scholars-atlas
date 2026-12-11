
p='canvas_round3.tsx'
s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i)
    s=s[:i]+new+s[j:]

rep('subayyil: "Tarjamah by al-Subayyil", none: "No source checked" };',
    'subayyil: "Tarjamah by al-Subayyil", "bayan-99": "al-Bayān", "hayat-albani": "Ḥayāt al-Albānī", "jami-uthaymin": "al-Jāmiʿ (al-ʿUthaymīn)", "tarjamat-muqbil": "Tarjamat Muqbil", "hayat-hakami": "Ḥayāt al-Ḥakamī", "fatawa-afifi": "Fatāwā ʿAfīfī", "tarjamat-hilali": "Tarjamat al-Hilālī", "ref-ithyubi": "", none: "" };')
rep('return s.d == null ? (s.nt && s.nt.indexOf("Living") >= 0 ? "Living, as far as known (not checked)" : "Death year not stated in the source")',
    'return s.d == null ? (s.nt && s.nt.indexOf("Living") >= 0 ? "Living, as far as known" : "Death year not stated in the source")')

new_norm=r'''function norm(t: string): string {
  return t.normalize("NFD").replace(/[\u0300-\u036f\u064B-\u0652\u0670\u0640]/g, "").replace(/[ʿʾʻʼ'’‘`]/g, "")
    .replace(/[أإآٱ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي").toLowerCase();
}
// search tokens: diacritics, ʿ/ʾ and hyphens ignored; the article "al" dropped as a word or prefix;
// doubled vowels collapsed (aa→a, ee→i, oo→u, ii→i, uu→u)
function tok1(w: string): string {
  const t = w.replace(/aa/g, "a").replace(/ee/g, "i").replace(/oo/g, "u").replace(/ii/g, "i").replace(/uu/g, "u");
  return t.length > 3 && t.startsWith("al") ? t.slice(2) : t;
}
function toks(t: string): string[] {
  return norm(t).split(/[^0-9a-z\u0600-\u06ff]+/).filter((w) => w && w !== "al").map(tok1).filter(Boolean);
}
// common English spellings, added to each scholar's search text
const ALIAS: Record<string, string> = {
  jami: "Jaami Jaamee Jami Habashi",
  ithyubi: "Ithiopi Ethiopi Ithyubi Ithyopi Ethiopia",
  "ibn-uthaymin": "Uthaymeen Uthaimin Othaimeen",
  albani: "Albaani Albani",
  "ibn-baz": "Ibn Baaz Baaz Bin Baz",
  muqbil: "Wadi'i Wadii Wadiai",
  miaw: "Abdul Wahhab Abdulwahhab Abdulwahaab Abdul Wahab",
  "ibn-taymiyyah": "Ibn Taymiyya Taymiyah Ibn Taimiyyah",
  "majd-ibn-taymiyyah": "Ibn Taymiyya",
  "ibn-qayyim": "Ibn al-Qayyim",
  "ibn-kathir": "Ibn Katheer",
  nawawi: "an-Nawawi",
  shafii: "Shafi'i Shafiee",
  bukhari: "Bokhari",
  rashidi: "Badee'uddin Badiuddin Badi Sindhi",
  somali: "as-Somali as-Sumali Sumali",
  ghudayyan: "Ghudyaan Ghudayan",
  tuwayjiri: "Tuwaijri",
  muallimi: "Mu'allimi Yamani",
  "mufti-abd-al-aziz": "Mufti Abdulaziz",
  rabi: "Rabee Rabie Madkhali",
  jabiri: "Obaid Jabiri",
};
'''
cut('function norm(t: string): string {','function srcShort',new_norm)

new_src=r'''// visible source label: the named work, never a verification warning
function srcShort(s: Sch): string {
  const short = SRC_SHORT[s.sk] ?? s.sw;
  if (!short || /^no (source|published)/i.test(short)) return "";
  const m = s.sc ? s.sc.match(/(\d+\/\d+)/) : null; const pg = !m && s.sc ? s.sc.match(/p\. (\d+)/) : null;
  return short + (m ? " " + m[1] : pg ? ", p. " + pg[1] : "");
}
// drop sentences that are verification caveats from displayed notes (the data itself is unchanged)
function cleanNote(t: string | null): string {
  if (!t) return "";
  const parts = t.split(/(?<=[.!?])\s+/);
  return parts.filter((x) => !/unverified|not verified|not checked|could not be accessed|not accessed|could not be located|no published/i.test(x)).join(" ").trim();
}
function cleanCite(t: string | null): string {
  if (!t) return "";
  if (/^no (published|source)/i.test(t.trim())) return "";
  return t.replace(/\s*\((not accessed|biography not located)\)/gi, "").replace(/;\s*biography not located/gi, "").trim();
}
'''
cut('function srcShort(s: Sch): string {','function flag(s: Sch)',new_src)
rep('function flag(s: Sch): string { return s.v === "unverified" ? "†" : s.v === "partial" ? "‡" : ""; }',
    'function flag(s: Sch): string { return s.v === "partial" ? "‡" : ""; }')
new_m='''const HAY = new Map<string, { t: string[]; j: string }>();
function hay(s: Sch): { t: string[]; j: string } {
  let h = HAY.get(s.i);
  if (!h) {
    const t = toks([s.n, s.k ?? "", s.l ?? "", s.pl.map((p) => city(p[0]).name).join(" "), s.sw, s.a, ALIAS[s.i] ?? ""].join(" "));
    h = { t, j: t.join("") }; HAY.set(s.i, h);
  }
  return h;
}
// every query word must appear, in any order
function matches(s: Sch, qt: string[]): boolean {
  if (!qt.length) return true;
  const h = hay(s);
  return qt.every((q) => h.j.includes(q) || h.t.some((w) => w.includes(q)));
}
'''
cut('function matches(s: Sch, nq: string): boolean {','function Star(',new_m)
rep("""const nq = norm(q.trim());
    return D.S.filter((s) => (period === "all" || s.p === period) && matches(s, nq))""","""const qt = toks(q.trim());
    return D.S.filter((s) => (period === "all" || s.p === period) && matches(s, qt))""")
open(p,'w').write(s)
print('ok')
