# Scan Buddy reseller (代理) programme: pages (public since the owner confirmed the terms).
#   /scan-buddy/reseller, /zh/scan-buddy/reseller, /ms/scan-buddy/reseller   (Malaysia, RM)
#   /sg/scan-buddy/reseller, /zh/sg/scan-buddy/reseller                        (Singapore, S$)
# exec'd inside build_site.py after blocks_sg.py. English and Chinese are Z(en, zh) pairs (the /zh pages come from
# build_zh like every other page); Malay is written here directly, so each text is one (en, zh, ms) triple.
# The terms are a draft for the owner: add ?draft to the URL to show the "draft, terms to be confirmed" banner.
#
# The programme numbers below must match the Scan Buddy app (scan-buddy repo, src/lib/reseller-config.ts), which pays
# the commission: tiers 20 / 25 / 30% by active paying shops (0-49 / 50+ / 100+) in each shop's first 12 months,
# then 15% on every renewal; payable the same month; 60-day link memory.
RSL_SLUG = 'scan-buddy/reseller'
RSL_TIERS = [('0–49', 20), ('50–99', 25), ('100+', 30)]
RSL_RENEW, RSL_MONTHS, RSL_DAYS, RSL_ADS_DAYS, RSL_LEAD_HOURS = 15, 12, 60, 30, 24
assert (RSL_TIERS[0][1], RSL_TIERS[-1][1], RSL_RENEW, RSL_MONTHS) == (SB_RSL['lo'], SB_RSL['hi'], SB_RSL['renew'], SB_RSL['months']), 'the Offers box on the Scan Buddy page (SB_RSL in blocks_sb.py) no longer matches the reseller programme'
RSL_CODE = 'R7K2QH'   # an example code (the real ones come from the admin console)
RSL_EXAMPLE_SHOPS = 10
RSL_UPDATED = ('Last updated: 5 December 2026', '最后更新：2026 年 12 月 5 日', 'Kemas kini terakhir: 5 Disember 2026')


_RSL_ZH_SITE = json.load(open(os.path.join(ROOT, 'tools', 'i18n', 'zh.json'), encoding='utf8'))
RSL_ZH_KEPT = {}


def _rz(en, zh):
    """Z(en, zh), except that a text the site already translates keeps its existing Chinese (so these pages never
    change the wording of another page). RSL_ZH_KEPT lists those texts."""
    import insights as _ins
    k = ' '.join(en.split())
    have = _ins.PAIRS.get(k, _RSL_ZH_SITE.get(k))
    if have is not None and have != zh:
        RSL_ZH_KEPT[k] = (have, zh)
        return en
    return Z(en, zh)


def _rt(lang):
    """t(en, zh, ms): the Malay text on the Malay page, otherwise the English text (its Chinese goes to the /zh build)."""
    return (lambda en, zh, ms: ms) if lang == 'ms' else (lambda en, zh, ms: _rz(en, zh))


def _rmoney(rg, n):
    """RM1,798 or RM1,348.50: cents only when the amount has them."""
    return f'{rg.cur}{n:,.2f}' if n != int(n) else f'{rg.cur}{int(n):,}'


def rsl_numbers(rg):
    """Worked example: yearly price, total paid by the example shops, year 1 commission, renewal commission a year."""
    price = rg.sb['y']
    total = RSL_EXAMPLE_SHOPS * price
    return price, total, total * RSL_TIERS[0][1] / 100, total * RSL_RENEW / 100


def rsl_apply_msg(lang, rg):
    if lang == 'ms':
        return 'Hai, saya ingin memohon menjadi penjual semula Scan Buddy.'
    if rg is SG:
        return _rz("Hi, I'm in Singapore and I'd like to apply to be a Scan Buddy reseller.", '你好，我在新加坡，想申请成为 Scan Buddy 代理。')
    return _rz("Hi, I'd like to apply to be a Scan Buddy reseller.", '你好，我想申请成为 Scan Buddy 代理。')


def rsl_terms(t, rg):
    """The numbered programme terms: (heading, [paragraphs], [(label, text) prohibited items])."""
    mp = _rmoney(rg, rg.sb['m'])
    mc = f"{rg.cur}{rg.sb['m'] * RSL_TIERS[0][1] / 100:,.2f}"
    return [
        (t('The programme', '计划说明', 'Program ini'), [
            t('The Scan Buddy Reseller Programme (the "Programme") is run by Top Creation Media, registration number 202303107067 ("TCM"). These terms apply between TCM and each reseller TCM approves ("you").',
              'Scan Buddy 代理计划（“本计划”）由 Top Creation Media（注册号码 202303107067，“TCM”）经营。本条款适用于 TCM 与每一位经 TCM 批准的代理（“你”）。',
              'Program Penjual Semula Scan Buddy ("Program") dikendalikan oleh Top Creation Media, nombor pendaftaran 202303107067 ("TCM"). Terma ini terpakai antara TCM dan setiap penjual semula yang diluluskan oleh TCM ("anda").')], []),
        (t('Eligibility and approval', '资格与批准', 'Kelayakan dan kelulusan'), [
            t('Individuals and businesses in Malaysia and Singapore may apply on WhatsApp. TCM decides every application and may refuse one without giving a reason.',
              '马来西亚和新加坡的个人与企业都可以通过 WhatsApp 申请。每一份申请由 TCM 决定，TCM 可以不说明理由而拒绝。',
              'Individu dan perniagaan di Malaysia dan Singapura boleh memohon melalui WhatsApp. TCM memutuskan setiap permohonan dan boleh menolak tanpa memberi sebab.'),
            t('You become a reseller only when TCM creates your reseller account and gives you your reseller code and link. There is no public sign-up.',
              '只有在 TCM 为你开设代理账户，并给你代理码和专属链接后，你才正式成为代理。本计划不开放公开注册。',
              'Anda menjadi penjual semula hanya selepas TCM membuka akaun penjual semula anda dan memberi kod serta pautan penjual semula anda. Tiada pendaftaran awam.')], []),
        (t('What earns commission', '哪些付款有佣金', 'Apa yang layak mendapat komisen'), [
            t('Only Scan Buddy subscription payments (monthly or yearly) made by a shop attributed to you earn commission.',
              '只有归属于你的商家所支付的 Scan Buddy 订阅费用（月付或年付）才有佣金。',
              'Hanya bayaran langganan Scan Buddy (bulanan atau tahunan) oleh kedai yang dikaitkan dengan anda layak mendapat komisen.'),
            t('The TCM AI Academy plans (Monthly and Yearly), the Masterclass, courses, marketing services and every other TCM product earn no commission, even when they include Scan Buddy.',
              'TCM AI 学院配套（月付和年付）、大师班、各类课程、营销服务以及 TCM 其他所有产品都没有佣金，即使其中包含 Scan Buddy。',
              'Pelan TCM AI Academy (Bulanan dan Tahunan), Masterclass, kursus, perkhidmatan pemasaran dan semua produk TCM lain tidak layak mendapat komisen, walaupun ia termasuk Scan Buddy.'),
            t('Commission is worked out on the amount the shop actually paid for each Scan Buddy payment, in the currency it paid (RM or S$), and is paid in that currency.',
              '佣金按商家每一次 Scan Buddy 付款的实际金额计算，以商家付款的货币（RM 或 S$）计算，并以同一货币支付。',
              'Komisen dikira atas jumlah sebenar yang dibayar oleh kedai bagi setiap bayaran Scan Buddy, dalam mata wang kedai itu membayar (RM atau S$), dan dibayar dalam mata wang yang sama.'),
            t(f'Commission is recorded automatically from Stripe each time a payment succeeds, on monthly plans as well as yearly plans. Example: a shop pays {mp} for a month, and at the 20% rate you earn {mc}.',
              f'每一次付款成功后，佣金由 Stripe 自动记录，月付和年付都一样。例子：商家付一个月 {mp}，按 20% 佣金率，你可得 {mc}。',
              f'Komisen direkodkan secara automatik daripada Stripe setiap kali bayaran berjaya, bagi pelan bulanan dan juga tahunan. Contoh: kedai membayar {mp} untuk sebulan, dan pada kadar 20% anda mendapat {mc}.')], []),
        (t("Rates in a shop's first 12 months", '商家头 12 个月的佣金率', 'Kadar dalam 12 bulan pertama kedai'), [
            t('Every payment a shop makes in the 12 months after its first Scan Buddy payment earns your tier rate: 20% while you have 0 to 49 active paying shops, 25% from 50, and 30% from 100.',
              '商家首次支付 Scan Buddy 后的 12 个月内，每一次付款按你的级别佣金率计算：有效付费商家 0 至 49 家为 20%，50 家起为 25%，100 家起为 30%。',
              'Setiap bayaran yang dibuat oleh kedai dalam 12 bulan selepas bayaran Scan Buddy pertamanya mendapat kadar peringkat anda: 20% semasa anda ada 0 hingga 49 kedai aktif yang membayar, 25% mulai 50, dan 30% mulai 100.'),
            t('An active paying shop is a shop attributed to you whose Scan Buddy subscription is paid up and not cancelled or overdue.',
              '有效付费商家，是指归属于你、Scan Buddy 订阅已付清且未取消或逾期的商家。',
              'Kedai aktif yang membayar ialah kedai yang dikaitkan dengan anda dan langganan Scan Buddynya sudah dibayar, tidak dibatalkan dan tidak tertunggak.'),
            t('The rate is fixed when each payment is made. Reaching a higher tier raises the rate for later payments only, never for earlier ones, and a later drop in your count never reduces commission already earned.',
              '佣金率在每一笔付款发生时固定。升到更高级别后，只有之后的付款适用新佣金率，不追溯以前的付款；之后商家数量减少，也不会减少已赚到的佣金。',
              'Kadar ditetapkan semasa setiap bayaran dibuat. Naik ke peringkat lebih tinggi hanya menaikkan kadar bagi bayaran selepas itu, tidak bagi bayaran sebelumnya, dan bilangan kedai yang turun kemudian tidak mengurangkan komisen yang sudah diperoleh.')], []),
        (t('Renewal commission', '续费佣金', 'Komisen pembaharuan'), [
            t('Every payment a shop makes after its first 12 months earns a flat 15% renewal commission, for as long as the shop keeps paying and you remain a reseller in good standing.',
              '商家头 12 个月之后的每一次付款，按固定 15% 计算续费佣金；只要商家继续付费，而你仍是信誉良好的代理，就一直有。',
              'Setiap bayaran yang dibuat oleh kedai selepas 12 bulan pertamanya mendapat komisen pembaharuan tetap 15%, selagi kedai itu terus membayar dan anda kekal sebagai penjual semula yang bereputasi baik.')], []),
        (t('Payout: the same month', '结算：当月', 'Bayaran: bulan yang sama'), [
            t('There is no holding period. Commission is payable in the same month the shop pays.',
              '没有冻结期。商家在哪个月付款，佣金就在同一个月可以结算。',
              'Tiada tempoh tahanan. Komisen boleh dibayar pada bulan yang sama kedai membayar.'),
            t('Each monthly payout covers every payment made in that calendar month (Malaysia time). TCM pays it by bank transfer to the account you give TCM, in the currency of the payments.',
              '每月结算包含该日历月（马来西亚时间）内的所有付款，TCM 以银行转账付到你提供的账户，货币与商家付款的货币相同。',
              'Setiap bayaran bulanan merangkumi semua bayaran yang dibuat dalam bulan kalendar itu (waktu Malaysia). TCM membayarnya melalui pindahan bank ke akaun yang anda berikan kepada TCM, dalam mata wang bayaran tersebut.'),
            t('Your reseller dashboard shows each payment, its rate and amount, and every payout.',
              '你的代理后台会显示每一笔付款、佣金率与金额，以及每一次结算。',
              'Papan pemuka penjual semula anda menunjukkan setiap bayaran, kadar dan jumlahnya, serta setiap bayaran komisen.')], []),
        (t('Refunds and chargebacks', '退款与拒付', 'Bayaran balik dan caj balik'), [
            t('If a Scan Buddy payment is refunded, in full or in part, or the card holder disputes it (a chargeback), the commission on it is reversed.',
              '如果某笔 Scan Buddy 付款全额或部分退款，或持卡人提出争议（拒付），该笔付款的佣金会被撤回。',
              'Jika bayaran Scan Buddy dipulangkan, sepenuhnya atau sebahagian, atau pemegang kad mempertikaikannya (caj balik), komisen ke atasnya ditarik balik.'),
            t('The reversal is a negative clawback line that is deducted from your next payout. If it is larger than that payout, the rest is deducted from the payouts after it.',
              '撤回会以一条负数的追回记录，从你的下一次结算中扣除；如果金额超过下一次结算，余额会从之后的结算中继续扣除。',
              'Penarikan balik ialah baris tuntutan balik negatif yang ditolak daripada bayaran komisen anda yang seterusnya. Jika ia lebih besar daripada bayaran itu, bakinya ditolak daripada bayaran berikutnya.')], []),
        (t('Attribution', '商家归属', 'Pengaitan kedai'), [
            t('A shop is attributed to you when it pays for Scan Buddy after opening the Scan Buddy page from your reseller link (within 60 days of the click, on the same phone or browser), or when it types your reseller code in the referral code (推荐码) field when it registers or applies for its shop.',
              '商家通过你的代理链接打开 Scan Buddy 页面后付款（点击后 60 天内、同一部手机或浏览器），或在注册账户、申请开店时在“推荐码”栏填写你的代理码，该商家就归属于你。',
              'Sesebuah kedai dikaitkan dengan anda apabila ia membayar Scan Buddy selepas membuka halaman Scan Buddy melalui pautan penjual semula anda (dalam 60 hari selepas klik, pada telefon atau pelayar yang sama), atau apabila ia menaip kod penjual semula anda dalam ruangan "Kod rujukan" semasa mendaftar atau memohon kedainya.'),
            t('Attribution is first touch: the first reseller link or code that brings the shop in counts. Once attributed, the shop stays yours for all its future Scan Buddy payments.',
              '归属以第一次接触为准：第一个带来该商家的代理链接或代理码有效。一旦归属，该商家以后所有的 Scan Buddy 付款都归你。',
              'Pengaitan berdasarkan sentuhan pertama: pautan atau kod penjual semula pertama yang membawa kedai itu dikira. Selepas dikaitkan, kedai itu kekal milik anda bagi semua bayaran Scan Buddy pada masa hadapan.'),
            t('Only new shops can be attributed. A shop that has already paid for Scan Buddy, or is already attributed to another reseller, is not attributed to you.',
              '只有新商家才能归属。已经付过 Scan Buddy 费用、或已归属其他代理的商家，不会归属于你。',
              'Hanya kedai baharu boleh dikaitkan. Kedai yang sudah pernah membayar Scan Buddy, atau sudah dikaitkan dengan penjual semula lain, tidak dikaitkan dengan anda.'),
            t("Browsers can block or clear the link memory. TCM's records decide attribution: if you believe a shop was missed or attributed wrongly, tell TCM and TCM will review it. TCM may correct an attribution, and every change is logged.",
              '浏览器可能会阻止或清除链接记录。归属以 TCM 的记录为准：如果你认为某家商家漏记或记错，请告诉 TCM，TCM 会复核。TCM 可以更正归属，每次更改都有记录。',
              'Pelayar boleh menyekat atau memadam ingatan pautan. Rekod TCM menentukan pengaitan: jika anda rasa sesebuah kedai tertinggal atau salah dikaitkan, beritahu TCM dan TCM akan menyemaknya. TCM boleh membetulkan pengaitan, dan setiap perubahan direkodkan.')], []),
        (t('No self-referral', '不可推荐自己', 'Tiada rujukan sendiri'), [
            t('You cannot earn commission on your own shop, or on a shop you own or control, including any shop registered with your email address. Such payments earn no commission.',
              '你不能从自己的店，或你拥有或控制的店赚取佣金，包括任何用你的电邮注册的店。这类付款没有佣金。',
              'Anda tidak boleh mendapat komisen daripada kedai anda sendiri, atau kedai yang anda miliki atau kawal, termasuk mana-mana kedai yang didaftarkan dengan alamat e-mel anda. Bayaran sedemikian tidak layak mendapat komisen.')], []),
        (t('No stacking', '不重复奖励', 'Tiada ganjaran berganda'), [
            t('A shop attributed to you does not also earn a Scan Buddy merchant referral reward (the free month a shop owner gets for referring another shop). When both apply, the reseller attribution wins and the merchant referral is recorded as not rewarded.',
              '归属于你的商家，不会同时产生 Scan Buddy 商家推荐奖励（商家推荐另一家店所得的免费一个月）。两者同时出现时，以代理归属为准，商家推荐会记录为不奖励。',
              'Kedai yang dikaitkan dengan anda tidak juga memberi ganjaran rujukan peniaga Scan Buddy (sebulan percuma yang diterima pemilik kedai kerana merujuk kedai lain). Jika kedua-duanya berlaku, pengaitan penjual semula diutamakan dan rujukan peniaga direkodkan sebagai tidak diberi ganjaran.'),
            t('This changes nothing for a shop owner who adds a branch of their own shop.',
              '商家老板为自己的店增加分店，不受这一条影响。',
              'Ini tidak mengubah apa-apa bagi pemilik kedai yang menambah cawangan kedainya sendiri.')], []),
        (t('Prohibited conduct', '禁止行为', 'Perbuatan yang dilarang'), [t('You must not:', '你不可以：', 'Anda tidak boleh:')], [
            (t('Spam:', '发送垃圾信息：', 'Menghantar spam:'),
             t('send bulk or unsolicited messages, or message people who have not agreed to hear from you.',
               '群发信息，或主动发送对方没有同意接收的信息。',
               'menghantar mesej pukal atau mesej yang tidak diminta, atau menghubungi orang yang tidak bersetuju menerima mesej anda.')),
            (t('Fake or paid reviews:', '虚假或付费评价：', 'Ulasan palsu atau berbayar:'),
             t('write fake reviews, offer or arrange any reward for reviews, or tell shops to reward customers for reviews.',
               '写假评价、为评价提供或安排任何奖励，或叫商家奖励顾客留评价。',
               'menulis ulasan palsu, menawarkan atau mengatur apa-apa ganjaran untuk ulasan, atau menyuruh kedai memberi ganjaran kepada pelanggan untuk ulasan.')),
            (t('Misleading claims:', '误导性宣传：', 'Dakwaan mengelirukan:'),
             t('promise more reviews, a 5-star rating, a higher ranking or any other result. Describe Scan Buddy only as TCM does.',
               '保证更多评价、5 星评分、更高排名或任何其他效果。介绍 Scan Buddy 时只能依照 TCM 的说法。',
               'menjanjikan lebih banyak ulasan, penarafan 5 bintang, kedudukan lebih tinggi atau apa-apa hasil lain. Terangkan Scan Buddy hanya seperti yang TCM terangkan.')),
            (t('Bidding on our brand:', '竞价我们的品牌：', 'Membida jenama kami:'),
             t('bid on "Scan Buddy", "Top Creation Media", "TCM" or similar words in search ads, or use them in your ad account, domain, page or profile names.',
               '在搜索广告中竞价“Scan Buddy”“Top Creation Media”“TCM”或相似字词，或把这些字词用在你的广告账户、域名、专页或个人资料名称中。',
               'membida "Scan Buddy", "Top Creation Media", "TCM" atau perkataan seumpamanya dalam iklan carian, atau menggunakannya dalam nama akaun iklan, domain, halaman atau profil anda.')),
            (t('Impersonating TCM:', '冒充 TCM：', 'Menyamar sebagai TCM:'),
             t("present yourself as TCM, a TCM employee or an official TCM office, or use the TCM or Scan Buddy logo without TCM's written permission.",
               '自称是 TCM、TCM 员工或 TCM 官方办事处，或未经 TCM 书面同意使用 TCM 或 Scan Buddy 的标志。',
               'memperkenalkan diri sebagai TCM, pekerja TCM atau pejabat rasmi TCM, atau menggunakan logo TCM atau Scan Buddy tanpa kebenaran bertulis TCM.')),
            (t('Taking payment yourself:', '自行收款：', 'Mengutip bayaran sendiri:'),
             t('collect money from a shop for Scan Buddy or charge it any extra fee. Shops pay TCM directly.',
               '向商家收取 Scan Buddy 费用或任何额外费用。商家直接付款给 TCM。',
               'mengutip wang daripada kedai untuk Scan Buddy atau mengenakan apa-apa caj tambahan. Kedai membayar terus kepada TCM.')),
        ]),
        (t('Ads plan', '广告计划', 'Pelan iklan'), [
            t('TCM may offer an ads plan to selected resellers: TCM runs Scan Buddy ads and sends the leads to your WhatsApp. TCM decides who joins and when it starts.',
              'TCM 可以为部分代理提供广告计划：由 TCM 投放 Scan Buddy 广告，并把潜在客户发到你的 WhatsApp。由 TCM 决定谁参加以及何时开始。',
              'TCM boleh menawarkan pelan iklan kepada penjual semula terpilih: TCM menjalankan iklan Scan Buddy dan menghantar prospek ke WhatsApp anda. TCM memutuskan siapa yang menyertai dan bila ia bermula.'),
            t('Every lead belongs to TCM. You must contact each lead within 24 hours of receiving it.',
              '所有潜在客户都属于 TCM。你必须在收到每一位潜在客户后 24 小时内联系对方。',
              'Setiap prospek adalah milik TCM. Anda mesti menghubungi setiap prospek dalam masa 24 jam selepas menerimanya.'),
            t('Use leads only to sell Scan Buddy. Never use them for any other product or service, and never sell, share or pass them to anyone else.',
              '潜在客户只能用来销售 Scan Buddy，绝不可用于其他产品或服务，也绝不可出售、分享或转交给任何人。',
              'Gunakan prospek hanya untuk menjual Scan Buddy. Jangan sekali-kali menggunakannya untuk produk atau perkhidmatan lain, dan jangan menjual, berkongsi atau menyerahkannya kepada sesiapa.'),
            t("Handle leads under Malaysia's Personal Data Protection Act (PDPA) and, for Singapore leads, Singapore's PDPA: keep them secure, delete every lead and every copy when the ads plan ends or you leave the Programme, and confirm the deletion to TCM if asked.",
              '必须依照马来西亚《2010 年个人资料保护法》（PDPA）处理潜在客户资料，新加坡的潜在客户则依照新加坡《个人资料保护法》（PDPA）：妥善保管；广告计划结束或你退出本计划时，删除所有潜在客户资料及副本；TCM 要求时须确认已删除。',
              'Kendalikan prospek mengikut Akta Perlindungan Data Peribadi (PDPA) Malaysia dan, bagi prospek di Singapura, PDPA Singapura: simpan dengan selamat, padam setiap prospek dan setiap salinan apabila pelan iklan tamat atau anda keluar daripada Program, dan sahkan pemadaman kepada TCM jika diminta.'),
            t('TCM may cancel the ads plan if 30 days pass with no new paid shop.',
              '如果连续 30 天没有新的付费商家，TCM 可以取消广告计划。',
              'TCM boleh membatalkan pelan iklan jika 30 hari berlalu tanpa kedai baharu yang membayar.')], []),
        (t('Suspension, termination and forfeiture', '暂停、终止与没收', 'Penggantungan, penamatan dan pelucutan'), [
            t('TCM may suspend your reseller account or end your participation at any time. While suspended, you earn no new commission, and unpaid commission is withheld until TCM decides to release or forfeit it.',
              'TCM 可以随时暂停你的代理账户或终止你参与本计划。暂停期间，你不会赚到新的佣金，未结算的佣金会被暂扣，直到 TCM 决定发放或没收。',
              'TCM boleh menggantung akaun penjual semula anda atau menamatkan penyertaan anda pada bila-bila masa. Semasa digantung, anda tidak mendapat komisen baharu, dan komisen yang belum dibayar ditahan sehingga TCM memutuskan untuk melepaskan atau melucutkannya.'),
            t('If you breach these terms, especially clauses 11 and 12, TCM may end your participation at once, you forfeit all unpaid commission, and TCM may reverse commission earned through the breach.',
              '如果你违反本条款，特别是第 11 条和第 12 条，TCM 可以立即终止你的参与，你将失去所有未结算的佣金，TCM 也可以撤回因违规而赚到的佣金。',
              'Jika anda melanggar terma ini, terutamanya fasal 11 dan 12, TCM boleh menamatkan penyertaan anda serta-merta, anda kehilangan semua komisen yang belum dibayar, dan TCM boleh menarik balik komisen yang diperoleh melalui pelanggaran itu.'),
            t('If your participation ends for any other reason, TCM pays the commission earned up to the end date, less any clawbacks. Payments made after the end date earn no commission.',
              '如果因为其他原因终止参与，TCM 会支付截至终止日已赚到的佣金，并扣除任何追回金额。终止日之后的付款没有佣金。',
              'Jika penyertaan anda tamat atas sebab lain, TCM membayar komisen yang diperoleh sehingga tarikh tamat, ditolak sebarang tuntutan balik. Bayaran yang dibuat selepas tarikh tamat tidak layak mendapat komisen.')], []),
        (t('Confidentiality', '保密', 'Kerahsiaan'), [
            t('Shop details in your dashboard, and any information TCM shares with you, are confidential. Use them only for the Programme.',
              '你后台里的商家资料，以及 TCM 与你分享的任何资料都属于机密，只能用于本计划。',
              'Butiran kedai dalam papan pemuka anda, dan apa-apa maklumat yang TCM kongsi dengan anda, adalah sulit. Gunakannya hanya untuk Program.')], []),
        (t('Changes to these terms', '条款修改', 'Perubahan terma'), [
            t("TCM may change these terms, including the rates, with at least 14 days' notice by WhatsApp, email or on this page. A change applies only to payments made after it takes effect, never to commission already earned. If you do not accept a change, you may leave the Programme.",
              'TCM 可以修改本条款（包括佣金率），并会至少提前 14 天通过 WhatsApp、电邮或本页通知。修改只适用于生效后的付款，不影响已赚到的佣金。如果你不接受修改，可以退出本计划。',
              'TCM boleh mengubah terma ini, termasuk kadar komisen, dengan notis sekurang-kurangnya 14 hari melalui WhatsApp, e-mel atau di halaman ini. Perubahan hanya terpakai bagi bayaran selepas ia berkuat kuasa, tidak sekali-kali bagi komisen yang sudah diperoleh. Jika anda tidak menerima perubahan, anda boleh keluar daripada Program.')], []),
        (t('Independent contractor', '独立承包人', 'Kontraktor bebas'), [
            t("You take part as an independent contractor, not as an employee, partner or legal agent of TCM. You cannot sign anything or make promises on TCM's behalf.",
              '你以独立承包人的身份参与，不是 TCM 的员工、合伙人或法定代表。你不能代表 TCM 签署任何文件或作出承诺。',
              'Anda menyertai sebagai kontraktor bebas, bukan pekerja, rakan kongsi atau wakil sah TCM. Anda tidak boleh menandatangani apa-apa atau membuat janji bagi pihak TCM.'),
            t('You pay your own costs and are responsible for your own taxes and any registration your business needs. TCM pays no salary, allowance, EPF, SOCSO or CPF.',
              '你自行承担费用，并自行负责你的税务及业务所需的任何注册。TCM 不支付薪水、津贴、EPF、SOCSO 或 CPF。',
              'Anda menanggung kos sendiri dan bertanggungjawab atas cukai sendiri serta apa-apa pendaftaran yang diperlukan oleh perniagaan anda. TCM tidak membayar gaji, elaun, KWSP, PERKESO atau CPF.')], []),
        (t('Governing law', '适用法律', 'Undang-undang yang mentadbir'), [
            t('These terms are governed by the laws of Malaysia. Questions? WhatsApp TCM at +60 12-781 6121.',
              '本条款受马来西亚法律管辖。有疑问请 WhatsApp TCM：+60 12-781 6121。',
              'Terma ini tertakluk kepada undang-undang Malaysia. Ada soalan? WhatsApp TCM di +60 12-781 6121.')], []),
    ]


def rsl_faq(t):
    return [
        (t('Who can become a reseller?', '谁可以成为代理？', 'Siapa boleh menjadi penjual semula?'),
         t('Anyone who already talks to shop owners: marketing freelancers, POS, signage and printing suppliers, business consultants, and shop owners with a wide network. TCM approves every reseller. WhatsApp us to apply.',
           '任何经常接触商家老板的人：营销自由工作者、POS、招牌与印刷供应商、商业顾问，以及人脉广的店主。每一位代理都由 TCM 批准，欢迎 WhatsApp 我们申请。',
           'Sesiapa yang sudah biasa berurusan dengan pemilik kedai: pekerja bebas pemasaran, pembekal POS, papan tanda dan percetakan, perunding perniagaan, dan pemilik kedai yang mempunyai rangkaian luas. TCM meluluskan setiap penjual semula. WhatsApp kami untuk memohon.')),
        (t('What earns commission?', '哪些付款有佣金？', 'Apa yang layak mendapat komisen?'),
         t('Scan Buddy subscriptions only, monthly or yearly, paid by shops attributed to you. The TCM AI Academy plans, the Masterclass and courses do not earn commission.',
           '只有归属于你的商家支付的 Scan Buddy 订阅（月付或年付）。TCM AI 学院配套、大师班和课程没有佣金。',
           'Langganan Scan Buddy sahaja, bulanan atau tahunan, yang dibayar oleh kedai yang dikaitkan dengan anda. Pelan TCM AI Academy, Masterclass dan kursus tidak layak.')),
        (t('When do I get paid?', '什么时候拿到佣金？', 'Bila saya dibayar?'),
         t('There is no waiting period. Commission is payable in the same month the shop pays: each monthly payout covers every payment made in that calendar month. If a payment is later refunded or charged back, the commission on it is deducted from your next payout.',
           '没有等待期。商家在哪个月付款，佣金就在同一个月结算：每月结算包含该月内的所有付款。如果之后有付款被退款或拒付，该笔佣金会从你的下一次结算中扣除。',
           'Tiada tempoh menunggu. Komisen boleh dibayar pada bulan yang sama kedai membayar: setiap bayaran bulanan merangkumi semua bayaran dalam bulan kalendar itu. Jika bayaran kemudian dipulangkan atau dicaj balik, komisen ke atasnya ditolak daripada bayaran anda yang seterusnya.')),
        (t('Does the rate go up for shops I already have?', '我升级后，原有商家的佣金率也会提高吗？', 'Adakah kadar naik bagi kedai yang sedia ada?'),
         t('Each payment keeps the rate it was earned at. Once you reach 50 or 100 active paying shops, every payment after that earns the higher rate, including payments from shops you already had, as long as they are still in their first 12 months.',
           '每一笔付款保持当时的佣金率。当你达到 50 或 100 家有效付费商家后，之后的每一笔付款都按更高的佣金率计算，包括原有商家的付款，只要它们仍在头 12 个月内。',
           'Setiap bayaran kekal pada kadar semasa ia diperoleh. Apabila anda mencapai 50 atau 100 kedai aktif yang membayar, setiap bayaran selepas itu mendapat kadar lebih tinggi, termasuk bayaran daripada kedai sedia ada, selagi ia masih dalam 12 bulan pertamanya.')),
        (t('How does TCM know a shop came from me?', 'TCM 怎么知道商家是我带来的？', 'Bagaimana TCM tahu kedai itu datang daripada saya?'),
         t('Share your own link: it remembers you for 60 days on that phone or browser and adds your code to the payment. Or the shop types your reseller code in the referral code field when it registers. Once a shop is yours, it stays yours.',
           '分享你的专属链接：它会在那部手机或浏览器上记住你 60 天，并在付款时带上你的代理码。或者商家在注册时，在推荐码栏填写你的代理码。商家一旦归属于你，就一直归你。',
           'Kongsi pautan anda sendiri: ia mengingati anda selama 60 hari pada telefon atau pelayar itu dan menambah kod anda pada bayaran. Atau kedai menaip kod penjual semula anda dalam ruangan kod rujukan semasa mendaftar. Sekali kedai itu milik anda, ia kekal milik anda.')),
        (t('Can I earn on my own shop?', '我自己的店可以赚佣金吗？', 'Bolehkah saya dapat komisen daripada kedai sendiri?'),
         t('No. Your own shop, or any shop registered with your email, earns no commission.',
           '不可以。你自己的店，或任何用你的电邮注册的店，都没有佣金。',
           'Tidak. Kedai anda sendiri, atau mana-mana kedai yang didaftarkan dengan e-mel anda, tidak layak mendapat komisen.')),
        (t('What if a Scan Buddy merchant also referred the shop?', '如果这家店也是另一位 Scan Buddy 商家推荐的呢？', 'Bagaimana jika peniaga Scan Buddy juga merujuk kedai itu?'),
         t('The reseller wins. The shop owner who referred it does not get the free referral month for that shop.',
           '以代理为准。推荐的商家不会因这家店获得免费推荐月。',
           'Penjual semula diutamakan. Pemilik kedai yang merujuknya tidak mendapat sebulan percuma rujukan bagi kedai itu.')),
        (t('Do Malaysia and Singapore both count?', '马来西亚和新加坡的商家都算吗？', 'Adakah kedai di Malaysia dan Singapura dikira?'),
         t('Yes. Each shop pays in its own currency (RM or S$), and your commission on it is paid in that currency.',
           '都算。每家商家以自己的货币（RM 或 S$）付款，你从它赚的佣金也以同一货币支付。',
           'Ya. Setiap kedai membayar dalam mata wang sendiri (RM atau S$), dan komisen anda daripadanya dibayar dalam mata wang itu.')),
    ]


def _rsl_langs(lang, rg):
    t = _rt(lang)
    label = esc(t('Language', '语言', 'Bahasa'))
    if rg is SG:
        return (f'<nav class="sbx-langs" aria-label="{label}"><a href="/sg/{RSL_SLUG}" hreflang="en" lang="en" data-lang-switch>EN</a>'
                f'<span aria-hidden="true">·</span><a href="/zh/sg/{RSL_SLUG}" hreflang="zh-Hans" lang="zh-Hans">中文</a></nav>')
    sw = ' data-lang-switch' if lang != 'ms' else ''
    return (f'<nav class="sbx-langs" aria-label="{label}"><a href="/{RSL_SLUG}" hreflang="en" lang="en"{sw}>EN</a><span aria-hidden="true">·</span>'
            f'<a href="/zh/{RSL_SLUG}" hreflang="zh-Hans" lang="zh-Hans">中文</a><span aria-hidden="true">·</span>'
            f'<a href="/ms/{RSL_SLUG}" hreflang="ms" lang="ms">BM</a></nav>')


RSL_WA_ICO = ('<svg class="rsx-wa" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 1.8a8.2 8.2 0 1 1-4.2 15.2l-.3-.2-2.9.8.8-2.8-.2-.3A8.2 8.2 0 0 1 12 3.8Z"/>'
              '<path fill="currentColor" d="M8.7 7.3c-.3 0-.6.1-.8.4-.3.3-1 1-1 2.4 0 1.4 1 2.7 1.1 2.9.2.2 2 3.1 4.9 4.3 2.4.9 2.9.8 3.4.7.5 0 1.7-.7 1.9-1.3.2-.7.2-1.2.2-1.3-.1-.2-.3-.2-.6-.4l-2-1c-.3-.1-.5-.1-.7.2l-.9 1.100c-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.5-.5.3-.5c.1-.2 0-.4 0-.6l-.9-2.200c-.2-.5-.5-.5-.7-.5Z"/></svg>')
RSL_ICONS = {   # line icons for the "who it suits" cards
    'mega': '<path d="M4 10v4h3l6 4V6l-6 4H4Z"/><path d="M16.5 9a4 4 0 0 1 0 6"/><path d="M7 14v4h2.5"/>',
    'print': '<path d="M7 9V4h10v5"/><rect x="4" y="9" width="16" height="8" rx="2"/><path d="M7 14h10v6H7z"/>',
    'case': '<rect x="3.5" y="7.5" width="17" height="12" rx="2"/><path d="M9 7.5v-2h6v2"/><path d="M3.5 12.5h17"/>',
    'shop': '<path d="M4 10l1.5-5.500h13L20 10"/><path d="M4 10a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0 2.7 2.7 0 0 0 5.3 0"/><path d="M5.5 12.500V20h13v-7.5"/><path d="M10 20v-4h4v4"/>',
}


def _rsl_ico(k):
    return ('<svg class="rsx-ico" viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{RSL_ICONS[k]}</svg>')


def _rsl_earn(t, rg):
    """Hero card (gold outline, it is an earning highlight): what one shop's payment earns at the starting rate."""
    r = RSL_TIERS[0][1]
    M = lambda n: esc(_rz(_rmoney(rg, n), _rmoney(rg, n)))
    y, m = rg.sb['y'], rg.sb['m']
    rows = [
        (t('A shop pays for 1 year', '商家付 1 年', 'Kedai bayar 1 tahun'), y, y * r / 100, t('you earn', '你赚', 'anda dapat'), ''),
        (t('A shop pays for 1 month', '商家付 1 个月', 'Kedai bayar 1 bulan'), m, m * r / 100, t('you earn', '你赚', 'anda dapat'),
         t('each month it pays', '每付一个月', 'setiap bulan ia membayar')),
    ]
    rows_html = ''.join(
        f'<div class="rsx-earn-row"><div class="rsx-earn-from"><span>{esc(a)}</span><b>{M(p)}</b></div>'
        f'<span class="rsx-earn-arrow" aria-hidden="true">→</span>'
        f'<div class="rsx-earn-to"><span>{esc(lab)}</span><strong>{M(c)}</strong>{f"<small>{esc(tail)}</small>" if tail else ""}</div></div>'
        for a, p, c, lab, tail in rows)
    return f'''<div class="rsx-earn">
            <p class="rsx-earn-k">{esc(t(f'Your commission: {r}% to start', f'你的佣金：{r}% 起', f'Komisen anda: bermula {r}%'))}</p>
            {rows_html}
            <ul class="rsx-earn-foot">
              <li>{esc(t(f'Up to {RSL_TIERS[-1][1]}% with more shops', f'商家越多，最高 {RSL_TIERS[-1][1]}%', f'Sehingga {RSL_TIERS[-1][1]}% dengan lebih banyak kedai'))}</li>
              <li>{esc(t(f'{RSL_RENEW}% on every renewal after 12 months', f'12 个月后，每次续费 {RSL_RENEW}%', f'{RSL_RENEW}% setiap pembaharuan selepas 12 bulan'))}</li>
              <li>{esc(t('Paid the same month', '当月结算', 'Dibayar pada bulan yang sama'))}</li>
            </ul>
          </div>'''


def rsl_body(lang, rg):
    t = _rt(lang)
    price, total, y1, y2 = rsl_numbers(rg)
    M = lambda n, tail='': esc(_rz(_rmoney(rg, n) + tail, _rmoney(rg, n) + tail))   # amounts read the same in both languages
    apply_href = wa(rsl_apply_msg(lang, rg))
    apply = esc(t('Apply to be a reseller', '申请成为代理', 'Mohon jadi penjual semula'))
    if rg is SG:
        crumbs = f'<a href="/sg">{esc(Z("Singapore", "新加坡"))}</a> / <a href="/sg/scan-buddy">Scan Buddy</a> {esc(_rz("/ Reseller programme", "/ 代理计划"))}'
    elif lang == 'ms':
        crumbs = f'<a href="/">Laman utama</a> / <a href="/ms/scan-buddy">Scan Buddy</a> / Program penjual semula'
    else:
        crumbs = f'<a href="/">{esc(Z("Home", "首页"))}</a> / <a href="/scan-buddy">Scan Buddy</a> {esc(_rz("/ Reseller programme", "/ 代理计划"))}'
    logo = '<img class="sbx-logo" src="/assets/sb/brand/scan-buddy-logo-dark.svg" alt="Scan Buddy" width="320" height="80">' if SB_LOGO else ''
    chips = ''.join(f'<li>{esc(x)}</li>' for x in (
        t('Apply on WhatsApp, TCM reviews', 'WhatsApp 申请，TCM 审核', 'Mohon di WhatsApp, TCM semak'),
        t('Shops pay TCM directly', '商家直接付款给 TCM', 'Kedai bayar terus kepada TCM'),
        t('Paid the same month', '当月结算', 'Dibayar pada bulan yang sama')))
    sb_href = '/ms/scan-buddy' if lang == 'ms' else rg.pre + '/scan-buddy'
    hp = rg.sb.get('h')
    prices = [(t('1 month', '1 个月', '1 bulan'), rg.sb['m'])] + ([(t('6 months', '6 个月', '6 bulan'), hp)] if hp else []) + [(t('1 year', '1 年', '1 tahun'), rg.sb['y'])]
    prices_html = ''.join(f'<li><span>{esc(a)}</span><b>{M(n)}</b></li>' for a, n in prices)
    sell = [
        (t('What you sell', '你卖什么', 'Apa yang anda jual'),
         t('Scan Buddy: one QR code that brings a shop Google reviews, followers and a digital stamp card.',
           'Scan Buddy：一个二维码，帮商家带来 Google 评价、粉丝，还有电子集章卡。',
           'Scan Buddy: satu kod QR yang membawa ulasan Google, pengikut dan kad setem digital kepada kedai.'), ''),
        (t('What the shop pays', '商家付多少', 'Berapa kedai bayar'), '', f'<ul class="rsx-prices">{prices_html}</ul>'),
        (t('What you do', '你要做什么', 'Apa yang anda buat'),
         t('Introduce it and share your link. The shop pays TCM online, so you never collect money.',
           '介绍给商家，分享你的链接。商家在网上直接付款给 TCM，你不用收钱。',
           'Perkenalkan dan kongsi pautan anda. Kedai membayar TCM dalam talian, jadi anda tidak perlu mengutip wang.'), ''),
    ]
    sell_html = ''.join(f'<div class="rsx-sell-card" data-rv><h3>{esc(h)}</h3>{f"<p>{esc(d)}</p>" if d else ""}{extra}</div>' for h, d, extra in sell)
    steps = [
        (t('WhatsApp us to apply', 'WhatsApp 申请', 'WhatsApp kami untuk memohon'),
         t('Tell us who you are and which shops you know. TCM reviews every application.',
           '告诉我们你是谁、认识哪些商家。每一份申请都由 TCM 审核。',
           'Beritahu kami siapa anda dan kedai mana yang anda kenali. TCM menyemak setiap permohonan.')),
        (t('Get your code and link', '拿到代理码和链接', 'Dapatkan kod dan pautan anda'),
         t(f'Once approved, you get a reseller code such as {RSL_CODE}, your own link and a dashboard.',
           f'批准后，你会拿到代理码（例如 {RSL_CODE}）、专属链接和后台。',
           f'Selepas diluluskan, anda mendapat kod penjual semula seperti {RSL_CODE}, pautan sendiri dan papan pemuka.')),
        (t('Share it with shops', '分享给商家', 'Kongsi dengan kedai'),
         t('Send your link on WhatsApp. The shop subscribes on the Scan Buddy page, or types your code when it registers.',
           '在 WhatsApp 发送你的链接。商家在 Scan Buddy 页面订阅，或在注册时填写你的代理码。',
           'Hantar pautan anda di WhatsApp. Kedai melanggan di halaman Scan Buddy, atau menaip kod anda semasa mendaftar.')),
        (t('Get paid the same month', '当月拿佣金', 'Dibayar pada bulan yang sama'),
         t('Every Scan Buddy payment from your shops earns commission. Your dashboard shows each one.',
           '你的商家每付一次 Scan Buddy，你都有佣金。每一笔都在后台看得到。',
           'Setiap bayaran Scan Buddy daripada kedai anda mendapat komisen. Papan pemuka anda menunjukkan setiap satu.')),
    ]
    steps_html = ''.join(f'<li class="rsx-step" data-rv><span class="rsx-step-n" aria-hidden="true">{i}</span><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></li>'
                         for i, (a, b) in enumerate(steps, 1))
    who = [
        ('mega', t('Marketing freelancers', '营销自由工作者', 'Pekerja bebas pemasaran'),
         t('You already help shops get customers.', '你本来就在帮商家找顾客。', 'Anda sudah membantu kedai mendapat pelanggan.')),
        ('print', t('POS, signage and printing suppliers', 'POS、招牌、印刷供应商', 'Pembekal POS, papan tanda dan percetakan'),
         t('You visit shops every week.', '你每个星期都在跑商家。', 'Anda melawat kedai setiap minggu.')),
        ('case', t('Business consultants', '商业顾问', 'Perunding perniagaan'),
         t('Shop owners already ask you for advice.', '商家老板本来就会问你意见。', 'Pemilik kedai sudah meminta nasihat anda.')),
        ('shop', t('Shop owners with a wide network', '人脉广的店主', 'Pemilik kedai dengan rangkaian luas'),
         t('You know many other shop owners.', '你认识很多其他老板。', 'Anda kenal ramai pemilik kedai lain.')),
    ]
    who_html = ''.join(f'<li class="rsx-who-card" data-rv>{_rsl_ico(k)}<h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for k, a, b in who)
    tier_cards = ''.join(
        f'<li class="rsx-tier{" rsx-tier-top" if i == len(RSL_TIERS) - 1 else ""}"><strong>{r}%</strong><span>{esc(t(f"{n} shops", f"{n} 家商家", f"{n} kedai"))}</span></li>'
        for i, (n, r) in enumerate(RSL_TIERS))
    wa_apply = f'{RSL_WA_ICO}<span>{esc(t("Apply on WhatsApp", "WhatsApp 申请做代理", "Mohon di WhatsApp"))}</span>'
    tier_notes = [
        t('An active paying shop is one of your shops with a paid-up Scan Buddy subscription (not cancelled or overdue).',
          '有效付费商家：归属于你、Scan Buddy 订阅已付清（未取消、未逾期）的商家。',
          'Kedai aktif yang membayar ialah kedai anda yang langganan Scan Buddynya sudah dibayar (tidak dibatalkan atau tertunggak).'),
        t('The rate is fixed when each payment comes in. Reaching 50 or 100 raises the rate for later payments, not for earlier ones.',
          '佣金率在每笔付款进来时固定。达到 50 或 100 家后，之后的付款用新佣金率，不追溯以前的付款。',
          'Kadar ditetapkan semasa setiap bayaran masuk. Mencapai 50 atau 100 menaikkan kadar bagi bayaran selepas itu, bukan bayaran sebelumnya.'),
        t('Only Scan Buddy subscriptions count, monthly or yearly. The TCM AI Academy plans, the Masterclass and courses do not.',
          '只计算 Scan Buddy 订阅（月付或年付），TCM AI 学院配套、大师班和课程不算。',
          'Hanya langganan Scan Buddy dikira, bulanan atau tahunan. Pelan TCM AI Academy, Masterclass dan kursus tidak dikira.'),
        t('Commission is in the currency the shop pays: RM or S$.', '佣金以商家付款的货币计算：RM 或 S$。', 'Komisen dalam mata wang kedai membayar: RM atau S$.'),
    ]
    ads_points = [
        t('Leads go to your WhatsApp and belong to TCM. Contact each one within 24 hours.', '潜在客户会发到你的 WhatsApp，但属于 TCM；每一位都要在 24 小时内联系。', 'Prospek dihantar ke WhatsApp anda dan adalah milik TCM. Hubungi setiap satu dalam masa 24 jam.'),
        t('Use leads only to sell Scan Buddy: never for other products, and never sell or share them.',
          '潜在客户只能用来卖 Scan Buddy：不可用于其他产品，也不可出售或分享。',
          'Gunakan prospek hanya untuk menjual Scan Buddy: bukan untuk produk lain, dan jangan jual atau kongsi.'),
        t('Handle leads under the PDPA and delete them when you leave the ads plan.', '依照 PDPA 处理客户资料，退出广告计划时全部删除。',
          'Kendalikan prospek mengikut PDPA dan padamkannya apabila anda keluar daripada pelan iklan.'),
        t('If 30 days pass with no new paid shop, TCM may end the ads plan.', '如果连续 30 天没有新的付费商家，TCM 可以结束广告计划。',
          'Jika 30 hari berlalu tanpa kedai baharu yang membayar, TCM boleh menamatkan pelan iklan.'),
    ]
    terms = rsl_terms(t, rg)
    toc = ''.join(f'<li><a href="#t{i}">{esc(h)}</a></li>' for i, (h, _, _) in enumerate(terms, 1))
    secs = []
    for i, (h, paras, items) in enumerate(terms, 1):
        ps = ''.join(f'<li{" class=\"rsl-lead\"" if items else ""}>{esc(p)}</li>' for p in paras)
        if items:
            ps += '<li class="rsl-no"><ol type="a">' + ''.join(f'<li><b>{esc(a)}</b> {esc(b)}</li>' for a, b in items) + '</ol></li>'
        secs.append(f'<section class="terms-sec" id="t{i}"><h3><span class="rsl-n">{i:02d}</span><span class="rsl-h">{esc(h)}</span></h3><ul>{ps}</ul></section>')
    faq = rsl_faq(t)
    m_price = rg.sb['m']
    m_com = f"{rg.cur}{m_price * RSL_TIERS[0][1] / 100:,.2f}"
    note = t(f'Example at the {_rmoney(rg, price)} yearly price and the 20% rate (0–49 shops). Every commission is recorded automatically from the Stripe payment.',
             f'以年付价 {_rmoney(rg, price)}、20% 佣金率（0–49 家）为例。每一笔佣金都由 Stripe 付款自动记录。',
             f'Contoh pada harga tahunan {_rmoney(rg, price)} dan kadar 20% (0–49 kedai). Setiap komisen direkodkan secara automatik daripada bayaran Stripe.')
    return f'''    <section class="sbx-hero sbx-hero2 rsl-hero rsx-hero">
      {arches('arches-side')}
      <div class="wrap sbx-hero-grid">
        <div class="sbx-hero-copy">
          <div class="sbx-top"><div class="crumbs rise">{crumbs}</div>{_rsl_langs(lang, rg)}</div>
          <div class="sbx-brand rise">{logo}<div class="eyebrow">{esc(t('Reseller programme', '代理计划', 'Program penjual semula'))}</div></div>
          <h1 class="h1 rise" style="animation-delay:.05s">{esc(t('Help shops start Scan Buddy,', '帮商家开 Scan Buddy，', 'Bantu kedai mula guna Scan Buddy,'))} <span class="accent">{esc(t('you earn commission.', '你赚佣金', 'anda dapat komisen.'))}</span></h1>
          <p class="lede rise" style="animation-delay:.12s">{esc(t('Know shop owners? Introduce Scan Buddy to them. Every time one of your shops pays, you earn 20% to 30%.',
                                                                   '认识商家老板？把 Scan Buddy 介绍给他们。你的商家每付一次费用，你就赚 20% 至 30%。',
                                                                   'Kenal pemilik kedai? Perkenalkan Scan Buddy kepada mereka. Setiap kali kedai anda membayar, anda dapat 20% hingga 30%.'))}</p>
          <div class="btn-row rise" style="animation-delay:.2s">
            <a class="btn btn-primary btn-lg rsx-btn" href="{apply_href}" onclick="{CONV}" target="_blank" rel="noopener">{wa_apply}</a>
            <a class="btn btn-ghost btn-lg" href="#earn">{esc(t('See what you earn', '看看能赚多少', 'Lihat pendapatan anda'))}</a>
          </div>
          <ul class="sbx-chips rsl-chips rise" style="animation-delay:.28s">{chips}</ul>
        </div>
        <div class="sbx-hero-visual rsl-visual rise" style="animation-delay:.2s">
          {_rsl_earn(t, rg)}
        </div>
      </div>
    </section>

    <section class="tile tile-raise rsx-tile" id="sell">
      <div class="wrap">
        {head(esc(t('The programme in 10 seconds.', '10 秒看懂代理计划', 'Program ini dalam 10 saat.')), esc(t('The basics', '一看就懂', 'Asas')))}
        <div class="rsx-sell">{sell_html}</div>
        <p class="rsx-more" data-rv><a href="{sb_href}">{esc(t('See what Scan Buddy does', '看看 Scan Buddy 是什么', 'Lihat apa itu Scan Buddy'))} <span aria-hidden="true">→</span></a></p>
      </div>
    </section>

    <section class="tile tile-dark rsx-tile" id="earn">
      <div class="wrap rsx-earn-wrap">
        {head(esc(t('How much', '你能', 'Berapa banyak')) + ' <span class="accent">' + esc(t('you earn.', '赚多少', 'anda dapat.')) + '</span>', esc(t('Commission', '佣金', 'Komisen')))}
        <div class="rsx-rates" data-rv id="tiers">
          <div class="rsx-rate-box">
            <p class="rsx-rate-k"><b>{esc(t("A shop's first 12 months", '商家头 12 个月', '12 bulan pertama kedai'))}</b><span>{esc(t('More active paying shops, a higher rate', '有效付费商家越多，佣金率越高', 'Lebih banyak kedai aktif yang membayar, kadar lebih tinggi'))}</span></p>
            <ul class="rsx-tiers">{tier_cards}</ul>
          </div>
          <div class="rsx-rate-box rsx-renew">
            <p class="rsx-rate-k"><b>{esc(t('After 12 months', '12 个月之后', 'Selepas 12 bulan'))}</b><span>{esc(t('Every renewal, as long as the shop keeps paying', '每次续费都有，只要商家继续付费', 'Setiap pembaharuan, selagi kedai terus membayar'))}</span></p>
            <div class="rsx-renew-n"><strong>{RSL_RENEW}%</strong></div>
          </div>
        </div>

        <div class="rsx-ex" id="example" data-rv>
          <p class="rsx-ex-k">{esc(t('Example', '例子', 'Contoh'))}</p>
          <h3 class="rsx-ex-h">{esc(t(f'You bring in {RSL_EXAMPLE_SHOPS} shops on the yearly plan', f'你带来 {RSL_EXAMPLE_SHOPS} 家商家，都付年费', f'Anda bawa {RSL_EXAMPLE_SHOPS} kedai dengan pelan tahunan'))}</h3>
          <p class="rsx-ex-eq">{esc(t(f'{RSL_EXAMPLE_SHOPS} shops × {_rmoney(rg, price)} = {_rmoney(rg, total)}', f'{RSL_EXAMPLE_SHOPS} 家 × {_rmoney(rg, price)} = {_rmoney(rg, total)}', f'{RSL_EXAMPLE_SHOPS} kedai × {_rmoney(rg, price)} = {_rmoney(rg, total)}'))}</p>
          <div class="rsx-ex-grid">
            <div class="rsx-ex-card">
              <span class="rsx-ex-tag">{esc(t('Year 1', '第 1 年', 'Tahun 1'))}</span>
              <span class="rsx-ex-sum">{M(total, f' × {RSL_TIERS[0][1]}%')}</span>
              <strong class="rsx-ex-total">{M(y1)}</strong>
              <span class="rsx-ex-d">{esc(t('you earn', '你赚', 'anda dapat'))}</span>
            </div>
            <div class="rsx-ex-card">
              <span class="rsx-ex-tag">{esc(t('Year 2 onward', '第 2 年起', 'Tahun 2 dan seterusnya'))}</span>
              <span class="rsx-ex-sum">{M(total, f' × {RSL_RENEW}%')}</span>
              <strong class="rsx-ex-total">{M(y2)}</strong>
              <span class="rsx-ex-d">{esc(t('every year, while the shops keep renewing', '每年，只要商家继续续费', 'setiap tahun, selagi kedai terus memperbaharui'))}</span>
            </div>
          </div>
          <p class="rsx-ex-note">{esc(note)}</p>
        </div>

        <details class="rsx-fine" data-rv>
          <summary>{esc(t('How the rate is counted', '佣金率怎么算', 'Cara kadar dikira'))}</summary>
          {ticks(tier_notes)}
        </details>
      </div>
    </section>

    <section class="tile tile-raise rsx-tile" id="how">
      <div class="wrap">
        {head(esc(t('Start in 4 steps.', '4 个步骤开始', 'Mula dalam 4 langkah.')), esc(t('How it works', '怎么运作', 'Cara ia berfungsi')))}
        <ol class="rsx-steps">{steps_html}</ol>
      </div>
    </section>

    <section class="tile tile-dark rsx-tile" id="who">
      <div class="wrap">
        {head(esc(t('Who it suits.', '适合谁', 'Sesuai untuk siapa.')), esc(t('For you?', '适合你吗', 'Untuk anda?')),
              esc(t('Anyone who already talks to shop owners.', '只要你平时有接触商家老板，就适合。', 'Sesiapa yang sudah biasa berurusan dengan pemilik kedai.')))}
        <ul class="rsx-who">{who_html}</ul>
      </div>
    </section>

    <section class="tile tile-raise rsx-tile" id="ads">
      <div class="wrap rsl-ads">
        <div data-rv>
          <div class="eyebrow">{esc(t('Ads plan', '广告计划', 'Pelan iklan'))}</div>
          <h2 class="h2">{esc(t('Want leads? Ask about the ads plan.', '想要潜在客户？问问广告计划。', 'Mahu prospek? Tanya tentang pelan iklan.'))}</h2>
          <p class="lede">{esc(t('For selected resellers, TCM can run Scan Buddy ads and send the shop owners who reply to your WhatsApp. TCM decides who joins and agrees the details with you first.',
                                 'TCM 可以为部分代理投放 Scan Buddy 广告，把回复广告的商家老板发到你的 WhatsApp，由你跟进。由 TCM 决定谁参加，并先和你谈好细节。',
                                 'Bagi penjual semula terpilih, TCM boleh menjalankan iklan Scan Buddy dan menghantar pemilik kedai yang membalas ke WhatsApp anda. TCM memutuskan siapa yang menyertai dan bersetuju tentang butirannya dengan anda dahulu.'))}</p>
          {ticks(ads_points)}
        </div>
        <div class="rsl-ads-card" data-rv aria-hidden="true">
          <span class="rsl-ads-dot"></span>
          <b>{esc(t('Ads plan: day 12, 3 shops this month', '广告计划：第 12 天，本月成交 3 家', 'Pelan iklan: hari ke-12, 3 kedai bulan ini'))}</b>
          <small>{esc(t('Shown on your dashboard', '显示在你的后台', 'Dipaparkan di papan pemuka anda'))}</small>
          <span class="sbr-illu">{esc(t('Illustration', '示意图', 'Ilustrasi'))}</span>
        </div>
      </div>
    </section>

    <section class="tile tile-dark rsx-tile" id="faq">
      <div style="max-width:900px;margin:0 auto">
        {head(esc(t('Questions, answered.', '常见问题。', 'Soalan lazim.')), 'FAQ', style='margin-bottom:48px')}
        {faq_html(faq)}
      </div>
    </section>

    <section class="cta" id="apply">
      {arches('arches-centre')}
      <h2 class="h2" data-rv>{esc(t('Know shop owners? Start earning.', '认识商家老板？开始赚佣金。', 'Kenal pemilik kedai? Mula jana komisen.'))}</h2>
      <p class="lede" data-rv>{esc(t('Send us one WhatsApp message. TCM reviews your application and sets up your code, link and dashboard.', '发一条 WhatsApp 给我们就可以。TCM 审核后，为你开好代理码、链接和后台。', 'Hantar satu mesej WhatsApp sahaja. TCM menyemak permohonan anda dan menyediakan kod, pautan dan papan pemuka anda.'))}</p>
      <div class="btn-row" data-rv><a class="btn btn-primary btn-lg rsx-btn" href="{apply_href}" onclick="{CONV}" target="_blank" rel="noopener">{wa_apply}</a></div>
      <p class="rsx-cta-terms" data-rv><a href="#terms">{esc(t('Read the terms', '查看条款', 'Baca terma'))}</a></p>
    </section>

    <section class="tile terms rsl-terms" id="terms">
      <div class="wrap">
        {head(esc(t('Reseller programme terms', '代理计划条款', 'Terma program penjual semula')), esc(t('Terms', '条款', 'Terma')))}
        <div class="terms-wrap">
          <nav class="terms-toc" aria-label="{esc(t('On this page', '本页内容', 'Dalam halaman ini'))}"><b>{esc(t('Clauses', '条款目录', 'Fasal'))}</b><ol>{toc}</ol></nav>
          <div class="terms-main">
            <p class="terms-date">{esc(t(*RSL_UPDATED))}</p>
            {''.join(secs)}
            <div class="terms-cta"><span>{esc(t('Questions about these terms?', '对条款有疑问？', 'Ada soalan tentang terma ini?'))}</span><a class="btn btn-primary btn-sm" href="{apply_href}" target="_blank" rel="noopener">{esc(t('WhatsApp us', 'WhatsApp 我们', 'WhatsApp kami'))}</a></div>
          </div>
        </div>
      </div>
    </section>
'''


def rsl_page(lang, rg):
    """One unlisted reseller page: noindex, no hreflang cluster, no JSON-LD, never in the sitemap or the nav."""
    import re as _re
    t = _rt(lang)
    slug = ('sg/' if rg is SG else 'ms/' if lang == 'ms' else '') + RSL_SLUG
    title = t('Scan Buddy Reseller Programme | Top Creation Media', 'Scan Buddy 代理计划 | Top Creation Media', 'Program Penjual Semula Scan Buddy | Top Creation Media')
    desc = t('Help shops start Scan Buddy and earn 20% to 30% commission in their first 12 months, then 15% on every renewal. Paid the same month.',
             '帮商家开 Scan Buddy，头 12 个月赚 20% 至 30% 佣金，之后每次续费 15%。当月结算。',
             'Bantu kedai mula guna Scan Buddy dan dapat komisen 20% hingga 30% dalam 12 bulan pertama, kemudian 15% bagi setiap pembaharuan. Dibayar pada bulan yang sama.')
    h = page(slug, title, desc, 'sg-scan' if rg is SG else 'scan', {}, rsl_body(lang, rg))
    h = _re.sub(r'  <link rel="alternate"[^>]*>\n', '', h)
    h = h.replace('<script type="application/ld+json">{}</script>\n', '')
    if lang == 'ms':
        h = h.replace('<html lang="en">', '<html lang="ms">', 1)
        h = h.replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="ms_MY">', 1)
        h = h.replace('assets/og/scan-buddy.jpg', 'assets/og/scan-buddy-ms.jpg')
        h = h.replace(f'href="/zh/{slug}"', f'href="/zh/{RSL_SLUG}"')   # nav language button
        for en, ms in (("Hi, I'd like a customized package!", 'Hai, saya berminat dengan pakej yang disesuaikan!'),
                       ("Hi, I'd like to know more!", 'Hai, saya nak tahu lebih lanjut!')):
            h = h.replace(wa(en), wa(ms))
    return h


RSL_PAGES = [('en', MY)]   # the /zh twins are made by build_zh; the Malay page is written separately
