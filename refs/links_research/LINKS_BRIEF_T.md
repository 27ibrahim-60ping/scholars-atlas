# Research brief: teacher–student links between later and modern scholars

The atlas (an interactive map of Sunni/Atharī scholars) shows teacher→student links. For the later and modern scholars the links are far from complete; e.g. Muḥammad Amān al-Jāmī taught many atlas scholars but only Rabīʿ is linked, Ṣāliḥ al-Fawzān has no teachers, Badīʿ al-Dīn al-Rāshidī has none at all, and Ibn Bāz has far more students than shown. A first pass already searched each STUDENT's biography (results in /home/claude/work/links_found_1.json, _2.json, _3.json — don't repeat those). This second pass works from the TEACHER's side: for each TEACHER in your list, find which scholars on the candidate list are named as his students in reliable sources (his biographies, lists of his students by his students or family, official sites, obituaries, muḥaqqiq introductions), and also any student's biography you come across naming him.

## Inputs
- Your teachers: /home/claude/work/links_teachers_<N>.txt (atlas ids, one per line).
- Candidate teachers (and students) — ONLY these count: /home/claude/work/modern_candidates.txt (id, English name, Arabic name, death year).
- Existing links (don't re-research these): /home/claude/scholars-atlas/links.json (teacher, student).

## What counts as evidence (in order of preference)
1. The student's own account (autobiography, recorded interview transcribed on an official site, his own ijāzah list).
2. A full biography of the student by a student, son, or a muḥaqqiq in the introduction to one of his books; official sites (binbaz.org.sa, alfawzan.af.org.sa, ibnothaimeen.com, the Islamic University of al-Madīnah, the Permanent Committee / Presidency of Scholarly Research (alifta), Saudi Press Agency, major Saudi newspapers' obituaries); al-Alukah, Ahl al-Ḥadīth forum posts that reproduce a printed biography with its reference.
3. A full biography of the TEACHER that names this person among his students (e.g. Ibn Bāz's biography listing his students) — acceptable, but prefer 1–2 when available.
Reject: unsourced lists on random blogs, Wikipedia alone (you may use it only to find its cited printed source and then check that source), YouTube titles, social media.

"Teacher" means he actually studied with him: attended his lessons/circles, read books to him, studied under him at an institute/university where the source says he was taught by him, or received an ijāzah (mark ijāzah-only as such in the note). Being a colleague, or merely meeting, does not count.

## Output
Write /home/claude/work/links_found_t<N>.json — a list of objects:
```
{"teacher": "<atlas id>", "student": "<atlas id>",
 "url": "<page you read>", "source": "<short description in English, e.g. 'Biography of Shaykh Ṣāliḥ al-Fawzān, official website alfawzan.af.org.sa'>",
 "quote_ar": "<the exact Arabic sentence(s) from the page that show the link, ≤ 40 words, copied verbatim>",
 "note": "<short English note if needed: e.g. 'ijāzah only', 'studied with him at the Riyadh Scientific Institute'>" }
```
Save the file after each student so nothing is lost. Only include links you actually read evidence for on a fetched page; copy the quote exactly as it appears. If you find nothing reliable for a student, that's fine — say so in your final reply. Do not edit any repo file. Validate JSON at the end.

Final reply: per teacher, the students found (ids) or "none found", in 1–2 lines each.

Tip: WebFetch returns a model's reading of the page; ask it explicitly to quote the Arabic sentence verbatim. Prefer pages you can fetch (midad.com, ketabonline.com, saudipedia.com, al-jazirah.com, binbaz.org.sa, islamweb, sahab.net, ajurry.com, alukah mirrors).
