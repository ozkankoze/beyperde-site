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
                f'<img class="prt-hero-img" src="/img/{mob}-960.webp" width="{mm["w"]}" height="{mm["h"]}" alt="{e(alt)}" fetchpriority="high" loading="eager" decoding="async"></picture>')

    def pname(slug, lang):
        return tx(D.PRODUCTS[slug][1], lang) if slug in D.PRODUCTS else ''

    for lang in ('tr', 'en'):
        t = lambda v: tx(v, lang)  # noqa: E731
        path = PT.PATH
        crumbs, cs = G['breadcrumbs'](lang, [(t(PT.META['crumb']), path)])
        H, M, A, S, PF, C, PR, PV, F = PT.HERO, PT.MANIFEST, PT.ADV, PT.SECTORS, PT.PORTFOLIO, PT.COLLECTIONS, PT.PROCESS, PT.PRIVATE, PT.FORM
        arrow = ICON['arrow']

        # ---------------- hero
        hero = f'''<section class="prt-hero" aria-labelledby="prt-h1">
  <div class="prt-hero-media" data-pp-parallax>{hero_pic(H['img'], H['img_m'], t(H['alt']))}</div>
  <div class="prt-hero-shade" aria-hidden="true"></div>
  <div class="wrap prt-hero-in">
    {crumbs}
    <p class="prt-k prt-k-light" data-pp-reveal>{H['k']}</p>
    <h1 class="prt-display" id="prt-h1" data-pp-reveal>{t(H['h1'])}</h1>
    <p class="prt-hero-p" data-pp-reveal>{e(t(H['p']))}</p>
    <div class="prt-actions" data-pp-reveal>
      <a class="prt-btn prt-btn-light" href="#tanisma" data-pp-cta="hero">{e(t(H['cta1']))}</a>
      <a class="prt-link prt-link-light" href="#avantajlar">{e(t(H['cta2']))}{arrow}</a>
    </div>
    <p class="prt-hero-note" data-pp-reveal>{e(t(H['note']))}</p>
  </div>
  <a class="prt-scroll" href="#manifesto" aria-label="{e(t(H['scroll']))}"><span aria-hidden="true"></span></a>
</section>'''

        # ---------------- manifesto
        manifest = f'''<section class="prt-sec prt-manifest" id="manifesto" aria-labelledby="prt-man-h">
  <div class="wrap prt-man-grid">
    <figure class="prt-man-big" data-pp-reveal><div class="prt-ph prt-ph-tall" data-pp-parallax="0.06">{picture(M['img1'], t(M['alt1']), '(max-width: 900px) 100vw, 46vw')}</div></figure>
    <div class="prt-man-text">
      <p class="prt-k" data-pp-reveal>{e(t(M['k']))}</p>
      <h2 class="prt-h2" id="prt-man-h" data-pp-reveal>{e(t(M['h']))}</h2>
      <div class="prt-rule" aria-hidden="true"></div>
      {''.join(f'<p class="prt-lead" data-pp-reveal>{e(t(p))}</p>' for p in M['p'])}
      <p class="prt-cap" data-pp-reveal>{e(t('Greenland Villaları' if lang == 'tr' else 'Greenland Villas'))}</p>
    </div>
  </div>
</section>'''

        # ---------------- ticari avantajlar (hero'nun hemen altında)
        advs = ''.join(f'''<li data-pp-reveal><span class="prt-num">{i + 1:02d}</span><h3>{e(t(h))}</h3><p>{e(t(p))}</p></li>''' for i, (h, p) in enumerate(A['main']))
        more = ''.join(f'<li>{e(t(x))}</li>' for x in A['more'])
        adv = f'''<section class="prt-sec prt-adv" id="avantajlar" aria-labelledby="prt-adv-h">
  <div class="wrap">
    <div class="prt-head prt-head-split"><div><p class="prt-k" data-pp-reveal>{e(t(A['k']))}</p><h2 class="prt-h2" id="prt-adv-h" data-pp-reveal>{e(t(A['h']))}</h2></div>
      <div data-pp-reveal><a class="prt-btn prt-btn-dark prt-btn-auto" href="#tanisma" data-pp-cta="avantajlar">{e(t(H['cta1']))}</a></div></div>
    <ol class="prt-adv-main">{advs}</ol>
    <ul class="prt-adv-more" data-pp-reveal>{more}</ul>
  </div>
</section>'''

        # ---------------- sektörler (görselsiz, kısa liste)
        rows = ''.join(f'''<li data-pp-reveal><span class="prt-num">{i + 1:02d}</span><div><h3 class="prt-h4">{e(t(h))}</h3><p>{e(t(p))}</p></div><a class="prt-link prt-link-light prt-link-sm" href="#tanisma" data-pp-cta="sektor-{sid}" data-pp-alan="{sid}">{e(t(S['cta']))}{arrow}</a></li>''' for i, (sid, h, p) in enumerate(S['items']))
        sectors = f'''<section class="prt-sec prt-sectors prt-dark" id="alanlar" aria-labelledby="prt-sec-h">
  <div class="wrap prt-sec-grid">
    <div class="prt-head"><p class="prt-k prt-k-light" data-pp-reveal>{e(t(S['k']))}</p><h2 class="prt-h2" id="prt-sec-h" data-pp-reveal>{e(t(S['h']))}</h2></div>
    <ol class="prt-sector-list">{rows}</ol>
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
            cards += f'''<article class="prt-pj" data-pp-reveal>
    <a class="prt-ph prt-pj-img" href="{href}" tabindex="-1" aria-hidden="true">{picture(pj['hero'], '', '(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 33vw')}</a>
    <h3 class="prt-pj-t"><a href="{href}">{e(name)}</a></h3>
    <dl class="prt-pj-meta"><div><dt>{e(t(PF['l_loc']))}</dt><dd>{e(t(pj['location']))}</dd></div><div><dt>{e(t(PF['l_type']))}</dt><dd>{e(typ)}</dd></div><div><dt>{e(t(PF['l_sol']))}</dt><dd>{e(sols)}</dd></div></dl>
    <a class="prt-link prt-link-sm" href="{href}">{e(t(PF['more']))}{arrow}</a>
  </article>'''
        portfolio = f'''<section class="prt-sec prt-portfolio" id="portfoy" aria-labelledby="prt-pf-h">
  <div class="wrap">
    <div class="prt-head prt-head-split"><div><p class="prt-k" data-pp-reveal>{e(t(PF['k']))}</p><h2 class="prt-h2" id="prt-pf-h" data-pp-reveal>{e(t(PF['h']))}</h2></div><p class="prt-lead" data-pp-reveal>{e(t(PF['p']))}</p></div>
    <div class="prt-pj-grid">{cards}</div>
    <p class="prt-center"><a class="prt-link" href="{url(lang, 'projeler')}">{e(t(PF['all']))}{arrow}</a></p>
  </div>
</section>'''

        # ---------------- koleksiyonlar
        cols = ''
        for h, sub, link, img in C['items']:
            rel = img if '/' in img else (G['product_imgs'](img) or [''])[0]
            if not rel or not G['has_img'](rel):
                continue
            cols += f'''<li class="prt-col"><a href="{url(lang, link)}"><div class="prt-ph prt-col-img">{picture(rel, '', '(max-width: 640px) 72vw, 26vw')}</div><h3>{e(t(h))}</h3><p>{e(t(sub))}</p></a></li>'''
        collections = f'''<section class="prt-sec prt-collections prt-cream" id="koleksiyonlar" aria-labelledby="prt-col-h">
  <div class="wrap prt-head prt-head-split"><div><p class="prt-k" data-pp-reveal>{e(t(C['k']))}</p><h2 class="prt-h2" id="prt-col-h" data-pp-reveal>{e(t(C['h']))}</h2></div>
    <div class="prt-rail-ctl"><span class="prt-hint">{e(t(C['hint']))}</span><button type="button" class="prt-rail-btn" data-pp-rail="-1" aria-label="←"><span aria-hidden="true">←</span></button><button type="button" class="prt-rail-btn" data-pp-rail="1" aria-label="→"><span aria-hidden="true">→</span></button></div></div>
  <ul class="prt-rail" data-pp-rail-track tabindex="0" aria-label="{e(t(C['k']))}">{cols}</ul>
</section>'''

        # ---------------- süreç
        steps = ''.join(f'''<li data-pp-reveal><span class="prt-step-n">{i + 1:02d}</span><span class="prt-step-line" aria-hidden="true"></span><h3>{e(t(h))}</h3><p>{e(t(p))}</p></li>''' for i, (h, p) in enumerate(PR['steps']))
        process = f'''<section class="prt-sec prt-process" id="surec" aria-labelledby="prt-pr-h">
  <div class="wrap">
    <div class="prt-head"><p class="prt-k" data-pp-reveal>{e(t(PR['k']))}</p><h2 class="prt-h2" id="prt-pr-h" data-pp-reveal>{e(t(PR['h']))}</h2></div>
    <ol class="prt-steps">{steps}</ol>
  </div>
</section>'''

        # ---------------- private design (ayrı sayfası olmadığı için bağlantı forma gider)
        private = f'''<section class="prt-sec prt-private prt-dark" id="private-design" aria-labelledby="prt-pv-h">
  <div class="wrap prt-pv-grid">
    <div class="prt-ph prt-pv-img" data-pp-reveal data-pp-parallax="0.05">{picture(PV['img'], t(PV['alt']), '(max-width: 900px) 100vw, 42vw')}</div>
    <div class="prt-pv-text">
      <p class="prt-k prt-k-light" data-pp-reveal>{PV['k']}</p>
      <h2 class="prt-h2" id="prt-pv-h" data-pp-reveal>{e(t(PV['h']))}</h2>
      <p class="prt-lead" data-pp-reveal>{e(t(PV['p']))}</p>
      <ul class="prt-pv-list">{''.join(f'<li data-pp-reveal>{e(t(x))}</li>' for x in PV['items'])}</ul>
      <a class="prt-link prt-link-light" href="#tanisma" data-pp-cta="private-design" data-pp-alan="gayrimenkul">{e(t(PV['cta']))}{arrow}</a>
    </div>
  </div>
</section>'''

        # ---------------- form: 4 zorunlu bilgi (firma, yetkili, telefon ya da e-posta, görüşme şekli) + KVKK onayı
        req = '<span class="prt-req" aria-hidden="true">*</span>'
        opt = f' <span class="prt-opt">({e(t(F["opt"]))})</span>'
        kv = f'<a href="/tr/kvkk" target="_blank"{"" if lang == "tr" else " hreflang=\"tr\""}>{e(t(F["consent_link"]))}</a>'
        alan_opts = f'<option value="">{e(t(F["alan_ph"]))}</option>' + ''.join(f'<option value="{k}">{e(t(v))}</option>' for k, v in F['alanlar'])
        gor = ''.join(f'<label class="prt-radio"><input type="radio" name="gorusme" value="{k}" required data-err="{e(t(F["err_select"]))}"><span>{e(t(v))}</span></label>' for k, v in F['gorusmeler'])
        msgs = {k: t(F[k]) for k in ('ok', 'err_unconfigured', 'err_server', 'err_rate', 'err_network', 'sending', 'err_contact')}
        msgs.update(tel=D.TEL, tel_d=D.PHONE_DISPLAY)
        form = f'''<section class="prt-sec prt-form-sec" id="tanisma" aria-labelledby="prt-form-h">
  <div class="wrap prt-form-grid">
    <div class="prt-form-intro">
      <p class="prt-k" data-pp-reveal>{e(t(F['k']))}</p>
      <h2 class="prt-h2" id="prt-form-h" data-pp-reveal>{e(t(F['h']))}</h2>
      <p class="prt-lead" data-pp-reveal>{e(t(F['p']))}</p>
      <div class="prt-direct" data-pp-reveal>
        <p class="prt-direct-t">{e(t(F['alt_contact']))}</p>
        <a href="tel:{D.TEL}">{G['ltr'](D.PHONE_DISPLAY)}</a>
        <a href="{e(G['wa_link'](t(F['wa_text'])))}" target="_blank" rel="noopener nofollow" data-wa>WhatsApp</a>
        <p class="prt-direct-o">{e(t(F['office']))}</p>
      </div>
    </div>
    <form class="prt-form" action="/api/partner" method="post" novalidate data-pp-form>
      <div class="hp" aria-hidden="true"><label for="prt-website">Website</label><input id="prt-website" name="website" tabindex="-1" autocomplete="off"></div>
      <input type="hidden" name="lang" value="{lang}"><input type="hidden" name="t" value="">
      <div class="prt-f2">
        <div class="prt-field"><label for="prt-firma">{e(t(F['firma']))}{req}</label><input id="prt-firma" name="firma" autocomplete="organization" required minlength="2" maxlength="120" data-err="{e(t(F['err_firma']))}"><p class="prt-ferr" hidden></p></div>
        <div class="prt-field"><label for="prt-ad">{e(t(F['ad']))}{req}</label><input id="prt-ad" name="ad" autocomplete="name" required minlength="3" maxlength="80" data-err="{e(t(F['err_name']))}"><p class="prt-ferr" hidden></p></div>
      </div>
      <fieldset class="prt-field prt-contact" data-pp-contact data-err="{e(t(F['err_contact']))}"><legend>{e(t(F['contact_l']))}{req}</legend>
        <div class="prt-f2">
          <div class="prt-sub"><label for="prt-tel">{e(t(F['tel']))}</label><input id="prt-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" dir="ltr" data-err="{e(t(F['err_phone']))}" aria-describedby="prt-contact-h"></div>
          <div class="prt-sub"><label for="prt-eposta">{e(t(F['eposta']))}</label><input id="prt-eposta" name="eposta" type="email" autocomplete="email" maxlength="120" dir="ltr" data-err="{e(t(F['err_email']))}" aria-describedby="prt-contact-h"></div>
        </div>
        <p class="prt-fhint" id="prt-contact-h">{e(t(F['contact_h']))}</p><p class="prt-ferr" hidden></p>
      </fieldset>
      <fieldset class="prt-field prt-radios"><legend>{e(t(F['gorusme']))}{req}</legend><div class="prt-radio-row">{gor}</div><p class="prt-ferr" hidden></p></fieldset>
      <details class="prt-extra">
        <summary>{e(t(F['extra']))}{opt}</summary>
        <div class="prt-extra-in">
          <div class="prt-field"><label for="prt-alan">{e(t(F['alan']))}</label><select id="prt-alan" name="alan">{alan_opts}</select></div>
          <div class="prt-field"><label for="prt-site">{e(t(F['web']))}</label><input id="prt-site" name="site" maxlength="200" dir="ltr" placeholder="{e(t(F['web_ph']))}"></div>
          <div class="prt-field"><label for="prt-not">{e(t(F['not']))}</label><textarea id="prt-not" name="not" rows="3" maxlength="1500" placeholder="{e(t(F['not_ph']))}"></textarea></div>
        </div>
      </details>
      <div class="prt-field prt-check"><input id="prt-kvkk" name="kvkk" type="checkbox" required data-err="{e(t(F['err_consent']))}"><label for="prt-kvkk">{t(F['consent']).format(link=kv)}</label><p class="prt-ferr" hidden></p></div>
      <p class="prt-summary" role="alert" hidden>{e(t(F['err_summary']))}</p>
      <button class="prt-btn prt-btn-dark" type="submit">{e(t(F['send']))}</button>
      <div class="prt-status" role="status" aria-live="polite" tabindex="-1"></div>
      <template data-pp-msgs>{e(json.dumps(msgs, ensure_ascii=False))}</template>
    </form>
  </div>
</section>
<div class="prt-sticky" data-pp-sticky hidden>
  <a class="prt-sticky-cta" href="#tanisma" data-pp-cta="mobil-sabit">{e(t(F['sticky']))}</a>
  <a class="prt-sticky-wa" href="{e(G['wa_link'](t(F['wa_text'])))}" target="_blank" rel="noopener nofollow" data-wa aria-label="WhatsApp">{ICON['wa']}</a>
</div>'''
        body = f'''{hero}
{adv}
{manifest}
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
                                           scripts=('partner.js',), og_image=G['og_src'](H['img']), body_cls='has-hero prt-page', nav='pro-partner',
                                           wa_text=t(F['wa_text']), head_extra=head))
