# -*- coding: utf-8 -*-
"""Beyperde Pro Partner sayfası (/tr/pro-partner, /en/pro-partner) metinleri.

Metinler Bey Perde'nin hazırladığı brifinge dayanır. İskonto, komisyon, ücretsiz hizmet ya da teslim süresi gibi
ticari taahhüt eklenmemiştir. Proje bilgileri content/projects.py'den gelir (uydurma proje yok).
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
    'img': 'projeler/sile-fy-villa/salon-capraz-tul',
    'alt': T('Şile’de bir villanın salonunda çapraz toplanmış boydan tüller ve siyah fon perde',
             'Full-height sheers gathered crosswise and a black drape in the living room of a villa in Şile'),
    'img_m': 'projeler/ormankoy/salon-genel',   # telefonda dikey kadraj
    'k': 'BEYPERDE PRO PARTNER',
    'h1': T('Seçkin Projeler İçin<br>Güçlü Bir Çözüm Ortaklığı.', 'A Strong Solutions Partnership<br>for Distinguished Projects.'),
    'p': T('İç mimarlık ofisleri, mimarlık ofisleri ve lüks konut projeleri için perde, duvar kağıdı ve motorlu sistemlerde proje bazlı ticari teklif, numune ve teknik destek.',
           'Project-based commercial proposals, samples and technical support in curtains, wallcoverings and motorised systems for interior design offices, architecture offices and luxury residential projects.'),
    'cta1': T('Tanışma Görüşmesi Planlayın', 'Plan an Introductory Meeting'),
    'cta2': T('Ticari avantajlar', 'Commercial benefits'),
    'note': T('Kısa bir tanışma görüşmesi · Ofisimizde, firmanızda ya da online', 'A short introductory meeting · At our office, yours or online'),
    'scroll': T('Aşağı kaydırın', 'Scroll down'),
}

MANIFEST = {
    'k': T('Manifesto', 'Manifesto'),
    'h': T('Bir Tedarikçiden Daha Fazlası.', 'More Than a Supplier.'),
    'p': [T('Mimari projelerde estetik, işlevsellik ve uygulama kalitesi birbirinden ayrılmaz. Tasarım aşamasından son montaja kadar profesyonellerin yanında, her projeye özel çözümler geliştiriyoruz.',
            'In architectural projects, aesthetics, function and installation quality are inseparable. From the design stage to the final installation we work beside professionals, developing solutions specific to each project.')],
    'img1': 'projeler/greenland-villalari-bgc-evi/merdiven',
    'alt1': T('Greenland Villaları’nda avizeli merdiven boşluğunda dalga dikişli fon perde', 'Wave curtains in a stairwell with pendant lights at Greenland Villas'),
    'img2': 'projeler/beykasri-konaklari-mb-evi/pile-tul',
    'alt2': T('Beykasrı Konakları’nda pileli fon perde ve tülün kumaş detayı', 'Fabric detail of a pleated drape and sheer at Beykasrı Konakları'),
    'cap': T('Greenland Villaları · Beykasrı Konakları', 'Greenland Villas · Beykasrı Konakları'),
}

ADV = {
    'k': T('Ticari avantajlar', 'Commercial benefits'),
    'h': T('İç mimarlar, mimarlık ofisleri ve lüks konut projeleri için.', 'For interior designers, architecture offices and luxury residential projects.'),
    'main': [
        (T('Projeye Özel Fiyatlandırma', 'Project-Based Pricing'),
         T('İş ortaklarına yönelik proje bazlı ticari teklif seçenekleri.', 'Project-based commercial proposals for our partners.')),
        (T('Numune Desteği', 'Sample Support'),
         T('Malzeme ve kumaş seçim süreçlerinde profesyonel numune desteği.', 'Professional sample support while materials and fabrics are being selected.')),
        (T('Teknik Danışmanlık', 'Technical Consultancy'),
         T('Mekanizma, montaj detayı, motorlu sistem ve mimari uyumluluk konusunda danışmanlık.', 'Advice on mechanisms, installation details, motorised systems and architectural compatibility.')),
        (T('Proje Koordinasyonu', 'Project Coordination'),
         T('Tekliften uygulamaya kadar iş ortağıyla koordineli süreç yönetimi.', 'Process management coordinated with our partner, from proposal to installation.')),
    ],
    'more': [T('Premium koleksiyonlar', 'Premium collections'), T('Yerinde keşif ve ölçü', 'On-site survey and measuring'),
             T('Özel üretim ve kendi ekibimizle montaj', 'Custom production, installed by our own team'), T('Satış sonrası destek', 'After-sales support')],
}

SECTORS = {
    'k': T('Çözüm ortaklığı alanları', 'Partnership areas'),
    'h': T('Kimlerle çalışıyoruz?', 'Who we work with'),
    'cta': T('Görüşme planlayın', 'Plan a meeting'),
    'items': [
        ('ic-mimarlik', T('İç Mimarlık ve Mimarlık Ofisleri', 'Interior Design and Architecture Offices'),
         T('Tasarım konseptinize uygun perde, duvar kağıdı ve mekanizma seçimi.', 'Curtains, wallcoverings and mechanisms chosen to fit your concept.')),
        ('villa', T('Villa ve Rezidans Projeleri', 'Villa and Residence Projects'),
         T('Tek villadan çok birimli konut projelerine kadar ölçü, üretim ve montaj.', 'Measuring, production and installation, from a single villa to multi-unit residences.')),
        ('gayrimenkul', T('Lüks Gayrimenkul Danışmanları', 'Luxury Real Estate Advisers'),
         T('Yönlendirdiğiniz yeni konut sahiplerine ölçüden montaja eşlik.', 'We accompany the new homeowners you refer from measuring to installation.')),
        ('mobilya', T('Premium Mobilya Firmaları', 'Premium Furniture Companies'),
         T('Mobilya koleksiyonuyla birlikte değerlendirilen kumaş ve tonlar.', 'Fabrics and tones considered together with the furniture collection.')),
        ('akilli-ev', T('Akıllı Ev Sistemleri', 'Smart Home Systems'),
         T('Teknik uyumluluk değerlendirmesiyle motorlu perde çözümleri.', 'Motorised curtain solutions with a technical compatibility review.')),
    ],
}

PORTFOLIO = {
    'k': T('Proje portföyü', 'Project portfolio'),
    'h': T('Mimariyle Bütünleşen Uygulamalar.', 'Installations at One with the Architecture.'),
    'p': T('Aşağıdaki projelerin tamamı Bey Perde uygulamasıdır; fotoğraflar uygulamalardan.',
           'All of the projects below were installed by Bey Perde; the photographs are from the installations.'),
    'slugs': ['ormankoy', 'greenland-villalari-bgc-evi', 'korupark-konaklari-pg-villa', 'beykoz-fd-villa', 'sile-fy-villa', 'omerli-fy-villa'],
    'type_villa': T('Villa', 'Villa'),
    'type_home': T('Konut', 'Residence'),
    'l_loc': T('Lokasyon', 'Location'),
    'l_type': T('Proje türü', 'Project type'),
    'l_sol': T('Uygulanan çözümler', 'Solutions'),
    'more': T('Projeyi inceleyin', 'View the project'),
    'all': T('Tüm projeler', 'All projects'),
}

COLLECTIONS = {
    'k': T('Koleksiyonlar', 'Collections'),
    'h': T('Projeye göre seçilen malzemeler.', 'Materials chosen for the project.'),
    'hint': T('Kaydırarak inceleyin', 'Scroll to explore'),
    'items': [
        (T('Tül perde', 'Sheer curtains'), T('Işığı süzen, keten ve file dokular', 'Light-filtering linen and voile textures'), 'urunler/perde/tul-perde', 'tul-perde'),
        (T('Fon perde', 'Drapes'), T('Pileli, dalga ve klasik dikişler', 'Pleated, wave and classic headings'), 'urunler/perde/fon-perde', 'fon-perde'),
        (T('Motorlu perde sistemleri', 'Motorised systems'), T('Kumanda ya da telefonla kontrol', 'Controlled by remote or phone'), 'urunler/perde/motorlu-perde', 'urunler/motorlu-perde-1'),
        (T('Ahşap jaluzi', 'Wooden blinds'), T('Kanat açısı ayarlanan doğal ahşap', 'Natural wood with adjustable slats'), 'urunler/perde/jaluzi-perde', 'urunler/jaluzi-perde/ceviz'),
        (T('Mekanizmalı perde', 'Mechanised blinds'), T('Stor, katlamalı, plise ve dikey', 'Roller, Roman, pleated and vertical'), 'urunler/perde/katlamali-perde', 'urunler/katlamali-perde/kenar-bantli-pencere'),
        (T('Duvar kağıdı', 'Wallcoverings'), T('Vinil, non-woven ve kumaş baskılı', 'Vinyl, non-woven and fabric-printed'), 'urunler/duvar-kagidi', 'urunler/duvar-kagidi-3'),
        (T('Dekoratif halı', 'Decorative rugs'), T('Doğal lifli sisal halılar', 'Natural-fibre sisal rugs'), 'urunler/hali', 'urunler/hali-kapak'),
    ],
}

PROCESS = {
    'k': T('İş ortaklığı süreci', 'How we work together'),
    'h': T('Birlikte Tasarlayalım.', 'Let’s Design Together.'),
    'steps': [
        (T('Tanışma', 'Introduction'), T('Firmanızı ve proje yaklaşımınızı tanımak için bir görüşme gerçekleştiriyoruz.', 'We meet to get to know your firm and your approach to projects.')),
        (T('Proje Değerlendirmesi', 'Project Review'), T('Mimari konsepti, ihtiyaçları ve uygun malzeme seçeneklerini birlikte değerlendiriyoruz.', 'We review the architectural concept, requirements and suitable material options together.')),
        (T('Teklif ve Planlama', 'Proposal and Planning'), T('Projeye özel teklif, numune ve uygulama detaylarını belirliyoruz.', 'We define the project-specific proposal, samples and installation details.')),
        (T('Uygulama', 'Installation'), T('Üretim, montaj ve sonrası destek süreçlerini koordineli biçimde yürütüyoruz.', 'We carry out production, installation and after-sales support in a coordinated way.')),
    ],
}

PRIVATE = {
    'k': 'BEYPERDE PRIVATE DESIGN',
    'h': T('Müşterilerinize Özel Bir Tasarım Deneyimi.', 'A Private Design Experience for Your Clients.'),
    'p': T('Yönlendirdiğiniz müşterilere kumaş seçiminden montaja kadar kişiye özel bir süreç.',
           'A personal process from fabric selection to installation for the clients you refer.'),
    'items': [T('Kişiye özel tasarım danışmanlığı', 'Personal design consultancy'),
              T('Evde kumaş seçimi', 'Fabric selection at home'),
              T('Villa ve rezidans uygulamaları', 'Villa and residence installations'),
              T('Yerinde ölçü ve keşif', 'On-site measuring and survey'),
              T('Uçtan uca perde çözümleri', 'End-to-end curtain solutions')],
    'img': 'projeler/sile-akcekese/tutucu-detay',
    'alt': T('Ahşap boncuklu tutucular ve çizgili keten kumaş', 'Wooden bead holdbacks and striped linen fabric'),
    'cta': T('Görüşme planlayın', 'Plan a meeting'),
}

FORM = {
    'k': T('Tanışma randevusu', 'Introductory meeting'),
    'h': T('Birlikte Yeni Projeler Hayata Geçirelim.', 'Let’s Bring New Projects to Life Together.'),
    'p': T('Koleksiyonlarımızı ve iş ortaklığı modelimizi kısa bir görüşmede paylaşalım. Dört bilgi yeterli; size uygun gün ve saat için biz dönüş yapıyoruz.',
           'Let us share our collections and partnership model in a short meeting. Four details are enough; we will get back to you to arrange a suitable day and time.'),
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
    'gorusme': T('Tercih edilen görüşme şekli', 'Preferred meeting type'),
    'gorusmeler': [('ofis', T('Ofisimizde yüz yüze görüşme', 'In person at our office')),
                   ('firma', T('Firmanızda yüz yüze görüşme', 'In person at your office')),
                   ('online', T('Online görüşme', 'Online meeting'))],
    'not': T('Notunuz', 'Your note'),
    'not_ph': T('Proje türü, takvim ya da özellikle konuşmak istedikleriniz', 'Project type, timeline or anything you would like to discuss'),
    'opt': T('isteğe bağlı', 'optional'),
    'consent': T('Bilgilerimin görüşme planlaması amacıyla işlenmesine ilişkin {link} okudum.', 'I have read the {link} on processing my details to arrange the meeting.'),
    'consent_link': T('KVKK aydınlatma metnini', 'privacy notice (KVKK)'),
    'send': T('Tanışma Görüşmesi Planlayın', 'Plan an Introductory Meeting'),
    'sticky': T('Tanışma Görüşmesi Planlayın', 'Plan an Introductory Meeting'),
    'hdr_cta': T('Görüşme Planlayın', 'Plan a Meeting'),
    'bar_b': T('Beyperde Pro Partner', 'Beyperde Pro Partner'),
    'bar_s': T('Mimarlar, iç mimarlar ve proje firmaları için tanışma görüşmesi.', 'Introductory meetings for architects, interior designers and project firms.'),
    'sending': T('Gönderiliyor…', 'Sending…'),
    'ok': T('İlginiz için teşekkür ederiz. Beyperde Pro Partner ekibi görüşme planlaması için sizinle iletişime geçecektir.',
            'Thank you for your interest. The Beyperde Pro Partner team will contact you to arrange the meeting.'),
    'err_required': T('Bu alan gerekli.', 'This field is required.'),
    'err_name': T('Lütfen adınızı ve soyadınızı yazın.', 'Please enter your full name.'),
    'err_firma': T('Lütfen firma adını yazın.', 'Please enter the company name.'),
    'err_email': T('Geçerli bir e-posta adresi yazın.', 'Enter a valid email address.'),
    'err_phone': T('Geçerli bir telefon numarası yazın.', 'Enter a valid phone number.'),
    'err_select': T('Lütfen bir seçenek belirleyin.', 'Please choose an option.'),
    'err_consent': T('Devam etmek için aydınlatma metnini onaylayın.', 'Please confirm you have read the privacy notice.'),
    'err_summary': T('Lütfen işaretli alanları kontrol edin.', 'Please check the highlighted fields.'),
    'err_unconfigured': T('Başvuru sistemi şu anda kurulum aşamasında; formunuz kaydedilmedi. Lütfen bizi telefonla ya da WhatsApp üzerinden arayın.',
                          'The application system is still being set up, so your form was not saved. Please call us or message us on WhatsApp.'),
    'err_server': T('Formunuz şu anda gönderilemedi. Lütfen biraz sonra tekrar deneyin ya da bizi arayın.', 'Your form could not be sent right now. Please try again shortly or call us.'),
    'err_rate': T('Kısa sürede çok fazla deneme yapıldı. Lütfen birkaç dakika sonra tekrar deneyin.', 'Too many attempts in a short time. Please try again in a few minutes.'),
    'err_network': T('Bağlantı kurulamadı. İnternet bağlantınızı kontrol edip tekrar deneyin.', 'Could not connect. Check your connection and try again.'),
    'alt_contact': T('Doğrudan ulaşmak isterseniz', 'Prefer to reach us directly?'),
    'wa_text': T('Merhaba, Beyperde Pro Partner iş ortaklığı hakkında görüşmek istiyorum.', 'Hello, I would like to talk about the Beyperde Pro Partner programme.'),
    'office': T('Randevulu ofis · Çekmeköy, İstanbul', 'Office by appointment · Çekmeköy, Istanbul'),
}

FOOT_LINK = T('Pro Partner', 'Pro Partner')
