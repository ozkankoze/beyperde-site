/* Bey Perde — ortak davranışlar: başlık, mobil menü, galeri görüntüleyici, görsel değiştirme,
   WhatsApp düğmesi, çerez bildirimi, içindekiler vurgusu. Bağımlılık yok. */
(() => {
  'use strict';
  const w = window, d = document, html = d.documentElement, BP = window.BP || {};
  const rtl = html.dir === 'rtl';
  const $ = (s, r = d) => r.querySelector(s), $$ = (s, r = d) => [...r.querySelectorAll(s)];

  /* ---------- başlık ---------- */
  const hdr = $('[data-header]');
  const intro = $('[data-intro]');
  const hero = $('.pj-hero, .prt-hero');
  const wa = $('[data-wa-float]');
  let lastY = scrollY, ticking = false;
  function onScroll() {
    ticking = false;
    const y = scrollY;
    if (hdr) {
      let solid = true;
      if (intro) solid = intro.getBoundingClientRect().bottom < 134;
      else if (hero) solid = hero.getBoundingClientRect().bottom < 134;
      hdr.classList.toggle('solid', solid);
      // içerikte aşağı inerken gizle, yukarı çıkınca göster
      const hide = solid && y > lastY + 4 && y > 600 && !d.body.classList.contains('locked');
      if (hide) hdr.classList.add('hide'); else if (y < lastY - 4 || y < 600) hdr.classList.remove('hide');
    }
    if (wa) {
      let off = false;
      if (intro && !intro.classList.contains('static')) { const r = intro.getBoundingClientRect(); off = r.bottom > innerHeight * 1.2 && -r.top < innerHeight * 0.4; }
      const foot = $('.site-footer');
      if (foot && foot.getBoundingClientRect().top < innerHeight - 40) off = true;
      wa.classList.toggle('off', off);
    }
    lastY = y;
  }
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll); onScroll();
  d.addEventListener('bp:intro-static', onScroll);

  /* ---------- odak tuzağı ---------- */
  function trap(el, ev) {
    if (ev.key !== 'Tab') return;
    const f = $$('a[href],button:not([disabled]),input:not([disabled]),select,textarea,[tabindex]:not([tabindex="-1"])', el).filter((x) => x.offsetParent !== null);
    if (!f.length) return;
    const first = f[0], last = f[f.length - 1];
    if (ev.shiftKey && d.activeElement === first) { ev.preventDefault(); last.focus(); }
    else if (!ev.shiftKey && d.activeElement === last) { ev.preventDefault(); first.focus(); }
  }
  function lock(on) { d.body.classList.toggle('locked', on); }

  /* ---------- mobil menü ---------- */
  const mm = $('#mmenu'), mOpen = $('[data-menu-open]');
  if (mm && mOpen) {
    const close = () => { mm.hidden = true; mOpen.setAttribute('aria-expanded', 'false'); lock(false); mOpen.focus(); };
    mOpen.addEventListener('click', () => { mm.hidden = false; mOpen.setAttribute('aria-expanded', 'true'); lock(true); $('[data-menu-close]', mm).focus(); });
    $('[data-menu-close]', mm).addEventListener('click', close);
    mm.addEventListener('keydown', (ev) => { if (ev.key === 'Escape') close(); trap(mm, ev); });
    mm.addEventListener('click', (ev) => { const a = ev.target.closest('a'); if (a && a.getAttribute('href').includes('#')) close(); });
    matchMedia('(min-width: 1141px)').addEventListener('change', (e) => { if (e.matches && !mm.hidden) close(); });
  }

  /* ---------- görsel değiştirme (rustik başlıkları, ürün küçük resimleri) ---------- */
  $$('[data-swap]').forEach((wrap) => {
    const root = wrap.closest('.feat-grid, .viewer') || wrap;
    const main = $('.swap-img', root);
    if (!main) return;
    const pic = main.closest('picture');
    const link = main.closest('a');
    $$('[data-swap-src]', wrap).forEach((b) => b.addEventListener('click', () => {
      $$('[data-swap-src]', wrap).forEach((x) => x.setAttribute('aria-pressed', x === b));
      const srcs = $$('source', b);
      main.classList.add('fading');
      setTimeout(() => {
        $$('source', pic).forEach((s, i) => { if (srcs[i]) s.srcset = srcs[i].srcset; });
        main.src = b.dataset.swapSrc; main.alt = b.dataset.swapAlt || '';
        if (link) link.href = b.dataset.swapSrc;
        const done = () => main.classList.remove('fading');
        if (main.complete) requestAnimationFrame(done); else main.addEventListener('load', done, { once: true });
      }, 220);
    }));
  });

  /* ---------- galeri görüntüleyici ---------- */
  const T = {
    tr: { close: 'Kapat', prev: 'Önceki', next: 'Sonraki', photo: 'Fotoğraf' },
    en: { close: 'Close', prev: 'Previous', next: 'Next', photo: 'Photograph' },
    ar: { close: 'إغلاق', prev: 'السابق', next: 'التالي', photo: 'صورة' },
  }[BP.lang || 'tr'];
  const arrow = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  let lb, list = [], cur = 0, opener = null, z = 1, tx = 0, ty = 0, resetZoom = () => {};
  function build() {
    lb = d.createElement('div');
    lb.className = 'lb'; lb.hidden = true;
    lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', T.photo);
    lb.innerHTML = `<div class="lb-top"><span class="lb-n" aria-live="polite"></span><button class="icon-btn lb-x" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><span class="sr">${T.close}</span></button></div>
      <div class="lb-fig"><img alt=""></div><p class="lb-cap"></p>
      <button class="lb-nav lb-prev" type="button" aria-label="${T.prev}">${arrow}</button><button class="lb-nav lb-next" type="button" aria-label="${T.next}">${arrow}</button>`;
    d.body.appendChild(lb);
    lb.addEventListener('click', (ev) => {
      if (ev.target.closest('.lb-x') || ev.target === lb || ev.target.classList.contains('lb-fig')) close();
      else if (ev.target.closest('.lb-prev')) show(cur - 1);
      else if (ev.target.closest('.lb-next')) show(cur + 1);
    });
    lb.addEventListener('keydown', (ev) => {
      if (ev.key === 'Escape') close();
      else if (ev.key === 'ArrowRight') show(cur + (rtl ? -1 : 1));
      else if (ev.key === 'ArrowLeft') show(cur + (rtl ? 1 : -1));
      trap(lb, ev);
    });
    // yakınlaştırma: mobilde iki parmakla büyütme + çift dokunma, masaüstünde fotoğrafa tıklayınca büyütme
    const fig = $('.lb-fig', lb), im = $('img', fig);
    const clampXY = () => { const mx = im.clientWidth * (z - 1) / 2, my = im.clientHeight * (z - 1) / 2; tx = Math.max(-mx, Math.min(mx, tx)); ty = Math.max(-my, Math.min(my, ty)); };
    const apply = () => { clampXY(); im.style.transform = z > 1 ? `translate(${tx}px,${ty}px) scale(${z})` : ''; fig.classList.toggle('zoomed', z > 1); };
    const zoomAt = (nz, cx, cy) => { const r = im.getBoundingClientRect(), ox = cx - (r.left + r.width / 2), oy = cy - (r.top + r.height / 2); const k = nz / z; tx = (tx - ox) * k + ox; ty = (ty - oy) * k + oy; z = nz; if (z <= 1.01) { z = 1; tx = ty = 0; } apply(); };
    resetZoom = () => { z = 1; tx = ty = 0; apply(); };
    let sx = null, sy = 0, px = 0, py = 0, d0 = 0, z0 = 1, pinched = false, lastTap = 0;
    const dist = (t) => Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY);
    fig.addEventListener('touchstart', (e) => {
      if (e.touches.length === 2) { d0 = dist(e.touches); z0 = z; pinched = true; sx = null; return; }
      const t = e.touches[0]; sx = t.clientX; sy = t.clientY; px = tx; py = ty; pinched = false;
    }, { passive: true });
    fig.addEventListener('touchmove', (e) => {
      if (e.touches.length === 2 && d0) {
        e.preventDefault();
        const t = e.touches, cx = (t[0].clientX + t[1].clientX) / 2, cy = (t[0].clientY + t[1].clientY) / 2;
        zoomAt(Math.max(1, Math.min(3, z0 * dist(t) / d0)), cx, cy);
      } else if (e.touches.length === 1 && z > 1 && sx !== null) {
        e.preventDefault(); tx = px + e.touches[0].clientX - sx; ty = py + e.touches[0].clientY - sy; apply();
      }
    }, { passive: false });
    fig.addEventListener('touchend', (e) => {
      if (e.touches.length) return;
      d0 = 0;
      const t = e.changedTouches[0];
      if (!pinched && sx !== null) {
        const dx = t.clientX - sx, dy = t.clientY - sy, now = Date.now();
        if (Math.abs(dx) < 10 && Math.abs(dy) < 10) {
          if (now - lastTap < 300) { zoomAt(z > 1 ? 1 : 2.5, t.clientX, t.clientY); lastTap = 0; e.preventDefault(); }
          else lastTap = now;
        } else if (z === 1 && Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(cur + ((dx < 0) !== rtl ? 1 : -1));
      }
      sx = null;
    });
    im.addEventListener('click', (e) => { if (e.pointerType === 'touch' || matchMedia('(hover: none)').matches) return; e.stopPropagation(); zoomAt(z > 1 ? 1 : 2.2, e.clientX, e.clientY); });
    fig.addEventListener('mousemove', (e) => {
      if (z <= 1) return;
      const r = fig.getBoundingClientRect();
      tx = -((e.clientX - r.left) / r.width - 0.5) * im.clientWidth * (z - 1);
      ty = -((e.clientY - r.top) / r.height - 0.5) * im.clientHeight * (z - 1);
      apply();
    });
  }
  function show(i) {
    cur = (i + list.length) % list.length;
    resetZoom();
    const a = list[cur], img = $('img', a);
    const im = $('.lb-fig img', lb);
    im.src = a.getAttribute('href'); im.alt = (img && img.alt) || '';
    $('.lb-cap', lb).textContent = a.dataset.cap || (img && img.alt) || '';
    $('.lb-n', lb).textContent = list.length > 1 ? `${cur + 1} / ${list.length}` : '';
    $$('.lb-nav', lb).forEach((b) => { b.hidden = list.length < 2; });
  }
  function open(a) {
    if (!lb) build();
    list = $$(`[data-lb="${a.dataset.lb}"]`).filter((x) => !x.closest('[hidden]'));
    opener = a; lb.hidden = false; lock(true); show(list.indexOf(a)); $('.lb-x', lb).focus();
  }
  function close() { resetZoom(); lb.hidden = true; lock(false); if (opener) opener.focus({ preventScroll: true }); }
  d.addEventListener('click', (ev) => {
    const a = ev.target.closest('[data-lb]');
    if (a) { ev.preventDefault(); open(a); return; }
    const p = ev.target.closest('[data-lb-proxy]');
    if (p) {
      ev.preventDefault();
      const href = p.getAttribute('href');
      const t = $$('[data-lb]').find((x) => x.getAttribute('href') === href);
      if (t) open(t); else { if (!lb) build(); list = [p]; p.dataset.lb = '_'; opener = p; lb.hidden = false; lock(true); show(0); }
    }
  });

  /* ---------- içindekiler vurgusu ---------- */
  const toc = $$('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((en) => en.forEach((e) => { if (e.isIntersecting) toc.forEach((a) => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id)); }), { rootMargin: '-40% 0px -55% 0px' });
    toc.forEach((a) => { const t = d.getElementById(a.getAttribute('href').slice(1)); if (t) io.observe(t); });
  }

  /* ---------- çerez bildirimi ve izin yönetimi ---------- */
  const analytics = !!(BP.consent && BP.consent.analytics);   // ölçüm kodu (GA4 / Google Ads) tanımlıysa true
  // ölçüm eklenince anahtar değişir: daha önce yalnızca "Anladım" diyenlere de bir kez izin sorulur
  const KEY = analytics ? 'bp-consent-v2' : 'bp-consent';
  const get = () => { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (_) { return null; } };
  const set = (v) => { try { localStorage.setItem(KEY, JSON.stringify({ v, t: Date.now() })); } catch (_) { /* depolama kapalı */ } };
  const ck = $('[data-cookie]');
  if (ck && !get()) {
    // bildirim kısa bir gecikmeyle gösterilir; ana sayfada açılış animasyonu bitince ya da ilk kaydırmada
    let shown = false;
    const showCk = () => { if (shown) return; shown = true; ck.hidden = false; removeEventListener('scroll', onFirst); };
    const onFirst = () => { if (scrollY > 120) showCk(); };
    addEventListener('scroll', onFirst, { passive: true });
    if (intro) { d.addEventListener('bp:intro-static', () => setTimeout(showCk, 400), { once: true }); setTimeout(showCk, 4500); }
    else setTimeout(showCk, 900);
    const ok = $('[data-cookie-ok]', ck);
    if (ok) ok.addEventListener('click', () => { set('necessary'); ck.hidden = true; });
    $$('[data-consent]', ck).forEach((b) => b.addEventListener('click', () => { set(b.dataset.consent); ck.hidden = true; }));
  }
  const mgr = $('[data-consent-manage]');
  if (mgr) {
    const st = $('[data-consent-state]', mgr);
    const render = () => { const c = get(); st.textContent = analytics ? (c && c.v === 'all' ? 'Durum: ölçüm çerezlerine izin verildi.' : 'Durum: yalnızca zorunlu depolama.') : 'Durum: sitede yalnızca zorunlu depolama kullanılıyor; değiştirilecek bir tercih yok.'; };
    $$('[data-consent]', mgr).forEach((b) => { if (b.dataset.consent === 'all') b.hidden = !analytics; b.addEventListener('click', () => { set(b.dataset.consent); render(); if (ck) ck.hidden = true; }); });
    render();
  }
  /* ---------- ölçüm (GA4 / Google Ads): yalnızca data.py'de kimlik girildiyse VE ziyaretçi izin verdiyse yüklenir ---------- */
  let gaOn = false;
  const loadGA = () => {
    const first = BP.ga || BP.ads;
    if (gaOn || !first || !analytics || (get() || {}).v !== 'all') return;
    gaOn = true;
    w.dataLayer = w.dataLayer || [];
    w.gtag = function () { w.dataLayer.push(arguments); };
    w.gtag('consent', 'default', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'denied', analytics_storage: 'granted' });
    w.gtag('js', new Date());
    if (BP.ga) w.gtag('config', BP.ga, { anonymize_ip: true });
    if (BP.ads) w.gtag('config', BP.ads, { allow_ad_personalization_signals: false });
    const sc = d.createElement('script'); sc.async = true; sc.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(first);
    d.head.appendChild(sc);
  };
  loadGA();
  $$('[data-consent]').forEach((b) => b.addEventListener('click', () => setTimeout(loadGA, 0)));
  // dönüşüm olayları: WhatsApp, telefon, e-posta tıklamaları ve gönderilen teklif formu (ölçüm kapalıysa hiçbir şey yapmaz)
  const track = (name, params) => { if (gaOn && typeof w.gtag === 'function') w.gtag('event', name, params || {}); };
  const conv = (k) => { const id = BP.conv && BP.conv[k]; if (id && gaOn && typeof w.gtag === 'function') w.gtag('event', 'conversion', { send_to: id, transport_type: 'beacon' }); };
  d.addEventListener('click', (ev) => {
    const a = ev.target.closest && ev.target.closest('a[href]');
    if (!a) return;
    const href = a.getAttribute('href') || '';
    const where = { page_path: location.pathname, link_location: a.closest('header') ? 'header' : a.closest('footer') ? 'footer' : a.classList.contains('wa-float') ? 'float' : 'content' };
    if (/^https:\/\/wa\.me\//.test(href)) { track('whatsapp_click', where); conv('whatsapp'); }
    else if (/^tel:/.test(href)) { track('phone_click', where); conv('phone'); }
    else if (/^mailto:/.test(href)) track('email_click', where);
  }, { capture: true, passive: true });
  d.addEventListener('bp:lead', (ev) => track('generate_lead', Object.assign({ page_path: location.pathname }, ev.detail || {})));
  // sayfaya özel ölçüm olayları (ör. Pro Partner): yalnızca izin verilmişse gönderilir; dönüşüm (conversion) olarak işaretlenmez
  d.addEventListener('bp:track', (ev) => { const x = ev.detail || {}; if (x.name && /^[a-z_]{3,40}$/.test(x.name)) track(x.name, x.params || {}); });
})();
