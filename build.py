"""Builds index.html, privacy.html (ko) and en/ from src/content.json and src/privacy/*.html. Run: python3 build.py"""
import hashlib, json, html, os


def versioned(name):
    """site.css?v=<hash>: a page always loads the style and script it was built
    with, never a newer or older copy from the browser's cache."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", name), "rb") as f:
        return f"{name}?v={hashlib.sha256(f.read()).hexdigest()[:8]}"


HERE = os.path.dirname(os.path.abspath(__file__))

COPY = json.load(open(os.path.join(HERE, 'src', 'content.json'), encoding='utf-8'))
OUT = HERE
BASE_URL = 'https://choo827.github.io/Pricetag-site/'  # GitHub Pages paths are case-sensitive
STORE_URL = 'https://chromewebstore.google.com/detail/jcchpbkchdipihciiidmgcjedffbhbfb'
# True until the Web Store serves 1.5, the first version with Pro: shows a "coming" label beside Buy Pro.
PRO_PENDING = False
PRO_CHECKOUT_URL = 'https://buy.polar.sh/polar_cl_jsB6UCEhdgsAQFdI3FrQB6f46Ya69ORw26EVZ3aIlEL'

IMG = {
    '캔버스 스니커즈': 'shoe.webp', '레트로 러닝화': 'shoe.webp', 'Retro running shoes': 'shoe.webp',
    '노이즈 캔슬링 헤드폰': 'headphones.webp', 'Noise-canceling headphones': 'headphones.webp',
    '오메가3 1,000mg': 'supplement.webp',
    'Omega-3 1,000mg': 'supplement.webp',
    '수분 세럼 30ml': 'serum.webp', 'Hydrating serum 30ml': 'serum.webp',
}
META = {
    'ko': {
        'title': 'PriceTag — 해외직구 환율 계산기 · 크롬 통화 변환 확장 프로그램',
        'desc': '해외 쇼핑몰에서 가격을 드래그하면 바로 아래에 원화로 환산한 금액이 표시됩니다. 161개 통화를 지원하는 무료 크롬 확장 프로그램으로, 가입 없이 사용할 수 있습니다.',
        'skip': '본문으로 건너뛰기',
        'dotsLabel': '상품 선택', 'emailLabel': '이메일 주소', 'brandHome': 'pricetag 홈',
        'popupsLabel': 'Pro 화면 미리보기',
        'privacy': '개인정보 처리방침', 'home': '홈으로',
        'ogAlt': '가격 $459.99 아래에 ₩ 680,790으로 바뀐 말풍선이 뜬 pricetag 소개 이미지',
        'privacyTitle': '개인정보 처리방침 — pricetag',
        'privacyDesc': 'pricetag 크롬 확장 프로그램과 웹사이트가 어떤 정보를 어떻게 처리하는지 안내합니다.',
    },
    'en': {
        'title': 'PriceTag — Currency Converter for Chrome & Online Shopping',
        'desc': 'Select a price on any shopping site to see it in your currency, right below the price. This free Chrome extension supports 161 currencies. No sign-up required.',
        'skip': 'Skip to content',
        'dotsLabel': 'Choose a product', 'emailLabel': 'Email address', 'brandHome': 'pricetag home',
        'popupsLabel': 'Pro screens preview',
        'privacy': 'Privacy Policy', 'home': 'Home',
        'ogAlt': 'pricetag preview: the price ¥16,500 with a bubble below it showing $ 106.45',
        'privacyTitle': 'Privacy Policy — pricetag',
        'privacyDesc': 'How the pricetag Chrome extension and website handle your information.',
    },
}
# The extension's own icons (PRO_ICONS in its pro.js).
HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.16,5A6.29,6.29,0,0,0,12,4.36a6.27,6.27,0,0,0-8.16,9.48l6.21,6.22a2.78,2.78,0,0,0,3.9,0l6.21-6.22A6.27,6.27,0,0,0,20.16,5Zm-1.41,7.46-6.21,6.21a.76.76,0,0,1-1.08,0L5.25,12.43a4.29,4.29,0,0,1,0-6,4.27,4.27,0,0,1,6,0,1,1,0,0,0,1.42,0,4.27,4.27,0,0,1,6,0A4.29,4.29,0,0,1,18.75,12.43Z"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="#2FCC71"/><path fill="#FFFFFF" transform="translate(12 12) scale(.8) translate(-12 -12)" d="M18.71,7.21a1,1,0,0,0-1.42,0L9.84,14.67,6.71,11.53A1,1,0,1,0,5.29,13l3.84,3.84a1,1,0,0,0,1.42,0l8.16-8.16A1,1,0,0,0,18.71,7.21Z"/></svg>'
ON, LAZY = ' class="is-on"', ' loading="lazy"'
GUESS = '      if (!l && !/^ko/i.test(navigator.language || "")) location.replace("{}");\n'
ROBOTS = '<meta name="robots" content="noindex">\n'
e = lambda s: html.escape(str(s), quote=True)


def store_href(lang, placement):
    return e(f"{STORE_URL}?utm_source=pricetag_site&utm_medium=referral&utm_campaign={lang}_{placement}")


def top(lang, m, c, a, ko_href, en_href, other_href, home_href, title, desc, noindex=False, guess_lang=False,
        ko_path='', en_path='en/', extra_head='', header_placement='header'):
    """<head> and site header shared by every page. guess_lang sends first-time visitors whose browser
    language is not Korean to the English page (used where Mailchimp links to a single URL)."""
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{ROBOTS if noindex else ""}<meta name="theme-color" content="#2E39A9">
<link rel="canonical" href="{BASE_URL}{ko_path if lang == "ko" else en_path}">
<link rel="alternate" hreflang="ko" href="{BASE_URL}{ko_path}">
<link rel="alternate" hreflang="en" href="{BASE_URL}{en_path}">
<link rel="alternate" hreflang="x-default" href="{BASE_URL}{ko_path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="pricetag">
<meta property="og:url" content="{BASE_URL}{ko_path if lang == "ko" else en_path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="{"ko_KR" if lang == "ko" else "en_US"}">
<meta property="og:locale:alternate" content="{"en_US" if lang == "ko" else "ko_KR"}">
<meta property="og:image" content="{BASE_URL}assets/img/og-{lang}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(m["ogAlt"])}">
<meta name="twitter:card" content="summary_large_image">
{extra_head}<link rel="icon" href="{a}img/pricetag-mark.svg" type="image/svg+xml">
<link rel="preload" href="{a}fonts/Pretendard-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}{versioned("site.css")}">
<script>
  (function () {{
    try {{
      var t = localStorage.getItem("pt-theme");
      if (t === "light" || t === "dark") document.documentElement.setAttribute("data-theme", t);
      var l = localStorage.getItem("pt-lang");
      if (l && l !== "{lang}") location.replace("{other_href}");
{GUESS.format(other_href) if guess_lang else ""}    }} catch (e) {{}}
  }})();
</script>
</head>
<body>
<a class="visually-hidden" href="#main">{e(m["skip"])}</a>

<header class="header">
  <a class="brand" href="{home_href}" aria-label="{e(m["brandHome"])}">
    <img src="{a}img/pricetag-mark.svg" alt="" width="34" height="34">
    <span>pricetag</span>
  </a>
  <div class="header-tools">
    <nav class="lang" aria-label="Language">
      <i class="lang-pill" aria-hidden="true"></i>
      <a href="{ko_href}" hreflang="ko" lang="ko" data-lang-link="ko" aria-current="{"true" if lang == "ko" else "false"}">한국어</a>
      <a href="{en_href}" hreflang="en" lang="en" data-lang-link="en" aria-current="{"true" if lang == "en" else "false"}">English</a>
    </nav>
    <button class="icon-btn" id="theme-toggle" type="button" aria-label="">
      <svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.64,13a1,1,0,0,0-1.05-.14,8.05,8.05,0,0,1-3.37.73A8.15,8.15,0,0,1,9.08,5.49a8.59,8.59,0,0,1,.25-2A1,1,0,0,0,8,2.36,10.14,10.14,0,1,0,22,14.05,1,1,0,0,0,21.64,13Zm-9.5,6.69A8.14,8.14,0,0,1,7.08,5.22v.27A10.15,10.15,0,0,0,17.22,15.63a9.79,9.79,0,0,0,2.1-.22A8.11,8.11,0,0,1,12.14,19.73Z"/></svg>
      <svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5.64,17l-.71.71a1,1,0,0,0,0,1.41,1,1,0,0,0,1.41,0l.71-.71A1,1,0,0,0,5.64,17ZM5,12a1,1,0,0,0-1-1H3a1,1,0,0,0,0,2H4A1,1,0,0,0,5,12Zm7-7a1,1,0,0,0,1-1V3a1,1,0,0,0-2,0V4A1,1,0,0,0,12,5ZM5.64,7.05a1,1,0,0,0,.7.29,1,1,0,0,0,.71-.29,1,1,0,0,0,0-1.41l-.71-.71A1,1,0,0,0,4.93,6.34Zm12,.29a1,1,0,0,0,.7-.29l.71-.71a1,1,0,1,0-1.41-1.41L17,5.64a1,1,0,0,0,0,1.41A1,1,0,0,0,17.66,7.34ZM21,11H20a1,1,0,0,0,0,2h1a1,1,0,0,0,0-2Zm-9,8a1,1,0,0,0-1,1v1a1,1,0,0,0,2,0V20A1,1,0,0,0,12,19ZM18.36,17A1,1,0,0,0,17,18.36l.71.71a1,1,0,0,0,1.41,0,1,1,0,0,0,0-1.41ZM12,6.5A5.5,5.5,0,1,0,17.5,12,5.51,5.51,0,0,0,12,6.5Zm0,9A3.5,3.5,0,1,1,15.5,12,3.5,3.5,0,0,1,12,15.5Z"/></svg>
    </button>
    <a class="btn btn-primary btn-small" href="{store_href(lang, header_placement)}">{e(c["ctaShort"])}</a>
  </div>
</header>

'''


def page(lang):
    c = COPY[lang]
    m = META[lang]
    base = '' if lang == 'ko' else '../'
    a = base + 'assets/'
    other_href = 'en/' if lang == 'ko' else '../'
    ko_href = './' if lang == 'ko' else '../'
    en_href = 'en/' if lang == 'ko' else './'
    first = c['heroItems'][0]
    pending = f'<span class="plan-soon" id="pro-soon">{e(c["proPending"])}</span>' if PRO_PENDING else ''
    pending_ref = ' aria-describedby="pro-soon"' if PRO_PENDING else ''

    hero_imgs = '\n'.join(
        f'            <img src="{a}img/{IMG[it["name"]]}" alt="{e(it["name"])}"{ON if i == 0 else ""}{LAZY if i else ""} width="960" height="500">'
        for i, it in enumerate(c['heroItems']))
    dots = '\n'.join(
        f'        <button type="button" aria-label="{e((str(i+1) + c["slideLabel"]) if lang == "ko" else (c["slideLabel"] + str(i+1)))}" aria-current="{"true" if i == 0 else "false"}"><span></span></button>'
        for i in range(len(c['heroItems'])))
    hero_json = json.dumps([{k: it[k] for k in ('name', 'original', 'converted')} for it in c['heroItems']], ensure_ascii=False)

    steps = '\n'.join(f'''        <div class="step stack" style="gap:14px">
          <span class="step-n" aria-hidden="true">{e(s["n"])}</span>
          <h3 class="step-t" style="margin:0">{e(s["title"])}</h3>
          <p>{e(s["text"])}</p>
        </div>''' for s in c['steps'])

    feats = '\n'.join(f'''        <article class="card">
          <h3 class="card-t" style="margin:0">{e(f["title"])}</h3>
          <p>{e(f["text"])}</p>
          <div class="chips">{"".join(f'<span class="num">{e(ch)}</span>' for ch in f["chips"])}</div>
        </article>''' for f in c['features'])

    pro_points = '\n'.join(f'''          <div class="pro-point"><i aria-hidden="true"></i><div><b>{e(p["title"])}</b><span>{e(p["text"])}</span></div></div>''' for p in c['proFeatures'])

    history = '\n'.join(f'''          <span class="chat chat-from num">{e(h["from"])}</span>
          <span class="chat chat-to num">{e(h["to"])}</span>''' for h in c['history'])

    wish = '\n'.join(f'''          <div class="wish">
            <img src="{a}img/{IMG[w["name"]]}" alt="" width="40" height="40" loading="lazy">
            <div class="wish-l">
              <div class="wish-name">{e(w["name"])}</div>
              <div class="wish-note num">{e(w["note"])}</div>
              <div class="wish-price num">{e(w["price"])}</div>
            </div>
            <span class="wish-heart">{HEART}</span>
          </div>''' for w in c['wish'])
    duty = f'<span class="wish-duty num">{CHECK}{e(c["wishDuty"])}</span>' if c['wishDuty'] else ''

    free_items = ''.join(f'<li>{e(x)}</li>' for x in c['freeItems'])
    pro_items = ''.join(f'<li>{e(x)}</li>' for x in c['proItems'])
    faqs = '\n'.join(f'''        <details{" open" if i == 0 else ""}>
          <summary>{e(q["q"])}</summary>
          <p>{e(q["a"])}</p>
        </details>''' for i, q in enumerate(c['faqs']))

    ld = json.dumps({
        '@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'pricetag',
        'applicationCategory': 'BrowserApplication', 'operatingSystem': 'Chrome',
        'description': m['desc'], 'url': BASE_URL + ('' if lang == 'ko' else 'en/'), 'inLanguage': lang,
        'downloadUrl': STORE_URL, 'image': BASE_URL + 'assets/img/og-' + lang + '.png',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
    }, ensure_ascii=False)
    head = f'<script type="application/ld+json">{ld}</script>\n'
    return top(lang, m, c, a, ko_href, en_href, other_href, ko_href if lang == 'ko' else en_href, m['title'], m['desc'],
               extra_head=head) + f'''<main id="main">
  <section class="hero">
    <div class="wrap row">
      <div class="stack" style="gap:24px">
        <span class="eyebrow">Currency translator for your browser</span>
        <h1 class="h1">{e(c["h1a"])}<br>{e(c["h1b"])}</h1>
        <p class="lead">{e(c["sub"])}</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{store_href(lang, 'hero')}">{e(c["ctaLong"])}</a>
          <span class="cta-note">{e(c["ctaNote"])}</span>
        </div>
      </div>

      <div class="demo">
        <div class="browser">
          <div class="browser-bar" aria-hidden="true"><i></i><i></i><i></i><b></b></div>
          <div class="page">
            <div class="product-img">
{hero_imgs}
            </div>
            <div class="product-name" id="hero-name">{e(first["name"])}</div>
            <div class="price-wrap">
              <button class="price num" id="hero-price" type="button" aria-pressed="true" aria-controls="hero-bubble" aria-label="{e(c["demoAria"])}">{e(first["original"])}</button>
              <div class="bubble num" id="hero-bubble" aria-live="polite">{e(first["converted"])}</div>
            </div>
            <span class="try">{e(c["tryIt"])}</span>
          </div>
        </div>
        <div class="dots" role="group" aria-label="{e(m["dotsLabel"])}">
{dots}
        </div>
        <script type="application/json" id="hero-data">{hero_json}</script>
      </div>
    </div>
  </section>

  <section class="section band" aria-labelledby="how-t">
    <div class="wrap stack" style="max-width:1080px;gap:56px">
      <h2 class="h2" id="how-t">{e(c["howTitle"])}</h2>
      <div class="grid3">
{steps}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="feat-t">
    <div class="wrap stack" style="max-width:1080px;gap:48px">
      <div class="stack" style="gap:12px;max-width:640px">
        <h2 class="h2" id="feat-t">{e(c["featTitle"])}</h2>
        <p class="lead">{e(c["featSub"])}</p>
      </div>
      <div class="grid2">
{feats}
      </div>
    </div>
  </section>

  <section class="section band" aria-labelledby="pro-t">
    <div class="wrap row" style="gap:72px">
      <div class="stack" style="gap:22px;flex-basis:300px">
        <span class="eyebrow">pricetag Pro</span>
        <h2 class="h2" id="pro-t" style="font-size:clamp(28px,4vw,40px)">{e(c["proShowTitleA"])}<br>{e(c["proShowTitleB"])}</h2>
        <p class="lead" style="font-size:18px;max-width:440px">{e(c["proShowSub"])}</p>
        <div class="pro-points">
{pro_points}
        </div>
      </div>
      <div class="popups" style="flex-basis:300px" role="img" aria-label="{e(m["popupsLabel"])}">
        <div class="popup">
          <span class="popup-t">{e(c["histTitle"])}</span>
{history}
        </div>
        <div class="popup" style="gap:8px">
          <span class="popup-t">{e(c["wishTitle"])}</span>
          <div class="wish-sum"><div><span class="wish-note">{e(c["wishTotalLabel"])}</span><b class="num">{e(c["wishTotal"])}</b></div>{duty}</div>
{wish}
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="price-t">
    <div class="wrap stack" style="max-width:880px;gap:48px">
      <div class="stack" style="gap:12px">
        <h2 class="h2" id="price-t">{e(c["priceTitle"])}</h2>
        <p class="lead">{e(c["priceSub"])}</p>
      </div>
      <div class="grid2">
        <div class="plan plan-free">
          <div class="stack" style="gap:6px"><span class="plan-name">{e(c["freeName"])}</span><span class="plan-price num">{e(c["freePrice"])}</span></div>
          <ul>{free_items}</ul>
          <a class="btn btn-outline" href="{store_href(lang, 'bottom')}">{e(c["ctaShort"])}</a>
        </div>
        <div class="plan plan-pro">
          <div class="stack" style="gap:6px"><span class="plan-name">Pro</span><span class="plan-price">{e(c["proPrice"])}</span></div>
          <ul>{pro_items}</ul>
          <p class="plan-cond">{e(c["proCondition"])}</p>
          <div class="plan-buy"><a class="btn btn-white" href="{PRO_CHECKOUT_URL}"{pending_ref}>{e(c["proCta"])}</a>{pending}</div>
        </div>
      </div>
      <p class="note">{e(c["rateNote"])}</p>
    </div>
  </section>

  <section class="section band faq" id="faq" aria-labelledby="faq-t" style="border-bottom:none">
    <div class="wrap stack" style="max-width:760px;gap:32px">
      <h2 class="h2" id="faq-t">{e(c["faqTitle"])}</h2>
      <div>
{faqs}
      </div>
    </div>
  </section>
</main>

<footer class="footer" id="waitlist">
  <div class="footer-in">
    <img src="{a}img/pricetag-mark-inverse.svg" alt="" width="56" height="56">
    <h2>{e(c["footTitle"])}</h2>
    <form class="signup" id="signup" action="https://gmail.us15.list-manage.com/subscribe/post?u=7a4b34e1ab518009c85cb469d&amp;id=03c1a33707" method="post" target="_blank" novalidate>
      <label class="visually-hidden" for="email">{e(m["emailLabel"])}</label>
      <input id="email" type="email" name="EMAIL" aria-describedby="signup-consent" autocomplete="email" placeholder="{e(c["email"])}" required>
      <input type="hidden" name="LANG" value="{lang}">
      <div class="hp" aria-hidden="true"><input type="text" name="b_7a4b34e1ab518009c85cb469d_03c1a33707" tabindex="-1" value="" autocomplete="off"></div>
      <button type="submit">{e(c["notify"])}</button>
    </form>
    <p class="consent" id="signup-consent">{e(c["consentA"])}<a href="privacy.html">{e(m["privacy"])}</a>{e(c["consentB"])}</p>
    <p class="status" id="signup-status" role="status" aria-live="polite"></p>
    <small><span>© pricetag</span><a href="privacy.html">{e(m["privacy"])}</a></small>
  </div>
</footer>

<script src="{a}{versioned("site.js")}" defer></script>
</body>
</html>
'''


def privacy(lang):
    c = COPY[lang]
    m = META[lang]
    a = ('' if lang == 'ko' else '../') + 'assets/'
    ko_href = 'privacy.html' if lang == 'ko' else '../privacy.html'
    en_href = 'en/privacy.html' if lang == 'ko' else 'privacy.html'
    other_href = en_href if lang == 'ko' else ko_href
    body = open(os.path.join(HERE, 'src', 'privacy', lang + '.html'), encoding='utf-8').read().rstrip()
    body = '\n'.join(('    ' + ln) if ln else ln for ln in body.split('\n'))
    return top(lang, m, c, a, ko_href, en_href, other_href, './', m['privacyTitle'], m['privacyDesc'],
               header_placement='privacy_header', ko_path='privacy.html', en_path='en/privacy.html') + f'''<main id="main" class="section legal-section">
  <article class="legal">
{body}
  </article>
</main>

''' + bottom(m, a, privacy_current=True)


def bottom(m, a, privacy_current=False):
    """Slim footer and closing tags for the privacy and subscribed pages."""
    cur = ' aria-current="page"' if privacy_current else ''
    return f'''<footer class="footer footer-slim">
  <div class="footer-in">
    <small><span>© pricetag</span><a href="./">{e(m["home"])}</a><a href="privacy.html"{cur}>{e(m["privacy"])}</a></small>
  </div>
</footer>

<script src="{a}{versioned("site.js")}" defer></script>
</body>
</html>
'''


def subscribed(lang):
    """Page Mailchimp shows after someone clicks the link in the opt-in confirmation email."""
    c = COPY[lang]
    m = META[lang]
    a = ('' if lang == 'ko' else '../') + 'assets/'
    ko_href = 'subscribed.html' if lang == 'ko' else '../subscribed.html'
    en_href = 'en/subscribed.html' if lang == 'ko' else 'subscribed.html'
    other_href = en_href if lang == 'ko' else ko_href
    return top(lang, m, c, a, ko_href, en_href, other_href, './', c['doneTitle'] + ' — pricetag', c['doneText'],
               noindex=True, guess_lang=(lang == 'ko'), header_placement='subscribed_header', ko_path='subscribed.html', en_path='en/subscribed.html') + f'''<main id="main" class="section done">
  <div class="done-in">
    <img src="{a}img/pricetag-mark.svg" alt="" width="64" height="64">
    <h1 class="h2">{e(c["doneTitle"])}</h1>
    <p class="lead">{e(c["doneText"])}</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="{store_href(lang, 'subscribed_main')}">{e(c["ctaShort"])}</a>
      <a class="btn btn-outline" href="./">{e(c["doneHome"])}</a>
    </div>
    <p class="note">{e(c["doneTip"])}</p>
  </div>
</main>

''' + bottom(m, a)


os.makedirs(os.path.join(OUT, 'en'), exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page('ko'))
open(os.path.join(OUT, 'en', 'index.html'), 'w', encoding='utf-8').write(page('en'))
open(os.path.join(OUT, 'privacy.html'), 'w', encoding='utf-8').write(privacy('ko'))
open(os.path.join(OUT, 'en', 'privacy.html'), 'w', encoding='utf-8').write(privacy('en'))
open(os.path.join(OUT, 'subscribed.html'), 'w', encoding='utf-8').write(subscribed('ko'))
open(os.path.join(OUT, 'en', 'subscribed.html'), 'w', encoding='utf-8').write(subscribed('en'))

def sitemap():
    pages = [('', 'en/'), ('privacy.html', 'en/privacy.html')]
    urls = []
    for ko, en in pages:
        for loc in (ko, en):
            alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{BASE_URL}{p}"/>'
                           for h, p in (('ko', ko), ('en', en), ('x-default', ko)))
            urls.append(f'  <url>\n    <loc>{BASE_URL}{loc}</loc>{alts}\n  </url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + '\n'.join(urls) + '\n</urlset>\n')


open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
print('ok')
