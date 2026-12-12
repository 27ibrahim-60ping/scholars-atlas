# Bio audit brief

You are checking the English biographies in an atlas of classical Sunni (Atharī) scholars against the Arabic entries they were written from. The owner wants every line to be accurate and to read like careful, natural English, not a stiff or wrong translation.

## Files (read only; do NOT edit anything in the repo)
- Master data: /home/claude/scholars-atlas/scholars.json. Each record has `id`, `name` (translit, arabic), `kunyah`, `laqab`, `death` {ah, ce, note}, `places` (list of {key, role, ...}), `bio`, `source` {citation, work, ...}, `notes`, `evidence_ar`.
- Source entry for each scholar: /home/claude/scholars-atlas/sources/ent_<id>.txt (Arabic). For scholars who died before c. 660 AH this is the entry in al-Dhahabī's Siyar Aʿlām al-Nubalāʾ. For later scholars it is the entry in the work named in `source.citation` (al-Durar al-Kāminah, al-Ḍawʾ al-Lāmiʿ, al-Kawākib al-Sāʾirah, Khulāṣat al-Athar, Silk al-Durar, al-Badr al-Ṭāliʿ, al-Aʿlām, al-Durar al-Saniyyah, etc.).
- If ent_<id>.txt does not exist, the scholar is a modern one with no source text here: only check the English for clarity and obvious errors, and list any claim you cannot confirm; do not invent replacements.

## The source is the source of truth
The cited entry (Siyar for the early scholars) decides. Do not add facts that are not in the entry. Do not drop a report's attribution: if Siyar says "X said …", the bio must not present it as al-Dhahabī's own view or as plain fact, and vice versa.

## What to check, sentence by sentence
1. Every claim is actually in the entry and is rendered correctly (who said it, who did what, to whom, when, where).
2. Relationships and status words are exact. Example of the kind of error we are hunting (al-Ḥasan al-Baṣrī): the bio said "Client (mawlā) of Zayd ibn Thābit. His mother was a freedwoman of Umm Salamah…". Read the entry closely: whose mawlā is meant (his, or his father Yasār's?), what Siyar actually says about the mother (name, status), and the variants Siyar gives. Render it precisely, e.g. "His father Yasār was a freedman of Zayd ibn Thābit (some say of Jamīl ibn Quṭbah); his mother Khayrah was a freedwoman of Umm Salamah."
3. Titles and epithets are translated faithfully and readably (e.g. عالم أهل المدينة = "the scholar of al-Madīnah"; شيخ الإسلام = "Shaykh al-Islām"; القدوة = "the exemplar"; الحافظ = "ḥāfiẓ"). Don't pile up untranslated Arabic; don't paraphrase into something the Arabic doesn't say.
4. Dates: birth and death day/month/year exactly as the entry gives them, including "or" variants and who reports them. Death note (`death.note`) should list the variant years the entry gives, with who gives them, briefly.
5. Places: the place of death/birth stated in the bio must match the entry (e.g. if Siyar says he died at Muzdalifah or Minā, not "Makkah", say so). Also check the `places` list roles (born, lived, died, buried, travelled, origin) against the entry and flag mismatches.
6. Plain wording for a general reader: use Makkah, al-Madīnah, Baghdad etc.; avoid jargon like "Sacred Precinct", "Ḥaramayn"; explain a technical term in a few words if it must stay (e.g. ribāṭ). Keep the existing transliteration style (ʿ ʾ and macrons, "al-" lower case mid-sentence, "ibn").
7. No AI-sounding filler ("renowned", "towering figure", "legacy"). Short, factual sentences.
8. Keep each bio roughly its current length (short ones may grow by a sentence if a key fact is wrongly missing, e.g. the death date the entry gives). Do not rewrite bios that are already accurate and clear; only change what is wrong or poorly worded.

## Output
Write ONE JSON file: /home/claude/work/audit/out_<BATCH>.json — a list, one object per scholar in your batch, in order:
```
{"id": "...",
 "status": "ok" | "fix",
 "issues": [ {"what": "short description of the error or weak wording",
              "current": "exact current English fragment",
              "arabic": "the short Arabic phrase from the entry that settles it (≤ 25 words)",
              "fix": "replacement English fragment"} ],
 "bio": "full corrected bio (only when status is fix)",
 "death_note": "full corrected death.note, or null to leave unchanged",
 "places_flags": ["any place/role mismatch, with the Arabic"]}
```
Use `"status": "ok"` with empty issues when nothing needs changing. Be strict and specific: every issue must quote the Arabic that proves it. If you are unsure, say so in "what" rather than guessing.

Work through every id in your list (/home/claude/work/audit/ids_<BATCH>.txt). Read each ent file fully for the parts the bio relies on (search it with python/grep; the files can be long). Validate your JSON with `python3 -m json.tool` before finishing. Reply with a 3-line summary: how many ok, how many fixed, and the most serious errors found.
