"""Builds every page of www.topcreationmedia.com into deploy/.

Run:  python3 tools/build_site.py
Edit the text below, run it again, commit. Videos and testimonials live in
deploy/site-media.js, portfolio items in deploy/portfolio-data.js, and
behind-the-scenes photos in deploy/assets/bts/ (see the README there).
"""
import html as H
import json
import os
from PIL import Image
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'deploy')
SITE = 'https://www.topcreationmedia.com/'  # main domain; topcreation.media redirects here (deploy/vercel.json)
# Second Meta Pixel (TCM Studio business, used by the TCM Marketing ad account) next to the first. fbq('track') then
# sends every event to both pixels once. Empty = not wired.
PIXEL2 = '1163897009697671'
TRACK_RAW = open(os.path.join(ROOT, 'tools', 'partials', 'tracking.html'), encoding='utf8').read().strip()
# GA4 Measurement ID (G-XXXXXXXXXX) from GA4 > Admin > Data streams. Empty = GA4 not installed yet.
GA4_ID = 'G-Q0LX91CEJ6'
TRACK = TRACK_RAW.replace('__PIXEL2_INIT__', ("    fbq('init', '%s');" % PIXEL2) if PIXEL2 else '').replace('__GA4_CONFIG__', ("    gtag('config', '%s');" % GA4_ID) if GA4_ID else '').replace('\n\n', '\n')

PHONE = '60127816121'
CONV = "if (window.gtag) gtag('event', 'conversion', {'send_to':'AW-18334047674/RhA_CIXz2OIcELq7raZE'});"


def wa(msg):
    return f'https://wa.me/{PHONE}?text={quote(msg)}'


def esc(s):
    return H.escape(s, quote=True)


WA_PATH = 'M12 2a10 10 0 0 0-8.53 15.23L2 22l4.9-1.42A10 10 0 1 0 12 2Zm5.07 14.13c-.22.62-1.28 1.2-1.78 1.24-.48.05-.93.23-3.12-.65-2.64-1.06-4.32-3.75-4.45-3.92-.13-.18-1.07-1.42-1.07-2.71 0-1.29.68-1.92.92-2.19.24-.26.52-.33.7-.33h.5c.16 0 .38-.06.59.45.22.52.74 1.8.8 1.93.07.13.11.29.02.46-.09.18-.13.28-.26.44-.13.15-.28.35-.4.47-.13.13-.27.28-.12.54.15.26.68 1.12 1.46 1.81 1 .9 1.85 1.17 2.11 1.3.26.13.42.11.57-.07.16-.17.66-.77.84-1.03.17-.26.35-.22.59-.13.24.09 1.52.71 1.78.84.26.13.43.2.5.31.06.11.06.64-.15 1.24Z'
ICON_PATHS = {
    'chart': 'M3 3v18h18M7 15l4-4 3 3 6-7',
    'megaphone': 'M3 11l18-5v12L3 14v-3zM11.6 16.8a3 3 0 1 1-5.8-1.6',
    'video': 'M3 6h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2zM16 10l6-4v12l-6-4',
    'live': 'M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM16.24 7.76a6 6 0 0 1 0 8.49M7.76 16.24a6 6 0 0 1 0-8.49M19.07 4.93a10 10 0 0 1 0 14.14M4.93 19.07a10 10 0 0 1 0-14.14',
    'users': 'M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75',
    'ai': 'M5 5h14v14H5zM9 9h6v6H9zM9 2v3M15 2v3M9 19v3M15 19v3M19 9h3M19 15h3M2 9h3M2 15h3',
    'layers': 'M12 2 2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5',
    'search': 'M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM21 21l-4.35-4.35',
    'book': 'M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2zM22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z',
    'music': 'M9 18V5l12-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM21 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z',
    'pen': 'M12 19l7-7 3 3-7 7-3-3zM18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5zM2 2l7.59 7.59',
    'calendar': 'M8 2v4M16 2v4M3 10h18M5 4h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z',
    'zap': 'M13 2 3 14h9l-1 8 10-12h-9l1-8z',
    'coins': 'M12 8c4.97 0 9-1.34 9-3s-4.03-3-9-3-9 1.34-9 3 4.03 3 9 3zM21 12c0 1.66-4 3-9 3s-9-1.34-9-3M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5',
    'target': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12zM12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
    'star': 'M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z',
    'qr': 'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h3v3h-3zM18 18h3v3h-3zM14 20h1M20 14h1',
    'sparkles': 'M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9zM19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9z',
    'facebook': 'M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z',
    'gift': 'M20 12v9H4v-9M2 7h20v5H2zM12 21V7M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z',
    'cake': 'M4 21h16M5 21v-7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7M5 16.5c1.2 0 1.2 1 2.3 1s1.2-1 2.4-1 1.2 1 2.3 1 1.2-1 2.3-1 1.2 1 2.4 1 1.1-1 2.3-1M12 12V8.5M12 5.2v.3',
    'ticket': 'M3 9V6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v3a3 3 0 0 0 0 6v3a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-3a3 3 0 0 0 0-6zM14 5v3M14 11v2M14 16v3',
}


def icon(name):
    return f'<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{ICON_PATHS[name]}"/></svg></span>'


ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PLAY = '<svg width="30" height="30" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'

# ---------------------------------------------------------------- shared parts
ACADEMY_KEYS = ('ai', 'member')
TOOL_KEYS = ('tools', 'scan', 'aivideo')


def tools_rows(sg=False):
    """The three AI tools in the "AI Tools" menu: (href, name, line, early access?). Chat Buddy and Client Buddy have no
    page of their own yet (early access): they lead to their cards on /ai-tools (on /sg, to their bands)."""
    T = Z
    if sg:
        return [('/sg/scan-buddy', 'Scan Buddy', T('Review, follower and stamp-card QR', '好评、粉丝与集章卡二维码'), False),
                ('/sg#chat-buddy', 'Chat Buddy', T('WhatsApp auto-reply', 'WhatsApp 自动回复'), True),
                ('/sg#client-buddy', 'Client Buddy', T('Customer list and follow-up reminders', '客户名单与跟进提醒'), True)]
    return [('/scan-buddy', 'Scan Buddy', T('Review, follower and stamp-card QR', '好评、粉丝与集章卡二维码'), False),
            ('/ai-tools#chat-buddy', 'Chat Buddy', T('WhatsApp auto-reply', 'WhatsApp 自动回复'), True),
            ('/ai-tools#client-buddy', 'Client Buddy', T('Customer list and follow-up reminders', '客户名单与跟进提醒'), True)]


def tools_menu(cur_hit, sg=False):
    """One "AI Tools" item for the desktop row and one for the phone tab strip. Each opens the three tools: a dropdown
    on a computer (hover, click or keyboard), a sheet under the header on a phone (tap). site.js keeps aria-expanded
    in step, closes on Escape (focus back on the trigger), on a tap outside and when focus leaves."""
    live, early = esc(Z('Live', '已上线')), esc(Z('Early access', '优先体验'))
    def rows(cls):
        return ''.join(f'<a class="{cls}" href="{h}"><b>{n}</b><small>{esc(d)}</small><em class="tm-st{" tm-early" if e else ""}">{early if e else live}</em></a>'
                       for h, n, d, e in tools_rows(sg))
    allx = '' if sg else f'<hr><a class="tm-all" href="/ai-tools">{esc(Z("All AI tools", "全部 AI 工具"))} &rarr;</a>'
    label = esc(Z('AI Tools', 'AI 工具'))
    cur = ' data-cur' if cur_hit else ''
    desk = (f'''<div class="dd dd-tools">
          <a role="button" tabindex="0" aria-haspopup="true" aria-expanded="false" aria-controls="tools-menu" data-tools-btn{cur}>{label}</a>
          <div class="dd-menu tm-menu" id="tools-menu">
            {rows('tm-row')}{allx}
          </div>
        </div>''')
    tab = f'<a class="sn-tools" role="button" tabindex="0" aria-haspopup="true" aria-expanded="false" aria-controls="tools-sheet" data-tools-btn{cur}>{label}</a>'
    sheet = (f'<div class="tsheet" id="tools-sheet" hidden><p class="tsheet-h">{label}</p>{rows("tm-row tsheet-row")}'
             f'{"" if sg else f"""<a class="tm-all" href="/ai-tools">{esc(Z("All AI tools", "全部 AI 工具"))} &rarr;</a>"""}</div>')
    return desk, tab, sheet


def nav(cur, slug='', rg=None):
    if rg is not None and rg.key == 'sg':
        return nav_sg(cur, slug)

    def on(hit):
        return ' aria-current="page"' if hit else ''

    def logo(n):
        return f'<img src="/assets/brands/{n}.svg" alt="" width="18" height="18">'

    t_desk, t_tab, t_sheet = tools_menu(cur in TOOL_KEYS)
    main = f'''<div class="dd">
          <a href="/marketing-services"{on(cur == 'services')}>Services</a>
          <div class="dd-menu">
            <a class="dd-hl dd-dfy" href="/marketing-services#packages">{DFY_NAV}<small>{DFY_NAV_SUB}</small></a>
            <hr>
            <a class="dd-row" href="/marketing-services#facebook">{logo('meta')}Facebook &amp; Instagram</a>
            <a class="dd-row" href="/marketing-services#tiktok">{logo('tiktok')}TikTok</a>
            <a class="dd-row" href="/marketing-services#xiaohongshu">{logo('xiaohongshu')}Xiaohongshu</a>
            <a class="dd-row" href="/marketing-services#google">{logo('google')}Google SEO &amp; Ads</a>
            <hr>
            <a href="/marketing-services#more">AI video production</a>
            <a href="/marketing-services#more">Websites &amp; landing pages</a>
            <a href="/marketing-services#more">Video, livestream, KOL &amp; events</a>
          </div>
        </div>
        <a href="/ai-classes"{on(cur in ACADEMY_KEYS)}>AI Academy</a>
        {t_desk}
        <a href="/insights"{on(cur == 'insights')}>Insights</a>
        <a href="/portfolio"{on(cur == 'portfolio')}>Portfolio</a>'''
    # Phone tab strip: one "AI Tools" tab straight after Home opens a sheet with Scan Buddy, Chat Buddy and Client Buddy
    # (the owner wants no separate tab per tool). The Marketing Academy is part of the AI Academy now (one tab).
    # /ai-video is no longer in the nav, the footer or the home page; the page itself stays reachable by URL.
    sub = [(cur == 'home', '/', 'Home'), None,
           (cur == 'services', '/marketing-services', 'Services'),
           (cur in ACADEMY_KEYS, '/ai-classes', 'AI Academy'),
           (cur == 'insights', '/insights', 'Insights'), (cur == 'portfolio', '/portfolio', 'Portfolio')]
    subs = '\n        '.join(t_tab if s is None else f'<a href="{s[1]}"{on(s[0])}>{s[2]}</a>' for s in sub)
    return f'''<a class="skip" href="#main">Skip to content</a>
  <header class="nav">
    <div class="progress" aria-hidden="true"><i></i></div>
    <div class="nav-in">
      <a class="brand" href="/" aria-label="Top Creation Media, home"><img src="/assets/tcm-wordmark-400.webp" alt="TCM Top Creation Media" width="400" height="167" fetchpriority="high"></a>
      <nav class="nav-links" aria-label="Main">
        {main}
        <a class="lang" href="/zh/{slug}" hreflang="zh-Hans" lang="zh-Hans" data-lang-switch aria-label="中文 / English">中文</a>
        <a class="btn btn-primary btn-sm" href="{wa("Hi, I'd like a customized package!")}" onclick="{CONV}" target="_blank" rel="noopener"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>WhatsApp Us</a>
      </nav>
    </div>
    <nav class="subnav" aria-label="Pages"><div class="subnav-in">
        {subs}
    </div></nav>
    {t_sheet}
  </header>'''


# ---------------------------------------------------------------- editions (Malaysia RM / Singapore S$)
# A Singapore page and its Malaysian twin point at each other (region switch, hreflang, geo banner).
# Pages without a twin lead to the other edition's front page.
SG_TWIN = {'marketing-services': 'sg/marketing-services', 'membership': 'sg/membership', 'ai-classes': 'sg/ai-classes', 'scan-buddy': 'sg/scan-buddy', 'terms': 'sg/terms'}
MY_TWIN = {v: k for k, v in SG_TWIN.items()}
FLAGS = {
    'sg': '<svg class="flag" viewBox="0 0 24 16" width="21" height="14" aria-hidden="true" focusable="false"><rect width="24" height="16" rx="2.5" fill="#fff"/><path d="M0 2.5A2.5 2.5 0 0 1 2.5 0h19A2.5 2.5 0 0 1 24 2.5V8H0z" fill="#EE2536"/><circle cx="5.6" cy="4" r="2.5" fill="#fff"/><circle cx="6.7" cy="4" r="2.2" fill="#EE2536"/><g fill="#fff"><circle cx="8.5" cy="2.3" r=".55"/><circle cx="7.1" cy="3.4" r=".55"/><circle cx="9.9" cy="3.4" r=".55"/><circle cx="7.6" cy="5.2" r=".55"/><circle cx="9.4" cy="5.2" r=".55"/></g></svg>',
    'my': '<svg class="flag" viewBox="0 0 24 16" width="21" height="14" aria-hidden="true" focusable="false"><clipPath id="fl-my"><rect width="24" height="16" rx="2.5"/></clipPath><g clip-path="url(#fl-my)"><rect width="24" height="16" fill="#fff"/><path d="M0 0h24v2.3H0zM0 4.6h24v2.3H0zM0 9.2h24v2.3H0zM0 13.8h24V16H0z" fill="#CC0001"/><rect width="12" height="9.2" fill="#010066"/><circle cx="4.6" cy="4.6" r="2.7" fill="#FFCC00"/><circle cx="5.5" cy="4.6" r="2.3" fill="#010066"/><path d="M8.6 2.6l.5 1.4 1.5-.4-.9 1.2.9 1.2-1.5-.4-.5 1.4-.5-1.4-1.5.4.9-1.2-.9-1.2 1.5.4z" fill="#FFCC00"/></g></svg>',
}


def is_sg(slug):
    return slug == 'sg' or slug.startswith('sg/')


def other_edition(slug):
    """Path of the same page in the other edition ('/sg/membership' for 'membership', '/' for 'sg')."""
    if is_sg(slug):
        return '/' + MY_TWIN.get(slug, '')
    return '/' + SG_TWIN.get(slug[3:] if slug.startswith('ms/') else slug, 'sg')


def region_switch(slug):
    """Singapore · Malaysia switch in the footer of every page. The data-l-* texts feed the geo banner (site.js)."""
    sg = is_sg(slug)
    here, there = '/' + slug, other_edition(slug)
    row = [('sg', here if sg else there, 'Singapore'), ('my', there if sg else here, 'Malaysia')]
    links = ''.join(f'<a href="{h}" data-edition="{k}"{" aria-current=\"true\"" if (k == "sg") == sg else ""}>{FLAGS[k]}{n}</a>' for k, h, n in row)
    hint = ("You are in Malaysia. This is the Singapore edition.", 'See the Malaysia edition') if sg else ("You are in Singapore. Prices here are in Malaysian ringgit.", 'See S$ prices')
    return (f'<nav class="region" aria-label="Country edition" data-edition="{"sg" if sg else "my"}" data-geo-to="{there}" '
            f'data-l-geo="{esc(hint[0])}" data-l-geo-go="{esc(hint[1])}" data-l-geo-x="Dismiss"><span class="region-k">Edition</span>{links}</nav>')


def foot(slug='', rg=None):
    sg = rg is not None and rg.key == 'sg'
    f = FOOT_SG if sg else FOOT
    if sg:  # Singapore pages never link to the Malaysia edition (no switch, no geo banner): S$ prices only
        return f.replace('<!--region-->', '', 1)
    return f.replace('<!--region-->', region_switch(slug), 1)


FOOT = f'''<footer class="foot">
    <div style="display:flex;align-items:center;gap:10px">
      <img src="/assets/tcm-wordmark-400.webp" alt="" width="400" height="167" loading="lazy" decoding="async" style="width:auto;height:30px">
      <span>© <span id="year">2026</span> Top Creation Media (202303107067) · Strategy. Execution. Growth.</span>
    </div>
    <div class="foot-links">
      <a href="/marketing-services">Services</a>
      <a href="/marketing-services#packages">Done-for-you</a>
      <a href="/ai-classes">AI Academy</a>
      <span class="foot-grp" role="group" aria-label="AI Tools"><a class="foot-grp-h" href="/ai-tools">AI Tools</a><a href="/scan-buddy">Scan Buddy</a><a href="/ai-tools#chat-buddy">Chat Buddy</a><a href="/ai-tools#client-buddy">Client Buddy</a></span>
      <a href="/scan-buddy/reseller">Reseller</a>
      <a href="/tools/google-review-qr">Free QR generator</a>
      <a href="/portfolio">Portfolio</a>
      <a href="/insights">Insights</a>
      <a href="/terms">Terms</a>
      <a href="/privacy">Privacy</a>
      <a href="https://www.facebook.com/topcreationmedia" target="_blank" rel="noopener" aria-label="Facebook: Top Creation Media (opens in a new tab)">Facebook</a>
      <a href="https://www.instagram.com/topcreationmedia/" target="_blank" rel="noopener" aria-label="Instagram: Top Creation Media (opens in a new tab)">Instagram</a>
      <a href="https://www.tiktok.com/@topcreationmedia" target="_blank" rel="noopener" aria-label="TikTok: Top Creation Media (opens in a new tab)">TikTok</a>
      <a href="https://wa.me/{PHONE}" target="_blank" rel="noopener" aria-label="WhatsApp: Top Creation Media (opens in a new tab)">WhatsApp</a>
    </div>
    <!--region-->
  </footer>
  <a class="wa-float" href="{wa("Hi, I'd like to know more!")}" onclick="{CONV}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp"><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="{WA_PATH}"/></svg></a>'''


def crumbs_ld(body, slug):
    """BreadcrumbList from the visible breadcrumb line of a page."""
    import re as _re
    m = _re.search(r'<div class="crumbs[^>]*>(.*?)</div>', body, _re.S)
    if not m:
        return None
    items = []
    for i, part in enumerate(m.group(1).split(' / '), 1):
        a = _re.match(r'\s*<a href="([^"]+)">(.*?)</a>\s*$', part, _re.S)
        name = H.unescape(_re.sub('<[^>]+>', '', a.group(2) if a else part)).strip()
        url = SITE + (a.group(1).lstrip('/') if a else slug)
        items.append({'@type': 'ListItem', 'position': i, 'name': name, 'item': url})
    return {'@type': 'BreadcrumbList', 'itemListElement': items}


# Pages that also exist in Bahasa Melayu (a hand-written page, not a full /ms mirror): tools/blocks_ms.py
MS_ALT = {'scan-buddy': 'ms/scan-buddy'}


# Web fonts load without blocking the first paint (display=swap shows text in a system font meanwhile).
FONTS = 'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Outfit:wght@500;600;700;800&family=Unbounded:wght@700;800&display=swap'
TRACK_NOSCRIPT = ('<noscript><img height="1" width="1" alt="" style="display:none" '
                  'src="https://www.facebook.com/tr?id=1157108977284418&amp;ev=PageView&amp;noscript=1"></noscript>' +
                  ('<noscript><img height="1" width="1" alt="" style="display:none" '
                   'src="https://www.facebook.com/tr?id=%s&amp;ev=PageView&amp;noscript=1"></noscript>' % PIXEL2 if PIXEL2 else ''))


# Bump when a share image is redrawn: WhatsApp and Facebook keep the old picture for an unchanged URL.
OG_V = {'scan-buddy': '?v=2', 'sg-scan-buddy': '?v=2'}


def og_key(slug):
    """Share-preview image (1200 x 630, made by tools/og_images.js) for a page."""
    if slug.endswith('scan-buddy/reseller'):   # the unlisted reseller pages share the Scan Buddy card
        return 'sg-scan-buddy' if is_sg(slug) else 'scan-buddy'
    if is_sg(slug):   # Singapore cards carry S$ prices
        return {'sg': 'sg', 'sg/membership': 'sg-membership', 'sg/ai-classes': 'sg-academy', 'sg/scan-buddy': 'sg-scan-buddy', 'sg/terms': 'sg', 'sg/marketing-services': 'sg'}[slug]
    if slug.endswith('scan-buddy') or slug.startswith(('scan-buddy/', 'tools/')):   # industry pages and the free QR tool
        return 'scan-buddy'
    if slug == 'membership':
        return 'membership'
    if slug in ('ai-classes', 'webinar'):
        return 'academy'
    if slug.startswith('insights'):
        return 'insights'
    return 'default'


def alternates(slug):
    """hreflang cluster of a page as (hreflang, url) pairs. A page and its other-edition twin share one cluster,
    so every member lists every other member (reciprocal). x-default is the Malaysian English page."""
    if slug == 'sg':   # the Singapore front page has no Malaysian twin
        return [('en-SG', SITE + 'sg'), ('zh-SG', SITE + 'zh/sg'), ('x-default', SITE + 'sg')]
    my = MY_TWIN.get(slug, slug)
    out = [('en', SITE + my), ('zh-Hans', SITE + 'zh/' + my)]
    if my in MS_ALT:
        out.append(('ms', SITE + MS_ALT[my]))
    if my in SG_TWIN:
        out += [('en-SG', SITE + SG_TWIN[my]), ('zh-SG', SITE + 'zh/' + SG_TWIN[my])]
    return out + [('x-default', SITE + my)]


def sb_alternates():
    """hreflang links shared by every Scan Buddy page (/scan-buddy, /zh/, /ms/, /sg/ and /zh/sg/)."""
    return '\n'.join(f'  <link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates('scan-buddy'))


def page(slug, title, desc, cur, ld, body, scripts=()):
    rg = SG if is_sg(slug) else MY
    canon = SITE + slug
    og = SITE + 'assets/og/' + og_key(slug) + '.jpg' + OG_V.get(og_key(slug), '')
    alts = '\n  '.join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates(slug))
    bc = crumbs_ld(body, slug)
    if bc and ld:
        ld = dict(ld)
        ld['@graph'] = list(ld['@graph']) + [bc] if '@graph' in ld else [{k: v for k, v in ld.items() if k != '@context'}, bc]
        ld['@context'] = 'https://schema.org'
    tags = '\n  '.join(f'<script src="{s}"></script>' for s in ('/site-media.js', *scripts, '/site.js'))
    return f'''<!DOCTYPE html>
<html lang="{rg.lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="theme-color" content="#07051A">
  <link rel="canonical" href="{canon}">
  {alts}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Top Creation Media">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:locale" content="{'en_SG' if rg is SG else 'en_US'}">
  <meta property="og:locale:alternate" content="zh_CN">
  <meta property="og:image" content="{og}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(title)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{og}">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/app/favicon-32.png">
  <link rel="icon" type="image/png" sizes="48x48" href="/assets/app/favicon-48.png">
  <link rel="apple-touch-icon" href="/assets/app/apple-touch-icon.png">
  <link rel="manifest" href="/manifest.webmanifest">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-title" content="TCM">
  <meta name="apple-mobile-web-app-status-bar-style" content="black">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="style" href="{FONTS}">
  <link rel="stylesheet" href="{FONTS}" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="{FONTS}"></noscript>
  <link rel="stylesheet" href="/site.css">
  <script>document.documentElement.className='js';setTimeout(function(){{if(!window.__tcm)document.documentElement.className=''}},4000)</script>
  {TRACK}
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
  {TRACK_NOSCRIPT}
  {nav(cur, slug, rg)}

  <main id="main">
{body}
  </main>

  {foot(slug, rg)}

  {tags}
</body>
</html>
'''


# ---------------------------------------------------------------- helpers
_MEDIA = open(os.path.join(OUT, 'site-media.js'), encoding='utf8').read()
HAS_VIDEO = {m.group(1) for m in __import__('re').finditer(r"\n\s+'?([\w-]+)'?:\s*\{ youtubeId: '([^']*)', driveId: '([^']*)', mp4: '([^']*)'", _MEDIA)
             if m.group(2) or m.group(3) or m.group(4)}


def video(key, label):
    if key not in HAS_VIDEO:   # no empty "coming soon" frames
        return ''
    return f'''<div class="video" data-video="{key}" aria-label="{esc(label)}" data-rv>
        <button class="video-btn video-soon" type="button" aria-label="{esc(label)}"><span class="play">{PLAY}</span><span class="video-cap">Video coming soon</span></button>
      </div>'''


def video9(key, label):
    return video(key, label).replace('class="video"', 'class="video v916"', 1)


def svc_cards(rows, cls='svc-grid'):
    """rows: (title, line, href, kind, src, alt). kind 'logo' shows a real brand logo, 'photo' a photograph."""
    out = []
    for t, d, href, kind, src, alt in rows:
        if kind == 'logo':
            chips = ''.join(f'<span>{esc(c)}</span>' for c in LOGO_CHIPS.get(src, ()))
            media = (f'<div class="svc-media svc-logo brand-{src}">{brand_bg(src)}<i class="orbit" aria-hidden="true"></i>'
                     f'<img src="/assets/brands/{src}.svg" alt="{esc(alt)}" width="120" height="120" loading="lazy">'
                     f'<div class="svc-chips" aria-hidden="true">{chips}</div></div>')
        else:
            w, h = IMG_DIMS.get(src, (1200, 892))
            media = f'<div class="svc-media"><img src="/assets/img/{src}.webp" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy"></div>'
        out.append(f'<a class="svc" href="{href}" data-rv>{media}<div class="svc-body"><div class="card-t">{esc(t)}</div><p class="card-d">{esc(d)}</p></div></a>')
    return f'<div class="{cls}">' + '\n          '.join(out) + '</div>'


# Calm backdrop behind each platform logo: a fine dot grid and two thin rings (aria-hidden).
def brand_bg(src):
    return ('<svg class="svc-art" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            '<defs><pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#fff" fill-opacity=".16"/></pattern>'
            '<radialGradient id="fade" cx="50%" cy="44%" r="60%"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff"/></radialGradient>'
            '<mask id="m"><rect width="400" height="300" fill="url(#fade)"/></mask></defs>'
            '<rect width="400" height="300" fill="url(#dots)" mask="url(#m)"/>'
            '<g fill="none" stroke="#fff"><circle cx="200" cy="132" r="88" stroke-opacity=".10"/><circle cx="200" cy="132" r="124" stroke-opacity=".06"/></g></svg>')


LOGO_CHIPS = {'meta': ('Ads', 'Reels', 'Leads'), 'tiktok': ('Video', 'LIVE', 'Shop'),
              'xiaohongshu': ('Notes', 'KOC', 'Search'), 'google': ('SEO', 'Ads', 'AI search')}


def banner(src, alt):
    w, h = IMG_DIMS.get(src, (1200, 678))
    return f'<figure class="banner" data-rv><img src="/assets/img/{src}.webp" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy"></figure>'


PHOTO_POS = {'mission.jpg': '70% 50%'}


def _webp(file):
    w = file.rsplit('.', 1)[0] + '.webp'
    return w if os.path.exists(os.path.join(OUT, 'assets', 'bts', w)) else file


def _bts_dims(file):
    return Image.open(os.path.join(OUT, 'assets', 'bts', _webp(file))).size


def photo(file, alt):
    pos = f' style="--pos:{PHOTO_POS[file]}"' if file in PHOTO_POS else ''
    return f'''<figure class="photo"{pos} data-rv>
          <div class="photo-ph"><b>Behind the scenes</b>Top Creation Media studio</div>
          <img src="/assets/bts/{_webp(file)}" alt="{esc(alt)}" width="{_bts_dims(file)[0]}" height="{_bts_dims(file)[1]}" loading="lazy" onerror="this.remove()">
        </figure>'''


def head(h2, eyebrow='', lede='', style=''):
    eb = f'<div class="eyebrow">{eyebrow}</div>' if eyebrow else ''
    ld = f'<p class="lede" data-rv style="margin-top:18px">{lede}</p>' if lede else ''
    st = f' style="{style}"' if style else ''
    return f'<div class="sec-head"{st}><div data-rv>{eb}<h2 class="h2">{h2}</h2></div>{ld}</div>'


def ticks(items):
    return '<ul class="ticks">' + ''.join(f'<li>{esc(t)}</li>' for t in items) + '</ul>'


def arches(cls=''):
    """Decorative line art taken from the logo: double-line arches that draw themselves, then a light runs along them."""
    shapes = ['M40 320V170A110 110 0 0 1 260 170V320', 'M72 320V170A78 78 0 0 1 228 170V320',
              'M260 320V170A110 110 0 0 1 480 170V320', 'M292 320V170A78 78 0 0 1 448 170V320',
              'M480 320V170A110 110 0 0 1 700 170V320', 'M512 320V170A78 78 0 0 1 668 170V320']
    base = ''.join(f'<path pathLength="1" style="--d:{i * 90}" d="{d}"/>' for i, d in enumerate(shapes))
    glint = ''.join(f'<path pathLength="1" style="--d:{i * 700}" d="{d}"/>' for i, d in enumerate(shapes[::2]))
    return (f'<svg class="arches {cls}" viewBox="0 0 740 320" fill="none" aria-hidden="true" focusable="false" data-rv>'
            '<defs><linearGradient id="tcm-line" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="740" y2="0">'
            '<stop offset="0" stop-color="#9327D2"/><stop offset=".5" stop-color="#5271E9"/><stop offset="1" stop-color="#2DB9DB"/></linearGradient></defs>'
            f'<g class="arches-base" stroke="url(#tcm-line)">{base}</g><g class="arches-glint">{glint}</g></svg>')


def hero(crumbs, h1, lede, buttons='', extra='', eyebrow='', slogan=''):
    """slogan: the page's tagline, shown under a keyword-led h1 (already escaped)."""
    crumb = ' / '.join(f'<a href="{h}">{esc(t)}</a>' if h else esc(t) for t, h in crumbs)
    return f'''    <section class="page-hero">
      {arches('arches-side')}
      <div class="crumbs rise">{crumb}</div>
      {f'<div class="eyebrow rise">{eyebrow}</div>' if eyebrow else ''}
      <h1 class="h1 rise" style="animation-delay:.05s">{h1}</h1>
      {f'<p class="h1-sub rise" style="animation-delay:.12s">{slogan}</p>' if slogan else ''}
      <p class="lede rise" style="animation-delay:.2s">{lede}</p>
      {buttons}
      {extra}
    </section>'''


def btns(*pairs):
    out = []
    for i, (label, href) in enumerate(pairs):
        cls = 'btn-primary' if i == 0 else 'btn-ghost'
        ext = ' target="_blank" rel="noopener"' if href.startswith('https://wa.me') else ''
        out.append(f'<a class="btn {cls}" href="{href}"{ext}>{esc(label)}</a>')
    return '<div class="btn-row rise" style="animation-delay:.35s">' + ''.join(out) + '</div>'


def _switch(links, cur, label):
    a = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{l}</a>' for k, h, l in links)
    return f'<div class="switch-wrap rise" style="animation-delay:.3s"><nav class="switch" aria-label="{label}">{a}</nav></div>'


def switch(cur):
    return _switch([('ai', '/ai-classes', 'AI Academy'), ('member', '/membership', 'Academy Plans')], cur, 'Academy sections')


def tool_switch(cur):
    return _switch([('scan', '/scan-buddy', 'Scan Buddy'), ('aivideo', '/ai-video', 'AI Video')], cur, 'AI Tools')


def member_band():
    return learn_ways()


def faq_html(items):
    rows = '\n'.join(f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items)
    return f'<div class="faq" data-rv>\n{rows}\n      </div>'


def faq_ld(items):
    return {'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def faq_section(items, cls='tile-dark', title='Questions, answered.'):
    return f'''    <section class="tile {cls}">
      <div style="max-width:900px;margin:0 auto">
        {head(title, 'FAQ', style='margin-bottom:48px')}
        {faq_html(items)}
      </div>
    </section>'''


def cta(h2, lede, label, msg, first=None):
    """first=(label, href): a lead button before the WhatsApp one (the free session on the AI course page)."""
    lead = f'<a class="btn btn-primary btn-lg" href="{first[1]}">{esc(first[0])}</a>' if first else ''
    wcls = 'btn-ghost' if first else 'btn-primary'
    return f'''    <section class="cta" id="contact">
      {arches('arches-centre')}
      <h2 class="h2" data-rv>{h2}</h2>
      <p class="lede" data-rv>{lede}</p>
      <div class="btn-row" data-rv>{lead}<a class="btn {wcls} btn-lg" href="{wa(msg)}" target="_blank" rel="noopener">{esc(label)}</a></div>
      <div class="cta-meta" data-rv><span>Malaysia · Singapore · USA</span><span>In-house video &amp; livestream studio</span><span>English · 中文 · Bahasa</span></div>
    </section>'''


def guarantee(subject):
    return f'''    <section class="tile tile-dark" id="guarantee">
      <div class="guarantee" data-rv>
        <div class="guarantee-seal">100%</div>
        <h2 class="h2">Can&#8217;t learn it? Full refund.</h2>
        <p class="lede">Follow the {subject} and do the practice tasks. If you still can&#8217;t do it yourself, we refund 100% of your fee. That is our promise: we guide you until you are the next professional marketer.</p>
        <p class="guarantee-terms">Terms apply: attend every session and complete the practice tasks. WhatsApp us for the full terms.</p>
      </div>
    </section>'''


def cards(rows, cls='grid', ics=None):
    out = []
    for n, row in enumerate(rows):
        t, d = row[0], row[1]
        links = ''
        if len(row) > 2 and row[2]:
            links = '<div class="card-links">' + ''.join(f'<a href="{h}">{esc(l)} &rarr;</a>' for l, h in row[2]) + '</div>'
        name = row[3] if len(row) > 3 and row[3] else (ics[n] if ics else '')
        ico = icon(name) if name else ''
        out.append(f'<div class="card" data-rv>{ico}<div class="card-t">{esc(t)}</div><p class="card-d">{esc(d)}</p>{links}</div>')
    return f'<div class="{cls}">' + '\n          '.join(out) + '</div>'


def modules(rows, key='You will build'):
    out = []
    for i, (t, d, build, tools) in enumerate(rows, 1):
        mid = 'm-' + '-'.join(''.join(c if c.isalnum() else ' ' for c in t.lower()).split())
        chips = ''.join(f'<span class="chip">{esc(x)}</span>' for x in tools)
        out.append(f'''        <div class="mod" id="{mid}" data-rv>
          <div class="mod-n">{i:02d}</div>
          <div><h3 class="mod-t">{esc(t)}</h3><p class="mod-d">{esc(d)}</p></div>
          <div><div class="mod-k">{key}</div><p class="mod-b">{esc(build)}</p><div class="mod-tools">{chips}</div></div>
        </div>''')
    return '\n'.join(out)


def tabs(label, panels, icons=None):
    def ic(i):
        return f'<img src="/assets/brands/{icons[i]}.svg" alt="" width="20" height="20">' if icons else ''
    buttons = ''.join(
        f'<button role="tab" id="t-{pid}" aria-controls="{pid}" aria-selected="{"true" if i == 0 else "false"}">{ic(i)}{esc(name)}</button>'
        for i, (pid, name, _) in enumerate(panels))
    bodies = '\n'.join(
        f'''      <div role="tabpanel" class="panel" id="{pid}" aria-labelledby="t-{pid}"{"" if i == 0 else " hidden"}>
{html}
      </div>''' for i, (pid, name, html) in enumerate(panels))
    return f'''        <div class="seg-wrap" data-rv>
          <div class="seg" role="tablist" aria-label="{esc(label)}">{buttons}</div>
        </div>
{bodies}'''


def panel_intro(h3, lede):
    return f'        <div class="panel-intro"><h3 class="h3">{h3}</h3><p class="lede">{lede}</p></div>'


ORG_ID = SITE + '#org'
SOCIAL = ['https://www.facebook.com/topcreationmedia', 'https://www.instagram.com/topcreationmedia/', 'https://www.tiktok.com/@topcreationmedia']
# The short Organization node pages embed. sameAs ties "Top Creation Media" to its social profiles on every page that
# names it, so search engines read one company (and "Scan Buddy by Top Creation Media", not the scanner app of the same name).
PROVIDER = {'@type': 'Organization', '@id': ORG_ID, 'name': 'Top Creation Media', 'alternateName': 'TCM', 'url': SITE,
            'logo': SITE + 'assets/tcm-logo.jpg', 'sameAs': SOCIAL}
# Added to every Scan Buddy SoftwareApplication node: the full brand name and the company behind it.
SB_BRAND_LD = {'alternateName': ['Scan Buddy Review QR', 'Scan Buddy Malaysia', 'Scan Buddy by Top Creation Media'], 'publisher': {'@id': ORG_ID}, 'provider': {'@id': ORG_ID},
               'creator': {'@id': ORG_ID}, 'brand': {'@type': 'Brand', 'name': 'Scan Buddy'}}
STEPS3 = '''        <div class="cols">
          <div class="col" data-rv><div class="col-n">1</div><div class="col-t">Strategy &amp; discussion</div><p class="col-d">We study your market, define the offer and agree the goals before a single asset is made.</p></div>
          <div class="col" data-rv><div class="col-n">2</div><div class="col-t">Planning &amp; approval</div><p class="col-d">Content calendar, creative direction and media plan, mapped, budgeted and signed off with you.</p></div>
          <div class="col" data-rv><div class="col-n">3</div><div class="col-t">Execution &amp; growth</div><p class="col-d">Our studio produces, campaigns launch, and we optimise every week: scale what works, stop what doesn&#8217;t.</p></div>
        </div>'''

CLIENTS = [('3cat.jpeg', '3cat'), ('hairology.png', 'Hairology 丝域养发'), ('mobil.jpg', 'Mobil'), ('tcl.png', 'TCL'), ('nescafe.jpg', 'Nescafé'),
           ('nomi.png', 'NOMI'), ('tp-link.png', 'TP-Link'), ('polo-club.jpeg', 'Royal County of Berkshire Polo Club'),
           ('golden-tropics.jpeg', 'Golden Tropics'), ('joy-paradise.jpg', 'Joy Paradise'), ('lau-homecook.png', 'Lau Homecook'),
           ('sofei.png', 'SOFEI'), ('haroma.jpg', 'Haroma Signature')]
# Logos whose artwork sits in the middle of a solid colour block: these fill the tile edge to edge ("cover").
LOGO_COVER = {'hairology.png', 'tcl.png', 'nescafe.png', 'haroma.png'}


def _logo_tile(f, n):
    """One client logo on a compact tile. Every tile is the same size, so wide wordmarks and square marks carry
    the same visual weight: a logo with its own solid background keeps that colour for the whole tile, a logo on
    transparency sits on white with padding. The image size comes from CSS (.logo-tile), not from its file size."""
    im = Image.open(os.path.join(OUT, 'assets', 'logos-web', f)).convert('RGBA')
    w, h = im.size
    edge = [im.getpixel(xy) for xy in ((1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2), (w // 2, 1), (w // 2, h - 2))]
    solid = all(px[3] > 250 for px in edge) and max(abs(px[i] - edge[0][i]) for px in edge for i in range(3)) < 12
    cls = 'logo-tile' + ((' logo-cover' if f in LOGO_COVER else ' logo-fill') if solid else '')
    bg = ' style="--tile:#%02x%02x%02x"' % edge[0][:3] if solid else ''
    return (f'<span class="{cls}"{bg}><img src="/assets/logos-web/{f}" alt="{esc(n)}" title="{esc(n)}" '
            f'width="{w}" height="{h}" loading="lazy"></span>')


def marquee():
    group = ''.join(_logo_tile(f.rsplit('.', 1)[0] + '.png', n) for f, n in CLIENTS)
    dup = f'<div class="marquee-group" aria-hidden="true">{group.replace(" alt=\"", " alt=\"\" data-alt=\"")}</div>'
    # Six copies (three per half of the loop): the strip stays seamless on screens far wider than one set of logos.
    return (f'<div class="marquee" data-rv><div class="marquee-track">'
            f'<div class="marquee-group">{group}</div>{dup * 5}'
            f'</div></div>')


CLIENTS_HTML = marquee()
IMG_DIMS = {}
for _f in os.listdir(os.path.join(OUT, 'assets', 'img')):
    if _f.endswith('.webp'):
        IMG_DIMS[_f[:-5]] = Image.open(os.path.join(OUT, 'assets', 'img', _f)).size

DIMS = {'meta-dashboard.webp': (1665, 945), 'tiktok-dashboard.webp': (1672, 941), 'google-dashboard.webp': (1692, 930)}


def result(img, alt, tag, heading, bullets, flip=False):
    w, h = DIMS[img]
    return f'''        <div class="result{" flip" if flip else ""}">
          <div class="shot" data-rv><img src="/assets/{img}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy"></div>
          <div data-rv><div class="split-k">{esc(tag)}</div><h3 class="h3" style="margin-top:12px">{esc(heading)}</h3>{ticks(bullets)}</div>
        </div>'''


RES_META = ('meta-dashboard.webp', 'Meta Ads Manager dashboard showing campaign results', 'Meta ads', 'Scaling conversions',
            ['Optimised cost per result', 'High-volume WhatsApp lead generation', 'Retargeting funnels that compound'])
RES_TT = ('tiktok-dashboard.webp', 'TikTok analytics dashboard showing live and video results', 'TikTok', 'Viral reach and live sales',
          ['High-volume livestream traffic', 'Rapid follower growth', 'Strong brand awareness'])
RES_GG = ('google-dashboard.webp', 'Google Search Console dashboard showing organic growth', 'Google search', 'Winning search intent',
          ['+108% organic clicks', '58M+ impressions', 'High-converting search ad traffic'])

# =================================================================== HOME
exec(open(os.path.join(ROOT, 'tools', 'blocks_v2.py'), encoding='utf8').read())
# The free sharing session ended (owner, 2026-12-28): /webinar redirects to /ai-classes (vercel.json). The page source stays in
# blocks_webinar.py; to bring it back, add it to the page list again and remove the two redirects.
exec(open(os.path.join(ROOT, 'tools', 'blocks_webinar.py'), encoding='utf8').read())
exec(open(os.path.join(ROOT, 'tools', 'blocks_terms.py'), encoding='utf8').read())
exec(open(os.path.join(ROOT, 'tools', 'blocks_privacy.py'), encoding='utf8').read())
exec(open(os.path.join(ROOT, 'tools', 'blocks_sb.py'), encoding='utf8').read())
exec(open(os.path.join(ROOT, 'tools', 'blocks_ms.py'), encoding='utf8').read())
exec(open(os.path.join(ROOT, 'tools', 'blocks_dfy.py'), encoding='utf8').read())

HOME_FAQ = [
    ('Do you work with large companies and franchise brands in Malaysia?', 'Yes. We run marketing for multi-outlet and franchise brands and for companies with 50+ staff: one strategy for the whole brand, local ads for each outlet, and training so your in-house team can run the day-to-day work.'),
    ('What does a digital marketing agency in Malaysia and Singapore do for my business?', 'We plan your strategy, produce the content, run ads on Facebook, Instagram, TikTok, Google and Xiaohongshu, work with KOLs and report the leads and sales each ringgit or dollar brings back. One team, every channel, for brands in Malaysia and Singapore.'),
    ('Do you offer SEO services in Malaysia?', 'Yes. Technical SEO, content, Google Business Profile and AI search (AEO and GEO), so you show up on Google and in ChatGPT and Gemini answers. We pair it with Google Ads when you need leads this month.'),
    ('Can you train our staff in AI and digital marketing?', 'Yes. We run corporate AI and marketing training for teams and departments, hands-on with your own accounts, products and data rules. Your staff leave able to make the video, launch the ad and read the report themselves.'),
    ('Do I need experience or coding to join your AI course in Malaysia?', 'No. Every class starts from zero. If you can use WhatsApp and a browser, you can follow along.'),
    ('How much does digital marketing cost in Malaysia?', Z('Done-For-You packages are customised to your goals, platforms and content volume, so WhatsApp us for a quote. To learn it yourself, join the TCM AI Academy: ' + acad_line(MY) + '.',
       '代运营配套会按你的目标、平台和内容数量定制，欢迎 WhatsApp 我们报价。想自己学，可以报名 TCM AI 学院：' + acad_line(MY, True) + '。')),
    ('Are you a social media agency for TikTok, Facebook, Instagram and Xiaohongshu?', 'Yes. We run all four in-house: content, ads, TikTok Live and Shop, Xiaohongshu notes and creator seeding, plus Google. You get one plan and one report instead of four agencies.'),
    ('Do you work with KOLs and influencers in Malaysia?', 'Yes. We shortlist KOLs and KOCs by audience fit, engagement quality and real followers, then manage the brief, approvals and results, so every collaboration is measured in reach and sales.'),
    ('Do you do video production and livestreaming in Malaysia?', 'Yes. Our in-house studio shoots short videos, product films and brand films, and runs TikTok and Facebook livestreams with hosts, scripts and live offers.'),
    (Z('What is the TCM AI Academy?', 'TCM AI 学院是什么？'), Z('Our AI and marketing courses in one yearly plan. ' + acad_line(MY) + '. Access lasts while you are subscribed.', '我们的 AI 与营销课程，只有一个年付配套。' + acad_line(MY, True) + '。订阅期间都可以使用。')),
]
home_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'ProfessionalService', 'name': 'Top Creation Media', 'url': SITE, 'logo': SITE + 'assets/tcm-logo.jpg',
     'image': SITE + 'assets/tcm-logo.jpg', 'telephone': '+' + PHONE, 'areaServed': ['MY', 'SG'],
     'description': 'Digital marketing agency and AI & marketing training studio in Malaysia.',
     'sameAs': ['https://www.facebook.com/topcreationmedia', 'https://www.instagram.com/topcreationmedia/', 'https://www.tiktok.com/@topcreationmedia']},
    faq_ld(HOME_FAQ)]}

INDEX = [
    ('Marketing services', [
        ('SEO agency Malaysia', '/marketing-services#google'),
        ('Google Ads management', '/marketing-services#google'),
        ('Facebook & Instagram ads', '/marketing-services#facebook'),
        ('TikTok marketing & TikTok Live', '/marketing-services#tiktok'),
        ('Xiaohongshu marketing', '/marketing-services#xiaohongshu'),
        ('Social media management', '/marketing-services'),
    ]),
    ('Content & creators', [
        ('Video production', '/marketing-services#more'),
        ('AI video production', '/marketing-services#more'),
        ('Livestream studio', '/marketing-services#more'),
        ('KOL & influencer marketing', '/marketing-services#more'),
        ('IP & personal branding', '/marketing-services#more'),
        ('Websites & landing pages', '/marketing-services#more'),
    ]),
    ('Training', [
        ('Digital marketing course', '/ai-classes#curriculum'),
        ('Facebook ads course', '/ai-classes#curriculum'),
        ('TikTok ads course', '/ai-classes#curriculum'),
        ('AI course, no coding', '/ai-classes'),
        ('Corporate AI & marketing training', '/ai-classes'),
        (Z('AI Academy plans and prices', 'AI 学院配套与价格'), '/membership'),
    ]),
    ('AI tools & proof', [
        ('AI tools for marketing', '/ai-tools'),
        (Z('Scan Buddy: reviews, followers and membership QR code', 'Scan Buddy：好评、粉丝与会员二维码'), '/scan-buddy'),
        (Z('Chat Buddy: WhatsApp auto-reply and customer CRM (early access)', 'Chat Buddy：WhatsApp 自动回复 + 客户管理（优先体验）'), '/ai-tools#chat-buddy'),
        ('Portfolio & campaign results', '/portfolio'),
        ('Insights: AI & marketing guides', '/insights'),
    ]),
]


def index_section():
    cols = ''.join(
        f'<div class="index-col" data-rv><h3>{esc(t)}</h3><ul>' + ''.join(f'<li><a href="{h}">{esc(l)}</a></li>' for l, h in links) + '</ul></div>'
        for t, links in INDEX)
    return f'''    <section class="tile tile-dark" id="explore">
      <div class="wrap">
        {head('Digital marketing in Malaysia, <span class="accent">all under one roof</span>', 'Explore TCM', 'SEO and paid ads, video and KOLs, AI tools, and training for your team.')}
        <div class="index">{cols}</div>
      </div>
    </section>'''


home_ld['@graph'][0].update({
    'description': 'Digital marketing agency in Malaysia for SEO, Google and Meta ads, TikTok, Xiaohongshu, KOL marketing and video production, with AI and digital marketing training for teams.',
    'availableLanguage': ['English', 'Chinese', 'Malay'],
    'knowsAbout': [l for _, links in INDEX[:3] for l, _ in links],
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Marketing services', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': l, 'url': SITE + h.lstrip('/').split('#')[0]}}
        for _, links in INDEX[:2] for l, h in links]},
})
home_ld['@graph'].insert(1, {'@type': 'WebSite', 'name': 'Top Creation Media', 'url': SITE, 'inLanguage': ['en', 'zh-Hans']})

SERVICES = [
    ('Meta ads', 'Facebook and Instagram ads, measured on CPM, CPL and ROAS.', '/marketing-services#facebook', 'logo', 'meta', 'Meta'),
    ('TikTok', 'Short video, Live and TikTok Shop as one sales engine.', '/marketing-services#tiktok', 'logo', 'tiktok', 'TikTok'),
    ('Xiaohongshu', 'Notes and creators for Chinese-speaking buyers.', '/marketing-services#xiaohongshu', 'logo', 'xiaohongshu', 'Xiaohongshu'),
    ('Google SEO & SEM', 'More Google traffic and higher rankings, with AEO and GEO built in.', '/marketing-services#google', 'logo', 'google', 'Google'),
    ('Video & livestream', 'In-house studio, hosts and crew.', '/marketing-services#more', 'photo', 'livestream', 'Livestream host selling skincare live from a studio'),
    ('KOC & KOL', 'Creators matched on real audience fit.', '/marketing-services#more', 'photo', 'kol', 'Creator filming a product review on her phone'),
    ('IP branding', 'Turn the founder into the face of the brand.', '/marketing-services#more', 'photo', 'ip-branding', 'Founder being interviewed on camera for a personal brand video'),
    ('Events, offline to online', 'Launches filmed on the day, amplified after.', '/marketing-services#more', 'photo', 'events', 'Videographer filming a brand launch event in a mall'),
]

TEAM = [
    ('team-emma', 'Emma', 'AI & Marketing Director'),
    ('team-jess', 'Jess', 'HR & Media Advertising Manager'),
    ('team-mac', 'Mac', 'SEO & AI Strategist'),
    ('team-marcus', 'Marcus', 'Planning & Operation Consultant'),
]


def member(key, name, role, i):
    return f'''<figure class="member" style="--i:{i}" data-rv>
            {video(key, f'{name}, {role}').replace(' data-rv', '')}
            <figcaption><b>{esc(name)}</b><span>{esc(role)}</span></figcaption>
          </figure>'''


home_body = f'''    <section class="hero">
      <div class="hero-grid">
        <div>
          <!-- SEO: the keyword line is the h1 (it keeps the eyebrow look); the slogan is the big line under it -->
          <h1 class="eyebrow rise eb-split"><span class="nb">Digital marketing agency</span> <span class="eb-dot">·</span> <span class="nb">Malaysia &amp; International</span></h1>
          <h2 class="h1 rise" style="animation-delay:.05s">Your Marketing,<br><span class="accent">Simplified.</span></h2>
          <p class="lede rise" style="animation-delay:.15s">From offline to fully online: ads, videos, livestream, KOC/KOL and AI automation. Let our team run it for you, or learn to run it yourself in just a few clicks.</p>
          <div class="btn-row rise" style="animation-delay:.3s">
            <a class="btn btn-primary" href="{wa("Hi, I'd like a free consultation!")}" target="_blank" rel="noopener">Get a free consultation {ARROW}</a>
            <a class="btn btn-ghost" href="#services">Explore our services</a>
          </div>
        </div>
        <div class="rise" style="animation-delay:.2s">{video('home', 'Top Creation Media introduction video').replace(' data-rv', '')}</div>
      </div>
      <div class="hero-logos">
        <p data-rv>Trusted by brands across Malaysia and beyond</p>
        {CLIENTS_HTML}
      </div>
    </section>

    <section class="tile tile-raise" id="what-we-do">
      <div class="wrap">
        {head('Everything you need to <span class="accent">grow online</span>', 'Our services')}
        {svc_cards(SERVICES)}
      </div>
    </section>

    <section class="tile tile-raise" id="about">
      <div class="wrap">
        <div class="sec-head sec-wide" style="margin-bottom:0">
          <div data-rv><div class="eyebrow">About us</div><h2 class="h2">One team, from <span class="accent">offline to online.</span></h2></div>
          <p class="lede" data-rv style="margin-top:22px">Top Creation Media is a digital marketing agency and training studio in Malaysia. We plan, shoot, launch and scale marketing for brands, and teach business owners and teams to do the same with AI.</p>
        </div>
        <div class="stats">
          <div class="stat" data-rv><div class="stat-n">8+</div><div class="stat-l">Years of experience</div></div>
          <div class="stat" data-rv><div class="stat-n">3,000+</div><div class="stat-l">Videos produced</div></div>
          <div class="stat" data-rv><div class="stat-n">500+</div><div class="stat-l">Clients served</div></div>
          <div class="stat" data-rv><div class="stat-n">5</div><div class="stat-l">Markets: MY, SG, CN, US, ID</div></div>
        </div>
      </div>
    </section>

    <section class="tile tile-dark team" id="team">
      <div class="wrap">
        {head('The people behind <span class="accent">your growth</span>', 'Meet the team')}
        <div class="team-grid" data-sound-group>
          {''.join(member(*m, i) for i, m in enumerate(TEAM))}
        </div>
      </div>
    </section>

    <section class="tile mvp" id="mvp">
      <div class="wrap">
        <div class="mvp-head" data-rv>
          <div class="eyebrow">Mission · Vision · Performance</div>
          <h2 class="mvp-title">Our <span class="accent">MVP</span></h2>
          <p class="lede">Three promises behind everything we teach and everything we run for you.</p>
        </div>
        <div class="split">
        {photo('mission.jpg', 'Trainer teaching a digital marketing strategy masterclass to a full room')}
          <div class="mvp-text" data-letter="M" data-rv>
            <div class="split-k mvp-num"><b>01</b>Our mission</div>
            <h3 class="h2">We guide you until you can do it yourself.</h3>
            <p class="lede">We coach every participant to learn AI and marketing hands-on. You set up the account, make the video and launch the ad with your own hands, with us beside you.</p>
            {ticks(['Learn by doing, on your own business', 'Step-by-step guidance, starting from zero', 'Templates and prompts you keep for good'])}
          </div>
        </div>
        <div class="split flip">
        {photo('vision.jpg', 'Behind the scenes of a product shoot in the green-screen studio')}
          <div class="mvp-text" data-letter="V" data-rv>
            <div class="split-k mvp-num"><b>02</b>Our vision</div>
            <h3 class="h2">Every beginner can become a professional marketer.</h3>
            <p class="lede">Anyone who finds this website, with no experience and no coding, should be able to become a professional marketer. Every class and service we build is held to that standard.</p>
            {ticks(['No experience or coding needed', 'Skills for your own business, or to freelance', 'Learn the right way first and skip costly mistakes'])}
          </div>
        </div>
        <div class="split">
        {photo('performance.jpg', 'Client team celebrating at their shop counter')}
          <div class="mvp-text" data-letter="P" data-rv>
            <div class="split-k mvp-num"><b>03</b>Our performance</div>
            <h3 class="h2">Our experience becomes your performance.</h3>
            <p class="lede">Everything we learned serving 500+ clients, we hand to you. Run your marketing more efficiently, save on costly agency fees, and grow your sales and your brand.</p>
            {ticks(['Higher sales, from proven campaign playbooks', 'Lower costs: do in-house what you used to outsource', 'Faster workflows with AI and ready templates', 'A stronger brand that customers trust'])}
          </div>
        </div>
      </div>
    </section>

    <section class="tile tile-raise" id="services">
      <div class="wrap">
        {head('Two ways to grow. <span class="accent">You choose.</span>', 'How we work with you', 'Same team, same platforms. The difference is who does the work.')}
        <div class="ways">
          <div class="way" data-rv>
            <div class="way-k">Services</div>
            <div class="way-t">We run it for you.</div>
            <p class="way-d">Strategy, content, ads, livestream and KOC/KOL, handled by our team while you focus on your business.</p>
            {ticks(['Facebook & Instagram ads', 'TikTok video, Live & TikTok Shop', 'Google SEO & search ads', 'Xiaohongshu notes & creator seeding', 'KOC & KOL collaborations'])}
            <a class="btn btn-primary" href="/marketing-services">See our services</a>
          </div>
          <div class="way" data-rv>
            <div class="way-k">Academy</div>
            <div class="way-t">We teach you to do it.</div>
            <p class="way-d">Learn every setting, hands-on, from account setup to scaling. Save on agency fees and skip the costly trial and error.</p>
            {ticks(['Every platform, from A to Z', 'Practise on your own business', 'Templates and checklists you keep', Z('Hands-on classes in Kuala Lumpur', '吉隆坡线下实操')])}
            <a class="btn btn-primary" href="/ai-classes">See the Academy</a>
          </div>
        </div>
      </div>
    </section>

    <section class="tile tile-raise" id="results">
      <div class="wrap">
        {head('Real numbers from <span class="accent">real campaigns</span>', 'Results', style='margin-bottom:16px')}
{result(*RES_GG)}
{result(*RES_META, flip=True)}
{result(*RES_TT)}
      </div>
    </section>

    <section class="tile tile-dark">
      <div class="wrap">
        {head('Recent work', 'Portfolio')}
        <div class="gallery" id="home-gallery"></div>
        <div class="btn-row" data-rv><a class="btn btn-ghost" href="/portfolio">View the full portfolio</a></div>
      </div>
    </section>

    <section class="tile tile-raise" id="testimonials" hidden>
      <div class="wrap">
        {head('What clients say', 'Testimonials')}
        <div class="quotes"></div>
      </div>
    </section>

{index_section()}

{faq_section(HOME_FAQ, 'tile-raise')}

{cta('Stop guessing. Start growing.', 'One chat. One customized plan. One team for every channel, or a class that teaches you to run it yourself.', 'WhatsApp Us for a Free Consultation', "Hi, I'd like a free consultation!")}'''

# =================================================================== DONE-FOR-YOU
XHS_NOTE_UNUSED = " Xiaohongshu&#8217;s Juguang (聚光) ad platform generally requires a mainland China business entity, so overseas brands usually advertise through certified agency partners. We handle the access route for you, and put most of the effort where it pays off first: search-led notes and creator seeding."


def svc_panel(h3, lede, points, res=None, note='', ics=None):
    r = f'\n        <div style="margin-top:56px">\n{result(*res)}\n        </div>' if res else ''
    n = f'\n        <p class="note" data-rv>{note}</p>' if note else ''
    return f'''{panel_intro(h3, lede)}
        {cards(points, 'grid g3', ics)}{r}{n}
        <div class="btn-row" data-rv><a class="btn btn-ghost" href="/portfolio">See our work</a></div>'''


DFY_FB = [
    ('Strategy & funnel design', 'Audience research, offer and a content calendar built around your sales goal.'),
    ('Video production', 'Scroll-stopping short videos shot and edited in our studio.'),
    ('High-converting posters', 'Static ads built around a hook, proof and one clear call to action.'),
    ('Carousel designs', 'Swipe-through stories for product ranges, offers and social proof.'),
    ('Advanced Meta ads', 'Advantage+ and manual campaigns, creative testing and retargeting, tuned weekly.'),
    ('Tracking & WhatsApp leads', 'Pixel and Conversions API set up, click-to-WhatsApp campaigns and clear monthly reports.'),
]
DFY_TT = [
    ('Short video creation', 'Trend-native scripts, hooks and edits, produced at volume without losing quality.'),
    ('TikTok Live operations', 'Studio, hosts, scripts, run-of-show and real-time offers for selling lives.'),
    ('TikTok Shop', 'Shop setup, product catalog, affiliate creators and GMV Max campaigns.'),
    ('Malay KOC network', 'Key opinion consumers creating authentic product content at scale.'),
    ('Spark Ads & Smart+', 'Boost the posts that already work and scale them with TikTok ads.'),
    ('Results reporting', 'Views, live sales, cost per result and ROAS, reported clearly.'),
]
DFY_GG = [
    ('SEO', 'Technical fixes, content and authority building for page-one rankings.'),
    ('SEM: Google Ads', 'Search campaigns with keyword, bid and landing-page optimisation.'),
    ('AI search: AEO & GEO', 'Get your brand into Google AI answers, ChatGPT and Gemini with clear FAQs and structured data.'),
    ('Websites & landing pages', 'Fast pages that turn visitors into WhatsApp enquiries, built and measured.'),
    ('Google Business Profile', 'Show up on Google Maps with reviews, photos and up-to-date details.'),
    ('Search Console & GA4', 'See what people search, which pages rank and which ones bring leads.'),
]
DFY_XHS = [
    ('Account setup & positioning', 'A professional profile that says who you help and why they should follow.'),
    ('Search-led notes', 'Keyword research, titles, covers and a posting rhythm that builds search ranking.'),
    ('博主 & KOC seeding', 'Creators selected and briefed to post genuine reviews, including through Pugongying (蒲公英).'),
    ('Juguang (聚光) ads', 'Search and feed ads through certified partners, when the time is right.'),
    ('Compliance', 'Content and claims that stay within platform rules.'),
    ('Leads & conversion', 'DMs, lead forms and store links that turn attention into enquiries.'),
]
TOOLKIT = [
    ('AI video production', 'UGC ads, AI short films and product videos.', '/ai-video#ai-video-types', 'photo', 'ai-video', 'Three AI-made videos: an outfit and background swap, product footage and salon B-roll'),
    ('Websites & landing pages', 'Fast pages built to turn visitors into enquiries.', '#google', 'photo', 'website', 'Web designer working on a landing page design'),
    ('Video production', 'Short videos, product and brand films.', '#more', 'photo', 'production', 'Crew filming a product on a turntable in a studio'),
    ('Livestream studio', 'Hosts, scripts and crew for selling lives.', '#more', 'photo', 'livestream', 'Livestream host presenting products to a phone camera'),
    ('KOC & KOL', 'Creators shortlisted, briefed and measured.', '#more', 'photo', 'kol', 'Creator recording a product review'),
    ('IP branding', 'Turn the founder into the face of the brand.', '#more', 'photo', 'ip-branding', 'Founder being interviewed on camera for a personal brand video'),
    ('Events, offline to online', 'Launches filmed live and amplified online.', '#more', 'photo', 'events', 'Brand launch event being filmed in a mall atrium'),
    ('Team training', 'Train your staff to take over day-to-day.', '/ai-classes', 'photo', 'training', 'Corporate marketing and AI training workshop'),
]
DFY_FAQ = [
    ('What is included in your social media management in Malaysia?', 'Strategy, a monthly content plan, video and design made in our studio, posting, community replies, ads and a monthly results report. You choose the platforms and content volume.'),
    ('Do you run Google Ads and Meta ads for companies in Malaysia?', 'Yes. We plan, launch and optimise Google Search, Performance Max, Facebook and Instagram campaigns every week, with tracking set up so you see cost per lead and return on ad spend.'),
    ('What is the minimum ad budget in Malaysia?', 'Enough for the platform to learn: we start with a test budget, find the winning creative and audience, then scale. We recommend a realistic number for your industry on the first call.'),
    ('Can you handle marketing for a franchise with many outlets?', 'Yes. One brand standard and shared content for the group, local campaigns per outlet, and a report that compares every branch.'),
    ('Do you also do branding?', 'Yes. Logo, visual identity, positioning and brand guidelines, so every post, ad and outlet looks like one brand.'),
]
DFY_ALL_FAQ = dfy_price_faq(MY)   # the fourteen questions; the five earlier ones (DFY_FAQ) are no longer shown
dfy_ld = dfy_service_ld(MY, 'marketing-services', DFY_ALL_FAQ)
dfy_ld['@graph'][0]['areaServed'] = ['MY', 'SG']

# /marketing-services: the done-for-you prices first (tools/blocks_dfy.py), then everything the team runs, platform by
# platform (the #facebook, #tiktok, #google, #xiaohongshu and #more anchors are linked from the menu and the home page).
dfy_body = f'''{dfy_hero(MY)}

{dfy_sections(MY)}

    <section class="tile tile-raise" id="platforms">
      <div class="wrap">
        {head('Choose a platform', 'What we do', style='margin-bottom:40px')}
{tabs('Platforms', [
    ('facebook', 'Facebook & IG', svc_panel('Facebook &amp; Instagram, from scroll to sale', 'We run Facebook and Instagram as one engine: strategy first, creative built to convert, then ads tuned every week.', DFY_FB, RES_META, ics=['target', 'video', 'pen', 'layers', 'megaphone', 'zap'])),
    ('tiktok', 'TikTok', svc_panel('TikTok video, Live and Shop', 'From trend-driven short video to full livestream selling, we run the whole TikTok flywheel.', DFY_TT, RES_TT, ics=['music', 'live', 'coins', 'users', 'zap', 'target'])),
    ('google', 'Google', svc_panel('Own the search results, human and AI', 'When customers search on Google or ask an AI, your brand should be the answer.', DFY_GG, RES_GG, ics=['search', 'megaphone', 'sparkles', 'layers', 'target', 'zap'])),
    ('xiaohongshu', 'Xiaohongshu', svc_panel('Xiaohongshu (RED): notes, 博主 and ads', 'Reach Chinese-speaking buyers in Malaysia, Singapore and China with content that gets found and creators who build trust.', DFY_XHS, ics=['book', 'search', 'users', 'megaphone', 'layers', 'target'])),
])}
        <p class="dfy-note" data-rv>{esc(Z('TikTok, Xiaohongshu, video, livestream and KOL work is quoted for each project. WhatsApp us for a quotation.', 'TikTok、小红书、视频、直播和 KOL 项目会按每个项目报价，欢迎 WhatsApp 我们拿报价单。'))}</p>
      </div>
    </section>

    <section class="tile tile-dark" id="more">
      <div class="wrap">
        {head('Everything else we do', 'More services')}
        {svc_cards(TOOLKIT)}
      </div>
    </section>

{dfy_faq_section(MY)}

{dfy_cta(MY)}'''

# =================================================================== AI CLASSES
AI_MODS = [
    ('Know your AI tools', 'Start here. ChatGPT, Claude and Gemini: what each is best at, free versus paid, and how to give AI the context, examples and checks that turn generic text into usable work.', 'Your own prompt library and a brand-voice assistant.', ['ChatGPT', 'Claude', 'Gemini', 'Perplexity']),
    ('AI video', 'Auto-edit footage, change backgrounds, swap outfits, add motion and generate AI footage and UGC-style clips, with subtitles and voice in English, 中文 and Bahasa.', 'A product video and a set of vertical shorts.', ['CapCut', 'Kling', 'Veo', 'Runway', 'HeyGen', 'ElevenLabs']),
    ('AI graphics', 'Posters, product photos, carousels and brand visuals without a designer, kept on-brand with your colours and fonts.', 'A poster set and a carousel for your next campaign.', ['Canva AI', 'ChatGPT images', 'Gemini', 'Adobe Firefly']),
    ('AI website builder & AI SEO', 'Plan a page, write the copy and build the website with AI, publish it on your own domain, then get it found on Google and in AI answers.', 'A landing page, live and search-ready.', ['Claude', 'Lovable', 'Vercel', 'Search Console']),
    ('AI captions: hook, body, CTA', 'Write captions that stop the scroll: a hook in the first line, a body that builds desire, and a call to action that gets the click, in seconds.', 'A caption formula and 30 days of captions.', ['ChatGPT', 'Claude', 'Gemini']),
    ('AI system flow', 'Let work run without you: AI auto-replies on WhatsApp and Instagram, a lead system that follows up, and posting to every platform at once.', 'One working flow, from enquiry to follow-up.', ['n8n', 'Make', 'ManyChat', 'WhatsApp Business', 'Meta Business Suite']),
    ('AI marketing & ads', 'Research, personas, content calendars, AI-powered ad campaigns (Advantage+, Smart+, Performance Max) and reading performance data with AI.', 'A 30-day AI marketing plan for your business.', ['Claude', 'ChatGPT', 'Advantage+', 'GA4']),
]
def ai_course_faq(rg=None):
    """The 10 questions on the AI Academy page (Malaysia and Singapore), chosen from what people search about AI
    courses (Google Ads keyword data, Dec 2026: "ai course malaysia", "ai course online", "ai training malaysia",
    "ai marketing", "ai course for beginners", "claude ai course", "ai 课程" ...). Answer first, 2-4 short sentences,
    only true facts. Closed by default (accordion); every question is in the FAQPage JSON-LD."""
    rg = rg or MY
    A, M, c, sg = rg.acad, rg.mc, rg.cur, rg is not MY
    where, where_zh = ('Singapore', '新加坡') if sg else ('Malaysia', '马来西亚')
    yo = A.get('renew')   # Malaysia sells the yearly plan only
    sgd = (' All prices are in Singapore dollars.', '所有价格都以新加坡元计算。') if sg else ('', '')
    items = [
        (Z('Is this only about making AI videos?', '这门课只是教做 AI 视频吗？'),
         Z('No. AI video is one of seven modules. You also learn AI graphics, captions, websites and SEO, automation on WhatsApp and Instagram, and AI marketing with ads: content plans, AI-powered ad campaigns (Advantage+, Smart+, Performance Max) and reading the results.',
           '不是。AI 视频只是 7 个单元之一。你还会学 AI 设计、文案、网站与 SEO、WhatsApp 和 Instagram 自动化，以及 AI 营销与广告：内容规划、AI 驱动的广告投放（Advantage+、Smart+、Performance Max）和看懂投放数据。')),
        (Z('Is the two-person pass only for offline?', '二人同行只限线下吗？'),
         Z(f"Yes. The two-person pass is the in-person Masterclass for two people in the same class, {c}{M['duo']} in one payment. There is no online-only two-person plan. Online, AI Academy Monthly and Yearly are for one person.",
           f"是的。二人同行就是两个人上同一班线下大师班，一次付清 {c}{M['duo']}。目前没有纯线上的二人配套，线上的月付和年付是一人使用。")),
        (Z(f'How much does an AI course in {where} cost at TCM?', f'{where_zh}的 AI 课程多少钱？'),
         Z(f"Online, AI Academy Monthly is {c}{A['m']} a month and Yearly is {c}{A['ytotal']} a year, both with every system included. Offline, the Masterclass is {c}{M['price']} in one payment, or {c}{M['duo']} for two with the two-person pass. Yearly saves {c}{A.get('save', 0):,} against 12 monthly payments.{sgd[0]}",
           f"线上：AI 学院月付每月 {c}{A['m']}，年付每年 {c}{A['ytotal']}，两者都包含全部系统。线下：大师班 {c}{M['price']} 一次付清，二人同行两人 {c}{M['duo']}。年付比 12 次月付省 {c}{A.get('save', 0):,}。{sgd[1]}")),
        (Z('Do I need to know coding to learn AI?', '学 AI 需要会写程序吗？'),
         Z('No. If you can use WhatsApp and a browser, you can follow the course. We start from zero and explain every step in plain words, so it suits complete beginners.',
           '不需要。会用 WhatsApp 和浏览器就能跟上。我们从零开始，每一步都用简单的话讲解，完全零基础也可以学。')),
        (Z('Online or offline AI course: which should I choose?', '线上还是线下 AI 课程，我该选哪个？'),
         Z('Choose online to learn on your own time: Monthly to start small, or Yearly to open every course at once (the best value). Choose offline if you learn best face to face: the Masterclass has 2 classes with a trainer in the room, then 3 months online. Coming with someone? Take the two-person pass.',
           '想用自己的时间学，选线上：月付轻松开始，年付一次开放全部课程，最划算。想面对面学，选线下：大师班有 2 堂和导师面对面的课，接着 3 个月线上学习。两个人一起来，就选二人同行。')),
        (Z('How does the online AI course work?', '线上 AI 课程怎么上？'),
         Z(f"You watch short video lessons on your own time and join a live class with Q&A every month. On Monthly, each paid month opens the next stage of courses, and from month {A['stages'] + 1} every video is open. On Yearly, every course is open from day one for 12 months. Access lasts while your subscription is active.",
           f"用自己的时间看短视频课程，每月还有一堂可以提问的直播课。月付每付款 1 个月开放下一阶段，第 {A['stages'] + 1} 个月起全部视频开放。年付第一天就开放全部课程，为期 12 个月。订阅有效期间都可以使用。")),
        (Z('What is the offline AI Masterclass?', '线下 AI 大师班是什么？'),
         Z(f"Two in-person classes of {M['hours']} hours each within one month, with a trainer in the room. After that you get {M['months']} months online: every course, a monthly livestream for Masterclass students, and Scan Buddy, Chat Buddy and Client Buddy. A class opens at 20 students; we then confirm the venue and dates with your class on WhatsApp.",
           f"1 个月内 2 堂线下课，每堂 {M['hours']} 小时，导师在现场教。之后有 {M['months']} 个月线上学习：全部课程、每月一场大师班学员专属直播，以及 Scan Buddy、Chat Buddy 和 Client Buddy。满 20 人开班，届时我们会通过 WhatsApp 和你这一班确认上课地点与日期。")),
        (Z('Do you teach ChatGPT, Claude and Gemini?', '课程有教 ChatGPT、Claude 和 Gemini 吗？'),
         Z('Yes. The first module compares ChatGPT, Claude and Gemini: what each is best at, free versus paid, and how to write prompts that give usable work. The other modules use them with AI video, graphics, website and automation tools. We teach the method first, because tools change every month.',
           '有。第一个单元比较 ChatGPT、Claude 和 Gemini：各自擅长什么、免费版和付费版的分别，以及怎样写出真正能用的 prompt。其他单元再把它们和 AI 视频、设计、网站与自动化工具一起用。我们先教方法，因为工具每个月都在变。')),
        (Z('Can I learn AI marketing in the course?', '可以学用 AI 做营销吗？'),
         Z('Yes. The AI marketing module covers research, customer personas, content calendars, AI-powered ad campaigns (Advantage+, Smart+, Performance Max) and reading results with AI. You finish with a 30-day AI marketing plan for your own business.',
           '可以。AI 营销单元教你做市场研究、顾客画像、内容日历、AI 广告活动（Advantage+、Smart+、Performance Max），以及用 AI 看懂成效数据。学完你会有一份自己生意的 30 天 AI 营销计划。')),
        (Z('Can you run AI training for our company team?', '可以为我们公司的团队做 AI 培训吗？'),
         Z('Yes. We train teams and departments, with examples built on your industry, products and data rules. WhatsApp us with your team size and goals, and we suggest a plan.',
           '可以。我们为团队和部门做培训，例子根据你的行业、产品和资料规定来设计。WhatsApp 告诉我们团队人数和目标，我们会建议合适的安排。')),
        (Z('What if I cannot learn it?', '学不会怎么办？'),
         Z('The Masterclass comes with a learning promise. Attend both classes and do the practice tasks; if you still cannot do it, we arrange a free retake or one-to-one coaching until you can. See our Terms for the conditions.',
           '大师班有学会保证。两堂课都出席、完成练习，如果还是不会，我们会安排免费重上或一对一辅导，直到你学会为止。条件请看条款。')),
        (Z('Can I cancel or get a refund?', '可以取消或退款吗？'),
         Z('Yes. Monthly and Yearly have no lock-in: cancel anytime, and you keep access until the end of the period you paid for. The Masterclass is one payment: a class opens at 20 students, and if no class opens within 90 days of your payment, you get a full refund.',
           '可以。月付和年付没有绑约，随时可以取消，已付款的期间结束前仍可使用。大师班是一次付清：满 20 人开班，付款后 90 天内没开班，全额退款。')),
        (Z(f'Is there an AI class for beginners in {where}?', f'{where_zh}有适合零基础的 AI 课程吗？'),
         Z(f'Yes. Our AI Academy is an AI class built for complete beginners in {where}, online {"and in person" if yo else "or offline"}. You learn ChatGPT, Claude and Gemini first, then AI video, graphics, websites and automation, using your own business as the practice example. No coding is needed.',
           f'有。TCM AI 学院就是为{where_zh}零基础学员设计的 AI 课程，{"线上和线下都有" if yo else "可以线上学，也可以线下学"}。先学 ChatGPT、Claude 和 Gemini，再学 AI 视频、设计、网站和自动化，并用你自己的生意来练习。不需要会写程序。')),
    ]
    if yo:   # Malaysia: one yearly plan. Same ten places in the list, new questions where the old plans were compared.
        mine = {1: (Z('Can two people share one plan?', '两个人可以共用一个配套吗？'), Z('No. AI Academy Yearly is for one person. If a partner or colleague joins too, each of you needs a plan.', '不可以。AI 学院年付是一人使用。伙伴或同事也要上课的话，每人各报一个。')),
                2: (items[2][0], Z(acad_line(rg) + f". That is about {c}{A['per']} a month in the first year, paid yearly. AI tool subscriptions and ad spend are separate.", acad_line(rg, True) + f"。第一年平均每月约 {c}{A['per']}，一次付一年。AI 工具订阅费和广告费另外算。")),
                4: (Z('Is the course online or in person?', '课程是线上还是线下？'), Z('Both, in one plan. You learn from short video lessons on your own time, join a livestream with Q&A every month, and come to monthly hands-on classes in Kuala Lumpur.', '一个配套两样都有。平时用自己的时间看短视频课程，每个月有一场可以提问的直播，还有一场吉隆坡线下实操。')),
                5: None, 6: KL_CLASS_QA, 10: STUCK_QA,
                11: (items[11][0], Z('You can cancel at any time so that the plan does not renew, and you keep access until the end of the year you paid for. Refunds follow our Terms.', '随时可以取消，不再续订，已付款的那一年结束前仍可使用。退款按照我们的条款。'))}
        items = [mine.get(i, x) for i, x in enumerate(items) if mine.get(i, x)]
    return items


AI_FAQ = ai_course_faq(MY)
ai_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Course', 'name': 'AI Classes: AI Video, Graphics, Captions, Websites & Automation',
     'description': 'Hands-on AI classes in Malaysia, no coding needed: ChatGPT, Claude and Gemini, AI video, AI graphics, AI websites and SEO, AI captions, AI automation and AI marketing.',
     'provider': PROVIDER, 'url': SITE + 'ai-classes'},
    faq_ld(AI_FAQ)]}

# Sections shared by the Malaysian AI Academy page and the Singapore one (tools/blocks_sg.py)
def ai_who(photo=None):
    photo = photo or ''
    return f'''    <section class="tile tile-raise">
      <div class="wrap">
        {head('Who is this for?', 'Who it is for')}
        {photo}
        <div class="cols">
          <div class="col" data-rv><div class="col-t">Business owners</div><p class="col-d">Do your own marketing with AI, instead of paying to outsource it.</p></div>
          <div class="col" data-rv><div class="col-t">Teams &amp; companies</div><p class="col-d">Let AI handle repetitive work, so your people focus on growth.</p></div>
          <div class="col" data-rv><div class="col-t">Freelancers &amp; beginners</div><p class="col-d">Learn skills businesses pay for: AI video, graphics and automation.</p></div>
        </div>
      </div>
    </section>'''


AI_MOD_ROWS = [
    ('Know your AI tools', 'ChatGPT, Claude and Gemini: which to use when, and how to get results you can use.', 'Your own prompt library and a brand-voice assistant.'),
    ('AI video', 'Edit and generate product videos and short clips, with subtitles and voice in English, 中文 and Bahasa.', 'A product video and a set of vertical shorts.'),
    ('AI graphics', 'Posters, product photos and carousels without a designer, kept on-brand.', 'A poster set and a carousel for your next campaign.'),
    ('AI website builder & AI SEO', 'Build and publish a website with AI, then get found on Google and in AI answers.', 'A landing page, live and search-ready.'),
    ('AI captions: hook, body, CTA', 'Write captions that stop the scroll and get the click, in seconds.', 'A caption formula and 30 days of captions.'),
    ('AI system flow', 'Auto-reply on WhatsApp and Instagram, follow up every lead, post to every platform at once.', 'One working flow, from enquiry to follow-up.'),
    ('AI marketing & ads', 'Research customers, plan content, run AI-powered ad campaigns (Advantage+, Smart+, Performance Max) and read the results with AI.', 'A 30-day AI marketing plan and an ad campaign plan.'),
]


def ai_mod_rows():
    """The seven modules, always visible: one line on what you learn and one on what you make."""
    mk = esc('You make')
    out = []
    for i, (t, d, m) in enumerate(AI_MOD_ROWS, 1):
        ads = ' amod-ads' if i == 7 else ''
        flag = f'<span class="amod-flag">{esc("Ads")}</span>' if i == 7 else ''
        out.append(f'<div class="amod{ads}" data-rv><div class="amod-n">{i:02d}</div><div class="amod-b"><h3 class="amod-t">{esc(t)}{flag}</h3><p class="amod-d">{esc(d)}</p><p class="amod-m"><b>{mk}</b> {esc(m)}</p></div></div>')
    return '        <div class="amods">' + '\n          '.join(out) + '</div>'


def ai_curriculum():
    return f'''    <section class="tile tile-dark" id="curriculum">
      <div class="wrap">
        {head('Seven modules. Take one, or all', 'Curriculum', 'Every module ends with something you made, for your own business.')}
{ai_mod_rows()}
      </div>
    </section>'''


def ai_glance(sg=False):
    """Four headline boxes under the hero. Quiet cards: a real photo or screenshot from the site, a small number, a
    big title, one or two lines, and a link to the samples (or the plans). Only the AI ads box gets a thin gradient line."""
    def img(name, alt, w, h):
        return f'<img src="/assets/{name}-640.webp" srcset="/assets/{name}-640.webp 640w, /assets/{name}.webp 1600w" sizes="(max-width:700px) 92vw, 33vw" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
    rows = [('ads', 'AI ads', "AI sets up and runs your Meta and Google ads for you. You don't need to touch anything.", 's-marketing', 'See ad samples',
             img('meta-dashboard', 'A Meta Ads Manager dashboard with campaign results', 1665, 945), 'A real Meta Ads Manager dashboard from our campaign work.'),
            ('content', 'AI content', 'Videos, posters and captions made with AI.', 's-video', 'See content samples',
             img('samples/poster-boba', 'AI-made poster for a bubble tea promotion', 640, 803), ''),
            ('web', 'Websites and automation', 'Build a site, get found on Google, auto-reply on WhatsApp.', 's-web', 'See website samples',
             img('samples/site-skin', 'AI-made sample home page for a skincare brand', 640, 400), ''),
            ('how', *(('Online or in person', 'Learn online at your own pace, or in a live class with a trainer.') if sg else (Z('Online and in person', '线上加线下'), Z('Learn online at your own pace, and come to monthly hands-on classes in Kuala Lumpur.', '平时线上自己学，每个月再来一场吉隆坡线下实操。'))), '', 'See the plans',
             img('img/mem-class', 'Marketing trainer teaching a full class of students', 640, 359), '')]
    cells = ''
    for i, (k, t, d, tab, link, im, cap) in enumerate(rows, 1):
        href = f'#samples" data-tab="{tab}' if tab else '#ways'
        capx = f'<figcaption>{esc(cap)}</figcaption>' if cap else ''
        if sg and k == 'ads':   # the Meta dashboard shows RM amounts: no picture on the Singapore page
            im = capx = ''
        cells += (f'<article class="gl gl-{k}" data-rv>' + (f'<figure class="gl-fig">{im}{capx}</figure>' if im else '') +
                  f'<div class="gl-body"><span class="gl-n">{i:02d}</span><h3 class="gl-t">{esc(t)}</h3><p class="gl-d">{esc(d)}</p>'
                  f'<a class="gl-link" href="{href}">{esc(link)} <em aria-hidden="true">&rarr;</em></a></div></article>')
    return f'    <section class="tile tile-raise glance-s"><div class="wrap"><div class="glance">{cells}</div></div></section>'


def ai_how():
    cols = [(Z('See it done', '先看示范'), Z('Short, focused demos of what works right now, and why. Not a tour of every button.', '简短聚焦的示范：现在什么有效、为什么有效。不是把每个按钮都介绍一遍。')),
            (Z('Do it yourself', '亲手去做'), Z('Your products, your brand, your customers. You do the work with your own hands, with us beside you.', '你的产品、你的品牌、你的顾客。你亲手完成，我们在旁边指导。')),
            (Z('Leave with results', '带着成果离开'), Z('A finished video, page or working flow, plus the prompts and templates to do it again.', '一支完成的视频、一个网页或一个运转中的流程，加上可以重复使用的提示词和模板。'))]
    li = ''.join(f'<div class="col" data-rv><div class="col-n">{i}</div><div class="col-t">{esc(t)}</div><p class="col-d">{esc(d)}</p></div>' for i, (t, d) in enumerate(cols, 1))
    return f'''    <section class="tile tile-raise">
      <div class="wrap">
        {head(kwh(KW('Watch it, do it, *keep the result.*', '看示范，自己动手，*带走成果。*')), esc(Z('How a class works', '课程怎么上')),
              kwh(KW('Short demos, then hands-on practice with *your own products.*', '简短示范，接着用*你自己的产品动手练习。*')))}
        <div class="cols seq">{li}</div>
      </div>
    </section>'''


def ai_unlock(rg=None):
    """How the three AI Academy plans open the courses (facts from acad_text in blocks_v2.py): Monthly one stage per
    paid month for months 1 to stages, then everything; Yearly every course from day one; Masterclass every course for
    its months of online access. The staircase rises one step at a time as it scrolls into view."""
    rg = rg or MY
    n, M = rg.acad['stages'], rg.mc
    steps = ''.join(f'<li class="ul-step" data-rv><span class="ul-bar" aria-hidden="true"></span><b>{esc(Z(f"Month {i}", f"第 {i} 个月"))}</b><span>{esc(Z(f"Stage {i} opens", f"开放第 {i} 阶段"))}</span></li>' for i in range(1, n + 1))
    steps += f'<li class="ul-step ul-all" data-rv><span class="ul-bar" aria-hidden="true"></span><b>{esc(Z(f"Month {n + 1}+", f"第 {n + 1} 个月起"))}</b><span>{esc(Z("Every course open", "全部课程开放"))}</span></li>'
    alt = [(ACAD_NAME_Y, Z('Every course, from day one', '第一天就开放全部课程'),
            Z('New courses as they are released, the monthly live class and 12 months of Scan Buddy.', '新课程推出后也包含在内，还有每月直播课和 12 个月 Scan Buddy。')),
           (MC_NAME, Z(f"Every course for {M['months']} months", f"{M['months']} 个月全部课程开放"),
            Z(f"Starts with {M['classes']} in-person classes of {M['hours']} hours each within one month. New courses and replays included.",
              f"先在 1 个月内上 {M['classes']} 堂线下课，每堂 {M['hours']} 小时。新课程和回放都包含在内。"))]
    cards = ''.join(f'<div class="ul-card" data-rv><small>{esc(k)}</small><b>{esc(t)}</b><span>{esc(d)}</span></div>' for k, t, d in alt)
    return f'''    <section class="tile tile-dark st" id="unlock">
      <div class="wrap">
        {head(kwh(KW('On Monthly, courses unlock *step by step.*', '月付配套，课程*一步步解锁。*')), esc(Z('How course access works', '课程怎么开放')),
              kwh(KW(f'Each paid month *opens the next stage.* From month {n + 1}, every course is open. Want everything on day one? Choose Yearly.',
                     f'每成功付款 1 个月，*就解锁下一阶段。*第 {n + 1} 个月起，全部课程开放。想第一天就全部开放？选年付。')))}
        <div class="ul-box">
          <p class="ul-k" data-rv><b>{esc(ACAD_NAME_M)}</b> {esc(Z(f'One new stage for each paid month, then every course from month {n + 1}', f'每付款 1 个月开放一个新阶段，第 {n + 1} 个月起全部开放'))}</p>
          <ol class="ul-steps seq">{steps}</ol>
        </div>
        <div class="ul-alt seq">{cards}</div>
        <div class="btn-row st-more" data-rv><a class="btn btn-ghost" href="#ways">{esc(Z('Compare the plans', '比较配套'))} {ARROW}</a></div>
      </div>
    </section>'''


def ai_live(rg=None):
    """The live side of the Academy, as main's offer words it: a monthly live class with Q&A on Monthly and Yearly,
    a monthly livestream of their own for Masterclass students, and free previews of the stages still locked."""
    rg = rg or MY
    M = rg.mc
    cards = [('live', Z('Monthly live class', '每月直播课'), Z('A live class with Q&A every month, on AI Academy Monthly and AI Academy Yearly.', 'AI 学院月付和年付，每个月都有一堂直播课与问答。')),
             ('users', Z('Masterclass livestream', '大师班专属直播'), Z(f"Masterclass students get a monthly livestream of their own during their {M['months']} months, with replays.", f"大师班学员在 {M['months']} 个月内，每月有一场专属直播，还有回放。")),
             ('video', Z('Free previews', '免费试看'), Z('On Monthly, watch free previews of the stages you have not unlocked yet.', '月付会员可以免费试看还没解锁的阶段。'))]
    li = ''.join(f'<div class="lv" data-rv>{icon(ic)}<h3 class="lv-t">{esc(t)}</h3><p class="lv-d">{esc(d)}</p></div>' for ic, t, d in cards)
    return f'''    <section class="tile tile-raise st" id="monthly-live">
      <div class="wrap">
        {head(kwh(KW('Bring your questions *live, every month.*', '有问题，*每个月直播现场问。*')), esc(Z('Live every month', '每月直播')),
              kwh(KW('Monthly and Yearly include a monthly live class with Q&A. Masterclass students get *their own monthly livestream.*', '月付和年付都包含每月直播课与问答。大师班学员还有*每月专属直播。*')))}
        <div class="lv-grid seq">{li}</div>
      </div>
    </section>'''


AIB_CHEV = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>')
AIB_WA = f'<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>'


def zh_of(en):
    """The Chinese registered with Z() for an English text, to build a longer Chinese label from it."""
    from insights import PAIRS
    return PAIRS[' '.join(en.split())]


def ai_banner(rg, crumbs, h1, lede, eyebrow, buttons, top='', below='', slogan='', live_section=True):
    """Top of the AI Academy page (/ai-classes, /sg/ai-classes and their /zh twins), in place of the intro video:
    four slanted brand slides (gradient panel with the logo's double slash) that swipe sideways with CSS scroll-snap.
    site.js adds arrows, dots, arrow keys and a gentle auto-play (paused on hover, focus and touch, off with reduced motion).
    Without JS the slides still scroll sideways. Slide 1 carries the page's one H1, its lede and its primary buttons.
    Every plan fact and price comes from acad_text() and this edition's region (rg), so the slides always
    say what the plan cards say, and Singapore shows S$ while Malaysia shows RM."""
    A, M, c, sg = rg.acad, rg.mc, rg.cur, rg is SG
    yo = bool(A.get('renew'))   # Malaysia since 28 Dec 2026: one yearly plan, everything included (blocks_v2.py ACAD)
    t = {} if yo else acad_text(rg)   # acad_text has no yearly-only edition
    for p in (c + str(A['m']), c + A['ytotal'], c + M['price'], 'AI'):
        Z(p, p)   # a price (and the panel word AI) is the same in Chinese

    def cta(label, href, primary=False):
        ext = f' onclick="{CONV}" target="_blank" rel="noopener"' if href.startswith('https://wa.me') else ''
        ic = AIB_WA if ext else ''
        return f'<a class="btn {"btn-primary" if primary else "btn-ghost"}" href="{href}"{ext}>{ic}{esc(label)}</a>'

    def row(*links):
        return '<div class="aib-cta">' + ''.join(links) + '</div>'

    def chips(items):
        return '<ul class="aib-chips">' + ''.join(f'<li>{esc(x)}</li>' for x in items) + '</ul>'

    first_btns = row(*(cta(label, h, i == 0) for i, (label, h) in enumerate(buttons)))
    mods = ''.join(f'<li><b>{i:02d}</b><span>{esc(m[0])}</span></li>' for i, m in enumerate(AI_MODS, 1))
    assert len(AI_MODS) == 7, 'the banner says 7 modules'
    n = A['stages']

    def plan(name, price, unit, note, best=False):
        badge = f'<em class="aib-badge">{esc(t["y_best"])}</em>' if best and t else ''
        return (f'<li class="aib-plan{" aib-best" if best else ""}"><div class="aib-plan-top"><b>{esc(name)}</b>{badge}</div>'
                f'<p class="aib-price"><strong>{c}{price}</strong><small>{esc(unit)}</small></p><p class="aib-note">{esc(note)}</p></li>')
    if yo:
        Z(c + A['renew'], c + A['renew'])
        plans = ('<ul class="aib-plans aib-plans-one">'
                 + plan(ACAD_NAME_Y, A['ytotal'], Z('/first year', '/第一年'),
                        Z(f"Every course, every AI system, a hands-on class in KL and a livestream every month. Then {c}{A['renew']} a year from the second year, for the first {A['first']} members.",
                          f"全部课程、全部 AI 系统、每月 KL 线下实操课和每月直播。第二年起每年 {c}{A['renew']}，限前 {A['first']} 位会员。"), best=True)
                 + '</ul>')
    else:
        plans = ('<ul class="aib-plans">'
                 + plan(ACAD_NAME_M, A['m'], Z('/month', '/月'),
                        Z(f'Each paid month unlocks the next stage. Every course from month {n + 1}.', f'每成功付款 1 个月解锁下一阶段，第 {n + 1} 个月起全部开放。'))
                 + plan(ACAD_NAME_Y, A['ytotal'], Z('/year', '/年'), Z('Every course from day one, plus 12 months of Scan Buddy', '第一天就开放全部课程，再加 12 个月 Scan Buddy'), best=True)
                 + plan(MC_NAME, M['price'], t['c_unit'],
                        Z(f"{M['classes']} in-person classes of {M['hours']} hours each within one month, then {M['months']} months online and {M['months']} months of Scan Buddy",
                          f"1 个月内 {M['classes']} 堂线下课，每堂 {M['hours']} 小时，接着 {M['months']} 个月线上学习和 {M['months']} 个月 Scan Buddy"))
                 + '</ul>')
    live_msg = (Z("Hi, I'm in Singapore. I'd like to know more about the AI Academy monthly live class.", '你好，我在新加坡，想了解 AI 学院的每月直播课。') if sg
                else Z("Hi, I'd like to know more about the AI Academy monthly live class.", '你好，我想了解 AI 学院的每月直播课。'))
    live_t = Z('Monthly live class', '每月直播课')
    # (panel word, label for the dot, eyebrow, heading, paragraph, body, buttons); slide 1's heading is the page's H1
    slides = [
        ('AI', Z('AI Academy', 'AI 学院'), eyebrow, h1, lede, '', first_btns),
        ('7', Z('7 modules', '7 个单元'), esc(Z('What you will learn', '你会学到什么')), esc(Z('7 AI modules for your business', '7 个 AI 单元，为你的生意而学')),
         esc(Z('Each one ends with something you made yourself.', '每个单元都以你亲手做出的作品结束。')),
         f'<ol class="aib-mods">{mods}</ol>', row(cta(Z('See the 7 modules', '查看 7 个单元'), '#curriculum', True))),
        (c, Z('Price', '价钱'), esc(Z('Plan and price', '配套与价钱')), esc(Z('One year, everything included', '一年，全部都包')), '',
         plans, row(cta(Z('See the price', '看价钱'), '#ways', True))) if yo else
        (c, Z('Plans', '配套'), esc(Z('Plans and prices', '配套与价格')), esc(Z('Learn online or offline', '线上学，或线下学')), '',
         plans, row(cta(Z('Compare the plans', '比较配套'), '#ways', True))),
        (Z('LIVE', '直播'), live_t, esc(Z('Live every month', '每月直播')), esc(live_t),
         esc(Z('A hands-on class in KL and a livestream with Q&A every month, both included in AI Academy Yearly.', '每个月一堂 KL 线下实操课和一场直播问答，都包含在 AI 学院年付里。') if yo else
             Z(f"A live class with Q&A every month on AI Academy Monthly and Yearly. Masterclass students get a monthly livestream of their own during their {M['months']} months.",
               f"AI 学院月付和年付每个月都有一堂直播课与问答。大师班学员在 {M['months']} 个月内，每月还有一场专属直播。")),
         chips([Z('Monthly class in KL', '每月 KL 实操课'), Z('Monthly livestream', '每月直播'), ACAD_NAME_Y] if yo else [ACAD_NAME_M, ACAD_NAME_Y, Z('Masterclass livestream', '大师班专属直播')]),
         row(cta(Z('More about the live', '了解每月直播'), '#monthly-live', True), cta(Z('Ask on WhatsApp', 'WhatsApp 咨询'), wa(live_msg))) if live_section
         else row(cta(Z('Ask on WhatsApp', 'WhatsApp 咨询'), wa(live_msg), True))),
    ]
    count = len(slides)
    out = []
    for i, (key, label, eb, head_html, para, body, links) in enumerate(slides, 1):
        tag = 'h1' if i == 1 else 'h2'
        sub = f'<p class="aib-sub">{slogan}</p>' if i == 1 and slogan else ''
        para = f'<p class="aib-p">{para}</p>' if para else ''
        out.append(f'''<div class="aib-slide aib-s{i}{" is-active" if i == 1 else ""}" id="aib-{i}" role="group" aria-roledescription="slide" aria-label="{esc(Z(f"{i} of {count}", f"第 {i} 张，共 {count} 张"))}">
          <div class="aib-panel" aria-hidden="true"><span class="aib-num">0{i}</span><span class="aib-key">{esc(key)}</span></div>
          <div class="aib-copy"><p class="aib-eb">{eb}</p><{tag} class="aib-h">{head_html}</{tag}>{sub}{para}<div class="aib-body">{body}</div>{links}</div>
        </div>''')
    dots = ''.join(f'<button type="button" class="aib-dot" data-go="{i}" aria-label="{esc(Z(f"Show slide {i + 1}: " + s[1], f"显示第 {i + 1} 张：" + zh_of(s[1])))}"></button>'
                   for i, s in enumerate(slides))
    crumb = ' / '.join(f'<a href="{h}">{esc(x)}</a>' if h else esc(x) for x, h in crumbs)
    pause, play = Z('Pause auto-play', '暂停自动播放'), Z('Start auto-play', '开始自动播放')
    return f'''    <section class="page-hero aib-hero">
      <div class="crumbs rise">{crumb}</div>
      {top}
      <div class="aib rise" data-aib style="animation-delay:.05s">
        <div class="aib-track" tabindex="0" role="region" aria-roledescription="carousel" aria-label="{esc(Z('AI Academy highlights', 'AI 学院重点'))}" aria-live="polite">
        {"".join(out)}
        </div>
        <div class="aib-ctrls">
          <div class="aib-dots">{dots}</div>
          <span class="aib-count" aria-hidden="true"><b data-n>01</b> / 0{count}</span>
          <div class="aib-arrows">
            <button type="button" class="aib-ctl aib-pause" data-pause hidden aria-label="{esc(pause)}" data-l-pause="{esc(pause)}" data-l-play="{esc(play)}"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect class="i-pause" x="6" y="5" width="4" height="14" rx="1"/><rect class="i-pause" x="14" y="5" width="4" height="14" rx="1"/><path class="i-play" d="M8 5v14l11-7z"/></svg></button>
            <button type="button" class="aib-ctl" data-prev aria-label="{esc(Z('Previous slide', '上一张'))}">{AIB_CHEV.format('M15 5l-7 7 7 7')}</button>
            <button type="button" class="aib-ctl" data-next aria-label="{esc(Z('Next slide', '下一张'))}">{AIB_CHEV.format('M9 5l7 7-7 7')}</button>
          </div>
        </div>
      </div>
      {below}
    </section>'''


ai_body = f'''{ai_banner(MY, [("Home", "/"), ("AI Academy", "")], esc(Z('AI Course Malaysia:', '马来西亚 AI 课程：')) + ' <span class="accent">' + esc(Z('No Coding Needed', '零基础也能学')) + '</span>',
       esc(Z('Learn to use AI for marketing, not just video. Make videos, graphics and captions, build a website, run ads and automate follow-ups. Hands-on, for business owners and teams in Malaysia. No coding, no tech background.',
             '学会用 AI 做营销，不只是做视频：做视频、设计和文案，建网站，投广告，自动跟进顾客。全程动手实战，为马来西亚的老板和团队而设。不需要写程序，也不需要科技背景。')),
       esc(Z('AI Academy · AI classes', 'AI 学院 · AI 课程')), [(Z('See the price', '看价钱'), '#ways'), ('See what you learn', '#curriculum')],
       below=switch('ai'), slogan=esc(Z('Let AI do the work. You run the show.', '让 AI 做事，你来掌控全局。')), live_section=False)}

{ai_glance()}

{module_samples()}

{ai_curriculum()}

{ai_how()}

{ai_who()}

{guarantee('AI classes')}

{member_band()}

{faq_section(AI_FAQ, 'tile-raise')}

{cta('Not sure where to start?', Z('Tell us about your business on WhatsApp and we will point you to the right start.', '在 WhatsApp 告诉我们你的生意，我们会建议你从哪里开始。'), 'WhatsApp Us About the AI Classes', "Hi, I'd like to know more about the AI classes!", first=(Z('See the price', '看价钱'), '#ways'))}
<!--AI_GUIDES-->'''

# =================================================================== PORTFOLIO
pf_ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Portfolio — Top Creation Media',
         'description': 'Short-form videos, ad results dashboards and brand work by Top Creation Media.',
         'url': SITE + 'portfolio', 'publisher': PROVIDER}
pf_body = f'''{hero([("Home", "/"), ("Portfolio", "")], 'Work that <span class="accent">moves numbers.</span>',
       'Videos, ad results and brand work for clients across Malaysia, Singapore and beyond.', eyebrow='Portfolio')}

    <section class="tile tile-raise" style="padding-top:72px">
      <div class="wrap">
        <div class="seg-wrap" style="margin-bottom:40px"><div class="seg" id="filters" role="group" aria-label="Filter portfolio"></div></div>
        <div class="gallery" id="gallery" aria-live="polite"></div>
        <noscript><p class="lede" style="text-align:center;margin-top:24px">Please enable JavaScript to browse the portfolio, or <a class="accent" href="https://wa.me/{PHONE}">WhatsApp us</a> to see our work.</p></noscript>
      </div>
    </section>

    <section class="tile tile-dark">
      <div class="wrap">
        {head('Brands we have worked with', 'Clients')}
        {CLIENTS_HTML}
      </div>
    </section>

{cta('Want results like these?', 'Tell us your goal and we will build a customized plan.', 'WhatsApp Us for a Customized Package', "Hi, I'd like a customized package!")}

  <div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Portfolio viewer">
    <button class="lb-x" aria-label="Close"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 4l16 16M20 4 4 20"/></svg></button>
    <div class="lb-box" id="lb-box"></div>
  </div>'''


# =================================================================== TOOL PAGES
def steps(rows):
    return '<ol class="steps">' + ''.join(f'<li data-rv><b>{esc(t)}</b><span>{esc(d)}</span></li>' for t, d in rows) + '</ol>'


def tool_body(key, h1, lede, wa_msg, video_label, step_rows, feat_h2, feats, extra, faq, cta_h2, cta_lede, feat_icons=None):
    sw = tool_switch('scan' if key == 'scan-buddy' else 'aivideo')
    tag_txt = f'From RM{SB["m"]} a month' if key == 'scan-buddy' else 'Coming soon · Join the waitlist'
    tag = f'<div class="rise" style="margin-bottom:24px"><a class="tag" href="{"#plans" if key == "scan-buddy" else "#how"}">{tag_txt}</a></div>'
    return f'''{hero([("Home", "/"), ("AI Tools", "/ai-tools"), (h1.split(':')[0], "")], h1, lede,
       btns(('See plans', '#plans') if key == 'scan-buddy' else ('Join the waitlist', wa("Hi, I'd like to join the AI Video waitlist.")), ('How it works', '#how')), sw + video(key, video_label)).replace('<div class="crumbs', tag + '<div class="crumbs', 1)}

    <section class="tile tile-raise" id="how">
      <div class="wrap">
        {head('How it works', 'How it works')}
        {steps(step_rows)}
      </div>
    </section>

{extra}
{tool_extra(key)}
    <section class="tile tile-raise">
      <div class="wrap">
        {head(feat_h2, 'Features')}
        {cards(feats, 'grid g3', feat_icons)}
      </div>
    </section>

{faq_section(faq)}

{cta(cta_h2, cta_lede, 'Join on WhatsApp', wa_msg)}'''



def qr_svg(seed=7, n=25):
    # Decorative QR-style pattern (not scannable).
    rnd = __import__('random').Random(seed)
    cells = []
    def finder(x, y):
        return (f'<rect x="{x}" y="{y}" width="7" height="7" rx="1.6" fill="none" stroke="#14123B" stroke-width="1"/>'
                f'<rect x="{x+2}" y="{y+2}" width="3" height="3" rx=".8" fill="url(#qg)"/>')
    for yy in range(n):
        for xx in range(n):
            if (xx < 8 and yy < 8) or (xx > n - 9 and yy < 8) or (xx < 8 and yy > n - 9):
                continue
            if rnd.random() < .46:
                cells.append(f'<rect x="{xx}" y="{yy}" width=".92" height=".92" rx=".25"/>')
    return (f'<svg viewBox="-.5 -.5 {n+1} {n+1}" aria-hidden="true"><defs><linearGradient id="qg" x1="0" x2="1">'
            '<stop offset="0" stop-color="#A855F7"/><stop offset="1" stop-color="#3B8BFF"/></linearGradient></defs>'
            f'<g fill="#14123B">{"".join(cells)}</g>{finder(.5, .5)}{finder(n-7.5, .5)}{finder(.5, n-7.5)}</svg>')


def sb_mockup():
    links = [('Follow on Facebook', '#1877F2'), ('Follow on Instagram', '#E1306C'), ('Follow on TikTok', '#FFFFFF'),
             ('Follow on Xiaohongshu', '#FF2442'), ('Chat on WhatsApp', '#25D366'), ('Leave a Google review', '#F4B400')]
    btns = ''.join(f'<span class="ph-link"><i style="background:{c}"></i>{t}</span>' for t, c in links)
    return f'''    <section class="tile tile-dark">
      <div class="wrap">
        {head('See it in action', 'Preview')}
        <div class="mock" data-rv>
          <div class="mock-qr"><div class="qr-card">{qr_svg()}<b>Scan to follow us</b><small>Your shop name</small></div></div>
          <div class="mock-arrow" aria-hidden="true">{ARROW}</div>
          <div class="phone" aria-label="Example Scan Buddy page on a phone" role="img">
            <div class="ph-top"><span class="ph-avatar">TCM</span><b>Your shop name</b><small>Follow us everywhere</small></div>
            <div class="ph-links">{btns}</div>
            <div class="ph-stat"><b>1,248</b> scans this month</div>
          </div>
        </div>
      </div>
    </section>
'''


AV_SCENES = [('Showcase', 'linear-gradient(160deg,#F3E8FF,#C4B5FD)', 'This changed my mornings'),
             ('Lifestyle', 'linear-gradient(160deg,#FFE4D6,#FDBA8C)', 'POV: your new favourite'),
             ('UGC style', 'linear-gradient(160deg,#DBEAFE,#93C5FD)', 'Honest review, 7 days in')]


def av_clips():
    clips = ''.join(f'<div class="clip" style="background:{bg}"><span class="clip-tag">{t}</span><span class="clip-prod"></span><span class="clip-cap">{cap}</span></div>' for t, bg, cap in AV_SCENES)
    return f'<div class="clips" role="img" aria-label="Three example AI videos in vertical format">{clips}</div>'


def av_mockup():
    scenes = [('Showcase', 'linear-gradient(160deg,#F3E8FF,#C4B5FD)', 'This changed my mornings'),
              ('Lifestyle', 'linear-gradient(160deg,#FFE4D6,#FDBA8C)', 'POV: your new favourite'),
              ('UGC style', 'linear-gradient(160deg,#DBEAFE,#93C5FD)', 'Honest review, 7 days in')]
    clips = ''.join(f'''<div class="clip" style="background:{bg}"><span class="clip-tag">{t}</span><span class="clip-prod"></span><span class="clip-cap">{cap}</span></div>''' for t, bg, cap in scenes)
    return f'''    <section class="tile tile-dark">
      <div class="wrap">
        {head('One photo in. Videos out.', 'Preview')}
        <div class="mock" data-rv>
          <div class="mock-in"><div class="prod-card"><span class="clip-prod big"></span><b>product.jpg</b><small>Your product photo</small></div></div>
          <div class="mock-arrow" aria-hidden="true">{ARROW}</div>
          <div class="clips" role="img" aria-label="Three example AI videos in vertical format">{clips}</div>
        </div>
      </div>
    </section>
'''


# Free QR tool and the Scan Buddy industry pages: tools/blocks_seo.py (also gives /scan-buddy its "By industry" row)
exec(open(os.path.join(ROOT, 'tools', 'blocks_seo.py'), encoding='utf8').read())

# Scan Buddy page: tools/blocks_sb.py (SB_FAQ, sb_page)
SB_TITLE = Z('Google Review QR Code | Scan Buddy by Top Creation Media', 'Scan Buddy 好评二维码 | Google 好评、粉丝与会员 | TCM')
SB_DESC = Z('Google review QR code for shops in Malaysia. One Scan Buddy QR brings real Google, Xiaohongshu and Facebook reviews, followers and a stamp card. RM99/month.',
            'Scan Buddy：马来西亚店家的 Google 好评二维码。一个二维码带来 Google、小红书、Facebook 真实好评、粉丝和集章卡。每月 RM99。')
sb_body = sb_page()

AV_FAQ = [
    ('Do I need to film anything?', 'No. Start from a product photo. AI creates the scenes, motion, captions and music. Add your own footage if you have it.'),
    ('How is TCM AI Video different from a free AI video generator?', 'It is built for selling: ad-ready formats, hooks and captions in English, 中文 and Bahasa, and our team to help when a video needs polish.'),
    ('What kind of videos can I make?', 'Product showcases, new scenes, AI model try-ons, UGC-style clips and short ads, in 9:16, 1:1 and 16:9.'),
    ('What photos work best?', 'Clear, well-lit product photos on a plain background give the best results.'),
    (Z('When will AI Video be available?', 'AI Video 什么时候推出？'), Z('AI Video is coming soon. WhatsApp us to join the waitlist and we will tell you first.', 'AI Video 即将推出。WhatsApp 我们加入候补名单，我们会第一时间通知你。')),
]
av_body = tool_body(
    'ai-video', 'AI Video: <span class="accent">your product, made into ads.</span>',
    'Upload a product photo. AI turns it into ready-to-post marketing videos: model showcases, new backgrounds, UGC-style clips, captions and music. No filming, no editing.',
    "Hi, I'd like to get AI Video!", 'AI Video demo video',
    [('Upload your product', 'A clear product photo or your product link.'), ('Pick a style', 'Showcase, lifestyle scene, model try-on or UGC style.'),
     ('AI makes the video', 'Scenes, motion, captions and music, generated for you.'), ('Download & post', 'Ready for TikTok, Reels, Facebook and Xiaohongshu.')],
    'What you can make.',
    [('Product showcases', 'Clean, eye-catching product videos that show every angle.'),
     ('Background & scene change', 'Put your product in a kitchen, a café or a studio without a shoot.'),
     ('Model & outfit try-on', 'Show clothing and accessories on AI models, in different looks and poses.'),
     ('UGC-style clips', 'Natural, creator-style videos that feel native on TikTok and Reels.'),
     ('Captions that sell', 'Hook, body and call to action written for you, in English, 中文 or Bahasa.'),
     ('Every format', '9:16 for TikTok and Reels, 1:1 for feeds, 16:9 for YouTube and websites.')],
    av_mockup(), AV_FAQ, 'AI Video is coming soon.', 'Join the waitlist and be the first to make product ads in minutes.', ['video', 'layers', 'users', 'sparkles', 'pen', 'zap'])

# =================================================================== AI ACADEMY PLANS (the page is still /membership)
MEM_FAQ = [
    (Z('How do I log in after I pay?', '付款后怎么登入？'), Z('We send your Academy login and your access to the systems, normally within one working day.', '我们一般会在一个工作日内发出你的学院登入资料和系统使用资料。')),
    ('Will the trainer disappear after a few lessons?', 'No. We go live every month with the newest tools and tactics, answer your questions and guide you step by step until your marketing runs.'),
    (Z('Can I cancel anytime?', '可以随时取消吗？'), Z('Yes. You can cancel AI Academy Yearly at any time, with no cancellation fee, so that it does not renew. You keep access until the end of the year you paid for; after that, the systems stop and the courses are locked.', '可以。AI 学院年付随时可以取消，没有取消费用，之后就不会再续订。已付款的那一年结束前仍可使用，之后系统停用、课程锁上。')),
]
MEM_PAGE_FAQ = acad_faq() + MEM_FAQ   # the Malaysian page; Singapore builds its own list
mem_ld = {'@context': 'https://schema.org', '@graph': [acad_ld(), faq_ld(MEM_PAGE_FAQ)]}
MEM_INSIDE = [
    (Z('The courses', '课程'), Z('Every marketing platform and all 7 AI modules, in short episodes you can finish. Monthly members unlock them stage by stage. Yearly and Masterclass members get them all.', '每个营销平台和全部 7 个 AI 单元，都是看得完的短集数。月付会员一个阶段一个阶段解锁，年付和大师班学员可以看全部。'), '/ai-classes', 'photo', 'mem-library', 'Member browsing a library of video lessons on a monitor'),
    (Z('A live class every month', '每月一堂直播课'), Z('Every month we go live with the newest tools and tactics, and you ask your questions on the spot.', '每个月我们都会开直播，带来最新的工具和做法，你可以当场提问。'), '#plans', 'photo', 'mem-live', Z('Instructor running a live online class with students on screen', '导师正在进行线上直播课，屏幕上是学员')),
    (Z('Systems for your shop', '给店铺用的系统'), Z('Scan Buddy, Chat Buddy and Client Buddy (early access): while you are subscribed online, or for 3 months with the Masterclass.', 'Scan Buddy、Chat Buddy 和 Client Buddy（优先体验）：线上订阅期间都可以用，大师班则包含 3 个月。'), '/ai-tools', 'photo', 'mem-tools', 'Customer scanning a review QR code at a counter beside a laptop running an AI video tool'),
]
MEM_INSIDE_BOTH = list(MEM_INSIDE)   # an edition that sells Monthly and Yearly (Singapore)
_c, _l, _s = MEM_INSIDE
MEM_INSIDE = [   # Malaysia: yearly only
    (_c[0], Z('Every marketing platform and all 7 AI modules, in short episodes you can finish. Everything is open from day one, and new courses are included.', '每个营销平台和全部 7 个 AI 单元，都是看得完的短集数。第一天就开放全部，新课程也包含在内。'), *_c[2:]),
    (Z('A hands-on class and a livestream every month', '每个月有线下实操，也有直播'), Z('Come to a hands-on class in Kuala Lumpur and do the work with us, then join the livestream for new tools and your questions.', '来吉隆坡线下实操，跟我们一起动手做；再加一场直播，学新的工具、问你的问题。'), *_l[2:]),
    (_s[0], Z('Scan Buddy for 12 months. Chat Buddy and Client Buddy are included once they open.', '包含 12 个月 Scan Buddy。Chat Buddy 和 Client Buddy 开放后也包含在内。'), *_s[2:]),
]
MEM_PROMISES = [
    (Z('Not a screen recording', '不是录屏课'), Z('Every lesson is filmed like a show, with several camera angles, on-screen animation and clear steps. You stay awake, and you finish it.', '每一课都像节目一样拍摄：多个机位、画面动画、步骤清楚。你不会看到睡着，而且看得完。')),
    (Z('A live class every month', '每月一堂直播课'), Z('Every month we go live with the newest tools and tactics, and you ask your questions on the spot. You always learn the latest version.', '每个月我们都会开直播，带来最新的工具和做法，你可以当场提问。你学到的永远是最新版本。')),
    (Z('Help when you get stuck', '卡住时有人帮你'), Z('Ask your questions in the monthly live class, or choose the Masterclass to learn in person with a trainer. No paying for a few lessons and watching the trainer disappear.', '在每月直播课里提问，或选择大师班，到现场和导师面对面学。不会付了钱、上几堂课，导师就不见了。')),
    (Z('Marketing on autopilot', '营销自动化'), Z('Our goal is your marketing running with AI: content, replies and follow-ups set up and working for you.', '我们的目标是让你的营销用 AI 跑起来：内容、回复和跟进都设置好，替你工作。')),
]
MEM_PROMISES_BOTH = list(MEM_PROMISES)   # Singapore still has the Masterclass
MEM_PROMISES[2] = (MEM_PROMISES[2][0], Z('Ask in the monthly livestream, or book the next hands-on class in Kuala Lumpur and do it with us there.', '在每月直播里提问，或订下一场吉隆坡线下实操，到现场和我们一起做。'))
# Sections shared by the Malaysian plans page and the Singapore one (tools/blocks_sg.py)
def mem_inside(rows=None):
    return f'''    <section class="tile tile-raise mem" id="inside">
      <div class="wrap">
        {head('What you get', esc(Z('Inside the AI Academy', 'AI 学院里有什么')))}
        {svc_cards(rows or MEM_INSIDE, 'svc-grid g3 mem-cards')}
      </div>
    </section>'''


def mem_why(rows=None):
    mem_promises = ''.join(f'<li data-rv><b>{i:02d}</b><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(rows or MEM_PROMISES, 1))
    return f'''    <section class="tile tile-dark mem" id="why">
      <div class="wrap">
        {head(esc(Z('We do not teach and', '我们不会教完就')) + ' <span class="accent">' + esc(Z('disappear.', '消失。')) + '</span>', esc(Z('Why members stay', '会员为什么留下来')), esc(Z('You get the newest lessons, a live class every month and someone checking that you actually get it done.', '你会得到最新的课程、每月一堂直播课，还有人盯着你真的把事情做出来。')))}
        <div class="why-split">
          <figure class="banner" data-rv><img src="/assets/img/mem-live.webp" alt="{esc(Z('Instructor running a live online class with students on screen', '导师正在进行线上直播课，屏幕上是学员'))}" width="1360" height="768" loading="lazy"></figure>
          <ol class="promises">{mem_promises}</ol>
        </div>
      </div>
    </section>'''


def acad_plans_section(rg=None):
    """The plans section of the plans page: the three cards, the comparison and how to join."""
    rg = rg or MY
    S = rg.sb
    h2 = YEAR_H if rg is MY else esc(Z('Choose your plan,', '选择你的配套，')) + ' <span class="accent">' + esc(Z('in Singapore dollars.', '以新加坡元计算。')) + '</span>'
    return f'''    <section class="tile tile-raise mem" id="plans">
      <div class="wrap">
        {head(h2, 'Pricing', esc(learn_lede(rg)))}
        {acad_cards(rg)}
        {plans_terms(rg, privacy=True, keys=acad_keys(rg))}
        {'' if rg.acad.get('renew') else f'<div id="compare">{compare_table(rg)}</div>'}
        {acad_join(rg)}
        <div class="offer" data-rv>
          <div><b>{esc(Z('Only need Scan Buddy?', '只需要 Scan Buddy？'))}</b><span>{esc(Z(rg.cur + str(S['m']) + ' a month, or ' + rg.cur + S['yf'] + ' a year.', '每月 ' + rg.cur + str(S['m']) + '，或每年 ' + rg.cur + S['yf'] + '。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="{rg.pre}/scan-buddy#plans">{esc(Z('See Scan Buddy plans', '查看 Scan Buddy 配套'))}</a>
        </div>
      </div>
    </section>'''


def acad_hero_lede(rg=None):
    rg = rg or MY
    A, M, c = rg.acad, rg.mc, rg.cur
    if A.get('renew'):   # Malaysia: yearly only
        return Z(f"One yearly plan: {c}{A['ytotal']} for the first year, then {c}{A['renew']} a year. Online courses, monthly hands-on classes in Kuala Lumpur, and every system are included.", f"一个年付配套：第一年 {c}{A['ytotal']}，第二年起每年 {c}{A['renew']}。线上课程、每月开班的吉隆坡线下实操和全部系统都包含。")
    return Z(f"Learn online or offline. Online: Monthly {c}{A['m']} a month or Yearly {c}{A['ytotal']} a year, with Scan Buddy, Chat Buddy and Client Buddy. Offline: the Masterclass, {c}{M['price']}, two classes in person, then 3 months online.",
             f"可以线上学，也可以线下学。线上：月付每月 {c}{A['m']} 或年付每年 {c}{A['ytotal']}，包含 Scan Buddy、Chat Buddy 和 Client Buddy。线下：大师班 {c}{M['price']}，两堂线下课，接着 3 个月线上学习。")


ACAD_SLOGAN = Z('Learn AI your way.', '用你喜欢的方式学 AI。')


def acad_h1(rg=None):
    """Keyword-led h1 of the plans page; the slogan (ACAD_SLOGAN) sits under it."""
    first = Z('AI Academy Malaysia:', '马来西亚 AI 课程配套：') if (rg or MY) is MY else Z('AI Academy Singapore:', '新加坡 AI 课程配套：')
    if (rg or MY) is MY:
        return esc(first) + ' <span class="accent">' + esc(Z('Online and In Person', '线上加线下')) + '</span>'
    return esc(first) + ' <span class="accent">' + esc(Z('Online or Offline', '线上或线下')) + '</span>'
mem_body = f'''    <section class="hero">
      <div class="hero-grid">
        <div>
          <div class="crumbs rise" style="margin-bottom:14px"><a href="/">Home</a> / <a href="/ai-classes">AI Academy</a> / Academy Plans</div>
          <div class="eyebrow rise">{esc(Z('TCM AI Academy', 'TCM AI 学院'))}</div>
          <h1 class="h1 rise mem-h1" style="animation-delay:.05s">{acad_h1()}</h1>
          <p class="h1-sub rise" style="animation-delay:.1s">{esc(ACAD_SLOGAN)}</p>
          <p class="lede rise" style="animation-delay:.15s">{esc(acad_hero_lede())}</p>
          <div class="btn-row rise" style="animation-delay:.3s">
            <a class="btn btn-primary" href="#plans">See plans {ARROW}</a>
            <a class="btn btn-ghost" href="#inside">What is inside</a>
          </div>
        </div>
        <div class="rise" style="animation-delay:.2s">{banner('mem-class', Z('Marketing trainer teaching a full class of students how to use AI', '营销导师在教一整班学员使用 AI')).replace(' data-rv', '')}</div>
      </div>
      <div style="height:88px"></div>
    </section>

{acad_plans_section()}

{mem_inside()}

{mem_why()}

{guarantee('lessons')}

{faq_section(MEM_PAGE_FAQ, 'tile-raise')}

{cta(esc(Z('Start this month.', '这个月就开始。')), esc(Z('Not sure if it fits your business? Ask us on WhatsApp.', '不确定适不适合你的生意？WhatsApp 问我们。')), Z('Ask us on WhatsApp', 'WhatsApp 我们'), MY.msg['acad_y'])}'''

# =================================================================== AI TOOLS HUB
TOOLS_FAQ = [
    ('What AI tools does TCM offer?', Z('Scan Buddy is live: one QR code that turns walk-in customers into reviews and posts on Google, Xiaohongshu, Facebook and Dianping, followers on Facebook, Instagram, TikTok and Xiaohongshu, and members of your digital stamp card, with no app to download. Chat Buddy (WhatsApp auto-reply for beauty salons, clinics and other appointment businesses) and Client Buddy (one customer list with tags, notes and follow-up reminders) are not launched yet: you can ask for an early-access slot.', 'Scan Buddy 已上线：一个二维码，把进店顾客变成 Google、小红书、Facebook 和大众点评上的好评与笔记，Facebook、Instagram、TikTok 和小红书上的粉丝，以及你电子集章卡的会员，不用下载 App。Chat Buddy（给美容院、诊所和其他预约制生意的 WhatsApp 自动回复）和 Client Buddy（一份客户名单，有标签、备注和跟进提醒）还没有正式推出，现在可以登记优先体验名额。')),
    (Z('Do I need technical skills to use them?', '需要懂技术吗？'), Z('No. If you can use WhatsApp, you can use them. For Scan Buddy you add your links; for Chat Buddy you give us your FAQ and photos, and you use your own Twilio and Meta accounts (you pay the message fees directly).', '不需要。会用 WhatsApp 就会用。Scan Buddy 只要填上你的链接；Chat Buddy 只要把你的常见问题和照片交给我们，并使用你自己的 Twilio 与 Meta 账户（讯息费用由你直接支付）。')),
    ('How much do the AI tools cost?', Z(f"Scan Buddy is RM{SB['m']} a month, RM{SB['hf']} every 6 months, or RM{SB['yf']} a year. AI Academy Yearly ({acad_price(MY)}) also includes Scan Buddy for 12 months. Chat Buddy and Client Buddy are not open yet and have no price; AI Academy Yearly includes them once they open.", f"Scan Buddy 每月 RM{SB['m']}，每 6 个月 RM{SB['hf']}，或每年 RM{SB['yf']}。AI 学院年付（{acad_price(MY, True)}）也包含 12 个月 Scan Buddy。Chat Buddy 和 Client Buddy 还没有开放，也还没有定价；开放后 AI 学院年付也包含在内。")),
    (Z('Which tool should I start with?', '应该先用哪个工具？'), Z('Start with Scan Buddy if you have a shop, a booth or packaging. If your customers book and ask questions on WhatsApp, ask us for a Chat Buddy early-access slot.', '有店面、摊位或产品包装，就先用 Scan Buddy。如果你的顾客通过 WhatsApp 询问和预约，可以向我们登记 Chat Buddy 优先体验名额。')),
    (Z('Will you add more tools?', '以后还会有更多工具吗？'), Z('Yes. We keep building tools for shops and marketers, and we announce each one here when it is ready.', '会。我们会继续为商家和营销人员开发工具，每一个工具准备好后都会在这里公布。')),
]
tools_ld = {'@context': 'https://schema.org', '@graph': [faq_ld(TOOLS_FAQ)]}
# Chat Buddy: not launched yet, so only an early-access sign-up on WhatsApp. No price, no results, no launch date.
CB_ASK = Z("Hi, I'd like an early-access slot for Chat Buddy (WhatsApp auto-reply and customer CRM).", '你好，我想登记 Chat Buddy（WhatsApp 自动回复 + 客户管理）的优先体验名额。')


def chat_buddy_art():
    """Drawn WhatsApp chat and customer card (HTML, no image): an illustration of what Chat Buddy does."""
    t = {k: esc(v) for k, v in dict(
        q=Z('Hi, what facials do you have?', '你好，你们有什么脸部护理？'),
        a=Z('Hi! Here are our 3 facials, with photos. Which one would you like to know more about?', '你好！这是我们的 3 款脸部护理和照片，你想了解哪一款？'),
        ai=Z('AI reply from your FAQ', '根据你的 FAQ 自动回复'),
        name=Z('New customer', '新顾客'), t1=Z('Facial', '脸部护理'), t2=Z('Asked on WhatsApp', 'WhatsApp 询问'),
        rem=Z('Reminder: follow up on Thursday', '提醒：星期四跟进'),
        alt=Z('Illustration: Chat Buddy answers a WhatsApp question with the shop’s own photos, then adds the customer to a list with tags and a follow-up reminder',
              '示意图：Chat Buddy 用店家自己的照片回答 WhatsApp 询问，再把顾客加入名单，加上标签和跟进提醒')).items()}
    return f'''<div class="aix-art aix-art-cb" role="img" aria-label="{t['alt']}">
              <div class="cbx" aria-hidden="true">
                <p class="cbx-msg cbx-in">{t['q']}</p>
                <div class="cbx-msg cbx-out"><span class="cbx-ai">{t['ai']}</span>{t['a']}<span class="cbx-pics"><i></i><i></i><i></i></span></div>
                <div class="cbx-card"><b>{t['name']}</b><span class="cbx-tags"><em>{t['t1']}</em><em>{t['t2']}</em></span><span class="cbx-rem">{t['rem']}</span></div>
              </div>
            </div>'''


CL_ASK = Z("Hi, I'd like an early-access slot for Client Buddy (customer list and follow-up reminders).", '你好，我想登记 Client Buddy（客户名单与跟进提醒）的优先体验名额。')


def client_buddy_art():
    """Drawn customer list (HTML, no image): an illustration of what Client Buddy does."""
    t = {k: esc(v) for k, v in dict(
        h=Z('Customers', '客户'), a=Z('Member · Scan Buddy', '会员 · Scan Buddy'), b=Z('Asked on WhatsApp', 'WhatsApp 询问'),
        n1=Z('Regular customer', '老顾客'), n2=Z('New customer', '新顾客'),
        rem=Z('Reminder: follow up on Thursday', '提醒：星期四跟进'),
        alt=Z('Illustration: Client Buddy keeps Scan Buddy members and Chat Buddy customers in one list with tags, notes and a follow-up reminder',
              '示意图：Client Buddy 把 Scan Buddy 会员和 Chat Buddy 顾客放在同一份名单，加上标签、备注和跟进提醒')).items()}
    return f'''<div class="aix-art aix-art-cb" role="img" aria-label="{t['alt']}">
              <div class="cbx" aria-hidden="true">
                <p class="cbx-ai">{t['h']}</p>
                <div class="cbx-card"><b>{t['n1']}</b><span class="cbx-tags"><em>{t['a']}</em></span></div>
                <div class="cbx-card"><b>{t['n2']}</b><span class="cbx-tags"><em>{t['b']}</em></span><span class="cbx-rem">{t['rem']}</span></div>
              </div>
            </div>'''


def tools_hub_body():
    """/ai-tools: Scan Buddy (live) and Chat Buddy (early access), in the same visual language as the Scan Buddy page (sbx-* hero, cards and mock-ups)."""
    chips = ''.join(f'<li>{esc(t)}</li>' for t in (
        Z('No coding', '不用写程序'), Z('No app to download', '不用下载 App'),
        Z('Scan Buddy is live', 'Scan Buddy 已上线'), Z('Chat Buddy and Client Buddy early access', 'Chat Buddy 与 Client Buddy 优先体验')))
    sb_ticks = ticks(['Reviews on Google, Xiaohongshu, Facebook, Dianping', 'Followers on Instagram, TikTok, Facebook, Xiaohongshu', 'AI drafts the review from their answers', Z('Membership stamp card, no app to download', '会员集章卡，不用下载 App')])
    cb_ticks = ticks([Z('AI answers customers’ WhatsApp questions with your own FAQ and photos', 'AI 用你店里自己的常见问题和照片，回答顾客的 WhatsApp 询问'),
                      Z('Follow-up messages after an enquiry or a visit', '询问或到店之后的跟进讯息'),
                      Z('A simple customer list with tags and notes', '简单的客户名单：标签、备注'),
                      Z('Follow-up reminders, so no customer is forgotten', '跟进提醒，不漏掉任何一位顾客')])
    cl_ticks = ticks([Z('Scan Buddy members and Chat Buddy customers in one list', 'Scan Buddy 会员和 Chat Buddy 顾客整理成一份名单'),
                      Z('Tags and notes for every customer', '每位顾客都有标签和备注'),
                      Z('Follow-up reminders, so no customer is forgotten', '跟进提醒，不漏掉任何一位顾客')])
    poster = ''.join(f'<img class="l-{L}" src="/assets/sb/sb-poster-{L}.webp" alt="{esc(Z("The Scan Buddy QR poster customers scan", "顾客扫描的 Scan Buddy 二维码海报"))}" width="560" height="792" loading="lazy" decoding="async">' for L in ('en', 'zh'))
    cards = ''.join(f'<article class="sbr-res" data-rv>{_mini(k)}<h3>{esc(t)}</h3></article>' for k, t, _ in RESULTS)
    return f"""    <section class="sbx-hero aix-hero">
      {arches('arches-side')}
      <div class="wrap sbx-hero-grid">
        <div class="sbx-hero-copy">
          <div class="crumbs rise"><a href="/">Home</a> / AI Tools</div>
          <div class="eyebrow rise">AI Tools</div>
          <h1 class="h1 rise" style="animation-delay:.05s">AI tools that <span class="accent">sell for you.</span></h1>
          <p class="lede rise" style="animation-delay:.15s">Built by TCM for real shops and brands. No coding, no setup headaches.</p>
          <div class="btn-row rise" style="animation-delay:.3s">
            <a class="btn btn-primary btn-lg" href="/scan-buddy">{esc(Z('Scan Buddy review QR for shops', 'Scan Buddy 店家好评二维码'))}</a>
            <a class="btn btn-ghost btn-lg" href="#tools">See the tools</a>
          </div>
          <ul class="sbx-chips rise" style="animation-delay:.38s">{chips}</ul>
        </div>
        <div class="sbx-hero-visual rise" style="animation-delay:.2s">
          {_photo('scan', Z('A customer scans the Scan Buddy QR stand at a café counter', '顾客在咖啡店柜台扫描 Scan Buddy 二维码立牌'), cls='sbx-hero-photo')}
          {_phone(_shot('draft', Z('An AI-written review draft with the one-tap copy button', 'AI 写好的评价草稿和一键复制按钮'), eager=True), 'sbx-hero-phone')}
          <div class="sbx-float" aria-hidden="true"><b>{esc(Z('Review draft ready', '评价草稿已写好'))}</b><span>{esc(Z('From the customer’s own answers', '来自顾客自己的回答'))}</span></div>
        </div>
      </div>
    </section>

    <section class="tile tile-raise" id="tools">
      <div class="wrap">
        {head(esc(Z('Three tools for your shop', '三个给店家的工具')), 'The tools')}
        <div class="aix-tools">
          <article class="aix-tool aix-tool-live" data-rv>
            <div class="aix-art aix-art-sb">
              <div class="aix-poster">{poster}</div>
              {_phone(_shot('platform', Z('Choosing a platform on the Scan Buddy page', '在 Scan Buddy 页面选择平台')), 'sbx-phone-sm')}
            </div>
            <div class="aix-body">
              <div class="aix-top"><span class="way-k">Offline to online</span><span class="aix-status aix-status-live">{esc(Z('Live now', '已上线'))}</span></div>
              <h3 class="way-t aix-t">Scan Buddy</h3>
              <p class="way-d aix-d">{esc(Z('One QR code that turns walk-in customers into reviews, followers and members.', '一个二维码，把进店顾客变成好评、粉丝和会员。'))}</p>
              {sb_ticks}
              <p class="aix-price"><strong>RM{SB['m']}<span>{esc(Z('/month', '/月'))}</span></strong><span>{esc(Z('or RM' + SB['yf'] + ' a year', '或每年 RM' + SB['yf']))}</span></p>
              <div class="aix-cta">
                <a class="btn btn-primary" href="/scan-buddy">Explore Scan Buddy</a>
                <a class="aix-link" href="/scan-buddy#plans">See plans {ARROW}</a>
              </div>
            </div>
          </article>
          <article class="aix-tool aix-tool-early" id="chat-buddy" data-rv>
            {chat_buddy_art()}
            <div class="aix-body">
              <div class="aix-top"><span class="way-k">{esc(Z('WhatsApp auto-reply', 'WhatsApp 自动回复'))}</span><span class="aix-status aix-status-early">{esc(Z('Early access', '优先体验'))}</span></div>
              <h3 class="way-t aix-t">Chat Buddy</h3>
              <p class="way-d aix-d">{esc(Z('WhatsApp auto-reply and customer CRM for beauty salons, clinics and other appointment businesses.', '给美容院、诊所和其他预约制生意的 WhatsApp 自动回复 + 客户管理。'))}</p>
              {cb_ticks}
              <p class="aix-price aix-price-note aix-early-note"><span>{esc(Z('Not launched yet. Ask for an early-access slot and we will contact you on WhatsApp.', '还没有正式推出。登记优先体验名额，我们会通过 WhatsApp 联系你。'))}</span><small>{esc(Z('WhatsApp message fees from Twilio and Meta are paid by the shop, straight to its own accounts.', 'Twilio 和 Meta 的 WhatsApp 讯息费用，由店家直接付到自己的账户。'))}</small></p>
              <div class="aix-cta">
                <a class="btn btn-primary" href="{wa(CB_ASK)}" onclick="{CONV}" target="_blank" rel="noopener">{esc(Z('Ask for an early-access slot', '登记优先体验名额'))}</a>
              </div>
            </div>
          </article>
          <article class="aix-tool aix-tool-early" id="client-buddy" data-rv>
            {client_buddy_art()}
            <div class="aix-body">
              <div class="aix-top"><span class="way-k">{esc(Z('Customer list + follow-ups', '客户名单 + 跟进'))}</span><span class="aix-status aix-status-early">{esc(Z('Early access', '优先体验'))}</span></div>
              <h3 class="way-t aix-t">Client Buddy</h3>
              <p class="way-d aix-d">{esc(Z('One customer list for your shop: your Scan Buddy members and your Chat Buddy customers, in one place.', '店里的一份客户名单：Scan Buddy 会员和 Chat Buddy 顾客，都在同一个地方。'))}</p>
              {cl_ticks}
              <p class="aix-price aix-price-note aix-early-note"><span>{esc(Z('Not launched yet. Ask for an early-access slot and we will contact you on WhatsApp.', '还没有正式推出。登记优先体验名额，我们会通过 WhatsApp 联系你。'))}</span></p>
              <div class="aix-cta">
                <a class="btn btn-primary" href="{wa(CL_ASK)}" onclick="{CONV}" target="_blank" rel="noopener">{esc(Z('Ask for an early-access slot', '登记优先体验名额'))}</a>
              </div>
            </div>
          </article>
        </div>
        <div class="offer" data-rv style="max-width:none;margin-top:20px">
          <div><b>{esc(Z('AI Academy Yearly includes every system.', 'AI 学院年付包含全部系统。'))}</b><span>{esc(Z('Scan Buddy for 12 months now. Chat Buddy and Client Buddy once they open.', '现在就有 12 个月 Scan Buddy，Chat Buddy 和 Client Buddy 开放后也包含在内。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="/membership">See plans</a>
        </div>
      </div>
    </section>

    <section class="tile tile-dark" id="results">
      <div class="wrap">
        {head(esc(Z('What Scan Buddy does for your shop', 'Scan Buddy 能为你的店带来什么')), esc(Z('Why shops use it', '为什么要用')))}
        <div class="sbr-grid aix-results">{cards}</div>
        <p class="sbr-illu-note">{esc(Z('Cards above are illustrations, not real client data.', '以上卡片为示意图，并非真实客户数据。'))}</p>
        <div class="btn-row" data-rv style="margin-top:32px"><a class="btn btn-primary" href="/scan-buddy">Explore Scan Buddy</a></div>
      </div>
    </section>

{faq_section(TOOLS_FAQ, 'tile-raise')}

{cta('Put AI to work in your business.', 'WhatsApp us and we will set up your tools.', 'Join on WhatsApp', "Hi, I'd like to use the TCM AI tools!")}"""


tools_body = tools_hub_body()

tool_ld = lambda faq: {'@context': 'https://schema.org', '@graph': [faq_ld(faq)]}

# =================================================================== SINGAPORE EDITION
exec(open(os.path.join(ROOT, 'tools', 'blocks_sg.py'), encoding='utf8').read())
exec(open(os.path.join(ROOT, 'tools', 'blocks_reseller.py'), encoding='utf8').read())
# Next in-person class (Malaysia). Change the values here only: the dates section and the plan texts read them.
# 2026-12-24: 16 or 17 Jan 2027 (owner 12-25: one class day each, students pick one or come to both), 11am to 4pm, Kuala Lumpur (owner 12-25: was 12pm to 3pm; the live plan; the owner may still change the length of the class).
AI_CLASS = dict(dates='Saturday 16 or Sunday 17 January 2027 (pick one day, or come to both)', dates_zh='2027 年 1 月 16 日（周六）或 17 日（周日），选一天，两天都来也可以',
                time='11am to 4pm each day', time_zh='每天上午 11 点到下午 4 点', place='Kuala Lumpur', place_zh='吉隆坡')
exec(open(os.path.join(ROOT, 'tools', 'blocks_kl.py'), encoding='utf8').read())

# =================================================================== WRITE
# ---------------------------------------------------------------- Insights (articles)
import insights as INS
import datetime as _dt

INS_LBL = INS.LABELS
def _adate(a):
    return a.get('date', INS.DATE)


def _date_txt(iso):
    d = _dt.date.fromisoformat(iso)
    return INS.T(d.strftime('%-d %b %Y'), f'{d.year} 年 {d.month} 月 {d.day} 日')


for _a in INS.ARTICLES:
    _date_txt(_adate(_a))   # register the Chinese date strings


def _plain(a):
    """All English text of an article, for the reading time."""
    out = [a['h1'], a['lede']]
    for b in a['blocks']:
        for x in b[1:]:
            if isinstance(x, str) and not x.startswith('/'):
                out.append(x)
            elif isinstance(x, list):
                for y in x:
                    out.extend(y if isinstance(y, tuple) else [y])
    return ' '.join(s for s in out if isinstance(s, str))


def _mins(a):
    return max(3, round(len(_plain(a).split()) / 200))


def _block(b):
    k = b[0]
    if k == 'tldr':
        return f'<div class="post-tldr" data-rv><b>{esc(b[1])}</b><p>{esc(b[2])}</p></div>'
    if k == 'h2':
        return f'<h2 class="post-h2">{esc(b[1])}</h2>'
    if k == 'p':
        return f'<p>{esc(b[1])}</p>'
    if k == 'tip':
        return f'<aside class="post-tip"><p>{esc(b[1])}</p></aside>'
    if k == 'see':   # ('see', lead-in, internal href, link text): a related guide
        return f'<aside class="post-tip post-see"><p><b>{esc(b[1])}</b> <a href="{b[2]}">{esc(b[3])} {ARROW}</a></p></aside>'
    if k == 'prompt':
        return f'<div class="post-prompt"><span>{esc(INS_LBL["prompt"])}</span><p>{esc(b[1])}</p></div>'
    if k in ('ul', 'ol'):
        items = ''.join(f'<li><b>{esc(lead)}</b> {esc(text)}</li>' for lead, text in b[1])
        return f'<{k} class="post-list">{items}</{k}>'
    if k == 'table':
        cols, rows = b[1], b[2]
        th = '<th></th>' + ''.join(f'<th scope="col">{esc(c)}</th>' for c in cols)
        # data-l-c: the column name, shown above each cell when the table stacks into cards on phones
        tr = ''.join(f'<tr><th scope="row">{esc(r)}</th>' + ''.join(f'<td data-l-c="{esc(cols[i])}">{esc(c)}</td>' for i, c in enumerate(cells)) + '</tr>' for r, cells in rows)
        return f'<div class="post-table"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
    raise ValueError(k)


def _card(a):
    tags = ''.join(f'<span>{esc(t)}</span>' for t in a['tags'])
    return f'''<a class="post-card" href="/insights/{a['slug']}" data-rv>
          <div class="post-tags">{tags}</div>
          <h3 class="h3">{esc(a['short'])}</h3>
          <p>{esc(a['card'])}</p>
          <span class="post-more">{esc(INS_LBL['readmore'])} {ARROW}</span>
        </a>'''


def h1_accent(key):
    first, second = INS.H1_PARTS[key]
    return f'{esc(first)} <span class="accent">{esc(second)}</span>'


# ---------------------------------------------------------------- product boxes inside articles
# Each article about reviews, QR codes or loyalty leads to Scan Buddy; each AI article to the AI course and its plans.
# The box appears twice: once in the middle of the article (before the middle h2) and as the closing box, both with
# the gold outline. Prices come from the price dicts, so a box never drifts from the product page.
_SB_FROM = Z('From RM' + str(SB['m']) + ' a month.', '每月 RM' + str(SB['m']) + ' 起。')
POST_CTA = {
    'scan': ('Scan Buddy',
             Z('Put this to work with one QR code', '用一个二维码把这些做起来'),
             Z('Scan Buddy is a Google review QR code for Malaysian shops. Customers tap answers to 5 quick questions, AI drafts a review in their own words, and the same scan lets them follow you and join your digital stamp card.',
               'Scan Buddy 是马来西亚店家的 Google 好评二维码。顾客点选 5 道简单问题的答案，AI 用他自己的话写好评价草稿，同一次扫码还能关注你并加入电子集章卡。') ,
             _SB_FROM,
             [('/scan-buddy', Z('Google review QR code for shops', '店家的 Google 好评二维码')),
              ('/tools/google-review-qr', Z('Free Google review QR code generator', '免费 Google 评价二维码生成器'))]),
    'ai': (Z('TCM AI Academy', 'TCM AI 学院'),
           Z('Learn this hands-on in our AI course in Malaysia', '在我们的马来西亚 AI 课程里动手学会'),
           Z('Seven hands-on modules with no coding: ChatGPT, Claude and Gemini, AI video, graphics, captions, websites and automation, practised on your own business.',
             '7 个实战单元，不用写程序：ChatGPT、Claude 和 Gemini，AI 视频、设计、文案、网站和自动化，全部用你自己的生意来练习。'),
           Z(f"AI Academy Yearly: RM{ACAD['ytotal']} for the first year, about RM{ACAD['per']} a month, paid yearly.", f"AI 学院年付：第一年 RM{ACAD['ytotal']}，平均每月约 RM{ACAD['per']}，一次付一年。"),
           [('/ai-classes', Z('See the AI course in Malaysia', '查看马来西亚 AI 课程')),
            ('/membership', Z('AI Academy plans and prices', 'AI 学院配套与价格'))]),
    'ai-sg': (Z('TCM AI Academy', 'TCM AI 学院'),
              Z('Learn this hands-on in our AI course for Singapore', '在我们给新加坡学员的 AI 课程里动手学会'),
              Z('Seven hands-on modules with no coding: ChatGPT, Claude and Gemini, AI video, graphics, captions, websites and automation, practised on your own business.',
                '7 个实战单元，不用写程序：ChatGPT、Claude 和 Gemini，AI 视频、设计、文案、网站和自动化，全部用你自己的生意来练习。'),
              Z('Priced in Singapore dollars.', '以新加坡元计价。'),
              [('/sg/ai-classes', Z('See the AI course for Singapore', '查看新加坡 AI 课程')),
               ('/sg/membership', Z('AI Academy plans in S$', 'AI 学院新币配套'))]),
    'mkt': (Z('TCM AI Academy', 'TCM AI 学院'),
            Z('Use AI for your marketing', '用 AI 做营销'),
            Z('Meta ads, content, SEO and AEO, WhatsApp marketing and customer follow-up: AI can help with all of it, and the AI Academy shows you how.',
              'Meta 广告、内容、SEO 与 AEO、WhatsApp 营销和顾客跟进：AI 都能帮你做，AI 学院教你怎么用。'),
            Z(f"AI Academy Yearly: RM{ACAD['ytotal']} for the first year, about RM{ACAD['per']} a month, paid yearly.", f"AI 学院年付：第一年 RM{ACAD['ytotal']}，平均每月约 RM{ACAD['per']}，一次付一年。"),
            [('/ai-classes#curriculum', Z('See the AI Academy', '了解 AI 学院')),
             ('/membership', Z('AI Academy plans and prices', 'AI 学院配套与价格'))]),
}
ARTICLE_CTA = {
    'xiaohongshu-marketing-malaysia': 'mkt', 'ai-marketing-small-business-malaysia': 'ai',
    'whatsapp-chatbot-malaysia': 'ai', 'ai-automation-small-business-malaysia': 'ai',
    'what-is-n8n': 'ai', 'what-is-an-ai-agent': 'ai',
    'google-business-profile-malaysia': 'scan', 'canva-ai-for-business': 'ai',
    'get-more-google-reviews-malaysia': 'scan', 'google-review-qr-code': 'scan', 'digital-stamp-card-malaysia': 'scan',
    'what-is-notebooklm': 'ai', 'what-is-perplexity-ai': 'ai', 'what-is-heygen': 'ai', 'what-is-claude-ai': 'ai', 'chatgpt-vs-gemini-vs-claude': 'ai',
    'kling-ai-veo-3-product-video': 'ai', 'marketing-cost-malaysia': 'ai', 'ai-course-singapore': 'ai-sg',
    'meta-ads-manager-guide': 'mkt', 'facebook-ads-vs-google-ads-malaysia': 'mkt',
}


def post_offer(key):
    """The gold product box in the middle of an article."""
    k, h, p, price, links = POST_CTA[key]
    (h1, l1), rest = links[0], links[1:]
    more = ''.join(f'<a class="post-offer-l" href="{u}">{esc(l)} {ARROW}</a>' for u, l in rest)
    return f'''<aside class="post-offer" data-rv>
            <p class="post-offer-k">{esc(k)}</p>
            <h3 class="h3">{esc(h)}</h3>
            <p>{esc(p)} <b>{esc(price)}</b></p>
            <div class="post-offer-go"><a class="btn btn-primary btn-sm" href="{h1}">{esc(l1)} {ARROW}</a>{more}</div>
          </aside>'''


def article_body(a):
    meta = (f'<div class="post-meta rise" style="animation-delay:.3s"><span><span>{esc(INS_LBL["updated"])}</span> <time datetime="{_adate(a)}">{esc(_date_txt(_adate(a)))}</time></span>'
            f'<span>{_mins(a)} <span>{esc(INS_LBL["read"])}</span></span><span>{esc(INS_LBL["by"])}</span></div>')
    href, nh, nl, nb = a['next']
    others = ''.join(_card(o) for o in INS.ARTICLES if o is not a)
    parts = [_block(b) for b in a['blocks']]
    key = ARTICLE_CTA.get(a['slug'])
    more = ''
    if key:
        h2s = [i for i, b in enumerate(a['blocks']) if b[0] == 'h2']
        parts.insert(h2s[len(h2s) // 2] if h2s else len(parts), post_offer(key))
        more = ''.join(f'<a class="post-offer-l" href="{u}">{esc(l)} {ARROW}</a>' for u, l in POST_CTA[key][4] if u != href)
    blocks = '\n          '.join(parts)
    top = hero([(INS_LBL['home'], '/'), (INS_LBL['insights'], '/insights'), (a['short'], '')], h1_accent(a['slug']), esc(a['lede']), extra=meta)
    top = top.replace('<section class="page-hero">', '<section class="page-hero post-hero">', 1)
    return f'''{top}
    <section class="tile post-wrap">
      <article class="post">
          {blocks}
          <div class="post-next{' post-offer' if key else ''}" data-rv>
            <h2 class="h3">{esc(nh)}</h2>
            <p>{esc(nl)}</p>
            <div class="post-offer-go"><a class="btn btn-primary" href="{href}">{esc(nb)} {ARROW}</a>{more}</div>
          </div>
      </article>
    </section>
{faq_section(a['faq'], title=INS_LBL['faq'])}
    <section class="tile">
      {head(esc(INS_LBL['more']), esc(INS_LBL['insights']))}
      <div class="post-grid">{others}</div>
    </section>
{cta('Not sure where to start? <span class="accent">Ask us.</span>', 'Tell us about your business and we will point you to the right next step: a service, a class or a tool.', 'WhatsApp us', "Hi, I read your article and have a question.")}'''


def article_ld(a):
    url = SITE + 'insights/' + a['slug']
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BlogPosting', '@id': url + '#article', 'headline': a['h1'], 'description': a['desc'], 'url': url,
         'mainEntityOfPage': url, 'datePublished': _adate(a), 'dateModified': _adate(a), 'inLanguage': 'en',
         'image': SITE + 'assets/tcm-logo.jpg', 'keywords': ', '.join(a['tags']),
         'author': {'@id': ORG_ID}, 'publisher': {'@id': ORG_ID}, 'isPartOf': {'@id': SITE + 'insights#blog'}},
        faq_ld(a['faq'])]}


insights_body = f'''{hero([(INS_LBL['home'], '/'), (INS_LBL['insights'], '')], h1_accent('index'), esc(INS.INDEX['lede']), eyebrow=esc(INS_LBL['insights']))}
    <section class="tile">
      <div class="post-grid">{''.join(_card(a) for a in INS.ARTICLES)}</div>
    </section>
{cta('Want this done for you? <span class="accent">Let&#8217;s talk.</span>', 'Our team runs SEO, ads, content and AI for brands in Malaysia and Singapore, or teaches your team to do it.', 'WhatsApp us', "Hi, I'd like to talk about my marketing.")}'''
insights_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Blog', '@id': SITE + 'insights#blog', 'name': 'TCM Insights', 'url': SITE + 'insights', 'publisher': {'@id': ORG_ID},
     'description': INS.INDEX['desc'], 'inLanguage': ['en', 'zh-Hans'],
     'blogPost': [{'@type': 'BlogPosting', 'headline': a['h1'], 'url': SITE + 'insights/' + a['slug'], 'datePublished': _adate(a)} for a in INS.ARTICLES]}]}

AI_GUIDE_SLUGS = ['chatgpt-vs-gemini-vs-claude', 'what-is-an-ai-agent', 'what-is-n8n', 'what-is-claude-ai', 'canva-ai-for-business', 'what-is-notebooklm']
_PILL = 'display:inline-block;font-size:.9rem;font-weight:600;padding:8px 16px;border-radius:999px;background:rgba(138,107,255,.16);color:#CFC4FF;border:1px solid rgba(138,107,255,.35);text-decoration:none'
_ai_pills = ''.join(f'<a href="/insights/{o["slug"]}" style="{_PILL}">{esc(o["short"])}</a>' for sl in AI_GUIDE_SLUGS for o in INS.ARTICLES if o['slug'] == sl)
ai_body = ai_body.replace('<!--AI_GUIDES-->', f'''    <section class="tile" style="padding-top:36px;padding-bottom:36px">
      <div style="max-width:1200px;margin:0 auto;text-align:center" data-rv>
        <p style="margin:0 0 14px;font-weight:700;opacity:.8">{esc(Z('Free AI guides', '免费 AI 指南'))}</p>
        <div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center">{_ai_pills}</div>
      </div>
    </section>''')

INSIGHT_PAGES = [('insights.html', 'insights', INS.INDEX['title'], INS.INDEX['desc'], 'insights', insights_ld, insights_body, ())] + [
    (f'insights/{a["slug"]}.html', f'insights/{a["slug"]}', a['title'], a['desc'], 'insights', article_ld(a), article_body(a), ()) for a in INS.ARTICLES]


# ---------------------------------------------------------------- SEO, AEO and GEO layer
# One Organization entity (@id ORG_ID) that every page points to, so Google and AI
# answer engines see a single, consistent "Top Creation Media" with its people,
# services, languages and markets (Malaysia and Singapore).
MARKETS = [{'@type': 'Country', 'name': 'Malaysia'}, {'@type': 'Country', 'name': 'Singapore'}]
ORG = {
    '@type': ['Organization', 'ProfessionalService'], '@id': ORG_ID,
    'name': 'Top Creation Media', 'alternateName': ['TCM'],
    'url': SITE, 'logo': SITE + 'assets/tcm-logo.jpg', 'image': SITE + 'assets/tcm-logo.jpg',
    'slogan': 'Your Marketing, Simplified.',
    'description': 'Top Creation Media (TCM) is a digital marketing agency and AI and marketing training studio serving Malaysia and Singapore: SEO, social media marketing, Google and Meta ads, TikTok, Xiaohongshu, KOL marketing, video and livestream production, plus hands-on AI and digital marketing courses and corporate training.',
    'telephone': '+' + PHONE, 'areaServed': MARKETS,
    'address': {'@type': 'PostalAddress', 'addressCountry': 'MY'},
    'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'sales', 'telephone': '+' + PHONE, 'url': f'https://wa.me/{PHONE}',
                      'areaServed': ['MY', 'SG'], 'availableLanguage': ['English', 'Chinese', 'Malay']}],
    'availableLanguage': ['English', 'Chinese', 'Malay'],
    'sameAs': SOCIAL,
    'employee': [{'@type': 'Person', 'name': n, 'jobTitle': r, 'worksFor': {'@id': ORG_ID}} for _, n, r in TEAM],
    'knowsAbout': [l for _, links in INDEX[:3] for l, _ in links] + ['Answer engine optimisation (AEO)', 'Generative engine optimisation (GEO)'],
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Marketing services', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': l, 'url': SITE + h.lstrip('/').split('#')[0], 'areaServed': MARKETS, 'provider': {'@id': ORG_ID}}}
        for _, links in INDEX[:2] for l, h in links]},
}
home_ld['@graph'][0] = ORG
home_ld['@graph'][1] = {'@type': 'WebSite', '@id': SITE + '#website', 'name': 'Top Creation Media', 'url': SITE,
                        'inLanguage': ['en', 'zh-Hans'], 'publisher': {'@id': ORG_ID}}

# Services: one Service per platform and offer, all in Malaysia and Singapore
# (the first node of dfy_ld is the done-for-you Service with its four priced offers: tools/blocks_dfy.py)
dfy_ld['@graph'].insert(1, {'@type': 'Service', 'provider': PROVIDER, 'url': SITE + 'marketing-services', 'areaServed': MARKETS, 'name': 'Digital marketing services: SEO, social media, ads, video and KOL',
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Done-For-You marketing', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'serviceType': n, 'areaServed': MARKETS, 'provider': {'@id': ORG_ID}}}
        for n in ['Facebook & Instagram ads', 'TikTok marketing & TikTok Live', 'Google SEO & Google Ads', 'Xiaohongshu (RED) marketing',
                  'AI video production', 'Websites & landing pages', 'Video production', 'Livestream studio', 'KOC & KOL marketing',
                  'IP & personal branding', 'Events', 'Corporate AI & marketing training']]}})
dfy_ld['@graph'][0]['areaServed'] = MARKETS

# Courses: who teaches, in which languages, how they are run
def course_extra(teaches):
    return {'inLanguage': ['en', 'zh'], 'educationalLevel': 'Beginner', 'teaches': teaches, 'isAccessibleForFree': False,
            'audience': {'@type': 'Audience', 'audienceType': 'Business owners, marketing teams and staff in Malaysia and Singapore'},
            'hasCourseInstance': [
                {'@type': 'CourseInstance', 'courseMode': 'Onsite', 'location': {'@type': 'Place', 'name': 'Top Creation Media studio', 'address': {'@type': 'PostalAddress', 'addressCountry': 'MY'}}},
                {'@type': 'CourseInstance', 'courseMode': 'Online', 'courseWorkload': 'PT1H'}]}
ai_ld['@graph'][0].update(course_extra(['ChatGPT, Claude and Gemini for business', 'AI video', 'AI graphics', 'AI captions and copywriting', 'AI websites and SEO', 'AI automation', 'AI marketing']))
ai_ld['@graph'][0]['name'] = 'AI Course & AI Training: AI Video, Graphics, Captions, Websites & Automation'
pf_ld.update({'isPartOf': {'@id': SITE + '#website'}, 'about': {'@id': ORG_ID}})

# AI tools as web apps. Scan Buddy also comes with AI Academy Yearly (12 months).
def app_ld(name, desc, slug):
    return {'@type': 'SoftwareApplication', 'name': name, 'description': desc, 'url': SITE + slug, 'applicationCategory': 'BusinessApplication',
            'operatingSystem': 'Web', 'publisher': {'@id': ORG_ID},
            'offers': {'@type': 'Offer', 'price': str(ACAD['y']), 'priceCurrency': 'MYR', 'description': Z(f"Included for 12 months in AI Academy Yearly ({acad_price(MY)})", f"已包含在 AI 学院年付内，为期 12 个月（{acad_price(MY, True)}）"), 'url': SITE + 'membership'}}
SB_APP = app_ld('Scan Buddy', SB_APP_DESC, 'scan-buddy')
SB_APP['@id'] = SITE + 'scan-buddy#app'
SB_APP['inLanguage'] = ['en', 'zh-Hans', 'ms']
SB_APP.update(SB_BRAND_LD)
SB_APP['offers'] = sb_offers_ld() + [SB_APP['offers']]   # monthly, 6-month and yearly prices, plus "included in AI Academy Yearly"
AV_APP = app_ld('AI Video', 'Coming soon. Turns a product photo into ready-to-post marketing videos: showcases, new backgrounds, model try-ons, UGC-style clips and captions.', 'ai-video')
AV_APP.pop('offers')   # coming soon: no price yet
tools_ld['@graph'].insert(0, {'@type': 'ItemList', 'name': 'TCM AI tools', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'item': SB_APP}]})   # Chat Buddy joins once it launches; AI Video is off the hub


def build_seo_files(pages):
    """sitemap.xml (with lastmod and en/zh alternates), robots.txt and llms.txt."""
    import hashlib
    import datetime
    state_f = os.path.join(ROOT, 'tools', 'sitemap_state.json')
    state = json.load(open(state_f)) if os.path.exists(state_f) else {}
    today = datetime.date.today().isoformat()
    rows = []
    for fname, slug, *_ in pages:
        for pre in ('', 'zh/'):
            f = os.path.join(OUT, pre + fname)
            h = hashlib.sha1(open(f, 'rb').read()).hexdigest()
            key = pre + fname
            if state.get(key, [None])[0] != h:
                state[key] = [h, today]
            links = ''.join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>\n' for l, u in alternates(slug))
            rows.append(f'  <url>\n    <loc>{SITE}{pre}{slug}</loc>\n    <lastmod>{state[key][1]}</lastmod>\n{links}  </url>\n')
    for slug, ms_slug in MS_ALT.items():
        key = ms_slug + '.html'
        h = hashlib.sha1(open(os.path.join(OUT, key), 'rb').read()).hexdigest()
        if state.get(key, [None])[0] != h:
            state[key] = [h, today]
        links = ''.join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>\n' for l, u in alternates(slug))
        rows.append(f'  <url>\n    <loc>{SITE}{ms_slug}</loc>\n    <lastmod>{state[key][1]}</lastmod>\n{links}  </url>\n')
    for key, loc in (('scan-buddy/reseller.html', 'scan-buddy/reseller'), ('zh/scan-buddy/reseller.html', 'zh/scan-buddy/reseller'),
                     ('ms/scan-buddy/reseller.html', 'ms/scan-buddy/reseller')):
        h = hashlib.sha1(open(os.path.join(OUT, key), 'rb').read()).hexdigest()
        if state.get(key, [None])[0] != h:
            state[key] = [h, today]
        rows.append(f'  <url>\n    <loc>{SITE}{loc}</loc>\n    <lastmod>{state[key][1]}</lastmod>\n  </url>\n')
    json.dump(state, open(state_f, 'w'), indent=1, sort_keys=True)
    with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ''.join(rows) + '</urlset>\n')

    # Search and AI answer engines are welcome: being cited by ChatGPT, Gemini, Perplexity
    # and Claude is part of the GEO plan.
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User',
            'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckDuckBot', 'YandexBot']
    robots = ''.join(f'User-agent: {b}\n' for b in bots) + 'Allow: /\n\nUser-agent: *\nAllow: /\n\n' + f'Sitemap: {SITE}sitemap.xml\n'
    open(os.path.join(OUT, 'robots.txt'), 'w').write(robots)

    # llms.txt: a plain summary for AI assistants (llmstxt.org format)
    def ans(faq):
        return ''.join(f'- **{q}** {a}\n' for q, a in faq)
    page_lines = ''.join(f'- [{t.split(" | ")[0]}]({SITE}{slug}): {d}\n' for _, slug, t, d, *_ in pages if not is_sg(slug))
    zh_lines = ''.join(f'- [{t.split(" | ")[0]} (中文)]({SITE}zh/{slug})\n' for _, slug, t, d, *_ in pages if not is_sg(slug))
    sg_lines = ''.join(f'- [{t.split(" | ")[0]}]({SITE}{slug}) (中文: {SITE}zh/{slug}): {d}\n' for _, slug, t, d, *_ in pages if is_sg(slug))
    team = ''.join(f'- {n}: {r}\n' for _, n, r in TEAM)
    llms = f'''# Top Creation Media (TCM)

> Digital marketing agency and AI & marketing training studio serving Malaysia and Singapore. TCM runs SEO, social media marketing, Google and Meta ads, TikTok and TikTok Live, Xiaohongshu (RED), KOL/KOC campaigns, video and livestream production for brands, and teaches business owners and staff to do it themselves through hands-on marketing and AI courses, corporate training and the TCM AI Academy (Monthly, Yearly or the Masterclass).

## Key facts
- Name: Top Creation Media (TCM), registered in Malaysia, SSM 202303107067
- Markets: Malaysia and Singapore
- Languages: English, Chinese (中文), Malay
- Contact: WhatsApp +{PHONE} (https://wa.me/{PHONE})
- Website: {SITE} (Chinese: {SITE}zh/)
- Social: {", ".join(SOCIAL)}
- Two ways to work with TCM: Done-For-You marketing services, or learn it yourself in the TCM AI Academy (AI and marketing courses; the separate Marketing Academy was closed and its courses are now part of the AI Academy)
- TCM AI Academy (replaces the earlier TCM Membership, Course + Live and Live Class): learn online and in person.
- AI Academy Yearly (Malaysia, the only plan): RM{ACAD['ytotal']} for the first year (about RM{ACAD['per']} a month, paid yearly), then RM{ACAD['renew']} a year (about RM{ACAD['rper']} a month, paid yearly), for the first {ACAD['first']} members. From member {ACAD['first'] + 1}, the first year is RM{ACAD['later']}. Includes every online course from day one, new courses, Scan Buddy for 12 months, the marketing guide, monthly hands-on classes in Kuala Lumpur (seats booked in advance), a monthly livestream with Q&A, and AI system and guide updates. Chat Buddy and Client Buddy are included once they open. AI tool subscriptions (such as Claude) and ad spend are paid separately by the member.
- Access depends on an active subscription: when it stops, the systems stop and every course is locked.
- AI Academy Monthly, the Masterclass and the two-person pass are no longer sold in Malaysia.
- Chat Buddy uses the customer's own Twilio and Meta accounts; message fees are paid by the customer directly.
- Scan Buddy: see the Scan Buddy section below.
- Courses: beginner-friendly, no coding needed, taught hands-on on your own accounts; Singapore Masterclass students who attend both classes and practise but still cannot do it get a free retake or one-to-one coaching (terms at /terms)
- In-house video and livestream studio

## Scan Buddy
{SB_DEFINE}
- Pages: {SITE}scan-buddy (English), {SITE}zh/scan-buddy (中文), {SITE}ms/scan-buddy (Bahasa Melayu). Merchant app: {SB_APP_URL}
- How it works: one QR code at the counter or on tables. The customer taps answers to 5 quick questions, AI drafts a post in their own words (English, Chinese or Malay), and the customer posts it themselves. Scan Buddy never posts for customers and never adds details they did not give.
- Platforms: Google reviews, Facebook reviews, Dianping, Xiaohongshu (photos, title and text handed to the app) and an Instagram Story image maker; also Lemon8, Threads (text pre-filled), TikTok and Shopee reviews (for customers who bought from the shop's Shopee store).
- Follow buttons: Facebook, Instagram, TikTok, Xiaohongshu. Also 100 Xiaohongshu photo templates and 30 designer QR posters to print.
- Membership with no app download: digital stamp card with up to 3 milestone rewards, staff 4-digit stamp code or automatic mode, 3-day streak alert, birthday treat, return-visit voucher, and shop campaigns (happy hour, weekday, limited time, festival).
- Also: a private feedback path for unhappy customers (public reviews are never blocked), staff QR codes with a leaderboard, and a merchant dashboard with a step-by-step setup checklist.
- Rewards are never tied to reviews: Google does not allow incentivised reviews, so stamps and vouchers are for visits only.
- Price (Malaysia): RM{SB['m']} a month; RM{SB['hf']} every 6 months (about RM{SB['hper']} a month, save RM{SB['hsave']}; comes with the members' WhatsApp Community and 2 free table QR stands); or RM{SB['yf']} a year (about RM{SB['yper']} a month, normally RM{SB['full']}, save RM{SB['save']}; comes with 5 free table QR stands, the WhatsApp Community, live training and a free shop video shoot with promotion). Existing subscribers keep the price they subscribed at while their subscription stays active. {SB_PAYWAY[0]}, cancel anytime. The invite code appears on screen right after payment. Also included in the AI Academy (online, while subscribed) and the Masterclass ({MC['months']} months).
- Guides: {', '.join(SITE + 'insights/' + g for g in SB_GUIDES)}

### Scan Buddy FAQ
{ans(sb_faq_items())}
## Singapore edition (prices in Singapore dollars, SGD)
Visitors in Singapore use the pages under {SITE}sg, where every price is in Singapore dollars (S$). The prices above this section are the Malaysian prices in ringgit.
- Online, AI Academy Monthly (Singapore): S${SG.acad['m']} a month. Includes every system from the first month while subscribed: Scan Buddy (live), Chat Buddy and Client Buddy (early access). The courses unlock in stages: each successfully paid month unlocks the next stage (months 1 to {SG.acad['stages']}); from month {SG.acad['stages'] + 1}, every course video is open. Monthly live class with Q&A. Cancel anytime.
- Online, AI Academy Yearly (Singapore): S${SG.acad['ytotal']} a year (saves S${SG.acad['save']:,} against 12 monthly payments). Every course and every system (Scan Buddy, Chat Buddy, Client Buddy) from day one, for the 12 months, new courses included, plus the monthly live class.
- Online access depends on an active subscription: when a Monthly or Yearly subscription stops, the systems stop, every course is locked and new content cannot be opened.
- Offline, Masterclass (Singapore): S${SG.mc['price']}, one payment. One month with {SG.mc['classes']} in-person classes of {SG.mc['hours']} hours each, plus {SG.mc['months']} months of online AI Academy access, a monthly livestream for Masterclass students during those months, and {SG.mc['months']} months of Scan Buddy, Chat Buddy and Client Buddy. The online access and the systems end after the {SG.mc['months']} months (students can then subscribe to the AI Academy). A class starts at 20 paid students; if no class opens within 90 days of payment, full refund.
- Offline, two-person pass (Singapore): S${SG.mc['duo']} for two Masterclass seats in one payment (save S${SG.mc['duo_save']}). Each person gets everything in the Masterclass. The second person's details are given within 30 days.
- Chat Buddy uses the customer's own Twilio and Meta accounts; message fees are paid by the customer directly.
- Scan Buddy (Singapore): S${SGS['m']} a month; S${SGS['hf']} every 6 months (about S${SGS['hper']} a month, normally S${SGS['hfull']}, save S${SGS['hsave']}; comes with the members' WhatsApp Community and 2 free table QR stands); or S${SGS['yf']} a year (about S${SGS['yper']} a month, normally S${SGS['full']}, save S${SGS['save']}; comes with 5 free table QR stands, the yearly members' WhatsApp Community and live training). Singapore has no shop video shoot or video promotion. Also included in the AI Academy (online, while subscribed) and the Masterclass (3 months). Cancel anytime.
- Payment is in Singapore dollars. Contact for Singapore: WhatsApp +{PHONE}.
- The learning promise (free retake or one-to-one coaching) belongs to the Masterclass (sold in Singapore; Malaysian students who already joined keep it).
- Scan Buddy sign-up for shops in Singapore needs only the business name; no registration number or document is asked for.
- Top Creation Media is registered in Malaysia and works with brands in Malaysia and Singapore; its crew regularly shoots in Singapore. For customers in Singapore, personal data is also handled in line with Singapore's Personal Data Protection Act (PDPA).

### Singapore pages
{sg_lines}
### Singapore FAQ
{ans(SG_FAQ)}{ans(SG_AI_FAQ[1:3])}
## Team
{team}
## Pages
{page_lines}
## Chinese pages
{zh_lines}
## Frequently asked questions
{ans(HOME_FAQ)}'''
    open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf8').write(llms)


PAGES = [
    ('index.html', '', Z('Digital Marketing Agency Malaysia | Top Creation Media', '马来西亚数码营销公司 | Top Creation Media'),
     'Digital marketing agency in Malaysia and Singapore: SEO, social media, Google & Meta ads, TikTok, Xiaohongshu, KOL and video, plus AI training for your team.',
     'home', home_ld, home_body, ('/portfolio-data.js',)),
    ('marketing-services.html', 'marketing-services', 'Marketing Services Malaysia | SEO, Ads & Website | TCM',
     MY_DFY_DESC, 'services', dfy_ld, dfy_body, ()),
    ('ai-classes.html', 'ai-classes', Z('AI Class & AI Course Malaysia | No Coding Needed | TCM', '马来西亚 AI 课程与 AI Class | 零基础 AI 培训，不用写程序 | TCM'),
     Z(f"AI class and AI course in Malaysia, no coding needed: ChatGPT, Claude, Gemini, AI video, graphics, websites and automation. RM{ACAD['ytotal']} for the first year.", f"马来西亚 AI 课程（AI class），零基础、不用写程序：ChatGPT、Claude、Gemini、AI 视频、设计、网站与自动化。第一年 RM{ACAD['ytotal']}。"),
     'ai', ai_ld, ai_body, ()),
    ('portfolio.html', 'portfolio', Z('Portfolio | Video, Ads & KOL Work in Malaysia | TCM', '作品集 | 马来西亚与新加坡的视频、广告与 KOL 案例 | TCM'),
     'See Top Creation Media work: short-form videos, ad results dashboards and brand projects for clients across Malaysia and Singapore.',
     'portfolio', pf_ld, pf_body, ('/portfolio-data.js', '/portfolio.js')),
    ('scan-buddy.html', 'scan-buddy', SB_TITLE, SB_DESC,
     'scan', {'@context': 'https://schema.org', '@graph': [SB_APP, PROVIDER, sb_howto_ld(), faq_ld(sb_faq_items())]}, sb_body, ()),
    ('ai-tools.html', 'ai-tools', Z('AI Tools for Business Malaysia | Scan Buddy, Chat Buddy & Client Buddy | TCM', '马来西亚企业 AI 工具 | Scan Buddy、Chat Buddy 与 Client Buddy | TCM'),
     Z('TCM AI tools for Malaysian shops: Scan Buddy, the review and membership QR code, live now; Chat Buddy (WhatsApp auto-reply) and Client Buddy (customer list) in early access.',
       'TCM 为马来西亚店家打造的 AI 工具：已上线的 Scan Buddy（好评与会员二维码），以及优先体验中的 Chat Buddy（WhatsApp 自动回复）和 Client Buddy（客户名单）。'),
     'tools', tools_ld, tools_body, ()),
    ('ai-video.html', 'ai-video', 'AI Video (Coming Soon) | Product Photos into Video Ads | TCM',
     'Coming soon: AI Video turns a product photo into ready-to-post marketing videos, from showcases and new backgrounds to UGC-style clips. Join the waitlist.',
     'aivideo', {'@context': 'https://schema.org', '@graph': [AV_APP, faq_ld(AV_FAQ)]}, av_body, ()),
    ('membership.html', 'membership', Z('AI Academy Malaysia | Online & Offline Plans | TCM', '马来西亚 AI 课程配套 | 线上与线下 | TCM AI 学院'),
     Z(f"AI Academy Malaysia: one yearly plan, RM{ACAD['ytotal']} for the first year, then RM{ACAD['renew']} a year. Online courses, monthly hands-on class in KL and every system.", f"马来西亚 AI 课程，一个年付配套：第一年 RM{ACAD['ytotal']}，第二年起每年 RM{ACAD['renew']}。包含线上课程、每月开班的吉隆坡线下实操和全部系统。"),
     'member', mem_ld, mem_body, ()),
] + [('terms.html', 'terms', TERMS_TITLE, TERMS_DESC, 'terms', {}, terms_body(), ()),
      ('privacy.html', 'privacy', PRIVACY_TITLE, PRIVACY_DESC, 'terms', {}, privacy_body(), ())] + SEO_PAGES + SG_PAGES + INSIGHT_PAGES

NOT_FOUND_LINKS = [
    ('/', 'Home', '首页'),
    ('/marketing-services', 'Marketing services', '营销服务'),
    ('/ai-tools', 'AI Tools', 'AI 工具'),
    ('/ai-classes', 'AI Academy', 'AI 课程'),
    ('/membership', 'Academy Plans', '学院配套'),
    ('/portfolio', 'Portfolio', '作品集'),
]
nf_links = ''.join(f'<a class="btn btn-ghost" href="{h}">{esc(en)} <span lang="zh-Hans">· {zh}</span></a>' for h, en, zh in NOT_FOUND_LINKS)
nf_body = f'''    <section class="hero nf">
      <div class="wrap nf-wrap">
        <div class="eyebrow rise">404</div>
        <h1 class="h1 rise" style="animation-delay:.05s">This page has <span class="accent">moved.</span></h1>
        <p class="lede rise" style="animation-delay:.15s">The link may be from our old website. Pick where you were heading, or message us and we will help.</p>
        <p class="lede rise nf-zh" lang="zh-Hans" style="animation-delay:.2s"><span class="nb">这个页面已经搬家或不存在。</span><span class="nb">请从下面选择，</span><span class="nb">或直接 WhatsApp 我们。</span></p>
        <div class="nf-links rise" style="animation-delay:.3s">{nf_links}</div>
        <div class="btn-row rise" style="animation-delay:.4s">
          <a class="btn btn-primary" href="{wa("Hi, I found a broken link on your website.")}" target="_blank" rel="noopener">WhatsApp us {ARROW}</a>
        </div>
      </div>
    </section>
'''


def not_found_page():
    """deploy/404.html: Vercel serves it for any unknown path. Not indexed, no canonical."""
    html_ = page('', 'Page not found | Top Creation Media', 'This page has moved or no longer exists.', '', {}, nf_body)
    import re as _re
    html_ = _re.sub(r'  <link rel="(canonical|alternate)"[^>]*>\n', '', html_)
    html_ = html_.replace('<meta property="og:url" content="' + SITE + '">\n  ', '')
    html_ = html_.replace('  <meta name="theme-color"', '  <meta name="robots" content="noindex">\n  <meta name="theme-color"', 1)
    html_ = html_.replace('<script type="application/ld+json">{}</script>\n', '')
    return html_


TY_MSG = "Hi, I have just paid. Please send me my invite code."
TY_MSG_CODE = "Hi, I just paid. My Scan Buddy code is "
TY_MSG_ACTIVE = "Hi, I just paid for Scan Buddy. My shop is already active and I need help logging in."
SB_REGISTER = 'https://scan.topcreationmedia.com/merchant/register'
SB_LOGIN = 'https://scan.topcreationmedia.com/merchant/login'
TY_SHOP = '<path d="M4 10h16M5 10l1.5-5h11L19 10M5 10v9h14v-9M10 19v-5h4v5"/>'
SB_CLAIM = 'https://scan.topcreationmedia.com/stripe/claim?session_id='
# Google Ads conversion "Scan Buddy · Purchase": AW-18334047674/<label>. Empty = not wired.
GADS_SB_SEND_TO = 'AW-18334047674/JO4ICJKg7MMdELq7raZE'
# Plan keys returned by Scan Buddy's /stripe/claim, shown above the code.
TY_PLANS = json.dumps({
    'sb_monthly': ['Scan Buddy monthly', 'Scan Buddy 月付'],
    'sb_half': ['Scan Buddy 6 months', 'Scan Buddy 半年'],
    'sb_yearly': ['Scan Buddy yearly', 'Scan Buddy 年付'],
    'acad_monthly': ['AI Academy Monthly', 'AI 学院月付'],
    'acad_yearly': ['AI Academy Yearly', 'AI 学院年付'],
    'masterclass': ['TCM Masterclass', 'TCM 大师班'],
    'masterclass_duo': ['TCM Masterclass, two-person pass', 'TCM 大师班二人同行'],
    'masterclass_ext': ['TCM Masterclass 6-month extension', 'TCM 大师班延长 6 个月'],
    # plans sold before the AI Academy offer: a customer who paid earlier may still open this page
    'mem_monthly': ['TCM Membership monthly', 'TCM 会员月付'],
    'mem_yearly': ['TCM Membership yearly', 'TCM 会员年付'],
    'live_6m': ['TCM Live Class', 'TCM 线下实战班'],
    'course_monthly': ['TCM Course + Live monthly', 'TCM 课程＋直播月付'],
    'course_yearly': ['TCM Course + Live yearly', 'TCM 课程＋直播年付'],
}, ensure_ascii=False)
TY_ICON = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
TY_GET = [
    ('<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 18h2v2h-2zM14 18h2M18 14h2"/>', 'Scan Buddy (with AI Academy Yearly and the Masterclass)', 'Scan Buddy（AI 学院年付和大师班包含）'),
    ('<path d="M4 5h16v11H4zM8 20h8M12 16v4M10 8.5v4l3.5-2z"/>', 'Your courses and replays', '你的课程与回放'),
    ('<circle cx="12" cy="12" r="3"/><path d="M6.3 6.3a8 8 0 0 0 0 11.4M17.7 6.3a8 8 0 0 1 0 11.4M3.5 3.5a12 12 0 0 0 0 17M20.5 3.5a12 12 0 0 1 0 17"/>', 'Monthly live class with Q&amp;A', '每月直播课与问答'),
    ('<path d="M3 9l9-5 9 5-9 5zM7 11.5V16c0 1.4 2.2 3 5 3s5-1.6 5-3v-4.5"/>', 'In-person classes in your plan', '配套包含的线下课'),
]
ty_get = ''.join(f'<div class="ty-get"{" id=ty-get-sb" if "Scan Buddy" in en else ""} data-rv><i>{TY_ICON(d)}</i><b>{en}</b><span lang="zh-Hans">{zh}</span></div>' for d, en, zh in TY_GET)
ty_body = f'''    <section class="hero ty">
      <div class="wrap ty-wrap">
        <div class="ty-check rise" aria-hidden="true"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg></div>
        <div class="eyebrow rise" style="animation-delay:.05s">Payment received · 已收到付款</div>
        <h1 class="h1 ty-h1 rise" style="animation-delay:.1s">Thank you. <span class="accent">One last step.</span></h1>
        <p class="ty-zh rise" lang="zh-Hans" style="animation-delay:.15s">谢谢你的订阅！<span class="nb">只差最后一步。</span></p>

        <ol class="ty-steps rise" id="ty-steps" style="animation-delay:.2s">
          <li class="done"><span class="ty-dot">{TY_ICON('<path d="M5 12.5l4.5 4.5L19 7.5"/>')}</span><b>Payment received</b><span lang="zh-Hans">已收到付款</span></li>
          <li class="now"><span class="ty-dot"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg></span><b>WhatsApp us</b><span lang="zh-Hans">WhatsApp 我们</span></li>
          <li><span class="ty-dot">3</span><b>Get your invite code</b><span lang="zh-Hans">领取邀请码，开始学习</span></li>
        </ol>

        <ol class="ty-steps ty-steps-sb rise" id="ty-steps-sb" hidden>
          <li class="done"><span class="ty-dot">{TY_ICON('<path d="M5 12.5l4.5 4.5L19 7.5"/>')}</span><b>Payment received</b><span lang="zh-Hans">已收到付款</span></li>
          <li class="now"><span class="ty-dot">{TY_ICON(TY_SHOP)}</span><b id="ty-step2">Set up your shop</b><span lang="zh-Hans" id="ty-step2-zh">开通你的店</span></li>
          <li><span class="ty-dot">3</span><b>Start collecting reviews</b><span lang="zh-Hans">开始收集好评</span></li>
        </ol>

        <div class="ty-card rise" id="ty-card" style="animation-delay:.3s">
          <div class="ty-claim" id="ty-claim" hidden aria-live="polite">
            <div class="ty-wait" data-s="wait">
              <span class="ty-spin" aria-hidden="true"></span>
              <p><b>Checking your order…</b><span lang="zh-Hans">正在确认你的订单…</span></p>
            </div>
            <div data-s="ready" hidden>
              <p class="ty-code-h"><b>Your Scan Buddy invite code</b><span lang="zh-Hans">你的 Scan Buddy 邀请码</span></p>
              <p class="ty-plan" id="ty-plan" hidden></p>
              <div class="ty-code" id="ty-code" translate="no"></div>
              <button type="button" class="ty-copy" id="ty-copy">{TY_ICON('<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h8"/>')}<span>Copy code · <span lang="zh-Hans">复制邀请码</span></span></button>
              <p class="ty-shot">{TY_ICON('<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>')}<span>Screenshot this code to keep it · <span lang="zh-Hans" class="nb">请截图保存邀请码</span></span></p>
              <p class="ty-next"><b>Next: create your shop login</b><span lang="zh-Hans">下一步：开通你的商家账号</span></p>
              <a class="btn btn-primary ty-go" id="ty-go" href="#"><span class="ty-go-t"><span>Set up my shop</span><span class="ty-go-zh" lang="zh-Hans">立即开通我的店</span></span>{ARROW}</a>
              <p class="ty-hint">Your code is already filled in · <span lang="zh-Hans" class="nb">邀请码已自动填好</span></p>
              <a class="ty-help" id="ty-wa2" href="{wa(TY_MSG)}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg><span>Need help? WhatsApp us · <span lang="zh-Hans" class="nb">需要帮忙？WhatsApp 我们</span></span></a>
            </div>
            <div data-s="active" hidden>
              <p class="ty-code-h"><b>Already active, log in</b><span lang="zh-Hans">已开通，直接登入</span></p>
              <p class="ty-lead">Your Scan Buddy is ready. Log in with your email and password.</p>
              <p class="ty-lead ty-lead-zh" lang="zh-Hans">你的 Scan Buddy 已开通，<span class="nb">用你的邮箱和密码登入。</span></p>
              <a class="btn btn-primary ty-go" id="ty-login" href="#"><span class="ty-go-t"><span>Log in to my shop</span><span class="ty-go-zh" lang="zh-Hans">登入我的店</span></span>{ARROW}</a>
              <a class="ty-help" id="ty-wa3" href="{wa(TY_MSG_ACTIVE)}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg><span>Need help? WhatsApp us · <span lang="zh-Hans" class="nb">需要帮忙？WhatsApp 我们</span></span></a>
            </div>
          </div>
          <div id="ty-manual">
          <p class="ty-lead">Tap the button below. Our admin will send your <b>personal invite code</b> so you can log in and start.</p>
          <p class="ty-lead ty-lead-zh" lang="zh-Hans">按下面的按钮，客服会发给你<b>专属邀请码</b>，<span class="nb">用它登入就可以开始。</span></p>
          <a class="ty-wa" id="ty-wa" href="{wa(TY_MSG)}" target="_blank" rel="noopener">
            <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>
            <span><b>WhatsApp us now</b><small lang="zh-Hans">立即 WhatsApp 我们</small></span>
            {ARROW}
          </a>
          <p class="ty-later" id="ty-later" hidden>We'll send your code within 1 working day · <span lang="zh-Hans" class="nb">我们会在一个工作日内发邀请码</span></p>
          <div class="ty-have" id="ty-have">
            <p><b>Already have your code?</b><span lang="zh-Hans">已经有邀请码了？</span></p>
            <a class="btn ty-setup" id="ty-setup" href="{SB_REGISTER}">{TY_ICON(TY_SHOP)}<span class="ty-go-t"><span>Set up your shop</span><span class="ty-go-zh" lang="zh-Hans">开通我的店</span></span></a>
            <p class="ty-login-l">Already registered? <a href="{SB_LOGIN}">Log in · 登入</a></p>
          </div>
          </div>
          <div class="ty-class" id="ty-kl" hidden>
            <p class="ty-class-k">Your first KL class · <span lang="zh-Hans" class="nb">你的第一场吉隆坡线下课</span></p>
            <p class="ty-class-n"><b>Send us your class day: <span id="ty-kl-en"></span></b><span lang="zh-Hans">把你的上课日期发给我们：<span id="ty-kl-zh"></span></span></p>
            <a class="ty-class-wa" id="ty-kl-wa" href="#" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg><span><b>Send my day on WhatsApp</b><small lang="zh-Hans">用 WhatsApp 发送日期</small></span></a>
          </div>
          <div class="ty-class" id="ty-class" hidden>
            <p class="ty-class-k">Your in-person class · <span lang="zh-Hans" class="nb">你的线下班</span></p>
            <p class="ty-class-n"><b id="ty-class-en"></b><span id="ty-class-zh" lang="zh-Hans"></span></p>
            <dl class="ty-class-d" id="ty-class-d" hidden><dt>Date · <span lang="zh-Hans">日期</span></dt><dd id="ty-class-date"></dd><dt>Venue · <span lang="zh-Hans">地点</span></dt><dd id="ty-class-venue"></dd></dl>
            <a class="ty-class-wa" id="ty-class-wa" href="#" target="_blank" rel="noopener" hidden><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg><span><b id="ty-class-wa-en"></b><small id="ty-class-wa-zh" lang="zh-Hans"></small></span></a>
            <p class="ty-class-h" id="ty-class-h"></p>
            <a class="ty-class-duo" id="ty-class-duo" href="#" target="_blank" rel="noopener" hidden>Two-person pass: add the second person within 30 days · <span lang="zh-Hans">二人同行：请在 30 天内填写第二位学员</span></a>
            <a class="ty-class-more" id="ty-class-more" href="#" target="_blank" rel="noopener" hidden>My class page · <span lang="zh-Hans" class="nb">我的班级页面</span></a>
          </div>
          <p class="ty-ref" id="ty-ref" hidden>Order ref · 订单编号：<code></code></p>
          <ul class="ty-trust">
            <li>{TY_ICON('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')}<span>We reply within 1 working day · <span lang="zh-Hans" class="nb">一个工作日内回复</span></span></li>
            <li>{TY_ICON('<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>')}<span>Secure payment by Stripe · <span lang="zh-Hans" class="nb">Stripe 安全付款</span></span></li>
            <li><a href="/terms">Terms · 条款</a> · <a href="/privacy">Privacy · 隐私</a> · <a href="{PORTAL}" target="_blank" rel="noopener">Manage subscription · 管理订阅</a></li>
          </ul>
        </div>
      </div>
    </section>

    <section class="tile ty-inside">
      <div class="wrap">
        <div class="eyebrow">What you get · 你会得到</div>
        <div class="ty-gets">{ty_get}</div>
      </div>
    </section>

    <script>
    (function () {{
      var id = new URLSearchParams(location.search).get('session_id');
      if (!id || !/^cs_[A-Za-z0-9_]+$/.test(id)) return;
      var live = /^cs_live_/.test(id); // Stripe test-mode sessions (cs_test_) are never reported as purchases.
      var ref = id.slice(-10), a = document.getElementById('ty-wa'), box = document.getElementById('ty-ref');
      if (a) a.href = a.href + encodeURIComponent(' Order ref: ' + ref);
      if (box) {{ box.querySelector('code').textContent = ref; box.hidden = false; }}
      // Count each Stripe payment once for ads (refreshing the page does not count it again).
      var seen; try {{ seen = localStorage.getItem('tcm-paid-' + ref); localStorage.setItem('tcm-paid-' + ref, '1'); }} catch (e) {{}}
      if (seen || !live) return;
      // Currency: Stripe's redirect does not say what was paid, so it is the currency of the payment link this
      // browser tapped in the last 2 days (site.js keeps it as tcm-cur: MYR or SGD). Unknown: no currency is sent.
      var cur = null;
      try {{ var k = JSON.parse(localStorage.getItem('tcm-cur') || 'null'); if (k && /^(MYR|SGD)$/.test(k.c) && Date.now() - k.t < 2 * 864e5) cur = k.c; }} catch (e) {{}}
      if (window.gtag) gtag('event', 'purchase', cur ? {{ transaction_id: id, currency: cur }} : {{ transaction_id: id }});
      if (window.fbq) fbq('track', 'Purchase', cur ? {{ currency: cur, value: 0 }} : {{}}, {{ eventID: id }});
    }})();
    // KL class: the day picked on /kl-class (kept in this browser as tcm-kl for 3 hours), ready to send on WhatsApp.
    (function () {{
      var id = new URLSearchParams(location.search).get('session_id'), k = null;
      if (!id || !/^cs_(live|test)_[A-Za-z0-9]+$/.test(id)) return;
      try {{ k = JSON.parse(localStorage.getItem('tcm-kl') || 'null'); }} catch (e) {{}}
      var D = {{ '16': ['16 Jan (Sat)', '1 月 16 日（周六）'], '17': ['17 Jan (Sun)', '1 月 17 日（周日）'], '0': ['both days, 16 and 17 Jan', '1 月 16 和 17 日，两天都来'] }};
      if (!k || !D[k.d] || !(Date.now() - k.t < 3 * 36e5)) return;
      var d = D[k.d], ref = id.slice(-10), ind = k.i || '-';
      document.getElementById('ty-kl-en').textContent = d[0];
      document.getElementById('ty-kl-zh').textContent = d[1];
      document.getElementById('ty-kl-wa').href = 'https://wa.me/{PHONE}?text=' + encodeURIComponent(k.z
        ? '你好，我刚付款加入 AI 学院年付。名字：' + k.n + '；行业：' + ind + '；第一场吉隆坡线下课：' + d[1] + '；订单编号：' + ref
        : 'Hi, I have just paid for AI Academy Yearly. Name: ' + k.n + '; industry: ' + ind + '; first KL class: ' + d[0] + '; order ref: ' + ref);
      document.getElementById('ty-kl').hidden = false;
    }})();
    // Scan Buddy: show the invitation code straight away. Without JS (or on any problem) the page above stays as it is.
    // AI Academy Monthly has no Scan Buddy, so nothing is set up there: its Stripe link redirects to
    // /thank-you?plan=acad_m&session_id=..., which keeps the WhatsApp step and hides the Scan Buddy tile.
    // (plan=course is the same thing for the earlier Course + Live links.)
    (function () {{
      var q = new URLSearchParams(location.search), id = q.get('session_id');
      if (q.get('plan') === 'acad_m' || q.get('plan') === 'course') {{ var t = document.getElementById('ty-get-sb'); if (t) t.hidden = true; document.getElementById('ty-later').hidden = false; document.getElementById('ty-have').hidden = true; return; }}
      if (!id || !/^cs_(live|test)_[A-Za-z0-9]+$/.test(id) || !window.fetch) return;
      var API = '{SB_CLAIM}', SB = 'https://scan.topcreationmedia.com/', WA = '{wa(TY_MSG_CODE)}', WA_ACTIVE = '{wa(TY_MSG_ACTIVE)}';
      var PLANS = {TY_PLANS};
      var $ = function (x) {{ return document.getElementById(x); }};
      var claim = $('ty-claim'), manual = $('ty-manual'), steps = $('ty-steps'), sbSteps = $('ty-steps-sb'), card = $('ty-card');
      if (!claim || !manual) return;
      var ref = id.slice(-10), tries = 0, MAX = 20;
      function show(s) {{
        [].forEach.call(claim.querySelectorAll('[data-s]'), function (el) {{ el.hidden = el.getAttribute('data-s') !== s; }});
        claim.hidden = false; manual.hidden = true;
        if (steps) steps.hidden = true;
        if (sbSteps) sbSteps.hidden = s === 'wait';
        if (card) card.classList.add('ty-card-sb');
      }}
      // Bring the one button into view on a phone (no automatic redirect: the owner taps it).
      function focusBtn(b) {{
        try {{
          var r = b.getBoundingClientRect(), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
          if (r.bottom > innerHeight - 16 || r.top < 0) b.scrollIntoView({{ block: 'center', behavior: calm ? 'auto' : 'smooth' }});
          b.focus({{ preventScroll: true }});
        }} catch (e) {{}}
      }}
      function fallback() {{
        claim.hidden = true; manual.hidden = false;
        if (steps) steps.hidden = false;
        if (sbSteps) sbSteps.hidden = true;
        if (card) card.classList.remove('ty-card-sb');
        $('ty-later').hidden = false;
      }}
      function safe(u) {{ return typeof u === 'string' && u.indexOf(SB) === 0 ? u : ''; }}
      function ready(d) {{
        var code = String(d.code || ''), go = safe(d.register_url);
        if (!/^[A-Z0-9]{{6}}$/.test(code) || !go) return fallback();
        $('ty-code').textContent = code;
        $('ty-go').href = go;
        $('ty-wa2').href = WA + encodeURIComponent(code + '. Order ref: ' + ref + '. My setup link: ' + go);
        var p = PLANS[d.plan];
        if (/^(course|acad_monthly)/.test(d.plan || '')) return fallback();   // AI Academy Monthly (and the earlier Course + Live): no Scan Buddy account
        if (p) {{ $('ty-plan').textContent = p[0] + ' · ' + p[1]; $('ty-plan').hidden = false; }}
        show('ready');
        setTimeout(function () {{ focusBtn($('ty-go')); }}, 400);
      }}
      function active(d) {{
        var go = safe(d.login_url);
        if (!go) return fallback();
        $('ty-login').href = go;
        $('ty-wa3').href = WA_ACTIVE + encodeURIComponent(' Order ref: ' + ref + '. Login: ' + go);
        $('ty-step2').textContent = 'Log in to your shop';
        $('ty-step2-zh').textContent = '登入你的店';
        show('active');
        setTimeout(function () {{ focusBtn($('ty-login')); }}, 400);
      }}
      // Masterclass: the class the payment joined (no head count: the owner shows no sign-up numbers), and the WhatsApp waiting group (the class group once
      // the class is confirmed). Links are shown only when they are WhatsApp or Scan Buddy links.
      function cohort(k) {{
        var box = $('ty-class');
        if (!box || !k || !(k.seq > 0) || !(k.min > 0)) return;
        var ok = k.status === 'confirmed';
        $('ty-class-en').textContent = ok ? 'Class ' + k.seq + ' is confirmed' : 'Your seat is booked. We confirm the class details with you on WhatsApp.';
        $('ty-class-zh').textContent = ok ? '第 ' + k.seq + ' 班已确认开班' : '你的名额已预留，我们会通过 WhatsApp 和你确认上课详情';
        if (ok && (k.class_date || k.venue)) {{ $('ty-class-date').textContent = k.class_date || ''; $('ty-class-venue').textContent = k.venue || ''; $('ty-class-d').hidden = false; }}
        var wa = ok ? k.group_url : k.waiting_url, a = $('ty-class-wa');
        if (typeof wa === 'string' && /^https:\\/\\/(chat\\.whatsapp\\.com|wa\\.me|(www\\.)?whatsapp\\.com)\\//.test(wa)) {{
          a.href = wa; a.hidden = false;
          $('ty-class-wa-en').textContent = ok ? 'Join your class group' : 'Join the waiting group';
          $('ty-class-wa-zh').textContent = ok ? '加入本班的班级群' : '加入 WhatsApp 等候群';
          $('ty-class-h').textContent = ok ? 'Class notices are posted in this group only. · 上课通知只发在这个群。' : 'Class news is posted here first. We also email you when the class is confirmed. · 开班消息会先在群里公布，确认开班时也会发电邮给你。';
        }} else {{
          $('ty-class-h').textContent = 'We will add you to the WhatsApp group and email you when the class is confirmed. · 我们会把你加入 WhatsApp 群，确认开班时也会发电邮给你。';
        }}
        var more = safe(k.status_url);
        if (more) {{ $('ty-class-more').href = more; $('ty-class-more').hidden = false; }}
        // Two-person pass: the buyer still has to name the second person, on their class page.
        if (k.duo && more) {{ $('ty-class-duo').href = more; $('ty-class-duo').hidden = false; }}
        box.hidden = false;
      }}
      // Google Ads conversion for Scan Buddy purchases only: a live Stripe session whose plan is sb_*. One count per
      // payment (the Stripe session id is the transaction id, and the browser remembers it). The amount is not known here.
      function adsConv(d) {{
        var TO = '{GADS_SB_SEND_TO}';
        if (!TO || !/^cs_live_/.test(id) || !/^sb_/.test(d.plan || '') || !window.gtag) return;
        try {{ if (localStorage.getItem('tcm-gads-' + ref)) return; localStorage.setItem('tcm-gads-' + ref, '1'); }} catch (e) {{}}
        // No value is sent: the conversion action's default value (MYR 99) applies, since Stripe's redirect has no amount.
        gtag('event', 'conversion', {{ send_to: TO, transaction_id: id }});
      }}
      function poll() {{
        tries++;
        fetch(API + encodeURIComponent(id), {{ cache: 'no-store', credentials: 'omit' }})
          .then(function (r) {{ if (!r.ok) throw new Error('http ' + r.status); return r.json(); }})
          .then(function (d) {{
            if (d && d.cohort) cohort(d.cohort);
            if (d && (d.status === 'ready' || d.status === 'claimed' || d.status === 'extended')) adsConv(d);
            if (d && d.status === 'ready') return ready(d);
            if (d && (d.status === 'claimed' || d.status === 'extended')) return active(d);
            if (d && d.status === 'waiting' && tries < MAX) return setTimeout(poll, 2000);
            fallback();
          }})
          .catch(fallback);
      }}
      show('wait');
      poll();
      $('ty-copy').addEventListener('click', function () {{
        var b = this, code = $('ty-code').textContent, label = b.lastElementChild, old = label.innerHTML;
        function done() {{ label.textContent = 'Copied · 已复制'; b.classList.add('ok'); setTimeout(function () {{ label.innerHTML = old; b.classList.remove('ok'); }}, 2500); }}
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(code).then(done, pick); else pick();
        function pick() {{ var r = document.createRange(); r.selectNodeContents($('ty-code')); var s = getSelection(); s.removeAllRanges(); s.addRange(r); try {{ document.execCommand('copy') && done(); }} catch (e) {{}} }}
      }});
    }})();
    </script>
'''

def thank_you_page():
    """deploy/thank-you.html: where Stripe sends a customer after payment. Not indexed."""
    import re as _re
    h = page('thank-you', 'Thank you | Top Creation Media', 'Payment received. WhatsApp us for your invite code.', '', {}, ty_body)
    h = _re.sub(r'  <link rel="(canonical|alternate)"[^>]*>\n', '', h)
    h = h.replace('  <meta name="theme-color"', '  <meta name="robots" content="noindex">\n  <meta name="theme-color"', 1)
    return h.replace('<script type="application/ld+json">{}</script>\n', '')



# ---------------------------------------------------------------- installable app (PWA)
PWA_ICONS = [
    {'src': '/assets/app/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
    {'src': '/assets/app/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
    {'src': '/assets/app/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
]


def pwa_manifest(zh=False):
    pre = '/zh' if zh else ''
    sc = [('Academy Plans', '学院配套', '/membership'),
          ('AI Tools', 'AI 工具', '/ai-tools'), ('Insights', '营销文章', '/insights')]
    return {
        'id': pre + '/',
        'name': 'Top Creation Media',
        'short_name': 'TCM',
        'description': ('马来西亚 AI 营销公司：营销服务、AI 课程与会员。' if zh else
                        'AI marketing agency in Malaysia: marketing services, AI classes and membership.'),
        'lang': 'zh-Hans' if zh else 'en',
        'start_url': pre + '/?source=pwa',
        'scope': '/',
        'display': 'standalone',
        'orientation': 'portrait',
        'background_color': '#FFFFFF',
        'theme_color': '#07051A',
        'categories': ['business', 'education', 'productivity'],
        'icons': PWA_ICONS,
        'shortcuts': [{'name': z if zh else e, 'url': pre + u + '?source=pwa',
                       'icons': [{'src': '/assets/app/icon-192.png', 'sizes': '192x192'}]} for e, z, u in sc],
    }


OFFLINE_BODY = f'''    <section class="hero nf">
      <div class="wrap nf-wrap">
        <div class="eyebrow rise">Offline · 离线</div>
        <h1 class="h1 rise" style="animation-delay:.05s">You are offline. <span class="accent">We will be here.</span></h1>
        <p class="lede rise" style="animation-delay:.15s">Check your connection and try again. Pages you opened before still work.</p>
        <p class="lede rise nf-zh" lang="zh-Hans" style="animation-delay:.2s"><span class="nb">目前没有网络。</span><span class="nb">请检查连接后再试，</span><span class="nb">之前打开过的页面仍然可以看。</span></p>
        <div class="btn-row rise" style="animation-delay:.3s">
          <a class="btn btn-primary btn-lg" href="/" onclick="location.reload();return false">Try again · 重试 {{ARROW}}</a>
        </div>
      </div>
    </section>
'''


def build_pwa():
    import re as _re
    for name, zh in (('manifest.webmanifest', False), ('manifest-zh.webmanifest', True)):
        with open(os.path.join(OUT, name), 'w', encoding='utf8') as f:
            json.dump(pwa_manifest(zh), f, ensure_ascii=False, indent=2)
    h = page('offline', 'Offline | Top Creation Media', 'You are offline.', '', {}, OFFLINE_BODY.replace('{ARROW}', ARROW))
    h = _re.sub(r'  <link rel="(canonical|alternate)"[^>]*>\n', '', h)
    h = h.replace('  <meta name="theme-color"', '  <meta name="robots" content="noindex">\n  <meta name="theme-color"', 1)
    with open(os.path.join(OUT, 'offline.html'), 'w', encoding='utf8') as f:
        f.write(h.replace('<script type="application/ld+json">{}</script>\n', ''))


# ---------------------------------------------------------------- Scan Buddy payment links
def mark_sb_pay():
    """Marks every Scan Buddy payment link (MYR and SGD) with data-sb-pay. site.js adds the reseller reference
    (client_reference_id=rs_CODE) to these links only, so a reseller never earns on an AI Academy plan or the Masterclass.
    Every Stripe payment link also gets data-cur (MYR or SGD): site.js remembers the currency of the link a
    visitor taps, and the thank-you page reports the purchase in that currency (Stripe does not tell it)."""
    import glob, re as _re
    sb = {u for u in (PAY.get('sb_m'), PAY.get('sb_h'), PAY.get('sb_y'), PAY_SG.get('sb_m'), PAY_SG.get('sb_h'), PAY_SG.get('sb_y')) if u}
    cur = {u: 'MYR' for u in PAY.values() if u}
    cur.update({u: 'SGD' for u in PAY_SG.values() if u})
    n = 0
    for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
        h = open(f, encoding='utf8').read()
        new = h
        for u, c in cur.items():
            mark = f'href="{u}"' + (' data-sb-pay' if u in sb else '') + f' data-cur="{c}"'
            new = _re.sub(r'(?<![\w-])href="' + _re.escape(u) + r'"(?: data-sb-pay)?(?: data-cur="\w+")?', mark, new)
        if new != h:
            open(f, 'w', encoding='utf8').write(new)
            n += 1
    print(f'marked payment links on {n} pages')


# ---------------------------------------------------------------- last pass over every page
SMALL_W = 640   # phones get a 640px copy of any photo that is 1000px or wider


def polish_pages():
    """Every <img> gets its real width and height (no layout shift), async decoding, and, for big
    lazy-loaded photos, a 640px copy that phones download instead of the full-size file."""
    import glob
    import re as _re
    from PIL import Image
    size, made = {}, 0

    def real(src):
        f = os.path.join(OUT, src.split('?')[0].lstrip('/'))
        if f not in size:
            try:
                with Image.open(f) as im:
                    size[f] = im.size
            except Exception:
                size[f] = None
        return f, size[f]

    def small(f, wh):
        nonlocal made
        base, ext = os.path.splitext(f)
        if wh[0] < 1000 or ext not in ('.webp', '.jpg', '.jpeg') or base.endswith(f'-{SMALL_W}'):
            return None
        out = f'{base}-{SMALL_W}{ext}'
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(f):
            with Image.open(f) as im:
                im = im.resize((SMALL_W, round(wh[1] * SMALL_W / wh[0])), Image.LANCZOS)
                im.save(out, quality=80, **({'method': 6} if ext == '.webp' else {'optimize': True, 'progressive': True}))
            made += 1
        return os.path.basename(out)

    def img(m):
        tag = m.group(0)
        src = _re.search(r'\ssrc="([^"]+)"', tag)
        if not src or not src.group(1).startswith('/assets/'):
            return tag
        src = src.group(1)
        if 'decoding=' not in tag and 'fetchpriority="high"' not in tag:
            tag = tag[:-1] + ' decoding="async">'
        if src.split('?')[0].endswith('.svg'):
            return tag
        f, wh = real(src)
        if not wh:
            return tag
        for k, v in (('width', wh[0]), ('height', wh[1])):
            if _re.search(rf'\s{k}="\d+"', tag):
                tag = _re.sub(rf'(\s{k}=")\d+"', rf'\g<1>{v}"', tag, count=1)
            else:
                tag = tag[:-1] + f' {k}="{v}">'
        if 'loading="lazy"' in tag and 'srcset=' not in tag:
            name = small(f, wh)
            if name:
                q = src[len(src.split('?')[0]):]
                url = src.split('?')[0].rsplit('/', 1)[0] + '/' + name + q
                tag = tag[:-1] + f' srcset="{url} {SMALL_W}w, {src} {wh[0]}w" sizes="auto, (max-width:760px) 92vw, 50vw">'
        return tag

    files = glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True)
    for f in files:
        h = open(f, encoding='utf8').read()
        new = _re.sub(r'<img\b[^>]*>', img, h)
        if new != h:
            open(f, 'w', encoding='utf8').write(new)
    print(f'polished images on {len(files)} pages ({made} small copies made)')


if __name__ == '__main__':
    for fname, slug, title, desc, cur, ld, body, scripts in PAGES:
        os.makedirs(os.path.dirname(os.path.join(OUT, fname)), exist_ok=True)
        with open(os.path.join(OUT, fname), 'w', encoding='utf8') as f:
            f.write(page(slug, title, desc, cur, ld, body, scripts))
        print(f'wrote {fname:24} title={len(title):3} desc={len(desc):3}')
    # Unlisted Scan Buddy reseller pages (noindex, not in PAGES, so never in the sitemap or llms.txt): tools/blocks_reseller.py
    rsl_slugs = []
    for lang, rg in RSL_PAGES:
        slug = ('sg/' if rg is SG else '') + RSL_SLUG
        rsl_slugs.append(slug)
        os.makedirs(os.path.dirname(os.path.join(OUT, slug)), exist_ok=True)
        with open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf8') as f:
            f.write(rsl_page(lang, rg))
        print(f'wrote {slug}.html (unlisted)')
    with open(os.path.join(OUT, KL_SLUG + '.html'), 'w', encoding='utf8') as f:
        f.write(kl_page())
    print(f'wrote {KL_SLUG}.html (unlisted)')
    import sys
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'i18n'))
    import build_zh
    build_zh.ZH.update(INS.PAIRS)
    for _k, _z in KW_PAIRS:   # a key-word piece must keep its own Chinese (a later Z() with the same English would replace it)
        assert INS.PAIRS[_k] == _z, f'key-word piece {_k!r} is registered twice with different Chinese'
    build_zh.PAGES.update(slug for _, slug, *_ in INSIGHT_PAGES + SG_PAGES + SEO_PAGES)
    build_zh.PAGES.update(rsl_slugs)
    build_zh.PAGES.add(KL_SLUG)
    for k, (have, mine) in RSL_ZH_KEPT.items():
        print(f'reseller pages keep the site Chinese for {k!r}: {have} (not {mine})')
    build_zh.build_all()
    os.makedirs(os.path.join(OUT, 'ms'), exist_ok=True)
    with open(os.path.join(OUT, MS_SLUG + '.html'), 'w', encoding='utf8') as f:
        f.write(ms_scan_buddy_page())
    print('wrote ms/scan-buddy.html')
    os.makedirs(os.path.join(OUT, 'ms', 'scan-buddy'), exist_ok=True)
    with open(os.path.join(OUT, 'ms', RSL_SLUG + '.html'), 'w', encoding='utf8') as f:
        f.write(rsl_page('ms', MY))
    print(f'wrote ms/{RSL_SLUG}.html (unlisted)')
    with open(os.path.join(OUT, '404.html'), 'w', encoding='utf8') as f:
        f.write(not_found_page())
    print('wrote 404.html')
    with open(os.path.join(OUT, 'thank-you.html'), 'w', encoding='utf8') as f:
        f.write(thank_you_page())
    build_seo_files(PAGES)
    print('wrote sitemap.xml, robots.txt, llms.txt')
    build_pwa()
    print('wrote manifest.webmanifest, manifest-zh.webmanifest, offline.html')
    mark_sb_pay()
    sb_flag_h1()
    polish_pages()
    # Singapore price guard (tools/sg_guard.py): browser guard on every Malaysian price page, the geo redirects in
    # vercel.json, and the coverage and Singapore-clean checks. Last, so it sees every page as it is deployed.
    import sg_guard
    sg_guard.apply(OUT, ROOT, pay_my=[u for u in PAY.values() if u])
