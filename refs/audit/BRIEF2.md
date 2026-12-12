# Rewrite brief: natural, accurate English

The owner of this atlas (a British Muslim who reads Arabic) says the English bios read like word-for-word translations of old ḥadīth books: stiff, unnatural, and in places inaccurate. Your job is to REWRITE each bio (and its death note and travel note) in your batch so that it conveys the true meaning in clear, flowing English, while staying strictly faithful to the source. Be very critical: assume every sentence needs work until you have checked it against the Arabic.

## Files
- Master data (read only): /home/claude/scholars-atlas/scholars.json — fields `bio`, `death.note`, `travels` (may be absent), `name`, `source`.
- Source entry (Arabic): /home/claude/scholars-atlas/sources/ent_<id>.txt (Siyar for early scholars; the cited later work otherwise). Ibn Rajab's link to Ibn al-Qayyim also uses /home/claude/scholars-atlas/sources/ext_dhayl_ibn-qayyim.txt. If there is no ent file, rewrite for English only and change no facts.
- Your ids: /home/claude/work/audit/ids2_<BATCH>.txt. Output: /home/claude/work/audit/rw_<BATCH>.json.
- Do NOT edit anything in the repo.

## What is wrong now, and what to do instead
1. **"heard X" / "X heard from him" / "narrated from" / "X narrated from him"**: literal renderings of سمع / حدث عن / روى عنه. In English they are wrong or opaque. Say what it means: "studied ḥadīth with", "learned ḥadīth from", "took ḥadīth from", "transmitted ḥadīth from"; for students: "His students included …", "Among those who learned from him were …". Use the ḥadīth wording once where it matters; don't repeat it every clause. Where Siyar distinguishes hearing in person from narrating without hearing (e.g. "narrated from X but did not hear from him", mursal), keep that distinction in plain words ("reported from X without having met him").
2. **"client" / "client (mawlā)"**: remove. Work out from the Arabic what is meant:
   - مولى فلان (a person) where he or his father was a slave freed by that person → "a freedman of X" / "his father was a freedman of X".
   - مولاهم / مولى بني فلان (a tribe or clan) → he was a non-Arab attached to that tribe by walāʾ: say e.g. "of non-Arab origin, affiliated to the tribe of X", or "his family were freedmen of the clan of X" if the entry says so. Don't guess beyond the text; if the entry gives variants, keep them.
3. **Stacked epithets** ("Imam, ḥāfiẓ, faqīh, Shaykh al-Islām and the ʿālim of X:"): turn them into a sentence with a subject and verb, attributed where the source attributes them ("Al-Dhahabī calls him the imam and Shaykh al-Islām, the leading scholar of al-Baṣrah"). Translate titles into plain English when an English word is exact (faqīh = jurist; muḥaddith = ḥadīth scholar; ʿallāmah = great scholar; muftī = muftī is fine; ḥāfiẓ = "ḥāfiẓ, a master of ḥadīth" on first use, then ḥāfiẓ). Keep terms with no good English equivalent (Tābiʿūn → "the Successors (Tābiʿūn)", Sunnah, fiqh, ḥadīth, isnād with a short gloss if needed).
4. **Literal idioms**: render the meaning, not the words. Examples: كان يُضرب به المثل → "he was proverbial for …"; إليه المنتهى في → "he was the final authority in …"; ثقة ثبت → "trustworthy and precise"; صدوق → "truthful"; لازمه → "studied closely with him for a long time"; تفقه به → "learned fiqh from him"; رحل → "travelled to study"; أفتى → "gave legal rulings"; ولي القضاء → "served as judge". Ages, "in his time", "of his age" etc. should read naturally.
5. **Flow**: write connected prose, not lists of fragments. Vary sentence openings across the bio. Don't start every bio the same way. No filler or praise not in the source ("renowned", "towering", "legacy", "notably", "remarkably").
6. **Accuracy is non-negotiable**: keep every fact, date, number, place, name and attribution the current bio has, unless the Arabic shows it is wrong (then fix it and say so in "changes"). Do not add facts that are not in the entry. Keep who-said-what attributions ("Aḥmad said…", "al-Dhahabī comments…"). Quotations stay as quotations but should be idiomatic English.
7. **Style conventions**: British spelling. Transliteration as now (ʿ ʾ, macrons, "al-" lower case mid-sentence, capital at sentence start, "ibn"). Place names as in the current text (al-Madīnah, Makkah, Baghdad, al-Baṣrah, al-Kūfah, Damascus). ﷺ after the Prophet. Keep length roughly as now (±25%).
8. **Death notes** (`death.note`): same rules. Short, clear, attributed ("Ibn Saʿd and al-Bukhārī give 219; another report gives 220.").
9. **Travel notes** (`travels`, if present): a short plain list of places, natural wording, no "heard".

## Output
Write /home/claude/work/audit/rw_<BATCH>.json, a list in id order:
```
{"id": "...", "bio": "...", "death_note": "... or null if the record has none and none is needed",
 "travels": "... or null", "changes": "one line: any FACT you corrected and the Arabic that shows it; empty if only wording changed"}
```
Rewrite the file after every scholar so nothing is lost if you are cut off (skip ids already in it if you resume). Validate with `python3 -m json.tool`. Then re-read your whole output once more as a critical editor: hunt for any remaining "heard", "narrated", "client", "Imam, X, Y and Z:" openings, Arabic word-order, and any sentence that would make a native English reader stumble; fix them. Reply with a 3-line summary.
