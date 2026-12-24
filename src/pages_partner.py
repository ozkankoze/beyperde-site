# -*- coding: utf-8 -*-
"""Beyperde Pro Partner: mimarlar, iç mimarlar ve premium konut projeleri için B2B iş ortaklığı sayfası (V3 tasarım).

Yalnızca TR ve EN üretilir. Form /api/partner'a gönderilir; başvuru yönetim paneline kaydedilir.
Sınıf öneki "prt-" (ürün sayfalarının "pp-" sınıflarıyla çakışmaz).
"""
import json
import os

from content import partner as PT


def render_partner(G):
    D, PJ, e, tx, url = G['D'], G['PJ'], G['e'], G['tx'], G['url']
    picture, ICON = G['picture'], G['ICON']
    avail = {'tr', 'en'}
    css = open(os.path.join(G['ROOT'], 'src', 'assets', 'partner.css')).read().strip()
    projects = {p['slug']: p for p in PJ.PROJECTS}

    for lang in ('tr', 'en'):
        t = lambda v: tx(v, lang)  # noqa: E731
        path = PT.PATH
        crumbs, cs = G['breadcrumbs'](lang, [(t(PT.META['crumb']), path)])
        H, ST, A, PF, SE, C, PR, PV, F = PT.HERO, PT.STATEMENT, PT.ADV, PT.PORTFOLIO, PT.SECTORS, PT.COLLECTIONS, PT.PROCESS, PT.PRIVATE, PT.FORM
        arrow = ICON['arrow']
        wa = e(G['wa_link'](t(F['wa_text'])))

        # ---------------- 1. hero: tam ekran gerçek villa fotoğrafı
        hero = f'''<section class="prt-hero" aria-labelledby="prt-h1">
  <div class="prt-hero-media" data-prt-parallax="0.08">{picture(H['img'], t(H['alt']), '100vw', 'prt-hero-img', eager=True)}</div>
  <div class="prt-hero-shade" aria-hidden="true"></div>
  <div class="prt-hero-top">{crumbs}</div>
  <div class="prt-hero-in">
    <p class="prt-eyebrow prt-eyebrow-light" data-prt-reveal>{H['k']}</p>
    <h1 class="prt-display" id="prt-h1"><span class="prt-line"><span data-prt-line>{e(t(H['l1']))}</span></span><span class="prt-line"><span data-prt-line>{e(t(H['l2']))}</span></span></h1>
    <div class="prt-hero-foot" data-prt-reveal>
      <p class="prt-hero-p">{e(t(H['p']))}</p>
      <a class="prt-cta prt-cta-light" href="#tanisma" data-pp-cta="hero"><span>{e(t(H['cta']))}</span>{arrow}</a>
    </div>
  </div>
  <p class="prt-hero-side" aria-hidden="true">{e(t(H['side']))}</p>
  <a class="prt-scroll" href="#manifesto"><span class="prt-scroll-t">{e(t(H['scroll']))}</span><span class="prt-scroll-l" aria-hidden="true"></span></a>
</section>'''

        # ---------------- 2. manifesto: küçük dikey görsel + kısa metin
        statement = f'''<section class="prt-statement" id="manifesto" aria-label="{e(t(ST['k']))}">
  <div class="prt-wrap prt-statement-in">
    <figure class="prt-st-fig prt-mask" data-prt-reveal>{picture(ST['img'], t(ST['alt']), '(max-width: 900px) 60vw, 22vw')}</figure>
    <div class="prt-st-text">
      <p class="prt-eyebrow" data-prt-reveal>{e(t(ST['k']))}</p>
      <p class="prt-quote" data-prt-reveal>{e(t(ST['p']))}</p>
      <p class="prt-sign" data-prt-reveal>{e(t(ST['sign']))}</p>
    </div>
  </div>
</section>'''

        # ---------------- 3. avantajlar: sabit görsel çerçevesi + yatay çizgili editoryal liste
        frames = ''.join(f'<div class="prt-adv-frame{" is-on" if i == 0 else ""}" data-prt-frame="{i}">{picture(img, t(alt), "(max-width: 900px) 100vw, 46vw")}</div>'
                         for i, (_h, _p, img, alt) in enumerate(A['items']))
        items = ''.join(f'''<li class="prt-adv-item" data-prt-step="{i}">
        <div class="prt-adv-mob prt-mask" data-prt-reveal>{picture(img, t(alt), '100vw')}</div>
        <span class="prt-idx">{i + 1:02d}</span>
        <h3 class="prt-adv-h" data-prt-reveal>{e(t(h))}</h3>
        <p data-prt-reveal>{e(t(p))}</p>
      </li>''' for i, (h, p, img, alt) in enumerate(A['items']))
        more = ''.join(f'<li>{e(t(x))}</li>' for x in A['more'])
        adv = f'''<section class="prt-adv" id="avantajlar" aria-labelledby="prt-adv-h">
  <div class="prt-wrap prt-adv-grid">
    <div class="prt-adv-stage" aria-hidden="true"><div class="prt-adv-frames">{frames}</div></div>
    <div class="prt-adv-text">
      <p class="prt-eyebrow" data-prt-reveal>{e(t(A['k']))}</p>
      <h2 class="prt-h2" id="prt-adv-h" data-prt-reveal>{e(t(A['h']))}</h2>
      <ol class="prt-adv-list">{items}</ol>
      <ul class="prt-adv-more" data-prt-reveal>{more}</ul>
      <a class="prt-cta" href="#tanisma" data-pp-cta="avantajlar" data-prt-reveal><span>{e(t(H['cta']))}</span>{arrow}</a>
    </div>
  </div>
</section>'''

        # ---------------- 4. portföy: asimetrik büyük galeri, görsel üstünde ad + lokasyon
        tiles = ''
        for i, (slug, img, kind) in enumerate(PF['items']):
            pj = projects.get(slug)
            if not pj or not G['has_img'](img):
                continue
            href = url(lang, 'projeler/' + slug)
            sizes = '(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 32vw'
            tiles += f'''<a class="prt-tile prt-tile-{kind} prt-t{i + 1}" href="{href}" data-prt-reveal>
      <div class="prt-tile-media prt-mask">{picture(img, '', sizes)}</div>
      <div class="prt-tile-cap"><span class="prt-tile-n">{i + 1:02d}</span><h3>{e(t(pj['h1']))}</h3><p>{e(t(pj['location']))}</p><span class="prt-tile-more">{e(t(PF['view']))}{arrow}</span></div>
    </a>'''
        portfolio = f'''<section class="prt-portfolio" id="portfoy" aria-labelledby="prt-pf-h">
  <div class="prt-wrap">
    <div class="prt-pf-head"><div><p class="prt-eyebrow prt-eyebrow-light" data-prt-reveal>{e(t(PF['k']))}</p><h2 class="prt-h3" id="prt-pf-h" data-prt-reveal>{e(t(PF['h']))}</h2></div><a class="prt-pf-link" href="{url(lang, 'projeler')}">{e(t(PF['all']))}{arrow}</a></div>
    <div class="prt-gallery">{tiles}</div>
    <p class="prt-pf-note" data-prt-reveal>{e(t(PF['note']))}</p>
  </div>
</section>'''

        # ---------------- 5. birlikte çalıştıklarımız: tipografik şerit
        sectors = f'''<section class="prt-sectors" aria-label="{e(t(SE['k']))}">
  <div class="prt-wrap"><p class="prt-eyebrow" data-prt-reveal>{e(t(SE['k']))}</p>
    <ul class="prt-sector-line" data-prt-reveal>{''.join(f'<li>{e(t(x))}</li>' for x in SE['items'])}</ul></div>
</section>'''

        # ---------------- 6. koleksiyonlar: dizin listesi + üstüne gelince görsel önizleme
        rows = ''
        for i, (h, sub, link, img) in enumerate(C['items']):
            rel = img if '/' in img else (G['product_imgs'](img) or [''])[0]
            if not rel or not G['has_img'](rel):
                continue
            rows += f'''<li><a href="{url(lang, link)}" data-prt-preview="{i}"><span class="prt-idx">{i + 1:02d}</span><span class="prt-col-n">{e(t(h))}</span><span class="prt-col-s">{e(t(sub))}</span>{arrow}</a>
        <div class="prt-col-pic" data-prt-pic="{i}" aria-hidden="true">{picture(rel, '', '(max-width: 900px) 40vw, 26vw')}</div></li>'''
        collections = f'''<section class="prt-collections" id="koleksiyonlar" aria-labelledby="prt-col-h">
  <div class="prt-wrap prt-col-grid">
    <div class="prt-col-head"><p class="prt-eyebrow" data-prt-reveal>{e(t(C['k']))}</p><h2 class="prt-h2" id="prt-col-h" data-prt-reveal>{e(t(C['h']))}</h2></div>
    <ol class="prt-col-list" data-prt-reveal>{rows}</ol>
  </div>
</section>'''

        # ---------------- 7. süreç: ince zaman çizgisi
        steps = ''.join(f'''<li data-prt-reveal><span class="prt-step-n">{i + 1:02d}</span><h3>{e(t(h))}</h3><p>{e(t(p))}</p></li>''' for i, (h, p) in enumerate(PR['steps']))
        process = f'''<section class="prt-process" id="surec" aria-labelledby="prt-pr-h">
  <div class="prt-wrap">
    <div class="prt-pr-head"><p class="prt-eyebrow" data-prt-reveal>{e(t(PR['k']))}</p><h2 class="prt-h3" id="prt-pr-h" data-prt-reveal>{e(t(PR['h']))}</h2></div>
    <ol class="prt-steps">{steps}</ol>
  </div>
</section>'''

        # ---------------- 8. private design: koyu ceviz stüdyo atmosferi
        private = f'''<section class="prt-private" id="private-design" aria-labelledby="prt-pv-h">
  <div class="prt-wrap prt-pv-grid">
    <div class="prt-pv-media">
      <div class="prt-pv-a prt-mask" data-prt-reveal data-prt-parallax="0.05">{picture(PV['img'], t(PV['alt']), '(max-width: 900px) 100vw, 40vw')}</div>
      <div class="prt-pv-b prt-mask" data-prt-reveal>{picture(PV['img2'], t(PV['alt2']), '(max-width: 900px) 50vw, 18vw')}</div>
    </div>
    <div class="prt-pv-text">
      <p class="prt-eyebrow prt-eyebrow-light" data-prt-reveal>{PV['k']}</p>
      <h2 class="prt-h2" id="prt-pv-h" data-prt-reveal>{e(t(PV['h']))}</h2>
      <p class="prt-lead" data-prt-reveal>{e(t(PV['p']))}</p>
      <ol class="prt-pv-list">{''.join(f'<li data-prt-reveal><span class="prt-idx">{["I", "II", "III", "IV", "V"][i]}</span>{e(t(x))}</li>' for i, x in enumerate(PV['items']))}</ol>
      <a class="prt-cta prt-cta-light" href="#tanisma" data-pp-cta="private-design" data-prt-reveal><span>{e(t(PV['cta']))}</span>{arrow}</a>
    </div>
  </div>
</section>'''

        # ---------------- 9. randevu: davetiye
        req = '<span class="prt-req" aria-hidden="true">*</span>'
        kv = f'<a href="/tr/kvkk" target="_blank"{"" if lang == "tr" else " hreflang=\"tr\""}>{e(t(F["consent_link"]))}</a>'
        alan_opts = f'<option value="">{e(t(F["alan_ph"]))}</option>' + ''.join(f'<option value="{k}">{e(t(v))}</option>' for k, v in F['alanlar'])
        gor = ''.join(f'<label class="prt-chip"><input type="radio" name="gorusme" value="{k}" required data-err="{e(t(F["err_select"]))}"><span>{e(t(v))}</span></label>' for k, v in F['gorusmeler'])
        msgs = {k: t(F[k]) for k in ('ok', 'err_unconfigured', 'err_server', 'err_rate', 'err_network', 'sending', 'err_contact')}
        msgs.update(tel=D.TEL, tel_d=D.PHONE_DISPLAY)
        form = f'''<section class="prt-invite" id="tanisma" aria-labelledby="prt-form-h">
  <div class="prt-invite-bg" aria-hidden="true">{picture('projeler/erenkoy-hk-evi/doku', '', '100vw')}</div>
  <div class="prt-wrap">
    <div class="prt-card" data-prt-reveal>
      <div class="prt-card-head">
        <p class="prt-eyebrow prt-eyebrow-c">{e(t(F['k']))}</p>
        <h2 class="prt-h2" id="prt-form-h">{e(t(F['h']))}</h2>
        <p class="prt-card-p">{e(t(F['p']))}</p>
      </div>
      <form class="prt-form" action="/api/partner" method="post" novalidate data-prt-form>
        <div class="hp" aria-hidden="true"><label for="prt-website">Website</label><input id="prt-website" name="website" tabindex="-1" autocomplete="off"></div>
        <input type="hidden" name="lang" value="{lang}"><input type="hidden" name="t" value="">
        <div class="prt-f2">
          <div class="prt-field"><label for="prt-firma">{e(t(F['firma']))}{req}</label><input id="prt-firma" name="firma" autocomplete="organization" required minlength="2" maxlength="120" data-err="{e(t(F['err_firma']))}"><p class="prt-ferr" hidden></p></div>
          <div class="prt-field"><label for="prt-ad">{e(t(F['ad']))}{req}</label><input id="prt-ad" name="ad" autocomplete="name" required minlength="3" maxlength="80" data-err="{e(t(F['err_name']))}"><p class="prt-ferr" hidden></p></div>
        </div>
        <fieldset class="prt-field prt-contact" data-prt-contact data-err="{e(t(F['err_contact']))}"><legend>{e(t(F['contact_l']))}{req}</legend>
          <div class="prt-f2">
            <div class="prt-sub"><label for="prt-tel">{e(t(F['tel']))}</label><input id="prt-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" dir="ltr" data-err="{e(t(F['err_phone']))}" aria-describedby="prt-contact-h"></div>
            <div class="prt-sub"><label for="prt-eposta">{e(t(F['eposta']))}</label><input id="prt-eposta" name="eposta" type="email" autocomplete="email" maxlength="120" dir="ltr" data-err="{e(t(F['err_email']))}" aria-describedby="prt-contact-h"></div>
          </div>
          <p class="prt-fhint" id="prt-contact-h">{e(t(F['contact_h']))}</p><p class="prt-ferr" hidden></p>
        </fieldset>
        <fieldset class="prt-field prt-chips"><legend>{e(t(F['gorusme']))}{req}</legend><div class="prt-chip-row">{gor}</div><p class="prt-ferr" hidden></p></fieldset>
        <details class="prt-extra">
          <summary>{e(t(F['extra']))} <span class="prt-opt">({e(t(F['opt']))})</span></summary>
          <div class="prt-extra-in">
            <div class="prt-field"><label for="prt-alan">{e(t(F['alan']))}</label><select id="prt-alan" name="alan">{alan_opts}</select></div>
            <div class="prt-field"><label for="prt-site">{e(t(F['web']))}</label><input id="prt-site" name="site" maxlength="200" dir="ltr" placeholder="{e(t(F['web_ph']))}"></div>
            <div class="prt-field"><label for="prt-not">{e(t(F['not']))}</label><textarea id="prt-not" name="not" rows="3" maxlength="1500" placeholder="{e(t(F['not_ph']))}"></textarea></div>
          </div>
        </details>
        <div class="prt-field prt-check"><input id="prt-kvkk" name="kvkk" type="checkbox" required data-err="{e(t(F['err_consent']))}"><label for="prt-kvkk">{t(F['consent']).format(link=kv)}</label><p class="prt-ferr" hidden></p></div>
        <p class="prt-summary" role="alert" hidden>{e(t(F['err_summary']))}</p>
        <button class="prt-submit" type="submit"><span>{e(t(F['send']))}</span>{arrow}</button>
        <div class="prt-status" role="status" aria-live="polite" tabindex="-1"></div>
        <template data-prt-msgs>{e(json.dumps(msgs, ensure_ascii=False))}</template>
      </form>
      <div class="prt-card-foot"><span>{e(t(F['alt_contact']))}</span><a href="tel:{D.TEL}">{G['ltr'](D.PHONE_DISPLAY)}</a><a href="{wa}" target="_blank" rel="noopener nofollow" data-wa>WhatsApp</a><span class="prt-card-o">{e(t(F['office']))}</span></div>
    </div>
  </div>
</section>
<div class="prt-sticky" data-pp-sticky hidden>
  <a class="prt-sticky-cta" href="#tanisma" data-pp-cta="mobil-sabit">{e(t(F['sticky']))}</a>
  <a class="prt-sticky-wa" href="{wa}" target="_blank" rel="noopener nofollow" data-wa aria-label="WhatsApp">{ICON['wa']}</a>
</div>'''

        body = f'''{hero}
{statement}
{adv}
{portfolio}
{sectors}
{collections}
{process}
{private}
{form}'''
        schema = {'@context': 'https://schema.org', '@type': 'Service', 'name': 'Beyperde Pro Partner',
                  'serviceType': t(PT.META['title']).split('|')[1].strip(), 'description': t(PT.META['desc']),
                  'provider': {'@id': D.SITE + '/#isletme'}, 'areaServed': {'@type': 'City', 'name': 'İstanbul'},
                  'audience': {'@type': 'BusinessAudience', 'audienceType': 'Architects, interior designers, developers' if lang == 'en' else 'Mimarlar, iç mimarlar, proje geliştiriciler'},
                  'url': G['abs_url'](lang, path)}
        head = (f'<link rel="preload" href="/fonts/bodoni-moda-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>'
                f'<style>{css}</style>')
        G['write'](lang, path, G['layout'](lang, path, t(PT.META['title']), t(PT.META['desc']), body, avail=avail, schemas=[cs, schema],
                                           scripts=('partner.js',), og_image=G['og_src'](H['img']), body_cls='has-hero prt-page', nav=PT.PATH,
                                           wa_text=t(F['wa_text']), head_extra=head))
