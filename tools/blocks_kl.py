# Single-purpose order page for the Kuala Lumpur in-person AI class (Malaysia only): /kl-class and /zh/kl-class.
# exec'd by build_site.py after blocks_reseller.py. Unlisted like the reseller pages: noindex, not in the sitemap, not in the nav.
# Sells only the in-person class (RM1,500 for one, RM2,500 for two). Facts (date, hours, 10 students, 30 days) come from
# AI_CLASS and MY.mc, the same place the /ai-classes page reads them. Prices and Stripe links come from MY.mc / MY.pay.
KL_SLUG = 'kl-class'
# Real photos of the January class: add (file under deploy/assets/, alt text, width, height, caption) tuples and the "In the room" section
# appears; while the list is empty the section is hidden. Real photos only: no stock or AI-made pictures.
KL_PHOTOS = []

for _en, _zh in [
    ('In person · Kuala Lumpur', '线下班 · 吉隆坡'), ('/ KL AI class', '/ 吉隆坡 AI 班'),
    ('Learn AI marketing in person, in KL.', '线下面对面，在吉隆坡学 AI 营销。'),
    ('Two days, hands-on, on your own business. Edit videos, build a website, run Meta and Google ads, and set up WhatsApp replies and auto-posting.',
     '两天实战，用你自己的生意来练习：剪视频、建网站、投 Meta 和 Google 广告、设置 WhatsApp 自动回复和自动发帖。'),
    ('Reserve your seat', '预留我的名额'), ('What you will learn', '你会学到什么'),
    ('From', '价格'), ('for two', '两人'),
    ('What you learn', '课程内容'), ('Eight things, all hands-on.', '八件事，全部动手做。'),
    ('AI video editing', 'AI 剪辑'), ('Cut, caption and finish short videos with AI, quickly.', '用 AI 快速剪辑、加字幕、做好短视频。'),
    ('Filming, scripts and hooks', '拍摄、台词和开场钩子'), ('Shoot on your phone and write lines people watch to the end.', '用手机拍摄，写出让人看到最后的台词。'),
    ('IP branding', 'IP 个人品牌'), ('Turn yourself or your shop into a brand people remember.', '把你自己或你的店变成让人记住的品牌。'),
    ('Websites with AI', '用 AI 建网站'), ('Build and publish a website without writing code.', '不用写程序，建好并发布网站。'),
    ('Meta ads', 'Meta 广告'), ('Set up, target and read your Facebook and Instagram ads.', '设置、定位并看懂你的 Facebook 和 Instagram 广告。'),
    ('Google ads', 'Google 广告'), ('Show up when people search for what you sell.', '别人搜索你卖的东西时，让他们找到你。'),
    ('WhatsApp auto-reply', 'WhatsApp 自动回复'), ('Set up replies that answer your customers for you.', '设置自动回复，帮你回答顾客。'),
    ('Social media auto-posting', '社交媒体自动发帖'), ('Plan once, then post on schedule to your accounts.', '一次排好，按时间自动发到你的账号。'),
    ('In the room', '课堂'), ('Our trainer teaching a masterclass.', '我们的导师在上大师班。'), ('Our video studio, where we film.', '我们拍摄用的视频工作室。'),
    ('Photos from the January class go here.', '一月开班的照片会放在这里。'), ('Examples of the work', '作品示例'),('Curriculum', '课程'),('Video editing', '视频剪辑'),('AI posters', 'AI 海报'),('WhatsApp flow', 'WhatsApp 流程'),
    ('Date and place', '日期与地点'), ('Date', '日期'), ('Time', '时间'), ('Place', '地点'), ('Class size', '开班人数'), ('After the class', '上课之后'),
    ('We send the exact venue on WhatsApp once you have joined.', '报名后，我们会通过 WhatsApp 发给你确切的上课地点。'),
    ('Reserve your seat', '预留我的名额'), ('Pick one or two seats, then pay securely.', '选一个或两个名额，然后安全付款。'),
    ('1 person', '1 人'), ('2 people', '2 人'), ('Save RM500', '省 RM500'), ('one payment', '一次付清'),
    ('Join the class', '报名课程'), ('Your name', '你的名字'), ('Your WhatsApp number', '你的 WhatsApp 号码'), ('Your business or industry', '你的生意或行业'),
    ('Total', '总额'), ('Pay {total} securely', '安全付款 {total}'), ('Pay securely', '安全付款'), ('or ask on WhatsApp first', '或先用 WhatsApp 问清楚'),
    ('Stripe asks for your name and phone again at checkout. Card details go to Stripe, never to us.', '付款页面 Stripe 会再问你的名字和电话。卡资料只交给 Stripe，不会经过我们。'),
    ('Top Creation Media, registered in Malaysia (SSM 202303107067). A real person answers on WhatsApp.', 'Top Creation Media，马来西亚注册公司（SSM 202303107067）。WhatsApp 有真人回复。'),
    ('Please add your name and WhatsApp number.', '请填写你的名字和 WhatsApp 号码。'),
    ('Hi, I am {name} ({industry}), WhatsApp {phone}. I would like to join the KL class on 16-17 Jan: {plan}. Please send me the details.',
     '你好，我是 {name}（{industry}），WhatsApp {phone}。我想报名 1 月 16-17 日的吉隆坡班：{plan}。请把详情发给我。'),
    ('Questions, answered.', '常见问题'),
    ('Do I need to know AI or coding?', '我需要懂 AI 或写程序吗？'),
    ('No. Every class starts from zero and is hands-on, on your own business.', '不需要。每堂课都从零开始，全程动手，用你自己的生意来练习。'),
    ('What should I bring?', '我要带什么？'),
    ('Bring a laptop if you can, so you can practise on your own business as we go.', '有的话请带手提电脑，边上课边用你自己的生意练习。'),
    ('Can I come with a colleague or a friend?', '可以和同事或朋友一起来吗？'),
    ('Yes. The two-person pass is two seats in the same class for one payment.', '可以。二人同行是同一班的两个名额，一次付款。'),
    ('Where is the class?', '在哪里上课？'),
    ('In Kuala Lumpur. We send the exact venue on WhatsApp once you have joined.', '在吉隆坡。报名后，我们会通过 WhatsApp 发给你确切的上课地点。'),
]:
    Z(_en, _zh)


def _kl_img(src, alt, w, h, cls=''):
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="/assets/{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy">'


for _en, _zh in [('Create', '创作'), ('Sell', '销售'), ('Automate', '自动化'), ('Reserve a seat', '预留名额'),
                 ('Two days, hands-on.', '两天，全程动手。'), ('Online learning for 3 months after the class.', '上完课后 3 个月线上学习。'),
                 ('Full refund if the class does not open.', '没开班全额退款。'),
                 ('Meta ad results', 'Meta 广告数据'), ('Video editing', '视频剪辑'), ('AI posters', 'AI 海报'), ('WhatsApp flow', 'WhatsApp 流程'),
                 ('Terms', '条款'), ('Privacy', '隐私'), ('FAQ', '问答'), ('16-17 Jan 2027', '2027 年 1 月 16-17 日'),
                 ('Saturday and Sunday', '周六和周日'), ('12pm to 3pm', '12 点到 3 点'), ('each day', '每天'),
                 ('Venue sent on WhatsApp after you join', '报名后用 WhatsApp 发给你确切地点')]:
    Z(_en, _zh)

_KL_ICONS = {
    'edit': '<path d="M5 4l14 8-14 8z"/>',
    'film': '<rect x="3" y="7" width="13" height="10" rx="2"/><path d="M16 11l5-3v8l-5-3"/>',
    'brand': '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
    'web': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
    'meta': '<path d="M4 14V10l11-5v14L4 14zM15 9.5c2 .5 3 1.5 3 2.5s-1 2-3 2.5M7 14l1.5 5"/>',
    'google': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    'wa': '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    'post': '<rect x="3" y="5" width="18" height="15" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 15l2.5 2.5L16 13"/>',
}


def _kl_h(eyebrow, title):
    return f'<div class="kl-hd" data-rv><span class="kl-eb">{esc(eyebrow)}</span><h2>{esc(title)}</h2></div>'


def kl_work():
    """A small collage of real TCM work: Meta results (cropped to the numbers), a video-editing timeline built from a real
    client video, an AI poster and a WhatsApp flow. Only things already on the site."""
    clips = ''.join(f'<i style="background-image:url(/assets/portfolio/short-03.webp);background-position:{x}% 30%;flex:{f}"></i>' for x, f in ((0, 3), (40, 2), (75, 3), (100, 2)))
    bars = ''.join(f'<b style="height:{h}%"></b>' for h in (30, 70, 45, 90, 60, 35, 80, 50, 25, 65, 85, 40, 55, 75, 30, 60, 45, 80, 35, 70))
    edit = (f'<figure class="kl-w kl-w-ed"><div class="kl-tl"><div class="kl-tc">{clips}</div><div class="kl-wv">{bars}</div><span class="kl-pl"></span></div>'
            f'<figcaption>{esc(Z("Video editing", "视频剪辑"))}</figcaption></figure>')
    return (f'<div class="kl-work" data-rv>'
            f'<figure class="kl-w kl-w-meta">{_kl_img("kl/meta-results.webp", "Meta Ads Manager results: conversations, reach and cost per result", 835, 392)}<figcaption>{esc(Z("Meta ad results", "Meta 广告数据"))}</figcaption></figure>'
            f'{edit}'
            f'<figure class="kl-w kl-w-po">{_kl_img("samples/poster-boba-640.webp", "A poster made with AI", 640, 803)}<figcaption>{esc(Z("AI posters", "AI 海报"))}</figcaption></figure>'
            f'<figure class="kl-w kl-w-wa">{_kl_img("samples/flow-wa-640.webp", "A WhatsApp auto-reply flow", 640, 424)}<figcaption>{esc(Z("WhatsApp flow", "WhatsApp 流程"))}</figcaption></figure></div>')


def kl_hero():
    M, c = MY.mc, MY.cur
    chips = [Z('2 days · 12pm to 3pm', '2 天 · 中午 12 点到 3 点'), Z('Kuala Lumpur', '吉隆坡'), Z(f"{c}{M['price']} · two people {c}{M['duo']}", f"{c}{M['price']} · 两人 {c}{M['duo']}")]
    ch = ''.join(f'<span>{esc(x)}</span>' for x in chips)
    return f"""    <section class="kl-hero">
      <div class="kl-hero-in">
        <div class="kl-hero-t">
          <span class="kl-eb rise">{esc(Z('In person · Kuala Lumpur', '线下班 · 吉隆坡'))}</span>
          <h1 class="rise" style="animation-delay:.05s">{esc(Z('Learn AI marketing in person, in KL.', '线下面对面，在吉隆坡学 AI 营销。'))}</h1>
          <p class="rise" style="animation-delay:.12s">{esc(Z('Two days, hands-on, on your own business. Edit videos, build a website, run Meta and Google ads, and set up WhatsApp replies and auto-posting.', '两天实战，用你自己的生意来练习：剪视频、建网站、投 Meta 和 Google 广告、设置 WhatsApp 自动回复和自动发帖。'))}</p>
          <div class="kl-cta rise" style="animation-delay:.2s"><a class="btn btn-primary" href="#ways">{esc(Z('Reserve your seat', '预留我的名额'))}</a><a class="kl-lk" href="#learn">{esc(Z('What you will learn', '你会学到什么'))}<span aria-hidden="true"> &darr;</span></a></div>
          <div class="kl-chips rise" style="animation-delay:.28s">{ch}</div>
        </div>
        {kl_work()}
      </div>
    </section>"""


def kl_learn():
    def ic(k):
        return f'<i class="kl-ic"><svg viewBox="0 0 24 24" aria-hidden="true">{_KL_ICONS[k]}</svg></i>'
    G = [('Create', '创作', [
            ('edit', 'AI video editing', 'AI 剪辑', 'Cut, caption and finish short videos with AI, quickly.', '用 AI 快速剪辑、加字幕、做好短视频。'),
            ('film', 'Filming, scripts and hooks', '拍摄、台词和开场钩子', 'Shoot on your phone and write lines people watch to the end.', '用手机拍摄，写出让人看到最后的台词。'),
            ('brand', 'IP branding', 'IP 个人品牌', 'Turn yourself or your shop into a brand people remember.', '把你自己或你的店变成让人记住的品牌。')]),
         ('Sell', '销售', [
            ('web', 'Websites with AI', '用 AI 建网站', 'Build and publish a website without writing code.', '不用写程序，建好并发布网站。'),
            ('meta', 'Meta ads', 'Meta 广告', 'Set up, target and read your Facebook and Instagram ads.', '设置、定位并看懂你的 Facebook 和 Instagram 广告。'),
            ('google', 'Google ads', 'Google 广告', 'Show up when people search for what you sell.', '别人搜索你卖的东西时，让他们找到你。')]),
         ('Automate', '自动化', [
            ('wa', 'WhatsApp auto-reply', 'WhatsApp 自动回复', 'Set up replies that answer your customers for you.', '设置自动回复，帮你回答顾客。'),
            ('post', 'Social media auto-posting', '社交媒体自动发帖', 'Plan once, then post on schedule to your accounts.', '一次排好，按时间自动发到你的账号。')])]
    out = ''
    for n, (g, gz, rows) in enumerate(G, 1):
        li = ''.join(f'<li>{ic(k)}<div><b>{esc(Z(t, tz))}</b><span>{esc(Z(d, dz))}</span></div></li>' for k, t, tz, d, dz in rows)
        out += f'<div class="kl-g" data-rv><h3><em>0{n}</em>{esc(Z(g, gz))}</h3><ul>{li}</ul></div>'
    return f'''    <section class="kl-sec" id="learn">
      <div class="kl-w1">
        {_kl_h(Z('Curriculum', '课程'), Z('What you learn', '课程内容'))}
        <div class="kl-groups">{out}</div>
      </div>
    </section>'''


def kl_photos():
    """Hidden until KL_PHOTOS has real photos of the class."""
    if not KL_PHOTOS:
        return ''
    figs = ''.join(f'<figure data-rv>{_kl_img(f, a, w, h)}<figcaption>{esc(c)}</figcaption></figure>' for f, a, w, h, c in KL_PHOTOS)
    return f'''    <section class="kl-sec kl-pics"><div class="kl-w1">{_kl_h(Z('In the room', '课堂'), Z('In the room', '课堂'))}<div class="kl-photos">{figs}</div></div></section>'''


def kl_details():
    M, C = MY.mc, AI_CLASS
    big = [(Z('Date', '日期'), Z('16-17 Jan 2027', '2027 年 1 月 16-17 日'), Z('Saturday and Sunday', '周六和周日')),
           (Z('Time', '时间'), Z('12pm to 3pm', '12 点到 3 点'), Z('each day', '每天')),
           (Z('Place', '地点'), Z(C['place'], C['place_zh']), Z('Venue sent on WhatsApp after you join', '报名后用 WhatsApp 发给你确切地点'))]
    b = ''.join(f'<div class="kl-bg" data-rv><small>{esc(k)}</small><b>{esc(v)}</b><span>{esc(x)}</span></div>' for k, v, x in big)
    notes = [Z(f"The class opens at {M['min_n']} students. If no class opens within {M['refund_days']} days of your payment, you get a full refund.",
               f"满 {M['min_n']} 人开班。付款后 {M['refund_days']} 天内没开班，全额退款。"),
             Z(f"After the class: {M['months']} months of online learning with every course, and a monthly livestream just for Masterclass students.",
               f"上完课后：{M['months']} 个月线上学习，全部课程都可以看，另外每月一场大师班学员专属直播。")]
    nl = ''.join(f'<li>{esc(x)}</li>' for x in notes)
    return f'''    <section class="kl-band">
      <div class="kl-w1"><div class="kl-bigs">{b}</div><ul class="kl-nts" data-rv>{nl}</ul></div>
    </section>'''


def kl_order():
    M, c = MY.mc, MY.cur
    t = lambda en, zh: esc(Z(en, zh))
    hid = ''.join(f'<span class="kl-{k}" hidden>{v}</span>' for k, v in [
        ('b', t('Pay {total} securely', '安全付款 {total}')), ('e', t('Please add your name and WhatsApp number.', '请填写你的名字和 WhatsApp 号码。')),
        ('w', t('Hi, I am {name} ({industry}), WhatsApp {phone}. I would like to join the KL class on 16-17 Jan: {plan}. Please send me the details.',
                '你好，我是 {name}（{industry}），WhatsApp {phone}。我想报名 1 月 16-17 日的吉隆坡班：{plan}。请把详情发给我。')),
        ('p1', t('1 person', '1 人')), ('p2', t('2 people', '2 人'))])
    cfg = (f'data-cur="{c}" data-p1="{M["price"]}" data-p2="{M["duo"]}" data-l1="{esc(MY.pay["mc"])}" data-l2="{esc(MY.pay["mc_duo"])}" data-wa="https://wa.me/{PHONE}"')
    js = """(function(){var f=document.getElementById('kl-form');if(!f)return;var $=function(s){return f.querySelector(s)},tx=function(c){return $('.kl-'+c).textContent},er=$('.kl-er');
function pp(){return f.pp.value}function price(){return f.dataset['p'+pp()]}
function st(){$('.kl-tot').innerHTML='<b>'+f.dataset.cur+price()+'</b>';$('.kl-go').textContent=tx('b').replace('{total}',f.dataset.cur+price())}
f.querySelectorAll('input[name=pp]').forEach(function(i){i.addEventListener('change',st)});st();
function trk(n,d){try{if(window.gtag)gtag('event',n,d);if(window.fbq)fbq('trackCustom',n)}catch(x){}}
f.addEventListener('submit',function(e){e.preventDefault();trk('kl_class_checkout',{people:pp()});window.open(f.dataset['l'+pp()],'_blank','noopener')});
$('.kl-wa').addEventListener('click',function(){var n=f.n.value.trim(),ph=f.ph.value.trim();er.hidden=true;if(!n||!ph){er.textContent=tx('e');er.hidden=false;(n?f.ph:f.n).focus();return}
var m=tx('w').replace('{name}',n).replace('{industry}',f.i.value.trim()||'-').replace('{phone}',ph).replace('{plan}',tx('p'+pp()));trk('kl_class_whatsapp',{people:pp()});window.open(f.dataset.wa+'?text='+encodeURIComponent(m),'_blank','noopener')});})();"""
    pts = ''.join(f'<li>{t(a, b)}</li>' for a, b in [('Two days, hands-on.', '两天，全程动手。'), ('Online learning for 3 months after the class.', '上完课后 3 个月线上学习。'), ('Full refund if the class does not open.', '没开班全额退款。')])
    return f'''    <section class="kl-sec kl-ord" id="ways">
      <div class="kl-w1 kl-ordg">
        <div class="kl-ordt" data-rv>{_kl_h(Z('Reserve a seat', '预留名额'), Z('Reserve your seat', '预留我的名额'))}<p>{t('Pick one or two seats, then pay securely.', '选一个或两个名额，然后安全付款。')}</p><ul>{pts}</ul></div>
        <form class="kl-f" id="kl-form" data-rv {cfg} novalidate>
          {hid}
          <div class="kl-pk">
            <label class="kl-pc"><input type="radio" name="pp" value="1" checked><span><em>{t('1 person', '1 人')}</em><b>{c}{M['price']}</b><small>{t('one payment', '一次付清')}</small></span></label>
            <label class="kl-pc kl-best"><input type="radio" name="pp" value="2"><span><em>{t('2 people', '2 人')}</em><b>{c}{M['duo']}</b><small>{t(f"Save {c}{M['duo_save']}", f"省 {c}{M['duo_save']}")}</small></span></label>
          </div>
          <label>{t('Your name', '你的名字')}<input name="n" autocomplete="name" maxlength="60"></label>
          <label>{t('Your WhatsApp number', '你的 WhatsApp 号码')}<input name="ph" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" placeholder="01x-xxx xxxx"></label>
          <label>{t('Your business or industry', '你的生意或行业')}<input name="i" maxlength="60"></label>
          <div class="kl-t"><span>{t('Total', '总额')}</span><span class="kl-tot"></span></div>
          <button class="btn btn-primary btn-lg kl-go" type="submit"></button>
          <p class="kl-er" hidden></p>
          <p class="kl-n">{t('Stripe asks for your name and phone again at checkout. Card details go to Stripe, never to us.', '付款页面 Stripe 会再问你的名字和电话。卡资料只交给 Stripe，不会经过我们。')}</p>
          <button class="kl-wa btn-ask" type="button">{t('or ask on WhatsApp first', '或先用 WhatsApp 问清楚')}</button>
        </form>
        <script>{js}</script>
      </div>
    </section>'''


def kl_faq():
    M = MY.mc
    items = [(Z('Do I need to know AI or coding?', '我需要懂 AI 或写程序吗？'), Z('No. Every class starts from zero and is hands-on, on your own business.', '不需要。每堂课都从零开始，全程动手，用你自己的生意来练习。')),
             (Z('What should I bring?', '我要带什么？'), Z('Bring a laptop if you can, so you can practise on your own business as we go.', '有的话请带手提电脑，边上课边用你自己的生意练习。')),
             (Z('Can I come with a colleague or a friend?', '可以和同事或朋友一起来吗？'), Z('Yes. The two-person pass is two seats in the same class for one payment.', '可以。二人同行是同一班的两个名额，一次付款。')),
             (Z('Where is the class?', '在哪里上课？'), Z('In Kuala Lumpur. We send the exact venue on WhatsApp once you have joined.', '在吉隆坡。报名后，我们会通过 WhatsApp 发给你确切的上课地点。')),
             (Z('What if the class does not open?', '如果没有开班怎么办？'), Z(f"The class opens at {M['min_n']} students. If no class opens within {M['refund_days']} days of your payment, you get a full refund.",
                                                                       f"满 {M['min_n']} 人开班。付款后 {M['refund_days']} 天内没开班，全额退款。"))]
    return f'''    <section class="kl-sec kl-faq"><div class="kl-w1 kl-fq">{_kl_h(Z('FAQ', '问答'), Z('Questions, answered.', '常见问题'))}{faq_html(items)}</div></section>'''


def kl_body():
    bar = (f'<div class="kl-bar" id="kl-bar" aria-hidden="true"><a class="btn btn-primary" href="#ways">{esc(Z("Reserve your seat", "预留我的名额"))}</a></div>'
           '<script>(function(){var b=document.getElementById("kl-bar"),w=document.getElementById("ways"),h=document.querySelector(".kl-chips");if(!b||!w||!h||!window.IntersectionObserver)return;var a=false,o=false;'
           'function u(){b.classList.toggle("on",a&&!o)}new IntersectionObserver(function(e){a=e[0].boundingClientRect.top<0;u()}).observe(h);new IntersectionObserver(function(e){o=e[0].isIntersecting;u()},{rootMargin:"0px 0px -20% 0px"}).observe(w)})();</script>')
    return '\n\n'.join([kl_hero(), kl_learn(), kl_photos(), kl_details(), kl_order(), kl_faq(), bar])


def kl_page():
    import re as _re
    title = Z('AI Class in Kuala Lumpur, 16-17 Jan 2027 | Top Creation Media', '吉隆坡 AI 线下班，2027 年 1 月 16-17 日 | Top Creation Media')
    desc = Z('Two-day, hands-on AI marketing class in Kuala Lumpur: AI video editing, websites, Meta and Google ads, WhatsApp auto-reply and auto-posting.',
             '吉隆坡两天 AI 营销实战班：AI 剪辑、建网站、Meta 和 Google 广告、WhatsApp 自动回复和自动发帖。')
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
