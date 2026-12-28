# Single-purpose order page for the Kuala Lumpur in-person AI class (Malaysia only): /kl-class and /zh/kl-class.
# exec'd by build_site.py after blocks_reseller.py. Unlisted like the reseller pages: noindex, not in the sitemap, not in the nav.
# 2026-12-28 (owner): sells AI Academy Yearly (everything included); 16 or 17 January is the member's first hands-on class. The
# single RM1,500 class and the two-person price are gone. Price from MY.acad, Stripe link from MY.pay['acad_y'] (WhatsApp while pending).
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
    A, c = MY.acad, MY.cur
    chips = [Z('16 or 17 Jan · 11am to 4pm', '1 月 16 或 17 日 · 上午 11 点到下午 4 点'), Z('Kuala Lumpur', '吉隆坡'), Z(f"First year {c}{A['ytotal']}, everything included", f"第一年 {c}{A['ytotal']}，全部都包")]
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
    """What students set up: five tiles of one size. Photos: Topview pictures with the screen contents placed in afterwards (labelled as
    examples). Ads tiles: real numbers from TCM's own ad accounts, laid out to be read on a phone. Never put invented results here.
    Meta (checked 25 Dec 2026): one food campaign, 16 Oct to 9 Nov 2026, 50 WhatsApp conversations for RM363.54; one traffic campaign,
    211 link clicks for RM84.18. Google: search campaign for the class, 115 impressions, 21 clicks, RM78.42."""

    def pic(f, alt, w, h, small='', cls=''):
        p = f'/assets/kl/{f}'
        ss = f' srcset="{p}-{small}.webp {small}w, {p}.webp {w}w" sizes="(min-width:760px) 350px, 92vw"' if small else ''
        return f'<img{cls} src="{p}.webp"{ss} width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy" decoding="async">'

    def tile(f, alt, cap, w, h, small=''):
        # The Chinese page is made from the English one, so a picture with words in it comes in both languages and site.css shows one.
        img = pic(f, alt, w, h, small) if isinstance(f, str) else ''.join(pic(x, alt, w, h, small, f' class="kl-l{i}"') for i, x in enumerate(f))
        return f'<figure class="kl-w">{img}<figcaption>{esc(cap)}</figcaption></figure>'
    def ads(cls, ic, name, a, b, chart, foot):
        n = lambda x, k: f'<div class="{k}"><b>{x[0]}</b><span>{esc(x[1])}</span></div>'
        return (f'<figure class="kl-w kl-w-ad {cls}"><div class="kl-ad-h"><img src="/assets/kl/{ic}.svg" alt="" width="18" height="18"><b>{esc(name)}</b><em>{esc(Z("Real results", "真实成绩"))}</em></div>'
                f'<div class="kl-ad-n">{n(a, "kl-n1")}{n(b, "kl-n2")}</div>{chart}<figcaption>{esc(foot)}</figcaption></figure>')
    day = (2, 3, 0, 4, 3, 0, 2, 1, 0, 2, 2, 2, 1, 2, 4, 2, 2, 2, 2, 3, 4, 2, 0, 3, 2)   # conversations per day, 16 Oct to 9 Nov 2026
    pts = [(round(i * 300 / len(day), 1), round(56 - sum(day[:i]) * 52 / sum(day), 1)) for i in range(len(day) + 1)]
    line = ' '.join(f'{x},{y}' for x, y in pts)
    grow = (f'<svg class="kl-ad-g" viewBox="0 0 300 60" preserveAspectRatio="none" role="img" aria-label="{esc(Z("WhatsApp chats adding up from 0 to 50 in 25 days", "WhatsApp 对话在 25 天里从 0 累积到 50 个"))}">'
            f'<polygon points="0,60 {line} 300,60"/><polyline points="{line}" vector-effect="non-scaling-stroke"/></svg>')
    bars = ''.join(f'<p><span>{esc(t)}</span><i style="width:{w}%"></i><b>{v}</b></p>' for t, v, w in ((Z('Shown', '广告显示'), 115, 58), (Z('Clicks', '点击'), 21, 10.6)))
    tiles = (tile(('photo-tea-en', 'photo-tea-zh'), Z('Shop owner drinks tea while AI edits the video', '店主喝茶，AI 自动剪视频'), Z('You drink tea, AI edits in CapCut (example)', '你喝茶，AI 用 CapCut 剪片（示范）'), 1500, 1000, '750')
             + tile('photo-site', Z('Sample restaurant website on a laptop', '电脑上的餐厅网站样本'), Z('Website (sample)', '网站（样本）'), 1500, 1000, '750')
             + tile(('photo-wa-en', 'photo-wa-zh'), Z('Phone showing an AI reply to a WhatsApp customer', '手机上 AI 回复 WhatsApp 客人'), Z('WhatsApp AI reply (example)', 'WhatsApp AI 回复（示范）'), 1500, 1000, '750')
             + ads('kl-ad-m', 'ai-meta', Z('Meta Ads', 'Meta 广告'), ('50', Z('WhatsApp chats', '个 WhatsApp 对话')), ('RM7.27', Z('per chat', '每个对话')), grow,
                   Z('A food ad we ran, 25 days. Results differ for each business.', '我们跑的美食广告，25 天。每个生意成绩不同。'))
             + ads('kl-ad-gg', 'ai-google', Z('Google Ads', 'Google 广告'), ('18.26%', Z('click rate', '点击率')), ('RM3.73', Z('per click', '每次点击')), f'<div class="kl-ad-b">{bars}</div>',
                   Z('Our own class ad. Results differ for each business.', '我们自己的课程广告。每个生意成绩不同。')))
    return (f'<section class="kl-sec kl-ws"><div class="kl-w1">{_kl_h(Z("What you will set up", "你会做出来的东西"), Z("From ads to websites to auto-replies", "从广告、网站到自动回复"))}<div class="kl-work" data-rv>{tiles}</div></div></section>')


def kl_photos():
    """Hidden until KL_PHOTOS has real photos of the class."""
    if not KL_PHOTOS:
        return ''
    figs = ''.join(f'<figure data-rv>{_kl_img(f, a, w, h)}<figcaption>{esc(c)}</figcaption></figure>' for f, a, w, h, c in KL_PHOTOS)
    return f'''    <section class="kl-sec kl-pics"><div class="kl-w1">{_kl_h(Z('In the room', '课堂'), Z('In the room', '课堂'))}<div class="kl-photos">{figs}</div></div></section>'''


def kl_details():
    C = AI_CLASS
    big = [(Z('Date', '日期'), Z('16 or 17 Jan 2027', '2027 年 1 月 16 或 17 日'), Z('Saturday or Sunday. Come to both if you like.', '周六或周日，两天都来也可以')),
           (Z('Time', '时间'), Z('11am to 4pm', '上午 11 点到下午 4 点'), Z('each day', '每天')),
           (Z('Place', '地点'), Z(C['place'], C['place_zh']), Z('Venue sent on WhatsApp after you join', '报名后用 WhatsApp 发给你确切地点'))]
    b = ''.join(f'<div class="kl-bg" data-rv><small>{esc(k)}</small><b>{esc(v)}</b><span>{esc(x)}</span></div>' for k, v, x in big)
    note = Z('This is your first hands-on class. After it you keep learning for the whole year: every online course, a hands-on class in Kuala Lumpur and a livestream every month, and every system.', '这是你的第一场线下实操。之后整年继续学：全部线上课程、每个月一场吉隆坡线下实操和一场直播，还有全部系统。')
    return f'''    <section class="kl-band">
      <div class="kl-w1"><div class="kl-bigs">{b}</div><p class="kl-nts" data-rv>{esc(note)}</p></div>
    </section>'''


def kl_order():
    A, c, pay = MY.acad, MY.cur, MY.pay.get('acad_y', '')
    t = lambda en, zh: esc(Z(en, zh))
    hid = ''.join(f'<span class="kl-{k}" hidden>{v}</span>' for k, v in [
        ('b', t('Pay {total} securely', '安全付款 {total}') if pay else t('Join on WhatsApp', '用 WhatsApp 报名')), ('e', t('Please add your name and a full WhatsApp number.', '请填写你的名字和完整的 WhatsApp 号码。')),
        ('w', t('Hi, I am {name} ({industry}), WhatsApp {phone}. I would like to join AI Academy Yearly ({plan}). My first class: {day}. Please send me the details.',
                '你好，我是 {name}（{industry}），WhatsApp {phone}。我想报名 AI 学院年付（{plan}），第一场线下课：{day}。请把详情发给我。')),
        ('p1', t(f"{c}{A['ytotal']} for the first year", f"第一年 {c}{A['ytotal']}")), ('d16', t('16 Jan (Sat)', '1 月 16 日（周六）')), ('d17', t('17 Jan (Sun)', '1 月 17 日（周日）')), ('d0', t('both days', '两天都来'))])
    cfg = (f'data-cur="{c}" data-p="{A["ytotal"]}" data-l="{esc(pay)}" data-wa="https://wa.me/{PHONE}"')
    js = """(function(){var f=document.getElementById('kl-form');if(!f)return;var $=function(s){return f.querySelector(s)},tx=function(c){return $('.kl-'+c).textContent},er=$('.kl-er');
function price(){return f.dataset.p}
function st(){$('.kl-tot').innerHTML='<b>'+f.dataset.cur+price()+'</b>';$('.kl-go').textContent=tx('b').replace('{total}',f.dataset.cur+price())}
st();
function trk(n,d){try{if(window.gtag)gtag('event',n,d);if(window.fbq)fbq('trackCustom',n)}catch(x){}}
function ok(){var n=f.n.value.trim(),d=f.ph.value.replace(/\\D/g,'');er.hidden=true;if(n&&d.length>8)return true;er.textContent=tx('e');er.hidden=false;(n?f.ph:f.n).focus();return false}
f.addEventListener('submit',function(e){e.preventDefault();if(!f.dataset.l){ask();return}if(!ok())return;var u=f.dataset.l,now=Date.now();trk('kl_class_checkout',{});
try{if(window.gtag)gtag('event','begin_checkout',{currency:'MYR',value:+price().replace(',','')});if(window.fbq)fbq('track','InitiateCheckout')}catch(x){}
try{localStorage.setItem('tcm-cur',JSON.stringify({c:'MYR',t:now}));localStorage.setItem('tcm-kl',JSON.stringify({n:f.n.value.trim(),i:f.i.value.trim(),d:f.dy.value,p:'1',z:/^zh/.test(document.documentElement.lang)?1:0,t:now}))}catch(x){}
setTimeout(function(){location.href=u},250)});
function ask(){if(!ok())return;var n=f.n.value.trim(),ph=f.ph.value.trim();
var m=tx('w').replace('{name}',n).replace('{industry}',f.i.value.trim()||'-').replace('{phone}',ph).replace('{plan}',tx('p1')).replace('{day}',tx('d'+f.dy.value));trk('kl_class_whatsapp',{});window.open(f.dataset.wa+'?text='+encodeURIComponent(m),'_blank','noopener')}
$('.kl-wa').addEventListener('click',ask);})();"""
    inc = ''.join(f'<div class="yr-g"><h4>{esc(h)}</h4><ul>' + ''.join(f'<li>{esc(x)}</li>' for x in rows) + '</ul></div>' for h, rows in year_inc(MY))
    note = (t('After payment, tap the WhatsApp button to send us your day. Stripe asks for your name and phone again at checkout. Card details go to Stripe, never to us.', '付款后按 WhatsApp 按钮，把你选的日期发给我们。付款页面 Stripe 会再问你的名字和电话。卡资料只交给 Stripe，不会经过我们。') if pay else
            t('We arrange the payment with you on WhatsApp.', '我们会在 WhatsApp 和你安排付款。'))
    return f'''    <section class="kl-sec kl-ord" id="ways">
      <div class="kl-w1">
        {_kl_h(Z('Join for the year', '报名年付'), Z('One plan. Everything is included.', '一个配套，全部都包。'))}
        <form class="kl-f" id="kl-form" data-rv {cfg} novalidate>
          {hid}
          <div class="kl-yr">
            <div class="kl-yp"><em>{t(f"First {A['first']} members", f"首 {A['first']} 位")}</em>{year_price(MY)}</div>
            <div class="kl-yi">{inc}</div>
          </div>
          <div class="kl-dy"><span>{t('Your first hands-on class: which day?', '第一场线下实操，你来哪一天？')}</span>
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
            <div class="kl-t"><span>{t('First year', '第一年')}</span><span class="kl-tot"></span></div>
            <button class="btn btn-primary btn-lg kl-go" type="submit"></button>
            <button class="kl-wa btn-ask" type="button">{t('or ask on WhatsApp first', '或先用 WhatsApp 问清楚')}</button>
          </div>
          <p class="kl-er" hidden></p>
          <p class="kl-n">{note}</p>
          <p class="kl-n">{esc(year_fine(MY))}</p>
        </form>
        <script>{js}</script>
      </div>
    </section>'''


def kl_faq():
    A, c = MY.acad, MY.cur
    items = [(Z('What does the price include?', '价钱包含什么？'), Z(f"Everything for one year: the hands-on classes, every online course, a monthly livestream, Scan Buddy, the marketing guide and updates. Chat Buddy and Client Buddy are included once they open. From the second year it is {c}{A['renew']} a year.", f"一年全部都包：线下实操、全部线上课程、每月直播、Scan Buddy、Marketing Guide 和更新。Chat Buddy 和 Client Buddy 开放后也包含在内。第二年起每年 {c}{A['renew']}。")),
             (Z('Do I need to know AI or coding?', '我需要懂 AI 或写程序吗？'), Z('No. Every class starts from zero and is hands-on, on your own business.', '不需要。每堂课都从零开始，全程动手，用你自己的生意来练习。')),
             (Z('What should I bring?', '我要带什么？'), Z('Bring a laptop if you can, so you can practise on your own business as we go.', '有的话请带手提电脑，边上课边用你自己的生意练习。')),
             (Z('Can I come with a colleague or a friend?', '可以和同事或朋友一起来吗？'), Z('Yes. The yearly plan is for one person, so each of you joins with your own plan.', '可以。年付是一人使用，所以每人各报一个。')),
             (Z('Which day should I pick?', '我该选哪一天？'), Z('Either 16 or 17 January, 11am to 4pm. Pick the day that suits you, or come to both. If you cannot make it, book a later monthly class instead.', '选 1 月 16 日或 17 日都可以，上午 11 点到下午 4 点。选你方便的一天，两天都来也可以。如果都来不了，可以订之后每个月的线下实操。')),
             (Z('Where is the class?', '在哪里上课？'), Z('In Kuala Lumpur. We send the exact venue on WhatsApp once you have joined.', '在吉隆坡。报名后，我们会通过 WhatsApp 发给你确切的上课地点。')),
             (Z('What if the class does not open?', '如果没有开班怎么办？'), Z(f"If no class opens within 30 days of your payment, you get a full refund.",
                                                                       f"付款后 30 天内没开班，全额退款。"))]
    return f'''    <section class="kl-sec kl-faq"><div class="kl-w1 kl-fq">{_kl_h(Z('FAQ', '问答'), Z('Questions, answered.', '常见问题'))}{faq_html(items)}</div></section>'''


def kl_body():
    bar = (f'<div class="kl-bar" id="kl-bar" aria-hidden="true"><a class="btn btn-primary" href="#ways">{esc(Z("Reserve your seat", "预留我的名额"))}</a></div>'
           '<script>(function(){var b=document.getElementById("kl-bar"),w=document.getElementById("ways"),h=document.querySelector(".kl-chips");if(!b||!w||!h||!window.IntersectionObserver)return;var a=false,o=false;'
           'function u(){b.classList.toggle("on",a&&!o)}new IntersectionObserver(function(e){a=e[0].boundingClientRect.top<0;u()}).observe(h);new IntersectionObserver(function(e){o=e[0].isIntersecting;u()},{rootMargin:"0px 0px -20% 0px"}).observe(w)})();</script>')
    return '\n\n'.join([kl_hero(), kl_learn(), kl_work(), kl_photos(), kl_details(), kl_order(), kl_faq(), bar])


def kl_page():
    import re as _re
    title = Z('Install AI in Kuala Lumpur, 16 or 17 Jan 2027 | Top Creation Media', '吉隆坡 AI 安装班，2027 年 1 月 16 或 17 日 | Top Creation Media')
    desc = Z('Hands-on AI class in Kuala Lumpur, then a full year of AI Academy: set up AI websites, Google and Meta ads, video creation, automation and your own AI assistant on your business.', '吉隆坡 AI 实战班，加整年 AI 学院：在你的生意上装好并用起来：AI 网站、Google 和 Meta 广告、视频制作、自动化和专属 AI 助手。')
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
