# Terms & payment policy page (/terms). exec'd inside build_site.py, so Z(), esc(), wa() and the price
# dicts (AC, SB, and the Singapore region SG) are available. The Masterclass Extension is offered privately and is
# never named here (see AC in tools/blocks_v2.py). Each Z(en, zh) registers its Chinese for the /zh build.
TERMS_UPDATED = Z('Last updated: 12 December 2026', '最后更新：2026 年 12 月 12 日')
TERMS_TITLE = 'Terms & Payment Policy | Top Creation Media'
TERMS_DESC = Z('Terms for the TCM Academy plans (Monthly, Annual, Masterclass), Scan Buddy and marketing services: prices, '
               'subscriptions, how to cancel anytime, and the Masterclass learning promise.',
               'TCM 学院配套（月付、年付、大师班）、Scan Buddy 与营销服务的条款：价格、订阅、如何随时取消，以及大师班的学会保证。')

TERMS = [
    ('who', Z('Who we are', '关于我们'), [
        Z('Top Creation Media ("TCM", "we") is a business registered in Malaysia with the Companies Commission of Malaysia (SSM), registration number 202303107067 (JM0983372-V).',
          'Top Creation Media（“TCM”、“我们”）是在马来西亚公司委员会（SSM）注册的企业，注册号码 202303107067（JM0983372-V）。'),
        Z('By paying for any TCM product you agree to these terms. Questions? WhatsApp us at +60 12-781 6121.',
          '付款购买任何 TCM 产品，即表示你同意本条款。有疑问请 WhatsApp：+60 12-781 6121。'),
    ]),
    ('prices', Z('Products and prices', '产品与价格'), [
        Z(f'TCM Academy Monthly: RM{AC["m"]} a month. Courses unlock progressively: new course stages open as you keep paying, month by month, so the full course library is not available from the first month. It includes the Monthly Live & Q&A, multilingual courses (Chinese, English and Malay) and learning materials. It does not include Scan Buddy.',
          f'TCM 学院月付：每月 RM{AC["m"]}。课程逐步解锁：持续按月付款，新的课程阶段才会逐月开放，所以第一个月不会开放全部课程。包含每月直播与问答、多语言课程（华文、英文和马来文）以及学习资料，不包含 Scan Buddy。'),
        Z(f'TCM Academy Annual: RM{AC["ytotal"]} a year. It includes instant access to every course, all course replays, the Monthly Live & Q&A, multilingual courses, all eligible learning materials, and 12 months of complimentary Scan Buddy.',
          f'TCM 学院年付：每年 RM{AC["ytotal"]}。包含马上开放的全部课程、全部课程回放、每月直播与问答、多语言课程、所有适用的学习资料，以及 12 个月免费 Scan Buddy。'),
        Z(f'TCM Masterclass: RM{AC["mc"]}, one payment. It includes 2 offline classes within one month, held in Malaysia, 6 months of full course access, the Monthly Live & Q&A, all eligible course materials, and 6 months of complimentary Scan Buddy.',
          f'TCM 大师班：RM{AC["mc"]}，一次付清。包含一个月内 2 堂线下课（在马来西亚上课）、6 个月全部课程开放、每月直播与问答、所有适用的课程资料，以及 6 个月免费 Scan Buddy。'),
        Z(f'Scan Buddy: RM{SB["m"]} a month, or RM{SB["yf"]} a year.', f'Scan Buddy：每月 RM{SB["m"]}，或每年 RM{SB["yf"]}。'),
        Z(f'Scan Buddy launch price: the first {SB["launch"]} shops that subscribe keep RM{SB["m"]} a month (or RM{SB["yf"]} a year) for as long as their subscription stays active. If a subscription is cancelled, the price at the time of re-subscribing applies.',
          f'Scan Buddy 开业价：前 {SB["launch"]} 家订阅的店，只要订阅不中断，就一直保持每月 RM{SB["m"]}（或每年 RM{SB["yf"]}）。如果取消订阅后再重新订阅，以当时的价格为准。'),
        Z('Marketing services (social media, ads, video and others) follow the quotation or invoice we send you.',
          '营销服务（社交媒体、广告、视频等）以我们发出的报价单或发票为准。'),
        Z('The prices above are in Malaysian Ringgit (MYR). Customers in Singapore pay the Singapore prices below, in Singapore dollars.', '以上价格以马币（MYR）计算。新加坡的客户按以下新加坡价格，以新加坡元付款。'),
    ]),
    ('singapore', Z('Singapore pricing (paid in SGD)', '新加坡价格（以新币付款）'), [
        Z(f'These prices are for customers in Singapore, are shown on our Singapore pages (topcreationmedia.com/sg) and are paid in Singapore dollars (SGD).',
          f'以下价格适用于新加坡的客户，显示在我们的新加坡版页面（topcreationmedia.com/sg），并以新加坡元（SGD）付款。'),
        Z(f'TCM Academy Monthly: S${SG.ac["m"]} a month, with the same progressive course unlock and the same inclusions as above. It does not include Scan Buddy.',
          f'TCM 学院月付：每月 S${SG.ac["m"]}，同样是课程逐步解锁，包含内容与上述相同，不包含 Scan Buddy。'),
        Z(f'TCM Academy Annual: S${SG.ac["ytotal"]} a year, with the same inclusions as above, including 12 months of complimentary Scan Buddy.',
          f'TCM 学院年付：每年 S${SG.ac["ytotal"]}，包含内容与上述相同，包括 12 个月免费 Scan Buddy。'),
        Z(f'TCM Masterclass: S${SG.ac["mc"]}, one payment. The 2 offline classes are held in Singapore within one month; the venue and the class dates are confirmed with you on WhatsApp before you pay. It includes the same 6 months of full course access, Monthly Live & Q&A, course materials and complimentary Scan Buddy as above.',
          f'TCM 大师班：S${SG.ac["mc"]}，一次付清。2 堂线下课在一个月内于新加坡上课，上课地点和日期会在你付款前通过 WhatsApp 和你确认。包含与上述相同的 6 个月全部课程开放、每月直播与问答、课程资料和免费 Scan Buddy。'),
        Z(f'Scan Buddy: S${SG.sb["m"]} a month, or S${SG.sb["yf"]} a year.', f'Scan Buddy：每月 S${SG.sb["m"]}，或每年 S${SG.sb["yf"]}。'),
        Z('The Singapore Masterclass does not include the Masterclass learning promise described further down this page. That promise is for the Malaysian Masterclass only.', '新加坡的大师班不包含本页下方说明的大师班学会保证。该保证只适用于马来西亚的大师班。'),
        Z('Everything else in these terms applies in the same way to customers in Singapore.', '本条款的其他内容，同样适用于新加坡的客户。'),
    ]),
    ('payment', Z('Payment and access', '付款与开通'), [
        Z('Online payments are processed securely by Stripe. We never see or store your full card number.',
          '线上付款由 Stripe 安全处理，我们不会看到或保存你的完整卡号。'),
        Z('After you pay for a TCM Academy plan, you sign in at ' + ACADEMY_HOST + ' with the email you paid with (or, if you paid through WhatsApp, the email you gave us), using a 6-digit sign-in code we email to you. If you need help, WhatsApp us and we normally reply within one working day.',
          '付款购买 TCM 学院配套后，请用付款时的电邮（如通过 WhatsApp 付款，则用你提供给我们的电邮）在 ' + ACADEMY_HOST + ' 登入，我们会把 6 位数登入码发到你的电邮。如需协助，请 WhatsApp 我们，我们一般会在一个工作日内回复。'),
        Z('The Monthly plan, the Annual plan and Scan Buddy are subscriptions. They renew automatically at the end of each month or year, and charge the same payment method, until you cancel. The Masterclass is a single payment, not a subscription.',
          '月付配套、年付配套和 Scan Buddy 属于订阅，每月或每年到期时会自动续订，并从同一个付款方式扣款，直到你取消为止。大师班是一次付清，不是订阅。'),
    ]),
    ('cancel', Z('Cancel anytime', '随时取消'), [
        Z('You can cancel a subscription at any time. WhatsApp us, or log in to the customer portal (button below) with the email you paid with.',
          '你可以随时取消订阅：WhatsApp 我们，或用付款时的电邮登入客户管理页面（下方按钮）。'),
        Z('Cancelling stops all future charges. You keep access until the end of the month or year you have already paid for.',
          '取消后不会再扣任何款项，已付款的月份或年份结束前，你仍然可以继续使用。'),
        Z('There is no lock-in and no cancellation fee.', '没有绑约，也没有取消费用。'),
    ]),
    ('refunds', Z('Payment policy', '付款说明'), [
        Z('Once your academy access has started, your invite code has been sent or your first class has started, payments are final, including any unused time in a month or year.',
          '学院课程开放、邀请码发出或第一堂课开始后，付款即为最终，包括当月或当年尚未使用的时间。'),
        Z('If we charged you twice or charged the wrong amount by mistake, we will refund the extra amount in full.',
          '如果因我们的错误重复扣款或扣错金额，我们会全额退还多扣的部分。'),
        Z('Nothing in these terms takes away any right you have under Malaysian consumer law.',
          '本条款不影响你在马来西亚消费者法律下享有的任何权利。'),
    ]),
    ('promise', Z('Masterclass learning promise', '大师班学会保证'), [
        Z('This learning promise applies to the Malaysian Masterclass. It is not part of the Singapore Masterclass, and it is not part of the Monthly or Annual plans.', '本学会保证适用于马来西亚的大师班，不属于新加坡大师班的内容，也不属于月付或年付配套。'),
        Z('We want you to be able to do the work yourself. If you attend every class, complete every practice task on time, and still cannot do what the classes teach, we keep teaching you at no extra cost.',
          '我们要你真正学会、自己做得出来。如果你出席每一堂课、按时完成所有练习，仍然学不会课程教的内容，我们会继续免费教你。'),
        Z('Ask within 14 days after your last class. We will arrange, at our choice, a free retake of the next Masterclass intake, or dedicated one-to-one coaching with a trainer on the parts you are stuck on, until you can do them.',
          '请在最后一堂课后 14 天内提出。我们会安排（由我们决定方式）免费重上下一期大师班，或由导师针对你卡住的部分进行专属一对一辅导，直到你学会为止。'),
        Z('The promise is given as extra classes or coaching. Attendance and practice tasks are checked against our class records.',
          '此保证以额外上课或辅导的方式提供。出席与练习记录以我们的上课记录为准。'),
    ]),
    ('classes', Z('Class schedule', '上课安排'), [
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


def terms_body():
    toc = ''.join(f'<li><a href="#{k}">{esc(t)}</a></li>' for k, t, _ in TERMS)
    secs = []
    for i, (k, t, paras) in enumerate(TERMS, 1):
        ps = ''.join(f'<li>{esc(p)}</li>' for p in paras)
        secs.append(f'<section class="terms-sec" id="{k}"><h2><span>{i:02d}</span>{esc(t)}</h2><ul>{ps}</ul></section>')
    return f'''    <section class="hero terms-hero">
      <div class="wrap">
        <div class="crumbs rise"><a href="/">{esc(Z('Home', '首页'))}</a> / {esc(Z('Terms', '条款'))}</div>
        <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z('Terms &', '条款与'))} <span class="accent">{esc(Z('payment policy', '付款政策'))}</span></h1>
        <p class="lede rise" style="animation-delay:.15s">{esc(Z('What you pay, how to cancel anytime, and our Masterclass learning promise.', '你付什么、怎么随时取消，以及大师班的学会保证。'))}</p>
        <div class="terms-key rise" style="animation-delay:.25s">
          <div><b>{esc(Z('Cancel anytime', '随时取消'))}</b><span>{esc(Z('No lock-in, no fee', '没有绑约，没有取消费'))}</span></div>
          <div><b>{esc(Z('Secure payment', '安全付款'))}</b><span>{esc(Z('Processed by Stripe', '由 Stripe 处理'))}</span></div>
          <div><b>{esc(Z('Learn it, guaranteed', '保证学会'))}</b><span>{esc(Z('Malaysian Masterclass: free retake or 1-to-1', '马来西亚大师班：免费重上或一对一'))}</span></div>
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
