# Privacy policy page (/privacy). exec'd inside build_site.py after blocks_terms.py, so Z(), esc(), wa()
# and PORTAL are available. Written for Malaysia's Personal Data Protection Act 2010 (PDPA).
# Keep it true to what the site and Scan Buddy actually collect; update it when that changes.
PRIVACY_UPDATED = Z('Last updated: 15 December 2026', '最后更新：2026 年 12 月 15 日')
PRIVACY_TITLE = 'Privacy Policy | Top Creation Media & Scan Buddy'
PRIVACY_DESC = ('How Top Creation Media and Scan Buddy collect, use and protect personal data under the Malaysian '
                'PDPA, and how to ask for access or deletion.')

PRIVACY = [
    ('who', Z('Who we are', '关于我们'), [
        Z('Top Creation Media ("TCM", "we") is registered in Malaysia with SSM, registration number 202303107067 (JM0983372-V). We run this website, our courses and the AI Academy, and the Scan Buddy app at scan.topcreationmedia.com.',
          'Top Creation Media（“TCM”、“我们”）在马来西亚 SSM 注册，注册号码 202303107067（JM0983372-V）。我们经营本网站、课程与 AI 学院，以及 Scan Buddy（scan.topcreationmedia.com）。'),
        Z('This policy explains what personal data we collect, why, and the choices you have, under the Personal Data Protection Act 2010 (PDPA). Questions? WhatsApp us at +60 12-781 6121.',
          '本政策依据《2010 年个人资料保护法》（PDPA），说明我们收集哪些个人资料、用途，以及你的选择。有疑问请 WhatsApp：+60 12-781 6121。'),
        Z('Customers in Singapore: we also handle your personal data in line with Singapore\'s Personal Data Protection Act (PDPA). The choices and rights described on this page apply to you in the same way, and you reach us the same way, on WhatsApp at +60 12-781 6121.',
          '新加坡的客户：我们也会按照新加坡《个人资料保护法》（PDPA）处理你的个人资料。本页说明的选择和权利同样适用于你，联络方式也一样：WhatsApp +60 12-781 6121。'),
    ]),
    ('collect', Z('What we collect', '我们收集什么'), [
        Z('Website visitors: pages you view, your device and browser, and rough location, through Google Analytics and the Meta Pixel. If you fill in a form on our site, the Meta Pixel may send your contact details to Meta in encrypted (hashed) form so that our ads can be measured and matched. If you WhatsApp us, we see your name, number and messages.',
          '网站访客：你浏览的页面、设备与浏览器，以及大概位置（通过 Google Analytics 和 Meta Pixel）。如果你 WhatsApp 我们，我们会看到你的名字、号码和信息。'),
        Z('Free sharing session sign-ups: your name, WhatsApp number and email, with the consent you tick on the form. We use them to send the session link and reminders, and to tell you about TCM classes.',
          '免费分享会报名：你的名字、WhatsApp 号码和电邮，以及你在表格上勾选的同意。我们用来发送分享会链接和提醒，并向你介绍 TCM 的课程。'),
        Z('Paying customers: your name, email, phone number and billing details. Card payments are handled by Stripe, so we never see or store your full card number.',
          '付费客户：你的名字、电邮、电话和账单资料。刷卡由 Stripe 处理，我们不会看到或保存你的完整卡号。'),
        Z('Scan Buddy shop owners: your login email, name, shop name, phone number, logo, review links, settings, and the business registration document you upload for verification.',
          'Scan Buddy 商家：登入电邮、名字、店名、电话、店铺 Logo、评价链接、设置，以及你为了审核而上传的商业注册文件。'),
        Z('People who scan a shop\'s Scan Buddy QR code: the star rating and quick answers you choose, the post draft, and any private note you decide to send the shop. We do not ask for your name to do this.',
          '扫描商家 Scan Buddy 二维码的顾客：你选的星级和问题答案、贴文草稿，以及你自愿发给商家的私下意见。这个过程不需要填写名字。'),
        Z('If you join a shop\'s membership or offers list: your phone number, name, birth month if you give it, your stamps and rewards, and the exact consent wording you agreed to. We may send a one-time code to confirm the number is yours.',
          '如果你加入商家的会员或优惠名单：你的电话号码、名字、生日月份（选填）、盖章与兑换记录，以及你同意的条款原文。我们可能会发一次性验证码，确认号码是你的。'),
        Z('Photos you use to make a post stay on your phone. The template tool works on your device, and we do not upload your photos.',
          '你用来制作贴文的照片会留在你的手机里。模板工具在你的设备上运行，我们不会上传你的照片。'),
    ]),
    ('use', Z('How we use it', '我们如何使用'), [
        Z('To provide what you asked for: run your account, deliver classes and tools, send invite codes, and answer your messages.',
          '提供你要的服务：管理账户、上课和提供工具、发送邀请码，以及回复你的信息。'),
        Z('To take payments, send receipts, and keep the records Malaysian law requires.', '收款、发出收据，并保存马来西亚法律要求的记录。'),
        Z('To write Scan Buddy post drafts with AI from the answers a customer chooses.', '根据顾客选的答案，用 AI 生成 Scan Buddy 贴文草稿。'),
        Z('To keep our services safe: stop spam and abuse, and protect accounts.', '保障服务安全：防止垃圾信息和滥用，保护账户。'),
        Z('To understand which pages and ads work, so we can improve the website.', '了解哪些页面和广告有效，用来改进网站。'),
        Z('We only send marketing messages to people who agreed to receive them. You can stop them at any time.',
          '我们只会向同意接收的人发送营销信息，你可以随时取消。'),
        Z('We do not sell personal data.', '我们不会出售个人资料。'),
    ]),
    ('shops', Z('Scan Buddy: the shop decides', 'Scan Buddy：资料归商家管理'), [
        Z('When you scan a shop\'s QR code, join its membership or send it a private note, that shop decides how your data is used. We store and process it for the shop, as its service provider.',
          '当你扫描商家的二维码、加入它的会员或发私下意见给它时，由该商家决定如何使用你的资料。我们作为服务提供者，代商家保存和处理。'),
        Z('The shop can see its own members and private notes, and can remove a member at any time. It cannot see other shops\' data.',
          '商家只能看到自己的会员和私下意见，并可随时删除会员，看不到其他商家的资料。'),
        Z('To leave a shop\'s list, tell the shop, or WhatsApp us and we will help.', '想退出某个商家的名单，请告诉该商家，或 WhatsApp 我们，我们会协助处理。'),
        Z('Stamps and offers are never given in exchange for writing or posting a review.', '盖章和优惠从不以撰写或发布评价作为交换条件。'),
    ]),
    ('share', Z('Who processes it for us', '谁替我们处理资料'), [
        Z('We use trusted providers to run our services. Each one only gets what it needs for its job.', '我们使用可靠的服务商来运作，每家只拿到完成工作所需的资料。'),
        Z('Cloudflare hosts Scan Buddy and its database and files. Vercel hosts this website.', 'Cloudflare 托管 Scan Buddy 及其数据库与文件；Vercel 托管本网站。'),
        Z('Anthropic (Claude AI) receives the answers a customer chooses so it can write the post draft. Under its business terms, it does not use them to train its models.',
          'Anthropic（Claude AI）会收到顾客选的答案，用来生成贴文草稿。按其商业条款，它不会用这些资料训练模型。'),
        Z('Stripe processes payments. Google and Meta measure website visits and ads. WhatsApp carries our chats. An email provider sends account and notification emails.',
          'Stripe 处理付款；Google 和 Meta 统计网站访问与广告成效；WhatsApp 传送聊天信息；电邮服务商发送账户与通知电邮。'),
        Z('Some of these providers store data outside Malaysia, for example in Singapore, the United States or Europe. We choose providers that protect data to a standard similar to the PDPA.',
          '部分服务商会在马来西亚以外的地方保存资料，例如新加坡、美国或欧洲。我们选择保护标准与 PDPA 相近的服务商。'),
        Z('We will share data with authorities only when the law requires it.', '只有在法律要求时，我们才会向有关当局提供资料。'),
    ]),
    ('keep', Z('How long we keep it', '保存多久'), [
        Z('Account data: while your account or subscription is active, and up to 12 months after it ends, then we delete or anonymise it.',
          '账户资料：账户或订阅有效期间，以及结束后最多 12 个月，之后删除或匿名化。'),
        Z('Payment and tax records: 7 years, as Malaysian law requires.', '付款与税务记录：依马来西亚法律保存 7 年。'),
        Z('Scan Buddy visit data and memberships: while the shop uses Scan Buddy, or until the shop or you ask us to remove it.',
          'Scan Buddy 扫码记录与会员资料：商家使用 Scan Buddy 期间，或直到商家或你要求删除为止。'),
        Z('Sharing session sign-ups: up to 12 months after the session, then deleted. Ask us on WhatsApp to remove them sooner.',
          '分享会报名资料：场次结束后最多保存 12 个月，之后删除。想提早删除，可以 WhatsApp 我们。'),
        Z('One-time codes expire within minutes.', '一次性验证码会在几分钟内失效。'),
    ]),
    ('safe', Z('How we protect it', '我们如何保护'), [
        Z('Everything travels over encrypted HTTPS. Passwords and shop PINs are stored only as one-way hashes, and admin logins support two-step verification.',
          '所有资料都经过加密的 HTTPS 传送。密码和店铺 PIN 只以单向加密（hash）形式保存，管理员登入支持两步验证。'),
        Z('For abuse protection we keep a scrambled code made from your internet address, not the address itself.',
          '为了防止滥用，我们保存的是由你的网络地址生成的加密代码，而不是地址本身。'),
        Z('Only people who need the data for their work can see it. If a data breach affects you, we will tell you and the authorities as the law requires.',
          '只有工作需要的人才能查看资料。如果发生影响你的资料外泄，我们会依法通知你和有关当局。'),
    ]),
    ('cookies', Z('Cookies and your device', 'Cookie 与你的设备'), [
        Z('This website uses cookies from Google Analytics and Meta to measure visits and ads. You can block or delete cookies in your browser settings, and the site still works.',
          '本网站使用 Google Analytics 和 Meta 的 Cookie 来统计访问与广告成效。你可以在浏览器设置中阻止或删除 Cookie，网站仍可正常使用。'),
        Z('If you install our website as an app, your phone keeps a copy of some pages so they open offline. Scan Buddy uses a login cookie only to keep you signed in.',
          '如果你把网站安装成 App，手机会保存部分页面，方便离线打开。Scan Buddy 只用登入 Cookie 来保持你的登入状态。'),
    ]),
    ('rights', Z('Your rights', '你的权利'), [
        Z('You can ask to see the personal data we hold about you, ask us to correct it, or withdraw your consent and ask us to delete it.',
          '你可以要求查看我们保存的你的个人资料、要求更正，或撤回同意并要求删除。'),
        Z('WhatsApp us at +60 12-781 6121. We may ask you to confirm who you are, and we reply within 21 days.',
          '请 WhatsApp：+60 12-781 6121。我们可能需要确认你的身份，并会在 21 天内回复。'),
        Z('If you withdraw consent, we may no longer be able to provide some services, such as a shop membership.',
          '撤回同意后，部分服务（例如商家会员）可能无法继续提供。'),
        Z('Our services are not meant for children under 13. If you are under 18, please ask a parent or guardian first.',
          '我们的服务不针对 13 岁以下儿童。如果你未满 18 岁，请先征得父母或监护人同意。'),
    ]),
    ('changes', Z('Changes to this policy', '政策更新'), [
        Z('We may update this policy when our services change. The date at the top shows the latest version. If a change is important, we will tell customers by WhatsApp or email.',
          '服务有变动时，我们可能会更新本政策，页首日期为最新版本。重要变更会通过 WhatsApp 或电邮通知客户。'),
        Z('If there is any difference between the English and Chinese versions, the English version applies.', '中英文版本如有差异，以英文版为准。'),
    ]),
]


def privacy_body():
    toc = ''.join(f'<li><a href="#{k}">{esc(t)}</a></li>' for k, t, _ in PRIVACY)
    secs = []
    for i, (k, t, paras) in enumerate(PRIVACY, 1):
        ps = ''.join(f'<li>{esc(p)}</li>' for p in paras)
        secs.append(f'<section class="terms-sec" id="{k}"><h2><span>{i:02d}</span>{esc(t)}</h2><ul>{ps}</ul></section>')
    return f'''    <section class="hero terms-hero">
      <div class="wrap">
        <div class="crumbs rise"><a href="/">{esc(Z('Home', '首页'))}</a> / {esc(Z('Privacy', '隐私'))}</div>
        <h1 class="h1 rise" style="animation-delay:.05s">{esc(Z('Privacy', '隐私'))} <span class="accent">{esc(Z('policy', '政策'))}</span></h1>
        <p class="lede rise" style="animation-delay:.15s">{esc(Z('What personal data we collect, why, who processes it, and how to ask us to see or delete it.', '我们收集哪些个人资料、为什么、谁来处理，以及如何要求查看或删除。'))}</p>
        <div class="terms-key rise" style="animation-delay:.25s">
          <div><b>{esc(Z('Never sold', '绝不出售'))}</b><span>{esc(Z('We do not sell personal data', '我们不出售个人资料'))}</span></div>
          <div><b>{esc(Z('Photos stay with you', '照片留在你手机'))}</b><span>{esc(Z('Post templates run on your phone', '贴文模板在手机上制作'))}</span></div>
          <div><b>{esc(Z('Ask anytime', '随时可以要求'))}</b><span>{esc(Z('See, correct or delete your data', '查看、更正或删除资料'))}</span></div>
        </div>
      </div>
    </section>

    <section class="tile terms">
      <div class="wrap terms-wrap">
        <nav class="terms-toc" aria-label="{esc(Z('On this page', '本页内容'))}"><b>{esc(Z('On this page', '本页内容'))}</b><ol>{toc}</ol></nav>
        <div class="terms-main">
          <p class="terms-date">{esc(PRIVACY_UPDATED)}</p>
          {''.join(secs)}
          <div class="terms-cta"><span>{esc(Z('Want to see or delete your data?', '想查看或删除你的资料？'))}</span><a class="btn btn-ghost btn-sm" href="/terms">{esc(Z('Terms & payment policy', '条款与付款政策'))}</a><a class="btn btn-primary btn-sm" href="{wa('Hi, I have a request about my personal data.')}" target="_blank" rel="noopener">{esc(Z('WhatsApp us', 'WhatsApp 我们'))}</a></div>
        </div>
      </div>
    </section>
'''
