# Single-purpose order page for the Kuala Lumpur in-person AI class (Malaysia only): /kl-class and /zh/kl-class.
# exec'd by build_site.py after blocks_reseller.py. Unlisted like the reseller pages: noindex, not in the sitemap, not in the nav.
# Sells only the in-person class (RM1,500 for one, RM2,500 for two). Date, time and place come from AI_CLASS, prices and the
# refund rule from MY.mc, Stripe links from MY.pay: the same places the /ai-classes page reads them.
KL_SLUG = 'kl-class'
# Real photos of the January class: add (file under deploy/assets/, alt text, width, height, caption) tuples and an "In the room"
# section appears; while the list is empty it is hidden. Real photos only: no stock or AI-made pictures presented as the class.
KL_PHOTOS = []
# Illustrations made in Topview (AI-generated, not photos of a class). Shown without any caption that suggests a real class.
KL_ART = {'class': ('kl/art-class', 1600, 898), 'butler': ('kl/art-butler', 1200, 900), 'install': ('kl/art-install', 1200, 900)}


def _kl_img(src, alt, w, h, cls=''):
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="/assets/{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy">'


def _art(key, alt, cls=''):
    f, w, h = KL_ART[key]
    ok = os.path.exists(os.path.join(OUT, 'assets', f + '.webp'))
    return _kl_img(f + '.webp', alt, w, h, cls) if ok else ''


_KL_ICONS = {
    'web': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
    'google': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    'meta': '<path d="M4 14V10l11-5v14L4 14zM15 9.5c2 .5 3 1.5 3 2.5s-1 2-3 2.5M7 14l1.5 5"/>',
    'video': '<rect x="3" y="7" width="13" height="10" rx="2"/><path d="M16 11l5-3v8l-5-3"/>',
    'edit': '<path d="M5 4l14 8-14 8z"/>',
    'brand': '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
    'auto': '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/>',
    'wa': '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    'post': '<rect x="3" y="5" width="18" height="15" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 15l2.5 2.5L16 13"/>',
    'butler': '<circle cx="12" cy="8" r="4"/><path d="M5 21c0-4 3-7 7-7s7 3 7 7M10 14l2 3 2-3"/>',
}

for _en, _zh in [
    ('Build', '搭建'), ('Create', '创作'), ('Automate', '自动化'), ('AI tools we set up', '我们现场帮你装的 AI 工具'), ('and more', '还有更多'),
    ('Terms', '条款'), ('Privacy', '隐私'), ('FAQ', '问答'), ('Meta and Google ads', 'Meta 和 Google 广告'), ('Video editing', '视频剪辑'),
    ('AI posters', 'AI 海报'), ('WhatsApp flow', 'WhatsApp 流程'), ('Real work from our studio', '我们工作室的真实作品'),
    ('What you will set up', '你会做出来的东西'), ('From ads to websites to auto-replies', '从广告、网站到自动回复'), ('Your own AI butler', '你自己的 AI 管家'), ('Install it on your own laptop', '装在你自己的电脑上'),
    ('Illustration', '示意图'),
]:
    Z(_en, _zh)


def _kl_h(eyebrow, title):
    return f'<div class="kl-hd" data-rv><span class="kl-eb">{esc(eyebrow)}</span><h2>{esc(title)}</h2></div>'


def kl_logos():
    names = [('Claude', 'ai-claude.svg'), ('ChatGPT', 'ai-openai.svg'), ('Gemini', 'ai-gemini.svg'), ('Meta', 'ai-meta.svg'), ('Google', 'ai-google.svg')]
    q = chr(34)
    chips = ''.join(f'<span class="kl-lg"><img src={q}/assets/kl/{f}{q} alt={q}{q} width={q}18{q} height={q}18{q}>{n}</span>' for n, f in names)
    return f'<div class="kl-logos" data-rv><small>{esc(Z("AI tools we set up", "我们现场帮你装的 AI 工具"))}</small><div>{chips}<span class="kl-lg kl-more">{esc(Z("and more", "还有更多"))}</span></div></div>'


def kl_hero():
    M, c = MY.mc, MY.cur
    chips = [Z('16 or 17 Jan · 11am to 4pm', '1 月 16 或 17 日 · 上午 11 点到下午 4 点'), Z('Kuala Lumpur', '吉隆坡'), Z(f"{c}{M['price']} · two people {c}{M['duo']}", f"{c}{M['price']} · 两人 {c}{M['duo']}")]
    ch = ''.join(f'<span>{esc(x)}</span>' for x in chips)
    h1 = (f'<span class="g">{esc(Z("Install", "安装"))}</span> {esc(Z("AI.", "AI。"))}<br>{esc(Z("Implement", "直接"))} <span class="o">{esc(Z("it.", "上手。"))}</span>')
    art = _art('class', 'Illustration of an AI workshop room in Kuala Lumpur with a trainer and business owners at laptops')
    vis = f'<figure class="kl-hv rise" style="animation-delay:.2s">{art}<figcaption>{esc(Z("Illustration", "示意图"))}</figcaption></figure>' if art else ''
    return f"""    <section class="kl-hero">
      <div class="kl-hero-in">
        <div class="kl-hero-t">
          <span class="kl-eb rise">{esc(Z('In person · Kuala Lumpur · 16 or 17 Jan', '线下班 · 吉隆坡 · 1 月 16 或 17 日'))}</span>
          <h1 class="rise" style="animation-delay:.05s">{h1}</h1>
          <p class="rise" style="animation-delay:.12s">{esc(Z('One day, hands-on, on your own business. Pick 16 or 17 Jan, or come to both. We set up the AI tools with you and put them to work: websites, ads, videos and automation.', '一天实战，用你自己的生意来做。选 1 月 16 或 17 日，两天都来也可以。我们陪你把 AI 工具装好并用起来：网站、广告、视频和自动化。'))}</p>
          <div class="kl-cta rise" style="animation-delay:.2s"><a class="btn btn-primary" href="#ways">{esc(Z('Reserve your seat', '预留我的名额'))}</a><a class="kl-lk" href="#learn">{esc(Z('See what we set up', '看看我们装什么'))}<span aria-hidden="true"> &darr;</span></a></div>
          <div class="kl-chips rise" style="animation-delay:.28s">{ch}</div>
        </div>
        {vis}
      </div>
      {kl_logos()}
    </section>"""


def kl_learn():
    def ic(k):
        return f'<i class="kl-ic"><svg viewBox="0 0 24 24" aria-hidden="true">{_KL_ICONS[k]}</svg></i>'
    T = [('Build', '搭建', 'web', 'AI website', 'AI 网站', 'Build and publish your website with AI.', '用 AI 建好并发布你的网站。'),
         ('Build', '搭建', 'google', 'Google Ads and SEO', 'Google 广告和 SEO', 'Get found when people search for you.', '让搜索的人找到你。'),
         ('Build', '搭建', 'meta', 'Meta ads', 'Meta 广告', 'Set up Facebook and Instagram ads.', '设置 Facebook 和 Instagram 广告。'),
         ('Create', '创作', 'video', 'AI video creation', 'AI 视频制作', 'Make product and brand videos with AI.', '用 AI 制作产品和品牌视频。'),
         ('Create', '创作', 'edit', 'Automated editing', '自动剪辑', 'Cut, add captions, fonts and effects, and finish fast.', '剪辑、加字幕、字体和特效，快速完成视频。'),
         ('Create', '创作', 'brand', 'Filming, scripts, IP branding', '拍摄、台词、IP 品牌', 'Shoot, write the lines, build your brand.', '拍摄、写台词、建立个人品牌。'),
         ('Automate', '自动化', 'auto', 'Automation system', '自动化系统', 'Connect your tools so routine work runs itself.', '把工具串起来，让重复的事自动跑。'),
         ('Automate', '自动化', 'wa', 'WhatsApp auto-reply', 'WhatsApp 自动回复', 'Set up replies that answer customers for you.', '设置自动回复，帮你回答顾客。'),
         ('Automate', '自动化', 'post', 'Social media auto-posting', '社交媒体自动发帖', 'Plan once, post on schedule.', '一次排好，按时间自动发布。'),
         ('Automate', '自动化', 'butler', 'Your own AI butler (agent)', '你自己的 AI 管家', 'Set up an AI assistant for your daily tasks.', '设置一个帮你处理日常事务的 AI 助手。')]
    tiles = ''.join(f'<li class="kl-t-{g.lower()}" data-rv>{ic(k)}<em>{esc(Z(g, gz))}</em><b>{esc(Z(t, tz))}</b><span>{esc(Z(d, dz))}</span></li>' for g, gz, k, t, tz, d, dz in T)
    a1 = ''
    a2 = ''
    vis = ''
    if a1 or a2:
        vis = (f'<div class="kl-vis" data-rv>' + (f'<figure>{a1}<figcaption>{esc(Z("Install it on your own laptop", "装在你自己的电脑上"))}</figcaption></figure>' if a1 else '') +
               (f'<figure>{a2}<figcaption>{esc(Z("Your own AI butler", "你自己的 AI 管家"))}</figcaption></figure>' if a2 else '') + '</div>')
    return f'''    <section class="kl-sec" id="learn">
      <div class="kl-w1">
        {_kl_h(Z('What we install and implement', '我们帮你安装、落地的东西'), Z('Ten things, set up on your own business.', '十件事，用你自己的生意来装。'))}
        <ul class="kl-tiles">{tiles}</ul>
        {vis}
      </div>
    </section>'''


def kl_work():
    """What students set up. Ads tiles: crops of real screenshots from TCM's own accounts (no edited numbers). Editing, website and chat tiles
    are labelled examples: a CapCut-style editing screen (frames from a real client video), sample website designs (the /ai-classes samples)
    and a recreated chat with a made-up shop and customer."""
    def pic(cls, f, alt, cap, w, h):
        if not os.path.exists(os.path.join(OUT, 'assets', f)):
            return ''
        return f'<figure class="kl-w {cls}">{_kl_img(f, alt, w, h)}<figcaption>{esc(cap)}</figcaption></figure>'
    fr = ''.join(f'<i style="background-image:url(/assets/portfolio/short-03.webp);background-position:{x}% 30%;flex:{f}"></i>' for x, f in ((0, 3), (40, 2), (75, 3), (100, 2)))
    bars = ''.join(f'<b style="height:{h}%"></b>' for h in (30, 70, 45, 90, 60, 35, 80, 50, 25, 65, 85, 40, 55, 75, 30, 60, 45, 80, 35, 70))
    tabs = ''.join(f'<span{" class=on" if i == 1 else ""}>{esc(x)}</span>' for i, x in enumerate((Z('Media', '素材'), Z('Text', '文字'), Z('Effects', '特效'), Z('Captions', '字幕'))))
    cap_ed = (f'<figure class="kl-w kl-w-ed"><div class="kl-cc"><div class="kl-cc-top"><div class="kl-cc-pv"><i style="background-image:url(/assets/portfolio/short-03.webp)"></i><em>{esc(Z("Your subtitle here", "你的字幕在这里"))}</em></div>'
              f'<div class="kl-cc-pn"><div class="kl-cc-tabs">{tabs}</div><div class="kl-cc-fonts"><b>Aa</b><b class="b2">Aa</b><b class="b3">Aa</b><b class="b4">Aa</b></div></div></div>'
              f'<div class="kl-tl"><div class="kl-tc">{fr}</div><div class="kl-wv">{bars}</div><span class="kl-pl"></span></div></div>'
              f'<figcaption>{esc(Z("Editing in CapCut (example)", "用 CapCut 剪辑（示范）"))}</figcaption></figure>')
    sites = ''.join(_kl_img(f'samples/{n}-640.webp', alt, 640, 400) for n, alt in (('site-dining', 'Sample restaurant website'), ('site-villa', 'Sample property website'), ('site-skin', 'Sample skincare website')))
    cap_si = f'<figure class="kl-w kl-w-si"><div class="kl-sites">{sites}</div><figcaption>{esc(Z("Sample websites", "网站样本"))}</figcaption></figure>'
    chat = (f'<figure class="kl-w kl-w-wa"><div class="kl-ch"><div class="kl-ch-h"><b>{esc(Z("Sample shop", "示范店铺"))}</b><span>{esc(Z("WhatsApp", "WhatsApp"))}</span></div>'
            f'<p class="q">{esc(Z("How much is the facial? Any slot this Saturday?", "洁面护理多少钱？这个星期六有位吗？"))}</p>'
            f'<p class="a"><em>{esc(Z("AI reply", "AI 回复"))}</em>{esc(Z("Facial is RM188 (60 min). This Saturday I have 11:00 AM or 3:30 PM. Which suits you?", "护理 RM188（60 分钟）。这个星期六有 11:00 AM 和 3:30 PM，你想哪一个？"))}</p>'
            f'<p class="q">{esc(Z("3:30 PM please", "3:30 PM"))}</p>'
            f'<p class="a"><em>{esc(Z("AI reply", "AI 回复"))}</em>{esc(Z("Booked for Saturday 3:30 PM. See you!", "已帮你订好星期六 3:30 PM。到时见！"))}</p></div>'
            f'<figcaption>{esc(Z("WhatsApp AI reply (example)", "WhatsApp AI 自动回复（示范）"))}</figcaption></figure>')
    tiles = (pic('kl-w-m', 'kl/real-meta-ads.webp', 'Meta Ads Manager', Z('Meta Ads Manager', 'Meta 广告后台'), 900, 115)
             + pic('kl-w-g', 'kl/real-google-ads.webp', 'Google Ads', Z('Google Ads', 'Google 广告后台'), 900, 118)
             + cap_ed + chat + cap_si)
    return (f'<section class="kl-sec kl-ws"><div class="kl-w1">{_kl_h(Z("What you will set up", "你会做出来的东西"), Z("From ads to websites to auto-replies", "从广告、网站到自动回复"))}<div class="kl-work" data-rv>{tiles}</div></div></section>')


def kl_photos():
    """Hidden until KL_PHOTOS has real photos of the class."""
    if not KL_PHOTOS:
        return ''
    figs = ''.join(f'<figure data-rv>{_kl_img(f, a, w, h)}<figcaption>{esc(c)}</figcaption></figure>' for f, a, w, h, c in KL_PHOTOS)
    return f'''    <section class="kl-sec kl-pics"><div class="kl-w1">{_kl_h(Z('In the room', '课堂'), Z('In the room', '课堂'))}<div class="kl-photos">{figs}</div></div></section>'''


def kl_details():
    M, C = MY.mc, AI_CLASS
    big = [(Z('Date', '日期'), Z('16 or 17 Jan 2027', '2027 年 1 月 16 或 17 日'), Z('Saturday or Sunday. Come to both if you like.', '周六或周日，两天都来也可以')),
           (Z('Time', '时间'), Z('11am to 4pm', '上午 11 点到下午 4 点'), Z('each day', '每天')),
           (Z('Place', '地点'), Z(C['place'], C['place_zh']), Z('Venue sent on WhatsApp after you join', '报名后用 WhatsApp 发给你确切地点'))]
    b = ''.join(f'<div class="kl-bg" data-rv><small>{esc(k)}</small><b>{esc(v)}</b><span>{esc(x)}</span></div>' for k, v, x in big)
    note = Z(f"After the class: {M['months']} months of online learning with every course, and a monthly livestream just for Masterclass students.",
             f"上完课后：{M['months']} 个月线上学习，全部课程都可以看，另外每月一场大师班学员专属直播。")
    return f'''    <section class="kl-band">
      <div class="kl-w1"><div class="kl-bigs">{b}</div><p class="kl-nts" data-rv>{esc(note)}</p></div>
    </section>'''


def kl_order():
    M, c = MY.mc, MY.cur
    t = lambda en, zh: esc(Z(en, zh))
    hid = ''.join(f'<span class="kl-{k}" hidden>{v}</span>' for k, v in [
        ('b', t('Pay {total} securely', '安全付款 {total}')), ('e', t('Please add your name and WhatsApp number.', '请填写你的名字和 WhatsApp 号码。')),
        ('w', t('Hi, I am {name} ({industry}), WhatsApp {phone}. I would like to join the KL class: {plan}, day: {day}. Please send me the details.',
                '你好，我是 {name}（{industry}），WhatsApp {phone}。我想报名吉隆坡班：{plan}，日期：{day}。请把详情发给我。')),
        ('p1', t('1 person', '1 人')), ('p2', t('2 people', '2 人')), ('d16', t('16 Jan (Sat)', '1 月 16 日（周六）')), ('d17', t('17 Jan (Sun)', '1 月 17 日（周日）')), ('d0', t('both days', '两天都来'))])
    cfg = (f'data-cur="{c}" data-p1="{M["price"]}" data-p2="{M["duo"]}" data-l1="{esc(MY.pay["mc"])}" data-l2="{esc(MY.pay["mc_duo"])}" data-wa="https://wa.me/{PHONE}"')
    js = """(function(){var f=document.getElementById('kl-form');if(!f)return;var $=function(s){return f.querySelector(s)},tx=function(c){return $('.kl-'+c).textContent},er=$('.kl-er');
function pp(){return f.pp.value}function price(){return f.dataset['p'+pp()]}
function st(){$('.kl-tot').innerHTML='<b>'+f.dataset.cur+price()+'</b>';$('.kl-go').textContent=tx('b').replace('{total}',f.dataset.cur+price())}
f.querySelectorAll('input[name=pp]').forEach(function(i){i.addEventListener('change',st)});st();
function trk(n,d){try{if(window.gtag)gtag('event',n,d);if(window.fbq)fbq('trackCustom',n)}catch(x){}}
f.addEventListener('submit',function(e){e.preventDefault();trk('kl_class_checkout',{people:pp()});window.open(f.dataset['l'+pp()],'_blank','noopener')});
$('.kl-wa').addEventListener('click',function(){var n=f.n.value.trim(),ph=f.ph.value.trim();er.hidden=true;if(!n||!ph){er.textContent=tx('e');er.hidden=false;(n?f.ph:f.n).focus();return}
var m=tx('w').replace('{name}',n).replace('{industry}',f.i.value.trim()||'-').replace('{phone}',ph).replace('{plan}',tx('p'+pp())).replace('{day}',tx('d'+f.dy.value));trk('kl_class_whatsapp',{people:pp()});window.open(f.dataset.wa+'?text='+encodeURIComponent(m),'_blank','noopener')});})();"""
    return f'''    <section class="kl-sec kl-ord" id="ways">
      <div class="kl-w1">
        {_kl_h(Z('Join the class', '报名课程'), Z('Reserve your seats', '预留你的名额'))}
        <form class="kl-f" id="kl-form" data-rv {cfg} novalidate>
          {hid}
          <div class="kl-pk">
            <label class="kl-pc"><input type="radio" name="pp" value="1" checked><span><em>{t('1 person', '1 人')}</em><b>{c}{M['price']}</b><small>{t('one payment', '一次付清')}</small></span></label>
            <label class="kl-pc kl-best"><input type="radio" name="pp" value="2"><span><em>{t('2 people', '2 人')}</em><b>{c}{M['duo']}</b><small>{t(f"Save {c}{M['duo_save']}", f"省 {c}{M['duo_save']}")}</small></span></label>
          </div>
          <div class="kl-dy"><span>{t('Which day?', '哪一天？')}</span>
            <label class="kl-dc"><input type="radio" name="dy" value="16" checked><span>{t('16 Jan (Sat)', '1 月 16 日（周六）')}</span></label>
            <label class="kl-dc"><input type="radio" name="dy" value="17"><span>{t('17 Jan (Sun)', '1 月 17 日（周日）')}</span></label>
            <label class="kl-dc"><input type="radio" name="dy" value="0"><span>{t('Both days', '两天都来')}</span></label>
            <small>{t('The price is the same whether you come one day or both.', '来一天或两天，价钱都一样。')}</small>
          </div>
          <div class="kl-fl">
            <label>{t('Your name', '你的名字')}<input name="n" autocomplete="name" maxlength="60"></label>
            <label>{t('Your WhatsApp number', '你的 WhatsApp 号码')}<input name="ph" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" placeholder="01x-xxx xxxx"></label>
            <label>{t('Your business or industry', '你的生意或行业')}<input name="i" maxlength="60"></label>
          </div>
          <div class="kl-pay">
            <div class="kl-t"><span>{t('Total', '总额')}</span><span class="kl-tot"></span></div>
            <button class="btn btn-primary btn-lg kl-go" type="submit"></button>
            <button class="kl-wa btn-ask" type="button">{t('or ask on WhatsApp first', '或先用 WhatsApp 问清楚')}</button>
          </div>
          <p class="kl-er" hidden></p>
          <p class="kl-n">{t('We confirm your day on WhatsApp after payment. Stripe asks for your name and phone again at checkout. Card details go to Stripe, never to us.', '付款后我们会用 WhatsApp 和你确认上课日期。付款页面 Stripe 会再问你的名字和电话。卡资料只交给 Stripe，不会经过我们。')}</p>
        </form>
        <script>{js}</script>
      </div>
    </section>'''


def kl_faq():
    M = MY.mc
    items = [(Z('Do I need to know AI or coding?', '我需要懂 AI 或写程序吗？'), Z('No. Every class starts from zero and is hands-on, on your own business.', '不需要。每堂课都从零开始，全程动手，用你自己的生意来练习。')),
             (Z('What should I bring?', '我要带什么？'), Z('Bring a laptop if you can, so you can practise on your own business as we go.', '有的话请带手提电脑，边上课边用你自己的生意练习。')),
             (Z('Can I come with a colleague or a friend?', '可以和同事或朋友一起来吗？'), Z('Yes. The two-person pass is two seats in the same class for one payment.', '可以。二人同行是同一班的两个名额，一次付款。')),
             (Z('Which day should I pick?', '我该选哪一天？'), Z('Either 16 or 17 January, 11am to 4pm. Pick the day that suits you, or come to both days if you like. The price is the same.', '选 1 月 16 日或 17 日都可以，上午 11 点到下午 4 点。选你方便的一天，两天都来也可以，价钱一样。')),
             (Z('Where is the class?', '在哪里上课？'), Z('In Kuala Lumpur. We send the exact venue on WhatsApp once you have joined.', '在吉隆坡。报名后，我们会通过 WhatsApp 发给你确切的上课地点。')),
             (Z('What if the class does not open?', '如果没有开班怎么办？'), Z(f"If no class opens within {M['refund_days']} days of your payment, you get a full refund.",
                                                                       f"付款后 {M['refund_days']} 天内没开班，全额退款。"))]
    return f'''    <section class="kl-sec kl-faq"><div class="kl-w1 kl-fq">{_kl_h(Z('FAQ', '问答'), Z('Questions, answered.', '常见问题'))}{faq_html(items)}</div></section>'''


def kl_body():
    bar = (f'<div class="kl-bar" id="kl-bar" aria-hidden="true"><a class="btn btn-primary" href="#ways">{esc(Z("Reserve your seat", "预留我的名额"))}</a></div>'
           '<script>(function(){var b=document.getElementById("kl-bar"),w=document.getElementById("ways"),h=document.querySelector(".kl-chips");if(!b||!w||!h||!window.IntersectionObserver)return;var a=false,o=false;'
           'function u(){b.classList.toggle("on",a&&!o)}new IntersectionObserver(function(e){a=e[0].boundingClientRect.top<0;u()}).observe(h);new IntersectionObserver(function(e){o=e[0].isIntersecting;u()},{rootMargin:"0px 0px -20% 0px"}).observe(w)})();</script>')
    return '\n\n'.join([kl_hero(), kl_learn(), kl_work(), kl_photos(), kl_details(), kl_order(), kl_faq(), bar])


def kl_page():
    import re as _re
    title = Z('Install AI in Kuala Lumpur, 16 or 17 Jan 2027 | Top Creation Media', '吉隆坡 AI 安装班，2027 年 1 月 16 或 17 日 | Top Creation Media')
    desc = Z('One-day, hands-on AI class in Kuala Lumpur: set up AI websites, Google and Meta ads, video creation, automation and your own AI assistant on your business.',
             '吉隆坡一天 AI 实战班：在你的生意上装好并用起来：AI 网站、Google 和 Meta 广告、视频制作、自动化和专属 AI 助手。')
    h = page(KL_SLUG, title, desc, 'ai', {}, kl_body())
    h = _re.sub(r'  <link rel="(canonical|alternate)"[^>]*>\n', '', h)
    h = h.replace('  <meta name="theme-color"', '  <meta name="robots" content="noindex">\n  <meta name="theme-color"', 1)
    h = h.replace('<script type="application/ld+json">{}</script>\n', '')
    # One thing to do on this page: the header keeps the logo, the language switch and WhatsApp; the footer the company line, Terms and Privacy.
    brand = _re.search(r'<a class="brand".*?</a>', h, _re.S).group(0)
    lang = _re.search(r'<a class="lang".*?</a>', h, _re.S).group(0)
    wab = _re.search(r'<a class="btn btn-primary btn-sm" href="https://wa\.me.*?</a>', h, _re.S).group(0)
    h = _re.sub(r'<header class="nav">.*?</header>', lambda m: f'<header class="nav kl-nav"><div class="nav-in">{brand}<nav class="nav-links" aria-label="Main">{lang}{wab}</nav></div></header>', h, count=1, flags=_re.S)
    foot_ = (f'<footer class="kl-foot"><span>© <span id="year">2026</span> Top Creation Media (202303107067)</span>'
             f'<span><a href="/terms">{esc(Z("Terms", "条款"))}</a> · <a href="/privacy">{esc(Z("Privacy", "隐私"))}</a></span></footer>')
    h = _re.sub(r'<footer class="foot">.*?</footer>\s*<a class="wa-float".*?</a>', lambda m: foot_, h, count=1, flags=_re.S)
    return h
