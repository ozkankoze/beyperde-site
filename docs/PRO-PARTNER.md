# Beyperde Pro Partner (/tr/pro-partner, /en/pro-partner)

Mimarlar, iç mimarlar ve premium konut projeleri için B2B iş ortaklığı sayfası. Yalnızca TR ve EN üretilir.

## Dosyalar

| Dosya | Ne yapar |
|---|---|
| `src/content/partner.py` | Sayfa metinleri (TR/EN), görsel seçimi, form seçenekleri |
| `src/pages_partner.py` | Sayfayı üretir (`python3 src/build.py`) |
| `src/assets/partner.css` | Sayfaya özel stil (yalnızca bu sayfaya satır içi eklenir) |
| `src/assets/partner.js` | Kaydırma animasyonları, parallax, koleksiyon şeridi, form, ölçüm olayları |
| `src/static/fonts/bodoni-moda-*.woff2` | Başlık yazı tipi Bodoni Moda, değişken optik boyut (SIL OFL 1.1, kendi sunucumuzdan) |
| `api/partner.js` | Başvuru API'si: doğrulama, bal küpü, hız sınırı, kayıt, isteğe bağlı e-posta bildirimi |
| `src/admin/admin.js` → "Pro Partner" | Başvuru yönetimi: durum, görüşme tarihi, notlar, filtre, CSV ve Excel dışa aktarma |
| `tests/partner.test.js` | API birim testleri |

## Kurulum

Başvurular yönetim panelinin veri deposuna (`partnerler` koleksiyonu) kaydedilir. Panel kurulumu (`docs/ADMIN.md`)
yapılmışsa ek bir şey gerekmez. Veri deposu yoksa form **başarı mesajı göstermez**; kullanıcıya telefon numarasını gösterir.

Vercel'de değişkenler ortama göre (Production / Preview) ayrı tanımlanır. Önizleme adresinde formu denemek için
`DATABASE_URL` (ya da Upstash değişkenleri) Preview ortamında da tanımlı olmalı.

### E-posta bildirimi (varsayılan kapalı)

Adres ve gönderici doğrulanmadan açmayın:

- `PARTNER_BILDIRIM=acik`
- `PARTNER_ALICI=partner@beyperde.com`
- `PARTNER_GONDEREN` (yoksa `TEKLIF_GONDEREN` kullanılır; Resend'de doğrulanmış alan adı olmalı)
- `RESEND_API_KEY` (teklif formuyla aynı)

Not: beyperde.com'un e-postası Google Workspace'e taşındı; `partner@beyperde.com` adresi ya da takma adı Workspace'te
açılmadan bildirim açılmamalı.

## Form (V2)

Zorunlu: firma adı, yetkili adı, iletişim bilgisi (telefon ya da e-postadan biri), görüşme tercihi ve KVKK onayı.
Faaliyet alanı, web sitesi / Instagram ve not "Ek bilgiler (isteğe bağlı)" altında.

## Başvuru durumları

Yeni başvuru · İletişim kuruldu · Toplantı planlandı · Toplantı gerçekleşti · Teklif aşamasında · Aktif iş ortağı · Takip edilecek · Olumsuz

## UTM ve ölçüm

E-posta kampanyası bağlantısı örneği: `/tr/pro-partner?utm_source=email&utm_medium=outreach&utm_campaign=pro_partner`

UTM değerleri, yönlendiren site ve giriş sayfası oturum boyunca saklanır ve başvuru kaydına yazılır (panelde "Kaynak" ve "UTM").

Ölçüm olayları yalnızca çerez izni verilmişse gönderilir (`site.js` üzerinden, mevcut izin sistemi):

| Olay | Ne zaman |
|---|---|
| `pp_page_view` | Sayfa açılınca (utm_source, utm_campaign ile) |
| `pp_cta_click` | Görüşme düğmelerine tıklanınca; `cta`: hero, avantajlar, sektor-*, private-design, mobil-sabit, baslik, ust-bant |
| `pp_form_start` | Forma ilk odaklanınca |
| `pp_form_error` | Hatalı gönderim denemesinde |
| `pp_form_submit` | Başvuru sunucuya kaydedilince |
| `generate_lead` | Başarılı başvuruda (`form: pro_partner`), sitedeki diğer formlarla aynı olay |
| `phone_click`, `whatsapp_click` | Sitenin mevcut ölçümü; Google Ads dönüşümü de mevcut kuralla gider |

Yeni bir Google Ads dönüşümü eklenmedi; mükerrer dönüşüm kaydı yok. Sitede GA4 kimliği tanımlı değil (`D.GA4_ID = None`),
yalnızca Google Ads etiketi var. GTM ve Meta Pixel sitede kurulu değil. Pro Partner başvurusunu Ads'te dönüşüm olarak saymak
isterseniz önce Ads'te yeni bir dönüşüm işlemi oluşturup `D.ADS_CONV`'a eklemek gerekir.
