# Terms & payment policy page (/terms). exec'd inside build_site.py, so Z(), esc(), wa() and the price
# dicts (ACAD, MC, SB, and the Singapore region SG) are available. Each Z(en, zh) registers its Chinese for the /zh build.
TERMS_UPDATED = Z('Last updated: 31 December 2026', '最后更新：2026 年 12 月 31 日')
TERMS_TITLE = 'Terms & Payment Policy | Top Creation Media'
TERMS_DESC = Z('Terms for the TCM AI Academy, the Masterclass, Scan Buddy and marketing services: prices, subscriptions, cancelling '
               'and learning promise.',
               'TCM AI 学院、大师班、Scan Buddy 与营销服务的条款：价格、订阅、如何取消，以及大师班的学会保证。')


def _terms_acad(rg):
    """The AI Academy plans as terms, in this edition's currency: online (Monthly, Yearly) and offline (Masterclass,
    two-person pass), with the systems each one includes."""
    A, M, c, sby = rg.acad, rg.mc, rg.cur, rg.cur + rg.sb['yf']
    n = A['stages']
    if A.get('renew'):   # one yearly plan in each edition; people who bought an earlier plan keep it
        where, where_zh = ('Singapore', '新加坡') if rg is SG else ('Malaysia', '马来西亚')
        return [
            Z(f"AI Academy Yearly is the only AI Academy plan we sell in Singapore: {c}{A['ytotal']} a year. It is paid once a year and renews automatically at {c}{A['renew']} until you cancel. One plan is for one person.",
              f"AI 学院年付是我们在新加坡销售的唯一 AI 学院配套：每年 {c}{A['ytotal']}。每年付一次，以 {c}{A['renew']} 自动续订，直到你取消为止。一个配套供一人使用。") if rg is SG else
            Z(f"AI Academy Yearly is the only AI Academy plan we sell in Malaysia: {c}{A['ytotal']} for the first year, then {c}{A['renew']} for each year after that, for the first {A['first']} members. From member {A['first'] + 1}, the first year is {c}{A['later']}. It is paid once a year and renews automatically at {c}{A['renew']} until you cancel. One plan is for one person.",
              f"AI 学院年付是我们在马来西亚销售的唯一 AI 学院配套：第一年 {c}{A['ytotal']}，之后每年 {c}{A['renew']}，适用于首 {A['first']} 位会员。第 {A['first'] + 1} 位起，第一年 {c}{A['later']}。每年付一次，以 {c}{A['renew']} 自动续订，直到你取消为止。一个配套供一人使用。"),
            Z(f'It includes, for as long as your yearly plan is active: every online course from the first day, new courses released during your year, Scan Buddy, the marketing guide with ready-made prompts and templates, AI system and guide updates, a monthly livestream, and {"a hands-on class in Singapore once every 2 months" if rg is SG else "a monthly hands-on class in Kuala Lumpur"}.',
              f'年付有效期间包含：第一天就开放的全部线上课程、期间推出的新课程、Scan Buddy、Marketing Guide（含现成指令和模板）、AI 系统和指南的更新、每月一场线上直播，以及{A["cls"][1]}。'),
            Z('Chat Buddy and Client Buddy are not open yet. They, and other AI tools we launch for AI Academy members, are included at no extra charge once they open. We do not promise a date.',
              'Chat Buddy 和 Client Buddy 还没有开放。它们和我们之后为 AI 学院会员推出的其他 AI 工具，开放后都包含在内，不另外收费。我们不承诺开放日期。'),
            Z('Hands-on classes: we announce the date and venue in advance, and you book your seat on WhatsApp before you come. Each class has up to 20 seats. If a class is full or you cannot come, you can book a later one. If we must move or cancel a class, we give you a new date.',
              '线下实操：我们会提前公布日期和地点，来之前请先在 WhatsApp 订位，每班最多 20 位。如果满座或你那次没空，可以订之后的班。如需改期或取消，我们会提供新的日期。'),
            Z('Subscriptions to AI tools (such as Claude) and advertising spend are not included. You pay those providers directly.',
              'AI 工具（例如 Claude）的订阅费和广告费不包含在内，由你直接付给这些平台。'),
            Z('Access depends on an active subscription. When it stops (cancelled, not renewed or unpaid), the systems stop, every course is locked and new content cannot be opened.',
              '使用权取决于有效订阅。订阅停止（取消、没有续订或扣款失败）后，系统随之停用，全部课程锁上，也无法观看新内容。'),
            Z(f"AI Academy Monthly ({c}{A['m']} a month), the Masterclass{" and" if rg is SG else ","} the two-person pass{"" if rg is SG else " and the single Kuala Lumpur class"} are no longer sold in {where}. If you already have one of them, or joined AI Academy Yearly before this change, you keep the price, contents and refund terms you joined under.",
              f"AI 学院月付（每月 {c}{A['m']}）、{"大师班和二人同行" if rg is SG else "大师班、二人同行和单买的吉隆坡线下课"}已在{where_zh}停止销售。如果你已经报名其中一项，或在这次调整之前加入 AI 学院年付，会保留你报名时的价格、内容和退款条款。"),
        ]
    online = [
        Z(f"Online, AI Academy Monthly: {c}{A['m']} a month. It includes every system (Scan Buddy, Chat Buddy, Client Buddy) from the first month, the monthly live class and free previews of the stages not yet unlocked. Courses are unlocked in stages. Each successfully paid month unlocks the next stage: one stage a month for months 1 to {n}. From month {n + 1}, every course is open.",
          f"线上・AI 学院月付：每月 {c}{A['m']}。从第一个月起包含全部系统（Scan Buddy、Chat Buddy、Client Buddy）、每月直播课，未解锁的阶段可以免费试看。课程分阶段解锁，每成功付款 1 个月解锁下一阶段：第 1 至第 {n} 个月，每月解锁一个阶段；第 {n + 1} 个月起，全部课程开放。"),
        Z('A month counts once its payment has succeeded. If a monthly payment fails or the subscription is cancelled, no further stage is unlocked.',
          '付款成功后，该月份才计算。如果月付扣款失败或订阅已取消，就不会再解锁新的阶段。'),
        Z(f"Online, AI Academy Yearly: {c}{A['ytotal']} a year. Every course is unlocked from the first day, including new courses released during your year. It includes the monthly live class and every system (Scan Buddy, Chat Buddy, Client Buddy) from the first day, for the same 12 months as your yearly plan (Scan Buddy alone is {sby} a year).",
          f"线上・AI 学院年付：每年 {c}{A['ytotal']}。第一天就解锁全部课程，包括你订阅期间推出的新课程。从第一天起包含每月直播课和全部系统（Scan Buddy、Chat Buddy、Client Buddy），使用期与你的年付配套相同，共 12 个月（Scan Buddy 单独订阅是每年 {sby}）。"),
    ]
    return [
        Z("The systems: Scan Buddy, Chat Buddy and Client Buddy. Scan Buddy is live; Chat Buddy and Client Buddy are in early access and may change as we build them.",
          '系统：Scan Buddy、Chat Buddy 和 Client Buddy。Scan Buddy 已上线；Chat Buddy 和 Client Buddy 为优先体验，会在开发过程中调整。'),
        *online,
        Z('Online access depends on an active subscription. When a Monthly or Yearly subscription stops (cancelled, not renewed or unpaid), the systems stop, every course is locked and new content cannot be opened.',
          '线上使用权取决于有效订阅。月付或年付订阅停止（取消、没有续订或扣款失败）后，系统随之停用，全部课程锁上，也无法观看新内容。'),
        Z(f"Offline, Masterclass: {c}{M['price']}, one payment. It covers one month with {M['classes']} in-person classes of {M['hours']} hours each, {M['months']} months of online AI Academy access (every recording, live class and update during those months), a dedicated monthly livestream for Masterclass students during those {M['months']} months, and {M['months']} months of every system (Scan Buddy, Chat Buddy, Client Buddy). The {M['months']} months start from your first class. You pay to hold your seat. A class starts once it has 20 students; we then confirm the dates and venue with your class on WhatsApp.",
          f"线下・大师班：{c}{M['price']}，一次付清。包含 1 个月内 {M['classes']} 堂线下课（每堂 {M['hours']} 小时）、{M['months']} 个月线上 AI 学院使用期（期间所有录影、直播和更新）、这 {M['months']} 个月内每月一场大师班学员专属直播，以及 {M['months']} 个月全部系统（Scan Buddy、Chat Buddy、Client Buddy）。{M['months']} 个月从第一堂课起算。付款即可留位。满 20 人开班，届时我们会通过 WhatsApp 和你这一班确认上课日期与地点。"),
        Z(f"For Masterclass students, the online AI Academy access and the systems end after the {M['months']} months; it is not lifetime access. Students can then continue with an AI Academy subscription at the prices above.",
          f"大师班学员的线上 AI 学院使用权和系统在 {M['months']} 个月后结束，不是终身使用。之后学员可以订阅 AI 学院（价格如上）继续使用。"),
        Z(f"Students who paid for the Masterclass before this change keep the 6 months they were given.",
          "在这次调整之前已付款的大师班学员，保留原有的 6 个月。"),
        Z(f"Offline, two-person pass: {c}{M['duo']} for two seats in one payment (two single seats are {c}{M['duo_full']}). Each person gets their own seat and everything the Masterclass includes, with their own {M['months']} months of the AI Academy and the systems; the second person's {M['months']} months start when they open their access. The buyer gives us the second person's name, WhatsApp number and email within 30 days of paying, with that person's agreement. Both seats are in the same class. A refund covers the whole pass.",
          f"线下・二人同行：两个名额一次付款 {c}{M['duo']}（两个单人名额原价 {c}{M['duo_full']}）。每人有自己的名额和大师班的全部内容，以及各自的 {M['months']} 个月 AI 学院和系统；第二位学员的 {M['months']} 个月从他开通那天起算。购买者须在付款后 30 天内，在对方同意下，提供第二位学员的名字、WhatsApp 号码和电邮。两个名额在同一班。退款以整个二人同行为单位。"),
    ]


TERMS = [
    ('who', Z('Who we are', '关于我们'), [
        Z('Top Creation Media ("TCM", "we") is a business registered in Malaysia with the Companies Commission of Malaysia (SSM), registration number 202303107067 (JM0983372-V).',
          'Top Creation Media（“TCM”、“我们”）是在马来西亚公司委员会（SSM）注册的企业，注册号码 202303107067（JM0983372-V）。'),
        Z('By paying for any TCM product you agree to these terms. Questions? WhatsApp us at +60 12-781 6121.',
          '付款购买任何 TCM 产品，即表示你同意本条款。有疑问请 WhatsApp：+60 12-781 6121。'),
    ]),
    ('prices', Z('Products and prices', '产品与价格'), _terms_acad(MY) + [
        Z('The Scan Buddy access that comes with the AI Academy and the Masterclass is the Scan Buddy subscription itself. The bonuses of the Scan Buddy 6-month and yearly plans (table QR stands, shop video shoot and promotion) belong to shops that buy those Scan Buddy plans.',
          'AI 学院和大师班所包含的 Scan Buddy，是 Scan Buddy 订阅本身。Scan Buddy 半年和年付配套的福利（桌面二维码立牌、店铺视频拍摄与推广）只属于购买这些 Scan Buddy 配套的商家。'),
        Z(f'Scan Buddy: RM{SB["m"]} a month, RM{SB["hf"]} every 6 months, or RM{SB["yf"]} a year.', f'Scan Buddy：每月 RM{SB["m"]}，每 6 个月 RM{SB["hf"]}，或每年 RM{SB["yf"]}。'),
        Z('Scan Buddy price changes: existing subscribers keep the price they subscribed at for as long as their subscription stays active. New subscribers pay the current price. If a subscription is cancelled and later restarted, the current price at the time of re-subscribing applies.',
          'Scan Buddy 价格调整：现有订阅者只要订阅不中断，就一直保持订阅时的价格。新订阅者按当时的价格付款。如果取消订阅后再重新订阅，以重新订阅时的价格为准。'),
        Z('Marketing services (social media, ads, video and others) follow the quotation or invoice we send you.',
          '营销服务（社交媒体、广告、视频等）以我们发出的报价单或发票为准。'),
        Z('The prices above are in Malaysian Ringgit (MYR). Customers in Singapore pay the Singapore prices below, in Singapore dollars.', '以上价格以马币（MYR）计算。新加坡的客户按以下新加坡价格，以新加坡元付款。'),
    ]),
    ('singapore', Z('Singapore pricing (paid in SGD)', '新加坡价格（以新币付款）'), [
        Z(f'These prices are for customers in Singapore, are shown on our Singapore pages (topcreationmedia.com/sg) and are paid in Singapore dollars (SGD).',
          f'以下价格适用于新加坡的客户，显示在我们的新加坡版页面（topcreationmedia.com/sg），并以新加坡元（SGD）付款。')] + _terms_acad(SG) + [
        Z(f'Scan Buddy: S${SG.sb["m"]} a month, S${SG.sb["hf"]} every 6 months, or S${SG.sb["yf"]} a year.', f'Scan Buddy：每月 S${SG.sb["m"]}，每 6 个月 S${SG.sb["hf"]}，或每年 S${SG.sb["yf"]}。'),
        Z('Everything else in these terms applies in the same way to customers in Singapore.', '本条款的其他内容，同样适用于新加坡的客户。'),
    ]),
    ('payment', Z('Payment and access', '付款与开通'), [
        Z('Online payments are processed securely by Stripe. We never see or store your full card number.',
          '线上付款由 Stripe 安全处理，我们不会看到或保存你的完整卡号。'),
        Z('After you pay, we send your Academy login, normally within one working day. Scan Buddy buyers see their invite code on screen right after payment; AI Academy and Masterclass members receive their access to the systems with their login.',
          '付款后，我们一般会在一个工作日内发出你的学院登入资料。购买 Scan Buddy 的商家付款后马上在画面上看到邀请码；AI 学院和大师班学员会连同登入资料一起收到系统的使用资料。'),
        Z('AI Academy Monthly, AI Academy Yearly and Scan Buddy are subscriptions. They renew automatically at the end of each month or year, and charge the same payment method, until you cancel. The Masterclass is a single payment and does not renew by itself.',
          'AI 学院月付、AI 学院年付和 Scan Buddy 属于订阅，每月或每年到期时会自动续订，并从同一个付款方式扣款，直到你取消为止。大师班是一次付清，不会自动续订。'),
        Z('Earlier plans (TCM Membership, TCM Course + Live and the Live Class) are no longer sold. If you already have one, it continues on the terms you joined under until it ends or you cancel it.',
          '之前的配套（TCM 会员、TCM 课程＋直播、线下实战班）已停止销售。如果你已经拥有其中一项，会按你当时加入的条款继续，直到期满或你取消为止。'),
    ]),
    ('cancel', Z('Cancel anytime', '随时取消'), [
        Z('You can cancel a subscription at any time. WhatsApp us, or log in to the customer portal (button below) with the email you paid with.',
          '你可以随时取消订阅：WhatsApp 我们，或用付款时的电邮登入客户管理页面（下方按钮）。'),
        Z('Cancelling stops all future charges. You keep access until the end of the month or year you have already paid for.',
          '取消后不会再扣任何款项，已付款的月份或年份结束前，你仍然可以继续使用。'),
        Z('There is no lock-in and no cancellation fee.', '没有绑约，也没有取消费用。'),
    ]),
    ('refunds', Z('Payment policy', '付款说明'), [
        Z('Once your invite code has been sent or your first class has started, payments are final, including any unused time in a month or year.',
          '邀请码发出或第一堂课开始后，付款即为最终，包括当月或当年尚未使用的时间。'),
        Z('In-person classes (the Masterclass, in Malaysia and in Singapore): the 90-day full refund under “Class schedule” below also applies.',
          '线下课（马来西亚和新加坡的大师班）：下面「上课安排」中的 90 天全额退款同样适用。'),
        Z('If we charged you twice or charged the wrong amount by mistake, we will refund the extra amount in full.',
          '如果因我们的错误重复扣款或扣错金额，我们会全额退还多扣的部分。'),
        Z('Nothing in these terms takes away any right you have under Malaysian consumer law.',
          '本条款不影响你在马来西亚消费者法律下享有的任何权利。'),
    ]),
    ('promise', Z('Masterclass learning promise', '大师班学会保证'), [
        Z('This learning promise applies to the Masterclass, in Malaysia and in Singapore. It is not part of AI Academy Monthly or AI Academy Yearly.', '本学会保证适用于马来西亚和新加坡的大师班，不属于 AI 学院月付或年付的内容。'),
        Z('We want you to be able to do the work yourself. If you attend both in-person classes, complete every practice task on time, and still cannot do what the classes teach, we keep teaching you at no extra cost.',
          '我们要你真正学会、自己做得出来。如果你两堂线下课都出席、按时完成所有练习，仍然学不会课程教的内容，我们会继续免费教你。'),
        Z('Ask within 14 days after your last in-person class. We will arrange, at our choice, a free retake of the next Masterclass intake, or dedicated one-to-one coaching with a trainer on the parts you are stuck on, until you can do them.',
          '请在最后一堂线下课后 14 天内提出。我们会安排（由我们决定方式）免费重上下一期大师班，或由导师针对你卡住的部分进行专属一对一辅导，直到你学会为止。'),
        Z('The promise is given as extra classes or coaching. Attendance and practice tasks are checked against our class records.',
          '此保证以额外上课或辅导的方式提供。出席与练习记录以我们的上课记录为准。'),
    ]),
    ('classes', Z('Class schedule', '上课安排'), [
        Z('In-person classes (the Masterclass, in Malaysia and in Singapore) are paid first: your payment holds your seat, and a class opens once it has 20 paid students. We then confirm the dates and venue with your class.',
          '线下课（马来西亚和新加坡的大师班）是先付款：付款即为你保留位子，一班满 20 位已付款学员就开班，届时我们和你这一班确认上课日期与地点。'),
        Z(CLASS_POLICY_EN, CLASS_POLICY_ZH),
        Z('We set the class dates and venue and tell you in advance. If we must move a class, we give you a new date.',
          '上课日期和地点由我们安排并提前通知。如需改期，我们会提供新的日期。'),
        Z('If you miss a class, you can catch up with the replay or a later class when seats are available. Missed classes are not refunded.',
          '如果你缺席，可以看回放，或在有空位时补上之后的课。缺席的课不予退款。'),
    ]),
    ('use', Z('Your account and our content', '账户与内容使用'), [
        Z('Your access is for you only. Do not share your login, and do not record, copy, resell or publish our lessons, templates or materials.',
          '你的使用权仅限本人。请勿共用账户，也不可录制、复制、转售或公开我们的课程、模板与资料。'),
        Z('If an account is shared or our content is misused, we may suspend or close it without a refund.',
          '如发现共用账户或滥用内容，我们可以暂停或关闭该账户，且不予退款。'),
        Z('AI tools are provided as they are and may change as we improve them. Features marked "coming soon" are not part of what you pay for until they launch.',
          'AI 工具按现有状态提供，并会随改进而调整。标示“即将推出”的功能，在正式推出前不属于付费内容。'),
    ]),
    ('results', Z('Results', '成效说明'), [
        Z('We teach proven methods and work hard on every campaign, but we cannot promise a specific number of sales, leads or followers. Results depend on your product, market, budget and effort.',
          '我们教的是实战验证过的方法，也会全力做好每个项目，但无法保证特定的销售额、询问量或粉丝数。成效取决于你的产品、市场、预算与投入。'),
    ]),
    ('disputes', Z('Problems and disputes', '问题与争议'), [
        Z('If something is not right, WhatsApp us first and we will work it out with you.', '如有任何问题，请先 WhatsApp 我们，我们会和你一起解决。'),
        Z('We may update these terms. The version on this page applies to new payments. These terms are governed by the laws of Malaysia.',
          '我们可能会更新本条款，新付款以本页当时的版本为准。本条款受马来西亚法律管辖。'),
    ]),
]


# The Singapore terms (/sg/terms): the same terms with the Singapore prices only (S$), so a visitor in Singapore
# never sees the ringgit prices. The Malaysian /terms keeps both price lists.
TERMS_SG = [s for s in TERMS if s[0] not in ('prices', 'singapore')]
TERMS_SG.insert(1, ('prices', Z('Products and prices', '产品与价格'), [
    Z('These prices are for customers in Singapore and are paid in Singapore dollars (SGD).',
      '以下价格适用于新加坡的客户，并以新加坡元（SGD）付款。')] + _terms_acad(SG) + [
    Z('The Scan Buddy access that comes with the AI Academy and the Masterclass is the Scan Buddy subscription itself. The bonuses of the Scan Buddy 6-month and yearly plans (table QR stands, shop video shoot and promotion) belong to shops that buy those Scan Buddy plans.',
      'AI 学院和大师班所包含的 Scan Buddy，是 Scan Buddy 订阅本身。Scan Buddy 半年和年付配套的福利（桌面二维码立牌、店铺视频拍摄与推广）只属于购买这些 Scan Buddy 配套的商家。'),
    Z(f'Scan Buddy: S${SG.sb["m"]} a month, S${SG.sb["hf"]} every 6 months, or S${SG.sb["yf"]} a year.', f'Scan Buddy：每月 S${SG.sb["m"]}，每 6 个月 S${SG.sb["hf"]}，或每年 S${SG.sb["yf"]}。'),
    Z('Scan Buddy price changes: existing subscribers keep the price they subscribed at for as long as their subscription stays active. New subscribers pay the current price. If a subscription is cancelled and later restarted, the current price at the time of re-subscribing applies.',
      'Scan Buddy 价格调整：现有订阅者只要订阅不中断，就一直保持订阅时的价格。新订阅者按当时的价格付款。如果取消订阅后再重新订阅，以重新订阅时的价格为准。'),
    Z('Marketing services (social media, ads, video and others) follow the quotation or invoice we send you.',
      '营销服务（社交媒体、广告、视频等）以我们发出的报价单或发票为准。'),
]))


def terms_body(sections=None, home='/'):
    sections = TERMS if sections is None else sections
    toc = ''.join(f'<li><a href="#{k}">{esc(t)}</a></li>' for k, t, _ in sections)
    secs = []
    for i, (k, t, paras) in enumerate(sections, 1):
        ps = ''.join(f'<li>{esc(p)}</li>' for p in paras)
        secs.append(f'<section class="terms-sec" id="{k}"><h2><span>{i:02d}</span>{esc(t)}</h2><ul>{ps}</ul></section>')
    return f'''    <section class="hero terms-hero">
      <div class="wrap">
        <div class="crumbs rise"><a href="{home}">{esc(Z('Home', '首页'))}</a> / {esc(Z('Terms', '条款'))}</div>
        <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z('Terms &', '条款与'))} <span class="accent">{esc(Z('payment policy', '付款政策'))}</span></h1>
        <p class="lede rise" style="animation-delay:.15s">{esc(Z('What you pay, how to cancel anytime, and our Masterclass learning promise.', '你付什么、怎么随时取消，以及大师班的学会保证。'))}</p>
        <div class="terms-key rise" style="animation-delay:.25s">
          <div><b>{esc(Z('Cancel anytime', '随时取消'))}</b><span>{esc(Z('No lock-in, no fee', '没有绑约，没有取消费'))}</span></div>
          <div><b>{esc(Z('Secure payment', '安全付款'))}</b><span>{esc(Z('Processed by Stripe', '由 Stripe 处理'))}</span></div>
          <div><b>{esc(Z('Learn it, guaranteed', '保证学会'))}</b><span>{esc(Z('Masterclass: free retake or 1-to-1', '大师班：免费重上或一对一'))}</span></div>
        </div>
      </div>
    </section>

    <section class="tile terms">
      <div class="wrap terms-wrap">
        <nav class="terms-toc" aria-label="{esc(Z('On this page', '本页内容'))}"><b>{esc(Z('On this page', '本页内容'))}</b><ol>{toc}</ol></nav>
        <div class="terms-main">
          <p class="terms-date">{esc(TERMS_UPDATED)}</p>
          {''.join(secs)}
          <div class="terms-cta"><span>{esc(Z('Still have a question?', '还有疑问？'))}</span><a class="btn btn-ghost btn-sm" href="{PORTAL}" target="_blank" rel="noopener">{esc(Z('Manage my subscription', '管理我的订阅'))}</a><a class="btn btn-primary btn-sm" href="{wa('Hi, I have a question about your terms.')}" target="_blank" rel="noopener">{esc(Z('WhatsApp us', 'WhatsApp 我们'))}</a></div>
        </div>
      </div>
    </section>
'''
