# Scan Buddy in Bahasa Melayu (/ms/scan-buddy). exec'd inside build_site.py after blocks_sb.py.
# The site has no full /ms mirror: this one page is written directly in Malay here (no Z(), so
# nothing goes into the Chinese dictionary) and written to deploy/ms/scan-buddy.html by
# ms_scan_buddy_page(). build_zh only reads deploy/*.html and deploy/insights/*.html, so it never
# touches deploy/ms/. Prices and payment links come from SB and PAY (blocks_v2.py).

MS_SLUG = 'ms/scan-buddy'
MS_TITLE = 'Kod QR Ulasan Google | Scan Buddy oleh Top Creation Media'
MS_DESC = ('Kod QR ulasan Google untuk kedai di Malaysia. Satu kod QR Scan Buddy: ulasan tulen, lebih ramai pengikut '
           'dan kad cop keahlian. RM99 sebulan. Mula hari ini.')
MS_WA = 'Hai, saya nak tahu lebih lanjut tentang Scan Buddy.'
MS_PER_DAY = f"{SB['m'] / 30:.2f}"
MS_PER_MONTH_Y = round(SB['y'] / 12)


def _ms_shot(name, alt, eager=False):
    """English screenshot only (the customer page itself also runs in Bahasa Melayu)."""
    return (f'<img src="/assets/sb/sb-ui-{name}-en.webp?v={SHOT_V}" alt="{esc(alt)}" width="780" height="1560" '
            f'loading="{"eager" if eager else "lazy"}" decoding="async">')


MS_DEFINE = ('Scan Buddy ialah kod QR untuk ulasan, pengikut dan keahlian bagi kedai di Malaysia, dibangunkan oleh '
             'Top Creation Media. Pelanggan imbas satu kod QR di kaunter atau di meja, tekan jawapan kepada 5 soalan '
             'ringkas, dan AI sediakan draf hantaran dalam kata-kata mereka sendiri, sama ada dalam Bahasa Melayu, '
             'English atau Cina. Pelanggan sendiri yang siarkan di Google, Facebook, Dianping atau Xiaohongshu. Di '
             'halaman yang sama, mereka boleh follow Facebook, Instagram, TikTok dan Xiaohongshu anda serta sertai '
             'kad cop digital anda, tanpa perlu muat turun sebarang app.')

# Three steps: (image kind, image name, title, one short line, alt). The same three are the HowTo in JSON-LD.
MS_STEPS = [
    ('poster', '', 'Imbas kod QR', 'Guna kamera telefon. Tak perlu app.', 'Poster QR Scan Buddy yang diimbas pelanggan'),
    ('shot', 'questions', 'Tekan beberapa jawapan', 'AI sediakan draf ulasan dalam kata-kata mereka.', 'Pelanggan menjawab dengan menekan pilihan'),
    ('shot', 'draft', 'Mereka siarkan sendiri', 'Kemudian follow anda dan sertai kad cop.', 'Draf ulasan yang ditulis AI dengan butang salin'),
]

MS_GET = [
    ('star', 'Ulasan Google dan Facebook'), ('pen', 'Hantaran Xiaohongshu dan Dianping'), ('users', 'Butang follow satu tekan'),
    ('coins', 'Kad cop, tanpa app'), ('cake', 'Hadiah hari jadi dan baucar'), ('calendar', 'Kempen kedai'),
    ('megaphone', 'Maklum balas peribadi'), ('sparkles', 'AI tulis draf dalam 4 bahasa'), ('qr', '30 poster QR rekaan pereka'),
    ('layers', '100 templat foto Xiaohongshu'), ('gift', 'Poster perayaan'), ('target', 'Kod QR staf dan papan pendahulu'),
]

# Bonus pelan tahunan: the same bonuses as sb_bonus_text() in blocks_v2.py, in Malay. No boost budget is named.
MS_BONUS = dict(
    all='Semua dalam pelan Bulanan', best='Paling berbaloi', h='Bonus pelan tahunan',
    items=[('chat', 'Komuniti WhatsApp ahli tahunan', 'Tahu ciri baharu lebih awal dan dijemput ke siaran langsung kami.'),
           ('live', 'Sesi latihan secara langsung', 'Panduan siaran langsung untuk guna Scan Buddy dengan lebih berkesan.'),
           ('stand', '5 stand QR meja, percuma', 'Direka untuk industri anda, sedia diletakkan di meja dan kaunter.'),
           ('video', 'Penggambaran video kedai profesional, percuma', 'Video menegak 30–60 saat, dirakam dalam masa 1 bulan selepas pembayaran. Percuma di lokasi untuk KL dan Selangor; kawasan lain mengikut perbincangan.'),
           ('megaphone', 'Promosi video percuma', 'TCM siarkan dan boost video kedai anda di Facebook, Instagram dan TikTok TCM.')],
    note='Untuk pelan tahunan sahaja. Promosi membantu lebih ramai orang nampak kedai anda; tontonan dan jualan tidak dijamin.',
    pk='Pelan tahunan sahaja', sh='Percuma dengan pelan tahunan: *5 stand QR meja*',
    ss='Direka untuk industri anda: kecantikan, F&B, servis kereta, urut atau runcit.',
    stands=[('food', 'F&B', 'Sampel stand QR meja Scan Buddy untuk restoran, di atas meja makan di sebelah semangkuk mi dan teh ais'),
            ('beauty', 'Kecantikan', 'Sampel stand QR meja Scan Buddy untuk salun kecantikan, di atas kaunter marmar di sebelah bunga merah jambu'),
            ('auto', 'Servis kereta', 'Sampel stand QR meja Scan Buddy untuk bengkel kereta, di atas kaunter servis di sebelah kunci kereta'),
            ('spa', 'Urut', 'Sampel stand QR meja Scan Buddy untuk kedai urut dan spa, di atas kaunter kayu di sebelah tuala bergulung'),
            ('retail', 'Runcit', 'Sampel stand QR meja Scan Buddy untuk kedai runcit, di atas kaunter juruwang di sebelah beg kertas')],
    gal='Sampel stand untuk lima industri',
    cap='Sampel memaparkan logo Scan Buddy. Stand sebenar membawa kod QR kedai anda sendiri.',
    sv=('12 bulan pelan Bulanan', 'Tahunan', lambda amt: 'Anda jimat ' + amt + ' setiap tahun'))

MS_FAQ = [
    ('Apa itu Scan Buddy?',
     'Scan Buddy ialah kod QR ulasan, pengikut dan keahlian untuk kedai di Malaysia. Pelanggan imbas, tekan jawapan kepada 5 soalan ringkas, dan AI sediakan draf dalam kata-kata mereka sendiri untuk mereka siarkan di Google, Facebook, Dianping atau Xiaohongshu. Halaman yang sama ada butang follow dan kad cop keahlian tanpa app.'),
    ('Macam mana nak dapat lebih banyak ulasan Google untuk kedai saya?',
     'Ajak setiap pelanggan pada masa yang sesuai, dan pastikan prosesnya kurang dari seminit. Ramai pelanggan yang puas hati tak tinggalkan ulasan cuma sebab rasa leceh. Kod QR di kaunter, ajakan ringkas daripada staf dan draf siap dalam kata-kata pelanggan sendiri menghapuskan rasa leceh itu.'),
    ('Boleh ke saya minta pelanggan tulis ulasan Google?',
     'Boleh. Google membenarkan perniagaan meminta ulasan daripada pelanggan. Ajak semua pelanggan dengan cara yang sama, jangan beri apa-apa sebagai balasan, dan jangan pilih hanya pelanggan yang anda jangka akan puas hati.'),
    ('Boleh saya beri diskaun atau hadiah untuk ulasan Google?',
     'Tidak boleh. Polisi Google tidak membenarkan wang, diskaun, barang percuma atau sebarang insentif sebagai balasan untuk ulasan, dan ulasan yang melanggar peraturan boleh dipadam. Sebab itu Scan Buddy tidak pernah kaitkan ganjaran dengan ulasan: cop, hadiah hari jadi dan baucar adalah untuk kunjungan, bukan untuk menyiarkan ulasan.'),
    ('Pelanggan perlu muat turun app ke?',
     'Tidak. Kamera telefon apa pun boleh imbas kod itu dan halaman terus dibuka di pelayar. Kad cop keahlian juga berfungsi di pelayar, tanpa perlu pasang apa-apa.'),
    ('Platform apa yang disokong?',
     'Ulasan Google, ulasan Facebook, Dianping dan Xiaohongshu, Shopee (untuk pelanggan yang membeli di kedai Shopee anda), Lemon8, Threads, TikTok serta pembuat imej Instagram Story. Xiaohongshu, Lemon8, Threads dan Instagram Story boleh disiarkan dengan satu ketikan; untuk Google, Facebook, Dianping, Shopee dan TikTok, teks disalin dan app dibuka kerana platform itu tidak benarkan teks diisi awal. Butang follow untuk Facebook, Instagram, Xiaohongshu, TikTok, Threads dan Lemon8.'),
    ('Boleh Scan Buddy bantu media sosial kedai saya sendiri?',
     'Boleh. Ia sediakan poster perayaan dengan nama kedai dan kod QR anda, tulis hantaran Facebook dan Instagram bulanan daripada pilihan yang paling banyak ditekan pelanggan, serta beri templat nota Xiaohongshu dan kad kongsi WhatsApp. Anda tekan salin dan siarkan sendiri; tiada apa disiarkan secara automatik.'),
    ('Bahasa apa yang disokong?',
     'Halaman pelanggan ada dalam Bahasa Melayu, English, Cina Ringkas dan Cina Tradisional, dan AI tulis draf dalam bahasa yang pelanggan pilih. Papan pemuka peniaga dalam English atau Cina.'),
    ('Adakah Scan Buddy tulis ulasan palsu atau siarkan bagi pihak pelanggan?',
     'Tidak. Pelanggan sentiasa siarkan sendiri, menggunakan akaun mereka sendiri. AI hanya menulis berdasarkan apa yang pelanggan pilih dan taip, tidak menambah butiran yang mereka tidak beri, dan pelanggan boleh ubah draf sebelum siarkan.'),
    ('Macam mana kad cop berfungsi, dan macam mana nak elak salah guna?',
     'Pelanggan sertai keahlian anda dari halaman QR yang sama dan kumpul satu cop digital setiap kali datang. Anda tetapkan sehingga 3 ganjaran pencapaian. Untuk elak salah guna, guna kod cop: staf beritahu pelanggan kod kedai 4 digit di kaunter, dan cop hanya diberi apabila pelanggan masukkan kod itu, jadi cop tak boleh dikumpul dari rumah. Satu cop sehari untuk setiap ahli, dan anda akan dimaklumkan jika ahli kumpul cop 3 hari berturut-turut.'),
    ('Apa jadi selepas saya bayar, dan berapa lama nak set up?',
     'Kod jemputan muncul di skrin sejurus selepas pembayaran, dan kebanyakan kedai sudah boleh kumpul ulasan dalam sehari dua. Anda daftar kedai dan muat naik pendaftaran perniagaan, yang biasanya kami luluskan dalam satu hari bekerja. Senarai semak langkah demi langkah di papan pemuka akan bimbing anda seterusnya.'),
    ('Berapa harga Scan Buddy, dan boleh batal ke?',
     f'RM{SB["m"]} sebulan, atau RM{SB["yf"]} setahun (jimat RM{SB["save"]}). Itu lebih kurang RM{MS_PER_DAY} sehari. {SB["launch"]} kedai pertama kekal dengan harga pelancaran ini selagi langganan aktif. Bayaran melalui kad dengan Stripe, dan anda boleh batal bila-bila masa; akses kekal sehingga hujung tempoh yang sudah dibayar. Pelan tahunan juga datang dengan bonus: komuniti WhatsApp ahli tahunan, sesi latihan secara langsung, 5 stand QR meja, penggambaran video kedai profesional percuma (percuma di lokasi untuk KL dan Selangor, kawasan lain mengikut perbincangan) serta promosi video itu di Facebook, Instagram dan TikTok TCM.'),
    ('Adakah data pelanggan selamat dan mematuhi PDPA?',
     'Ya. Scan Buddy dikendalikan oleh Top Creation Media di bawah Akta Perlindungan Data Peribadi 2010 (PDPA). Pelanggan tidak perlu beri nama untuk menulis hantaran, setiap kedai hanya nampak ahli dan nota peribadi kedai sendiri, dan kami tidak menjual data peribadi.'),
    ('Scan Buddy sesuai untuk perniagaan apa?',
     'Apa-apa perniagaan yang pelanggan datang sendiri: kafe, restoran, kedai roti, salun, spa, klinik, gim, pusat tuisyen, kedai runcit dan hotel. Semasa set up, anda pilih industri dan AI tulis 5 soalan yang sesuai, yang boleh anda ubah.'),
    ('Apa beza Scan Buddy dengan kad NFC ulasan atau stand ulasan?',
     'Kad NFC atau stand ulasan biasanya hanya buka satu pautan ulasan, dan pelanggan masih perlu fikir sendiri nak tulis apa. Scan Buddy berfungsi dengan kamera telefon apa pun, bantu pelanggan menulis dalam kata-kata sendiri, sokong Google, Facebook, Dianping dan Xiaohongshu, serta ada butang follow, kad cop keahlian dan maklum balas peribadi.'),
]


# Same order as the English page: the questions shop owners ask first, then the rest behind "Lagi soalan".
_MS_FAQ_FIRST = ('Apa itu', 'Berapa harga', 'Pelanggan perlu muat turun', 'Adakah Scan Buddy tulis ulasan palsu', 'Boleh ke saya minta', 'Boleh saya beri diskaun', 'Platform apa', 'Apa jadi selepas')
MS_FAQ.sort(key=lambda f: next((i for i, q in enumerate(_MS_FAQ_FIRST) if f[0].startswith(q)), len(_MS_FAQ_FIRST)))


def _ms_plan(name, price, unit, note, label, pay, flag='', best=False, rg=None, yearly=False):
    rg = rg or MY
    rib = f'<span class="plan-rib">{STAR}{esc(MS_BONUS["best"])}</span>' if yearly else ''
    feats = ticks([MS_BONUS['all']]) + sb_bonus_html(MS_BONUS, compact=True) if yearly else ticks(['Semua ciri Scan Buddy'])
    fl = f'<span class="plan-flag">{esc(flag)}</span>' if flag else ''
    sec = 'Pembayaran selamat melalui Stripe' + ('' if rg is MY else ', dalam S$')
    return f'''<div class="plan{' plan-best' if best else ''}{' plan-y' if yearly else ' plan-m'}" data-rv>{rib}
            <div class="plan-top"><span class="plan-name">{esc(name)}</span>{fl}</div>
            <div class="plan-price"><span class="plan-cur">{rg.cur}</span>{price}<span class="plan-unit">{esc(unit)}</span></div>
            <p class="plan-note">{note}</p>{sb_save_html(MS_BONUS, rg) if yearly else ''}
            {feats}
            <a class="btn {'btn-primary' if best else 'btn-ghost'}" href="{rg.link(pay, rg.msg[pay])}" onclick="{rg.track(pay)}" target="_blank" rel="noopener">{esc(label)}</a><p class="plan-secure">{sec}</p>
          </div>'''


def ms_plans_inner(rg=MY):
    """The Malay plans (ringgit). A visitor in Singapore gets the English Singapore plans instead (sb_sg_tpl below):
    Singapore is English and Chinese only, never Malay."""
    SB, A = rg.sb, rg.acad
    h = head('Harga pelancaran. <span class="accent">Dikunci untuk ' + str(SB['launch']) + ' kedai pertama.</span>', 'Pelan Scan Buddy', str(SB['launch']) + ' kedai pertama yang melanggan kekal dengan harga ini selagi langganan mereka aktif.')
    cards = (_ms_plan('Bulanan', SB['m'], '/bulan', 'Dibayar setiap bulan. Batal bila-bila masa.', 'Mula bulanan', 'sb_m', flag='Harga pelancaran')
             + '\n          ' + _ms_plan('Tahunan', SB['yf'], '/tahun', f'Lebih kurang RM{MS_PER_MONTH_Y} sebulan. <s>RM{SB["full"]}</s>', 'Langgan tahunan', 'sb_y', flag=f'Jimat RM{SB["save"]} ({SB["pct"]}%)', best=True, yearly=True))
    return f'''
        {h}
        <div class="plans plans-y seq">
          {cards}
        </div>
        {sb_refer_html(dict(title='Rujuk kedai ke pelan Tahunan, dapat 2 bulan percuma', body=f"Sudah guna Scan Buddy? Setiap pemilik kedai yang anda rujuk dan melanggan pelan tahunan {rg.cur}{rg.sb['yf']} memberi anda 2 bulan Scan Buddy lagi, percuma. Lebih banyak rujukan, lebih banyak bulan. Kedai yang menyertai melalui penjual semula tidak dikira. Pautan rujukan anda ada dalam papan pemuka peniaga anda.", eg='Contoh: Kedai A merujuk Kedai B dan C. Kedua-duanya melanggan tahunan, Kedai A dapat 4 bulan percuma.', btn='Dapatkan pautan rujukan saya'))}
        <p class="plans-terms" data-rv>Bayaran kad melalui Stripe · Kod jemputan muncul serta-merta selepas pembayaran · Batal bila-bila masa · <a href="/terms">Terma</a> · <a href="{PORTAL}" target="_blank" rel="noopener">Urus langganan saya</a></p>
        <div class="offer" data-rv>
          <div><b>Nak kursus juga?</b><span>AI Academy Tahunan termasuk 12 bulan Scan Buddy dan semua kursus: {rg.cur}{A['ytotal']} setahun.</span></div>
          <a class="btn btn-ghost btn-sm" href="{rg.pre}/membership">Lihat Keahlian</a>
        </div>'''


def ms_offers_text():
    """The Offers section in Malay (ringgit). Same facts as sb_offers_text (blocks_sb.py)."""
    lo, hi, RSL_RENEW, RSL_MONTHS = SB_RSL['lo'], SB_RSL['hi'], SB_RSL['renew'], SB_RSL['months']
    return dict(
        eyebrow='Tawaran', h='Lagi cara untuk *jimat*', more='Butiran',
        r_k='Rujuk sebuah kedai', r_big='Sehingga 2 bulan percuma', r_sub='untuk setiap kedai yang anda rujuk',
        r_steps=['Kongsi pautan atau kod rujukan anda. Ia ada di papan pemuka peniaga anda.', 'Kedai itu membayar dan dibuka di Scan Buddy.', 'Kedai anda dapat 1 bulan percuma lagi secara automatik, atau 2 bulan jika kedai itu bayar tahunan.'],
        r_more='Tiada had: rujuk 5 kedai yang bayar tahunan, dapat 10 bulan percuma.',
        r_note='Satu bulan percuma bagi setiap kedai baharu yang membayar, dua bulan jika ia bayar tahunan. Kedai yang menyertai melalui penjual semula tidak dikira. Ganjaran ini untuk merujuk pemilik kedai, bukan untuk ulasan.',
        r_btn='Tanya kami di WhatsApp', r_ask='Hai, saya nak tahu tentang program rujukan Scan Buddy (rujuk sebuah kedai, dapat sehingga 2 bulan percuma).',
        p_k='Jadi penjual semula', p_big=f'Komisen {lo}–{hi}%', p_sub='bagi setiap kedai yang anda bawa masuk',
        p_list=[f'{lo}% hingga {hi}% daripada setiap bayaran dalam {RSL_MONTHS} bulan pertama kedai', f'{RSL_RENEW}% bagi setiap pembaharuan selepas itu', 'Dibayar pada bulan yang sama kedai membayar'],
        p_note='Melalui permohonan: TCM meluluskan setiap penjual semula. Sesebuah kedai dikira untuk program penjual semula atau rujukan peniaga, bukan kedua-duanya.',
        p_btn='Lihat program penjual semula')


def ms_offers():
    tpl = sb_sg_tpl('sb-offers-in', f'<div class="wrap" id="sb-offers-in">{sb_offers_inner(sb_offers_text(SG), CONV, swap=True)}\n      </div>', lang='en')
    return f'''    <section class="tile sbo sbn" id="offers">
      <div class="wrap" id="sb-offers-in">
        {sb_offers_inner(ms_offers_text(), CONV, '/ms/scan-buddy/reseller')}
      </div>{tpl}
    </section>'''


MS_MCARD = dict(shop='Luna Cafe', label='Kad ahli', r5='Kopi percuma', r10='Set kek percuma',
                alt='Ilustrasi kad ahli Scan Buddy: 6 daripada 10 cop sudah dikumpul, dengan ganjaran pada 5 cop dan 10 cop')


def _ms_rcard():
    """The hero's Google card with Malay labels (illustrative numbers, same demo shop as the English page)."""
    bars = ''.join(f'<i style="height:{h}%"></i>' for h in (12, 18, 26, 35, 47, 60, 74, 88, 100))
    rev = ''.join(f'<li><b>{esc(n)}</b>{_stars()}<span>{esc(t)}</span></li>' for n, t in (
        ('Aisyah R.', 'Latte lembut, tak terlalu manis. Tempat yang tenang untuk buat kerja.'), ('Jason L.', 'Staf mesra dan croissant masih panas.')))
    return f'''<div class="sbr-card sbr-g">
            <div class="sbr-g-top"><span class="sbr-logo-g" aria-hidden="true"></span><div><b>Luna Cafe</b><small>Kafe · Kuala Lumpur</small></div></div>
            <div class="sbr-g-rate"><strong>4.9</strong>{_stars()}<span class="sbr-count"><s>38</s> → <b>326</b> ulasan</span></div>
            <div class="sbr-bars" aria-hidden="true">{bars}</div>
            <ul class="sbr-revs">{rev}</ul>
          </div>'''


MS_NOTES = [('caramel-latte', 'Latte karamel kegemaran bulan ini', 'Latte karamel ais di Luna Cafe', 'Yuki', '2.1k', 'a'),
            ('klcc-latte', 'Kafe tersembunyi dengan pemandangan KLCC', 'Latte di tepi tingkap dengan pemandangan Menara Berkembar Petronas', 'Mei Ling', '3.4k', 'b')]


def _ms_xcard():
    notes = ''.join(f'''<li class="sbr-note"><img class="sbr-note-img" src="/assets/sb/xhs/xhs-{img}.webp" alt="{esc(alt)}" width="600" height="800" loading="lazy" decoding="async">
              <b>{esc(title)}</b><span class="sbr-note-meta"><span class="sbr-note-user"><i class="sbr-note-av sbr-note-av-{av}" aria-hidden="true">{esc(user[0])}</i>{esc(user)}</span><span class="sbr-note-like"><span aria-hidden="true">♥</span> {likes}</span></span></li>'''
                    for img, title, alt, user, likes, av in MS_NOTES)
    return f'''<div class="sbr-card sbr-x">
            <div class="sbr-x-top"><span class="sbr-dot sbr-dot-x" aria-hidden="true"></span><b>Nota Xiaohongshu</b><span class="sbr-up">+48</span></div>
            <ul class="sbr-notes">{notes}</ul>
          </div>'''


def _ms_fcard():
    rows = ''.join(f'<li><span class="sbr-dot sbr-dot-{k}" aria-hidden="true"></span><b>{esc(n if isinstance(n, str) and k != "xiaohongshu" else "Xiaohongshu")}</b><span class="sbr-num">{v}</span><span class="sbr-up">{u}</span></li>' for k, n, v, u in FOLLOWS)
    return f'''<div class="sbr-card sbr-f">
            <div class="sbr-f-top"><b>Pengikut</b><small>90 hari lepas</small></div>
            <ul class="sbr-follow">{rows}</ul>
          </div>'''


def ms_sg_tpls_hero():
    """The English Singapore hero button and price chip, swapped in by site.js for a visitor in Singapore."""
    return sb_sg_tpl('sb-cta', _sb_hero_btn(SG), lang='en') + sb_sg_tpl('sb-launch', sb_price_tag(SG, swap=True), lang='en')


def ms_body():
    """The Malay page: the same short structure and markup as sb_page (blocks_sb.py), with Malay strings."""
    langs = ('<nav class="sbx-langs rise" aria-label="Bahasa"><a href="/scan-buddy" hreflang="en" lang="en">EN</a><span aria-hidden="true">·</span>'
             '<a href="/zh/scan-buddy" hreflang="zh-Hans" lang="zh-Hans">中文</a><span aria-hidden="true">·</span>'
             '<a href="/ms/scan-buddy" hreflang="ms" lang="ms" aria-current="page">BM</a></nav>')
    btn = f'<a class="btn btn-primary btn-lg" id="sb-cta" href="{MY.link("sb_m", MY.msg["sb_m"])}" onclick="{MY.track("sb_m")}" target="_blank" rel="noopener">Mula dengan RM{SB["m"]} sebulan</a>'
    hero = sb_hero_html(dict(
        top=f'<div class="crumbs rise"><a href="/">Utama</a> / <a href="/ai-tools">Alat AI</a> / Scan Buddy</div>\n          {langs}',
        h1='Kod QR Ulasan Google untuk Kedai di Malaysia',
        sub='Scan Buddy Kod QR Ulasan, oleh Top Creation Media. Satu kod QR untuk lebih banyak ulasan, pengikut dan pelanggan setia.',
        tag=sb_price_tag_html('Harga pelancaran', f'RM{SB["m"]}/bulan · RM{SB["yf"]}/tahun') + ms_sg_tpls_hero(), btn=btn, plans='Lihat pelan',
        trust=('Tiada app perlu dimuat turun', 'BM, English & 中文', 'Lebih kurang 1 minit untuk pelanggan', 'Batal bila-bila masa'),
        photo='Pelanggan mengimbas stand QR Scan Buddy di kaunter kafe', phone=_ms_shot('draft', MS_STEPS[2][4], eager=True)))
    how = sb_how_html(dict(id='cara', eyebrow='Lebih kurang 1 minit', h='Cara ia berfungsi',
                           steps=[('<img src="/assets/sb/sb-poster-en.webp" alt="' + esc(alt) + '" width="560" height="792" loading="lazy" decoding="async">' if k == 'poster' else _phone(_ms_shot(n, alt), 'sbn-step-phone'), h, d)
                                  for k, n, h, d, alt in MS_STEPS],
                           rule='Pelanggan sentiasa siarkan sendiri. Ganjaran untuk kunjungan, bukan untuk ulasan.'))
    show = [
        (_ms_rcard(), 'Lebih banyak ulasan tulen'), (_ms_xcard(), 'Nota Xiaohongshu'), (_ms_fcard(), 'Lebih ramai pengikut'),
        (sb_mcard_html(MS_MCARD), 'Lebih ramai pelanggan setia'),
        (sb_fan_html([('christmas', 'Poster Krismas yang dibuat dalam Scan Buddy untuk kedai demo, dengan ucapan dalam bahasa Cina dan kod QR kedai'),
                      ('cny', 'Poster Tahun Baru Cina yang dibuat dalam Scan Buddy, dengan ucapan Bahasa Melayu dan kod QR kedai'),
                      ('deepavali', 'Poster Deepavali yang dibuat dalam Scan Buddy, dengan ucapan Bahasa Melayu dan kod QR kedai')]), 'Poster perayaan'),
        (_phone(_ms_shot('platform', 'Halaman Scan Buddy tempat pelanggan memilih platform'), 'sbn-fig-phone'), 'Pilih tempat untuk berkongsi'),
        (_phone(_ms_shot('dash', 'Halaman utama papan pemuka peniaga Scan Buddy'), 'sbn-fig-phone'), 'Papan pemuka anda'),
        (_photo('staff', 'Kakitangan kafe menunjuk ke arah dirian kod QR di sebelah terminal kad sementara pelanggan melihatnya'), 'Di kaunter'),
        (_photo('table', 'Dirian kod QR kecil di atas meja restoran, di sebelah sepinggan nasi lemak dan teh tarik ais'), 'Di setiap meja'),
    ]
    get = sb_get_html(dict(show=show, show_note='Kad di atas ialah ilustrasi, bukan data pelanggan sebenar.', id='ciri', eyebrow='Apa yang termasuk', h='Semuanya dalam satu kod QR', items=MS_GET, plats_h='Berfungsi dengan',
                           plats=[(k, m, k.capitalize() if k in ('xiaohongshu', 'dianping') else n) for k, m, n in SB_PLATS],
                           extra='\n        <p class="sbn-for">Untuk kafe, restoran, salun, klinik, gim, kedai runcit dan mana-mana kedai yang pelanggan datang sendiri.</p>'))
    stands = sb_stands_html(dict(MS_BONUS, id='stand'), sb_stand_cards(MS_BONUS['stands']))
    faq = sb_faq_html(dict(id='soalan', h='Soalan lazim', more='Lagi soalan'), [f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in MS_FAQ])
    return f'''{hero}

{how}

    <section class="tile tile-dark sbn" id="plans">
      <div class="wrap sbp-in" id="sb-plans-in">
        {ms_plans_inner(MY)}
      </div>{sb_sg_tpl('sb-plans-in', '<div class="wrap sbp-in sbp-in-sg" id="sb-plans-in">' + sb_plans_inner(SG, swap=True) + chr(10) + '      </div>', lang='en')}
    </section>

{get}

{stands}

{ms_offers()}

{faq}

    <section class="cta" id="contact">
      {arches('arches-centre')}
      <h2 class="h2" data-rv>Mula kumpul ulasan sebenar minggu ini.</h2>
      <p class="lede" data-rv>Ada soalan dulu? WhatsApp kami dan kami tunjukkan demo secara langsung.</p>
      <div class="btn-row" data-rv><a class="btn btn-primary btn-lg" href="{wa(MS_WA)}" onclick="{CONV}" target="_blank" rel="noopener">WhatsApp kami</a></div>
      <div class="cta-meta" data-rv><span>Malaysia · Singapura</span><span>BM · English · 中文</span></div>
    </section>'''


def ms_ld():
    url = SITE + MS_SLUG

    def offer(name, price, unit, dur, pay):
        return {'@type': 'Offer', 'name': name, 'price': str(price), 'priceCurrency': 'MYR', 'url': PAY[pay],
                'availability': 'https://schema.org/InStock', 'category': 'subscription',
                'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': str(price), 'priceCurrency': 'MYR', 'unitCode': unit,
                                       'billingDuration': dur, 'referenceQuantity': {'@type': 'QuantitativeValue', 'value': 1, 'unitCode': unit}}}
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': MS_TITLE.split(' | ')[0], 'description': MS_DESC, 'inLanguage': 'ms',
         'isPartOf': {'@id': SITE + '#website'}, 'about': {'@id': SITE + 'scan-buddy#app'}},
        {'@type': 'SoftwareApplication', '@id': SITE + 'scan-buddy#app', 'name': 'Scan Buddy', 'description': MS_DEFINE, 'url': url,
         'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'inLanguage': ['ms', 'en', 'zh-Hans'], **SB_BRAND_LD,
         'offers': [offer('Scan Buddy bulanan (harga pelancaran)', SB['m'], 'MON', 'P1M', 'sb_m'),
                    offer('Scan Buddy tahunan (harga pelancaran)', SB['y'], 'ANN', 'P1Y', 'sb_y')]},
        PROVIDER,
        {'@type': 'HowTo', 'name': 'Cara pelanggan tinggalkan ulasan dengan Scan Buddy', 'inLanguage': 'ms', 'totalTime': 'PT1M',
         'step': [{'@type': 'HowToStep', 'position': i, 'name': t, 'text': d, 'url': url + '#cara'} for i, (_, _, t, d, _) in enumerate(MS_STEPS, 1)]},
        {'@type': 'FAQPage', 'inLanguage': 'ms', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in MS_FAQ]}]}


def ms_scan_buddy_page():
    import re as _re
    h = page(MS_SLUG, MS_TITLE, MS_DESC, 'scan', ms_ld(), ms_body())
    h = h.replace('<html lang="en">', '<html lang="ms">', 1)
    h = _re.sub(r'  <link rel="alternate"[^>]*>\n', '', h)
    h = h.replace(f'<link rel="canonical" href="{SITE}{MS_SLUG}">', f'<link rel="canonical" href="{SITE}{MS_SLUG}">\n' + sb_alternates(), 1)
    h = h.replace('<meta property="og:locale" content="en_US">\n  <meta property="og:locale:alternate" content="zh_CN">',
                  '<meta property="og:locale" content="ms_MY">\n  <meta property="og:locale:alternate" content="en_US">\n  <meta property="og:locale:alternate" content="zh_CN">', 1)
    h = h.replace('assets/og/scan-buddy.jpg', 'assets/og/scan-buddy-ms.jpg')
    h = h.replace(f'href="/zh/{MS_SLUG}"', 'href="/zh/scan-buddy"')   # nav language button
    # The shared header and floating WhatsApp buttons open with a Malay message on this page
    for en, ms in (("Hi, I'd like a customized package!", 'Hai, saya berminat dengan pakej yang disesuaikan!'),
                   ("Hi, I'd like to know more!", 'Hai, saya nak tahu lebih lanjut!')):
        h = h.replace(wa(en), wa(ms))
    h = h.replace('rel="noopener" aria-label="Chat with us on WhatsApp"', 'rel="noopener" aria-label="Chat dengan kami di WhatsApp"')   # floating button, read aloud in Malay
    return h
