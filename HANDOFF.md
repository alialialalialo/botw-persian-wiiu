# HANDOFF: Persian (Farsi) translation of Zelda BOTW -> Wii U v1.5.0 EU in Cemu 1.26.2f

Give this whole file to a new AI and say: "Continue this project exactly as described; follow the rules below." Sections are newest-first where it matters: **READ FIRST** is the truth; the older numbered sections and UPDATE logs below it are history (some details there are obsolete, e.g. "BCML must be OFF", "Final12", folder `Persian_Final`).

## READ FIRST: current state (2026-12-06)
**Latest builds (both in git, `releases/`):**
- `BOTW_Persian_BCML_v2.2.7.zip` : for BCML users (v2.2.0 was TESTED; later versions only change font dots and credits): installs with no errors, game boots, Persian shows (BCML ON). Contains `rules.txt` (root) + `content/Font/Font_EU.sbfarc` + `content/Pack/Bootup_EUen.pack`, NO RSTB file (BCML rebuilds RSTB itself and deletes the mod's own).
- `BOTW_Persian_v2.1.9.zip` : manual Cemu graphic pack (BCML OFF). Folder `BOTW_Persian` with `rules.txt` + `content/Font`, `content/Pack`, `content/System/Resource/ResourceSizeTable.product.srsizetable`. Boots in Cemu (v2.0.1+ fixed the crash). Last user screenshot issue (clipped "Glide" button) fixed in v2.1.2, not yet re-verified in game.
- Both have the SAME text: new translation (colloquial) for 27,246 of 27,613 units; 547 units are empty (they are empty in the English original too; earlier notes said 365, that was a miscount); 14 files with unit-count mismatches keep older old-base text. Every build must have the same version number scheme: manual `BOTW_Persian_vX.Y.Z.zip` + BCML `BOTW_Persian_BCML_vX.Y.Z.zip`; patch = small fixes, minor = new batches, major = big changes. rules.txt `version = 7` is Cemu's format, never change it.

**Install steps to give the user (Persian, short):**
- BCML (recommended, BCML settings: EU English, Switch mode OFF, "Clean SARCs" OFF, "Disable RSTB estimation" OFF): delete any old `BOTW_Persian` folder from Cemu `graphicPacks`; BCML > Mods > Install > pick `BOTW_Persian_BCML_vX.Y.Z.zip` > Apply/Remerge; run the game (EU v1.5.0, language English).
- Manual: extract `BOTW_Persian` into Cemu `graphicPacks`, enable it in Cemu Graphic packs, BCML OFF/removed.
- After any build: Cemu must be restarted; if the game crashes at boot send the Cemu `log.txt`.

**Rules (user orders):** NEVER rewrite or restyle the translation (no wording changes, no term unification: «زیارتگاه» and «معبد» both stay as they are). Fix ONLY technical problems (font, RSTB, tags, numbers, overflow, line/page breaking, non-Persian letters, empty/untranslated text) and short clear translation slips (glued words, missing verb, extra quote). Build a new version only if something changed. reply in short simple Persian; he is not a programmer; he hates repeated tests, so audit before sending (run `work/audit_full.py`, render samples with `tools/render.py`); fix every screenshot problem and hunt simple problems yourself; names ONLY in CREDITS.txt (repo root + inside both zips), nowhere else; after EVERY update commit + push to GitHub `alialialalialo/botw-persian-wiiu` and say what was pushed (add both zips to `releases/`; do not create GitHub Release objects unless asked); update this file + the Claude Project doc `claude/HANDOFF.md` (project_write) + memory.

**Critical technical lessons:**
- RSTB base MUST be the user's real v1.5.0 table (upload 459a7954: 67992 entries, Msg_EUen 6479040, Font_EU.bfarc 9191776). Upload 2d737999 is another version: using it crashed Cemu at boot (v1.1.3, v2.0.0).
- چ (U+0686) must be converted with `work/fixche.fix_che` before building, or it renders detached.
- Pipeline: `work/apply_new.run(src=<old base pkl>, res=newtext_res2.pkl, post=post_new.post)` -> `work/pad_docmd.py` (pads LayoutMsg/DoCommand_00 labels) -> fixche -> `python3 -I work/pack3.py` (writes out/R4/BOTW_Persian; zip it). BCML zip = same minus RSTB, rules name "Zelda BOTW Persian BCML vX.Y.Z", rules.txt at zip root.
- BCML internals (read from BCML 3.9.27 source): texts are diffed against stock with msyt and rebuilt; mods with a `logs/` dir are treated as BNP (log generation skipped). Running BCML's compiled extension in this sandbox is denied, so test only by asking the user.

**STATE OF SOURCES (important, be honest with the user):**
- The canonical text file `work/mw_edited.pkl` in git is STALE (Final17, old old-base text). The real current text lives only inside the shipped `Bootup_EUen.pack` of the zips in `releases/` (shaped, visual order). The intermediate files `mw_edited_oldbase.pkl`, `newtext_res2.pkl`, `miss.pkl`, `mw_new2.pkl`, `pz.py` and the extracted translation packs were lost when the work container was replaced. To rebuild from scratch the next AI needs the user to re-attach: Setup.zip/.z01/.z02 (translation installer; extract statically, never run the exe), the vanilla files (Bootup_EUen.pack 658d3269, Font_EU.sbfarc 6fa730f3, RSTB 459a7954) and the Switch zip (for the Switch font used by pack3.py), then redo conversion with `work/newtext.py` + `work/convert2.py`.
- To make a small text fix without the lost pickles: extract the msbt files from the released Bootup_EUen.pack (inner Msg_EUen.product.ssarc), patch the visual-order shaped text for the specific unit (or write an inverse converter), and rebuild only the pack; keep Font and RSTB identical.

**Files in git:** `tools/` (botw_min.py SARC/MSBT/yaz0, bffnt.py, swfont.py, fontbuild.py, che_synth.py, textfix.py, shape.py, rstb.py, render.py, apply_edits.py, units.py), `work/` (pack3.py build, newtext.py/convert2.py/apply_new.py/post_new.py/pad_docmd.py/fixche.py new-translation pipeline, audit_full.py full audit, older scripts), `review/` (old sub-agent briefs), `releases/` (final zips), `README.md` (download/install/credits table).

## 0. User & communication rules
- User: Persian speaker (Asia/Tehran). Reply in **Persian**, short, simple, practical. He is not a programmer.
- He DISLIKES repeated tests: verify thoroughly yourself before sending a build; send one zip, not many.
- Whenever he sends screenshots of problems, fix every one of them.
- Credits: names appear ONLY in `CREDITS.txt` (user order 2026-12-06: remove all names from everywhere else: rules.txt, README, HANDOFF, scripts, memory; no permission notes). `CREDITS.txt` is in the repo root and inside both zips. Never write the credited names anywhere else.
- Outside AI/agent reviews that the user relays are only CANDIDATE lists (some findings were wrong, e.g. text looked garbled only when viewed flattened across page tags). Verify each on the real file per page before changing anything. Technical, reversible fixes: do them yourself and report. Translation-content changes or irreversible actions (force-push to purge old names from git history): ask first.

## 1. Goal (OBSOLETE, see READ FIRST)
Port the Persian translation (made for Switch v1.6) to the Wii U version 1.5.0 EU, run in Cemu 1.26.2f with game language EUen (English). Delivered as a Cemu **graphic pack** (folder `Persian_Final`: rules.txt, README_Credits.txt, content/Font, content/Pack, content/System/Resource). **BCML must be OFF** (when ON it merges/breaks the font+text pack and the Persian glyphs vanish). Optional: a BCML-compatible variant (one test zip exists, untested).

Latest build: `out/BOTW_Persian_Final12.zip` (user had not yet reported on it: check the look of «چ» and overflow after wrapping).

## 2. Technical facts
- Wii U files: SARC + Yaz0, **big-endian** MSBT (Switch is little-endian). BFFNT fonts with GX2-swizzled BC4 sheets. RSTB (ResourceSizeTable) entries must be >= real sizes.
- Persian text is stored **pre-shaped** (presentation forms FB50–FEFF). The Wii U engine is LTR only, so every line is stored in **visual (reversed) order**, brackets mirrored. Control tags (0,3) colour and (0,2) size are re-emitted per character. ZWNJ/ZWJ map to a zero-width glyph.
- Direction detection uses `_viol` (join violations) in tools/textfix.py; ties for short names are broken with word-boundary evidence.
- Raw U+0686 «چ» is converted to FB7A (isolated) / FB7B (final) / FB7C (initial) / FB7D (medial) by work/fixche.py. The Switch font's FB7A–D glyphs are WRONG («چشمه» looked like «غشمه»), so forms are synthesized from ج bodies + three drawn dots (tools/che_synth.py, draw_dots in fontbuild).
- Fonts rebuilt: Normal (ratio 39/105), NormalS (30/105), Caption (22/49), Special (71/52). Special was forgotten at first: the golden banner/quest titles were empty.
- Wrapping: `wrap_items` (tools/textfix.py) breaks lines at 1.08 × the English line max width, ONLY for units whose English text contains a newline. Single-line labels are never wrapped (a DLC button once wrapped into 3 lines). Space width is counted.

## 3. Files in the zip (OLD layout, see READ FIRST)
- `tools/` : botw_min.py (SARC/MSBT/yaz0), bffnt.py, swfont.py, fontbuild.py, che_synth.py, textfix.py, shaper/shape.py, rstb.py, apply_edits.py, etc. (`yaz0c` is a compiled C helper; source yaz0c.c)
- `work/pack3.py` : THE current full build (run `python3 -I work/pack3.py` from the project root; then zip `out/R4` → `out/BOTW_Persian_FinalNN.zip`). Loads `work/mw_edited.pkl` (the current edited text for all MSBT files).
- `work/mw_edited.pkl` : current text (already includes quest/NPC/subtitle rewrites AND fixche). **Do NOT re-run fixche on it.** Backups: mw_before_ev/dm/che.pkl.
- `work/fixche.py`, `work/merge_ev.py` (validator `ok()` + `collect()`), `work/chk.py`, `work/val.py`
- `review/BRIEF.md, BRIEF2.md (NPC), BRIEF3.md (subtitles)` : the prompts used for the rewriting sub-agents. `review/validate_edit.py` : validator. `review/dmc_NN.json` inputs (id, fa, en), `dmo_NN.json` outputs.
- `out/BOTW_Persian_Final12.zip` : the latest build.
- NOT included (copyrighted/large, the user has them): the original game files (Wii U Font_EU.sbfarc, Bootup_EUen.pack, ResourceSizeTable) and the Switch Romfs. pack3.py expects them at paths like `/root/.claude/uploads/.../Font_EU.sbfarc`, `r2/BOTW_Persian_FULL/...`, `sw/The Legend Of Zelda Breath Of The Wild/...`: ask the user to supply them and fix the paths at the top of pack3.py.

## 4. Text-rewriting pipeline (for "bookish/robotic" Persian)
`review/*c_NN.json` → sub-agents write `*o_NN.json` using the BRIEF → `validate_edit.py` checks: same ⟦n⟧ markers, same `\n` count, line length ≤ English max + 2, same Latin letters/digits → merge (`work/merge_ev.py` / `apply_edits.apply`) → `fix_yeh` → `fixche` → `pack3.py`. Rejected rewrites keep the old text. Style: natural spoken-ish Persian, meaning of the English preserved, no «گردد/گردید/لذا/هرگاه/همانا/سپاسگزارم»-style stiffness. Never replace «جهت» (means "direction") blindly: only «جهت اطلاع» etc.

## 5. History of bugs (don't repeat)
- Wrong «جهت»→«برای» replacement: reverted, redone with a safe list.
- 1099 NPC rewrites had never been applied: merged later.
- Rumor-book box empty: unbroken paragraphs + space-width bug in wrap_items: fixed.
- Short names displayed reversed: `_viol` tie fixed.
- All text vanished in Final10: BCML was enabled (user turned it off).
- «چ» looked like «غ»: synthesized glyphs. Three dots merged: dots drawn explicitly.
- Unknown: why «محققا» vanished in the "هسته باستانی غول‌پیکر" description (glyphs/data fine; maybe fixed by the new wrap).

## 6. Open items (OBSOLETE)
1. Wait for the user's in-game feedback on Final12 (چ look, overflow).
2. BCML-compatible build is untested.
3. Fix whatever his new screenshots show.

## 7. Install steps (OBSOLETE, see READ FIRST)
1. Unzip Final build. 2. Put `Persian_Final` in Cemu's `graphicPacks` folder. 3. Enable it in Cemu → Graphic packs. 4. BCML OFF. 5. Run EU v1.5.0 with English language.

## UPDATE (after Final15)
- Latest build: out/BOTW_Persian_Final15.zip. Subtitles rewritten in plain register (review/BRIEF4.md, d4c/d4o), glossary in work/glossary.py (names unified), segment-order fix in tools/textfix.py (reorder per timing tag (0,4),(1,0),(5,0..2)).
- Glossary decided by user: اوربوسا, داروک, مدوه, ریوال, سیدون, هادسون, هیولای مقدس, پلیدی, هایرول, ایزدبانو هایلیا, لوح شیکا, ظرف قلب, جام استقامت, معبد, گوی روح, بلای گانون, قهرمانان, دینرال/فاروش/نایدرا, سالار گرودو, دروازه‌ی سفر, درخت دکوی بزرگ, کوه مرگ, قهرمان داروک, ترمینال, قابلیت (rune), میزو کیوشیا, «مجسمه ایزدبانو».
- OPEN BUGS from Final13 screenshots: (1) ~430 NPC units are still ARABIC (from the source mod; files Npc_MamonoShop, Npc_Road_044/031/008/045, Npc_UMiiVillage031, Rito_BrosRock, Npc_SmallOasis010/011, Npc_RitoHatago001, TwnObj_Village_Korok_DekuTree_A_01 ...): translate to plain Persian. Detect with chars ة ى أ إ. (2) Speaker name label «درخت بزرگ دکو» must be «درخت دکوی بزرگ». (3) Next big task: rewrite bookish NPC dialogue in plain register, asking the user about ambiguous terms (AskUserQuestion), same pipeline as BRIEF4.
- Open question list from subtitle agents: Rhondson/Bolson names (wedding), Kass poems, "Buh-bye".
- Final17: second consistency pass: لانايرو, تابانتا, كيلتون, موبلين, نايدرا, كلاه رعد, گورو (not چورو), چشمه‌ی حكمت, رابی, هايرولی‌ها. Left as is by user choice: "Mr." (varies by character). Unresolved: Vasaaq (واساش/واساچ).

## UPDATE Final18
Third terminology pass + name decisions: مولدوگا, ريجو, بيدل, واساك. Still open: Arabic NPC units (432), bookish NPC dialogue.

## UPDATE (name change)
Pack renamed: folder `BOTW_Persian`, zip `out/BOTW_Persian.zip` (no build number; version is in rules.txt). Game Over text = «بازی تمام شد». Pack path in Cemu: put `BOTW_Persian` in graphicPacks (delete old `Persian_Final`).

## UPDATE v1.0.0
Versioning is now semantic: zip `BOTW_Persian_v1.0.0.zip`, pack name "Zelda BOTW Persian v1.0.0". Folder stays `BOTW_Persian`. Keep `version = 7` in rules.txt (that is the Cemu rules format, not ours). Bump: patch = small text fixes, minor = new batches (e.g. Arabic NPC translation), major = big changes.

## UPDATE v1.0.1
Game Over text = «شكست خورديد». Zip: BOTW_Persian_v1.0.1.zip.

## UPDATE v1.0.2
Credits file rewritten (adds install steps). rules.txt description updated.

## UPDATE v1.1.0
432 Arabic NPC units translated to plain Persian (review/ar_*). Open: bookish NPC dialogue rewrite.

## UPDATE v1.1.1
Found ~590 more Arabic NPC units (merchants, Rito bros, Mamono shop etc.) missed in v1.1.0; translated (review/ar2_*). Removed literal <br>/<color> tags from 30 units (Npc_oasis020). Audit heuristic: Arabic letters/function words without Persian ones.

## UPDATE v1.1.2
Removed literal {variable} (Npc_HighMountain010), unified Molduga variant مولدوراژيك, last Riju/Vasaaq stragglers.

## UPDATE v1.1.3
RSTB fixed: now built from the real v1.5.0 table (uploads 2d737999) changing only Font_EU.bfarc and Msg_EUen entries. Before it came from another version (3,886 entries smaller than v1.5.0, 4 missing). Audited: SARC structure, MSBT labels/unit counts, BFFNT headers/CMAP all OK.

## UPDATE v2.0.0
Text replaced with the new translation (colloquial, complete). Source: PC installer "Savage Wind" (LE, pre-shaped visual order), extracted statically.
Conversion: work/newtext.py (model E: strip U+2000-200A padding, per-line reverse, re-reverse LTR runs, mirror brackets, rebuild ZWNJ, LE tag params -> ⟦k⟧ markers), work/apply_new.py applies by English unit tags, work/post_new.py normalizes terms (Molduga/Riju/Beedle/Vasaaq etc).
Result: 24,595 units replaced; 2,653 units (tag-type mismatch) + 547 empty (originally written as 365, miscount) + 14 files with unit-count mismatch keep the old old-base text (may still be bookish). Backup of old text: work/mw_edited_oldbase.pkl (not committed, large).
Credits: see CREDITS.txt. rules.txt name "Zelda BOTW Persian v2.0.0", version = 7 (Cemu format).
NOT tested in game yet. Awaiting screenshots.

## UPDATE v2.0.1
CRASH FIX. v1.1.3 and v2.0.0 crashed Cemu at boot (loading Pack/Bootup_EUen.pack). Cause: v1.1.3 wrongly switched the RSTB base to upload 2d737999 (a different game version: Msg_EUen 6026624, Font 3662176, 58726 entries). The user's real v1.5.0 table is upload 459a7954 (67992 entries; Msg_EUen 6479040 == real decompressed Msg size 6478648; Font 9191776). pack3.py now uses 459a7954 again, Font=newv, Msg=base+0x20000. DO NOT use 2d737999. (v1.1.3 note above is wrong.)

## UPDATE v2.0.2
Removed README_Credits.txt from the pack (superseded by v2.1.4: credits now only in CREDITS.txt). work/credits.txt deleted. Pack = rules.txt + content/. Same text/RSTB as v2.0.1.

## UPDATE v2.0.3
v2.0.1 booted in Cemu (user screenshot). Bug: letter چ (U+0686) appeared detached/isolated. Cause: new-translation-based text kept raw U+0686 (+ZWJ), the old pipeline converted it to the font's synthesized forms FB7A-FB7D via work/fixche.py (fix_che). FIX: after apply_new, ALWAYS run fixche.fix_che(mw) on mw_edited before pack3 (script in HANDOFF: python -c using work/fixche). All 9,997 che now FB7A-D; render check OK (tools/render.py). Pipeline order: apply_new -> fix_che -> pack3.

## UPDATE v2.0.4
Self-audit (render + scans). Found 3 untranslated English NPC units (Npc_oasis013 #13/#16 merchant bomb/ice arrows, Npc_Road_009 #21 Lover's Pond): translated to colloquial Persian. Collapsed double spaces in 13 Persian units. StaffRoll English credits intentionally left (original). Remaining known: ~2,653 fallback units keep older text.

## UPDATE v2.1.0
Converted the previously-skipped tag-mismatch units (2,651) with work/convert2.py: lenient tag matching (cosmetic (0,2)/(0,3) tags matched by type, or dropped if counts differ; functional tags must match the English set exactly, else fallback). Now 27,246 of 27,613 units use new-translation text; only 547 empty units (written as 365 at the time, miscount) + 14 count-mismatch files keep old text. All 29,730 units verified to have the same functional tags as English. Terms unified in post_new: جانور مقدس -> هیولای مقدس, محفظه‌ی قلب -> ظرف قلب, حلقه‌ی استقامت -> جام استقامت.
Pipeline: apply_new.run(src=mw_edited_oldbase.pkl, res=newtext_res2.pkl, post=post_new.post) -> fixche.fix_che -> pack3.py.

## UPDATE v2.1.1
Full audit (work/audit_full.py): 1091 msbt, 29,730 units, labels/ATR/sections identical to original, all codes mapped in all 4 fonts, RSTB only Font+Msg changed (Msg 6610112 >= 5.82M actual), no leaks (<br>, ⟦⟧), no untranslated English (except StaffRoll names), the 547 empty units (written as 365 then, miscount) are empty in the English original too. Fixes: Latin ? and , -> ؟ and ، in Persian units; Medoh مدو -> مدوه (user decision). Faron/فارون and Rivan/ریوان are different characters, left alone.

## UPDATE v2.1.2
Screenshot: button prompt "سر خوردن در هوا" (LayoutMsg/DoCommand_00 #0, Glide) was clipped at the start letter. Fix: work/pad_docmd.py pads all 38 single-line labels of DoCommand_00 with 2 spaces at logical start and 1 at the end. Pipeline now: apply_new -> pad_docmd (reads mw_new2.pkl, runs fix_che, writes mw_edited.pkl) -> pack3. Not verified in-game: if still clipped, shorten the label (e.g. "پرواز") or widen padding.

## UPDATE v2.2.0 (BCML edition) — UNTESTED
User wants a version that works with BCML ON. Findings from BCML 3.9.27 source (sdist, read statically; running its rust ext was denied by the sandbox classifier, so NOT tested):
- BCML diffs mod Bootup_EUen.pack vs stock via msyt (texts.rs) and rebuilds the pack itself; mod's own RSTB file is deleted at install and RSTB is recomputed (rstb crate: round32(decomp)+0xe4+per-ext const). Stock Font RSTB = decomp+8200, Msg = decomp+392 so BCML's formula is expected to be fine.
- Install a plain graphic pack (rules.txt + content/, no logs/ dir) via BCML Install; BCML generates logs itself. If a mod has a logs/ dir BCML treats it as a BNP and skips generation.
- Package: BOTW_Persian_BCML_v2.2.0.zip = rules.txt (name "Zelda BOTW Persian BCML v2.2.0") + content/Font/Font_EU.sbfarc + content/Pack/Bootup_EUen.pack, NO RSTB file. Same text as v2.1.2 (non-BCML pack stays at v2.1.2, BCML off).
- Unknown risk: msyt parse/rebuild of our tags for all 27k units, and BCML settings lang must be EUen. If user reports BCML error, ask for BCML log.

## UPDATE: releases in git
User tested BOTW_Persian_BCML_v2.2.0.zip: installed through BCML with no errors, game boots and works (BCML ON). Both builds are stored in releases/ (BCML v2.2.0 + manual v2.1.2); README.md has the download/install table. Keep both in git for every future version (manual zip BOTW_Persian_vX.Y.Z.zip + BOTW_Persian_BCML_vX.Y.Z.zip). The BCML build = manual build minus content/System/Resource RSTB, rules name "Zelda BOTW Persian BCML vX.Y.Z", zip with rules.txt at root. (No GitHub Release object created: not requested.)

## UPDATE v2.1.3 / BCML v2.2.1 (dotted letters)
- User complaint: dots of ی/پ/ب/ت/ث inconsistent (ی one stuck blob, پ dots detached, ت=ث).
- Fix: tools/fontbuild.py norm_dots() redraws dots of all dotted letters as uniform crisp squares (pair = 2 dots, triple = triangle, single slightly bigger), DOTSPEC table. Hooked in build() before sharpen_dots.
- work/build_font_only.py VERSION_MANUAL VERSION_BCML (env SWFONT=path to Switch Font_EU.sbfarc) rebuilds fonts only, taking the text from releases/BOTW_Persian_v2.1.2.zip (so keep a text source in releases/ or adjust the script). Text unchanged. NOT yet tested in game.
- NOTE: the script now reads text from releases/BOTW_Persian_v2.1.9.zip (edit the zip name and the BCML zip name in the script on the next version).

## UPDATE v2.1.4 / BCML v2.2.2 (credits)
User order: names removed from everywhere, only CREDITS.txt keeps them. rules.txt description is neutral. CREDITS.txt added to repo root and both zips (root of BCML zip, inside BOTW_Persian/ of manual zip). Font/text/RSTB identical to v2.1.3.

## UPDATE v2.1.5 / BCML v2.2.3 (full problem review)
- Reviewed an outside AI's problem list; verified each item. Real: "Central Hyrule" (LocationMarker #169) was untranslated -> now «هایرول مرکزی»; 94 Japanese dev-leftover units (Yorozuya_Kaiwa, PlayerItem, QL_Gaman, MapConstActive, Demo133_0, QL_GanonQuest) are Japanese in the ORIGINAL English files too (unused) but had been reversed by the pipeline -> restored to original bytes. Not problems: "Xenoblade Chronicles 2" (game title, kept Latin), StaffRoll English names, dev placeholder text (SHEIKAHSLATE.., alphabet strings), 547 empty units (empty in the English original too; the earlier "365" was a miscount), garbled "Ø" characters (the other AI's encoding bug).
- Tool: work/patch_release.py OLD_M OLD_B NEW_M NEW_B patches units of the latest released zips (works without the lost pickles): edit its section 1 to add new unit fixes (visual(logical) shapes+reverses a logical Persian string; checks every code exists in the font). Font and RSTB untouched.
- Cleanup: old out/ zip with credits, .bak and .pyc removed from git. Git HISTORY still contains the credited names in old commits (rewriting history = force push, not done; ask the user).
- Do NOT install both builds together (same path/name): one of manual or BCML only.
- Still untested in game: Glide button padding, dots (v2.1.3+).

## UPDATE v2.1.6 / BCML v2.2.4 (digits, parentheses, Cyrillic)
- Found by a second outside review, verified by me: (1) multi-digit Persian numbers (U+06F0-06F9, also with ٬ separators and a leading/trailing ×) were stored REVERSED in 421 runs (e.g. «۰۰۲» for 200; 395 confirmed against the English number, 7 more like ۱۰ thousand) because the visual-order step reversed LTR number runs. Fixed by reversing every such run back. Latin digits were fine. (2) 9 single-line units had flipped parentheses (first paren in visual order was ")" while both parens on the same line): OptionWindow_00 #10,12,41-44, Item #338,339,341. Parens split across two lines (e.g. Npc_HighMountain025 #12) are CORRECT, do not touch. Rule: in visual (LTR) storage the leftmost paren glyph must be "(". (3) MiniGame_00 #5 had a Cyrillic "м" (it is Cyrillic in the original too) -> Persian م (FEE1).
- Tools: work/fix_digits_parens.py (one-time, NOT idempotent, already applied: do not run it again on v2.1.6+), work/audit_release.py RELEASE_ZIP (new audit that works from the zip + vanilla pack: unit counts, non-text sections identical to vanilla, unmapped glyphs, reversed digits vs English numbers, flipped parens, Cyrillic, leaks). v2.1.6 audit: 29,730 units, 0 problems. audit_full.py cannot run any more (needs lost files): use audit_release.py.
- Pipeline rule for any future text: after the visual-order step, digit runs (and × next to them) must stay left-to-right.
- Not tested in game yet (same as before: Glide, dots, now digits too).

## UPDATE v2.1.7 / BCML v2.2.5 (garbled units rewritten)
- Third outside review (v2.1.6 otherwise OK: RSTB, fonts, numbers, parens, Cyrillic). Confirmed real: Npc_Kakariko002 #8 (sentence pieces landed in the wrong timing segments: «...انتخابش کنه، از» then the next page had «با راهنمایی این کلمات»), Npc_HatenoVillage031 #66 (3 quotes, verb missing), and the same bug class in StolenBook #16, Demo105_0 #1/#4/#8, Demo132_0 #0. Rewrote these 7 units from logical Persian templates.
- Demo104_0 #23 «۰۱ ... →» is correct as is (English original is "01 falls down→...", dev note). Not a bug.
- IMPORTANT understanding: timing/page tags (5,0)(5,2) = new page, so text on the same DATA line across such a tag is on different pages; (0,4) = pause inside the same line: segments are emitted left-to-right in spoken order, so a sentence cut at a mid-line (0,4) tag reads in swapped order in RTL. Rule for new/rewritten text: put "\n" before every timing group that has no (5,x) tag.
- Tools: work/rewrite_units.py OLD_M OLD_B NEW_M NEW_B + work/rewrite_specs.py (dict {(file,idx): logical Persian template with ⟦k⟧ = k-th tag of the English unit, "_" = ZWNJ}) rebuilds units through textfix.reorder_unit with the same wrap limits as pack3 (چ uses FB7A-D). Edit rewrite_specs.py for the next batch (replace the dict, old specs already applied). work/viewunit.py FILE IDX [zip] shows English and logical Persian of one unit. work/scan_broken.py [zip] lists candidate units (mid-line (0,4)-type tag after an unfinished Persian segment; Tips/ skipped): 17 candidates in v2.1.6, 7 rewritten (scan now shows 14 incl. non-bugs), the rest are NOT confirmed bugs, only candidates: Npc_HatenoVillage025 #22, HighMountain037 #43, Gerudo_Ch_Poison #8, Npc_kokiri002 #0, Goron025 #37, Road_030 #8, Lanayru003 #12, MiniGame_ShieldSurfing #18, TamourPlainHatago_003 #36, GambleTreasureBox #27, Road_026 #6, King_Vagrant006 #3.
- Terms: do NOT unify زیارتگاه and معبد (user decision 2026-12-06).
- Tested in game: nothing from v2.1.3 onward (Glide, dots, digits, these units).
- Overflow audit (new): `python3 work/audit_release.py RELEASE.zip --overflow` compares per-unit max line width (font glyph advances) and line count with English. v2.1.7: only 3 multi-line units wider than 1.08x English (Npc_Road_028 #8 1.16 = short "*huff*" lines, Npc_HyruleWestHatago002 #1 1.12, Demo660_0 #1 1.09) and 141 units with more data lines than English (mostly +1/+2 because Persian wraps earlier; largest ErrorMessage #7 6 vs 2, Rito_BrosRock #10, Npc_TabantaBridgeHatago003 #7, Npc_Goron030 #10, Demo132_0 #0 4 vs 1). Data lines span page breaks, so these are candidates, not confirmed overflows: only a test in game shows if a box clips.
- Checked and fine: ErrorMessage #7 «SD» (earlier viewer showed it reversed only because the viewer reverses whole lines); URLs `support.nintendo.com` are stored forward in all units.

## UPDATE v2.1.8 / BCML v2.2.6 (rollback of style rewrites)
- User rule (2026-12-06): do not rewrite translation text; technical fixes only; «زیارتگاه» stays. So the v2.1.7 rewrites were REVERTED to the original v2.1.6 text: Demo105_0 #1/#4/#8, Demo132_0 #0, StolenBook #16, Npc_Kakariko002 #8 (restored bytes from the v2.1.6 zip, available in git history: `git show <commit before v2.1.7>:releases/BOTW_Persian_v2.1.6.zip`).
- Re-analysis: Npc_Kakariko002 #8 was NOT garbled. The "glued words / swapped sentences" came from viewing the data flattened across page tags ((5,0)/(5,2) = new page; text on the same data line across them is on different pages). The page/segment structure of the original is coherent. The only real slip there: the quote used ASCII " (also English) while the rest uses « ». Fixed by swapping the two quote chars (line-end » opening, next-line-start « closing in visual order). Do NOT judge units by flattened logical views; the scan_broken.py candidates are NOT confirmed bugs (only candidates).
- Npc_HatenoVillage031 #66: three guillemets (one extra) and verb missing -> same words + «ختم بشه», one quote pair (rebuilt through textfix.reorder_unit with the English wrap limit).
- Kept from v2.1.7: nothing except these two minimal fixes; Central Hyrule «هایرول مرکزی» (was untranslated) and the Japanese dev-unit restore from v2.1.5 stay.
- Tool: work/restore_fix.py ORIGINAL_v2.1.6_ZIP OLD_M OLD_B NEW_M NEW_B (one-time, already applied). work/rewrite_units.py + rewrite_specs.py exist for future TECHNICAL rebuilds from logical templates only; do not use them to restyle text.
- Not tested in game: everything since v2.1.3.

## UPDATE v2.1.9 / BCML v2.2.7
- One glued word fixed: EventFlowMsg/Npc_Goron030 #10 «متروکهست» -> «متروکه‌ست» (ZWNJ inserted, ه final form FEEA, س initial form FEB3 in the visual text). Only this unit changed (work/fix_goron030.py, one-time). Template for similar single-word fixes: patch the visual glyph codes of that unit, rebuild the pack, keep font/RSTB.
- Nothing else open; remaining step is the user's in-game test (everything since v2.1.3: Glide, dots, digits, parentheses, Central Hyrule, units fixed in v2.1.8/2.1.9).
