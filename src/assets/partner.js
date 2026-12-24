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

  /* ---------- kaydırınca beliren içerik ---------- */
  const rev = $$('[data-pp-reveal]');
  if (reduce || !('IntersectionObserver' in w)) rev.forEach((el) => el.classList.add('is-in'));
  else {
    const io = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rev.forEach((el, i) => { if (el.closest('.pp-hero')) el.style.transitionDelay = (i * 0.12) + 's'; io.observe(el); });
  }

  /* ---------- hafif parallax (yalnızca transform; azaltılmış hareket tercihinde kapalı) ---------- */
  const par = $$('[data-pp-parallax]');
  if (!reduce && par.length && w.matchMedia('(min-width: 900px)').matches) {
    let ticking = false;
    const run = () => {
      ticking = false;
      const vh = w.innerHeight;
      par.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        const k = parseFloat(el.dataset.ppParallax) || 0.12;
        const off = ((r.top + r.height / 2) - vh / 2) * -k;
        const img = el.matches('.pp-hero-media') ? el : el.querySelector('img');
        if (img) img.style.transform = `translate3d(0,${off.toFixed(1)}px,0)` + (img === el ? '' : ' scale(1.12)');
      });
    };
    w.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  }

  /* ---------- koleksiyon şeridi ---------- */
  const rail = $('[data-pp-rail-track]');
  $$('[data-pp-rail]').forEach((b) => b.addEventListener('click', () => {
    if (!rail) return;
    const step = (rail.querySelector('.pp-col') || rail).getBoundingClientRect().width + 24;
    const dir = (d.documentElement.dir === 'rtl' ? -1 : 1) * Number(b.dataset.ppRail);
    rail.scrollBy({ left: dir * step, behavior: reduce ? 'auto' : 'smooth' });
  }));

  /* ---------- CTA tıklamaları ve sektöre göre ön seçim ---------- */
  $$('[data-pp-cta]').forEach((a) => a.addEventListener('click', () => {
    track('pp_cta_click', { cta: a.dataset.ppCta });
    const sel = $('#pp-alan');
    const map = { 'ic-mimarlik': 'ic-mimarlik', villa: 'gelistirici', gayrimenkul: 'gayrimenkul', mobilya: 'mobilya', 'akilli-ev': 'akilli-ev' };
    if (sel && a.dataset.ppAlan && !sel.value && map[a.dataset.ppAlan]) sel.value = map[a.dataset.ppAlan];
  }));

  /* ---------- form ---------- */
  const form = $('[data-pp-form]');
  if (!form) return;
  let msgs = {};
  try { msgs = JSON.parse($('template[data-pp-msgs]', form).content.textContent); } catch (_) { msgs = {}; }
  const status = $('.pp-status', form), summary = $('.pp-summary', form), btn = $('button[type=submit]', form);
  const tField = form.querySelector('input[name=t]');
  if (tField) tField.value = String(Date.now());
  let started = false;
  form.addEventListener('focusin', () => { if (!started) { started = true; track('pp_form_start'); } });

  const emailOk = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
  const phoneOk = (v) => { const n = v.replace(/\D/g, ''); return n.length >= 10 && n.length <= 15; };
  function setErr(field, on, msg) {
    const box = field.closest('.pp-field'); if (!box) return;
    const p = $('.pp-ferr', box);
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
    else if (el.name === 'eposta' && v) bad = !emailOk(v);
    else if (el.name === 'tel' && v) bad = !phoneOk(v);
    else if (el.minLength > 0 && v && v.length < el.minLength) bad = true;
    setErr(el, bad, el.dataset.err || '');
    return !bad;
  }
  form.addEventListener('change', (ev) => { if (ev.target.closest('.pp-field.is-err')) check(ev.target); });
  form.addEventListener('blur', (ev) => { const el = ev.target; if (el.matches('input,select,textarea') && el.value && el.type !== 'radio') check(el); }, true);

  function say(kind, html) { status.className = 'pp-status ' + kind; status.innerHTML = html; status.focus({ preventScroll: true }); status.scrollIntoView({ block: 'center', behavior: reduce ? 'auto' : 'smooth' }); }
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  form.addEventListener('submit', async (ev) => {
    ev.preventDefault();
    const els = $$('input[required],select[required],textarea[required]', form);
    const seen = new Set(); let ok = true, first = null;
    els.forEach((el) => { if (el.type === 'radio') { if (seen.has(el.name)) return; seen.add(el.name); } if (!check(el)) { ok = false; first = first || el; } });
    ['eposta', 'tel'].forEach((n) => { const el = form.elements[n]; if (el && el.value && !check(el)) { ok = false; first = first || el; } });
    summary.hidden = ok;
    if (!ok) { first.focus(); track('pp_form_error'); return; }

    const fd = new FormData(form);
    const body = {};
    fd.forEach((v, k) => { body[k] = typeof v === 'string' ? v.trim() : v; });
    body.kvkk = !!form.elements.kvkk.checked;
    Object.assign(body, attr);
    body.sayfa = location.pathname;

    btn.disabled = true; const label = btn.textContent; btn.textContent = msgs.sending || '…';
    status.className = 'pp-status'; status.textContent = '';
    let res, j = {};
    try {
      res = await fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'same-origin', body: JSON.stringify(body) });
      j = await res.json().catch(() => ({}));
    } catch (_) {
      btn.disabled = false; btn.textContent = label;
      return say('err', esc(msgs.err_network || ''));
    }
    btn.disabled = false; btn.textContent = label;
    if (res.ok && j.ok === true && j.id) {
      form.classList.add('is-done');
      say('ok', esc(msgs.ok || ''));
      try { sessionStorage.removeItem('bp-pp-attr'); } catch (_) { /* yok */ }
      track('pp_form_submit', { alan: body.alan || '', gorusme: body.gorusme || '', utm_campaign: attr.utm_campaign || '' });
      d.dispatchEvent(new CustomEvent('bp:lead', { detail: { form: 'pro_partner' } }));
      return;
    }
    if (res.status === 422 && j.fields) {
      Object.keys(j.fields).forEach((k) => { const el = form.elements[k]; const one = el && (el.length && !el.tagName ? el[0] : el); if (one) setErr(one, true, one.dataset.err || ''); });
      summary.hidden = false;
      return;
    }
    const tel = msgs.tel ? `<a href="tel:${esc(msgs.tel)}">${esc(msgs.tel_d || msgs.tel)}</a>` : '';
    if (res.status === 503) return say('err', esc(msgs.err_unconfigured || '') + ' ' + tel);
    if (res.status === 429) return say('err', esc(msgs.err_rate || ''));
    say('err', esc(msgs.err_server || '') + ' ' + tel);
  });
})();
