# ---------------------------------------------------------------- Webinar landing page (/webinar)
# One combined free sharing session (分享会) a week on Google Meet, for ad traffic: AI for content and follow-up, then a
# Scan Buddy demo (Google reviews, members, stamp card), then how to go further. Pick a session, leave a name, WhatsApp
# number and email (with consent), then get the Google Meet link, calendar links and the WhatsApp steps.
#
# Ads: two ad angles can point at the same session with a tag, e.g. /webinar?src=sb-ad and /webinar?src=ai-ad (UTM
# utm_source / utm_campaign work too). The tag is saved with the sign-up and shown in the admin list, CSV and Sheet.
# exec'd inside build_site.py after blocks_v2.py (uses Z, esc, head, wa, ARROW, PHONE).
#
# Sign-ups are saved by the Scan Buddy worker (POST {api}/public/webinar/register), which also emails the confirmation
# and the reminders. The schedule, the Google Meet link and the class numbers are edited in the Scan Buddy admin console
# (分享会 / 线下班); the page reads them from {api}/public/funnel.json. When the worker cannot be reached the form still
# works: it falls back to the WhatsApp confirm step, with the times below.
#
# SETTINGS (edit here, then rebuild). weekday / time / minutes / show are only the fallback for when the worker is
# unreachable: the live values come from the admin console.
#   community        your WhatsApp Community invite link. Empty: the button opens a chat with us instead.
#   api              the Scan Buddy worker. On a local preview (localhost) the page talks to http://localhost:8787.
#   booking_url      optional Cal.com / Google appointment link for 1-to-1 consultations.
WEBINAR = dict(
    weekday=5,            # 0 = Sunday ... 6 = Saturday. Every Friday,
    time='20:00',         # 8:00-9:00pm, 24-hour, Malaysia time (UTC+8)
    minutes=60,
    show=3,               # how many upcoming sessions to offer
    community='',
    api='https://scan.topcreationmedia.com',
    booking_url='',
)

WB_TITLE = Z('Free AI Marketing Session: Content, Follow-Up and More Reviews | TCM', '免费 AI 营销分享会：用 AI 做内容、跟进顾客，多拿好评 | TCM')
WB_DESC = Z('A free 60-minute online session for business owners: use AI to make content and follow up customers, then see how one QR code helps you collect Google reviews and members. Live Q&A. Pick a session and save your seat.',
            '写给老板的免费 60 分钟线上分享会：用 AI 做内容、跟进顾客，再看一个 QR 码怎样帮你收集 Google 好评、累积会员。最后有真人问答。选一个场次，立即预留位子。')
WB_LEARN_IMG = {'sparkles': ('/assets/samples/poster-boba.webp', Z('AI-made poster for a bubble tea promotion', 'AI 制作的奶茶促销海报'), 1200, 750),
                'zap': ('/assets/samples/flow-wa.webp', Z('WhatsApp AI auto-reply booking a customer', 'WhatsApp AI 自动回复帮顾客预约'), 1200, 750),
                'star': ('/assets/sb/sb-photo-scan.webp', Z('A customer scanning the Scan Buddy QR code at a shop counter', '顾客在店里柜台扫描 Scan Buddy 二维码'), 1600, 1060)}
WB_AGENDA = [('0–25', Z('AI for content and customer follow-up (live demo)', 'AI 做内容、跟进顾客（现场示范）')),
             ('25–45', Z('Scan Buddy demo: Google reviews, members and the stamp card', 'Scan Buddy 示范：Google 好评、会员和集点卡')),
             ('45–55', Z('How to go further: the in-person AI class and Scan Buddy plans', '想走得更远：线下 AI 实战班和 Scan Buddy 配套')),
             ('55–60', Z('Q&A with our team', '真人问答'))]
WB_TEAM = [('emma', 'Emma', Z('AI & Marketing Director', 'AI 与营销总监')), ('mac', 'Mac', Z('SEO & AI Strategist', 'SEO 与 AI 策略师')),
           ('jess', 'Jess', Z('HR & Media Advertising Manager', '人力资源与媒体广告经理')), ('marcus', 'Marcus', Z('Planning & Operation Consultant', '策划与运营顾问'))]
WB_LEARN = [
    ('sparkles', Z('AI for content: a month of posts in one afternoon', 'AI 做内容：一个下午做完一个月的贴文'), Z('The prompts and tools we use to plan posts, write captions and make images and short videos, shown step by step.', '我们用来规划贴文、写文案、做图片和短视频的 AI 提示词和工具，一步一步示范给你看。')),
    ('zap', Z('AI for follow-up: reply to every customer, even at night', 'AI 跟进顾客：晚上也能回复每一位'), Z('A simple flow that answers common questions on WhatsApp, takes bookings and reminds you who to call back.', '一个简单的流程，在 WhatsApp 回答常见问题、帮你接预约，并提醒你该回电给谁。')),
    ('star', Z('One QR code for more Google reviews', '一个 QR 码，多拿 Google 好评'), Z('Customers scan, tap a few answers, and AI drafts a review in their own words for them to post themselves. The same page lets them join your membership and collect stamps when they visit.', '顾客扫码、点几个答案，AI 用他自己的话写好评价，由他自己发布。同一个页面也能加入你的会员，每次来店集点。')),
]
WB_PAINS = [  # (icon, title before the highlight, highlighted words, title after, description)
    ('clock', '', Z('Thinking of content every day', '每天想内容'), Z('is exhausting', '想到头痛'), Z('You know you should post more, but there is no time between running the business.', '知道要多发内容，可是忙着做生意，根本没时间。')),
    ('chat', Z('Customers ask on WhatsApp, and', '顾客在 WhatsApp 问了，'), Z('no one replies in time', '没人及时回'), '', Z('A late reply is a lost sale. At night and on weekends, leads go cold.', '回慢一点，生意就跑了。晚上和周末的询问，很多都流失了。')),
    ('people', Z('Customers are happy, but', '顾客很满意，'), Z('they never leave a review', '却没有留下评价'), '', Z('They mean to, then forget once they walk out. New customers check Google Maps and pick the shop with more reviews.', '他们本来想写，一走出门就忘了。新顾客上 Google 地图一看，选了评价比较多的那一家。')),
    ('down', Z('Customers come once,', '顾客来过一次，'), Z('then you never see them again', '就再也没回来'), '', Z('No membership, no way to reach them, no reason for them to come back.', '没有会员、联系不到他们，也没有让他们再来的理由。')),
    ('ai', Z('Everyone talks about AI, but', '大家都在讲 AI，'), Z('where do you start?', '可是要从哪里开始？'), '', Z('Too many tools, too many videos, and none of it is about your business.', '工具太多、教学太杂，没有一个是针对你的生意。')),
]
WB_AFTER = [Z('Know which AI tool to use for content and follow-up, and which to skip', '知道做内容、跟进顾客该用哪个 AI 工具，哪些不用浪费时间'),
            Z('A clear way to make a month of posts in one afternoon', '一套一个下午做完一个月贴文的方法'),
            Z('A WhatsApp follow-up flow so no customer is left waiting', '一个让每位顾客都不会等太久的 WhatsApp 跟进流程'),
            Z('A simple 30-day routine for asking every happy customer for a Google review', '一套 30 天的简单做法：请每一位满意的顾客留下 Google 好评'),
            Z('Answers to your own questions, from people who do this every day', '每天在做营销的团队，直接回答你自己的问题')]
WB_WHY = [('8+', Z('years running marketing', '年营销实战经验')), ('500+', Z('clients served', '服务过的客户')), ('3,000+', Z('videos produced', '支制作过的视频')), ('RM0', Z('to join, no card needed', '免费参加，不需要信用卡'))]
WB_PIC = {
    'outsource': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/><path d="M3 3l18 18"/>',
    'money': '<circle cx="12" cy="12" r="8.5"/><path d="M14.8 9.2c-.5-1-1.6-1.5-2.8-1.5-1.6 0-2.8.9-2.8 2.1 0 2.9 5.8 1.4 5.8 4.3 0 1.2-1.3 2.2-3 2.2-1.3 0-2.5-.6-3-1.6M12 6v1.7M12 16.3V18"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'people': '<circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0111 0"/><path d="M16 5.5a3 3 0 010 5.6M17.5 13.5a5 5 0 013 5.5"/>',
    'chat': '<path d="M20 11.5a7.5 7.5 0 01-11.1 6.6L4 19.5l1.4-4.6A7.5 7.5 0 1120 11.5z"/><path d="M9 10.5h6M9 13.5h4"/>',
    'ai': '<rect x="6" y="6" width="12" height="12" rx="3"/><path d="M9.5 14.5l1.5-5 1.5 5M10 13h2M15 9.5v5M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    'down': '<path d="M3 7l6.5 6.5 4-4L21 17"/><path d="M21 11v6h-6"/>',
}
WB_FOR = [Z('Business owners who want more customers without hiring more staff', '想多一些顾客、又不想多请人的老板'),
          Z('Shops and services (food, beauty, retail, wellness) that want more Google reviews and regulars', '想多一些 Google 好评和熟客的店家（餐饮、美容、零售、保健等）'),
          Z('Beginners: no coding or design skills needed', '零基础：不需要会写程序或设计')]
WB_FAQ = [
    (Z('Is the session really free?', '分享会真的免费吗？'), Z('Yes. There is no fee and no card needed. Near the end we take about 10 minutes to explain how to go further, with our in-person AI class and Scan Buddy plans, for those who want it.', '是的，完全免费，也不需要信用卡。快结束时，我们会用大约 10 分钟介绍线下 AI 实战班和 Scan Buddy 配套，给想继续深入的人参考。')),
    (Z('Where does it happen?', '分享会在哪里进行？'), Z('Online, on Google Meet. After you sign up you get the link by email, and we also send it to your WhatsApp before it starts. No app to install on a computer; on a phone, the free Google Meet app.', '线上进行，用 Google Meet。报名后你会收到电邮，开始前我们也会把链接发到你的 WhatsApp。电脑不用安装软件；手机用免费的 Google Meet app 就可以。')),
    (Z('Is it live?', '是现场直播吗？'), Z('Yes, at the set time on Google Meet. We show the tools on screen step by step, and our team answers your questions live at the end.', '是的，在固定时间用 Google Meet 进行。我们在屏幕上一步一步示范工具，最后由团队真人回答你的问题。')),
    (Z('Do I need to have a shop?', '一定要有实体店吗？'), Z('No. The AI part works for any business. The Scan Buddy part is most useful if customers visit you in person, like a restaurant, salon, shop or clinic.', '不用。AI 的部分适合任何生意；Scan Buddy 的部分最适合顾客会上门的生意，例如餐厅、美发美容、零售店或诊所。')),
    (Z('Will I really get more reviews?', '真的会多拿好评吗？'), Z('We cannot promise a number. It depends on how many customers you serve and how often your team asks them. In the session we show the 30-day routine we suggest. Customers always write and post the review themselves, in their own words.', '我们无法保证数量，这取决于你的顾客人数，以及你的团队有没有每次都邀请顾客。分享会里我们会示范建议的 30 天做法。评价一定是顾客自己用自己的话写、自己发布。')),
    (Z('What if I cannot make it?', '如果那天没空怎么办？'), Z('Pick another session, or WhatsApp us and we will move you to the next one.', '选择其他场次，或 WhatsApp 我们，帮你改到下一场。')),
]
WB_IC = {
    'sparkles': '<path d="M12 3l1.8 4.9L19 9.7l-5.2 1.9L12 16.5l-1.8-4.9L5 9.7l5.2-1.8z"/><path d="M19 15l.8 2.2 2.2.8-2.2.8L19 21l-.8-2.2-2.2-.8 2.2-.8z"/>',
    'target': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/>',
    'zap': '<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z"/>',
    'star': '<path d="M12 3.2l2.6 5.5 6 .7-4.4 4.1 1.2 5.9L12 16.5l-5.4 2.9 1.2-5.9-4.4-4.1 6-.7z"/>',
}
for _en, _zh in [
    ('Hi, I signed up for the free AI marketing sharing session.', '你好，我报名了免费 AI 营销分享会。'),
]:
    Z(_en, _zh)


def _wb_ic(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{WB_IC[k]}</svg>'


def webinar_body():
    W = WEBINAR
    L = {k: esc(v) for k, v in dict(
        seat=Z('Save my free seat', '免费预留位子'), name=Z('Your name', '你的名字'), phone=Z('WhatsApp number', 'WhatsApp 号码'),
        email=Z('Email (Gmail works best)', '电邮（建议用 Gmail）'), cc=Z('Country code', '国家区号'),
        pick=Z('Choose a session', '选择场次'), loading=Z('Loading the next sessions…', '正在载入场次…'),
        consent=Z('I agree that Top Creation Media may use my name, WhatsApp number and email to send me the link and reminders for this session, and to tell me about TCM classes.',
                  '我同意 Top Creation Media 使用我的名字、WhatsApp 号码和电邮，向我发送这场分享会的链接和提醒，以及 TCM 的课程资讯。'),
        privacy=Z('Privacy', '隐私政策'),
        note=Z('We keep your details for up to 12 months and never sell them. To remove them sooner, WhatsApp us.', '你的资料最多保留 12 个月，绝不转卖。想提早删除，WhatsApp 我们就可以。'),
        sending=Z('Saving your seat…', '正在预留位子…'),
        done=Z('You are in!', '报名成功！'), next=Z('Three quick steps so you do not miss it:', '三个小步骤，确保你不会错过：'),
        cal=Z('Add to Google Calendar', '加入 Google 日历'), ics=Z('Download .ics', '下载 .ics'), comm=Z('Join the WhatsApp Community', '加入 WhatsApp 社群'), conf=Z('Confirm on WhatsApp', '在 WhatsApp 确认'),
        s1=Z('Save the date', '记下时间'), s2=Z('Get updates in the community', '在社群收到最新消息'), s3=Z('Tell us you are coming', '告诉我们你会来'),
        meet_k=Z('Your Google Meet link', '你的 Google Meet 链接'), meet_a=Z('Open Google Meet', '打开 Google Meet'),
        meet_later=Z('We will WhatsApp you the Google Meet link before the session starts.', '分享会开始前，我们会通过 WhatsApp 把 Google Meet 链接发给你。'),
        meet_mail=Z('We also emailed you the link and a calendar invite. No email? Check your spam folder.', '我们也把链接和日历邀请发到你的电邮了。没收到？请看看垃圾邮件。'),
        fallback=Z('One last step: tap “Confirm on WhatsApp” below so we can save your seat.', '还差一步：请按下面的「在 WhatsApp 确认」，我们才能帮你留位。'),
        starts=Z('Starts in', '距离开始'), d=Z('days', '天'), h=Z('hours', '小时'), m=Z('min', '分'), s=Z('sec', '秒'),
        err_phone=Z('Please enter a valid WhatsApp number (Malaysia or Singapore mobile).', '请输入正确的 WhatsApp 号码（马来西亚或新加坡手机）。'), err_name=Z('Please enter your name.', '请输入你的名字。'),
        err_email=Z('Please enter a valid email address.', '请输入正确的电邮地址。'), err_consent=Z('Please tick the box so we can send you the link.', '请先勾选同意，我们才能把链接发给你。'),
        err_session=Z('That session just closed. Please choose another one.', '这一场刚截止报名，请选择另一场。'),
        evt=Z('Free AI Marketing Sharing Session by Top Creation Media', 'Top Creation Media 免费 AI 营销分享会'),
        evtd=Z('Online sharing session on Google Meet, with live Q&A. We will send the Google Meet link to your WhatsApp before it starts.', '线上分享会（Google Meet），最后有真人问答。开始前会把 Google Meet 链接发到你的 WhatsApp。'),
        msg=Z('Hi, I signed up for the free AI marketing sharing session.', '你好，我报名了免费 AI 营销分享会。'),
        sess=Z('Session', '场次'), nm=Z('Name', '名字'),
        cls_k=Z('Want to go further?', '想学得更深入？'), cls_t=Z('In-person AI class', '线下 AI 实战班'),
        cls_n=Z('Next class: {x}/{min} joined. It starts once {min} have joined.', '下一班已报 {x}/{min}，满 {min} 人开班。'), cls_a=Z('See the Masterclass', '了解大师班'),
        cls_f=Z('Next class: {x} joined, enough to start. Dates are being confirmed; you can still join.', '下一班已报 {x} 人，已达开班人数，正在确认日期，现在仍可报名。'),
    ).items()}
    learn = ''.join(f'<div class="wb-card" data-rv><div class="wb-card-img"><img src="{WB_LEARN_IMG[k][0]}" alt="{esc(WB_LEARN_IMG[k][1])}" width="{WB_LEARN_IMG[k][2]}" height="{WB_LEARN_IMG[k][3]}" loading="lazy"></div><div class="wb-card-body"><i>{_wb_ic(k)}</i><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for k, t, d in WB_LEARN)
    def _pt(a, hl, b):
        return ((esc(a) + ' ') if a else '') + f'<mark>{esc(hl)}</mark>' + ((' ' + esc(b)) if b else '')
    pains = ''.join(f'<div class="wb-pain" data-rv><i><svg viewBox="0 0 24 24" aria-hidden="true">{WB_PIC[k]}</svg></i><div><h3>{_pt(a, hl, b)}</h3><p>{esc(d)}</p></div></div>' for k, a, hl, b, d in WB_PAINS)
    after = ''.join(f'<li>{esc(t)}</li>' for t in WB_AFTER)
    why = ''.join(f'<li data-rv><b>{n}</b><span>{esc(t)}</span></li>' for n, t in WB_WHY)
    agenda = ''.join(f'<li data-rv><b>{a}<small>{esc(Z("min", "分钟"))}</small></b><span>{esc(t)}</span></li>' for a, t in WB_AGENDA)
    team = ''.join(f'<figure class="wb-tr" data-rv><img src="/assets/video/team-{k}-cover.jpg" alt="{esc(n)}, {esc(r)}" width="1280" height="720" loading="lazy"><figcaption><b>{n}</b><span>{esc(r)}</span></figcaption></figure>' for k, n, r in WB_TEAM)
    community = W['community'] or wa(Z('Hi, please add me to the TCM WhatsApp Community.', '你好，请把我加入 TCM 的 WhatsApp 社群。'))
    data = (f'data-weekday="{W["weekday"]}" data-time="{W["time"]}" data-minutes="{W["minutes"]}" data-show="{W["show"]}" '
            f'data-api="{esc(W["api"])}" data-phone="{PHONE}" data-community="{esc(community)}"')
    labels = ' '.join(f'data-l-{k}="{v}"' for k, v in L.items())
    form = f'''<form class="wb-form" id="seat" {data} {labels} novalidate>
            <div class="wb-form-head"><b>{L['seat']}</b><span>{esc(Z('Free · Google Meet · Live Q&A', '免费 · Google Meet · 真人问答'))}</span></div>
            <fieldset class="wb-sessions"><legend>{L['pick']}</legend><div class="wb-slots" role="radiogroup"><p class="wb-loading">{L['loading']}</p></div></fieldset>
            <label class="wb-field"><span>{L['name']}</span><input name="name" autocomplete="name" maxlength="80" required></label>
            <label class="wb-field"><span>{L['phone']}</span><div class="wb-tel"><select name="cc" aria-label="{L['cc']}" autocomplete="tel-country-code"><option value="60">MY +60</option><option value="65">SG +65</option></select><input name="phone" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="12 345 6789" maxlength="20" required></div></label>
            <label class="wb-field"><span>{L['email']}</span><input name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" placeholder="you@gmail.com" maxlength="254" required></label>
            <div class="wb-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
            <label class="wb-consent"><input type="checkbox" name="consent" value="1" required><span>{L['consent']} <a href="/privacy" target="_blank" rel="noopener">{L['privacy']}</a></span></label>
            <p class="wb-err" role="alert" hidden></p>
            <button class="btn btn-primary btn-lg wb-submit" type="submit">{L['seat']} {ARROW}</button>
            <p class="wb-note">{L['note']}</p>
          </form>
          <div class="wb-done" id="wb-done" hidden tabindex="-1">
            <div class="wb-tick" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
            <h2>{L['done']}</h2><p class="wb-when"></p>
            <div class="wb-count" aria-live="polite"></div>
            <div class="wb-meet">
              <p class="wb-meet-k">{L['meet_k']}</p>
              <a class="btn btn-primary wb-meet-a" href="#" target="_blank" rel="noopener" hidden>{L['meet_a']} {ARROW}</a>
              <p class="wb-meet-later">{L['meet_later']}</p>
              <p class="wb-meet-mail" hidden>{L['meet_mail']}</p>
            </div>
            <p class="wb-fallback" role="status" hidden>{L['fallback']}</p>
            <p class="wb-next">{L['next']}</p>
            <ol class="wb-steps">
              <li><b>1</b><div><strong>{L['s1']}</strong><span class="wb-step-btns"><a class="btn btn-ghost btn-sm wb-cal" href="#" target="_blank" rel="noopener">{L['cal']}</a><a class="btn btn-ghost btn-sm wb-ics" href="#" hidden>{L['ics']}</a></span></div></li>
              <li><b>2</b><div><strong>{L['s2']}</strong><a class="btn btn-ghost btn-sm wb-comm" href="{esc(community)}" target="_blank" rel="noopener">{L['comm']}</a></div></li>
              <li><b>3</b><div><strong>{L['s3']}</strong><a class="btn btn-ghost btn-sm wb-conf" href="#" target="_blank" rel="noopener">{L['conf']}</a></div></li>
            </ol>
          </div>
          <a class="wb-class" href="/ai-classes#ways" data-cohort="my" data-l-cohort="{L['cls_n']}" data-l-cohort-full="{L['cls_f']}" hidden>
            <span class="wb-class-k">{L['cls_k']}</span><b>{L['cls_t']}</b><span class="wb-class-n" data-cohort-out></span><span class="wb-class-a">{L['cls_a']} {ARROW}</span>
          </a>'''
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in WB_FAQ)
    return f'''    <section class="wb-hero">
      <div class="wb-hero-bg" aria-hidden="true"></div>
      <div class="wb-grid">
        <div class="wb-copy">
          <div class="crumbs rise"><a href="/">Home</a> / {esc(Z('Free sharing session', '免费分享会'))}</div>
          <div class="eyebrow rise">{esc(Z('Free online session · Every week · Google Meet · Live Q&A', '免费线上分享会 · 每周一场 · Google Meet · 真人问答'))}</div>
          <h1 class="h1 rise wb-h1" style="animation-delay:.05s">{esc(Z('Use AI to make content and follow up customers.', '用 AI 做内容、跟进顾客，'))} <span class="accent">{esc(Z('Then get more reviews with one QR code.', '再用一个 QR 码多拿好评。'))}</span></h1>
          <p class="lede rise" style="animation-delay:.15s">{esc(Z('One free hour. First, a live demo of how business owners use AI to make posts and reply to customers on WhatsApp. Then see how Scan Buddy turns happy customers into Google reviews and members, with one QR code at the counter, and the 30-day routine we suggest. Bring your questions.', '免费一个小时。先现场示范老板们怎样用 AI 做贴文、在 WhatsApp 回复顾客；再看 Scan Buddy 怎样用柜台上的一个 QR 码，让满意的顾客留下 Google 好评、加入会员，以及我们建议的 30 天做法。有问题现场问。'))}</p>
          <ul class="wb-facts rise" style="animation-delay:.25s">
            <li><b>60</b><span>{esc(Z('minutes', '分钟'))}</span></li><li><b>RM0</b><span>{esc(Z('free to join', '免费参加'))}</span></li><li><b>Q&amp;A</b><span>{esc(Z('with our team', '导师真人答疑'))}</span></li>
          </ul>
        </div>
        <div class="wb-panel rise" style="animation-delay:.2s">{form}</div>
      </div>
    </section>

    <section class="tile tile-dark wb-pains-sec">
      <div class="wrap">
        {head(esc(Z('Does this sound like', '这是不是')) + ' <span class="accent">' + esc(Z('your business?', '你的生意？')) + '</span>', esc(Z('Sound familiar?', '你也遇到吗？')), esc(Z('Most business owners we meet tell us the same five things.', '我们见过的老板，几乎都在为这五件事烦恼。')))}
        <div class="wb-pains">{pains}</div>
        <div class="wb-turn" data-rv>
          <div class="wb-turn-copy"><div class="eyebrow">{esc(Z('After one hour', '一个小时之后'))}</div><h2 class="h2">{esc(Z('You leave with a plan,', '你带走的是一套方法，'))} <span class="accent">{esc(Z('not just ideas.', '不只是灵感。'))}</span></h2>
            <a class="btn btn-primary btn-lg" href="#seat">{L['seat']} {ARROW}</a></div>
          <ul class="wb-after">{after}</ul>
        </div>
      </div>
    </section>


    <section class="tile tile-raise">
      <div class="wrap">
        {head(esc(Z('What you will learn', '你会学到什么')), esc(Z('In one hour', '一个小时')))}
        <div class="wb-cards">{learn}</div>
        <ol class="wb-agenda">{agenda}</ol>
      </div>
    </section>

    <section class="tile tile-dark">
      <div class="wrap">
        {head(esc(Z('Meet the team', '认识我们的团队')), esc(Z('Live Q&A', '真人问答')), esc(Z('The team that runs marketing for 500+ clients and built Scan Buddy answers your questions at the end.', '为 500 多个客户操盘营销、打造 Scan Buddy 的团队，最后亲自回答你的问题。')))}
        <div class="wb-team">{team}</div>
      </div>
    </section>

    <section class="tile tile-dark">
      <div class="wrap wb-split">
        <figure class="banner" data-rv><img src="/assets/img/mem-class.webp" alt="{esc(Z('A TCM trainer teaching a class of business owners how to use AI', 'TCM 导师正在教一班老板使用 AI'))}" width="1500" height="842" loading="lazy"></figure>
        <div data-rv>
          <div class="eyebrow">{esc(Z('Who it is for', '适合谁'))}</div>
          <h2 class="h2" style="margin-top:12px">{esc(Z('Made for busy owners.', '为忙碌的老板而设。'))}</h2>
          {ticks(WB_FOR)}
          <a class="btn btn-primary" href="#seat" style="margin-top:28px">{L['seat']} {ARROW}</a>
        </div>
      </div>
    </section>

    <section class="tile tile-raise">
      <div style="max-width:900px;margin:0 auto">
        {head(esc(Z('Questions, answered.', '常见问题')), 'FAQ')}
        <div class="faq" data-rv>{faq}</div>
      </div>
    </section>

    <section class="cta wb-cta">
      <h2 class="h2" data-rv>{esc(Z('One hour can change how you market.', '一个小时，改变你做营销的方式。'))}</h2>
      <p class="lede" data-rv>{esc(Z('Free, online on Google Meet, with live Q&A. Seats for each session are limited.', '免费、线上（Google Meet）、有真人问答。每一场名额有限。'))}</p>
      <div class="btn-row" data-rv><a class="btn btn-primary btn-lg" href="#seat">{L['seat']} {ARROW}</a></div>
    </section>
'''


def webinar_ld():
    # Session dates are computed in the browser, so no Event markup (Google requires a fixed startDate).
    return {'@context': 'https://schema.org', '@graph': [faq_ld(WB_FAQ)]}
