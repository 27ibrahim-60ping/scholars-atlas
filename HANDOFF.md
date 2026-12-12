# Scholars atlas: handoff

Checked against files on 10 Dec 2026, 23:43 London. "Unverified" = not confirmed from a file.

Abbreviations: Siyar = Siyar Aʿlām al-Nubalāʾ (Risālah ed.). Page = the interactive canvas. E/M/L = early/middle/later. AH/CE = Hijri/Gregorian.

## 1. Purpose and scope
- Interactive atlas of Salafi/Athari scholars of hadith, fiqh and aqidah, on a shaded-relief map, with directory, profiles, chronology and search.
- Periods by death year: E up to 400 AH, M 401–800, L 801+. All 149 records match this rule (checked).
- Period colours (Page code, line 23–25): E #9b3b25 (rust), M #2d6a5f (teal), L #2c4a7c (blue).
- Palette constants (line 19): NAVY #0e1a2b, NAVY2 #132235, PARCH #f3ead4, PARCH2 #ece1c4, INK #2a2016, INK2 #6a5843, GOLD #b08d4a, GOLD2 #d6bd86, RUST #9b3b25.
- Poster script now uses the same period colours as the Page (geo/posters2.py line 9; fixed 11 Dec 2026).

## 2. Owner's rules (binding)
- Siyar (Risālah ed.) is the exclusive source wherever it has an entry; cite volume/page.
- No Siyar entry: named-source badge.
- No Wikipedia, AI-written biographies, invented facts.
- L period strictly Salafi/Athari, except scholars the owner explicitly kept. Notes "Outside the atlas's strict Atharī criterion." mark 8: abd-al-razzaq, ibn-hazm, bayhaqi, qadi-iyad, ibn-al-jawzi (all Siyar), nawawi (Tadhkirat al-Ḥuffāẓ), ibn-hajar (al-Ḍawʾ), suyuti (al-Kawākib). mubarakfuri was re-included in the same revision (qa_log.md) but has no such note.
- Never add or remove a scholar without owner approval.
- Names in English transliteration; Arabic only as a small secondary line in profiles.
- No visible "unverified", "gaps" or "at the user's request" wording. Current state: neither word appears as visible text, but "unverified" remains inside embedded data (the verification field and some notes/citations). cleanNote()/cleanCite() strip sentences containing "unverified", "not verified", "not checked", "could not be accessed", "not accessed", "could not be located", "no published" before display. Whether every such sentence is caught was not re-tested this session. ‡ "partly verified" is still shown (badge, directory, "How to read this atlas").
- Design: premium hand-drawn academic atlas (navy, parchment, muted gold, earth tones); never SaaS.
- Work usage-efficiently: batch changes, one quick test pass.
- Rebuild posters only once, after owner approves the Page.
- Title: "A Historical Atlas", not "An". Page eyebrow reads "A historical atlas" (lowercase h, line 587).

## 3. Current state
- Page: https://cursor.com/canvas/store-5f525124-5290-417a-b5e8-86c9f745746e/ab4fabe1-6cf9-4340-86af-01eb649449e4
- Title: "The Scholars of Ahl al-Sunnah: A Historical Atlas" (from the last write result).
- Live Page source contains the round-8 entry (checked by reading it back).
- Scholars: 177. E 76, M 41, L 60 (round 12b).
- Source: Siyar 85, other sources 64 (header shows 85 / 64 / 110).
- verification field: verified 85 (= all Siyar), verified-other 39, partial 15, unverified 10.
  - partial: ibn-muflih, ibn-baz, harras, jami, najmi, zayd-madkhali, rabi, tuwayjiri, ghudayyan, mufti-abd-al-aziz, jabiri, hasan-banna, muhammad-banna, somali, rashidi.
  - unverified: albani, ibn-uthaymin, muqbil, hafiz-hakami, ithyubi, afifi, hilali, abbad, fawzan, salih-al-shaykh.
- Places: 110 distinct place keys used by scholars. Page city table D.C has 111 keys; bahrayn is unused.
- No death year (4): ali-miaw (source gives none), abbad, fawzan, salih-al-shaykh (the last three living as of Dec 2026).
- Appendix: handoff/scholars_min.tsv (149 rows; id, translit, death_ah, death_ce, period E/M/L, source_key, citation).

## 4. Data
### scholars.json (master, 149 records, list)
Top-level fields, all present on all 149:
- id: slug.
- name.translit, name.arabic.
- kunyah, laqab: string or null.
- death.ah (int or null), death.ce (string, e.g. "712–13", or null), death.note.
- period: early | middle | later.
- places[]: key (city key), city, city_ar, lat, lon, role, approx (bool). Roles: born, lived, taught, travelled, died, origin (shown "family origin"), plus one non-standard "born (approximate)" on somali/ogaden. 360 place entries. approx=true on 16 entries.
- bio.
- source: key, work, work_ar, author, edition, volume, page, entry, citation, in_siyar.
- verification: verified | verified-other | partial | unverified (data only; not shown as text).
- evidence_ar: Arabic excerpt from the source.
- notes.

### Page data
- Embedded in canvas_round3.tsx as "const D" (line 5): {C, S}. C = city key -> [name, x, y] (map units). S = short-key records: i, n, a, k, l, d, c, dn, p, pl [[cityKey, role]], b, sk, sw, sa, se, sc, v, nt.
- page_data.json: identical to embedded D (checked). It is a mirror, not loaded by the Page.
- scholars.json vs Page D: same 149 ids. Differences are curly vs straight quotes in b (35), nt (19), dn (5), se (1); Page uses curly. Content otherwise equal (checked).

### sources/ (195 entries)
- siyar.md: OpenITI text of Siyar (Shamela 0010906). siyar_index.json: 5,943 entry headings with volume/page.
- Other classical texts: durar*.md, daw*.md, kawakib.md, khulasa.md, silk.md, badr.md, aclam.md, tadhkira.md, mashahir.md (+ .yml metadata, some are 404 stubs).
- mujam.txt, mujam_pages.json: al-Muʿjam al-Jāmiʿ (online compilation).
- dsn/ (198 files) and dsn16.txt: al-Durar al-Saniyyah vol. 16 pages.
- ent_<id>.txt (149): extracted entry text per scholar.
- sh/ (683): downloaded Shamela/other HTML pages. mod/ (18): modern-scholar pages. oiti_meta.csv: OpenITI metadata.
- Helper scripts: ex.py, gx.py, srctool.py, shf.py, mj_find.py, ds_show.py, ds_split.py.

### geo/
- Map geometry: map.json (old frame, 1600×641), map_ext.json (current extended frame, 1600×780; land, lakes, rivers, grat, cities, proj).
- Natural Earth: ne_10m_*, ne_50m_*. Relief raster: SR_50M.tif (+ .tfw/.prj), dem/ (1,580 AWS terrain tiles).
- Scripts: make_geo.py, extend_south.py (extends frame south to ~5°N without moving existing coordinates), relief.py, render_map.py, dem_tiles.py, page_basemap.py, page_relief_ext.py, page_vec.py.
- geo/page/: Page basemap/relief variants, vector layers (vec.json, vec_grouped.json). geo/page/relief_ext_masked_q66.webp = canvas_test/assets/relief4.webp (identical, 9600×4680).
- Posters: posters2.py (current pipeline), posters.py, older *_v1/_v3. render2.sh renders PNG/PDF. geo/p2/: poster HTML and backdrops.
- Projection: Lambert conformal conic; proj {p1 20, p2 40, p0 31, l0 38, x0, ymax, sc 879.41, off 24.13}.

### fonts/
- fonts/: Amiri-Regular.ttf, Amiri-Bold.ttf (posters).
- page_fonts/: subset WOFF + base64 (amiri, cg = Cormorant Garamond, cgi = italic, csc5/csc6 = Cormorant SC). Embedded in Page as FONT_CSS (line 8): 'Atlas Cormorant', 'Atlas Cormorant SC', 'Atlas Amiri'.

### Build order and warnings
- Data: gaz.py + data_src.py + data_later.py (which execs data_round3.py) -> build_db.py -> scholars.json.
- WARNING: build_db.py is stale. Regenerated to a temp file it gives 148 records: it re-adds abd-al-aziz-ibn-muammar and sad-ibn-atiq, lacks aqil, qurtubi, luhaydan, and differs on 22 records (Abu Dawud name, request-wording removal, Rabi note). Do not run it. Edit scholars.json directly (as round7.py, round8.py did).
- Page data: rounds 7–8 copied scholars.json changes into embedded D by script (round7_page.py, round8.py). gen_page_data.py defaults to old geo/map.json; avoid.
- Page rebuild:
  1. Edit canvas_round3.tsx (current Page source; canvas_test/atlas.canvas.tsx is an identical copy).
  2. Local test: cd canvas_test && npx esbuild main.tsx --bundle --outfile=bundle.js --loader:.webp=file --loader:.png=file, then a puppeteer script (e.g. r8.mjs) with headless google-chrome. shim.tsx maps "grok/canvas" to React.
  3. Publish: WriteCanvas with canvas_id ab4fabe1-6cf9-4340-86af-01eb649449e4 and the full file.
  - Asset: relief shown via <Image src="asset:relief4.webp"> (line 615). Vector coasts/rivers/lakes/graticule are inline SVG (const VEC, line 15).
- Posters: MAPJSON=geo/map_ext.json python3 geo/posters2.py early middle later -> geo/p2/poster_<p>.html; then geo/render2.sh early middle later -> posters/poster_<p>.png (4490×3176, 2x) and posters/poster_<p>.pdf (A2, 1684×1191 pt). The MAPJSON override is required because render_map.py and relief.py default to old geo/map.json; not tested this session.
- Posters rebuilt 11 Dec 2026 from current scholars.json (63/32/54 = 149): posters/poster_<p>.png, .pdf, preview_<p>.jpg. Changes: Page palette; Ogaden and al-Bukayriyyah added to geo/map_ext.json cities; middle-plate source note now names al-Dībāj for al-Qurṭubī.
- Poster fonts: Chrome needs Cormorant Garamond, Cormorant SC and EB Garamond installed system-wide. Full TTFs (from Fontsource, OFL) are in fonts/poster/; copy to ~/.fonts and run fc-cache -f before render2.sh. geo/posters2.py measures label widths with geo/fonts_local/CormorantGaramond-Italic.ttf (converted from page_fonts/cgi.woff).
- Rendering: scripts still hardcode /workspace/scholars-atlas (symlink the checkout there). REUSE_BD=1 reuses existing backdrops (geo/p2/*_bd.jpg) for fast label work; delete a backdrop when its inset extent changes. DEM tiles exist only at z7 (whole map) and z10 (old inset areas); new insets use z7. DEBUG_LABELS=1 lists labels that could not be placed. The later plate needs about 8 GB RAM peak; on a smaller machine add swap or run one period per process.

## 5. Sources used (non-Siyar), from scholars.json source fields
- dsn (16): al-Durar al-Saniyyah, compiled by Ibn Qāsim, 6th ed. 1417/1996, vol. 16. miaw, abd-allah-miaw, husayn-miaw, ali-miaw, hamad-ibn-muammar, sulayman-ibn-abd-allah, abd-al-aziz-husayn, abd-al-rahman-ibn-hasan, abd-al-latif, aba-butayn, hamad-ibn-atiq, ishaq-ibn-abd-al-rahman, abd-allah-ibn-abd-al-latif, ibn-sahman, ibn-humayd, ibn-baz.
- durar (8): al-Durar al-Kāminah, Ibn Ḥajar, Hyderabad 2nd ed. 1392/1972. ibn-taymiyyah, mizzi, ibn-abd-al-hadi, dhahabi, ibn-qayyim, ibn-muflih, ibn-kathir, ibn-rajab.
- aclam (7): al-Aʿlām, al-Ziriklī, 15th ed. 2002. siddiq, azimabadi, sadi, shakir, ibn-ibrahim, shinqiti, muallimi.
- mujam (5): al-Muʿjam al-Jāmiʿ (Multaqā Ahl al-Ḥadīth online compilation, Shamela digital). jami, najmi, zayd-madkhali, rabi, tuwayjiri.
- badr (2): al-Badr al-Ṭāliʿ, al-Shawkānī, Dār al-Maʿrifah. sanani, shawkani.
- Single scholars:
  - tadhkira: Tadhkirat al-Ḥuffāẓ, Dār al-Kutub al-ʿIlmiyyah 1419/1998. nawawi.
  - daw: al-Ḍawʾ al-Lāmiʿ, al-Sakhāwī, Dār Maktabat al-Ḥayāh. ibn-hajar.
  - kawakib: al-Kawākib al-Sāʾirah, al-Ghazzī, Dār al-Kutub al-ʿIlmiyyah 1418/1997. suyuti.
  - nuzhat: Nuzhat al-Khawāṭir vol. 8, Dār Ibn Ḥazm 1420/1999. mubarakfuri.
  - wasitiyyah: Sharḥ al-Wāsiṭiyyah intro tarjamah, Dār al-Hijrah 3rd ed. 1415. harras.
  - majmu-hammad: al-Majmūʿ fī Tarjamat Ḥammād al-Anṣārī (his son). hammad-ansari.
  - watan: al-Waṭan obituary, 2 June 2010. ghudayyan.
  - royal-court: Royal Court statement via BBC News Arabic, 23 Sep 2025. mufti-abd-al-aziz.
  - jabiri-tarjamah: own account (Shabakat al-Ājurrī) + alulama.org notice 22 Nov 2022. jabiri.
  - banna-sirah: own sīrah, mimham.net. hasan-banna.
  - multaqa: Multaqā archive obituary vol. 3 p. 47 + Ḥasan al-Bannā's sīrah. muhammad-banna.
  - subayyil: Tarjamat al-Ṣūmālī, al-Subayyil and al-Muʿallim, al-Majlis al-ʿIlmī (al-Alukah) 2014. somali.
  - bayan-99: Majallat al-Bayān issue 99, p. 110. rashidi.
  - takillah: obituary biography by Muḥammad Ziyād al-Takillah, al-Alukah, 19 Oct 2011. aqil.
  - dibaj: al-Dībāj al-Mudhahhab, Ibn Farḥūn, 2/308, Shamela digital. qurtubi.
  - watan-luhaydan: al-Waṭan obituary, 5 Jan 2022 / 2 Jumādā al-Ākhirah 1443. luhaydan.
  - Named but not accessed (unverified): hayat-albani (albani), jami-uthaymin (ibn-uthaymin), tarjamat-muqbil (muqbil), hayat-hakami (hafiz-hakami), fatawa-afifi (afifi), tarjamat-hilali (hilali).
  - No source: none (abbad, fawzan, salih-al-shaykh), ref-ithyubi (ithyubi).
- Limits: Siyar ends with men who died c. 656–660 AH (Page "Sources" note). 8th-century scholars use al-Durar al-Kāminah. Modern scholars rely on Najdī compilations, obituaries and own accounts.

## 6. Decision log
- Initial creed exclusion (qa_log.md): al-Hakim, al-Bayhaqi, Ibn Asakir, al-Nawawi, Ibn Hajar, al-Suyuti, al-Sakhawi, Ibn Hazm, Ibn al-Jawzi, Qadi Iyad, Abd al-Razzaq. Companions excluded by scope. Nadhir Husayn and al-Mubarakfuri dropped then for lack of a checkable dictionary.
- Later-period creed audit (data_later.py REMOVED) removed: ibn-al-wazir (Zaydi milieu), ibn-nasir-al-din (borderline), mardawi, ibn-al-mibrad, hajjawi, buhuti (creed not clearly Athari), mari-karmi (tafwid/ta'wil mix), saffarini (kalam-influenced).
- Re-included at owner's explicit request: the 8 listed in §2, plus mubarakfuri (qa_log.md). al-Hakim and Ibn Asakir stay out (qa_log.md).
- Round 3 additions (11, approved): hammad-salamah, humaydi, ibn-qutaybah (Siyar); muallimi (al-Aʿlām); tuwayjiri (mujam); ghudayyan (al-Waṭan); mufti-abd-al-aziz (Royal Court); jabiri; hasan-banna; muhammad-banna; somali.
- Round 3 correction: al-Ḍiyāʾ al-Maqdisī death year set to 643, from the Risālah editors' footnote at Siyar 23/126 (citing Tārīkh al-Islām) and Tadhkirat al-Ḥuffāẓ no. 1129. Siyar's own text gives no death date.
- Round 3 fixes: rashidi added (al-Bayān 99/110). Total 148.
- al-Bannā brothers: Ḥasan (d. 1442) and Muḥammad (d. 1430), Egyptian Anṣār al-Sunnah scholars. Ḥasan's bio states he is not Ḥasan al-Bannā of the Muslim Brotherhood. Muḥammad identified as Ḥasan's full brother from Ḥasan's own account.
- al-Ṣūmālī (d. 1420): note "Kept pending the user's decision on his creed (see report)." Birthplace: source gives only Ogaden province; marker placed at an approximate regional centre (44°E, 7°N; map 932.3, 727.3), role "born (approximate)". Specific creed findings: not found in project files (unverified).
- Round 7 removals: abd-al-aziz-ibn-muammar (d. 1244) and sad-ibn-atiq (d. 1349). Reason: owner's instruction (pt23u); no reason recorded in files.
- Round 7 additions: aqil (L, d. 1432, Takillah/al-Alukah); qurtubi (M, d. 671, al-Dībāj 2/308; no Siyar entry). Rabiʿ: Makkah added as "lived" (question recorded "in his house in Makkah", 8 Jumādā II 1424, mujam). Abu Dawud display name -> "Abū Dāwūd Sulaymān ibn al-Ashʿath al-Sijistānī".
- Round 7 wording: "Added at the user's request" removed from the two new entries.
- Round 8: luhaydan added (L, d. 1443 / 2 Jumādā II 1443 = 5 Jan 2022, al-Waṭan obituary). Places: al-Bukayriyyah (born), al-Riyāḍ (taught, lived = judge, died). "Added/Included at the user's request" removed from all older entries; the 8 criterion notes now start "Outside the atlas's strict Atharī criterion."
- Round 9 (11 Dec 2026, Claude): rabi marked deceased: d. 14 Muḥarram 1447 / 9 July 2025, buried al-Baqīʿ (press reports, 11 July 2025); no death place marked. fawzan bio: appointed Grand Muftī by royal order 22 Oct 2025; death note records him active in May 2026 (Sabq). Page deathLabel now reads "Living" from the death note too (it previously showed "Death year not stated" for the living). abbad and salih-al-shaykh checked: no death reported.
- Round 10 (11 Dec 2026, Claude), owner decisions: (1) the 10 'unverified' scholars are now marked † on Page and posters ("† Named source · not consulted" / "† No source consulted"; 6 named-not-consulted, 4 with no source); this replaces the earlier rule that hid such wording. (2) Posters redesigned so the map links scholars to places: beside every place, the index numbers of the scholars whose entry names it; bold numbers = died or buried there. Later plate gained insets C al-Yaman and D Miṣr; B Jāzān zoomed in. Index source cells fixed for al-ʿAqīl, al-Luḥaydān and al-Qurṭubī (were blank).
- Round 11 (11 Dec 2026, Claude), owner decision "Phase one", with the rule that no one refuted for major errors in creed or method is linked: teacher–student links among atlas scholars. links.json (227 links; fields teacher, student, found_in, cite, evidence_ar, note). Each link rests on one passage in the source entry already used for one of the two scholars (Siyar for 85); nothing from general knowledge. The 8 "Outside the atlas's strict Atharī criterion." scholars get no links (they stay in the atlas; their profile says links are not given). 112 of the other 141 have at least one link; 29 have none because neither entry names the other. Page: collapsible "Teachers in this atlas" / "Students in this atlas" in each profile (count, name links to that scholar, source button opens the Arabic passage + full citation); map draws curved lines from the scholar's main place (died > buried > last place) to each linked scholar's main place, dashed = teacher, solid = student, coloured by the other scholar's period. Embedded as `const LNK` on line 6 of canvas_round3.tsx ([teacher, student, found_in, evidence, note]); keep in sync with links.json. Build scripts in links/ (extract2/3 → hand review → decisions.py → build.py). Notes on six links: by ijāzah (2), heard but did not narrate (2), questions not ḥadīth (1), one ḥadīth (1).
- Round 12 (12 Dec 2026, Claude), owner decisions: (1) Page layout: chronology moved to the top, full width and larger; period tabs moved top right beside the title (below 1240px wide they sit under the header); the key for a selected scholar now sits in the caption under the map, and map fits leave room for labels. (2) Posters: index rows show name with death year (AH only) beside it and place + reference below; map index numbers larger and darker; early plate index in 7 columns; new inset C al-Andalus (early) / al-Andalus and al-ʿUdwah (middle). (3) 22 scholars added, all Siyar (verified against OpenITI text) except al-Shāṭibī (al-Aʿlām 1/75): al-Khushanī, Ibn Waḍḍāḥ, Ibn al-Jabbāb, Ibn Ayman, Qāsim ibn Aṣbagh, al-Aṣīlī, Ibn Abī Zamanīn, Ibn al-Faraḍī, al-Ṭalamankī, Abū ʿAmr al-Dānī, Abū ʿAlī al-Jayyānī, Ibn Sukkarah, Ibn Bashkuwāl, ʿAbd al-Ḥaqq al-Ishbīlī, Abū Bakr Ibn al-ʿArabī, al-Shāṭibī (owner: no marks on these two), Ṭāwūs, and the five missing of the seven fuqahāʾ (poem: ʿUbayd Allāh, ʿUrwah, al-Qāsim, Saʿīd, Abū Bakr, Sulaymān, Khārijah). Ṭalq ibn Ḥabīb left out (Siyar 4/601: Abū Ḥātim "yarā al-irjāʾ"). Where Siyar gives several death years and al-Dhahabī states no preference, the majority year is shown and the rest noted in the death note. 15 new place keys. Total 171; links 259. Build scripts for these additions: links/decisions.py (ADD, round 12 block); data in Claude's working files (not in repo) — records are in scholars.json.
- Round 12b (12 Dec 2026, Claude), owner decision: fill the 911–1182 gap. Added (later period, verified-other): al-Ḥajjāwī (al-Kawākib al-Sāʾirah 3/192, no. 1534), al-Buhūtī (Khulāṣat al-Athar 4/426), ʿAbd al-Bāqī al-Baʿlī (Khulāṣah 2/283), Abū al-Mawāhib al-Baʿlī (Silk al-Durar 1/67), ʿAbd al-Qādir al-Taghlibī (Silk 3/58), Muḥammad Ḥayāt al-Sindī (Silk 4/34). ʿAbd Allāh ibn Ibrāhīm ibn Sayf NOT added: no biography in any source text in the repo (only named as a teacher in Mashāhīr ʿUlamāʾ Najd). Silk describes al-Taghlibī as "al-ṣūfī" and writing amulets (tamāʾim) for the sick; reported to the owner. Total 177; links 264. The source's "Miṣr" for 11th–12th-century Cairo is mapped to al-Qāhirah with a note.
- Round 13 (12 Dec 2026, Claude), owner requests: (1) Place panel: tapping any place (even with one scholar) opens it, with the Arabic name, a one- or two-sentence place note (present-day location and one well-established fact; general reference, labelled as such on the Page; places/city_info.py), and every scholar in the atlas linked to it across all periods, grouped Born / Lived or taught / Died or buried / Visited / Family origin. (2) Longer biographies (about 950 characters) for 13 major imams, written only from their source entries (Siyar; al-Durar al-Kāminah for Ibn Taymiyyah and Ibn al-Qayyim), with each claim checked against the text: Saʿīd ibn al-Musayyib, al-Zuhrī, Mālik, al-Awzāʿī, al-Thawrī, Ibn al-Mubārak, al-Shāfiʿī, Aḥmad, al-Bukhārī, Muslim, Abū Dāwūd, Ibn Taymiyyah, Ibn al-Qayyim. Texts kept in places/bios_round13_*.py.
- Abu Dawud's son (Abū Bakr ʿAbd Allāh ibn Abī Dāwūd al-Sijistānī): Siyar 13/221 entry 118 (index checked). Not in dataset; not added.
- Technical:
  - Map: vector coasts/rivers/lakes/graticule (SVG) over shaded relief raster (relief4.webp). Frame 1600×780, extended south to ~4–5°N for Harar/Ogaden.
  - Speed: one "stage" pre-drawn at OV=1.7× viewport; gestures move it by CSS transform (rAF, no transition); React commit at gesture end. Zoom clamped minS×0.85 to minS×8 (MAXZ).
  - Search: diacritics, ʿ/ʾ, hyphens ignored; "al" dropped; doubled vowels collapsed; final y->i. ALIAS table for spelling variants. A non-empty query ignores the period tab (line 304).
  - Visible "Unverified" labels and gap wording removed earlier (round 3 fixes).

## 7. Open items (owner)
- Done (round 12): poster index numbers made larger and darker.
- Backlog: Phase 2 (students/works beyond the atlas) not started.
- Website: planned as a separate page/subdomain on towerhamletsdawah.com (Hostinger); not started.
- Posters rebuilt 11 Dec 2026 (see §4). Rebuild again only if scholars.json changes.
- GitHub: no repo created (as stated in brief; not checked). Owner's account @27ibrahim-60ping connected; Cursor can't create repos; owner creates empty private repo and shares URL; push via cloud agent.
- Abu Dawud's son: add or not (Siyar 13/221, entry 118).
- Pending candidates (from brief): Ibn Nāṣir al-Dīn, Ibn al-Wazīr, Ibn al-Mibrad, ʿAbd al-Bāqī al-Baʿlī, Ḥayāt al-Sindī, plus a "weaker list". The weaker list's contents are not in project files (unverified).
- somali note "Kept pending the user's decision on his creed (see report)." still present in Page and scholars.json; to be removed.
- Caveats: pinch-zoom on a real phone untested (stated in brief). useLayoutEffect is not exported by the canvas kit; stage re-base uses a ref callback in the commit phase (lines 229–235). Any residual sync glitch unverified.
- bukayriyyah and ogaden added to geo/map_ext.json (coordinates copied from Page D.C).

## 8. File inventory (/workspace/scholars-atlas/)
- Data: scholars.json (master); links.json (teacher–student links, round 11); page_data.json (mirror of Page D); backups scholars_v3.json, scholars_pre_r7.json, scholars_pre_r8.json, page_data_pre_r7.json.
- Page source: canvas_round3.tsx (current). Backups: canvas_pre_r7.tsx, canvas_pre_r8.tsx, canvas_round5*_pre.tsx, canvas_round3_v3.tsx, canvas_round3_pre_fixes.tsx, canvas_current.txt (old).
- Edit scripts: build_db*.py (stale), data_src.py, data_later*.py, data_round3*.py, gaz.py, gen_page_data.py, update_cities.py, edit2–edit12.py, round7*.py, round8.py, copy_fix.py, patchq.py.
- Log: qa_log.md (through round 3 fixes). side.txt (code excerpt).
- Screenshots: final2_*.png, final3_*.png; canvas_test/shots/ (52).
- sources/, geo/, fonts/, page_fonts/, posters/, posters_r3bak/, canvas_test/ (local harness).
- handoff/: HANDOFF.md, scholars_min.tsv, scholars.json.

## Round 14 — cross-references and accuracy pass
- Profiles now show "Also in": volume/page of the scholar's entry in Ibn Saʿd (ed. ʿAṭā), Tārīkh Baghdād (ed. Bashshār), Wafayāt (ed. Iḥsān ʿAbbās), Tahdhīb al-Kamāl (ed. Bashshār, Risālah), Tārīkh al-Islām (ed. Tadmurī), al-Bidāyah (Dār Hajr), Shadharāt (ed. al-Arnaʾūṭ). Stored in scholars.json `refs` and embedded as XR/XRW in the page.
- 297 refs for 115 scholars. Each was located by name at the head of an entry and checked against the death year; same-name entries were rejected by hand (e.g. Wafayāt "Ibn Mandah" = the grandfather, "al-Ḥāfiẓ ʿAbd al-Ghanī" = al-Azdī, "al-Ḥumaydī" = the Andalusian; Shadharāt 8/279 = Ibn ʿAdlān). Tooling and the list are in refs/.
- Coverage gaps: Tārīkh al-Islām (17 found) and al-Bidāyah (34) are thin because entries sit inside year/decade sections; Tahdhīb and Tārīkh Baghdād only include men who qualify (Six Books narrators / entered Baghdad). Absence ≠ no entry.
- Bio fixes from the number audit: Ibn al-Mundhir (318 is Ibn al-Qaṭṭān al-Fāsī's date, not al-Dhahabī's), Ibn Ḥazm (two nights before the end of Shaʿbān 456, not "28"), ʿAṭāʾ note (Siyar calls 117 an error), al-Barbahārī and Ibn Waḍḍāḥ notes (Shadharāt's year).

## Round 15 — line-by-line bio audit
- All 177 bios re-read against their source entries (refs/audit/BRIEF.md, results in refs/audit/out_1..6.json, each fix with the Arabic that settles it). 141 bios/death notes corrected: wrong attributions (e.g. al-Ḥasan al-Baṣrī's clientage is his father Yasār's; Ibn al-ʿArabī's "slipped in difficult places" was about Ibn Ḥazm; Mālik's "only rose in standing" is al-Wāqidī's), mistranslations, missing death dates/variants, jargon ("Sacred Mosque" → al-Masjid al-Ḥarām).
- Death notes now also cite other works where they disagree (Wafayāt, Ibn Saʿd, Tahdhīb, al-Bidāyah, Shadharāt).
- Place roles fixed where the entry states them (died/buried/born added; al-Zuhrī Damascus → lived; al-Khushanī Qurṭubah → lived; al-Bayhaqī Bayhaq born → buried). Optional travel places from the audit flags NOT added yet.
- Posters not regenerated for the new place roles.
- Open: Ibn Abī Zayd — Siyar gives 389 first and 386 second without preferring; kept 386. al-Shawkānī's source file is al-Aʿlām though the citation names al-Badr al-Ṭāliʿ.

## Round 16 — modern teacher links, travel notes, posters
- Muqbil's teachers now from his own Tarjamah (excerpts saved in sources/ent_muqbil.txt, from midad.com/article/203725): al-Ṣūmālī, Ibn Bāz (some night lessons on Ṣaḥīḥ Muslim), al-Albānī (his sittings), Ibn Ḥumayd, Ḥammād al-Anṣārī. Source now ‡ partly verified.
- Dropped (links/decisions.py DROP): hasan-banna→rabi and harras→hasan-banna (one forum post; Rabīʿ's own teacher list in al-Muʿjam al-Jāmiʿ omits al-Bannā), sadi→jami (the entry says he did not study with al-Saʿdī). afifi→hasan-banna re-sourced to al-Bannā's own Sīrah. No source found for al-Ṣūmālī teaching Rabīʿ.
- Travels named in entries are shown as a text line in the profile (`travels` / `tv`), not as map markers (34 scholars).
- Posters regenerated (0 forced labels).
- Ibn Rajab: teacher Ibn al-Qayyim added from his own words in Dhayl Ṭabaqāt al-Ḥanābilah 5/173 (ed. al-ʿUthaymīn, al-ʿUbaykān 1425/2005; text in sources/ext_dhayl_ibn-qayyim.txt); same passage gives Ibn ʿAbd al-Hādī as Ibn al-Qayyim's student. Links whose evidence is outside the cited entries go in decisions.ADDX and show via XSRC in the page. Death note now has Shadharāt's 4 Ramaḍān 795 vs al-Durar's Rajab, and the doubtful 706 birth year. Shadharāt 8/578 added to "Also in".

## Round 17 — plain-English rewrite; four scholars added
- All bios, death notes and travel notes rewritten for natural English against the sources (refs/audit/BRIEF2.md, rw_1..4.json): no "client", literal "heard/narrated" replaced by what is meant, title-strings made into sentences, idioms by meaning. Tidy-up: glosses moved to a new "Terms" note (ḥāfiẓ, walāʾ, mawlā etc.), duplicate death notes dropped, fragment openings made full sentences (work/audit/firstfix.py).
- Link note kept as the owner asked: "heard ḥadīth from him but did not narrate from him".
- Added (Siyar): Abū Yūsuf 8/535, al-Fuḍayl ibn ʿIyāḍ 8/421, Muḥammad ibn al-Ḥasan al-Shaybānī 9/134, Yaḥyā ibn Abī Kathīr 6/27 (new place al-Yamāmah, approx. region dot). Links from their entries; fudayl→abd-al-razzaq skipped (flagged scholar).
- Page sync tool: /home/claude/work/tools/sync_page.py (D, LNK, XR, C, PINFO from scholars.json/links.json).
- Posters regenerated (0 forced labels). Now 181 scholars.

## Round 18 — modern teacher–student links from biographies
- links/web_links.json: 30 links for later/modern scholars from their biographies (Midad, al-Muʿjam al-Jāmiʿ on Shamela, Ketab Online, Sabq, al-Jazīrah, Islamweb transcript, Tarājim). Each keeps URL + Arabic quote; build.py adds them as found_in "x:web:<key>", sync_page.py emits matching XSRC entries so the profile shows the source.
- Research files in refs/links_research/ (student side and teacher side). Rejected: al-ʿAẓīmābādī→al-Mubārakfūrī (only says he stayed with him helping on ʿAwn al-Maʿbūd). Ibn Bāz→Ṣāliḥ Āl al-Shaykh kept on the Tarājim page, confirmed by the owner.
- Still no teachers/students in the atlas for al-Rāshidī (his teachers are Sindhī/Indian scholars not in the atlas), al-Muʿallimī, al-Ithyūbī, Aḥmad Shākir, Ṣiddīq Ḥasan Khān, al-ʿAẓīmābādī.
