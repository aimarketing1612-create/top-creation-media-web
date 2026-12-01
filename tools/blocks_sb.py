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


def _shot(name, alt, cls='', eager=False):
    """A real product screenshot in the page's language (both are in the HTML; CSS shows one)."""
    load = 'eager' if eager else 'lazy'
    return ''.join(
        f'<img class="l-{L} {cls}" src="/assets/sb/sb-ui-{name}-{L}.webp" alt="{esc(alt)}" width="780" height="1560" loading="{load}" decoding="async">'
        for L in ('en', 'zh'))


def _phone(inner, cls=''):
    return f'<div class="sbx-phone {cls}"><span class="sbx-notch" aria-hidden="true"></span><div class="sbx-screen">{inner}</div></div>'


def _photo(name, alt, w=1600, h=1060, cls=''):
    return f'<img class="sbx-photo {cls}" src="/assets/sb/sb-photo-{name}.webp" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


PLATFORMS_ROW = [('google', 'Google'), ('xiaohongshu', Z('Xiaohongshu', '小红书')), ('facebook', 'Facebook'), ('dianping', Z('Dianping', '大众点评'))]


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
          <div class="eyebrow rise">{esc(Z('Scan Buddy · Review QR code', 'Scan Buddy · 评价二维码'))}</div>
          <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z('Turn walk-in customers into', '把进店的顾客，变成'))} <span class="accent">{esc(Z('real online reviews.', '真实的网上好评。'))}</span></h1>
          <p class="lede rise" style="animation-delay:.15s">{esc(Z('Customers scan one QR code, tap a few answers about their visit, and AI turns their own words into a review they can post on Google, Xiaohongshu, Facebook or Dianping. No app, no typing from scratch.', '顾客扫一个二维码，点选几个关于这次体验的答案，AI 就会用他自己的内容写成评价，让他发到 Google、小红书、Facebook 或大众点评。不用下载 App，也不用从零开始打字。'))}</p>
          <div class="sbx-plats rise" style="animation-delay:.22s" aria-label="{esc(Z('Supported platforms', '支持的平台'))}">{plats}</div>
          <div class="btn-row rise" style="animation-delay:.3s">
            <a class="btn btn-primary btn-lg" href="{PAY['sb_m']}" onclick="{CHECKOUT}" target="_blank" rel="noopener">{esc(Z('Start for RM' + str(SB['m']) + '/month', '每月 RM' + str(SB['m']) + ' 开始'))}</a>
            <a class="btn btn-ghost btn-lg" href="#how">{esc(Z('See how it works', '看看怎么运作'))}</a>
          </div>
          <ul class="sbx-chips rise" style="animation-delay:.38s">{chips}</ul>
        </div>
        <div class="sbx-hero-visual rise" style="animation-delay:.2s">
          {_photo('scan', Z('A customer scans a Scan Buddy QR stand on a café counter', '顾客在咖啡店柜台扫描 Scan Buddy 二维码立牌'), cls='sbx-hero-photo')}
          {_phone(_shot('platform', Z('Scan Buddy page where the customer picks Google, Facebook, Xiaohongshu or Dianping', '顾客在 Scan Buddy 页面选择 Google、Facebook、小红书或大众点评'), eager=True), 'sbx-hero-phone')}
          <div class="sbx-float" aria-hidden="true"><b>{esc(Z('Review draft ready', '评价草稿完成'))}</b><span>{esc(Z('From the customer’s own answers', '来自顾客自己的回答'))}</span></div>
        </div>
      </div>
    </section>'''


SB_BENEFITS = [
    ('star', Z('More reviews, every day', '每天都有更多评价'), Z('Happy customers rarely leave a review because writing one takes effort. Scan Buddy makes it a one-minute, tap-and-post job while they are still in your shop.', '满意的顾客很少主动写评价，因为太麻烦。Scan Buddy 让他们在店里就能一分钟点完、发出去。')),
    ('search', Z('Stronger on Google Maps', '在 Google 地图更有存在感'), Z('Fresh, detailed reviews help people choose you and support your local search presence. (No one can promise a ranking; real reviews are what Google rewards.)', '新鲜、具体的评价能帮顾客选择你，也有助你在本地搜索的表现。（没有人能保证排名，Google 看重的是真实评价。）')),
    ('users', Z('Reach Chinese-speaking customers', '接触华语顾客'), Z('Send customers to Xiaohongshu and Dianping, the platforms Chinese-speaking diners and tourists actually check before they visit.', '把顾客带到小红书和大众点评，这是华语食客和游客出门前真正会查的平台。')),
    ('sparkles', Z('In the customer’s own language', '用顾客自己的语言'), Z('The page works in Simplified Chinese, Traditional Chinese, English and Bahasa Melayu, and the review is written in the language they choose.', '页面支持简体中文、繁体中文、英文和马来文，评价也会用顾客选择的语言来写。')),
    ('zap', Z('Hear problems privately too', '也能私下听到问题'), Z('Customers can also send you a private note, so you hear about a cold dish or a long wait and can fix it. Every customer can still post publicly if they want.', '顾客也可以私下留言给你，像菜凉了、等太久，你都能知道并改进。顾客想公开评价也随时可以。')),
    ('target', Z('See what works', '数据一目了然'), Z('Your dashboard shows scans, review drafts, private feedback and how many customers went on to the platform.', '后台看得到扫码次数、评价草稿、私下反馈，以及有多少顾客前往平台发布。')),
]


def _ico(name):
    return icon(name) if name in ICON_PATHS else icon('sparkles')


def sb_benefits():
    cards = ''.join(f'<div class="card sbx-card" data-rv>{_ico(i)}<div class="card-t">{esc(t)}</div><p class="card-d">{esc(d)}</p></div>' for i, t, d in SB_BENEFITS)
    return f'''    <section class="tile tile-raise" id="why">
      <div class="wrap">
        {head(esc(Z('Why shops use Scan Buddy', '为什么店家都在用 Scan Buddy')), esc(Z('What it does', '它能做什么')), esc(Z('Most happy customers never leave a review. Not because they did not enjoy it, but because writing one takes time. Scan Buddy removes that friction.', '大部分满意的顾客从来不留评价，不是不喜欢，而是写评价太花时间。Scan Buddy 就是把这一步变简单。')))}
        <div class="grid g3 sbx-benefits">{cards}</div>
      </div>
    </section>'''


SB_CUSTOMER_STEPS = [
    ('photo', 'scan', Z('Scan the QR code', '扫描二维码'), Z('Any phone camera opens your shop’s page in the browser. Nothing to download.', '用手机相机一扫就打开你店铺的页面，什么都不用下载。'),
     Z('A customer scans the QR stand with her phone', '顾客用手机扫描二维码立牌'), ''),
    ('shot', 'platform', Z('Choose where to share', '选择要发到哪里'), Z('Google, Xiaohongshu, Facebook or Dianping, whichever platforms your shop uses.', 'Google、小红书、Facebook 或大众点评，你店铺有用的平台都可以。'),
     Z('Choosing a platform on the Scan Buddy page', '在 Scan Buddy 页面选择平台'), Z('选择平台的页面', '选择平台的页面')),
    ('shot', 'questions', Z('Tap a few answers', '点选几个答案'), Z('What they ordered, how it tasted, the occasion. Five quick questions, set up for your type of business. About a minute.', '点了什么、味道怎样、什么场合来的。5 道按你行业设计的问题，大约一分钟。'),
     Z('Customers answer by tapping options', '顾客点选答案'), ''),
    ('shot', 'draft', Z('Check the draft, then post', '确认草稿，然后发布'), Z('AI writes a vivid review from their answers only. They edit it if they like, tap “Copy & open”, and post it themselves.', 'AI 只根据顾客的回答写成生动的评价，顾客可以修改，再按“复制并前往”，自己发布。'),
     Z('The review draft and the Copy & open button', '评价草稿和“复制并前往”按钮'), ''),
]


def sb_customer_flow():
    items = []
    for i, (kind, name, t, d, alt, _) in enumerate(SB_CUSTOMER_STEPS, 1):
        if kind == 'photo':
            media = f'<div class="sbx-step-media sbx-step-photo">{_photo(name, alt)}</div>'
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
    (Z('Subscribe', '订阅'), Z('RM' + str(SB['m']) + ' a month, or RM' + str(SB['y']) + ' a year (save RM' + str(SB['save']) + '). Secure payment by Stripe.', '每月 RM' + str(SB['m']) + '，或每年 RM' + str(SB['y']) + '（省 RM' + str(SB['save']) + '），由 Stripe 安全付款。')),
    (Z('Get your invite code', '领取邀请码'), Z('Tap WhatsApp on the thank-you page. We send your personal sign-up link with the invite code filled in.', '在付款完成页按 WhatsApp，我们会发给你专属注册链接，邀请码已自动填好。')),
    (Z('Register your shop', '登记你的店'), Z('Create your account, add your shop details and upload your business registration. We check and approve it, usually within one working day.', '建立账户，填写店铺资料并上传营业执照，我们审核通过，一般一个工作日内完成。')),
    (Z('Add your links and questions', '填写平台链接与问题'), Z('Paste your Google, Xiaohongshu, Facebook or Dianping links. Pick your industry and AI writes 5 questions for you, in 4 languages. Edit anything you like.', '贴上你的 Google、小红书、Facebook 或大众点评链接，选择行业，AI 帮你写好 5 道问题（4 种语言），你可以随意修改。')),
    (Z('Print your QR poster', '印出二维码海报'), Z('Download the ready-made poster or QR code and place it on the counter, tables, menus or receipts.', '下载现成的海报或二维码，放在柜台、桌上、菜单或收据上。')),
    (Z('Train your staff', '教会你的员工'), Z('A short invitation at the right moment makes the biggest difference. Use the scripts below.', '在对的时机说一句邀请，效果最明显，可以用下面的话术。')),
    (Z('Watch the reviews come in', '看评价一则则进来'), Z('Follow scans, drafts and private feedback in your dashboard, in English or 中文.', '在后台查看扫码、草稿和私下反馈，支持中文或英文。')),
]


def sb_merchant_flow():
    li = ''.join(f'<li data-rv><span class="sbx-tl-n">{i}</span><div><b>{esc(t)}</b><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(SB_MERCHANT_STEPS, 1))
    return f'''    <section class="tile tile-raise" id="start">
      <div class="wrap">
        {head(esc(Z('Get started in 7 simple steps', '7 个简单步骤开始使用')), esc(Z('For shop owners', '给店主')), esc(Z('Most shops are ready to collect reviews within a day or two of signing up.', '大部分店家注册后一两天内，就可以开始收集评价。')))}
        <div class="sbx-start">
          <ol class="sbx-timeline">{li}</ol>
          <div class="sbx-start-visual" data-rv>
            {_phone(_shot('dash', Z('The Scan Buddy merchant dashboard with status, expiry and review counts', 'Scan Buddy 商家后台，显示状态、使用期限和评价数量')), 'sbx-phone-dash')}
            <div class="sbx-poster">
              <img class="l-en" src="/assets/sb/sb-poster-en.webp" alt="{esc(Z('Ready-made Scan Buddy QR poster', '现成的 Scan Buddy 二维码海报'))}" width="560" height="792" loading="lazy" decoding="async">
              <img class="l-zh" src="/assets/sb/sb-poster-zh.webp" alt="{esc(Z('Ready-made Scan Buddy QR poster', '现成的 Scan Buddy 二维码海报'))}" width="560" height="792" loading="lazy" decoding="async">
            </div>
          </div>
        </div>
        <div class="sbx-owner" data-rv>
          {_photo('owner', Z('A shop owner places a Scan Buddy QR stand on a table', '店主把 Scan Buddy 二维码立牌放在桌上'))}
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
        {head(esc(Z('Train your team in 5 minutes', '5 分钟教会你的团队')), esc(Z('Staff tips', '员工小贴士')), esc(Z('Shops that get the most reviews do one simple thing: a staff member invites the customer at the right moment.', '评价最多的店家都做了一件简单的事：员工在对的时机邀请顾客。')))}
        <div class="sbx-staff">
          <figure class="sbx-staff-photo" data-rv>{_photo('staff', Z('A barista points a smiling customer to the QR stand at checkout', '咖啡师在结账时向微笑的顾客介绍二维码立牌'))}</figure>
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
    (Z('Which platforms and languages are supported?', '支持哪些平台和语言？'), Z('Google reviews, Xiaohongshu, Facebook and Dianping. The customer page works in Simplified Chinese, Traditional Chinese, English and Bahasa Melayu, and your dashboard in English or 中文.', '支持 Google 评价、小红书、Facebook 和大众点评。顾客页面有简体中文、繁体中文、英文和马来文，商家后台有中文和英文。')),
    (Z('Does Scan Buddy post reviews automatically?', 'Scan Buddy 会自动发布评价吗？'), Z('No. Customers always post the review themselves, on their own account. The AI only writes from what the customer chose and typed, and never adds details they did not give. Reviews must be genuine, so we never write fake reviews.', '不会。评价一定由顾客用自己的账号发布。AI 只根据顾客选择和填写的内容来写，不会加入顾客没提到的细节。评价必须真实，我们绝不写假评价。')),
    (Z('What if a customer had a bad experience?', '如果顾客体验不好怎么办？'), Z('Every customer can post publicly, whatever they think. They can also choose to send you a private note instead, so you hear about problems quickly and can make things right. Scan Buddy does not filter or hide negative reviews.', '每位顾客不论体验好坏，都可以公开发布评价。他们也可以选择私下留言给你，让你更快知道问题并处理。Scan Buddy 不会过滤或隐藏负评。')),
    (Z('How is AI used?', 'AI 是怎么用的？'), Z('AI writes 5 questions for your industry when you set up, and turns each customer’s answers into a natural review draft in their language. If AI is ever unavailable, Scan Buddy uses a clearly labelled template instead.', '设定时，AI 按你的行业写好 5 道问题；顾客回答后，AI 把他的答案写成自然的评价草稿，用他选择的语言。AI 暂时无法使用时，会改用清楚标示的模板。')),
    (Z('Can I change my links after printing?', '印好之后可以改链接吗？'), Z('Yes. Update your links and questions any time and the same printed QR code keeps working.', '可以。平台链接和问题随时可以改，印好的同一个二维码继续可以用。')),
    (Z('How much is it, and can I cancel?', '多少钱？可以取消吗？'), Z('RM' + str(SB['m']) + ' a month, or RM' + str(SB['y']) + ' a year (save RM' + str(SB['save']) + '). Cancel anytime from your subscription page; you keep access until the end of the period you paid for. Scan Buddy is also included in the TCM Membership.', '每月 RM' + str(SB['m']) + '，或每年 RM' + str(SB['y']) + '（省 RM' + str(SB['save']) + '）。随时可以在订阅管理页取消，已付款的期间结束前仍可使用。TCM 会员也已包含 Scan Buddy。')),
]


def sb_page():
    return f'''{sb_hero()}

{sb_benefits()}

{sb_customer_flow()}

{sb_merchant_flow()}

{sb_staff()}

{sb_plans()}

{faq_section(SB_FAQ, 'tile-raise', esc(Z('Questions, answered.', '常见问题')))}

{cta(esc(Z('Start collecting real reviews this week.', '这个星期就开始收集真实评价。')), esc(Z('Questions first? WhatsApp us and we will show you a live demo.', '想先了解？WhatsApp 我们，给你看实际示范。')), Z('Ask us on WhatsApp', 'WhatsApp 我们'), Z("Hi, I'd like to know more about Scan Buddy.", '你好，我想了解 Scan Buddy。'))}'''

SB_APP_DESC = Z('A review QR code for shops: customers tap a few answers and AI drafts a genuine review from them to post on Google, Xiaohongshu, Facebook or Dianping.', '给店铺用的评价二维码：顾客点选几个答案，AI 根据他的回答写成真实评价，发到 Google、小红书、Facebook 或大众点评。')
