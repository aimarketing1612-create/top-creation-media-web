# Scan Buddy product page (/scan-buddy). exec'd inside build_site.py after blocks_v2.py, so
# Z(), esc(), head(), wa(), arches(), tool_switch(), faq_section(), cta(), sb_plans(), PAY,
# SB and CHECKOUT are available. Each Z(en, zh) registers its Chinese for the /zh build.
# The page is short on purpose (phone first): sb_page() at the end lists its sections.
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


SB_LOGO = os.path.exists(os.path.join(OUT, 'assets', 'sb', 'brand', 'scan-buddy-logo-dark.svg'))


def _stars(n=5):
    return '<span class="sbr-stars" aria-hidden="true">' + '★' * n + '</span>'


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


FOLLOWS = [('facebook', 'Facebook', '1,240', '+386'), ('instagram', 'Instagram', '2,180', '+612'),
           ('tiktok', 'TikTok', '3,450', '+1.1k'), ('xiaohongshu', Z('Xiaohongshu', '小红书'), '1,020', '+298')]


# Keyword-led h1 (what shop owners search for).
def sb_h1(rg):
    if rg is MY:
        return Z('Google Review QR Code for Malaysian Shops', '马来西亚店家的 Google 好评二维码')
    return Z('Google Review QR Code for Singapore Shops', '新加坡店家的 Google 好评二维码')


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


# Illustrated result cards (demo shop, not client data): shown on the AI tools hub (tools_hub_body in build_site.py).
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


# ------------------------------------------------ the quotable definition (llms.txt; the page says it in the hero line and the first FAQ answer)
SB_DEFINE = Z('Scan Buddy is a review, follower and membership QR code for shops in Malaysia, made by Top Creation Media. Customers scan one QR code at the counter or on the table, tap answers to 5 quick questions, and AI drafts a post in their own words, in English, Chinese or Malay, which they post themselves on Google, Facebook, Dianping or Xiaohongshu. The same page lets them follow your Facebook, Instagram, TikTok and Xiaohongshu and join your digital stamp card, with no app to download.',
              'Scan Buddy 是 Top Creation Media 为马来西亚店家打造的评价、粉丝与会员二维码。顾客扫描柜台或桌上的二维码，点选 5 道简单问题的答案，AI 就用他自己的内容写成贴文草稿（英文、中文或马来文），由顾客自己发到 Google、Facebook、大众点评或小红书。同一个页面还能关注你的 Facebook、Instagram、TikTok 和小红书，并加入你的电子集章卡，什么 App 都不用下载。')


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
     Z("Ask every customer at the right moment, and make it take less than a minute. A QR code on the counter, a short invitation from staff and a ready draft in the customer's own words remove the effort, which is what Scan Buddy is built for.",
       '在对的时机邀请每一位顾客，并让整个过程不到一分钟。柜台上的二维码、员工一句简短邀请，加上用顾客自己内容写好的草稿，就能省去麻烦，这正是 Scan Buddy 的用途。')),
    (Z('Is it allowed to ask customers for Google reviews?', '可以主动请顾客写 Google 评价吗？'),
     Z('Yes. Google allows businesses to ask customers for reviews. Ask everyone in the same way, do not offer anything in return, and do not invite only the customers you expect to be happy. Each review must come from a real customer about a real visit.',
       '可以。Google 允许商家邀请顾客留评价。要用同样方式邀请每一位顾客，不提供任何回报，也不要只挑你觉得会满意的顾客。每则评价都必须来自真实顾客、关于真实的消费体验。')),
    (Z('Can I give a discount or gift for a Google review?', '可以用折扣或礼物换 Google 评价吗？'),
     Z('No. Google\'s policy does not allow money, discounts, free items or any other incentive in exchange for reviews, and reviews that break the rule can be removed. That is why Scan Buddy never ties rewards to reviews: stamps, birthday treats and vouchers are for visits, not for posting.',
       '不可以。Google 的政策禁止用金钱、折扣、免费商品或任何奖励来换评价，违规的评价可能会被删除。所以 Scan Buddy 从不把奖励和评价挂钩：盖章、生日礼和优惠券都是给到店消费的，不是给发评价的。')),
    (Z('How does a Google review QR code work?', 'Google 评价二维码是怎么运作的？'),
     Z("The QR code opens a page on the customer's phone. A plain review link lands on an empty box. With Scan Buddy, they tap answers to 5 quick questions, AI turns them into a draft in their own words, and they post it on your Google profile themselves.",
       '二维码会在顾客手机上打开一个页面。普通评价链接打开的是空白框。用 Scan Buddy，顾客点选 5 道简单问题的答案，AI 把答案写成他自己口吻的草稿，由他自己发到你的 Google 商家资料。')),
    (Z('Do my customers need to download an app?', '顾客需要下载 App 吗？'),
     Z('No. Any phone camera scans the code and the page opens in the browser. The membership stamp card also works in the browser, with nothing to install.',
       '不需要。用任何手机相机扫码，页面就会在浏览器打开。会员集章卡也是在浏览器里使用，什么都不用安装。')),
    (Z('Which platforms does Scan Buddy support?', 'Scan Buddy 支持哪些平台？'),
     Z('Reviews and posts: Google, Facebook, Dianping, Shopee, Xiaohongshu, Lemon8, Threads, TikTok and an Instagram Story image maker. Follow buttons: Facebook, Instagram, Xiaohongshu, TikTok, Threads and Lemon8. Where a platform does not allow pre-filled text, Scan Buddy copies the draft and opens the app.',
       '评价和贴文：Google、Facebook、大众点评、Shopee、小红书、Lemon8、Threads、TikTok，以及 Instagram 限时动态图片制作。一键关注：Facebook、Instagram、小红书、TikTok、Threads 和 Lemon8。平台不允许预先填入文字时，Scan Buddy 会复制草稿并打开 App。')),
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
# The questions shop owners ask first open the list; the rest sit behind "More questions" (sb_faq_html).
_SB_FAQ_FIRST = ('What is Scan Buddy', 'How much does', 'Do my customers need', 'Does Scan Buddy write fake', 'Is it allowed', 'Can I give a discount', 'Which platforms', 'What happens after I pay')
SB_FAQ.sort(key=lambda f: next((i for i, q in enumerate(_SB_FAQ_FIRST) if f[0].startswith(q)), len(_SB_FAQ_FIRST)))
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


SB_FAQ_TOP = 8   # questions shown before the "more questions" toggle


def sb_faq_html(t, rows, after=''):
    """The FAQ, short on a phone: the first SB_FAQ_TOP questions, then the rest inside one closed <details> (all of it
    is in the HTML, and in FAQPage JSON-LD). t: id, h, more. rows: <details> rows. after: html under the list."""
    top, rest = rows[:SB_FAQ_TOP], rows[SB_FAQ_TOP:]
    more = f'''
        <details class="sbn-faq-more"><summary>{esc(t['more'])}</summary>
        <div class="faq">
{chr(10).join(rest)}
        </div>
        </details>''' if rest else ''
    return f'''    <section class="tile tile-raise sbn" id="{t['id']}">
      <div class="sbn-faq">
        <div class="sbn-head"><div class="eyebrow">FAQ</div><h2 class="h2">{esc(t['h'])}</h2></div>
        <div class="faq">
{chr(10).join(top)}
        </div>{more}{after}
      </div>
    </section>'''


def sb_faq_section(rg=None):
    rg = rg or MY
    rows = []
    for f in sb_faq(rg):
        link = f' <a href="{f[2]}">{esc(SB_PRIVACY_LINK)}</a>' if len(f) > 2 else ''
        rows.append(f'        <details><summary>{esc(f[0])}</summary><p>{esc(f[1])}{link}</p></details>')
    return sb_faq_html(dict(id='faq', h=Z('Questions, answered.', '常见问题'), more=Z('More questions', '更多问题')), rows, sb_guides() if rg is MY else '')   # the guides are written for Malaysian shops


# ------------------------------------------------ HowTo (customer flow) and offers for JSON-LD
def sb_howto_ld(rg=None):
    page_url = SITE + ((rg or MY).pre + '/scan-buddy').lstrip('/')
    return {'@type': 'HowTo', 'name': Z('How a customer leaves a review with Scan Buddy', '顾客怎样用 Scan Buddy 留评价'),
            'description': Z('Three steps, about one minute, on the customer\'s own phone. No app download.', '3 个步骤，大约一分钟，在顾客自己的手机上完成，不用下载 App。'),
            'totalTime': 'PT1M', 'tool': [{'@type': 'HowToTool', 'name': Z('A phone camera', '手机相机')}],
            'step': [{'@type': 'HowToStep', 'position': i, 'name': t, 'text': d, 'url': page_url + '#how'}
                     for i, (_, _, t, d, _) in enumerate(SB_STEPS, 1)]}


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
    links = ''.join(f'<a href="/insights/{s}">{esc(arts[s]["short"])} {ARROW}</a>' for s in SB_GUIDES if s in arts)
    return f'''
        <nav class="sbn-guides" id="guides" aria-label="{esc(Z('Guides', '指南'))}"><b>{esc(Z('Guides', '指南'))}</b>{links}</nav>'''


# ------------------------------------------------ offers, after the stand strip: refer a shop (red) and the reseller
# programme (neon glass). The yearly saving and bonuses are on the yearly plan card, so they are not repeated here.
# Singapore has no reseller programme for now: its Offers (the /sg pages and the S$ templates on the Malaysian pages)
# show the referral box only, and no reseller wording. The referral rules must match the Scan Buddy app (scan-buddy
# repo, src/lib/referrals.ts): one free month per referred shop once that shop has paid and opened (two when it pays
# yearly, PR #1's referralMonths), added automatically, no limit on the number of shops, and no reward when the shop belongs to a reseller. The reward is for
# referring a shop owner, never for a review.
# The reseller numbers shown in the Offers box. blocks_reseller.py (exec'd later) asserts they match the programme.
SB_RSL = dict(lo=20, hi=30, renew=15, months=12)


def sb_offers_text(rg=None):
    rg = rg or MY
    lo, hi, RSL_RENEW, RSL_MONTHS = SB_RSL['lo'], SB_RSL['hi'], SB_RSL['renew'], SB_RSL['months']
    return dict(
        eyebrow=Z('Offers', '优惠'), h=KW('More ways to *save*', '更多*优惠*'), more=Z('Details', '详情'),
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
    """The inside of the Offers section: refer a shop (red) and, in Malaysia, the reseller programme (neon glass).
    The yearly saving is not repeated here: the yearly plan card just above shows it. The rules of each offer sit in a
    closed <details>, so a phone shows the headline, the rule in one line and the button.
    swap: the Singapore version carried (inert) on a Malaysian page. reseller: the reseller programme page (Malaysia
    only). Without it (Singapore) the section has one box (.sbo-grid-1)."""
    oc = f' onclick="{conv}"' if conv else ''
    rv = '' if swap else ' data-rv'
    li = lambda xs: ''.join(f'<li>{esc(x)}</li>' for x in xs)
    rsl = f'''
          <article class="sbo-card sbo-neon"{rv}>
            <p class="sbo-k">{icon('sparkles')}<span>{esc(t['p_k'])}</span></p>
            <h3 class="sbo-h"><b>{esc(t['p_big'])}</b><span>{esc(t['p_sub'])}</span></h3>
            <details class="sbo-d"><summary>{esc(t['more'])}</summary>
              <ul class="sbo-list">{li(t['p_list'])}</ul>
              <p class="sbo-note">{esc(t['p_note'])}</p>
            </details>
            <a class="btn btn-ghost" href="{reseller}">{esc(t['p_btn'])} {ARROW}</a>
          </article>''' if reseller and 'p_k' in t else ''
    return f'''<div class="sbn-head"><div class="eyebrow">{esc(t['eyebrow'])}</div><h2 class="h2">{kwh(t['h'])}</h2></div>
        <div class="sbo-grid {'sbo-grid-2' if rsl else 'sbo-grid-1'}">
          <article class="sbo-card sbo-red"{rv}>
            <p class="sbo-k">{icon('gift')}<span>{esc(t['r_k'])}</span></p>
            <h3 class="sbo-h"><b>{esc(t['r_big'])}</b><span>{esc(t['r_sub'])}</span></h3>
            <p class="sbo-more">{esc(t['r_more'])}</p>
            <details class="sbo-d"><summary>{esc(t['more'])}</summary>
              <ol class="sbo-list sbo-steps">{li(t['r_steps'])}</ol>
              <p class="sbo-note">{esc(t['r_note'])}</p>
            </details>
            <a class="btn btn-ghost" href="{wa(t['r_ask'])}"{oc} target="_blank" rel="noopener">{esc(t['r_btn'])} {ARROW}</a>
          </article>{rsl}
        </div>'''


def sb_offers(rg=None):
    rg = rg or MY
    tpl = sb_sg_tpl('sb-offers-in', f'<div class="wrap" id="sb-offers-in">{sb_offers_inner(sb_offers_text(SG), CONV, swap=True)}\n      </div>') if rg is MY else ''
    return f'''    <section class="tile sbo sbn" id="offers">
      <div class="wrap" id="sb-offers-in">
        {sb_offers_inner(sb_offers_text(rg), CONV, '/scan-buddy/reseller' if rg is MY else None)}
      </div>{tpl}
    </section>'''


# ------------------------------------------------ illustration cards for the "See it" strip (demo shop "Luna Cafe",
# illustrative numbers: the strip says so in one line under it).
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


def _xcard(rg=None, n=4):
    return f'''<div class="sbr-card sbr-x">
            <div class="sbr-x-top"><span class="sbr-dot sbr-dot-x" aria-hidden="true"></span><b>{esc(Z('Xiaohongshu notes', '小红书笔记'))}</b><span class="sbr-up">+48</span></div>
            <ul class="sbr-notes">{_notes(n, rg)}</ul>
          </div>'''


def _fcard():
    rows = ''.join(f'<li><span class="sbr-dot sbr-dot-{k}" aria-hidden="true"></span><b>{esc(n)}</b><span class="sbr-num">{v}</span><span class="sbr-up">{u}</span></li>' for k, n, v, u in FOLLOWS)
    return f'''<div class="sbr-card sbr-f">
            <div class="sbr-f-top"><b>{esc(Z('Followers', '粉丝'))}</b><small>{esc(Z('last 90 days', '近 90 天'))}</small></div>
            <ul class="sbr-follow">{rows}</ul>
          </div>'''


_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'


_GIFT = _SVG.format(w='2', d=ICON_PATHS['gift'])


_CHECK = _SVG.format(w='3', d='M5 12.5l4.5 4.5L19 7.5')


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


SB_MCARD = dict(shop='Luna Cafe', label=Z('Member card', '会员卡'), r5=Z('Free coffee', '免费咖啡'), r10=Z('Free cake set', '免费蛋糕套餐'),
                alt=Z('Illustration of a Scan Buddy member card: 6 of 10 stamps collected, with a reward at 5 stamps and at 10 stamps', 'Scan Buddy 会员卡示意图：已集 6 个章（共 10 个），集满 5 个和 10 个章各有奖励'))


# ------------------------------------------------ the short page (phone first): hero, 3 steps, plans, what you get, stands,
# offers, FAQ. Every idea is said once. The *_html builders take their strings in a dict, so the Malay page
# (blocks_ms.py) reuses the same markup.
SB_SUB = Z('Scan Buddy Review QR, by Top Creation Media. One QR code for more reviews, followers and repeat customers.',
           'Scan Buddy 好评二维码，由 Top Creation Media 打造。一个二维码，带来更多好评、粉丝和回头客。')
SB_TRUST = [Z('No app to download', '不用下载 App'), Z('4 languages', '4 种语言'), Z('About 1 minute for customers', '顾客约 1 分钟完成'), Z('Cancel anytime', '随时取消')]
SB_PHOTO_ALT = Z('A customer scans the Scan Buddy QR stand at a café counter', '顾客在咖啡店柜台扫描 Scan Buddy 二维码立牌')
SB_DRAFT_ALT = Z('An AI-written review draft with the one-tap copy button', 'AI 写好的评价草稿和一键复制按钮')


def sb_price_tag(rg, swap=False):
    """The price chip under the hero headline (id sb-launch; site.js swaps in the Singapore one for a visitor in
    Singapore). Malaysia: the launch price is an offer, so the chip is gold."""
    SB, c = rg.sb, rg.cur
    if rg is MY:
        b = Z('Launch price', '开业价')
    else:
        b = Z('Singapore price', '新加坡价格') if swap else Z('Price', '价格')
    t = Z(f"{c}{SB['m']}/month · {c}{SB['yf']}/year", f"每月 {c}{SB['m']} · 每年 {c}{SB['yf']}")
    return sb_price_tag_html(b, t, swap)


def sb_price_tag_html(b, t, swap=False):
    return f'<p class="sbn-price{" sbn-price-sg" if swap else ""} rise" id="sb-launch" style="animation-delay:.12s"><b>{FLAGS["sg"] if swap else ""}{esc(b)}</b><span>{esc(t)}</span></p>'


def _sb_hero_btn(rg):
    """The hero's start button for an edition (id sb-cta; site.js swaps in the Singapore one)."""
    SB = rg.sb
    if rg is MY:
        href, track = PAY['sb_m'], CHECKOUT
        start = Z('Start for RM' + str(SB['m']) + '/month', '每月只要 RM' + str(SB['m']) + '，马上开始')
    else:
        href, track = rg.link('sb_m', rg.msg['sb_m']), rg.track('sb_m')
        start = Z('Start for S$' + str(SB['m']) + '/month', '每月只要 S$' + str(SB['m']) + '，马上开始')
    return f'<a class="btn btn-primary btn-lg" id="sb-cta" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(start)}</a>'


def sb_hero_html(t):
    """t: top (crumbs + language row), h1, sub, tag (price chip), btn, plans (link label), trust (chips), photo, phone."""
    trust = ''.join(f'<li>{esc(x)}</li>' for x in t['trust'])
    logo = '<img class="sbn-logo rise" src="/assets/sb/brand/scan-buddy-logo-dark.svg" alt="Scan Buddy" width="320" height="80">' if SB_LOGO else ''
    return f'''    <section class="sbn-hero">
      {arches('arches-side')}
      <div class="wrap sbn-hero-grid">
        <div class="sbn-hero-copy">
          <div class="sbx-top">{t['top']}</div>
          {logo}
          <h1 class="h1 rise" style="animation-delay:.04s">{esc(t['h1'])}</h1>
          <p class="sbn-sub rise" style="animation-delay:.08s">{esc(t['sub'])}</p>
          {t['tag']}
          <div class="sbn-cta rise" style="animation-delay:.16s">
            {t['btn']}
            <a class="sbn-see" href="#plans">{esc(t['plans'])} <span aria-hidden="true">↓</span></a>
          </div>
          <ul class="sbn-trust rise" style="animation-delay:.2s">{trust}</ul>
        </div>
        <div class="sbn-visual rise" style="animation-delay:.14s">
          <img class="sbn-photo" src="/assets/sb/sb-photo-scan.webp" alt="{esc(t['photo'])}" width="1600" height="1060" fetchpriority="high" decoding="async">
          {_phone(t['phone'], 'sbn-phone')}
        </div>
      </div>
    </section>'''


def sb_hero(rg=None):
    rg = rg or MY
    if rg is MY:
        top = f'''<div class="crumbs rise"><a href="/">{esc(Z('Home', '首页'))}</a> / <a href="/ai-tools">{esc(Z('AI Tools', 'AI 工具'))}</a> / Scan Buddy</div>
          {sb_langs()}'''
    else:
        top = f'''<div class="crumbs rise"><a href="{rg.pre}">{esc(Z('Singapore', '新加坡'))}</a> / Scan Buddy</div>
          {sb_langs(rg)}'''
    tag = sb_price_tag(rg)
    if rg is MY:   # Singapore versions, swapped in by site.js for a visitor in Singapore
        tag += sb_sg_tpl('sb-cta', _sb_hero_btn(SG)) + sb_sg_tpl('sb-launch', sb_price_tag(SG, swap=True))
    return sb_hero_html(dict(top=top, h1=sb_h1(rg), sub=SB_SUB, tag=tag, btn=_sb_hero_btn(rg), plans=Z('See plans', '查看配套'),
                             trust=SB_TRUST, photo=SB_PHOTO_ALT, phone=_shot('draft', SB_DRAFT_ALT, eager=True)))


# Three steps: (image kind, image name, title, one short line, alt). The same three are the HowTo in JSON-LD.
SB_STEPS = [
    ('poster', '', Z('Scan the QR code', '扫描二维码'), Z('Phone camera. No app to download.', '用手机相机，不用下载 App。'),
     Z('The Scan Buddy QR poster customers scan', '顾客扫描的 Scan Buddy 二维码海报')),
    ('shot', 'questions', Z('Tap a few answers', '点选几个答案'), Z('AI drafts a review in their own words.', 'AI 用他自己的话写好评价。'),
     Z('Customers answer by tapping options', '顾客点选答案')),
    ('shot', 'draft', Z('Post it themselves', '由他自己发布'), Z('Then follow you and join your stamp card.', '再关注你，加入你的集章卡。'), SB_DRAFT_ALT),
]
SB_POST_RULE = Z('Customers always post themselves. Rewards are for visits, never for reviews.', '评价一定由顾客自己发布。奖励只给到店消费，从不用来换评价。')


def sb_step_media(kind, name, alt):
    if kind == 'poster':
        return ''.join(f'<img class="l-{L}" src="/assets/sb/sb-poster-{L}.webp" alt="{esc(alt)}" width="560" height="792" loading="lazy" decoding="async">' for L in ('en', 'zh'))
    return _phone(_shot(name, alt), 'sbn-step-phone')


def sb_how_html(t):
    """t: id, eyebrow, h, steps [(media html, title, line)], rule."""
    li = ''.join(f'<li><div class="sbn-step-img">{m}</div><b><i aria-hidden="true">{i}</i>{esc(h)}</b><span>{esc(d)}</span></li>' for i, (m, h, d) in enumerate(t['steps'], 1))
    return f'''    <section class="tile sbn" id="{t['id']}">
      <div class="wrap">
        <div class="sbn-head"><div class="eyebrow">{esc(t['eyebrow'])}</div><h2 class="h2">{esc(t['h'])}</h2></div>
        <ol class="sbn-steps">{li}</ol>
        <p class="sbn-rule">{esc(t['rule'])}</p>
      </div>
    </section>'''


def sb_how():
    return sb_how_html(dict(id='how', eyebrow=Z('About 1 minute', '大约 1 分钟'), h=Z('How it works', '怎么用'),
                            steps=[(sb_step_media(k, n, alt), h, d) for k, n, h, d, alt in SB_STEPS], rule=SB_POST_RULE))


# What you get: short labels only (the FAQ carries the detail).
Z('What you get', '带来什么')   # this heading on other pages (Academy, an article table) took its Chinese from the old page: keep it as it was
SB_GET = [
    ('star', Z('Google and Facebook reviews', 'Google 和 Facebook 评价')),
    ('pen', Z('Xiaohongshu and Dianping posts', '小红书和大众点评贴文')),
    ('users', Z('One-tap follow buttons', '一键关注按钮')),
    ('coins', Z('Stamp card, no app', '集章卡，免下载')),
    ('cake', Z('Birthday treat and vouchers', '生日礼和优惠券')),
    ('calendar', Z('Shop campaigns', '店铺活动')),
    ('megaphone', Z('Private feedback', '私下反馈')),
    ('sparkles', Z('AI drafts in 4 languages', 'AI 用 4 种语言写草稿')),
    ('qr', Z('30 designer QR posters', '30 款设计师二维码海报')),
    ('layers', Z('100 Xiaohongshu photo templates', '100 款小红书照片模板')),
    ('gift', Z('Festive posters', '节日海报')),
    ('target', Z('Staff QR codes and leaderboard', '员工二维码与排行榜')),
]
# Platforms as small marks, in the style of the picker on the customer page.
SB_PLATS = [('google', 'G', 'Google'), ('facebook', 'f', 'Facebook'), ('xiaohongshu', 'RED', Z('Xiaohongshu', '小红书')), ('dianping', '点', Z('Dianping', '大众点评')),
            ('instagram', 'IG', 'Instagram'), ('tiktok', '♪', 'TikTok'), ('shopee', 'S', _same('Shopee')), ('lemon8', '8', _same('Lemon8')), ('threads', '@', _same('Threads'))]


def sb_get_html(t):
    """t: id, eyebrow, h, show [(graphic html, caption)] (a swipe strip on a phone), show_note, items [(icon, label)],
    plats_h, plats [(key, mark, name)], extra (html under the platforms)."""
    show = ''.join(f'<li><figure class="sbn-fig"><div class="sbn-fig-art">{g}</div><figcaption>{esc(c)}</figcaption></figure></li>' for g, c in t['show'])
    items = ''.join(f'<li>{icon(ic)}<span>{esc(x)}</span></li>' for ic, x in t['items'])
    plats = ''.join(f'<li><i class="sbn-pm sbn-pm-{k}" aria-hidden="true">{esc(_same(m))}</i>{esc(n)}</li>' for k, m, n in t['plats'])
    return f'''    <section class="tile tile-raise sbn" id="{t['id']}">
      <div class="wrap">
        <div class="sbn-head"><div class="eyebrow">{esc(t['eyebrow'])}</div><h2 class="h2">{esc(t['h'])}</h2></div>
        <ul class="sbn-show">{show}</ul>
        <p class="sbn-show-note">{esc(t['show_note'])}</p>
        <ul class="sbn-get">{items}</ul>
        <p class="sbn-k">{esc(t['plats_h'])}</p>
        <ul class="sbn-plats">{plats}</ul>{t.get('extra', '')}
      </div>
    </section>'''


SB_FOR = Z('For cafés, restaurants, salons, clinics, gyms, retail and any shop with walk-in customers.', '适合咖啡店、餐厅、美容院、诊所、健身房、零售店，以及任何有顾客上门的店。')


def sb_fan_html(alts):
    """Three festive posters made in Scan Buddy for the demo shop, fanned out. alts: [(image key, alt)]."""
    return '<div class="sbs-fan">' + ''.join(f'<img src="/assets/sb/sb-fest-{k}.webp" alt="{esc(a)}" width="480" height="600" loading="lazy" decoding="async">' for k, a in alts) + '</div>'


def sb_show(rg):
    """The graphics of the page in one strip, each with a caption of a few words: (graphic html, caption)."""
    return [
        (_rcard(rg), Z('More real reviews', '更多真实好评')),
        (_xcard(rg, 2), Z('Xiaohongshu notes', '小红书笔记')),
        (_fcard(), Z('More followers', '更多粉丝')),
        (sb_mcard_html(SB_MCARD), Z('More repeat customers', '更多回头客')),
        (sb_fan_html([('christmas', Z('Christmas poster made in Scan Buddy for a demo shop, with a greeting in Chinese and the shop QR code', 'Scan Buddy 为示范店做的圣诞节海报，有中文祝福和店铺二维码')),
                      ('cny', Z('Chinese New Year poster made in Scan Buddy, with a Malay greeting and the shop QR code', 'Scan Buddy 做的农历新年海报，有马来文祝福和店铺二维码')),
                      ('deepavali', Z('Deepavali poster made in Scan Buddy, with a Malay greeting and the shop QR code', 'Scan Buddy 做的屠妖节海报，有马来文祝福和店铺二维码'))]),
         Z('Festive posters', '节日海报')),
        (_phone(_shot('platform', Z('Choosing a platform on the Scan Buddy page', '在 Scan Buddy 页面选择平台')), 'sbn-fig-phone'), Z('Choose where to share', '选择要发到哪里')),
        (_phone(_shot('dash', Z('The Scan Buddy merchant Home: this week’s numbers and the setup checklist', 'Scan Buddy 商家首页：本周数据和设置清单')), 'sbn-fig-phone'), Z('Your dashboard', '你的商家后台')),
        (_photo('staff', Z('A café staff member points to the QR stand beside the card terminal while a customer looks at it', '咖啡店员工指着刷卡机旁的二维码立牌，顾客正在看')), Z('At the cashier', '放在收银台')),
        (_photo('table', Z('A small QR stand on a restaurant table next to a plate of nasi lemak and iced teh tarik', '餐厅桌上的小型二维码立牌，旁边是一盘椰浆饭和冰拉茶')), Z('On every table', '放在每张桌上')),
    ]


SB_SHOW_NOTE = Z('Cards above are illustrations, not real client data.', '以上卡片为示意图，并非真实客户数据。')


def sb_get(rg):
    return sb_get_html(dict(show=sb_show(rg), show_note=SB_SHOW_NOTE, id='features', eyebrow=Z('What is included', '包含什么'), h=Z('Everything in one QR code', '一个二维码，全部搞定'), items=SB_GET,
                            plats_h=Z('Works with', '支持的平台'), plats=SB_PLATS, extra=f'\n        <p class="sbn-for">{esc(SB_FOR)}</p>'))


def sb_stands_html(t, cards, after=''):
    """The yearly gift as a swipe strip of stand photos (gold outline: it is a free gift). cards: the <li> items.
    t: id, pk, sh, ss, gal, cap (sb_bonus_text). after: html under the box."""
    return f'''    <section class="tile sbn" id="{t['id']}">
      <div class="wrap">
        <div class="sbn-gift">
          <p class="ystand-k">{STAR}{esc(t['pk'])}</p>
          <h2 class="sbn-gift-h">{kwh(t['sh'])}</h2>
          <p class="sbn-gift-s">{esc(t['ss'])}</p>
          <ul class="sbn-strip" aria-label="{esc(t['gal'])}">{cards}</ul>
          <p class="ystand-cap">{esc(t['cap'])}</p>
        </div>{after}
      </div>
    </section>'''


def sb_stand_cards(stands):
    """Plain stand photos (editions without industry pages): [(image key, label, alt)]."""
    return ''.join(f'<li><span class="indc"><img src="/assets/sb/sb-stand-{k}.webp" alt="{esc(alt)}" width="640" height="802" loading="lazy" decoding="async">'
                   f'<span class="indc-b"><span class="indc-t">{esc(l)}</span></span></span></li>' for k, l, alt in stands)


def sb_stands(rg):
    bt = sb_bonus_text(rg)
    if rg is not MY:   # no industry pages in Singapore (they quote RM prices): photos only
        return sb_stands_html(dict(bt, id='stands'), sb_stand_cards(bt['stands']))
    # Malaysia: each photo opens that industry's page, and the free plain-QR tool is linked under the box
    free = f'''
        <p class="sbn-links"><a class="post-offer-l" href="/{QR_SLUG}">{esc(Z('Only need a plain QR code? Use our free Google review QR code generator', '只需要普通二维码？试试我们的免费 Google 评价二维码生成器'))} {ARROW}</a></p>'''
    return sb_stands_html(dict(bt, id='industries', ss=Z('Designed for your industry. Tap yours to see how shops like it use Scan Buddy.', '按你的行业设计。点你的行业，看看同类店家怎么用 Scan Buddy。')),
                          ''.join(f'<li>{c}</li>' for c in ind_cards()), free)


def sb_page(rg=None):
    rg = rg or MY
    ask = Z("Hi, I'd like to know more about Scan Buddy.", '你好，我想了解 Scan Buddy。') if rg is MY else Z("Hi, I'm in Singapore and I'd like to know more about Scan Buddy.", '你好，我在新加坡，想了解 Scan Buddy。')
    return f'''{sb_hero(rg)}

{sb_how()}

{sb_plans(rg)}

{sb_get(rg)}

{sb_stands(rg)}

{sb_offers(rg)}

{sb_faq_section(rg)}

{cta(esc(Z('Start collecting real reviews this week.', '这个星期就开始收集真实评价。')), esc(Z('Questions first? WhatsApp us and we will show you a live demo.', '想先了解？WhatsApp 我们，给你看实际示范。')), Z('Ask us on WhatsApp', 'WhatsApp 我们'), ask)}'''


SB_APP_DESC = Z('A review, follower and membership QR code for shops in Malaysia: customers tap answers to 5 quick questions, AI drafts a genuine post in their own words that they post on Google, Facebook, Dianping or Xiaohongshu, and they can follow the shop and join its digital stamp card with no app download.', '给马来西亚店家用的评价、粉丝与会员二维码：顾客点选 5 道简单问题的答案，AI 用他自己的内容写成真实贴文，让他发到 Google、Facebook、大众点评或小红书，还能关注店家并加入电子集章卡，不用下载 App。')
