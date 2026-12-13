"""Builds the Chinese site (deploy/zh/*.html) from the English pages and tools/i18n/zh.json.

Every visible text, alt/aria-label/title, meta description, JSON-LD FAQ text and
WhatsApp message is looked up in zh.json (English -> 中文). Internal links get
the /zh prefix, so the Chinese visitor stays in Chinese. A string missing from
zh.json stays in English and is listed when the build runs: add it to zh.json.
Run through tools/build_site.py, which calls build_all() after the English pages.
"""
import glob
import html
import json
import os
import re
from html.parser import HTMLParser
from urllib.parse import quote, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'deploy')
ZH = json.load(open(os.path.join(HERE, 'zh.json'), encoding='utf8'))
TEXT_ATTRS = {'alt', 'aria-label', 'title', 'data-alt'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
PAGES = {'', 'ai-tools', 'marketing-services', 'marketing-classes', 'ai-classes', 'portfolio', 'scan-buddy', 'ai-video', 'membership', 'webinar', 'insights', 'terms', 'privacy'}
missing = set()
# On the Singapore pages (/zh/sg...) the Live Class is 3 months in person + 3 months online, so its Chinese name
# is 线下＋线上实战班. Malaysian pages keep 线下实战班. build_all() switches this on per file.
SG_NAMES = [('线下实战班', '线下＋线上实战班')]
sg_page = False
# Drop the licensed 字由点字玄真宋 web font here to use it on every Chinese page:
FONT_FILE = 'tcm-xuanzhen-song.woff2'


def tr(s):
    key = ' '.join(s.split())
    if not key or not any(c.isalpha() and c.isascii() for c in key):
        return s
    if re.fullmatch(r'S\$[\d,.]*', key):   # a Singapore-dollar amount reads the same in Chinese
        return s
    if key in ZH:
        z = ZH[key]
        if sg_page:
            for a, b in SG_NAMES:
                z = z.replace(b, '\0').replace(a, b).replace('\0', b)
        # Chinese needs no space beside CJK text or punctuation; a space there shows as a gap.
        lead = '' if not z[:1].isascii() else s[:len(s) - len(s.lstrip())]
        trail = '' if not z[-1:].isascii() else s[len(s.rstrip()):]
        return lead + z + trail
    missing.add(key)
    return s


def zh_href(v):
    """/x -> /zh/x for page links; assets, scripts and external links stay."""
    if not v.startswith('/') or v.startswith('//') or v.startswith('/zh/') or v == '/zh':
        return v
    path, _, frag = v.partition('#')
    slug = path.strip('/')
    if slug not in PAGES:
        return v
    return '/zh/' + slug + ('#' + frag if frag else '') if slug else '/zh/' + ('#' + frag if frag else '')


def zh_wa(v):
    if 'wa.me' in v and 'text=' in v:
        head, msg = v.split('text=', 1)
        return head + 'text=' + quote(tr(unquote(msg)))
    return v


def ld(o):
    if isinstance(o, dict):
        return {k: (tr(v) if k in ('name', 'text', 'description') and isinstance(v, str)
                    else zh_href_abs(v) if k in ('url', 'item') and isinstance(v, str) else ld(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [ld(v) for v in o]
    return o


def zh_href_abs(v):
    site = 'https://www.topcreationmedia.com/'
    if v.startswith(site):
        slug = v[len(site):].split('#')[0].strip('/')
        if slug in PAGES:
            return site + 'zh/' + slug
    return v


class Tr(HTMLParser):
    def __init__(self, en_path):
        super().__init__(convert_charrefs=True)
        self.out, self.stack, self.en_path = [], [], en_path
        self.in_switch = False

    def handle_decl(self, d):
        self.out.append(f'<!{d}>')

    def handle_comment(self, d):
        self.out.append(f'<!--{d}-->')

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        new = []
        meta_text = tag == 'meta' and (a.get('name') in ('description', 'twitter:title', 'twitter:description')
                                       or a.get('property') in ('og:title', 'og:description', 'og:image:alt'))
        share_img = tag == 'meta' and (a.get('property') == 'og:image' or a.get('name') == 'twitter:image')
        switch = 'data-lang-switch' in a
        for k, v in attrs:
            if v is None:
                new.append(k)
                continue
            if tag == 'html' and k == 'lang':
                v = 'zh-Hans'
            elif k in TEXT_ATTRS or k.startswith('data-l-'):   # data-l-*: text labels used by page scripts
                v = tr(v)
            elif k == 'content' and meta_text:
                v = tr(v)
            elif k == 'content' and share_img:      # share-preview image with Chinese text
                v = v.replace('.jpg', '-zh.jpg')
            elif k == 'content' and a.get('property') == 'og:locale':
                v = 'zh_SG' if v == 'en_SG' else 'zh_CN'
            elif k == 'content' and a.get('property') == 'og:locale:alternate':
                v = 'en_US'
            elif k == 'content' and a.get('property') == 'og:url':
                v = zh_href_abs(v)
            elif k == 'href' and switch:
                v = self.en_path
            elif k == 'hreflang' and switch:
                v = 'en-SG' if v.endswith('-SG') else 'en'
            elif k == 'lang' and switch:
                v = 'en'
            elif k == 'href' and tag == 'link' and a.get('rel') == 'canonical':
                v = zh_href_abs(v)
            elif k == 'href' and tag == 'link' and 'fonts.googleapis.com/css2' in v:
                v = v.replace('&display=swap', '&family=Noto+Sans+SC:wght@400;500;700&display=swap')
            elif k == 'href' and tag == 'link' and a.get('rel') == 'manifest':
                v = '/manifest-zh.webmanifest'
            elif k == 'href' and tag == 'link':
                pass
            elif k == 'href':
                v = zh_wa(zh_href(v))
            new.append(f'{k}="{html.escape(v, quote=True)}"')
        self.out.append(f'<{tag}' + ''.join(' ' + x for x in new) + '>')
        if switch:
            self.in_switch = True
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        # Self-closing tags (SVG <path/>, <circle/>, <rect/>) must stay self-closing, or later shapes
        # become children of the first one and are not drawn.
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.out[-1] = self.out[-1][:-1] + '/>'
            if self.stack and self.stack[-1] == tag:
                self.stack.pop()

    def handle_endtag(self, tag):
        if tag == 'head' and os.path.exists(os.path.join(OUT, 'assets', 'fonts', FONT_FILE)):
            # Licensed Chinese display font, used first when its web font file is present.
            self.out.append(f'<link rel="preload" href="/assets/fonts/{FONT_FILE}" as="font" type="font/woff2" crossorigin>'
                            f'<style>@font-face{{font-family:"TCM XuanZhen Song";src:url(/assets/fonts/{FONT_FILE}) format("woff2");font-display:swap}}</style>')
        if tag == 'a':
            self.in_switch = False
        while self.stack:
            if self.stack.pop() == tag:
                break
        self.out.append(f'</{tag}>')

    def handle_data(self, d):
        top = self.stack[-1] if self.stack else ''
        if top == 'script':
            if '"@context"' in d:
                d = json.dumps(ld(json.loads(d)), ensure_ascii=False)
            self.out.append(d)
        elif top == 'style':
            self.out.append(d)
        elif self.in_switch:
            self.out.append(d.replace('中文', 'EN'))
        else:
            t = tr(d)
            # Chinese headings read cleaner without a closing 。 (it also pushes centred lines off-centre)
            if any(x in ('h1', 'h2', 'h3') for x in self.stack) and t.rstrip().endswith('。'):
                t = t.rstrip()[:-1]
            self.out.append(phrase_wrap(t, self.stack))


CJK_PUNCT = '，。、：；？！'


def phrase_wrap(t, stack):
    """Lets a Chinese line break only after punctuation: each short clause is kept whole (nowrap)."""
    esc = html.escape(t, quote=False)
    if not any('\u4e00' <= c <= '\u9fff' for c in t):
        return esc
    if any(x in ('h1', 'h2', 'h3') for x in stack):
        limit = 9
    elif any(x in ('p', 'li', 'td', 'figcaption') for x in stack):
        limit = 15
    else:
        return esc
    parts, cur = [], ''
    closers = '”’」』）)'
    for i, c in enumerate(t):
        cur += c
        nxt = t[i + 1] if i + 1 < len(t) else ''
        # Cut after punctuation, but keep a closing quote or bracket with it (it may not start a line).
        if (c in CJK_PUNCT or (c in closers and cur[:-1][-1:] in CJK_PUNCT)) and nxt not in closers:
            parts.append(cur); cur = ''
    if cur:
        parts.append(cur)
    def width(x):  # a Latin letter is about half a Chinese character wide
        return sum(1 if ord(c) > 0x2e80 else .55 for c in x.strip())
    # Browsers treat curly quotes as "never break here"; <wbr> after a closing quote restores a break point.
    def wrap(x):
        # Spaces stay outside the nowrap span, so the line can still break there.
        core = x.strip()
        lead, trail = x[:len(x) - len(x.lstrip())], x[len(x.rstrip()):]
        inner = f'<span class="nb">{html.escape(core, quote=False)}</span>' if 1.5 <= width(core) <= limit else html.escape(core, quote=False)
        return lead + inner + trail + ('<wbr>' if core[-1:] in '”’' else '')
    return ''.join(wrap(x) for x in parts)


HEADING = re.compile(r'(<(h[1-3])\b[^>]*>)(.*?)(</\2>)', re.S)
_HP_END = re.compile(r'(?:</span>|<wbr>)*')


def hang_punct(m):
    """Optical centring for headlines. A full-width mark (，。？) is half ink, half blank: when it ends a centred
    line, the line looks pushed to the left. Each mark in a heading goes into span.hp, which CSS pulls back by half
    a character, so only the ink counts. Inside a heading a plain space follows it: the space gives the half back
    when the text runs on, and disappears when the line breaks there (so the mark then hangs at the line end)."""
    body = m.group(3)
    if not any(c in body for c in CJK_PUNCT):
        return m.group(0)
    out, pos = [], 0
    for t in re.finditer(r'<[^>]+>|[^<]+', body):
        tok = t.group(0)
        if tok[0] == '<':
            out.append(tok)
            continue
        end = t.end()
        buf = []
        for i, c in enumerate(tok):
            if c not in CJK_PUNCT:
                buf.append(c)
                continue
            buf.append(f'<span class="hp">{c}</span>')
            rest = tok[i + 1:]
            if rest.strip():                      # more text in the same run
                if not rest[:1].isspace() and rest[:1] not in '”’」』）)':
                    buf.append(' ')
            elif not rest:                        # the mark closes this run: is anything left in the heading?
                after = body[end:]
                tail = after[_HP_END.match(after).end():]
                if re.sub(r'<[^>]+>|\s+', '', tail):
                    buf.append('\x00')           # marker: put the space after the closing tags
        out.append(''.join(buf))
    s = ''.join(out)
    s = re.sub(r'\x00((?:</span>|<wbr>)*)(\s?)', lambda k: k.group(1) + ' ', s)
    s = s.replace('<span class="zh-p"><span class="hp">', '<span class="zh-p hp">').replace('</span></span> <span class="accent">', '</span> <span class="accent">') if 'zh-p' in s else s
    return m.group(1) + s + m.group(4)


def build_all():
    global sg_page
    os.makedirs(os.path.join(OUT, 'zh'), exist_ok=True)
    missing.clear()
    files = sorted(glob.glob(os.path.join(OUT, '*.html')) + glob.glob(os.path.join(OUT, 'insights', '*.html')) + glob.glob(os.path.join(OUT, 'sg', '*.html'))
                   + glob.glob(os.path.join(OUT, 'scan-buddy', '*.html')) + glob.glob(os.path.join(OUT, 'sg', 'scan-buddy', '*.html')) + glob.glob(os.path.join(OUT, 'tools', '*.html')))   # unlisted reseller pages
    for f in files:
        name = os.path.relpath(f, OUT)
        if name in ('404.html', 'thank-you.html', 'offline.html'):   # one bilingual 404 page, served by Vercel for any unknown path
            continue
        slug = '' if name == 'index.html' else name[:-5]
        sg_page = slug == 'sg' or slug.startswith('sg/')
        p = Tr('/' + slug)
        p.feed(open(f, encoding='utf8').read())
        p.close()
        os.makedirs(os.path.dirname(os.path.join(OUT, 'zh', name)), exist_ok=True)
        with open(os.path.join(OUT, 'zh', name), 'w', encoding='utf8') as w:
            # A comma before the coloured phrase is hidden when that phrase drops to its own line (phones).
            out = ''.join(p.out).replace('，<span class="accent">', '<span class="zh-p">，</span><span class="accent">')
            out = out.replace('，</span><span class="accent">', '</span><span class="zh-p">，</span><span class="accent">')
            # Keep the last four Chinese characters of a paragraph together, so no line ends with one or two orphans.
            out = re.sub(r'([\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]{4})</p>', r'<span class="nb">\1</span></p>', out)
            if not re.match(r'(sg/)?(privacy|terms)', slug) and 'reseller' not in slug:   # legal pages keep their text untouched (left-aligned headings anyway)
                out = HEADING.sub(hang_punct, out)
            w.write(out)
    if missing:
        print(f'zh: {len(missing)} strings not in tools/i18n/zh.json (kept in English):')
        for m in sorted(missing):
            print('   ', m[:110])
    else:
        print('zh: all strings translated')


if __name__ == '__main__':
    build_all()
