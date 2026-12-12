# Brief: full biographies for the Scholars Atlas

The owner (a British Muslim who reads Arabic) says the bios are far too thin for imams of this stature. One was "insulting" to Ibn Bāz. Your job is to write a FULL, accurate, dignified biography for every scholar in your batch, in the style of the model below.

## Model (Ibn Bāz, accepted by the owner)
> ʿAbd al-ʿAzīz ibn ʿAbd Allāh ibn Bāz was the foremost scholar of Arabia in his time: a jurist and ḥadīth scholar whose judgements on whether a ḥadīth was sound or weak carried real weight, and in his last years Grand Muftī of Saudi Arabia. He was born in al-Riyāḍ on 12 Dhū al-Ḥijjah 1330 and grew up an orphan in his mother's care, his father having died in 1333 when he was in his third year. He memorised the Qurʾān before puberty. An illness weakened his eyes in 1346 and by 1350 he had lost his sight entirely, yet he never stopped studying. His teachers in al-Riyāḍ included … and above all Muḥammad ibn Ibrāhīm Āl al-Shaykh, whose circles he attended for about ten years, reading fiqh, ḥadīth and grammar with him. …
>
> In Jumādā al-Ākhirah 1357 he was appointed judge of al-Kharj, a post he held for fourteen and a half years. He then taught … In 1381 he moved to al-Madīnah as vice-president of the newly founded Islamic University … He also chaired … and in 1402 he received the King Faisal Prize for Service to Islam. Al-Albānī called him the renewer (mujaddid) of this century.

## The owner's verdict on the current bios: "much of it reads very awkward"
Do NOT reuse the current bio wording; write afresh from the Arabic. Things he dislikes and you must avoid:
- Openings like "Al-Dhahabī calls him the imam, ḥāfiẓ and …", "An imam and …", "Imam, ḥāfiẓ and …". Open instead with the man's name and a plain statement of who he was (see the two models).
- Strings of names joined by semicolons; clauses bolted together with "; " — write whole sentences.
- Translationese: "he heard from", "narrated from him", "the ḥāfiẓ, the proof", "he was of the people of", "and he was trustworthy, with many ḥadīth" — say it as an English writer would.
- Lists of ten teachers. Choose the few who matter and say why (the one he stayed with longest, the one he took fiqh from).
Read your paragraph aloud in your head: if a well-read English reader would stumble anywhere, rewrite it.

## Second model (al-Shaʿbī, from Siyar 4/294)
> ʿĀmir ibn Sharāḥīl al-Shaʿbī, Abū ʿAmr, was the great scholar of al-Kūfah in the generation of the Successors (Tābiʿūn), and al-Dhahabī calls him the most learned man of his age. … He saw ʿAlī and prayed behind him, and learned from a great number of Companions, among them Saʿd ibn Abī Waqqāṣ, Abū Hurayrah, ʿĀʾishah, Ibn ʿUmar, Ibn ʿAbbās, Jābir ibn ʿAbd Allāh and Anas; al-ʿIjlī counted forty-eight from whom he heard ḥadīth, and al-Shaʿbī himself said he had met five hundred. Fleeing al-Mukhtār, he hid in al-Madīnah for eight months and studied with Ibn ʿUmar there. His memory was famous: he said he had never written a word down, and never had a ḥadīth told to him that he did not retain, nor wished to hear one twice.
>
> … Sufyān ibn ʿUyaynah named three men as the scholars of mankind, each in his own time: Ibn ʿAbbās, al-Shaʿbī and al-Thawrī. ʿAbd al-Malik ibn Marwān sent him as an envoy to the Byzantine emperor. … brought before al-Ḥajjāj in chains, he refused to excuse himself and admitted, 'We were neither righteous and God-fearing, nor strong in wickedness,' and al-Ḥajjāj pardoned him.

## Files
- Master data (READ ONLY): /home/claude/scholars-atlas/scholars.json (fields bio, death, places, travels, source, notes, refs).
- Main source text (Arabic): /home/claude/scholars-atlas/sources/ent_<id>.txt — Siyar Aʿlām al-Nubalāʾ for those in Siyar; otherwise the later work the record cites.
- Other classical works (OpenITI full text, Arabic), useful mainly for early/middle scholars: /home/claude/refs/{tahdhib,tarikh_baghdad,tarikh_islam,wafayat,tabaqat,bidayah,shadharat}.md and /home/claude/refs/dhayl/dhayl.md. `refs` in scholars.json gives volume/page of each man's entry there (find the entry by grepping his name).
- Modern scholars: use WebSearch / WebFetch for published biographies (official sites such as binbaz.org.sa, the scholar's own site or own account, the muḥaqqiq's tarjamah at the start of his books, Midad, Saudipedia, Islam Online, al-Alukah, obituaries in Saudi/Arab press). Prefer the scholar's own account and official/family sources. Record every URL you rely on.
- Batch list: /home/claude/scholars-atlas/refs/bios2/batches.json (your key is given in your prompt).
- Output: /home/claude/scholars-atlas/refs/bios2/out_<BATCH>.json. Do NOT edit anything else in the repo.

## Source rules (accuracy is non-negotiable)
1. Siyar is the source of truth for anyone in Siyar. Build the bio first from Siyar. You may add facts from the other classical works only where Siyar is silent and they do not contradict it; name the work in `sources_used`. Where they contradict Siyar on a fact, follow Siyar and report the difference in `checks`.
2. For later scholars, the cited work in sources/ent_<id>.txt comes first; supplement from reliable published biographies. For living or modern scholars every fact must come from a source you actually read in this session; record it.
3. Never add a fact you did not read. No inference, no guessing ("probably", "likely" only where the source hedges). Keep the source's hedges and disagreements (e.g. "Some say 93, others 94").
4. Keep the death year in the record unless a source clearly shows it is wrong; if so, report in `checks` and do not silently change it.
5. Do not invent praise. Praise must be attributed to the person who said it in the source ("Aḥmad ibn Ḥanbal said there was no one in Khurasan like him"). Paraphrase; at most one short quoted phrase per bio.

## What a full bio contains (as far as the sources allow)
- Who he was and why he matters (first sentence, with his name), his kunyah/nisbah if useful.
- Birth (year, place), upbringing, early study.
- Journeys in search of knowledge (briefly, as text).
- His principal teachers (4–8 names, the ones the source stresses) and principal students (3–8), described naturally.
- Posts (judge, teacher, muftī, khaṭīb), trials (miḥnah, imprisonment) and notable episodes the source tells.
- His main works, with English glosses where helpful.
- How the great scholars rated him (2–3 attributed judgements).
- Death: date, place, age, and anything notable the source records (funeral, who prayed over him) — put the date detail in `death_note`, not repeated at length in the bio.
Length: two paragraphs separated by a blank line ("\n\n"), about 1,000–1,700 characters in all. Major imams (the Six, Mālik, Aḥmad, al-Shāfiʿī, Ibn Taymiyyah, Ibn al-Qayyim, al-Dhahabī, Ibn Kathīr, Ibn Ḥajar, Ibn ʿAbd al-Wahhāb, Ibn Bāz-level moderns) may go to 2,200. Minor figures with short entries: shorter is fine; do not pad.

## Language rules (the owner is strict)
- Natural, flowing British English; convey the meaning, not the Arabic word order. Be very critical of your own translation and recheck it against the Arabic.
- Never "client" for mawlā. مولى فلان (a person, by manumission) → "a freedman of X"; مولاهم / مولى بني فلان → "of non-Arab origin, attached to the tribe of X" or "his family were freedmen of the clan of X" as the text says.
- Avoid repeated "heard"/"narrated". Use "studied with", "learned ḥadīth from", "took ḥadīth from", "transmitted from", "His students included". Exception: keep the distinction "heard ḥadīth from him but did not narrate from him" where the source makes it.
- No stacked epithets ("Imam, ḥāfiẓ, faqīh:"). No filler words ("renowned", "towering", "legacy", "notably", "remarkably").
- Plain English for titles where exact: faqīh = jurist; muḥaddith = ḥadīth scholar; ḥāfiẓ = ḥāfiẓ (master of ḥadīth) on first use.
- Conventions: ʿ and ʾ, macrons, "al-" lowercase mid-sentence, "ibn"; AH years bare (no "AH"), CE only in death_note if useful; places: al-Madīnah, Makkah, Baghdad, al-Baṣrah, al-Kūfah, Damascus, al-Riyāḍ etc. ﷺ after the Prophet. British spelling. Arabic book titles transliterated in italics are NOT needed (plain text).
- Do not repeat the same sentence shapes across bios; vary openings.

## Output format
/home/claude/scholars-atlas/refs/bios2/out_<BATCH>.json — a JSON list, one object per id, in batch order:
{"id": "...",
 "bio": "paragraph one\n\nparagraph two",
 "death_note": "short note, or null to keep the current one",
 "travels": "plain list of journeys if the source gives them, or null to keep current",
 "places_suggest": [{"city":"al-Kharj","role":"judge|taught|studied|lived|born|died|buried|travelled","quote_ar":"Arabic words that state it","source":"work/URL"}],
 "sources_used": ["Siyar 11/177", "Tārīkh Baghdād 5/xx", "https://…"],
 "checks": "any contradiction, doubt or correction, with the Arabic; empty string if none"}
Save the file after EVERY scholar (skip ids already present if you resume). Validate with python3 -m json.tool. When done, re-read every bio as a hostile editor: fact-check each sentence against what you read, hunt literal phrasing, "client", "heard/narrated" repetition, fragments, filler; fix. Reply with a 3-line summary only.
