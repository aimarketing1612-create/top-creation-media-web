# Singapore edition (/sg, /sg/ai-classes, /sg/membership, /sg/scan-buddy and their /zh/sg mirrors).
# exec'd inside build_site.py after the Malaysian pages, so every shared block is available.
#
# Prices and payment links come from the SG region in tools/blocks_v2.py (AC_SG, SB_SG, PAY_SG).
# Rules for this edition: Singapore dollars only (no RM anywhere), no launch offer, no venue, dates or
# timetable (they are confirmed on WhatsApp), no client names, results or testimonials, and no learning promise
# (the free retake / one-to-one coaching promise belongs to the Malaysian Masterclass only).
# The Singapore Masterclass: 2 offline classes held in Singapore within one month, then 6 months of full course access.
# Scan Buddy in Singapore needs only the business name: never ask for a registration number or document.
SGA, SGS = SG.ac, SG.sb
SG_URL = SITE + 'sg'
SG_COUNTRY = {'@type': 'Country', 'name': 'Singapore'}

# Shared labels (nav, footer, region switch, geo banner): English -> Chinese for the /zh build
for _en, _zh in [('Singapore', '新加坡'), ('AI Classes', 'AI 课程'), ('Edition', '版本'), ('Country edition', '国家版本'), ('Dismiss', '关闭'),
                 ('See S$ prices', '查看新币价格'), ('See the Malaysia edition', '查看马来西亚版'),
                 ('You are in Singapore. Prices here are in Malaysian ringgit.', '你在新加坡。这一页的价格以马币计算。'),
                 ('You are in Malaysia. This is the Singapore edition.', '你在马来西亚。这一页是新加坡版。'),
                 ('Top Creation Media, Singapore home', 'Top Creation Media 新加坡首页'),
                 ('Singapore edition', '新加坡版'), ('Prices in S$', '价格以新币计算'), ('Malaysia edition', '马来西亚版'),
                 ('/ Plans', '/ 配套'), ('/ AI Classes', '/ AI 课程'), ('/ Singapore', '/ 新加坡'), ('/ Scan Buddy', '/ Scan Buddy')]:
    Z(_en, _zh)

SG_HI = Z("Hi, I'm in Singapore and I'd like to know more!", '你好，我在新加坡，想了解更多！')
SG_NAV = [('sg', '/sg', 'Singapore'), ('sg-ai', '/sg/ai-classes', 'AI Classes'), ('sg-mem', '/sg/membership', 'Plans'),
          ('sg-scan', '/sg/scan-buddy', 'Scan Buddy'), ('', '/marketing-services', 'Services'), ('', '/insights', 'Insights')]


def nav_sg(cur, slug=''):
    """Header of the Singapore edition: the pricing paths stay inside /sg; Services and Insights are shared pages."""
    def links(indent):
        return ('\n' + indent).join(f'<a href="{h}"{" aria-current=\"page\"" if k and k == cur else ""}>{l}</a>' for k, h, l in SG_NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
  <header class="nav nav-sg">
    <div class="progress" aria-hidden="true"><i></i></div>
    <div class="nav-in">
      <a class="brand" href="/sg" aria-label="Top Creation Media, Singapore home"><img src="/assets/tcm-wordmark-400.webp" alt="TCM Top Creation Media" width="400" height="167" fetchpriority="high"></a>
      <nav class="nav-links" aria-label="Main">
        {links('        ')}
        <a class="lang" href="/zh/{slug}" hreflang="zh-SG" lang="zh-Hans" data-lang-switch aria-label="中文 / English">中文</a>
        <a class="btn btn-primary btn-sm" href="{wa(SG_HI)}" onclick="{CONV}" target="_blank" rel="noopener"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>WhatsApp Us</a>
      </nav>
    </div>
    <nav class="subnav" aria-label="Pages"><div class="subnav-in">
        {links('        ')}
    </div></nav>
  </header>'''


FOOT_SG = f'''<footer class="foot">
    <div style="display:flex;align-items:center;gap:10px">
      <img src="/assets/tcm-wordmark-400.webp" alt="" width="400" height="167" loading="lazy" decoding="async" style="width:auto;height:30px">
      <span>© <span id="year">2026</span> Top Creation Media (202303107067) · Strategy. Execution. Growth.</span>
    </div>
    <div class="foot-links">
      <a href="/sg">Singapore</a>
      <a href="/sg/ai-classes">AI Classes</a>
      <a href="/sg/membership">Academy plans</a>
      <a href="/sg/scan-buddy">Scan Buddy</a>
      <a href="/marketing-services">Services</a>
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
  <a class="wa-float" href="{wa(SG_HI)}" onclick="{CONV}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp"><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="{WA_PATH}"/></svg></a>'''


def edition_bar(slug, cls='rise'):
    """The line at the top of every Singapore page: which edition this is, and the way to the Malaysian one."""
    return (f'<p class="edbar {cls}">{FLAGS["sg"]}<b>Singapore edition</b><span>Prices in S$</span>'
            f'<a href="{other_edition(slug)}">{FLAGS["my"]}Malaysia edition</a></p>')


def sg_pay_answer():
    """How paying in Singapore dollars works: card checkout for the plans with an SGD Stripe link, WhatsApp for the others."""
    if ac_all_card(SG) and SG.paid:
        return Z('Yes. Every plan on this page is charged in Singapore dollars, by credit or debit card through Stripe. You never pay in another currency.',
                 '可以。本页每个配套都以新加坡元扣款，通过 Stripe 用信用卡或扣账卡付款，不会以其他货币收费。')
    card = [AC_PAY_NAMES[k] for k in AC_KEYS if SG.pay.get(k)] + ([('Scan Buddy', 'Scan Buddy')] if SG.paid else [])
    if card:
        en = card[0][0] if len(card) == 1 else ', '.join(c[0] for c in card[:-1]) + ' and ' + card[-1][0]
        zh = '、'.join(c[1] for c in card)
        return Z('Yes. Every price on this page is in Singapore dollars. ' + en[0].upper() + en[1:] + (' is' if len(card) == 1 else ' are') + ' paid by credit or debit card through Stripe, charged in S$. For the other plans, tap the plan to message us on WhatsApp, and our team arranges payment in S$ with you.',
                 '可以。本页所有价格都以新加坡元计算。' + zh + '通过 Stripe 用信用卡或扣账卡付款，以新币扣款。其他配套点击后会通过 WhatsApp 联络我们，由我们的团队和你安排以新币付款。')
    return Z('Yes. Every price on this page is in Singapore dollars. Tap a plan to message us on WhatsApp, and our team arranges payment in S$ with you.',
             '可以。本页所有价格都以新加坡元计算。点击配套就会通过 WhatsApp 联络我们，由我们的团队和你安排以新币付款。')


SG_Q_PAY = Z('Can I pay in Singapore dollars?', '可以用新加坡元付款吗？')
# No venue, dates or timetable on the site: they are confirmed with each Masterclass student on WhatsApp.
SG_VENUE = Z('The venue and the dates of the 2 offline classes are shared on WhatsApp and confirmed with you before you pay.', '2 堂线下课的上课地点和日期会通过 WhatsApp 告诉你，并在你付款前和你确认。')
SG_MC_CORE = mc_feats(SG)


# =================================================================== /sg : the Singapore front page
def sg_skyline():
    """Line drawing of the Marina Bay skyline in the logo's neon line style. Decorative; it draws itself once."""
    parts = [
        # city towers, left
        'M38 300V214h30v86', 'M78 300V168l17-20 17 20v132', 'M122 300V118h34v182M130 118V96h18v22', 'M166 300V190h28v110', 'M204 300V236h24v64',
        # supertrees
        'M286 300v-70M286 230c-10-13-22-18-34-24M286 230c10-13 22-18 34-24M286 230c-4-14-10-22-18-30M286 230c4-14 10-22 18-30M246 204q40-24 80 0',
        'M356 300v-46M356 254c-7-9-15-13-24-17M356 254c7-9 15-13 24-17M356 254c-3-10-7-15-12-21M356 254c3-10 7-15 12-21M328 235q28-17 56 0',
        # Marina Bay Sands: three towers and the deck
        'M420 300l8-142h26l8 142M476 300l8-142h26l8 142M532 300l8-142h26l8 142', 'M408 152c52-17 124-19 190-9l12 9c-64-7-138-6-202 0z',
        # Flyer
        'M678 300l-26-78M678 300l26-78', 'M678 222m-70 0a70 70 0 1 0 140 0a70 70 0 1 0-140 0', 'M678 152v140M608 222h140M628.5 172.5l99 99M727.5 172.5l-99 99',
    ]
    lines = ''.join(f'<path pathLength="1" style="--d:{i * 110}" d="{d}"/>' for i, d in enumerate(parts))
    water = ''.join(f'<path d="M{x} {y}h{w}"/>' for x, y, w in ((60, 318, 120), (250, 322, 90), (420, 318, 170), (640, 322, 80), (150, 334, 70), (360, 336, 110), (540, 334, 90)))
    return ('<svg class="sgx-sky" viewBox="0 0 780 350" fill="none" aria-hidden="true" focusable="false">'
            '<defs><linearGradient id="sgx-line" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="780" y2="0">'
            '<stop offset="0" stop-color="#B455FF"/><stop offset=".5" stop-color="#5C8DFF"/><stop offset="1" stop-color="#35C4F0"/></linearGradient></defs>'
            f'<g class="sgx-sky-lines" stroke="url(#sgx-line)">{lines}</g>'
            '<path class="sgx-sky-sea" d="M0 300h780" stroke="url(#sgx-line)"/>'
            f'<g class="sgx-sky-water" stroke="url(#sgx-line)">{water}</g>'
            '<g class="sgx-sky-stars" fill="#FFD84D"><path d="M560 44l5 13 13 5-13 5-5 13-5-13-13-5 13-5z"/><path d="M226 86l3 8 8 3-8 3-3 8-3-8-8-3 8-3z"/>'
            '<circle cx="398" cy="60" r="2.2"/><circle cx="96" cy="58" r="1.8"/><circle cx="724" cy="96" r="1.8"/></g></svg>')


SG_OFFERS = [
    dict(key='ac_y', href='/sg/membership#plans', big=True,
         kick=Z('Online · Best value', '线上 · 最划算'), name=AC_NAMES['ac_y'], price=SGA['ytotal'], unit=Z('a year', '每年'),
         sub=Z('Save S$' + SGA['save'] + ' against 12 monthly payments', '比 12 次月付省 S$' + SGA['save']),
         desc=Z('Unlock every course instantly: all 7 AI modules and every marketing platform, with all replays, the Monthly Live & Q&A, multilingual courses (华文 · English · Bahasa Melayu) and all eligible learning materials. No coding needed.',
                '马上解锁全部课程：全部 7 个 AI 单元和所有营销平台，包含全部回放、每月直播与问答、多语言课程（华文 · English · Bahasa Melayu）和所有适用的学习资料，不需要写程序。'),
         ticks=[AC_Y_FEATS[0], AC_Y_FEATS[1], AC_Y_FEATS[5]],
         btn=Z('See the Annual plan', '了解年付配套')),
    dict(key='mc', href='/sg/ai-classes', big=False,
         kick=Z('In person in Singapore', '在新加坡线下上课'), name=AC_NAMES['mc'], price=SGA['mc'], unit=Z('one payment', '一次付清'),
         sub=Z('2 offline classes, then 6 months online', '2 堂线下课，接着 6 个月线上'),
         desc=Z('2 offline classes in Singapore within one month, then 6 months of full course access, the Monthly Live & Q&A and 6 months of complimentary Scan Buddy.', '一个月内在新加坡上 2 堂线下课，接着 6 个月全部课程开放、每月直播与问答，以及 6 个月免费 Scan Buddy。'),
         ticks=[], btn=Z('See the Masterclass', '了解大师班')),
    dict(key='ac_m', href='/sg/membership#plans', big=False,
         kick=Z('Online · Cancel anytime', '线上 · 随时取消'), name=AC_NAMES['ac_m'], price=str(SGA['m']), unit=Z('a month', '每月'),
         sub=Z('New course stages unlock month by month', '课程每月逐步解锁'),
         desc=Z('Start small: new course stages unlock as you keep paying, with the Monthly Live & Q&A, multilingual courses and learning materials. No Scan Buddy.', '轻松开始：持续付款，新的课程阶段逐月解锁，包含每月直播与问答、多语言课程和学习资料，不含 Scan Buddy。'),
         ticks=[], btn=Z('See the Monthly plan', '了解月付配套')),
    dict(key='sb', href='/sg/scan-buddy', big=False,
         kick=Z('AI tool for shops', '给店家的 AI 工具'), name='Scan Buddy', price=str(SGS['m']), unit=Z('a month', '每月'),
         sub=Z('or S$' + SGS['yf'] + ' a year, about S$' + str(SGS['per']) + ' a month', '或每年 S$' + SGS['yf'] + '，约每月 S$' + str(SGS['per'])),
         desc=Z('One QR code on your counter that turns walk-in customers into Google and Xiaohongshu reviews, followers and stamp-card members.', '柜台放一个二维码，把上门的顾客变成 Google 和小红书好评、粉丝和集章卡会员。'),
         ticks=[], btn=Z('See Scan Buddy', '了解 Scan Buddy')),
]

SG_WHY = [
    ('video', Z('Our crew regularly shoots in Singapore', '我们的团队经常到新加坡拍摄'),
     Z('We work with brands in Malaysia and Singapore, and our crew regularly shoots in Singapore.', '我们服务马来西亚和新加坡的品牌，拍摄团队也经常到新加坡工作。')),
    ('megaphone', Z('An agency that does the work', '一家真正在做营销的公司'),
     Z('We run ads, video, livestream and KOL campaigns for brands, with our own video and livestream studio. The checklists, calendars and prompts in our learning materials are the ones we use for our own clients.',
       '我们为品牌做广告、视频、直播和 KOL 项目，有自己的视频与直播棚。学习资料里的清单、日历和提示词，就是我们为客户工作时用的那一套。')),
    ('zap', Z('No coding, no tech background', '不需要写程序，也不需要科技背景'),
     Z('Every class starts from zero. If you can use WhatsApp and a browser, you can follow along.', '每一堂课都从零开始。会用 WhatsApp 和浏览器，就跟得上。')),
    ('book', Z('English and 中文', '英文和中文'),
     Z('Our pages, classes and WhatsApp support are in English and Chinese.', '我们的网页、课程和 WhatsApp 支援都有英文和中文。')),
]

SG_AC = academy_faq(SG)   # the shared academy questions, in S$ (see blocks_v2.py)
SG_FAQ = [
    (SG_Q_PAY, sg_pay_answer()),
    (Z('How much do TCM classes and tools cost in Singapore?', 'TCM 的课程和工具在新加坡多少钱？'),
     Z('The TCM Academy has three plans. Annual is S$' + SGA['ytotal'] + ' a year, the best value: every course unlocked instantly, all replays and 12 months of complimentary Scan Buddy. The Masterclass is S$' + SGA['mc'] + ', one payment: 2 offline classes in Singapore within one month, 6 months of full course access and 6 months of complimentary Scan Buddy. Monthly is S$' + str(SGA['m']) + ' a month, with new course stages unlocking month by month and no Scan Buddy. Scan Buddy on its own is S$' + str(SGS['m']) + ' a month or S$' + SGS['yf'] + ' a year, about S$' + str(SGS['per']) + ' a month.',
       'TCM 学院有三个配套。年付每年 S$' + SGA['ytotal'] + '，最划算：马上解锁全部课程、全部回放，以及 12 个月免费 Scan Buddy。大师班 S$' + SGA['mc'] + '，一次付清：一个月内在新加坡上 2 堂线下课、6 个月全部课程开放和 6 个月免费 Scan Buddy。月付每月 S$' + str(SGA['m']) + '，课程逐月解锁，不含 Scan Buddy。单独订阅 Scan Buddy 每月 S$' + str(SGS['m']) + '，或每年 S$' + SGS['yf'] + '，约每月 S$' + str(SGS['per']) + '。')),
    SG_AC[5],   # where the Masterclass classes are held
    SG_AC[1],   # Monthly is not every course on day one
    SG_AC[4],   # cancel anytime
    (Z('Is Top Creation Media a Singapore company?', 'Top Creation Media 是新加坡公司吗？'),
     Z('No. Top Creation Media is registered in Malaysia (SSM 202303107067) and works with brands in Malaysia and Singapore. Our crew regularly shoots in Singapore, and the Singapore pages are priced in Singapore dollars.',
       '不是。Top Creation Media 在马来西亚注册（SSM 202303107067），服务马来西亚和新加坡的品牌。我们的团队经常到新加坡拍摄，新加坡版页面的价格以新加坡元计算。')),
    (Z('Do you run marketing for Singapore brands, done for you?', '你们也替新加坡品牌代操营销吗？'),
     Z('Yes. Ads, content, video, livestream and KOL campaigns are quoted for each project. WhatsApp us with your goal and we send a quotation.',
       '有。广告、内容、视频、直播和 KOL 项目会按每个项目报价。把你的目标 WhatsApp 给我们，我们会发报价单。')),
]

SG_HUB_TITLE = 'AI Classes, Academy Plans & Scan Buddy in Singapore | TCM'
SG_HUB_DESC = (f'Top Creation Media, Singapore edition, in S$: Academy Annual S${SGA["ytotal"]}/year, Masterclass S${SGA["mc"]}, '
               f'Monthly S${SGA["m"]}/month, Scan Buddy S${SGS["m"]}/month.')
Z(SG_HUB_TITLE, 'AI 课程、学院配套与 Scan Buddy 新加坡版 | TCM')
Z(SG_HUB_DESC, f'Top Creation Media 新加坡版，价格以新币计算：学院年付每年 S${SGA["ytotal"]}、大师班 S${SGA["mc"]}、月付每月 S${SGA["m"]}、Scan Buddy 每月 S${SGS["m"]}。')
SG_ASK = Z("Hi, I'm in Singapore. I'd like to know which TCM class, plan or tool suits my business.", '你好，我在新加坡，想知道哪个 TCM 课程、配套或工具适合我的生意。')


def sg_offer(o):
    price = f'''<p class="sgx-price"><span class="sgx-cur">S$</span><b>{o['price']}</b><span class="sgx-unit">{esc(o['unit'])}</span></p>
            <p class="sgx-sub">{esc(o['sub'])}</p>'''
    go = f'<span class="sgx-go">{esc(o["btn"])} {ARROW}</span>'
    if o['big']:   # the lead offer: what it is on the left, what it costs on the right
        return f'''<a class="sgx-offer sgx-offer-big" href="{o['href']}" data-rv>
            <div class="sgx-offer-main">
            <span class="sgx-kick">{esc(o['kick'])}</span>
            <h3 class="sgx-name">{esc(o['name'])}</h3>
            <p class="sgx-desc">{esc(o['desc'])}</p>
            {ticks(o['ticks'])}
            </div>
            <div class="sgx-offer-pay">
            {price}
            {go}
            </div>
          </a>'''
    return f'''<a class="sgx-offer" href="{o['href']}" data-rv>
            <span class="sgx-kick">{esc(o['kick'])}</span>
            <h3 class="sgx-name">{esc(o['name'])}</h3>
            {price}
            <p class="sgx-desc">{esc(o['desc'])}</p>
            {go}
          </a>'''


def sg_hub_body():
    rail = ''.join(f'<a href="{o["href"]}"><span>{esc(o["name"])}</span><b>S${o["price"]}</b><small>{esc(o["unit"])}</small></a>' for o in SG_OFFERS)
    why = ''.join(f'<div class="sgx-why-row" data-rv>{icon(ic)}<div><dt>{esc(t)}</dt><dd>{esc(d)}</dd></div></div>' for ic, t, d in SG_WHY)
    return f'''    <section class="sgx-hero">
      <div class="sgx-hero-in">
        <div class="crumbs rise"><a href="/">Home</a> / Singapore</div>
        {edition_bar('sg')}
        <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z('AI marketing, made for', 'AI 营销，'))} <span class="accent">{esc(Z('Singapore businesses.', '为新加坡企业而设。'))}</span></h1>
        <p class="lede rise" style="animation-delay:.15s">{esc(Z('Unlock every AI and marketing course online, learn in person in a Singapore classroom, or put one QR code on your counter for more reviews. Every price on these pages is in Singapore dollars.', '在线上解锁全部 AI 与营销课程、在新加坡的课堂线下上课，或在柜台放一个二维码收集更多好评。这些页面的所有价格都以新加坡元计算。'))}</p>
        <div class="btn-row rise" style="animation-delay:.25s">
          <a class="btn btn-primary btn-lg" href="#offers">{esc(Z('See the four offers', '看看四个选择'))} {ARROW}</a>
          <a class="btn btn-ghost btn-lg" href="{wa(SG_ASK)}" onclick="{CONV}" target="_blank" rel="noopener">{esc(Z('WhatsApp us', 'WhatsApp 我们'))}</a>
        </div>
      </div>
      <div class="sgx-horizon">{sg_skyline()}</div>
      <nav class="sgx-rail sgx-rail-4 rise" style="animation-delay:.4s" aria-label="{esc(Z('Singapore prices', '新加坡价格'))}">{rail}</nav>
    </section>

    <section class="tile tile-raise" id="offers">
      <div class="wrap">
        {head(esc(Z('Four ways to start,', '四种开始的方式，')) + ' <span class="accent">' + esc(Z('priced in S$.', '以新币计价。')) + '</span>', esc(Z('What we offer in Singapore', '我们在新加坡提供什么')), esc(Z('Learn online, learn in a classroom, or start with one tool for your shop.', '在线上学、到课堂学，或先从一个店铺工具开始。')))}
        <div class="sgx-offers sgx-offers-4">
          {sg_offer(SG_OFFERS[0])}
          {sg_offer(SG_OFFERS[1])}
          {sg_offer(SG_OFFERS[2])}
          {sg_offer(SG_OFFERS[3])}
        </div>
      </div>
    </section>

    <section class="tile tile-dark" id="why">
      <div class="wrap sgx-why">
        <div class="sgx-why-head" data-rv>
          <div class="eyebrow">{esc(Z('Why TCM', '为什么选 TCM'))}</div>
          <h2 class="h2">{esc(Z('We do the marketing.', '我们自己在做营销，'))} <span class="accent">{esc(Z('Then we teach it.', '再把它教给你。'))}</span></h2>
          <p class="lede">{esc(Z('Top Creation Media is a digital marketing agency and an AI and marketing training studio. What you learn in class is what our own team does every working day.', 'Top Creation Media 是一家数码营销公司，也是 AI 与营销培训工作室。你在课堂上学的，就是我们团队每天在做的事。'))}</p>
        </div>
        <dl class="sgx-why-list">{why}</dl>
      </div>
      <div class="wrap">
        <div class="offer" data-rv style="margin-top:56px">
          <div><b>{esc(Z('Want it done for you instead?', '想直接交给我们做？'))}</b><span>{esc(Z('Ads, content, video and KOL campaigns for Singapore brands are quoted for each project.', '为新加坡品牌做的广告、内容、视频和 KOL 项目，会按每个项目报价。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="/marketing-services">{esc(Z('See marketing services', '了解营销服务'))}</a>
        </div>
      </div>
    </section>

{faq_section(SG_FAQ, 'tile-raise')}

{cta(esc(Z('Tell us about your business', '告诉我们你的生意，')) + ' <span class="accent">' + esc(Z('in Singapore.', '在新加坡。')) + '</span>', esc(Z('WhatsApp us and we will point you to the right class, plan or tool, and confirm dates and payment in S$.', 'WhatsApp 我们，我们会建议适合你的课程、配套或工具，并确认上课日期和新币付款方式。')), Z('WhatsApp us', 'WhatsApp 我们'), SG_ASK)}'''


def sg_offer_ld(name, price, slug, frag=''):
    return {'@type': 'Offer', 'name': name, 'price': str(price).replace(',', ''), 'priceCurrency': SG.iso, 'eligibleRegion': SG_COUNTRY,
            'url': SITE + slug + frag}


sg_hub_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebPage', '@id': SG_URL + '#page', 'name': Z('Top Creation Media: Singapore edition', 'Top Creation Media：新加坡版'), 'url': SG_URL, 'inLanguage': 'en-SG',
     'description': SG_HUB_DESC, 'isPartOf': {'@id': SITE + '#website'}, 'about': {'@id': ORG_ID}},
    {'@type': 'OfferCatalog', 'name': Z('TCM prices in Singapore (SGD)', 'TCM 新加坡价格（新币）'), 'url': SG_URL + '#offers', 'itemListElement': [
        sg_offer_ld(AC_NAMES['ac_y'], SGA['y'], 'sg/membership', '#plans'),
        sg_offer_ld(AC_NAMES['mc'], SGA['mc'], 'sg/ai-classes', '#masterclass'),
        sg_offer_ld(AC_NAMES['ac_m'], SGA['m'], 'sg/membership', '#plans'),
        sg_offer_ld(Z('Scan Buddy, monthly', 'Scan Buddy，月付'), SGS['m'], 'sg/scan-buddy'),
        sg_offer_ld(Z('Scan Buddy, yearly', 'Scan Buddy，年付'), SGS['yf'], 'sg/scan-buddy')]},
    faq_ld(SG_FAQ)]}


# =================================================================== /sg/membership (the Singapore academy plans page)
SG_MEM_TITLE = 'TCM Academy Plans Singapore | Monthly, Annual & Masterclass in S$'
SG_MEM_DESC = (f'TCM Academy in Singapore dollars: Annual S${SGA["ytotal"]}/year with every course unlocked instantly, '
               f'Masterclass S${SGA["mc"]} with 2 offline classes in Singapore, or Monthly S${SGA["m"]}/month.')
Z(SG_MEM_TITLE, 'TCM 学院配套新加坡版 | 月付、年付与大师班，以新币计价')
Z(SG_MEM_DESC, f'以新加坡元计价的 TCM 学院：年付每年 S${SGA["ytotal"]}，马上解锁全部课程；大师班 S${SGA["mc"]}，在新加坡上 2 堂线下课；或月付每月 S${SGA["m"]}。')
SG_MEM_FAQ = SG_AC + [(SG_Q_PAY, sg_pay_answer()), TRAINER_Q, refer_faq()]
sg_mem_ld = {'@context': 'https://schema.org', '@graph': [plans_ld(SG), faq_ld(SG_MEM_FAQ)]}
SG_MEM_INSIDE = [(t, d, {'/scan-buddy': '/sg/scan-buddy', '/ai-classes': '/sg/ai-classes'}.get(h, h), k, src, alt) for t, d, h, k, src, alt in MEM_INSIDE]


def sg_mem_body():
    return f'''    <section class="hero">
      <div class="hero-grid">
        <div>
          <div class="crumbs rise" style="margin-bottom:14px"><a href="/sg">Singapore</a> / Plans</div>
          {edition_bar('sg/membership')}
          <h1 class="h1 rise mem-h1" style="animation-delay:.05s">{MEM_H1}</h1>
          <p class="lede rise" style="animation-delay:.15s">{esc(mem_hero_lede(SG))}</p>
          <p class="lede-alt rise" style="animation-delay:.22s">{MEM_BEST}</p>
          <div class="btn-row rise" style="animation-delay:.3s">
            <a class="btn btn-primary" href="#plans">See plans {ARROW}</a>
            <a class="btn btn-ghost" href="#inside">What is inside</a>
          </div>
        </div>
        <div class="rise" style="animation-delay:.2s">{banner('mem-class', Z('Marketing trainer teaching a full class of students how to use AI', '营销导师在教一整班学员使用 AI')).replace(' data-rv', '')}</div>
      </div>
      <div style="height:88px"></div>
    </section>

{mem_inside(SG_MEM_INSIDE)}

{mem_why()}

    <section class="tile tile-raise mem" id="plans">
      <div class="wrap">
        {head(esc(Z('Choose your plan,', '选择你的配套，')) + ' <span class="accent">' + esc(Z('in Singapore dollars.', '以新加坡元计算。')) + '</span>', 'Pricing', MEM_PLANS_LEDE)}
        {plan_cards(SG)}
        {refer_box(SG)}
        {plans_terms(SG, privacy=True, academy=True)}
        {compare_table(SG)}
        <p class="cmp-note" data-rv>{esc(mem_cmp_note(SG))}</p>
        {join_steps(SG)}
        <div class="offer" data-rv>
          <div><b>{esc(Z('Only need Scan Buddy?', '只需要 Scan Buddy？'))}</b><span>{esc(Z('S$' + str(SGS['m']) + ' a month, or S$' + SGS['yf'] + ' a year.', '每月 S$' + str(SGS['m']) + '，或每年 S$' + SGS['yf'] + '。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="/sg/scan-buddy#plans">{esc(Z('See Scan Buddy plans', '查看 Scan Buddy 配套'))}</a>
        </div>
      </div>
    </section>

{faq_section(SG_MEM_FAQ, 'tile-raise')}

{cta('Start this month.', esc(Z('Unlock every course today with the Annual plan.', '用年付配套，今天就解锁全部课程。')), Z('Ask us on WhatsApp', 'WhatsApp 咨询我们'), SG.msg['ac_y'])}'''


# =================================================================== /sg/ai-classes : the Singapore Masterclass and the AI course, in S$
SG_AI_TITLE = 'AI Course Singapore | Hands-On AI Classes, No Coding | TCM'
SG_AI_DESC = (f'AI course for Singapore business owners and teams: 7 hands-on modules, no coding. TCM Masterclass S${SGA["mc"]}: '
              f'2 offline classes in Singapore, then 6 months online. Dates on WhatsApp.')
Z(SG_AI_TITLE, '新加坡 AI 课程 | 动手实战，不需要写程序 | TCM')
Z(SG_AI_DESC, f'给新加坡老板和团队的 AI 课程：7 个实战单元，不需要写程序。TCM 大师班 S${SGA["mc"]}：在新加坡上 2 堂线下课，接着 6 个月线上学习。上课日期通过 WhatsApp 确认。')
SG_AI_FAQ = [
    AI_FAQ[0],
    (Z('How much is the AI course for students in Singapore?', '新加坡学员上 AI 课程要多少钱？'),
     Z('The TCM Masterclass is S$' + SGA['mc'] + ', one payment: 2 offline classes in Singapore within one month, then 6 months of full course access, including all 7 AI modules. The Annual plan is S$' + SGA['ytotal'] + ' a year and unlocks every course instantly. On the Monthly plan, S$' + str(SGA['m']) + ' a month, new course stages unlock month by month.',
       'TCM 大师班 S$' + SGA['mc'] + '，一次付清：一个月内在新加坡上 2 堂线下课，接着 6 个月全部课程开放，包括全部 7 个 AI 单元。年付配套每年 S$' + SGA['ytotal'] + '，马上解锁全部课程。月付配套每月 S$' + str(SGA['m']) + '，新的课程阶段逐月解锁。')),
    (Z('Can I attend the classes from Singapore?', '我在新加坡，可以上课吗？'),
     Z('Yes. The 2 offline classes of the Singapore Masterclass are held in Singapore, within one month. The venue and the dates are shared on WhatsApp and confirmed with you before you pay, so you know exactly where and when you would attend. The Annual and Monthly plans are fully online.',
       '可以。新加坡大师班的 2 堂线下课在新加坡上，一个月内完成。上课地点和日期会通过 WhatsApp 告诉你，并在你付款前和你确认，让你清楚知道在哪里、什么时候上课。年付和月付配套都是完全线上的。')),
    (SG_Q_PAY, sg_pay_answer()),
    (Z('What is included in the S$' + SGA['mc'] + ' Masterclass?', 'S$' + SGA['mc'] + ' 的大师班包含什么？'),
     Z('2 offline classes in Singapore within one month, taught by our trainers. Then 6 months of full course access, the Monthly Live & Q&A, all eligible course materials and 6 months of complimentary Scan Buddy.',
       '一个月内在新加坡上 2 堂由导师授课的线下课。接着 6 个月全部课程开放、每月直播与问答、所有适用的课程资料，以及 6 个月免费 Scan Buddy。')),
    AI_FAQ[1],
    (Z('Can I cancel the Masterclass?', '大师班可以取消吗？'),
     Z('The Masterclass is a single payment, not a subscription, so there is nothing to cancel later. Once your first class has started, the payment is final. If you continue with the Monthly or Annual plan afterwards, you can cancel that anytime. See our Terms for the full payment policy.',
       '大师班是一次付清，不是订阅，所以之后没有需要取消的项目。第一堂课开始后，付款即为最终。之后如果续订月付或年付配套，可以随时取消。完整的付款说明请看条款。')),
]
SG_AI_FAQ.append(refer_faq())
SG_AI_TEACHES = ['ChatGPT, Claude and Gemini for business', 'AI video', 'AI graphics', 'AI captions and copywriting', 'AI websites and SEO', 'AI automation', 'AI marketing']
sg_ai_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Course', 'name': Z('AI Course for Singapore Businesses: TCM Masterclass', '给新加坡企业的 AI 课程：TCM 大师班'),
     'description': Z('Hands-on AI course with no coding, priced in Singapore dollars: ChatGPT, Claude and Gemini, AI video, AI graphics, AI websites and SEO, AI captions, AI automation and AI marketing. 2 offline classes in Singapore within one month, taught by trainers, then 6 months of full course access.',
                      '以新加坡元计价、不需要写程序的 AI 实战课程：ChatGPT、Claude 和 Gemini，AI 视频、AI 设计、AI 网站与 SEO、AI 文案、AI 自动化和 AI 营销。一个月内在新加坡上 2 堂由导师授课的线下课，接着 6 个月全部课程开放。'),
     'provider': {'@id': ORG_ID}, 'url': SITE + 'sg/ai-classes', 'inLanguage': ['en', 'zh'], 'educationalLevel': 'Beginner', 'teaches': SG_AI_TEACHES,
     'isAccessibleForFree': False, 'audience': {'@type': 'Audience', 'audienceType': 'Business owners, marketing teams and staff in Singapore'},
     'offers': dict(sg_offer_ld(AC_NAMES['mc'], SGA['mc'], 'sg/ai-classes', '#masterclass'), category='Paid'),
     'timeRequired': 'P6M',
     'hasCourseInstance': [{'@type': 'CourseInstance', 'courseMode': 'Blended', 'courseWorkload': 'P6M',
                            'description': Z('2 offline classes in Singapore within one month, then 6 months of full online course access. The venue and dates are confirmed on WhatsApp.', '一个月内在新加坡上 2 堂线下课，接着 6 个月线上全部课程开放。地点和日期通过 WhatsApp 确认。')}]},
    faq_ld(SG_AI_FAQ)]}


def sg_mc_section():
    href, track = SG.link('mc', SG.msg['mc']), SG.track('mc')
    return f'''    <section class="tile tile-raise" id="masterclass">
      <div class="wrap">
        <div class="sgx-live" data-rv>
          <div class="sgx-live-body">
            <div class="eyebrow">{esc(Z('TCM Masterclass · Singapore pricing', 'TCM 大师班 · 新加坡价格'))}</div>
            <h2 class="h2">{esc(Z('Two classes in Singapore, six months online.', '在新加坡上 2 堂课，线上学 6 个月，'))} <span class="accent">{esc(Z('One payment.', '一次付清。'))}</span></h2>
            <p class="lede">{esc(Z('Learn in person first: our trainers teach 2 offline classes in Singapore within one month, with you practising on your own business. Then keep going with 6 months of full course access, including all 7 AI modules, the Monthly Live & Q&A and 6 months of complimentary Scan Buddy.', '先到现场学：一个月内由导师在新加坡上 2 堂线下课，用你自己的生意练习。接着 6 个月全部课程开放，包括全部 7 个 AI 单元、每月直播与问答，以及 6 个月免费 Scan Buddy。'))}</p>
            {ticks(SG_MC_CORE)}
            <p class="sgx-live-when">{icon('calendar')}<span>{esc(SG_VENUE)}</span></p>
          </div>
          <div class="sgx-live-pay">
            <span class="plan-flag">{esc(Z('In person in Singapore', '在新加坡线下上课'))}</span>
            <p class="sgx-price sgx-price-xl"><span class="sgx-cur">S$</span><b>{SGA['mc']}</b></p>
            <p class="sgx-live-unit">{esc(Z('one payment · 6 months of access', '一次付清 · 6 个月课程开放'))}</p>
            <a class="btn btn-primary btn-lg" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(Z('Join the Masterclass', '报名大师班'))}</a>{_secure(SG, 'mc')}
            <p class="sgx-live-alt">{esc(Z('Prefer to learn online?', '想在线上学？'))} <a href="#ways">{esc(Z('Annual plan, S$' + SGA['ytotal'] + ' a year', '年付配套，每年 S$' + SGA['ytotal']))}</a></p>
          </div>
        </div>
      </div>
    </section>'''


def sg_ai_body():
    top = hero([("Singapore", "/sg"), ("AI Classes", "")], esc(Z('A practical AI course', '动手实战的 AI 课程，')) + ' <span class="accent">' + esc(Z('for Singapore businesses.', '为新加坡企业而设。')) + '</span>',
               esc(Z('Learn to use AI for video, graphics, captions, websites and automation. No coding, no tech background. The TCM Masterclass is S$' + SGA['mc'] + ': 2 offline classes in Singapore within one month, then 6 months of full course access.',
                     '学会用 AI 做视频、设计、文案、网站和自动化。不需要写程序，也不需要科技背景。TCM 大师班 S$' + SGA['mc'] + '：一个月内在新加坡上 2 堂线下课，接着 6 个月全部课程开放。')),
               btns((Z('See the Masterclass price', '查看大师班价格'), '#masterclass'), ('See the 7 modules', '#curriculum')),
               f'<p class="sgx-when rise" style="animation-delay:.42s">{esc(SG_VENUE)}</p>')
    top = top.replace('<h1 class="h1 rise"', edition_bar('sg/ai-classes') + '\n      <h1 class="h1 rise"', 1)
    return f'''{top}

{ai_who(banner('mem-class', Z('Marketing trainer teaching a full class of students how to use AI', '营销导师在教一整班学员使用 AI')))}

{ai_curriculum()}

{module_samples(SG)}
{ai_how()}

{ai_unlock()}

{ai_live()}

{sg_mc_section()}

{learn_ways(SG)}

{faq_section(SG_AI_FAQ, 'tile-raise')}

{cta('Ready to put AI to work?', esc(Z('Tell us about your business and we will share the next class dates and venue.', '告诉我们你的生意情况，我们会告诉你下一期的上课日期和地点。')), Z('WhatsApp us about the Masterclass', 'WhatsApp 询问大师班'), SG.msg['mc'])}'''


# =================================================================== /sg/scan-buddy
SG_SB_TITLE = 'Scan Buddy Singapore | Reviews, Followers & Membership QR | TCM'
SG_SB_DESC = (f'Scan Buddy for shops in Singapore: one QR code for more real Google, Xiaohongshu and Facebook reviews, followers and a stamp-card membership. '
              f'S${SGS["m"]}/month or S${SGS["yf"]}/year.')
Z(SG_SB_TITLE, 'Scan Buddy 新加坡版 | 好评、粉丝与会员二维码 | TCM')
Z(SG_SB_DESC, f'给新加坡店家的 Scan Buddy：一个二维码带来更多真实的 Google、小红书和 Facebook 好评、粉丝，还有会员集章卡。每月 S${SGS["m"]}，或每年 S${SGS["yf"]}。')
SG_SB_APP = {'@type': 'SoftwareApplication', '@id': SITE + 'sg/scan-buddy#app', 'name': 'Scan Buddy', 'description': sg_copy(SB_APP_DESC), 'url': SITE + 'sg/scan-buddy',
             'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'publisher': {'@id': ORG_ID}, 'inLanguage': ['en', 'zh-Hans'],
             'offers': sb_offers_ld(SG)}
for _o in SG_SB_APP['offers'][:2]:
    _o['eligibleRegion'] = SG_COUNTRY


def sg_sb_body():
    body = sb_page(SG)
    return body.replace('<nav class="sbx-langs', edition_bar('sg/scan-buddy') + '\n          <nav class="sbx-langs', 1)


SG_PAGES = [
    ('sg.html', 'sg', SG_HUB_TITLE, SG_HUB_DESC, 'sg', sg_hub_ld, sg_hub_body(), ()),
    ('sg/ai-classes.html', 'sg/ai-classes', SG_AI_TITLE, SG_AI_DESC, 'sg-ai', sg_ai_ld, sg_ai_body(), ()),
    ('sg/membership.html', 'sg/membership', SG_MEM_TITLE, SG_MEM_DESC, 'sg-mem', sg_mem_ld, sg_mem_body(), ()),
    ('sg/scan-buddy.html', 'sg/scan-buddy', SG_SB_TITLE, SG_SB_DESC, 'sg-scan',
     {'@context': 'https://schema.org', '@graph': [SG_SB_APP, sb_howto_ld(SG), faq_ld(sb_faq_items(SG))]}, sg_sb_body(), ()),
]

# The Insights article "AI courses in Singapore" quotes the Masterclass price: stop the build if the two drift apart.
import insights as _INS_SG
assert f"S${SGA['mc']}, one payment" in str(next(a for a in _INS_SG.ARTICLES if a['slug'] == 'ai-course-singapore')), \
    'tools/insights.py: the ai-course-singapore article no longer matches the Singapore Masterclass price'
