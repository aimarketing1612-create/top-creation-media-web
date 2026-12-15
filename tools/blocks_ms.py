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
MS_GROW = dict(
    eyebrow='Dibina bersama pemilik kedai',
    h1='Lebih ramai kedai guna Scan Buddy,',
    h2='lebih bagus ia jadi.',
    p='Kami terus tambah ciri baharu, dan setiap kemas kini datang daripada apa yang pemilik kedai beritahu kami. Ada yang kedai anda perlukan? WhatsApp idea anda kepada kami. Kami baca setiap mesej, dan kami mahu berkembang bersama anda.',
    btn='Beritahu apa yang anda perlukan',
    ask='Hai, saya guna (atau nak guna) Scan Buddy. Ini idea ciri untuk kedai saya: ',
    new_t='Baru ditambah',
    new=[('share', 'Kongsi ke Lemon8, Threads, TikTok dan Shopee'), ('story', 'Pembuat IG Story'), ('image', 'Templat foto'), ('cake', 'Keahlian dengan hadiah hari jadi'),
         ('ticket', 'Baucar kunjungan semula'), ('megaphone', 'Kempen kedai'), ('userplus', 'Sertai keahlian dengan Gmail atau telefon, tanpa kod'),
         ('globe', 'Papan pemuka peniaga dalam Bahasa Melayu'), ('pin', 'Edisi Singapura')],
)
MS_PER_DAY = f"{SB['m'] / 30:.2f}"
MS_PER_MONTH_Y = round(SB['y'] / 12)
MS_PAYWAY = ('Bayaran melalui kad dengan Stripe' if MY.pay.get('sb_h') else
             'Pelan bulanan dan tahunan dibayar melalui kad dengan Stripe (pelan 6 bulan diatur bersama kami melalui WhatsApp)')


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

MS_STEPS = [
    ('platform', 'Imbas kod QR', 'Kamera telefon apa pun boleh buka halaman kedai anda terus di pelayar. Tak perlu muat turun apa-apa.',
     'Halaman Scan Buddy tempat pelanggan memilih platform'),
    ('questions', 'Tekan beberapa jawapan', 'Apa yang dipesan, macam mana rasanya, datang sempena apa. 5 soalan ringkas ikut jenis perniagaan anda. Lebih kurang seminit.',
     'Pelanggan menjawab dengan menekan pilihan'),
    ('draft', 'Semak draf, kemudian siarkan', 'AI tulis ulasan yang bunyi semula jadi berdasarkan jawapan pelanggan sahaja. Mereka boleh ubah, salin dengan satu tekan dan siarkan sendiri.',
     'Draf ulasan yang ditulis AI dengan butang salin'),
    ('dash', 'Anda pantau hasilnya', 'Papan pemuka menunjukkan imbasan, hantaran, ahli dan cop minggu ini, dengan maklum balas peribadi dalam peti masuk tersendiri.',
     'Halaman utama papan pemuka peniaga Scan Buddy'),
]

MS_PLAN_FEATS = ['Ulasan Google dan Facebook', 'Ulasan Dianping (大众点评)', 'Hantaran Xiaohongshu', 'Hantaran Instagram Story dan TikTok',
                 'Butang follow: Facebook, Instagram, TikTok, Xiaohongshu', 'Kad cop keahlian dan tawaran hari jadi',
                 'AI tulis ulasan dalam 4 bahasa', 'Jejak imbasan']
# Bonus pelan tahunan: the same bonuses as sb_bonus_text() in blocks_v2.py, in Malay. No boost budget is named.
MS_BONUS = dict(
    all='Semua dalam pelan Bulanan', best='Paling berbaloi', h='Bonus pelan tahunan',
    items=[('chat', 'Komuniti WhatsApp ahli tahunan', 'Tahu ciri baharu lebih awal dan dijemput ke siaran langsung kami.'),
           ('live', 'Sesi latihan secara langsung', 'Panduan siaran langsung untuk guna Scan Buddy dengan lebih berkesan.'),
           ('stand', '5 stand QR meja, percuma', 'Direka untuk industri anda, sedia diletakkan di meja dan kaunter.'),
           ('video', 'Penggambaran video kedai profesional, percuma', 'Video menegak 30–60 saat, dirakam dalam masa 1 bulan selepas pembayaran. Percuma di lokasi untuk KL dan Selangor; kawasan lain mengikut perbincangan.'),
           ('megaphone', 'Promosi video percuma', 'TCM siarkan dan boost video kedai anda di Facebook, Instagram dan TikTok TCM.')],
    note='Untuk pelan tahunan sahaja. Promosi membantu lebih ramai orang nampak kedai anda; tontonan dan jualan tidak dijamin.',
    pk='Pelan tahunan sahaja', sh='Percuma dengan pelan tahunan: 5 stand QR meja',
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
     f'RM{SB["m"]} sebulan (lebih kurang RM{MS_PER_DAY} sehari), RM{SB["hf"]} setiap 6 bulan (lebih kurang RM{SB["hper"]} sebulan, jimat RM{SB["hsave"]}), atau RM{SB["yf"]} setahun (lebih kurang RM{SB_PER_DAY_Y} sehari, jimat RM{SB["save"]}). {MS_PAYWAY}, dan anda boleh batal bila-bila masa; akses kekal sehingga hujung tempoh yang sudah dibayar. Pelan 6 bulan datang dengan komuniti WhatsApp ahli dan 2 stand QR meja percuma. Pelan tahunan juga datang dengan bonus: komuniti WhatsApp ahli tahunan, sesi latihan secara langsung, 5 stand QR meja, penggambaran video kedai profesional percuma (percuma di lokasi untuk KL dan Selangor, kawasan lain mengikut perbincangan) serta promosi video itu di Facebook, Instagram dan TikTok TCM.'),
    ('Adakah data pelanggan selamat dan mematuhi PDPA?',
     'Ya. Scan Buddy dikendalikan oleh Top Creation Media di bawah Akta Perlindungan Data Peribadi 2010 (PDPA). Pelanggan tidak perlu beri nama untuk menulis hantaran, setiap kedai hanya nampak ahli dan nota peribadi kedai sendiri, dan kami tidak menjual data peribadi.'),
    ('Scan Buddy sesuai untuk perniagaan apa?',
     'Apa-apa perniagaan yang pelanggan datang sendiri: kafe, restoran, kedai roti, salun, spa, klinik, gim, pusat tuisyen, kedai runcit dan hotel. Semasa set up, anda pilih industri dan AI tulis 5 soalan yang sesuai, yang boleh anda ubah.'),
    ('Apa beza Scan Buddy dengan kad NFC ulasan atau stand ulasan?',
     'Kad NFC atau stand ulasan biasanya hanya buka satu pautan ulasan, dan pelanggan masih perlu fikir sendiri nak tulis apa. Scan Buddy berfungsi dengan kamera telefon apa pun, bantu pelanggan menulis dalam kata-kata sendiri, sokong Google, Facebook, Dianping dan Xiaohongshu, serta ada butang follow, kad cop keahlian dan maklum balas peribadi.'),
]


MS_WINS = [
    ('star', 'Lebih banyak ulasan tulen', 'Google, Xiaohongshu, Facebook dan lain-lain'),
    ('users', 'Lebih ramai pengikut', 'Instagram, TikTok, Facebook dan Xiaohongshu, dengan satu tekan'),
    ('gift', 'Lebih ramai pelanggan setia', 'Keahlian kad cop: hadiah hari jadi, baucar kunjungan semula, kempen kedai'),
]
MS_MCARD = dict(shop='Luna Cafe', label='Kad ahli', r5='Kopi percuma', r10='Set kek percuma',
                alt='Ilustrasi kad ahli Scan Buddy: 6 daripada 10 cop sudah dikumpul, dengan ganjaran pada 5 cop dan 10 cop')
# The features section in Malay: same markup as sb_features (blocks_sb.py), each feature named once.
MS_FEATS = dict(
    id='ciri', mem_id='keahlian', soc_id='sosial', card=MS_MCARD, illu='Ilustrasi',
    eyebrow='Ciri', h_a='Scan Buddy juga bantu anda', h_b='terus tambah pelanggan dan jualan.',
    lede='Semuanya termasuk dalam Scan Buddy. Pelanggan anda tak perlu muat turun apa-apa.',
    big=[('coins', 'Kad cop keahlian', 'Satu cop setiap kunjungan, dengan sehingga 3 ganjaran yang anda tetapkan.'),
         ('pen', 'Hantaran media sosial', 'Hantaran Facebook dan Instagram bulanan, nota Xiaohongshu, poster perayaan dan kad kongsi WhatsApp. Anda salin dan siarkan sendiri.')],
    small=[('cake', 'Hadiah hari jadi', 'Hadiah untuk ahli pada hari jadi mereka.'),
           ('ticket', 'Baucar kunjungan semula', 'Sebab untuk pelanggan datang lagi.'),
           ('calendar', 'Kempen kedai', 'Happy hour, hari biasa dan perayaan.'),
           ('users', 'Follow dengan satu tekan', 'Facebook, Instagram, TikTok dan Xiaohongshu.'),
           ('target', 'Kod QR staf dan papan pendahulu', 'Lihat siapa paling banyak ajak pelanggan.'),
           ('layers', '100+ templat reka bentuk', '100 templat foto Xiaohongshu dan 30 poster QR rekaan pereka.'),
           ('megaphone', 'Maklum balas peribadi', 'Pelanggan yang kurang puas hati boleh beritahu anda secara peribadi. Ulasan awam tidak pernah disekat.'),
           ('star', 'Ulasan dan hantaran', 'Google, Facebook, Dianping, Xiaohongshu, TikTok dan lain-lain.')],
    rule='Ganjaran untuk kunjungan, bukan untuk ulasan.', cta='Lihat pelan',
    posters=[('christmas', 'Poster Krismas yang dibuat dalam Scan Buddy untuk kedai demo, dengan ucapan dalam bahasa Cina dan kod QR kedai'),
             ('cny', 'Poster Tahun Baru Cina yang dibuat dalam Scan Buddy, dengan ucapan Bahasa Melayu dan kod QR kedai'),
             ('deepavali', 'Poster Deepavali yang dibuat dalam Scan Buddy, dengan ucapan Bahasa Melayu dan kod QR kedai')],
    post=dict(title='Hantaran bulanan', sub='Facebook · Disember',
              lines=['Terima kasih kepada semua yang singgah di Kopi Luna bulan Disember ini 🙏', 'Kegemaran anda bulan ini: latte karamel ais dan croissant mentega.', 'Krismas hampir tiba. Jemput datang meraikannya bersama kami! 🎄'],
              btn='Salin & buka Facebook',
              alt='Ilustrasi hantaran Facebook bulanan yang ditulis Scan Buddy untuk kedai demo, dengan butang Salin & buka Facebook'),
    chip_x='Tajuk Xiaohongshu', chip_wa='Kongsi di WhatsApp',
    cap='Poster: reka bentuk sebenar Scan Buddy untuk kedai demo. Kad hantaran: ilustrasi.')


def ms_value(rg):
    SB, c = rg.sb, rg.cur
    per = round(SB['y'] / 12)
    return sb_value_html(dict(
        k='Pelan tahunan, sebulan', unit='/bulan', meal='Lebih kurang harga sekali makan.',
        math=f"{c}{SB['yf']} dibayar sekali setahun. {c}{SB['yf']} ÷ 12 bulan = {'' if SB['y'] % 12 == 0 else 'lebih kurang '}{c}{per} sebulan.",
        alt=f"Lebih suka bayar bulanan? {c}{SB['m']} sebulan, batal bila-bila masa.",
        get_h='Apa yang harga sekali makan sebulan boleh buat untuk kedai anda',
        get=[('star', 'Lebih banyak ulasan sebenar', 'Pelanggan sebenar menulisnya di Google, Facebook, Xiaohongshu dan Dianping, dalam kata-kata mereka sendiri.'),
             ('users', 'Lebih ramai pengikut', 'Satu tekan untuk ikuti Facebook, Instagram, TikTok dan Xiaohongshu anda.'),
             ('gift', 'Lebih ramai pelanggan datang semula', 'Kad cop ahli dan tawaran hari jadi buat mereka kembali. Ganjaran untuk kunjungan, bukan untuk ulasan.'),
             ('qr', 'Kad kongsi', 'Poster perayaan dan kad WhatsApp yang anda dan pelanggan boleh kongsi dengan kawan.')],
        honest='Peluang yang lebih baik untuk lebih banyak jualan dan lebih banyak promosi mulut ke mulut. Hasil bergantung pada kedai anda dan sekerap mana pasukan anda menjemput pelanggan, jadi tiada siapa boleh menjamin jualan atau kedudukan.'),
        c, per, rg is MY)


def ms_plans_inner(rg=MY):
    """The Malay plans (ringgit). A visitor in Singapore gets the English Singapore plans instead (sb_sg_tpl below):
    Singapore is English and Chinese only, never Malay."""
    SB, A, c = rg.sb, rg.acad, rg.cur
    # Same three cards as sb_plans_inner (blocks_v2.py), in Malay: Monthly, 6 months, Yearly (per month big, total under it).
    h = head('Tiga cara bayar. <span class="accent">Lebih lama, lebih jimat sebulan.</span>', 'Pelan Scan Buddy', 'Setiap pelan ada semua ciri. Bayar untuk 6 bulan atau setahun untuk bayar kurang setiap bulan dan dapat bonus.')
    sub = lambda total, per: f'<b>{c}{total}</b> {esc(per)}'
    all8 = ['Semua 8 ciri pelan Bulanan']
    half_t = dict(h='Bonus pelan 6 bulan', items=[('chat', 'Komuniti WhatsApp ahli', MS_BONUS['items'][0][2]), ('stand', '2 stand QR meja, percuma', MS_BONUS['items'][2][2])],
                  note='Ahli tahunan dapat 5 stand dan video kedai.')
    mo = SB['m'] - SB['yper']   # RM24 kurang daripada Bulanan, setiap bulan
    ysave = (f'<span class="ys-big">{esc("Jimat " + c + str(SB["save"]) + " setahun")}</span>'
             f'<span class="ys-sm">{esc(c + str(mo) + " kurang daripada Bulanan, setiap bulan. Hampir 3\u00a0bulan percuma.")}</span>'
             f'<span class="ys-was">Dibayar sekali setahun. Harga asal <s>{c}{SB["full"]}</s></span>')
    cards = (price_plan('Bulanan', SB['m'], '/bulan', 'Dibayar setiap bulan. Batal bila-bila masa.', MS_PLAN_FEATS, SB_M, 'Mula bulanan', pay='sb_m', cls='plan-m', sub=sub(SB['m'], '/ bulan'))
             + '\n          ' + price_plan('Setengah tahun', SB['hper'], '/bulan', f'Dibayar setiap 6 bulan. Harga asal <s>{c}{SB["hfull"]}</s>', all8, SB_H, 'Langgan 6 bulan', flag=f'Jimat {c}{SB["hsave"]}', pay='sb_h', cls='plan-h', extra=sb_bonus_html(half_t), sub=sub(SB['hf'], '/ 6 bulan'))
             + '\n          ' + price_plan('Tahunan', SB['yper'], '/bulan', ysave, all8, SB_Y, 'Langgan tahunan', flag=f'Jimat {c}{SB["save"]} ({SB["pct"]}%)', best=True, pay='sb_y', cls='plan-y', extra=sb_bonus_html(MS_BONUS), ribbon=MS_BONUS['best'], sub=sub(SB['yf'], '/ tahun'))
             + '\n          ' + sb_stands_html(MS_BONUS) + '\n          ')
    cards = cards.replace('Secure checkout by Stripe', 'Pembayaran selamat melalui Stripe').replace('Opens WhatsApp to arrange payment', 'Buka WhatsApp untuk atur pembayaran')
    return f'''
        {h}
        <div class="plans plans-3">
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
        eyebrow='Tawaran', h1='Semua tawaran Scan Buddy,', h2='di satu tempat.',
        lede='Apa yang anda dapat bila bayar tahunan, bila rujuk kedai lain, dan bila jadi penjual semula Scan Buddy.',
        y_k='Bayar tahunan', y_big=f"Jimat RM{SB['save']}", y_sub='dan dapat 5 bonus tahunan',
        y_list=[f"RM{SB['yf']} setahun, berbanding RM{SB['full']} untuk 12 bayaran bulanan",
                MS_BONUS['items'][2][1], MS_BONUS['items'][3][1], MS_BONUS['items'][4][1], 'Komuniti WhatsApp ahli tahunan dan latihan secara langsung'],
        y_note=MS_BONUS['note'], y_btn='Lihat pelan tahunan',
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
    return f'''    <section class="tile sbo" id="offers">
      <div class="wrap" id="sb-offers-in">
        {sb_offers_inner(ms_offers_text(), CONV, '/ms/scan-buddy/reseller')}
      </div>{tpl}
    </section>'''


def ms_hero_cta(rg=MY):
    SB = rg.sb
    btn = f'<a class="btn btn-primary btn-lg" id="sb-cta" href="{rg.link("sb_m", rg.msg["sb_m"])}" onclick="{rg.track("sb_m")}" target="_blank" rel="noopener">Mula dengan {rg.cur}{SB["m"]} sebulan</a>'
    tag = f'<p class="sbx-launch rise" id="sb-launch" style="animation-delay:.32s"><b>Pelan tahunan</b>RM{SB["yf"]} setahun, lebih kurang RM{SB["yper"]} sebulan</p>'
    return btn, tag


def ms_sg_tpls_hero():
    """The English Singapore hero button and price line, swapped in by site.js for a visitor in Singapore."""
    sbtn, stag = _sb_hero_cta(SG, swap=True)
    return sb_sg_tpl('sb-cta', sbtn, lang='en') + sb_sg_tpl('sb-launch', stag, lang='en')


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


MS_JUMP = ('Di halaman ini', [('hasil', 'Apa anda dapat'), ('cara', 'Cara ia berfungsi'), ('ciri', 'Ciri'), ('plans', 'Harga'), ('offers', 'Tawaran'), ('soalan', 'Soalan lazim')])
MS_MINI = dict(xiaohongshu='Xiaohongshu', reviews='ulasan', rec='96% mengesyorkan', recs='142 cadangan', recommends='mengesyorkan Luna Cafe',
               notes=MS_NOTES[:1] + [('croissant', 'Croissant rangup berlapis', 'Croissant mentega dan latte di atas meja kayu', 'Aisyah', '1.8k', 'c'),
                                     ('work-corner', 'Sudut tenang untuk bekerja', 'Komputer riba, buku nota dan kopi hitam di atas meja marmar di sudut kafe yang tenang', 'Priya', '1.2k', 'e')])


def ms_results():
    """The loop and the price banner in Malay (ringgit). Same facts as sb_results (blocks_sb.py). A visitor in
    Singapore gets the English S$ banner instead (sb_sg_tpl): Singapore is English and Chinese only."""
    cycle = sb_cycle_html(dict(
        label='Bagaimana satu imbasan menjadi satu kitaran',
        steps=[(sb_logos_html() + _mini('google', t=MS_MINI), 'Lebih ramai orang syorkan anda di media sosial', 'Pelanggan sebenar tinggalkan ulasan, kata kunci dan cadangan.'),
               (_mini('xiaohongshu', t=MS_MINI), 'Lebih ramai orang nampak kedai anda', 'Setiap ulasan dan nota ialah satu lagi cara orang baharu jumpa anda.'),
               (_mini('follow', t=MS_MINI), 'Lebih ramai pelanggan datang', 'Ada yang follow anda, ada yang terus datang mencuba.'),
               (_mini('facebook', t=MS_MINI), 'Jualan naik, ulasan bertambah', 'Pelanggan baharu pun imbas dan syorkan anda, jadi kitaran terus berpusing.')],
        back='Kembali ke langkah 1 semula',
        note='Kad di atas ialah ilustrasi, bukan data pelanggan sebenar. Hasil bergantung pada kedai anda; tiada siapa boleh menjamin jualan atau kedudukan.'))
    card = sb_pbanner_html(dict(
        tag=f'Pelan tahunan · jimat RM{SB["save"]}', offer=True, unit='/bulan',
        math=f'Tahunan RM{SB["yf"]} ÷ 12', alt=f'atau RM{SB["m"]} sebulan, batal bila-bila masa',
        gift='Pelan tahunan dapat 5 bonus: penggambaran video kedai profesional, 5 stand QR meja dan lain-lain.', btn='Lihat pelan'), 'RM', MS_PER_MONTH_Y)
    return f'''    <section class="tile tile-raise" id="hasil">
      <div class="wrap">
        {head('Apa yang Scan Buddy bawa untuk kedai anda', 'Kenapa kedai guna', 'Setiap imbasan memulakan satu kitaran: cadangan membawa orang baharu, dan mereka pula mengimbas.')}
        {cycle}
        {card}{sb_sg_tpl('sb-price-card', _sb_price_card(SG, swap=True), lang='en')}
      </div>
    </section>'''


def ms_body():
    plats = ''.join(f'<span class="sbx-plat sbx-plat-{k}">{esc(n)}</span>' for k, n in PLATFORMS_ROW)
    chips = ''.join(f'<li>{esc(t)}</li>' for t in ('Tiada app perlu dimuat turun', 'BM, English & 中文', 'Lebih kurang 1 minit untuk pelanggan', 'Batal bila-bila masa'))
    langs = ('<nav class="sbx-langs rise" aria-label="Bahasa"><a href="/scan-buddy" hreflang="en" lang="en">EN</a><span aria-hidden="true">·</span>'
             '<a href="/zh/scan-buddy" hreflang="zh-Hans" lang="zh-Hans">中文</a><span aria-hidden="true">·</span>'
             '<a href="/ms/scan-buddy" hreflang="ms" lang="ms" aria-current="page">BM</a></nav>')
    steps = ''.join(f'<li class="sbx-step" data-rv><div class="sbx-step-media">{_phone(_ms_shot(n, alt), "sbx-phone-sm")}</div><div class="sbx-step-n">{i:02d}</div>'
                    f'<h3 class="sbx-step-t">{esc(t)}</h3><p class="sbx-step-d">{esc(d)}</p></li>' for i, (n, t, d, alt) in enumerate(MS_STEPS, 1))
    faq = [f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in MS_FAQ]
    return f'''    <section class="sbx-hero sbx-hero2">
      {arches('arches-side')}
      <div class="wrap sbx-hero-grid">
        <div class="sbx-hero-copy">
          <div class="sbx-top"><div class="crumbs rise"><a href="/">Utama</a> / <a href="/ai-tools">Alat AI</a> / Scan Buddy</div>
          {langs}</div>
          <div class="sbx-brand rise">{('<img class="sbx-logo" src="/assets/sb/brand/scan-buddy-logo-dark.svg" alt="Scan Buddy" width="320" height="80">') if SB_LOGO else ''}
          <div class="eyebrow">Ulasan · Pengikut · Keahlian</div></div>
          <h1 class="h1 rise" data-fl="my" style="animation-delay:.05s">Sistem Ulasan Media Sosial untuk Kedai di Malaysia</h1>
          <p class="h1-sub sbx-slogan rise" style="animation-delay:.09s"><span class="accent">Satu kod QR. Lebih banyak ulasan, pengikut dan pelanggan setia.</span></p>
          <p class="lede rise" style="animation-delay:.12s">Scan Buddy ialah kod QR ulasan Google yang turut menyokong Xiaohongshu, Facebook dan lain-lain, oleh Top Creation Media. Pelanggan imbas, tekan beberapa jawapan, dan AI sediakan draf ulasan dalam kata-kata mereka sendiri untuk mereka siarkan. Dalam beberapa saat itu juga, mereka sertai keahlian kedai anda. Tak perlu muat turun app.</p>
          {sb_wins_html(MS_WINS)}
          <div class="btn-row rise" style="animation-delay:.28s">
            {ms_hero_cta(MY)[0]}
            <a class="btn btn-ghost btn-lg" href="#cara">Lihat cara ia berfungsi</a>
          </div>
          {ms_hero_cta(MY)[1]}{ms_sg_tpls_hero()}
          <ul class="sbx-chips rise" style="animation-delay:.36s">{chips}</ul>
          <div class="sbx-plats rise" style="animation-delay:.4s" aria-label="Platform yang disokong">{plats}</div>
        </div>
        <div class="sbx-hero-visual sbr-stack sbr-stack4 rise" style="animation-delay:.2s" aria-label="Ilustrasi hasil: lebih banyak ulasan Google, lebih banyak nota Xiaohongshu, lebih ramai pengikut dan kad cop ahli">
          {_ms_rcard()}
          {_ms_xcard()}
          {_ms_fcard()}
          {sb_mcard_html(MS_MCARD)}
          <span class="sbr-illu">Ilustrasi</span>
        </div>
      </div>
    </section>

{sb_jump_html(MS_JUMP)}

{ms_results()}

    <section class="tile tile-dark" id="cara">
      <div class="wrap">
        {head('Cara ia berfungsi', '4 langkah, lebih kurang 1 minit', 'Pelanggan sentiasa siarkan ulasan sendiri, dalam kata-kata mereka sendiri. Scan Buddy tidak pernah siarkan bagi pihak mereka dan tidak mereka-reka butiran yang mereka tidak beri.')}
        <ol class="sbx-steps">{steps}</ol>
      </div>
    </section>

{sb_feats_html(MS_FEATS)}

    <section class="tile tile-dark" id="staff">
      <div class="wrap">
        {head('Petua kakitangan: latih pasukan dalam 5 minit', 'Petua kakitangan', 'Kedai yang dapat paling banyak ulasan buat satu perkara mudah: kakitangan menjemput pelanggan pada masa yang tepat.')}
        <div class="sbx-staff-photos">
          <figure data-rv>{_photo('staff', 'Kakitangan kafe menunjuk ke arah dirian kod QR di sebelah terminal kad sementara pelanggan melihatnya')}<figcaption>Di kaunter: tunjukkan semasa mereka membayar</figcaption></figure>
          <figure data-rv>{_photo('table', 'Dirian kod QR kecil di atas meja restoran, di sebelah sepinggan nasi lemak dan teh tarik ais')}<figcaption>Di meja: dirian kecil yang boleh diimbas sambil duduk</figcaption></figure>
        </div>
        <div class="sbx-staff sbx-staff-np">
          <div class="sbx-tips">
            <div class="sbx-tip" data-rv><h3>Di mana hendak letak</h3><ul class="ticks"><li>Di kaunter atau sebelah terminal kad</li><li>Dirian kecil di setiap meja</li><li>Pada menu, resit dan beg bungkus</li><li>Di pintu masuk atau ruang menunggu</li></ul></div>
            <div class="sbx-tip" data-rv><h3>Bila hendak minta</h3><ul class="ticks"><li>Bila pelanggan kata sedap atau puas hati</li><li>Semasa membayar dan memulangkan baki</li><li>Selepas rawatan, kelas atau servis selesai</li></ul></div>
          </div>
        </div>
        <p class="sbx-note sbx-rule" data-rv>Jemput setiap pelanggan dengan cara yang sama, sama ada pengalaman mereka baik atau tidak. Jangan beri diskaun atau hadiah sebagai tukaran ulasan: Google dan platform lain melarangnya.</p>
      </div>
    </section>

    <section class="tile tile-dark" id="plans">
      <div class="wrap sbp-in" id="sb-plans-in">
        {ms_plans_inner(MY)}
      </div>{sb_sg_tpl('sb-plans-in', '<div class="wrap sbp-in sbp-in-sg" id="sb-plans-in">' + sb_plans_inner(SG, swap=True) + '\n      </div>', lang='en')}
    </section>

{ms_offers()}

{sb_grow_html(MS_GROW, CONV)}

{sb_faqx_html('soalan', 'Soalan lazim', 'Lihat soalan lazim', 'Tutup soalan lazim', faq)}

    <section class="cta" id="contact">
      {arches('arches-centre')}
      <h2 class="h2" data-rv>Mula kumpul ulasan sebenar minggu ini.</h2>
      <p class="lede" data-rv>Ada soalan dulu? WhatsApp kami dan kami tunjukkan demo secara langsung.</p>
      <div class="btn-row" data-rv><a class="btn btn-primary btn-lg" href="{wa(MS_WA)}" onclick="{CONV}" target="_blank" rel="noopener">WhatsApp kami</a></div>
      <div class="cta-meta" data-rv><span>Malaysia · Singapura</span><span>BM · English · 中文</span></div>
    </section>'''


def ms_ld():
    url = SITE + MS_SLUG

    def offer(name, price, unit, dur, pay, qty=1):
        return {'@type': 'Offer', 'name': name, 'price': str(price), 'priceCurrency': 'MYR', 'url': MY.pay.get(pay) or url + '#plans',
                'availability': 'https://schema.org/InStock', 'category': 'subscription',
                'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': str(price), 'priceCurrency': 'MYR', 'unitCode': unit,
                                       'billingDuration': dur, 'referenceQuantity': {'@type': 'QuantitativeValue', 'value': qty, 'unitCode': unit}}}
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': MS_TITLE.split(' | ')[0], 'description': MS_DESC, 'inLanguage': 'ms',
         'isPartOf': {'@id': SITE + '#website'}, 'about': {'@id': SITE + 'scan-buddy#app'}},
        {'@type': 'SoftwareApplication', '@id': SITE + 'scan-buddy#app', 'name': 'Scan Buddy', 'description': MS_DEFINE, 'url': url,
         'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'inLanguage': ['ms', 'en', 'zh-Hans'], **SB_BRAND_LD,
         'offers': [offer('Scan Buddy bulanan', SB['m'], 'MON', 'P1M', 'sb_m'),
                    offer('Scan Buddy 6 bulan', SB['h'], 'MON', 'P6M', 'sb_h', 6),
                    offer('Scan Buddy tahunan', SB['y'], 'ANN', 'P1Y', 'sb_y')]},
        PROVIDER,
        {'@type': 'HowTo', 'name': 'Cara pelanggan tinggalkan ulasan dengan Scan Buddy', 'inLanguage': 'ms', 'totalTime': 'PT1M',
         'step': [{'@type': 'HowToStep', 'position': i, 'name': t, 'text': d, 'url': url + '#cara'} for i, (_, t, d, _) in enumerate(MS_STEPS[:3], 1)]},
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
