# -*- coding: utf-8 -*-
"""Build books/ezekiel/index.html (book overview) from the chapter pages + fixed content
taken from research/ezekiel/book-notes.md. Re-run after chapter titles change.

Usage: python3 tools/ezekiel_book_page.py
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = 'ezekiel'


def txt(x):
    return html.unescape(re.sub(r'<[^>]+>', '', x)).strip()


def chip(key, label, url):
    return f'<a class="src" data-src="{key}" href="{url}">{label}</a>'


GWT = chip('gwt-26', 'gwt 2026', 'https://wol.jw.org/ta/wol/d/r122/lp-tl/1102026526')
SI = chip('si-26', 'si 133-138', 'https://wol.jw.org/ta/wol/d/r122/lp-tl/1101990087')
RR2B = chip('rr-box2b', 'rr பெட்டி 2ஆ', 'https://wol.jw.org/ta/wol/tc/r122/lp-tl/1102017162/0')
RRCL = chip('rr-clarif', 'rr விளக்கங்கள்', 'https://wol.jw.org/ta/wol/d/r122/lp-tl/1102017189')


def main():
    chapters = []
    for p in sorted(glob.glob(os.path.join(ROOT, 'books', BOOK, '[0-9]*.html')), key=lambda p: int(re.search(r'(\d+)\.html$', p).group(1))):
        s = open(p, encoding='utf-8').read()
        n = int(re.search(r'(\d+)\.html$', p).group(1))
        h1 = re.search(r'<h1>(.*?)</h1>', s, re.S); lead = re.search(r'<p class="lead">(.*?)</p>', s, re.S)
        chapters.append((n, txt(h1.group(1)) if h1 else f'அதிகாரம் {n}', txt(lead.group(1)) if lead else ''))
    ppl = json.load(open(os.path.join(ROOT, 'data/people.json'), encoding='utf-8'))
    used = set()
    for n, _, _ in chapters:
        used |= set(re.findall(r'data-person="([^"]+)"', open(os.path.join(ROOT, 'books', BOOK, f'{n}.html'), encoding='utf-8').read()))
    def card(k):
        v = ppl[k]; short = re.split(r'\s*\(', v['name'])[0]
        return f'<button class="pcard" data-person="{k}"><img class="avatar{" place" if v["kind"]=="place" else ""}" data-person="{k}" data-role="{v["role"]}" src="../../assets/icons/{v["img"]}" alt="" loading="lazy"><span>{html.escape(short)}</span></button>'
    people = ''.join(card(k) for k in ppl if k in used and ppl[k]['kind'] != 'place')
    places = ''.join(card(k) for k in ppl if k in used and ppl[k]['kind'] == 'place')
    chap_btns = ''.join(f'<a href="{n}.html">{n}</a>' for n, _, _ in chapters)
    cards = ''.join(f'<a class="ccard" href="{n}.html"><span class="cnum">{n}</span><div><h3>{html.escape(t)}</h3><p>{html.escape(l)}</p></div></a>' for n, t, l in chapters)
    page = f'''<!doctype html>
<html lang="ta">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>எசேக்கியேல் — ஆய்வு</title>
<link rel="icon" type="image/png" href="../../assets/brand/favicon-64.png">
<link rel="manifest" href="../../manifest.webmanifest">
<meta name="theme-color" content="#f6f5f2">
<link rel="apple-touch-icon" href="../../assets/brand/apple-touch-icon.png">
<meta name="description" content="எசேக்கியேல் புத்தகம் — முழுக் கண்ணோட்டம்: எழுதியவர், காலம், அமைப்பு, முக்கியச் செய்தி, காலவரிசை, நபர்கள்">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Tamil:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/style.css">
<script src="../../assets/app.js"></script>
</head>
<body data-book="26">
<header class="bar"><a class="brand" href="../../" aria-label="முகப்பு"><img src="../../assets/brand/logo-96.png" alt="" width="28" height="28"></a><nav class="crumbs"><a class="c-home" href="../../">புத்தகங்கள்</a><span class="sep c-home">›</span><b>எசேக்கியேல்</b></nav><div class="spacer"></div><button class="icon-btn" id="search-btn" aria-label="தேடு"><i data-i="search"></i></button><button class="icon-btn" id="reader-btn" aria-label="மெனு"><i data-i="menu"></i></button></header>
<main class="page">
<div class="book-hero">
  <div>
    <div class="eyebrow">பைபிள் புத்தக எண் 26</div>
    <h1>எசேக்கியேல்</h1><nav class="chapters chapters-top" aria-label="அதிகாரங்கள்">{chap_btns}</nav>
    <div id="continue" class="continue inline" hidden></div>
    <p class="lead">எருசலேமின் அழிவைப் பற்றியும், யூதர்கள் தாய்நாட்டுக்குத் திரும்புவார்கள் என்பதைப் பற்றியும் யெகோவா கொடுத்த தரிசனங்கள் மற்றும் தீர்க்கதரிசனங்கள் — “நான் யெகோவா என்று நீங்கள் தெரிந்துகொள்வீர்கள்.”</p>
    <div class="meta"><span><i data-i="user"></i>எசேக்கியேல்</span><span><i data-i="pin"></i>பாபிலோன்</span><span><i data-i="calendar"></i>கி.மு. 613 – சுமார் 591</span><span><i data-i="book"></i>48 அதிகாரங்கள்</span></div>
  </div>
</div>

<details class="sec"><summary><h2><i data-i="milestone"></i>புத்தகத்தின் அமைப்பு — ஒரே பார்வையில்</h2></summary>
<div class="sec-body"><div class="flow">
  <div class="flow-step"><small>1:1–3:27</small><b>எசேக்கியேல் தீர்க்கதரிசியாக நியமிக்கப்படுகிறார்</b><span>பரலோக ரதத்தின் தரிசனம்; சுருளைச் சாப்பிடுகிறார்; காவல்காரனாக நியமிக்கப்படுகிறார்.</span></div>
  <div class="flow-step"><small>4:1–24:27</small><b>எருசலேமுக்கு எதிரான தீர்ப்பு</b><span>நடித்துக் காட்டிய தீர்க்கதரிசனங்கள்; ஆலயத்தில் நடந்த அருவருப்பான காரியங்கள்; கி.மு. 607-ல் அழிவு.</span></div>
  <div class="flow-step"><small>25:1–32:32</small><b>சுற்றியுள்ள தேசங்களுக்கு எதிரான தீர்ப்பு</b><span>எருசலேமின் அழிவைப் பார்த்து சந்தோஷப்பட்ட தேசங்கள் — தீரு, எகிப்து, ஏதோம்…</span></div>
  <div class="flow-step"><small>33:1–48:35</small><b>தூய வணக்கம் திரும்ப நிலைநாட்டப்படும்</b><span>“ஒரே மேய்ப்பன்”, உலர்ந்த எலும்புகள், கோகு, ஆலய தரிசனம் — “யெகோவா அங்கே இருக்கிறார்.”</span></div>
</div>
<p class="small muted">அமைப்பு: {GWT} {SI}</p></div></details>

<details class="sec"><summary><h2><i data-i="list"></i>அதிகாரங்கள்</h2></summary>
<div class="sec-body"><div class="ccards">{cards}</div></div>
</details>

<details class="sec"><summary><h2><i data-i="key"></i>முக்கியச் செய்தி — “நான் யெகோவா என்று நீங்கள் தெரிந்துகொள்வீர்கள்”</h2></summary>
<div class="sec-body">
<div class="callout gold"><b><i data-i="target"></i>பைபிளின் செய்தியோடு சம்பந்தம்</b>யெகோவாவின் பெயருக்கு வந்த களங்கத்தை நீக்குவதுதான் எல்லாவற்றையும்விட முக்கியம் என்பதை இந்தப் புத்தகம் அழுத்தம்திருத்தமாகச் சொல்கிறது. {GWT}</div>
<ul>
<li>“நான் யெகோவா என்று நீங்கள் தெரிந்துகொள்வீர்கள்” என்ற வார்த்தைகள் கிட்டத்தட்ட 60 தடவை வருகின்றன (உதாரணம்: எசே 36:11). “உன்னதப் பேரரசராகிய யெகோவா” என்பது 200-க்கும் அதிகமான தடவை.</li>
<li>அதன் அர்த்தம்: கீழ்ப்படியாத யூதர்கள் தண்டனை மூலம் (6:9, 10), எதிரிகள் நியாயாதிபதியாக அவரைப் பார்த்து (25:17), உண்மை வணக்கத்தார் வாக்குறுதிகளை நிறைவேற்றுகிறவராக அவரைப் பார்த்து (28:26) — எல்லாரும் அவர் யார் என்று தெரிந்துகொள்வார்கள்.</li>
<li>தன் பெயர்மேல் வந்த களங்கத்தை நீக்குவதே அவருடைய நோக்கம் (36:22; 39:7); அவர் அதைப் பரிசுத்தப்படுத்தும்போது உண்மை வணக்கத்தார் நன்மை அடைகிறார்கள் (34:25-28; 39:25).</li>
<li><b>தூய வணக்கம்:</b> தூய வணக்கம் எப்படித் திரும்ப நிலைநாட்டப்படும் என்பதே எசேக்கியேலின் தரிசனங்களின் மையம். {chip('rr-2', 'rr அதி. 2', 'https://wol.jw.org/ta/wol/d/r122/lp-tl/1102017162')}</li>
</ul>
<p class="small muted">{GWT} {SI}</p>
</div>
</details>

<details class="sec"><summary><h2><i data-i="user"></i>எழுதியவர் — எசேக்கியேல்</h2></summary>
<div class="sec-body">
<figure><img src="../../assets/img/ezekiel/book-ezekiel.jpg" alt="எசேக்கியேல்" loading="lazy" width="1200" height="1269"><figcaption><b>எசேக்கியேல்</b>“கடவுள் பலப்படுத்துகிறார்” என்பது அவருடைய பெயரின் அர்த்தம். {GWT}</figcaption></figure>
<div class="facts">
  <div class="fact"><i data-i="user"></i><div><small>யார்</small>பூசியின் மகன்; குருவாகவும் தீர்க்கதரிசியாகவும் இருந்தார் (1:3).</div></div>
  <div class="fact"><i data-i="calendar"></i><div><small>வாழ்க்கை</small>சுமார் கி.மு. 643-ல் பிறந்திருக்கலாம்; கி.மு. 617-ல் யோயாக்கீன் ராஜாவோடு பாபிலோனுக்குச் சிறைபிடித்துக்கொண்டு போகப்பட்டார் (சுமார் 26 வயது); கி.மு. 613-ல் சுமார் 30 வயதில் தீர்க்கதரிசியாக நியமிக்கப்பட்டார்.</div></div>
  <div class="fact"><i data-i="pin"></i><div><small>எங்கே</small>கேபார் ஆற்றுக்குப் பக்கத்தில் தெல்-ஆபீப் (3:15). மூப்பர்கள் அவரைப் பார்க்க வந்தார்கள் (8:1; 14:1; 20:1).</div></div>
  <div class="fact"><i data-i="heart"></i><div><small>குடும்பம்</small>திருமணமானவர்; எருசலேமின் கடைசி முற்றுகை ஆரம்பித்த நாளில் (கி.மு. 609) மனைவி இறந்தார் (24:16-18).</div></div>
  <div class="fact"><i data-i="users"></i><div><small>சமகாலத்தவர்கள்</small>எருசலேமில் எரேமியா, பாபிலோன் அரண்மனையில் தானியேல், சிறைபிடிக்கப்பட்டவர்கள் மத்தியில் எசேக்கியேல்.</div></div>
  <div class="fact"><i data-i="type"></i><div><small>“மனிதகுமாரனே”</small>கடவுள் அவரை 90-க்கும் அதிகமான தடவை இப்படி அழைக்கிறார் — அவர் ஒரு மனிதர் என்பதை இது நினைப்பூட்டியது.</div></div>
</div>
<p class="small muted">{GWT} {SI} {RR2B}</p>
</div>
</details>

<details class="sec"><summary><h2><i data-i="users"></i>பாபிலோனில் சிறைபிடிக்கப்பட்டவர்களின் வாழ்க்கை</h2></summary>
<div class="sec-body">
<figure><img src="../../assets/img/ezekiel/book-exiles.jpg" alt="பாபிலோனில் ஒரு வீட்டில் வணக்கத்துக்காகக் கூடிவரும் யூதர்கள்" loading="lazy" width="1200" height="675"><figcaption><b>பாபிலோனில் கூடிவந்த உண்மையுள்ள யூதர்கள்</b>வேதவசனங்களை வாசிக்க அவர்கள் ஒன்றுகூடினார்கள். {GWT}</figcaption></figure>
<ul>
<li><b>கஷ்டங்கள்:</b> கேலி செய்யப்பட்டார்கள் (சங் 137:1-4); பாபிலோன் சிறைபிடித்தவர்களை விடுதலை செய்வதில்லை (ஏசா 14:17).</li>
<li><b>கொஞ்சம் சுதந்திரம்:</b> வீடுகள், வேலைக்காரர்கள், தொழில்கள் இருந்தன (எரே 29:4-7); சிலர் பாபிலோனிலேயே தங்கிவிட்டார்கள்.</li>
<li><b>எசேக்கியேலின் வேலை:</b> கடவுளுடைய பெயருக்குக் களங்கம் உண்டாக்கியதால்தான் சிறைபிடிக்கப்பட்டார்கள் என்று புரிந்துகொண்டு கண்டிப்பை ஏற்றுக்கொள்ள உதவுவது. கி.மு. 607-க்கு முன் தீர்ப்புச் செய்திகள்; அதற்குப் பின் நம்பிக்கைச் செய்திகள்.</li>
</ul>
<p class="small muted">{GWT}</p>
</div>
</details>

<details class="sec"><summary><h2><i data-i="calendar"></i>காலவரிசை</h2></summary>
<div class="sec-body">
<p class="small">எசேக்கியேல் வருஷங்களைக் கணக்கிடுவது, கி.மு. 617-ல் யோயாக்கீன் ராஜா சிறைபிடிக்கப்பட்டதிலிருந்து (1:2). {GWT}</p>
<div class="table-wrap"><table>
<tr><th>சிறையிருப்பின் வருஷம்</th><th>கி.மு.</th><th>சம்பவம்</th><th>வசனம்</th></tr>
<tr><td>1</td><td>617</td><td>எசேக்கியேல் பாபிலோனுக்குக் கொண்டுபோகப்படுகிறார்</td><td>—</td></tr>
<tr><td>5</td><td>613</td><td>பரலோக தரிசனம்; தீர்க்கதரிசனம் சொல்ல ஆரம்பிக்கிறார்</td><td>1:2</td></tr>
<tr><td>6</td><td>612</td><td>ஆலயத்தில் விசுவாசதுரோகம் — தரிசனம்</td><td>8:1</td></tr>
<tr><td>9</td><td>609</td><td>எருசலேமின் முற்றுகை ஆரம்பம்</td><td>24:1</td></tr>
<tr><td>11</td><td>607</td><td>எருசலேம் அழிக்கப்படுகிறது; தப்பிவந்தவன் செய்தி கொண்டுவருகிறான் (சுமார்)</td><td>33:21</td></tr>
<tr><td>25</td><td>593</td><td>ஆலய தரிசனம்</td><td>40:1</td></tr>
<tr><td>27</td><td>591</td><td>கடைசி தீர்க்கதரிசனம்</td><td>29:17</td></tr>
<tr><td>—</td><td>537</td><td>மீதியானவர்கள் தாய்நாட்டுக்குத் திரும்புகிறார்கள்</td><td>எஸ்றா 1:1-4</td></tr>
</table></div>
</div>
</details>

<details class="sec"><summary><h2><i data-i="link"></i>மற்ற பைபிள் புத்தகங்களோடு தொடர்பு</h2></summary>
<div class="sec-body"><div class="links">
  <div class="link-row"><b>எசே 4:1-3 → 2ரா 25:1</b><span>கி.மு. 609-ல் எருசலேமின் முற்றுகை.</span></div>
  <div class="link-row"><b>எசே 5:10 → புல 4:10</b><span>முற்றுகையின்போது நடந்த பயங்கரமான பஞ்சம்.</span></div>
  <div class="link-row"><b>எசே 36:8-11 → எஸ்றா 1:1-4</b><span>கி.மு. 537-ல் தாய்நாட்டுக்குத் திரும்புதல்.</span></div>
  <div class="link-row"><b>எசே 36:20 → ரோ 2:24</b><span>கடவுளுடைய பெயர் தேசங்கள் மத்தியில் நிந்திக்கப்படுதல்.</span></div>
  <div class="link-row"><b>எசே 1:5, 10 → வெளி 4:6, 7</b><span>நான்கு ஜீவன்கள்.</span></div>
  <div class="link-row"><b>எசே 37:27 → வெளி 21:3</b><span>“என் கூடாரம் அவர்களோடு இருக்கும்.”</span></div>
</div><p class="small muted">{GWT} {SI}</p></div>
</details>

<details class="sec"><summary><h2><i data-i="alert"></i>புதிய விளக்கங்கள் — கவனிக்க</h2></summary>
<div class="sec-body"><div class="callout"><b><i data-i="eye"></i>முன்நிழல்கள் பற்றி</b>வேதவசனங்களே தெளிவாகச் சொல்லாத இடங்களில் ஒரு சம்பவத்தையோ நபரையோ முன்நிழலாக நாம் இப்போது விளக்குவதில்லை. அதனால் “எசேக்கியேல் வகுப்பு” போன்ற பழைய விளக்கங்கள் இந்தப் பக்கங்களில் பயன்படுத்தப்படவில்லை. ஒவ்வொரு அதிகாரத்திலும் புதிய விளக்கம் இருந்தால் அது குறிப்பிடப்பட்டிருக்கிறது. {RRCL}</div></div>
</details>

<details class="sec"><summary><h2><i data-i="users"></i>நபர்களும் இடங்களும்</h2></summary>
<div class="sec-body"><p class="small muted">படத்தைத் தொட்டால் விவரங்கள் தெரியும்.</p>
<h3 class="pgroup">நபர்கள்</h3><div class="pgrid">{people}</div><h3 class="pgroup">இடங்கள்</h3><div class="pgrid">{places}</div></div>
</details>

<details class="sec"><summary><h2><i data-i="sun"></i>கேட்க — தமிழ் ஆடியோ பைபிள்</h2></summary>
<div class="sec-body"><div class="audio-list" id="audio-list"></div><p class="small muted">ஆடியோ: jw.org — புதிய உலக மொழிபெயர்ப்பு (தமிழ்).</p></div>
</details>

<footer>தனிப்பட்ட ஆராய்ச்சிக்காக மட்டும். jw.org / wol.jw.org அடிப்படையில்.</footer>
</main>
</body>
</html>
'''
    open(os.path.join(ROOT, 'books', BOOK, 'index.html'), 'w', encoding='utf-8').write(page)
    print('chapters', len(chapters), 'people', people.count('pcard'), 'places', places.count('pcard'))


if __name__ == '__main__':
    main()
