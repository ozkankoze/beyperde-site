# -*- coding: utf-8 -*-
"""Beyperde Pro Partner: mimarlar, iç mimarlar ve premium konut projeleri için B2B iş ortaklığı sayfası.

Yalnızca TR ve EN üretilir (Arapça sürüm yok). Form /api/partner'a gönderilir; başvuru yönetim paneline kaydedilir.
"""
import json
import os

from content import partner as PT


def render_partner(G):
    D, PJ, e, tx, ui, url = G['D'], G['PJ'], G['e'], G['tx'], G['ui'], G['url']
    picture, ICON = G['picture'], G['ICON']
    avail = {'tr', 'en'}
    css = open(os.path.join(G['ROOT'], 'src', 'assets', 'partner.css')).read().strip()
    projects = {p['slug']: p for p in PJ.PROJECTS}

    def hero_pic(desk, mob, alt):
        # sanat yönetimi: geniş ekranda yatay, telefonda dikey kadraj
        def ss(k, ext):
            m = G['IMG'][k + '.webp']
            return ', '.join(f'/img/{k}-{w}.{ext} {w}w' for w in m['widths'])
        mm = G['IMG'][mob + '.webp']
        return (f'<picture><source media="(min-width: 821px)" type="image/avif" srcset="{ss(desk, "avif")}" sizes="100vw">'
                f'<source media="(min-width: 821px)" type="image/webp" srcset="{ss(desk, "webp")}" sizes="100vw">'
                f'<source type="image/avif" srcset="{ss(mob, "avif")}" sizes="100vw"><source type="image/webp" srcset="{ss(mob, "webp")}" sizes="100vw">'
                f'<img class="pp-hero-img" src="/img/{mob}-960.webp" width="{mm["w"]}" height="{mm["h"]}" alt="{e(alt)}" fetchpriority="high" loading="eager" decoding="async"></picture>')

    def pname(slug, lang):
        return tx(D.PRODUCTS[slug][1], lang) if slug in D.PRODUCTS else ''

    for lang in ('tr', 'en'):
        t = lambda v: tx(v, lang)  # noqa: E731
        path = PT.PATH
        crumbs, cs = G['breadcrumbs'](lang, [(t(PT.META['crumb']), path)])
        H, M, A, S, PF, C, PR, PV, F = PT.HERO, PT.MANIFEST, PT.ADV, PT.SECTORS, PT.PORTFOLIO, PT.COLLECTIONS, PT.PROCESS, PT.PRIVATE, PT.FORM
        arrow = ICON['arrow']

        # ---------------- hero
        hero = f'''<section class="pp-hero" aria-labelledby="pp-h1">
  <div class="pp-hero-media" data-pp-parallax>{hero_pic(H['img'], H['img_m'], t(H['alt']))}</div>
  <div class="pp-hero-shade" aria-hidden="true"></div>
  <div class="wrap pp-hero-in">
    {crumbs}
    <p class="pp-k pp-k-light" data-pp-reveal>{H['k']}</p>
    <h1 class="pp-display" id="pp-h1" data-pp-reveal>{t(H['h1'])}</h1>
    <p class="pp-hero-p" data-pp-reveal>{e(t(H['p']))}</p>
    <div class="pp-actions" data-pp-reveal>
      <a class="pp-btn pp-btn-light" href="#tanisma" data-pp-cta="hero">{e(t(H['cta1']))}</a>
      <a class="pp-link pp-link-light" href="#avantajlar">{e(t(H['cta2']))}{arrow}</a>
    </div>
  </div>
  <a class="pp-scroll" href="#manifesto" aria-label="{e(t(H['scroll']))}"><span aria-hidden="true"></span></a>
</section>'''

        # ---------------- manifesto
        manifest = f'''<section class="pp-sec pp-manifest" id="manifesto" aria-labelledby="pp-man-h">
  <div class="wrap pp-man-grid">
    <figure class="pp-man-big" data-pp-reveal><div class="pp-ph pp-ph-tall" data-pp-parallax="0.06">{picture(M['img1'], t(M['alt1']), '(max-width: 900px) 100vw, 46vw')}</div></figure>
    <div class="pp-man-text">
      <p class="pp-k" data-pp-reveal>{e(t(M['k']))}</p>
      <h2 class="pp-h2" id="pp-man-h" data-pp-reveal>{e(t(M['h']))}</h2>
      <div class="pp-rule" aria-hidden="true"></div>
      {''.join(f'<p class="pp-lead" data-pp-reveal>{e(t(p))}</p>' for p in M['p'])}
      <figure class="pp-man-small" data-pp-reveal><div class="pp-ph">{picture(M['img2'], t(M['alt2']), '(max-width: 900px) 60vw, 22vw')}</div><figcaption>{e(t(M['cap']))}</figcaption></figure>
    </div>
  </div>
</section>'''

        # ---------------- avantajlar
        advs = ''.join(f'''<li data-pp-reveal><span class="pp-num">{i + 1:02d}</span><div><h3>{e(t(h))}</h3><p>{e(t(p))}</p></div></li>''' for i, (h, p) in enumerate(A['items']))
        adv = f'''<section class="pp-sec pp-adv" id="avantajlar" aria-labelledby="pp-adv-h">
  <div class="wrap pp-adv-grid">
    <div class="pp-adv-aside">
      <p class="pp-k" data-pp-reveal>{e(t(A['k']))}</p>
      <h2 class="pp-h2" id="pp-adv-h" data-pp-reveal>{e(t(A['h']))}</h2>
      <div class="pp-ph pp-adv-img" data-pp-reveal>{picture(A['img'], t(A['alt']), '(max-width: 900px) 100vw, 34vw')}</div>
    </div>
    <ol class="pp-adv-list">{advs}</ol>
  </div>
</section>'''

        # ---------------- sektörler
        rows = ''
        for i, (sid, h, p, img, alt) in enumerate(S['items']):
            rows += f'''<article class="pp-sector{' pp-rev' if i % 2 else ''}" id="alan-{sid}" aria-labelledby="pp-s-{sid}">
    <div class="pp-ph pp-sector-img" data-pp-reveal>{picture(img, t(alt), '(max-width: 900px) 100vw, 55vw')}</div>
    <div class="pp-sector-text" data-pp-reveal>
      <span class="pp-num">{i + 1:02d}</span>
      <h3 class="pp-h3" id="pp-s-{sid}">{e(t(h))}</h3>
      <p>{e(t(p))}</p>
      <a class="pp-link" href="#tanisma" data-pp-cta="sektor-{sid}" data-pp-alan="{sid}">{e(t(S['cta']))}{arrow}</a>
    </div>
  </article>'''
        sectors = f'''<section class="pp-sec pp-sectors pp-dark" id="alanlar" aria-labelledby="pp-sec-h">
  <div class="wrap">
    <div class="pp-head"><p class="pp-k pp-k-light" data-pp-reveal>{e(t(S['k']))}</p><h2 class="pp-h2" id="pp-sec-h" data-pp-reveal>{e(t(S['h']))}</h2></div>
    {rows}
  </div>
</section>'''

        # ---------------- portföy (content/projects.py'deki gerçek projeler)
        cards = ''
        for slug in PF['slugs']:
            pj = projects.get(slug)
            if not pj:
                continue
            name = t(pj['h1'])
            typ = t(PF['type_villa']) if ('villa' in slug or 'konak' in slug) else t(PF['type_home'])
            sols = ', '.join(n for n in (pname(s, lang) for s in pj['products']) if n)
            href = url(lang, 'projeler/' + slug)
            cards += f'''<article class="pp-pj" data-pp-reveal>
    <a class="pp-ph pp-pj-img" href="{href}" tabindex="-1" aria-hidden="true">{picture(pj['hero'], '', '(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 33vw')}</a>
    <h3 class="pp-pj-t"><a href="{href}">{e(name)}</a></h3>
    <dl class="pp-pj-meta"><div><dt>{e(t(PF['l_loc']))}</dt><dd>{e(t(pj['location']))}</dd></div><div><dt>{e(t(PF['l_type']))}</dt><dd>{e(typ)}</dd></div><div><dt>{e(t(PF['l_sol']))}</dt><dd>{e(sols)}</dd></div></dl>
    <a class="pp-link pp-link-sm" href="{href}">{e(t(PF['more']))}{arrow}</a>
  </article>'''
        portfolio = f'''<section class="pp-sec pp-portfolio" id="portfoy" aria-labelledby="pp-pf-h">
  <div class="wrap">
    <div class="pp-head pp-head-split"><div><p class="pp-k" data-pp-reveal>{e(t(PF['k']))}</p><h2 class="pp-h2" id="pp-pf-h" data-pp-reveal>{e(t(PF['h']))}</h2></div><p class="pp-lead" data-pp-reveal>{e(t(PF['p']))}</p></div>
    <div class="pp-pj-grid">{cards}</div>
    <p class="pp-center"><a class="pp-link" href="{url(lang, 'projeler')}">{e(t(PF['all']))}{arrow}</a></p>
  </div>
</section>'''

        # ---------------- koleksiyonlar
        cols = ''
        for h, sub, link, img in C['items']:
            rel = img if '/' in img else (G['product_imgs'](img) or [''])[0]
            if not rel or not G['has_img'](rel):
                continue
            cols += f'''<li class="pp-col"><a href="{url(lang, link)}"><div class="pp-ph pp-col-img">{picture(rel, '', '(max-width: 640px) 72vw, 26vw')}</div><h3>{e(t(h))}</h3><p>{e(t(sub))}</p></a></li>'''
        collections = f'''<section class="pp-sec pp-collections pp-cream" id="koleksiyonlar" aria-labelledby="pp-col-h">
  <div class="wrap pp-head pp-head-split"><div><p class="pp-k" data-pp-reveal>{e(t(C['k']))}</p><h2 class="pp-h2" id="pp-col-h" data-pp-reveal>{e(t(C['h']))}</h2></div>
    <div class="pp-rail-ctl"><span class="pp-hint">{e(t(C['hint']))}</span><button type="button" class="pp-rail-btn" data-pp-rail="-1" aria-label="←"><span aria-hidden="true">←</span></button><button type="button" class="pp-rail-btn" data-pp-rail="1" aria-label="→"><span aria-hidden="true">→</span></button></div></div>
  <ul class="pp-rail" data-pp-rail-track tabindex="0" aria-label="{e(t(C['k']))}">{cols}</ul>
</section>'''

        # ---------------- süreç
        steps = ''.join(f'''<li data-pp-reveal><span class="pp-step-n">{i + 1:02d}</span><span class="pp-step-line" aria-hidden="true"></span><h3>{e(t(h))}</h3><p>{e(t(p))}</p></li>''' for i, (h, p) in enumerate(PR['steps']))
        process = f'''<section class="pp-sec pp-process" id="surec" aria-labelledby="pp-pr-h">
  <div class="wrap">
    <div class="pp-head"><p class="pp-k" data-pp-reveal>{e(t(PR['k']))}</p><h2 class="pp-h2" id="pp-pr-h" data-pp-reveal>{e(t(PR['h']))}</h2></div>
    <ol class="pp-steps">{steps}</ol>
  </div>
</section>'''

        # ---------------- private design (ayrı sayfası olmadığı için bağlantı forma gider)
        private = f'''<section class="pp-sec pp-private pp-dark" id="private-design" aria-labelledby="pp-pv-h">
  <div class="wrap pp-pv-grid">
    <div class="pp-ph pp-pv-img" data-pp-reveal data-pp-parallax="0.05">{picture(PV['img'], t(PV['alt']), '(max-width: 900px) 100vw, 42vw')}</div>
    <div class="pp-pv-text">
      <p class="pp-k pp-k-light" data-pp-reveal>{PV['k']}</p>
      <h2 class="pp-h2" id="pp-pv-h" data-pp-reveal>{e(t(PV['h']))}</h2>
      <p class="pp-lead" data-pp-reveal>{e(t(PV['p']))}</p>
      <ul class="pp-pv-list">{''.join(f'<li data-pp-reveal>{e(t(x))}</li>' for x in PV['items'])}</ul>
      <a class="pp-link pp-link-light" href="#tanisma" data-pp-cta="private-design" data-pp-alan="gayrimenkul">{e(t(PV['cta']))}{arrow}</a>
    </div>
  </div>
</section>'''

        # ---------------- form
        req = '<span class="pp-req" aria-hidden="true">*</span>'
        opt = f' <span class="pp-opt">({e(t(F["opt"]))})</span>'
        kv = f'<a href="/tr/kvkk" target="_blank"{"" if lang == "tr" else " hreflang=\"tr\""}>{e(t(F["consent_link"]))}</a>'
        alan_opts = f'<option value="">{e(t(F["alan_ph"]))}</option>' + ''.join(f'<option value="{k}">{e(t(v))}</option>' for k, v in F['alanlar'])
        gor = ''.join(f'<label class="pp-radio"><input type="radio" name="gorusme" value="{k}" required data-err="{e(t(F["err_select"]))}"><span>{e(t(v))}</span></label>' for k, v in F['gorusmeler'])
        msgs = {k: t(F[k]) for k in ('ok', 'err_unconfigured', 'err_server', 'err_rate', 'err_network', 'sending')}
        msgs.update(tel=D.TEL, tel_d=D.PHONE_DISPLAY)
        form = f'''<section class="pp-sec pp-form-sec" id="tanisma" aria-labelledby="pp-form-h">
  <div class="wrap pp-form-grid">
    <div class="pp-form-intro">
      <p class="pp-k" data-pp-reveal>{e(t(F['k']))}</p>
      <h2 class="pp-h2" id="pp-form-h" data-pp-reveal>{e(t(F['h']))}</h2>
      <p class="pp-lead" data-pp-reveal>{e(t(F['p']))}</p>
      <div class="pp-direct" data-pp-reveal>
        <p class="pp-direct-t">{e(t(F['alt_contact']))}</p>
        <a href="tel:{D.TEL}">{G['ltr'](D.PHONE_DISPLAY)}</a>
        <a href="{e(G['wa_link'](t(F['wa_text'])))}" target="_blank" rel="noopener nofollow" data-wa>WhatsApp</a>
        <a href="mailto:{D.EMAIL}">{D.EMAIL}</a>
        <p class="pp-direct-o">{e(t(F['office']))}</p>
      </div>
    </div>
    <form class="pp-form" action="/api/partner" method="post" novalidate data-pp-form>
      <div class="hp" aria-hidden="true"><label for="pp-website">Website</label><input id="pp-website" name="website" tabindex="-1" autocomplete="off"></div>
      <input type="hidden" name="lang" value="{lang}"><input type="hidden" name="t" value="">
      <div class="pp-f2">
        <div class="pp-field"><label for="pp-firma">{e(t(F['firma']))}{req}</label><input id="pp-firma" name="firma" autocomplete="organization" required minlength="2" maxlength="120" data-err="{e(t(F['err_firma']))}"><p class="pp-ferr" hidden></p></div>
        <div class="pp-field"><label for="pp-ad">{e(t(F['ad']))}{req}</label><input id="pp-ad" name="ad" autocomplete="name" required minlength="3" maxlength="80" data-err="{e(t(F['err_name']))}"><p class="pp-ferr" hidden></p></div>
      </div>
      <div class="pp-field"><label for="pp-alan">{e(t(F['alan']))}{req}</label><select id="pp-alan" name="alan" required data-err="{e(t(F['err_select']))}">{alan_opts}</select><p class="pp-ferr" hidden></p></div>
      <div class="pp-f2">
        <div class="pp-field"><label for="pp-eposta">{e(t(F['eposta']))}{req}</label><input id="pp-eposta" name="eposta" type="email" autocomplete="email" required maxlength="120" dir="ltr" data-err="{e(t(F['err_email']))}"><p class="pp-ferr" hidden></p></div>
        <div class="pp-field"><label for="pp-tel">{e(t(F['tel']))}{req}</label><input id="pp-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20" dir="ltr" data-err="{e(t(F['err_phone']))}"><p class="pp-ferr" hidden></p></div>
      </div>
      <div class="pp-field"><label for="pp-site">{e(t(F['web']))}{opt}</label><input id="pp-site" name="site" maxlength="200" dir="ltr" placeholder="{e(t(F['web_ph']))}"></div>
      <fieldset class="pp-field pp-radios"><legend>{e(t(F['gorusme']))}{req}</legend>{gor}<p class="pp-ferr" hidden></p></fieldset>
      <div class="pp-field"><label for="pp-not">{e(t(F['not']))}{opt}</label><textarea id="pp-not" name="not" rows="3" maxlength="1500" placeholder="{e(t(F['not_ph']))}"></textarea></div>
      <div class="pp-field pp-check"><input id="pp-kvkk" name="kvkk" type="checkbox" required data-err="{e(t(F['err_consent']))}"><label for="pp-kvkk">{t(F['consent']).format(link=kv)}</label><p class="pp-ferr" hidden></p></div>
      <p class="pp-summary" role="alert" hidden>{e(t(F['err_summary']))}</p>
      <button class="pp-btn pp-btn-dark" type="submit">{e(t(F['send']))}</button>
      <div class="pp-status" role="status" aria-live="polite" tabindex="-1"></div>
      <template data-pp-msgs>{e(json.dumps(msgs, ensure_ascii=False))}</template>
    </form>
  </div>
</section>'''

        body = f'''{hero}
{manifest}
{adv}
{sectors}
{portfolio}
{collections}
{process}
{private}
{form}'''
        schema = {'@context': 'https://schema.org', '@type': 'Service', 'name': 'Beyperde Pro Partner',
                  'serviceType': t(PT.META['title']).split('|')[1].strip(), 'description': t(PT.META['desc']),
                  'provider': {'@id': D.SITE + '/#isletme'}, 'areaServed': {'@type': 'City', 'name': 'İstanbul'},
                  'audience': {'@type': 'BusinessAudience', 'audienceType': 'Architects, interior designers, developers' if lang == 'en' else 'Mimarlar, iç mimarlar, proje geliştiriciler'},
                  'url': G['abs_url'](lang, path)}
        head = (f'<link rel="preload" href="/fonts/cormorant-garamond-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>'
                f'<style>{css}</style>')
        G['write'](lang, path, G['layout'](lang, path, t(PT.META['title']), t(PT.META['desc']), body, avail=avail, schemas=[cs, schema],
                                           scripts=('partner.js',), og_image=G['og_src'](H['img']), body_cls='has-hero pp-page',
                                           wa_text=t(F['wa_text']), head_extra=head))
