# ---------------------------------------------------------------- v2 blocks
# Pricing, the learning promise, the compact Marketing Academy curriculum, sample work for
# every AI module, and Scan Buddy plans. Text is written as Z(english, chinese): the pair
# goes into the Chinese build's dictionary, so no entry is needed in zh.json.
# This file is exec'd inside build_site.py (it uses its helpers: esc, head, ticks, tabs, wa…).
from insights import T as Z

MEM = dict(m=350, y=250, ytotal='3,000', full='4,200', save='1,200')
SB = dict(m=99, y=888, yf='888', full='1,188', save=300, pct=25, launch=100)   # launch price, locked for the first `launch` shops
SB_REGISTER_URL = 'https://scan.topcreationmedia.com/merchant/register'   # Scan Buddy merchant sign-up
# Stripe Payment Links. While a value is empty, that plan's button opens WhatsApp instead.
# In Stripe, set each link's "after payment" redirect to https://www.topcreationmedia.com/thank-you
PAY = {'mem_m': 'https://buy.stripe.com/5kQaEY06Q1vcgMrcfmabK03',   # TCM Membership RM350 / month
       'mem_y': 'https://buy.stripe.com/6oU9AUf1Kb5MfIna7eabK04',   # TCM Membership RM3,000 / year
       'sb_m': 'https://buy.stripe.com/00w3cwg5O5LsgMr0wEabK01',    # Scan Buddy RM99 / month (launch price)
       'sb_y': 'https://buy.stripe.com/4gM5kE3j27TA3ZF2EMabK02',    # Scan Buddy RM888 / year (launch price)
       'live': 'https://buy.stripe.com/5kQaEYcTC7TAbs7gvCabK00'}    # TCM Live Class RM2,500 one-off
PORTAL = 'https://billing.stripe.com/p/login/5kQaEYcTC7TAbs7gvCabK00'   # Stripe customer portal: change card, receipts, switch plan, cancel
CHECKOUT = "if (window.gtag) gtag('event', 'begin_checkout', {currency: 'MYR'}); if (window.fbq) fbq('track', 'InitiateCheckout');"
LIVE = dict(price='2,500', months=6, worth='{:,}'.format(MEM['m'] * 6))
LIVE_MSG = "Hi, I'd like to join the TCM Live Class (6 months of offline classes, RM2,500)."
MEM_M = f"Hi, I'd like to subscribe to the TCM Membership, monthly plan (RM{MEM['m']}/month)."
MEM_Y = f"Hi, I'd like to subscribe to the TCM Membership, yearly plan (RM{MEM['ytotal']}/year)."
SB_M = f"Hi, I'd like to subscribe to Scan Buddy, monthly plan (RM{SB['m']}/month)."
SB_Y = f"Hi, I'd like to subscribe to Scan Buddy, yearly plan (RM{SB['yf']}/year)."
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
PAY_SG = {'mem_m': '',    # TCM Membership S$150 / month
          'mem_y': '',    # TCM Membership S$1,500 / year
          'live': '',     # TCM Live Class S$800 one-off
          'sb_m': '',     # Scan Buddy S$50 / month
          'sb_y': ''}     # Scan Buddy S$449 / year

_SG_MEM_M, _SG_MEM_Y, _SG_SB_M, _SG_SB_Y, _SG_LIVE = 150, 1500, 50, 449, 800   # owner-confirmed Singapore prices (SGD)
MEM_SG = dict(m=_SG_MEM_M, y=round(_SG_MEM_Y / 12), ytotal=f'{_SG_MEM_Y:,}', full=f'{_SG_MEM_M * 12:,}', save=f'{_SG_MEM_M * 12 - _SG_MEM_Y:,}')
SB_SG = dict(m=_SG_SB_M, y=_SG_SB_Y, yf=str(_SG_SB_Y), full=f'{_SG_SB_M * 12:,}', save=_SG_SB_M * 12 - _SG_SB_Y, per=round(_SG_SB_Y / 12))
LIVE_SG = dict(price=f'{_SG_LIVE:,}', months=6)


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
        """True once every plan in this region has a payment link (the copy then describes card checkout)."""
        return all(self.pay.values())


MY = Region(key='my', cur='RM', iso='MYR', pre='', lang='en', mem=MEM, sb=SB, live=LIVE, pay=PAY, checkout=CHECKOUT,
            msg=dict(mem_m=MEM_M, mem_y=MEM_Y, live=LIVE_MSG, sb_m=SB_M, sb_y=SB_Y))
SG = Region(key='sg', cur='S$', iso='SGD', pre='/sg', lang='en-SG', mem=MEM_SG, sb=SB_SG, live=LIVE_SG, pay=PAY_SG,
            checkout=CHECKOUT.replace("'MYR'", "'SGD'"),
            msg=dict(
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
     [Z('Done. 46 enquiries added to "Enquiries, October".', '完成。已把 46 个询问加入「十月询问」表格。'),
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
        f'<figure class="smp-img" data-rv><a href="/assets/samples/{f}.webp" target="_blank" rel="noopener"><img src="/assets/samples/{f}.webp" alt="{esc(alt)}" loading="lazy"></a><figcaption>{esc(t)}</figcaption></figure>' for f, t, alt in rows) + '</div>'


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
    lbl = {k: esc(v) for k, v in dict(prompt=Z('Prompt', '指令'), hook=Z('Hook', '开头'), body=Z('Body', '内容'), cta=Z('CTA', '行动呼吁'), tags=Z('Hashtags', '话题标签')).items()}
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
def price_plan(name, price, unit, note, feats, msg, label, flag='', best=False, pay='', cls='', rg=None):
    rg = rg or MY
    href = rg.link(pay, msg)
    track = rg.track(pay)
    secure = f'<p class="plan-secure">{esc(Z("Secure checkout by Stripe", "由 Stripe 安全结账"))}</p>' if rg.pay.get(pay) else ''
    fl = f'<span class="plan-flag">{esc(flag)}</span>' if flag else ''
    return f'''<div class="plan{' plan-best' if best else ''}{' ' + cls if cls else ''}" data-rv>
            <div class="plan-top"><span class="plan-name">{esc(name)}</span>{fl}</div>
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span>{price}<span class="plan-unit">{esc(unit)}</span></div>
            <p class="plan-note">{note}</p>
            {ticks(feats)}
            <a class="btn {'btn-primary' if best else 'btn-ghost'}" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(label)}</a>{secure}
          </div>'''


def join_steps(product, rg=None):
    rg = rg or MY
    rows = [(Z('Choose your plan', '选择配套'), Z('Monthly or yearly. Tap the button on the plan you want.', '月付或年付，点击你要的配套按钮。')),
            (Z('Pay by card', '刷卡付款'), Z('Credit or debit card, processed securely by Stripe.', '信用卡或扣账卡，由 Stripe 安全处理。')),
            (Z('Get your invite code', '领取邀请码'), Z('Your Scan Buddy invite code appears on screen right after payment. We also WhatsApp you within one working day to get you started.', '付款后，Scan Buddy 邀请码马上显示在画面上。我们也会在一个工作日内 WhatsApp 你，帮你开始。'))]
    if rg is SG and rg.paid:
        rows[1] = (Z('Pay by card, in S$', '用新币刷卡付款'), Z('Credit or debit card, charged in Singapore dollars and processed securely by Stripe.', '信用卡或扣账卡，以新加坡元扣款，由 Stripe 安全处理。'))
    elif rg is SG:
        rows = [(rows[0][0], Z('Tap the button on the plan you want. It opens WhatsApp with your plan already written.', '点击你要的配套按钮，会打开 WhatsApp，配套内容已经帮你写好。')),
                (Z('Pay in Singapore dollars', '用新加坡元付款'), Z('Our team confirms your plan and arranges payment in S$ with you.', '我们的团队和你确认配套，并安排以新币付款。')),
                (Z('Get your invite code', '领取邀请码'), Z('After payment we send your invite code on WhatsApp and help you get started.', '付款后，我们通过 WhatsApp 发出你的邀请码，并协助你开始使用。'))]
    li = ''.join(f'<li data-rv><b>{i}</b><div><strong>{esc(t)}</strong><span>{esc(d)}</span></div></li>' for i, (t, d) in enumerate(rows, 1))
    return f'<ol class="join">{li}</ol>'


def plans_terms(rg, privacy=False):
    """The small line under the plan cards: how payment works, Terms, and the customer portal once Stripe is live."""
    pv = f' · <a href="/privacy">{esc(Z("Privacy", "隐私"))}</a>' if privacy else ''
    if rg is MY or rg.paid:
        lead = Z('Secure payment by Stripe · Cancel subscriptions anytime ·', '由 Stripe 安全付款 · 订阅随时可取消 ·') if rg is MY else Z('Secure payment by Stripe, in Singapore dollars · Cancel subscriptions anytime ·', '由 Stripe 安全付款，以新加坡元计算 · 订阅随时可取消 ·')
        return f'<p class="plans-terms" data-rv>{esc(lead)} <a href="/terms">{esc(Z("Terms", "条款"))}</a>{pv} · <a href="{PORTAL}" target="_blank" rel="noopener">{esc(Z("Manage my subscription", "管理我的订阅"))}</a></p>'
    lead = Z('Prices in Singapore dollars · The buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '价格以新加坡元计算 · 按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·')
    return f'<p class="plans-terms" data-rv>{esc(lead)} <a href="/terms">{esc(Z("Terms", "条款"))}</a>{pv}</p>'


def sb_plans(rg=None):
    rg = rg or MY
    SB, MEM = rg.sb, rg.mem
    # The QR image is a static file (deploy/assets/scanbuddy-qr.svg) that opens SB_REGISTER_URL; regenerate it if the link changes.
    qr = '<img src="/assets/scanbuddy-qr.svg" alt="' + esc(Z('QR code that opens Scan Buddy', '打开 Scan Buddy 的二维码')) + '" width="132" height="132" loading="lazy">'
    feats = [Z('Google reviews', 'Google 评价'), Z('Xiaohongshu posts', '小红书笔记'), Z('Facebook reviews', 'Facebook 评价'), Z('Dianping (大众点评) reviews', '大众点评评价'),
             Z('Follow buttons: Facebook, Instagram, TikTok, Xiaohongshu', '一键关注：Facebook、Instagram、TikTok、小红书'), Z('Membership stamp card and birthday offers', '会员集章卡与生日优惠'),
             Z('AI writes reviews in 4 languages', 'AI 用 4 种语言写评价'), Z('Scan tracking', '扫码数据追踪')]
    per = round(SB['y'] / 12)
    if rg is MY:
        sec_head = head(esc(Z('Launch price.', '开业价。')) + ' <span class="accent">' + esc(Z('Locked for the first ' + str(SB['launch']) + ' shops.', '前 ' + str(SB['launch']) + ' 家店锁定。')) + '</span>', esc(Z('Scan Buddy plans', 'Scan Buddy 配套')), esc(Z('The first ' + str(SB['launch']) + ' shops that subscribe keep this price for as long as their subscription stays active.', '前 ' + str(SB['launch']) + ' 家订阅的店，只要订阅不中断，就一直保持这个价格。')))
        cards = (price_plan(Z('Monthly', '月付'), SB['m'], Z('/month', '/月'), esc(Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。')), feats, SB_M, Z('Start monthly', '开始月付'), flag=Z('Launch price', '开业价'), pay='sb_m')
                 + '\n          ' + price_plan(Z('Yearly', '年付'), SB['yf'], Z('/year', '/年'), esc(Z('About RM' + str(per) + ' a month.', '约每月 RM' + str(per) + '。')) + f' <s>RM{SB["full"]}</s>', feats, SB_Y, Z('Subscribe yearly', '订阅年付'), flag=Z('Save RM' + str(SB['save']) + ' (' + str(SB['pct']) + '%)', '省 RM' + str(SB['save']) + '（' + str(SB['pct']) + '%）'), best=True, pay='sb_y'))
    else:
        sec_head = head(esc(Z('Simple pricing,', '价格简单，')) + ' <span class="accent">' + esc(Z('in Singapore dollars.', '以新加坡元计算。')) + '</span>', esc(Z('Scan Buddy plans', 'Scan Buddy 配套')), esc(Z('Every feature is in both plans. Pay monthly, or pay yearly for less.', '两个配套都包含全部功能。可以月付，年付更省。')))
        cards = (price_plan(Z('Monthly', '月付'), SB['m'], Z('/month', '/月'), esc(Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。')), feats, rg.msg['sb_m'], Z('Start monthly', '开始月付'), pay='sb_m', rg=rg)
                 + '\n          ' + price_plan(Z('Yearly', '年付'), SB['yf'], Z('/year', '/年'), esc(Z('About S$' + str(SB['per']) + ' a month.', '约每月 S$' + str(SB['per']) + '。')), feats, rg.msg['sb_y'], Z('Subscribe yearly', '订阅年付'), flag=Z('Save S$' + str(SB['save']), '省 S$' + str(SB['save'])), best=True, pay='sb_y', rg=rg))
    inc = (Z('Scan Buddy is included in the TCM Membership, from RM' + str(MEM['y']) + ' a month.', 'TCM 会员已包含 Scan Buddy，每月 RM' + str(MEM['y']) + ' 起。') if rg is MY else
           Z('Scan Buddy is included in the TCM Membership: S$' + str(MEM['m']) + ' a month, or S$' + MEM['ytotal'] + ' a year.', 'TCM 会员已包含 Scan Buddy：每月 S$' + str(MEM['m']) + '，或每年 S$' + MEM['ytotal'] + '。'))
    return f'''    <section class="tile tile-dark" id="plans">
      <div class="wrap">
        {sec_head}
        <div class="plans">
          {cards}
        </div>
        {plans_terms(rg)}
        <div class="apply" data-rv>
          <div class="apply-qr">{qr}</div>
          <div><b>{esc(Z('Apply as a merchant', '申请成为商家'))}</b><span>{esc(Z('Already have your invite code? Scan the QR code or tap the button to create your Scan Buddy account.', '已经有邀请码？扫描二维码或点击按钮，建立你的 Scan Buddy 账户。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="{SB_REGISTER_URL}" target="_blank" rel="noopener">{esc(Z('Register your shop', '登记你的店'))}</a>
        </div>
        <div class="offer" data-rv>
          <div><b>{esc(Z('Want every tool and every course?', '想要全部工具和全部课程？'))}</b><span>{esc(inc)}</span></div>
          <a class="btn btn-ghost btn-sm" href="{rg.pre}/membership">{esc(Z('See the Membership', '了解会员'))}</a>
        </div>
      </div>
    </section>
'''


def tool_extra(key):
    return sb_plans() if key == 'scan-buddy' else av_samples()


# ------------------------------------------------ Membership vs Live Class (offline + Zoom)
MEM_FEATS2 = [Z('Scan Buddy (AI Video coming soon)', 'Scan Buddy（AI Video 即将推出）'), Z('Full course library and replays', '完整课程库与回放'), Z('A monthly online livestream with Q&A', '每月一场线上直播与问答'),
              Z('Templates, checklists and prompts', '模板、清单和提示词'), Z('Cancel anytime, no lock-in', '随时取消，没有绑约')]
LIVE_FEATS = [Z('6 months of offline classes', '半年线下课程'), Z('Trainers teach every tool in front of you', '导师现场示范每一个工具'),
              Z('Guides help you practise, step by step', '助教一步步带你练习'), Z('6 months of the Membership included', '包含 6 个月会员')]
CMP_ROWS = [
    ('tool', Z('AI tools (Scan Buddy, AI Video coming soon)', 'AI 工具（Scan Buddy，AI Video 即将推出）'), True, True),
    ('play', Z('Course library and replays', '课程库与回放'), True, True),
    ('live', Z('Monthly online livestream with Q&A', '每月线上直播与问答'), True, True),
    ('class', Z('6 months of offline classes', '半年线下课程'), False, True),
    ('trainer', Z('Trainers teach in front of you', '导师现场教学'), False, True),
    ('guide', Z('Guides help you practise', '助教带你练习'), False, True),
]


CMP_IC = {
    'tool': '<path d="M12 3l2.4 4.9 5.4.8-3.9 3.8.9 5.4-4.8-2.5-4.8 2.5.9-5.4L4.2 8.7l5.4-.8z"/>',
    'play': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5l5 2.5-5 2.5z"/>',
    'live': '<circle cx="12" cy="12" r="2.5"/><path d="M7.5 7.5a6.4 6.4 0 000 9M16.5 7.5a6.4 6.4 0 010 9M4.6 4.6a10.5 10.5 0 000 14.8M19.4 4.6a10.5 10.5 0 010 14.8"/>',
    'class': '<path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.5V16c0 1.4 2.2 3 5 3s5-1.6 5-3v-4.5"/>',
    'trainer': '<circle cx="9" cy="7" r="3"/><path d="M3.5 20a5.5 5.5 0 0111 0"/><path d="M15 5h6v7h-4"/>',
    'guide': '<path d="M12 21s-7-4.4-7-10a7 7 0 0114 0c0 5.6-7 10-7 10z"/><path d="M9.2 11l2 2 3.6-3.8"/>',
    'zoom': '<rect x="3" y="7" width="12" height="10" rx="2.5"/><path d="M15 11l6-3.5v9L15 13"/>',
}


def compare_table(rg=None):
    rg = rg or MY
    mem_price = 'RM250–350' if rg is MY else f'S${rg.mem["m"]}'
    def ic(k):
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{CMP_IC[k]}</svg>'
    yes = '<span class="cx-y" role="img" aria-label="Included"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'
    no = '<span class="cx-n" role="img" aria-label="Not included"></span>'
    cmp_rows = CMP_ROWS
    intro = Z('Both include every lesson online. The Live Class puts a trainer in the room with you.', '两者都包含所有线上课程。线下实战班让导师和你在同一个教室。')
    live_b, live_s = Z('Offline classes', '线下课程'), Z('A trainer teaches you in person', '导师现场教你')
    if rg is SG:   # Singapore Live Class: 3 months in person, then 3 months online
        cmp_rows = CMP_ROWS[:3] + [('class', Z('3 months of in-person classes', '3 个月线下课程'), False, True), ('zoom', Z('Then 3 months of online classes', '接着 3 个月线上课程'), False, True),
                                   ('trainer', Z('Trainers teach live, in the classroom and online', '课堂和线上都由导师实时授课'), False, True)] + CMP_ROWS[5:]
        intro = Z('Both include every lesson online. The Live Class adds 3 months in a classroom with a trainer, then 3 months of online classes.', '两者都包含所有线上课程。线下实战班多了 3 个月和导师在教室上课，接着 3 个月线上课程。')
        live_b, live_s = Z('In person, then online', '先线下，后线上'), Z('3 months in a classroom, then 3 months online', '3 个月课堂，接着 3 个月线上')
    rows = ''.join(f'''<div class="cx-row{' cx-only' if not a else ''}"><div class="cx-label"><i>{ic(k)}</i>{esc(t)}</div><div class="cx-cell">{yes if a else no}</div><div class="cx-cell cx-livecell">{yes if b else no}</div></div>''' for k, t, a, b in cmp_rows)
    return f'''<div class="cx" data-rv>
          <div class="cx-head">
            <div class="cx-intro"><b>{esc(Z('What is the difference?', '有什么不同？'))}</b><span>{esc(intro)}</span></div>
            <div class="cx-col"><small>{esc(Z('Membership', '会员'))}</small><b>{esc(Z('Online only', '纯线上'))}</b><span>{esc(Z('Videos, replays and a monthly livestream', '视频、回放与每月直播'))}</span></div>
            <div class="cx-col cx-livehead"><em>{esc(Z('Real classroom', '真实课堂'))}</em><small>{esc(Z('Live Class', '线下实战班'))}</small><b>{esc(live_b)}</b><span>{esc(live_s)}</span></div>
          </div>
          {rows}
          <div class="cx-row cx-price"><div class="cx-label">{esc(Z('Price', '价格'))}</div><div class="cx-cell"><b>{mem_price}</b><span>{esc(Z('a month', '每月'))}</span></div><div class="cx-cell cx-livecell"><b>{rg.cur}{rg.live['price']}</b><span>{esc(Z('for 6 months', '6 个月'))}</span></div></div>
          <div class="cx-row cx-cta"><div class="cx-label"></div><div class="cx-cell"><a class="btn btn-ghost btn-sm" href="{rg.link('mem_y', rg.msg['mem_y'])}" onclick="{rg.track('mem_y') if rg is SG else CHECKOUT}" target="_blank" rel="noopener">{esc(Z('Subscribe', '订阅会员'))}</a></div><div class="cx-cell cx-livecell"><a class="btn btn-primary btn-sm cx-livebtn" href="{rg.link('live', rg.msg['live'])}" onclick="{rg.track('live') if rg is SG else CHECKOUT}" target="_blank" rel="noopener">{esc(Z('Join the Live Class', '报名线下实战班'))}</a></div></div>
        </div>'''
