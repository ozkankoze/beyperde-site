// Beyperde Pro Partner sayfası: kaydırınca beliren içerik, hafif parallax, koleksiyon şeridi ve tanışma formu.
// Başarı mesajı yalnızca sunucu kaydı onaylayınca gösterilir; ölçüm olayları site.js'teki izinli gtag üzerinden gider.
(function () {
  'use strict';
  const d = document, w = window;
  const $ = (s, r) => (r || d).querySelector(s);
  const $$ = (s, r) => Array.from((r || d).querySelectorAll(s));
  const reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const track = (name, params) => d.dispatchEvent(new CustomEvent('bp:track', { detail: { name, params: Object.assign({ page_path: location.pathname }, params || {}) } }));

  /* ---------- UTM ve kaynak: ilk geliş oturum boyunca saklanır ---------- */
  const UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];
  let attr = {};
  try { attr = JSON.parse(sessionStorage.getItem('bp-pp-attr') || '{}'); } catch (_) { attr = {}; }
  const qs = new URLSearchParams(location.search);
  if (UTM_KEYS.some((k) => qs.get(k))) { attr = {}; UTM_KEYS.forEach((k) => { if (qs.get(k)) attr[k] = qs.get(k).slice(0, 120); }); }
  if (!attr.referrer && d.referrer && !d.referrer.startsWith(location.origin)) attr.referrer = d.referrer.slice(0, 200);
  if (!attr.landing) attr.landing = (location.pathname + location.search).slice(0, 300);
  try { sessionStorage.setItem('bp-pp-attr', JSON.stringify(attr)); } catch (_) { /* gizli pencere */ }
  track('pp_page_view', { utm_source: attr.utm_source || '', utm_campaign: attr.utm_campaign || '' });
  // ilk ziyarette çerez izni sayfa açıldıktan sonra verilirse sayfa görüntüleme olayını izinden sonra bir kez daha gönder
  $$('[data-consent="all"]').forEach((b) => b.addEventListener('click', () => setTimeout(() => track('pp_page_view', { utm_source: attr.utm_source || '', utm_campaign: attr.utm_campaign || '' }), 300), { once: true }));

  /* ---------- kaydırınca beliren içerik ---------- */
  const rev = $$('[data-prt-reveal]');
  if (reduce || !('IntersectionObserver' in w)) { rev.forEach((el) => el.classList.add('is-in')); $$('[data-prt-line]').forEach((l) => l.classList.add('is-in')); }
  else {
    const io = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rev.forEach((el, i) => { if (el.closest('.prt-hero')) el.style.transitionDelay = (0.7 + (i % 3) * 0.15) + 's'; io.observe(el); });
  }

  /* ---------- hafif parallax (yalnızca transform; azaltılmış hareket tercihinde kapalı) ---------- */
  const par = $$('[data-prt-parallax]');
  if (!reduce && par.length && w.matchMedia('(min-width: 900px)').matches) {
    let ticking = false;
    const run = () => {
      ticking = false;
      const vh = w.innerHeight;
      par.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        const k = parseFloat(el.dataset.prtParallax) || 0.12;
        const off = ((r.top + r.height / 2) - vh / 2) * -k;
        const img = el.matches('.prt-hero-media') ? el : el.querySelector('img');
        if (img) img.style.transform = `translate3d(0,${off.toFixed(1)}px,0)` + (img === el ? '' : ' scale(1.12)');
      });
    };
    w.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  }

  /* ---------- mobil sabit toplantı CTA'sı: hero geçilince görünür, form görünürken gizlenir ---------- */
  const sticky = $('[data-pp-sticky]'), heroEl = $('.prt-hero'), formSec = $('#tanisma');
  if (sticky && heroEl && formSec && 'IntersectionObserver' in w) {
    sticky.hidden = false;
    let heroIn = true, formIn = false;
    const upd = () => sticky.classList.toggle('is-on', !heroIn && !formIn);
    new IntersectionObserver(([en]) => { heroIn = en.isIntersecting; upd(); }, { threshold: 0.15 }).observe(heroEl);
    new IntersectionObserver(([en]) => { formIn = en.isIntersecting; upd(); }, { threshold: 0.05 }).observe(formSec);
  }

  /* ---------- hero başlığı: satır satır maske açılışı ---------- */
  const lines = $$('[data-prt-line]');
  requestAnimationFrame(() => lines.forEach((l, i) => { l.style.transitionDelay = (0.25 + i * 0.18) + 's'; l.classList.add('is-in'); }));

  /* ---------- avantajlar: metin ilerledikçe sabit çerçevedeki görsel maskeyle değişir ---------- */
  const frames = $$('[data-prt-frame]');
  if (frames.length && 'IntersectionObserver' in w) {
    const show = (i) => frames.forEach((f) => f.classList.toggle('is-on', f.dataset.prtFrame === String(i)));
    const so = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) show(en.target.dataset.prtStep); }), { rootMargin: '-45% 0px -45% 0px' });
    $$('[data-prt-step]').forEach((el) => so.observe(el));
  }

  /* ---------- koleksiyon dizini: klavye odağında da önizleme ---------- */
  $$('[data-prt-preview]').forEach((a) => {
    const li = a.closest('li');
    a.addEventListener('focus', () => li.classList.add('is-hover'));
    a.addEventListener('blur', () => li.classList.remove('is-hover'));
  });

  /* ---------- CTA tıklamaları ve sektöre göre ön seçim ---------- */
  $$('[data-pp-cta]').forEach((a) => a.addEventListener('click', () => {
    track('pp_cta_click', { cta: a.dataset.ppCta });
    const sel = $('#prt-alan');
    const map = { 'ic-mimarlik': 'ic-mimarlik', villa: 'gelistirici', gayrimenkul: 'gayrimenkul', mobilya: 'mobilya', 'akilli-ev': 'akilli-ev' };
    if (sel && a.dataset.ppAlan && !sel.value && map[a.dataset.ppAlan]) { sel.value = map[a.dataset.ppAlan]; const det = sel.closest('details'); if (det) det.open = true; }
  }));

  /* ---------- form ---------- */
  const form = $('[data-prt-form]');
  if (!form) return;
  let msgs = {};
  try { msgs = JSON.parse($('template[data-prt-msgs]', form).content.textContent); } catch (_) { msgs = {}; }
  const status = $('.prt-status', form), summary = $('.prt-summary', form), btn = $('button[type=submit]', form);
  const tField = form.querySelector('input[name=t]');
  if (tField) tField.value = String(Date.now());
  let started = false;
  form.addEventListener('focusin', () => { if (!started) { started = true; track('pp_form_start'); } });

  const emailOk = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
  const phoneOk = (v) => { const n = v.replace(/\D/g, ''); return n.length >= 10 && n.length <= 15; };
  function setErr(field, on, msg) {
    const box = field.closest('.prt-field'); if (!box) return;
    const p = $('.prt-ferr', box);
    box.classList.toggle('is-err', on);
    if (p) { p.hidden = !on; p.textContent = on ? msg : ''; }
    $$('input,select,textarea', box).forEach((i) => { if (on) i.setAttribute('aria-invalid', 'true'); else i.removeAttribute('aria-invalid'); });
  }
  function check(el) {
    const v = (el.value || '').trim();
    let bad = false;
    if (el.type === 'checkbox') bad = el.required && !el.checked;
    else if (el.type === 'radio') bad = !form.querySelector(`input[name="${el.name}"]:checked`);
    else if (el.required && !v) bad = true;
    else if (el.minLength > 0 && v && v.length < el.minLength) bad = true;
    setErr(el, bad, el.dataset.err || '');
    return !bad;
  }
  // iletişim: telefon ya da e-postadan en az biri; yazılan biçim geçerli olmalı
  const cBox = $('[data-prt-contact]', form);
  function checkContact(final) {
    const tel = form.elements.tel, em = form.elements.eposta;
    const tv = tel.value.trim(), ev2 = em.value.trim();
    let msg = '';
    if (tv && !phoneOk(tv)) msg = tel.dataset.err;
    else if (ev2 && !emailOk(ev2)) msg = em.dataset.err;
    else if (final && !tv && !ev2) msg = cBox.dataset.err;
    setErr(tel, !!msg, msg);
    return !msg;
  }
  form.addEventListener('change', (ev) => { if (ev.target.closest('[data-prt-contact]')) { if (cBox.classList.contains('is-err')) checkContact(true); } else if (ev.target.closest('.prt-field.is-err')) check(ev.target); });
  form.addEventListener('blur', (ev) => { const el = ev.target; if (el.closest('[data-prt-contact]')) { if (el.value) checkContact(false); } else if (el.matches('input,select,textarea') && el.value && el.type !== 'radio') check(el); }, true);

  function say(kind, html) { status.className = 'prt-status ' + kind; status.innerHTML = html; status.focus({ preventScroll: true }); status.scrollIntoView({ block: 'center', behavior: reduce ? 'auto' : 'smooth' }); }
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  form.addEventListener('submit', async (ev) => {
    ev.preventDefault();
    const els = $$('input[required],select[required],textarea[required]', form);
    const seen = new Set(); let ok = true, first = null;
    els.forEach((el) => { if (el.type === 'radio') { if (seen.has(el.name)) return; seen.add(el.name); } if (!check(el)) { ok = false; first = first || el; } });
    if (!checkContact(true)) { ok = false; first = first || form.elements.tel; }
    summary.hidden = ok;
    if (!ok) { first.focus(); track('pp_form_error'); return; }

    const fd = new FormData(form);
    const body = {};
    fd.forEach((v, k) => { body[k] = typeof v === 'string' ? v.trim() : v; });
    body.kvkk = !!form.elements.kvkk.checked;
    Object.assign(body, attr);
    body.sayfa = location.pathname;

    btn.disabled = true; const label = btn.innerHTML; btn.textContent = msgs.sending || '…';
    status.className = 'prt-status'; status.textContent = '';
    let res, j = {};
    try {
      res = await fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'same-origin', body: JSON.stringify(body) });
      j = await res.json().catch(() => ({}));
    } catch (_) {
      btn.disabled = false; btn.innerHTML = label;
      return say('err', esc(msgs.err_network || ''));
    }
    btn.disabled = false; btn.innerHTML = label;
    if (res.ok && j.ok === true && j.id) {
      form.classList.add('is-done');
      say('ok', esc(msgs.ok || ''));
      try { sessionStorage.removeItem('bp-pp-attr'); } catch (_) { /* yok */ }
      track('pp_form_submit', { alan: body.alan || '', gorusme: body.gorusme || '', utm_campaign: attr.utm_campaign || '' });
      d.dispatchEvent(new CustomEvent('bp:lead', { detail: { form: 'pro_partner' } }));
      return;
    }
    if (res.status === 422 && j.fields) {
      Object.keys(j.fields).forEach((k) => {
        if (k === 'iletisim' || k === 'tel' || k === 'eposta') { const el = form.elements[k === 'iletisim' ? 'tel' : k]; setErr(el, true, k === 'iletisim' ? cBox.dataset.err : el.dataset.err); return; }
        const el = form.elements[k]; const one = el && (el.length && !el.tagName ? el[0] : el); if (one) setErr(one, true, one.dataset.err || '');
      });
      summary.hidden = false;
      return;
    }
    const tel = msgs.tel ? `<a href="tel:${esc(msgs.tel)}">${esc(msgs.tel_d || msgs.tel)}</a>` : '';
    if (res.status === 503) return say('err', esc(msgs.err_unconfigured || '') + ' ' + tel);
    if (res.status === 429) return say('err', esc(msgs.err_rate || ''));
    say('err', esc(msgs.err_server || '') + ' ' + tel);
  });
})();
