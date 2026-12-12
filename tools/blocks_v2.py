# ---------------------------------------------------------------- v2 blocks
# Pricing, the learning promise, the compact Marketing Academy curriculum, sample work for
# every AI module, and Scan Buddy plans. Text is written as Z(english, chinese): the pair
# goes into the Chinese build's dictionary, so no entry is needed in zh.json.
# This file is exec'd inside build_site.py (it uses its helpers: esc, head, ticks, tabs, wa…).
from insights import T as Z

# ---------------------------------------------------------------- key words in brand colour (.kw in site.css)
# KW('Most happy customers *never leave a review.*', '大部分满意的顾客*从来不留评价。*') marks key words with asterisks
# and kwh() turns them into <span class="kw">. The Chinese build translates text node by text node, so each piece
# between asterisks is registered as its own pair: write both languages with the same pieces in the same order, and
# keep closing punctuation inside a piece that has letters. The Malay page passes plain strings to kwh().
KW_PAIRS = []


def KW(en, zh):
    a, b = en.split('*'), zh.split('*')
    assert len(a) == len(b) and len(a) % 2, f'KW: pieces do not match: {en!r}'
    for x, y in zip(a, b):
        if not x.strip() and not y.strip():
            continue
        assert any(c.isascii() and c.isalpha() for c in x) or x.strip() == y.strip(), f'KW: piece without letters: {x!r}'
        Z(x, y)
        KW_PAIRS.append((' '.join(x.split()), y))
    return en


def kwh(s):
    """Escaped text with the *key words* wrapped in span.kw."""
    return ''.join(f'<span class="kw">{esc(p)}</span>' if i % 2 else esc(p) for i, p in enumerate(s.split('*')))


# ---------------------------------------------------------------- TCM Academy plans (owner-approved lineup, December 2026)
# Monthly: progressive course unlock. New course stages open as the student keeps paying, month by month: it is NOT the
#   full library on day one, so never describe Monthly as unlimited or as full course access. No Scan Buddy.
# Annual: instant full course access, all replays and 12 months of complimentary Scan Buddy. The best-value plan.
# Masterclass: one payment. 2 offline classes within one month (held in Malaysia for Malaysian students, in Singapore for
#   Singapore students), 6 months of full course access and 6 months of complimentary Scan Buddy. The learning promise
#   (free retake or one-to-one coaching) belongs to the Malaysian Masterclass.
# Masterclass Extension (ext below): one time, only for Masterclass students, +6 months of full access and +6 months of
#   Scan Buddy, no extra offline classes. It is offered privately: NEVER show it on a public page, card, FAQ or JSON-LD.
#   Its price lives here for reference only (and as a label on the thank-you page, which buyers of it reach).
AC = dict(m=250, y=2500, ytotal='2,500', full='3,000', save='500', mc='1,500', ext='1,250')
ACADEMY_URL = 'https://scan.topcreationmedia.com/academy'   # where students sign in after paying (6-digit code sent to their payment email)
ACADEMY_HOST = ACADEMY_URL.split('://', 1)[1]               # the same address, as written in a sentence
SB = dict(m=99, y=888, yf='888', full='1,188', save=300, pct=25, launch=100)   # launch price, locked for the first `launch` shops
SB_REGISTER_URL = 'https://scan.topcreationmedia.com/merchant/register'   # Scan Buddy merchant sign-up
# Stripe Payment Links. While a value is empty, that plan's button opens WhatsApp with a ready message instead.
# In Stripe, set each link's "after payment" redirect to https://www.topcreationmedia.com/thank-you
# For the Monthly links (here and in PAY_SG) use https://www.topcreationmedia.com/thank-you?plan=course&session_id={CHECKOUT_SESSION_ID}
# so the thank-you page does not look for a Scan Buddy account: the Monthly plan has no Scan Buddy.
PAY = {'ac_m': 'https://buy.stripe.com/5kQ6oI3j20r8fIncfmabK0c',   # TCM Academy Monthly RM250 / month (the former Course + Live monthly link, price_1Uin6LJ0GzGgth7bqVXyb7ur)
       # >>> Paste the new Stripe link for TCM Academy Annual (RM2,500 / year) between the quotes. Empty = WhatsApp button.
       'ac_y': '',
       # >>> Paste the new Stripe link for TCM Masterclass (RM1,500, one payment) between the quotes. Empty = WhatsApp button.
       'mc': '',
       'sb_m': 'https://buy.stripe.com/00w3cwg5O5LsgMr0wEabK01',    # Scan Buddy RM99 / month (launch price)
       'sb_y': 'https://buy.stripe.com/4gM5kE3j27TA3ZF2EMabK02'}    # Scan Buddy RM888 / year (launch price)
PORTAL = 'https://billing.stripe.com/p/login/5kQaEYcTC7TAbs7gvCabK00'   # Stripe customer portal: change card, receipts, switch plan, cancel
CHECKOUT = "if (window.gtag) gtag('event', 'begin_checkout', {currency: 'MYR'}); if (window.fbq) fbq('track', 'InitiateCheckout');"
SB_M = f"Hi, I'd like to subscribe to Scan Buddy, monthly plan (RM{SB['m']}/month)."
SB_Y = f"Hi, I'd like to subscribe to Scan Buddy, yearly plan (RM{SB['yf']}/year)."
for _en, _zh in [(SB_M, f"你好，我想订阅 Scan Buddy 月付配套（每月 RM{SB['m']}）。"), (SB_Y, f"你好，我想订阅 Scan Buddy 年付配套（每年 RM{SB['yf']}）。")]:
    Z(_en, _zh)
AC_MSG = dict(
    ac_m=Z(f"Hi, I'd like to join the TCM Academy Monthly plan (RM{AC['m']}/month).", f"你好，我想报名 TCM 学院月付配套（每月 RM{AC['m']}）。"),
    ac_y=Z(f"Hi, I'd like to join the TCM Academy Annual plan (RM{AC['ytotal']}/year) and unlock all courses.", f"你好，我想报名 TCM 学院年付配套（每年 RM{AC['ytotal']}），马上解锁全部课程。"),
    mc=Z(f"Hi, I'd like to join the TCM Masterclass (RM{AC['mc']}). Please share the next class dates.", f"你好，我想报名 TCM 大师班（RM{AC['mc']}），请告诉我下一期的上课日期。"))
for _en, _zh in [('TCM Academy', 'TCM 学院'), ('Plans', '配套'), ('Academy plans', '学院配套'), ('TCM Academy plans', 'TCM 学院配套'), ('Monthly, Annual or Masterclass', '月付、年付或大师班')]:
    Z(_en, _zh)   # nav, footer and breadcrumb labels of the plans page (/membership)


# ---------------------------------------------------------------- regions
# Malaysia (RM) is the default edition. Singapore (S$) lives under /sg and /zh/sg: tools/blocks_sg.py.
# Every price block, plan card, FAQ, JSON-LD offer and meta text takes its numbers from one of these.
#
# >>> SINGAPORE PAYMENT LINKS <<<
# Paste each Stripe Payment Link (charged in SGD) between the quotes. While a value is empty, that
# plan's button opens WhatsApp with a ready message instead. Never put the Malaysian (MYR) links here.
# In Stripe, set each link's "after payment" redirect as described above PAY (Monthly: ?plan=course).
PAY_SG = {'ac_m': 'https://buy.stripe.com/9B628sg5Oc9QfIn6V2abK0e',   # TCM Academy Monthly S$100 / month (the former Course + Live monthly link, price_1Uin7KJ0GzGgth7bFEZl8Qcr)
          # >>> Paste the new Stripe link for TCM Academy Annual (S$1,000 / year) between the quotes. Empty = WhatsApp button.
          'ac_y': '',
          # >>> Paste the new Stripe link for TCM Masterclass (S$900, one payment) between the quotes. Empty = WhatsApp button.
          'mc': '',
          'sb_m': 'https://buy.stripe.com/eVqaEYg5O4Ho53JgvCabK07',     # Scan Buddy S$50 / month
          'sb_y': 'https://buy.stripe.com/aFaeVe7ziehY3ZFdjqabK08'}     # Scan Buddy S$488 / year

AC_SG = dict(m=100, y=1000, ytotal='1,000', full='1,200', save='200', mc='900', ext='600')   # owner-confirmed Singapore academy prices (SGD); ext: see AC
_SG_SB_M, _SG_SB_Y = 50, 488   # owner-confirmed Singapore Scan Buddy prices (SGD)
SB_SG = dict(m=_SG_SB_M, y=_SG_SB_Y, yf=str(_SG_SB_Y), full=f'{_SG_SB_M * 12:,}', save=_SG_SB_M * 12 - _SG_SB_Y, per=round(_SG_SB_Y / 12))


class Region:
    """One edition of the site: currency, prices, payment links and where its pages live."""
    def __init__(self, **kw):
        self.__dict__.update(kw)

    def link(self, pay, msg):
        """Checkout link for a plan, or the WhatsApp message while that plan has no payment link."""
        return self.pay.get(pay) or wa(msg)

    def track(self, pay):
        return self.checkout if self.pay.get(pay) else CONV   # Stripe checkout is not a WhatsApp lead

    @property
    def paid(self):
        """True once both Scan Buddy plans in this region have a payment link (the Scan Buddy copy then describes card checkout).
        The academy plans are checked one by one: see ac_pay()."""
        return all(self.pay.get(k) for k in ('sb_m', 'sb_y'))


MY = Region(key='my', cur='RM', iso='MYR', pre='', lang='en', ac=AC, sb=SB, pay=PAY, checkout=CHECKOUT,
            where=('Malaysia', '马来西亚'), msg=dict(sb_m=SB_M, sb_y=SB_Y, **AC_MSG))
SG = Region(key='sg', cur='S$', iso='SGD', pre='/sg', lang='en-SG', ac=AC_SG, sb=SB_SG, pay=PAY_SG,
            checkout=CHECKOUT.replace("'MYR'", "'SGD'"), where=('Singapore', '新加坡'),
            msg=dict(
                ac_m=Z(f"Hi, I'm in Singapore. I'd like to join the TCM Academy Monthly plan (S${AC_SG['m']}/month).", f"你好，我在新加坡，想报名 TCM 学院月付配套（每月 S${AC_SG['m']}）。"),
                ac_y=Z(f"Hi, I'm in Singapore. I'd like to join the TCM Academy Annual plan (S${AC_SG['ytotal']}/year) and unlock all courses.", f"你好，我在新加坡，想报名 TCM 学院年付配套（每年 S${AC_SG['ytotal']}），马上解锁全部课程。"),
                mc=Z(f"Hi, I'm in Singapore. I'd like to join the TCM Masterclass (S${AC_SG['mc']}). Please share the class dates and venue in Singapore.", f"你好，我在新加坡，想报名 TCM 大师班（S${AC_SG['mc']}），请告诉我在新加坡的上课日期和地点。"),
                sb_m=Z(f"Hi, I'm in Singapore. I'd like to subscribe to Scan Buddy, monthly plan (S${SB_SG['m']}/month).", f"你好，我在新加坡，想订阅 Scan Buddy 月付配套（每月 S${SB_SG['m']}）。"),
                sb_y=Z(f"Hi, I'm in Singapore. I'd like to subscribe to Scan Buddy, yearly plan (S${SB_SG['yf']}/year).", f"你好，我在新加坡，想订阅 Scan Buddy 年付配套（每年 S${SB_SG['yf']}）。")))


def guarantee(subject=''):
    steps = [Z('Join every session', '每堂课都参与'), Z('Do the practice tasks', '完成练习任务'), Z('Still stuck? Free retake or 1-to-1 coaching', '还是不会？免费重上或一对一辅导')]
    li = ''.join(f'<li><b>{i}</b><span>{esc(t)}</span></li>' for i, t in enumerate(steps, 1))
    if subject == 'lessons':   # plans page: the promise belongs to the Masterclass; Monthly and Annual are cancel-anytime
        lede = Z('Choose the Masterclass and we stay with you until you can do it. Attend both offline classes and do the practice tasks; if you still cannot do it yourself, we arrange a free retake or one-to-one coaching with a trainer. The Monthly and Annual plans have no lock-in: cancel anytime.',
                 '选择大师班，我们陪你到学会为止。出席两堂线下课、完成练习，如果还是没办法自己做出来，我们会安排免费重上，或由导师一对一辅导。月付和年付配套没有绑约，随时可以取消。')
    else:
        lede = Z('We are confident in how we teach. Join the Masterclass, attend both offline classes and do the practice tasks. If you still cannot do it yourself, we arrange a free retake or one-to-one coaching with a trainer, until you can.',
                 '我们对自己的教学有信心。报名大师班，出席两堂线下课、完成练习，如果你还是没办法自己做出来，我们会安排免费重上，或由导师一对一辅导，直到你学会为止。')
    return f'''    <section class="tile tile-dark" id="guarantee">
      <div class="promise" data-rv>
        <div class="promise-seal" aria-hidden="true"><b>100%</b><span>{esc(Z('Learn it', '保证学会'))}</span></div>
        <div class="promise-body">
          <div class="eyebrow">{esc(Z('Our promise', '我们的承诺'))}</div>
          <h2 class="h2">{esc(Z('Cannot learn it?', '学不会？'))} <span class="accent">{esc(Z('We teach you again.', '我们再教到你会。'))}</span></h2>
          <p class="lede">{esc(lede)}</p>
          <ol class="promise-steps">{li}</ol>
          <p class="promise-terms">{esc(Z('Terms apply.', '须符合条款。'))} <a href="/terms#promise">{esc(Z('See the terms', '查看条款'))}</a></p>
        </div>
      </div>
    </section>'''


# ------------------------------------------------ Marketing Academy: lighter curriculum
def modules_compact(rows):
    """Step cards: number, title and what you will do. The longer explanation opens on tap."""
    more = esc(Z('What you learn', '学什么'))
    out = []
    for i, (t, d, build, tools) in enumerate(rows, 1):
        out.append(f'''<div class="stepc" data-rv><div class="stepc-n">{i:02d}</div><h3 class="stepc-t">{esc(t)}</h3>
            <p class="stepc-b">{esc(build)}</p><details><summary>{more}</summary><p>{esc(d)}</p></details></div>''')
    return '        <div class="stepcs">' + '\n          '.join(out) + '</div>'


def classroom_strip():
    shots = [('/assets/bts/mission.jpg', Z('Trainer teaching a marketing class to a full room', '导师在满座的教室里讲解营销课程'), Z('Taught live, in a real class', '真人现场授课'), Z('Ask anything, get an answer on the spot.', '有问题当场问，当场得到答案。')),
             ('/assets/img/training.webp', Z('Students practising on their own laptops in a workshop', '学员在工作坊里用自己的电脑练习'), Z('Your own account, your own ads', '用你自己的账号和广告'), Z('You set it up yourself, with a coach beside you.', '你亲手设置，教练就在旁边。')),
             ('/assets/img/mem-live.webp', Z('Instructor running a live online class with students on screen', '导师正在进行线上直播课，屏幕上是学员'), Z('Support after class', '课后继续支援'), Z('Monthly live sessions keep you up to date.', '每月直播课，让你一直跟上最新做法。'))]
    figs = ''.join(f'<figure class="cshot" data-rv><img src="{src}" alt="{esc(alt)}" loading="lazy"><figcaption><b>{esc(t)}</b><span>{esc(d)}</span></figcaption></figure>' for src, alt, t, d in shots)
    return f'''    <section class="tile tile-raise">
      <div class="wrap">
        {head(esc(Z('Learn by doing,', '边做边学，')) + ' <span class="accent">' + esc(Z('not by watching.', '不是光看。')) + '</span>', esc(Z('Inside the class', '课堂实况')))}
        <div class="cshots">{figs}</div>
      </div>
    </section>'''


# ------------------------------------------------ AI Academy: three samples for every module
CHAT_SAMPLES = [
    ('ChatGPT', Z('Ad captions in seconds', '几秒写好广告文案'),
     Z('Write 3 Facebook ad captions for a durian mochi shop in Penang. Friendly, under 20 words each, end with a call to action.', '为槟城一家榴莲麻糬店写 3 则 Facebook 广告文案。语气亲切，每则不超过 30 个字，结尾要有行动呼吁。'),
     [Z('1. Soft outside, Musang King inside. Fresh daily in Penang. Order before we sell out!', '1. 外皮软糯，里面是猫山王。槟城每日现做，卖完就没有，快下单！'),
      Z('2. One bite and you will understand the queue. Durian mochi, made this morning. WhatsApp to order.', '2. 咬一口就知道为什么要排队。今早现做的榴莲麻糬，WhatsApp 下单。'),
      Z('3. Durian lovers, this one is for you. Box of 6, free delivery this week. Tap to order.', '3. 榴莲控看过来。一盒 6 粒，本周免运费，点击下单。')]),
    ('Claude', Z('A long document, summarised', '长文件，一页看完'),
     Z('Here is our 28-page supplier contract. Summarise the 5 points I must know before signing, and list anything unusual.', '这是我们 28 页的供应商合约。请整理签约前我必须知道的 5 个重点，并列出不寻常的条款。'),
     [Z('1. Payment: 50% upfront, balance within 14 days of delivery.', '1. 付款：先付 50%，余款在交货后 14 天内付清。'),
      Z('2. Minimum order: 500 units a month for 12 months.', '2. 最低订购量：每月 500 件，为期 12 个月。'),
      Z('Unusual: clause 9.2 lets the supplier raise prices with 7 days notice. Ask to change this to 60 days.', '不寻常：第 9.2 条允许供应商提前 7 天通知就涨价，建议要求改为 60 天。')]),
    ('Gemini', Z('Enquiries sorted into a sheet', '把询问整理成表格'),
     Z('Read last month\'s enquiry emails in Gmail and build a Google Sheet: name, what they asked, budget, and whether we replied.', '读取上个月 Gmail 里的询问邮件，整理成 Google 表格：姓名、询问内容、预算、是否已回复。'),
     [Z('Done. 46 enquiries added to "Enquiries, October".', '完成。已把 46 个询问加入“十月询问”表格。'),
      Z('31 asked about pricing, 9 about delivery, 6 about bulk orders.', '31 个问价格，9 个问配送，6 个问批发。'),
      Z('8 have not been replied to. I marked them in red.', '有 8 个还没回复，我已经用红色标出来。')]),
]
CAPTION_SAMPLES = [
    (Z('Skincare serum', '护肤精华'),
     Z('Sold out 3 times. Back for 2 days only.', '断货 3 次。这次只回来 2 天。'),
     Z('The vitamin C serum everyone is fighting for is finally back in stock. Brighter skin in 7 days, light, never sticky. Last time it was gone in 48 hours.', '全网都在抢的维 C 精华终于补货了。7 天提亮，质地轻盈不黏腻。上一次 48 小时就卖光。'),
     Z('Tap "Shop now" before it sells out again. 20% off ends Sunday.', '趁还没再断货，点击"立即购买"。20% 折扣星期天截止。'),
     '#skincaremalaysia #vitaminc #backinstock #viralskincare'),
    (Z('Bubble tea shop', '奶茶店'),
     Z('Buy 1 Free 1. Only 2 days left.', '买一送一，只剩最后 2 天。'),
     Z('Every brown sugar boba, all day, until Sunday night. After that it goes back to full price, and you will wish you had come.', '黑糖珍珠奶茶全线、全天买一送一，到星期天晚上为止。之后恢复原价，到时候你会后悔没来。'),
     Z('Tag the friend who owes you a drink and come today.', '标记那个还欠你一杯的朋友，今天就来。'),
     '#bobamalaysia #buy1free1 #last2days #奶茶控'),
    (Z('Gym membership', '健身房会员'),
     Z('Why did 300 people join this gym in one week?', '为什么一个星期内有 300 人加入这家健身房？'),
     Z('First month RM1. No joining fee. A coach plans your first 4 weeks for you. Only 37 spots are left at this price.', '首月只要 RM1，免入会费，教练帮你规划头 4 个星期。这个价格只剩 37 个名额。'),
     Z('WhatsApp "RM1" now to lock your spot before midnight.', '现在就 WhatsApp "RM1"，午夜前锁定你的名额。'),
     '#gymmalaysia #rm1 #limitedspots #健身'),
]
FLOW_SAMPLES = [
    (Z('WhatsApp auto-reply', 'WhatsApp 自动回复'), [Z('Customer sends a message', '顾客发来信息'), Z('AI reads the question', 'AI 读懂问题'), Z('Replies with price and stock', '回复价格和库存'), Z('Hot lead? Alerts your sales team', '高意向顾客？通知销售团队')]),
    (Z('Lead follow-up', '潜在顾客跟进'), [Z('New lead from a Meta ad', 'Meta 广告带来新顾客'), Z('Saved to Google Sheets', '存进 Google 表格'), Z('Day 1: thank-you message', '第 1 天：感谢信息'), Z('Day 3: reminder with an offer', '第 3 天：附优惠的提醒')]),
    (Z('Post once, publish everywhere', '发一次，全平台发布'), [Z('Upload one video', '上传一支视频'), Z('AI writes each caption', 'AI 为各平台写文案'), Z('Posts to Facebook, Instagram and TikTok', '发布到 Facebook、Instagram 和 TikTok'), Z('Weekly results in one report', '每周成效汇成一份报告')]),
]
PLAN_SAMPLES = [
    (Z('Customer persona', '顾客画像'), [(Z('Who', '对象'), Z('Working mums, 28 to 40, Klang Valley', '28 至 40 岁的职场妈妈，巴生谷')), (Z('Problem', '痛点'), Z('No time to cook healthy dinners', '没时间煮健康的晚餐')), (Z('Where', '在哪里'), Z('Instagram Reels, Facebook groups', 'Instagram Reels、Facebook 群组')), (Z('Message', '信息'), Z('Dinner ready in 15 minutes', '15 分钟晚餐上桌'))]),
    (Z('7-day content calendar', '7 天内容日历'), [(Z('Mon', '周一'), Z('Behind the scenes video', '幕后花絮视频')), (Z('Wed', '周三'), Z('Customer story', '顾客故事')), (Z('Fri', '周五'), Z('Weekend promo post', '周末促销贴文')), (Z('Sun', '周日'), Z('Tips carousel', '实用贴士图集'))]),
    (Z('Ad campaign plan', '广告活动规划'), [(Z('Goal', '目标'), Z('100 WhatsApp leads a month', '每月 100 个 WhatsApp 询问')), (Z('Budget', '预算'), Z('RM50 a day on Meta', 'Meta 每天 RM50')), (Z('Test', '测试'), Z('3 videos x 2 audiences', '3 支视频 × 2 组受众')), (Z('Track', '追踪'), Z('CPL, CTR and ROAS weekly', '每周看 CPL、CTR 和 ROAS'))]),
]
POSTERS = [('poster-skin', Z('Luxury skincare launch', '高端护肤品上市海报'), Z('AI-made poster: a gold serum bottle with the headline Sold out 3 times', 'AI 制作的海报：金色精华瓶，标题为"断货 3 次"')),
           ('poster-boba', Z('Food & drink promotion', '餐饮促销海报'), Z('AI-made poster: bubble tea splash with Buy 1 Free 1, only 2 days left', 'AI 制作的海报：奶茶飞溅画面，买一送一只剩 2 天')),
           ('poster-gym', Z('Fitness campaign', '健身品牌海报'), Z('AI-made poster: athlete with chalk dust and the headline No more Mondays', 'AI 制作的海报：运动员与飞扬的镁粉，标题为 No more Mondays'))]
SITES = [('site-dining', Z('Fine-dining restaurant', '高级餐厅'), Z('Sample home page for a tasting-menu restaurant, dark with serif type', '品尝菜单餐厅的首页样本，深色配衬线字体')),
         ('site-villa', Z('Luxury property launch', '高端房产项目'), Z('Sample home page for a rainforest villa development', '雨林别墅项目的首页样本')),
         ('site-skin', Z('Skincare brand', '护肤品牌'), Z('Sample home page for a skincare brand in pink and wood tones', '粉色与木色系的护肤品牌首页样本'))]
FLOWS = [('flow-wa', Z('WhatsApp AI auto-reply', 'WhatsApp AI 自动回复'), Z('Sample system: an AI assistant answers a price question on WhatsApp and books the slot', '系统样本：AI 助理在 WhatsApp 回答价格问题并完成预约')),
         ('flow-book', Z('Online booking system', '线上预约系统'), Z('Sample system: a weekly booking calendar with automatic confirmations and reminders', '系统样本：每周预约日历，自动确认和提醒')),
         ('flow-mail', Z('Auto-send Gmail follow-up', '自动发送 Gmail 跟进'), Z('Sample system: a new lead triggers an AI-written email from Gmail, a CRM row and a team alert', '系统样本：新顾客触发 AI 撰写的 Gmail 邮件、CRM 记录和团队通知'))]
AV_ROWS = [('ai-video-1', 'UGC ads', 'Creator-style clips that feel native on TikTok and Reels.'),
           ('ai-video-2', 'AI short films', 'Story-led drama that holds attention to the end.'),
           ('ai-video-4', 'Outfit & background swap', 'Change the person, the outfit and the location, without a reshoot.'),
           ('ai-video-5', 'Product footage', 'Clean product shots from every angle, no studio needed.'),
           ('ai-video-6', 'Cinematic B-roll', 'Atmosphere shots of your shop and service, with sound.')]


def av_figs():
    return ''.join(f'''<figure class="sample" data-rv>{video9(k, t + " sample").replace(' data-rv', '')}<figcaption><b>{esc(t)}</b><span>{esc(d)}</span></figcaption></figure>''' for k, t, d in AV_ROWS)


def av_samples():
    return f'''    <section class="tile tile-dark" id="ai-video-types">
      <div class="wrap">
        {head('AI video comes in <span class="accent">many forms</span>', 'Samples', esc(Z('Every clip here was made with AI.', '这里每一支视频都是用 AI 做的。')))}
        <div class="samples">{av_figs()}</div>
      </div>
    </section>
'''


def _imgs(rows, cls):
    return f'<div class="smp-grid {cls}">' + ''.join(
        f'<figure class="smp-img" data-rv><img src="/assets/samples/{f}.webp" alt="{esc(alt)}" loading="lazy"><figcaption>{esc(t)}</figcaption></figure>' for f, t, alt in rows) + '</div>'


# Sample work and Scan Buddy copy are the same in every edition; only the money, places and hashtags change.
SG_COPY = [('Penang', 'Singapore', '槟城', '新加坡'), ('Klang Valley', 'Singapore', '巴生谷', '新加坡'),
           ('RM50 a day', 'S$20 a day', '每天 RM50', '每天 S$20'), ('#rm1', '#firstmonth', '#rm1', '#firstmonth'), ('RM1', 'S$1', 'RM1', 'S$1'),
           ('malaysia ', 'sg ', 'malaysia ', 'sg '),
           ('shops in Malaysia', 'shops in Singapore', '马来西亚店家', '新加坡店家'), ('Malaysian shops', 'Singapore shops', '马来西亚店家', '新加坡店家'),
           ('reviews in Malaysia?', 'reviews in Singapore?', '在马来西亚怎样', '在新加坡怎样'), ('Kuala Lumpur', 'Singapore', '吉隆坡', '新加坡')]


def sg_copy(s):
    """Singapore copy of a text already registered with Z(): the same swaps are applied to its Chinese."""
    from insights import PAIRS
    en, zh = s, PAIRS.get(' '.join(s.split()), s)
    for a, b, c, d in SG_COPY:
        en, zh = en.replace(a, b), zh.replace(c, d)
    return s if en == s else Z(en, zh)


def module_samples(rg=None):
    L = (lambda x: x) if (rg or MY) is MY else sg_copy   # sample prices, places and hashtags follow the edition
    lbl = {k: esc(v) for k, v in dict(prompt=Z('Prompt', '提示词'), hook=Z('Hook', '开头'), body=Z('Body', '内容'), cta=Z('CTA', '行动呼吁'), tags=Z('Hashtags', '话题标签')).items()}
    chat = '<div class="smp-grid g3">' + ''.join(
        f'''<div class="smp-card" data-rv><div class="smp-k">{tool}</div><h3 class="smp-t">{esc(t)}</h3>
          <div class="chat-q"><span>{lbl["prompt"]}</span><p>{esc(L(q))}</p></div><div class="chat-a">{"".join(f"<p>{esc(L(x))}</p>" for x in a)}</div></div>''' for tool, t, q, a in CHAT_SAMPLES) + '</div>'
    caps = '<div class="smp-grid g3">' + ''.join(
        f'''<div class="smp-card" data-rv><div class="smp-k">{esc(prod)}</div>
          <dl class="cap"><dt>{lbl["hook"]}</dt><dd class="cap-hook">{esc(L(h))}</dd><dt>{lbl["body"]}</dt><dd>{esc(L(b))}</dd><dt>{lbl["cta"]}</dt><dd>{esc(L(c))}</dd><dt>{lbl["tags"]}</dt><dd class="cap-tags">{L(Z(tags, tags))}</dd></dl></div>''' for prod, h, b, c, tags in CAPTION_SAMPLES) + '</div>'
    flows = '<div class="smp-grid g3">' + ''.join(
        f'''<div class="smp-card" data-rv><h3 class="smp-t">{esc(t)}</h3><ol class="flow">{"".join(f"<li>{esc(x)}</li>" for x in st)}</ol></div>''' for t, st in FLOW_SAMPLES) + '</div>'
    plans = '<div class="smp-grid g3">' + ''.join(
        f'''<div class="smp-card" data-rv><h3 class="smp-t">{esc(t)}</h3><dl class="kv">{"".join(f"<dt>{esc(k)}</dt><dd>{esc(L(v))}</dd>" for k, v in rows)}</dl></div>''' for t, rows in PLAN_SAMPLES) + '</div>'
    panels = [('s-tools', Z('AI tools', 'AI 工具'), chat), ('s-video', Z('AI video', 'AI 视频'), f'<div class="samples">{av_figs()}</div>'),
              ('s-graphics', Z('AI graphics', 'AI 设计'), _imgs(POSTERS, 'g3 posters')), ('s-web', Z('AI website', 'AI 网站'), _imgs(SITES, 'g3 sites')),
              ('s-captions', Z('AI captions', 'AI 文案'), caps), ('s-flow', Z('AI system flow', 'AI 自动化'), _imgs(FLOWS, 'g3 flowimgs')), ('s-marketing', Z('AI marketing', 'AI 营销'), plans)]
    return f'''    <section class="tile tile-dark" id="samples">
      <div class="wrap">
        {head(esc(Z('See what you will', '看看你将会')) + ' <span class="accent">' + esc(Z('make in class.', '在课堂上做出什么。')) + '</span>', esc(Z('Sample work', '作品样本')), esc(Z('Three samples from every module. All of it was made with AI.', '每个单元 3 个样本，全部用 AI 完成。')), style='margin-bottom:40px')}
{tabs('Sample work by module', panels)}
      </div>
    </section>
'''


# ------------------------------------------------ plans
# Scan Buddy yearly bonuses: what the yearly plan adds on top of the monthly plan. One source for the yearly plan
# card, the promo tiles beside it, the price card and the FAQ, in every edition (the Malay page passes its own text).
# No boost budget is promised anywhere ("promotes and boosts", no figure), and nothing is tied to reviews.
ICON_PATHS.update({
    'chat': 'M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20l1.3-5.1A8.4 8.4 0 1 1 21 11.5zM8.5 11.5h.01M12 11.5h.01M15.5 11.5h.01',
    'stand': 'M5 21h14M8.5 21l1.5-3.5h4l1.5 3.5M7 3h10a1 1 0 0 1 1 1v12.5a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zM9.5 6.5h2v2h-2zM13.5 6.5h1v1h-1zM9.5 11h1v1h-1zM13 10.5h1.5V12H13zM9.5 14.5h5',
})
# The drawings beside each yearly bonus: small line drawings, drawn here so no image is downloaded. .yp-a is the gold fill, .yp-r the red "live" dot.
YP_ART = {
    'stand': '<path d="M16 54h32M22 54l4-8h12l4 8"/><rect x="16" y="8" width="32" height="38" rx="5"/><rect class="yp-a" x="23" y="15" width="7" height="7" rx="1.5"/><rect class="yp-a" x="34" y="15" width="7" height="7" rx="1.5"/><rect class="yp-a" x="23" y="26" width="7" height="7" rx="1.5"/><path d="M35 27h2M39 31h2M35 32h1M24 39h16"/>',
    'video': '<rect x="7" y="24" width="36" height="26" rx="6"/><path d="M43 33l14-8v24l-14-8"/><circle class="yp-a" cx="17" cy="14" r="6"/><circle class="yp-a" cx="33" cy="13" r="7"/><circle class="yp-r" cx="16" cy="33" r="3"/><path d="M24 42h11"/>',
    'chat': '<path d="M12 10h26a6 6 0 0 1 6 6v12a6 6 0 0 1-6 6H24l-9 8v-8h-3a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6z"/><path class="yp-a" d="M34 40h-4l4-4h4a8 8 0 0 0 8-8v-4h6a6 6 0 0 1 6 6v8a6 6 0 0 1-6 6h-1v7l-8-7h-5z"/><path d="M16 22h.01M25 22h.01M34 22h.01"/>',
    'live': '<rect x="8" y="18" width="48" height="30" rx="6"/><path class="yp-a" d="M27 26l13 7-13 7z"/><path d="M22 56h20M32 48v8"/><circle class="yp-r" cx="49" cy="9" r="3.5"/><path d="M41 4a11 11 0 0 0 0 10M57 4a11 11 0 0 1 0 10"/>',
    'megaphone': '<path d="M9 28v9a3 3 0 0 0 3 3h8l20 11V14L20 25h-8a3 3 0 0 0-3 3z"/><path class="yp-a" d="M19 40l3 13h8l-3-9z"/><path d="M47 25a9 9 0 0 1 0 15M53 18a18 18 0 0 1 0 29"/>',
}
# The stand samples in the showcase (deploy/assets/sb/sb-stand-*.webp, 640x802). They are mockups: the middle of each
# stand shows the Scan Buddy logo, not a working QR, and the caption under the gallery says so. First = the big one.
SB_STANDS = [('food', Z('F&B', '餐饮'), Z('Sample Scan Buddy table QR stand for a restaurant, on a dining table beside a bowl of noodles and an iced tea', '餐饮店的 Scan Buddy 桌面二维码立牌样品，摆在餐桌上，旁边是一碗面和一杯冰茶')),
             ('beauty', Z('Beauty', '美容'), Z('Sample Scan Buddy table QR stand for a beauty salon, on a marble counter beside pink flowers', '美容院的 Scan Buddy 桌面二维码立牌样品，摆在大理石柜台上，旁边是粉色鲜花')),
             ('auto', Z('Auto service', '汽车服务'), Z('Sample Scan Buddy table QR stand for a car workshop, on the service counter beside a car key', '汽车维修店的 Scan Buddy 桌面二维码立牌样品，摆在服务柜台上，旁边是车钥匙')),
             ('spa', Z('Massage', '按摩'), Z('Sample Scan Buddy table QR stand for a massage and spa shop, on a wooden counter beside rolled towels', '按摩与水疗店的 Scan Buddy 桌面二维码立牌样品，摆在木柜台上，旁边是卷好的毛巾')),
             ('retail', Z('Retail', '零售'), Z('Sample Scan Buddy table QR stand for a retail shop, on the cashier counter beside a paper bag', '零售店的 Scan Buddy 桌面二维码立牌样品，摆在收银柜台上，旁边是纸袋'))]


def sb_bonus_text(rg=None):
    """English/Chinese strings for the yearly bonuses, for this edition. Singapore: the shoot is by arrangement
    (no free on-site promise there), and no ringgit or Malaysian place names."""
    rg = rg or MY
    shoot = (Z('A 30–60 second vertical video, filmed within 1 month of payment. Free on-site in KL and Selangor; other areas by arrangement.',
               '30–60 秒竖版短视频，付款后 1 个月内拍摄。吉隆坡和雪兰莪免费上门，其他地区另行安排。') if rg is MY else
             Z('A 30–60 second vertical video. Shoots in Singapore are by arrangement with our team.',
               '30–60 秒竖版短视频。新加坡的拍摄由我们的团队和你另行安排。'))
    return dict(
        all=Z('Everything in Monthly', '包含月付配套的全部功能'),
        best=Z('Best value', '最划算'),
        h=Z('Yearly bonuses', '年付专属福利'),
        items=[('chat', Z("Yearly members' WhatsApp Community", '年付会员 WhatsApp 社群'), Z('Hear about new features first and get invited to our livestreams.', '新功能抢先知道，直播也会第一时间通知你。')),
               ('live', Z('Live training sessions', '直播教学'), Z('Livestream guides that show you how to get more out of Scan Buddy.', '直播一步步教你，把 Scan Buddy 用得更好。')),
               ('stand', Z('5 table QR stands, free', '免费送 5 个桌面二维码立牌'), Z('Designed for your industry, ready for your tables and counter.', '按你的行业设计，摆在桌上和柜台，顾客一扫就行。')),
               ('video', Z('Free professional shop video shoot', '免费专业拍摄店铺视频') if rg is MY else Z('Professional shop video shoot', '专业拍摄店铺视频'), shoot),
               ('megaphone', Z('Free video promotion', '免费帮你推广视频'), Z("TCM posts and boosts your shop video on TCM's Facebook, Instagram and TikTok.", 'TCM 把你的店铺视频发到 TCM 的 Facebook、Instagram 和 TikTok，并投放推广。'))],
        note=Z('For the yearly plan only. Promotion helps more people see your shop; views and sales are not guaranteed.', '只限年付配套。推广能让更多人看到你的店，但不保证观看量或营业额。'),
        pk=Z('Yearly plan only', '年付专属'),
        sh=Z('Free with yearly: 5 table QR stands', '年付免费送 5 个桌面二维码立牌'),
        ss=Z('Designed for your industry: beauty, F&B, auto service, massage or retail.', '按你的行业设计：美容、餐饮、汽车服务、按摩、零售。'),
        stands=SB_STANDS,
        gal=Z('Sample stands for five industries', '五个行业的立牌样品'),
        cap=Z("Samples show the Scan Buddy logo. Your stands carry your shop's own QR code.", '样品上显示的是 Scan Buddy 标志，实际立牌会印上你店铺专属的二维码。'),
        sv=(Z('12 months on Monthly', '月付 12 个月'), Z('Yearly', '年付'), lambda amt: Z('You keep ' + amt + ' every year', '每年省下 ' + amt)))


def _yp(k):
    return f'<svg class="yp" viewBox="0 0 64 64" width="64" height="64" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{YP_ART[k]}</svg>'


def sb_bonus_html(t):
    """The gold bonus block inside the yearly plan card."""
    li = ''.join(f'<li>{_yp(ic)}<div><b>{esc(h)}</b><span>{esc(d)}</span></div></li>' for ic, h, d in t['items'])
    return f'''<div class="ybonus">
              <p class="ybonus-h">{icon('gift')}<span>{esc(t['h'])}</span></p>
              <ul class="ybonus-list">{li}</ul>
              <p class="ybonus-note">{esc(t['note'])}</p>
            </div>'''


def sb_save_html(t, rg):
    """The two bars in the yearly card: twelve monthly payments against one yearly payment, and what is saved."""
    SB, c = rg.sb, rg.cur
    full = 12 * SB['m']
    pct = round(100 * SB['y'] / full)
    return f'''<div class="ysave">
              <p class="ysave-r"><span>{esc(t['sv'][0])}</span><b>{c}{full:,}</b><i></i></p>
              <p class="ysave-r ysave-y"><span>{esc(t['sv'][1])}</span><b>{c}{SB['yf']}</b><i style="width:{pct}%"></i></p>
              <p class="ysave-f">{esc(t['sv'][2](c + str(SB['save'])))}</p>
            </div>'''


def sb_stands_html(t):
    """The stand showcase that sits under the monthly card (between the two cards on a phone): what a yearly member
    gets, shown as photos."""
    gal = ''.join(f'<li><img src="/assets/sb/sb-stand-{k}.webp" alt="{esc(alt)}" width="640" height="802" loading="lazy" decoding="async"><span aria-hidden="true">{esc(l)}</span></li>' for k, l, alt in t['stands'])
    return f'''<div class="ystand" data-rv>
            <div class="ystand-top"><p class="ystand-k">{STAR}{esc(t['pk'])}</p>
            <h3 class="ystand-h">{esc(t['sh'])}</h3>
            <p class="ystand-s">{esc(t['ss'])}</p></div>
            <ul class="ystand-gal" aria-label="{esc(t['gal'])}">{gal}</ul>
            <p class="ystand-cap">{esc(t['cap'])}</p>
          </div>'''


STAR = '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/></svg>'


def price_plan(name, price, unit, note, feats, msg, label, flag='', best=False, pay='', cls='', rg=None, lead='', extra='', ribbon='', pre=''):
    rg = rg or MY
    href = rg.link(pay, msg)
    track = rg.track(pay)
    secure = _secure(rg, pay) if rg.pay.get(pay) or rg is not MY or pay in AC_KEYS else ''
    fl = f'<span class="plan-flag">{esc(flag)}</span>' if flag else ''
    rib = f'<span class="plan-rib">{STAR}{esc(ribbon)}</span>' if ribbon else ''
    return f'''<div class="plan{' plan-best' if best else ''}{' ' + cls if cls else ''}" data-rv>{rib}
            <div class="plan-top"><span class="plan-name">{esc(name)}</span>{fl}</div>{f'<p class="pc-for">{esc(lead)}</p>' if lead else ''}
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span>{price}<span class="plan-unit">{esc(unit)}</span></div>
            <p class="plan-note">{note}</p>{pre}
            {ticks(feats)}{extra}
            <a class="btn {'btn-primary' if best else 'btn-ghost'}" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(label)}</a>{secure}
          </div>'''


AC_KEYS = ('ac_m', 'ac_y', 'mc')   # payment keys of the three public academy plans, in card order
AC_PAY_NAMES = {'ac_m': ('the Monthly plan', '月付配套'), 'ac_y': ('the Annual plan', '年付配套'), 'mc': ('the Masterclass', '大师班')}


def ac_pay(rg):
    """How the academy plans are paid in this edition: (English, Chinese) sentence parts naming the plans with card checkout,
    or None when every academy plan has a Stripe link (all card) or none has (all WhatsApp)."""
    card = [k for k in AC_KEYS if rg.pay.get(k)]
    if not card or len(card) == len(AC_KEYS):
        return None
    def join(names, sep, last):
        return names[0] if len(names) == 1 else sep.join(names[:-1]) + last + names[-1]
    en = join([AC_PAY_NAMES[k][0] for k in card], ', ', ' and ')
    zh = join([AC_PAY_NAMES[k][1] for k in card], '、', '和')
    return en[0].upper() + en[1:] + (' is' if len(card) == 1 else ' are'), zh


def ac_all_card(rg):
    return all(rg.pay.get(k) for k in AC_KEYS)


def join_steps(rg=None):
    """The three steps under the academy plan cards: choose, pay, sign in to the academy."""
    rg = rg or MY
    s_en, s_zh = (', in S$', '，以新币计算') if rg is SG else ('', '')
    if ac_all_card(rg):
        pay = (Z('Pay by card', '刷卡付款'), Z('Credit or debit card, processed securely by Stripe' + s_en + '.', '信用卡或扣账卡，由 Stripe 安全处理' + s_zh + '。'))
    elif ac_pay(rg):
        en, zh = ac_pay(rg)
        pay = (Z('Pay by card or on WhatsApp', '刷卡或通过 WhatsApp 付款'),
               Z(en + ' paid by card through Stripe' + s_en + '. For the other plans, the button opens WhatsApp and our team arranges payment with you.',
                 zh + '通过 Stripe 刷卡付款' + s_zh + '。其他配套的按钮会打开 WhatsApp，由我们的团队和你安排付款。'))
    else:
        pay = (Z('Pay on WhatsApp', '通过 WhatsApp 付款'), Z('The button opens WhatsApp with your plan already written, and our team arranges payment with you' + s_en + '.', '按钮会打开 WhatsApp，配套内容已经帮你写好，由我们的团队和你安排付款' + s_zh + '。'))
    rows = [(Z('Choose your plan', '选择配套'), Z('Monthly, Annual or Masterclass. Tap the button on the plan you want.', '月付、年付或大师班，点击你要的配套按钮。')),
            pay,
            (Z('Sign in to the academy', '登入学院'),
             Z('Go to ' + ACADEMY_HOST + ' and sign in with the email you paid with (paid on WhatsApp? use the email you gave our team). We email you a 6-digit sign-in code, so there is no password to remember. Annual and Masterclass students also get their Scan Buddy invitation.',
               '前往 ' + ACADEMY_HOST + '，用你付款时的电邮登入（通过 WhatsApp 付款的，请用你给我们团队的电邮）。我们会把 6 位数登入码发到你的电邮，不用记密码。年付和大师班学员还会收到 Scan Buddy 邀请。'))]
    li = ''.join(f'<li data-rv><b>{i}</b><div><strong>{esc(t)}</strong><span>{esc(d)}</span></div></li>' for i, (t, d) in enumerate(rows, 1))
    return f'<ol class="join">{li}</ol>'


def plans_terms(rg, privacy=False, academy=False):
    """The small line under the plan cards: how payment works, Terms, and the customer portal.
    academy: the line sits under the academy plans (Monthly, Annual, Masterclass), where some plans may still be paid on WhatsApp."""
    pv = f' · <a href="/privacy">{esc(Z("Privacy", "隐私"))}</a>' if privacy else ''
    terms = f'<a href="/terms">{esc(Z("Terms", "条款"))}</a>{pv}'
    portal = f' · <a href="{PORTAL}" target="_blank" rel="noopener">{esc(Z("Manage my subscription", "管理我的订阅"))}</a>'
    cur_en, cur_zh = ('Prices in Singapore dollars · ', '价格以新加坡元计算 · ') if rg is SG else ('', '')
    if academy and not ac_all_card(rg):
        if ac_pay(rg):
            en, zh = ac_pay(rg)
            lead = Z(cur_en + en + ' paid by card through Stripe · The other buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·',
                     cur_zh + zh + '通过 Stripe 刷卡付款 · 其他按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·')
            return f'<p class="plans-terms" data-rv>{esc(lead)} {terms}{portal}</p>'
        lead = Z(cur_en + 'The buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', cur_zh + '按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·')
        return f'<p class="plans-terms" data-rv>{esc(lead)} {terms}</p>'
    if rg is MY or rg.paid:
        lead = Z('Secure payment by Stripe · Cancel subscriptions anytime ·', '由 Stripe 安全付款 · 订阅随时可取消 ·') if rg is MY else Z('Secure payment by Stripe, in Singapore dollars · Cancel subscriptions anytime ·', '由 Stripe 安全付款，以新加坡元计算 · 订阅随时可取消 ·')
        return f'<p class="plans-terms" data-rv>{esc(lead)} {terms}{portal}</p>'
    lead = Z('Prices in Singapore dollars · The buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '价格以新加坡元计算 · 按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·')
    return f'<p class="plans-terms" data-rv>{esc(lead)} {terms}</p>'


SB_REFERRAL_URL = 'https://scan.topcreationmedia.com/merchant/referral'   # the merchant's own referral link (sign-in first)


def sb_refer_html(t):
    """Wide referral banner under the Scan Buddy plan cards: refer a shop to the yearly plan, get one more year free.
    TCM gradient with a red outline. t: title, body, eg, btn (already in the page language)."""
    return f'''<div class="sb-refer" data-rv data-testid="sb-refer">
          <span class="sb-refer-ic" aria-hidden="true">{icon('gift')}</span>
          <div class="sb-refer-tx"><b>{esc(t['title'])}</b><span>{esc(t['body'])}</span><small>{esc(t['eg'])}</small></div>
          <a class="btn btn-sm" href="{SB_REFERRAL_URL}" target="_blank" rel="noopener">{esc(t['btn'])}</a>
        </div>'''


def sb_refer_text(rg):
    c, y = rg.cur, rg.sb['yf']
    return dict(title=Z('Refer a shop to Yearly, get 2 months free', '推荐朋友订阅年付，你免费多用 2 个月'),
                body=Z(f'Already using Scan Buddy? Every shop owner you refer who subscribes to the {c}{y} yearly plan gives you 2 more months of Scan Buddy, free. Refer more shops, get more months. Your referral link is in your Scan Buddy portal.',
                       f'已经在用 Scan Buddy？你推荐的老板每订阅一个 {c}{y} 年付配套，你的 Scan Buddy 就免费多用 2 个月。推荐越多，送越多。推荐链接在你的 Scan Buddy 商家后台。'),
                eg=Z('Example: Shop A refers Shops B and C. Both subscribe yearly, Shop A gets 4 months free.', '例子：A 店推荐了 B 店和 C 店，两家都订阅年付，A 店就免费多用 4 个月。'),
                btn=Z('Get my referral link', '拿我的推荐链接'))


def sb_plans_inner(rg, swap=False):
    """Everything inside the Scan Buddy plans section: heading, the big per-month price, the plan cards and the
    lines under them. swap: the Singapore version carried (inert) on a Malaysian page, for site.js to swap in."""
    SB = rg.sb
    # The QR image is a static file (deploy/assets/scanbuddy-qr.svg) that opens SB_REGISTER_URL; regenerate it if the link changes.
    qr = '<img src="/assets/scanbuddy-qr.svg" alt="' + esc(Z('QR code that opens Scan Buddy', '打开 Scan Buddy 的二维码')) + '" width="132" height="132" loading="lazy">'
    feats = [Z('Google and Facebook reviews', 'Google 和 Facebook 评价'), Z('Dianping (大众点评) reviews', '大众点评评价'), Z('Xiaohongshu posts', '小红书笔记'),
             Z('Instagram Story and TikTok posts', 'Instagram 限时动态和 TikTok 贴文'),
             Z('Follow buttons: Facebook, Instagram, TikTok, Xiaohongshu', '一键关注：Facebook、Instagram、TikTok、小红书'), Z('Membership stamp card and birthday offers', '会员集章卡与生日优惠'),
             Z('AI writes reviews in 4 languages', 'AI 用 4 种语言写评价'), Z('Scan tracking', '扫码数据追踪')]
    bt = sb_bonus_text(rg)
    yearly = dict(extra=sb_bonus_html(bt), pre='\n            ' + sb_save_html(bt, rg), ribbon=bt['best'], cls='plan-y')
    per = round(SB['y'] / 12)
    mid = '\n          ' + sb_stands_html(bt) + '\n          '   # the stand showcase goes between the two cards (CSS puts it under Monthly on a desktop)
    if rg is MY:
        sec_head = head(esc(Z('Launch price.', '开业价。')) + ' <span class="accent">' + esc(Z('Locked for the first ' + str(SB['launch']) + ' shops.', '前 ' + str(SB['launch']) + ' 家店锁定。')) + '</span>', esc(Z('Scan Buddy plans', 'Scan Buddy 配套')), esc(Z('The first ' + str(SB['launch']) + ' shops that subscribe keep this price for as long as their subscription stays active.', '前 ' + str(SB['launch']) + ' 家订阅的店，只要订阅不中断，就一直保持这个价格。')))
        cards = (price_plan(Z('Monthly', '月付'), SB['m'], Z('/month', '/月'), esc(Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。')), feats, SB_M, Z('Start monthly', '开始月付'), flag=Z('Launch price', '开业价'), pay='sb_m', cls='plan-m')
                 + mid + price_plan(Z('Yearly', '年付'), SB['yf'], Z('/year', '/年'), esc(Z('About RM' + str(per) + ' a month.', '约每月 RM' + str(per) + '。')) + f' <s>RM{SB["full"]}</s>', [bt['all']], SB_Y, Z('Subscribe yearly', '订阅年付'), flag=Z('Save RM' + str(SB['save']) + ' (' + str(SB['pct']) + '%)', '省 RM' + str(SB['save']) + '（' + str(SB['pct']) + '%）'), best=True, pay='sb_y', **yearly))
    else:
        sec_head = head(esc(Z('Simple pricing,', '价格简单，')) + ' <span class="accent">' + esc(Z('in Singapore dollars.', '以新加坡元计算。')) + '</span>', esc(Z('Scan Buddy plans', 'Scan Buddy 配套')), esc(Z('Every feature is in both plans. Pay yearly to pay less and get the yearly bonuses.', '两个配套都包含全部功能。年付更省，还有年付专属福利。')))
        cards = (price_plan(Z('Monthly', '月付'), SB['m'], Z('/month', '/月'), esc(Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。')), feats, rg.msg['sb_m'], Z('Start monthly', '开始月付'), pay='sb_m', cls='plan-m', rg=rg)
                 + mid + price_plan(Z('Yearly', '年付'), SB['yf'], Z('/year', '/年'), esc(Z('About S$' + str(SB['per']) + ' a month.', '约每月 S$' + str(SB['per']) + '。')), [bt['all']], rg.msg['sb_y'], Z('Subscribe yearly', '订阅年付'), flag=Z('Save S$' + str(SB['save']), '省 S$' + str(SB['save'])), best=True, pay='sb_y', **yearly, rg=rg))
    inc = ac_sb_line(rg)
    return f'''{sb_sg_note() if swap else ''}
        {sec_head}
        {sb_value(rg, count=not swap)}
        <div class="plans plans-y seq">
          {cards}
        </div>
        {sb_refer_html(sb_refer_text(rg))}
        {plans_terms(rg)}
        <div class="apply"{'' if swap else ' data-rv'}>
          <div class="apply-qr">{qr}</div>
          <div><b>{esc(Z('Apply as a merchant', '申请成为商家'))}</b><span>{esc(Z('Already have your invite code? Scan the QR code or tap the button to create your Scan Buddy account.', '已经有邀请码？扫描二维码或点击按钮，建立你的 Scan Buddy 账户。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="{SB_REGISTER_URL}" target="_blank" rel="noopener">{esc(Z('Register your shop', '登记你的店'))}</a>
        </div>
        <div class="offer"{'' if swap else ' data-rv'}>
          <div><b>{esc(Z('Want the courses too?', '也想学课程？'))}</b><span>{esc(inc)}</span></div>
          <a class="btn btn-ghost btn-sm" href="{rg.pre}/membership#plans">{esc(Z('See academy plans', '查看学院配套'))}</a>
        </div>'''


def sb_plans(rg=None):
    rg = rg or MY
    tpl = sb_sg_tpl('sb-plans-in', f'<div class="wrap sbp-in sbp-in-sg" id="sb-plans-in">{sb_plans_inner(SG, swap=True)}\n      </div>') if rg is MY else ''
    return f'''    <section class="tile tile-dark" id="plans">
      <div class="wrap sbp-in" id="sb-plans-in">
        {sb_plans_inner(rg)}
      </div>{tpl}
    </section>
'''


def tool_extra(key):
    return sb_plans() if key == 'scan-buddy' else av_samples()


# ------------------------------------------------ TCM Academy plans: Monthly, Annual, Masterclass
AC_NAMES = dict(ac_m=Z('TCM Academy Monthly', 'TCM 学院月付'), ac_y=Z('TCM Academy Annual', 'TCM 学院年付'), mc=Z('TCM Masterclass', 'TCM 大师班'))
AC_LIVE = Z('Monthly Live & Q&A', '每月直播与问答')
AC_LANG = Z('Multilingual courses: 华文 · English · Bahasa Melayu', '多语言课程：华文 · English · Bahasa Melayu')
AC_M_FEATS = [Z('Progressive course unlock: new stages open month by month', '课程逐步解锁：每月开放新的课程阶段'), AC_LIVE, AC_LANG, Z('Learning materials', '学习资料')]
AC_Y_FEATS = [Z('Instant full course access', '马上开放全部课程'), Z('All course replays', '全部课程回放'), AC_LIVE, AC_LANG,
              Z('All eligible learning materials', '所有适用的学习资料'), Z('12 months complimentary Scan Buddy', '免费使用 Scan Buddy 12 个月')]
AC_NO_SB = Z('No Scan Buddy', '不含 Scan Buddy')


def mc_where(rg):
    """'2 offline classes within one month, held in Malaysia' (or Singapore): each edition's students are taught in their own country."""
    en, zh = rg.where
    return Z('2 offline classes within one month, held in ' + en, '一个月内 2 堂线下课，在' + zh + '上课')


def mc_feats(rg):
    return [mc_where(rg), Z('6 months full course access', '6 个月全部课程开放'), AC_LIVE, Z('All eligible course materials', '所有适用的课程资料'),
            Z('6 months complimentary Scan Buddy', '免费使用 Scan Buddy 6 个月')]


def ac_save(rg):
    """'Save RM500': the Annual plan against 12 monthly payments."""
    return Z('Save ' + rg.cur + rg.ac['save'], '省 ' + rg.cur + rg.ac['save'])


def zh_of(en):
    """The Chinese registered with Z() for an English text, to build a longer Chinese sentence from it."""
    from insights import PAIRS
    return PAIRS[' '.join(en.split())]


def ac_sb_line(rg):
    """One sentence for the Scan Buddy pages: which academy plans include Scan Buddy, and for how long."""
    A, c = rg.ac, rg.cur
    return Z('Scan Buddy is included free with the TCM Academy Annual plan (12 months, ' + c + A['ytotal'] + ' a year) and the TCM Masterclass (6 months, ' + c + A['mc'] + ', one payment).',
             'TCM 学院年付配套（每年 ' + c + A['ytotal'] + '）包含 12 个月免费 Scan Buddy；TCM 大师班（' + c + A['mc'] + '，一次付清）包含 6 个月。')


def _secure(rg, pay, cls=''):
    """The small line under a plan button: card checkout by Stripe, or WhatsApp while that plan has no payment link."""
    t = Z('Secure checkout by Stripe', '由 Stripe 安全付款') if rg.pay.get(pay) else Z('Opens WhatsApp to arrange payment', '打开 WhatsApp 安排付款')
    return f'<p class="plan-secure{" " + cls if cls else ""}">{esc(t)}</p>'


def _btn(rg, pay, label, cls):
    return f'<a class="btn {cls}" href="{rg.link(pay, rg.msg[pay])}" onclick="{rg.track(pay)}" target="_blank" rel="noopener">{esc(label)}</a>'


def plan_cards(rg):
    """Monthly, Annual (the best value, in the middle) and Masterclass side by side."""
    A = rg.ac
    no_sb = f'<p class="pc-not">{esc(AC_NO_SB)}</p>'
    monthly = price_plan(Z('Monthly', '月付'), A['m'], Z('/month', '/月'), esc(Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。')), AC_M_FEATS, rg.msg['ac_m'],
                         Z('Start monthly', '开始月付'), pay='ac_m', cls='pc pc-m', rg=rg, extra=no_sb,
                         lead=Z('Start small: new course stages unlock as you keep paying, month by month.', '轻松开始：持续付款，新的课程阶段就逐月解锁。'))
    annual = price_plan(Z('Annual', '年付'), A['ytotal'], Z('/year', '/年'), esc(Z('Billed yearly. 12 monthly payments would be ' + rg.cur + A['full'] + '.', '按年付款。12 次月付合计 ' + rg.cur + A['full'] + '。')),
                        AC_Y_FEATS, rg.msg['ac_y'], Z('Unlock all courses', '马上解锁全部课程'), flag=ac_save(rg), best=True, ribbon=Z('Best value', '最划算'),
                        pay='ac_y', cls='pc pc-y', rg=rg, lead=Z('Unlock all courses instantly.', '马上解锁全部课程。'))
    master = price_plan(Z('Masterclass', '大师班'), A['mc'], Z('one-time', '一次付清'), esc(Z('One payment. 6 months of full access.', '一次付清，6 个月全部课程开放。')), mc_feats(rg), rg.msg['mc'],
                        Z('Join the Masterclass', '报名大师班'), flag=Z('In person', '线下上课'), pay='mc', cls='plan-live pc pc-mc', rg=rg,
                        lead=Z('Learn in person with a trainer, then keep going online.', '跟着导师线下上课，之后继续线上学习。'))
    return f'''<div class="plans three">
          {monthly}
          {annual}
          {master}
        </div>'''


CMP_IC = {
    'tool': '<path d="M12 3l2.4 4.9 5.4.8-3.9 3.8.9 5.4-4.8-2.5-4.8 2.5.9-5.4L4.2 8.7l5.4-.8z"/>',
    'play': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5l5 2.5-5 2.5z"/>',
    'live': '<circle cx="12" cy="12" r="2.5"/><path d="M7.5 7.5a6.4 6.4 0 000 9M16.5 7.5a6.4 6.4 0 010 9M4.6 4.6a10.5 10.5 0 000 14.8M19.4 4.6a10.5 10.5 0 010 14.8"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    'class': '<path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.5V16c0 1.4 2.2 3 5 3s5-1.6 5-3v-4.5"/>',
}


def compare_table(rg=None):
    """Monthly, Masterclass and Annual compared. Annual sits in the highlighted right-hand column: it is the best value."""
    rg = rg or MY
    A, c = rg.ac, rg.cur
    def ic(k):
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{CMP_IC[k]}</svg>'
    yes = f'<span class="cx-y" role="img" aria-label="{esc(Z("Included", "包含"))}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'
    no = f'<span class="cx-n" role="img" aria-label="{esc(Z("Not included", "不包含"))}"></span>'
    def val(v):
        return yes if v is True else no if v is False else f'<span class="cx-t">{esc(v)}</span>'
    # (icon, label, Monthly, Masterclass, Annual)
    rows = [
        ('play', Z('Course access', '课程开放'), Z('Unlocks month by month', '逐月解锁'), Z('All courses, 6 months', '全部课程，6 个月'), Z('All courses, instantly', '全部课程，马上开放')),
        ('live', AC_LIVE, True, True, True),
        ('doc', Z('Learning materials', '学习资料'), True, True, True),
        ('tool', Z('Complimentary Scan Buddy', '免费 Scan Buddy'), False, Z('6 months', '6 个月'), Z('12 months', '12 个月')),
        ('class', Z('Offline classes with a trainer', '导师线下授课'), False, Z('2 within one month', '一个月内 2 堂'), False),
    ]
    def cells(a, b, d):
        return ''.join(f'<div class="cx-cell{cl}">{val(v)}</div>' for v, cl in ((a, ''), (b, ' cx-memcell'), (d, ' cx-livecell')))
    body = ''.join(f'<div class="cx-row{" cx-only" if [a, b, d].count(False) == 2 else ""}"><div class="cx-label"><i>{ic(k)}</i>{esc(t)}</div>{cells(a, b, d)}</div>' for k, t, a, b, d in rows)
    for _p in (c + str(A['m']), c + A['mc'], c + A['ytotal']):
        Z(_p, _p)   # a price is the same in Chinese
    intro = Z('All three include the Monthly Live & Q&A. Annual unlocks every course on day one. The Masterclass adds 2 offline classes with a trainer in ' + rg.where[0] + '.',
              '三个配套都包含每月直播与问答。年付第一天就开放全部课程。大师班多了 2 堂在' + rg.where[1] + '由导师授课的线下课。')
    return f'''<div class="cx cx3" data-rv>
          <div class="cx-head">
            <div class="cx-intro"><b>{esc(Z('What is the difference?', '有什么不同？'))}</b><span>{esc(intro)}</span></div>
            <div class="cx-col"><small>{esc(Z('Monthly', '月付'))}</small><b>{esc(Z('Step by step', '一步步来'))}</b><span>{esc(Z('Courses unlock month by month', '课程逐月解锁'))}</span></div>
            <div class="cx-col cx-memhead"><small>{esc(Z('Masterclass', '大师班'))}</small><b>{esc(Z('In person', '线下上课'))}</b><span>{esc(Z('2 offline classes, then 6 months online', '2 堂线下课，接着 6 个月线上'))}</span></div>
            <div class="cx-col cx-livehead"><em>{esc(Z('Best value', '最划算'))}</em><small>{esc(Z('Annual', '年付'))}</small><b>{esc(Z('Everything, instantly', '全部马上开放'))}</b><span>{esc(Z('Every course from day one, plus Scan Buddy', '第一天就开放全部课程，加上 Scan Buddy'))}</span></div>
          </div>
          {body}
          <div class="cx-row cx-price"><div class="cx-label">{esc(Z('Price', '价格'))}</div><div class="cx-cell"><b>{c}{A['m']}</b><span>{esc(Z('a month', '每月'))}</span><small>{esc(Z('cancel anytime', '随时可取消'))}</small></div><div class="cx-cell cx-memcell"><b>{c}{A['mc']}</b><span>{esc(Z('one payment', '一次付清'))}</span><small>{esc(Z('6 months of access', '6 个月课程开放'))}</small></div><div class="cx-cell cx-livecell"><b>{c}{A['ytotal']}</b><span>{esc(Z('a year', '每年'))}</span><small>{esc(ac_save(rg))}</small></div></div>
          <div class="cx-row cx-cta"><div class="cx-label"></div><div class="cx-cell">{_btn(rg, 'ac_m', Z('Start monthly', '开始月付'), 'btn-ghost btn-sm')}</div><div class="cx-cell cx-memcell">{_btn(rg, 'mc', Z('Join the Masterclass', '报名大师班'), 'btn-ghost btn-sm')}</div><div class="cx-cell cx-livecell">{_btn(rg, 'ac_y', Z('Unlock all courses', '马上解锁全部课程'), 'btn-primary btn-sm cx-livebtn')}</div></div>
        </div>'''


def learn_ways(rg=None):
    """AI Academy and Marketing Academy pages: the three ways to learn, with a one-line answer to "which should I choose?"."""
    rg = rg or MY
    A = rg.ac
    def card(cls, name, flag, pick, price, unit, note, feats, cta):
        return f'''<div class="plan pk {cls}" data-plan="{cls.split()[0][3:]}" data-rv>
            <div class="plan-top"><span class="plan-name">{esc(name)}</span><span class="plan-flag">{esc(flag)}</span></div>
            <p class="pk-pick">{esc(pick)}</p>
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span>{price}<span class="plan-unit">{esc(unit)}</span></div>
            <p class="plan-note">{esc(note)}</p>
            {ticks(feats)}
            {cta}
          </div>'''
    mf = mc_feats(rg)
    cards = [
        card('pk-m', Z('Monthly', '月付'), Z('Start small', '轻松开始'), Z('Choose this to learn step by step, month by month.', '想一个月一个月慢慢学，选这个。'), A['m'], Z('/month', '/月'),
             Z('New course stages unlock month by month. No Scan Buddy.', '课程每月逐步解锁。不含 Scan Buddy。'), AC_M_FEATS[:3],
             _btn(rg, 'ac_m', Z('Start monthly', '开始月付'), 'btn-ghost') + _secure(rg, 'ac_m')),
        card('pk-y plan-best', Z('Annual', '年付'), Z('Best value', '最划算'), Z('Choose this to unlock every course today.', '想今天就解锁全部课程，选这个。'), A['ytotal'], Z('/year', '/年'),
             Z('Save ' + rg.cur + A['save'] + ' against 12 monthly payments.', '比 12 次月付省 ' + rg.cur + A['save'] + '。'), [AC_Y_FEATS[0], AC_Y_FEATS[1], AC_Y_FEATS[5]],
             _btn(rg, 'ac_y', Z('Unlock all courses', '马上解锁全部课程'), 'btn-primary') + _secure(rg, 'ac_y')),
        card('pk-mc plan-live', Z('Masterclass', '大师班'), Z('In person', '线下上课'), Z('Choose this to learn in person with a trainer.', '想跟着导师线下上课，选这个。'), A['mc'], Z('one-time', '一次付清'),
             Z('One payment. 6 months of full access.', '一次付清，6 个月全部课程开放。'), [mf[0], mf[1], mf[4]],
             _btn(rg, 'mc', Z('Join the Masterclass', '报名大师班'), 'btn-primary') + _secure(rg, 'mc')),
    ]
    return f'''    <section class="tile tile-dark" id="ways">
      <div class="wrap">
        {head(esc(Z('Which one', '哪一个')) + ' <span class="accent">' + esc(Z('should I choose?', '适合我？')) + '</span>', esc(Z('Three ways to learn', '三种学习方式')), esc(Z('Every plan includes the Monthly Live & Q&A. The Annual plan unlocks every course instantly.', '每个配套都包含每月直播与问答。年付配套马上解锁全部课程。')))}
        <div class="plans three pks seq">
          {cards[0]}
          {cards[1]}
          {cards[2]}
        </div>
        {refer_box(rg)}
        {plans_terms(rg, academy=True)}
      </div>
    </section>'''


def academy_faq(rg=None):
    """The academy plan questions, for the plans page of each edition."""
    rg = rg or MY
    A, c = rg.ac, rg.cur
    where_en, where_zh = rg.where
    return [
        (Z('What plans does the TCM Academy have?', 'TCM 学院有哪些配套？'),
         Z('Three. Monthly (' + c + str(A['m']) + ' a month): new course stages unlock as you keep paying, month by month, with the Monthly Live & Q&A, multilingual courses (华文, English and Bahasa Melayu) and learning materials. Scan Buddy is not included. '
           'Annual (' + c + A['ytotal'] + ' a year): every course unlocked instantly, all course replays, the Monthly Live & Q&A, multilingual courses, all eligible learning materials and 12 months of complimentary Scan Buddy. '
           'Masterclass (' + c + A['mc'] + ', one payment): 2 offline classes within one month, held in ' + where_en + ', 6 months of full course access, the Monthly Live & Q&A, all eligible course materials and 6 months of complimentary Scan Buddy.',
           '三个。月付（每月 ' + c + str(A['m']) + '）：持续付款，新的课程阶段逐月解锁，包含每月直播与问答、多语言课程（华文、English 和 Bahasa Melayu）和学习资料，不含 Scan Buddy。'
           '年付（每年 ' + c + A['ytotal'] + '）：马上开放全部课程、全部课程回放、每月直播与问答、多语言课程、所有适用的学习资料，以及 12 个月免费 Scan Buddy。'
           '大师班（' + c + A['mc'] + '，一次付清）：一个月内 2 堂线下课（在' + where_zh + '上课）、6 个月全部课程开放、每月直播与问答、所有适用的课程资料，以及 6 个月免费 Scan Buddy。')),
        (Z('Does the Monthly plan open every course on day one?', '月付配套第一天就能看全部课程吗？'),
         Z('No. On the Monthly plan, new course stages unlock month by month as you keep paying. If you want every course from day one, choose the Annual plan: it unlocks all courses instantly, and ' + c + A['ytotal'] + ' a year costs less than 12 monthly payments (' + c + A['full'] + ').',
           '不能。月付配套是持续付款、逐月解锁新的课程阶段。想第一天就看全部课程，就选年付配套：马上解锁全部课程，而且每年 ' + c + A['ytotal'] + '，比 12 次月付（' + c + A['full'] + '）更省。')),
        (Z('Which plan should I choose?', '我该选哪一个配套？'),
         Z('Choose Monthly to start small and learn step by step. Choose Annual for the best value: every course unlocked instantly, all replays and 12 months of Scan Buddy for your shop. Choose the Masterclass to learn in person with a trainer: 2 offline classes within one month, then 6 months of full course access.',
           '想轻松开始、一步步学，选月付。想要最划算的，选年付：马上解锁全部课程、全部回放，还有 12 个月 Scan Buddy 给你的店用。想跟着导师线下上课，选大师班：一个月内 2 堂线下课，接着 6 个月全部课程开放。')),
        (Z('How do I log in after I pay?', '付款后怎么登入？'),
         Z('Go to ' + ACADEMY_HOST + ' and sign in with the email you used to pay; if you paid through WhatsApp, use the email you gave our team. We email you a 6-digit sign-in code, so there is no password to remember. Annual and Masterclass students also receive their Scan Buddy invitation. Need help? WhatsApp us and we will help you get in.',
           '前往 ' + ACADEMY_HOST + '，用你付款时的电邮登入；如果是通过 WhatsApp 付款，请用你给我们团队的电邮。我们会把 6 位数登入码发到你的电邮，不用记密码。年付和大师班学员还会收到 Scan Buddy 邀请。需要帮忙？WhatsApp 我们，我们会协助你登入。')),
        (Z('Can I cancel anytime?', '可以随时取消吗？'),
         Z('Yes. The Monthly and Annual plans have no lock-in and no cancellation fee, and you keep access until the end of the month or year you have paid for. The Masterclass is a single payment, not a subscription.',
           '可以。月付和年付配套都没有绑约，也没有取消费用，已付款的月份或年份结束前仍可继续使用。大师班是一次付清，不是订阅。')),
        (Z('Where are the Masterclass offline classes held?', '大师班的线下课在哪里上？'),
         Z('In Singapore, for students in Singapore. The 2 offline classes take place within one month. We share the venue and the dates on WhatsApp and confirm them with you before you pay.',
           '新加坡的学员在新加坡上课。2 堂线下课在一个月内完成。上课地点和日期会通过 WhatsApp 告诉你，并在你付款前和你确认。') if rg is SG else
         Z('In Malaysia. The 2 offline classes take place within one month. WhatsApp us for the next class dates.', '在马来西亚上课。2 堂线下课在一个月内完成。下一期的上课日期请 WhatsApp 我们。')),
        (Z('What happens after the 6 months of the Masterclass?', '大师班的 6 个月结束后呢？'),
         Z('Your 6 months of full course access and complimentary Scan Buddy come to an end. To keep learning online, continue with the Monthly plan (' + c + str(A['m']) + ' a month) or the Annual plan (' + c + A['ytotal'] + ' a year).',
           '6 个月的全部课程开放和免费 Scan Buddy 会结束。想继续线上学习，可以选月付配套（每月 ' + c + str(A['m']) + '）或年付配套（每年 ' + c + A['ytotal'] + '）。')),
    ]


# Referral offer under the plan cards (owner's rule, no cash): 3 friends on the same plan make yours free.
REFER_COND_ZH = '朋友必须成功付款：月付在朋友付完第一个月后才计算，大师班在第一堂课开始后才计算。退款的不计算。不能推荐自己。不能与其他优惠同时使用。每推荐 3 位朋友送一次，可以累积。奖励不能换成现金。'
REFER_COND = Z('Your friends must pay successfully: a monthly plan counts after their first month is paid, and the Masterclass counts once its first class starts. Refunded payments do not count. You cannot refer yourself. It cannot be combined with other offers. Rewards add up for every 3 friends. Rewards cannot be exchanged for cash.', REFER_COND_ZH)
REFER_RULES = [(Z('3 yearly sign-ups', '3 位朋友年付'), Z('1 free year', '送你 1 年')),
               (Z('3 monthly sign-ups', '3 位朋友月付'), Z('3 free months', '送你 3 个月')),
               (Z('3 Masterclass sign-ups', '3 位朋友报名大师班'), Z('Your Masterclass is free', '你的大师班免费'))]


def refer_msg(rg):
    return Z("Hi, I'm in Singapore. I want to refer friends to TCM classes.", '你好，我在新加坡，想推荐朋友报名 TCM 课程。') if rg is SG else Z('Hi, I want to refer friends to TCM classes', '你好，我想推荐朋友报名 TCM 课程。')


def refer_box(rg=None):
    """One tidy box under the plan cards: the referral offer, a WhatsApp link and the conditions (tap to open)."""
    rg = rg or MY
    gift = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8h14v-8M12 8v12M12 8c-1.5-3.5-5.5-4-5.5-1.5S10 8 12 8zm0 0c1.5-3.5 5.5-4 5.5-1.5S14 8 12 8z"/></svg>'
    rules = ''.join(f'<li><span>{esc(a)}</span><b>{esc(b)}</b></li>' for a, b in REFER_RULES)
    return f'''<div class="refer" data-rv>
          <div class="refer-ic">{gift}</div>
          <div class="refer-body">
            <p class="refer-t">{esc(Z('Learn with friends: refer 3, yours is free', '推荐朋友一起学：推荐 3 位，你的配套免费'))}</p>
            <p class="refer-d">{esc(Z('Refer 3 friends who pay for the same plan as you, and you get it free.', '推荐 3 位朋友报名同一配套，你就可以免费学。'))}</p>
            <ul class="refer-l">{rules}</ul>
            <p class="refer-how">{esc(Z('Your friends just tell us your name on WhatsApp when they sign up.', '朋友报名时，WhatsApp 告诉我们推荐人名字即可。'))} <a class="refer-wa" href="{wa(refer_msg(rg))}" onclick="{CONV}" target="_blank" rel="noopener">{esc(Z('WhatsApp us', 'WhatsApp 我们'))}</a></p>
            <details class="refer-c"><summary>{esc(Z('Conditions', '条件'))}</summary><p>{esc(REFER_COND)}</p></details>
          </div>
        </div>'''


def refer_faq():
    """The same offer as an FAQ entry, for the pages with the plan cards."""
    return (Z('Do you have a referral offer?', '推荐朋友有优惠吗？'),
            Z('Yes, and it is free learning, not cash. Refer 3 friends who pay for the same plan as you and you get that plan free: 3 yearly sign-ups give you 1 free year, 3 monthly sign-ups give you 3 free months, and 3 Masterclass sign-ups make your Masterclass free. Your friends just tell us your name on WhatsApp when they sign up. Conditions: ' + REFER_COND,
              '有，送的是免费课程，不是现金。推荐 3 位朋友报名同一配套，你的配套就免费：3 位朋友年付，送你 1 年；3 位朋友月付，送你 3 个月；3 位朋友报名大师班，你的大师班免费。朋友报名时，WhatsApp 告诉我们推荐人名字即可。条件：' + REFER_COND_ZH))


def plans_ld(rg=None):
    """JSON-LD Product for the TCM Academy plans (Monthly, Annual, Masterclass), in this edition's currency.
    The Masterclass Extension is never listed here: it is offered privately to Masterclass students."""
    rg = rg or MY
    A, url = rg.ac, SITE + (rg.pre + '/membership').lstrip('/')
    def offer(name, price, pay):
        o = {'@type': 'Offer', 'name': name, 'price': str(price).replace(',', ''), 'priceCurrency': rg.iso, 'url': rg.pay.get(pay) or url + '#plans', 'availability': 'https://schema.org/InStock'}
        if rg is SG:
            o['eligibleRegion'] = {'@type': 'Country', 'name': 'Singapore'}
        return o
    return {'@type': 'Product', 'name': 'TCM Academy',
            'description': Z('Hands-on marketing and AI courses in 华文, English and Bahasa Melayu, with a Monthly Live & Q&A. Monthly: course stages unlock month by month. Annual: every course unlocked instantly, with 12 months of Scan Buddy. Masterclass: 2 offline classes within one month, 6 months of full course access and 6 months of Scan Buddy.',
                             '用华文、English 和 Bahasa Melayu 教的营销与 AI 实战课程，加上每月直播与问答。月付：课程逐月解锁。年付：马上解锁全部课程，加上 12 个月 Scan Buddy。大师班：一个月内 2 堂线下课、6 个月全部课程开放和 6 个月 Scan Buddy。'),
            'brand': {'@id': ORG_ID}, 'url': url,
            'offers': [offer(AC_NAMES['ac_m'], A['m'], 'ac_m'), offer(AC_NAMES['ac_y'], A['y'], 'ac_y'), offer(AC_NAMES['mc'], A['mc'], 'mc')]}
