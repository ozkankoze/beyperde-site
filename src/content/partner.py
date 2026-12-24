# -*- coding: utf-8 -*-
"""Beyperde Pro Partner sayfası (/tr/pro-partner, /en/pro-partner) metinleri — V3 (yeniden tasarım).

Metinler Bey Perde'nin brifine dayanır. İskonto, komisyon, ücretsiz hizmet ya da teslim süresi gibi ticari taahhüt
eklenmemiştir. Tüm görseller sitedeki gerçek Bey Perde uygulama fotoğraflarıdır; proje bilgileri content/projects.py'den gelir.
"""


def T(tr, en):
    return {'tr': tr, 'en': en, 'ar': en}


PATH = 'pro-partner'

META = {
    'title': T('Beyperde Pro Partner | Mimari Perde ve Dekorasyon Çözümleri',
               'Beyperde Pro Partner | Architectural Curtain and Interior Solutions'),
    'desc': T('Mimarlar, iç mimarlar ve premium konut projelerine özel perde, dekorasyon ve profesyonel uygulama çözümleri. Beyperde Pro Partner iş ortaklığını keşfedin.',
              'Curtain, interior and professional installation solutions for architects, interior designers and premium residential projects. Discover the Beyperde Pro Partner programme.'),
    'crumb': T('Pro Partner', 'Pro Partner'),
}

HERO = {
    'img': 'urunler/fon-perde/manzarali-salon',
    'alt': T('Havuza ve bahçeye bakan geniş bir villa salonu; iki yana toplanmış tülleri koyu kahve fon perdeler çerçeveliyor',
             'A large villa living room overlooking a pool and garden; dark brown drapes frame sheers gathered to either side'),
    'k': 'BEYPERDE PRO PARTNER',
    'l1': T('Seçkin Mekânlar.', 'Distinguished Spaces.'),
    'l2': T('Güçlü İş Ortaklıkları.', 'Strong Partnerships.'),
    'p': T('Mimarlık ve iç mimarlık profesyonellerine özel koleksiyonlar, teknik uzmanlık ve ayrıcalıklı proje çözümleri.',
           'Curated collections, technical expertise and exclusive project solutions for architecture and interior design professionals.'),
    'cta': T('Tanışma Görüşmesi Planlayın', 'Plan an Introductory Meeting'),
    'side': T('İstanbul · Mimarlar, iç mimarlar ve proje firmaları için', 'Istanbul · For architects, interior designers and project firms'),
    'scroll': T('Keşfedin', 'Discover'),
}

STATEMENT = {
    'k': T('Manifesto', 'Manifesto'),
    'p': T('Mimari projelerde estetik, işlevsellik ve uygulama kalitesi birbirinden ayrılmaz. Tasarım aşamasından son montaja kadar profesyonellerin yanında, her projeye özel çözümler geliştiriyoruz.',
           'In architectural projects, aesthetics, function and installation quality are inseparable. From the design stage to the final installation we work beside professionals, developing solutions specific to each project.'),
    'sign': T('Bey Perde · Çekmeköy, İstanbul', 'Bey Perde · Çekmeköy, Istanbul'),
    'img': 'projeler/beykasri-konaklari-mb-evi/renso-top',
    'alt': T('Beykasrı Konakları’nda renso ile toplanmış fon perde', 'A drape gathered with a holdback at Beykasrı Konakları'),
}

ADV = {
    'k': T('İş ortaklığı avantajları', 'Partnership benefits'),
    'h': T('Projeniz için ayrıcalıklar.', 'Privileges for your project.'),
    'items': [
        (T('Projeye Özel Fiyatlandırma', 'Project-Based Pricing'),
         T('İş ortaklarımıza proje bazlı ticari teklif seçenekleri sunuyoruz.', 'We offer our partners project-based commercial proposals.'),
         'projeler/sile-akcekese/salon-yemek', T('Açık planlı salon ve yemek alanında boydan tül ve fon perdeler', 'Full-height sheers and drapes in an open-plan living and dining area')),
        (T('Premium Koleksiyonlar', 'Premium Collections'),
         T('Projenin mimari karakterine uygun kumaş, perde, duvar kağıdı ve dekoratif halı seçenekleri.', 'Fabrics, curtains, wallcoverings and decorative rugs chosen for the architectural character of the project.'),
         'projeler/beykasri-konaklari-mb-evi/desenli-fon', T('Desenli fon perdenin kumaş dokusu', 'The texture of a patterned drape fabric')),
        (T('Numune Desteği', 'Sample Support'),
         T('Malzeme ve kumaş seçim süreçlerinde profesyonel numune desteği.', 'Professional sample support while materials and fabrics are selected.'),
         'projeler/beykasri-konaklari-mb-evi/cizgili-detay', T('Çizgili keten kumaşın yakından görünümü', 'Close-up of a striped linen fabric')),
        (T('Profesyonel Uygulama', 'Professional Installation'),
         T('Yerinde keşif ve ölçü, özel üretim ve kendi ekibimizle montaj.', 'On-site survey and measuring, custom production and installation by our own team.'),
         'projeler/beykasri-konaklari-mb-evi/pile-tavan', T('Tavan rayında düzenli pileli fon perde', 'An evenly pleated drape on a ceiling track')),
    ],
    'more': [T('Teknik danışmanlık', 'Technical consultancy'), T('Proje koordinasyonu', 'Project coordination'),
             T('Motorlu sistemler', 'Motorised systems'), T('Satış sonrası destek', 'After-sales support')],
}

PORTFOLIO = {
    'k': T('Proje portföyü', 'Project portfolio'),
    'h': T('Mimariyle bütünleşen uygulamalar.', 'Installations at one with the architecture.'),
    'note': T('Tüm fotoğraflar Bey Perde uygulamalarından.', 'All photographs are from Bey Perde installations.'),
    # (proje, görsel, yerleşim)
    'items': [
        ('sile-fy-villa', 'projeler/sile-fy-villa/salon-capraz-tul', 'wide'),
        ('ormankoy', 'projeler/ormankoy/tavan-plicell', 'tall'),
        ('korupark-konaklari-pg-villa', 'projeler/korupark-konaklari-pg-villa/salon', 'tall'),
        ('omerli-kasaba-bg-evi', 'projeler/omerli-kasaba-bg-evi/salon-genis', 'wide'),
        ('greenland-villalari-bgc-evi', 'projeler/greenland-villalari-bgc-evi/merdiven', 'tall'),
        ('beykoz-fd-villa', 'projeler/beykoz-fd-villa/salon', 'tall'),
    ],
    'view': T('Projeyi inceleyin', 'View project'),
    'all': T('Tüm projeler', 'All projects'),
}

SECTORS = {
    'k': T('Birlikte çalıştıklarımız', 'Who we work with'),
    'items': [T('İç mimarlık ofisleri', 'Interior design offices'), T('Mimarlık ofisleri', 'Architecture offices'),
              T('Villa ve rezidans projeleri', 'Villa and residence projects'), T('Lüks gayrimenkul danışmanları', 'Luxury real estate advisers'),
              T('Premium mobilya firmaları', 'Premium furniture companies'), T('Akıllı ev sistemleri', 'Smart home systems')],
}

COLLECTIONS = {
    'k': T('Koleksiyonlar', 'Collections'),
    'h': T('Projeye göre seçilen malzemeler.', 'Materials chosen for the project.'),
    'items': [
        (T('Tül perde', 'Sheer curtains'), T('Işığı süzen keten ve file dokular', 'Light-filtering linen and voile textures'), 'urunler/perde/tul-perde', 'tul-perde'),
        (T('Fon perde', 'Drapes'), T('Pileli, dalga ve klasik dikişler', 'Pleated, wave and classic headings'), 'urunler/perde/fon-perde', 'urunler/fon-perde/tv-duvari'),
        (T('Motorlu perde sistemleri', 'Motorised systems'), T('Kumanda ya da telefonla kontrol', 'Controlled by remote or phone'), 'urunler/perde/motorlu-perde', 'urunler/motorlu-perde-1'),
        (T('Ahşap jaluzi', 'Wooden blinds'), T('Kanat açısı ayarlanan doğal ahşap', 'Natural wood with adjustable slats'), 'urunler/perde/jaluzi-perde', 'urunler/jaluzi-perde/ceviz'),
        (T('Mekanizmalı perde', 'Mechanised blinds'), T('Stor, katlamalı, plise ve dikey', 'Roller, Roman, pleated and vertical'), 'urunler/perde/katlamali-perde', 'urunler/katlamali-perde/kenar-bantli-pencere'),
        (T('Duvar kağıdı', 'Wallcoverings'), T('Vinil, non-woven ve kumaş baskılı', 'Vinyl, non-woven and fabric-printed'), 'urunler/duvar-kagidi', 'urunler/duvar-kagidi-3'),
        (T('Dekoratif halı', 'Decorative rugs'), T('Doğal lifli sisal halılar', 'Natural-fibre sisal rugs'), 'urunler/hali', 'urunler/hali-kapak'),
    ],
}

PROCESS = {
    'k': T('Süreç', 'Process'),
    'h': T('Dört adımda iş ortaklığı.', 'A partnership in four steps.'),
    'steps': [
        (T('Tanışma', 'Introduction'), T('Firmanızı ve proje yaklaşımınızı tanımak için bir görüşme.', 'A meeting to get to know your firm and your approach.')),
        (T('Proje değerlendirmesi', 'Project review'), T('Mimari konsepti, ihtiyaçları ve uygun malzemeleri birlikte değerlendiriyoruz.', 'We review the concept, requirements and suitable materials together.')),
        (T('Teklif ve planlama', 'Proposal and planning'), T('Projeye özel teklif, numune ve uygulama detayları.', 'Project-specific proposal, samples and installation details.')),
        (T('Uygulama', 'Installation'), T('Üretim, montaj ve sonrası desteği koordineli yürütüyoruz.', 'Coordinated production, installation and after-sales support.')),
    ],
}

PRIVATE = {
    'k': 'BEYPERDE PRIVATE DESIGN',
    'h': T('Müşterilerinize özel bir tasarım deneyimi.', 'A private design experience for your clients.'),
    'p': T('Yönlendirdiğiniz müşterilere, kumaş seçiminden montaja kadar kişiye özel bir süreç sunuyoruz.',
           'For the clients you refer, we offer a personal process from fabric selection to installation.'),
    'items': [T('Kişiye özel tasarım danışmanlığı', 'Personal design consultancy'),
              T('Evde kumaş seçimi', 'Fabric selection at home'),
              T('Villa ve rezidans uygulamaları', 'Villa and residence installations'),
              T('Yerinde ölçü ve keşif', 'On-site measuring and survey'),
              T('Uçtan uca perde çözümleri', 'End-to-end curtain solutions')],
    'img': 'projeler/korupark-konaklari-pg-villa/salon-gece',
    'alt': T('Korupark Konakları’nda akşam ışığında pliseli fon ve tül', 'Pleated drapes and sheers in evening light at Korupark Konakları'),
    'img2': 'projeler/sile-akcekese/tutucu-detay',
    'alt2': T('Ahşap boncuklu tutucular ve çizgili keten kumaş', 'Wooden bead holdbacks and striped linen fabric'),
    'cta': T('Görüşme planlayın', 'Plan a meeting'),
}

FORM = {
    'k': T('Tanışma görüşmesi', 'Introductory meeting'),
    'h': T('Birlikte Tasarlayalım.', 'Let’s Design Together.'),
    'p': T('Koleksiyonlarımızı ve iş ortaklığı modelimizi kısa bir görüşmede paylaşalım. Size uygun gün ve saat için biz dönüş yapıyoruz.',
           'Let us share our collections and partnership model in a short meeting. We will get back to you to arrange a suitable day and time.'),
    'firma': T('Firma adı', 'Company name'),
    'ad': T('Yetkili adı', 'Contact name'),
    'alan': T('Faaliyet alanı', 'Field of activity'),
    'alan_ph': T('Seçin', 'Select'),
    'alanlar': [('ic-mimarlik', T('İç mimarlık ofisi', 'Interior design office')),
                ('mimarlik', T('Mimarlık ofisi', 'Architecture office')),
                ('gelistirici', T('Villa / rezidans proje geliştirici', 'Villa / residence developer')),
                ('insaat', T('İnşaat firması', 'Construction company')),
                ('gayrimenkul', T('Lüks gayrimenkul danışmanlığı', 'Luxury real estate advisory')),
                ('mobilya', T('Premium mobilya firması', 'Premium furniture company')),
                ('akilli-ev', T('Akıllı ev sistemleri', 'Smart home systems')),
                ('diger', T('Diğer', 'Other'))],
    'eposta': T('E-posta', 'Email'),
    'tel': T('Telefon', 'Phone'),
    'contact_l': T('İletişim bilgisi', 'Contact details'),
    'contact_h': T('Telefon ya da e-postadan biri yeterli.', 'Either a phone number or an email is enough.'),
    'err_contact': T('Telefon ya da e-posta adresinden en az birini yazın.', 'Enter a phone number or an email address.'),
    'extra': T('Ek bilgiler', 'More details'),
    'web': T('Web sitesi veya Instagram adresi', 'Website or Instagram'),
    'web_ph': T('ornek.com ya da @ofisiniz', 'example.com or @yourstudio'),
    'gorusme': T('Görüşme tercihi', 'Meeting preference'),
    'gorusmeler': [('ofis', T('Ofisimizde', 'At our office')),
                   ('firma', T('Firmanızda', 'At your office')),
                   ('online', T('Online', 'Online'))],
    'not': T('Notunuz', 'Your note'),
    'not_ph': T('Proje türü, takvim ya da konuşmak istedikleriniz', 'Project type, timeline or anything you would like to discuss'),
    'opt': T('isteğe bağlı', 'optional'),
    'consent': T('Bilgilerimin görüşme planlaması amacıyla işlenmesine ilişkin {link} okudum.', 'I have read the {link} on processing my details to arrange the meeting.'),
    'consent_link': T('KVKK aydınlatma metnini', 'privacy notice (KVKK)'),
    'send': T('Tanışma Görüşmesi Planlayın', 'Plan an Introductory Meeting'),
    'sending': T('Gönderiliyor…', 'Sending…'),
    'ok': T('İlginiz için teşekkür ederiz. Beyperde Pro Partner ekibi görüşme planlaması için sizinle iletişime geçecektir.',
            'Thank you for your interest. The Beyperde Pro Partner team will contact you to arrange the meeting.'),
    'err_name': T('Lütfen yetkili adını yazın.', 'Please enter the contact name.'),
    'err_firma': T('Lütfen firma adını yazın.', 'Please enter the company name.'),
    'err_email': T('Geçerli bir e-posta adresi yazın.', 'Enter a valid email address.'),
    'err_phone': T('Geçerli bir telefon numarası yazın.', 'Enter a valid phone number.'),
    'err_select': T('Lütfen bir görüşme tercihi seçin.', 'Please choose a meeting preference.'),
    'err_consent': T('Devam etmek için aydınlatma metnini onaylayın.', 'Please confirm you have read the privacy notice.'),
    'err_summary': T('Lütfen işaretli alanları kontrol edin.', 'Please check the highlighted fields.'),
    'err_unconfigured': T('Başvuru sistemi şu anda kurulum aşamasında; formunuz kaydedilmedi. Lütfen bizi telefonla ya da WhatsApp üzerinden arayın.',
                          'The application system is still being set up, so your form was not saved. Please call us or message us on WhatsApp.'),
    'err_server': T('Formunuz şu anda gönderilemedi. Lütfen biraz sonra tekrar deneyin ya da bizi arayın.', 'Your form could not be sent right now. Please try again shortly or call us.'),
    'err_rate': T('Kısa sürede çok fazla deneme yapıldı. Lütfen birkaç dakika sonra tekrar deneyin.', 'Too many attempts in a short time. Please try again in a few minutes.'),
    'err_network': T('Bağlantı kurulamadı. İnternet bağlantınızı kontrol edip tekrar deneyin.', 'Could not connect. Check your connection and try again.'),
    'alt_contact': T('ya da doğrudan', 'or directly'),
    'wa_text': T('Merhaba, Beyperde Pro Partner iş ortaklığı hakkında görüşmek istiyorum.', 'Hello, I would like to talk about the Beyperde Pro Partner programme.'),
    'office': T('Randevulu ofis · Çekmeköy, İstanbul', 'Office by appointment · Çekmeköy, Istanbul'),
    'sticky': T('Tanışma Görüşmesi Planlayın', 'Plan an Introductory Meeting'),
    'hdr_cta': T('Görüşme Planlayın', 'Plan a Meeting'),
    'bar_b': T('Beyperde Pro Partner', 'Beyperde Pro Partner'),
    'bar_s': T('Mimarlar, iç mimarlar ve proje firmaları için tanışma görüşmesi.', 'Introductory meetings for architects, interior designers and project firms.'),
}

FOOT_LINK = T('Pro Partner', 'Pro Partner')
