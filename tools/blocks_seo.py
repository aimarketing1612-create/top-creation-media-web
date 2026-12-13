# ---------------------------------------------------------------- SEO landing pages
# exec'd inside build_site.py after the Scan Buddy and Singapore blocks, so Z(), esc(), head(), hero(), cta(),
# faq_section(), faq_ld(), icon(), the price dicts (SB, ACAD) and PAY / CHECKOUT are available.
#   1. /tools/google-review-qr      a free Google review QR code generator that runs in the browser (deploy/qr-tool.js)
#   2. /scan-buddy/<industry>       five Scan Buddy pages by industry, Malaysia only (prices in RM)
# Every text is a Z(english, chinese) pair, so the /zh pages build themselves. Nothing here may state a price, feature
# or number that the Scan Buddy page does not state: prices come from SB, features from blocks_sb.py.
# Rules that also apply here: rewards are for visits, never for reviews; Singapore has no page here.

SB_PRICE_LINE = Z('RM' + str(SB['m']) + ' a month, or RM' + SB['yf'] + ' a year (save RM' + str(SB['save']) + ').',
                  '每月 RM' + str(SB['m']) + '，或每年 RM' + SB['yf'] + '（省 RM' + str(SB['save']) + '）。')
SB_PRICE_LOCK = Z('Launch price, locked for the first ' + str(SB['launch']) + ' shops for as long as the subscription stays active. Cancel anytime.',
                  '开业价，前 ' + str(SB['launch']) + ' 家店只要订阅不中断就一直锁定。随时可以取消。')
SB_RULE = Z('Rewards are for visits, never for reviews. Google does not allow incentives for reviews, so Scan Buddy keeps the two completely apart.',
            '奖励只给到店消费，从不用来换评价。Google 禁止以奖励换评价，所以 Scan Buddy 把两者完全分开。')


def gold_box(kicker, title, lines, buttons, cls=''):
    """An offer box with the gold outline (same look as the Scan Buddy offers). buttons: [(label, href, primary)]."""
    ps = ''.join(f'<p>{esc(x)}</p>' for x in lines)
    bs = ''.join(f'<a class="btn {"btn-primary" if pri else "btn-ghost"}" href="{h}">{esc(l)}</a>' for l, h, pri in buttons)
    return f'''<div class="goldbox {cls}" data-rv>
          <p class="goldbox-k">{esc(kicker)}</p>
          <h2 class="goldbox-h">{esc(title)}</h2>
          {ps}
          <div class="goldbox-go">{bs}</div>
        </div>'''


# =================================================================== FREE TOOL: Google review QR code generator
QR_SLUG = 'tools/google-review-qr'
QR_NAME = Z('Free Google Review QR Code Generator', '免费 Google 评价二维码生成器')
QR_TITLE = Z('Free Google Review QR Code Generator | Top Creation Media', '免费 Google 评价二维码生成器 | Top Creation Media')
QR_DESC = Z('Free Google review QR code generator: paste your Google review link or Place ID, add your shop name and download a print-ready PNG. No sign-up needed.',
            '免费 Google 评价二维码生成器：贴上 Google 评价链接或 Place ID，加上店名，下载可直接打印的 PNG。不用注册。')
QR_STEPS = [
    (Z('Open your Google Business Profile', '打开你的 Google 商家资料'),
     Z('Sign in to the Google account that manages your shop, then search for your shop name on Google.', '登入管理店铺的 Google 账号，然后在 Google 搜索你的店名。')),
    (Z('Choose "Ask for reviews"', '选择"索取评价"'),
     Z('It may also appear as "Get more reviews" under "Read reviews". Google renames this button from time to time.', '它也可能在"查看评价"里显示为"获取更多评价"。Google 会不时更改这个按钮的名称。')),
    (Z('Copy the link and paste it here', '复制链接，贴到这里'),
     Z('Paste the short review link into the box above. If you only have your Place ID, paste that instead and we build the review link for you.', '把评价短链接贴到上面的输入框。如果你只有 Place ID，直接贴 Place ID，我们会帮你组成评价链接。')),
    (Z('Test it, then print it', '先测试，再打印'),
     Z('Scan the QR code with an iPhone and an Android phone. Check that it opens the review box for your branch before you print.', '用 iPhone 和 Android 各扫一次，确认打开的是你这家分店的评价框，再拿去打印。')),
]
QR_FAQ = [
    (Z('Is this Google review QR code generator free?', '这个 Google 评价二维码生成器免费吗？'),
     Z('Yes. It is free, with no sign-up and no watermark. You only pay for printing.', '免费。不用注册，也没有水印，你只需要付印刷费。')),
    (Z('Does the QR code expire?', '二维码会过期吗？'),
     Z('No. It is a static QR code: your Google review link is inside the code itself and does not pass through our servers, so it keeps working for as long as Google keeps that link.', '不会。这是静态二维码：你的 Google 评价链接就在二维码里面，不经过我们的服务器，只要 Google 保留这个链接，二维码就一直能用。')),
    (Z('Is my link or shop name sent to you?', '我的链接或店名会传给你们吗？'),
     Z('No. The QR code and the image are made inside your own browser. Nothing you type in this tool is uploaded or stored by us.', '不会。二维码和图片都在你自己的浏览器里生成。你在这个工具里输入的内容不会上传，我们也不会保存。')),
    (Z('How do I find my Google review link?', '怎样找到我的 Google 评价链接？'),
     Z('In your Google Business Profile, choose "Ask for reviews" (sometimes shown as "Get more reviews") and copy the short link. You can also paste your Place ID and this tool builds the link.', '在 Google 商家资料选择"索取评价"（有时显示为"获取更多评价"），复制短链接。你也可以贴上 Place ID，这个工具会帮你组成链接。')),
    (Z('Can I offer a gift or discount to customers who scan and review?', '可以送礼物或折扣给扫码写评价的顾客吗？'),
     Z('No. Google\'s policy does not allow money, discounts, free items or any other incentive in exchange for reviews, and reviews that break the rule can be removed. Invite every customer in the same way and offer nothing in return.', '不可以。Google 的政策禁止用金钱、折扣、免费商品或任何奖励来换评价，违规的评价可能会被删除。请用同样方式邀请每一位顾客，不提供任何回报。')),
    (Z('What is the difference between this free QR code and Scan Buddy?', '这个免费二维码和 Scan Buddy 有什么不同？'),
     Z('This free QR code opens your Google review form, where the customer faces an empty box. Scan Buddy opens a page with 5 quick questions and an AI draft in the customer\'s own words, covers Google, Facebook, Dianping and Xiaohongshu, and adds follow buttons and a digital stamp card. Scan Buddy is RM' + str(SB['m']) + ' a month or RM' + SB['yf'] + ' a year.',
       '这个免费二维码会打开你的 Google 评价表格，顾客看到的是空白输入框。Scan Buddy 则打开一个页面，有 5 道简单问题和用顾客自己内容写的 AI 草稿，支持 Google、Facebook、大众点评和小红书，还有一键关注和电子集章卡。Scan Buddy 每月 RM' + str(SB['m']) + '，或每年 RM' + SB['yf'] + '。')),
]


def qr_body():
    L = dict(   # texts the script shows; data-l-* attributes are translated for the /zh page
        empty=Z('Paste your Google review link or Place ID first.', '请先贴上 Google 评价链接或 Place ID。'),
        bad=Z('That does not look like a Google link or a Place ID. Copy the review link from your Google Business Profile and try again.', '这看起来不是 Google 链接或 Place ID。请从 Google 商家资料复制评价链接，再试一次。'),
        maps=Z('This looks like a Google Maps link, not a review link. It will open your profile, and customers then tap "Write a review".', '这看起来是 Google 地图链接，不是评价链接。它会打开你的商家资料，顾客再点"写评价"。'),
        ok=Z('Your QR code is ready. Scan it with your phone to test it before you print.', '二维码做好了。打印前先用手机扫一次测试。'),
        cap=Z('Scan to leave us a Google review', '扫码为我们留下 Google 评价'),
        alt=Z('Your Google review QR code poster', '你的 Google 评价二维码海报'))
    attrs = ' '.join(f'data-l-{k}="{esc(v)}"' for k, v in L.items())
    steps = ''.join(f'<li class="col" data-rv><div class="col-n">{i}</div><h3 class="col-t">{esc(t)}</h3><p class="col-d">{esc(d)}</p></li>' for i, (t, d) in enumerate(QR_STEPS, 1))
    top = hero([(Z('Home', '首页'), '/'), (Z('AI Tools', 'AI 工具'), '/ai-tools'), (Z('Google review QR generator', 'Google 评价二维码生成器'), '')],
               esc(Z('Free Google Review', '免费 Google 评价')) + ' <span class="accent">' + esc(Z('QR Code Generator', '二维码生成器')) + '</span>',
               esc(Z('Paste your Google review link, add your shop name and download a print-ready QR code for your counter or tables. Free, no sign-up, and made in your own browser.',
                     '贴上你的 Google 评价链接，加上店名，下载可直接打印的二维码，放在柜台或桌上。免费、不用注册，全程在你自己的浏览器里完成。')),
               eyebrow=esc(Z('Free tool', '免费工具')))
    return f'''{top}

    <section class="tile tile-raise qrt-sec" id="generator">
      <div class="wrap qrt" id="qrt" {attrs}>
        <form class="qrt-form" id="qrt-form" novalidate data-rv>
          <h2 class="h3 qrt-h">{esc(Z('Make your QR code', '制作你的二维码'))}</h2>
          <label class="qrt-f" for="qrt-link"><span>{esc(Z('Google review link or Place ID', 'Google 评价链接或 Place ID'))}</span>
            <input id="qrt-link" name="link" type="text" inputmode="url" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" maxlength="600" placeholder="https://g.page/r/.../review" aria-describedby="qrt-hint qrt-msg" required></label>
          <p class="qrt-hint" id="qrt-hint">{esc(Z('From your Google Business Profile: "Ask for reviews". A Place ID also works.', '在 Google 商家资料选"索取评价"取得。也可以用 Place ID。'))}</p>
          <label class="qrt-f" for="qrt-name"><span>{esc(Z('Shop name (optional, printed above the QR code)', '店名（可不填，会印在二维码上方）'))}</span>
            <input id="qrt-name" name="name" type="text" autocomplete="organization" maxlength="40"></label>
          <button class="btn btn-primary btn-lg qrt-go" type="submit">{esc(Z('Make my QR code', '生成二维码'))}</button>
          <p class="qrt-msg" id="qrt-msg" role="status" aria-live="polite"></p>
          <noscript><p class="qrt-msg qrt-msg-bad">{esc(Z('This tool needs JavaScript. Please turn it on in your browser and reload the page.', '这个工具需要 JavaScript。请在浏览器开启后重新载入页面。'))}</p></noscript>
        </form>
        <div class="qrt-out" data-rv>
          <div class="qrt-paper" id="qrt-paper">
            <canvas id="qrt-canvas" width="1200" height="1500" role="img" aria-label="{esc(L['alt'])}" hidden></canvas>
            <p class="qrt-empty" id="qrt-empty">{icon('qr')}<span>{esc(Z('Your QR code poster appears here.', '你的二维码海报会显示在这里。'))}</span></p>
          </div>
          <a class="btn btn-primary qrt-dl" id="qrt-dl" href="#generator" download="google-review-qr.png" aria-disabled="true" hidden>{esc(Z('Download PNG', '下载 PNG'))}</a>
          <p class="qrt-note">{esc(Z('The poster says "Scan to leave us a Google review". Invite every customer the same way, and never offer a reward for a review.', '海报上写着"扫码为我们留下 Google 评价"。请用同样方式邀请每一位顾客，绝对不要用奖励换评价。'))}</p>
        </div>
      </div>
    </section>

    <section class="tile" id="how">
      <div class="wrap">
        {head(esc(Z('How to get your Google review link', '怎样取得 Google 评价链接')), esc(Z('4 steps', '4 个步骤')))}
        <ol class="grid qrt-steps">{steps}</ol>
        <p class="sbx-note sbx-rule qrt-pid">{esc(Z('A Place ID is the code Google gives every place on Google Maps. With it, the review link is https://search.google.com/local/writereview?placeid= followed by your Place ID.', 'Place ID 是 Google 给 Google 地图上每个地点的代码。有了它，评价链接就是 https://search.google.com/local/writereview?placeid= 加上你的 Place ID。'))}</p>
        <p class="sbx-note sbx-rule"><a class="post-offer-l qrt-guide" href="/insights/google-review-qr-code">{esc(Z('Read the guide: Google review QR code for shops', '阅读指南：店家的 Google 评价二维码'))} {ARROW}</a></p>
      </div>
    </section>

    <section class="tile tile-raise" id="scan-buddy">
      <div class="wrap">
        {gold_box(Z('Want more than a plain QR code?', '想要的不只是普通二维码？'),
                  Z('Scan Buddy: reviews, followers and a stamp card in one QR code', 'Scan Buddy：好评、粉丝和集章卡，一个二维码搞定'),
                  [Z('A plain QR code opens an empty review box. With Scan Buddy, customers tap answers to 5 quick questions and AI drafts a review in their own words, which they post themselves on Google, Xiaohongshu, Facebook or Dianping.', '普通二维码打开的是空白评价框。用 Scan Buddy，顾客点选 5 道简单问题的答案，AI 用他自己的话写好评价草稿，由他自己发到 Google、小红书、Facebook 或大众点评。'),
                   Z('The same scan lets them follow your Facebook, Instagram, TikTok and Xiaohongshu and join your digital stamp card, with no app to download.', '同一次扫码，顾客还能关注你的 Facebook、Instagram、TikTok 和小红书，并加入电子集章卡，不用下载 App。'),
                   SB_PRICE_LINE, SB_PRICE_LOCK],
                  [(Z('See the Scan Buddy review QR', '了解 Scan Buddy 好评二维码'), '/scan-buddy', True), (Z('See plans and prices', '查看配套与价格'), '/scan-buddy#plans', False)])}
      </div>
    </section>

{faq_section(QR_FAQ, 'tile-dark', Z('Questions, answered.', '常见问题'))}

{cta(esc(Z('Need help with your Google reviews?', '想让 Google 评价做得更好？')), esc(Z('WhatsApp us and we will show you a live demo of Scan Buddy.', 'WhatsApp 我们，给你看 Scan Buddy 的实际示范。')), Z('Ask us on WhatsApp', 'WhatsApp 我们'), Z("Hi, I used your Google review QR generator and I'd like to know more about Scan Buddy.", '你好，我用了你们的 Google 评价二维码生成器，想了解 Scan Buddy。'))}'''


qr_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebApplication', '@id': SITE + QR_SLUG + '#app', 'name': QR_NAME, 'url': SITE + QR_SLUG, 'description': QR_DESC,
     'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any', 'browserRequirements': 'Requires JavaScript',
     'isAccessibleForFree': True, 'inLanguage': ['en', 'zh-Hans'],
     'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'MYR'},
     'publisher': {'@id': ORG_ID}, 'provider': {'@id': ORG_ID}},
    PROVIDER,
    {'@type': 'HowTo', 'name': Z('How to make a Google review QR code', '怎样制作 Google 评价二维码'), 'totalTime': 'PT5M',
     'step': [{'@type': 'HowToStep', 'position': i, 'name': t, 'text': d, 'url': SITE + QR_SLUG + '#how'} for i, (t, d) in enumerate(QR_STEPS, 1)]},
    faq_ld(QR_FAQ)]}


# =================================================================== SCAN BUDDY BY INDUSTRY (Malaysia)
# One page per industry, each with its own placement advice, customer flow, stamp-card ideas and FAQ.
# The stamp-card ideas are examples for the owner to adapt; they only use features Scan Buddy has
# (up to 3 milestone rewards, birthday treat, return-visit voucher, shop campaigns, 4-digit stamp code, one stamp a day).
IND_START = Z('Start for RM' + str(SB['m']) + '/month', '每月只要 RM' + str(SB['m']) + '，马上开始')
IND_FAQ_PRICE = (
    Z('How much does Scan Buddy cost?', 'Scan Buddy 多少钱？'),
    Z('RM' + str(SB['m']) + ' a month, or RM' + SB['yf'] + ' a year (save RM' + str(SB['save']) + '). The first ' + str(SB['launch']) + ' shops keep this launch price for as long as the subscription stays active. Payment is by card through Stripe, and you can cancel anytime. The yearly plan also comes with 5 table QR stands designed for your industry.',
      '每月 RM' + str(SB['m']) + '，或每年 RM' + SB['yf'] + '（省 RM' + str(SB['save']) + '）。前 ' + str(SB['launch']) + ' 家店只要订阅不中断，就一直保持这个开业价。通过 Stripe 刷卡付款，随时可以取消。年付配套还送 5 个按你的行业设计的桌面二维码立牌。'))
IND_FAQ_GIFT = lambda q_en, q_zh: (
    Z(q_en, q_zh),
    Z('No. Google\'s policy does not allow money, discounts, free items or any other incentive in exchange for reviews, and reviews that break the rule can be removed. That is why Scan Buddy never ties rewards to reviews: stamps, birthday treats and vouchers are for visits, not for posting.',
      '不可以。Google 的政策禁止用金钱、折扣、免费商品或任何奖励来换评价，违规的评价可能会被删除。所以 Scan Buddy 从不把奖励和评价挂钩：盖章、生日礼和优惠券都是给到店消费的，不是给发评价的。'))

INDUSTRIES = [
    dict(
        slug='restaurant', img='food', icon='star',
        name=Z('Restaurants', '餐厅'), card=Z('Restaurants and cafés', '餐厅与咖啡店'),
        h1=(Z('Google Review QR Code', 'Google 好评二维码：'), Z('for Restaurants in Malaysia', '马来西亚餐厅与咖啡店')),
        title=Z('Google Review QR Code for Restaurants | Scan Buddy by TCM', '餐厅 Google 好评二维码 | Scan Buddy 好评二维码 · TCM'),
        desc=Z('Google review QR code for restaurants and cafés in Malaysia: a table stand diners scan while waiting for the bill. Reviews, followers, stamp card. RM99/month.',
               '马来西亚餐厅与咖啡店的 Google 好评二维码：桌上立牌，顾客等账单时一扫就能写评价、关注并加入集章卡。每月 RM99。'),
        lede=Z('Diners choose where to eat on Google Maps and Xiaohongshu. Scan Buddy puts one QR stand on every table, so a happy diner can post a real review in about a minute, follow your pages and join your stamp card before they leave.',
               '食客在 Google 地图和小红书上决定去哪里吃。Scan Buddy 让每张桌子都有一个二维码立牌，满意的顾客大约一分钟就能发一则真实评价、关注你的账号，并在离开前加入集章卡。'),
        where_h=Z('Where to put the QR stand in a restaurant', '餐厅的二维码立牌放哪里'),
        where=[
            ('layers', Z('On every table', '每一张桌子'), Z('A small stand beside the condiments is seen while diners wait for the food and again while they wait for the bill.', '放在调味料旁的小立牌，顾客等上菜时会看到，等账单时又会看到一次。')),
            ('coins', Z('At the cashier', '收银柜台'), Z('Customers stand still at the card terminal with their phone already in hand. It is the easiest place for staff to invite them.', '顾客在刷卡机前站着等，手机已经拿在手上，是店员开口邀请最自然的地方。')),
            ('gift', Z('On takeaway bags and receipts', '外带袋和收据'), Z('Print the same QR code on stickers or receipts. It never changes when you edit your links, so printed packaging stays valid.', '把同一个二维码印在贴纸或收据上。修改链接后二维码不会变，印好的包装照样能用。')),
            ('megaphone', Z('In the waiting area', '等位区'), Z('Guests who are queuing can follow your Instagram or Xiaohongshu and join your membership before they sit down. Ask for the review after the meal.', '排队的客人可以先关注你的 Instagram 或小红书、加入会员。评价则等用餐后再邀请。')),
        ],
        after_h=Z('What diners do after they scan', '顾客扫码后会做什么'),
        after=[
            (Z('Scan with the phone camera', '用手机相机扫码'), Z('The page opens in the browser in English, Simplified Chinese, Traditional Chinese or Bahasa Melayu. There is no app to download.', '页面直接在浏览器打开，有英文、简体中文、繁体中文和马来文，不用下载 App。')),
            (Z('Tap answers to 5 quick questions', '点选 5 道简单问题'), Z('When you set up, you pick your industry and AI writes the 5 questions for it. You can edit them, for example to ask about the dish, the service and the atmosphere.', '设置时选好行业，AI 就会写好 5 道问题。你可以修改，例如问菜色、服务和环境。')),
            (Z('Post the review themselves', '由顾客自己发布评价'), Z('AI drafts a review in the diner\'s own words. They can edit it, then post it on Google, Facebook or Dianping, or share a Xiaohongshu note with their food photos.', 'AI 用顾客自己的话写好草稿。他可以修改，再发到 Google、Facebook 或大众点评，或者配上美食照片发一篇小红书笔记。')),
            (Z('Follow and join the stamp card', '关注并加入集章卡'), Z('On the same page they follow your Facebook, Instagram, TikTok or Xiaohongshu in one tap and join your digital stamp card.', '在同一个页面一键关注你的 Facebook、Instagram、TikTok 或小红书，并加入电子集章卡。')),
        ],
        stamp_h=Z('Stamp-card ideas for restaurants and cafés', '餐厅与咖啡店的集章卡点子'),
        stamp=[
            (Z('Reward the lunch regulars', '奖励午餐常客'), Z('One stamp per visit, with up to 3 milestone rewards. For example, a free drink at 5 stamps and a free dessert at 10.', '每次到店盖 1 个章，最多可设 3 个里程碑奖励。例如集满 5 个章送饮料，10 个章送甜点。')),
            (Z('Fill the quiet hours', '带动冷门时段'), Z('Run a happy hour or weekday campaign for members, so the slow afternoon or the quiet Monday gets a reason to visit.', '为会员设欢乐时光或平日活动，让冷清的下午或星期一多一个来的理由。')),
            (Z('Bring the birthday table', '把生日聚餐带进来'), Z('A birthday treat for members often brings a whole table of friends along with the birthday guest.', '给会员的生日礼，常常会让寿星带一整桌朋友一起来。')),
        ],
        faq=[
            (Z('Where should a restaurant put a Google review QR code?', '餐厅的 Google 评价二维码应该放哪里？'),
             Z('On every table and at the cashier. Diners are most willing to review right after the meal, while they wait for the bill, with their phone already in hand. The Scan Buddy yearly plan comes with 5 table QR stands designed for your industry.', '每张桌子和收银柜台。顾客在刚吃完、等账单、手机拿在手上的时候最愿意写评价。Scan Buddy 年付配套送 5 个按你的行业设计的桌面二维码立牌。')),
            IND_FAQ_GIFT('Can a restaurant give a free drink for a Google review?', '餐厅可以用免费饮料换 Google 评价吗？'),
            (Z('Can diners post on Xiaohongshu as well as Google?', '顾客除了 Google，也可以发小红书吗？'),
             Z('Yes. Scan Buddy hands the photos, a title and the text to the Xiaohongshu app, and 100 photo templates help food photos look ready to share. Customers can also post on Facebook and Dianping.', '可以。Scan Buddy 会把照片、标题和内文直接带进小红书 App，100 款照片模板让美食照片一套就好看。顾客也可以发到 Facebook 和大众点评。')),
            (Z('What do my waiters need to do?', '我的服务员需要做什么？'),
             Z('Invite every table in the same way, and tell members your 4-digit stamp code when they pay. Each staff member can also have a personal QR code, and a leaderboard shows who invites the most customers.', '用同样方式邀请每一桌，并在结账时告诉会员 4 位数盖章码。每位员工也可以有自己的二维码，排行榜会显示谁邀请的顾客最多。')),
            IND_FAQ_PRICE,
        ]),
    dict(
        slug='salon', img='beauty', icon='sparkles',
        name=Z('Salons', '美容美发'), card=Z('Hair and beauty salons', '美发与美容院'),
        h1=(Z('Google Review QR Code', 'Google 好评二维码：'), Z('for Hair and Beauty Salons', '美发与美容院')),
        title=Z('Google Review QR Code for Salons | Scan Buddy by TCM', '美容院 Google 好评二维码 | Scan Buddy 好评二维码 · TCM'),
        desc=Z('Google review QR code for hair and beauty salons in Malaysia: clients scan at the mirror or reception, post a real review and join your stamp card. RM99/month.',
               '马来西亚美发与美容院的 Google 好评二维码：顾客在镜台或前台一扫，就能写真实评价并加入集章卡。每月 RM99。'),
        lede=Z('New clients read reviews before they trust anyone with their hair or skin. Scan Buddy lets a client who loves the result post a real review at the mirror, in about a minute, and join the stamp card that brings them back for the next appointment.',
               '新顾客把头发或皮肤交给一家店之前，都会先看评价。Scan Buddy 让满意成果的顾客在镜子前大约一分钟就发出真实评价，并加入集章卡，下次预约还会回来。'),
        where_h=Z('Where to put the QR stand in a salon', '美容院的二维码立牌放哪里'),
        where=[
            ('sparkles', Z('At each styling station', '每个镜台'), Z('The moment a client sees the finished look in the mirror is the best moment to invite a review.', '顾客在镜子里看到成果的那一刻，就是邀请评价的最佳时机。')),
            ('coins', Z('At the reception counter', '前台柜台'), Z('Clients pay and book the next visit here, so it is where they join the stamp card and collect a stamp.', '顾客在这里付款和预约下一次，所以也是加入集章卡和盖章的地方。')),
            ('users', Z('In the waiting corner', '等候区'), Z('While they wait, clients can follow your Instagram, TikTok or Xiaohongshu to see more of your work.', '等待的时候，顾客可以关注你的 Instagram、TikTok 或小红书，看更多作品。')),
            ('gift', Z('On aftercare cards', '护理须知卡'), Z('Print the QR code on the card that goes home with the client. Some people prefer to review a colour or treatment a few days later.', '把二维码印在顾客带回家的小卡上。有些人喜欢过几天，等染发或护理效果稳定后再写评价。')),
        ],
        after_h=Z('What clients do after they scan', '顾客扫码后会做什么'),
        after=[
            (Z('Scan at the mirror or the counter', '在镜台或柜台扫码'), Z('Any phone camera works, and the page opens in the browser in the client\'s language. No app to download.', '任何手机相机都能扫，页面在浏览器里用顾客选择的语言打开，不用下载 App。')),
            (Z('Tap answers to 5 quick questions', '点选 5 道简单问题'), Z('AI writes the questions for a salon when you set up, and you can edit them, for example to ask about the stylist, the result and the comfort of the visit.', '设置时 AI 会按美容美发行业写好问题，你可以修改，例如问设计师、成果和过程是否舒适。')),
            (Z('Post in their own words', '用自己的话发布'), Z('AI turns the answers into a draft that the client can edit. They post it themselves on Google or Facebook, or share a Xiaohongshu note with their own photos.', 'AI 把答案写成草稿，顾客可以修改，再自己发到 Google 或 Facebook，或者配上自己的照片发小红书笔记。')),
            (Z('Unhappy? Tell you privately', '不满意？可以私下告诉你'), Z('A client who is not satisfied can send you a private note, so you can fix it fast. Public reviews are never blocked.', '不满意的顾客可以私下留言给你，让你尽快处理。公开评价从不被阻挡。')),
        ],
        stamp_h=Z('Stamp-card ideas for salons', '美容院的集章卡点子'),
        stamp=[
            (Z('Bring first-timers back', '让新客再来一次'), Z('A return-visit voucher gives a first-time client a reason to book the next cut or treatment with you, not somewhere new.', '回访优惠券让第一次来的顾客有理由回来做下一次剪发或护理，而不是换一家新的店。')),
            (Z('Reward loyal clients', '奖励忠实顾客'), Z('Set up to 3 milestones. For example, a free hair treatment at 5 visits and a bigger thank-you at 10.', '最多可设 3 个里程碑。例如来满 5 次送一次护发，来满 10 次送更大的谢礼。')),
            (Z('Festive and birthday treats', '节日与生日礼'), Z('Run a festival campaign before Chinese New Year or Hari Raya, and add a birthday treat so members think of you in their birthday month.', '在农历新年或开斋节前做节日活动，再加上生日礼，让会员在生日月想到你。')),
        ],
        faq=[
            (Z('How does a salon get more Google reviews?', '美容院怎样获得更多 Google 评价？'),
             Z('Invite every client at the mirror, right after the result, and make it take less than a minute. A QR stand at each station and a ready draft in the client\'s own words remove the effort that stops most happy clients from reviewing.', '在镜子前、成果刚出来时邀请每一位顾客，并让整个过程不到一分钟。每个镜台放一个二维码立牌，加上用顾客自己内容写好的草稿，就能消除大部分满意顾客不写评价的那份麻烦。')),
            (Z('Can I ask only my happy clients for a review?', '可以只请满意的顾客写评价吗？'),
             Z('No. Google does not allow businesses to invite only the customers they expect to be happy. Ask every client in the same way. Scan Buddy does not filter or hide negative reviews, and it gives unhappy clients a private way to tell you.', '不可以。Google 不允许商家只挑预期会满意的顾客来邀请。请用同样方式邀请每一位顾客。Scan Buddy 不会过滤或隐藏负评，同时让不满意的顾客可以私下告诉你。')),
            IND_FAQ_GIFT('Can a salon give a discount for a Google review?', '美容院可以用折扣换 Google 评价吗？'),
            (Z('Does it help a salon on Xiaohongshu?', '对美容院做小红书有帮助吗？'),
             Z('Yes. Scan Buddy hands the client\'s photos, a title and the text to the Xiaohongshu app, so they only check the note and post it. 100 photo templates help their photos look ready to share.', '有。Scan Buddy 会把顾客的照片、标题和内文直接带进小红书 App，顾客只要确认笔记就能发布。100 款照片模板让照片一套就好看。')),
            IND_FAQ_PRICE,
        ]),
    dict(
        slug='car-wash', img='auto', icon='zap',
        name=Z('Car wash', '洗车与汽车服务'), card=Z('Car wash and auto service', '洗车与汽车服务'),
        h1=(Z('Google Review QR Code', 'Google 好评二维码：'), Z('for Car Wash and Auto Service', '洗车店与汽车服务')),
        title=Z('Google Review QR Code for Car Wash | Scan Buddy by TCM', '洗车店 Google 好评二维码 | Scan Buddy 好评二维码 · TCM'),
        desc=Z('Google review QR code for car wash, detailing and workshops in Malaysia: customers scan while they wait, review and collect a digital wash stamp. RM99/month.',
               '马来西亚洗车、美容与维修店的 Google 好评二维码：顾客等车时一扫，写评价并集电子洗车章。每月 RM99。'),
        lede=Z('Drivers search Google Maps for a car wash or workshop nearby, and reviews are what they compare. Your customers already wait with a phone in hand, so Scan Buddy turns that wait into a real review and a digital wash card.',
               '车主会在 Google 地图搜索附近的洗车店或维修店，比的就是评价。你的顾客本来就拿着手机在等，Scan Buddy 把这段等待变成一则真实评价和一张电子洗车卡。'),
        where_h=Z('Where to put the QR stand at a car wash or workshop', '洗车店或维修店的二维码立牌放哪里'),
        where=[
            ('users', Z('In the waiting area', '顾客休息区'), Z('Customers sit here with their phone while the car is washed or serviced. A stand on the table is read many times.', '洗车或维修时，顾客拿着手机坐在这里。桌上的立牌会被看很多次。')),
            ('coins', Z('At the service counter', '服务柜台'), Z('Payment and key handover happen here, so staff can invite the review and give the stamp code in one sentence.', '付款和交车钥匙都在这里，店员一句话就能邀请评价并告诉盖章码。')),
            ('target', Z('With each service advisor', '每位服务顾问'), Z('Give each advisor a personal QR code. The leaderboard shows who invites the most customers.', '给每位顾问一个专属二维码，排行榜会显示谁邀请的顾客最多。')),
            ('gift', Z('On the invoice or service sticker', '发票或保养贴纸'), Z('Print the same QR code on the invoice or the next-service sticker, for customers who prefer to review after driving home.', '把同一个二维码印在发票或下次保养贴纸上，方便喜欢开回家后再写评价的顾客。')),
        ],
        after_h=Z('What drivers do after they scan', '车主扫码后会做什么'),
        after=[
            (Z('Scan while they wait', '等车时扫码'), Z('The page opens in the phone browser, in English, Chinese or Bahasa Melayu. No app to download.', '页面在手机浏览器打开，有英文、中文和马来文，不用下载 App。')),
            (Z('Tap answers to 5 quick questions', '点选 5 道简单问题'), Z('AI writes the questions for your industry and you can edit them, for example to ask about the result, the waiting time and the staff.', 'AI 会按你的行业写好问题，你可以修改，例如问效果、等待时间和服务态度。')),
            (Z('Post the review on Google', '把评价发到 Google'), Z('AI drafts the review in the customer\'s own words. Scan Buddy copies the text and opens Google, and the customer posts it on your profile themselves.', 'AI 用顾客自己的话写好草稿。Scan Buddy 会复制文字并打开 Google，由顾客自己发到你的商家资料。')),
            (Z('Collect a stamp for the visit', '为这次到店盖章'), Z('They join your stamp card on the same page and add a stamp with the 4-digit code your staff tell them at the counter.', '在同一个页面加入集章卡，输入店员在柜台告诉他的 4 位数盖章码就能盖章。')),
        ],
        stamp_h=Z('Stamp-card ideas for car wash and auto service', '洗车与汽车服务的集章卡点子'),
        stamp=[
            (Z('A digital wash card', '电子洗车卡'), Z('Replace the paper card that gets lost in the glovebox. For example, a free wash after 8 stamps. Each member gets at most one stamp a day.', '取代容易丢在手套箱里的纸卡。例如集满 8 个章免费洗一次。每位会员一天最多 1 个章。')),
            (Z('Move traffic to weekdays', '把车流带到平日'), Z('Run a weekday campaign for members, so fewer cars queue on Saturday and more come on a quiet Tuesday.', '为会员设平日活动，让星期六少排一点队，冷清的星期二多来一些车。')),
            (Z('Bring them back for the next service', '带回来做下一次保养'), Z('A return-visit voucher reminds a first-time customer to come back for the next wash, polish or service.', '回访优惠券提醒第一次来的顾客回来做下一次洗车、打蜡或保养。')),
        ],
        faq=[
            (Z('Where should a car wash put a Google review QR code?', '洗车店的 Google 评价二维码应该放哪里？'),
             Z('In the waiting area and at the service counter. Customers wait with their phone in hand, and the counter is where they pay and collect the key, so staff can invite them in one sentence.', '顾客休息区和服务柜台。顾客拿着手机在等，柜台又是付款和取车钥匙的地方，店员一句话就能邀请。')),
            (Z('Can customers collect stamps without visiting?', '顾客不来店也能盖章吗？'),
             Z('No. With the stamp code, a stamp is only added when the customer types the 4-digit code your staff tell them at the counter. Each member gets at most one stamp a day, and you see an alert if a member collects stamps 3 days in a row.', '不能。使用盖章码时，顾客要输入店员在柜台告诉他的 4 位数盖章码才会盖章。每位会员一天最多 1 个章，如果有会员连续 3 天盖章，后台会提醒你。')),
            IND_FAQ_GIFT('Can I give a free wash for a Google review?', '可以用免费洗车换 Google 评价吗？'),
            (Z('Will more reviews put my car wash at the top of Google Maps?', '评价多了，我的洗车店就会排在 Google 地图最前面吗？'),
             Z('No one can guarantee a ranking. Review count, rating, recency and the words customers use are among the signals Google uses for local results, so a steady flow of genuine reviews helps you show up more often.', '没有人能保证排名。评价数量、评分、新鲜度和顾客用的关键词，都是 Google 决定本地搜索结果的因素之一，所以持续有真实评价会让你更常出现。')),
            IND_FAQ_PRICE,
        ]),
    dict(
        slug='spa', img='spa', icon='sparkles',
        name=Z('Spa and massage', '水疗与按摩'), card=Z('Spa and massage', '水疗与按摩'),
        h1=(Z('Google Review QR Code', 'Google 好评二维码：'), Z('for Spas and Massage Shops', '水疗与按摩店')),
        title=Z('Google Review QR Code for Spas | Scan Buddy by TCM', '水疗按摩店 Google 好评二维码 | Scan Buddy 好评二维码 · TCM'),
        desc=Z('Google review QR code for spas and massage shops in Malaysia: guests scan at reception after the session, review in 4 languages, join a stamp card. RM99/month.',
               '马来西亚水疗与按摩店的 Google 好评二维码：顾客疗程后在前台一扫，用 4 种语言写评价并加入集章卡。每月 RM99。'),
        lede=Z('A spa sells trust and calm, and both locals and tourists check reviews before they book. Scan Buddy invites the review at reception, after the session, in the guest\'s own language, and never interrupts the treatment itself.',
               '水疗按摩卖的是信任和放松，本地人和游客预约前都会先看评价。Scan Buddy 在疗程结束后、在前台用顾客自己的语言邀请评价，绝不打扰疗程本身。'),
        where_h=Z('Where to put the QR stand in a spa', '水疗按摩店的二维码立牌放哪里'),
        where=[
            ('coins', Z('At the reception desk', '前台'), Z('Guests pay here after the session, relaxed and unhurried. It is the natural place to invite a review and add a stamp.', '顾客疗程后在这里付款，放松又不赶时间，是邀请评价和盖章最自然的地方。')),
            ('layers', Z('In the tea or rest area', '茶水休息区'), Z('A stand beside the tea is read while guests rest after their massage, with their phone back in hand.', '顾客按摩后休息、重新拿起手机时，会看到茶水旁的立牌。')),
            ('megaphone', Z('Not in the treatment room', '不放在疗程房'), Z('Keep the room quiet and phone-free. Ask after the experience, not during it.', '疗程房保持安静、不用手机。体验结束后再邀请，而不是过程中。')),
            ('gift', Z('On the receipt or card', '收据或名片'), Z('Print the same QR code on the receipt or your name card for guests who want to review later from the hotel or home.', '把同一个二维码印在收据或名片上，方便想回到酒店或家里再写评价的顾客。')),
        ],
        after_h=Z('What guests do after they scan', '顾客扫码后会做什么'),
        after=[
            (Z('Scan and choose a language', '扫码并选择语言'), Z('The customer page works in English, Simplified Chinese, Traditional Chinese and Bahasa Melayu, which suits both local guests and visitors.', '顾客页面有英文、简体中文、繁体中文和马来文，本地顾客和游客都适用。')),
            (Z('Tap answers to 5 quick questions', '点选 5 道简单问题'), Z('AI writes the questions for your industry and you can edit them, for example to ask about the therapist, the pressure and the cleanliness.', 'AI 会按你的行业写好问题，你可以修改，例如问技师、力度和卫生。')),
            (Z('Post where they like to share', '发到他习惯分享的平台'), Z('AI drafts the review in their own words and language. They post it themselves on Google, Facebook, Dianping or Xiaohongshu.', 'AI 用顾客自己的话和语言写好草稿，由他自己发到 Google、Facebook、大众点评或小红书。')),
            (Z('Or send a private note', '或者私下留言'), Z('A guest who was not comfortable can tell you privately, so you can make it right. Public reviews are never blocked.', '觉得不够满意的顾客可以私下告诉你，让你及时处理。公开评价从不被阻挡。')),
        ],
        stamp_h=Z('Stamp-card ideas for spas and massage shops', '水疗与按摩店的集章卡点子'),
        stamp=[
            (Z('Reward regular sessions', '奖励定期来的顾客'), Z('Set up to 3 milestones on one card. For example, a 15-minute extension at 5 visits and a bigger reward at 10.', '一张卡最多设 3 个里程碑。例如来满 5 次加钟 15 分钟，来满 10 次送更大的奖励。')),
            (Z('Fill weekday afternoons', '带动平日下午'), Z('Use a happy hour or weekday campaign so your therapists are busy in the quiet hours too.', '用欢乐时光或平日活动，让技师在冷门时段也有顾客。')),
            (Z('A birthday treat', '生日礼'), Z('A birthday treat for members gives them a reason to book a session in their birthday month.', '给会员的生日礼，让他们在生日月有理由预约一次疗程。')),
        ],
        faq=[
            (Z('When should a spa ask for a Google review?', '水疗按摩店应该什么时候邀请 Google 评价？'),
             Z('After the session, at reception or in the rest area, when the guest is relaxed and has their phone again. Do not ask in the treatment room.', '疗程结束后，在前台或休息区，顾客放松下来、重新拿起手机的时候。不要在疗程房里邀请。')),
            (Z('Do guests have to give their name?', '顾客需要填名字吗？'),
             Z('No. Customers do not give their name to Scan Buddy to write a post. Each shop only sees its own members and private notes, and we do not sell personal data.', '不需要。顾客用 Scan Buddy 写贴文不用填名字。每家店只看得到自己的会员和私下意见，我们也不会出售个人资料。')),
            (Z('Can tourists review in Chinese?', '游客可以用中文写评价吗？'),
             Z('Yes. The customer page works in English, Simplified Chinese, Traditional Chinese and Bahasa Melayu, and AI writes the draft in the language the customer chooses. Chinese-speaking guests can also post on Dianping and Xiaohongshu.', '可以。顾客页面有英文、简体中文、繁体中文和马来文，AI 会用顾客选择的语言写草稿。华语顾客也可以发到大众点评和小红书。')),
            IND_FAQ_GIFT('Can a spa give a voucher for a Google review?', '水疗按摩店可以用优惠券换 Google 评价吗？'),
            IND_FAQ_PRICE,
        ]),
    dict(
        slug='retail', img='retail', icon='layers',
        name=Z('Retail shops', '零售店'), card=Z('Retail shops', '零售店'),
        h1=(Z('Google Review QR Code', 'Google 好评二维码：'), Z('for Retail Shops in Malaysia', '马来西亚零售店')),
        title=Z('Google Review QR Code for Retail Shops | Scan Buddy by TCM', '零售店 Google 好评二维码 | Scan Buddy 好评二维码 · TCM'),
        desc=Z('Google review QR code for retail shops in Malaysia: shoppers scan at the cashier or on the bag, review your shop and join a digital stamp card. RM99/month.',
               '马来西亚零售店的 Google 好评二维码：顾客在收银台或购物袋上一扫，为你的店写评价并加入电子集章卡。每月 RM99。'),
        lede=Z('Shoppers compare shops on Google before they make the trip. Scan Buddy puts one QR code at your cashier and on your bags, so buyers can review your shop, follow your pages for new arrivals and come back with a stamp card.',
               '顾客出门前会先在 Google 比较店家。Scan Buddy 把一个二维码放在收银台和购物袋上，买过的顾客可以为你的店写评价、关注账号看新品，并带着集章卡再回来。'),
        where_h=Z('Where to put the QR code in a retail shop', '零售店的二维码放哪里'),
        where=[
            ('coins', Z('At the cashier', '收银台'), Z('The purchase is done and the phone is out to pay. A stand beside the card terminal is the best spot in the shop.', '买完东西，手机也拿出来付款了。刷卡机旁的立牌是全店最好的位置。')),
            ('gift', Z('On bags, receipts and thank-you cards', '购物袋、收据和感谢卡'), Z('These go home with the customer. The QR code never changes when you edit your links, so printed packaging stays valid.', '这些会跟着顾客回家。修改链接后二维码不会变，印好的包装照样能用。')),
            ('megaphone', Z('At the door or window', '门口或橱窗'), Z('Print one of the 30 designer QR posters so passers-by can follow your Instagram, TikTok or Xiaohongshu for new arrivals.', '从 30 款设计师二维码海报里选一张打印，让路过的人关注你的 Instagram、TikTok 或小红书看新品。')),
            ('layers', Z('In parcels for online orders', '网购包裹里'), Z('Customers who bought from your Shopee store can be invited to leave a Shopee review from the same page.', '在你 Shopee 店买过的顾客，可以从同一个页面被邀请留 Shopee 评价。')),
        ],
        after_h=Z('What shoppers do after they scan', '顾客扫码后会做什么'),
        after=[
            (Z('Scan at the cashier or at home', '在收银台或回家后扫码'), Z('The page opens in the phone browser, with no app to download.', '页面在手机浏览器打开，不用下载 App。')),
            (Z('Tap answers to 5 quick questions', '点选 5 道简单问题'), Z('AI writes the questions for a retail shop and you can edit them, for example to ask about the product range, the staff and the price.', 'AI 会按零售行业写好问题，你可以修改，例如问商品种类、店员和价格。')),
            (Z('Post a review of your shop', '为你的店发评价'), Z('AI drafts the review in the customer\'s own words. They post it themselves on Google or Facebook, or share it on Xiaohongshu, Lemon8 or Threads.', 'AI 用顾客自己的话写好草稿，由他自己发到 Google 或 Facebook，或者分享到小红书、Lemon8 或 Threads。')),
            (Z('Follow you for new arrivals', '关注你，看新品'), Z('One tap follows your Facebook, Instagram, TikTok or Xiaohongshu, and the same page signs them up for your stamp card.', '一键关注你的 Facebook、Instagram、TikTok 或小红书，同一个页面还能加入集章卡。')),
        ],
        stamp_h=Z('Stamp-card ideas for retail shops', '零售店的集章卡点子'),
        stamp=[
            (Z('One stamp for every visit', '每次到店一个章'), Z('A stamp is given per visit, at most one a day. For example, a small gift at 3 stamps and a member reward at 8.', '每次到店盖 1 个章，一天最多 1 个。例如集满 3 个章送小礼物，8 个章送会员奖励。')),
            (Z('Festive sale campaigns', '节庆促销活动'), Z('Run a festival or limited-time campaign for members before Chinese New Year, Hari Raya, Deepavali or the year-end sale.', '在农历新年、开斋节、屠妖节或年终促销前，为会员做节日或限时活动。')),
            (Z('A reason to come back', '一个回来的理由'), Z('A return-visit voucher brings a first-time buyer back to the shop, and a birthday treat brings members in during their birthday month.', '回访优惠券让第一次买的顾客再回到店里，生日礼则让会员在生日月上门。')),
        ],
        faq=[
            (Z('Where should a retail shop put a Google review QR code?', '零售店的 Google 评价二维码应该放哪里？'),
             Z('At the cashier, and on bags, receipts or thank-you cards. Customers review most easily right after buying, or at home when they are enjoying the product.', '收银台，以及购物袋、收据或感谢卡上。顾客在刚买完，或回家后用着产品觉得满意时，最容易写评价。')),
            (Z('Can I print the QR code on my packaging?', '可以把二维码印在包装上吗？'),
             Z('Yes. The Scan Buddy QR code never changes when you edit your links, so you can print it on bags, stickers and boxes without reprinting later.', '可以。Scan Buddy 的二维码在你修改链接后也不会变，所以可以放心印在购物袋、贴纸和盒子上，以后不用重印。')),
            (Z('Does Scan Buddy work for my Shopee store too?', 'Scan Buddy 也适用于我的 Shopee 店吗？'),
             Z('Yes, for customers who bought from your Shopee store. Scan Buddy copies the text and opens Shopee, because Shopee does not allow pre-filled text.', '适用，对象是在你 Shopee 店买过的顾客。Scan Buddy 会复制文字并打开 Shopee，因为 Shopee 不允许预先填入文字。')),
            IND_FAQ_GIFT('Can I give a free gift for a Google review?', '可以用赠品换 Google 评价吗？'),
            IND_FAQ_PRICE,
        ]),
]
for _d in INDUSTRIES:   # the meta description quotes the monthly price: stop the build if it drifts
    assert 'RM' + str(SB['m']) + '/month' in _d['desc'], _d['slug']
    Z('/ ' + _d['name'], '/ ' + _PAIRS[_d['name']])                               # breadcrumb tail
    Z(_d['title'].split(' | ')[0], _PAIRS[_d['title']].split(' | ')[0])           # WebPage name in JSON-LD
Z('/ Google review QR generator', '/ Google 评价二维码生成器')
Z('Free QR generator', '免费二维码生成器')
IND_BY_IMG = {k: alt for k, _, alt in SB_STANDS}


def ind_links(skip=None):
    """Picture cards to the industry pages (the "By industry" row on /scan-buddy and under each industry page)."""
    return ''.join(f'''<a class="indc" href="/scan-buddy/{d['slug']}" data-rv>
            <img src="/assets/sb/sb-stand-{d['img']}.webp" alt="{esc(IND_BY_IMG[d['img']])}" width="640" height="802" loading="lazy" decoding="async">
            <span class="indc-b"><span class="indc-t">{esc(d['card'])}</span>
            <span class="indc-go">{esc(Z('Google review QR code', 'Google 好评二维码'))} {ARROW}</span></span>
          </a>''' for d in INDUSTRIES if d['slug'] != skip)


def sb_industries():
    """/scan-buddy: the "By industry" section (Malaysia only; the pages quote RM prices)."""
    return f'''    <section class="tile" id="industries">
      <div class="wrap">
        {head(esc(Z('Scan Buddy for your industry', '你的行业怎样用 Scan Buddy')), esc(Z('By industry', '按行业')), esc(Z('Where to put the stand, what customers do after they scan, and stamp-card ideas for each kind of shop.', '立牌放哪里、顾客扫码后做什么，以及每种店适合的集章卡点子。')))}
        <div class="indc-grid">{ind_links()}</div>
        <p class="sbx-note sbx-rule"><a class="post-offer-l" href="/{QR_SLUG}">{esc(Z('Only need a plain QR code? Use our free Google review QR code generator', '只需要普通二维码？试试我们的免费 Google 评价二维码生成器'))} {ARROW}</a></p>
      </div>
    </section>'''


def ind_body(d):
    cards = ''.join(f'<div class="card" data-rv>{icon(ic)}<h3 class="card-t">{esc(t)}</h3><p class="card-d">{esc(x)}</p></div>' for ic, t, x in d['where'])
    steps = ''.join(f'<li class="col" data-rv><div class="col-n">{i}</div><h3 class="col-t">{esc(t)}</h3><p class="col-d">{esc(x)}</p></li>' for i, (t, x) in enumerate(d['after'], 1))
    ideas = ''.join(f'<div class="col" data-rv><h3 class="col-t">{esc(t)}</h3><p class="col-d">{esc(x)}</p></div>' for t, x in d['stamp'])
    return f'''    <section class="hero ind-hero">
      <div class="hero-grid">
        <div>
          <div class="crumbs rise" style="margin-bottom:14px"><a href="/">{esc(Z('Home', '首页'))}</a> / <a href="/scan-buddy">Scan Buddy</a> / {esc(d['name'])}</div>
          <div class="eyebrow rise">{esc(Z('Scan Buddy Review QR', 'Scan Buddy 好评二维码'))}</div>
          <h1 class="h1 rise ind-h1" style="animation-delay:.05s">{esc(d['h1'][0])} <span class="accent">{esc(d['h1'][1])}</span></h1>
          <p class="lede rise" style="animation-delay:.15s">{esc(d['lede'])}</p>
          <div class="btn-row rise" style="animation-delay:.3s">
            <a class="btn btn-primary btn-lg" href="{PAY['sb_m']}" onclick="{CHECKOUT}" target="_blank" rel="noopener">{esc(IND_START)}</a>
            <a class="btn btn-ghost btn-lg" href="/scan-buddy#how">{esc(Z('See how Scan Buddy works', '看看 Scan Buddy 怎么运作'))}</a>
          </div>
          <p class="sbx-launch ind-launch rise" style="animation-delay:.34s"><b>{esc(Z('Launch price', '开业价'))}</b>{esc(Z('First ' + str(SB['launch']) + ' shops lock in RM' + str(SB['m']) + '/month', '前 ' + str(SB['launch']) + ' 家店锁定每月 RM' + str(SB['m'])))}</p>
        </div>
        <figure class="ind-shot rise" style="animation-delay:.2s">
          <img src="/assets/sb/sb-stand-{d['img']}.webp" alt="{esc(IND_BY_IMG[d['img']])}" width="640" height="802" fetchpriority="high">
          <figcaption>{esc(Z("Sample stand. Yours carries your shop's own QR code.", '立牌样品。实际立牌会印上你店铺专属的二维码。'))}</figcaption>
        </figure>
      </div>
    </section>

    <section class="tile tile-raise" id="where">
      <div class="wrap">
        {head(esc(d['where_h']), esc(Z('Placement', '摆放位置')))}
        <div class="grid">{cards}</div>
      </div>
    </section>

    <section class="tile" id="after">
      <div class="wrap">
        {head(esc(d['after_h']), esc(Z('About 1 minute', '大约 1 分钟')))}
        <ol class="grid qrt-steps">{steps}</ol>
      </div>
    </section>

    <section class="tile tile-raise" id="stamps">
      <div class="wrap">
        {head(esc(d['stamp_h']), esc(Z('Repeat customers', '回头客')), esc(Z('Examples to adapt for your shop. You choose the rewards in the merchant dashboard.', '以下是可以按你的店调整的例子，奖励内容由你在商家后台自己设定。')))}
        <div class="cols">{ideas}</div>
        <p class="sbx-note sbx-rule">{esc(SB_RULE)}</p>
      </div>
    </section>

    <section class="tile" id="price">
      <div class="wrap">
        {gold_box(Z('Launch price', '开业价'), Z('One QR code for reviews, followers and members', '一个二维码，带来好评、粉丝和会员'),
                  [SB_PRICE_LINE, SB_PRICE_LOCK, Z('Yearly plan: 5 table QR stands, free, designed for your industry.', '年付配套：免费送 5 个按你的行业设计的桌面二维码立牌。')],
                  [(Z('See Scan Buddy plans', '查看 Scan Buddy 配套'), '/scan-buddy#plans', True), (Z('See all the features', '查看全部功能'), '/scan-buddy#features', False)])}
      </div>
    </section>

{faq_section(d['faq'], 'tile-raise', Z('Questions, answered.', '常见问题'))}

    <section class="tile" id="industries">
      <div class="wrap">
        {head(esc(Z('Scan Buddy for other industries', '其他行业怎样用 Scan Buddy')), esc(Z('By industry', '按行业')))}
        <div class="indc-grid">{ind_links(d['slug'])}</div>
      </div>
    </section>

{cta(esc(Z('Start collecting real reviews this week.', '这个星期就开始收集真实评价。')), esc(Z('Questions first? WhatsApp us and we will show you a live demo.', '想先了解？WhatsApp 我们，给你看实际示范。')), Z('Ask us on WhatsApp', 'WhatsApp 我们'), Z("Hi, I'd like to know more about Scan Buddy.", '你好，我想了解 Scan Buddy。'))}'''


def ind_ld(d):
    url = SITE + 'scan-buddy/' + d['slug']
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': d['title'].split(' | ')[0], 'description': d['desc'],
         'isPartOf': {'@id': SITE + '#website'}, 'about': {'@id': SITE + 'scan-buddy#app'},
         'primaryImageOfPage': SITE + f"assets/sb/sb-stand-{d['img']}.webp"},
        {'@type': 'SoftwareApplication', '@id': SITE + 'scan-buddy#app', 'name': 'Scan Buddy', 'url': SITE + 'scan-buddy',
         'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', **SB_BRAND_LD, 'offers': sb_offers_ld()},
        PROVIDER,
        faq_ld(d['faq'])]}


SEO_PAGES = [(QR_SLUG + '.html', QR_SLUG, QR_TITLE, QR_DESC, 'scan', qr_ld, qr_body(), ('/assets/vendor/qrcode-generator.js', '/qr-tool.js'))] + [
    (f"scan-buddy/{d['slug']}.html", 'scan-buddy/' + d['slug'], d['title'], d['desc'], 'scan', ind_ld(d), ind_body(d), ()) for d in INDUSTRIES]
