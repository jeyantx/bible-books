# Brief for writing an Ezekiel chapter page

> Copy to `research/ezekiel/AGENT-BRIEF.md` and replace `ezekiel` (slug, e.g. romans), `26` (NWT number), and the template page path.

Repo: /Users/jeyant-10189/Work/Personal/jw/bible-books — read `STANDARDS.md`, `research/translation-guide.md`, `research/icon-prompts.md`, and **`books/ezekiel/1.html` (the template — copy its structure, classes, tabs and tone exactly)**. Look at `assets/app.js` only to understand features (refs auto-link, `data-src` chips, `data-person` avatars, `data-go`, verse pane from `data-parts`).

Audience: Tamil-speaking Jehovah's Witnesses doing personal research. Simple, clear Tamil (current NWT wording), story-like where useful, deep but easy. Not playful. Every claim traceable to jw.org / wol.jw.org.

## Files you write (only these — other agents work in parallel)
- `books/ezekiel/<N>.html` — the chapter page (copy 1.html's head, bar, shell, tabs; change chapter-specific content). In the bar's `.chsel`, make chapters 1–6 all links (`<a href="K.html">K</a>`), with `class="on"` on <N>.
- `research/ezekiel/<N>-sources.md` — raw notes + every URL you used (save early, update as you go).
- `data/_pending/<N>-sources.json` — NEW source keys you cite with `data-src` (same shape as `data/sources.json`: pub, title, summary (Tamil, 2-3 sentences, your own words), url). Reuse existing keys from `data/sources.json` when the same article is cited.
- `data/_pending/<N>-people.json` — NEW people/places for the நபர்கள் tab (same shape as `data/people.json`; `img` = `people/<key>.jpg` or `places/<key>.jpg`; also add `"icon_desc"` (English description for the icon generator) and `"accent"` (muted hex, not used yet by others). Reuse keys that already exist in data/people.json — don't redefine them.
- Optional: `tools/ezekiel<N>_map.py` + inline SVG, if the chapter has real movement (copy `tools/galatians1_map.py`'s approach and CSS classes). Otherwise the வரைபடம் tab can use the B13 map / nwtsty media images.
- Optional images: save to `assets/img/ezekiel/` (jw.org / wol media only, resized with `sips -Z 1400`), credited with a source chip.

Do NOT edit 1.html, app.js, style.css, data/sources.json, data/people.json, data/verses-ta.json (the lead merges). Do NOT commit or push.

## Research method
- Tamil study Bible: `https://wol.jw.org/ta/wol/b/r122/lp-tl/nwtsty/26/<N>`; English (full study notes): `https://wol.jw.org/en/wol/b/r1/lp-e/nwtsty/26/<N>`.
- Fetch with `curl -sL -A "Mozilla/5.0" URL -o file`, strip tags with a small Python script (`python3 -I`). Keep downloads in your own temp folder.
- Per verse, open the Research Guide links listed on the study page (Tamil first, English if no Tamil). Also the media gallery (`/en/wol/gallery/r1/lp-e/nwtsty/26/<N>`) — download images from `/en/wol/mp/...` URLs.
- Look for more: wol search `https://wol.jw.org/en/wol/s/r1/lp-e?q=Ezekiel+<N>%3A<v>&p=par` (skip schedules/indexes), recent Watchtower study articles, Insight (it), si “Bible Book Number 26”, the w0x “Highlights from ezekiel” article, lfb lessons, bt chapters.
- Use English sources freely but write Tamil with the terms in `research/translation-guide.md`; check unknown terms against the Tamil NWT text of the verse. Append any new term pairs you verified to the end of your `<N>-sources.md` under "## Translation terms" (lead merges them).
- Hebrew Scripture quotations Paul uses: show the original verse and explain why he uses it.
- Keep publication hedging ("இருக்கலாம்", "தெரிகிறது"). Your own suggested cross-references must be labelled "ஒப்பிட்டுப் பார்க்க". No speculation presented as fact.

## Page content (same tabs as chapter 1)
சுருக்கம் (structure bar by the nwtsty Tamil outline, 5-min gist, 6-10 key points, one-line callout) · கதை (chapter in order as questions: “பவுல் சொல்வது” + “ஏன்” reasoning; background from Acts/Hebrew Scriptures only where it explains a verse; end with the argument chain; this is the heart — make Paul's reasoning easy) · ஆய்வு (verse-group `<details class="vs">` with `.vref` like `2:11–14`, Greek boxes, cross-refs, lessons, chips) · பெரிய விஷயங்கள் (only the question headings the chapter really answers + any other important one) · பின்னணி (only what is new vs chapter 1 — don't repeat the book intro; link to other Bible books) · வரைபடம் · காலம் (map/timeline relevant to this chapter) · நபர்கள் (table with avatars) · பாடங்கள் (lessons + review Q&A, each answer with “ஆதாரம்:” refs).
`data-parts` on the verse pane = the nwtsty Tamil outline ranges for this chapter.

## Don't repeat / don't miss
Don't repeat earlier chapters' material — link back with a short sentence at most. Each chapter must cover its own key items, interesting facts and the Hebrew Scripture background. Minimum checklist per chapter is given in your task.

## Quality bar (self-check before finishing)
Every `data-src` key exists in data/sources.json or your pending file · every `data-person` key exists in data/people.json or your pending file · all URLs open (no "இது இல்லை" page) · HTML is well-formed (same nesting as 1.html) · Tamil uses current NWT terms · no English left in Tamil text except Greek/transliteration and English source titles.
Report at the end: files written, new source keys, new people/places, anything uncertain.


## Required layout decisions (from playbook/decisions.md)
- Tab order: mob வசனங்கள் · ஆய்வு · சுருக்கம் · கதை · பெரிய விஷயங்கள் · பின்னணி · வரைபடம் · காலம் · நபர்கள் · பாடங்கள்.
- சுருக்கம்: "ஒரே வரியில்" callout first. கதை: no intro paragraph; about the chapter itself (not a biography).
- நபர்கள்: people rows first, then places. Every review answer ends with "ஆதாரம்:".
- Crumbs: `<a class="c-home" href="../../">புத்தகங்கள்</a><span class="sep c-home">›</span><a href="./">BOOK</a><span class="sep">›</span><b><span class="c-long">அதிகாரம் </span>N</b>`.
- Verse pane head: `<b>வசனங்கள்</b> <span class="ph-sub">புதிய உலக மொழிபெயர்ப்பு</span>`.
- Check the latest Watchtower study editions for **adjusted explanations** of this chapter and use the newest one.


## Ezekiel specifics (read carefully — this book is prophecy, not a letter)
- **Template:** copy `books/galatians/1.html` for structure, classes, tabs, crumbs, scripts. Change: `<body class="app" data-book="26" data-chapter="N">`, crumbs (`<a href="./">எசேக்கியேல்</a>`), chapter selector links 1–5 (`.chsel`, `on` on N; this is a 48-chapter book but only 1–5 exist now — show only 1–5), `data-parts` from the Tamil NWT outline of the chapter (see below), wol links `https://wol.jw.org/ta/wol/b/r122/lp-tl/nwt/26/N` (NOT nwtsty — there are no study notes for the Hebrew Scriptures).
- **No study notes.** Main sources instead:
  1. Tamil NWT chapter page `https://wol.jw.org/ta/wol/b/r122/lp-tl/nwt/26/N` — outline headings (for data-parts), footnotes, marginal refs, and the per-verse "இன்டெக்ஸ் / ஆராய்ச்சிக் கையேடு" links (follow every one). English: `https://wol.jw.org/en/wol/b/r1/lp-e/nwtsty/26/N` (has media + Research Guide).
  2. **“தூய வணக்கம்” (rr) book** — Tamil chapters: ch1 1102017161, ch2 1102017162, **ch3 1102017163 (“கடவுள் எனக்கு ஒரு தரிசனத்தைக் காட்டினார்” — Ezekiel 1 vision)**, **ch4 1102017164 (four-faced living creatures — Ezekiel 1)**, ch5 1102017165, **ch6 1102017166 (“இப்போதே உனக்கு அழிவு வந்துவிட்டது!” — Ezekiel 4, 5, 7)**, **ch11 1102017171 (watchman — 3:16-21 with 33)**. URL: `https://wol.jw.org/ta/wol/d/r122/lp-tl/<id>`; English edition: find via `https://wol.jw.org/en/wol/publication/r1/lp-e/rr`. rr has many boxes, timelines and pictures — use them (download large `/wol/mp/` images; check size ≥900px; never enlarge).
  3. si “Bible Book Number 26—Ezekiel” (English `https://wol.jw.org/en/wol/d/r1/lp-e/1101990087`; find Tamil), it-1 “Ezekiel” and “Ezekiel, Book of”, the w07 “Highlights From the Book of Ezekiel” articles, lfb lessons about Ezekiel if any, recent Watchtower study articles citing the chapter (wol search).
- **Check for adjusted explanations.** Since 2015 jw.org explains Bible events as prophetic types only where the Scriptures clearly say so. Use the newest explanation (rr 2018 or later Watchtowers) and never an older typological one.
- **கதை tab format for prophecy:** each part = “எசேக்கியேல் பார்த்தது / கேட்டது” (what he saw, heard or was told to do — simple) + “அர்த்தம்” (what it meant for the exiles then) + where jw.org applies it today (“இன்று நமக்கு” — only as jw.org does). Historical background (Jehoiachin's exile 617 B.C.E., the exiles at the river Chebar / Tel-abib, Jerusalem's destruction 607 B.C.E.) only where it explains a verse.
- **பெரிய விஷயங்கள்:** Ezekiel's key phrase “நான் யெகோவா என்று நீங்கள் தெரிந்துகொள்வீர்கள்” — show how the chapter sanctifies Jehovah's name; Jehovah's unique qualities shown (e.g. his glory, holiness, justice with mercy, patience in warning). Pure worship restored is the book's theme (rr).
- **People/places:** reuse existing keys in data/people.json; new ones (ezekiel, jehoiachin, babylon, chebar, tel-abib, jerusalem exists…) go to your pending file with icon_desc/accent. Coordinate names: use key `ezekiel` for the prophet, `babylon`, `chebar` (river), `telabib`.
- **Maps:** chapter 1 owns an exile map (Jerusalem → Babylon, the Chebar, Tel-abib) — adapt `tools/galatians1_map.py` to a new bounding box as `tools/ezekiel1_map.py`. Other chapters reuse it or use rr pictures/timelines.
- **Dates/numbers** (e.g. the 390 and 40 days of ch 4) must be explained exactly as rr/it explain them, with their hedging.
