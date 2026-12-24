// Vercel sunucusuz fonksiyonu: Beyperde Pro Partner tanışma randevusu başvurusu — /api/partner
//
// Başvuru, yönetim panelinin veri deposuna ('partnerler' koleksiyonu) kaydedilir; panelde "Pro Partner" ekranında görünür.
// Veri deposu yönetim paneliyle aynıdır (api/admin.js): DATABASE_URL (Neon) ya da Upstash Redis değişkenleri.
// Veri deposu yoksa 503 döner; site sahte başarı mesajı göstermez.
//
// E-posta bildirimi (isteğe bağlı, varsayılan KAPALI):
//   PARTNER_BILDIRIM   "acik" yazılırsa bildirim gönderilir (adres ve Resend doğrulanmadan açmayın)
//   PARTNER_ALICI      bildirim adresi, ör. partner@beyperde.com (birden fazlaysa virgülle)
//   PARTNER_GONDEREN   Resend'de doğrulanmış gönderen; yoksa TEKLIF_GONDEREN kullanılır
//   RESEND_API_KEY     teklif formuyla aynı anahtar
// Bildirim gönderilemese de başvuru kaydedilmiş olur; hata yalnızca sunucu günlüğüne yazılır.
'use strict';

const crypto = require('crypto');
const { makeStore, storeConfig } = require('./admin')._t;

const COL = 'partnerler';
const MAX_BODY = 24 * 1024;
const MIN_FILL_MS = 3000;
const hits = new Map();
const ALAN = ['ic-mimarlik', 'mimarlik', 'gelistirici', 'insaat', 'gayrimenkul', 'mobilya', 'akilli-ev', 'diger'];
const GORUSME = ['ofis', 'firma', 'online'];
const UTM = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];

const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const clip = (s, n) => String(s == null ? '' : s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '').trim().slice(0, n);

function validate(b) {
  const errors = {};
  const firma = clip(b.firma, 120), ad = clip(b.ad, 80), eposta = clip(b.eposta, 120).toLowerCase(), tel = clip(b.tel, 20);
  if (firma.length < 2) errors.firma = 'required';
  if (ad.length < 3) errors.ad = 'name';
  if (b.alan && !ALAN.includes(b.alan)) errors.alan = 'select';   // isteğe bağlı
  // iletişim: telefon ya da e-postadan en az biri; yazılan biçim geçerli olmalı
  const digits = tel.replace(/\D/g, '');
  if (!tel && !eposta) errors.iletisim = 'contact';
  if (tel && (digits.length < 10 || digits.length > 15)) errors.tel = 'phone';
  if (eposta && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(eposta)) errors.eposta = 'email';
  if (!GORUSME.includes(b.gorusme)) errors.gorusme = 'select';
  if (b.kvkk !== true) errors.kvkk = 'consent';
  const utm = {};
  for (const k of UTM) { const v = clip(b[k], 120); if (v) utm[k] = v; }
  const referrer = clip(b.referrer, 200);
  let refHost = '';
  try { refHost = referrer ? new URL(referrer).hostname.replace(/^www\./, '') : ''; } catch (_) { refHost = ''; }
  const clean = {
    firma, ad, alan: ALAN.includes(b.alan) ? b.alan : '', eposta, tel, site: clip(b.site, 200), gorusme: b.gorusme, not: clip(b.not, 1500),
    lang: ['tr', 'en'].includes(b.lang) ? b.lang : 'tr', sayfa: clip(b.sayfa, 200), landing: clip(b.landing, 300), referrer,
    utm, kaynak: utm.utm_source ? `${utm.utm_source}${utm.utm_medium ? ' / ' + utm.utm_medium : ''}` : refHost || 'doğrudan',
  };
  return { errors, clean };
}

const ALAN_TR = { 'ic-mimarlik': 'İç mimarlık ofisi', mimarlik: 'Mimarlık ofisi', gelistirici: 'Villa / rezidans proje geliştirici', insaat: 'İnşaat firması', gayrimenkul: 'Lüks gayrimenkul danışmanlığı', mobilya: 'Premium mobilya firması', 'akilli-ev': 'Akıllı ev sistemleri', diger: 'Diğer' };
const GORUSME_TR = { ofis: 'Ofisimizde yüz yüze', firma: 'Firmasında yüz yüze', online: 'Online' };

function emailHtml(c) {
  const rows = [['Firma', c.firma], ['Yetkili', c.ad], ['Faaliyet alanı', ALAN_TR[c.alan]], ['E-posta', c.eposta], ['Telefon', c.tel], ['Web / Instagram', c.site],
    ['Görüşme tercihi', GORUSME_TR[c.gorusme]], ['Not', c.not], ['Kaynak', c.kaynak], ['Kampanya', c.utm.utm_campaign], ['Dil', c.lang]]
    .filter(([, v]) => v).map(([k, v]) => `<tr><th align="left" style="padding:6px 14px 6px 0;vertical-align:top">${esc(k)}</th><td style="padding:6px 0">${esc(v).replace(/\n/g, '<br>')}</td></tr>`).join('');
  return `<div style="font-family:Arial,sans-serif;font-size:14px;color:#1C1916"><h2 style="font-weight:400">Yeni Pro Partner başvurusu</h2><table>${rows}</table><p style="color:#6b5f55">Başvuru yönetim panelinde "Pro Partner" ekranında. KVKK aydınlatma metni onaylandı.</p></div>`;
}

async function readBody(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') { if (req.body.length > MAX_BODY) throw Object.assign(new Error('too_large'), { status: 413 }); return JSON.parse(req.body || '{}'); }
  let size = 0; const chunks = [];
  for await (const ch of req) { size += ch.length; if (size > MAX_BODY) throw Object.assign(new Error('too_large'), { status: 413 }); chunks.push(ch); }
  return JSON.parse(Buffer.concat(chunks).toString('utf8') || '{}');
}

async function notify(env, doc, fetchImpl) {
  if (env.PARTNER_BILDIRIM !== 'acik') return 'kapali';
  const key = env.RESEND_API_KEY, to = env.PARTNER_ALICI, from = env.PARTNER_GONDEREN || env.TEKLIF_GONDEREN;
  if (!key || !to || !from) return 'eksik';
  const r = await (fetchImpl || fetch)('https://api.resend.com/emails', {
    method: 'POST', headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from, to: to.split(',').map((s) => s.trim()), subject: `Pro Partner başvurusu: ${doc.firma} (${doc.ad})`, html: emailHtml(doc), reply_to: doc.eposta || undefined }),
  });
  if (!r.ok) throw new Error('resend ' + r.status);
  return 'gonderildi';
}

function createHandler(opts = {}) {
  const env = opts.env || process.env;
  const now = opts.now || (() => Date.now());
  return async function handler(req, res) {
    res.setHeader('Cache-Control', 'no-store');
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('X-Robots-Tag', 'noindex');
    const send = (code, obj) => res.status(code).json(obj);
    if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return send(405, { ok: false, error: 'method' }); }

    const origin = req.headers.origin || '';
    const host = req.headers['x-forwarded-host'] || req.headers.host || '';
    if (origin && host && !origin.endsWith('//' + host)) return send(403, { ok: false, error: 'origin' });

    const t = now();
    const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'x';
    const h = (hits.get(ip) || []).filter((x) => t - x < 10 * 60 * 1000);
    if (h.length >= 5) return send(429, { ok: false, error: 'rate' });
    hits.set(ip, h.concat(t));

    let body;
    try { body = await readBody(req); } catch (e) { return send(e.status || 400, { ok: false, error: e.status === 413 ? 'too_large' : 'bad_json' }); }
    if (!body || typeof body !== 'object') return send(400, { ok: false, error: 'bad_json' });

    // bal küpü / çok hızlı gönderim: kayıt yapılmaz, bota başarı gibi görünen yanıt (id yok, arayüz başarı göstermez)
    if (body.website || (body.t && t - Number(body.t) < MIN_FILL_MS)) return send(200, { ok: true });

    const { errors, clean } = validate(body);
    if (Object.keys(errors).length) return send(422, { ok: false, error: 'validation', fields: errors });

    const cfg = storeConfig(env);
    if (!cfg) return send(503, { ok: false, error: 'not_configured' });
    const store = opts.store || makeStore(cfg, opts.fetch);
    const stamp = new Date(t).toISOString();
    const doc = { id: 'pp' + t.toString(36) + crypto.randomBytes(3).toString('hex'), tarih: stamp, ...clean, durum: 'yeni', gorusmeTarihi: '', notlar: '', guncelleme: stamp };
    try { await store.save(COL, doc); } catch (e) { console.error('partner store', e && e.message); return send(502, { ok: false, error: 'store' }); }

    try { const st = await notify(env, doc, opts.fetch); if (st === 'eksik') console.warn('partner bildirim: değişkenler eksik'); } catch (e) { console.error('partner bildirim', e && e.message); }
    return send(200, { ok: true, id: doc.id });
  };
}

module.exports = createHandler();
module.exports.createHandler = createHandler;
module.exports._t = { validate, emailHtml, notify, COL, ALAN, GORUSME };
