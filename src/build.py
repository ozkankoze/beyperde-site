# -*- coding: utf-8 -*-
"""Bey Perde statik site üreticisi.

Kullanım:  python3 src/build.py         (public/ klasörünü üretir)
Görseller için önce:  python3 tools/images.py
"""
import html
import json
import os
import re
import shutil
import sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from content import data as D          # noqa: E402
from content import pages as P         # noqa: E402
from content import projects as PJ     # noqa: E402
from content import local as LOC       # noqa: E402
from content.catalog import build_catalog  # noqa: E402

PUB = os.path.join(ROOT, 'public')
IMG = json.load(open(os.path.join(ROOT, 'src', 'content', 'images.json')))
RAW = json.load(open(os.path.join(ROOT, 'src', 'content', 'products.raw.json')))
PRAW = json.load(open(os.path.join(ROOT, 'src', 'content', 'pages.raw.json')))
from content import subs as SUBS  # noqa: E402
# Rensolar: beyperde.com'da ayrı metni olmayan ürün; sayfa metni ve uygulama fotoğrafları burada (yalnızca ürün tipini tarif eder)
RAW.setdefault('perde/rensolar', {
    'tr': {'imgs': ['/urunler/rensolar/pirinc-renso.jpg', '/urunler/rensolar/mavi-fon-renso.jpg'], 'alts': {'/urunler/rensolar/pirinc-renso.jpg': 'Pirinç renso ile toplanmış mavi fon perde ve püsküllü kenar', '/urunler/rensolar/mavi-fon-renso.jpg': 'Pirinç rustik borunun altında pirinç rensoyla toplanmış mavi fon perde'}, 'h1': 'Rensolar', 'specs': [], 'faq': [],
           'lead': 'Fon perdeyi açıkken toplu ve düzgün tutan, duvara takılan dekoratif perde tutucu.',
           'h2': 'Perdeyi toplayan son dokunuş',
           'intro': 'Renso, perdenin yanına duvara takılan dekoratif perde tutucudur; kolbağı olarak da bilinir. Fon perdeyi açtığınızda kumaşı toplu ve düzgün tutar, pencerenin iki yanında perdeye son dokunuşu verir. Ahşap, metal ve mermer seçenekleri; yaprak gibi dekoratif formlar ve sade düğme modelleri vardır. Perdenizin kumaşına ve odanın tarzına uyanı birlikte seçer, perdeyle birlikte aynı ekiple takarız. Modelleri görmek için bize WhatsApp ya da telefonla ulaşın.',
           'sections': []},
    'en': {'imgs': ['/urunler/rensolar/pirinc-renso.jpg', '/urunler/rensolar/mavi-fon-renso.jpg'], 'alts': {'/urunler/rensolar/pirinc-renso.jpg': 'A blue drape gathered with a brass renso, with a tasselled edge', '/urunler/rensolar/mavi-fon-renso.jpg': 'A blue drape gathered with a brass renso under a brass pole'}, 'h1': 'Rensos', 'specs': [], 'faq': [],
           'lead': 'A decorative wall-mounted holdback that keeps an open drape neat and gathered.',
           'h2': 'The finishing touch that gathers the curtain',
           'intro': 'A renso is a decorative curtain holdback fixed to the wall beside the curtain. When you open a drape it keeps the fabric gathered and neat, framing the window on both sides. There are wood, metal and marble options, from decorative forms such as leaves to simple knobs. We choose the one that suits your fabric and your room with you, and fit it with the curtains. Message us on WhatsApp or call to see the models.',
           'sections': []},
    'ar': {'imgs': ['/urunler/rensolar/pirinc-renso.jpg', '/urunler/rensolar/mavi-fon-renso.jpg'], 'alts': {}, 'h1': 'رينسو', 'specs': [], 'faq': [],
           'lead': 'ماسك ستارة ديكوري يُثبت على الجدار ويبقي الستارة مجموعة ومرتبة وهي مفتوحة.',
           'h2': 'اللمسة الأخيرة التي تجمع الستارة',
           'intro': 'الرينسو ماسك ستارة ديكوري يُثبت على الجدار بجانب الستارة. عندما تفتح الستارة يبقي القماش مجموعاً ومرتباً ويؤطر النافذة من الجانبين. تتوفر خيارات من الخشب والمعدن والرخام، من أشكال ديكورية كأوراق الشجر إلى مقابض بسيطة. نختار معك ما يناسب قماشك وطابع غرفتك، ونركّبه مع الستائر. راسلنا عبر واتساب أو اتصل بنا لترى الموديلات.',
           'sections': []},
})
# Bey Perde'nin gönderdiği yeni uygulama fotoğrafları ve yeni ürünler (content/media.py)
from content import media as MD  # noqa: E402
for _slug, _items in MD.PROD_IMGS.items():
    for _l in RAW[f'{D.PRODUCTS[_slug][0]}/{_slug}']:
        _L = RAW[f'{D.PRODUCTS[_slug][0]}/{_slug}'][_l]
        for _j, (_k, _tr, _en) in enumerate(_items):
            _r = '/' + _k + '.jpg'
            if _r not in _L['imgs']:
                _L['imgs'].insert(1 + _j, _r)
            _L['alts'][_r] = _tr if _l == 'tr' else _en
for _slug, _p in MD.NEW_PRODUCTS.items():
    D.PRODUCTS[_slug] = ('perde', D.T(_p['name'][0], _p['name'][1], _p['name'][1]), D.T(_p['short'][0], _p['short'][1], _p['short'][1]))
    if _slug not in D.CATS['perde']['items']:
        D.CATS['perde']['items'].append(_slug)
    D.EXTRA[_slug] = {'rooms': _p['rooms'], 'materials': D.T(_p['materials'][0], _p['materials'][1], _p['materials'][1]),
                      'adv': D.T(_p['adv'][0], _p['adv'][1], _p['adv'][1])}
    D.RELATED[_slug] = _p['related']
    _imgs = ['/' + k + '.jpg' for k, _a, _b in _p['imgs']]
    RAW[f'perde/{_slug}'] = {_l: {'imgs': list(_imgs), 'alts': {'/' + k + '.jpg': (a if _l == 'tr' else b) for k, a, b in _p['imgs']},
                                  'h1': _p['name'][0 if _l == 'tr' else 1], 'specs': [], 'faq': [], 'sections': [],
                                  **_p['tr' if _l == 'tr' else 'en']} for _l in ('tr', 'en', 'ar')}
from content import partner as PTN  # noqa: E402
D.UI['nav_partner'] = {'tr': 'Pro Partner', 'en': 'Pro Partner', 'ar': 'Pro Partner'}
COMPARE = json.load(open(os.path.join(ROOT, 'src', 'content', 'compare.json')))
def _asset_version():
    # içerik özeti: dosyalar her değiştiğinde adres değişir, tarayıcı önbelleği eski sürümü kullanamaz
    import hashlib
    h = hashlib.sha1()
    for f in sorted(os.listdir(os.path.join(ROOT, 'src', 'assets'))):
        h.update(open(os.path.join(ROOT, 'src', 'assets', f), 'rb').read())
    return h.hexdigest()[:10]


VERSION = _asset_version()
SITE_CSS = open(os.path.join(ROOT, 'src', 'assets', 'site.css')).read().strip()
_iv = os.path.join(ROOT, 'src', 'static', 'intro', 'giris.mp4')
_ih = os.path.join(ROOT, 'src', 'static', 'intro', 'giris-2k.mp4')
_im = os.path.join(ROOT, 'src', 'static', 'intro', 'giris-m.mp4')
INTRO_HD = os.path.exists(_ih)
INTRO_M = os.path.exists(_im)  # telefona özel dikey video
_h = __import__('hashlib').sha1()
for _f in (_iv, _ih, _im):
    if os.path.exists(_f):
        _h.update(open(_f, 'rb').read())
INTRO_V = _h.hexdigest()[:10]

e = html.escape
LANGS = D.LANGS
ALL = set(LANGS)
TR_ONLY = {'tr'}
PAGES_OUT = []        # (path, langs) for sitemap


def tx(v, lang):
    """Çok dilli değer (dict) ya da düz metin."""
    if isinstance(v, dict):
        return v[lang]
    return v


def ui(key, lang, **kw):
    s = D.UI[key][lang]
    return s.format(**kw) if kw else s


def url(lang, path=''):
    return f'/{lang}' + (f'/{path}' if path else '')


def abs_url(lang, path=''):
    return D.SITE + url(lang, path)


def wa_link(text):
    return f'https://wa.me/{D.WA_NUMBER}?text={quote(text)}'


def ltr(s):
    return f'<bdi dir="ltr">{e(s)}</bdi>'


# ---------------------------------------------------------------- görseller
def img_key(rel):
    rel = rel.lstrip('/')
    rel = re.sub(r'\.(jpe?g|png|webp)$', '', rel)
    return rel


def has_img(rel):
    return (img_key(rel) + '.webp') in IMG


def picture(rel, alt, sizes='(max-width: 820px) 100vw, 50vw', cls='', eager=False, attrs=''):
    k = img_key(rel)
    m = IMG[k + '.webp']
    ws = m['widths']
    src = f'/img/{k}-{960 if 960 in ws else ws[-1]}.webp'
    avif = ', '.join(f'/img/{k}-{w}.avif {w}w' for w in ws)
    webp = ', '.join(f'/img/{k}-{w}.webp {w}w' for w in ws)
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
            f'<img{c} src="{src}" width="{m["w"]}" height="{m["h"]}" alt="{e(alt)}" {load} decoding="async"{attrs}></picture>')


def big_src(rel):
    k = img_key(rel)
    return f'/img/{k}-{IMG[k + ".webp"]["widths"][-1]}.webp'


def og_src(rel):
    """Paylaşım önizlemesi: 1200×630 JPG (WhatsApp, Facebook, LinkedIn webp'yi her zaman göstermiyor)."""
    k = img_key(rel)
    ws = IMG[k + '.webp']['widths']
    w = 1600 if 1600 in ws else ws[-1]
    src = os.path.join(PUB, 'img', f'{k}-{w}.webp')
    dst = os.path.join(PUB, 'img', 'og', k + '.jpg')
    if os.path.exists(src) and (not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src)):
        from PIL import Image, ImageOps
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        ImageOps.fit(Image.open(src).convert('RGB'), (1200, 630), Image.LANCZOS).save(dst, quality=82, optimize=True, progressive=True)
    if os.path.exists(dst):
        return f'{D.SITE}/img/og/{k}.jpg'
    return f'{D.SITE}/img/{k}-{w}.webp'


# ---------------------------------------------------------------- ortak parçalar
ICON = {
    'wa': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.2-.1-1-.4-2-1.2-.7-.6-1.2-1.4-1.3-1.7-.1-.2 0-.4.1-.5l.4-.4.3-.4v-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 2.2.9 2.6.7 3.1.7.5 0 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.2-.3-.3-.5-.4Z"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'check': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.6 3.5h2.6l1.5 4-2 1.3a12 12 0 0 0 6.5 6.5l1.3-2 4 1.5v2.6a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'close': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'filter': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16M7 12h10M10 17h4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M11.2 8.2c2.6-.6 4.6.8 4.6 3 0 2.3-1.4 3.9-3.2 3.9-.9 0-1.5-.5-1.7-1.1l-.9 3.6M10.4 14.3l1-4.2" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'insta': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor"/></svg>',
}


def arrow_link(href, label, cls='arrow-link', attrs=''):
    return f'<a class="{cls}" href="{href}"{attrs}><span>{label}</span>{ICON["arrow"]}</a>'


def btn_wa(lang, text, label=None, cls='btn btn-wa'):
    label = label or ui('whatsapp', lang)
    return f'<a class="{cls}" href="{e(wa_link(text))}" target="_blank" rel="noopener nofollow" data-wa>{ICON["wa"]}<span>{label}</span></a>'


APPT_TXT = {
    'b': {'tr': 'Randevu ile çalışıyoruz.', 'en': 'We work by appointment.', 'ar': 'نعمل بنظام المواعيد.'},
    's': {'tr': 'Ofis ziyareti ve evde ölçü için size ayrılan saatte, numuneler hazır sizi bekler.',
          'en': 'For an office visit or a home measurement, your samples are ready at the time set aside for you.',
          'ar': 'لزيارة المكتب أو القياس في المنزل، تكون العينات جاهزة في الموعد المخصص لك.'},
    'btn': {'tr': 'Randevu al', 'en': 'Book a visit', 'ar': 'احجز موعدًا'},
    'wa': {'tr': 'Merhaba, randevu almak istiyorum.', 'en': 'Hello, I would like to book an appointment.', 'ar': 'مرحبًا، أود حجز موعد.'},
}
APPT_ICON = ('<svg class="appt-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
             '<rect x="3.5" y="5" width="17" height="15" rx="1.5"/><path d="M3.5 9.5h17M8 3v4M16 3v4M8 13.5h2M14 13.5h2M8 16.5h2"/></svg>')


def header(lang, path, avail, nav=''):
    items = [('urunler', 'nav_products'), ('katalog', 'nav_catalog'), ('projeler', 'nav_projects'),
             ('hakkimizda', 'nav_about'), ('iletisim', 'nav_contact')]
    if lang in ('tr', 'en'):   # Pro Partner sayfası yalnızca TR/EN
        items.append((PTN.PATH, 'nav_partner'))
    pp = nav == PTN.PATH   # Pro Partner sayfasında bireysel teklif yerine iş ortaklığı görüşmesi öne çıkar
    links = ''.join(f'<li><a href="{url(lang, p)}"{" aria-current=\"page\"" if nav == p else ""}>{ui(k, lang)}</a></li>' for p, k in items)
    blog_li = (f'<li><a href="{url(lang, "blog")}"{" aria-current=\"page\"" if nav == "blog" else ""}>{ui("nav_blog", lang)}</a></li>'
               if globals().get('BLOG_POSTS') else '')
    # Masaüstü menüde "Ürünler" altında açılan kategori paneli; ürünün üstüne gelince alt modeller yanda açılır (content/subs.py)
    def flyout(rows):
        lis = ''.join(f'<li><a href="{h}">{e(n)}</a></li>' for n, h in rows)
        return f'<ul class="mm-sub">{lis}</ul>' if rows else ''
    def mitem(name, href, rows):
        cls = ' class="mm-has"' if rows else ''
        arrow = '<svg class="mm-ar" viewBox="0 0 12 12" aria-hidden="true"><path d="M4.5 3l3 3-3 3" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>' if rows else ''
        return f'<li{cls}><a href="{href}">{e(name)}{arrow}</a>{flyout(rows)}</li>'
    def mcol(cat):
        c = D.CATS[cat]
        if cat in SUBS.CAT_MODELS:
            lis = ''
            for sid, n, _d, link in SUBS.CAT_MODELS[cat]:
                if isinstance(link, str):
                    lis += mitem(tx(n, lang), url(lang, f'urunler/{cat}/{link}'), [])
                else:
                    rows = [(tx(D.PRODUCTS[s_][1], lang), url(lang, f'urunler/{cat}/{s_}')) for s_ in (link or [])]
                    lis += mitem(tx(n, lang), url(lang, f'urunler/{cat}/{sid}') if link is None else url(lang, f'urunler/{cat}') + f'#{sid}', rows)
        else:
            lis = ''
            for s_ in c['items']:
                if s_ == 'motorlu-perde':
                    rows = [(tx(SUBS.find(sid)[1][1], lang), url(lang, f'urunler/{cat}/{SUBS.find(sid)[1][3] or p_ + "/" + sid}')) for p_, sid in SUBS.MOTOR]
                else:
                    rows = [(tx(n, lang), url(lang, f'urunler/{cat}/{lk}') if lk else url(lang, f'urunler/{cat}/{s_}/{sid}')) for sid, n, _d, lk in SUBS.SUBS.get(s_, [])]
                lis += mitem(tx(D.PRODUCTS[s_][1], lang), url(lang, f'urunler/{cat}/{s_}'), rows)
        return f'<div class="mega-col"><a class="mega-h" href="{url(lang, f"urunler/{cat}")}">{tx(c["name"], lang)}</a><ul>{lis}</ul></div>'
    mega = f'<div class="mega" id="mega-urunler"><div class="mega-in">{mcol("perde")}<div class="mega-stack">{mcol("duvar-kagidi")}{mcol("hali")}</div><div class="mega-col mega-more"><a class="mega-h" href="{url(lang, "katalog")}">{ui("nav_catalog", lang)}</a><a class="mega-h" href="{url(lang, "perde-secici")}">{ui("nav_quiz", lang)}</a></div></div></div>'
    dlinks = ''.join(
        (f'<li class="has-mega"><a href="{url(lang, 'katalog')}"{" aria-current=\"page\"" if nav == p else ""} aria-haspopup="true">{ui(k, lang)}<svg class="caret" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.4"/></svg></a>{mega}</li>' if p == 'urunler'
         else f'<li><a href="{url(lang, p)}"{" aria-current=\"page\"" if nav == p else ""}>{ui(k, lang)}</a></li>') for p, k in items[:3]) + blog_li + ''.join(
        f'<li><a href="{url(lang, p)}"{" aria-current=\"page\"" if nav == p else ""}>{ui(k, lang)}</a></li>' for p, k in items[3:])
    mcats = ''.join(f'<li><a href="{url(lang, f"urunler/{c}")}">{tx(D.CATS[c]["name"], lang)}</a></li>' for c in ('perde', 'duvar-kagidi', 'hali'))
    mcats += f'<li><a href="{url(lang, "urunler/perde/motorlu-perde")}">{tx(D.PRODUCTS["motorlu-perde"][1], lang)}</a></li>'
    mcats += f'<li><a href="{url(lang, "perde-secici")}">{ui("nav_quiz", lang)}</a></li>'
    mlinks = ''.join(
        (f'<li><a href="{url(lang, 'katalog')}"{" aria-current=\"page\"" if nav == p else ""}>{ui(k, lang)}</a><ul class="mmenu-sub">{mcats}</ul></li>' if p == 'urunler'
         else f'<li><a href="{url(lang, p)}"{" aria-current=\"page\"" if nav == p else ""}>{ui(k, lang)}</a></li>') for p, k in items)
    langs = ''.join(
        f'<li><a href="{url(l, path)}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a></li>'
        for l in LANGS if l in avail)
    lang_block = f'<ul class="lang" aria-label="{ui("language", lang)}">{langs}</ul>' if len(avail) > 1 else ''
    mlangs = ''.join(f'<li><a href="{url(l, path)}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{D.UI["lang_name"][l]}</a></li>' for l in LANGS if l in avail)
    at = APPT_TXT
    if pp:
        F = PTN.FORM
        appt = (f'<div class="appt"><div class="appt-in">{APPT_ICON}<p class="appt-t"><b>{e(tx(F["bar_b"], lang))}</b> <span class="appt-sub">{e(tx(F["bar_s"], lang))}</span></p>'
                f'<a class="appt-btn" href="#tanisma" data-pp-cta="ust-bant">{e(tx(F["hdr_cta"], lang))}<span aria-hidden="true">→</span></a></div></div>')
    else:
        appt = None
    appt = appt or (f'<div class="appt"><div class="appt-in">{APPT_ICON}<p class="appt-t"><b>{e(at["b"][lang])}</b> <span class="appt-sub">{e(at["s"][lang])}</span></p>'
            f'<a class="appt-btn" href="{e(wa_link(at["wa"][lang]))}" target="_blank" rel="noopener nofollow" data-wa>{e(at["btn"][lang])}<span aria-hidden="true">→</span></a></div></div>')
    return f'''<header class="site-header" data-header>
  {appt}
  <div class="hdr">
    <a class="logo" href="{url(lang)}" aria-label="{ui('brand', lang)} — {ui('nav_home', lang)}">
      <img class="logo-l" src="/brand/logo-cream-96.webp" srcset="/brand/logo-cream-96.webp 1x, /brand/logo-cream-192.webp 2x" width="96" height="95" alt="">
      <img class="logo-d" src="/brand/logo-brown-96.webp" srcset="/brand/logo-brown-96.webp 1x, /brand/logo-brown-192.webp 2x" width="96" height="95" alt="">
    </a>
    <nav class="nav" aria-label="{ui('nav_main', lang)}"><ul>{dlinks}</ul></nav>
    <div class="hdr-end">
      {lang_block}
      <a class="hdr-tel" href="tel:{D.TEL}">{ltr(D.PHONE_DISPLAY)}</a>
      {f'<a class="btn btn-sm hdr-cta" href="#tanisma" data-pp-cta="baslik">{e(tx(PTN.FORM["hdr_cta"], lang))}</a>' if pp else f'<a class="btn btn-sm hdr-cta" href="{url(lang, "iletisim")}#teklif">{ui("get_quote", lang)}</a>'}
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mmenu" data-menu-open><span class="menu-lines" aria-hidden="true"></span><span class="sr">{ui('menu', lang)}</span></button>
    </div>
  </div>
</header>
<div class="mmenu" id="mmenu" role="dialog" aria-modal="true" aria-label="{ui('menu', lang)}" hidden>
  <div class="mmenu-top"><img src="/brand/logo-cream-96.webp" srcset="/brand/logo-cream-96.webp 1x, /brand/logo-cream-192.webp 2x" width="96" height="95" alt="" class="mmenu-logo" loading="lazy"><button class="icon-btn" type="button" data-menu-close>{ICON['close']}<span class="sr">{ui('close', lang)}</span></button></div>
  <nav aria-label="{ui('nav_main', lang)}"><ul class="mmenu-links"><li><a href="{url(lang)}">{ui('nav_home', lang)}</a></li>{mlinks}<li><a href="{url(lang, 'galeri')}">{ui('nav_gallery', lang)}</a></li>{blog_li}</ul></nav>
  <div class="mmenu-foot">
    {f'<ul class="mmenu-lang" aria-label="{ui("language", lang)}">{mlangs}</ul>' if len(avail) > 1 else ''}
    <div class="mmenu-actions"><a class="btn btn-light" href="tel:{D.TEL}">{ICON['phone']}<span>{ltr(D.PHONE_DISPLAY)}</span></a>{btn_wa(lang, ui('wa_general', lang), ui('whatsapp_short', lang), 'btn btn-wa')}</div>
  </div>
</div>'''


FT_CREDIT = {'tr': 'Web Tasarım: <a href="https://www.medya333.com" target="_blank" rel="noopener">Medya 333</a>', 'en': 'Web Design: <a href="https://www.medya333.com" target="_blank" rel="noopener">Medya 333</a>', 'ar': 'تصميم الموقع: <a href="https://www.medya333.com" target="_blank" rel="noopener">Medya 333</a>'}


def footer(lang, avail):
    prods = ''.join(f'<li><a href="{url(lang, f"urunler/{c}")}">{tx(D.CATS[c]["name"], lang)}</a></li>' for c in ('perde', 'duvar-kagidi', 'hali'))
    prods += f'<li><a href="{url(lang, "urunler/perde/motorlu-perde")}">{tx(D.PRODUCTS["motorlu-perde"][1], lang)}</a></li>'
    legal = ''.join(f'<li><a href="/tr/{p}"{"" if lang == "tr" else " hreflang=\"tr\""}>{ui(k, lang)}</a></li>' for p, k in [('kvkk', 'kvkk'), ('gizlilik-politikasi', 'privacy'), ('cerez-politikasi', 'cookies')])
    pages = [('hakkimizda', 'nav_about'), ('projeler', 'nav_projects'), ('katalog', 'nav_catalog')]
    if globals().get('BLOG_POSTS'):
        pages.append(('blog', 'nav_blog'))
    pages.append(('iletisim', 'nav_contact'))
    company = ''.join(f'<li><a href="{url(lang, p)}">{ui(k, lang)}</a></li>' for p, k in pages)
    if lang in ('tr', 'en'):   # Pro Partner sayfası yalnızca TR/EN
        company += f'<li><a href="{url(lang, "pro-partner")}">Pro Partner</a></li>'
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="ft-top">
      <div class="ft-brand">
        <img src="/brand/logo-cream-192.webp" width="192" height="190" alt="{ui('brand', lang)}" loading="lazy">
        <div class="ft-social"><a href="{D.INSTAGRAM}" target="_blank" rel="noopener nofollow" aria-label="Instagram @beyperdee">{ICON['insta']}<span>Instagram</span></a><a href="{D.PINTEREST}" target="_blank" rel="noopener nofollow" aria-label="Pinterest @beyperdee">{ICON['pin']}<span>Pinterest</span></a></div>
      </div>
      <div class="ft-cols">
        <nav aria-label="{ui('nav_products', lang)}"><h2>{ui('nav_products', lang)}</h2><ul>{prods}</ul></nav>
        <nav aria-label="{ui('footer_company', lang)}"><h2>{ui('footer_company', lang)}</h2><ul>{company}</ul></nav>
        <div><h2>{ui('footer_contact', lang)}</h2>
          <address class="ft-nap"><strong>{ui('brand', lang)}</strong><br><span lang="tr">{e(D.ADDRESS_LINE)}</span><br>
            <a href="tel:{D.TEL}">{ltr(D.PHONE)}</a><br><a href="mailto:{D.EMAIL}">{D.EMAIL}</a><br>{ui('hours', lang)}</address>
          <p class="ft-dir">{arrow_link(D.MAPS_DIR, ui('directions', lang), attrs=' target="_blank" rel="noopener nofollow"')}</p>
        </div>
      </div>
    </div>
    <div class="ft-bottom"><span>© 2026 {ui('brand', lang)}. {ui('rights', lang)}</span><ul class="ft-legal">{legal}</ul><span class="ft-credit">{FT_CREDIT[lang]}</span></div>
  </div>
</footer>'''


def breadcrumbs(lang, items):
    """items: [(label, path or None)] — Anasayfa otomatik eklenir."""
    full = [(ui('nav_home', lang), '')] + items
    lis = []
    for i, (label, p) in enumerate(full):
        if i == len(full) - 1:
            lis.append(f'<li aria-current="page">{e(label)}</li>')
        else:
            lis.append(f'<li><a href="{url(lang, p)}">{e(label)}</a></li>')
    schema = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': label, 'item': abs_url(lang, p if p is not None else '')}
        for i, (label, p) in enumerate(full)]}
    # son öğe için mevcut sayfa
    return f'<nav class="crumbs" aria-label="{ui("breadcrumb", lang)}"><ol>{"".join(lis)}</ol></nav>', schema


LOCALBIZ = {
    '@context': 'https://schema.org', '@type': 'HomeGoodsStore', '@id': D.SITE + '/#isletme',
    'name': 'Bey Perde', 'url': D.SITE + '/tr',
    'logo': {'@type': 'ImageObject', 'url': D.SITE + '/img/logo-brown.png', 'width': 420, 'height': 416},
    'image': D.SITE + '/img/og/ana-sayfa.jpg',
    'description': 'Perde, duvar kağıdı ve halı. Ölçüden üretime, montajdan bakıma; ev, villa ve proje işleri tek elden.',
    'telephone': D.PHONE, 'email': D.EMAIL, 'foundingDate': '2017', 'priceRange': '₺₺',
    'address': {'@type': 'PostalAddress', 'streetAddress': D.ADDRESS['street'], 'addressLocality': D.ADDRESS['city'],
                'addressRegion': D.ADDRESS['region'], 'postalCode': D.ADDRESS['postal'], 'addressCountry': D.ADDRESS['country']},
    'hasMap': D.MAPS,
    'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], 'opens': '09:00', 'closes': '18:00'}],
    'areaServed': [{'@type': 'Place', 'name': n} for n in ['Çekmeköy', 'Şile', 'Ağva', 'Riva', 'Beykoz']],
    'knowsLanguage': ['tr', 'en'],
    'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'customer service', 'telephone': D.PHONE, 'email': D.EMAIL,
                      'areaServed': 'TR', 'availableLanguage': ['Turkish', 'English']}],
    # sunulan hizmetler (fiyat bilgisi yok; yalnızca sitedeki gerçek ürün sayfaları)
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Perde, duvar kağıdı ve halı', 'itemListElement': [
        {'@type': 'OfferCatalog', 'name': D.CATS[ck]['name']['tr'], 'url': f'{D.SITE}/tr/urunler/{ck}',
         'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': D.PRODUCTS[s_][1]['tr'], 'url': f'{D.SITE}/tr/urunler/{ck}/{s_}'}}
                             for s_ in D.CATS[ck]['items']]} for ck in D.CATS]},
    'sameAs': [D.INSTAGRAM, D.PINTEREST],
}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('</', '<\\/') + '</script>'


OGL = {'tr': 'tr_TR', 'en': 'en_GB', 'ar': 'ar_AR'}


def verify_meta():
    """Search Console / Bing doğrulama etiketleri: yalnızca data.py'de gerçek kod girildiyse eklenir (kod uydurulmaz)."""
    out = ''
    if getattr(D, 'GSC_VERIFICATION', None):
        out += f'<meta name="google-site-verification" content="{e(D.GSC_VERIFICATION)}">'
    if getattr(D, 'BING_VERIFICATION', None):
        out += f'<meta name="msvalidate.01" content="{e(D.BING_VERIFICATION)}">'
    return out


def layout(lang, path, title, desc, body, avail=ALL, nav='', schemas=(), scripts=(), og_image=None,
           body_cls='', wa_text=None, head_extra='', noindex=False):
    dir_ = 'rtl' if lang == 'ar' else 'ltr'
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{abs_url(l, path)}">' for l in LANGS if l in avail)
    if 'tr' in avail:
        alts += f'<link rel="alternate" hreflang="x-default" href="{abs_url("tr", path)}">'
    og = og_image or og_src('ana-sayfa')
    locale = {'tr': 'tr_TR', 'en': 'en_GB', 'ar': 'ar_AR'}[lang]
    wa = wa_text or ui('wa_general', lang)
    font_pre = ('<link rel="preload" href="/fonts/ibm-plex-sans-arabic-arabic-400-normal.woff2" as="font" type="font/woff2" crossorigin>' if lang == 'ar'
                else '<link rel="preload" href="/fonts/newsreader-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>')
    def _src(s):
        if s == 'intro-data':
            v = int(os.path.getmtime(os.path.join(ROOT, 'src', 'static', 'intro', 'data.js'))) if os.path.exists(os.path.join(ROOT, 'src', 'static', 'intro', 'data.js')) else 0
            return f'/intro/data.js?v={v}'
        return f'/assets/{s}?v={VERSION}'
    js = ''.join(f'<script src="{_src(s)}" defer></script>' for s in ('site.js',) + tuple(scripts) if s != 'intro-data' or os.path.exists(os.path.join(ROOT, 'src', 'static', 'intro', 'data.js')))
    # LCP görseli için ön yükleme (ilk fetchpriority="high" görselin AVIF kaynağı)
    m = re.search(r'<picture><source type="image/avif" srcset="([^"]+)" sizes="([^"]+)">(?:(?!</picture>).)*fetchpriority="high"', body, re.S)
    if m and 'data-intro' not in body:
        head_extra += f'<link rel="preload" as="image" type="image/avif" imagesrcset="{m.group(1)}" imagesizes="{m.group(2)}" fetchpriority="high">'
    measure = bool(D.GA4_ID or D.ADS_ID)   # ölçüm kodu varsa çerez bildirimi izin ister
    cfg = json.dumps({'lang': lang, 'wa': D.WA_NUMBER, 'ga': D.GA4_ID or '', 'ads': D.ADS_ID or '', 'conv': D.ADS_CONV if D.ADS_ID else {}, 'consent': {'analytics': measure}}, ensure_ascii=False)
    lp = '' if lang == 'tr' else ' hreflang="tr"'
    if measure:
        cookie_box = f'<div class="cookie" data-cookie hidden role="region" aria-label="{ui("cookies", lang)}"><p>{ui("cookie_note_ads", lang)} <a href="/tr/cerez-politikasi"{lp}>{ui("cookie_more", lang)}</a></p><div class="row"><button class="btn btn-sm" type="button" data-consent="all">{ui("cookie_accept", lang)}</button><button class="btn btn-ghost btn-sm" type="button" data-consent="necessary">{ui("cookie_reject", lang)}</button></div></div>'
    else:
        cookie_box = f'<div class="cookie" data-cookie hidden role="region" aria-label="{ui("cookies", lang)}"><p>{ui("cookie_note", lang)} <a href="/tr/cerez-politikasi"{lp}>{ui("cookie_more", lang)}</a></p><button class="btn btn-sm" type="button" data-cookie-ok>{ui("cookie_ok", lang)}</button></div>'
    if not noindex:   # noindex sayfalar site haritasına girmez
        PAGES_OUT.append((path, sorted(avail, key=LANGS.index), lang))
    return f'''<!doctype html>
<html lang="{lang}" dir="{dir_}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">' + f'<link rel="canonical" href="{abs_url(lang, path)}">' + alts}
<meta name="theme-color" content="#2a2019">
<meta property="og:type" content="{'article' if path.startswith('blog/') else 'website'}"><meta property="og:site_name" content="Bey Perde"><meta property="og:locale" content="{locale}">{''.join(f'<meta property="og:locale:alternate" content="{OGL[l]}">' for l in LANGS if l in avail and l != lang) if not noindex else ''}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">{'' if noindex else f'<meta property="og:url" content="{abs_url(lang, path)}">'}
<meta property="og:image" content="{og}">{'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if og.endswith('.jpg') else ''}<meta property="og:image:alt" content="{e(title)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{og}"><meta name="twitter:image:alt" content="{e(title)}">{verify_meta()}
<link rel="icon" href="/favicon.ico" sizes="48x48" type="image/x-icon"><link rel="icon" href="/favicon.png" type="image/png" sizes="64x64"><link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180" type="image/png"><link rel="manifest" href="/site.webmanifest">
{font_pre}
<style>{SITE_CSS}</style>
<script>window.BP={cfg};document.documentElement.classList.add('js')</script>
{head_extra}
{''.join(ld(s) for s in (LOCALBIZ,) + tuple(schemas))}
</head>
<body class="{body_cls}">
<a class="skip" href="#icerik">{ui('skip', lang)}</a>
{header(lang, path, avail, nav)}
<main id="icerik">
{body}
</main>
{footer(lang, avail)}
<a class="wa-float" href="{e(wa_link(wa))}" target="_blank" rel="noopener nofollow" aria-label="{ui('wa_float', lang)}" data-wa-float>{ICON['wa']}<span class="wa-float-l">{ui('whatsapp_short', lang)}</span></a>
{cookie_box}
{js}
</body>
</html>'''


def write(lang, path, content):
    rel = (f'{lang}/index.html' if not path else f'{lang}/{path}.html') if lang else path
    out = os.path.join(PUB, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(content)


def sec_head(kicker, h, p='', hid='', level=2, extra=''):
    idattr = f' id="{hid}"' if hid else ''
    return f'''<div class="sec-head"><div><p class="kicker">{kicker}</p><h{level} class="h2"{idattr}>{h}</h{level}></div>{f'<div class="sec-head-p"><p class="lead">{p}</p>{extra}</div>' if p or extra else ''}</div>'''


def faq_block(items, lang):
    return '<div class="faq">' + ''.join(
        f'<details><summary><h3>{e(q)}</h3><span class="faq-i" aria-hidden="true"></span></summary><div class="faq-a"><p>{e(a)}</p></div></details>'
        for q, a in items) + '</div>'


def faq_schema(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def video_block(lang, src, poster, title=None):
    """Sessiz uygulama videosu (dikey)."""
    t = title or tx(MD.VIDEO_TXT, lang)
    return (f'<section class="band dark" aria-label="{e(t)}"><div class="wrap two pj-video"><div><p class="kicker">Video</p><h2 class="h2">{e(t)}</h2></div>'
            f'<div class="pj-video-box"><video src="{src}" poster="{og_src(poster)}" controls muted playsinline preload="none"></video></div></div></section>')


def product_imgs(slug):
    cat = D.PRODUCTS[slug][0]
    return [i for i in RAW[f'{cat}/{slug}']['tr']['imgs'] if has_img(i)]


def product_alt(slug, rel, lang):
    cat = D.PRODUCTS[slug][0]
    r = RAW[f'{cat}/{slug}'][lang]
    return r['alts'].get(rel) or tx(D.PRODUCTS[slug][1], lang)


def product_card(slug, lang, sizes='(max-width: 640px) 50vw, (max-width: 1100px) 33vw, 20vw', heading='h3'):
    cat, name, short = D.PRODUCTS[slug]
    imgs = product_imgs(slug)
    href = url(lang, f'urunler/{cat}/{slug}')
    if imgs:
        media = f'<div class="ph">{picture(imgs[0], "", sizes)}</div>'
    else:
        media = f'<div class="ph ph-swatch" aria-hidden="true"><span>{tx(name, lang)}</span></div>'
    return f'''<article class="pcard"><a href="{href}">{media}<{heading} class="pcard-t">{tx(name, lang)}</{heading}><p>{tx(short, lang)}</p><span class="pcard-more">{ui('details', lang)}{ICON['arrow']}</span></a></article>'''


def cta_band(lang, wa_text, img='ana-sayfa', title=None, text=None):
    return f'''<section class="cta-band" aria-labelledby="cta-h">
  {picture(img, '', '100vw', 'cta-bg')}
  <div class="wrap cta-in">
    <h2 class="h2" id="cta-h">{title or ui('cta_h', lang)}</h2>
    <p>{text or ui('cta_p', lang)}</p>
    <div class="row">{btn_wa(lang, wa_text)}<a class="btn btn-ghost-light" href="{url(lang, 'iletisim')}#teklif">{ui('get_quote', lang)}</a></div>
  </div>
</section>'''


# ---------------------------------------------------------------- formlar
def product_options(lang, selected=''):
    out = [f'<option value="">{tx(P.FORM["product_any"], lang)}</option>']
    for cat, c in D.CATS.items():
        opts = ''.join(f'<option value="{s}"{" selected" if s == selected else ""}>{tx(D.PRODUCTS[s][1], lang)}</option>' for s in c['items'])
        out.append(f'<optgroup label="{tx(c["name"], lang)}">{opts}</optgroup>')
    return ''.join(out)


def family_fields(lang, idp, selected, family):
    """Detaylı formun ürün/ölçü alanları. Varsayılan: pencere sayısı + ölçüler; ürün ailesinde ona özel alanlar."""
    F = P.FORM
    f = lambda k: tx(F[k], lang)  # noqa: E731
    prod = f'<div class="field"><label for="{idp}-d-urun">{f("product")}</label><select id="{idp}-d-urun" name="urun">{product_options(lang, selected)}</select></div>'
    if not family:
        return f'''    <div class="f2">
      {prod}
      <div class="field"><label for="{idp}-d-pen">{f('windows')}</label><input id="{idp}-d-pen" name="pencere" type="number" inputmode="numeric" min="1" max="200"></div>
    </div>
    <div class="field"><label for="{idp}-d-olcu">{f('sizes')}</label><input id="{idp}-d-olcu" name="olcu" maxlength="300" placeholder="{e(f('sizes_ph'))}"></div>'''
    out = []
    if family == 'perde':
        out.append(f'<div class="f2">{prod}<div class="field"><label for="{idp}-d-pen">{f("windows")}</label><input id="{idp}-d-pen" name="pencere" type="number" inputmode="numeric" min="1" max="200"></div></div>')
    else:
        out.append(prod)
    flds = []
    for name, label, ph, typ in P.PDP['form'][family]:
        lab = tx(label, lang)
        attrs = f' placeholder="{e(tx(ph, lang))}"' if ph else ''
        if typ == 'number':
            attrs += ' type="number" inputmode="decimal" min="0" max="100000" step="any" dir="ltr"'
        else:
            attrs += ' maxlength="120"'
        if name == 'olcu':
            attrs += f' maxlength="300" data-l="{e(lab)}"'
            flds.append(f'<div class="field"><label for="{idp}-d-{name}">{lab}</label><input id="{idp}-d-{name}" name="olcu"{attrs}></div>')
        else:
            kind = 'olcu' if name in ('x_en', 'x_boy', 'x_m2') else 'not'
            flds.append(f'<div class="field"><label for="{idp}-d-{name}">{lab}</label><input id="{idp}-d-{name}" name="{name}" data-extra="{kind}" data-l="{e(lab)}"{attrs}></div>')
    for i in range(0, len(flds), 2):
        out.append('<div class="f2">' + ''.join(flds[i:i + 2]) + '</div>')
    return '\n    '.join(out)


def quote_forms(lang, selected='', idp='q', family=None):
    """family (perde | duvar-kagidi | hali): ürün sayfasında ölçü alanları ürün ailesine göre değişir."""
    F = P.FORM
    f = lambda k: tx(F[k], lang)  # noqa: E731
    kvkk = f'<a href="/tr/kvkk" target="_blank"{"" if lang == "tr" else " hreflang=\"tr\""}>{f("consent_link")}</a>'
    consent = f('consent').format(link=kvkk)
    spaces = ''.join(f'<option>{tx(s, lang)}</option>' for s in F['spaces'])
    req = f'<span class="req" aria-hidden="true">*</span>'
    return f'''<div class="qf" data-quote>
  <div class="qf-tabs" role="tablist" aria-label="{f('k')}">
    <button type="button" role="tab" id="{idp}-tab-h" aria-controls="{idp}-hizli" aria-selected="true" data-tab>{f('tab_quick')}</button>
    <button type="button" role="tab" id="{idp}-tab-d" aria-controls="{idp}-detayli" aria-selected="false" tabindex="-1" data-tab>{f('tab_detail')}</button>
  </div>
  <div id="{idp}-hizli" role="tabpanel" aria-labelledby="{idp}-tab-h"><form class="qform" data-form="quick" novalidate>
    <div class="f2">
      <div class="field"><label for="{idp}-h-ad">{f('name')}{req}</label><input id="{idp}-h-ad" name="ad" autocomplete="name" required minlength="3" maxlength="80" data-err="{e(f('err_name'))}"><p class="ferr" id="{idp}-h-ad-e" hidden></p></div>
      <div class="field"><label for="{idp}-h-tel">{f('phone')}{req}</label><input id="{idp}-h-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20" dir="ltr" data-err="{e(f('err_phone'))}" data-phone><p class="ferr" id="{idp}-h-tel-e" hidden></p></div>
    </div>
    <div class="field"><label for="{idp}-h-urun">{f('product')}</label><select id="{idp}-h-urun" name="urun">{product_options(lang, selected)}</select></div>
    <p class="fnote">{f('quick_note')}</p>
    <div class="factions"><button class="btn btn-wa" type="submit">{ICON['wa']}<span>{f('send_quick')}</span></button></div>
    <p class="fstatus" role="status" aria-live="polite"></p>
  </form></div>
  <div id="{idp}-detayli" role="tabpanel" aria-labelledby="{idp}-tab-d" hidden><form class="qform" data-form="detail" action="/api/teklif" method="post" novalidate>
    <div class="hp" aria-hidden="true"><label for="{idp}-web">Web sitesi</label><input id="{idp}-web" name="website" tabindex="-1" autocomplete="off"></div>
    <input type="hidden" name="lang" value="{lang}"><input type="hidden" name="t" value="">
    <div class="f2">
      <div class="field"><label for="{idp}-d-ad">{f('name')}{req}</label><input id="{idp}-d-ad" name="ad" autocomplete="name" required minlength="3" maxlength="80" data-err="{e(f('err_name'))}"><p class="ferr" hidden></p></div>
      <div class="field"><label for="{idp}-d-tel">{f('phone')}{req}</label><input id="{idp}-d-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20" dir="ltr" data-err="{e(f('err_phone'))}" data-phone><p class="ferr" hidden></p></div>
    </div>
    <div class="f2">
      <div class="field"><label for="{idp}-d-mail">{f('email')} <span class="opt">({f('optional')})</span></label><input id="{idp}-d-mail" name="eposta" type="email" autocomplete="email" maxlength="120" dir="ltr" data-err="{e(f('err_email'))}"><p class="ferr" hidden></p></div>
      <div class="field"><label for="{idp}-d-mekan">{f('space')}</label><select id="{idp}-d-mekan" name="mekan">{spaces}</select></div>
    </div>
{family_fields(lang, idp, selected, family)}
    <div class="field"><label for="{idp}-d-foto">{tx(P.PDP['photo_l'][family], lang) if family else f('photos')}</label><input id="{idp}-d-foto" name="foto" type="file" accept="image/jpeg,image/png,image/webp,image/heic,image/heif" multiple data-max="4" data-err="{e(f('err_photos'))}" data-err-type="{e(f('err_photo_type'))}" aria-describedby="{idp}-d-foto-h"><p class="fhint" id="{idp}-d-foto-h">{f('photos_hint')}</p><ul class="thumbs-prev" aria-live="polite"></ul><p class="ferr" hidden></p></div>
    <div class="field"><label for="{idp}-d-not">{f('message')}</label><textarea id="{idp}-d-not" name="not" rows="4" maxlength="2000" placeholder="{e(f('message_ph'))}"></textarea></div>
    <div class="field check"><input id="{idp}-d-kvkk" name="kvkk" type="checkbox" required data-err="{e(f('err_consent'))}"><label for="{idp}-d-kvkk">{consent}</label><p class="ferr" hidden></p></div>
    <p class="fsummary" role="alert" hidden data-summary="{e(f('err_summary'))}"></p>
    <div class="factions"><button class="btn" type="submit" data-sending="{e(f('sending'))}">{f('send_detail')}</button></div>
    <div class="fstatus" role="status" aria-live="polite"></div>
  </form></div>
  <template data-msgs>{e(json.dumps({k: tx(F[k], lang) for k in ['ok_detail', 'err_unconfigured', 'err_server', 'err_network', 'to_whatsapp', 'wa_intro', 'name', 'phone', 'email', 'space', 'product', 'windows', 'sizes', 'message']}, ensure_ascii=False))}</template>
</div>'''


# ---------------------------------------------------------------- sayfalar
from pages_home import render_home          # noqa: E402
from pages_products import render_products  # noqa: E402
from pages_misc import render_misc          # noqa: E402
from pages_blog import render_blog, load_posts  # noqa: E402
from pages_partner import render_partner  # noqa: E402


def copy_static():
    for sub in ('assets', 'fonts', 'js', 'intro', 'brand'):
        d = os.path.join(PUB, sub)
        if os.path.exists(d):
            shutil.rmtree(d)
    shutil.copytree(os.path.join(ROOT, 'src', 'assets'), os.path.join(PUB, 'assets'))
    shutil.copytree(os.path.join(ROOT, 'src', 'static', 'fonts'), os.path.join(PUB, 'fonts'))
    shutil.copytree(os.path.join(ROOT, 'src', 'static', 'js'), os.path.join(PUB, 'js'))
    shutil.copytree(os.path.join(ROOT, 'src', 'static', 'brand'), os.path.join(PUB, 'brand'))
    if os.path.exists(os.path.join(PUB, 'intro')):
        shutil.rmtree(os.path.join(PUB, 'intro'))
    if os.path.exists(os.path.join(ROOT, 'src', 'static', 'intro')):
        shutil.copytree(os.path.join(ROOT, 'src', 'static', 'intro'), os.path.join(PUB, 'intro'))
    if os.path.exists(os.path.join(PUB, 'video')):
        shutil.rmtree(os.path.join(PUB, 'video'))
    if os.path.exists(os.path.join(ROOT, 'src', 'static', 'video')):   # proje videoları (sessiz)
        shutil.copytree(os.path.join(ROOT, 'src', 'static', 'video'), os.path.join(PUB, 'video'))
    if os.path.exists(os.path.join(PUB, 'pin')):
        shutil.rmtree(os.path.join(PUB, 'pin'))
    if os.path.exists(os.path.join(ROOT, 'src', 'static', 'pin')):   # Pinterest pin görselleri (noindex, yalnızca pin oluşturmak için)
        shutil.copytree(os.path.join(ROOT, 'src', 'static', 'pin'), os.path.join(PUB, 'pin'))
    if os.path.exists(os.path.join(PUB, 'admin')):
        shutil.rmtree(os.path.join(PUB, 'admin'))
    shutil.copytree(os.path.join(ROOT, 'src', 'admin'), os.path.join(PUB, 'admin'))   # yönetim paneli (noindex)
    for f in os.listdir(os.path.join(ROOT, 'src', 'static')):
        p = os.path.join(ROOT, 'src', 'static', f)
        if os.path.isfile(p):
            shutil.copy(p, PUB)


def page_images(lang, path, limit=30):
    """Üretilmiş sayfanın <main> içindeki içerik görselleri (site haritası görsel uzantısı için)."""
    rel = abs_url(lang, path)[len(D.SITE):].strip('/')
    for f in (os.path.join(PUB, rel + '.html'), os.path.join(PUB, rel, 'index.html')):
        if os.path.isfile(f):
            break
    else:
        return []
    html = open(f, encoding='utf-8').read()
    m = re.search(r'<main\b.*?</main>', html, re.S)
    out = []
    for src in re.findall(r'<img\b[^>]*?\ssrc="([^"]+)"', m.group(0) if m else ''):
        if src.startswith('data:') or src.endswith('.svg') or '/logo' in src or '/img/intro/' in src:
            continue
        u = src if src.startswith('http') else D.SITE + ('' if src.startswith('/') else '/') + src
        if u not in out:
            out.append(u)
    return out[:limit]


def sitemap():
    seen = {}
    for path, avail, lang in PAGES_OUT:
        seen[(path, lang)] = avail
    rows = []
    for (path, lang), avail in sorted(seen.items()):
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{abs_url(l, path)}"/>' for l in avail)
        if 'tr' in avail:
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("tr", path)}"/>'
        lm = ''
        post = next((bp for bp in (globals().get('BLOG_POSTS') or []) if bp['lang'] == lang and path == f"blog/{bp['slug']}"), None)
        if post:   # yalnızca gerçek yayın/güncelleme tarihi bilinen sayfalarda lastmod
            lm = f"<lastmod>{(post['updated'] or post['date']).isoformat()}</lastmod>"
        elif path == 'blog' and globals().get('BLOG_POSTS'):
            ds = [(bp['updated'] or bp['date']) for bp in BLOG_POSTS if bp['lang'] == lang]
            lm = f"<lastmod>{max(ds).isoformat()}</lastmod>" if ds else ''
        imgs = ''.join(f'<image:image><image:loc>{u}</image:loc></image:image>' for u in page_images(lang, path))
        rows.append(f'<url><loc>{abs_url(lang, path)}</loc>{lm}{alts}{imgs}</url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml" '
           'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(rows) + '\n</urlset>\n')
    open(os.path.join(PUB, 'sitemap.xml'), 'w').write(xml)
    open(os.path.join(PUB, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /admin/\nDisallow: /tr/admin\n\nSitemap: {D.SITE}/sitemap.xml\n')


_TAG = re.compile(r'<[^>]+>')
_SCRIPT = re.compile(r'(<script\b.*?</script>)', re.S)


def _clean(s):
    return html.unescape(re.sub(r'\s+', ' ', _TAG.sub(' ', s))).strip()


def postprocess():
    """Son geçiş (SEO denetim araçları için):
    - boş alt metinli görsellere, aynı görselin sitedeki açıklamasını (yoksa ürün/kategori adını) yazar;
    - title niteliği olmayan bağlantılara görünen metnini (yoksa aria-label / görsel alt metnini) title olarak ekler."""
    for lang in LANGS:
        files = []
        for dp, _, fs in os.walk(os.path.join(PUB, lang)):
            files += [os.path.join(dp, f) for f in fs if f.endswith('.html')]
        if lang == 'tr':   # kökteki 404 sayfası Türkçe
            files += [os.path.join(PUB, f) for f in os.listdir(PUB) if f.endswith('.html')]
        # 1) görsel anahtarı -> açıklama (sitede dolu alt ile geçtiği yerlerden)
        alts = {}
        for f in files:
            for m in re.finditer(r'<img\b[^>]*>', open(f).read()):
                t = m.group(0)
                a, s = re.search(r'\balt="([^"]*)"', t), re.search(r'\bsrc="/img/([^"]+?)-\d+\.(?:webp|avif)"', t)
                if a and s and a.group(1).strip():
                    alts.setdefault(s.group(1), a.group(1))
        names = {}
        for slug, (cat, name, _s) in D.PRODUCTS.items():
            names[f'urunler/{slug}'] = e(tx(name, lang))
        brand = e(tx(D.UI['brand'], lang))
        logo = {'tr': f'{brand} logosu', 'en': f'{brand} logo', 'ar': f'شعار {brand}'}[lang]

        def fill_alt(m):
            t = m.group(0)
            if not re.search(r'\balt=""', t):
                return t
            s = re.search(r'\bsrc="/(img|brand)/([^"]+?)(?:-\d+)?\.(?:webp|avif|png|jpg)"', t)
            if not s:
                return t
            key = s.group(2)
            if s.group(1) == 'brand':
                val = logo
            else:
                val = alts.get(key)
                if not val:
                    base = re.sub(r'-\d+$', '', key)           # urunler/tul-perde-3 -> urunler/tul-perde
                    parts = base.split('/')
                    val = names.get(base) or (names.get('/'.join(parts[:2])) if len(parts) > 1 else None) or brand
            return t.replace('alt=""', f'alt="{val}"', 1)

        def add_title(m):
            t, inner = m.group(1), m.group(2)
            if re.search(r'\btitle=', t):
                return m.group(0)
            label = _clean(inner)
            if not label:
                al = re.search(r'\baria-label="([^"]*)"', t) or re.search(r'\balt="([^"]+)"', inner)
                label = html.unescape(al.group(1)) if al else ''
            if not label:
                return m.group(0)
            return t[:-1] + f' title="{e(label[:120])}">' + inner + '</a>'

        for f in files:
            src = open(f).read()
            parts = _SCRIPT.split(src)
            for i in range(0, len(parts), 2):   # yalnızca script dışı kısımlar
                p = re.sub(r'<img\b[^>]*>', fill_alt, parts[i])
                parts[i] = re.sub(r'(<a\b[^>]*>)(.*?)</a>', add_title, p, flags=re.S)
            out = ''.join(parts)
            if out != src:
                open(f, 'w').write(out)


def main():
    # eski html'leri temizle (görseller kalır)
    for l in LANGS:
        p = os.path.join(PUB, l)
        if os.path.exists(p):
            shutil.rmtree(p)
    copy_static()
    catalog = build_catalog(IMG, RAW, PRAW)
    G = globals()
    G['BLOG_POSTS'] = load_posts()
    render_home(G, catalog)
    render_products(G, catalog)
    render_misc(G, catalog)
    render_blog(G)
    render_partner(G)
    postprocess()
    sitemap()
    print(f'{len(PAGES_OUT)} sayfa üretildi')


if __name__ == '__main__':
    main()
