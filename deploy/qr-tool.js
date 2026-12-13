// Free Google review QR code generator (/tools/google-review-qr, /zh/tools/google-review-qr).
// Everything happens in the browser: the link is checked, drawn as a QR code (assets/vendor/qrcode-generator.js, MIT)
// and composed into a 1200 x 1500 poster with the shop name and one neutral line. Nothing is sent anywhere.
// The texts come from data-l-* attributes on #qrt, so the Chinese page shows Chinese (tools/blocks_seo.py).
(function () {
  'use strict';
  var box = document.getElementById('qrt'), form = document.getElementById('qrt-form');
  if (!box || !form || typeof qrcode !== 'function') return;
  var $ = function (id) { return document.getElementById(id); };
  var link = $('qrt-link'), shop = $('qrt-name'), msg = $('qrt-msg'), canvas = $('qrt-canvas'), empty = $('qrt-empty'), dl = $('qrt-dl');
  var L = function (k) { return box.getAttribute('data-l-' + k) || ''; };
  var REVIEW = 'https://search.google.com/local/writereview?placeid=';
  // Google's own hosts: g.page (review short links), goo.gl and maps.app.goo.gl (Maps short links), g.co, and google.<tld>.
  var GOOGLE = /^(?:(?:[a-z0-9-]+\.)*google\.(?:com|[a-z]{2}|com?\.[a-z]{2})|g\.page|g\.co|goo\.gl|maps\.app\.goo\.gl)$/;
  var blobUrl = '';

  // Returns { url, maps } for a Google link or a Place ID, or { err: 'empty' | 'bad' }.
  function parse(raw) {
    var v = (raw || '').trim();
    if (!v) return { err: 'empty' };
    if (/^[A-Za-z0-9_-]{20,255}$/.test(v)) return { url: REVIEW + encodeURIComponent(v) };   // a Place ID, e.g. ChIJ...
    if (/\s/.test(v)) return { err: 'bad' };
    if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(v)) v = 'https://' + v;
    var u;
    try { u = new URL(v); } catch (e) { return { err: 'bad' }; }
    if (!/^https?:$/.test(u.protocol) || u.username || u.password || !GOOGLE.test(u.hostname.toLowerCase())) return { err: 'bad' };
    u.protocol = 'https:';
    return { url: u.href, maps: !/review/i.test(u.href) };
  }

  function say(text, bad) {
    msg.textContent = text;
    msg.className = 'qrt-msg' + (bad ? ' qrt-msg-bad' : text ? ' qrt-msg-ok' : '');
    link.setAttribute('aria-invalid', bad ? 'true' : 'false');
  }

  // Shrinks the font until the text fits the width; a very long name ends with an ellipsis.
  function fit(ctx, text, max, size, min, weight) {
    var fam = '"Plus Jakarta Sans", system-ui, -apple-system, "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif';
    for (; size > min; size -= 2) {
      ctx.font = weight + ' ' + size + 'px ' + fam;
      if (ctx.measureText(text).width <= max) return text;
    }
    ctx.font = weight + ' ' + min + 'px ' + fam;
    while (text.length > 1 && ctx.measureText(text + '…').width > max) text = text.slice(0, -1);
    return text + '…';
  }

  function draw(url, name) {
    var qr = qrcode(0, 'M');   // type 0: the smallest version that holds the link
    qr.addData(url);
    qr.make();
    var n = qr.getModuleCount(), W = canvas.width, H = canvas.height, ctx = canvas.getContext('2d');
    ctx.fillStyle = '#fff';
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#111';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    if (name) ctx.fillText(fit(ctx, name, W - 160, 84, 44, '800'), W / 2, 130);
    // QR code with a quiet zone of 4 modules; whole pixels per module keep the edges sharp
    var side = 940, cell = Math.floor(side / (n + 8)), size = cell * n, x0 = Math.round((W - size) / 2), y0 = (name ? 240 : 170) + Math.round((side - size) / 2);
    for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (qr.isDark(r, c)) ctx.fillRect(x0 + c * cell, y0 + r * cell, cell, cell);
    ctx.fillText(fit(ctx, L('cap'), W - 160, 62, 36, '700'), W / 2, name ? 1330 : 1290);
  }

  function fileName(name) {
    var s = name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40);
    return 'google-review-qr' + (s ? '-' + s : '') + '.png';
  }

  function ready(name) {
    canvas.hidden = false;
    if (empty) empty.hidden = true;
    dl.hidden = false;
    dl.setAttribute('aria-disabled', 'true');   // until the image file is ready
    dl.setAttribute('download', fileName(name));
    if (blobUrl) { URL.revokeObjectURL(blobUrl); blobUrl = ''; }
    function done(href) { dl.href = href; dl.removeAttribute('aria-disabled'); }
    if (canvas.toBlob) canvas.toBlob(function (b) { if (b) { blobUrl = URL.createObjectURL(b); done(blobUrl); } else done(canvas.toDataURL('image/png')); }, 'image/png');
    else done(canvas.toDataURL('image/png'));
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var p = parse(link.value), name = (shop.value || '').trim().slice(0, 40);
    if (p.err) { say(L(p.err), true); link.focus(); return; }
    try { draw(p.url, name); } catch (err) { say(L('bad'), true); return; }   // e.g. a link too long for a QR code
    box.setAttribute('data-url', p.url);
    ready(name);
    say(p.maps ? L('maps') : L('ok'), false);
    if (matchMedia('(max-width: 900px)').matches) {
      var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
      $('qrt-paper').scrollIntoView({ block: 'center', behavior: calm ? 'auto' : 'smooth' });
    }
  });
  // A tap on the download button before the image is ready does nothing.
  dl.addEventListener('click', function (e) { if (dl.getAttribute('aria-disabled') === 'true') e.preventDefault(); });
})();
