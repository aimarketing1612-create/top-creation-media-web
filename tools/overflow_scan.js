// Text-overflow scan, run inside a page by tools/test_site.js (page.evaluate).
// It returns one entry for every piece of visible text that does not sit properly inside its box:
//   page-scroll    the page scrolls sideways
//   spill / clip   an element's content is wider than the element (scrollWidth > clientWidth) and its text
//                  really runs past the edge (visible overflow = spill, hidden overflow = clip)
//   cross          text crosses the edge of a visible box around it (a card, a pill, a clipped parent)
//   offscreen      text runs past the edge of the screen
//   box-offscreen  a box sticks out of the screen and nothing clips it
//   pill-wrap      a fully rounded box (pill) whose text wrapped onto a second line: the corners no longer
//                  fit the text. Give it a fixed radius, shorter text or more room.
// Scroll strips (overflow-x auto/scroll, e.g. the tab strip and wide tables) and the logo marquee are skipped:
// their content is meant to be wider than the screen.
module.exports = function overflowScan() {
  const out = [], seen = new Set();
  const vw = document.documentElement.clientWidth;
  const name = el => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    const c = (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2).join('.');
    return c ? s + '.' + c : s;
  };
  const path = el => { const a = []; for (let e = el; e && e !== document.body && a.length < 3; e = e.parentElement) a.unshift(name(e)); return a.join(' > '); };
  const add = (kind, el, px, txt) => {
    const k = kind + '|' + path(el);
    if (seen.has(k)) return;
    seen.add(k);
    out.push({ kind, el: path(el), px: Math.round(px), text: (txt || el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 50) });
  };
  const scroller = cs => /auto|scroll/.test(cs.overflowX);
  // a "box" is something the eye reads as a container: it has a background, a border, or it clips
  const boxed = cs => cs.backgroundImage !== 'none' || !/rgba\(0, 0, 0, 0\)|transparent/.test(cs.backgroundColor) ||
    parseFloat(cs.borderLeftWidth) + parseFloat(cs.borderRightWidth) > 0 || cs.overflowX !== 'visible';

  const sideways = document.documentElement.scrollWidth - innerWidth;
  if (sideways > 0) out.push({ kind: 'page-scroll', el: 'html', px: sideways, text: '' });

  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  for (let n; (n = walker.nextNode());) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement;
    if (!el || el.closest('script,style,noscript,template,[hidden],.skip,.marquee,svg')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    range.selectNodeContents(n);
    const rects = [...range.getClientRects()].filter(r => r.width > 1 && r.height > 1);
    if (!rects.length) continue;
    const L = Math.min(...rects.map(r => r.left)), R = Math.max(...rects.map(r => r.right));

    // Skip what the visitor cannot see: closed menus and collapsed panels. (Scroll-reveal and entrance
    // animations start at opacity 0 too, but they do show, so [data-rv] and .rise are still checked.)
    let hidden = false;
    for (let a = el; a && a !== document.documentElement; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.opacity === '0' && !a.hasAttribute('data-rv') && !/\brise\b/.test(a.className)) { hidden = true; break; }
      if (a.clientWidth <= 1 && s.overflowX === 'hidden') { hidden = true; break; }
    }
    if (hidden) continue;

    // 1. content wider than the element itself
    const eb = el.getBoundingClientRect();
    if (el.scrollWidth - el.clientWidth > 1 && cs.display !== 'inline' && !scroller(cs) && (R > eb.right + 1 || L < eb.left - 1)) {
      add(cs.overflowX === 'visible' ? 'spill' : 'clip', el, el.scrollWidth - el.clientWidth);
    }

    // 2. text crossing the edge of a box around it, or the edge of the screen
    let inScroller = false;
    for (let a = el; a && a !== document.body; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (a !== el && scroller(s)) { inScroller = true; break; }
      if (s.display === 'inline' || s.display === 'contents') continue;
      if (a !== el && !boxed(s)) continue;
      const b = a.getBoundingClientRect();
      if (b.width < 2) continue;
      const over = Math.max(R - b.right, b.left - L);
      if (over > 1) { add('cross', a, over, n.nodeValue); break; }
    }
    if (!inScroller && (R > vw + 1 || L < -1)) add('offscreen', el, Math.max(R - vw, -L), n.nodeValue);

    // 3. a pill whose text wrapped (pills that stack two lines on purpose carry an icon and are left alone)
    for (let a = el; a && a !== document.body; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (!boxed(s) || s.display === 'inline') continue;
      const b = a.getBoundingClientRect(), rad = parseFloat(s.borderTopLeftRadius) || 0;
      if (rad > 12 && rad >= b.height / 2 - 1) {
        const lines = new Set(rects.map(r => Math.round(r.top / 4))).size;
        const tall = b.height > 70 && b.height > 2.6 * parseFloat(s.fontSize) + parseFloat(s.paddingTop) + parseFloat(s.paddingBottom);
        if (lines > 1 || (tall && a.textContent.trim().length < 120 && !a.querySelector('img,svg,video'))) add('pill-wrap', a, b.height, a.textContent);
      }
      break;
    }
  }

  // 4. boxes that stick out of the screen with nothing clipping them
  for (const a of document.body.querySelectorAll('*')) {
    if (a.closest('.marquee,svg,[hidden],.skip')) continue;
    const s = getComputedStyle(a);
    if (s.display === 'none' || s.visibility === 'hidden' || s.position === 'fixed') continue;
    if (!a.children.length && !a.textContent.trim() && a.tagName !== 'IMG') continue;
    const b = a.getBoundingClientRect();
    if (b.width < 2 || b.height < 2 || b.right <= vw + 1) continue;
    let clipped = false;
    for (let p = a.parentElement; p && p !== document.documentElement; p = p.parentElement) {
      if (/auto|scroll|hidden|clip/.test(getComputedStyle(p).overflowX)) { clipped = true; break; }
    }
    if (!clipped) add('box-offscreen', a, b.right - vw);
  }
  return out;
};
