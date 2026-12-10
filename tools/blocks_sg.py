# Singapore edition (/sg, /sg/ai-classes, /sg/membership, /sg/scan-buddy and their /zh/sg mirrors).
# exec'd inside build_site.py after the Malaysian pages, so every shared block is available.
#
# Prices and payment links come from the SG region in tools/blocks_v2.py (MEM_SG, SB_SG, LIVE_SG, PAY_SG).
# Rules for this edition: Singapore dollars only (no RM anywhere), no launch offer, no venue, dates or
# timetable (they are confirmed on WhatsApp), no client names, results or testimonials, and no learning promise
# (the free retake / one-to-one coaching promise belongs to the Malaysian Live Class only: owner confirmed).
# Scan Buddy in Singapore needs only the business name: never ask for a registration number or document.
SGM, SGS, SGL, SGC = SG.mem, SG.sb, SG.live, SG.course
SG_URL = SITE + 'sg'
SG_COUNTRY = {'@type': 'Country', 'name': 'Singapore'}

# Shared labels (nav, footer, region switch, geo banner): English -> Chinese for the /zh build
for _en, _zh in [('Singapore', '新加坡'), ('AI Classes', 'AI 课程'), ('Edition', '版本'), ('Country edition', '国家版本'), ('Dismiss', '关闭'),
                 ('See S$ prices', '查看新币价格'), ('See the Malaysia edition', '查看马来西亚版'),
                 ('You are in Singapore. Prices here are in Malaysian ringgit.', '你在新加坡。这一页的价格以马币计算。'),
                 ('You are in Malaysia. This is the Singapore edition.', '你在马来西亚。这一页是新加坡版。'),
                 ('Top Creation Media, Singapore home', 'Top Creation Media 新加坡首页'),
                 ('Singapore edition', '新加坡版'), ('Prices in S$', '价格以新币计算'), ('Malaysia edition', '马来西亚版'),
                 ('/ Membership', '/ 会员'), ('/ AI Classes', '/ AI 课程'), ('/ Singapore', '/ 新加坡'), ('/ Scan Buddy', '/ Scan Buddy')]:
    Z(_en, _zh)

SG_HI = Z("Hi, I'm in Singapore and I'd like to know more!", '你好，我在新加坡，想了解更多！')
SG_NAV = [('sg', '/sg', 'Singapore'), ('sg-ai', '/sg/ai-classes', 'AI Classes'), ('sg-mem', '/sg/membership', 'Membership'),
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
      <a href="/sg/membership">Membership</a>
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
    """How paying in Singapore dollars works: card checkout once PAY_SG is filled in, WhatsApp until then."""
    if SG.paid:
        return Z('Yes. Every plan on this page is charged in Singapore dollars, by credit or debit card through Stripe. You never pay in another currency.',
                 '可以。本页每个配套都以新加坡元扣款，通过 Stripe 用信用卡或扣账卡付款，不会以其他货币收费。')
    if sg_card_plan():   # Course + Live has card checkout; the other plans are arranged on WhatsApp
        return Z('Yes. Every price on this page is in Singapore dollars. ' + sg_card_plan()[0] + ' paid by credit or debit card through Stripe, charged in S$. For the other plans, tap the plan to message us on WhatsApp, and our team arranges payment in S$ with you.',
                 '可以。本页所有价格都以新加坡元计算。' + sg_card_plan()[1] + '通过 Stripe 用信用卡或扣账卡付款，以新币扣款。其他配套点击后会通过 WhatsApp 联络我们，由我们的团队和你安排以新币付款。')
    return Z('Yes. Every price on this page is in Singapore dollars. Tap a plan to message us on WhatsApp, and our team arranges payment in S$ with you.',
             '可以。本页所有价格都以新加坡元计算。点击配套就会通过 WhatsApp 联络我们，由我们的团队和你安排以新币付款。')


SG_Q_PAY = Z('Can I pay in Singapore dollars?', '可以用新加坡元付款吗？')
# The Singapore Live Class: 6 months in total, in person for months 1 to 3, online for months 4 to 6 (owner confirmed).
# No venue, dates or timetable on the site: they are confirmed with each student on WhatsApp.
SG_VENUE = Z('The in-person venue and the dates are shared on WhatsApp and confirmed with you before you pay. The online classes follow the in-person part.', '线下上课的地点和日期会通过 WhatsApp 告诉你，并在你付款前和你确认。线上课程在线下部分结束后进行。')
SG_LIVE_CORE = [Z('3 months of in-person classes', '3 个月线下课程'), Z('Then 3 months of online classes', '接着 3 个月线上课程'),
                Z('Trainers teach every tool live, in the classroom and online', '课堂和线上都由导师实时教每一个工具'), LIVE_FEATS[3]]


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
    dict(key='live', href='/sg/ai-classes', big=True,
         kick=Z('In person, then online · 6 months', '先线下，后线上 · 共 6 个月'), name=Z('TCM Live Class', 'TCM 线下实战班'), price=SGL['price'], unit=Z('one payment', '一次付清'),
         sub=Z('Includes 6 months of the Membership', '已包含 6 个月会员'),
         desc=Z('Seven hands-on AI modules over 6 months: 3 months in a real classroom, then 3 months of online classes. ChatGPT, Claude and Gemini, AI video, graphics, captions, websites, automation and AI marketing. No coding needed.',
                '6 个月动手学 7 个 AI 单元：先在真实课堂上课 3 个月，接着 3 个月线上课程。ChatGPT、Claude 和 Gemini，AI 视频、设计、文案、网站、自动化和 AI 营销，不需要写程序。'),
         ticks=[SG_LIVE_CORE[0], SG_LIVE_CORE[1],
                Z('In-person venue and dates confirmed with you on WhatsApp', '线下上课的地点和日期通过 WhatsApp 和你确认')],
         btn=Z('See the Live Class', '了解线下实战班')),
    dict(key='mem', href='/sg/membership', big=False,
         kick=Z('Online · Cancel anytime', '线上 · 随时取消'), name=Z('TCM Membership', 'TCM 会员'), price=str(SGM['m']), unit=Z('a month', '每月'),
         sub=Z('or S$' + SGM['ytotal'] + ' a year, save S$' + SGM['save'], '或每年 S$' + SGM['ytotal'] + '，省 S$' + SGM['save']),
         desc=Z('The courses plus the AI tools: Scan Buddy, the full course library and replays, and a monthly online livestream with Q&A.', '课程加上 AI 工具：Scan Buddy、完整课程库与回放，加上每月一场线上直播与问答。'),
         ticks=[], btn=Z('See the Membership', '了解会员')),
    dict(key='course', href='/sg/membership', big=False,
         kick=Z('Online · No AI tools', '线上 · 不含 AI 工具'), name=Z('TCM Course + Live', 'TCM 课程＋直播'), price=str(SGC['m']), unit=Z('a month', '每月'),
         sub=Z('or S$' + SGC['ytotal'] + ' a year', '或每年 S$' + SGC['ytotal']),
         desc=Z('The full course library and replays, a monthly online livestream with Q&A, and templates. No AI tools.', '完整课程库与回放、每月一场线上直播与问答，以及模板资料。不含 AI 工具。'),
         ticks=[], btn=Z('See Course + Live', '了解课程＋直播')),
    dict(key='sb', href='/sg/scan-buddy', big=False,
         kick=Z('AI tool for shops', '给店家的 AI 工具'), name='Scan Buddy', price=str(SGS['m']), unit=Z('a month', '每月'),
         sub=Z('or S$' + SGS['yf'] + ' a year, about S$' + str(SGS['per']) + ' a month', '或每年 S$' + SGS['yf'] + '，约每月 S$' + str(SGS['per'])),
         desc=Z('One QR code on your counter that turns walk-in customers into Google and Xiaohongshu reviews, followers and stamp-card members.', '柜台放一个二维码，把上门的顾客变成 Google 和小红书好评、粉丝和集章卡会员。'),
         ticks=[], btn=Z('See Scan Buddy', '了解 Scan Buddy')),
]
SG_OFFERS[1], SG_OFFERS[2] = SG_OFFERS[2], SG_OFFERS[1]   # Live Class, Course + Live, Membership, Scan Buddy

SG_WHY = [
    ('video', Z('Our crew regularly shoots in Singapore', '我们的团队经常到新加坡拍摄'),
     Z('We work with brands in Malaysia and Singapore, and our crew regularly shoots in Singapore.', '我们服务马来西亚和新加坡的品牌，拍摄团队也经常到新加坡工作。')),
    ('megaphone', Z('An agency that does the work', '一家真正在做营销的公司'),
     Z('We run ads, video, livestream and KOL campaigns for brands, with our own video and livestream studio. The checklists, calendars and prompts in the Membership are the ones we use for our own clients.',
       '我们为品牌做广告、视频、直播和 KOL 项目，有自己的视频与直播棚。会员里的清单、日历和提示词，就是我们为客户工作时用的那一套。')),
    ('zap', Z('No coding, no tech background', '不需要写程序，也不需要科技背景'),
     Z('Every class starts from zero. If you can use WhatsApp and a browser, you can follow along.', '每一堂课都从零开始。会用 WhatsApp 和浏览器，就跟得上。')),
    ('book', Z('English and 中文', '英文和中文'),
     Z('Our pages, classes and WhatsApp support are in English and Chinese.', '我们的网页、课程和 WhatsApp 支援都有英文和中文。')),
]

SG_FAQ = [
    (SG_Q_PAY, sg_pay_answer()),
    (Z('How much do TCM classes and tools cost in Singapore?', 'TCM 的课程和工具在新加坡多少钱？'),
     Z('The TCM Live Class is S$' + SGL['price'] + ', one payment, for 6 months (3 months of in-person classes, then 3 months of online classes) and includes 6 months of the Membership. TCM Course + Live (the courses, without the AI tools) is S$' + str(SGC['m']) + ' a month or S$' + SGC['ytotal'] + ' a year. The TCM Membership (the courses plus the AI tools) is S$' + str(SGM['m']) + ' a month or S$' + SGM['ytotal'] + ' a year, which saves S$' + SGM['save'] + '. Scan Buddy is S$' + str(SGS['m']) + ' a month or S$' + SGS['yf'] + ' a year, about S$' + str(SGS['per']) + ' a month.',
       'TCM 线下实战班 S$' + SGL['price'] + '，一次付清，为期 6 个月（3 个月线下课程，接着 3 个月线上课程），并包含 6 个月会员。TCM 课程＋直播（只有课程，不含 AI 工具）每月 S$' + str(SGC['m']) + '，或每年 S$' + SGC['ytotal'] + '。TCM 会员（课程加上 AI 工具）每月 S$' + str(SGM['m']) + '，或每年 S$' + SGM['ytotal'] + '，可省 S$' + SGM['save'] + '。Scan Buddy 每月 S$' + str(SGS['m']) + '，或每年 S$' + SGS['yf'] + '，约每月 S$' + str(SGS['per']) + '。')),
    (Z('Can I attend the Live Class from Singapore?', '我在新加坡，可以参加线下实战班吗？'),
     Z('The Singapore edition of the Live Class runs for 6 months: in-person classes for the first 3 months, then online classes for the next 3. We share the in-person venue and the dates on WhatsApp and confirm them with you before you pay. If in-person classes do not suit you, the Membership is fully online.',
       '新加坡版的线下实战班为期 6 个月：前 3 个月是线下课程，接下来 3 个月是线上课程。线下上课的地点和日期，我们会通过 WhatsApp 告诉你，并在你付款前和你确认。如果线下上课不方便，会员是完全线上的。')),
    MEM_FAQ[0],
    (Z('Can I cancel anytime?', '可以随时取消吗？'),
     Z('Yes, for subscriptions. The Membership, Course + Live and Scan Buddy have no lock-in and no cancellation fee, and you keep access until the end of the period you paid for. The Live Class is a single payment, not a subscription.',
       '订阅可以随时取消。会员、课程＋直播和 Scan Buddy 没有绑约，也没有取消费用，已付款的期间结束前仍可使用。线下实战班是一次付清，不是订阅。')),
    (Z('Is Top Creation Media a Singapore company?', 'Top Creation Media 是新加坡公司吗？'),
     Z('No. Top Creation Media is registered in Malaysia (SSM 202303107067) and works with brands in Malaysia and Singapore. Our crew regularly shoots in Singapore, and the Singapore pages are priced in Singapore dollars.',
       '不是。Top Creation Media 在马来西亚注册（SSM 202303107067），服务马来西亚和新加坡的品牌。我们的团队经常到新加坡拍摄，新加坡版页面的价格以新加坡元计算。')),
    (Z('Do you run marketing for Singapore brands, done for you?', '你们也替新加坡品牌代操营销吗？'),
     Z('Yes. Ads, content, video, livestream and KOL campaigns are quoted for each project. WhatsApp us with your goal and we send a quotation.',
       '有。广告、内容、视频、直播和 KOL 项目会按每个项目报价。把你的目标 WhatsApp 给我们，我们会发报价单。')),
]

SG_HUB_TITLE = 'AI Classes, Membership & Scan Buddy in Singapore | TCM'
SG_HUB_DESC = (f'Top Creation Media, Singapore edition, in S$: AI Live Class S${SGL["price"]}, Course + Live S${SGC["m"]}/month, '
               f'Membership S${SGM["m"]}/month, Scan Buddy S${SGS["m"]}/month.')
Z(SG_HUB_TITLE, 'AI 课程、会员与 Scan Buddy 新加坡版 | TCM')
Z(SG_HUB_DESC, f'Top Creation Media 新加坡版，价格以新币计算：AI 线下实战班 S${SGL["price"]}、课程＋直播每月 S${SGC["m"]}、会员每月 S${SGM["m"]}、Scan Buddy 每月 S${SGS["m"]}。')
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
    rail = ''.join(f'<a href="{o["href"]}"><span>{esc(o["name"])}</span><b>S${o["price"]}</b><small>{esc(Z("for 6 months", "6 个月") if o["key"] == "live" else o["unit"])}</small></a>' for o in SG_OFFERS)
    why = ''.join(f'<div class="sgx-why-row" data-rv>{icon(ic)}<div><dt>{esc(t)}</dt><dd>{esc(d)}</dd></div></div>' for ic, t, d in SG_WHY)
    return f'''    <section class="sgx-hero">
      <div class="sgx-hero-in">
        <div class="crumbs rise"><a href="/">Home</a> / Singapore</div>
        {edition_bar('sg')}
        <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z('AI marketing, made for', 'AI 营销，'))} <span class="accent">{esc(Z('Singapore businesses.', '为新加坡企业而设。'))}</span></h1>
        <p class="lede rise" style="animation-delay:.15s">{esc(Z('Learn AI in a real classroom, keep learning online, or put one QR code on your counter for more reviews. Every price on these pages is in Singapore dollars.', '到真实课堂学 AI、在线上继续学，或在柜台放一个二维码收集更多好评。这些页面的所有价格都以新加坡元计算。'))}</p>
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
        {head(esc(Z('Four ways to start,', '四种开始的方式，')) + ' <span class="accent">' + esc(Z('priced in S$.', '以新币计价。')) + '</span>', esc(Z('What we offer in Singapore', '我们在新加坡提供什么')), esc(Z('Learn in a classroom, learn online, or start with one tool for your shop.', '到课堂学、在线上学，或先从一个店铺工具开始。')))}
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
        sg_offer_ld(Z('TCM Live Class, 3 months in person and 3 months online', 'TCM 线下实战班，3 个月线下加 3 个月线上'), SGL['price'], 'sg/ai-classes'),
        sg_offer_ld(Z('TCM Course + Live, monthly', 'TCM 课程＋直播，月付'), SGC['m'], 'sg/membership'),
        sg_offer_ld(Z('TCM Course + Live, yearly', 'TCM 课程＋直播，年付'), SGC['y'], 'sg/membership'),
        sg_offer_ld(Z('TCM Membership, monthly', 'TCM 会员，月付'), SGM['m'], 'sg/membership'),
        sg_offer_ld(Z('TCM Membership, yearly', 'TCM 会员，年付'), SGM['ytotal'], 'sg/membership'),
        sg_offer_ld(Z('Scan Buddy, monthly', 'Scan Buddy，月付'), SGS['m'], 'sg/scan-buddy'),
        sg_offer_ld(Z('Scan Buddy, yearly', 'Scan Buddy，年付'), SGS['yf'], 'sg/scan-buddy')]},
    faq_ld(SG_FAQ)]}


# =================================================================== /sg/membership
SG_MEM_TITLE = 'TCM Membership & Course + Live Singapore | Prices in S$'
SG_MEM_DESC = (f'TCM in Singapore dollars. Membership: Scan Buddy, the course library and a monthly livestream, S${SGM["m"]}/month. '
               f'Courses only: Course + Live, S${SGC["m"]}/month.')
Z(SG_MEM_TITLE, 'TCM 会员与课程＋直播新加坡版 | 以新币计价')
Z(SG_MEM_DESC, f'以新加坡元计价的 TCM 配套。会员：Scan Buddy、课程库，加上每月直播，每月 S${SGM["m"]}。只要课程：课程＋直播，每月 S${SGC["m"]}。')
SG_MEM_FAQ = [
    MEM_FAQ[0],
    (Z('How much is the TCM Membership in Singapore?', 'TCM 会员在新加坡多少钱？'),
     Z('S$' + str(SGM['m']) + ' a month, or S$' + SGM['ytotal'] + ' a year. Paying yearly saves S$' + SGM['save'] + ' against 12 monthly payments (S$' + SGM['full'] + ').',
       '每月 S$' + str(SGM['m']) + '，或每年 S$' + SGM['ytotal'] + '。年付比 12 次月付（S$' + SGM['full'] + '）省 S$' + SGM['save'] + '。')),
] + course_faq(SG) + [
    (SG_Q_PAY, sg_pay_answer()),
    (Z('Can I cancel the Membership anytime?', '会员可以随时取消吗？'),
     Z('Yes. The Membership and Course + Live have no lock-in and no cancellation fee. Cancel on WhatsApp at any time, and you keep access until the end of the month or year you have paid for.',
       '可以。会员和课程＋直播都没有绑约，也没有取消费用。随时通过 WhatsApp 取消，已付款的月份或年份结束前仍可继续使用。')),
    MEM_FAQ[2],
    (MEM_FAQ[4][0], Z('The Membership is online: AI tools, the course library and replays, and online livestreams. The Singapore Live Class adds 6 months of classes taught live by our trainers, with guides helping you practise: 3 months in person, then 3 months online.',
                      '会员是线上的：AI 工具、课程库与回放，以及线上直播。新加坡版的线下实战班多了 6 个月由导师实时授课的课程，并有助教带你练习：前 3 个月线下，接着 3 个月线上。')),
    (Z('Can I join the Live Class from Singapore?', '我在新加坡，可以报名线下实战班吗？'),
     Z('The Singapore edition of the Live Class is 3 months of in-person classes followed by 3 months of online classes. We share the in-person venue and the dates on WhatsApp and confirm them with you before you pay. It is S$' + SGL['price'] + ', one payment, and includes 6 months of the Membership.',
       '新加坡版的线下实战班是 3 个月线下课程，接着 3 个月线上课程。线下上课的地点和日期，我们会通过 WhatsApp 告诉你，并在你付款前和你确认。价格是 S$' + SGL['price'] + '，一次付清，并包含 6 个月会员。')),
] + [refer_faq()]
sg_mem_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Product', 'name': 'TCM Membership', 'description': 'Membership with every TCM AI tool, our marketing resources and the full AI and marketing video course library.',
     'brand': {'@id': ORG_ID}, 'url': SITE + 'sg/membership', 'offers': [
         sg_offer_ld('Monthly', SGM['m'], 'sg/membership', '#plans'),
         sg_offer_ld('Yearly', SGM['ytotal'], 'sg/membership', '#plans'),
         sg_offer_ld(Z('Live Class, 3 months of in-person classes and 3 months of online classes', '线下实战班，3 个月线下课程加 3 个月线上课程'), SGL['price'], 'sg/membership', '#plans')]},
    course_ld(SG),
    faq_ld(SG_MEM_FAQ)]}
SG_MEM_INSIDE = [(t, d, {'/ai-tools': '/sg/scan-buddy', '/ai-classes': '/sg/ai-classes'}.get(h, h), k, src, alt) for t, d, h, k, src, alt in MEM_INSIDE]
SG_LIVE_FEATS = SG_LIVE_CORE + [Z('In-person venue and dates confirmed on WhatsApp', '线下上课的地点和日期通过 WhatsApp 确认')]


def sg_mem_body():
    mem_y = SG.msg['mem_y']
    return f'''    <section class="hero">
      <div class="hero-grid">
        <div>
          <div class="crumbs rise" style="margin-bottom:14px"><a href="/sg">Singapore</a> / Membership</div>
          {edition_bar('sg/membership')}
          <h1 class="h1 rise mem-h1" style="animation-delay:.05s">Every AI tool and every course, <span class="accent">one membership.</span></h1>
          <p class="lede rise" style="animation-delay:.15s">{esc(Z('Tools, lessons and a coach to put your marketing on autopilot with AI. S$' + str(SGM['m']) + ' a month, or S$' + SGM['ytotal'] + ' a year.', '工具、课程，加上一路带着你的教练，用 AI 让你的营销自动化。每月 S$' + str(SGM['m']) + '，或每年 S$' + SGM['ytotal'] + '。'))}</p>
          <p class="lede-alt rise" style="animation-delay:.22s">{esc(Z('Only want the courses?', '只想要课程？'))} <a href="#plans">{esc(Z('Course + Live is S$' + str(SGC['m']) + ' a month', '课程＋直播每月 S$' + str(SGC['m'])))}</a></p>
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
        {head(esc(Z('Choose your plan,', '选择你的配套，')) + ' <span class="accent">' + esc(Z('in Singapore dollars.', '以新加坡元计算。')) + '</span>', 'Pricing', esc(Z('Course + Live is the courses. The Membership is the courses plus the AI tools.', '课程＋直播是课程。会员是课程加上 AI 工具。')))}
        {plan_cards(SG, price_plan(Z('Live Class', '线下实战班'), SGL['price'], Z('/6 months', '/6 个月'), esc(Z('One payment. Includes 6 months of the Membership.', '一次付清，已包含 6 个月会员。')), SG_LIVE_FEATS, SG.msg['live'], Z('Join the Live Class', '报名线下实战班'), flag=Z('3 + 3 months', '3 + 3 个月'), pay='live', cls='plan-live pc', rg=SG, lead=Z('3 months in a classroom, then 3 months online.', '3 个月课堂，接着 3 个月线上。')))}
        {refer_box(SG)}
        {plans_terms(SG, privacy=True, course=True)}
        {compare_table(SG)}
        <p class="cmp-note" data-rv>{esc(Z('After the 6 months of the Live Class, continue learning online with the Membership (S$' + str(SGM['m']) + ' a month) or Course + Live (S$' + str(SGC['m']) + ' a month).', '线下实战班的 6 个月结束后，可以续订会员（每月 S$' + str(SGM['m']) + '）或课程＋直播（每月 S$' + str(SGC['m']) + '），继续线上学习。'))}</p>
        {join_steps('mem', SG)}
        <div class="offer" data-rv>
          <div><b>{esc(Z('Only need Scan Buddy?', '只需要 Scan Buddy？'))}</b><span>{esc(Z('S$' + str(SGS['m']) + ' a month, or S$' + SGS['yf'] + ' a year.', '每月 S$' + str(SGS['m']) + '，或每年 S$' + SGS['yf'] + '。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="/sg/scan-buddy#plans">{esc(Z('See Scan Buddy plans', '查看 Scan Buddy 配套'))}</a>
        </div>
      </div>
    </section>

{faq_section(SG_MEM_FAQ, 'tile-raise')}

{cta('Start this month.', 'One membership. Every tool and every course.', 'Subscribe on WhatsApp', mem_y)}'''


# =================================================================== /sg/ai-classes : the Live Class, in S$
SG_AI_TITLE = 'AI Course Singapore | Hands-On AI Classes, No Coding | TCM'
SG_AI_DESC = (f'AI course for Singapore business owners and teams: 7 hands-on modules, no coding. TCM Live Class S${SGL["price"]}: '
              f'3 months in person, then 3 months online. Dates on WhatsApp.')
Z(SG_AI_TITLE, '新加坡 AI 课程 | 动手实战，不需要写程序 | TCM')
Z(SG_AI_DESC, f'给新加坡老板和团队的 AI 课程：7 个实战单元，不需要写程序。TCM 线下实战班 S${SGL["price"]}：3 个月线下，接着 3 个月线上。上课日期通过 WhatsApp 确认。')
SG_AI_FAQ = [
    AI_FAQ[0],
    (Z('How much is the AI course for students in Singapore?', '新加坡学员上 AI 课程要多少钱？'),
     Z('S$' + SGL['price'] + ', one payment, for the 6-month TCM Live Class: 3 months of in-person classes, then 3 months of online classes. It includes 6 months of the TCM Membership, which is S$' + str(SGM['m']) + ' a month on its own.',
       'S$' + SGL['price'] + '，一次付清，是为期 6 个月的 TCM 线下实战班：3 个月线下课程，接着 3 个月线上课程，并包含 6 个月 TCM 会员（会员单独订阅是每月 S$' + str(SGM['m']) + '）。')),
    (Z('Can I attend the classes from Singapore?', '我在新加坡，可以上课吗？'),
     Z('The Singapore edition of the Live Class is 3 months of in-person classes, then 3 months of online classes. The in-person venue and the dates are shared on WhatsApp and confirmed with you before you pay, so you know exactly where and when you would attend. The online part runs after the in-person part. If in-person classes do not suit you, Course + Live (S$' + str(SGC['m']) + ' a month) and the Membership are fully online.',
       '新加坡版的线下实战班是 3 个月线下课程，接着 3 个月线上课程。线下上课的地点和日期会通过 WhatsApp 告诉你，并在你付款前和你确认，让你清楚知道在哪里、什么时候上课。线上部分在线下部分结束后进行。如果线下上课不方便，课程＋直播（每月 S$' + str(SGC['m']) + '）和会员都是完全线上的。')),
    (SG_Q_PAY, sg_pay_answer()),
    (Z('What is included in the S$' + SGL['price'] + '?', 'S$' + SGL['price'] + ' 包含什么？'),
     Z('6 months of classes taught live by our trainers, with guides helping you practise: 3 months in person, then 3 months online. Plus 6 months of the Membership: Scan Buddy, the course library and replays, and a monthly online livestream with Q&A.',
       '6 个月由导师实时授课的课程，并有助教带你练习：前 3 个月线下，接着 3 个月线上。另外包含 6 个月会员：Scan Buddy、课程库与回放，以及每月一场线上直播与问答。')),
    AI_FAQ[1],
    (Z('Can I cancel the Live Class?', '线下实战班可以取消吗？'),
     Z('The Live Class is a single payment, not a subscription, so there is nothing to cancel later. Once your first class has started, the payment is final. If you continue with the Membership afterwards, you can cancel that anytime. See our Terms for the full payment policy.',
       '线下实战班是一次付清，不是订阅，所以之后没有需要取消的项目。第一堂课开始后，付款即为最终。之后如果续订会员，可以随时取消。完整的付款说明请看条款。')),
]
SG_AI_FAQ.append(refer_faq())
SG_AI_TEACHES = ['ChatGPT, Claude and Gemini for business', 'AI video', 'AI graphics', 'AI captions and copywriting', 'AI websites and SEO', 'AI automation', 'AI marketing']
sg_ai_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Course', 'name': Z('AI Course for Singapore Businesses: TCM Live Class', '给新加坡企业的 AI 课程：TCM 线下实战班'),
     'description': Z('Hands-on AI course with no coding, priced in Singapore dollars: ChatGPT, Claude and Gemini, AI video, AI graphics, AI websites and SEO, AI captions, AI automation and AI marketing. Six months in total, taught live by trainers: 3 months of in-person classes, then 3 months of online classes, with 6 months of the TCM Membership included.',
                      '以新加坡元计价、不需要写程序的 AI 实战课程：ChatGPT、Claude 和 Gemini，AI 视频、AI 设计、AI 网站与 SEO、AI 文案、AI 自动化和 AI 营销。共 6 个月，全程由导师实时授课：3 个月线下课程，接着 3 个月线上课程，并包含 6 个月 TCM 会员。'),
     'provider': {'@id': ORG_ID}, 'url': SITE + 'sg/ai-classes', 'inLanguage': ['en', 'zh'], 'educationalLevel': 'Beginner', 'teaches': SG_AI_TEACHES,
     'isAccessibleForFree': False, 'audience': {'@type': 'Audience', 'audienceType': 'Business owners, marketing teams and staff in Singapore'},
     'offers': dict(sg_offer_ld(Z('TCM Live Class, 6 months', 'TCM 线下实战班，6 个月'), SGL['price'], 'sg/ai-classes', '#live'), category='Paid'),
     'timeRequired': 'P6M',
     'hasCourseInstance': [{'@type': 'CourseInstance', 'courseMode': 'Blended', 'courseWorkload': 'P6M',
                            'description': Z('In-person classes for the first 3 months, then online classes for the next 3. The venue and dates are confirmed on WhatsApp.', '前 3 个月线下上课，接下来 3 个月线上上课。地点和日期通过 WhatsApp 确认。')}]},
    faq_ld(SG_AI_FAQ)]}


def sg_live_section():
    href, track = SG.link('live', SG.msg['live']), SG.track('live')
    secure = f'<p class="plan-secure">{esc(Z("Secure checkout by Stripe", "由 Stripe 安全付款"))}</p>' if SG.pay.get('live') else ''
    return f'''    <section class="tile tile-raise" id="live">
      <div class="wrap">
        <div class="sgx-live" data-rv>
          <div class="sgx-live-body">
            <div class="eyebrow">{esc(Z('TCM Live Class · Singapore pricing', 'TCM 线下实战班 · 新加坡价格'))}</div>
            <h2 class="h2">{esc(Z('Three months in a classroom, three months online.', '3 个月课堂，3 个月线上，'))} <span class="accent">{esc(Z('One payment.', '一次付清。'))}</span></h2>
            <p class="lede">{esc(Z('All 7 modules across 6 months. For the first 3 months our trainers teach you in person, with guides beside you while you practise on your own business. The next 3 months continue as online classes, also taught live by our trainers.', '6 个月学完全部 7 个单元。前 3 个月由导师面对面授课，练习时有助教在旁，用的是你自己的生意；接下来 3 个月以线上课程继续，同样由导师实时授课。'))}</p>
            {ticks(SG_LIVE_CORE)}
            <p class="sgx-live-when">{icon('calendar')}<span>{esc(SG_VENUE)}</span></p>
          </div>
          <div class="sgx-live-pay">
            <span class="plan-flag">{esc(Z('In person, then online', '先线下，后线上'))}</span>
            <p class="sgx-price sgx-price-xl"><span class="sgx-cur">S$</span><b>{SGL['price']}</b></p>
            <p class="sgx-live-unit">{esc(Z('for 6 months · one payment', '6 个月 · 一次付清'))}</p>
            <a class="btn btn-primary btn-lg" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(Z('Join the Live Class', '报名线下实战班'))}</a>{secure}
            <p class="sgx-live-alt">{esc(Z('Prefer to learn online?', '想在线上学？'))} <a href="#ways">{esc(Z('Course + Live, S$' + str(SGC['m']) + ' a month', '课程＋直播，每月 S$' + str(SGC['m'])))}</a></p>
          </div>
        </div>
      </div>
    </section>'''


def sg_ai_body():
    top = hero([("Singapore", "/sg"), ("AI Classes", "")], esc(Z('A practical AI course', '动手实战的 AI 课程，')) + ' <span class="accent">' + esc(Z('for Singapore businesses.', '为新加坡企业而设。')) + '</span>',
               esc(Z('Learn to use AI for video, graphics, captions, websites and automation. No coding, no tech background. The TCM Live Class is S$' + SGL['price'] + ' for 6 months: 3 months of in-person classes, then 3 months online, with 6 months of the Membership included.',
                     '学会用 AI 做视频、设计、文案、网站和自动化。不需要写程序，也不需要科技背景。TCM 线下实战班 6 个月 S$' + SGL['price'] + '：3 个月线下课程，接着 3 个月线上，并包含 6 个月会员。')),
               btns((Z('See the Live Class price', '查看线下实战班价格'), '#live'), ('See the 7 modules', '#curriculum')),
               f'<p class="sgx-when rise" style="animation-delay:.42s">{esc(SG_VENUE)}</p>')
    top = top.replace('<h1 class="h1 rise"', edition_bar('sg/ai-classes') + '\n      <h1 class="h1 rise"', 1)
    return f'''{top}

{ai_who(banner('mem-class', Z('Marketing trainer teaching a full class of students how to use AI', '营销导师在教一整班学员使用 AI')))}

{ai_curriculum()}

{module_samples(SG)}
{ai_how()}

{sg_live_section()}

{learn_ways(SG)}

{faq_section(SG_AI_FAQ, 'tile-raise')}

{cta('Ready to put AI to work?', esc(Z('Tell us about your business and we will share the next class dates and venue.', '告诉我们你的生意情况，我们会告诉你下一期的上课日期和地点。')), Z('WhatsApp us about the Live Class', 'WhatsApp 询问线下实战班'), SG.msg['live'])}'''


# =================================================================== /sg/scan-buddy
SG_SB_TITLE = 'Scan Buddy Singapore | Reviews, Followers & Membership QR | TCM'
SG_SB_DESC = (f'Scan Buddy for shops in Singapore: one QR code for more real Google, Xiaohongshu and Facebook reviews, followers and a stamp-card membership. '
              f'S${SGS["m"]}/month or S${SGS["yf"]}/year.')
Z(SG_SB_TITLE, 'Scan Buddy 新加坡版 | 好评、粉丝与会员二维码 | TCM')
Z(SG_SB_DESC, f'给新加坡店家的 Scan Buddy：一个二维码带来更多真实的 Google、小红书和 Facebook 好评、粉丝，还有会员集章卡。每月 S${SGS["m"]}，或每年 S${SGS["yf"]}。')
SG_SB_APP = {'@type': 'SoftwareApplication', '@id': SITE + 'sg/scan-buddy#app', 'name': 'Scan Buddy', 'description': sg_copy(SB_APP_DESC), 'url': SITE + 'sg/scan-buddy',
             'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'publisher': {'@id': ORG_ID}, 'inLanguage': ['en', 'zh-Hans'],
             'offers': sb_offers_ld(SG) + [dict(sg_offer_ld(Z('Included in the TCM Membership', '已包含在 TCM 会员内'), SGM['m'], 'sg/membership'),
                                                description=Z('Included in the TCM Membership (S$' + str(SGM['m']) + ' a month)', '已包含在 TCM 会员内（每月 S$' + str(SGM['m']) + '）'))]}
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

# The Insights article "AI courses in Singapore" quotes the Live Class price: stop the build if the two drift apart.
import insights as _INS_SG
assert f"S${SGL['price']} for 6 months" in str(next(a for a in _INS_SG.ARTICLES if a['slug'] == 'ai-course-singapore')), \
    'tools/insights.py: the ai-course-singapore article no longer matches the Singapore Live Class price'
