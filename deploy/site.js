/* Top Creation Media — shared behaviour for inner pages. No dependencies. */
(function () {
  'use strict';

  window.__tcm = 1;   // tells the inline failsafe in <head> that this file ran (otherwise it un-hides everything)
  var root = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;
  var rsCode = null;   // Scan Buddy reseller code (see rsApply near the end)

  // ---- Ambient motion (drifting background, hero glow, button light) starts only after the page has loaded,
  // so it can never delay the first paint. Never for reduced-motion visitors.
  if (!reduce) window.addEventListener('load', function () { setTimeout(function () { root.classList.add('amb'); }, 700); });

  // ---- Scroll reveal (content stays visible if JS or IntersectionObserver is missing).
  // Elements that arrive together are staggered; once shown, an element hands its transition back
  // to the quick hover/press one (.rv-done), so cards do not lift at reveal speed.
  var els = Array.prototype.slice.call(document.querySelectorAll('[data-rv]'));
  // Children of a .seq list (the story sections on the Scan Buddy and AI Academy pages) take a longer step, so the
  // cards of one row clearly arrive one after another; stacked cards on a phone still appear one by one as they scroll in.
  var STEP = 70, MAX_STEPS = 6, SEQ_STEP = 150, SEQ_MAX = 8;
  function inSeq(el) { return !!(el.parentNode && el.parentNode.classList && el.parentNode.classList.contains('seq')); }
  function shown(el, delay) {
    if (el.classList.contains('in')) return;
    if (delay) el.style.setProperty('--rv-d', delay + 'ms');
    el.classList.add('in');
    setTimeout(function () { el.classList.add('rv-done'); el.style.removeProperty('--rv-d'); }, (delay || 0) + 1300);
  }
  var revealIO = null;
  if (!hasIO) {
    els.forEach(function (el) { shown(el, 0); });
  } else {
    revealIO = new IntersectionObserver(function (entries) {
      var batch = entries.filter(function (e) { return e.isIntersecting; }).map(function (e) { return e.target; });
      if (!batch.length) return;
      batch.sort(function (a, b) {
        var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
        return Math.abs(ra.top - rb.top) > 8 ? ra.top - rb.top : ra.left - rb.left;
      });
      // A .seq card counts its place among the cards of its own list in this batch, so a list that arrives together
      // with headings or other sections still starts at once and steps card by card.
      var seqN = [];
      batch.forEach(function (el, i) {
        revealIO.unobserve(el);
        var d = Math.min(i, MAX_STEPS) * STEP;
        if (inSeq(el)) {
          var k = seqN.indexOf(el.parentNode);
          if (k < 0) { k = seqN.length; seqN.push(el.parentNode, 0); }
          d = Math.min(seqN[k + 1]++, SEQ_MAX) * SEQ_STEP;
        }
        shown(el, reduce ? 0 : d);
      });
    }, { threshold: 0, rootMargin: '0px 0px -7% 0px' });
    els.forEach(function (el) { revealIO.observe(el); });
    // Safety net: anything already on screen after load is shown.
    setTimeout(function () {
      els.forEach(function (el) {
        if (el.classList.contains('in')) return;
        if (el.getBoundingClientRect().top < window.innerHeight * 1.1) shown(el, 0);
      });
    }, 1200);
  }
  // Items added by a script (portfolio tiles) join the same reveal.
  window.TCM_REVEAL = function (el) {
    el.setAttribute('data-rv', '');
    if (revealIO) revealIO.observe(el); else shown(el, 0);
  };
  Array.prototype.forEach.call(document.querySelectorAll('.gallery > .work:not([data-rv])'), window.TCM_REVEAL);   // tiles portfolio.js drew before this file ran

  // ---- Play-once illustrations (chart bars grow, stamps pop) and counting numbers.
  // html.anim is set here, not in <head>, so nothing waits in its "before" state unless this file is running.
  if (hasIO && !reduce) {
    root.classList.add('anim');
    var playIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        playIO.unobserve(e.target);
        if (e.target._count) e.target._count(); else e.target.classList.add('play');
      });
    }, { threshold: 0.35 });
    Array.prototype.forEach.call(document.querySelectorAll('.sbr-bars,.sbr-stamps'), function (el) { playIO.observe(el); });

    // Stats count up to the number already written in the page (the final text never changes).
    Array.prototype.forEach.call(document.querySelectorAll('.stat-n,.wb-facts b,[data-count]'), function (el) {
      var txt = el.textContent, m = /^(\D*?)(\d[\d,]*)(\D*)$/.exec(txt.trim());
      if (!m || el.children.length) return;
      var end = parseInt(m[2].replace(/,/g, ''), 10), comma = m[2].indexOf(',') > -1;
      if (!(end > 1)) return;
      el.style.fontVariantNumeric = 'tabular-nums';
      el._count = function () {
        var t0 = null, dur = Math.min(1300, 700 + end * 0.4);
        function fmt(n) { n = String(n); return comma ? n.replace(/\B(?=(\d{3})+$)/g, ',') : n; }
        function frame(t) {
          if (t0 === null) t0 = t;
          var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4);
          el.textContent = k < 1 ? m[1] + fmt(Math.round(end * e)) + m[3] : txt;
          if (k < 1) requestAnimationFrame(frame);
        }
        el.textContent = m[1] + '0' + m[3];
        requestAnimationFrame(frame);
      };
      playIO.observe(el);
    });
  }

  // ---- AI Tools menu: one nav item for Scan Buddy, Chat Buddy and Client Buddy. Desktop: a dropdown (hover with a
  // mouse, or click / Enter / Space / Arrow Down). Phone: the tab opens a sheet under the header. aria-expanded follows
  // the state; Escape closes and puts focus back on the trigger; a tap outside or focus leaving also closes it.
  document.querySelectorAll('[data-tools-btn]').forEach(function (btn) {
    var menu = document.getElementById(btn.getAttribute('aria-controls'));
    if (!menu) return;
    var box = btn.parentElement.classList.contains('dd') ? btn.parentElement : null;
    var isOpen = function () { return btn.getAttribute('aria-expanded') === 'true'; };
    var set = function (open, focus) {
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (box) { if (open) box.setAttribute('data-open', ''); else box.removeAttribute('data-open'); }
      else menu.hidden = !open;
      if (open && focus) { var f = menu.querySelector('a'); if (f) f.focus(); }
    };
    var hoverDev = !!(box && window.matchMedia && matchMedia('(hover: hover)').matches);
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      if (hoverDev && e.detail > 0) return set(true);   // a mouse already opened it on hover: a click keeps it open
      set(!isOpen(), e.detail === 0);
    });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ' || e.key === 'Spacebar') { e.preventDefault(); set(!isOpen(), true); }
      else if (e.key === 'ArrowDown') { e.preventDefault(); set(true, true); }
    });
    menu.addEventListener('keydown', function (e) {
      var items = [].slice.call(menu.querySelectorAll('a')), i = items.indexOf(document.activeElement);
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        var n = items[(i + (e.key === 'ArrowDown' ? 1 : items.length - 1)) % items.length];
        if (n) n.focus();
      }
    });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
    document.addEventListener('keydown', function (e) {
      if ((e.key === 'Escape' || e.key === 'Esc') && isOpen()) { set(false); btn.focus(); }
    });
    document.addEventListener('click', function (e) {
      if (isOpen() && !menu.contains(e.target) && !btn.contains(e.target)) set(false);
    });
    (box || menu).addEventListener('focusout', function (e) {
      var to = e.relatedTarget;
      if (isOpen() && to && !menu.contains(to) && to !== btn) set(false);
    });
    if (hoverDev) {
      box.addEventListener('mouseenter', function () { set(true); });
      box.addEventListener('mouseleave', function () { if (!box.contains(document.activeElement)) set(false); });
    }
  });

  // ---- Phone tab strip: bring the current tab into view, and fade the edge where more tabs wait
  var strip = document.querySelector('.subnav');
  if (strip) {
    var moreTabs = function () {
      var max = strip.scrollWidth - strip.clientWidth, x = strip.scrollLeft, m = [];
      if (x > 4) m.push('l');
      if (x < max - 4) m.push('r');
      strip.setAttribute('data-more', m.join(' '));
    };
    var showCurrent = function () {
      var cur = strip.querySelector('[aria-current="page"], [data-cur]');
      if (cur && strip.clientWidth) {
        var a = cur.getBoundingClientRect(), b = strip.getBoundingClientRect();
        strip.scrollLeft += a.left - b.left - (b.width - a.width) / 2;   // centred; the browser clamps at both ends
      }
      moreTabs();
    };
    showCurrent();
    strip.addEventListener('scroll', moreTabs, { passive: true });
    window.addEventListener('resize', showCurrent);
    window.addEventListener('load', showCurrent);   // tab widths change when the web font arrives
  }

  // ---- Floating WhatsApp button: steps aside while it would sit on a plan card, a chart or a form
  var waf = document.querySelector('.wa-float');
  if (waf) {
    var blockSel = '.plan,.cx,.sbr-card,.sbr-mini,.sbpb,.sbx-launch,.price,.compare-scroll,.post-table,form,main .btn,.cta .btn,.aix-price,.ty-card';
    var blocks = [], waTick = 0, pill = null, pillW = 0, waOpen = false;
    var waHits = function (box, list, pad) {
      for (var i = 0; i < list.length; i++) {
        var r = list[i].getBoundingClientRect();
        if (r.width > 0 && r.right > box.l && r.left < box.r && r.bottom > box.t + pad && r.top < box.b - pad) return true;
      }
      return false;
    };
    // Would the button, grown into a pill pillW wide, sit on a plan, a form, a main button, the geo banner, the install card...
    var pillBlocked = function () {
      if (waf.classList.contains('is-away') || document.body.classList.contains('app-open')) return true;
      var b = waf.getBoundingClientRect();
      if (!b.width) return true;
      var box = { l: b.right - pillW, t: b.top, r: b.right, b: b.bottom };
      if (box.l < 8 || waHits(box, blocks.concat(Array.prototype.slice.call(document.querySelectorAll('.geo,.app-card'))), 4)) return true;
      // ...or on a video or a big picture (the owner's videos and photos stay uncovered; small logos do not count)
      var media = Array.prototype.filter.call(document.querySelectorAll('video,iframe,main img,main picture'), function (m) { return m.getBoundingClientRect().width >= window.innerWidth * .4; });
      return waHits(box, media, 4);
    };
    var waCheck = function () {
      waTick = 0;
      var w = window.innerWidth, h = window.innerHeight;
      var away = waHits({ l: w - 14 - 58, t: h - 14 - 58, r: w, b: h }, blocks, 6);
      waf.classList.toggle('is-away', away);
      if (waOpen && pillBlocked()) pillClose();   // scrolled onto something: fold back at once
    };
    var waQueue = function () { if (!waTick) waTick = requestAnimationFrame(waCheck); };
    var waInit = function () { blocks = Array.prototype.slice.call(document.querySelectorAll(blockSel)); waCheck(); };
    waInit();
    window.addEventListener('load', waInit);
    window.addEventListener('scroll', waQueue, { passive: true });
    window.addEventListener('resize', waQueue);

    // ---- The button now and then grows leftwards into a green pill with a short line beside the logo, holds it
    // about 4 seconds and folds back: first about 3 s after the page has loaded (never earlier, so the first paint
    // pays nothing), then every ~28 s, at most 4 times a page, and never once the visitor has used WhatsApp in this
    // visit. It also opens on hover / keyboard focus. The whole pill is the same link (same message, same tracking);
    // it is fixed and only as tall as the button, so nothing moves and it covers no more than the button's own row.
    // Reduced motion: no automatic opening and no sliding; hover / focus shows the line in place. No JS: plain button.
    try { localStorage.removeItem('tcm-wa-tip'); } catch (e) {}   // the old bubble's "rest for a week" note
    var waLang = ((waf.closest('[lang]') || root).getAttribute('lang') || 'en').toLowerCase();
    var pillText = waLang.indexOf('zh') === 0 ? '有疑问？联系我们！' : waLang.indexOf('ms') === 0 ? 'Ada soalan? Hubungi kami!' : 'Got questions? Chat with us!';
    var USED = 'tcm-wa-used', waUsed = false;
    try { waUsed = !!sessionStorage.getItem(USED); } catch (e) {}
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href*="wa.me/"]');
      if (!a) return;
      waUsed = true; clearTimeout(autoT);
      try { sessionStorage.setItem(USED, '1'); } catch (er) {}
    });
    var pillMake = function () {
      if (pill) return;
      pill = document.createElement('span');
      pill.className = 'wa-pill';
      pill.setAttribute('aria-hidden', 'true');   // the link's aria-label already says it, in the page language
      pill.innerHTML = '<span></span>';
      pill.firstChild.textContent = pillText;
      waf.insertBefore(pill, waf.firstChild);
    };
    var pillOpen = function () {
      pillMake();
      pillW = Math.min(pill.firstChild.offsetWidth + waf.offsetHeight, window.innerWidth - 28);
      if (pillBlocked()) return false;
      waOpen = true;
      waf.style.width = pillW + 'px';
      waf.classList.add('is-open');
      return true;
    };
    var pillClose = function () {
      waOpen = false;
      waf.classList.remove('is-open');
      waf.style.width = '';
    };
    var autoT = 0, holdT = 0, waShown = 0, hovering = false;
    var autoTry = function () {
      clearTimeout(autoT);
      if (waUsed || waShown >= 4) return;
      if (document.hidden || hovering || !pillOpen()) { autoT = setTimeout(autoTry, 3000); return; }   // in the way right now: try again shortly
      waShown++;
      holdT = setTimeout(function () {
        if (!hovering) pillClose();
        autoT = setTimeout(autoTry, 28000);
      }, 4000);
    };
    if (!reduce) {
      var autoStart = function () { autoT = setTimeout(autoTry, 3000); };
      if (document.readyState === 'complete') autoStart(); else window.addEventListener('load', autoStart);
    }
    var hoverable = window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches;
    if (hoverable) {
      waf.addEventListener('mouseenter', function () { hovering = true; if (!waOpen) pillOpen(); });
      waf.addEventListener('mouseleave', function () { hovering = false; pillClose(); });
    }
    waf.addEventListener('focus', function () { var kb = true; try { kb = waf.matches(':focus-visible'); } catch (e) {} if (kb && !waOpen) pillOpen(); });
    waf.addEventListener('blur', function () { if (!hovering) pillClose(); });
  }

  // ---- Tabs: <div role="tablist"> buttons[role=tab][aria-controls] + [role=tabpanel]
  function initTabs(list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
    if (!tabs.length) return;

    function select(tab, focus, silent) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) {
          panel.hidden = !on;
          if (on && !silent) {   // the new panel eases in (CSS .panel-in); never on first paint
            panel.classList.remove('panel-in'); void panel.offsetWidth; panel.classList.add('panel-in');
          }
        }
      });
      if (focus) tab.focus();
      if (!silent && history.replaceState) history.replaceState(null, '', '#' + tab.getAttribute('aria-controls'));
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(tab, false); });
      tab.addEventListener('keydown', function (e) {
        var next = null;
        if (e.key === 'ArrowRight') next = tabs[(i + 1) % tabs.length];
        else if (e.key === 'ArrowLeft') next = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (e.key === 'Home') next = tabs[0];
        else if (e.key === 'End') next = tabs[tabs.length - 1];
        if (next) { e.preventDefault(); select(next, true); }
      });
    });

    // Deep link: marketing-classes.html#tiktok opens the TikTok tab.
    var hash = (location.hash || '').slice(1);
    var initial = tabs.filter(function (t) { return t.getAttribute('aria-controls') === hash; })[0]
      || tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0]
      || tabs[0];
    select(initial, false, true);
  }
  Array.prototype.forEach.call(document.querySelectorAll('[role="tablist"]'), initTabs);

  var media = window.TCM_MEDIA || { videos: {}, testimonials: [] };
  var ZH = (document.documentElement.lang || '').indexOf('zh') === 0;
  var T = ZH ? { on: '点击开声音', off: '声音已开', aon: '点击开声音', aoff: '声音已开，点击关闭', play: '播放视频' }
             : { on: 'Tap for sound', off: 'Sound on', aon: 'Tap for sound', aoff: 'Sound on, tap to mute', play: 'Play video' };
  var players = [];   // every autoplaying <video>, so only one has sound at a time

  // ---- Video slots: <div class="video" data-video="home"> (configured in site-media.js)
  // Browsers only allow autoplay when muted, so autoplay starts muted with an "unmute" button.
  // Reduced-motion visitors get a play button instead.
  var SOUND_OFF = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4V5zM23 9l-6 6M17 9l6 6"/></svg>';
  var SOUND_ON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4V5zM15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>';

  function ytSrc(id, auto) {
    var q = auto ? 'autoplay=1&mute=1&loop=1&playlist=' + encodeURIComponent(id) + '&playsinline=1&rel=0' : 'autoplay=1&rel=0&playsinline=1';
    return 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?' + q;
  }

  function mountMp4(box, v, auto) {
    var el = document.createElement('video');
    el.src = v.mp4; el.playsInline = true; el.setAttribute('playsinline', '');
    if (v.poster) el.poster = v.poster;
    box.textContent = '';
    box.appendChild(el);
    if (!auto) { el.controls = true; el.play(); return; }
    el.muted = true; el.loop = true; el.autoplay = true; el.preload = 'auto';
    // Videos in a [data-sound-group] share one soundtrack: one button, one audible video.
    var gRoot = box.closest ? box.closest('[data-sound-group]') : null;
    if (gRoot) {
      var g = soundGroup(gRoot);
      g.els.push(el);
      players.push({ el: el, paint: g.paint });
      el.addEventListener('click', g.toggle);
      el.style.cursor = 'pointer';
      watch(box, el);
      return;
    }
    var snd = document.createElement('button');
    snd.type = 'button'; snd.className = 'video-sound';
    function paint() {
      snd.innerHTML = (el.muted ? SOUND_OFF : SOUND_ON) + '<span>' + (el.muted ? T.on : T.off) + '</span>';
      snd.setAttribute('aria-label', el.muted ? T.aon : T.aoff);
      snd.classList.toggle('is-on', !el.muted);
    }
    function toggle() {
      el.muted = !el.muted;
      if (!el.muted) {
        players.forEach(function (p) { if (p.el !== el && !p.el.muted) { p.el.muted = true; p.paint(); } });
        el.play().catch(function () {});
      }
      paint();
    }
    paint();
    players.push({ el: el, paint: paint });
    snd.addEventListener('click', function (e) { e.stopPropagation(); toggle(); });
    el.addEventListener('click', toggle);
    el.style.cursor = 'pointer';
    box.appendChild(snd);
    watch(box, el);
  }

  // Pause and rewind when scrolled away, so the video plays from the start when the visitor comes back.
  function watch(box, el) {
    if (!('IntersectionObserver' in window)) { el.play().catch(function () {}); return; }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { el.play().catch(function () {}); return; }
        el.pause();
        if (el.currentTime > 0) { try { el.currentTime = 0; } catch (err) {} }
      });
    }, { threshold: 0.25 }).observe(box);
  }

  function soundGroup(root) {
    if (root._tcmGroup) return root._tcmGroup;
    var g = root._tcmGroup = { els: [] };
    var wrap = document.createElement('div'); wrap.className = 'sound-group';
    var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'video-sound video-sound-group';
    wrap.appendChild(btn); root.parentNode.insertBefore(wrap, root);
    function live() { return g.els.filter(function (v) { return !v.muted; })[0]; }
    g.paint = function () {
      var on = !!live();
      btn.innerHTML = (on ? SOUND_ON : SOUND_OFF) + '<span>' + (on ? T.off : T.on) + '</span>';
      btn.setAttribute('aria-label', on ? T.aoff : T.aon);
      btn.classList.toggle('is-on', on);
    };
    g.toggle = function () {
      var cur = live();
      if (cur) { cur.muted = true; g.paint(); return; }
      var lead = g.els[0]; if (!lead) return;
      players.forEach(function (p) { if (!p.el.muted) { p.el.muted = true; p.paint(); } });
      g.els.forEach(function (v) { if (v !== lead) { try { v.currentTime = lead.currentTime; } catch (e) {} } });
      lead.muted = false; lead.play().catch(function () {});
      g.paint();
    };
    btn.addEventListener('click', g.toggle);
    g.paint();
    return g;
  }

  function mountIframe(box, src, title) {
    var f = document.createElement('iframe');
    f.src = src; f.title = title; f.allow = 'autoplay; fullscreen; picture-in-picture'; f.allowFullscreen = true;
    box.textContent = '';
    box.appendChild(f);
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-video]'), function (box) {
    var v = (media.videos || {})[box.getAttribute('data-video')] || {};
    var btn = box.querySelector('.video-btn');
    var title = box.getAttribute('aria-label') || 'Video';
    if (!v.youtubeId && !v.driveId && !v.mp4) return;
    var auto = v.autoplay !== false && !reduce && !v.driveId;
    btn.classList.remove('video-soon');
    btn.querySelector('.video-cap').textContent = T.play;
    if (v.poster) box.style.setProperty('--poster', 'url("' + v.poster.replace(/"/g, '%22') + '")');   // painted by .video[style*="--poster"] in site.css

    function start(autoMode) {
      if (v.mp4) mountMp4(box, v, autoMode);
      else if (v.youtubeId) mountIframe(box, ytSrc(v.youtubeId, autoMode), title);
      else mountIframe(box, 'https://drive.google.com/file/d/' + encodeURIComponent(v.driveId) + '/preview', title);
    }
    btn.addEventListener('click', function () { start(false); });
    if (!auto) return;
    // Load the video only when it is about to be seen.
    if ('IntersectionObserver' in window) {
      var io2 = new IntersectionObserver(function (es) {
        if (es.some(function (e) { return e.isIntersecting; })) { io2.disconnect(); start(true); }
      }, { rootMargin: '200px' });
      io2.observe(box);
    } else start(true);
  });

  // ---- Testimonials: hidden until real ones are added in site-media.js
  var tq = document.getElementById('testimonials');
  var list = (media.testimonials || []).filter(function (t) { return t && t.quote; });
  if (tq && list.length) {
    var grid = tq.querySelector('.quotes');
    list.forEach(function (t) {
      var card = document.createElement('figure'); card.className = 'quote';
      var p = document.createElement('p'); p.textContent = '“' + t.quote + '”';
      var who = document.createElement('figcaption'); who.className = 'quote-who';
      if (t.photo) { var im = document.createElement('img'); im.src = t.photo; im.alt = ''; who.appendChild(im); }
      var nm = document.createElement('span'); var b = document.createElement('b'); b.textContent = t.name || '';
      nm.appendChild(b); nm.appendChild(document.createTextNode(t.role || '')); who.appendChild(nm);
      card.appendChild(p); card.appendChild(who); grid.appendChild(card);
    });
    tq.hidden = false;
  }

  // ---- Home: portfolio preview from portfolio-data.js
  var hg = document.getElementById('home-gallery');
  var pf = window.TCM_PORTFOLIO;
  if (hg && pf && pf.items) {
    pf.items.slice(0, 6).forEach(function (it) {
      var a = document.createElement('a'); a.className = 'work'; a.href = ZH ? '/zh/portfolio' : '/portfolio';
      a.setAttribute('aria-label', (it.title || 'Portfolio item') + ', view in portfolio');
      var img = document.createElement('div'); img.className = 'work-img cover';
      var t = it.image || (it.driveThumbId ? 'https://drive.google.com/thumbnail?id=' + encodeURIComponent(it.driveThumbId) + '&sz=w800'
        : it.youtubeId ? 'https://i.ytimg.com/vi/' + encodeURIComponent(it.youtubeId) + '/hqdefault.jpg' : '');
      if (t) img.style.backgroundImage = 'url("' + t.replace(/"/g, '%22') + '")';
      if (it.type === 'dashboard') img.className = 'work-img';
      a.appendChild(img); hg.appendChild(a);
      window.TCM_REVEAL(a);
    });
  }

  // ---- Motion: scroll progress (the logo's double line) and a condensed nav after scrolling
  var bar = document.querySelector('.progress i');
  var navEl = document.querySelector('.nav');
  var ticking = false;
  function onScroll() {
    ticking = false;
    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    if (bar) bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ')';
    if (navEl) navEl.classList.toggle('is-scrolled', window.scrollY > 24);
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  requestAnimationFrame(onScroll);   // first measure waits for the next frame, so it never forces an early layout

  // ---- Motion: a soft light follows the pointer across cards (mouse only, never on touch)
  if (window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches && !reduce) {
    var SPOT = '.card,.svc,.way,.mod,.col,.stat,.plan,.index-col,.plat';
    document.addEventListener('pointermove', function (e) {
      var t = e.target.closest ? e.target.closest(SPOT) : null;
      if (!t) return;
      var r = t.getBoundingClientRect();
      t.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      t.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }

  // ---- Editions: a visitor in Singapore on a Malaysian page (or the reverse) gets one small, dismissible
  // banner that points to their own prices. Nobody is redirected, crawlers see the page as it is, and a
  // dismissal is remembered. The country comes from /api/geo (Vercel's x-vercel-ip-country header).
  // Malaysian Scan Buddy pages (/scan-buddy, /zh/scan-buddy, /ms/scan-buddy) go further for a visitor in
  // Singapore: they carry inert Singapore versions of the hero button, the price card and the plans
  // (<template data-sg-for="id">, built from the Singapore prices and S$ payment links), and those replace the
  // ringgit ones in place, with a clear note at the plans. The static HTML (no JS, crawlers) stays in ringgit.
  // A visitor in Singapore always gets S$: there is no way back to ringgit (the old "Show Malaysia prices"
  // choice and its tcm-sb-my flag are gone, and a flag left by the old version is cleared and ignored).
  // Singapore is English and Chinese only: the Malay page carries English Singapore templates (lang="en").
  // Singapore price guard (tools/sg_guard.py): a Malaysian page with ringgit prices names its Singapore twin in
  // <meta name="tcm-sg-to">. The inline script in <head> already replaces the page for a visitor in Singapore;
  // this is the second check, on the same answer (window.__tcmGeo or the session's 'tcm-geo').
  var sgTo = document.querySelector('meta[name="tcm-sg-to"]');
  function sgGuard(c) {
    if (c === 'SG' && sgTo) { if (!window.__tcmSgGo) location.replace(sgTo.getAttribute('content') + location.search + location.hash); return true; }
    return false;
  }
  (function () {
    var sw = document.querySelector('.region[data-edition]');
    if (!window.fetch) return;
    var here = sw ? sw.getAttribute('data-edition') : '', KEY = 'tcm-geo-x-' + here;
    function get(s, k) { try { return s.getItem(k); } catch (e) { return null; } }
    function set(s, k, v) { try { s.setItem(k, v); } catch (e) {} }
    try { localStorage.removeItem('tcm-sb-my'); } catch (e) {}
    function sgSwap() {
      var tpls = document.querySelectorAll('template[data-sg-for]');
      if (!tpls.length || !('content' in tpls[0])) return false;
      Array.prototype.forEach.call(tpls, function (t) {
        var old = document.getElementById(t.getAttribute('data-sg-for'));
        if (!old) return;
        var frag = t.content.cloneNode(true), el = frag.firstElementChild;
        if (!el) return;
        old.parentNode.replaceChild(frag, old);
        var rv = Array.prototype.slice.call(el.querySelectorAll('[data-rv]'));
        if (el.hasAttribute('data-rv')) rv.push(el);
        rv.forEach(function (x) { shown(x, 0); });
      });
      root.setAttribute('data-sb-cur', 'sgd');
      // Singapore is English and Chinese only: the language row stops offering the Malay page
      Array.prototype.forEach.call(document.querySelectorAll('.sbx-langs a[hreflang="ms"]:not([aria-current])'), function (a) {
        var s = a.previousElementSibling;
        if (s && s.tagName === 'SPAN') s.remove();
        a.remove();
      });
      // Singapore has no reseller programme (for now): the footer stops pointing to the Malaysian one
      Array.prototype.forEach.call(document.querySelectorAll('footer a[href*="/scan-buddy/reseller"]'), function (a) { a.remove(); });
      rsApply();   // a reseller code reaches the S$ payment links too
      return true;
    }
    function show(country) {
      if (sgGuard(country) || !sw) return;
      var want = country === 'SG' ? 'sg' : country === 'MY' ? 'my' : '';
      if (want === 'sg' && here === 'my' && sgSwap()) return;
      if (!want || want === here || document.querySelector('.geo') || get(localStorage, KEY)) return;
      var el = document.createElement('div');
      el.className = 'geo';
      el.setAttribute('role', 'region');
      el.setAttribute('aria-label', sw.getAttribute('aria-label') || 'Edition');
      var p = document.createElement('p'), a = document.createElement('a'), x = document.createElement('button');
      p.textContent = sw.getAttribute('data-l-geo');
      a.className = 'btn btn-primary btn-sm';
      a.href = sw.querySelector('a[data-edition="' + want + '"]').getAttribute('href');
      a.textContent = sw.getAttribute('data-l-geo-go');
      x.className = 'geo-x'; x.type = 'button';
      x.setAttribute('aria-label', sw.getAttribute('data-l-geo-x') || 'Dismiss');
      x.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg>';
      x.addEventListener('click', function () { set(localStorage, KEY, '1'); el.remove(); });
      a.addEventListener('click', function () { set(localStorage, KEY, '1'); });
      el.appendChild(p); el.appendChild(a); el.appendChild(x);
      document.body.appendChild(el);
    }
    var known = get(sessionStorage, 'tcm-geo');
    if (known !== null) { show(known); return; }
    if (window.__tcmGeo) { window.__tcmGeo.then(show).catch(function () {}); return; }   // asked already by the <head> guard
    if (!sw && !sgTo) return;
    fetch('/api/geo', { credentials: 'omit' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      var c = d && typeof d.country === 'string' ? d.country.toUpperCase() : '';
      if (d) set(sessionStorage, 'tcm-geo', c);   // an error answer is not cached: the next page asks again
      show(c);
    }).catch(function () {});
  })();

  // ---- Purchase currency: Stripe sends every buyer to /thank-you without saying which currency was paid, so
  // the currency of the payment link tapped (data-cur, MYR or SGD, written by the build) is kept for the
  // thank-you page's purchase event. A thank-you visit without a recent tap reports no currency at all.
  function keepCur(e) {
    var a = e.target && e.target.closest ? e.target.closest('a[data-cur]') : null;
    if (!a) return;
    try { localStorage.setItem('tcm-cur', JSON.stringify({ c: a.getAttribute('data-cur'), t: Date.now() })); } catch (x) {}
  }
  document.addEventListener('click', keepCur, true);
  document.addEventListener('auxclick', keepCur, true);

  // ---- Installable app: service worker + a gentle "add to home screen" card (phones only)
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {
    window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
  }
  (function () {
    var zh = document.documentElement.lang.indexOf('zh') === 0;
    var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone;
    var phone = window.matchMedia && matchMedia('(max-width: 820px) and (pointer: coarse)').matches;
    if (standalone || !phone) return;
    function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
    function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
    var snooze = +get('tcm-app-snooze') || 0;
    if (Date.now() < snooze) return;
    var views = (+get('tcm-views') || 0) + 1;
    set('tcm-views', views);
    var ua = navigator.userAgent;
    var ios = /iPhone|iPad|iPod/.test(ua) && !window.MSStream;
    var iosSafari = ios && /Safari/.test(ua) && !/CriOS|FxiOS|EdgiOS|Instagram|FBAN|FBAV|Line/.test(ua);
    var deferred = null;
    var T = zh ? {
      name: 'Top Creation Media', meta: '免费 · 不占空间 · 2 秒装好',
      title: '把 TCM 装进手机', perks: ['免费 AI 课和直播，一按就看', 'AI 营销工具随时打开', '每周新的营销文章'],
      add: '安装 App', later: '以后再说', close: '关闭',
      s1: '<b>1.</b> 按下方工具栏的 <b>分享</b>', s2: '<b>2.</b> 选 <b class="nb">“加入主屏幕”</b>'
    } : {
      name: 'Top Creation Media', meta: 'Free · tiny · 2-second install',
      title: 'Put TCM on your phone', perks: ['Free AI classes and livestreams', 'AI marketing tools, one tap away', 'A new marketing article every week'],
      add: 'Install the app', later: 'Not now', close: 'Close',
      s1: '<b>1.</b> Tap <b>Share</b> in the bar below', s2: '<b>2.</b> Choose <b>"Add to Home Screen"</b>'
    };
    var I = {
      play: '<path d="M8 5.5v13l10-6.5z"/>',
      spark: '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
      doc: '<path d="M7 3h7l4 4v14H7zM14 3v4h4M10 12h5M10 16h5"/>',
      share: '<path d="M12 3v12M8 7l4-4 4 4M6 11v9h12v-9"/>',
      plus: '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/>'
    };
    function svg(k) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + I[k] + '</svg>'; }
    function track(name) {
      if (window.gtag) gtag('event', name, { event_category: 'pwa' });
    }
    function show() {
      if (document.querySelector('.app-card')) return;
      var el = document.createElement('div');
      el.className = 'app-card' + (deferred ? '' : ' is-ios');
      el.setAttribute('role', 'dialog');
      el.setAttribute('aria-label', T.title);
      var perks = T.perks.map(function (t, i) { return '<li><i>' + svg(['play', 'spark', 'doc'][i]) + '</i>' + t + '</li>'; }).join('');
      var action = deferred
        ? '<button type="button" class="btn btn-primary app-add">' + T.add + '</button><button type="button" class="app-later">' + T.later + '</button>'
        : '<ol class="app-steps"><li><i>' + svg('share') + '</i><span>' + T.s1 + '</span></li><li><i>' + svg('plus') + '</i><span>' + T.s2 + '</span></li></ol>';
      el.innerHTML = '<button type="button" class="app-x" aria-label="' + T.close + '">&times;</button>' +
        '<div class="app-head"><img src="/assets/app/icon-192.png" alt="" width="58" height="58"><div><strong>' + T.name + '</strong><span>' + T.meta + '</span></div></div>' +
        '<p class="app-title">' + T.title + '</p><ul class="app-perks">' + perks + '</ul>' + action +
        (deferred ? '' : '<span class="app-arrow" aria-hidden="true"></span>');
      document.body.appendChild(el);
      requestAnimationFrame(function () { el.classList.add('on'); document.body.classList.add('app-open'); });
      track('pwa_prompt_shown');
      function close(days) {
        set('tcm-app-snooze', Date.now() + days * 864e5);
        el.classList.remove('on');
        document.body.classList.remove('app-open');
        setTimeout(function () { el.remove(); }, 450);
      }
      el.querySelector('.app-x').addEventListener('click', function () { close(14); track('pwa_prompt_later'); });
      var later = el.querySelector('.app-later');
      if (later) later.addEventListener('click', function () { close(14); track('pwa_prompt_later'); });
      var add = el.querySelector('.app-add');
      if (add) add.addEventListener('click', function () {
        deferred.prompt();
        deferred.userChoice.then(function (c) { track(c.outcome === 'accepted' ? 'pwa_installed' : 'pwa_prompt_dismissed'); close(c.outcome === 'accepted' ? 3650 : 14); deferred = null; });
      });
    }
    // Ask only from the second page view, after the visitor has had time to read.
    window.addEventListener('beforeinstallprompt', function (e) {
      e.preventDefault();
      deferred = e;
      if (views >= 2) setTimeout(show, 8000);
    });
    if (iosSafari && views >= 2) setTimeout(show, 12000);
    window.addEventListener('appinstalled', function () { set('tcm-app-snooze', Date.now() + 3650 * 864e5); track('pwa_installed'); });
  })();

  // ---- Scan Buddy reseller (代理) link: scan.topcreationmedia.com/p/RCODE opens a Scan Buddy page with ?rs=RCODE.
  // The code is kept for 60 days (first touch: a code already kept wins), added to the Scan Buddy payment links as
  // client_reference_id=rs_RCODE (links marked data-sb-pay by the build; a link that already carries a reference
  // keeps it), and named above the plans. The Scan Buddy webhook attributes the paid shop to that reseller.
  // rsApply runs again after the Singapore prices are swapped in (above), so the S$ links carry the code too.
  (function () {
    var RE = /^R[A-HJ-NP-Z2-9]{5}$/, KEY = 'tcm-rs', DAYS = 60, now = Date.now(), code = null;
    try {
      var kept = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (kept && RE.test(kept.c) && now - kept.t < DAYS * 864e5) code = kept.c;
    } catch (e) {}
    var m = /[?&]rs=([^&#]*)/.exec(location.search), q = m ? decodeURIComponent(m[1]).toUpperCase() : '';
    if (!code && RE.test(q)) {
      code = q;
      try { localStorage.setItem(KEY, JSON.stringify({ c: q, t: now })); } catch (e) {}
    }
    rsCode = code;
    rsApply();
  })();
  function rsApply() {
    var code = rsCode;
    if (!code) return;
    var links = document.querySelectorAll('a[data-sb-pay]');
    Array.prototype.forEach.call(links, function (a) {
      if (/[?&]client_reference_id=/.test(a.href) || !/^https:\/\/buy\.stripe\.com\//.test(a.href)) return;
      a.href += (a.href.indexOf('?') < 0 ? '?' : '&') + 'client_reference_id=rs_' + code;
    });
    var plans = document.querySelector('#plans .plans');
    if (!plans || !links.length || document.querySelector('#plans .rs-note')) return;
    var lang = (plans.closest('[lang]') || document.documentElement).lang || 'en';   // the Malay page's Singapore plans are English
    var note = document.createElement('p');
    note.className = 'rs-note';
    note.setAttribute('role', 'note');
    note.textContent = (/^zh/.test(lang) ? '推荐人：代理 ' : lang === 'ms' ? 'Dirujuk oleh penjual semula ' : 'Referred by reseller ') + code;
    plans.parentNode.insertBefore(note, plans);
  }

  // ---- AI Academy top banner (.aib, built by ai_banner() in tools/build_site.py). CSS scroll-snap does the swiping;
  // this adds arrows, dots, arrow keys and a gentle auto-play that pauses on hover, focus and touch, stops for good once the
  // visitor steers it, waits while the banner is off screen and never runs with reduced motion.
  Array.prototype.forEach.call(document.querySelectorAll('[data-aib]'), function (box) {
    var track = box.querySelector('.aib-track');
    var slides = Array.prototype.slice.call(track.querySelectorAll('.aib-slide'));
    var dots = Array.prototype.slice.call(box.querySelectorAll('[data-go]'));
    var num = box.querySelector('[data-n]');
    var pauseBtn = box.querySelector('[data-pause]');
    var motion = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: true };
    var cur = -1, lock = 0, lastW = window.innerWidth, timer = null, stopped = false, held = false, visible = !hasIO, raf = 0;
    function maxScroll() { return track.scrollWidth - track.clientWidth; }
    function mark(i) {
      if (i === cur) return;
      cur = i;
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === i); });
      dots.forEach(function (d, k) { if (k === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
      if (num) num.textContent = ('0' + (i + 1)).slice(-2);
    }
    function go(i, instant) {
      i = (i + slides.length) % slides.length;
      var now = instant || motion.matches;
      lock = now ? 0 : Date.now() + 700;   // no dot flicker while a button-driven scroll runs
      track.scrollTo({ left: Math.min(slides[i].offsetLeft, maxScroll()), behavior: now ? 'auto' : 'smooth' });
      mark(i);
    }
    function fromScroll() {
      if (Date.now() < lock) return;
      var x = track.scrollLeft, best = 0, dist = Infinity;
      if (maxScroll() > 0 && x >= maxScroll() - 2) best = slides.length - 1;
      else slides.forEach(function (s, k) { var d = Math.abs(s.offsetLeft - x); if (d < dist) { dist = d; best = k; } });
      mark(best);
    }
    function run() {
      clearInterval(timer); timer = null;
      if (!stopped && !held && visible && !document.hidden && !motion.matches) timer = setInterval(function () { go(cur + 1); }, 7000);
      track.setAttribute('aria-live', timer ? 'off' : 'polite');   // announce slide changes only when the visitor makes them
    }
    function stop() {
      if (stopped) return;
      stopped = true; run();
      if (pauseBtn) { pauseBtn.classList.add('is-paused'); pauseBtn.setAttribute('aria-label', pauseBtn.getAttribute('data-l-play')); }
    }
    function steer(i) { stop(); go(i); }
    track.addEventListener('scroll', function () { if (!raf) raf = requestAnimationFrame(function () { raf = 0; fromScroll(); }); }, { passive: true });
    track.addEventListener('pointerdown', function () { lock = 0; stop(); }, { passive: true });
    track.addEventListener('touchstart', stop, { passive: true });
    track.addEventListener('wheel', function (e) { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) stop(); }, { passive: true });
    box.querySelector('[data-prev]').addEventListener('click', function () { steer(cur - 1); });
    box.querySelector('[data-next]').addEventListener('click', function () { steer(cur + 1); });
    dots.forEach(function (d) { d.addEventListener('click', function () { steer(+d.getAttribute('data-go')); }); });
    track.addEventListener('keydown', function (e) {
      if (e.target !== track) return;
      var k = { ArrowRight: cur + 1, ArrowLeft: cur - 1, Home: 0, End: slides.length - 1 }[e.key];
      if (k === undefined) return;
      e.preventDefault(); steer(k);
    });
    // Tabbing to a link inside another slide brings that slide into view.
    track.addEventListener('focusin', function (e) {
      var s = e.target.closest && e.target.closest('.aib-slide');
      if (s && e.target !== track) { stop(); var i = slides.indexOf(s); if (i !== cur) go(i); }
    });
    // Hover or keyboard focus holds the auto-play (focus on the pause button itself does not, so Start keeps it running).
    function focusHolds() { var a = document.activeElement; return box.contains(a) && a !== pauseBtn; }
    box.addEventListener('mouseenter', function () { held = true; run(); });
    box.addEventListener('mouseleave', function () { held = focusHolds(); run(); });
    box.addEventListener('focusin', function () { held = focusHolds(); run(); });
    box.addEventListener('focusout', function (e) { if (!box.contains(e.relatedTarget)) { held = false; run(); } });
    document.addEventListener('visibilitychange', run);
    if (hasIO) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; run(); }, { threshold: 0.5 }).observe(box);
    if (pauseBtn) pauseBtn.addEventListener('click', function () {
      if (!stopped) { stop(); return; }
      stopped = false; held = false;
      pauseBtn.classList.remove('is-paused'); pauseBtn.setAttribute('aria-label', pauseBtn.getAttribute('data-l-pause'));
      run();
    });
    function syncMotion() { if (pauseBtn) pauseBtn.hidden = motion.matches; run(); }
    if (motion.addEventListener) motion.addEventListener('change', syncMotion);
    mark(0);
    syncMotion();
    window.addEventListener('resize', function () { if (window.innerWidth !== lastW) { lastW = window.innerWidth; go(cur, true); } });
  });
  // ---- Ads signal: a visitor reached the AI Academy price section (counted once per visit, even without a purchase).
  var ways = document.getElementById('ways');
  if (ways && hasIO && /ai-classes/.test(location.pathname)) {
    var seenWays = false;
    try { seenWays = sessionStorage.getItem('tcm-ways') === '1'; } catch (x) {}
    if (!seenWays) {
      var waysIO = new IntersectionObserver(function (es) {
        if (!es[0].isIntersecting) return;
        waysIO.disconnect();
        try { sessionStorage.setItem('tcm-ways', '1'); } catch (x) {}
        if (window.gtag) gtag('event', 'view_item_list', { item_list_name: 'AI Academy plans' });
        if (window.fbq) fbq('track', 'ViewContent', { content_name: 'AI Academy plans' });
      }, { rootMargin: '0px 0px -35% 0px' });
      waysIO.observe(ways);
    }
  }

  // ---- Funnel tracking for the pages that sell (AI Academy, Scan Buddy, plans, AI tools): which sections people reach,
  // how far they scroll, how long they stay, and which payment / WhatsApp buttons they press. Each event fires once
  // per page view, so the numbers read as "visitors who did X". Sent to GA4 and Meta; nothing is sent to our own server.
  if (/ai-classes|scan-buddy|membership|ai-tools|ai-video/.test(location.pathname)) {
    var fired = {};
    var ping = function (name, params, fbName) {
      var key = name + '|' + (params && (params.section || params.depth || params.seconds || '') || '');
      if (fired[key]) return; fired[key] = 1;
      if (window.gtag) gtag('event', name, params || {});
      if (window.fbq && fbName) fbq('trackCustom', fbName, params || {});
    };
    // Sections reached (the first 40% of a section on screen counts as seen).
    if (hasIO) {
      var secIO = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (!e.isIntersecting) return;
          secIO.unobserve(e.target);
          ping('section_view', { section: e.target.id });
        });
      }, { rootMargin: '0px 0px -35% 0px' });
      [].forEach.call(document.querySelectorAll('main section[id], section[id]'), function (el) { secIO.observe(el); });
    }
    // Scroll depth.
    var depths = [25, 50, 75, 100];
    window.addEventListener('scroll', function () {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      if (h <= 0) return;
      var pct = Math.min(100, Math.round(window.scrollY / h * 100));
      depths.forEach(function (d) { if (pct >= d - (d === 100 ? 3 : 0)) ping('scroll_depth', { depth: d }, d === 50 || d === 100 ? 'Scroll' + d : null); });
    }, { passive: true });
    // Time on page, counting only while the tab is visible.
    var seen = 0;
    setInterval(function () {
      if (document.visibilityState !== 'visible') return;
      seen += 5;
      if (seen === 30 || seen === 60 || seen === 120) ping('engaged_time', { seconds: seen }, seen === 60 ? 'Engaged60s' : null);
    }, 5000);
    // Button presses. Payment links also keep their own begin_checkout / InitiateCheckout (see the link markup).
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest && ev.target.closest('a[href]');
      if (!a) return;
      var href = a.getAttribute('href') || '';
      var sec = a.closest('section[id]');
      var where = sec ? sec.id : 'page';
      var card = a.closest('.card, .plan, article, li');
      var h = card && card.querySelector('h2, h3, h4');
      var label = (h ? h.textContent : a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60);
      if (/buy\.stripe\.com/.test(href)) {
        if (window.gtag) gtag('event', 'select_item', { item_list_name: where, item_name: label });
      } else if (/wa\.me|whatsapp/.test(href)) {
        if (window.gtag) gtag('event', 'whatsapp_click', { section: where, link_text: label });
        if (window.fbq) fbq('track', 'Contact');
      }
    }, true);
  }

  // ---- Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

/* Plan details (what is included, bonuses) stay open on wide screens and fold on phones */
(function () {
  if (window.innerWidth > 700) document.querySelectorAll('details.plan-feats,details.apl').forEach(function (d) { d.open = true; });
})();

/* Headline boxes on the AI course page: open the matching sample tab, then scroll to it */
(function () {
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-tab]');
    if (!a) return;
    var t = document.getElementById('t-' + a.getAttribute('data-tab'));
    if (t) t.click();
  });
})();

/* /marketing-services: a link to one package (#pkg-web) opens its row */
(function () {
  function openPkg() {
    var m = /^#(pkg-[a-z]+)$/.exec(location.hash), d = m && document.getElementById(m[1]);
    if (d && d.tagName === 'DETAILS' && !d.open) { d.open = true; d.scrollIntoView({ block: 'start' }); }
  }
  window.addEventListener('hashchange', openPkg);
  openPkg();
})();

/* Anchor links (e.g. /ai-classes#ways): lazy images above the target change the page height after the browser has scrolled,
   so the target can land under the sticky header. Once the page has loaded, put the target back at the top (scroll-padding
   keeps it clear of the header). */
(function () {
  var h = location.hash;
  if (!h || h.length < 2) return;
  function fix() {
    var el; try { el = document.getElementById(decodeURIComponent(h.slice(1))); } catch (e) { return; }
    if (el) el.scrollIntoView({ block: 'start', behavior: 'auto' });
  }
  if (document.readyState === 'complete') setTimeout(fix, 300);
  else window.addEventListener('load', function () { setTimeout(fix, 300); setTimeout(fix, 1200); });
})();
