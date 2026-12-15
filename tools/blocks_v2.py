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
        k = ' '.join(x.split())
        from insights import PAIRS
        before = PAIRS.get(k)
        Z(x, y)
        assert before in (None, PAIRS[k]), f'KW: piece {k!r} already has other Chinese: {before!r}'
        KW_PAIRS.append((k, PAIRS[k]))   # as stored (T() turns straight quotes into Chinese ones)
    return en


def kwh(s):
    """Escaped text with the *key words* wrapped in span.kw."""
    return ''.join(f'<span class="kw">{esc(p)}</span>' if i % 2 else esc(p) for i, p in enumerate(s.split('*')))


# ---------------------------------------------------------------- AI Academy offer (replaces Membership, Course + Live and Live Class)
# Three ways to join, the same in Malaysia (RM) and Singapore (S$):
#   AI Academy Monthly   progressive unlock: every successfully paid month opens the next stage of courses
#                        (months 1 to ACAD['stages'] one stage each; from the month after that, everything is open),
#                        the monthly live class and free previews. No Scan Buddy. Never call it "full library" or "unlimited".
#   AI Academy Yearly    every course open from day one (new ones included), the monthly live class, and 12 months of
#                        Scan Buddy (its own yearly price is quoted beside it as the value).
#   Masterclass          one payment: one month with MC['classes'] in-person classes of MC['hours'] hours each, plus
#                        MC['months'] (3) months of the AI Academy (every recording, live class and update), a dedicated
#                        monthly livestream for Masterclass students during those months, and MC['months'] months of
#                        Scan Buddy. Course notes, prompt templates and checklists are kept for life; never promise
#                        lifetime replays (the Academy itself is recordings + lives). After the months: the student
#                        price ACAD['alum'] a month for the AI Academy (the link is only on the student's class page).
#                        MC['duo'] = 二人同行, two seats in one payment (its own Stripe product, so a referral code
#                        cannot be used on it). The learning promise (terms#promise) belongs to the Masterclass.
#                        People who bought before the change keep their 6 months.
_A_M, _A_Y = 250, 2500
ACAD = dict(m=_A_M, y=_A_Y, ytotal=f'{_A_Y:,}', full=f'{_A_M * 12:,}', save=_A_M * 12 - _A_Y, per=round(_A_Y / 12), stages=6, alum=150)
# duo = 二人同行 (two seats, one payment); ref_off = what a friend saves with a student's referral code.
MC = dict(price='1,500', months=3, classes=2, hours=3, duo='2,500', duo_full='3,000', duo_save=500, ref_off=100)
# The student referral (Stripe coupons live). False hides the referral card and its sentences everywhere.
REFERRAL_ON = True
SB = dict(m=99, y=899, yf='899', full='1,188', save=289, pct=24, launch=100,   # yearly RM899 (was RM888); launch is no longer shown
          h=499, hf='499', hfull='594', hsave=95, hpct=16, hper=83, yper=75)       # 6 months RM499; per-month figures, rounded
SB_REGISTER_URL = 'https://scan.topcreationmedia.com/merchant/register'   # Scan Buddy merchant sign-up
# Stripe Payment Links. While a value is empty or PENDING, that plan's button opens WhatsApp instead.
# In Stripe, set each link's "after payment" redirect to https://www.topcreationmedia.com/thank-you
#   AI Academy Yearly and Masterclass (both include Scan Buddy): https://www.topcreationmedia.com/thank-you?session_id={CHECKOUT_SESSION_ID}
#   AI Academy Monthly (no Scan Buddy): https://www.topcreationmedia.com/thank-you?plan=acad_m&session_id={CHECKOUT_SESSION_ID}
#   so the thank-you page does not look for a Scan Buddy account.
PENDING = 'STRIPE_LINK_PENDING'   # >>> replace each PENDING below with the real Stripe Payment Link <<<
PAY = {'sb_m': 'https://buy.stripe.com/00w3cwg5O5LsgMr0wEabK01',    # Scan Buddy RM99 / month
       'sb_h': 'https://buy.stripe.com/bJeeVebPyehY7bRfryabK0q',    # Scan Buddy RM499 / 6 months
       'sb_y': 'https://buy.stripe.com/fZu14odXGfm2dAf5QYabK0p',    # Scan Buddy RM899 / year
       'acad_m': 'https://buy.stripe.com/6oU4gAaLu6PweEjcfmabK0h',   # AI Academy Monthly RM250 / month (price_1Ulya3J0GzGgth7bK5pxshxA)
       'acad_y': 'https://buy.stripe.com/8x25kEg5OehY9jZbbiabK0j',   # AI Academy Yearly RM2,500 / year (price_1Ulya4J0GzGgth7b8p0JOIvv)
       'mc': 'https://buy.stripe.com/fZudRadXG3Dk53J93aabK0l',       # Masterclass RM1,500 one-off (price_1Ulya5J0GzGgth7b4AzfxCS2)
       'mc_duo': 'https://buy.stripe.com/eVqfZiaLu3Dkbs72EMabK0s'}   # Masterclass 二人同行 RM2,500 one-off, two seats (price_1UmxMeJ0GzGgth7br1qSgR0l)
# Not on the site (only on a student's class page and reminder email): AI Academy student price RM150 / month.
# Unlisted (not on the site): Masterclass 6-month extension RM1,250 https://buy.stripe.com/8x2fZidXG8XE0NtenuabK0n
PORTAL = 'https://billing.stripe.com/p/login/5kQaEYcTC7TAbs7gvCabK00'   # Stripe customer portal: change card, receipts, switch plan, cancel
CHECKOUT = "if (window.gtag) gtag('event', 'begin_checkout', {currency: 'MYR'}); if (window.fbq) fbq('track', 'InitiateCheckout');"
ACAD_NAME_M, ACAD_NAME_Y, MC_NAME = Z('AI Academy Monthly', 'AI 学院月付'), Z('AI Academy Yearly', 'AI 学院年付'), Z('Masterclass', '大师班')
SB_M = f"Hi, I'd like to subscribe to Scan Buddy, monthly plan (RM{SB['m']}/month)."
SB_Y = f"Hi, I'd like to subscribe to Scan Buddy, yearly plan (RM{SB['yf']}/year)."
SB_H = f"Hi, I'd like to subscribe to Scan Buddy, 6-month plan (RM{SB['hf']} for 6 months)."
for _en, _zh in [(SB_M, f"你好，我想订阅 Scan Buddy 月付配套（每月 RM{SB['m']}）。"), (SB_H, f"你好，我想订阅 Scan Buddy 半年配套（每 6 个月 RM{SB['hf']}）。"), (f"RM{SB['hfull']}", f"RM{SB['hfull']}"), (SB_Y, f"你好，我想订阅 Scan Buddy 年付配套（每年 RM{SB['yf']}）。")]:
    Z(_en, _zh)


def _acad_msgs(cur, A, M, sg=False):
    """The WhatsApp messages a plan button opens while its payment link is pending."""
    hi, nh = ("Hi, I'm in Singapore. ", '你好，我在新加坡，') if sg else ('Hi, ', '你好，')
    I = "I'd like to join "
    return dict(
        acad_m=Z(f"{hi}{I}AI Academy Monthly ({cur}{A['m']}/month).", f"{nh}我想报名 AI 学院月付配套（每月 {cur}{A['m']}）。"),
        acad_y=Z(f"{hi}{I}AI Academy Yearly ({cur}{A['ytotal']}/year, with 12 months of Scan Buddy).", f"{nh}我想报名 AI 学院年付配套（每年 {cur}{A['ytotal']}，含 12 个月 Scan Buddy）。"),
        mc=Z(f"{hi}{I}the TCM Masterclass ({cur}{M['price']}). Please share the class dates and venue.", f"{nh}我想报名 TCM 大师班（{cur}{M['price']}）。请告诉我上课日期和地点。"),
        mc_duo=Z(f"{hi}{I}the TCM Masterclass with the two-person pass ({cur}{M['duo']} for two). Please share the class dates and venue.", f"{nh}我想用二人同行报名 TCM 大师班（两人 {cur}{M['duo']}）。请告诉我上课日期和地点。"))


# ---------------------------------------------------------------- regions
# Malaysia (RM) is the default edition. Singapore (S$) lives under /sg and /zh/sg: tools/blocks_sg.py.
# Every price block, plan card, FAQ, JSON-LD offer and meta text takes its numbers from one of these.
#
# >>> SINGAPORE PAYMENT LINKS <<<
# Paste each Stripe Payment Link (charged in SGD) in place of PENDING. While a value is empty or PENDING, that
# plan's button opens WhatsApp with a ready message instead. Never put the Malaysian (MYR) links here.
# Redirects after payment: the same as the Malaysian links above.
PAY_SG = {'sb_m': 'https://buy.stripe.com/eVqaEYg5O4Ho53JgvCabK07',     # Scan Buddy S$50 / month
          'sb_h': 'https://buy.stripe.com/3cI4gA8Dmgq6dAffryabK0r',     # Scan Buddy S$258 / 6 months
          'sb_y': 'https://buy.stripe.com/aFaeVe7ziehY3ZFdjqabK08',     # Scan Buddy S$488 / year
          'acad_m': 'https://buy.stripe.com/cNieVe3j2a1I2VB1AIabK0i',   # AI Academy Monthly S$98 / month (price_1Ulya3J0GzGgth7bNrnTvo3L)
          'acad_y': 'https://buy.stripe.com/eVq4gAaLu8XE0Nt1AIabK0k',   # AI Academy Yearly S$888 / year (price_1Ulya5J0GzGgth7bxIFKZQhj)
          'mc': 'https://buy.stripe.com/eVqdRadXG5Lsbs7a7eabK0m',       # Masterclass S$588 one-off (price_1Ulya6J0GzGgth7bqDGvRJ7b)
          'mc_duo': 'https://buy.stripe.com/aFa4gA3j27TA7bR7Z6abK0t'}   # Masterclass 二人同行 S$988 one-off, two seats (price_1UmxMeJ0GzGgth7b4yjdeGXW)
# Not on the site (only on a student's class page and reminder email): AI Academy student price S$58 / month.
# Unlisted (not on the site): Masterclass 6-month extension S$488 https://buy.stripe.com/dRm5kE06Q6Pw1Rx4MUabK0o

_SG_SB_M, _SG_SB_Y = 50, 488   # owner-confirmed Singapore prices (SGD)
_SG_SB_H = 258   # owner-decided Singapore 6-month plan (SGD), billed every 6 months
SB_SG = dict(m=_SG_SB_M, y=_SG_SB_Y, yf=str(_SG_SB_Y), full=f'{_SG_SB_M * 12:,}', save=_SG_SB_M * 12 - _SG_SB_Y, per=round(_SG_SB_Y / 12),
             pct=round(100 * (_SG_SB_M * 12 - _SG_SB_Y) / (_SG_SB_M * 12)), yper=round(_SG_SB_Y / 12),
             h=_SG_SB_H, hf=str(_SG_SB_H), hfull=f'{_SG_SB_M * 6:,}', hsave=_SG_SB_M * 6 - _SG_SB_H,
             hpct=round(100 * (_SG_SB_M * 6 - _SG_SB_H) / (_SG_SB_M * 6)), hper=round(_SG_SB_H / 6))   # S$258 ≈ S$43/month, save S$42; yearly ≈ S$41/month, save S$112
_SG_A_M, _SG_A_Y = 98, 888   # AI Academy in Singapore (SGD), owner-confirmed
ACAD_SG = dict(m=_SG_A_M, y=_SG_A_Y, ytotal=f'{_SG_A_Y:,}', full=f'{_SG_A_M * 12:,}', save=_SG_A_M * 12 - _SG_A_Y, per=round(_SG_A_Y / 12), stages=6, alum=58)
MC_SG = dict(price='588', months=3, classes=2, hours=3, duo='988', duo_full='1,176', duo_save=188, ref_off=40)


def _links(pay):
    """The payment links that really exist: a PENDING slot counts as empty, so its button opens WhatsApp."""
    return {k: ('' if v == PENDING else v) for k, v in pay.items()}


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

    @property
    def acad_paid(self):
        """True once the three AI Academy plans have payment links."""
        return all(self.pay.get(k) for k in ('acad_m', 'acad_y', 'mc'))


MY = Region(key='my', cur='RM', iso='MYR', pre='', lang='en', acad=ACAD, mc=MC, sb=SB, pay=_links(PAY), checkout=CHECKOUT,
            msg=dict(_acad_msgs('RM', ACAD, MC), sb_m=SB_M, sb_h=SB_H, sb_y=SB_Y))
SG = Region(key='sg', cur='S$', iso='SGD', pre='/sg', lang='en-SG', acad=ACAD_SG, mc=MC_SG, sb=SB_SG, pay=_links(PAY_SG),
            checkout=CHECKOUT.replace("'MYR'", "'SGD'"),
            msg=dict(_acad_msgs('S$', ACAD_SG, MC_SG, sg=True),
                     sb_m=Z(f"Hi, I'm in Singapore. I'd like to subscribe to Scan Buddy, monthly plan (S${SB_SG['m']}/month).", f"你好，我在新加坡，想订阅 Scan Buddy 月付配套（每月 S${SB_SG['m']}）。"),
                     sb_h=Z(f"Hi, I'm in Singapore. I'd like to subscribe to Scan Buddy, 6-month plan (S${SB_SG['hf']} for 6 months).", f"你好，我在新加坡，想订阅 Scan Buddy 半年配套（每 6 个月 S${SB_SG['hf']}）。"),
                     sb_y=Z(f"Hi, I'm in Singapore. I'd like to subscribe to Scan Buddy, yearly plan (S${SB_SG['yf']}/year).", f"你好，我在新加坡，想订阅 Scan Buddy 年付配套（每年 S${SB_SG['yf']}）。")))


def guarantee(subject=''):
    steps = [Z('Join both Masterclass classes', '大师班两堂课都出席'), Z('Do the practice tasks', '完成练习任务'), Z('Still stuck? Free retake or 1-to-1 coaching', '还是不会？免费重上或一对一辅导')]
    li = ''.join(f'<li><b>{i}</b><span>{esc(t)}</span></li>' for i, t in enumerate(steps, 1))
    if subject == 'lessons':   # the plans page: the promise belongs to the Masterclass; the monthly plan is cancel-anytime
        lede = Z('Choose the Masterclass and we stay with you until you can do it. Attend both classes and do the practice tasks; if you still cannot do it yourself, we arrange a free retake or one-to-one coaching with a trainer. AI Academy Monthly has no lock-in: cancel anytime.',
                 '选择大师班，我们陪你到学会为止。两堂课都出席、完成练习，如果还是没办法自己做出来，我们会安排免费重上，或由导师一对一辅导。AI 学院月付没有绑约，随时可以取消。')
    else:
        lede = Z('We are confident in how we teach. Join the Masterclass, attend both classes and do the practice tasks. If you still cannot do it yourself, we arrange a free retake or one-to-one coaching with a trainer, until you can.',
                 '我们对自己的教学有信心。报名大师班，两堂课都出席、完成练习，如果你还是没办法自己做出来，我们会安排免费重上，或由导师一对一辅导，直到你学会为止。')
    return f'''    <section class="tile tile-dark" id="guarantee">
      <div class="promise" data-rv>
        <div class="promise-seal" aria-hidden="true"><b>100%</b><span>{esc(Z('Learn it', '保证学会'))}</span></div>
        <div class="promise-body">
          <div class="eyebrow">{esc(Z('Masterclass promise', '大师班的承诺'))}</div>
          <h2 class="h2">{esc(Z('Cannot learn it?', '学不会？'))} <span class="accent">{esc(Z('We teach you again.', '我们再教到你会。'))}</span></h2>
          <p class="lede">{esc(lede)}</p>
          <ol class="promise-steps">{li}</ol>
          <p class="promise-terms">{esc(Z('For Masterclass students. Terms apply.', '适用于大师班学员，须符合条款。'))} <a href="/terms#promise">{esc(Z('See the terms', '查看条款'))}</a></p>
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
    'shield': '<path d="M32 6l20 8v15c0 14-9 23-20 29C21 52 12 43 12 29V14z"/><path class="yp-a" d="M22 31l8 8 13-15"/>',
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
    """English/Chinese strings for the yearly bonuses, for this edition. Malaysia: five bonuses, including the shop
    video shoot and its promotion. Singapore has no shop video shoot service, so it never mentions a shoot or video
    promotion: its three bonuses are the 5 table QR stands, the WhatsApp Community and the live training."""
    rg = rg or MY
    chat = ('chat', Z("Yearly members' WhatsApp Community", '年付会员 WhatsApp 社群'), Z('Hear about new features first and get invited to our livestreams.', '新功能抢先知道，直播也会第一时间通知你。'))
    live = ('live', Z('Live training sessions', '直播教学'), Z('Livestream guides that show you how to get more out of Scan Buddy.', '直播一步步教你，把 Scan Buddy 用得更好。'))
    stand = ('stand', Z('5 table QR stands, free', '免费送 5 个桌面二维码立牌'), Z('Designed for your industry, ready for your tables and counter.', '按你的行业设计，摆在桌上和柜台，顾客一扫就行。'))
    if rg is MY:
        items = [chat, live, stand,
                 ('video', Z('Free professional shop video shoot', '免费专业拍摄店铺视频'),
                  Z('A 30–60 second vertical video, filmed within 1 month of payment. Free on-site in KL and Selangor; other areas by arrangement.',
                    '30–60 秒竖版短视频，付款后 1 个月内拍摄。吉隆坡和雪兰莪免费上门，其他地区另行安排。')),
                 ('megaphone', Z('Free video promotion', '免费帮你推广视频'), Z("TCM posts and boosts your shop video on TCM's Facebook, Instagram and TikTok.", 'TCM 把你的店铺视频发到 TCM 的 Facebook、Instagram 和 TikTok，并投放推广。'))]
        note = Z('For the yearly plan only. Promotion helps more people see your shop; views and sales are not guaranteed.', '只限年付配套。推广能让更多人看到你的店，但不保证观看量或营业额。')
    else:
        items = [stand, chat, live]
        note = Z('For the yearly plan only, on top of every Scan Buddy feature.', '只限年付配套，在 Scan Buddy 全部功能之外另外送。')
    return dict(
        all=Z('Everything in Monthly', '包含月付配套的全部功能'),
        best=Z('Best value', '最划算'),
        h=Z('Yearly bonuses', '年付专属福利'),
        items=items,
        note=note,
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



def plan_eq(cur, per, unit, approx=False):
    """The yearly price worked out per month, set next to the yearly price ("S$488/year ≈ S$41/month"), its number
    in the bright gradient so the per-month price stands out."""
    return (f'<span class="plan-eq"><span class="plan-eq-sign">{"≈" if approx else "="}</span><span class="plan-cur">{cur}</span>'
            f'<b>{per}</b><span class="plan-unit">{esc(unit)}</span></span>')


def price_plan(name, price, unit, note, feats, msg, label, flag='', best=False, pay='', cls='', rg=None, lead='', extra='', ribbon='', pre='', eq='', sub=''):
    rg = rg or MY
    href = rg.link(pay, msg)
    track = rg.track(pay)
    secure = _secure(rg, pay) if rg.pay.get(pay) or rg is not MY or pay == 'sb_h' else ''
    fl = f'<span class="plan-flag">{esc(flag)}</span>' if flag else ''
    rib = f'<span class="plan-rib">{STAR}{esc(ribbon)}</span>' if ribbon else ''
    return f'''<div class="plan{' plan-best' if best else ''}{' ' + cls if cls else ''}" data-rv>{rib}
            <div class="plan-top"><span class="plan-name">{esc(name)}</span>{fl}</div>{f'<p class="pc-for">{esc(lead)}</p>' if lead else ''}
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span><span class="plan-num">{price}</span><span class="plan-unit">{esc(unit)}</span>{eq}</div>{f'<p class="plan-sub">{sub}</p>' if sub else ''}
            <p class="plan-note">{note}</p>{pre}
            {ticks(feats)}{extra}
            <a class="btn {'btn-primary' if best else 'btn-ghost'}" href="{href}" onclick="{track}" target="_blank" rel="noopener">{esc(label)}</a>{secure}
          </div>'''


def join_steps(product, rg=None):
    rg = rg or MY
    rows = [(Z('Choose your plan', '选择配套'), Z('Monthly or yearly. Tap the button on the plan you want.', '月付或年付，点击你要的配套按钮。')),
            (Z('Pay by card', '刷卡付款'), Z('Credit or debit card, processed securely by Stripe.', '信用卡或扣账卡，由 Stripe 安全处理。')),
            (Z('Get your invite code', '领取邀请码'), Z('Your Scan Buddy invite code appears on screen right after payment. We also WhatsApp you within one working day to get you started.', '付款后，Scan Buddy 邀请码马上显示在画面上。我们也会在一个工作日内 WhatsApp 你，帮你开始。'))]
    if rg is SG and rg.pay.get('sb_m') and rg.pay.get('sb_y'):
        rows[1] = (Z('Pay by card, in S$', '用新币刷卡付款'), Z('Credit or debit card, charged in Singapore dollars and processed securely by Stripe.', '信用卡或扣账卡，以新加坡元扣款，由 Stripe 安全处理。'))
    li = ''.join(f'<li data-rv><b>{i}</b><div><strong>{esc(t)}</strong><span>{esc(d)}</span></div></li>' for i, (t, d) in enumerate(rows, 1))
    return f'<ol class="join">{li}</ol>'


def plans_terms(rg, privacy=False, keys=('sb_m', 'sb_y')):
    """The small line under the plan cards: how payment works, Terms, and the customer portal once Stripe is live.
    keys: the plans on those cards. While one of them has no payment link, the line says its button opens WhatsApp."""
    pv = f' · <a href="/privacy">{esc(Z("Privacy", "隐私"))}</a>' if privacy else ''
    sg = rg is SG
    live = [k for k in keys if rg.pay.get(k)]
    portal = f' · <a href="{PORTAL}" target="_blank" rel="noopener">{esc(Z("Manage my subscription", "管理我的订阅"))}</a>'
    if len(live) == len(keys):
        lead = Z('Secure payment by Stripe, in Singapore dollars · Cancel subscriptions anytime ·', '由 Stripe 安全付款，以新加坡元计算 · 订阅随时可取消 ·') if sg else Z('Secure payment by Stripe · Cancel subscriptions anytime ·', '由 Stripe 安全付款 · 订阅随时可取消 ·')
    elif live:
        lead = (Z('Prices in Singapore dollars · Some buttons pay by card through Stripe · The others open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '价格以新加坡元计算 · 部分按钮通过 Stripe 刷卡付款 · 其他按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·') if sg else
                Z('Some buttons pay by card through Stripe · The others open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '部分按钮通过 Stripe 刷卡付款 · 其他按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·'))
    else:
        portal = ''
        lead = (Z('Prices in Singapore dollars · The buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '价格以新加坡元计算 · 按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·') if sg else
                Z('The buttons open WhatsApp, where we arrange payment with you · Cancel subscriptions anytime ·', '按钮会打开 WhatsApp，由我们和你安排付款 · 订阅随时可取消 ·'))
    return f'<p class="plans-terms" data-rv>{esc(lead)} <a href="/terms">{esc(Z("Terms", "条款"))}</a>{pv}{portal}</p>'


SB_REFERRAL_URL = 'https://scan.topcreationmedia.com/merchant/referral'   # the merchant's own referral link (sign-in first)


def sb_refer_html(t):
    """Wide referral banner under the Scan Buddy plan cards: refer a shop to the yearly plan, get 2 more months free
    for each one (stackable).
    TCM gradient with a red outline. t: title, body, eg, btn (already in the page language)."""
    return f'''<div class="sb-refer" data-rv data-testid="sb-refer">
          <span class="sb-refer-ic" aria-hidden="true">{icon('gift')}</span>
          <div class="sb-refer-tx"><b>{esc(t['title'])}</b><span>{esc(t['body'])}</span><small>{esc(t['eg'])}</small></div>
          <a class="btn btn-sm" href="{SB_REFERRAL_URL}" target="_blank" rel="noopener">{esc(t['btn'])}</a>
        </div>'''


def sb_refer_text(rg):
    c, y = rg.cur, rg.sb['yf']
    rs_en, rs_zh = ('Shops that join through a reseller do not count. ', '通过代理加入的商家不计算。') if rg is MY else ('', '')   # Singapore has no reseller programme
    return dict(title=Z('Refer a shop to Yearly, get 2 months free', '推荐朋友订阅年付，你免费多用 2 个月'),
                body=Z(f'Already using Scan Buddy? Every shop owner you refer who subscribes to the {c}{y} yearly plan gives you 2 more months of Scan Buddy, free. Refer more shops, get more months. {rs_en}Your referral link is in your merchant dashboard.',
                       f'已经在用 Scan Buddy？你推荐的老板每订阅一个 {c}{y} 年付配套，你的 Scan Buddy 就免费多用 2 个月。推荐越多，送越多。{rs_zh}推荐链接在你的 Scan Buddy 商家后台。'),
                eg=Z('Example: Shop A refers Shops B and C. Both subscribe yearly, Shop A gets 4 months free.', '例子：A 店推荐了 B 店和 C 店，两家都订阅年付，A 店就免费多用 4 个月。'),
                btn=Z('Get my referral link', '拿我的推荐链接'))


def sb_plans_inner(rg, swap=False):
    """Everything inside the Scan Buddy plans section: heading, the big per-month price, the plan cards and the
    lines under them. swap: the Singapore version carried (inert) on a Malaysian page, for site.js to swap in."""
    SB, A = rg.sb, rg.acad
    # The QR image is a static file (deploy/assets/scanbuddy-qr.svg) that opens SB_REGISTER_URL; regenerate it if the link changes.
    qr = '<img src="/assets/scanbuddy-qr.svg" alt="' + esc(Z('QR code that opens Scan Buddy', '打开 Scan Buddy 的二维码')) + '" width="132" height="132" loading="lazy">'
    feats = [Z('Google and Facebook reviews', 'Google 和 Facebook 评价'), Z('Dianping (大众点评) reviews', '大众点评评价'), Z('Xiaohongshu posts', '小红书笔记'),
             Z('Instagram Story and TikTok posts', 'Instagram 限时动态和 TikTok 贴文'),
             Z('Follow buttons: Facebook, Instagram, TikTok, Xiaohongshu', '一键关注：Facebook、Instagram、TikTok、小红书'), Z('Membership stamp card and birthday offers', '会员集章卡与生日优惠'),
             Z('AI writes reviews in 4 languages', 'AI 用 4 种语言写评价'), Z('Scan tracking', '扫码数据追踪')]
    bt = sb_bonus_text(rg)
    c, sg = rg.cur, rg is not MY
    sub = lambda total, per: f'<b>{c}{total}</b> {esc(per)}'
    mid = '\n          ' + sb_stands_html(bt) + '\n          '   # the stand showcase, full width under the three cards
    if sg:
        sec_head = head(esc(Z('Three ways to pay,', '三种付法，')) + ' <span class="accent">' + esc(Z('in Singapore dollars.', '以新加坡元计算。')) + '</span>', esc(Z('Scan Buddy plans', 'Scan Buddy 配套')), esc(Z('Every plan has every feature. Pay for 6 months or a year to pay less each month and get the bonuses.', '每个配套都包含全部功能。付半年或一年，每月更便宜，还有专属福利。')))
        half_note = Z('Yearly members get 5 stands plus live training.', '年付送 5 个立牌，还有直播教学。')   # Singapore: no shop video, ever
    else:
        sec_head = head(esc(Z('Three ways to pay.', '三种付法，')) + ' <span class="accent">' + esc(Z('The longer, the less each month.', '越长越省。')) + '</span>', esc(Z('Scan Buddy plans', 'Scan Buddy 配套')), esc(Z('Every plan has every feature. Pay for 6 months or a year to pay less each month and get the bonuses.', '每个配套都包含全部功能。付半年或一年，每月更便宜，还有专属福利。')))
        half_note = Z('Yearly members get 5 stands plus a shop video.', '年付送 5 个立牌，还有店铺视频。')
    half_t = dict(h=Z('6-month bonuses', '半年专属福利'), items=[('chat', Z("Members' WhatsApp Community", '会员 WhatsApp 社群'), next(x for x in bt['items'] if x[0] == 'chat')[2]), ('stand', Z('2 table QR stands, free', '免费送 2 个桌面二维码立牌'), next(x for x in bt['items'] if x[0] == 'stand')[2])],
                  note=half_note)
    mo = SB['m'] - SB['yper']   # Malaysia RM24, Singapore S$9 less than Monthly, every month
    fq = SB['save'] / SB['m']   # months of Monthly the yearly saving pays for: say "almost N" only when it is nearly N
    fn = int(fq)
    free = ((f'Almost {fn + 1} months free.', f'等于白送近\u00a0{fn + 1}\u00a0个月。') if fq - fn >= 0.75 else
            (f'Over {fn} months free.', f'等于白送\u00a0{fn}\u00a0个多月。'))
    ysave = (f'<span class="ys-big">{esc(Z("Save " + c + str(SB["save"]) + " a year", "一年省 " + c + str(SB["save"])))}</span>'
             f'<span class="ys-sm">{esc(Z(c + str(mo) + " less than Monthly, every month. " + free[0], "每月比月付少 " + c + str(mo) + "，" + free[1]))}</span>'
             f'<span class="ys-was">{esc(Z("Billed once a year. Normally", "一年付一次。原价"))} <s>{c}{SB["full"]}</s></span>')
    cards = (price_plan(Z('Monthly', '月付'), SB['m'], Z('/month', '/月'), esc(Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。')), feats, rg.msg['sb_m'], Z('Start monthly', '开始月付'), pay='sb_m', cls='plan-m', rg=rg, sub=sub(SB['m'], Z('/ month', '/ 月')))
             + '\n          ' + price_plan(Z('Half-year', '半年'), SB['hper'], Z('/month', '/月'), esc(Z('Billed every 6 months. Normally', '每 6 个月付一次。原价')) + f' <s>{c}{SB["hfull"]}</s>', [Z('All 8 Monthly features', '包含月付全部 8 项功能')], rg.msg['sb_h'], Z('Subscribe for 6 months', '订阅半年'), flag=Z(f'Save {c}{SB["hsave"]}', f'省 {c}{SB["hsave"]}'), pay='sb_h', cls='plan-h', rg=rg, extra=sb_bonus_html(half_t), sub=sub(SB['hf'], Z('/ 6 months', '/ 6 个月')))
             + '\n          ' + price_plan(Z('Yearly', '年付'), SB['yper'], Z('/month', '/月'), ysave, [Z('All 8 Monthly features', '包含月付全部 8 项功能')], rg.msg['sb_y'], Z('Subscribe yearly', '订阅年付'), flag=Z(f'Save {c}{SB["save"]} ({SB["pct"]}%)', f'省 {c}{SB["save"]}（{SB["pct"]}%）'), best=True, pay='sb_y', cls='plan-y', rg=rg, extra=sb_bonus_html(bt), ribbon=bt['best'], sub=sub(SB['yf'], Z('/ year', '/ 年')))
             + mid)
    grid = 'plans plans-3'
    inc = Z('AI Academy Yearly includes 12 months of Scan Buddy and every course: ' + rg.cur + A['ytotal'] + ' a year.', 'AI 学院年付已包含 12 个月 Scan Buddy 和全部课程：每年 ' + rg.cur + A['ytotal'] + '。')
    return f'''{sb_sg_note() if swap else ''}
        {sec_head}
        <div class="{grid}">
          {cards}
        </div>
        {sb_refer_html(sb_refer_text(rg))}
        {plans_terms(rg, keys=('sb_m', 'sb_h', 'sb_y'))}
        <div class="apply"{'' if swap else ' data-rv'}>
          <div class="apply-qr">{qr}</div>
          <div><b>{esc(Z('Apply as a merchant', '申请成为商家'))}</b><span>{esc(Z('Already have your invite code? Scan the QR code or tap the button to create your Scan Buddy account.', '已经有邀请码？扫描二维码或点击按钮，建立你的 Scan Buddy 账户。'))}</span></div>
          <a class="btn btn-ghost btn-sm" href="{SB_REGISTER_URL}" target="_blank" rel="noopener">{esc(Z('Register your shop', '登记你的店'))}</a>
        </div>
        <div class="offer"{'' if swap else ' data-rv'}>
          <div><b>{esc(Z('Want the courses too?', '也想上课？'))}</b><span>{esc(inc)}</span></div>
          <a class="btn btn-ghost btn-sm" href="{rg.pre}/membership">{esc(Z('See the AI Academy plans', '了解 AI 学院配套'))}</a>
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


# ------------------------------------------------ AI Academy: Monthly, Yearly and the Masterclass
CMP_IC = {
    'tool': '<path d="M12 3l2.4 4.9 5.4.8-3.9 3.8.9 5.4-4.8-2.5-4.8 2.5.9-5.4L4.2 8.7l5.4-.8z"/>',
    'play': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5l5 2.5-5 2.5z"/>',
    'live': '<circle cx="12" cy="12" r="2.5"/><path d="M7.5 7.5a6.4 6.4 0 000 9M16.5 7.5a6.4 6.4 0 010 9M4.6 4.6a10.5 10.5 0 000 14.8M19.4 4.6a10.5 10.5 0 010 14.8"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    'class': '<path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.5V16c0 1.4 2.2 3 5 3s5-1.6 5-3v-4.5"/>',
    'guide': '<path d="M12 21s-7-4.4-7-10a7 7 0 0114 0c0 5.6-7 10-7 10z"/><path d="M9.2 11l2 2 3.6-3.8"/>',
}


def _secure(rg, pay, cls=''):
    """The small line under a plan button: card checkout by Stripe, or WhatsApp while that plan has no payment link."""
    t = Z('Secure checkout by Stripe', '由 Stripe 安全付款') if rg.pay.get(pay) else Z('Opens WhatsApp to arrange payment', '打开 WhatsApp 安排付款')
    return f'<p class="plan-secure{" " + cls if cls else ""}">{esc(t)}</p>'


def _btn(rg, pay, label, cls):
    return f'<a class="btn {cls}" href="{rg.link(pay, rg.msg[pay])}" onclick="{rg.track(pay)}" target="_blank" rel="noopener">{esc(label)}</a>'


# Offline class (Masterclass, Malaysia and Singapore) policy, used on the class cards, the FAQ and the Terms. Payment
# comes first; a class opens at 20 paid students.
CLASS_POLICY_EN = "If your class hasn't reached 20 students, you can move to a later class for free. If no class has opened within 90 days of your payment, you get a full refund."
CLASS_POLICY_ZH = '如果你的班还没满 20 人，你可以免费改到之后的班；如果付款后 90 天内都没有开班，我们全额退款。'


def acad_text(rg):
    """Every sentence of the three AI Academy plans, for this edition (currency and numbers from rg)."""
    A, M, c, sby = rg.acad, rg.mc, rg.cur, rg.cur + rg.sb['yf']
    n, last = A['stages'], A['stages'] + 1
    return dict(
        m_lead=Z('Start small. A new stage of courses opens with every month you pay.', '轻松开始。每成功付款 1 个月，就解锁下一阶段的课程。'),
        m_note=Z('Billed monthly. Cancel anytime.', '按月付款，随时可以取消。'),
        m_flag=Z('Cancel anytime', '随时取消'),
        m_feats=[Z('Each paid month unlocks the next stage of courses', '每成功付款 1 个月，解锁下一阶段课程'),
                 Z(f'From month {last}, every course is open', f'第 {last} 个月起，全部课程开放'),
                 Z('Monthly live class with Q&A', '每月一堂直播课与问答'),
                 Z('Free previews of the stages still locked', '未解锁的阶段可以免费试看')],
        m_not=Z('Scan Buddy is not included.', '不包含 Scan Buddy。'),
        m_btn=Z('Join monthly', '报名月付'),
        stg_h=Z('How the courses unlock', '课程怎么解锁'),
        stg_m=lambda i: Z(f'Month {i}', f'第 {i} 个月'), stg_s=lambda i: Z(f'Stage {i}', f'第 {i} 阶段'),
        stg_all=Z(f'Month {last} onwards', f'第 {last} 个月起'), stg_all_s=Z('All', '全部'),
        y_lead=Z('Every course open from day one, plus Scan Buddy for your shop.', '第一天就开放全部课程，再加上给店铺用的 Scan Buddy。'),
        y_note=Z(f"About {c}{A['per']} a month. 12 monthly payments would be {c}{A['full']}.", f"约每月 {c}{A['per']}。12 次月付合计 {c}{A['full']}。"),
        y_flag=Z(f"Save {c}{A['save']}", f"省 {c}{A['save']}"),
        y_best=Z('Best value', '最划算'),
        y_feats=[Z('Every course unlocked from day one', '第一天就解锁全部课程'), Z('New courses included as they are released', '新课程推出后也包含在内'), Z('Monthly live class with Q&A', '每月一堂直播课与问答')],
        y_bonus=dict(h=Z('Yearly bonus', '年付专属福利'),
                     items=[('stand', Z('12 months of Scan Buddy included', '已包含 12 个月 Scan Buddy'), Z(f'Scan Buddy alone is {sby} a year. With AI Academy Yearly you do not pay for it.', f'Scan Buddy 单独订阅是每年 {sby}，报名 AI 学院年付就不用另外付。')),
                            ('live', Z('No waiting for stages', '不用等阶段解锁'), Z('Monthly members unlock one stage a month. Yearly members get every course on the day they join.', '月付会员每月解锁一个阶段，年付会员报名当天就能看全部课程。'))],
                     note=Z('Scan Buddy runs for the same 12 months as your yearly plan.', 'Scan Buddy 的使用期与你的年付配套相同，共 12 个月。')),
        y_btn=Z('Join yearly', '报名年付'),
        c_lead=Z(f"{M['classes']} classes in a room with a trainer, then {M['months']} months online.", f"{M['classes']} 堂课和导师面对面，接着 {M['months']} 个月线上学习。"),
        c_unit=Z('one payment', '一次付清'),
        c_note=Z(f"One month of in-person classes. {M['months']} months of online access.", f"线下上课 1 个月，线上使用期 {M['months']} 个月。"),
        c_flag=Z('In person', '线下上课'),
        c_feats=[Z(f"{M['classes']} in-person classes of {M['hours']} hours each, within one month", f"1 个月内 {M['classes']} 堂线下课，每堂 {M['hours']} 小时"),
                 Z(f"{M['months']} months of the AI Academy: watch every recording, live class and update as often as you like", f"{M['months']} 个月内 AI 学院所有录影、直播、更新无限看"),
                 Z(f"A monthly livestream just for Masterclass students, during your {M['months']} months", f"{M['months']} 个月内，每月一场大师班学员专属直播"),
                 Z('Course notes, prompt templates and checklists are yours for life', '课程讲义、prompt 模板、操作清单终身保留')],
        c_bonus=dict(h=Z('Included with the Masterclass', '大师班已包含'),
                     items=[('stand', Z(f"{M['months']} months of Scan Buddy included", f"已包含 {M['months']} 个月 Scan Buddy"), Z(f"Scan Buddy alone is {c}{rg.sb['m']} a month. With the Masterclass you do not pay for it.", f"Scan Buddy 单独订阅是每月 {c}{rg.sb['m']}，报名大师班就不用另外付。")),
                            ('shield', Z('Learning promise', '学会保证'), Z('Attended both classes, did the practice tasks and still cannot do it? Free retake or 1-to-1 coaching.', '两堂课都出席、练习也做了，还是不会？免费重上或一对一辅导。'))],
                     note=Z('The learning promise has conditions. See the Terms.', '学会保证须符合条件，详情请看条款。')),
        c_renew=Z(f"Course notes, prompt templates and checklists are yours for life. After {M['months']} months, keep watching new AI Academy content at the student price of {c}{A['alum']} a month.",
                  f"课程讲义、prompt 模板、操作清单终身保留；{M['months']} 个月后可用学员价 {c}{A['alum']}/月 继续看 AI 学院新内容。"),
        c_when=Z('Pay to hold your seat. A class starts once it has 20 students; we then confirm the dates and venue with your class on WhatsApp. ' + CLASS_POLICY_EN,
                 '付款即可留位。满 20 人就开班，届时我们会通过 WhatsApp 和你这一班确认上课日期与地点。' + CLASS_POLICY_ZH),
        c_live=Z('Next class: {x}/{min} joined. It starts once {min} have joined.', '下一班已报 {x}/{min}，满 {min} 人开班。'),
        c_live_full=Z('Next class: {x} joined, enough to start. Dates are being confirmed; you can still join.', '下一班已报 {x} 人，已达开班人数，正在确认日期，现在仍可报名。'),
        c_btn=Z('Join the Masterclass', '报名大师班'),
    )


def stage_strip(rg, t):
    """Monthly plan: the progressive unlock as a small picture. One stage per paid month, then everything."""
    n = rg.acad['stages']
    li = ''.join(f'<li><b>{i}</b><span>{esc(t["stg_s"](i))}</span></li>' for i in range(1, n + 1))
    last = f'<li class="stg-all"><b>{n + 1}+</b><span>{esc(t["stg_all_s"])}</span></li>'
    aria = esc(Z(f'Months 1 to {n} unlock one stage each. From month {n + 1}, every course is open.', f'第 1 至第 {n} 个月每月解锁一个阶段。第 {n + 1} 个月起，全部课程开放。'))
    return f'<div class="stg"><p class="stg-h">{esc(t["stg_h"])}</p><ol class="stg-l" aria-label="{aria}">{li}{last}</ol><p class="stg-k">{esc(Z(f"The number is the paid month. From month {n + 1}, every course is open.", f"数字是已付款的月份。第 {n + 1} 个月起，全部课程开放。"))}</p></div>'


def cohort_live(rg, text, full):
    """Live "next class: X/20 joined" line for the Masterclass (site.js fills it from the Scan Buddy worker; hidden until the
    numbers arrive, and when they cannot be read). Malaysia and Singapore are counted separately."""
    region = 'sg' if rg is not MY else 'my'
    return (f'<p class="cohort-live" data-cohort="{region}" data-l-cohort="{esc(text)}" data-l-cohort-full="{esc(full)}" role="status" hidden>'
            f'<span class="cohort-live-t" data-cohort-out></span><span class="cohort-live-bar" aria-hidden="true"><i data-cohort-bar></i></span></p>')


def acad_cards(rg=None, offers=True):
    """AI Academy Monthly, AI Academy Yearly (best value, with the gold bonus box) and the Masterclass, side by side."""
    rg = rg or MY
    A, M, t = rg.acad, rg.mc, acad_text(rg)
    def card(key, cls, name, flag, lead, price, unit, note, body, pay, label, kind, rib=''):
        r = f'<span class="plan-rib">{STAR}{esc(rib)}</span>' if rib else ''
        return f'''<div class="plan ap ap-{key}{' ' + cls if cls else ''}" data-plan="{key}" data-rv>{r}
            <div class="plan-top"><span class="plan-name">{esc(name)}</span><span class="plan-flag">{esc(flag)}</span></div>
            <p class="pc-for">{esc(lead)}</p>
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span>{price}<span class="plan-unit">{esc(unit)}</span></div>
            <p class="plan-note">{esc(note)}</p>
            {body}
            {_btn(rg, pay, label, kind)}{_secure(rg, pay)}
          </div>'''
    monthly = card('acad_m', '', ACAD_NAME_M, t['m_flag'], t['m_lead'], A['m'], Z('/month', '/月'), t['m_note'],
                   stage_strip(rg, t) + ticks(t['m_feats']) + f'<p class="pc-not">{esc(t["m_not"])}</p>', 'acad_m', t['m_btn'], 'btn-ghost')
    yearly = card('acad_y', 'plan-best plan-y', ACAD_NAME_Y, t['y_flag'], t['y_lead'], A['ytotal'], Z('/year', '/年'), t['y_note'],
                  ticks(t['y_feats']) + sb_bonus_html(t['y_bonus']), 'acad_y', t['y_btn'], 'btn-primary', rib=t['y_best'])
    master = card('mc', 'plan-live', MC_NAME, t['c_flag'], t['c_lead'], M['price'], t['c_unit'], t['c_note'],
                  ticks(t['c_feats']) + sb_bonus_html(t['c_bonus']) + f'<p class="ap-renew">{esc(t["c_renew"])}</p><p class="ap-when">{esc(t["c_when"])}</p>{cohort_live(rg, t["c_live"], t["c_live_full"])}', 'mc', t['c_btn'], 'btn-primary')
    return f'''<div class="plans three aps seq">
          {monthly}
          {yearly}
          {master}
        </div>
        {mc_offers(rg) if offers else ''}'''


def mc_offers(rg=None):
    """Under the Masterclass offer, two gold-outlined cards: 二人同行 (two seats in one payment) and the student referral
    (friend saves, the student gets one more month; no cash). The referral card is hidden while REFERRAL_ON is False."""
    rg = rg or MY
    M, c = rg.mc, rg.cur
    for _p in (c + M['duo'], c + M['duo_full']):
        Z(_p, _p)   # a price is the same in Chinese
    duo_rules = [Z(f"Two seats in the same class. Each person gets their own {M['months']} months of the AI Academy and Scan Buddy.", f"两个名额同一班上课，每人各有 {M['months']} 个月 AI 学院和 Scan Buddy。"),
                 Z('Name the second person within 30 days of paying. They get their own class page.', '付款后 30 天内填写第二位学员，对方会有自己的班级页面。'),
                 Z('Cannot be combined with a referral code.', '不可与推荐码同时使用。')]
    duo = f'''<div class="mcx-card mcx-duo" id="duo" data-plan="mc_duo">
            <p class="otag">{esc(Z('Two-person pass', '二人同行'))}</p>
            <p class="mcx-t">{esc(Z(f"Two-person pass {c}{M['duo']}: save {c}{M['duo_save']} for two", f"二人同行 {c}{M['duo']}，两人省 {c}{M['duo_save']}"))}</p>
            <p class="mcx-price"><span class="mcx-now"><span class="plan-cur">{c}</span>{M['duo']}</span><s>{esc(c + M['duo_full'])}</s><span class="mcx-unit">{esc(Z('for two, one payment', '两人，一次付清'))}</span></p>
            <p class="mcx-d">{esc(Z('Come with a friend, a partner or a colleague, and learn together.', '带朋友、伴侣或同事一起来学。'))}</p>
            <ul class="mcx-l">{''.join(f'<li>{esc(x)}</li>' for x in duo_rules)}</ul>
            {_btn(rg, 'mc_duo', Z('Join as two', '二人同行报名'), 'btn-primary')}{_secure(rg, 'mc_duo')}
          </div>'''
    ref = ''
    if REFERRAL_ON:
        steps = [Z('After you pay, your own referral code is on your class page and in your confirmation email.', '付款后，你的专属推荐码会显示在你的班级页面和确认电邮里。'),
                 Z(f"Your friend enters it at checkout for the Masterclass and saves {c}{M['ref_off']}.", f"朋友报名大师班时在付款页输入，立刻省 {c}{M['ref_off']}。"),
                 Z('Once their payment goes through, your extra month is added automatically, for every friend.', '朋友付款成功后，系统自动帮你多加 1 个月，每推荐一位加一次。')]
        ref = f'''<div class="mcx-card mcx-ref" id="student-refer">
            <p class="otag">{esc(Z('Student referral', '学员推荐'))}</p>
            <p class="mcx-t">{esc(Z(f"Students refer friends: your friend saves {c}{M['ref_off']}, you get 1 more month of Scan Buddy + AI Academy", f"学员推荐朋友：朋友省 {c}{M['ref_off']}，你多 1 个月 Scan Buddy + AI 学院"))}</p>
            <ol class="mcx-l mcx-steps">{''.join(f'<li>{esc(x)}</li>' for x in steps)}</ol>
            <p class="mcx-fine">{esc(Z('For Masterclass students. The code works on the single Masterclass only, not on the two-person pass. No cash rewards, and you cannot use your own code. A refunded payment does not count. If your Scan Buddy renews automatically, one month’s fee comes off your next charge instead.', '只限大师班学员。推荐码只适用于单人大师班，不适用于二人同行。没有现金奖励，不能使用自己的推荐码。退款的付款不计算。Scan Buddy 自动续费的会员：下次扣款自动扣除 1 个月费用。'))}</p>
          </div>'''
    return f'''<div class="mcx{'' if ref else ' mcx-one'}" data-rv>
          {duo}
          {ref}
        </div>'''


ACAD_KEYS = ('acad_m', 'acad_y', 'mc')


def compare_table(rg=None):
    """What each of the three plans includes, row by row. A cell is a tick, a dash or a short text."""
    rg = rg or MY
    A, M, c = rg.acad, rg.mc, rg.cur
    def ic(k):
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{CMP_IC[k]}</svg>'
    yes = f'<span class="cx-y" role="img" aria-label="{esc(Z("Included", "包含"))}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'
    no = f'<span class="cx-n" role="img" aria-label="{esc(Z("Not included", "不包含"))}"></span>'
    rows = [
        ('play', Z('Courses', '课程'), Z('One new stage each paid month', '每付款 1 个月解锁一个阶段'), Z('All, from day one', '第一天全部开放'), Z(f"All, for {M['months']} months", f"全部开放，{M['months']} 个月")),
        ('doc', Z('New courses', '新课程'), Z(f"From month {A['stages'] + 1}", f"第 {A['stages'] + 1} 个月起"), True, True),
        ('live', Z('Monthly live class', '每月直播课'), True, True, Z('Monthly Masterclass live + replays', '每月大师班专属直播 + 回放')),
        ('tool', 'Scan Buddy', False, Z('12 months', '12 个月'), Z(f"{M['months']} months", f"{M['months']} 个月")),
        ('class', Z('In-person classes', '线下课'), False, False, Z(f"{M['classes']} classes, {M['hours']} hours each", f"{M['classes']} 堂，每堂 {M['hours']} 小时")),
        ('guide', Z('Learning promise', '学会保证'), False, False, True),
    ]
    def cell(v, cls):
        inner = yes if v is True else no if v is False else f'<span class="cx-t">{esc(v)}</span>'
        return f'<div class="cx-cell{cls}">{inner}</div>'
    body = ''.join(f'<div class="cx-row"><div class="cx-label"><i>{ic(k)}</i>{esc(l)}</div>{cell(a, "")}{cell(b, " cx-ycell")}{cell(d, " cx-livecell")}</div>' for k, l, a, b, d in rows)
    for _p in (c + str(A['m']), c + A['ytotal'], c + M['price']):
        Z(_p, _p)   # a price is the same in Chinese
    return f'''<div class="cx cx3 acx" data-rv>
          <div class="cx-head">
            <div class="cx-intro"><b>{esc(Z('What is the difference?', '有什么不同？'))}</b><span>{esc(Z('Monthly opens the courses stage by stage. Yearly opens everything at once and adds Scan Buddy. The Masterclass adds two classes with a trainer in the room.', '月付一个阶段一个阶段解锁课程。年付一次开放全部课程，还包含 Scan Buddy。大师班多了两堂和导师面对面的课。'))}</span></div>
            <div class="cx-col"><small>{esc(Z('Monthly', '月付'))}</small><b>{esc(Z('Stage by stage', '逐步解锁'))}</b></div>
            <div class="cx-col cx-yhead"><em>{esc(Z('Best value', '最划算'))}</em><small>{esc(Z('Yearly', '年付'))}</small><b>{esc(Z('Everything + Scan Buddy', '全部课程 + Scan Buddy'))}</b></div>
            <div class="cx-col cx-livehead"><small>{esc(MC_NAME)}</small><b>{esc(Z('In person + online', '线下 + 线上'))}</b></div>
          </div>
          {body}
          <div class="cx-row cx-price"><div class="cx-label">{esc(Z('Price', '价格'))}</div><div class="cx-cell"><b>{c}{A['m']}</b><span>{esc(Z('a month', '每月'))}</span></div><div class="cx-cell cx-ycell"><b>{c}{A['ytotal']}</b><span>{esc(Z('a year', '每年'))}</span></div><div class="cx-cell cx-livecell"><b>{c}{M['price']}</b><span>{esc(Z('one payment', '一次付清'))}</span></div></div>
          <div class="cx-row cx-cta"><div class="cx-label"></div><div class="cx-cell">{_btn(rg, 'acad_m', Z('Join', '报名'), 'btn-ghost btn-sm')}</div><div class="cx-cell cx-ycell">{_btn(rg, 'acad_y', Z('Join', '报名'), 'btn-primary btn-sm')}</div><div class="cx-cell cx-livecell">{_btn(rg, 'mc', Z('Join', '报名'), 'btn-ghost btn-sm')}</div></div>
        </div>'''


def acad_join(rg=None):
    """Three steps from choosing a plan to getting in. Describes card checkout only for the plans that have it."""
    rg = rg or MY
    if rg.acad_paid:
        pay = (Z('Pay by card', '刷卡付款') if rg is MY else Z('Pay by card, in S$', '用新币刷卡付款'),
               Z('Credit or debit card, processed securely by Stripe.', '信用卡或扣账卡，由 Stripe 安全处理。') if rg is MY else Z('Credit or debit card, charged in Singapore dollars and processed securely by Stripe.', '信用卡或扣账卡，以新加坡元扣款，由 Stripe 安全处理。'))
        first = Z('Tap the button on the plan you want.', '点击你要的配套按钮。')
    else:
        pay = (Z('Confirm and pay', '确认并付款') if rg is MY else Z('Pay in Singapore dollars', '用新加坡元付款'),
               Z('Our team confirms your plan and arranges payment with you.', '我们的团队和你确认配套，并安排付款。') if rg is MY else Z('Our team confirms your plan and arranges payment in S$ with you.', '我们的团队和你确认配套，并安排以新币付款。'))
        first = Z('Tap the button on the plan you want. It opens WhatsApp with your plan already written.', '点击你要的配套按钮，会打开 WhatsApp，配套内容已经帮你写好。')
    rows = [(Z('Choose your plan', '选择配套'), first), pay,
            (Z('Get your access', '开通使用'), Z('We send your Academy login, normally within one working day. Yearly and Masterclass members also get their Scan Buddy invite code.', '我们一般会在一个工作日内发出你的学院登入资料。年付和大师班学员还会收到 Scan Buddy 邀请码。'))]
    li = ''.join(f'<li data-rv><b>{i}</b><div><strong>{esc(a)}</strong><span>{esc(d)}</span></div></li>' for i, (a, d) in enumerate(rows, 1))
    return f'<ol class="join">{li}</ol>'


def learn_ways(rg=None, offers=True):
    """AI Academy and Marketing Academy pages: the three plans, with the referral offer under them."""
    rg = rg or MY
    return f'''    <section class="tile tile-dark" id="ways">
      <div class="wrap">
        {head(esc(Z('Three ways to join', '三种报名方式')) + ' <span class="accent">' + esc(Z('the AI Academy.', 'AI 学院。')) + '</span>', esc(Z('Plans and prices', '配套与价格')), esc(Z('Monthly opens the courses stage by stage. Yearly opens everything and includes Scan Buddy. The Masterclass adds two classes in person.', '月付逐步解锁课程。年付开放全部课程，并包含 Scan Buddy。大师班多了两堂线下课。')))}
        {acad_cards(rg, offers)}
        {refer_box(rg)}
        {plans_terms(rg, keys=ACAD_KEYS)}
        <p class="cmp-note" data-rv><a href="{rg.pre}/membership#compare">{esc(Z('Compare the three plans side by side', '把三个配套放在一起比较'))}</a></p>
      </div>
    </section>'''


def acad_price(rg, zh=False):
    """'RM250 a month, or RM2,500 a year' for the AI Academy, in this edition's currency."""
    A = rg.acad
    return (f"每月 {rg.cur}{A['m']}，或每年 {rg.cur}{A['ytotal']}" if zh else f"{rg.cur}{A['m']} a month, or {rg.cur}{A['ytotal']} a year")


def acad_line(rg, zh=False):
    """One sentence with all three prices, for FAQ answers and meta text."""
    A, M, c = rg.acad, rg.mc, rg.cur
    if zh:
        return f"AI 学院月付每月 {c}{A['m']}，AI 学院年付每年 {c}{A['ytotal']}（含 12 个月 Scan Buddy），大师班 {c}{M['price']} 一次付清"
    return f"AI Academy Monthly is {c}{A['m']} a month, AI Academy Yearly is {c}{A['ytotal']} a year (with 12 months of Scan Buddy), and the Masterclass is {c}{M['price']}, one payment"


def acad_faq(rg=None):
    """The questions every page with the plan cards answers."""
    rg = rg or MY
    A, M, c, sby = rg.acad, rg.mc, rg.cur, rg.cur + rg.sb['yf']
    n = A['stages']
    return [
        (Z('How much is the TCM AI Academy?', 'TCM AI 学院的 AI 课程多少钱？'),
         Z(f"There are three ways to join. {acad_line(rg)}. Paying yearly saves {c}{A['save']} against 12 monthly payments ({c}{A['full']}).",
           f"有三种报名方式。{acad_line(rg, True)}。年付比 12 次月付（{c}{A['full']}）省 {c}{A['save']}。")),
        (Z('How does AI Academy Monthly unlock the courses?', 'AI 学院月付的课程是怎么解锁的？'),
         Z(f"Stage by stage. Each successfully paid month unlocks the next stage of courses: one stage a month for months 1 to {n}. From month {n + 1}, every course is open. You join the monthly live class from your first month, and you can watch free previews of the stages you have not unlocked yet. Scan Buddy is not included. Cancel anytime.",
           f"一个阶段一个阶段解锁。每成功付款 1 个月，就解锁下一阶段的课程：第 1 至第 {n} 个月，每月解锁一个阶段。第 {n + 1} 个月起，全部课程开放。从第一个月起就可以参加每月直播课，还没解锁的阶段可以免费试看。不包含 Scan Buddy。随时可以取消。")),
        (Z('What do I get with AI Academy Yearly?', 'AI 学院年付包含什么？'),
         Z(f"Every course is unlocked from day one, including new courses as they are released, plus the monthly live class and 12 months of Scan Buddy. Scan Buddy alone is {sby} a year, so it is included at no extra cost. AI Academy Yearly is {c}{A['ytotal']} a year.",
           f"第一天就解锁全部课程，之后推出的新课程也包含在内，另外还有每月直播课和 12 个月 Scan Buddy。Scan Buddy 单独订阅是每年 {sby}，报名年付就不用另外付。AI 学院年付每年 {c}{A['ytotal']}。")),
        (Z('What is the Masterclass?', '大师班是什么？'),
         Z(f"One payment of {c}{M['price']}. In one month you attend {M['classes']} in-person classes of {M['hours']} hours each with our trainers. You also get {M['months']} months of the AI Academy (every recording, live class and update, as often as you like), a dedicated monthly livestream for Masterclass students during those {M['months']} months, and {M['months']} months of Scan Buddy. The course notes, prompt templates and checklists are yours for life. After {M['months']} months, you can keep watching new AI Academy content at the student price of {c}{A['alum']} a month. Coming with someone? The two-person pass is {c}{M['duo']} for two. You pay to hold your seat and a class starts once it has 20 students. " + CLASS_POLICY_EN,
           f"{c}{M['price']}，一次付清。在 1 个月内到现场上 {M['classes']} 堂课，每堂 {M['hours']} 小时，由导师面对面教学。另外包含 {M['months']} 个月 AI 学院（所有录影、直播、更新无限看）、这 {M['months']} 个月内每月一场大师班学员专属直播，以及 {M['months']} 个月 Scan Buddy。课程讲义、prompt 模板、操作清单终身保留；{M['months']} 个月后可用学员价 {c}{A['alum']}/月 继续看 AI 学院新内容。两个人一起来？二人同行两人 {c}{M['duo']}。付款即可留位，满 20 人开班。" + CLASS_POLICY_ZH)),
        (Z('Which plan should I choose?', '我该选哪一个配套？'),
         Z('Choose Monthly to start small and learn stage by stage. Choose Yearly if you want every course at once and Scan Buddy for your shop: it is the best value. Choose the Masterclass if you learn best with a trainer in the room.',
           '想轻松开始、一个阶段一个阶段学，选月付。想一次看全部课程，店铺也要用 Scan Buddy，选年付，最划算。喜欢导师面对面教，选大师班。')),
        (Z('What if I cannot learn it?', '学不会怎么办？'),
         Z('The learning promise is for the Masterclass. Attend both classes and do the practice tasks. If you still cannot do it, we arrange a free retake or one-to-one coaching until you can. See our Terms for the conditions. AI Academy Monthly has no lock-in: cancel anytime.',
           '学会保证适用于大师班。两堂课都出席、完成练习，如果还是不会，我们会安排免费重上或一对一辅导，直到你学会为止。条件请看条款。AI 学院月付没有绑约，随时可以取消。')),
    ]


# Referral offer under the plan cards (owner's rule, no cash): 3 friends on the same AI Academy plan make yours free.
# AI Academy Monthly and Yearly only. The Masterclass is not part of it: it has the student referral (mc_offers).
REFER_COND_ZH = '朋友必须成功付款：月付在朋友付完第一个月后才计算。退款的不计算。不能推荐自己。不能与其他优惠同时使用。每推荐 3 位朋友送一次，可以累积。奖励不能换成现金。'
REFER_COND = Z('Your friends must pay successfully: a monthly plan counts after their first month is paid. Refunded payments do not count. You cannot refer yourself. It cannot be combined with other offers. Rewards add up for every 3 friends. Rewards cannot be exchanged for cash.', REFER_COND_ZH)
REFER_RULES = [(Z('3 friends join Yearly', '3 位朋友报名年付'), Z('1 free year', '送你 1 年')),
               (Z('3 friends join Monthly', '3 位朋友报名月付'), Z('3 free months', '送你 3 个月'))]
REFER_MC = Z('For AI Academy Monthly and Yearly. The Masterclass has its own student referral instead.', '适用于 AI 学院月付和年付。大师班另有学员推荐。')


def refer_msg(rg):
    return Z("Hi, I'm in Singapore. I want to refer friends to the TCM AI Academy.", '你好，我在新加坡，想推荐朋友报名 TCM AI 学院。') if rg is SG else Z('Hi, I want to refer friends to the TCM AI Academy.', '你好，我想推荐朋友报名 TCM AI 学院。')


def refer_box(rg=None):
    """The referral offer under the plan cards, as a red highlight box: the two AI Academy rules, a WhatsApp link and the
    conditions (tap to open)."""
    rg = rg or MY
    gift = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8h14v-8M12 8v12M12 8c-1.5-3.5-5.5-4-5.5-1.5S10 8 12 8zm0 0c1.5-3.5 5.5-4 5.5-1.5S14 8 12 8z"/></svg>'
    rules = ''.join(f'<li><span>{esc(a)}</span><b>{esc(b)}</b></li>' for a, b in REFER_RULES)
    return f'''<div class="refer refer-red" id="refer" data-rv>
          <div class="refer-ic">{gift}</div>
          <div class="refer-body">
            <p class="otag otag-red">{esc(Z('Referral offer', '推荐优惠'))}</p>
            <p class="refer-t">{esc(Z('Refer 3 friends to the AI Academy, yours is free', '推荐 3 位朋友报名 AI 学院，你的配套免费'))}</p>
            <p class="refer-d">{esc(Z('Refer 3 friends who pay for the same AI Academy plan as you, and you get that plan free.', '推荐 3 位朋友报名和你一样的 AI 学院配套，你的配套就免费。'))}</p>
            <ul class="refer-l">{rules}</ul>
            <p class="refer-how">{esc(REFER_MC)}</p>
            <p class="refer-how">{esc(Z('Your friends just tell us your name on WhatsApp when they sign up.', '朋友报名时，WhatsApp 告诉我们推荐人名字即可。'))} <a class="refer-wa" href="{wa(refer_msg(rg))}" onclick="{CONV}" target="_blank" rel="noopener">{esc(Z('WhatsApp us', 'WhatsApp 我们'))}</a></p>
            <details class="refer-c"><summary>{esc(Z('Conditions', '条件'))}</summary><p>{esc(REFER_COND)}</p></details>
          </div>
        </div>'''


def refer_faq():
    """The same offer as an FAQ entry, for the pages with the plan cards."""
    return (Z('Do you have a referral offer?', '推荐朋友有优惠吗？'),
            Z('Yes, and it is free learning, not cash. Refer 3 friends who pay for the same AI Academy plan as you and you get that plan free: 3 friends on AI Academy Yearly give you 1 free year, and 3 friends on AI Academy Monthly give you 3 free months. Your friends just tell us your name on WhatsApp when they sign up. Conditions: ' + REFER_COND + ' ' + REFER_MC,
              '有，送的是免费课程，不是现金。推荐 3 位朋友报名和你一样的 AI 学院配套，你的配套就免费：3 位朋友报名 AI 学院年付，送你 1 年；3 位朋友报名 AI 学院月付，送你 3 个月。朋友报名时，WhatsApp 告诉我们推荐人名字即可。条件：' + REFER_COND_ZH + '适用于 AI 学院月付和年付。大师班另有学员推荐。'))


def acad_ld(rg=None):
    """JSON-LD Product for the TCM AI Academy with its three offers, in this edition's currency."""
    rg = rg or MY
    A, M, url = rg.acad, rg.mc, SITE + (rg.pre + '/membership').lstrip('/')
    def offer(name, price, pay, desc):
        o = {'@type': 'Offer', 'name': name, 'description': desc, 'price': str(price).replace(',', ''), 'priceCurrency': rg.iso, 'url': rg.pay.get(pay) or url + '#plans', 'availability': 'https://schema.org/InStock'}
        if rg is SG:
            o['eligibleRegion'] = {'@type': 'Country', 'name': 'Singapore'}
        return o
    return {'@type': 'Product', 'name': 'TCM AI Academy',
            'description': Z('AI and marketing courses with a monthly live class. Monthly unlocks one stage of courses with each paid month. Yearly opens every course from day one and includes 12 months of Scan Buddy. The Masterclass adds two in-person classes.',
                             'AI 与营销课程，加上每月直播课。月付每成功付款 1 个月解锁一个阶段的课程。年付第一天开放全部课程，并包含 12 个月 Scan Buddy。大师班多了两堂线下课。'),
            'brand': {'@id': ORG_ID}, 'url': url,
            'offers': [offer('AI Academy Monthly', A['m'], 'acad_m', Z('Each paid month unlocks the next stage of courses. Monthly live class. Scan Buddy is not included.', '每成功付款 1 个月解锁下一阶段课程。每月直播课。不包含 Scan Buddy。')),
                       offer('AI Academy Yearly', A['y'], 'acad_y', Z('Every course from day one, new courses included, monthly live class and 12 months of Scan Buddy.', '第一天开放全部课程，包含新课程、每月直播课和 12 个月 Scan Buddy。')),
                       offer('Masterclass', M['price'], 'mc', Z(f"{M['classes']} in-person classes of {M['hours']} hours each in one month, plus {M['months']} months of online Academy access, a monthly livestream for Masterclass students during those months and {M['months']} months of Scan Buddy.", f"1 个月内 {M['classes']} 堂线下课，每堂 {M['hours']} 小时，另加 {M['months']} 个月线上学院使用期、这段期间每月一场大师班学员专属直播和 {M['months']} 个月 Scan Buddy。"))]}
