// Pro Partner başvuru API'si için birim testleri:  node --test tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert');
const { createHandler, _t } = require('../api/partner.js');
const admin = require('../api/admin.js');

const STORE_ENV = { UPSTASH_REDIS_REST_URL: 'https://example.upstash.io', UPSTASH_REDIS_REST_TOKEN: 't' };

// Redis REST + Resend'i taklit eden bellek içi sahte fetch (yalnızca testlerde)
function fakeFetch(db = {}, mails = []) {
  return async (url, o) => {
    if (String(url).includes('resend')) { mails.push(JSON.parse(o.body)); return { ok: true, json: async () => ({}) }; }
    const [c, k, ...a] = JSON.parse(o.body);
    db[k] = db[k] || {};
    let result = null;
    if (c === 'HGETALL') result = Object.entries(db[k]).flat();
    if (c === 'HGET') result = db[k][a[0]] ?? null;
    if (c === 'HSET') { db[k][a[0]] = a[1]; result = 1; }
    if (c === 'HDEL') { delete db[k][a[0]]; result = 1; }
    return { ok: true, json: async () => ({ result }) };
  };
}
function call(h, body, { method = 'POST', headers = {} } = {}) {
  return new Promise((resolve) => {
    const req = { method, headers: { host: 'beyperde.com', origin: 'https://beyperde.com', 'x-forwarded-for': String(Math.random()), ...headers }, body };
    const res = { h: {}, code: 200, setHeader(k, v) { this.h[k] = v; }, status(c) { this.code = c; return this; }, json(o) { resolve({ code: this.code, body: o }); } };
    h(req, res);
  });
}
const ok = () => ({ firma: 'Atölye Mimarlık', ad: 'Deniz Kaya', alan: 'ic-mimarlik', eposta: 'Deniz@Atolye.com', tel: '0532 111 22 33', gorusme: 'online', kvkk: true, t: Date.now() - 10000,
  utm_source: 'email', utm_medium: 'outreach', utm_campaign: 'pro_partner', site: '@atolye', not: 'Villa projesi' });

test('yalnızca POST kabul edilir', async () => { assert.strictEqual((await call(createHandler({ env: STORE_ENV }), {}, { method: 'GET' })).code, 405); });
test('başka siteden gelen istek reddedilir', async () => {
  assert.strictEqual((await call(createHandler({ env: STORE_ENV }), ok(), { headers: { origin: 'https://evil.example' } })).code, 403);
});
test('eksik ve geçersiz alanlar 422 döner', async () => {
  const r = await call(createHandler({ env: STORE_ENV }), { firma: 'A', ad: 'B', alan: 'x', eposta: 'x@y', tel: '12', gorusme: 'z', kvkk: false, t: Date.now() - 10000 });
  assert.strictEqual(r.code, 422);
  assert.deepStrictEqual(Object.keys(r.body.fields).sort(), ['ad', 'alan', 'eposta', 'firma', 'gorusme', 'kvkk', 'tel']);
});
test('telefon ve e-posta ikisi de boşsa iletişim hatası', async () => {
  const r = await call(createHandler({ env: STORE_ENV }), { ...ok(), tel: '', eposta: '' });
  assert.strictEqual(r.code, 422); assert.deepStrictEqual(Object.keys(r.body.fields), ['iletisim']);
});
test('yalnızca 4 zorunlu bilgiyle (telefon) başvuru kaydedilir', async () => {
  const db = {};
  const r = await call(createHandler({ env: STORE_ENV, fetch: fakeFetch(db) }), { firma: 'Stüdyo', ad: 'Ece Ak', tel: '0532 000 00 00', gorusme: 'ofis', kvkk: true, t: Date.now() - 10000 });
  assert.strictEqual(r.code, 200); assert.ok(r.body.id);
  const saved = JSON.parse(db['bp:admin:partnerler'][r.body.id]);
  assert.strictEqual(saved.alan, ''); assert.strictEqual(saved.eposta, ''); assert.strictEqual(saved.kaynak, 'doğrudan');
});
test('yalnızca e-postayla başvuru kaydedilir', async () => {
  const r = await call(createHandler({ env: STORE_ENV, fetch: fakeFetch({}) }), { firma: 'Stüdyo', ad: 'Ece Ak', eposta: 'ece@studyo.com', gorusme: 'online', kvkk: true, t: Date.now() - 10000 });
  assert.strictEqual(r.code, 200); assert.ok(r.body.id);
});
test('veri deposu hatası 502 döner, başarı dönmez', async () => {
  const f = async () => ({ ok: false, status: 500, json: async () => ({ error: 'down' }) });
  const orig = console.error; console.error = () => {};
  const r = await call(createHandler({ env: STORE_ENV, fetch: f }), ok());
  console.error = orig;
  assert.strictEqual(r.code, 502); assert.strictEqual(r.body.ok, false);
});
test('veri deposu yoksa 503 döner, başarı dönmez', async () => {
  const r = await call(createHandler({ env: {} }), ok());
  assert.strictEqual(r.code, 503); assert.strictEqual(r.body.ok, false);
});
test('bal küpü doluysa kayıt yapılmaz ve id dönmez', async () => {
  const db = {};
  const r = await call(createHandler({ env: STORE_ENV, fetch: fakeFetch(db) }), { ...ok(), website: 'spam' });
  assert.strictEqual(r.code, 200); assert.strictEqual(r.body.id, undefined); assert.deepStrictEqual(db, {});
});
test('çok hızlı gönderim kaydedilmez', async () => {
  const db = {};
  const r = await call(createHandler({ env: STORE_ENV, fetch: fakeFetch(db) }), { ...ok(), t: Date.now() });
  assert.strictEqual(r.body.id, undefined); assert.deepStrictEqual(db, {});
});
test('geçerli başvuru kaydedilir; UTM ve kaynak işlenir; panel API listeler', async () => {
  const db = {}, mails = [];
  const r = await call(createHandler({ env: STORE_ENV, fetch: fakeFetch(db, mails) }), ok());
  assert.strictEqual(r.code, 200); assert.ok(r.body.id);
  const saved = JSON.parse(db['bp:admin:partnerler'][r.body.id]);
  assert.strictEqual(saved.firma, 'Atölye Mimarlık');
  assert.strictEqual(saved.eposta, 'deniz@atolye.com');
  assert.strictEqual(saved.durum, 'yeni');
  assert.deepStrictEqual(saved.utm, { utm_source: 'email', utm_medium: 'outreach', utm_campaign: 'pro_partner' });
  assert.strictEqual(saved.kaynak, 'email / outreach');
  assert.strictEqual(mails.length, 0, 'bildirim varsayılan olarak kapalı');
  assert.ok(admin._t.COLS.includes('partnerler'));
});
test('bildirim yalnızca PARTNER_BILDIRIM=acik iken gönderilir', async () => {
  const db = {}, mails = [];
  const env = { ...STORE_ENV, PARTNER_BILDIRIM: 'acik', RESEND_API_KEY: 'k', PARTNER_ALICI: 'partner@beyperde.com', TEKLIF_GONDEREN: 'Bey Perde <teklif@beyperde.com>' };
  const r = await call(createHandler({ env, fetch: fakeFetch(db, mails) }), ok());
  assert.strictEqual(r.code, 200); assert.strictEqual(mails.length, 1);
  assert.deepStrictEqual(mails[0].to, ['partner@beyperde.com']); assert.strictEqual(mails[0].reply_to, 'deniz@atolye.com');
});
test('bildirim hatası başvuruyu düşürmez', async () => {
  const db = {}, base = fakeFetch(db);
  const f = async (u, o) => (String(u).includes('resend') ? { ok: false, status: 500, json: async () => ({}) } : base(u, o));
  const env = { ...STORE_ENV, PARTNER_BILDIRIM: 'acik', RESEND_API_KEY: 'k', PARTNER_ALICI: 'p@beyperde.com', PARTNER_GONDEREN: 'x <x@beyperde.com>' };
  const orig = console.error; console.error = () => {};
  const r = await call(createHandler({ env, fetch: f }), ok());
  console.error = orig;
  assert.strictEqual(r.code, 200); assert.ok(r.body.id);
});
test('aynı IP\'den 10 dakikada en fazla 5 başvuru', async () => {
  const h = createHandler({ env: STORE_ENV, fetch: fakeFetch({}) });
  const codes = [];
  for (let i = 0; i < 6; i++) codes.push((await call(h, ok(), { headers: { 'x-forwarded-for': '9.9.9.9' } })).code);
  assert.deepStrictEqual(codes, [200, 200, 200, 200, 200, 429]);
});
test('e-posta içeriği HTML kaçışlı', () => {
  const html = _t.emailHtml({ firma: '<b>X</b>', ad: 'A', alan: 'diger', eposta: 'a@b.co', tel: '1', gorusme: 'ofis', not: '', kaynak: '', utm: {}, lang: 'tr' });
  assert.ok(html.includes('&lt;b&gt;X&lt;/b&gt;')); assert.ok(!html.includes('<b>X</b>'));
});
