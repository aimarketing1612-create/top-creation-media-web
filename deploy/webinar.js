/* Sharing-session sign-up (/webinar): upcoming sessions, validation, sign-up saved by the Scan Buddy worker, then the
   Google Meet link, calendar links and the WhatsApp steps. If the worker cannot be reached the form still works: it
   falls back to the WhatsApp confirm step. The schedule comes from the worker too (admin console), with the values
   built into the page as the fallback. */
(function () {
  'use strict';
  var f = document.getElementById('seat'); if (!f) return;
  var done = document.getElementById('wb-done');
  var D = f.dataset, ZH = (document.documentElement.lang || '').indexOf('zh') === 0;
  function L(k) { return D['l' + k.charAt(0).toUpperCase() + k.slice(1)] || ''; }  // data-l-err_phone -> dataset.lErr_phone
  var wd = +D.weekday, hm = D.time.split(':'), mins = +D.minutes, show = +D.show;
  // A local preview talks to a local worker (wrangler dev); the live site to the real one.
  var LOCAL = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  var API = (LOCAL ? 'http://' + location.hostname + ':8787' : (D.api || '')).replace(/\/+$/, '');

  // Upcoming sessions in Malaysia time (UTC+8), whatever the visitor's own time zone.
  // The worker's own list (/public/funnel.json webinar.sessions, in ms) wins when it has one: it knows the one-off
  // sessions and the first-session date. Without it the page works the sessions out from weekday + time as before.
  var liveList = null;
  function sessions() {
    if (liveList && liveList.length) {
      var ok = liveList.filter(function (t) { return t - Date.now() >= 2 * 3600e3; }).slice(0, show);
      if (ok.length) return ok;
    }
    var out = [], now = Date.now(), MY = 8 * 3600e3;
    var my = new Date(now + MY); // "wall clock" in Malaysia, read with UTC getters
    for (var i = 0; out.length < show && i < 70; i++) {
      var d = new Date(Date.UTC(my.getUTCFullYear(), my.getUTCMonth(), my.getUTCDate() + i, +hm[0], +hm[1]));
      if (d.getUTCDay() !== wd) continue;
      var start = d.getTime() - MY;               // real instant
      if (start - now < 2 * 3600e3) continue;     // sign-up closes 2 hours before
      out.push(start);
    }
    return out;
  }
  function fmt(t) {
    var o = { weekday: 'long', day: 'numeric', month: 'long', hour: 'numeric', minute: '2-digit', timeZone: 'Asia/Kuala_Lumpur' };
    try { return new Date(t).toLocaleString(ZH ? 'zh-CN' : 'en-MY', o) + (ZH ? '（马来西亚时间）' : ' (Malaysia time)'); } catch (e) { return new Date(t).toString(); }
  }
  var slots = f.querySelector('.wb-slots');
  function draw(list) {
    var had = f.querySelector('input[name=session]:checked'), keep = had ? +had.value : 0;
    if (list.indexOf(keep) < 0) keep = list[0];
    slots.innerHTML = list.map(function (t) {
      return '<label class="wb-slot"><input type="radio" name="session" value="' + t + '"' + (t === keep ? ' checked' : '') + '><span>' + fmt(t) + '</span></label>';
    }).join('');
  }
  draw(sessions());

  // Live schedule and class numbers from the worker. Any problem: the page keeps what it has.
  var live = null;
  function timeout(ms) { try { var c = new AbortController(); setTimeout(function () { c.abort(); }, ms); return c.signal; } catch (e) { return undefined; } }
  if (API && window.fetch) {
    window.__tcmFunnel = fetch(API + '/public/funnel.json', { credentials: 'omit', signal: timeout(6000) })
      .then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.json(); })
      .then(function (d) {
        live = d;
        var w = d && d.webinar;
        if (w && /^\d\d:\d\d$/.test(w.time) && w.weekday >= 0 && w.weekday <= 6) {
          wd = +w.weekday; hm = w.time.split(':'); mins = +w.minutes || mins; show = +w.show || show;
          if (Array.isArray(w.sessions)) liveList = w.sessions.map(Number).filter(function (t) { return isFinite(t) && t > 0; });
          if (!done || done.hidden) draw(sessions());
        }
        return d;
      })
      .catch(function () { return null; });
  }

  // Ad / link source, so two ad angles can point at the same session: /webinar?src=sb-ad, ?src=ai-ad, or UTM tags
  // (utm_source, plus :utm_campaign). Kept for this visit in case the page is reloaded without the query string.
  var SRC = '';
  try {
    var qs = new URLSearchParams(location.search);
    SRC = qs.get('src') || (qs.get('utm_source') ? qs.get('utm_source') + (qs.get('utm_campaign') ? ':' + qs.get('utm_campaign') : '') : '');
    SRC = String(SRC).toLowerCase().replace(/[^a-z0-9._:-]+/g, '-').slice(0, 60);
    if (SRC) sessionStorage.setItem('tcm_wb_src', SRC); else SRC = sessionStorage.getItem('tcm_wb_src') || '';
  } catch (e) {}

  function digits(v) { return String(v).replace(/\D/g, ''); }
  // Malaysia mobile (+60 1x…) or Singapore mobile (+65 8… / 9…), typed with or without the country code or a leading 0.
  function phoneOk(v, cc) {
    var d = digits(v);
    if (/^65[89]\d{7}$/.test(d)) return '+' + d;
    if (/^601\d{8,9}$/.test(d)) return '+' + d;
    if (cc === '65') return /^[89]\d{7}$/.test(d) ? '+65' + d : '';
    d = d.replace(/^0/, '');
    return /^1\d{8,9}$/.test(d) ? '+60' + d : '';
  }
  function emailOk(v) { v = String(v).trim().toLowerCase(); return /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/.test(v) && v.length <= 254 ? v : ''; }
  function iso(t) { return new Date(t).toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); }
  function safe(u, re) { return typeof u === 'string' && re.test(u) ? u : ''; }

  var err = f.querySelector('.wb-err'), btn = f.querySelector('.wb-submit'), btnHtml = btn.innerHTML, busy = false;
  function fail(key, el) { err.textContent = L(key); err.hidden = false; if (el) el.focus(); }
  function setBusy(on) {
    busy = on; btn.disabled = on; btn.setAttribute('aria-busy', on ? 'true' : 'false');
    if (on) btn.textContent = L('sending'); else btn.innerHTML = btnHtml;
  }

  function finish(v, server) {
    var t = v.t, end = t + mins * 60e3, when = fmt(t);
    var meet = server ? safe(server.meet_url, /^https:\/\/meet\.google\.com\//) : '';
    var cal = (server && safe(server.calendar_url, /^https:\/\/calendar\.google\.com\//)) ||
      'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(L('evt')) + '&dates=' + iso(t) + '/' + iso(end) + '&details=' + encodeURIComponent(L('evtd')) + '&ctz=Asia/Kuala_Lumpur';
    var ics = server ? safe(server.ics_url, new RegExp('^' + API.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '/public/webinar/ics/')) : '';
    var msg = L('msg') + '\n' + L('nm') + ': ' + v.name + '\n' + L('sess') + ': ' + when;
    var q = function (s) { return done.querySelector(s); };
    q('.wb-cal').href = cal;
    if (ics) { q('.wb-ics').href = ics; q('.wb-ics').hidden = false; }
    q('.wb-conf').href = 'https://wa.me/' + D.phone + '?text=' + encodeURIComponent(msg);
    q('.wb-when').textContent = when;
    if (meet) { q('.wb-meet-a').href = meet; q('.wb-meet-a').hidden = false; q('.wb-meet-later').hidden = true; }
    q('.wb-meet-mail').hidden = !server;
    // Not saved by the worker: the WhatsApp message is the sign-up, so that step becomes the main button.
    q('.wb-fallback').hidden = !!server;
    if (!server) { q('.wb-conf').className = 'btn btn-primary btn-sm wb-conf'; }
    f.hidden = true; done.hidden = false; done.focus();
    done.setAttribute('data-saved', server ? 'server' : 'whatsapp');

    // A real sign-up (Lead / generate_lead) only when the worker saved it. The WhatsApp fallback is a separate, unconfirmed event.
    if (server) {
      // Only a NEW sign-up counts as a Lead. The worker says fresh:false when the same number signed up again for the
      // same session (it only updated the row), so the ad numbers are people, not submissions. An older worker sends no flag.
      if (server.fresh !== false) {
        if (window.fbq) try { fbq('track', 'Lead'); } catch (x) {}
        if (window.gtag) try { gtag('event', 'generate_lead', { event_category: 'webinar' }); } catch (x) {}
      }
    } else {
      if (window.fbq) try { fbq('trackCustom', 'WebinarWhatsAppFallback'); } catch (x) {}
      if (window.gtag) try { gtag('event', 'webinar_whatsapp_fallback', { event_category: 'webinar' }); } catch (x) {}
    }

    var box = q('.wb-count');
    function tick() {
      var s = Math.max(0, Math.floor((t - Date.now()) / 1000));
      var parts = [[Math.floor(s / 86400), L('d')], [Math.floor(s % 86400 / 3600), L('h')], [Math.floor(s % 3600 / 60), L('m')], [s % 60, L('s')]];
      box.innerHTML = '<span class="wb-count-k">' + L('starts') + '</span>' + parts.map(function (p) { return '<span><b>' + p[0] + '</b><small>' + p[1] + '</small></span>'; }).join('');
    }
    tick(); setInterval(tick, 1000);
  }

  f.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    var name = f.name.value.trim(), phone = phoneOk(f.phone.value, f.cc.value), email = emailOk(f.email.value), pick = f.querySelector('input[name=session]:checked');
    err.hidden = true;
    if (!pick) return fail('err_session');
    if (name.length < 2) return fail('err_name', f.name);
    if (!phone) return fail('err_phone', f.phone);
    if (!email) return fail('err_email', f.email);
    if (!f.consent.checked) return fail('err_consent', f.consent);
    var v = { name: name, t: +pick.value };
    // The worker said it is not ready (or there is none): straight to the WhatsApp flow.
    if (!API || !window.fetch || (live && live.ready === false)) return finish(v, null);
    setBusy(true);
    fetch(API + '/public/webinar/register', {
      method: 'POST', credentials: 'omit', signal: timeout(10000),
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: name, phone: phone, email: email, session: v.t, lang: ZH ? 'zh' : 'en', consent: true, source: SRC, website: f.website.value })
    })
      .then(function (r) { return r.json().then(function (d) { return { status: r.status, d: d || {} }; }); })
      .then(function (r) {
        setBusy(false);
        if (r.status === 200 && r.d.ok) return finish(v, r.d);
        var field = { name: f.name, phone: f.phone, email: f.email, consent: f.consent }[r.d.error];
        if (r.status === 400 && field) return fail('err_' + r.d.error, field);
        if (r.status === 400 && r.d.error === 'session') { draw(sessions()); return fail('err_session'); }
        finish(v, null);   // busy, rate limited or being updated: never lose the lead
      })
      .catch(function () { setBusy(false); finish(v, null); });
  });
})();
