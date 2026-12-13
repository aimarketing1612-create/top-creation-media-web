# Scan Buddy product page (/scan-buddy). exec'd inside build_site.py after blocks_v2.py, so
# Z(), esc(), head(), wa(), arches(), tool_switch(), faq_section(), cta(), sb_plans(), PAY,
# SB and CHECKOUT are available. Each Z(en, zh) registers its Chinese for the /zh build.
# Screenshots in /assets/sb/ are real Scan Buddy pages (demo shop "Kopi Luna"); the lifestyle
# photos were generated with TopView and contain no text or logos.

SB_APP_URL = 'https://scan.topcreationmedia.com'
SB_REGISTER = SB_APP_URL + '/merchant/register'


def _same(s):
    """Text shown as-is on both language pages (e.g. a staff script in its own language)."""
    return Z(s, s)


# Bump when the sb-ui-* screenshots are re-captured: images are cached for a week (and cache-first in sw.js).
SHOT_V = '2'


def _shot(name, alt, cls='', eager=False):
    """A real product screenshot in the page's language (both are in the HTML; CSS shows one)."""
    load = 'eager' if eager else 'lazy'
    return ''.join(
        f'<img class="l-{L} {cls}" src="/assets/sb/sb-ui-{name}-{L}.webp?v={SHOT_V}" alt="{esc(alt)}" width="780" height="1560" loading="{load}" decoding="async">'
        for L in ('en', 'zh'))


def _phone(inner, cls=''):
    return f'<div class="sbx-phone {cls}"><span class="sbx-notch" aria-hidden="true"></span><div class="sbx-screen">{inner}</div></div>'


def _photo(name, alt, w=1600, h=1060, cls=''):
    return f'<img class="sbx-photo {cls}" src="/assets/sb/sb-photo-{name}.webp" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


PLATFORMS_ROW = [('google', 'Google'), ('xiaohongshu', Z('Xiaohongshu', '小红书')), ('facebook', 'Facebook'), ('instagram', 'Instagram'),
                 ('tiktok', 'TikTok'), ('dianping', Z('Dianping', '大众点评'))]
SB_LOGO = os.path.exists(os.path.join(OUT, 'assets', 'sb', 'brand', 'scan-buddy-logo-dark.svg'))
ILLU = Z('Illustration', '示意图')


def _stars(n=5):
    return '<span class="sbr-stars" aria-hidden="true">' + '★' * n + '</span>'


def _rcard(rg=None):
    L = (lambda x: x) if (rg or MY) is MY else sg_copy
    """Google-style business profile card (illustrative numbers)."""
    bars = ''.join(f'<i style="height:{h}%"></i>' for h in (12, 18, 26, 35, 47, 60, 74, 88, 100))
    rev = ''.join(f'<li><b>{esc(n)}</b>{_stars()}<span>{esc(t)}</span></li>' for n, t in (
        ('Aisyah R.', Z('Smooth latte, not too sweet. Perfect quiet spot to work.', '拿铁顺滑不会太甜，很适合安静工作。')),
        ('Jason L.', Z('Friendly staff and the croissant was still warm.', '员工很亲切，可颂还是热的。'))))
    return f'''<div class="sbr-card sbr-g">
            <div class="sbr-g-top"><span class="sbr-logo-g" aria-hidden="true"></span><div><b>Luna Cafe</b><small>{esc(L(Z('Café · Kuala Lumpur', '咖啡店 · 吉隆坡')))}</small></div></div>
            <div class="sbr-g-rate"><strong>4.9</strong>{_stars()}<span class="sbr-count"><s>38</s> → <b>326</b> {esc(Z('reviews', '则评价'))}</span></div>
            <div class="sbr-bars" aria-hidden="true">{bars}</div>
            <ul class="sbr-revs">{rev}</ul>
          </div>'''


# Xiaohongshu feed illustration: real-looking café photos (supplied by TCM), demo shop "Luna Cafe".
XHS_NOTES = [
    ('caramel-latte', Z('My favourite caramel latte this month', '这个月最爱的焦糖拿铁 🧋'), Z('Iced caramel latte held in hand at Luna Cafe', 'Luna Cafe 的冰焦糖拿铁'), 'Yuki', '2.1k', 'a'),
    ('klcc-latte', Z('Hidden-gem café with a KLCC view', '吉隆坡看双子塔的宝藏咖啡店'), Z('Latte with heart latte art by a window with a view of the Petronas Twin Towers', '窗边的爱心拉花拿铁，窗外是双子塔'), 'Mei Ling', '3.4k', 'b'),
    ('croissant', Z('Flaky croissant heaven', '可颂酥到掉渣 🥐'), Z('Butter croissant and latte on a wooden table', '木桌上的牛油可颂和拿铁'), 'Aisyah', '1.8k', 'c'),
    ('storefront', Z('So photogenic at the door', '门口超好出片 📸'), Z('Luna Cafe storefront with warm lights and outdoor seats', 'Luna Cafe 门口，暖色灯光和户外座位'), 'Jason', '986', 'd'),
    ('work-corner', Z('A quiet corner to work', '适合办公的安静角落 💻'), Z('Laptop, notebook and black coffee on a marble table in a calm café corner', '安静角落的大理石桌上，有电脑、笔记本和黑咖啡'), 'Priya', '1.2k', 'e'),
    ('sunny-latte', Z('Sunny latte time', '阳光拿铁时光 ☀️'), Z('Smiling customer enjoying a latte in the sunlight', '在阳光下享受拿铁的顾客'), 'Wen', '742', 'f'),
]


def _notes(n, rg=None):
    """Xiaohongshu-style note cards: photo, title, avatar + username, likes."""
    out = []
    notes = XHS_NOTES if (rg or MY) is MY else [x for x in XHS_NOTES if x[0] != 'klcc-latte']   # the Kuala Lumpur skyline stays on the Malaysian page
    for img, title, alt, user, likes, av in notes[:n]:
        out.append(f'''<li class="sbr-note"><img class="sbr-note-img" src="/assets/sb/xhs/xhs-{img}.webp" alt="{esc(alt)}" width="600" height="800" loading="lazy" decoding="async">
              <b>{esc(title)}</b><span class="sbr-note-meta"><span class="sbr-note-user"><i class="sbr-note-av sbr-note-av-{av}" aria-hidden="true">{esc(user[0])}</i>{esc(user)}</span><span class="sbr-note-like"><span aria-hidden="true">♥</span> {likes}</span></span></li>''')
    return ''.join(out)


def _xcard(rg=None, n=4):
    return f'''<div class="sbr-card sbr-x">
            <div class="sbr-x-top"><span class="sbr-dot sbr-dot-x" aria-hidden="true"></span><b>{esc(Z('Xiaohongshu notes', '小红书笔记'))}</b><span class="sbr-up">+48</span></div>
            <ul class="sbr-notes">{_notes(n, rg)}</ul>
          </div>'''


FOLLOWS = [('facebook', 'Facebook', '1,240', '+386'), ('instagram', 'Instagram', '2,180', '+612'),
           ('tiktok', 'TikTok', '3,450', '+1.1k'), ('xiaohongshu', Z('Xiaohongshu', '小红书'), '1,020', '+298')]


def _fcard():
    rows = ''.join(f'<li><span class="sbr-dot sbr-dot-{k}" aria-hidden="true"></span><b>{esc(n)}</b><span class="sbr-num">{v}</span><span class="sbr-up">{u}</span></li>' for k, n, v, u in FOLLOWS)
    return f'''<div class="sbr-card sbr-f">
            <div class="sbr-f-top"><b>{esc(Z('Followers', '粉丝'))}</b><small>{esc(Z('last 90 days', '近 90 天'))}</small></div>
            <ul class="sbr-follow">{rows}</ul>
          </div>'''



# ------------------------------------------------ hero: three outcomes from one QR code, and the member card
# Small line icons drawn for the member card (24 x 24, same stroke as icon()).
_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
_GIFT = _SVG.format(w='2', d=ICON_PATHS['gift'])
_CHECK = _SVG.format(w='3', d='M5 12.5l4.5 4.5L19 7.5')


def sb_wins_html(items):
    """The three outcomes under the hero headline: (icon, title, detail)."""
    return '<ul class="sbx-wins rise" style="animation-delay:.2s">' + ''.join(
        f'<li>{icon(ic)}<div><b>{esc(t)}</b><span>{esc(d)}</span></div></li>' for ic, t, d in items) + '</ul>'


def sb_mcard_html(t, cls=''):
    """Member stamp card (illustration): 10 stamps, gift markers at 5 and 10, the product's default tiers.
    t: shop, label, r5, r10, alt."""
    done = 6
    cells = []
    for i in range(1, 11):
        gift, on = i in (5, 10), i <= done
        c = 'sbr-st' + (' is-on' if on else '') + (' is-gift' if gift else '')
        cells.append(f'<li class="{c}">{_GIFT if gift else (_CHECK if on else i)}</li>')
    return f'''<div class="sbr-card sbr-m {cls}" role="img" aria-label="{esc(t['alt'])}">
            <div class="sbr-m-top"><span class="sbr-m-ic" aria-hidden="true">{_GIFT}</span><div><b>{esc(t['shop'])}</b><small>{esc(t['label'])}</small></div><span class="sbr-up">{done} / 10</span></div>
            <ol class="sbr-stamps" aria-hidden="true">{''.join(cells)}</ol>
            <ul class="sbr-m-tiers" aria-hidden="true"><li><b>5</b><span>{esc(t['r5'])}</span></li><li><b>10</b><span>{esc(t['r10'])}</span></li></ul>
          </div>'''


def sb_member_html(t):
    """Membership section. t carries every string, so the Malay page reuses the same markup."""
    rows = ''.join(f'<li data-rv>{icon(ic)}<div><b>{esc(h)}</b><span>{esc(d)}</span></div></li>' for ic, h, d in t['rows'])
    perks = ''.join(f'<li class="sbm-perk sbm-perk-{k}">{icon(ic)}<div><small>{esc(a)}</small><b>{esc(b)}</b></div></li>' for k, ic, a, b in t['perks'])
    return f'''    <section class="tile sbm-tile" id="{t['id']}">
      <div class="wrap sbm">
        <div class="sbm-visual" data-rv>
          {sb_mcard_html(t['card'], 'sbr-m-lg')}
          <ul class="sbm-perks" aria-label="{esc(t['perks_label'])}">{perks}</ul>
          <span class="sbr-illu">{esc(t['illu'])}</span>
        </div>
        <div class="sbm-copy">
          <div data-rv>
            <div class="eyebrow">{esc(t['eyebrow'])}</div>
            <h2 class="h2">{esc(t['h_a'])} <span class="accent">{esc(t['h_b'])}</span></h2>
            <p class="lede">{kwh(t['lede'])}</p>
          </div>
          <ul class="sbm-list seq">{rows}</ul>
          <p class="sbm-rule" data-rv>{esc(t['rule'])}</p>
          <div class="btn-row" data-rv><a class="btn btn-primary" href="#plans">{esc(t['cta'])}</a></div>
        </div>
      </div>
    </section>'''


SB_EYEBROW = Z('Reviews · Followers · Membership', '好评 · 粉丝 · 会员')
# Keyword-led h1 (what shop owners search for); the slogan sits under it in the brand gradient.
SB_SLOGAN = Z('One QR code. More reviews, followers and repeat customers.', '一个二维码，带来更多好评、粉丝和回头客。')


def sb_h1(rg):
    if rg is MY:
        return Z('Google Review QR Code for Malaysian Shops', '马来西亚店家的 Google 好评二维码')
    return Z('Google Review QR Code for Singapore Shops', '新加坡店家的 Google 好评二维码')
SB_LEDE = Z('Scan Buddy Review QR, by Top Creation Media: customers scan, tap a few answers, and AI drafts a review in their own words for them to post. In the same few seconds they join your membership. No app to download.',
            'Scan Buddy 好评二维码，由 Top Creation Media 打造：顾客扫码、点选几个答案，AI 用他自己的话写好评价，由他自己发布。同样几秒钟，他就加入了你的会员。不用下载 App。')
SB_WINS = [
    ('star', Z('More real reviews', '更多真实好评'), Z('Google, Xiaohongshu, Facebook and more', 'Google、小红书、Facebook 等平台')),
    ('users', Z('More followers', '更多粉丝'), Z('Instagram, TikTok, Facebook and Xiaohongshu, in one tap', '一键关注 Instagram、TikTok、Facebook 和小红书')),
    ('gift', Z('More repeat customers', '更多回头客'), Z('Stamp-card membership: birthday treat, return-visit voucher, shop campaigns', '会员集章卡：生日礼、回访优惠券、店铺活动')),
]
SB_MCARD = dict(shop='Luna Cafe', label=Z('Member card', '会员卡'), r5=Z('Free coffee', '免费咖啡'), r10=Z('Free cake set', '免费蛋糕套餐'),
                alt=Z('Illustration of a Scan Buddy member card: 6 of 10 stamps collected, with a reward at 5 stamps and at 10 stamps', 'Scan Buddy 会员卡示意图：已集 6 个章（共 10 个），集满 5 个和 10 个章各有奖励'))
SB_MEMBER = dict(
    id='membership', card=SB_MCARD, illu=ILLU, perks_label=Z('Member perks', '会员福利'),
    perks=[('bday', 'cake', Z('Birthday treat', '生日礼'), Z('A free slice of cake', '免费蛋糕一片')),
           ('back', 'ticket', Z('Return-visit voucher', '回访优惠券'), Z('10% off the next visit', '下次到店享 9 折')),
           ('camp', 'calendar', Z('Happy hour', '欢乐时光'), Z('Weekdays, 3 to 5pm', '平日下午 3–5 点'))],
    eyebrow=Z('Membership · No app to download', '会员 · 不用下载 App'),
    h_a=Z('Bring customers back with', '用你自己的会员卡，'), h_b=Z('your own member card.', '让顾客一来再来。'),
    lede=KW('Customers join from the same QR page in seconds and *collect a digital stamp* on each visit. It all runs in the phone browser, so there is nothing to install.',
            '顾客在同一个扫码页面几秒钟就加入会员，每次到店*集一个电子印章*。全部在手机浏览器里完成，什么都不用安装。'),
    rows=[('coins', Z('Digital stamp card', '电子集章卡'), Z('One stamp per visit. New cards start with a free item at 5 stamps and a better reward at 10. Change them, or set up to 3 milestone rewards of your own.',
                                                        '每次到店盖一个章。新卡默认集满 5 个章送一件免费商品，集满 10 个章送更好的奖励。你可以随意修改，最多设定 3 个里程碑奖励。')),
          ('cake', Z('Birthday treat', '生日礼'), Z('Add a birthday treat for your members.', '为会员加上一份生日礼。')),
          ('ticket', Z('Return-visit voucher', '回访优惠券'), Z('A voucher that gives a customer a reason to come back.', '一张优惠券，给顾客一个再来的理由。')),
          ('calendar', Z('Shop campaigns', '店铺活动'), Z('Happy hour, weekday, limited-time and festival campaigns for your members.', '为会员设定欢乐时光、平日、限时和节日活动。'))],
    rule=Z('Rewards are for visits, never for reviews. Google does not allow rewards for reviews, so Scan Buddy keeps the two apart.', '奖励只给到店消费，从不用来换评价。Google 禁止以奖励换评价，所以 Scan Buddy 把两者分开。'),
    cta=Z('See plans', '查看配套'))


def sb_member():
    return sb_member_html(SB_MEMBER)


# ------------------------------------------------ social media tools for the shop's own accounts (festive posters, monthly
# post, Xiaohongshu templates, WhatsApp card). The posters are real Scan Buddy output for the demo shop "Kopi Luna"
# (address line removed); the post card is an illustration. Never promise auto-posting or results here: the owner copies
# and posts. The Google reply reminder is left out on purpose (its timing is only an estimate).
def sb_social_html(t):
    """t carries every string, so the Malay page reuses the same markup."""
    rows = ''.join(f'<li data-rv>{icon(ic)}<div><b>{esc(h)}</b><span>{esc(d)}</span></div></li>' for ic, h, d in t['rows'])
    fan = ''.join(f'<img src="/assets/sb/sb-fest-{k}.webp" alt="{esc(a)}" width="480" height="600" loading="lazy" decoding="async">' for k, a in t['posters'])
    p = t['post']
    lines = ''.join(f'<p>{esc(x)}</p>' for x in p['lines'])
    return f'''    <section class="tile sbs-tile" id="{t['id']}">
      <div class="wrap sbs">
        <div class="sbs-copy">
          <div data-rv>
            <div class="eyebrow">{esc(t['eyebrow'])}</div>
            <h2 class="h2">{esc(t['h_a'])} <span class="accent">{esc(t['h_b'])}</span></h2>
            <p class="lede">{kwh(t['lede'])}</p>
          </div>
          <ul class="sbm-list sbs-list seq">{rows}</ul>
          <p class="sbs-rule" data-rv>{esc(t['rule'])}</p>
        </div>
        <div class="sbs-visual" data-rv>
          <div class="sbs-fan">{fan}</div>
          <div class="sbr-card sbs-post" role="img" aria-label="{esc(p['alt'])}">
            <div class="sbs-post-top"><span class="sbr-dot sbr-dot-facebook" aria-hidden="true"></span><div><b>{esc(p['title'])}</b><small>{esc(p['sub'])}</small></div></div>
            <div class="sbs-post-text" aria-hidden="true">{lines}</div>
            <span class="sbs-post-btn" aria-hidden="true">{esc(p['btn'])}</span>
          </div>
          <ul class="sbs-chips">
            <li class="sbs-chip sbs-chip-x"><span class="sbr-dot sbr-dot-x" aria-hidden="true"></span><span>{esc(t['chip_x'])}</span><b>9/20</b></li>
            <li class="sbs-chip sbs-chip-wa"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg><span>{esc(t['chip_wa'])}</span></li>
          </ul>
          <p class="sbs-cap">{esc(t['cap'])}</p>
        </div>
      </div>
    </section>'''


def sb_social(rg=None):
    rg = rg or MY
    fest = (Z('Chinese New Year, Hari Raya, Deepavali, Christmas, Merdeka and more, with your shop name and QR code. Share in one tap, or print an A4.',
              '农历新年、开斋节、屠妖节、圣诞节、国庆日等等，海报上有你的店名和二维码。一键分享，也可以下载 A4 打印。') if rg is MY else
            Z('Chinese New Year, Hari Raya, Deepavali, Christmas and more, with your shop name and QR code. Share in one tap, or print an A4.',
              '农历新年、开斋节、屠妖节、圣诞节等等，海报上有你的店名和二维码。一键分享，也可以下载 A4 打印。'))
    return sb_social_html(dict(
        id='social',
        eyebrow=Z('New · Included in Scan Buddy', '新功能 · Scan Buddy 已包含'),
        h_a=Z('Your social media, handled', '你的社交媒体，'), h_b=Z('in one tap each month.', '每个月点一下就搞定。'),
        lede=KW('Scan Buddy now *writes posts* for your own Facebook, Instagram and Xiaohongshu, and makes your festive greetings. You read it, tap copy, and post it yourself.',
                'Scan Buddy 现在会*帮你写好*自己 Facebook、Instagram 和小红书的贴文，也帮你做好节日海报。你看一遍，按复制，再自己发布。'),
        rows=[('gift', Z('Festive posters', '节日海报'), fest),
              ('facebook', Z('A monthly Facebook and Instagram post', '每月 Facebook / IG 贴文'),
               Z('Written from what your customers tapped most this month, plus your signature items and deals. Tap copy, open the app and paste. It never posts for you.',
                 '根据这个月顾客点选最多的内容、你的招牌和优惠写好贴文。按复制、打开 App、贴上就好，不会替你自动发布。')),
              ('pen', Z('Xiaohongshu note templates', '小红书笔记模板'),
               Z('Shop intro, signature item, festive greeting and more: a title within Xiaohongshu’s 20 characters, the text and hashtags, written for you.',
                 '探店推荐、招牌推荐、节日问候等模板：20 个字以内的标题、内文和话题标签，都帮你写好。')),
              ('qr', Z('WhatsApp share card', 'WhatsApp 分享卡'),
               Z('Send your shop to friends, regulars and groups. The message is already written, with an image card and your QR code for your Status.',
                 '把你的店发给朋友、熟客和群组。信息已经写好，还有一张带二维码的图片卡，可以放到状态（Status）。'))],
        rule=Z('These tools only help you share your shop. Rewards are never tied to reviews, likes or follows.', '这些工具只帮你分享你的店。奖励从不和评价、点赞或关注挂钩。'),
        posters=[('christmas', Z('Christmas poster made in Scan Buddy for a demo shop, with a greeting in Chinese and the shop QR code', 'Scan Buddy 为示范店做的圣诞节海报，有中文祝福和店铺二维码')),
                 ('cny', Z('Chinese New Year poster made in Scan Buddy, with a Malay greeting and the shop QR code', 'Scan Buddy 做的农历新年海报，有马来文祝福和店铺二维码')),
                 ('deepavali', Z('Deepavali poster made in Scan Buddy, with a Malay greeting and the shop QR code', 'Scan Buddy 做的屠妖节海报，有马来文祝福和店铺二维码'))],
        post=dict(title=Z('Monthly post', '每月贴文'), sub=Z('Facebook · December', 'Facebook · 12 月'),
                  lines=[Z('Thank you to everyone who visited Kopi Luna this December 🙏', '12 月，谢谢每一位来 Kopi Luna 的朋友 🙏'),
                         Z('Your favourites this month: iced caramel latte and butter croissant.', '这个月大家最爱：冰焦糖拿铁、牛油可颂。'),
                         Z('Christmas is coming. Come and celebrate with us! 🎄', '圣诞节快到了，欢迎来坐坐！🎄')],
                  btn=Z('Copy & open Facebook', '复制并打开 Facebook'),
                  alt=Z('Illustration of a monthly Facebook post written by Scan Buddy for a demo shop, with a Copy and open Facebook button', 'Scan Buddy 为示范店写好的每月 Facebook 贴文示意图，下方是「复制并打开 Facebook」按钮')),
        chip_x=Z('Xiaohongshu title', '小红书标题'), chip_wa=Z('Share on WhatsApp', '用 WhatsApp 分享'),
        cap=Z('Posters: real Scan Buddy designs for a demo shop. Post card: illustration.', '海报：Scan Buddy 为示范店做的真实设计。贴文卡片：示意图。')))


def sb_value_html(t, cur, per, count=True):
    """The big price: the yearly plan worked out per month, what it buys and an honest line about results.
    t carries every string (the Malay page passes its own); cur + per is the big number (RM74, S$41)."""
    items = ''.join(f'<li>{icon(ic)}<div><b>{esc(h)}</b><span>{esc(d)}</span></div></li>' for ic, h, d in t['get'])
    return f'''<div class="sbv" data-rv>
          <div class="sbv-main">
            <p class="sbv-k">{esc(t['k'])}</p>
            <p class="sbv-big"><span class="sbv-cur">{cur}</span><b{' data-count' if count else ''}>{per}</b><span class="sbv-unit">{esc(t['unit'])}</span></p>
            <p class="sbv-meal">{esc(t['meal'])}</p>
            <p class="sbv-math">{esc(t['math'])}</p>
            <p class="sbv-alt">{esc(t['alt'])}</p>
          </div>
          <div class="sbv-get">
            <p class="sbv-get-h">{esc(t['get_h'])}</p>
            <ul class="sbv-list">{items}</ul>
            <p class="sbv-honest">{esc(t['honest'])}</p>
          </div>
        </div>'''


def sb_value_text(rg):
    """English/Chinese strings for sb_value_html, with this edition's numbers."""
    SB, c = rg.sb, rg.cur
    per, exact = round(SB['y'] / 12), SB['y'] % 12 == 0
    return dict(
        k=Z('Yearly plan, per month', '年付配套，平均每月'), unit=Z('/month', '/月'),
        meal=Z('About the price of one meal.', '大约一餐饭的钱。'),
        math=Z(f"{c}{SB['yf']} is billed once a year. {c}{SB['yf']} ÷ 12 months = {'' if exact else 'about '}{c}{per} a month.", f"年付 {c}{SB['yf']}，一年付一次。{c}{SB['yf']} ÷ 12 个月 {'=' if exact else '≈'} 每月 {c}{per}。"),
        alt=Z(f"Prefer to pay monthly? {c}{SB['m']} a month, cancel anytime.", f"想按月付？每月 {c}{SB['m']}，随时可以取消。"),
        get_h=Z('What one meal a month can do for your shop', '每月一餐饭的钱，能为你的店做什么'),
        get=[('star', Z('More real reviews', '更多真实评价'), Z('Real customers write them on Google, Facebook, Xiaohongshu and Dianping, in their own words.', '真实顾客用自己的话，写在 Google、Facebook、小红书和大众点评。')),
             ('users', Z('More followers', '更多粉丝'), Z('One tap to follow your Facebook, Instagram, TikTok and Xiaohongshu.', '顾客一键关注你的 Facebook、Instagram、TikTok 和小红书。')),
             ('gift', Z('More repeat customers', '更多回头客'), Z('A member stamp card and birthday offers bring them back. Rewards are for visits, never for reviews.', '会员集章卡和生日优惠，让顾客再回来。奖励只看到店消费，从不看评价。')),
             ('qr', Z('Share cards', '分享卡'), Z('Festive posters and a WhatsApp card that you and your customers can pass on to friends.', '节日海报和 WhatsApp 分享卡，你和顾客都可以转发给朋友。'))],
        honest=Z('A better chance of more sales and more word of mouth. Results depend on your shop and how often your team invites customers, so no one can guarantee sales or rankings.',
                 '让你有更大的机会多做生意、多一些口碑。效果要看你的店和员工邀请顾客的次数，没有人能保证营业额或排名。'))


def sb_value(rg=None, count=True):
    rg = rg or MY
    return sb_value_html(sb_value_text(rg), rg.cur, round(rg.sb['y'] / 12), count)


def sb_sg_note():
    """Shown only inside the Singapore templates on a Malaysian Scan Buddy page (site.js swaps them in for a
    visitor in Singapore): says the prices are now in S$ and links to the full Singapore page. There is no way
    back to ringgit for a visitor in Singapore, and no Malay version: Singapore is English and Chinese only
    (the Malay page swaps in the English one, marked lang="en")."""
    t = (Z('You are in Singapore, so the prices here are now in Singapore dollars (S$) and the buttons pay in S$.', '你在新加坡，所以这里的价格已换成新加坡元（S$），付款按钮也以新币付款。'),
         Z('Open the Singapore page', '打开新加坡版页面'))
    return (f'<div class="sbp-sg" role="note">{FLAGS["sg"]}<p>{esc(t[0])}</p>'
            f'<span class="sbp-sg-act"><a class="btn btn-primary btn-sm" href="/sg/scan-buddy">{esc(t[1])}</a></span></div>')


def sb_sg_tpl(target, inner, lang=None):
    """A Singapore version of the element with id `target`: inert until site.js swaps it in (visitor in Singapore).
    lang: set on the swapped-in element when it is not in the page's language (English on the Malay page)."""
    if lang:
        import re as _re
        inner = _re.sub(r'^(\s*<[a-zA-Z][\w-]*)', rf'\1 lang="{lang}"', inner, count=1)
    return f'<template data-sg-for="{target}">{inner}</template>'


def _sb_hero_cta(rg, swap=False):
    """The hero's start button and the yellow price line under it, for an edition. swap: the Singapore
    version shown on a Malaysian page, which says plainly that these are Singapore prices."""
    SB = rg.sb
    if rg is MY:
        href, track = PAY['sb_m'], CHECKOUT
        start = Z('Start for RM' + str(SB['m']) + '/month', '每月只要 RM' + str(SB['m']) + '，马上开始')
        tag_b, tag_t = Z('Launch price', '开业价'), Z('First ' + str(SB['launch']) + ' shops lock in RM' + str(SB['m']) + '/month', '前 ' + str(SB['launch']) + ' 家店锁定每月 RM' + str(SB['m']))
    else:
        href, track = rg.link('sb_m', rg.msg['sb_m']), rg.track('sb_m')
        start = Z('Start for S$' + str(SB['m']) + '/month', '每月只要 S$' + str(SB['m']) + '，马上开始')
        tag_b, tag_t = Z('Yearly plan', '年付配套'), Z('S$' + SB['yf'] + ' a year, about S$' + str(SB['per']) + ' a month', '每年 S$' + SB['yf'] + '，约每月 S$' + str(SB['per']))
        if swap:
            tag_b = Z('Singapore price', '新加坡价格')
    btn = f'<a class="btn btn-primary btn-lg" id="sb-cta" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(start)}</a>'
    tag = f'<p class="sbx-launch{" sbx-launch-sg" if swap else ""} rise" id="sb-launch" style="animation-delay:.32s"><b>{FLAGS["sg"] if swap else ""}{esc(tag_b)}</b>{esc(tag_t)}</p>'
    return btn, tag


def sb_hero(rg=None):
    rg = rg or MY
    SB = rg.sb
    chips = ''.join(f'<li>{esc(t)}</li>' for t in (
        Z('No app to download', '不用下载 App'), Z('4 languages', '4 种语言'),
        Z('About 1 minute for customers', '顾客约 1 分钟完成'), Z('Cancel anytime', '随时取消')))
    plats = ''.join(f'<span class="sbx-plat sbx-plat-{k}">{esc(n)}</span>' for k, n in PLATFORMS_ROW)
    if rg is MY:
        top = f'''<div class="crumbs rise"><a href="/">{esc(Z('Home', '首页'))}</a> / <a href="/ai-tools">{esc(Z('AI Tools', 'AI 工具'))}</a> / Scan Buddy</div>
          {sb_langs()}'''
    else:
        top = f'''<div class="crumbs rise"><a href="{rg.pre}">{esc(Z('Singapore', '新加坡'))}</a> / Scan Buddy</div>
          {sb_langs(rg)}'''
    btn, tag = _sb_hero_cta(rg)
    if rg is MY:   # Singapore versions, swapped in by site.js for a visitor in Singapore
        sbtn, stag = _sb_hero_cta(SG, swap=True)
        tag += sb_sg_tpl('sb-cta', sbtn) + sb_sg_tpl('sb-launch', stag)
    return f'''    <section class="sbx-hero sbx-hero2">
      {arches('arches-side')}
      <div class="wrap sbx-hero-grid">
        <div class="sbx-hero-copy">
          <div class="sbx-top">{top}</div>
          <div class="sbx-brand rise">{('<img class="sbx-logo" src="/assets/sb/brand/scan-buddy-logo-dark.svg" alt="Scan Buddy" width="320" height="80">') if SB_LOGO else ''}
          <div class="eyebrow">{esc(SB_EYEBROW)}</div></div>
          <h1 class="h1 rise" style="animation-delay:.05s">{esc(sb_h1(rg))}</h1>
          <p class="h1-sub sbx-slogan rise" style="animation-delay:.09s"><span class="accent">{esc(SB_SLOGAN)}</span></p>
          <p class="lede rise" style="animation-delay:.12s">{esc(SB_LEDE)}</p>
          {sb_wins_html(SB_WINS)}
          <div class="btn-row rise" style="animation-delay:.28s">
            {btn}
            <a class="btn btn-ghost btn-lg" href="#how">{esc(Z('See how it works', '看看怎么运作'))}</a>
          </div>
          {tag}
          <ul class="sbx-chips rise" style="animation-delay:.36s">{chips}</ul>
          <div class="sbx-plats rise" style="animation-delay:.4s" aria-label="{esc(Z('Supported platforms', '支持的平台'))}">{plats}</div>
        </div>
        <div class="sbx-hero-visual sbr-stack sbr-stack4 rise" style="animation-delay:.2s" aria-label="{esc(Z('Illustration of the results: more Google reviews, more Xiaohongshu notes, more followers and a member stamp card', '效果示意图：更多 Google 评价、更多小红书笔记、更多粉丝和会员集章卡'))}">
          {_rcard(rg)}
          {_xcard(rg, 2)}
          {_fcard()}
          {sb_mcard_html(SB_MCARD)}
          <span class="sbr-illu">{esc(ILLU)}</span>
        </div>
      </div>
    </section>'''


RESULTS = [
    ('google', Z('More 5-star reviews on Google', 'Google 上更多 5 星好评'),
     Z('A steady flow of genuine, detailed reviews on your Google Business Profile. Review count, rating, recency and the words customers use are among the signals Google uses for local results, so you show up more often in Google Maps and search. (No one can guarantee a ranking.)',
       '你的 Google 商家资料会持续收到真实、具体的评价。评价数量、评分、新鲜度和顾客用的关键词，都是 Google 决定本地搜索结果的因素之一，所以你会更常出现在 Google 地图和搜索里。（没有人能保证排名。）')),
    ('xiaohongshu', Z('More people talking about you on Xiaohongshu', '小红书上更多人推荐你'),
     Z('Real customers share notes about your shop in their own words. Every note is one more way for Chinese-speaking diners and tourists to discover you before they visit.',
       '真实顾客用自己的话分享你的店。每多一篇笔记，就多一个让华语食客和游客出门前发现你的机会。')),
    ('facebook', Z('More recommendations on Facebook', 'Facebook 上更多推荐'),
     Z('Customers recommend your page to their friends, so your shop appears in feeds you could never reach with ads alone.',
       '顾客在 Facebook 推荐你的专页给朋友，你的店会出现在广告也很难触及的朋友圈里。')),
    ('follow', Z('Free, organic followers', '免费、自然增长的粉丝'),
     Z('From the same scan page, customers follow your Facebook page, Instagram, TikTok and Xiaohongshu in one tap. Your followers grow every day, without paying for ads.',
       '在同一个扫码页面，顾客一键关注你的 Facebook 专页、Instagram、TikTok 和小红书。粉丝每天自然增加，不用花广告费。')),
]


def _mini(kind, rg=None):
    if kind == 'google':
        return f'<div class="sbr-mini sbr-mini-g"><div class="sbr-g-rate"><strong>4.9</strong>{_stars()}</div><span class="sbr-count"><s>38</s> → <b>326</b> {esc(Z("reviews", "则评价"))}</span><div class="sbr-bars" aria-hidden="true">' + ''.join(f'<i style="height:{h}%"></i>' for h in (14, 22, 33, 45, 58, 72, 86, 100)) + '</div></div>'
    if kind == 'xiaohongshu':
        return f'<div class="sbr-mini sbr-mini-x"><ul class="sbr-notes">{_notes(6 if (rg or MY) is MY else 3, rg)}</ul></div>'
    if kind == 'facebook':
        recs = ''.join(f'<li><span class="sbr-av sbr-av-{i}" aria-hidden="true"></span><div><b>{esc(n)}</b><span>{esc(t)}</span></div></li>' for i, (n, t) in enumerate((
            ('Mei Ling', Z('recommends Luna Cafe', '推荐 Luna Cafe')), ('Arif', Z('recommends Luna Cafe', '推荐 Luna Cafe')), ('Priya', Z('recommends Luna Cafe', '推荐 Luna Cafe'))), 1))
        return f'<div class="sbr-mini sbr-mini-fb"><div class="sbr-fb-top"><span class="sbr-dot sbr-dot-facebook" aria-hidden="true"></span><b>{esc(Z("96% recommend", "96% 推荐"))}</b><small>{esc(Z("142 recommendations", "142 则推荐"))}</small></div><ul class="sbr-recs">{recs}</ul></div>'
    rows = ''.join(f'<li><span class="sbr-dot sbr-dot-{k}" aria-hidden="true"></span><b>{esc(n)}</b><span class="sbr-num">{v}</span><span class="sbr-up">{u}</span></li>' for k, n, v, u in FOLLOWS)
    return f'<div class="sbr-mini"><ul class="sbr-follow">{rows}</ul></div>'


FLY = [Z('Customers review, post and share', '顾客评价、发笔记、分享'), Z('More people see your shop', '更多人看到你的店'),
       Z('More people visit', '更多人上门'), Z('More sales', '营业额增加')]


def _sb_price_card(rg, swap=False):
    """The price card beside the share loop: the yearly plan worked out per month, big."""
    SB, c = rg.sb, rg.cur
    per = round(SB['y'] / 12)
    if rg is MY:
        small = Z('Launch price · first ' + str(SB['launch']) + ' shops', '开业价 · 前 ' + str(SB['launch']) + ' 家店')
        vs = '\n' + f'''            <p class="sbr-vs">{esc(Z('Costs less than one influencer post, and it keeps working every day.', '比请网红发一篇文还便宜，而且每天都在帮你带客。'))}</p>'''
    else:
        small = Z('Singapore price', '新加坡价格') if swap else Z('Scan Buddy · Singapore pricing', 'Scan Buddy · 新加坡价格')
        vs = ''
    note = Z(f"That is the yearly plan: {c}{SB['yf']} billed once a year, divided by 12 months. Or pay {c}{SB['m']} a month and cancel anytime.",
             f"这是年付配套：{c}{SB['yf']} 一年付一次，除以 12 个月。也可以每月付 {c}{SB['m']}，随时取消。")
    fl = FLAGS['sg'] if swap else ''
    bonus = (Z('Yearly also comes with 5 bonuses: a professional shop video shoot, 5 table QR stands and more.', '年付还送 5 项福利：专业拍摄店铺视频、5 个桌面二维码立牌等。') if rg is MY else
             Z("Yearly also comes with 5 free table QR stands, the yearly members' WhatsApp Community and live training.", '年付还免费送 5 个桌面二维码立牌，另有年付会员 WhatsApp 社群和直播教学。'))
    return f'''<div class="sbr-price{' sbr-price-sg' if swap else ''}" id="sb-price-card"{'' if swap else ' data-rv'}>
            <small>{fl}{esc(small)}</small>
            <strong><span class="sbr-cur">{c}</span>{per}<span>{esc(Z('/month', '/月'))}</span></strong>
            <p class="sbr-meal">{esc(Z('About the price of one meal.', '大约一餐饭的钱。'))}</p>
            <p>{esc(note)}</p>
            <p class="sbr-bonus">{icon('gift')}<span>{esc(bonus)}</span></p>{vs}
            <a class="btn btn-primary" href="#plans">{esc(Z('See plans', '查看配套'))}</a>
          </div>'''


def sb_results(rg=None):
    rg = rg or MY
    cards = ''.join(f'<article class="sbr-res" data-rv>{_mini(k, rg)}<h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for k, t, d in RESULTS)
    fly = ''.join(f'<li><b class="sbr-n">{i}</b><em>{esc(t)}</em></li>' for i, t in enumerate(FLY, 1))
    card = _sb_price_card(rg)
    if rg is MY:
        card += sb_sg_tpl('sb-price-card', _sb_price_card(SG, swap=True))
    return f'''    <section class="tile tile-raise" id="why">
      <div class="wrap">
        {head(kwh(KW('More *reviews, followers* and word of mouth.', '更多*好评、粉丝*和口碑。')), esc(Z('What your shop gets', '你的店会得到什么')),
              kwh(KW('Every scan can become a review, a post or a new follower. *More people see your shop*, and some of them visit.',
                     '每一次扫码，都可能变成一则评价、一篇笔记或一位新粉丝。*更多人看到你的店*，其中一些人会上门。')))}
        <div class="sbr-grid seq">{cards}</div>
        <p class="sbr-illu-note">{esc(Z('Cards above are illustrations, not real client data.', '以上卡片为示意图，并非真实客户数据。'))}</p>
        <div class="sbr-bottom">
          <div class="sbr-fly" data-rv>
            <h3>{esc(Z('The more people share, the more you sell', '分享的人越多，生意就越好'))}</h3>
            <ol class="sbr-loop">{fly}</ol>
            <p>{esc(Z('Every review, note, comment and follow puts your shop in front of new people. Some of them visit, and some of them scan and share too.', '每一则评价、笔记、留言和关注，都让新的人看到你的店。其中一些人会上门，再扫码分享，循环越转越大。'))}</p>
          </div>
          {card}
        </div>
      </div>
    </section>'''


SB_CUSTOMER_STEPS = [
    ('poster', 'scan', Z('Scan the QR code', '扫描二维码'), Z('Any phone camera opens your shop’s page in the browser. Nothing to download.', '用手机相机一扫就打开你店铺的页面，什么都不用下载。'),
     Z('The Scan Buddy QR poster customers scan', '顾客扫描的 Scan Buddy 二维码海报'), ''),
    ('shot', 'platform', Z('Choose where to share', '选择要发到哪里'), Z('Google, Xiaohongshu, Facebook or Dianping, and they can follow your Instagram, TikTok and Facebook in one tap.', 'Google、小红书、Facebook 或大众点评都可以，还能一键关注你的 Instagram、TikTok 和 Facebook。'),
     Z('Choosing a platform on the Scan Buddy page', '在 Scan Buddy 页面选择平台'), Z('选择平台的页面', '选择平台的页面')),
    ('shot', 'questions', Z('Tap a few answers', '点选几个答案'), Z('What they ordered, how it tasted, the occasion. Five quick questions, set up for your type of business. About a minute.', '点了什么、味道怎样、什么场合来的。5 道按你行业设计的问题，大约一分钟。'),
     Z('Customers answer by tapping options', '顾客点选答案'), ''),
    ('shot', 'draft', Z('Check the draft, then post', '确认草稿，然后发布'), Z('AI writes a natural review from their answers only. They edit it if they like, copy it in one tap and post it themselves.', 'AI 只根据顾客的回答写成自然的评价，顾客可以修改，一键复制后自己发布。'),
     Z('An AI-written review draft with the one-tap copy button', 'AI 写好的评价草稿和一键复制按钮'), ''),
]


def sb_customer_flow():
    items = []
    for i, (kind, name, t, d, alt, _) in enumerate(SB_CUSTOMER_STEPS, 1):
        if kind == 'poster':
            media = ('<div class="sbx-step-media sbx-step-poster">' + ''.join(f'<img class="l-{L}" src="/assets/sb/sb-poster-{L}.webp" alt="{esc(alt)}" width="560" height="792" loading="lazy" decoding="async">' for L in ('en', 'zh')) + '</div>')
        else:
            media = f'<div class="sbx-step-media">{_phone(_shot(name, alt), "sbx-phone-sm")}</div>'
        items.append(f'<li class="sbx-step" data-rv>{media}<div class="sbx-step-n">{i:02d}</div><h3 class="sbx-step-t">{esc(t)}</h3><p class="sbx-step-d">{esc(d)}</p></li>')
    return f'''    <section class="tile tile-dark" id="screens">
      <div class="wrap">
        {head(kwh(KW('See exactly *what your customer sees.*', '看看顾客*实际看到的画面。*')), esc(Z('4 steps, about 1 minute', '4 个步骤，约 1 分钟')),
              kwh(KW('Customers always post the review *themselves*, in their own words. Scan Buddy never posts for them and never invents details they did not give.',
                     '评价一定是顾客*自己发布*、用自己的内容。Scan Buddy 不会替顾客发布，也不会编造顾客没提到的细节。')))}
        <ol class="sbx-steps seq">{''.join(items)}</ol>
      </div>
    </section>'''


SB_MERCHANT_STEPS = [
    (Z('Subscribe', '订阅'), Z('RM' + str(SB['m']) + ' a month, or RM' + SB['yf'] + ' a year (save RM' + str(SB['save']) + '). Secure payment by Stripe.', '每月 RM' + str(SB['m']) + '，或每年 RM' + SB['yf'] + '（省 RM' + str(SB['save']) + '），由 Stripe 安全付款。')),
    (Z('Get your invite code', '领取邀请码'), Z('Your invite code appears on screen right after payment, with a button that opens the sign-up page with the code filled in.', '付款后，邀请码马上显示在画面上，按一下按钮就打开注册页面，邀请码已自动填好。')),
    (Z('Register your shop', '登记你的店'), Z('Create your account, add your shop details and upload your business registration. We check and approve it, usually within one working day.', '建立账户，填写店铺资料并上传营业执照，我们审核通过，一般一个工作日内完成。')),
    (Z('Add your links and questions', '填写平台链接与问题'), Z('Paste your Google, Xiaohongshu, Facebook or Dianping links. Pick your industry and AI writes 5 questions for you, in 4 languages. Edit anything you like.', '贴上你的 Google、小红书、Facebook 或大众点评链接，选择行业，AI 帮你写好 5 道问题（4 种语言），你可以随意修改。')),
    (Z('Print your QR poster', '印出二维码海报'), Z('Download the ready-made poster or QR code and place it on the counter, tables, menus or receipts.', '下载现成的海报或二维码，放在柜台、桌上、菜单或收据上。')),
    (Z('Train your staff', '教会你的员工'), Z('A short invitation at the right moment makes the biggest difference. Use the scripts below.', '在对的时机说一句邀请，效果最明显，可以用下面的话术。')),
    (Z('Watch the reviews come in', '看评价一则则进来'), Z('Your Home screen shows this week’s scans, posts, members and stamps, with private feedback in its own inbox. In English or 中文.', '后台首页显示本周扫码、发帖、会员和盖章数据，私下反馈另有收件箱，支持中文或英文。')),
]


def sb_merchant_steps(rg):
    if rg is MY:
        return SB_MERCHANT_STEPS
    SB = rg.sb
    price = 'S$' + str(SB['m']) + ' a month, or S$' + SB['yf'] + ' a year. '
    price_zh = '每月 S$' + str(SB['m']) + '，或每年 S$' + SB['yf'] + '。'
    if rg.paid:
        first = [(SB_MERCHANT_STEPS[0][0], Z(price + 'Secure payment by Stripe, in Singapore dollars.', price_zh + '由 Stripe 安全付款，以新加坡元计算。')), SB_MERCHANT_STEPS[1]]
    else:
        first = [(SB_MERCHANT_STEPS[0][0], Z(price + 'Tap a plan and we arrange payment in Singapore dollars with you on WhatsApp.', price_zh + '点击配套，我们通过 WhatsApp 和你安排以新加坡元付款。')),
                 (SB_MERCHANT_STEPS[1][0], Z('After payment we send your invite code on WhatsApp, with the link to the sign-up page.', '付款后，我们通过 WhatsApp 发出邀请码和注册页面的链接。'))]
    register = (SB_MERCHANT_STEPS[2][0], Z('Create your account and add your shop details. Just your business name is needed. We check and approve it, usually within one working day.', '建立账户，填写店铺资料。只需要你的店名就可以。我们审核通过，一般一个工作日内完成。'))
    return first + [register] + SB_MERCHANT_STEPS[3:]


def sb_merchant_flow(rg=None):
    rg = rg or MY
    li = ''.join(f'<li data-rv><span class="sbx-tl-n">{i}</span><div><b>{esc(t)}</b><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(sb_merchant_steps(rg), 1))
    return f'''    <section class="tile tile-raise" id="start">
      <div class="wrap">
        {head(kwh(KW('From payment to *your first reviews.*', '从付款到*收到第一批评价。*')), esc(Z('For shop owners', '给店主')),
              kwh(KW('*Seven simple steps.* Most shops are ready to collect reviews within a day or two of signing up.', '*7 个简单步骤。*大部分店家注册后一两天内，就可以开始收集评价。')))}
        <div class="sbx-start">
          <ol class="sbx-timeline seq">{li}</ol>
          <div class="sbx-start-visual" data-rv>
            {_phone(_shot('dash', Z('The Scan Buddy merchant Home: this week’s numbers and the setup checklist', 'Scan Buddy 商家首页：本周数据和设置清单')), 'sbx-phone-dash')}
            <div class="sbx-poster">
              <img class="l-en" src="/assets/sb/sb-poster-en.webp" alt="{esc(Z('Ready-made Scan Buddy QR poster', '现成的 Scan Buddy 二维码海报'))}" width="560" height="792" loading="lazy" decoding="async">
              <img class="l-zh" src="/assets/sb/sb-poster-zh.webp" alt="{esc(Z('Ready-made Scan Buddy QR poster', '现成的 Scan Buddy 二维码海报'))}" width="560" height="792" loading="lazy" decoding="async">
            </div>
          </div>
        </div>
        <div class="sbx-owner sbx-owner-np" data-rv>
          <span class="sbx-owner-ic" aria-hidden="true">{icon('qr')}</span>
          <div><b>{esc(Z('The printed QR code never changes.', '印好的二维码永远不用换。'))}</b><span>{esc(Z('Change your links, questions or languages any time in the dashboard. The same poster keeps working.', '平台链接、问题或语言随时可以在后台修改，同一张海报继续可以用。'))}</span></div>
        </div>
      </div>
    </section>'''


SB_PLACES = [Z('Next to the cashier or card terminal', '收银台或刷卡机旁边'), Z('On every table, in a small acrylic stand', '每张桌子放一个小立牌'),
             Z('On menus, receipts and takeaway bags', '菜单、收据和外带袋上'), Z('At the door or waiting area', '门口或等候区')]
SB_TIMES = [Z('Right after they say they enjoyed it', '顾客说好吃、满意的时候'), Z('When you hand over the bill or change', '结账、找钱的时候'),
            Z('After a treatment, class or service ends', '护理、课程或服务结束后')]
SB_SCRIPTS = [
    ('谢谢您今天来！方便的话扫一下这个，花一分钟分享您的体验，对我们帮助很大。', 'Thanks for coming today! If you have a minute, scan this to share your experience. It really helps us.'),
    ('看您很喜欢我们的拿铁～可以扫这里写几句吗？点几下就好，不用打很多字。', 'Glad you enjoyed the latte! Could you scan here and leave a few words? It’s just a few taps.'),
    ('有任何建议也可以扫这里私下告诉我们，我们会改进。', 'If anything could be better, you can scan here and tell us privately too. We read every note.'),
]


def sb_staff():
    places = ''.join(f'<li>{esc(t)}</li>' for t in SB_PLACES)
    times = ''.join(f'<li>{esc(t)}</li>' for t in SB_TIMES)
    scripts = ''.join(f'<li><span lang="zh-Hans">{esc(_same('“' + z + '”'))}</span><span lang="en">{esc(_same('“' + e + '”'))}</span></li>' for z, e in SB_SCRIPTS)
    return f'''    <section class="tile tile-dark" id="staff">
      <div class="wrap">
        {head(kwh(KW('Train your team in *5 minutes.*', '教会你的团队，只要* 5 分钟。*')), esc(Z('Staff tips', '员工小贴士')),
              kwh(KW('Shops with the most reviews do one simple thing. Staff invite customers *at the right moment.*', '评价最多的店都做对一件简单的事：员工*在对的时机邀请顾客。*')))}
        <div class="sbx-staff-photos">
          <figure data-rv>{_photo('staff', Z('A café staff member points to the QR stand beside the card terminal while a customer looks at it', '咖啡店员工指着刷卡机旁的二维码立牌，顾客正在看'))}<figcaption>{esc(Z('At the cashier: point to it when they pay', '收银台：结账时顺手指一下'))}</figcaption></figure>
          <figure data-rv>{_photo('table', Z('A small QR stand on a restaurant table next to a plate of nasi lemak and iced teh tarik', '餐厅桌上的小型二维码立牌，旁边是一盘椰浆饭和冰拉茶'))}<figcaption>{esc(Z('On the table: a small stand they can scan while seated', '餐桌上：放个小立牌，坐着就能扫'))}</figcaption></figure>
        </div>
        <div class="sbx-staff sbx-staff-np">
          <div class="sbx-tips">
            <div class="sbx-tip" data-rv><h3>{esc(Z('Where to place it', '放在哪里'))}</h3><ul class="ticks">{places}</ul></div>
            <div class="sbx-tip" data-rv><h3>{esc(Z('When to ask', '什么时候开口'))}</h3><ul class="ticks">{times}</ul></div>
          </div>
        </div>
        <div class="sbx-scripts" data-rv><h3>{esc(Z('What to say: 3 short scripts', '怎么说：3 句简短话术'))}</h3><ol>{scripts}</ol>
          <p class="sbx-note">{esc(Z('Invite every customer the same way, whatever their experience. Never offer discounts or gifts in exchange for reviews: Google and other platforms do not allow it.', '对每位顾客用同样方式邀请，不管体验好坏。不要用折扣或礼物换评价，Google 等平台都禁止这样做。'))}</p></div>
      </div>
    </section>'''




# ------------------------------------------------ language row (EN · 中文 · BM)
# The EN link carries data-lang-switch, so the Chinese build points it back to /scan-buddy;
# /zh/... and /ms/... links are left alone. CSS bolds the link that matches <html lang>.
def sb_langs(rg=None):
    if rg and rg is not MY:   # the Singapore edition has English and Chinese pages
        return (f'<nav class="sbx-langs rise" aria-label="{esc(Z("Language", "语言"))}">'
                f'<a href="{rg.pre}/scan-buddy" hreflang="en-SG" lang="en" data-lang-switch>EN</a><span aria-hidden="true">·</span>'
                f'<a href="/zh{rg.pre}/scan-buddy" hreflang="zh-SG" lang="zh-Hans">中文</a></nav>')
    return (f'<nav class="sbx-langs rise" aria-label="{esc(Z("Language", "语言"))}">'
            '<a href="/scan-buddy" hreflang="en" lang="en" data-lang-switch>EN</a><span aria-hidden="true">·</span>'
            '<a href="/zh/scan-buddy" hreflang="zh-Hans" lang="zh-Hans">中文</a><span aria-hidden="true">·</span>'
            f'<a href="/ms/scan-buddy" hreflang="ms" lang="ms">{esc(Z("BM", "BM"))}</a></nav>')


# ------------------------------------------------ "What is Scan Buddy?" (a quotable definition for search and AI answers)
SB_DEFINE = Z('Scan Buddy is a review, follower and membership QR code for shops in Malaysia, made by Top Creation Media. Customers scan one QR code at the counter or on the table, tap answers to 5 quick questions, and AI drafts a post in their own words, in English, Chinese or Malay, which they post themselves on Google, Facebook, Dianping or Xiaohongshu. The same page lets them follow your Facebook, Instagram, TikTok and Xiaohongshu and join your digital stamp card, with no app to download.',
              'Scan Buddy 是 Top Creation Media 为马来西亚店家打造的评价、粉丝与会员二维码。顾客扫描柜台或桌上的二维码，点选 5 道简单问题的答案，AI 就用他自己的内容写成贴文草稿（英文、中文或马来文），由顾客自己发到 Google、Facebook、大众点评或小红书。同一个页面还能关注你的 Facebook、Instagram、TikTok 和小红书，并加入你的电子集章卡，什么 App 都不用下载。')
SB_FACTS = [
    (Z('For', '适合'), Z('Cafés, restaurants, salons, clinics, gyms, retail and any shop with walk-in customers', '咖啡店、餐厅、美容院、诊所、健身房、零售店，以及任何有顾客上门的店')),
    (Z('Platforms', '平台'), Z('Google, Facebook, Dianping, Shopee, Xiaohongshu, Lemon8, Threads, TikTok and Instagram Story.', 'Google、Facebook、大众点评、Shopee、小红书、Lemon8、Threads、TikTok 和 Instagram 限时动态。')),
    (Z('Customer app', '顾客 App'), Z('None. It opens in the phone browser.', '不用下载，直接在手机浏览器打开。')),
    (Z('Price', '价格'), Z('RM' + str(SB['m']) + ' a month or RM' + SB['yf'] + ' a year, launch price locked for the first ' + str(SB['launch']) + ' shops', '每月 RM' + str(SB['m']) + ' 或每年 RM' + SB['yf'] + '，前 ' + str(SB['launch']) + ' 家店锁定开业价')),
    (Z('Rule we keep', '我们坚守的原则'), Z('Rewards are for visits, never for reviews', '奖励只给到店消费，从不用来换评价')),
]


def sb_define_text(rg):
    return SB_DEFINE if rg is MY else sg_copy(SB_DEFINE)


def sb_facts(rg):
    if rg is MY:
        return SB_FACTS
    SB = rg.sb
    price = (SB_FACTS[3][0], Z('S$' + str(SB['m']) + ' a month or S$' + SB['yf'] + ' a year, in Singapore dollars', '每月 S$' + str(SB['m']) + ' 或每年 S$' + SB['yf'] + '，以新加坡元计算'))
    return SB_FACTS[:3] + [price] + SB_FACTS[4:]


def sb_define(rg=None):
    rg = rg or MY
    facts = ''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in sb_facts(rg))
    return f'''    <section class="tile tile-dark" id="what">
      <div class="wrap sbx-define">
        <div data-rv>
          <div class="eyebrow">{esc(Z('In one paragraph', '一段话说明'))}</div>
          <h2 class="h2">{esc(Z('What is Scan Buddy?', '什么是 Scan Buddy？'))}</h2>
          <p class="sbx-define-p">{esc(sb_define_text(rg))}</p>
        </div>
        <dl class="sbx-facts" data-rv>{facts}</dl>
      </div>
    </section>'''


# ------------------------------------------------ everything included
SB_FEATURES = [
    ('star', Z('Reviews and posts', '评价与贴文'), Z('Google reviews, Facebook reviews, Dianping and Xiaohongshu, where the photos, title and text are handed to the app. Plus an Instagram Story image maker.', 'Google 评价、Facebook 评价、大众点评和小红书（照片、标题和内文直接带进 App），还有 Instagram 限时动态图片制作。')),
    ('users', Z('Follow buttons', '一键关注'), Z('Customers follow your Facebook, Instagram, TikTok and Xiaohongshu from the same page, in one tap.', '顾客在同一个页面一键关注你的 Facebook、Instagram、TikTok 和小红书。')),
    ('layers', Z('100 Xiaohongshu photo templates', '100 款小红书照片模板'), Z('Ready-made layouts so customer photos look good enough to post.', '现成版型，让顾客拍的照片一套就能发。')),
    ('qr', Z('30 designer QR posters', '30 款设计师二维码海报'), Z('Print one for the counter, tables or door. The QR code never changes when you edit your links.', '印出来放柜台、桌上或门口。修改链接后，二维码也不用换。')),
    ('coins', Z('Membership stamp card, no app', '会员集章卡，免下载'), Z('Up to 3 milestone rewards, a birthday treat and a return-visit voucher. Stamps with a 4-digit shop code staff tell customers, or automatic mode, plus an alert when a member collects stamps 3 days in a row.', '最多 3 个里程碑奖励、生日礼和回访优惠券。盖章可用店员口头告诉顾客的 4 位数盖章码，或自动模式；会员连续 3 天盖章会提醒你。')),
    ('calendar', Z('Shop campaigns', '店铺活动'), Z('Happy hour, weekday, limited-time and festival campaigns for your members.', '为会员设定欢乐时光、平日、限时和节日活动。')),
    ('megaphone', Z('Private feedback', '私下反馈'), Z('Unhappy customers can tell you privately, so you can fix it fast. Public reviews are never blocked.', '不满意的顾客可以私下告诉你，让你尽快处理。公开评价从不被阻挡。')),
    ('target', Z('Staff QR codes and leaderboard', '员工二维码与排行榜'), Z('Each staff member gets a QR code, and a leaderboard shows who invites the most customers.', '每位员工有自己的二维码，排行榜显示谁邀请的顾客最多。')),
]


def sb_features():
    cards = ''.join(f'<div class="card" data-rv>{icon(ic)}<h3 class="card-t">{esc(t)}</h3><p class="card-d">{esc(d)}</p></div>' for ic, t, d in SB_FEATURES)
    return f'''    <section class="tile tile-raise" id="features">
      <div class="wrap">
        {head(kwh(KW('Everything in *one QR code.*', '所有功能，都在*一个二维码里。*')), esc(Z('What is included', '包含什么')),
              kwh(KW('The dashboard walks you through setup step by step, on *large, simple screens.* Any owner can use it.',
                     '后台一步步带你完成设置，*画面大而简单，*任何年龄的老板都会用。')))}
        <div class="grid sbx-feats seq">{cards}</div>
        <p class="sbx-note sbx-rule">{esc(Z('Rewards are for visits, never for reviews. Google does not allow incentives for reviews, so Scan Buddy keeps the two completely apart.', '奖励只给到店消费，从不用来换评价。Google 禁止以奖励换评价，所以 Scan Buddy 把两者完全分开。'))}</p>
        <div class="btn-row" data-rv><a class="btn btn-primary" href="#plans">{esc(Z('See plans', '查看配套'))}</a></div>
      </div>
    </section>'''


# ------------------------------------------------ FAQ (also FAQPage JSON-LD). First sentence answers the question directly.
SB_PER_DAY = f"{SB['m'] / 30:.1f}"
SB_PER_DAY_Y = f"{SB['y'] / 365:.1f}"
# What the yearly plan adds (the plan card lists the same: sb_bonus_text in blocks_v2.py). No boost budget is named.
SB_FAQ_BONUS = ("The yearly plan also comes with bonuses: the yearly members' WhatsApp Community, live training sessions, 5 table QR stands, a free professional shop video shoot (free on-site in KL and Selangor, other areas by arrangement) and promotion of that video on TCM's Facebook, Instagram and TikTok.",
                '年付配套还有专属福利：年付会员 WhatsApp 社群、直播教学、5 个桌面二维码立牌、免费专业拍摄店铺视频（吉隆坡和雪兰莪免费上门，其他地区另行安排），以及在 TCM 的 Facebook、Instagram 和 TikTok 推广这支视频。')
# Singapore has no shop video shoot service: its yearly bonuses never mention a shoot or video promotion.
SB_FAQ_BONUS_SG = ("The yearly plan also comes with bonuses: 5 free table QR stands designed for your industry, the yearly members' WhatsApp Community and live training sessions.",
                   '年付配套还有专属福利：免费送 5 个按你的行业设计的桌面二维码立牌、年付会员 WhatsApp 社群和直播教学。')
SB_PRIVACY_LINK = Z('Read the privacy policy for the details.', '详情请看隐私政策。')
SB_FAQ = [
    (Z('What is Scan Buddy?', '什么是 Scan Buddy？'),
     Z('Scan Buddy is a review, follower and membership QR code for shops in Malaysia. Customers scan it, tap answers to 5 quick questions, and AI drafts a post in their own words that they publish themselves on Google, Facebook, Dianping or Xiaohongshu. The same page has follow buttons and a no-download membership stamp card.',
       'Scan Buddy 是给马来西亚店家用的评价、粉丝与会员二维码。顾客扫码、点选 5 道简单问题的答案，AI 就用他自己的内容写成贴文草稿，由他自己发到 Google、Facebook、大众点评或小红书。同一个页面还有一键关注按钮和免下载的会员集章卡。')),
    (Z('How can my shop get more Google reviews in Malaysia?', '我的店在马来西亚怎样获得更多 Google 评价？'),
     Z('Ask every customer at the right moment, and make it take less than a minute. Most happy customers never leave a review only because it feels like effort. A QR code on the counter, a short invitation from staff and a ready draft in the customer\'s own words remove that effort, which is exactly what Scan Buddy is built for.',
       '在对的时机邀请每一位顾客，并让整个过程不到一分钟。大部分满意的顾客不留评价，只是因为觉得麻烦。柜台上的二维码、员工一句简短邀请，加上用顾客自己内容写好的草稿，就能消除这份麻烦，这正是 Scan Buddy 的用途。')),
    (Z('Is it allowed to ask customers for Google reviews?', '可以主动请顾客写 Google 评价吗？'),
     Z('Yes. Google allows businesses to ask customers for reviews. Ask everyone in the same way, do not offer anything in return, and do not invite only the customers you expect to be happy. Each review must come from a real customer about a real visit.',
       '可以。Google 允许商家邀请顾客留评价。要用同样方式邀请每一位顾客，不提供任何回报，也不要只挑你觉得会满意的顾客。每则评价都必须来自真实顾客、关于真实的消费体验。')),
    (Z('Can I give a discount or gift for a Google review?', '可以用折扣或礼物换 Google 评价吗？'),
     Z('No. Google\'s policy does not allow money, discounts, free items or any other incentive in exchange for reviews, and reviews that break the rule can be removed. That is why Scan Buddy never ties rewards to reviews: stamps, birthday treats and vouchers are for visits, not for posting.',
       '不可以。Google 的政策禁止用金钱、折扣、免费商品或任何奖励来换评价，违规的评价可能会被删除。所以 Scan Buddy 从不把奖励和评价挂钩：盖章、生日礼和优惠券都是给到店消费的，不是给发评价的。')),
    (Z('How does a Google review QR code work?', 'Google 评价二维码是怎么运作的？'),
     Z('The QR code opens a page on the customer\'s phone that leads to your review form. With a plain review link, the customer lands on an empty box and has to think of what to write. With Scan Buddy, they first tap answers to 5 quick questions, AI turns them into a draft in their own words, and they copy it and post it on your Google profile themselves.',
       '二维码会在顾客手机上打开一个页面，带他去你的评价表格。如果只用普通评价链接，顾客看到的是一个空白框，要自己想写什么。用 Scan Buddy，顾客先点选 5 道简单问题的答案，AI 把答案写成他自己口吻的草稿，他复制后自己发到你的 Google 商家资料。')),
    (Z('Do my customers need to download an app?', '顾客需要下载 App 吗？'),
     Z('No. Any phone camera scans the code and the page opens in the browser. The membership stamp card also works in the browser, with nothing to install.',
       '不需要。用任何手机相机扫码，页面就会在浏览器打开。会员集章卡也是在浏览器里使用，什么都不用安装。')),
    (Z('Which platforms does Scan Buddy support?', 'Scan Buddy 支持哪些平台？'),
     Z('Reviews and posts: Google, Facebook, Dianping, Shopee (for customers who bought from your Shopee store), Xiaohongshu, Lemon8, Threads, TikTok and an Instagram Story image maker. Xiaohongshu, Lemon8, Threads and Instagram Story are one-tap; Google, Facebook, Dianping, Shopee and TikTok copy the text and open the app, because those platforms do not allow pre-filled text. Follow buttons cover Facebook, Instagram, Xiaohongshu, TikTok, Threads and Lemon8.',
       '评价和贴文：Google、Facebook、大众点评、Shopee（适合在你 Shopee 店买过的顾客）、小红书、Lemon8、Threads、TikTok，以及 Instagram 限时动态图片制作。小红书、Lemon8、Threads 和 IG 限时动态可一键发布；Google、Facebook、大众点评、Shopee 和 TikTok 会自动复制文案并打开 App，因为这些平台不允许预先填入文字。一键关注支持 Facebook、Instagram、小红书、TikTok、Threads 和 Lemon8。')),
    (Z('How does Scan Buddy help with Xiaohongshu?', 'Scan Buddy 怎样帮店家做小红书？'),
     Z('Scan Buddy hands the photos, a title and the text to the Xiaohongshu app, so the customer only checks the note and posts it. 100 Xiaohongshu photo templates help their photos look ready to share. It suits Malaysian shops that want to be found by Chinese-speaking locals and tourists who search Xiaohongshu before they visit.',
       'Scan Buddy 会把照片、标题和内文直接带进小红书 App，顾客只要确认笔记就能发布。100 款小红书照片模板让照片一套就好看。很适合想让本地华人和游客在出门前搜小红书时找到自己的马来西亚店家。')),
    (Z('Can Scan Buddy help with my shop’s own social media?', 'Scan Buddy 能帮我做自己店的社交媒体吗？'),
     Z('Yes. It makes festive posters with your shop name and QR code, writes a monthly Facebook and Instagram post from what your customers tapped most, gives you Xiaohongshu note templates and a WhatsApp share card. You tap copy and post it yourself; nothing is posted automatically.',
       '可以。它会做好有你店名和二维码的节日海报，根据顾客点选最多的内容写好每月 Facebook 和 Instagram 贴文，还有小红书笔记模板和 WhatsApp 分享卡。你按复制后自己发布，不会自动发布。')),
    (Z('Which languages does Scan Buddy support?', 'Scan Buddy 支持哪些语言？'),
     Z('The customer page works in English, Simplified Chinese, Traditional Chinese and Bahasa Melayu, and AI writes the draft in the language the customer chooses. The merchant dashboard is in English or Chinese.',
       '顾客页面有英文、简体中文、繁体中文和马来文，AI 会用顾客选择的语言写草稿。商家后台有英文和中文。')),
    (Z('Does Scan Buddy write fake reviews or post for customers?', 'Scan Buddy 会写假评价或替顾客发布吗？'),
     Z('No. Customers always post themselves, on their own account. The AI only writes from what the customer chose and typed, never adds details they did not give, and the customer can edit the draft before posting.',
       '不会。评价一定由顾客用自己的账号发布。AI 只根据顾客选择和填写的内容来写，不会加入顾客没提到的细节，顾客发布前也可以修改草稿。')),
    (Z('What if a customer had a bad experience?', '如果顾客体验不好怎么办？'),
     Z('They can still post publicly, or choose to send you a private note instead. The private feedback path lets you hear about problems quickly and make things right. Scan Buddy does not filter or hide negative reviews.',
       '他们一样可以公开发布评价，也可以选择私下留言给你。私下反馈让你更快知道问题并及时处理。Scan Buddy 不会过滤或隐藏负评。')),
    (Z('How does the Scan Buddy stamp card work?', 'Scan Buddy 集章卡怎么运作？'),
     Z('Customers join your membership from the same QR page and collect a digital stamp on each visit, with no app download. You set up to 3 milestone rewards, and can add a birthday treat, a return-visit voucher and shop campaigns such as happy hour, weekday, limited-time or festival offers.',
       '顾客在同一个扫码页面加入你的会员，每次到店集一个电子印章，不用下载 App。你可以设定最多 3 个里程碑奖励，也可以加上生日礼、回访优惠券，以及欢乐时光、平日、限时或节日等店铺活动。')),
    (Z('How do I stop customers from abusing the stamp card?', '怎样防止顾客滥用集章卡？'),
     Z('Use the stamp code. Staff tell the customer your 4-digit shop code at the counter, and a stamp is only added when the customer types it, so stamps cannot be collected from home. Each member gets at most one stamp a day. If a member collects stamps 3 days in a row, you see an alert in your dashboard and can correct their stamps.',
       '使用盖章码。店员在柜台口头告诉顾客 4 位数店铺盖章码，顾客输入后才会盖章，所以在家盖不到。每位会员一天最多 1 个章。如果有会员连续 3 天盖章，后台会提醒你，你也可以手动调整他的章数。')),
    (Z('What happens after I pay, and how long does setup take?', '付款后会怎样？设置要多久？'),
     Z('Your invite code appears on screen right after payment, and most shops are collecting reviews within a day or two. You register your shop and upload your business registration, which we usually approve within one working day. A step-by-step checklist in the dashboard then guides you through your links, questions and QR poster.',
       '付款后邀请码马上显示在画面上，大部分店家一两天内就能开始收集评价。你登记店铺并上传营业执照，我们一般在一个工作日内审核通过。接着后台的一步步清单会带你填好链接、问题和二维码海报。')),
    (Z('How much does Scan Buddy cost per day, and can I cancel?', 'Scan Buddy 每天多少钱？可以取消吗？'),
     Z('About RM' + SB_PER_DAY + ' a day: RM' + str(SB['m']) + ' a month, or RM' + SB['yf'] + ' a year (about RM' + SB_PER_DAY_Y + ' a day, save RM' + str(SB['save']) + '). The first ' + str(SB['launch']) + ' shops keep this launch price for as long as the subscription stays active. Payment is by card through Stripe, and you can cancel anytime; access continues until the end of the period you paid for. ' + SB_FAQ_BONUS[0] + ' Scan Buddy is also included in AI Academy Yearly and the Masterclass.',
       '大约每天 RM' + SB_PER_DAY + '：每月 RM' + str(SB['m']) + '，或每年 RM' + SB['yf'] + '（约每天 RM' + SB_PER_DAY_Y + '，省 RM' + str(SB['save']) + '）。前 ' + str(SB['launch']) + ' 家店只要订阅不中断，就一直保持这个开业价。通过 Stripe 刷卡付款，随时可以取消，已付款的期间结束前仍可使用。' + SB_FAQ_BONUS[1] + 'AI 学院年付和大师班也已包含 Scan Buddy。')),
    (Z('Is customer data safe, and does Scan Buddy follow the PDPA?', '顾客资料安全吗？Scan Buddy 符合 PDPA 吗？'),
     Z('Yes. Scan Buddy is run by Top Creation Media under Malaysia\'s Personal Data Protection Act 2010 (PDPA). Customers do not give their name to write a post, each shop only sees its own members and private notes, and we do not sell personal data.',
       '是的。Scan Buddy 由 Top Creation Media 依据马来西亚《2010 年个人资料保护法》（PDPA）营运。顾客写贴文不需要填名字，每家店只看得到自己的会员和私下意见，我们也不会出售个人资料。'),
     '/privacy'),
    (Z('What kinds of businesses is Scan Buddy for?', 'Scan Buddy 适合哪些行业？'),
     Z('Any business that customers visit in person: cafés, restaurants, bakeries, salons, spas, clinics, gyms, tuition centres, retail shops and hotels. When you set up, you pick your industry and AI writes 5 questions for it, which you can edit.',
       '任何有顾客上门的生意都适合：咖啡店、餐厅、面包店、美容院、水疗、诊所、健身房、补习中心、零售店和酒店。设置时选好行业，AI 就会为你写好 5 道问题，你可以随意修改。')),
    (Z('How is Scan Buddy different from an NFC review card or review stand?', 'Scan Buddy 和 NFC 评价卡、评价立牌有什么不同？'),
     Z('An NFC card or review stand usually opens one review link, and the customer still has to think of what to write. Scan Buddy works with any phone camera, helps the customer write in their own words, covers Google, Facebook, Dianping and Xiaohongshu, and adds follow buttons, a membership stamp card and private feedback. You can also change your links anytime without reprinting.',
       'NFC 评价卡或评价立牌通常只打开一个评价链接，顾客还是要自己想写什么。Scan Buddy 用任何手机相机都能扫，帮顾客用自己的话写好内容，支持 Google、Facebook、大众点评和小红书，还有一键关注、会员集章卡和私下反馈。链接随时可以改，不用重印。')),
]
from insights import PAIRS as _PAIRS
for _f in SB_FAQ:
    if len(_f) > 2:   # the FAQPage text includes the link sentence, so register that pair too
        Z(_f[1] + ' ' + SB_PRIVACY_LINK, _PAIRS[' '.join(_f[1].split())] + _PAIRS[SB_PRIVACY_LINK])


def sb_faq(rg=None):
    """The Scan Buddy FAQ for an edition. Singapore keeps the product answers and swaps price, payment and data-law answers."""
    rg = rg or MY
    if rg is MY:
        return SB_FAQ
    SB = rg.sb
    day = f"{SB['m'] / 30:.1f}"
    out = []
    for f in SB_FAQ:
        q = f[0]
        if q.startswith('What happens after I pay'):   # Singapore shops register with just their business name
            code_en = 'Your invite code appears on screen right after payment' if rg.paid else 'We send your invite code on WhatsApp after payment'
            code_zh = '付款后邀请码马上显示在画面上' if rg.paid else '付款后，我们通过 WhatsApp 发出邀请码'
            f = (q, Z(code_en + ', and most shops are collecting reviews within a day or two. You register your shop with just your business name, and we usually approve it within one working day. A step-by-step checklist in the dashboard then guides you through your links, questions and QR poster.',
                      code_zh + '，大部分店家一两天内就能开始收集评价。你只需要用店名登记店铺，我们一般在一个工作日内审核通过。接着后台的一步步清单会带你填好链接、问题和二维码海报。'))
        elif q.startswith('How much does Scan Buddy cost'):
            pay_en = 'Payment is by card through Stripe, in Singapore dollars' if rg.paid else 'You pay in Singapore dollars, and we arrange payment with you on WhatsApp'
            pay_zh = '通过 Stripe 刷卡付款，以新加坡元计算' if rg.paid else '以新加坡元付款，我们通过 WhatsApp 和你安排'
            f = (Z('How much does Scan Buddy cost in Singapore, and can I cancel?', 'Scan Buddy 在新加坡多少钱？可以取消吗？'),
                 Z('About S$' + day + ' a day: S$' + str(SB['m']) + ' a month, or S$' + SB['yf'] + ' a year (about S$' + str(SB['per']) + ' a month, save S$' + str(SB['save']) + '). ' + pay_en + '. You can cancel anytime; access continues until the end of the period you paid for. ' + SB_FAQ_BONUS_SG[0] + ' Scan Buddy is also included in AI Academy Yearly and the Masterclass.',
                   '大约每天 S$' + day + '：每月 S$' + str(SB['m']) + '，或每年 S$' + SB['yf'] + '（约每月 S$' + str(SB['per']) + '，省 S$' + str(SB['save']) + '）。' + pay_zh + '。随时可以取消，已付款的期间结束前仍可使用。' + SB_FAQ_BONUS_SG[1] + 'AI 学院年付和大师班也已包含 Scan Buddy。'))
        elif 'PDPA' in q:
            f = (Z('Is customer data safe, and which data protection law applies?', '顾客资料安全吗？适用哪一项资料保护法？'),
                 Z('Yes. Scan Buddy is run by Top Creation Media, a company registered in Malaysia, under Malaysia\'s Personal Data Protection Act 2010. For customers in Singapore, we also handle personal data in line with Singapore\'s Personal Data Protection Act (PDPA). Customers do not give their name to write a post, each shop only sees its own members and private notes, and we do not sell personal data.',
                   '是的。Scan Buddy 由在马来西亚注册的 Top Creation Media 依据马来西亚《2010 年个人资料保护法》营运。对于新加坡的客户，我们也会按照新加坡《个人资料保护法》（PDPA）处理个人资料。顾客写贴文不需要填名字，每家店只看得到自己的会员和私下意见，我们也不会出售个人资料。'),
                 '/privacy')
            Z(f[1] + ' ' + SB_PRIVACY_LINK, _PAIRS[' '.join(f[1].split())] + _PAIRS[SB_PRIVACY_LINK])
        else:
            f = (sg_copy(f[0]), sg_copy(f[1])) + tuple(f[2:])
        out.append(f)
    return out


def sb_faq_items(rg=None):
    """(question, answer) pairs for FAQPage JSON-LD: a linked sentence is appended as plain text."""
    return [(f[0], f[1] + (' ' + SB_PRIVACY_LINK if len(f) > 2 else '')) for f in sb_faq(rg)]


def sb_faq_section(rg=None):
    rows = []
    for f in sb_faq(rg):
        link = f' <a href="{f[2]}">{esc(SB_PRIVACY_LINK)}</a>' if len(f) > 2 else ''
        rows.append(f'        <details><summary>{esc(f[0])}</summary><p>{esc(f[1])}{link}</p></details>')
    return f'''    <section class="tile tile-raise" id="faq">
      <div style="max-width:900px;margin:0 auto">
        {head(esc(Z('Questions, answered.', '常见问题')), 'FAQ', style='margin-bottom:48px')}
        <div class="faq" data-rv>
{chr(10).join(rows)}
      </div>
      </div>
    </section>'''


# ------------------------------------------------ HowTo (customer flow) and offers for JSON-LD
def sb_howto_ld(rg=None):
    page_url = SITE + ((rg or MY).pre + '/scan-buddy').lstrip('/')
    return {'@type': 'HowTo', 'name': Z('How a customer leaves a review with Scan Buddy', '顾客怎样用 Scan Buddy 留评价'),
            'description': Z('Four steps, about one minute, on the customer\'s own phone. No app download.', '4 个步骤，大约一分钟，在顾客自己的手机上完成，不用下载 App。'),
            'totalTime': 'PT1M', 'tool': [{'@type': 'HowToTool', 'name': Z('A phone camera', '手机相机')}],
            'step': [{'@type': 'HowToStep', 'position': i, 'name': t, 'text': d, 'url': page_url + '#screens'}
                     for i, (_, _, t, d, _, _) in enumerate(SB_CUSTOMER_STEPS, 1)]}


def sb_offers_ld(rg=None):
    rg = rg or MY
    SB = rg.sb

    def offer(name, price, unit, dur, pay):
        return {'@type': 'Offer', 'name': name, 'price': str(price), 'priceCurrency': rg.iso, 'url': rg.pay.get(pay) or SITE + (rg.pre + '/scan-buddy').lstrip('/') + '#plans',
                'availability': 'https://schema.org/InStock', 'category': 'subscription',
                'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': str(price), 'priceCurrency': rg.iso,
                                       'unitCode': unit, 'billingDuration': dur, 'referenceQuantity': {'@type': 'QuantitativeValue', 'value': 1, 'unitCode': unit}}}
    if rg is not MY:
        return [offer(Z('Scan Buddy monthly (Singapore)', 'Scan Buddy 月付（新加坡）'), SB['m'], 'MON', 'P1M', 'sb_m'),
                offer(Z('Scan Buddy yearly (Singapore)', 'Scan Buddy 年付（新加坡）'), SB['y'], 'ANN', 'P1Y', 'sb_y')]
    return [offer(Z('Scan Buddy monthly (launch price)', 'Scan Buddy 月付（开业价）'), SB['m'], 'MON', 'P1M', 'sb_m'),
            offer(Z('Scan Buddy yearly (launch price)', 'Scan Buddy 年付（开业价）'), SB['y'], 'ANN', 'P1Y', 'sb_y')]


# ------------------------------------------------ guides row (Insights articles about reviews and loyalty)
SB_GUIDES = ['get-more-google-reviews-malaysia', 'google-review-qr-code', 'digital-stamp-card-malaysia']


def sb_guides():
    import insights as _INS
    arts = {a['slug']: a for a in _INS.ARTICLES}
    cards = ''.join(f'''<a class="post-card" href="/insights/{s}" data-rv>
          <h3 class="h3">{esc(arts[s]['short'])}</h3>
          <p>{esc(arts[s]['card'])}</p>
          <span class="post-more">{esc(_INS.LABELS['readmore'])} {ARROW}</span>
        </a>''' for s in SB_GUIDES if s in arts)
    return f'''    <section class="tile" id="guides">
      <div class="wrap">
        {head(esc(Z('Guides for more reviews and regulars', '更多评价与回头客的指南')), esc(Z('Guides', '指南')))}
        <div class="post-grid">{cards}</div>
      </div>
    </section>'''


# ------------------------------------------------ closing statement: we grow with the shops that use us
# Only features that really shipped go in the "recently added" list. Never promise a future feature or a date here.
SB_GROW = dict(
    eyebrow=Z('Built with shop owners', '和老板们一起做'),
    h1=Z('The more shops use Scan Buddy,', '用的商家越多，'),
    h2=Z('the better it gets.', 'Scan Buddy 就越好用。'),
    p=Z('We keep adding features, and every update comes from what shop owners tell us. Missing something for your shop? WhatsApp us your idea. We read every message, and we want to grow together with you.',
        '我们一直在加新功能，每一次更新都来自老板们告诉我们的需要。你的店还缺什么？WhatsApp 告诉我们你的想法。每一条我们都会看，我们想和你一起成长。'),
    btn=Z('Tell us what you need', '告诉我们你想要的功能'),
    ask=Z("Hi, I use (or want to use) Scan Buddy. Here's a feature idea for my shop: ", '你好，我在用（或想用）Scan Buddy。我想要这个功能：'),
    new_t=Z('Recently added', '最近新增'),
    # (icon, text): every item gets the same small neon sticker as the rest of the page
    new=[('share', Z('Lemon8, Threads, TikTok and Shopee sharing', 'Lemon8、Threads、TikTok、Shopee 分享')), ('story', Z('IG Story maker', 'IG Story 制作')),
         ('image', Z('Photo templates', '照片模板')), ('cake', Z('Membership with a birthday treat', '会员与生日礼')), ('ticket', Z('Return-visit voucher', '回头客优惠券')),
         ('megaphone', Z('Shop campaigns', '店铺活动')), ('userplus', Z('Join as a member with Gmail or phone, no code to type', '用 Gmail 或电话加入会员，不用验证码')),
         ('globe', Z('Merchant dashboard in Bahasa Melayu', '马来文商家后台')), ('pin', Z('Singapore edition', '新加坡版'))],
)
# Line icons only used in this section (same stroke style as ICON_PATHS)
_GROW_ICONS = dict(ICON_PATHS,
    share='M18 8a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 22a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM8.59 13.51l6.83 3.98M15.41 6.51l-6.82 3.98',
    story='M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zM16 11.37a4 4 0 1 1-7.91 1.17A4 4 0 0 1 16 11.37zM17.5 6.5h.01',
    image='M5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM8.5 10a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zM21 15l-5-5L5 21',
    userplus='M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M8.5 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM20 8v6M23 11h-6',
    globe='M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z',
    pin='M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0zM12 13a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
    shop='M3 9l1.5-5h15L21 9M4 9v11h16V9M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0M9 20v-6h6v6',
)


def _gico(name):
    return f'<span class="ico" aria-hidden="true">{_SVG.format(w="1.8", d=_GROW_ICONS[name])}</span>'


def sb_grow_html(t, conv=''):
    """Big closing statement near the end of the Scan Buddy page (EN, 中文, BM, SG): feedback and recent updates.
    Recent updates: a grid of equal rows, each with its own sticker. The referral offer lives in the Offers section (sb_offers_html)."""
    oc = f' onclick="{conv}"' if conv else ''
    items = ''.join(f'<li>{_gico(i)}<span class="sbg-x">{esc(x)}</span></li>' for i, x in t['new'])
    return f'''    <section class="tile sbg" id="grow">
      <div class="sbg-glow" aria-hidden="true"></div>
      <div class="wrap sbg-wrap">
        <div class="eyebrow" data-rv>{esc(t['eyebrow'])}</div>
        <h2 class="sbg-h" data-rv><span>{esc(t['h1'])}</span> <span class="accent">{esc(t['h2'])}</span></h2>
        <p class="sbg-p" data-rv>{esc(t['p'])}</p>
        <div class="btn-row sbg-cta" data-rv><a class="btn btn-primary btn-lg" href="{wa(t['ask'])}"{oc} target="_blank" rel="noopener"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>{esc(t['btn'])}</a></div>
        <div class="sbg-grid">
          <div class="sbg-card sbg-new" data-rv><div class="sbg-top">{_gico('sparkles')}<h3 class="sbg-t">{esc(t['new_t'])}</h3></div><ul class="sbg-list">{items}</ul></div>
        </div>
      </div>
    </section>'''


# ------------------------------------------------ offers: every Scan Buddy offer in one place, right after the plans
# Three boxes: pay yearly (gold, a short summary that points back to the yearly card), refer a shop (red), reseller
# programme (neon glass). Singapore has no reseller programme for now: its Offers (the /sg pages and the S$ templates
# on the Malaysian pages) show the first two boxes only, and no reseller wording. They follow the site's offer highlight pattern (site.css, "Offer highlight pattern"): a solid
# gold or red tag with an icon, an outlined and tinted box, and a gift row for every free item. The referral rules must match the Scan Buddy app (scan-buddy repo, src/lib/referrals.ts):
# one free month per referred shop once that shop has paid and opened (two when it pays yearly, PR #1's referralMonths), added automatically, no limit on the number of
# shops, and no reward when the shop belongs to a reseller. The reward is for referring a shop owner, never for a review.
# The reseller numbers shown in the Offers box. blocks_reseller.py (exec'd later) asserts they match the programme.
SB_RSL = dict(lo=20, hi=30, renew=15, months=12)


def sb_offers_text(rg=None):
    rg = rg or MY
    SB, c, bt = rg.sb, rg.cur, sb_bonus_text(rg)
    lo, hi, RSL_RENEW, RSL_MONTHS = SB_RSL['lo'], SB_RSL['hi'], SB_RSL['renew'], SB_RSL['months']
    return dict(
        eyebrow=Z('Offers', '优惠'),
        h1=Z('Every Scan Buddy offer,', 'Scan Buddy 的全部优惠，'), h2=Z('in one place.', '一次看清楚。'),
        lede=Z('What you get for paying yearly, for referring another shop, and for selling Scan Buddy as a reseller.',
               '年付有什么、推荐其他商家有什么、当代理有什么，都写在这里。') if rg is MY else
             Z('What you get for paying yearly, and for referring another shop.', '年付有什么、推荐其他商家有什么，都写在这里。'),
        y_k=Z('Pay yearly', '年付'),
        y_big=Z(f"Save {c}{SB['save']}", f"省 {c}{SB['save']}"),
        y_sub=Z('plus 5 yearly bonuses', '再送 5 项年付福利') if rg is MY else Z('plus 3 yearly bonuses', '再送 3 项年付福利'),
        y_list=[Z(f"{c}{SB['yf']} a year, instead of {c}{SB['full']} for 12 monthly payments", f"每年 {c}{SB['yf']}，月付 12 个月要 {c}{SB['full']}")]
               + [h for ic, h, d in bt['items'] if ic not in ('chat', 'live')]
               + [Z("Yearly members' WhatsApp Community and live training", '年付会员 WhatsApp 社群与直播教学')],
        y_note=bt['note'],
        y_btn=Z('See the yearly plan', '查看年付配套'),
        r_k=Z('Refer a shop', '推荐商家'),
        r_big=Z('Up to 2 months free', '最多多 2 个月免费'),
        r_sub=Z('for every shop you refer', '每推荐 1 家店开通'),
        r_steps=[Z('Share your referral link or code. You find it in your merchant dashboard.', '分享你的推荐链接或推荐码，在商家后台就能找到。'),
                 Z('That shop pays and opens on Scan Buddy.', '对方付款，并在 Scan Buddy 开店。'),
                 Z('Your shop gets 1 more month free automatically, or 2 months when that shop pays yearly.', '你的店自动多 1 个月免费；对方选年付，就多 2 个月。')],
        r_more=Z('No limit: refer 5 shops that pay yearly, get 10 free months.', '没有上限：推荐 5 家店选年付，就多 10 个月免费。'),
        r_note=Z('One free month for each new paying shop, two when it pays yearly. A shop that joined through a reseller does not count. The reward is for referring a shop owner, never for a review.',
                 '每一家新付费商家算 1 个月，年付算 2 个月。通过代理加入的商家不计算。奖励只给推荐商家老板，和评价完全无关。') if rg is MY else
               Z('One free month for each new paying shop, two when it pays yearly. The reward is for referring a shop owner, never for a review.',
                 '每一家新付费商家算 1 个月，年付算 2 个月。奖励只给推荐商家老板，和评价完全无关。'),
        r_btn=Z('Ask us on WhatsApp', 'WhatsApp 问我们'),
        r_ask=Z("Hi, I'd like to know about the Scan Buddy referral programme (refer a shop, get up to 2 months free).", '你好，我想了解 Scan Buddy 推荐计划（推荐一位商家开店，最多多 2 个月免费）。'),
    ) | (dict(
        p_k=Z('Become a reseller', '成为代理'),
        p_big=Z(f'Earn {lo}–{hi}%', f'赚 {lo}–{hi}% 佣金'),
        p_sub=Z('commission on every shop you bring in', '你带来的每一家店都有'),
        p_list=[Z(f'{lo}% to {hi}% of every payment in a shop\'s first {RSL_MONTHS} months', f'商家头 {RSL_MONTHS} 个月的每一次付款，佣金 {lo}% 至 {hi}%'),
                Z(f'{RSL_RENEW}% on every renewal after that', f'之后每一次续费，佣金 {RSL_RENEW}%'),
                Z('Paid out in the same month the shop pays', '商家哪个月付款，佣金就在哪个月结算')],
        p_note=Z('By application: TCM approves every reseller. A shop counts for the reseller programme or for the merchant referral, never both.',
                 '需要申请，由 TCM 批准。同一家店只能算代理计划或商家推荐其中一项，不会重复奖励。'),
        p_btn=Z('See the reseller programme', '看代理计划'),
    ) if rg is MY else {})   # Singapore has no reseller programme (for now): its Offers show two boxes, never a reseller card


def sb_offers_inner(t, conv='', reseller=None, swap=False):
    """The inside of the Offers section. swap: the Singapore version carried (inert) on a Malaysian page.
    reseller: the reseller programme page (Malaysia only). Without it (Singapore) the section has two boxes (.sbo-grid-2)."""
    oc = f' onclick="{conv}"' if conv else ''
    rv = '' if swap else ' data-rv'
    li = lambda xs: ''.join(f'<li>{esc(x)}</li>' for x in xs)
    rsl = f'''
          <article class="sbo-card sbo-neon"{rv}>
            <p class="sbo-k">{icon('sparkles')}<span>{esc(t['p_k'])}</span></p>
            <h3 class="sbo-h"><b>{esc(t['p_big'])}</b><span>{esc(t['p_sub'])}</span></h3>
            <ul class="sbo-list">{li(t['p_list'])}</ul>
            <p class="sbo-note">{esc(t['p_note'])}</p>
            <a class="btn btn-ghost" href="{reseller}">{esc(t['p_btn'])} {ARROW}</a>
          </article>''' if reseller and 'p_k' in t else ''
    return f'''{head(esc(t['h1']) + ' <span class="accent">' + esc(t['h2']) + '</span>', esc(t['eyebrow']), esc(t['lede']))}
        <div class="sbo-grid{'' if rsl else ' sbo-grid-2'}">
          <article class="sbo-card sbo-gold"{rv}>
            <p class="sbo-k">{STAR}<span>{esc(t['y_k'])}</span></p>
            <h3 class="sbo-h"><b>{esc(t['y_big'])}</b><span>{esc(t['y_sub'])}</span></h3>
            <ul class="sbo-list">{li(t['y_list'][:1])}</ul>
            <ul class="sbo-gifts">{li(t['y_list'][1:])}</ul>
            <p class="sbo-note">{esc(t['y_note'])}</p>
            <a class="btn btn-primary" href="#plans">{esc(t['y_btn'])}</a>
          </article>
          <article class="sbo-card sbo-red"{rv}>
            <p class="sbo-k">{icon('gift')}<span>{esc(t['r_k'])}</span></p>
            <h3 class="sbo-h"><b>{esc(t['r_big'])}</b><span>{esc(t['r_sub'])}</span></h3>
            <ol class="sbo-list sbo-steps">{li(t['r_steps'])}</ol>
            <p class="sbo-more">{esc(t['r_more'])}</p>
            <p class="sbo-note">{esc(t['r_note'])}</p>
            <a class="btn btn-ghost" href="{wa(t['r_ask'])}"{oc} target="_blank" rel="noopener">{esc(t['r_btn'])} {ARROW}</a>
          </article>{rsl}
        </div>'''


def sb_offers(rg=None):
    rg = rg or MY
    tpl = sb_sg_tpl('sb-offers-in', f'<div class="wrap" id="sb-offers-in">{sb_offers_inner(sb_offers_text(SG), CONV, swap=True)}\n      </div>') if rg is MY else ''
    return f'''    <section class="tile sbo" id="offers">
      <div class="wrap" id="sb-offers-in">
        {sb_offers_inner(sb_offers_text(rg), CONV, '/scan-buddy/reseller' if rg is MY else None)}
      </div>{tpl}
    </section>'''


def sb_jump_html(t):
    """A short "on this page" row under the hero: the page is long, so this is the map (what it is, how it works,
    what the shop gets, price, questions). t = (aria label, [(anchor, label), ...]); the Malay page passes its own."""
    links = ''.join(f'<a href="#{a}">{esc(x)}</a>' for a, x in t[1])
    return f'''    <nav class="sbj" aria-label="{esc(t[0])}"><div class="wrap sbj-in">{links}</div></nav>'''


SB_JUMP = (Z('On this page', '本页内容'), [
    ('how', Z('How it works', '怎么用')), ('why', Z('What you get', '带来什么')), ('features', Z('What is included', '包含什么')),
    ('plans', Z('Price', '价格')), ('offers', Z('Offers', '优惠')), ('faq', Z('FAQ', '常见问题'))])


# ------------------------------------------------ the story under the hero: the problem, then the product in 3 steps.
# Each section holds one idea; its cards sit in a .seq list, so on wide screens they arrive one after another
# (site.css), and on phones each one appears as it scrolls into view. t carries every string: the Malay page passes its own.
def sb_problem_html(t):
    pains = ''.join(f'<li class="stp" data-rv>{icon(ic)}<h3 class="stp-t">{esc(h)}</h3><p class="stp-d">{esc(d)}</p></li>' for ic, h, d in t['pains'])
    return f'''    <section class="tile tile-raise st" id="{t['id']}">
      <div class="wrap">
        {head(kwh(t['h']), esc(t['eyebrow']), kwh(t['lede']))}
        <ul class="stp-list seq">{pains}</ul>
        <p class="st-turn" data-rv>{kwh(t['turn'])}</p>
      </div>
    </section>'''


def sb_steps3_html(t):
    steps = ''.join(f'''<li class="st3" data-rv><div class="st3-top"><span class="st3-n">{i}</span>{icon(ic)}</div>
            <span class="st3-who{' st3-you' if you else ''}">{esc(who)}</span><h3 class="st3-t">{esc(h)}</h3><p class="st3-d">{esc(d)}</p></li>'''
                    for i, (ic, who, you, h, d) in enumerate(t['steps'], 1))
    return f'''    <section class="tile tile-dark st" id="{t['id']}">
      <div class="wrap">
        {head(kwh(t['h']), esc(t['eyebrow']), kwh(t['lede']))}
        <ol class="st3-list seq">{steps}</ol>
        <p class="st-rule" data-rv>{esc(t['rule'])}</p>
        <div class="btn-row st-more" data-rv><a class="btn btn-ghost" href="#{t['next']}">{esc(t['btn'])} {ARROW}</a></div>
      </div>
    </section>'''


SB_PROBLEM = dict(
    id='problem', eyebrow=Z('The problem', '问题在哪里'),
    h=KW('Most happy customers *never leave a review.*', '大部分满意的顾客*从来不留评价。*'),
    lede=KW('Not because they did not enjoy it. Writing one *takes effort*, so they pay, smile and leave.',
            '不是因为不满意，而是写评价*太麻烦*，所以付完钱、笑一笑就走了。'),
    pains=[('pen', Z('A blank review box', '空白的评价框'), Z('A plain review link opens an empty box. The customer has to think of what to write.', '普通的评价链接只打开一个空白框，顾客得自己想要写什么。')),
           ('search', Z('Following you takes a search', '想关注你，还得自己搜'), Z('To follow you, they have to look up your Instagram, TikTok or Xiaohongshu by name.', '想关注你，顾客得自己去搜你的 Instagram、TikTok 或小红书。')),
           ('ticket', Z('No easy way back', '没有让顾客回来的方法'), Z('Without a member card, you have no simple way to invite them back.', '没有会员卡，你就没有简单的方法请他们再来。'))],
    turn=KW('Scan Buddy turns that moment at the counter into *reviews, followers and members.*', 'Scan Buddy 把柜台前的那一刻，变成*评价、粉丝和会员。*'))

_CUST = Z('Your customer', '顾客')
SB_STEPS3 = dict(
    id='how', next='screens', eyebrow=Z('In 3 steps', '3 个步骤'),
    h=KW('From scan to results, *in 3 steps.*', '从扫码到成果，*只要 3 步。*'),
    lede=KW('Your customer needs *about a minute* and no app. You see the results in your dashboard.',
            '顾客只需要*大约一分钟*，不用下载 App。成果你在后台就看得到。'),
    steps=[('qr', _CUST, False, Z('Scan the QR code', '扫描二维码'), Z('Any phone camera opens your shop’s page in the browser. Nothing to download.', '用手机相机一扫就打开你店铺的页面，什么都不用下载。')),
           ('star', _CUST, False, Z('Review, follow, collect a stamp', '写评价、关注、集印章'),
            Z('They tap a few answers, AI drafts a review in their own words, and they post it themselves. They can follow you in one tap and collect a stamp for today’s visit.',
              '顾客点选几个答案，AI 用他自己的话写好评价，由他自己发布。还能一键关注你，并为今天的到店集一个印章。')),
           ('chart', Z('You', '你'), True, Z('See the results', '看到成果'),
            Z('Your Home screen shows this week’s scans, posts, members and stamps. Private feedback has its own inbox.', '后台首页显示本周的扫码、发帖、会员和盖章数据，私下反馈另有收件箱。'))],
    rule=Z('Customers always post themselves. Rewards are for visits, never for reviews.', '评价一定由顾客自己发布。奖励只给到店消费，从不用来换评价。'),
    btn=Z('See every screen', '看看每个画面'))


def sb_page(rg=None):
    rg = rg or MY
    ask = Z("Hi, I'd like to know more about Scan Buddy.", '你好，我想了解 Scan Buddy。') if rg is MY else Z("Hi, I'm in Singapore and I'd like to know more about Scan Buddy.", '你好，我在新加坡，想了解 Scan Buddy。')
    guides = f'\n\n{sb_guides()}' if rg is MY else ''   # the guides are written for Malaysian shops
    industries = f'\n\n{sb_industries()}' if rg is MY else ''   # the industry pages quote RM prices (tools/blocks_seo.py)
    return f'''{sb_hero(rg)}

{sb_jump_html(SB_JUMP)}

{sb_problem_html(SB_PROBLEM)}

{sb_steps3_html(SB_STEPS3)}

{sb_results(rg)}

{sb_customer_flow()}

{sb_member()}

{sb_social(rg)}

{sb_features()}

{sb_define(rg)}

{sb_merchant_flow(rg)}

{sb_staff()}

{sb_plans(rg)}

{sb_offers(rg)}

{sb_grow_html(SB_GROW, CONV)}

{sb_faq_section(rg)}{industries}{guides}

{cta(esc(Z('Start collecting real reviews this week.', '这个星期就开始收集真实评价。')), esc(Z('Questions first? WhatsApp us and we will show you a live demo.', '想先了解？WhatsApp 我们，给你看实际示范。')), Z('Ask us on WhatsApp', 'WhatsApp 我们'), ask)}'''

SB_APP_DESC = Z('A review, follower and membership QR code for shops in Malaysia: customers tap answers to 5 quick questions, AI drafts a genuine post in their own words that they post on Google, Facebook, Dianping or Xiaohongshu, and they can follow the shop and join its digital stamp card with no app download.', '给马来西亚店家用的评价、粉丝与会员二维码：顾客点选 5 道简单问题的答案，AI 用他自己的内容写成真实贴文，让他发到 Google、Facebook、大众点评或小红书，还能关注店家并加入电子集章卡，不用下载 App。')
