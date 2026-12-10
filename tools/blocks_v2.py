# ---------------------------------------------------------------- v2 blocks
# Pricing, the learning promise, the compact Marketing Academy curriculum, sample work for
# every AI module, and Scan Buddy plans. Text is written as Z(english, chinese): the pair
# goes into the Chinese build's dictionary, so no entry is needed in zh.json.
# This file is exec'd inside build_site.py (it uses its helpers: esc, head, ticks, tabs, wa…).
from insights import T as Z

MEM = dict(m=350, ytotal='3,000', full='4,200', save='1,200')
# TCM Course + Live: the course library and replays, a monthly livestream with Q&A, and templates. No AI tools:
# Scan Buddy and AI Video stay with the Membership. Never write the Membership's yearly price as "RM250 a month":
# RM250 a month is this plan's price.
_C_M, _C_Y = 250, 2288
COURSE = dict(m=_C_M, y=_C_Y, ytotal=f'{_C_Y:,}', full=f'{_C_M * 12:,}', save=_C_M * 12 - _C_Y, per=round(_C_Y / 12))
COURSE_NAME = Z('Course + Live', '课程＋直播')
Z('Every class and AI tool, RM350/mo', '全部课程与 AI 工具，每月 RM350')   # nav dropdown
SB = dict(m=99, y=888, yf='888', full='1,188', save=300, pct=25, launch=100)   # launch price, locked for the first `launch` shops
SB_REGISTER_URL = 'https://scan.topcreationmedia.com/merchant/register'   # Scan Buddy merchant sign-up
# Stripe Payment Links. While a value is empty, that plan's button opens WhatsApp instead.
# In Stripe, set each link's "after payment" redirect to https://www.topcreationmedia.com/thank-you
# For the two Course + Live links (here and in PAY_SG) use https://www.topcreationmedia.com/thank-you?plan=course&session_id={CHECKOUT_SESSION_ID}
# so the thank-you page does not look for a Scan Buddy account: Course + Live has no AI tools.
PAY = {'mem_m': 'https://buy.stripe.com/5kQaEY06Q1vcgMrcfmabK03',   # TCM Membership RM350 / month
       'mem_y': 'https://buy.stripe.com/6oU9AUf1Kb5MfIna7eabK04',   # TCM Membership RM3,000 / year
       'sb_m': 'https://buy.stripe.com/00w3cwg5O5LsgMr0wEabK01',    # Scan Buddy RM99 / month (launch price)
       'sb_y': 'https://buy.stripe.com/4gM5kE3j27TA3ZF2EMabK02',    # Scan Buddy RM888 / year (launch price)
       'live': 'https://buy.stripe.com/5kQaEYcTC7TAbs7gvCabK00',    # TCM Live Class RM2,500 one-off
       'course_m': 'https://buy.stripe.com/5kQ6oI3j20r8fIncfmabK0c',   # TCM Course + Live RM250 / month (price_1Uin6LJ0GzGgth7bqVXyb7ur)
       'course_y': 'https://buy.stripe.com/fZueVe3j2fm2dAf93aabK0d'}   # TCM Course + Live RM2,288 / year (price_1Uin6rJ0GzGgth7bJQCcHWVT)
PORTAL = 'https://billing.stripe.com/p/login/5kQaEYcTC7TAbs7gvCabK00'   # Stripe customer portal: change card, receipts, switch plan, cancel
CHECKOUT = "if (window.gtag) gtag('event', 'begin_checkout', {currency: 'MYR'}); if (window.fbq) fbq('track', 'InitiateCheckout');"
LIVE = dict(price='2,500', months=6, worth='{:,}'.format(MEM['m'] * 6))
LIVE_MSG = "Hi, I'd like to join the TCM Live Class (6 months of offline classes, RM2,500)."
MEM_M = f"Hi, I'd like to subscribe to the TCM Membership, monthly plan (RM{MEM['m']}/month)."
MEM_Y = f"Hi, I'd like to subscribe to the TCM Membership, yearly plan (RM{MEM['ytotal']}/year)."
SB_M = f"Hi, I'd like to subscribe to Scan Buddy, monthly plan (RM{SB['m']}/month)."
SB_Y = f"Hi, I'd like to subscribe to Scan Buddy, yearly plan (RM{SB['yf']}/year)."
COURSE_M = Z(f"Hi, I'd like to subscribe to TCM Course + Live, monthly plan (RM{COURSE['m']}/month).", f"你好，我想订阅 TCM 课程＋直播月付配套（每月 RM{COURSE['m']}）。")
COURSE_Y = Z(f"Hi, I'd like to subscribe to TCM Course + Live, yearly plan (RM{COURSE['ytotal']}/year).", f"你好，我想订阅 TCM 课程＋直播年付配套（每年 RM{COURSE['ytotal']}）。")
for _en, _zh in [(MEM_M, f"你好，我想订阅 TCM 会员月付配套（每月 RM{MEM['m']}）。"), (MEM_Y, f"你好，我想订阅 TCM 会员年付配套（每年 RM{MEM['ytotal']}）。"),
                 (LIVE_MSG, '你好，我想报名 TCM 线下实战班（半年线下课程，RM2,500）。'), (SB_M, f"你好，我想订阅 Scan Buddy 月付配套（每月 RM{SB['m']}）。"), (SB_Y, f"你好，我想订阅 Scan Buddy 年付配套（每年 RM{SB['yf']}）。")]:
    Z(_en, _zh)


# ---------------------------------------------------------------- regions
# Malaysia (RM) is the default edition. Singapore (S$) lives under /sg and /zh/sg: tools/blocks_sg.py.
# Every price block, plan card, FAQ, JSON-LD offer and meta text takes its numbers from one of these.
#
# >>> SINGAPORE PAYMENT LINKS <<<
# Paste each Stripe Payment Link (charged in SGD) between the quotes. While a value is empty, that
# plan's button opens WhatsApp with a ready message instead. Never put the Malaysian (MYR) links here.
# In Stripe, set each link's "after payment" redirect to https://www.topcreationmedia.com/thank-you
PAY_SG = {'mem_m': 'https://buy.stripe.com/3cIbJ206Q5Ls67N6V2abK09',    # TCM Membership S$150 / month
          'mem_y': 'https://buy.stripe.com/5kQ8wQg5OddU67N3IQabK0a',    # TCM Membership S$1,500 / year
          'live': 'https://buy.stripe.com/dRm9AU8Dm5Lscwb6V2abK0b',     # TCM Live Class S$800 one-off
          'sb_m': 'https://buy.stripe.com/eVqaEYg5O4Ho53JgvCabK07',     # Scan Buddy S$50 / month
          'sb_y': 'https://buy.stripe.com/aFaeVe7ziehY3ZFdjqabK08',     # Scan Buddy S$488 / year
          'course_m': 'https://buy.stripe.com/9B628sg5Oc9QfIn6V2abK0e',   # TCM Course + Live S$100 / month (price_1Uin7KJ0GzGgth7bFEZl8Qcr)
          'course_y': 'https://buy.stripe.com/3cIeVe7zi5LsgMrfryabK0g'}   # TCM Course + Live S$988 / year (price_1Uion0J0GzGgth7bhz1Yv8eB)

_SG_MEM_M, _SG_MEM_Y, _SG_SB_M, _SG_SB_Y, _SG_LIVE = 150, 1500, 50, 488, 800   # owner-confirmed Singapore prices (SGD)
MEM_SG = dict(m=_SG_MEM_M, ytotal=f'{_SG_MEM_Y:,}', full=f'{_SG_MEM_M * 12:,}', save=f'{_SG_MEM_M * 12 - _SG_MEM_Y:,}')
SB_SG = dict(m=_SG_SB_M, y=_SG_SB_Y, yf=str(_SG_SB_Y), full=f'{_SG_SB_M * 12:,}', save=_SG_SB_M * 12 - _SG_SB_Y, per=round(_SG_SB_Y / 12))
LIVE_SG = dict(price=f'{_SG_LIVE:,}', months=6)
_SG_C_M, _SG_C_Y = 100, 988   # TCM Course + Live in Singapore (SGD), owner-confirmed. Yearly saves S$212 against 12 monthly payments.
COURSE_SG = dict(m=_SG_C_M, y=_SG_C_Y, ytotal=f'{_SG_C_Y:,}', full=f'{_SG_C_M * 12:,}', save=_SG_C_M * 12 - _SG_C_Y, per=round(_SG_C_Y / 12))


class Region:
    """One edition of the site: currency, prices, payment links and where its pages live."""
    def __init__(self, **kw):
        self.__dict__.update(kw)

    def link(self, pay, msg):
        """Checkout link for a plan, or the WhatsApp message while that plan has no payment link."""
        return self.pay.get(pay) or wa(msg)

    def track(self, pay):
        return self.checkout if self.pay.get(pay) else CONV   # Stripe checkout is not a WhatsApp lead

    def saves(self, plan):
        """True when paying yearly is a real saving (5% or more of 12 monthly payments). Below that, no "Save" flag."""
        full = int(str(plan['full']).replace(',', ''))
        return int(str(plan['save']).replace(',', '')) * 20 >= full

    @property
    def paid(self):
        """True once every plan in this region has a payment link (the copy then describes card checkout)."""
        return all(self.pay.values())


MY = Region(key='my', cur='RM', iso='MYR', pre='', lang='en', mem=MEM, sb=SB, live=LIVE, course=COURSE, pay=PAY, checkout=CHECKOUT,
            msg=dict(mem_m=MEM_M, mem_y=MEM_Y, live=LIVE_MSG, sb_m=SB_M, sb_y=SB_Y, course_m=COURSE_M, course_y=COURSE_Y))
SG = Region(key='sg', cur='S$', iso='SGD', pre='/sg', lang='en-SG', mem=MEM_SG, sb=SB_SG, live=LIVE_SG, course=COURSE_SG, pay=PAY_SG,
            checkout=CHECKOUT.replace("'MYR'", "'SGD'"),
            msg=dict(
                course_m=Z(f"Hi, I'm in Singapore. I'd like to subscribe to TCM Course + Live, monthly plan (S${COURSE_SG['m']}/month).", f"你好，我在新加坡，想订阅 TCM 课程＋直播月付配套（每月 S${COURSE_SG['m']}）。"),
                course_y=Z(f"Hi, I'm in Singapore. I'd like to subscribe to TCM Course + Live, yearly plan (S${COURSE_SG['ytotal']}/year).", f"你好，我在新加坡，想订阅 TCM 课程＋直播年付配套（每年 S${COURSE_SG['ytotal']}）。"),
                mem_m=Z(f"Hi, I'm in Singapore. I'd like to subscribe to the TCM Membership, monthly plan (S${MEM_SG['m']}/month).", f"你好，我在新加坡，想订阅 TCM 会员月付配套（每月 S${MEM_SG['m']}）。"),
                mem_y=Z(f"Hi, I'm in Singapore. I'd like to subscribe to the TCM Membership, yearly plan (S${MEM_SG['ytotal']}/year).", f"你好，我在新加坡，想订阅 TCM 会员年付配套（每年 S${MEM_SG['ytotal']}）。"),
                live=Z(f"Hi, I'm in Singapore. I'd like to join the TCM Live Class (6 months, S${LIVE_SG['price']}). Please share the dates and venue.", f"你好，我在新加坡，想报名 TCM 线下实战班（6 个月，S${LIVE_SG['price']}）。请告诉我上课日期和地点。"),
                sb_m=Z(f"Hi, I'm in Singapore. I'd like to subscribe to Scan Buddy, monthly plan (S${SB_SG['m']}/month).", f"你好，我在新加坡，想订阅 Scan Buddy 月付配套（每月 S${SB_SG['m']}）。"),
                sb_y=Z(f"Hi, I'm in Singapore. I'd like to subscribe to Scan Buddy, yearly plan (S${SB_SG['yf']}/year).", f"你好，我在新加坡，想订阅 Scan Buddy 年付配套（每年 S${SB_SG['yf']}）。")))


def guarantee(subject=''):
    steps = [Z('Join every session', '每堂课都参与'), Z('Do the practice tasks', '完成练习任务'), Z('Still stuck? Free retake or 1-to-1 coaching', '还是不会？免费重上或一对一辅导')]
    li = ''.join(f'<li><b>{i}</b><span>{esc(t)}</span></li>' for i, t in enumerate(steps, 1))
    if subject == 'lessons':   # membership page: the promise belongs to the Live Class; membership is cancel-anytime
        lede = Z('Choose the Live Class and we stay with you until you can do it. Attend the classes and do the practice tasks; if you still cannot do it yourself, we arrange a free retake or one-to-one coaching with a trainer. The Membership has no lock-in: cancel anytime.',
                 '选择线下实战班，我们陪你到学会为止。出席课程、完成练习，如果还是没办法自己做出来，我们会安排免费重上，或由导师一对一辅导。会员没有绑约，随时可以取消。')
    else:
        lede = Z('We are confident in how we teach. Attend the classes and do the practice tasks. If you still cannot do it yourself, we arrange a free retake or one-to-one coaching with a trainer, until you can.',
                 '我们对自己的教学有信心。出席课程、完成练习，如果你还是没办法自己做出来，我们会安排免费重上，或由导师一对一辅导，直到你学会为止。')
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
               (('stand', Z('5 table QR stands, free', '免费送 5 个桌面二维码立牌'), Z('Designed for your industry, ready for your tables and counter.', '按你的行业设计，摆在桌上和柜台，顾客一扫就行。')) if rg is MY else
                ('stand', Z('5 table QR stands, included', '附送 5 个桌面二维码立牌'), Z('Designed for your industry. Delivery in Singapore is by arrangement.', '按你的行业设计。新加坡的送货由我们和你另行安排。'))),
               ('video', Z('Free professional shop video shoot', '免费专业拍摄店铺视频') if rg is MY else Z('Professional shop video shoot', '专业拍摄店铺视频'), shoot),
               ('megaphone', Z('Free video promotion', '免费帮你推广视频'), Z("TCM posts and boosts your shop video on TCM's Facebook, Instagram and TikTok.", 'TCM 把你的店铺视频发到 TCM 的 Facebook、Instagram 和 TikTok，并投放推广。'))],
        note=Z('For the yearly plan only. Promotion helps more people see your shop; views and sales are not guaranteed.', '只限年付配套。推广能让更多人看到你的店，但不保证观看量或营业额。'),
        pk=Z('Yearly plan only', '年付专属'),
        sh=Z('Free with yearly: 5 table QR stands', '年付免费送 5 个桌面二维码立牌') if rg is MY else Z('Included with yearly: 5 table QR stands', '年付附送 5 个桌面二维码立牌'),
        ss=(Z('Designed for your industry: beauty, F&B, auto service, massage or retail.', '按你的行业设计：美容、餐饮、汽车服务、按摩、零售。') if rg is MY else
            Z('Designed for your industry: beauty, F&B, auto service, massage or retail. Delivery in Singapore is by arrangement.', '按你的行业设计：美容、餐饮、汽车服务、按摩、零售。新加坡的送货由我们和你另行安排。')),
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
    secure = _secure(rg, pay) if rg.pay.get(pay) or rg is not MY else ''
    fl = f'<span class="plan-flag">{esc(flag)}</span>' if flag else ''
    rib = f'<span class="plan-rib">{STAR}{esc(ribbon)}</span>' if ribbon else ''
    return f'''<div class="plan{' plan-best' if best else ''}{' ' + cls if cls else ''}" data-rv>{rib}
            <div class="plan-top"><span class="plan-name">{esc(name)}</span>{fl}</div>{f'<p class="pc-for">{esc(lead)}</p>' if lead else ''}
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span>{price}<span class="plan-unit">{esc(unit)}</span></div>
            <p class="plan-note">{note}</p>{pre}
            {ticks(feats)}{extra}
            <a class="btn {'btn-primary' if best else 'btn-ghost'}" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(label)}</a>{secure}
          </div>'''


def sg_card_plan():
    """Which Singapore Course + Live plans have card checkout so far: (English subject, Chinese subject), or None."""
    m, y = PAY_SG.get('course_m'), PAY_SG.get('course_y')
    if m and y:
        return 'Course + Live is', '课程＋直播'
    if m:
        return 'The monthly Course + Live plan is', '课程＋直播月付配套'
    return None


def join_steps(product, rg=None):
    rg = rg or MY
    rows = [(Z('Choose your plan', '选择配套'), Z('Monthly or yearly. Tap the button on the plan you want.', '月付或年付，点击你要的配套按钮。')),
            (Z('Pay by card', '刷卡付款'), Z('Credit or debit card, processed securely by Stripe.', '信用卡或扣账卡，由 Stripe 安全处理。')),
            (Z('Get your invite code', '领取邀请码'), Z('Your Scan Buddy invite code appears on screen right after payment. We also WhatsApp you within one working day to get you started.', '付款后，Scan Buddy 邀请码马上显示在画面上。我们也会在一个工作日内 WhatsApp 你，帮你开始。'))]
    if product == 'mem' and rg is MY:   # Course + Live has no AI tools, so nothing is set up in Scan Buddy for it
        rows[2] = (rows[2][0], Z('Membership: your Scan Buddy invite code appears on screen right after payment. Course + Live: WhatsApp us after payment and we send your personal invite code, normally within one working day.',
                                 '会员：付款后，Scan Buddy 邀请码马上显示在画面上。课程＋直播：付款后 WhatsApp 我们，我们一般会在一个工作日内发出你的专属邀请码。'))
    if rg is SG and rg.paid:
        rows[1] = (Z('Pay by card, in S$', '用新币刷卡付款'), Z('Credit or debit card, charged in Singapore dollars and processed securely by Stripe.', '信用卡或扣账卡，以新加坡元扣款，由 Stripe 安全处理。'))
    elif rg is SG and product == 'mem' and sg_card_plan():   # Course + Live has card checkout; the other plans are arranged on WhatsApp
        rows = [(rows[0][0], Z('Monthly or yearly. Tap the button on the plan you want.', '月付或年付，点击你要的配套按钮。')),
                (Z('Pay in Singapore dollars', '用新加坡元付款'), Z(sg_card_plan()[0] + ' paid by card through Stripe, in S$. For the other plans, the button opens WhatsApp and our team arranges payment in S$ with you.', sg_card_plan()[1] + '通过 Stripe 以新币刷卡付款。其他配套的按钮会打开 WhatsApp，由我们的团队和你安排以新币付款。')),
                (Z('Get your invite code', '领取邀请码'), Z('After payment, WhatsApp us and we send your personal invite code, normally within one working day.', '付款后请 WhatsApp 我们，我们一般会在一个工作日内发出你的专属邀请码。'))]
    elif rg is SG:
        rows = [(rows[0][0], Z('Tap the button on the plan you want. It opens WhatsApp with your plan already written.', '点击你要的配套按钮，会打开 WhatsApp，配套内容已经帮你写好。')),
                (Z('Pay in Singapore dollars', '用新加坡元付款'), Z('Our team confirms your plan and arranges payment in S$ with you.', '我们的团队和你确认配套，并安排以新币付款。')),
                (Z('Get your invite code', '领取邀请码'), Z('After payment we send your invite code on WhatsApp and help you get started.', '付款后，我们通过 WhatsApp 发出你的邀请码，并协助你开始使用。'))]
    li = ''.join(f'<li data-rv><b>{i}</b><div><strong>{esc(t)}</strong><span>{esc(d)}</span></div></li>' for i, (t, d) in enumerate(rows, 1))
    return f'<ol class="join">{li}</ol>'


def plans_terms(rg, privacy=False, course=False):
    """The small line under the plan cards: how payment works, Terms, and the customer portal once Stripe is live."""
    pv = f' · <a href="/privacy">{esc(Z("Privacy", "隐私"))}</a>' if privacy else ''
    if rg is MY or rg.paid:
        lead = Z('Secure payment by Stripe · Cancel subscriptions anytime ·', '由 Stripe 安全付款 · 订阅随时可取消 ·') if rg is MY else Z('Secure payment by Stripe, in Singapore dollars · Cancel subscriptions anytime ·', '由 Stripe 安全付款，以新加坡元计算 · 订阅随时可取消 ·')
        return f'<p class="plans-terms" data-rv>{esc(lead)} <a href="/terms">{esc(Z("Terms", "条款"))}</a>{pv} · <a href="{PORTAL}" target="_blank" rel="noopener">{esc(Z("Manage my subscription", "管理我的订阅"))}</a></p>'
    if course and sg_card_plan():
        lead = Z('Prices in Singapore dollars · ' + sg_card_plan()[0] + ' paid by card through Stripe · The other buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '价格以新加坡元计算 · ' + sg_card_plan()[1] + '通过 Stripe 刷卡付款 · 其他按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·')
        return f'<p class="plans-terms" data-rv>{esc(lead)} <a href="/terms">{esc(Z("Terms", "条款"))}</a>{pv} · <a href="{PORTAL}" target="_blank" rel="noopener">{esc(Z("Manage my subscription", "管理我的订阅"))}</a></p>'
    lead = Z('Prices in Singapore dollars · The buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '价格以新加坡元计算 · 按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·')
    return f'<p class="plans-terms" data-rv>{esc(lead)} <a href="/terms">{esc(Z("Terms", "条款"))}</a>{pv}</p>'


def sb_plans_inner(rg, swap=False):
    """Everything inside the Scan Buddy plans section: heading, the big per-month price, the plan cards and the
    lines under them. swap: the Singapore version carried (inert) on a Malaysian page, for site.js to swap in."""
    SB, MEM = rg.sb, rg.mem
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
    inc = (Z('Scan Buddy is included in the TCM Membership: RM' + str(MEM['m']) + ' a month, or RM' + MEM['ytotal'] + ' a year.', 'TCM 会员已包含 Scan Buddy：每月 RM' + str(MEM['m']) + '，或每年 RM' + MEM['ytotal'] + '。') if rg is MY else
           Z('Scan Buddy is included in the TCM Membership: S$' + str(MEM['m']) + ' a month, or S$' + MEM['ytotal'] + ' a year.', 'TCM 会员已包含 Scan Buddy：每月 S$' + str(MEM['m']) + '，或每年 S$' + MEM['ytotal'] + '。'))
    return f'''{sb_sg_note() if swap else ''}
        {sec_head}
        {sb_value(rg, count=not swap)}
        <div class="plans plans-y">
          {cards}
        </div>
        {plans_terms(rg)}
        <div class="apply"{'' if swap else ' data-rv'}>
          <div class="apply-qr">{qr}</div>
          <div><b>{esc(Z('Apply as a merchant', '申请成为商家'))}</b><span>{esc(Z('Already have your invite code? Scan the QR code or tap the button to create your Scan Buddy account.', '已经有邀请码？扫描二维码或点击按钮，建立你的 Scan Buddy 账户。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="{SB_REGISTER_URL}" target="_blank" rel="noopener">{esc(Z('Register your shop', '登记你的店'))}</a>
        </div>
        <div class="offer"{'' if swap else ' data-rv'}>
          <div><b>{esc(Z('Want every tool and every course?', '想要全部工具和全部课程？'))}</b><span>{esc(inc)}</span></div>
          <a class="btn btn-ghost btn-sm" href="{rg.pre}/membership">{esc(Z('See the Membership', '了解会员'))}</a>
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


# ------------------------------------------------ Course + Live vs Membership vs Live Class
MEM_FEATS2 = [Z('Scan Buddy (AI Video coming soon)', 'Scan Buddy（AI Video 即将推出）'), Z('Full course library and replays', '完整课程库与回放'), Z('A monthly online livestream with Q&A', '每月一场线上直播与问答'),
              Z('Templates, checklists and prompts', '模板、清单和提示词'), Z('Cancel anytime, no lock-in', '随时取消，没有绑约')]
COURSE_FEATS = [MEM_FEATS2[1], MEM_FEATS2[2], Z('Templates', '模板资料'), MEM_FEATS2[4]]
LIVE_FEATS = [Z('6 months of offline classes', '半年线下课程'), Z('Trainers teach every tool in front of you', '导师现场示范每一个工具'),
              Z('Guides help you practise, step by step', '助教一步步带你练习'), Z('6 months of the Membership included', '包含 6 个月会员')]
# (icon, label, Course + Live, Membership, Live Class)
CMP_ROWS = [
    ('play', Z('Course library and replays', '课程库与回放'), True, True, True),
    ('live', Z('Monthly online livestream with Q&A', '每月线上直播与问答'), True, True, True),
    ('doc', Z('Templates', '模板资料'), True, True, True),
    ('tool', Z('AI tools (Scan Buddy, AI Video coming soon)', 'AI 工具（Scan Buddy，AI Video 即将推出）'), False, True, True),
    ('class', Z('6 months of offline classes', '半年线下课程'), False, False, True),
    ('trainer', Z('Trainers teach in front of you', '导师现场教学'), False, False, True),
    ('guide', Z('Guides help you practise', '助教带你练习'), False, False, True),
]


CMP_IC = {
    'tool': '<path d="M12 3l2.4 4.9 5.4.8-3.9 3.8.9 5.4-4.8-2.5-4.8 2.5.9-5.4L4.2 8.7l5.4-.8z"/>',
    'play': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5l5 2.5-5 2.5z"/>',
    'live': '<circle cx="12" cy="12" r="2.5"/><path d="M7.5 7.5a6.4 6.4 0 000 9M16.5 7.5a6.4 6.4 0 010 9M4.6 4.6a10.5 10.5 0 000 14.8M19.4 4.6a10.5 10.5 0 010 14.8"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    'class': '<path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.5V16c0 1.4 2.2 3 5 3s5-1.6 5-3v-4.5"/>',
    'trainer': '<circle cx="9" cy="7" r="3"/><path d="M3.5 20a5.5 5.5 0 0111 0"/><path d="M15 5h6v7h-4"/>',
    'guide': '<path d="M12 21s-7-4.4-7-10a7 7 0 0114 0c0 5.6-7 10-7 10z"/><path d="M9.2 11l2 2 3.6-3.8"/>',
    'zoom': '<rect x="3" y="7" width="12" height="10" rx="2.5"/><path d="M15 11l6-3.5v9L15 13"/>',
}


def _save_flag(rg, plan):
    """'Save RM712' when the yearly price is a real saving; nothing when it is not (Singapore Course + Live)."""
    if not rg.saves(plan):
        return ''
    amt = plan['save'] if isinstance(plan['save'], str) else f"{plan['save']:,}"
    return Z('Save ' + rg.cur + amt, '省 ' + rg.cur + amt)


def _yearly_note(rg, plan):
    if rg.saves(plan) and plan is rg.course:   # never for the Membership: its yearly price per month equals the Course + Live monthly price
        return Z('About ' + rg.cur + str(plan['per']) + ' a month, billed yearly. 12 monthly payments would be ' + rg.cur + plan['full'] + '.', '约每月 ' + rg.cur + str(plan['per']) + '，按年付款。12 次月付合计 ' + rg.cur + plan['full'] + '。')
    if rg.saves(plan):
        return Z('Billed yearly. 12 monthly payments would be ' + rg.cur + plan['full'] + '.', '按年付款。12 次月付合计 ' + rg.cur + plan['full'] + '。')
    return Z(rg.cur + str(plan['per']) + ' a month, billed yearly.', '相当于每月 ' + rg.cur + str(plan['per']) + '，按年付款。')


def _secure(rg, pay, cls=''):
    """The small line under a plan button: card checkout by Stripe, or WhatsApp while that plan has no payment link."""
    t = Z('Secure checkout by Stripe', '由 Stripe 安全付款') if rg.pay.get(pay) else Z('Opens WhatsApp to arrange payment', '打开 WhatsApp 安排付款')
    return f'<p class="plan-secure{" " + cls if cls else ""}">{esc(t)}</p>'


def _btn(rg, pay, label, cls):
    return f'<a class="btn {cls}" href="{rg.link(pay, rg.msg[pay])}" onclick="{rg.track(pay)}" target="_blank" rel="noopener">{esc(label)}</a>'


def sub_plan(rg, key, name, lead, feats, flag_m='', best=False, foot=''):
    """A subscription card with both billing periods inside it: the Monthly / Yearly switch above the cards shows one."""
    plan = getattr(rg, key if key == 'mem' else 'course')
    pm, py = ('mem_m', 'mem_y') if key == 'mem' else ('course_m', 'course_y')
    fy = _save_flag(rg, plan)
    flags = (f'<span class="plan-flag bm">{esc(flag_m)}</span>' if flag_m else '') + (f'<span class="plan-flag by">{esc(fy)}</span>' if fy else '')
    kind = 'btn-primary' if best else 'btn-ghost'
    return f'''<div class="plan pc pc-{key}{' plan-best' if best else ''}" data-plan="{key}" data-rv>
            <div class="plan-top"><span class="plan-name">{esc(name)}</span>{flags}</div>
            <p class="pc-for">{esc(lead)}</p>
            <div class="bm" data-bill="m"><div class="plan-price"><span class="plan-cur">{rg.cur}</span>{plan['m']}<span class="plan-unit">{esc(Z('/month', '/月'))}</span></div>
              <p class="plan-note">{esc(Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。'))}</p></div>
            <div class="by" data-bill="y"><div class="plan-price"><span class="plan-cur">{rg.cur}</span>{plan['ytotal']}<span class="plan-unit">{esc(Z('/year', '/年'))}</span></div>
              <p class="plan-note">{esc(_yearly_note(rg, plan))}</p></div>
            {ticks(feats)}{foot}
            {_btn(rg, pm, Z('Subscribe monthly', '订阅月付'), kind + ' bm')}{_btn(rg, py, Z('Subscribe yearly', '订阅年付'), kind + ' by')}{_secure(rg, pm, 'bm')}{_secure(rg, py, 'by')}
          </div>'''


def course_plan(rg):
    foot = f'<p class="pc-not">{esc(Z("No AI tools: Scan Buddy and AI Video are in the Membership.", "不含 AI 工具：Scan Buddy 和 AI Video 属于会员配套。"))}</p>'
    return sub_plan(rg, 'course', COURSE_NAME, Z('The courses, online, at your own pace.', '线上课程，按自己的步调学。'), COURSE_FEATS, foot=foot)


def mem_plan(rg):
    return sub_plan(rg, 'mem', Z('Membership', '会员'), Z('Every course, plus the AI tools.', '全部课程，加上 AI 工具。'), MEM_FEATS2, flag_m=Z('With AI tools', '含 AI 工具'), best=True)


def plan_cards(rg, live_card):
    """Course + Live, Membership and the Live Class side by side, under a Monthly / Yearly switch.
    The switch is two radio buttons and CSS, so it works without JavaScript."""
    lab = esc(Z('Billing period', '付款周期'))
    return f'''<div class="bill" data-rv>
          <input class="bill-in" type="radio" name="bill" id="bill-m" checked>
          <input class="bill-in" type="radio" name="bill" id="bill-y">
          <div class="bill-sw" role="group" aria-label="{lab}"><label for="bill-m">{esc(Z('Monthly', '月付'))}</label><label for="bill-y">{esc(Z('Yearly', '年付'))}</label></div>
          <div class="plans three">
          {course_plan(rg)}
          {mem_plan(rg)}
          {live_card}
          </div>
        </div>'''


def compare_table(rg=None):
    rg = rg or MY
    C, M = rg.course, rg.mem
    def ic(k):
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{CMP_IC[k]}</svg>'
    yes = f'<span class="cx-y" role="img" aria-label="{esc(Z("Included", "包含"))}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'
    no = f'<span class="cx-n" role="img" aria-label="{esc(Z("Not included", "不包含"))}"></span>'
    cmp_rows = CMP_ROWS
    intro = Z('All three include every lesson online. The Membership adds the AI tools. The Live Class puts a trainer in the room with you.', '三个配套都包含所有线上课程。会员多了 AI 工具。线下实战班让导师和你在同一个教室。')
    live_b, live_s = Z('Offline classes', '线下课程'), Z('A trainer teaches you in person', '导师现场教你')
    if rg is SG:   # Singapore Live Class: 3 months in person, then 3 months online
        cmp_rows = CMP_ROWS[:4] + [('class', Z('3 months of in-person classes', '3 个月线下课程'), False, False, True), ('zoom', Z('Then 3 months of online classes', '接着 3 个月线上课程'), False, False, True),
                                   ('trainer', Z('Trainers teach live, in the classroom and online', '课堂和线上都由导师实时授课'), False, False, True)] + CMP_ROWS[6:]
        intro = Z('All three include every lesson online. The Membership adds the AI tools. The Live Class adds 3 months in a classroom with a trainer, then 3 months of online classes.', '三个配套都包含所有线上课程。会员多了 AI 工具。线下实战班多了 3 个月和导师在教室上课，接着 3 个月线上课程。')
        live_b, live_s = Z('In person, then online', '先线下，后线上'), Z('3 months in a classroom, then 3 months online', '3 个月课堂，接着 3 个月线上')
    def cells(a, b, c):
        return ''.join(f'<div class="cx-cell{cl}">{yes if v else no}</div>' for v, cl in ((a, ''), (b, ' cx-memcell'), (c, ' cx-livecell')))
    rows = ''.join(f'<div class="cx-row{" cx-only" if not a and not b else ""}"><div class="cx-label"><i>{ic(k)}</i>{esc(t)}</div>{cells(a, b, c)}</div>' for k, t, a, b, c in cmp_rows)
    mo, yr = esc(Z('a month', '每月')), lambda p: esc(Z('or ' + p + ' a year', '或每年 ' + p))
    for _p in (rg.cur + str(C['m']), rg.cur + str(M['m']), rg.cur + rg.live['price']):
        Z(_p, _p)   # a price is the same in Chinese
    return f'''<div class="cx cx3" data-rv>
          <div class="cx-head">
            <div class="cx-intro"><b>{esc(Z('What is the difference?', '有什么不同？'))}</b><span>{esc(intro)}</span></div>
            <div class="cx-col"><small>{esc(COURSE_NAME)}</small><b>{esc(Z('Courses online', '线上课程'))}</b><span>{esc(Z('Videos, replays and a monthly livestream', '视频、回放与每月直播'))}</span></div>
            <div class="cx-col cx-memhead"><small>{esc(Z('Membership', '会员'))}</small><b>{esc(Z('Courses + AI tools', '课程 + AI 工具'))}</b><span>{esc(Z('Everything online, with Scan Buddy', '线上全部内容，加上 Scan Buddy'))}</span></div>
            <div class="cx-col cx-livehead"><em>{esc(Z('Real classroom', '真实课堂'))}</em><small>{esc(Z('Live Class', '线下实战班'))}</small><b>{esc(live_b)}</b><span>{esc(live_s)}</span></div>
          </div>
          {rows}
          <div class="cx-row cx-price"><div class="cx-label">{esc(Z('Price', '价格'))}</div><div class="cx-cell" data-plan="course"><b>{rg.cur}{C['m']}</b><span>{mo}</span><small>{yr(rg.cur + C['ytotal'])}</small></div><div class="cx-cell cx-memcell"><b>{rg.cur}{M['m']}</b><span>{mo}</span><small>{yr(rg.cur + M['ytotal'])}</small></div><div class="cx-cell cx-livecell"><b>{rg.cur}{rg.live['price']}</b><span>{esc(Z('for 6 months', '6 个月'))}</span><small>{esc(Z('one payment', '一次付清'))}</small></div></div>
          <div class="cx-row cx-cta"><div class="cx-label"></div><div class="cx-cell">{_btn(rg, 'course_m', Z('Subscribe', '订阅'), 'btn-ghost btn-sm')}</div><div class="cx-cell cx-memcell">{_btn(rg, 'mem_m', Z('Subscribe', '订阅'), 'btn-ghost btn-sm')}</div><div class="cx-cell cx-livecell">{_btn(rg, 'live', Z('Join the Live Class', '报名线下实战班'), 'btn-primary btn-sm cx-livebtn')}</div></div>
        </div>'''


def learn_ways(rg=None):
    """AI Academy and Marketing Academy pages: the three ways to learn, with a one-line answer to "which should I choose?"."""
    rg = rg or MY
    C, M, pre = rg.course, rg.mem, rg.pre
    mo = Z('/month', '/月')
    def card(cls, name, flag, pick, price, unit, note, feats, cta):
        return f'''<div class="plan pk {cls}" data-plan="{cls.split()[0][3:]}" data-rv>
            <div class="plan-top"><span class="plan-name">{esc(name)}</span><span class="plan-flag">{esc(flag)}</span></div>
            <p class="pk-pick">{esc(pick)}</p>
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span>{price}<span class="plan-unit">{esc(unit)}</span></div>
            <p class="plan-note">{esc(note)}</p>
            {ticks(feats)}
            {cta}
          </div>'''
    yearly = f'<a href="{pre}/membership#plans">{esc(Z("See the yearly plan", "查看年付配套"))}</a>'
    sub = lambda inner: f'<p class="plan-secure">{inner}</p>'
    live_feats = LIVE_FEATS if rg is MY else [Z('3 months of in-person classes', '3 个月线下课程'), Z('Then 3 months of online classes', '接着 3 个月线上课程'), LIVE_FEATS[3]]
    live_pick = Z('Choose this for in-person training.', '想到现场上课，选这个。') if rg is MY else Z('Choose this for classes with a trainer: in person, then online.', '想跟着导师上课，选这个：先线下，后线上。')
    cards = [
        card('pk-course', COURSE_NAME, Z('Entry plan', '入门配套'), Z('Choose this to learn online, at your own pace.', '想在线上按自己的步调学，选这个。'), C['m'], mo,
             Z('or ' + rg.cur + C['ytotal'] + ' a year. No AI tools.', '或每年 ' + rg.cur + C['ytotal'] + '。不含 AI 工具。'), COURSE_FEATS[:3],
             _btn(rg, 'course_m', Z('Start Course + Live', '开始课程＋直播'), 'btn-ghost') + sub(esc(Z('Secure checkout by Stripe ·', '由 Stripe 安全付款 ·') if rg.pay.get('course_m') else Z('Opens WhatsApp to arrange payment ·', '打开 WhatsApp 安排付款 ·')) + ' ' + yearly)),
        card('pk-live plan-live', Z('Live Class', '线下实战班'), Z('In person', '线下上课') if rg is MY else Z('3 + 3 months', '3 + 3 个月'), live_pick, rg.live['price'], Z('/6 months', '/6 个月'),
             Z('One payment. Includes 6 months of the Membership.', '一次付清，已包含 6 个月会员。'), live_feats[:3],
             _btn(rg, 'live', Z('Join the Live Class', '报名线下实战班'), 'btn-primary') + _secure(rg, 'live')),
        card('pk-mem', Z('Membership', '会员'), Z('With AI tools', '含 AI 工具'), Z('Choose this for the courses plus the AI tools.', '想要课程加上 AI 工具，选这个。'), M['m'], mo,
             Z('or ' + rg.cur + M['ytotal'] + ' a year. Cancel anytime.', '或每年 ' + rg.cur + M['ytotal'] + '。随时可以取消。'), MEM_FEATS2[:3],
             f'<a class="btn btn-ghost" href="{pre}/membership#plans">{esc(Z("See the Membership", "了解会员"))}</a>' + sub(esc(Z('Monthly and yearly plans, compared', '月付与年付配套，一次比较')))),
    ]
    return f'''    <section class="tile tile-dark" id="ways">
      <div class="wrap">
        {head(esc(Z('Which one', '哪一个')) + ' <span class="accent">' + esc(Z('should I choose?', '适合我？')) + '</span>', esc(Z('Three ways to learn', '三种学习方式')), esc(Z('Every option includes the lessons online. Pick the way you want to learn.', '每个选择都包含线上课程，选一个适合你的学习方式。')))}
        <div class="plans three pks">
          {cards[0]}
          {cards[1]}
          {cards[2]}
        </div>
        {refer_box(rg)}
        {plans_terms(rg, course=True)}
      </div>
    </section>'''


def course_price(rg, zh=False):
    """'RM250 a month, or RM2,288 a year' for Course + Live, in this edition's currency."""
    C = rg.course
    return (f"每月 {rg.cur}{C['m']}，或每年 {rg.cur}{C['ytotal']}" if zh else f"{rg.cur}{C['m']} a month, or {rg.cur}{C['ytotal']} a year")


def mem_price(rg, zh=False):
    M = rg.mem
    return (f"每月 {rg.cur}{M['m']}，或每年 {rg.cur}{M['ytotal']}" if zh else f"{rg.cur}{M['m']} a month, or {rg.cur}{M['ytotal']} a year")


def course_faq(rg=None):
    """Two questions every pricing page needs now that there are two online plans."""
    rg = rg or MY
    C = rg.course
    if rg.saves(C):
        yr_en, yr_zh = f", which saves {rg.cur}{C['save']:,} against 12 monthly payments", f"，比 12 次月付省 {rg.cur}{C['save']:,}"
    else:
        yr_en, yr_zh = f" ({rg.cur}{C['per']} a month, billed yearly)", f"（相当于每月 {rg.cur}{C['per']}，按年付款）"
    return [
        (Z('What is TCM Course + Live?', 'TCM 课程＋直播是什么？'),
         Z('The courses without the AI tools: the full course library and replays, a monthly online livestream with Q&A, and templates. TCM Course + Live is ' + course_price(rg) + yr_en + '. Cancel anytime. Scan Buddy and AI Video are not included: they are part of the Membership.',
           '不含 AI 工具的课程配套：完整课程库与回放、每月一场线上直播与问答，以及模板资料。TCM 课程＋直播' + course_price(rg, True) + yr_zh + '。随时可以取消。不包含 Scan Buddy 和 AI Video，这两个工具属于会员配套。')),
        (Z('Should I choose Course + Live or the Membership?', '课程＋直播和会员，我该选哪一个？'),
         Z('Choose Course + Live if you want the lessons only and like to learn online at your own pace. Choose the Membership (' + mem_price(rg) + ') if you also want the AI tools: it has the course library, replays, monthly livestream and templates, plus Scan Buddy, and AI Video when it launches.',
           '只想上课、喜欢在线上按自己的步调学，选课程＋直播。也想用 AI 工具，就选会员（' + mem_price(rg, True) + '）：会员有课程库、回放、每月直播和模板资料，再加上 Scan Buddy，AI Video 推出后也包含在内。')),
    ]


# Referral offer under the plan cards (owner's rule, no cash): 3 friends on the same plan make yours free.
REFER_COND_ZH = '朋友必须成功付款：月付在朋友付完第一个月后才计算，线下实战班在开课后才计算。退款的不计算。不能推荐自己。不能与其他优惠同时使用。每推荐 3 位朋友送一次，可以累积。奖励不能换成现金。'
REFER_COND = Z('Your friends must pay successfully: a monthly plan counts after their first month is paid, and the Live Class counts once the class starts. Refunded payments do not count. You cannot refer yourself. It cannot be combined with other offers. Rewards add up for every 3 friends. Rewards cannot be exchanged for cash.', REFER_COND_ZH)
REFER_RULES = [(Z('3 yearly sign-ups', '3 位朋友年付'), Z('1 free year', '送你 1 年')),
               (Z('3 monthly sign-ups', '3 位朋友月付'), Z('3 free months', '送你 3 个月')),
               (Z('3 Live Class sign-ups', '3 位朋友报名线下实战班'), Z('Your Live Class is free', '你的线下实战班免费'))]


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
            Z('Yes, and it is free learning, not cash. Refer 3 friends who pay for the same plan as you and you get that plan free: 3 yearly sign-ups give you 1 free year, 3 monthly sign-ups give you 3 free months, and 3 Live Class sign-ups make your Live Class free. Your friends just tell us your name on WhatsApp when they sign up. Conditions: ' + REFER_COND,
              '有，送的是免费课程，不是现金。推荐 3 位朋友报名同一配套，你的配套就免费：3 位朋友年付，送你 1 年；3 位朋友月付，送你 3 个月；3 位朋友报名线下实战班，你的线下实战班免费。朋友报名时，WhatsApp 告诉我们推荐人名字即可。条件：' + REFER_COND_ZH))


def course_ld(rg=None):
    """JSON-LD Product for TCM Course + Live, in this edition's currency."""
    rg = rg or MY
    C, url = rg.course, SITE + (rg.pre + '/membership').lstrip('/')
    def offer(name, price, pay):
        o = {'@type': 'Offer', 'name': name, 'price': str(price), 'priceCurrency': rg.iso, 'url': rg.pay.get(pay) or url + '#plans', 'availability': 'https://schema.org/InStock'}
        if rg is SG:
            o['eligibleRegion'] = {'@type': 'Country', 'name': 'Singapore'}
        return o
    return {'@type': 'Product', 'name': 'TCM Course + Live',
            'description': Z('The full course library and replays, a monthly livestream with Q&A, and templates. AI tools are not included.', '完整课程库与回放、每月一场直播与问答，以及模板资料。不包含 AI 工具。'),
            'brand': {'@id': ORG_ID}, 'url': url,
            'offers': [offer(Z('Monthly', '月付'), C['m'], 'course_m'), offer(Z('Yearly', '年付'), C['y'], 'course_y')]}
