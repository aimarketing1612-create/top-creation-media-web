"""Singapore price guard: a visitor in Singapore never sees TCM's Malaysian (RM) prices.

One table, used by both layers:
  * server: deploy/vercel.json (and the repository-root vercel.json) get one temporary (307) redirect per guarded
    page, with `has: x-vercel-ip-country = SG`. Malaysians, other countries and crawlers outside Singapore are
    untouched; query strings pass through (Vercel keeps them on redirects).
  * browser: every guarded page gets a tiny inline script in <head> that asks /api/geo (or reads the answer cached
    for the session as sessionStorage 'tcm-geo', the key site.js already uses) and, for Singapore, replaces the page
    with its Singapore twin, keeping ?query and #hash. Until the answer is known, the RM prices (wrapped by the build
    in <span class="rmp">, plus the .plan-price and .nc-price boxes) are invisible; they show as soon as the country is known not
    to be Singapore, or after 1.5 s at most. Without JavaScript nothing is hidden (the server layer covers that).

Which pages are guarded: every page outside the Singapore edition that shows one of TCM's own prices in ringgit
(price lists, plan cards, "from RM250 a month" boxes, JSON-LD offers in MYR). Rule for articles: an RM amount that
is only a market cost (an ad budget, an agency fee, a voucher) does not guard a page by itself, but every article
that also quotes a TCM price (the product box at the end of most articles) is guarded like a price page.
The build fails when a page with an RM price is neither guarded nor allow-listed with a reason.

Singapore is English and Chinese only (there is no /ms/sg edition): Malay pages lead to the English Singapore page.
"""
import glob
import json
import os
import re

# Malaysian page (clean path without the leading slash, '' = home) -> Singapore page shown instead.
GUARD_EN = {
    '': 'sg',
    'ai-tools': 'sg',
    'ai-classes': 'sg/ai-classes',
    'kl-class': 'sg/ai-classes',                     # unlisted order page for the Kuala Lumpur in-person class (RM prices)
    'marketing-services': 'sg/marketing-services',   # done-for-you packages in RM (tools/blocks_dfy.py)
    'membership': 'sg/membership',
    'scan-buddy': 'sg/scan-buddy',
    'scan-buddy/restaurant': 'sg/scan-buddy',
    'scan-buddy/salon': 'sg/scan-buddy',
    'scan-buddy/car-wash': 'sg/scan-buddy',
    'scan-buddy/spa': 'sg/scan-buddy',
    'scan-buddy/retail': 'sg/scan-buddy',
    'scan-buddy/reseller': 'sg/scan-buddy',          # no reseller programme in Singapore
    'tools/google-review-qr': 'sg/scan-buddy',       # free QR tool, sells Scan Buddy in RM
    'terms': 'sg/terms',
    # Insights articles that quote a TCM price: Scan Buddy articles -> Scan Buddy, AI and marketing articles -> AI course
    'insights/get-more-google-reviews-malaysia': 'sg/scan-buddy',
    'insights/google-review-qr-code': 'sg/scan-buddy',
    'insights/digital-stamp-card-malaysia': 'sg/scan-buddy',
    'insights/what-is-notebooklm': 'sg/ai-classes',
    'insights/what-is-perplexity-ai': 'sg/ai-classes',
    'insights/what-is-heygen': 'sg/ai-classes',
    'insights/what-is-claude-ai': 'sg/ai-classes',
    'insights/chatgpt-vs-gemini-vs-claude': 'sg/ai-classes',
    'insights/kling-ai-veo-3-product-video': 'sg/ai-classes',
    'insights/marketing-cost-malaysia': 'sg/ai-classes',
    'insights/meta-ads-manager-guide': 'sg/ai-classes',
    'insights/facebook-ads-vs-google-ads-malaysia': 'sg/ai-classes',
    'insights/canva-ai-for-business': 'sg/ai-classes',
    'insights/what-is-an-ai-agent': 'sg/ai-classes',
    'insights/whatsapp-chatbot-malaysia': 'sg/ai-classes',
    'insights/ai-automation-small-business-malaysia': 'sg/ai-classes',
    'insights/what-is-n8n': 'sg/ai-classes',
    'insights/whatsapp-business-app-vs-api-malaysia': 'sg/ai-classes',
    'insights/ai-content-calendar-malaysia': 'sg/ai-classes',
    'insights/xiaohongshu-marketing-malaysia': 'sg/ai-classes',
    'insights/chatgpt-for-small-business-malaysia': 'sg/ai-classes',
    'insights/google-ads-small-business-malaysia': 'sg/ai-classes',
    'insights/google-ads-keywords-negative-keywords-malaysia': 'sg/ai-classes',
    'insights/ai-chinese-english-malay-content-malaysia': 'sg/ai-classes',
    'insights/facebook-instagram-ads-budget-malaysia': 'sg/ai-classes',
    'insights/ai-prompts-for-business-malaysia': 'sg/ai-classes',
    'insights/ai-marketing-small-business-malaysia': 'sg/ai-classes',
    'insights/google-business-profile-malaysia': 'sg/scan-buddy',
}
# Bahasa Melayu pages: Singapore has no Malay edition, so they lead to the English Singapore page.
GUARD_MS = {
    'ms/scan-buddy': 'sg/scan-buddy',
    'ms/scan-buddy/reseller': 'sg/scan-buddy',
}
# Pages with an "RM" amount that is not a TCM price, so they stay open to everyone.
ALLOW = {
}
RM_CARDS = {'membership', 'membership-zh', 'scan-buddy', 'scan-buddy-zh', 'scan-buddy-ms'}
# Files that are not pages: reported, never redirected.
ALLOW_FILES = {
    'llms.txt': 'plain-text summary for AI assistants (llmstxt.org); it labels the ringgit prices "Malaysia" and links the '
                'Singapore pages; not a page people browse to',
}


def guard_map():
    """Every guarded path (en, zh, ms) -> its Singapore path."""
    m = {}
    for my, sg in GUARD_EN.items():
        m[my] = sg
        m['zh' if my == '' else 'zh/' + my] = 'zh/' + sg
    m.update(GUARD_MS)
    return m


def file_path(slug):
    """'' -> index.html, 'zh' -> zh/index.html, 'a/b' -> a/b.html"""
    return 'index.html' if slug == '' else 'zh/index.html' if slug == 'zh' else slug + '.html'


def slug_of(rel):
    rel = rel.replace(os.sep, '/')
    if rel == 'index.html':
        return ''
    if rel.endswith('/index.html'):
        return rel[:-len('/index.html')]
    return rel[:-5] if rel.endswith('.html') else rel


def is_sg_slug(slug):
    return slug in ('sg', 'zh/sg') or slug.startswith(('sg/', 'zh/sg/', 'ms/sg'))


RM_RE = re.compile(r'RM\s?\d|>RM<|"priceCurrency":\s*"MYR"')
RM_TEXT = re.compile(r'RM\s?\d(?:[\d,.]*\d)?')
SPLIT_RM = re.compile(r'<span class="(?!plan-cur)[\w-]*">RM</span>\d(?:[\d,.]*\d)?')
RAW = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<template\b.*?</template>|<textarea\b.*?</textarea>|<title\b.*?</title>|<!--.*?-->|<[^>]+>)', re.S | re.I)


def sources(slug):
    """Request paths that serve a page, for the redirect rules (bare, .html and trailing-slash forms)."""
    if slug == '':
        return ['/', '/index', '/index.html']
    if slug == 'zh':
        return ['/zh', '/zh/', '/zh/index', '/zh/index.html']
    return ['/' + slug, '/' + slug + '/', '/' + slug + '.html']


GEO_HAS = [{'type': 'header', 'key': 'x-vercel-ip-country', 'value': 'SG'}]


def redirects():
    out = []
    for my, sg in sorted(guard_map().items()):
        for s in sources(my):
            out.append({'source': s, 'has': GEO_HAS, 'destination': '/' + sg, 'permanent': False})
    return out


def _is_geo(r):
    return any(h.get('key', '').lower() == 'x-vercel-ip-country' for h in r.get('has', []))


def write_vercel(paths):
    """Replace the geo-redirect block (every rule matching x-vercel-ip-country) in each vercel.json; the rest is kept."""
    new = redirects()
    for p in paths:
        raw = open(p, encoding='utf8').read()
        d = json.loads(raw)
        d['redirects'] = [r for r in d.get('redirects', []) if not _is_geo(r)] + new
        txt = json.dumps(d, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else '')
        if txt != raw:
            open(p, 'w', encoding='utf8').write(txt)
    return len(new)


def head_snippet(to):
    """Inline <head> guard. ES5, no storage beyond the session's country answer."""
    return ('<meta name="tcm-sg-to" content="' + to + '">\n'
            '  <style>.rmp{display:contents}html[data-geo-hold] .rmp,html[data-geo-hold] .plan-price,html[data-geo-hold] .nc-price{visibility:hidden}</style>\n'
            '  <script>(function(d,to){var c=null,t;try{c=sessionStorage.getItem("tcm-geo")}catch(e){}'
            'function go(){d.setAttribute("data-geo-hold","");window.__tcmSgGo=1;location.replace(to+location.search+location.hash)}'
            'function lift(){clearTimeout(t);d.removeAttribute("data-geo-hold")}'
            'if(c==="SG"){go();return}if(c!==null||!window.fetch)return;'
            'd.setAttribute("data-geo-hold","");t=setTimeout(lift,1500);'
            'window.__tcmGeo=fetch("/api/geo",{credentials:"omit"}).then(function(r){return r.ok?r.json():null}).then(function(j){'
            'var k=j&&typeof j.country==="string"?j.country.toUpperCase().slice(0,2):"";if(j)try{sessionStorage.setItem("tcm-geo",k)}catch(e){}'
            'if(k==="SG")go();else lift();return k},function(){lift();return ""})'
            '})(document.documentElement,' + json.dumps(to) + ')</script>\n  ')


def wrap_rm(html):
    """Wrap every RM amount in the page's visible text in <span class="rmp"> (hidden until the country is known)."""
    i = html.find('<body')
    head, body = html[:i], html[i:]
    body = SPLIT_RM.sub(lambda m: '<span class="rmp">' + m.group(0) + '</span>', body)   # <span class="x">RM</span>75
    parts = RAW.split(body)
    for n in range(0, len(parts), 2):   # even items are text between tags
        parts[n] = RM_TEXT.sub(lambda m: '<span class="rmp">' + m.group(0) + '</span>', parts[n])
    return head + ''.join(parts)


def visible_rm_left(html):
    """RM amounts still visible while the guard holds (should be none)."""
    body = html[html.find('<body'):]
    body = re.sub(r'<span class="rmp"><span class="[\w-]*">RM</span>[\d,.]+</span>', '', body)
    body = re.sub(r'<span class="rmp">.*?</span>', '', body)
    body = re.sub(r'<div class="plan-price">.*?</div>', '', body, flags=re.S)
    body = re.sub(r'<p class="nc-price[^"]*">.*?</p>', '', body, flags=re.S)
    body = re.sub(r'<(script|style|template|textarea)\b.*?</\1>', '', body, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', '', body)
    return re.findall(r'.{0,30}(?:RM\s?\d|RM$).{0,20}', text, re.M)


def apply(out, root, pay_my=()):
    """Inject the browser guard, write the redirect rules, check coverage and the Singapore pages. Fails the build
    (SystemExit) on any gap."""
    gm = guard_map()
    errors, rows = [], []
    files = sorted(os.path.relpath(f, out) for f in glob.glob(os.path.join(out, '**', '*.html'), recursive=True))
    present = {slug_of(f) for f in files}
    for my, sg in sorted(gm.items()):
        if my not in present:
            errors.append(f'guarded page /{my} does not exist')
        if sg not in present:
            errors.append(f'Singapore target /{sg} of /{my} does not exist')
        if sg in gm:
            errors.append(f'redirect loop: /{sg} is itself guarded')
    for rel in files:
        slug = slug_of(rel)
        f = os.path.join(out, rel)
        h = open(f, encoding='utf8').read()
        if is_sg_slug(slug):
            continue
        has = bool(RM_RE.search(h))
        if slug in gm:
            if 'name="tcm-sg-to"' not in h:
                h = wrap_rm(h)
                anchor = '<link rel="stylesheet" href="/site.css">'
                if anchor not in h:
                    errors.append(f'/{slug}: no site.css link to put the guard before')
                    continue
                h = h.replace(anchor, head_snippet('/' + gm[slug]) + anchor, 1)
                open(f, 'w', encoding='utf8').write(h)
            left = visible_rm_left(h)
            if left:
                errors.append(f'/{slug}: RM shown while the guard holds: {left[:3]}')
            rows.append(('/' + slug, '/' + gm[slug], 'guarded' if has else 'guarded (no RM today)'))
        elif has:
            if slug in ALLOW:
                rows.append(('/' + slug, '-', 'allowed: ' + ALLOW[slug]))
            else:
                errors.append(f'/{slug} shows an RM price but is neither guarded nor allowed (tools/sg_guard.py)')
    for name, why in ALLOW_FILES.items():
        p = os.path.join(out, name)
        if os.path.exists(p) and RM_RE.search(open(p, encoding='utf8').read()):
            rows.append(('/' + name, '-', 'allowed file: ' + why))
    # share-preview cards that print an RM price: only guarded pages may use them (checked by eye: membership.jpg
    # says RM350/RM3,000, scan-buddy.jpg says RM99)
    for rel in files:
        slug = slug_of(rel)
        if is_sg_slug(slug) or slug in gm:
            continue
        m = re.search(r'og:image" content="[^"]*/og/([\w-]+)\.jpg', open(os.path.join(out, rel), encoding='utf8').read())
        if m and m.group(1) in RM_CARDS:
            errors.append(f'/{slug} is open to Singapore but its share card {m.group(1)}.jpg shows an RM price')
    errors += check_sg_clean(out, files, gm, pay_my)
    n = write_vercel([os.path.join(out, 'vercel.json'), os.path.join(root, 'vercel.json')])
    print('Singapore price guard:')
    for a, b, c in rows:
        print(f'  {a:46} -> {b:22} {c}')
    print(f'  {sum(1 for r in rows if r[2].startswith("guarded"))} pages guarded, {n} redirect rules (x-vercel-ip-country = SG)')
    if errors:
        raise SystemExit('Singapore price guard FAILED:\n  ' + '\n  '.join(errors))
    print('sg guard: every RM page covered, Singapore pages clean')


def check_sg_clean(out, files, gm, pay_my):
    """Singapore pages: no RM or MYR, no Malaysian payment link, and no link into a guarded Malaysian page."""
    errors = []
    for rel in files:
        slug = slug_of(rel)
        if not is_sg_slug(slug):
            continue
        h = open(os.path.join(out, rel), encoding='utf8').read()
        if RM_RE.search(h) or 'MYR' in h:
            m = re.search(r'.{0,40}(RM\s?\d|>RM<|MYR).{0,20}', h)
            errors.append(f'/{slug} contains ringgit: {m.group(0) if m else ""!r}')
        for u in pay_my:
            if u and u in h:
                errors.append(f'/{slug} contains the Malaysian payment link {u}')
        for href in re.findall(r'href="(/[^"]*)"', h):
            p = href.split('#')[0].split('?')[0].strip('/')
            p = p[:-5] if p.endswith('.html') else p
            p = '' if p == 'index' else 'zh' if p == 'zh/index' else p
            if p in gm:
                errors.append(f'/{slug} links to the guarded Malaysian page {href}')
    return errors
