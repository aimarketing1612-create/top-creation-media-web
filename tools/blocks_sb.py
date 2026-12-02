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


def _rcard():
    """Google-style business profile card (illustrative numbers)."""
    bars = ''.join(f'<i style="height:{h}%"></i>' for h in (12, 18, 26, 35, 47, 60, 74, 88, 100))
    rev = ''.join(f'<li><b>{esc(n)}</b>{_stars()}<span>{esc(t)}</span></li>' for n, t in (
        ('Aisyah R.', Z('Smooth latte, not too sweet. Perfect quiet spot to work.', '拿铁顺滑不会太甜，很适合安静工作。')),
        ('Jason L.', Z('Friendly staff and the croissant was still warm.', '员工很亲切，可颂还是热的。'))))
    return f'''<div class="sbr-card sbr-g">
            <div class="sbr-g-top"><span class="sbr-logo-g" aria-hidden="true"></span><div><b>Luna Cafe</b><small>{esc(Z('Café · Kuala Lumpur', '咖啡店 · 吉隆坡'))}</small></div></div>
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


def _notes(n):
    """Xiaohongshu-style note cards: photo, title, avatar + username, likes."""
    out = []
    for img, title, alt, user, likes, av in XHS_NOTES[:n]:
        out.append(f'''<li class="sbr-note"><img class="sbr-note-img" src="/assets/sb/xhs/xhs-{img}.webp" alt="{esc(alt)}" width="600" height="800" loading="lazy" decoding="async">
              <b>{esc(title)}</b><span class="sbr-note-meta"><span class="sbr-note-user"><i class="sbr-note-av sbr-note-av-{av}" aria-hidden="true">{esc(user[0])}</i>{esc(user)}</span><span class="sbr-note-like"><span aria-hidden="true">♥</span> {likes}</span></span></li>''')
    return ''.join(out)


def _xcard():
    return f'''<div class="sbr-card sbr-x">
            <div class="sbr-x-top"><span class="sbr-dot sbr-dot-x" aria-hidden="true"></span><b>{esc(Z('Xiaohongshu notes', '小红书笔记'))}</b><span class="sbr-up">+48</span></div>
            <ul class="sbr-notes">{_notes(4)}</ul>
          </div>'''


FOLLOWS = [('facebook', 'Facebook', '1,240', '+386'), ('instagram', 'Instagram', '2,180', '+612'),
           ('tiktok', 'TikTok', '3,450', '+1.1k'), ('xiaohongshu', Z('Xiaohongshu', '小红书'), '1,020', '+298')]


def _fcard():
    rows = ''.join(f'<li><span class="sbr-dot sbr-dot-{k}" aria-hidden="true"></span><b>{esc(n)}</b><span class="sbr-num">{v}</span><span class="sbr-up">{u}</span></li>' for k, n, v, u in FOLLOWS)
    return f'''<div class="sbr-card sbr-f">
            <div class="sbr-f-top"><b>{esc(Z('Followers', '粉丝'))}</b><small>{esc(Z('last 90 days', '近 90 天'))}</small></div>
            <ul class="sbr-follow">{rows}</ul>
          </div>'''



def sb_hero():
    chips = ''.join(f'<li>{esc(t)}</li>' for t in (
        Z('No app to download', '不用下载 App'), Z('4 languages', '4 种语言'),
        Z('About 1 minute for customers', '顾客约 1 分钟完成'), Z('Cancel anytime', '随时取消')))
    plats = ''.join(f'<span class="sbx-plat sbx-plat-{k}">{esc(n)}</span>' for k, n in PLATFORMS_ROW)
    return f'''    <section class="sbx-hero">
      {arches('arches-side')}
      <div class="wrap sbx-hero-grid">
        <div class="sbx-hero-copy">
          <div class="crumbs rise"><a href="/">{esc(Z('Home', '首页'))}</a> / <a href="/ai-tools">{esc(Z('AI Tools', 'AI 工具'))}</a> / Scan Buddy</div>
          {tool_switch('scan')}
          {('<img class="sbx-logo rise" src="/assets/sb/brand/scan-buddy-logo-dark.svg" alt="Scan Buddy" width="320" height="80">') if SB_LOGO else ''}
          <div class="eyebrow rise">{esc(Z('Scan Buddy · Reviews & followers on autopilot', 'Scan Buddy · 自动带来好评与粉丝'))}</div>
          <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z('Turn every customer into', '让每位进店的顾客，'))} <span class="accent">{esc(Z('reviews, posts and followers.', '变成好评、笔记和粉丝。'))}</span></h1>
          <p class="lede rise" style="animation-delay:.15s">{esc(Z('One QR code on your counter. Customers tap a few answers, AI turns their own words into a review they post on Google, Xiaohongshu, Facebook or Dianping, and they can follow your Instagram, TikTok and Facebook in one tap. More real reviews, more people finding you, more visits.', '柜台放一个二维码。顾客点选几个答案，AI 用他自己的内容写成评价，让他发到 Google、小红书、Facebook 或大众点评，还能一键关注你的 Instagram、TikTok 和 Facebook。真实评价越来越多，找到你的人越来越多，上门的客人也越来越多。'))}</p>
          <div class="sbx-plats rise" style="animation-delay:.22s" aria-label="{esc(Z('Supported platforms', '支持的平台'))}">{plats}</div>
          <div class="btn-row rise" style="animation-delay:.3s">
            <a class="btn btn-primary btn-lg" href="{PAY['sb_m']}" onclick="{CHECKOUT}" target="_blank" rel="noopener">{esc(Z('Start for RM' + str(SB['m']) + '/month', '每月只要 RM' + str(SB['m']) + '，马上开始'))}</a>
            <a class="btn btn-ghost btn-lg" href="#how">{esc(Z('See how it works', '看看怎么运作'))}</a>
          </div>
          <p class="sbx-launch rise" style="animation-delay:.34s"><b>{esc(Z('Launch price', '开业价'))}</b>{esc(Z('First ' + str(SB['launch']) + ' shops lock in RM' + str(SB['m']) + '/month', '前 ' + str(SB['launch']) + ' 家店锁定每月 RM' + str(SB['m'])))}</p>
          <ul class="sbx-chips rise" style="animation-delay:.38s">{chips}</ul>
        </div>
        <div class="sbx-hero-visual sbr-stack rise" style="animation-delay:.2s" aria-label="{esc(Z('Illustration of the results: more Google reviews, more Xiaohongshu notes and more followers', '效果示意图：更多 Google 评价、更多小红书笔记和更多粉丝'))}">
          {_rcard()}
          {_xcard()}
          {_fcard()}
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


def _mini(kind):
    if kind == 'google':
        return f'<div class="sbr-mini sbr-mini-g"><div class="sbr-g-rate"><strong>4.9</strong>{_stars()}</div><span class="sbr-count"><s>38</s> → <b>326</b> {esc(Z("reviews", "则评价"))}</span><div class="sbr-bars" aria-hidden="true">' + ''.join(f'<i style="height:{h}%"></i>' for h in (14, 22, 33, 45, 58, 72, 86, 100)) + '</div></div>'
    if kind == 'xiaohongshu':
        return f'<div class="sbr-mini sbr-mini-x"><ul class="sbr-notes">{_notes(6)}</ul></div>'
    if kind == 'facebook':
        recs = ''.join(f'<li><span class="sbr-av sbr-av-{i}" aria-hidden="true"></span><div><b>{esc(n)}</b><span>{esc(t)}</span></div></li>' for i, (n, t) in enumerate((
            ('Mei Ling', Z('recommends Luna Cafe', '推荐 Luna Cafe')), ('Arif', Z('recommends Luna Cafe', '推荐 Luna Cafe')), ('Priya', Z('recommends Luna Cafe', '推荐 Luna Cafe'))), 1))
        return f'<div class="sbr-mini sbr-mini-fb"><div class="sbr-fb-top"><span class="sbr-dot sbr-dot-facebook" aria-hidden="true"></span><b>{esc(Z("96% recommend", "96% 推荐"))}</b><small>{esc(Z("142 recommendations", "142 则推荐"))}</small></div><ul class="sbr-recs">{recs}</ul></div>'
    rows = ''.join(f'<li><span class="sbr-dot sbr-dot-{k}" aria-hidden="true"></span><b>{esc(n)}</b><span class="sbr-num">{v}</span><span class="sbr-up">{u}</span></li>' for k, n, v, u in FOLLOWS)
    return f'<div class="sbr-mini"><ul class="sbr-follow">{rows}</ul></div>'


FLY = [Z('Customers review, post and share', '顾客评价、发笔记、分享'), Z('More people see your shop', '更多人看到你的店'),
       Z('More people visit', '更多人上门'), Z('More sales', '营业额增加')]


def sb_results():
    cards = ''.join(f'<article class="sbr-res" data-rv>{_mini(k)}<h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for k, t, d in RESULTS)
    fly = ''.join(f'<li><b class="sbr-n">{i}</b><em>{esc(t)}</em></li>' for i, t in enumerate(FLY, 1))
    per_day = f"{SB['m'] / 30:.1f}"
    per_day_y = f"{SB['y'] / 365:.1f}"
    return f'''    <section class="tile tile-raise" id="why">
      <div class="wrap">
        {head(esc(Z('What Scan Buddy does for your shop', 'Scan Buddy 能为你的店带来什么')), esc(Z('Why shops use it', '为什么要用')), esc(Z('Most happy customers never leave a review or follow you, simply because it takes effort. Scan Buddy turns that moment at the counter into reviews, posts and followers.', '大部分满意的顾客从来不留评价、也不关注你，只因为太麻烦。Scan Buddy 把柜台前的那一刻，变成评价、笔记和粉丝。')))}
        <div class="sbr-grid">{cards}</div>
        <p class="sbr-illu-note">{esc(Z('Cards above are illustrations, not real client data.', '以上卡片为示意图，并非真实客户数据。'))}</p>
        <div class="sbr-bottom">
          <div class="sbr-fly" data-rv>
            <h3>{esc(Z('The more people share, the more you sell', '分享的人越多，生意就越好'))}</h3>
            <ol class="sbr-loop">{fly}</ol>
            <p>{esc(Z('Every review, note, comment and follow puts your shop in front of new people. Some of them visit, and some of them scan and share too.', '每一则评价、笔记、留言和关注，都让新的人看到你的店。其中一些人会上门，再扫码分享，循环越转越大。'))}</p>
          </div>
          <div class="sbr-price" data-rv>
            <small>{esc(Z('Launch price · first ' + str(SB['launch']) + ' shops', '开业价 · 前 ' + str(SB['launch']) + ' 家店'))}</small>
            <strong>RM{SB['m']}<span>{esc(Z('/month', '/月'))}</span></strong>
            <p>{esc(Z('About RM' + per_day + ' a day, less than a cup of coffee. Or RM' + SB['yf'] + ' a year (about RM' + per_day_y + ' a day, save RM' + str(SB['save']) + ').', '大约每天 RM' + per_day + '，比一杯咖啡还便宜。年付 RM' + SB['yf'] + '（约每天 RM' + per_day_y + '，省 RM' + str(SB['save']) + '）。'))}</p>
            <p class="sbr-vs">{esc(Z('Costs less than one influencer post, and it keeps working every day.', '比请网红发一篇文还便宜，而且每天都在帮你带客。'))}</p>
            <a class="btn btn-primary" href="#plans">{esc(Z('See plans', '查看配套'))}</a>
          </div>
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
    return f'''    <section class="tile tile-dark" id="how">
      <div class="wrap">
        {head(esc(Z('How it works for your customers', '顾客怎么使用')), esc(Z('4 steps, about 1 minute', '4 个步骤，约 1 分钟')), esc(Z('Customers always post the review themselves, in their own words. Scan Buddy never posts for them and never invents details they did not give.', '评价一定是顾客自己发布、用自己的内容。Scan Buddy 不会替顾客发布，也不会编造顾客没提到的细节。')))}
        <ol class="sbx-steps">{''.join(items)}</ol>
      </div>
    </section>'''


SB_MERCHANT_STEPS = [
    (Z('Subscribe', '订阅'), Z('RM' + str(SB['m']) + ' a month, or RM' + SB['yf'] + ' a year (save RM' + str(SB['save']) + '). Secure payment by Stripe.', '每月 RM' + str(SB['m']) + '，或每年 RM' + SB['yf'] + '（省 RM' + str(SB['save']) + '），由 Stripe 安全付款。')),
    (Z('Get your invite code', '领取邀请码'), Z('Tap WhatsApp on the thank-you page. We send your personal sign-up link with the invite code filled in.', '在付款完成页按 WhatsApp，我们会发给你专属注册链接，邀请码已自动填好。')),
    (Z('Register your shop', '登记你的店'), Z('Create your account, add your shop details and upload your business registration. We check and approve it, usually within one working day.', '建立账户，填写店铺资料并上传营业执照，我们审核通过，一般一个工作日内完成。')),
    (Z('Add your links and questions', '填写平台链接与问题'), Z('Paste your Google, Xiaohongshu, Facebook or Dianping links. Pick your industry and AI writes 5 questions for you, in 4 languages. Edit anything you like.', '贴上你的 Google、小红书、Facebook 或大众点评链接，选择行业，AI 帮你写好 5 道问题（4 种语言），你可以随意修改。')),
    (Z('Print your QR poster', '印出二维码海报'), Z('Download the ready-made poster or QR code and place it on the counter, tables, menus or receipts.', '下载现成的海报或二维码，放在柜台、桌上、菜单或收据上。')),
    (Z('Train your staff', '教会你的员工'), Z('A short invitation at the right moment makes the biggest difference. Use the scripts below.', '在对的时机说一句邀请，效果最明显，可以用下面的话术。')),
    (Z('Watch the reviews come in', '看评价一则则进来'), Z('Your Home screen shows this week’s scans, posts, members and stamps, with private feedback in its own inbox. In English or 中文.', '后台首页显示本周扫码、发帖、会员和盖章数据，私下反馈另有收件箱，支持中文或英文。')),
]


def sb_merchant_flow():
    li = ''.join(f'<li data-rv><span class="sbx-tl-n">{i}</span><div><b>{esc(t)}</b><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(SB_MERCHANT_STEPS, 1))
    return f'''    <section class="tile tile-raise" id="start">
      <div class="wrap">
        {head(esc(Z('Get started in 7 simple steps', '7 个简单步骤开始使用')), esc(Z('For shop owners', '给店主')), esc(Z('Most shops are ready to collect reviews within a day or two of signing up.', '大部分店家注册后一两天内，就可以开始收集评价。')))}
        <div class="sbx-start">
          <ol class="sbx-timeline">{li}</ol>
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
        {head(esc(Z('Staff tips: 5 minutes to train your team', '员工小贴士：5 分钟教会团队')), esc(Z('Staff tips', '员工小贴士')), esc(Z('Shops that get the most reviews do one simple thing: a staff member invites the customer at the right moment.', '评价最多的店家都做了一件简单的事：员工在对的时机邀请顾客。')))}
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


SB_FAQ = [
    (Z('What is Scan Buddy?', '什么是 Scan Buddy？'), Z('A review QR code for your shop. Customers scan it, tap a few answers about their visit, and AI drafts a review from their own answers that they can post on Google, Xiaohongshu, Facebook or Dianping.', '一个给店铺用的评价二维码。顾客扫码、点选几个关于体验的答案，AI 就用他自己的回答写成草稿，让他发到 Google、小红书、Facebook 或大众点评。')),
    (Z('Do my customers need an app?', '顾客需要下载 App 吗？'), Z('No. Any phone camera scans the code and opens your page in the browser.', '不需要。用手机相机扫码，就会在浏览器打开你的页面。')),
    (Z('Which platforms and languages are supported?', '支持哪些平台和语言？'), Z('Reviews and posts on Google, Xiaohongshu, Facebook and Dianping, plus one-tap follow buttons for your Facebook page, Instagram, TikTok and Xiaohongshu. The customer page works in Simplified Chinese, Traditional Chinese, English and Bahasa Melayu, and your dashboard in English or 中文.', '支持 Google 评价、小红书、Facebook 和大众点评，还有一键关注你的 Facebook 专页、Instagram、TikTok 和小红书的按钮。顾客页面有简体中文、繁体中文、英文和马来文，商家后台有中文和英文。')),
    (Z('Does Scan Buddy post reviews automatically?', 'Scan Buddy 会自动发布评价吗？'), Z('No. Customers always post the review themselves, on their own account. The AI only writes from what the customer chose and typed, and never adds details they did not give. Reviews must be genuine, so we never write fake reviews.', '不会。评价一定由顾客用自己的账号发布。AI 只根据顾客选择和填写的内容来写，不会加入顾客没提到的细节。评价必须真实，我们绝不写假评价。')),
    (Z('What if a customer had a bad experience?', '如果顾客体验不好怎么办？'), Z('Every customer can post publicly, whatever they think. They can also choose to send you a private note instead, so you hear about problems quickly and can make things right. Scan Buddy does not filter or hide negative reviews.', '每位顾客不论体验好坏，都可以公开发布评价。他们也可以选择私下留言给你，让你更快知道问题并处理。Scan Buddy 不会过滤或隐藏负评。')),
    (Z('How is AI used?', 'AI 是怎么用的？'), Z('AI writes 5 questions for your industry when you set up, and turns each customer’s answers into a natural review draft in their language. If AI is ever unavailable, Scan Buddy uses a clearly labelled template instead.', '设定时，AI 按你的行业写好 5 道问题；顾客回答后，AI 把他的答案写成自然的评价草稿，用他选择的语言。AI 暂时无法使用时，会改用清楚标示的模板。')),
    (Z('Can I change my links after printing?', '印好之后可以改链接吗？'), Z('Yes. Update your links and questions any time and the same printed QR code keeps working.', '可以。平台链接和问题随时可以改，印好的同一个二维码继续可以用。')),
    (Z('How much is it, and can I cancel?', '多少钱？可以取消吗？'), Z('RM' + str(SB['m']) + ' a month, or RM' + SB['yf'] + ' a year (save RM' + str(SB['save']) + '). Cancel anytime from your subscription page; you keep access until the end of the period you paid for. Scan Buddy is also included in the TCM Membership.', '每月 RM' + str(SB['m']) + '，或每年 RM' + SB['yf'] + '（省 RM' + str(SB['save']) + '）。随时可以在订阅管理页取消，已付款的期间结束前仍可使用。TCM 会员也已包含 Scan Buddy。')),
]


def sb_page():
    return f'''{sb_hero()}

{sb_results()}

{sb_customer_flow()}

{sb_merchant_flow()}

{sb_staff()}

{sb_plans()}

{faq_section(SB_FAQ, 'tile-raise', esc(Z('Questions, answered.', '常见问题')))}

{cta(esc(Z('Start collecting real reviews this week.', '这个星期就开始收集真实评价。')), esc(Z('Questions first? WhatsApp us and we will show you a live demo.', '想先了解？WhatsApp 我们，给你看实际示范。')), Z('Ask us on WhatsApp', 'WhatsApp 我们'), Z("Hi, I'd like to know more about Scan Buddy.", '你好，我想了解 Scan Buddy。'))}'''

SB_APP_DESC = Z('A review and follower QR code for shops: customers tap a few answers, AI drafts a genuine review they post on Google, Xiaohongshu, Facebook or Dianping, and they can follow the shop on Facebook, Instagram, TikTok and Xiaohongshu.', '给店铺用的评价与粉丝二维码：顾客点选几个答案，AI 写成真实评价让他发到 Google、小红书、Facebook 或大众点评，还能关注店家的 Facebook、Instagram、TikTok 和小红书。')
