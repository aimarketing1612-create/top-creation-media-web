# Done-for-you marketing packages (代运营): the pricing sections of /marketing-services (Malaysia, RM) and
# /sg/marketing-services (Singapore, S$). exec'd inside build_site.py after blocks_v2.py (it uses MY, SG, Z, esc,
# head, icon, wa, faq_section, cta ...).
#
# Owner's prices (Dec 2026). Use ONLY what is written here: anything the owner has not decided (number of website
# pages, payment schedule, what happens after the minimum term ...) is left to "listed on your quotation".
#   Malaysia   Meta / Instagram ads RM2,800 / month, minimum 3 months: ads and account management, 4 videos
#              (real-person filming and AI, each within 1 minute; no split promised), 4 image posts, monthly report (owner, 29 Dec 2026).
#              AI videos + posts, no filming RM1,800 / month (owner, 29 Dec 2026): 2 AI videos of about 30 seconds and 12 image
#              posts a month, Facebook / Instagram ads. Minimum term, one revision, customer's own product photos and the
#              report are our proposals, waiting for her yes.
#              Google Ads only RM1,500 / month, minimum 3 months.
#              Website RM12,000 a year (owner, 24 Dec 2026): site + domain + hosting + a full year of SEO, 8 articles a month, 8 to 10 pages (29 Dec 2026), ready in 2 to 3 months.
#              SEO / AEO / GEO + Google Ads RM2,500 / month, minimum 6 months: 15 SEO articles a month, Google Ads
#              management, monthly report. With or without a website built by us.
#   Singapore  Meta / Instagram ads S$850 / month, minimum 3 months: ads and account management, 4 edited videos (the
#              customer films; we give ideas and scripts), 2 AI videos, 2 sets of graphic posters, monthly report.
#              Google Ads only S$600 / month, minimum 3 months. Website S$6,800 a year, same contents as Malaysia.
#              SEO / AEO / GEO + Google Ads S$1,500 / month, minimum 6 months (15 articles, Google Ads, report).
# Always true: ad spend is paid by the customer directly to Meta / Google and is separate from our fee; no result is
# guaranteed; the monthly report shows what was done and what came back.
# Never: HRDC, video calls, a promised number, a price for Chat Buddy. Singapore pages: S$ only, no link to an RM page.
# Colours: done-for-you = emerald (the Academy keeps blue for online and coral for offline). Inside the page the two
# groups are Ads (emerald / teal) and Website & SEO (violet / indigo).
DFY_PRICE = {'my': dict(lite='1,800', meta='2,800', gads='1,500', web='12,000', seo='2,500'),
             'sg': dict(meta='850', gads='600', web='6,800', seo='1,500')}
DFY_NAV = Z('Done-for-you', '代运营')
DFY_NAV_SUB = Z('Packages and prices', '配套与价格')
DFY_WA_IC = f'<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>'
DFY_MONTH, DFY_ONCE = Z('/month', '/月'), Z('first year', '第一年')
DFY_MIN3, DFY_MIN6, DFY_ONEOFF = Z('Minimum 3 months', '最少 3 个月'), Z('Minimum 6 months', '最少 6 个月'), Z('Ready in 2 to 3 months', '2 至 3 个月完成')
DFY_REPORT = Z('Monthly report', '每月报告')
DFY_IC = {
    'ads': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3 11l18-5v12L3 14v-3zM11.6 16.8a3 3 0 1 1-5.8-1.6"/></svg>',
    'web': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01M8 14h5M8 17h8"/></svg>',
    'learn': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.5V16c0 1.4 2.2 3 5 3s5-1.6 5-3v-4.5"/></svg>',
    'team': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    'clock': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    'coin': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 10h19M6.5 15h4"/></svg>',
}


def dfy_packages(rg):
    """The packages of one edition (Malaysia five, Singapore four), in page order: (group, key, name, one line, price, unit, term, ticks, fine, WhatsApp text)."""
    sg, c, P = rg is SG, rg.cur, DFY_PRICE[rg.key]
    place_en, place_zh = ('Singapore', '新加坡') if sg else ('Malaysia', '马来西亚')
    def ask(en, zh, price, unit_en, unit_zh):
        return Z(f"Hi, I'd like the {en} package ({c}{price}{unit_en}, {place_en}).", f'你好，我想了解{zh}配套（{unit_zh}{c}{price}，{place_zh}）。')
    ads_mgmt = Z('Facebook and Instagram ads management', 'Facebook 与 Instagram 广告投放管理')
    acct = Z('Account management', '账号管理')
    posters = Z('2 sets of graphic posters every month', '每月 2 套平面海报')
    if sg:
        meta_for = Z('Facebook and Instagram ads, with video editing, AI videos and posters.', 'Facebook 和 Instagram 广告，连视频剪辑、AI 视频和海报一起做。')
        meta_ticks = [ads_mgmt, acct, Z('4 edited videos every month: you film, we edit', '每月 4 支视频剪辑：你拍摄，我们剪辑'),
                      Z('Ideas and scripts for your filming', '提供拍摄点子和剧本'), Z('2 AI videos every month', '每月 2 支 AI 视频'), posters, DFY_REPORT]
    else:
        meta_for = Z('We film for you, make AI videos and posts, and run the ads.', '我们来拍，也做 AI 视频、图文和广告。')
        meta_ticks = [ads_mgmt, acct, Z('4 videos every month: real-person filming and AI videos, each within 1 minute', '每月 4 支视频：真人拍摄和 AI 视频，每支 1 分钟内'), Z('4 image posts every month', '每月 4 篇图文'), DFY_REPORT]
    tabs = 8 if sg else 10
    renew = '3,000' if sg else '6,000'   # owner, 24 Dec 2026: renewal from the second year
    web_ticks = [Z('Template designed specially for you, in your brand colours', '专属设计的模板，配合你的品牌颜色'),
                 Z('5 to 8 tabs, such as Home, About, Services, Articles and Contact', '5 至 8 个分页（tab），例如首页、关于我们、服务、文章、联系我们') if sg else
                 Z('8 to 10 tabs, such as Home, About, Services, Articles and Contact', '8 至 10 个分页（tab），例如首页、关于我们、服务、文章、联系我们'),
                 Z('Domain and hosting for a full year', '一年域名（domain）和主机（hosting）'), Z('SSL security certificate (https)', 'SSL 安全证书（https）'),
                 Z('Works on phone, tablet and computer', '手机、平板、电脑都能看'), Z('WhatsApp button and enquiry form', 'WhatsApp 按钮和询问表格'),
                 Z('SEO, AEO and GEO set up at launch', '上线时做好 SEO、AEO、GEO'), Z('Google Search Console and sitemap set up', '提交 Google Search Console 和网站地图'),
                 Z('A full year of SEO: 8 articles every month about your industry', '包一整年 SEO：每月 8 篇关于你行业的文章'), DFY_REPORT]
    lite = [] if sg else [
        ('ads', 'lite', Z('AI videos + posts', 'AI 视频 + 图文'), Z('No filming. Send us your product photos and we do the rest.', '不用拍摄，你给产品照片就可以。'),
         P['lite'], DFY_MONTH, DFY_MIN3,
         [Z('2 AI videos every month, about 30 seconds each', '每月 2 支 AI 视频，每支约 30 秒'), Z('12 image posts every month', '每月 12 篇图文'), ads_mgmt,
          Z('You see the content first, then we schedule it', '内容先给你过目，再由我们排期发布'), Z('One revision for each item', '每份内容可修改 1 次'), DFY_REPORT],
         Z('You send us your product photos. Filming is not included. Ad spend is paid by you directly to Meta.', '产品照片由你提供，不包含拍摄。广告费由你直接付给 Meta。'),
         ask('AI videos + posts', ' AI 视频 + 图文', P['lite'], ' a month', '每月 '))]
    return lite + [
        ('ads', 'meta', Z('Meta / Instagram ads', 'Meta / Instagram 广告') if sg else Z('Filming + AI videos', '真人拍摄 + AI 视频'), meta_for, P['meta'], DFY_MONTH, DFY_MIN3, meta_ticks,
         Z('Ad spend is paid by you directly to Meta. It is separate from this fee.', '广告费由你直接付给 Meta，不包含在这个收费里。'),
         ask('Meta / Instagram ads' if sg else 'Filming + AI videos', ' Meta / Instagram 广告代运营' if sg else '真人拍摄 + AI 视频', P['meta'], ' a month', '每月 ')),
        ('ads', 'gads', Z('Google Ads only', '只做 Google 广告'), Z('Only Google Ads, managed for you. No SEO articles.', '只做 Google 广告，由我们替你管理，不含 SEO 文章。'),
         P['gads'], DFY_MONTH, DFY_MIN3,
         [Z('Google Ads management', 'Google 广告投放管理'), DFY_REPORT, Z('Scope listed on your quotation', '服务范围在报价单上列明')],
         Z('Ad spend is paid by you directly to Google. It is separate from this fee.', '广告费由你直接付给 Google，不包含在这个收费里。'),
         ask('Google Ads only', '只做 Google 广告的代运营', P['gads'], ' a month', '每月 ')),
        ('web', 'web', Z('Website', '网站'), Z('Your website, domain, hosting and a full year of SEO in one price.', '网站、域名、主机和一整年 SEO，一个价钱全包。'),
         P['web'], DFY_ONCE, DFY_ONEOFF, web_ticks,
         Z(f'From the second year: {c}{renew} a year for domain, hosting and 8 articles a month. More than {tabs} tabs or special functions (online shop, bookings, member login) are quoted separately. Google Ads not included.',
           f'第二年起每年 {c}{renew}，包域名、主机和每月 8 篇文章。超过 {tabs} 个分页或特别功能（网店、预约、会员登录）另外报价。不包含 Google 广告。'),
         ask('Website', '网站制作', P['web'], ' for the first year', '第一年 ')),
        ('web', 'seo', Z('SEO / AEO / GEO + Google Ads', 'SEO / AEO / GEO + Google 广告'),
         Z('Be found on Google and in AI answers, with Google Ads managed alongside.', '让人在 Google 和 AI 回答里找到你，同时替你管理 Google 广告。'),
         P['seo'], DFY_MONTH, DFY_MIN6,
         [Z('15 SEO articles a month', '每月 15 篇 SEO 文章'), Z('SEO, AEO and GEO: Google and AI search', 'SEO、AEO、GEO：Google 与 AI 搜索'),
          Z('Google Ads (SEM) management', 'Google 广告（SEM）投放管理'), DFY_REPORT, Z('With or without a website built by us', '网站是不是我们做的都可以')],
         Z('Existing website: we need access to publish. No website yet: start with the Website package. Ad spend is paid by you directly to Google.',
           '已有网站：我们需要有发布文章的权限。还没有网站：先做网站配套。广告费由你直接付给 Google。'),
         ask('SEO / AEO / GEO + Google Ads', ' SEO / AEO / GEO + Google 广告代运营', P['seo'], ' a month', '每月 ')),
    ]


DFY_ROW_IC = {
    'lite': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3.5" y="4" width="17" height="16" rx="3"/><circle cx="9" cy="9.5" r="1.6"/><path d="M4 17l5-4.5 3.5 3 3-2.5 4.5 4"/></svg>',
    'meta': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 10v4h3l7 4V6l-7 4z"/><path d="M17.5 9.2a4 4 0 0 1 0 5.6M20 7a7 7 0 0 1 0 10"/></svg>',
    'gads': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5M8.5 12.5l2-2 1.5 1.5 2.2-2.6"/></svg>',
    'web': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9h18M6.2 6.8h.01M8.8 6.8h.01M7 13h6M7 16h9"/></svg>',
    'seo': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3.5 17.5l5.5-5.5 3.5 3.5 7.5-8"/><path d="M14.5 7.5H20V13"/></svg>',
}


# What a customer sees on the card: (icon, number or '', what it is, one short detail)
def dfy_key(rg, key):
    sg = rg is SG
    every = Z('Every month', '每月')
    fbig = ('ads', '', Z('Facebook + Instagram ads', 'Facebook + Instagram 广告'), Z('Set up and managed by us', '我们设置和管理'))
    goog = ('search', '', Z('Google Ads', 'Google 广告'), Z('Set up and managed by us', '我们设置和管理'))
    rep = ('report', '', DFY_REPORT, Z('What was spent, what came back', '花了多少，带来什么'))
    return {
        'lite': [('video', '2', Z('AI videos', '支 AI 视频'), Z('Every month, about 30 seconds each', '每月，每支约 30 秒')), ('image', '12', Z('image posts', '篇图文'), every), fbig, rep],
        'meta': ([('video', '4', Z('edited videos', '支视频剪辑'), Z('Every month. You film, we edit', '每月，你拍摄，我们剪辑')), ('ai', '2', Z('AI videos', '支 AI 视频'), every),
                  ('image', '2', Z('sets of posters', '套平面海报'), every), fbig, rep] if sg else
                 [('video', '4', Z('videos', '支视频'), Z('Every month, real people + AI, within 1 minute each', '每月，真人拍摄 + AI，每支 1 分钟内')), ('image', '4', Z('image posts', '篇图文'), every), fbig, rep]),
        'gads': [goog, rep],
        'web': [('site', '5–8' if sg else '8–10', Z('website pages', '个网站分页'), Z('Designed in your brand colours', '配合你的品牌颜色')), ('doc', '8', Z('SEO articles', '篇 SEO 文章'), Z('Every month, for a full year', '每月，包一整年')),
                ('globe', '', Z('Domain + hosting', '域名 + 主机'), Z('One year included', '包一年')), rep],
        'seo': [('doc', '15', Z('SEO articles', '篇 SEO 文章'), every), ('ai', '', Z('AI search', 'AI 搜索优化'), 'SEO / AEO / GEO'), goog, rep],
    }[key]


# The outlined box on each card: why this package, in a few words
DFY_BOX = {
    'lite': (Z('No filming needed', '不用拍摄'), Z('Send us your product photos and we do the rest.', '你给产品照片，其他交给我们。')),
    'meta': (Z('We film for you', '我们来帮你拍'), Z('AI videos, posts and the ads are done together.', 'AI 视频、图文和广告一起做。')),
    'meta-sg': (Z('Ads and content together', '广告和内容一起做'), Z('You film with our ideas and scripts. We do the rest.', '我们给点子和剧本，你拍摄，其他交给我们。')),
    'gads': (Z('Show up when they search', '顾客一搜就看到你'), Z('Only Google Ads, managed for you. No SEO articles.', '只做 Google 广告，由我们管理，不含 SEO 文章。')),
    'web': (Z('One price, one full year', '一个价钱，包一整年'), Z('Website, domain, hosting and SEO.', '网站、域名、主机和 SEO。')),
    'seo': (Z('Google and AI answers', 'Google 和 AI 都找到你'), Z('SEO articles, with Google Ads managed alongside.', 'SEO 文章，加上 Google 广告一起管理。')),
}


def dfy_card(rg, p):
    """One package as a neon card (.nc in site.css), each service in its own colour. The full list stays in a plain
    <details>, so it works without JavaScript."""
    g, key, name, lead, price, unit, term, feats, fine, msg = p
    Z(rg.cur + price, rg.cur + price)   # a price reads the same in Chinese
    big, line = DFY_BOX.get(f'{key}-{rg.key}') or DFY_BOX[key]
    pay_to = '' if key == 'web' else esc(Z('Ad spend is paid separately.', '广告费另计。'))
    items = [(ic, f'{f"<em>{esc(n)}</em> " if n else ""}{esc(w)}', d) for ic, n, w, d in dfy_key(rg, key)]
    rib = f'<span class="nc-rib">{STAR}{esc(Z("New", "新配套"))}</span>' if key == 'lite' else ''
    li = ''.join(f'<li>{esc(x)}</li>' for x in feats)
    return f'''<article class="dk nc" id="pkg-{key}" data-pkg="{key}" data-rv>{rib}
            <div class="nc-top"><h3 class="nc-name">{esc(name)}</h3></div>
            {nc_price(rg.cur, price, unit, ' dk-p')}
            <p class="nc-term">{DFY_IC['clock']}{esc(term)}</p>
            {nc_box(big, line, pay_to)}
            {nc_list(Z('What you get', '你得到什么'), items)}
            <a class="btn dk-b" href="{wa(msg)}" onclick="{CONV}" target="_blank" rel="noopener">{DFY_WA_IC}<span>{esc(Z('Ask on WhatsApp', 'WhatsApp 询问'))}</span></a>
            <details class="dk-d"><summary>{esc(Z('See everything included', '看全部内容'))}</summary><ul class="ticks">{li}</ul><p>{esc(fine)}</p></details>
          </article>'''


def dfy_sections(rg):
    """Chooser, packages, how to start and the report: the same structure in both editions."""
    sg, c = rg is SG, rg.cur
    pk = dfy_packages(rg)
    all_cards = '\n          '.join(dfy_card(rg, p) for p in pk)   # phone order; on desktop three in a row and the website card across the full width
    steps = [(Z('WhatsApp us', 'WhatsApp 我们'), Z('Tell us about your business and the package you are looking at.', '告诉我们你的生意，以及你在看哪个配套。')),
             (Z('Get your quotation', '收到报价单'), Z('It lists the scope, the minimum term and the price.', '报价单会列明服务范围、最少合约期和价格。')),
             (Z('We start', '开始做'), Z('Once you confirm the quotation, our team starts the work.', '你确认报价单后，我们的团队就开始做。'))]
    step_li = ''.join(f'<li data-rv><b>{i}</b><div><strong>{esc(t)}</strong><span>{esc(d)}</span></div></li>' for i, (t, d) in enumerate(steps, 1))
    rep = [('pen', Z('What we did', '我们做了什么'), Z('The ads we ran, the videos and posters we made, and the articles we published that month.', '这个月投放了哪些广告、做了哪些视频和海报、发布了哪些文章。')),
           ('target', Z('What came back', '带来了什么'), Z('How much was spent on ads, how many clicks and enquiries came in, and the plan for next month.', '花了多少广告费、带来了多少点击和询问，以及下个月的计划。')),
           ('search', Z('No guaranteed numbers', '不保证数字'), Z('Results depend on your market, so we do not promise a number. The report shows you the real picture every month.', '成效取决于市场，所以我们不承诺数字。报告每个月把真实情况给你看。'))]
    rep_html = ''.join(f'<div class="dfy-rep-card" data-rv>{icon(ic)}<h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for ic, t, d in rep)
    cb_ask = (Z("Hi, I'm in Singapore. I'd like to ask about Chat Buddy for the WhatsApp enquiries from my ads.", '你好，我在新加坡，想了解用 Chat Buddy 自动回复广告带来的 WhatsApp 询问。') if sg
              else Z("Hi, I'd like to ask about Chat Buddy for the WhatsApp enquiries from my ads.", '你好，我想了解用 Chat Buddy 自动回复广告带来的 WhatsApp 询问。'))
    return f'''    <section class="tile tile-raise dfy-sec" id="choose">
      <div class="wrap">
        {head(esc(Z('Learn it yourself,', '自己学，')) + ' <span class="accent">' + esc(Z('or hand it to us.', '或交给我们做。')) + '</span>', esc(Z('Two ways', '两种方式')), style='margin-bottom:40px')}
        <div class="dfy-pick">
          <a class="dfy-way dfy-way-learn" href="{rg.pre}/ai-classes" data-rv>
            <span class="dfy-way-ic">{DFY_IC['learn']}</span>
            <span class="dfy-way-k">{esc(Z('Learn it yourself', '自己学'))}</span>
            <strong class="dfy-way-t">AI Academy</strong>
            <span class="dfy-way-d">{esc(Z('You want to understand it and run it yourself. We teach you step by step, with no coding.', '你想自己弄懂、自己操作。我们一步一步教，不需要写程序。'))}</span>
            <span class="dfy-way-go">{esc(Z('See the AI Academy', '看 AI 学院'))} {ARROW}</span>
          </a>
          <span class="dfy-or" aria-hidden="true">{esc(Z('or', '或'))}</span>
          <a class="dfy-way dfy-way-us" href="#packages" data-rv>
            <span class="dfy-way-ic">{DFY_IC['team']}</span>
            <span class="dfy-way-k">{esc(Z('Hand it to us', '交给我们'))}<em>{esc(Z('This page', '本页'))}</em></span>
            <strong class="dfy-way-t">{esc(DFY_NAV)}</strong>
            <span class="dfy-way-d">{esc(Z('You have no time to learn it, or you would rather not. Our team does the work and reports to you every month.', '你没时间学，或根本不想学。我们的团队替你做，每个月向你报告。'))}</span>
            <span class="dfy-way-go">{esc(Z('See the four packages', '看四个配套') if sg else Z('See the packages', '看配套'))} {ARROW}</span>
          </a>
        </div>
      </div>
    </section>

    <section class="tile tile-dark dfy-sec" id="packages">
      <div class="wrap">
        {head(esc(Z('Four packages.', '四个配套，') if sg else Z('Five packages.', '五个配套，')) + ' <span class="accent">' + esc(Z('Clear prices.', '价格讲清楚。')) + '</span>', esc(DFY_NAV_SUB), esc(Z('Take one, or more than one. Each package has its own fee and its own minimum term.', '可以只选一个，也可以选几个。每个配套有自己的收费和最少合约期。') if sg else Z('Take one, or combine them.', '选一个，或搭配几个。')), style='margin-bottom:32px')}
        <p class="dfy-spend" data-rv>{DFY_IC['coin']}<span><b>{esc(Z('Ad spend is separate.', '广告费另计。'))}</b> {esc(Z('You pay Meta and Google directly for your ad spend. It is not part of our fee.', '投放广告的费用由你直接付给 Meta 和 Google，不包含在我们的收费里。') if sg else Z('You pay Meta and Google directly.', '由你直接付给 Meta 和 Google。'))}</span></p>
        <div class="dk-g dk-g{len(pk)}">
          {all_cards}
        </div>
        <p class="dfy-note" data-rv>{esc(Z('Results depend on your market, so we do not guarantee a number. Anything not written here is listed on your quotation.', '成效取决于市场，所以我们不保证数字。这里没写到的细节，都会在报价单上列明。'))}</p>
      </div>
    </section>

    <section class="tile tile-raise dfy-sec" id="start">
      <div class="wrap">
        {head(esc(Z('Three steps', '三个步骤，')) + ' <span class="accent">' + esc(Z('to hand it over.', '就能交给我们。')) + '</span>', esc(Z('How to start', '怎么开始')), style='margin-bottom:40px')}
        <ol class="dfy-steps">{step_li}</ol>
        <div class="btn-row" data-rv><a class="btn btn-primary btn-lg dfy-wa" href="{wa(dfy_quote_msg(rg))}" onclick="{CONV}" target="_blank" rel="noopener">{DFY_WA_IC}{esc(Z('WhatsApp us for a quotation', 'WhatsApp 我们拿报价单'))}</a></div>
      </div>
    </section>

    <section class="tile tile-dark dfy-sec" id="report">
      <div class="wrap">
        {head(esc(Z('What is in', '报告里')) + ' <span class="accent">' + esc(Z('the report?', '有什么？')) + '</span>', esc(DFY_REPORT), esc(Z('Every package comes with a report, every month.', '每个配套每个月都有一份报告。')), style='margin-bottom:40px')}
        <div class="dfy-rep">{rep_html}</div>
        <div class="offer dfy-cb" data-rv>
          <div><b>{esc(Z('Ads bring WhatsApp enquiries', '广告会带来 WhatsApp 询问'))}</b><span>{esc(Z('Chat Buddy can reply to them automatically. It is a separate product in early access and is not part of these packages. Ask us.', 'Chat Buddy 可以自动回复这些询问。它是另一个产品，目前在优先体验阶段，不包含在这些配套里，欢迎问我们。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="{wa(cb_ask)}" onclick="{CONV}" target="_blank" rel="noopener">{esc(Z('Ask about Chat Buddy', '询问 Chat Buddy'))}</a>
        </div>
      </div>
    </section>'''


def dfy_quote_msg(rg):
    return (Z("Hi, I'd like a quotation for your done-for-you marketing packages (Singapore).", '你好，我想拿营销代运营配套的报价单（新加坡）。') if rg is SG
            else Z("Hi, I'd like a quotation for your done-for-you marketing packages (Malaysia).", '你好，我想拿营销代运营配套的报价单（马来西亚）。'))


def dfy_hero(rg):
    sg, c, P = rg is SG, rg.cur, DFY_PRICE[rg.key]
    crumb = '<a href="/sg">Singapore</a> / Services' if sg else '<a href="/">Home</a> / Services'
    lede = (Z('Meta and Instagram ads, Google Ads, your website and SEO, done by our team at a fixed price. Every price on this page is in Singapore dollars.',
              'Meta / Instagram 广告、Google 广告、网站和 SEO，由我们的团队替你做，收费固定。这一页的价格全部以新加坡元计算。') if sg else
            Z('Meta and Instagram ads, Google Ads, your website and SEO, done by our team at a fixed price. Every price is on this page.',
              'Meta / Instagram 广告、Google 广告、网站和 SEO，由我们的团队替你做，收费固定。价格直接写在这一页。'))
    rail = ''.join(f'<a href="#pkg-{key}" data-pkg="{key}"><span>{esc(name)}</span><b>{c}{price}</b><small>{esc(unit)}</small></a>'
                   for _, key, name, _l, price, unit, *_ in dfy_packages(rg))
    return f'''    <section class="page-hero dfy-hero dfy-sec">
      {arches('arches-side')}
      <div class="crumbs rise">{crumb}</div>
      {edition_bar(rg.pre.strip('/') + '/marketing-services') if sg else ''}
      <div class="eyebrow rise">{esc(Z('Marketing services in Singapore · Done-for-you', '新加坡营销服务 · 代运营') if sg else Z('Marketing services in Malaysia · Done-for-you', '马来西亚营销服务 · 代运营'))}</div>
      <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z("Don't want to learn it?", '不想学？'))} <span class="accent">{esc(Z('We do it for you.', '交给我们做。'))}</span></h1>
      <p class="lede rise" style="animation-delay:.2s">{esc(lede)}</p>
      <div class="btn-row rise" style="animation-delay:.35s">
        <a class="btn btn-primary btn-lg" href="#packages">{esc(Z('See packages and prices', '看配套与价格'))} {ARROW}</a>
        <a class="btn btn-ghost btn-lg" href="{wa(dfy_quote_msg(rg))}" onclick="{CONV}" target="_blank" rel="noopener">{DFY_WA_IC}{esc(Z('WhatsApp us', 'WhatsApp 我们'))}</a>
      </div>
      <nav class="dfy-rail rise" style="animation-delay:.45s" aria-label="{esc(Z('Package prices', '配套价格'))}">{rail}</nav>
    </section>'''


def dfy_price_faq(rg):
    """The fourteen questions of one edition (DFY_FAQ_MY / DFY_FAQ_SG at the end of this file)."""
    return DFY_FAQ_SG if rg is SG else DFY_FAQ_MY


def dfy_faq_section(rg, cls='tile-raise'):
    """The FAQ accordion (same markup as the AI Academy FAQ). Each question is also an h3, so it can rank by itself."""
    rows = '\n'.join(f'        <details><summary><h3 class="faq-q">{esc(q)}</h3></summary><p>{esc(a)}</p></details>' for q, a in dfy_price_faq(rg))
    return f'''    <section class="tile {cls}" id="faq">
      <div style="max-width:900px;margin:0 auto">
        {head(esc(Z('Marketing services in Singapore:', '新加坡营销服务：') if rg is SG else Z('Marketing services in Malaysia:', '马来西亚营销服务：')) + ' <span class="accent">' + esc(Z('your questions, answered.', '常见问题')) + '</span>', 'FAQ', style='margin-bottom:48px')}
        <div class="faq" data-rv>
{rows}
      </div>
      </div>
    </section>'''


def dfy_offers_ld(rg, slug):
    """schema.org offers of the four packages, in this edition's currency."""
    country = {'@type': 'Country', 'name': 'Singapore' if rg is SG else 'Malaysia'}
    out = []
    for _, key, name, lead, price, unit, term, *_ in dfy_packages(rg):
        out.append({'@type': 'Offer', 'name': name, 'description': Z(f'{lead} {term}.', PAIRS_ZH(lead) + PAIRS_ZH(term) + '。'),
                    'price': price.replace(',', ''), 'priceCurrency': rg.iso, 'eligibleRegion': country,
                    'url': SITE + slug + '#pkg-' + key})
    return out


def PAIRS_ZH(en):
    """The Chinese of a string that was registered with Z()."""
    import insights as _i
    return _i.PAIRS[' '.join(en.split())]


def dfy_cta(rg):
    return cta(esc(Z('Ready to hand it over?', '准备好交给我们了吗？')),
               esc(Z('Tell us your business and the package you want. We reply on WhatsApp with a quotation.', '告诉我们你的生意和想要的配套，我们会在 WhatsApp 回复并发报价单。')),
               Z('WhatsApp us for a quotation', 'WhatsApp 我们拿报价单'), dfy_quote_msg(rg))


# ---- Singapore page: the pricing page only (no client results, no Malaysian platform sections)
SG_DFY_TITLE = Z('Marketing Services Singapore | Ads, Website & SEO | TCM', '新加坡营销服务 | 广告、网站与 SEO 代运营 | TCM')
SG_DFY_DESC = Z(f'Done-for-you marketing for Singapore businesses, in S$: Meta & Instagram ads S${DFY_PRICE["sg"]["meta"]}/month, Google Ads S${DFY_PRICE["sg"]["gads"]}/month, '
                f'website with a year of SEO S${DFY_PRICE["sg"]["web"]} for the first year, SEO + Google Ads S${DFY_PRICE["sg"]["seo"]}/month.',
                f'给新加坡企业的营销代运营，以新币计价：Meta / Instagram 广告每月 S${DFY_PRICE["sg"]["meta"]}、Google 广告每月 S${DFY_PRICE["sg"]["gads"]}、'
                f'网站连一年 SEO 第一年 S${DFY_PRICE["sg"]["web"]}、SEO + Google 广告每月 S${DFY_PRICE["sg"]["seo"]}。')
MY_DFY_DESC = Z(f'Done-for-you marketing in Malaysia with clear prices: AI videos, posts and ads RM{DFY_PRICE["my"]["lite"]}/month, filming, AI videos and ads RM{DFY_PRICE["my"]["meta"]}/month, Google Ads RM{DFY_PRICE["my"]["gads"]}/month, '
                f'website with a year of SEO RM{DFY_PRICE["my"]["web"]} for the first year, SEO + Google Ads RM{DFY_PRICE["my"]["seo"]}/month.',
                f'马来西亚营销代运营，价格透明：AI 视频、图文加广告每月 RM{DFY_PRICE["my"]["lite"]}、真人拍摄、AI 视频加广告每月 RM{DFY_PRICE["my"]["meta"]}、Google 广告每月 RM{DFY_PRICE["my"]["gads"]}、'
                f'网站连一年 SEO 第一年 RM{DFY_PRICE["my"]["web"]}、SEO + Google 广告每月 RM{DFY_PRICE["my"]["seo"]}。')


def dfy_service_ld(rg, slug, faq):
    sg = rg is SG
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': Z('Done-for-you marketing: Meta and Instagram ads, Google Ads, website and SEO', '营销代运营：Meta / Instagram 广告、Google 广告、网站与 SEO'),
         'serviceType': 'Digital marketing agency services', 'provider': PROVIDER, 'areaServed': ['SG'] if sg else ['MY'], 'url': SITE + slug,
         'description': SG_DFY_DESC if sg else MY_DFY_DESC,
         'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': Z('Done-for-you marketing packages', '营销代运营配套'), 'itemListElement': dfy_offers_ld(rg, slug)}},
        faq_ld(faq)]}


def sg_dfy_body():
    return f'''{dfy_hero(SG)}

{dfy_sections(SG)}

{dfy_faq_section(SG)}

{dfy_cta(SG)}'''


# ---- FAQ: Dec 2026; the price questions match what people search (website / SEO / Google Ads cost + country); market ranges come from published agency price guides, used word for word in the accordion and in FAQPage JSON-LD.
# Malaysia wording and RM on /marketing-services, Singapore wording and S$ on /sg/marketing-services. Never mix them.
DFY_FAQ_MY = [
    (Z('What marketing services do you offer for small businesses in Malaysia?',
       '你们给马来西亚的中小企业提供哪些营销服务？'),
     Z('Five packages, and you can take one or several: AI videos, posts and Facebook / Instagram ads without filming at RM1,800 a month, filming, AI videos and posts with Facebook / Instagram ads at RM2,800 a month, Google Ads at RM1,500 a month, SEO with Google Ads at RM2,500 a month, and a new website with a full year of SEO at RM12,000 for the first year. The work is done for you by our team, and you get a report every month. If you would rather learn to do it yourself, we also teach it in our AI Academy.',
       '一共五个配套，可以只选一个，也可以选几个：不用拍摄的 AI 视频、图文和 Facebook / Instagram 广告每月 RM1,800、真人拍摄、AI 视频、图文加 Facebook / Instagram 广告每月 RM2,800、Google 广告每月 RM1,500、SEO + Google 广告每月 RM2,500，以及新网站连一整年 SEO，第一年 RM12,000。全部由我们的团队替你做，每个月都有报告。如果你想自己学会，我们的 AI 学院也有教。')),
    (Z('How much does Facebook and Instagram ads management cost in Malaysia?',
       '在马来西亚找人代操 Facebook / Instagram 广告，一个月大概要多少钱？'),
     Z('Malaysian agencies typically charge RM1,000–3,500 a month in management fees, and some add 15–20% of your ad spend on top. Ad spend is paid separately, straight to Meta. Our Meta / Instagram package is RM2,800 a month and includes ads management, account management, and every month 4 videos (real-person filming and AI, each within 1 minute), 4 image posts and a report, with a 3-month minimum. We use AI tools for repetitive work such as copy, assets and reporting and spend our time on strategy and checking. Everything we do each month is listed in the quotation, so you can compare line by line.',
       '马来西亚广告公司的管理费，一般在每月 RM1,000–3,500 之间，有些还会另外收广告费的 15–20%，而且广告费要另外付给 Meta。我们的 Meta / Instagram 方案是每月 RM2,800，包含广告管理、账号管理，以及每个月 4 支视频（真人拍摄和 AI 视频，每支 1 分钟内）、4 篇图文和一份报告，最少 3 个月。我们用 AI 工具处理文案、素材和报告这类重复的工作，把时间花在策略和检查上。每个月做什么，都会写在报价单上，你可以逐项对照。')),
    (Z('How much does Google Ads management cost in Malaysia?',
       '马来西亚的 Google 广告代投放，一个月大概要多少钱？'),
     Z('Agencies in Malaysia commonly quote around RM1,500–5,000 a month to manage Google Ads, and the ad spend you pay Google is on top. Our Google Ads package is RM1,500 a month with a monthly report and a 3-month minimum. When you compare quotations, check whether the management fee is fixed or a percentage of your ad spend, and whether the ad account belongs to you.',
       '马来西亚的广告公司，Google 广告管理费一般报价在每月 RM1,500–5,000 左右，付给 Google 的广告费另计。我们的 Google 广告配套是每月 RM1,500，每个月有报告，最少 3 个月。比较报价的时候，记得看清楚管理费是固定的，还是按广告费抽百分比，还有广告账号是不是属于你。')),
    (Z('How much do SEO services cost in Malaysia?',
       '马来西亚做 SEO，一个月大概要多少钱？'),
     Z('SEO packages for small and medium businesses in Malaysia are commonly quoted at around RM1,500–5,000 a month, and more when Google Ads is bundled in, depending on how competitive your industry is and how much content is included. Ours is RM2,500 a month and covers 15 articles a month, SEO, AEO and GEO, Google Ads management and a monthly report, with a 6-month minimum. Nobody can guarantee the number one spot on Google, so be careful with anyone who promises it.',
       '马来西亚中小企业的 SEO 配套，一般报价在每月 RM1,500–5,000 左右，加上 Google 广告通常更高，要看你的行业竞争多大、包含多少内容。我们的是每月 RM2,500，包含每月 15 篇文章、SEO、AEO、GEO、Google 广告管理和每月报告，最少 6 个月。没有人可以保证 Google 第一名，有人这样承诺的话要小心。')),
    (Z('How much does a website cost in Malaysia?',
       '在马来西亚做一个网站大概要多少钱？'),
     Z('A basic company website in Malaysia is commonly quoted at around RM2,000–8,000 for the build, and from RM8,000 up for a multi-page custom design, with hosting, content and SEO usually charged separately. Our package is RM12,000 for the first year and includes a template designed in your brand colours, 8 to 10 tabs, domain, hosting, SSL and a full year of SEO with 8 articles a month, which is 96 articles. It takes about 2 to 3 months. From the second year it is RM6,000 a year. If you only need a simple page and no SEO, a cheaper website may suit you better.',
       '马来西亚一般的公司网站，制作费的报价大约在 RM2,000–8,000，多分页、专属设计的通常由 RM8,000 起，主机、内容和 SEO 通常另外收费。我们的配套第一年是 RM12,000，包含用你品牌颜色设计的模板、8 至 10 个分页、域名、主机、SSL，以及一整年 SEO，每月 8 篇文章，一年共 96 篇。大约 2 至 3 个月完成，第二年起每年 RM6,000。如果你只需要一个简单的页面，不需要 SEO，比较便宜的网站可能更适合你。')),
    (Z('Is ad spend separate? How much should I budget for ads?',
       '广告费要另外付吗？要准备多少广告预算？'),
     Z('Yes. Ad spend is what you pay Meta or Google, charged directly to your own ad account. It does not pass through us and is not part of our fee. How much you need depends on your industry, price point and goal. With too little budget, ads cannot gather enough data to improve. Before we start, we give you a recommended budget for your business and you decide. You can see where every ringgit goes in your own ad account at any time.',
       '要。广告费是你付给 Meta 或 Google 的钱，直接从你的广告账号扣款，不经过我们，也不包含在管理费里。预算多少，要看你的行业、客单价和目标。预算太少，广告拿不到足够的数据，就很难优化。开始之前，我们会根据你的生意给你一个建议的预算，由你决定。你随时可以在自己的广告账号里看到每一分钱花在哪里。')),
    (Z('Meta (Facebook / Instagram) ads or Google ads: which should I start with?',
       'Meta（Facebook / Instagram）广告和 Google 广告，我应该先做哪一个？'),
     Z('It depends on whether your customers are already searching or have not thought of you yet. Google ads appear when people search for things like "near me" or "price", so intent is high; they suit renovation, cars, tuition, repairs and professional services. Meta ads appear while people scroll Facebook and Instagram; they suit beauty, food, retail, courses, or a new brand that needs awareness, and enquiries can land straight in WhatsApp. If budget is limited, do one well first; with enough budget, running both works better. We will recommend one after a first chat about your business.',
       '看你的客人是「正在找」还是「还没想到」。Google 广告是客人已经在搜索「附近的 xx」「xx 价钱」的时候出现，意愿高，适合装修、汽车、补习、维修、律师这类生意。Meta 广告是在客人刷 Facebook 和 Instagram 的时候出现，适合美容、餐饮、零售、课程，或想让更多人认识你的新品牌，询问可以直接进 WhatsApp。预算有限，建议先选一个做好；预算够，两个一起做效果更完整。我们会在第一次沟通时根据你的生意给你建议。')),
    (Z('How long does SEO take to show results?',
       'SEO 要多久才看到效果？'),
     Z('Honestly, SEO is not instant. After technical issues on your site are fixed you may see small changes within weeks; clearly better rankings and enquiries usually take 3–6 months, and strong growth often takes 6–12 months. The more competitive your industry and the newer your website, the longer it takes. That is why our SEO package has a 6-month minimum. Unlike ads, your articles and rankings stay on your site and do not disappear the month you stop paying for ads. If you want enquiries sooner, run Google ads alongside SEO.',
       '说实话，SEO 不是马上有结果。网站的技术问题修好之后，几个星期内可能看到小变化；比较明显的排名和询问，通常要 3–6 个月；要有大幅增长，常常要 6–12 个月。行业竞争越大、网站越新，需要的时间越长。这就是我们的 SEO 方案最少签 6 个月的原因。SEO 和广告不一样，文章和排名会一直留在网站上，不会因为某个月没付广告费就消失。如果你想要比较快有询问，可以同时做 Google 广告，两个互相配合。')),
    (Z('How are the 15 SEO articles a month made, and how is quality kept up?',
       '每个月 15 篇 SEO 文章是怎么做的？质量怎么保证？'),
     Z('They are not generic web articles. We first learn your business: services, prices, location, common questions and real photos. Then we write around questions your customers really search, such as "price of X in Malaysia", "how to choose X" or "X near me". Each article is built from your own information and published on your website. We use AI to help draft, and check facts, prices and locations before anything goes live. More articles are not automatically better; useful articles with your own content are what work, so we spend time collecting your information before we write.',
       '文章不是通用的网络文章。我们先了解你的生意：服务、价钱、地点、常见问题、真实照片，再围绕客人真正会搜索的问题来写，例如「马来西亚 xx 价钱」「xx 怎么选」「附近的 xx」。每篇文章用你自己的资料写成，并放在你的网站上。我们用 AI 协助起草，发布之前会检查事实、价钱和地点是否正确。文章不是越多越好，有用、有你自己的内容才有效，所以开始时我们会花时间收集你的资料，再动笔。')),
    (Z('What are AEO and GEO, and how are they different from SEO?',
       'AEO 和 GEO 是什么？跟 SEO 有什么不同？'),
     Z("SEO helps your website rank in Google search results. AEO and GEO aim to get your business mentioned when tools like ChatGPT, Google's AI answers and Perplexity answer a customer's question. Most of the work overlaps with SEO: clear content, question-and-answer formats, structured data, a well-kept Google Business Profile, genuine customer reviews, and the same name, address and phone details across platforms. Nobody can guarantee that an AI will mention you; what we do is build those foundations so AI finds and understands your business more easily.",
       'SEO 是让你的网站在 Google 搜索结果里排名靠前。AEO 和 GEO 是让 ChatGPT、Google 的 AI 回答、Perplexity 这些 AI 工具，在回答客人的问题时提到你的生意。做法和 SEO 大部分重叠：内容清楚、用问答的格式、加上结构化资料、维护好 Google 商家资料、有真实的顾客评价，以及在各个平台上名字、地址和电话保持一致。没有人可以保证 AI 一定会提到你，我们做的是把这些基础打好，让 AI 比较容易找到和理解你的生意。')),
    (Z('I already have a website. Can I just do SEO? What if I do not have one?',
       '我已经有网站，可以只做 SEO 吗？没有网站呢？'),
     Z('If you already have a website, we can start right away; we need access to your website admin (for example WordPress) to publish articles, and we will first check your site speed and mobile version. If you do not have a website yet, you need one before SEO can work, and you can choose our website package: RM12,000 for the first year, ready in about 2–3 months. It includes the design, domain, hosting and a full year of SEO with 8 articles a month. From the second year it is RM6,000 a year. The SEO + SEM package is RM2,500 a month with 15 articles, Google Ads management and a monthly report, 6-month minimum, whether or not we built your website.',
       '已经有网站可以直接开始，你只要给我们网站后台的权限（例如 WordPress），让我们发布文章，我们会先看一下网站的速度和手机版有没有问题。如果还没有网站，要先有网站才能做 SEO，可以选我们的网站方案：第一年 RM12,000，大约 2–3 个月做好上线，设计、域名、主机和一整年 SEO（每月 8 篇文章）都包在里面，第二年起每年 RM6,000。SEO + SEM 方案是每月 RM2,500，包含每月 15 篇文章、Google 广告管理和报告，最少 6 个月，有没有在我们这里建网站都可以。')),
    (Z('Do I have to film the videos myself?',
       '视频需要我自己拍吗？'),
     Z('No. With the RM1,800 package there is no filming: you send product photos and we make 2 AI videos and 12 image posts a month. The RM2,800 package includes 4 videos every month, real-person filming and AI, each within 1 minute, produced by us. We need your product, shop or service material and information; we plan what to show and say for your business, then make short videos that fit Facebook and Instagram. We will confirm exactly how the filming works with you before we start.',
       '不用。RM1,800 的配套不用拍摄：你给我们产品照片，我们每月做 2 支 AI 视频和 12 篇图文。RM2,800 的配套每个月包含 4 支视频，有真人拍摄和 AI 视频，每支 1 分钟内，由我们制作。需要你提供产品、店面或服务的素材和资料，我们会根据你的生意，设计怎么拍、怎么说，再做成适合 Facebook 和 Instagram 的短视频。具体的拍摄方式，我们会在开始前和你确认。')),
    (Z('What is the minimum term, and what is in the monthly report?',
       '最少要签多久？每个月会收到什么报告？'),
     Z('Ads packages have a 3-month minimum because ads need time to learn and be adjusted; the SEO package has a 6-month minimum because SEO needs time. Every month you get a report showing what we did, how much was spent on ads, how many clicks and enquiries came in, and the plan for next month. We do not guarantee rankings or sales numbers because results depend on the market, but every figure is laid out clearly so you can see where the money went and what came back. Payment terms and details are written in the quotation.',
       '广告方案最少 3 个月，因为广告需要一段时间学习和调整；SEO 方案最少 6 个月，因为 SEO 需要时间。每个月你会收到一份报告，清楚写出这个月我们做了什么、花了多少广告费、带来了多少点击和询问，以及下个月的计划。我们不保证排名或销售的数字，因为结果会受到市场影响，但每一项数字都会写清楚，让你知道钱花在哪里、有什么回报。付款方式和细节会写在报价单上。')),
    (Z('Ads bring lots of WhatsApp enquiries. Who replies to them?',
       '广告带来很多 WhatsApp 询问，谁来回复？'),
     Z('Normally you or your team reply to customers. To save time, you can add our own Chat Buddy: it answers common questions on your own WhatsApp number, follows up with people who went quiet, and records which ad each customer came from, so you can see which ads actually bring sales. It is not included in the done-for-you packages, so please ask us first.',
       '一般是你自己或你的团队回复客人。如果想节省时间，可以搭配我们自己的 Chat Buddy：它在你自己的 WhatsApp 号码上自动回复常见问题，跟进没回复的客人，并记下客人是从哪个广告进来的，让你看到哪个广告真的带来成交。这个不包含在代运营套餐里，需要的话请先问我们。')),
]
DFY_FAQ_SG = [
    (Z('What marketing services do you offer for small businesses in Singapore?',
       '你们给新加坡的中小企业提供哪些营销服务？'),
     Z('Four packages, and you can take one or several: Facebook and Instagram ads at S$850 a month, Google Ads at S$600 a month, SEO with Google Ads at S$1,500 a month, and a new website with a full year of SEO at S$6,800 for the first year. The work is done for you by our team, and you get a report every month. If you would rather learn to do it yourself, we also teach it in our AI Academy.',
       '一共四个配套，可以只选一个，也可以选几个：Facebook / Instagram 广告每月 S$850、Google 广告每月 S$600、SEO + Google 广告每月 S$1,500，以及新网站连一整年 SEO，第一年 S$6,800。全部由我们的团队替你做，每个月都有报告。如果你想自己学会，我们的 AI 学院也有教。')),
    (Z('How much does Facebook and Instagram ads management cost in Singapore?',
       '在新加坡找人代操 Facebook / Instagram 广告，一个月大概要多少钱？'),
     Z('For Singapore SMEs, Facebook ads management typically costs S$1,000–3,000 a month, and some agencies charge 10–20% of ad spend instead. Ad spend is paid separately, straight to Meta. Our Meta / Instagram package is S$850 a month and includes ads management, account management, and every month 4 edited videos (you film, we give you ideas and scripts), 2 AI videos, 2 sets of graphic posters and a report, with a 3-month minimum. We use AI tools for repetitive work such as copy, assets and reporting and spend our time on strategy and checking. Everything we do each month is listed in the quotation, so you can compare line by line.',
       '新加坡中小企业的 Facebook 广告管理费，一般在每月 S$1,000–3,000 之间，有些公司也会收广告费的 10–20%，而且广告费要另外付给 Meta。我们的 Meta / Instagram 方案是每月 S$850，包含广告管理、账号管理，以及每个月 4 支剪辑视频（由你拍摄，我们提供想法和剧本）、2 支 AI 视频、2 套海报设计和一份报告，最少 3 个月。我们用 AI 工具处理文案、素材和报告这类重复的工作，把时间花在策略和检查上。每个月做什么，都会写在报价单上，你可以逐项对照。')),
    (Z('How much does Google Ads management cost in Singapore?',
       '新加坡的 Google 广告代投放，一个月大概要多少钱？'),
     Z('Agencies in Singapore commonly quote around S$500–3,000 a month to manage Google Ads, and the ad spend you pay Google is on top. Our Google Ads package is S$600 a month with a monthly report and a 3-month minimum. When you compare quotations, check whether the management fee is fixed or a percentage of your ad spend, and whether the ad account belongs to you.',
       '新加坡的广告公司，Google 广告管理费一般报价在每月 S$500–3,000 左右，付给 Google 的广告费另计。我们的 Google 广告配套是每月 S$600，每个月有报告，最少 3 个月。比较报价的时候，记得看清楚管理费是固定的，还是按广告费抽百分比，还有广告账号是不是属于你。')),
    (Z('How much do SEO services cost in Singapore?',
       '新加坡做 SEO，一个月大概要多少钱？'),
     Z('SEO packages for small and medium businesses in Singapore are commonly quoted at around S$500–3,000 a month, depending on how competitive your industry is and how much content is included. Ours is S$1,500 a month and covers 15 articles a month, SEO, AEO and GEO, Google Ads management and a monthly report, with a 6-month minimum. Nobody can guarantee the number one spot on Google, so be careful with anyone who promises it.',
       '新加坡中小企业的 SEO 配套，一般报价在每月 S$500–3,000 左右，要看你的行业竞争多大、包含多少内容。我们的是每月 S$1,500，包含每月 15 篇文章、SEO、AEO、GEO、Google 广告管理和每月报告，最少 6 个月。没有人可以保证 Google 第一名，有人这样承诺的话要小心。')),
    (Z('How much does a website cost in Singapore?',
       '在新加坡做一个网站大概要多少钱？'),
     Z('A basic company website in Singapore is commonly quoted at around S$2,000–8,000 for the build, with hosting, content and SEO usually charged separately. Our package is S$6,800 for the first year and includes a template designed in your brand colours, 5 to 8 tabs, domain, hosting, SSL and a full year of SEO with 8 articles a month, which is 96 articles. It takes about 2 to 3 months. From the second year it is S$3,000 a year. If you only need a simple page and no SEO, a cheaper website may suit you better.',
       '新加坡一般的公司网站，制作费的报价大约在 S$2,000–8,000，主机、内容和 SEO 通常另外收费。我们的配套第一年是 S$6,800，包含用你品牌颜色设计的模板、5 至 8 个分页、域名、主机、SSL，以及一整年 SEO，每月 8 篇文章，一年共 96 篇。大约 2 至 3 个月完成，第二年起每年 S$3,000。如果你只需要一个简单的页面，不需要 SEO，比较便宜的网站可能更适合你。')),
    (Z('Is ad spend separate? How much should I budget for ads?',
       '广告费要另外付吗？要准备多少广告预算？'),
     Z('Yes. Ad spend is what you pay Meta or Google, charged directly to your own ad account. It does not pass through us and is not part of our fee. Competition is stronger in Singapore and clicks cost more, so a very small budget makes it hard to gather enough data to improve. Before we start, we give you a recommended budget for your industry and goal, and you decide. You can see where every dollar goes in your own ad account at any time.',
       '要。广告费是你付给 Meta 或 Google 的钱，直接从你的广告账号扣款，不经过我们，也不包含在管理费里。新加坡的广告竞争比较大，每次点击的价钱也比较高，所以预算太少，很难拿到足够的数据来优化。开始之前，我们会根据你的行业和目标给你一个建议的预算，由你决定。你随时可以在自己的广告账号里看到每一块钱花在哪里。')),
    (Z('Meta (Facebook / Instagram) ads or Google ads: which should I start with?',
       'Meta（Facebook / Instagram）广告和 Google 广告，我应该先做哪一个？'),
     Z('It depends on whether your customers are already searching or have not thought of you yet. Google ads appear when people search for things like "near me" or "price", so intent is high; they suit renovation, tuition, repairs and professional services. Meta ads appear while people scroll Facebook and Instagram; they suit beauty, food, retail, courses, or a new brand that needs awareness. If budget is limited, do one well first; with enough budget, running both works better. We will recommend one after a first chat about your business.',
       '看你的客人是「正在找」还是「还没想到」。Google 广告是客人已经在搜索「near me」「xx price」的时候出现，意愿高，适合装修、补习、维修、专业服务这类生意。Meta 广告是在客人刷 Facebook 和 Instagram 的时候出现，适合美容、餐饮、零售、课程，或想让更多人认识你的新品牌。预算有限，建议先选一个做好；预算够，两个一起做效果更完整。我们会在第一次沟通时根据你的生意给你建议。')),
    (Z('How long does SEO take to show results?',
       'SEO 要多久才看到效果？'),
     Z('Honestly, SEO is not instant. After technical issues on your site are fixed you may see small changes within weeks; clearly better rankings and enquiries usually take 3–6 months, and strong growth often takes 6–12 months. Many industries in Singapore are very competitive, and the newer your website, the longer it takes. That is why our SEO package has a 6-month minimum. Unlike ads, your articles and rankings stay on your site and do not disappear the month you stop paying for ads. If you want enquiries sooner, run Google ads alongside SEO.',
       '说实话，SEO 不是马上有结果。网站的技术问题修好之后，几个星期内可能看到小变化；比较明显的排名和询问，通常要 3–6 个月；要有大幅增长，常常要 6–12 个月。新加坡很多行业竞争很激烈，网站越新，需要的时间越长。这就是我们的 SEO 方案最少签 6 个月的原因。SEO 和广告不一样，文章和排名会一直留在网站上，不会因为某个月没付广告费就消失。如果你想要比较快有询问，可以同时做 Google 广告，两个互相配合。')),
    (Z('How are the 15 SEO articles a month made, and how is quality kept up?',
       '每个月 15 篇 SEO 文章是怎么做的？质量怎么保证？'),
     Z('They are not generic web articles. We first learn your business: services, prices, location, common questions and real photos. Then we write around questions your customers really search, such as "price of X in Singapore", "how to choose X" or "X near me". Each article is built from your own information and published on your website. We use AI to help draft, and check facts, prices and locations before anything goes live. More articles are not automatically better; useful articles with your own content are what work, so we spend time collecting your information before we write.',
       '文章不是通用的网络文章。我们先了解你的生意：服务、价钱、地点、常见问题、真实照片，再围绕客人真正会搜索的问题来写，例如「新加坡 xx 价钱」「xx 怎么选」「near me」。每篇文章用你自己的资料写成，并放在你的网站上。我们用 AI 协助起草，发布之前会检查事实、价钱和地点是否正确。文章不是越多越好，有用、有你自己的内容才有效，所以开始时我们会花时间收集你的资料，再动笔。')),
    (Z('What are AEO and GEO, and how are they different from SEO?',
       'AEO 和 GEO 是什么？跟 SEO 有什么不同？'),
     Z("SEO helps your website rank in Google search results. AEO and GEO aim to get your business mentioned when tools like ChatGPT, Google's AI answers and Perplexity answer a customer's question. Most of the work overlaps with SEO: clear content, question-and-answer formats, structured data, a well-kept Google Business Profile, genuine customer reviews, and the same name, address and phone details across platforms. Nobody can guarantee that an AI will mention you; what we do is build those foundations so AI finds and understands your business more easily.",
       'SEO 是让你的网站在 Google 搜索结果里排名靠前。AEO 和 GEO 是让 ChatGPT、Google 的 AI 回答、Perplexity 这些 AI 工具，在回答客人的问题时提到你的生意。做法和 SEO 大部分重叠：内容清楚、用问答的格式、加上结构化资料、维护好 Google 商家资料、有真实的顾客评价，以及在各个平台上名字、地址和电话保持一致。没有人可以保证 AI 一定会提到你，我们做的是把这些基础打好，让 AI 比较容易找到和理解你的生意。')),
    (Z('I already have a website. Can I just do SEO? What if I do not have one?',
       '我已经有网站，可以只做 SEO 吗？没有网站呢？'),
     Z('If you already have a website, we can start right away; we need access to your website admin (for example WordPress) to publish articles, and we will first check your site speed and mobile version. If you do not have a website yet, you need one before SEO can work, and you can choose our website package: S$6,800 for the first year, ready in about 2–3 months. It includes the design, domain, hosting and a full year of SEO with 8 articles a month. From the second year it is S$3,000 a year. The SEO + SEM package is S$1,500 a month with 15 articles, Google Ads management and a monthly report, 6-month minimum.',
       '已经有网站可以直接开始，你只要给我们网站后台的权限（例如 WordPress），让我们发布文章，我们会先看一下网站的速度和手机版有没有问题。如果还没有网站，要先有网站才能做 SEO，可以选我们的网站方案：第一年 S$6,800，大约 2–3 个月做好上线，设计、域名、主机和一整年 SEO（每月 8 篇文章）都包在里面，第二年起每年 S$3,000。SEO + SEM 方案是每月 S$1,500，包含每月 15 篇文章、Google 广告管理和报告，最少 6 个月。')),
    (Z('Do I have to film the videos myself?',
       '视频需要我自己拍吗？'),
     Z('For the Singapore Meta package, yes: you film on your phone and we give you the ideas and scripts, telling you what to shoot and say, then edit them into 4 videos a month that fit Facebook and Instagram. You also get 2 AI-made videos a month that need no filming from you.',
       '新加坡的 Meta 方案，视频由你自己用手机拍摄就可以，我们提供想法和剧本，告诉你拍什么、怎么说，再帮你剪辑成适合 Facebook 和 Instagram 的视频，每个月 4 支。另外每个月还有 2 支 AI 制作的视频，不用你拍。')),
    (Z('What is the minimum term, and what is in the monthly report?',
       '最少要签多久？每个月会收到什么报告？'),
     Z('Ads packages have a 3-month minimum because ads need time to learn and be adjusted; the SEO package has a 6-month minimum because SEO needs time. Every month you get a report showing what we did, how much was spent on ads, how many clicks and enquiries came in, and the plan for next month. We do not guarantee rankings or sales numbers because results depend on the market, but every figure is laid out clearly so you can see where the money went and what came back. Payment terms and details are written in the quotation.',
       '广告方案最少 3 个月，因为广告需要一段时间学习和调整；SEO 方案最少 6 个月，因为 SEO 需要时间。每个月你会收到一份报告，清楚写出这个月我们做了什么、花了多少广告费、带来了多少点击和询问，以及下个月的计划。我们不保证排名或销售的数字，因为结果会受到市场影响，但每一项数字都会写清楚，让你知道钱花在哪里、有什么回报。付款方式和细节会写在报价单上。')),
    (Z('Ads bring lots of WhatsApp enquiries. Who replies to them?',
       '广告带来很多 WhatsApp 询问，谁来回复？'),
     Z('Normally you or your team reply to customers. To save time, you can add our own Chat Buddy: it answers common questions on your own WhatsApp number, follows up with people who went quiet, and records which ad each customer came from, so you can see which ads actually bring sales. It is not included in the done-for-you packages, so please ask us first.',
       '一般是你自己或你的团队回复客人。如果想节省时间，可以搭配我们自己的 Chat Buddy：它在你自己的 WhatsApp 号码上自动回复常见问题，跟进没回复的客人，并记下客人是从哪个广告进来的，让你看到哪个广告真的带来成交。这个不包含在代运营套餐里，需要的话请先问我们。')),
]
