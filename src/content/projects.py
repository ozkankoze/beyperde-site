# -*- coding: utf-8 -*-
"""Bey Perde'nin gönderdiği fotoğraflarla eklenen projeler.

Metinler yalnızca fotoğraflarda görüneni anlatır; tarih, ölçü ya da müşteri bilgisi eklenmemiştir.
"""


def T(tr, en, ar):
    return {'tr': tr, 'en': en, 'ar': ar}


AKCEKESE = {
    'slug': 'sile-akcekese',
    'hero': 'projeler/sile-akcekese/salon-yemek',
    'products': ['tul-perde', 'fon-perde', 'jaluzi-perde', 'perde-aksesuarlari', 'sisal'],
    'location': T('Akçekese, Şile, İstanbul', 'Akçekese, Şile, Istanbul', 'أكتشه كيسه، شيله، إسطنبول'),
    'h1': T('Şile Akçekese Projesi', 'Şile Akçekese Project', 'مشروع أكتشه كيسه في شيله'),
    'lead': T('Bahçeye bakan geniş pencerelerde keten dokulu tül ve fon perdeler, ahşap boncuklu tutucular, ahşap jaluzi ve evin farklı odalarında sisal halılar.',
              'Linen-textured sheers and drapes on wide garden windows, wooden bead holdbacks, a wooden Venetian blind and sisal rugs in several rooms of the house.',
              'تول وستائر بملمس الكتان على نوافذ واسعة مطلة على الحديقة، ومشابك من حبات خشبية، وجالوزي خشبي، وسجاد سيزال في عدة غرف من البيت.'),
    'h2': T('Doğal dokular, sakin tonlar', 'Natural textures, quiet tones', 'ملامس طبيعية وألوان هادئة'),
    'intro': T('Bu evde perde, halı ve aksesuarları aynı doğal doku ailesinden seçtik: keten görünümlü tüller, ince çizgili fon perdeler, ahşap tutucular ve hasır dokulu sisal halılar. Aşağıdaki fotoğraflar uygulamadan.',
               'In this house we chose the curtains, rugs and accessories from the same family of natural textures: linen-look sheers, finely striped drapes, wooden holdbacks and woven sisal rugs. The photographs below are from the installation.',
               'في هذا البيت اخترنا الستائر والسجاد والإكسسوارات من عائلة الملامس الطبيعية نفسها: تول بمظهر الكتان، وستائر بخطوط رفيعة، ومشابك خشبية، وسجاد سيزال منسوج. الصور أدناه من التنفيذ.'),
    'groups': [
        {'h': T('Tül ve fon perdeler', 'Sheers and drapes', 'التول والستائر'),
         'p': T('Salon ve yemek alanındaki geniş pencerelerde tavan rayına pileli dikilmiş fon perdeler ve yere kadar inen keten dokulu tüller.',
                'Pleated drapes on ceiling tracks and floor-length linen-textured sheers on the wide windows of the living and dining area.',
                'ستائر بطيات على سكك السقف وتول بملمس الكتان يصل إلى الأرض على النوافذ الواسعة في منطقة المعيشة والطعام.'),
         'items': [
             ('salon-yemek', T('Salon ve yemek alanı; pencerelerde tül ve fon perdeler', 'Living and dining area, with sheers and drapes on the windows', 'منطقة المعيشة والطعام، مع التول والستائر على النوافذ')),
             ('salon-tul-fon', T('Ahşap tutucuyla toplanmış fon perde ve arkasında boydan boya tül', 'A drape gathered with a wooden holdback, a full-width sheer behind it', 'ستارة مجموعة بمشبك خشبي وخلفها تول بعرض الجدار')),
             ('pile-detay', T('Tavan rayında pileli fon perde ve tülün yakından görünümü', 'Close-up of the pleated drape and sheer on the ceiling track', 'لقطة قريبة للستارة ذات الطيات والتول على سكة السقف')),
             ('keten-tul-bahce', T('Bahçeye bakan pencerede keten dokulu tül', 'Linen-textured sheer on a window facing the garden', 'تول بملمس الكتان على نافذة مطلة على الحديقة')),
             ('pencere-tul', T('Koyu renk ray üzerinde yere kadar inen tül', 'Floor-length sheer on a dark track', 'تول يصل إلى الأرض على سكة داكنة')),
         ]},
        {'h': T('Ahşap tutucular', 'Wooden holdbacks', 'المشابك الخشبية'),
         'p': T('Fon perdeleri toplamak için ahşap boncuklardan yapılmış tutucular kullandık; ince çizgili keten kumaşla aynı doğal tonda.',
                'We gathered the drapes with holdbacks made of wooden beads, in the same natural tone as the finely striped linen.',
                'استخدمنا لجمع الستائر مشابك مصنوعة من حبات خشبية، بنفس الدرجة الطبيعية للكتان ذي الخطوط الرفيعة.'),
         'items': [
             ('ahsap-tutucu', T('İnce çizgili keten fon perdede ahşap boncuklu tutucu', 'Wooden bead holdback on a finely striped linen drape', 'مشبك بحبات خشبية على ستارة كتان بخطوط رفيعة')),
             ('tutucu-detay', T('Ahşap boncuklu tutucular ve çizgili keten kumaş', 'Wooden bead holdbacks and striped linen fabric', 'مشابك بحبات خشبية وقماش كتان مخطط')),
         ]},
        {'h': T('Ahşap jaluzi', 'Wooden venetian blind', 'جالوزي خشبي'),
         'p': T('Bir pencerede, kutu içine monte edilmiş bal tonunda ahşap jaluzi.',
                'On one window, a honey-toned wooden venetian blind fitted inside a box pelmet.',
                'على إحدى النوافذ جالوزي خشبي بلون العسل مركّب داخل علبة.'),
         'items': [
             ('ahsap-jaluzi', T('Kutu içine monte edilmiş bal tonunda ahşap jaluzi', 'Honey-toned wooden venetian blind fitted inside a box pelmet', 'جالوزي خشبي بلون العسل مركّب داخل علبة')),
         ]},
        {'h': T('Sisal halılar', 'Sisal rugs', 'سجاد السيزال'),
         'p': T('Yatak odasında kenarı şeritli dikdörtgen, mutfakta yuvarlak sisal halılar.',
                'A rectangular sisal rug with a bound border in the bedroom, and round sisal rugs in the kitchen.',
                'سجادة سيزال مستطيلة بحافة مطوّقة في غرفة النوم، وسجاد سيزال دائري في المطبخ.'),
         'items': [
             ('yatak-odasi-sisal', T('Yatak odasında kenarı şeritli sisal halı', 'Sisal rug with a bound border in the bedroom', 'سجادة سيزال بحافة مطوّقة في غرفة النوم')),
             ('mutfak-yuvarlak-sisal', T('Yeşil dolaplı mutfakta yuvarlak sisal halı', 'Round sisal rug in a kitchen with green cabinets', 'سجادة سيزال دائرية في مطبخ بخزائن خضراء')),
             ('mutfak-sisal-genel', T('Mutfağın ortasında yuvarlak sisal halı', 'Round sisal rug in the middle of the kitchen', 'سجادة سيزال دائرية في وسط المطبخ')),
         ]},
    ],
}



def T2(tr, en):
    return T(tr, en, en)


SUADIYE = {
    'slug': 'suadiye',
    'short': 'Suadiye',
    'hero': 'projeler/suadiye/jaluzi-bahce',
    'products': ['jaluzi-perde', 'motorlu-jaluzi'],
    'location': T2('Suadiye, Kadıköy, İstanbul', 'Suadiye, Kadıköy, Istanbul'),
    'h1': T2('İ.U Suadiye Evi', 'İ.U Suadiye House'),
    'title_tail': T2('Motorlu Ahşap Jaluzi', 'Motorised Wooden Blinds'),
    'lead': T2('Bahçeye açılan boydan boya camlarda krem renkli, motorlu ahşap jaluziler. Tüm cephe tek kumandayla açılıp kapanıyor.',
               'Cream motorised wooden blinds across floor-to-ceiling garden windows. The whole façade opens and closes from a single remote.'),
    'h2': T2('Bahçe tarafında tek tuşla konfor', 'One-touch comfort on the garden side'),
    'intro': T2('Salonun bahçeye bakan cephesi boydan boya camlardan oluşuyor. Bu kadar geniş bir yüzeyde jaluzileri tek tek elle açıp kapatmak zahmetli olurdu; motorlu sistem sayesinde ev sahibi koltuğundan kalkmadan, tek kumandayla bütün cepheyi açıyor, kapatıyor ya da kanatların açısını ayarlıyor. Sabah bahçe ışığını içeri almak, öğleden sonra güneşi kırmak ya da akşam mahremiyeti sağlamak birkaç saniye sürüyor. Aşağıdaki videoda sistemi kumandayla çalışırken görebilirsiniz.',
                'The living room\'s garden façade is glazed from floor to ceiling. Opening and closing blinds by hand across such a wide surface would be a chore; with the motorised system the owner opens, closes or tilts the whole façade from a single remote without getting up. Letting the garden light in each morning, softening the afternoon sun or closing up for privacy in the evening takes a few seconds. The video below shows the system running from the remote.'),
    'video': {'src': '/video/projeler/suadiye-motorlu-jaluzi.mp4', 'poster': 'projeler/suadiye/video-kapak',
              'h': T2('Kumandayla çalışırken', 'Running from the remote'),
              'p': T2('Bahçe cephesindeki jaluziler tek kumandayla birlikte iniyor, kalkıyor ve kanat açısı ayarlanıyor.',
                      'The garden-side blinds lower, rise and tilt together from one remote.')},
    'groups': [
        {'h': T2('Bahçe cephesinde motorlu ahşap jaluzi', 'Motorised wooden blinds on the garden façade'),
         'p': T2('Krem tonlu geniş ahşap lameller, şerit merdivenlerle birlikte salonun klasik çizgisine uyuyor. Motor ve mekanizma üst kasanın içinde, göz önünde değil.',
                 'Wide cream wooden slats with tape ladders suit the room\'s classic lines. The motor and mechanism sit inside the head rail, out of sight.'),
         'items': [
             ('jaluzi-bahce', T2('Bahçeye bakan camlarda kanatları açık krem ahşap jaluzi', 'Cream wooden blinds with tilted slats on the garden windows')),
             ('salon-jaluzi', T2('Salon cephesi boyunca uzanan motorlu jaluziler', 'Motorised blinds running the length of the living room')),
             ('jaluzi-detay', T2('Şerit merdivenli ahşap lameller ve üst mekanizma', 'Wooden slats with tape ladders and the head rail')),
         ]},
    ],
}

YENIBOSNA = {
    'slug': 'yenibosna',
    'short': 'Yenibosna',
    'hero': 'projeler/yenibosna/salon-tul-fon',
    'products': ['tul-perde', 'fon-perde', 'rustik-perde', 'dikey-perde'],
    'location': T2('Yenibosna, Bahçelievler, İstanbul', 'Yenibosna, Bahçelievler, Istanbul'),
    'h1': T2('Yenibosna S.Ş Evi', 'Yenibosna S.Ş House'),
    'title_tail': T2('Tül, Fon, Rustik ve Duvar Kağıdı', 'Sheers, Drapes, Poles and Wallpaper'),
    'lead': T2('Salondan çocuk odasına, oturma odasından mutfağa kadar bütün ev: tavandan yere tül ve fon perdeler, mermer başlıklı rustikler, dikey perde ve üç farklı duvar kağıdı.',
               'The whole house, from the living room to the children\'s room and the kitchen: floor-to-ceiling sheers and drapes, marble-finial poles, a vertical blind and three different wallpapers.'),
    'h2': T2('Her odaya kendi karakteri', 'A character for every room'),
    'intro': T2('Bu evde her odayı kendi kullanımına göre ele aldık: salonda saten dokulu fonlarda deri biye, yatak odalarında astarlı fonlar ve mermer başlıklı rustikler, çocuk odasında yumuşak tonlar, mutfakta kolay kullanılan dikey perde. Duvarlarda kemerli nişlerin içine dokulu, çiçekli ve gezegen desenli duvar kağıtları uyguladık. Aşağıda odalara göre ayrılmış fotoğraflar ve dikiş detayları var.',
                'We treated each room according to how it is used: leather piping on satin-textured drapes in the living room, lined drapes and marble-finial poles in the bedrooms, soft tones in the children\'s room and an easy vertical blind in the kitchen. Inside arched niches we hung textured, blossom and planet wallpapers. Below are the photos by room, followed by the stitching details.'),
    'groups': [
        {'h': T2('Salon', 'Living room'),
         'p': T2('Tavana gömülü raydan yere kadar inen tül ve saten dokulu fon perdeler. Fonların ön kenarında koyu deri biye var; duvardaki kemerli nişlerde dokulu duvar kağıdı.',
                 'Sheers and satin-textured drapes falling from a recessed ceiling track to the floor. The drapes carry a dark leather piping on the leading edge; the arched niches on the wall are lined with textured wallpaper.'),
         'items': [
             ('salon-tul-fon', T2('Salonda tavandan yere tül ve saten dokulu fon perde', 'Floor-to-ceiling sheer and satin-textured drapes in the living room')),
             ('salon-fon', T2('Kapalı haliyle boydan boya fon perde', 'Full-width drapes, drawn closed')),
             ('salon-biye-ust', T2('Fonun ön kenarındaki deri biye ve arkadaki tül', 'Leather piping on the drape\'s edge, with the sheer behind')),
             ('salon-kemer-duvar-kagidi', T2('Kemerli nişlerde dokulu duvar kağıdı', 'Textured wallpaper inside arched niches')),
         ]},
        {'h': T2('Oturma odası', 'Sitting room'),
         'p': T2('Siyah rustik boruda keten görünümlü fon ve çizgili tül. Fonun alt kısmında işleme detayı var.',
                 'A linen-look drape and a striped sheer on a black pole. The lower part of the drape is embroidered.'),
         'items': [
             ('oturma-tul-fon', T2('Siyah rustik boruda keten görünümlü fon ve tül', 'Linen-look drape and sheer on a black pole')),
             ('oturma-genel', T2('Oturma odasında pencere boyunca tül ve fon', 'Sheer and drape across the sitting room window')),
             ('dokulu-tul', T2('Tavan rayında iri dokulu tül', 'A coarse-weave sheer on a ceiling track')),
         ]},
        {'h': T2('Yatak odaları', 'Bedrooms'),
         'p': T2('Mermer top başlıklı rustik borularda astarlı fon perdeler ve beyaz tül. Yatak başındaki kemerli nişlerde ışıklı, çiçekli duvar kağıdı.',
                 'Lined drapes and white sheers on poles with marble ball finials. Backlit blossom wallpaper inside the arched niches behind the bed.'),
         'items': [
             ('yatak-genel', T2('Balkon kapısında tül ve fon perde', 'Sheer and drapes at the balcony door')),
             ('yatak-cift-pencere', T2('İki pencerede aynı düzende tül ve fon', 'Matching sheers and drapes on two windows')),
             ('yatak-fon-tul', T2('Işıklı raf yanında tül ve fon perde', 'Sheer and drape beside lit shelving')),
             ('yatak-koyu-fon', T2('Tavan rayında yere kadar koyu fon perde', 'A dark floor-length drape on a ceiling track')),
             ('yatak-pencere', T2('Mermer başlıklı rustikte tül ve fon', 'Sheer and drape on a marble-finial pole')),
             ('yatak-masa', T2('Çalışma masası yanındaki pencere', 'The window beside the desk')),
             ('cicekli-kemerler', T2('Yatak başında ışıklı kemerlerde çiçekli duvar kağıdı', 'Backlit arches with blossom wallpaper behind the bed')),
             ('cicekli-detay', T2('Çiçekli duvar kağıdının yakından görünümü', 'Close-up of the blossom wallpaper')),
         ]},
        {'h': T2('Çocuk odası', 'Children\'s room'),
         'p': T2('Örgü top başlıklı rustikte gri fon ve beyaz tül. Çalışma masalarının üstündeki kemerli nişlerde gezegen desenli duvar kağıdı.',
                 'A grey drape and white sheer on a pole with a knitted ball finial. Planet wallpaper inside the arched niches above the desks.'),
         'items': [
             ('cocuk-perde', T2('Çocuk odasında gri fon ve tül', 'Grey drape and sheer in the children\'s room')),
             ('cocuk-gezegen-duvar', T2('Çalışma köşelerinde gezegen desenli duvar kağıdı', 'Planet wallpaper above the desks')),
             ('orgu-top-rustik', T2('Örgü top başlıklı rustik ve gri fon', 'Knitted ball finial and grey drape')),
         ]},
        {'h': T2('Mutfak', 'Kitchen'),
         'p': T2('Bahçeye bakan mutfak penceresinde dikey perde; lameller döndürülerek ışık ayarlanıyor.',
                 'A vertical blind on the kitchen window facing the garden; the slats turn to control the light.'),
         'items': [
             ('mutfak-dikey', T2('Mutfakta bahçeye bakan pencerede dikey perde', 'Vertical blind on the kitchen window facing the garden')),
         ]},
        {'h': T2('Dikiş detayları', 'Stitching details'),
         'p': T2('Astarlı perde dikişinde kullandığımız gizli dikiş: astar ile kumaş kenarda dikiş izi görünmeden birleşiyor. Özelleştirilmiş fon perdelerde kullandığımız deri biye detayı ise fonun ön kenarını belirginleştiriyor.',
                 'The concealed stitch we use on lined curtains: lining and face fabric meet at the edge with no visible stitching. The leather piping we use on bespoke drapes defines the leading edge.'),
         'items': [
             ('astar-gizli-dikis', T2('Astarlı perde dikişinde gizli dikiş detayı', 'Concealed stitching on a lined curtain')),
             ('astar-kenar', T2('Astar ve kumaşın kenarda birleşimi', 'Where the lining meets the face fabric')),
             ('biye-detay', T2('Özelleştirilmiş fon perdede deri biye detayı', 'Leather piping on a bespoke drape')),
             ('salon-saten-biye', T2('Deri biyeli fon ve arkasında tül', 'A leather-piped drape with the sheer behind')),
             ('mermer-top-rustik', T2('Mermer top başlıklı rustik ve astarlı fon', 'Marble ball finial and lined drape')),
             ('mermer-top-pile', T2('Rustikte düzenli pileler', 'Even pleats on the pole')),
         ]},
    ],
}

ALEMDAG = {
    'slug': 'alemdag',
    'short': 'Alemdağ',
    'hero': 'projeler/alemdag/koltuk-duvari',
    'products': ['tul-perde', 'fon-perde', 'rustik-perde', 'rensolar', 'perde-aksesuarlari'],
    'location': T2('Alemdağ, Çekmeköy, İstanbul', 'Alemdağ, Çekmeköy, Istanbul'),
    'h1': T2('M.Y Alemdağ Evi', 'M.Y Alemdağ House'),
    'title_tail': T2('Giydirme ile Planlanan Salon', 'A Living Room Planned with a Visual'),
    'lead': T2('Mavi saten fon, püsküllü asimetrik kesim, işlemeli tül ve pirinç rustikler. Uygulamadan önce müşteriye giydirme görseliyle gösterildi.',
               'Blue satin drapes with a tasselled asymmetric cut, embroidered sheers and brass poles, shown to the client as a visual before installation.'),
    'h2': T2('Önce giydirme, sonra uygulama', 'First the visual, then the installation'),
    'intro': T2('Müşterimiz salonundaki klasik mobilyalara uyacak, gösterişli ama ağır durmayan bir perde istiyordu ve kararını vermeden önce sonucu görmek istedi. İhtiyacını dinleyip kumaş, püskül ve rustik seçeneklerini giydirme görselleri üzerinde birlikte değerlendirdik. Onaylanan görsele göre diktiğimiz perdeler, uygulamada giydirmeye en yakın sonucu verdi. Aşağıda giydirme görselini ve uygulamayı yan yana görebilirsiniz.',
                'The client wanted curtains that would suit the classic furniture in the living room, rich but not heavy, and wanted to see the result before deciding. We listened, then reviewed fabric, tassel and pole options together on visuals. The curtains we made to the approved visual came out as close to it as possible. Below you can see the visual and the installation side by side.'),
    'groups': [
        {'natural': True, 'h': T2('Giydirme ve uygulama', 'The visual and the installation'),
         'p': T2('Solda müşteriyle birlikte seçtiğimiz giydirme görseli, sağda uygulamanın kendisi. Asimetrik kesim, püsküllü kenar ve pirinç tutucu görseldeki gibi uygulandı.',
                 'On the left the visual we chose together with the client, on the right the installation. The asymmetric cut, tasselled edge and brass holdback were made as in the visual.'),
         'items': [
             ('giydirme-uygulama', T2('Giydirme görseli (solda) ve uygulama (sağda)', 'The visual (left) and the installation (right)')),
             ('giydirme-secenekler', T2('Müşteriye sunulan giydirme seçenekleri ve detaylar', 'Visual options and details shown to the client')),
         ]},
        {'h': T2('Salon', 'Living room'),
         'p': T2('Koltuk duvarındaki geniş pencerede iki yanda mavi saten fon, ortada işlemeli tül. Fonlar pirinç tutucularla toplanıyor.',
                 'On the wide window behind the sofa, blue satin drapes on each side and an embroidered sheer in the middle, gathered with brass holdbacks.'),
         'items': [
             ('koltuk-duvari', T2('Koltuk duvarında mavi saten fon ve işlemeli tül', 'Blue satin drapes and embroidered sheer behind the sofa')),
             ('salon-genel', T2('Salonun genel görünümü', 'The living room')),
             ('koltuk-duvari-2', T2('Pencerenin iki yanında asimetrik fonlar', 'Asymmetric drapes on both sides of the window')),
             ('pencere-bitki', T2('Asimetrik fon ve tülün üst kısmı', 'The top of the asymmetric drape and sheer')),
         ]},
        {'h': T2('Balkon kapısı', 'Balcony door'),
         'p': T2('Balkon kapısında iki ayrı rustikte karşılıklı fonlar ve kenarı dalgalı işlemeli tül.',
                 'At the balcony door, facing drapes on two poles and an embroidered sheer with a scalloped heading.'),
         'items': [
             ('balkon-kapisi', T2('Balkon kapısında karşılıklı fonlar ve işlemeli tül', 'Facing drapes and embroidered sheer at the balcony door')),
             ('balkon-kapisi-yakin', T2('Püsküllü kenarlar ve pirinç tutucular', 'Tasselled edges and brass holdbacks')),
         ]},
        {'h': T2('Detaylar', 'Details'),
         'p': T2('Fonun eğik kesilen kenarında boncuklu püskül şerit, oluklu pirinç rustik boru ve aynı desende tutucu.',
                 'A beaded tassel trim on the drape\'s angled edge, a fluted brass pole and a matching holdback.'),
         'items': [
             ('asimetrik-fon', T2('Klima yanındaki pencerede asimetrik fon', 'Asymmetric drape beside the air conditioner')),
             ('asimetrik-sag', T2('Sağ kanatta asimetrik fon ve tutucu', 'Asymmetric drape and holdback on the right')),
             ('puskul-detay', T2('Boncuklu püskül şerit ve pirinç tutucu', 'Beaded tassel trim and brass holdback')),
             ('tutucu-detay', T2('Pirinç tutucunun yakından görünümü', 'Close-up of the brass holdback')),
             ('rustik-halka', T2('Oluklu pirinç rustik ve halkalar', 'Fluted brass pole and rings')),
         ]},
    ],
}

AKCEKESE['short'] = 'Akçekese'


ORMANKOY = {
    'slug': 'ormankoy', 'short': 'Ormanköy',
    'hero': 'projeler/ormankoy/salon-plicell',
    'products': ['plicell-perde', 'motorlu-perde', 'stor-perde', 'jaluzi-perde', 'tul-perde', 'fon-perde', 'rustik-perde', 'rensolar'],
    'location': T2('Ormanköy, Çekmeköy, İstanbul', 'Ormanköy, Çekmeköy, Istanbul'),
    'h1': T2('Ormanköy K.T Evi', 'Ormanköy K.T House'),
    'title_tail': T2('Tavan Plicell ve Motorlu Stor', 'Roof Pleated and Motorised Blinds'),
    'lead': T2('Eğimli tavan camlarında motorlu plicell, yüksek camlarda motorlu storlar, eğimli çapraz ahşap jaluzi, mermer renso ve rustik takımları.',
               'Motorised pleated blinds on sloping roof glazing, motorised roller blinds on tall windows, an angled wooden Venetian blind, and marble holdbacks and poles.'),
    'h2': T2('Ulaşılması zor camlara çözüm', 'Answers for hard-to-reach glazing'),
    'intro': T2('Bu evin salonu çift yükseklikte; tavanın bir bölümü eğimli camlardan oluşuyor. Eğimli tavan camlarına motorlu plicell taktık; '
                'perdeler cama paralel çalışıyor ve kumandayla açılıp kapanıyor. Yüksek boyutlu camlarda motorlu storlar, eğimli bir pencerede çapraz ahşap jaluzi kullandık. '
                'Tül ve fon perdeleri mermer top başlıklı siyah rustiklere astık ve mermer rensolarla topladık. Aşağıdaki videoda sistemler çalışırken görülüyor.',
                'The living room is double height and part of the roof is sloping glass. We fitted motorised pleated blinds to the roof glazing; they run parallel to the glass and open by remote. '
                'Motorised roller blinds cover the tall windows and an angled wooden Venetian blind fits a sloping window. Sheers and drapes hang from black poles with marble ball finials and are gathered with marble rensos. The video below shows the systems running.'),
    'video': {'src': '/video/projeler/ormankoy.mp4', 'poster': 'projeler/ormankoy/video-kapak',
              'h': T2('Sistemler çalışırken', 'The systems running'),
              'p': T2('Tavan plicell, motorlu storlar ve jaluzi kumandayla çalışırken.', 'Roof pleated blinds, motorised rollers and the Venetian blind running by remote.')},
    'groups': [
        {'h': T2('Salon ve tavan camları', 'Living room and roof glazing'),
         'p': T2('Çift yükseklikteki salonda eğimli tavan camları motorlu plicellle kaplandı; alttaki camlarda tül perdeler var.',
                 'In the double-height living room the sloping roof glass carries motorised pleated blinds, with sheers on the windows below.'),
         'items': [
             ('salon-plicell', T2('Eğimli tavan camlarında motorlu plicell ve salon', 'Motorised pleated blinds on the roof glazing')),
             ('tavan-plicell', T2('Avizenin üstünde tavan plicell ve tül', 'Roof pleated blinds and sheers above the chandelier')),
             ('salon-genel', T2('Salonun genel görünümü', 'The living room')),
             ('yemek-yuksek-cam', T2('Yemek alanında yüksek camlar ve tül', 'Tall windows and sheers by the dining table')),
         ]},
        {'h': T2('Tül, fon ve mermer aksesuarlar', 'Sheers, drapes and marble accessories'),
         'p': T2('Koltuk duvarında tül ve fon; fonlar mermer top başlıklı rustiklerde ve mermer rensolarla toplanıyor.',
                 'Sheers and drapes behind the sofa, hung on marble-finial poles and gathered with marble rensos.'),
         'items': [
             ('koltuk-pencere', T2('Koltuk duvarında tül ve fon', 'Sheer and drape behind the sofa')),
             ('tul-fon-mermer', T2('Mermer rensoyla toplanmış fon', 'A drape gathered with a marble renso')),
             ('mermer-renso', T2('Mermer renso', 'Marble renso')),
             ('mermer-rustik', T2('Mermer top başlıklı rustik', 'Marble ball finial')),
             ('yatak-fon', T2('Yatak odasında koyu fon ve tül', 'Dark drape and sheer in a bedroom')),
         ]},
        {'h': T2('Montaj', 'Installation'),
         'p': T2('Montajı kendi ekibimiz yaptı; son ayarlar yerinde.', 'Our own team fitted everything, with final adjustments on site.'),
         'items': [
             ('montaj', T2('Fonun son ayarı', 'Final adjustment of a drape')),
             ('montaj-tul', T2('Yüksek camda tül montajı', 'Fitting sheers on tall glazing')),
         ]},
    ],
}

RAPSODI = {
    'slug': 'rapsodi', 'short': 'Rapsodi',
    'hero': 'projeler/rapsodi/salon-tul-fon',
    'products': ['tul-perde', 'fon-perde', 'jaluzi-perde', 'stor-perde', 'rustik-perde', 'pile-cesitleri'],
    'location': T2('Rapsodi Evleri, Çekmeköy, İstanbul', 'Rapsodi Evleri, Çekmeköy, Istanbul'),
    'h1': T2('Çekmeköy Rapsodi Evleri H.D Evi', 'Çekmeköy Rapsodi H.D House'),
    'title_tail': T2('Tül, Fon ve Ahşap Jaluzi', 'Sheers, Drapes and Wooden Blinds'),
    'lead': T2('Salonda aynı yaşam alanında iki farklı perde: tül ve fon ile ahşap jaluzi. Odalarda stor, rustik ve S pile tül.',
               'Two curtain types in one living space, sheer-and-drape and a wooden Venetian blind, plus roller blinds, poles and wave-pleat sheers in the rooms.'),
    'h2': T2('Bir salonda iki perde', 'Two curtain types in one room'),
    'intro': T2('Salonun bir yanında geniş pencerelerde tül ve fon, köşedeki dar pencerelerde ise ahşap jaluzi kullandık; '
                'iki sistem aynı renk ailesinde seçildiği için tek bir bütün gibi duruyor. Odalarda stor perde, rustik üzerinde fon ve '
                'perde aksesuarlarında S pile (dalgalı) tül uyguladık. Videoda tüm odaları görebilirsiniz.',
                'On one side of the living room the wide windows have sheers and drapes; the narrow corner windows have a wooden Venetian blind. Chosen in the same palette, they read as one. '
                'The rooms have roller blinds, drapes on poles and wave-pleat sheers. The video shows every room.'),
    'video': {'src': '/video/projeler/rapsodi.mp4', 'poster': 'projeler/rapsodi/video-kapak',
              'h': T2('Odalar', 'The rooms'), 'p': T2('Evin odalarından kısa görüntüler.', 'Short clips from the rooms.')},
    'groups': [
        {'h': T2('Salon: tül, fon ve ahşap jaluzi', 'Living room: sheer, drape and wooden blind'),
         'p': T2('Aynı yaşam alanında iki farklı perde: geniş camda tül ve fon, köşe pencerede ahşap jaluzi.', 'Two systems in one space: sheer and drape on the wide glass, a wooden blind on the corner window.'),
         'items': [
             ('salon-tul-fon', T2('Salonda tül ve fon', 'Sheer and drape in the living room')),
             ('salon-jaluzi', T2('Fonun yanında ahşap jaluzi', 'A wooden blind beside the drape')),
             ('koridor-jaluzi', T2('Koridor penceresinde ahşap jaluzi', 'A wooden blind on the hall window')),
             ('yemek-fon', T2('Yemek masası yanında fon ve tül', 'Drape and sheer by the dining table')),
         ]},
        {'h': T2('Odalar', 'Rooms'),
         'p': T2('Oturma odasında rustikte fon ve tül, mavi duvarlı odada gri fon, çalışma odasında stor.', 'A drape on a pole in the sitting room, grey drape in the blue room and roller blinds in the study.'),
         'items': [
             ('oturma-tul', T2('Oturma odasında tül ve koyu fon', 'Sheer and dark drape in the sitting room')),
             ('fon-yildiz', T2('Rustikte pileli fon', 'A pleated drape on a pole')),
             ('mavi-oda', T2('Mavi duvarlı odada fon ve tül', 'Drape and sheer in the blue room')),
             ('mavi-oda-fon', T2('Fonun dokusu', 'Drape texture')),
             ('stor-calisma', T2('Çalışma odasında stor perdeler', 'Roller blinds in the study')),
             ('stor-balkon', T2('Balkon kapısında stor', 'A roller blind on the balcony door')),
         ]},
        {'h': T2('S pile tül', 'Wave-pleat sheers'),
         'p': T2('Rustik boruda S pile (dalgalı) dikilmiş tüller; kıvrımlar boydan boya eşit.', 'Wave-pleat sheers on poles, with even folds from end to end.'),
         'items': [
             ('s-pile-tul', T2('Rustikte S pile tül', 'Wave-pleat sheer on a pole')),
             ('dokulu-tul', T2('Dokulu tülde S pile', 'Wave pleats on a textured sheer')),
         ]},
    ],
}

BIRBAHCE = {
    'slug': 'birbahce', 'short': 'Birbahçe',
    'hero': 'projeler/birbahce/salon',
    'products': ['fon-perde', 'tul-perde', 'perde-aksesuarlari', 'jaluzi-perde'],
    'location': T2('Birbahçe, İstanbul', 'Birbahçe, Istanbul'),
    'h1': T2('Birbahçe Projesi E.C Evi', 'Birbahçe E.C House'),
    'title_tail': T2('Dekoratif Alınlık ve Fon', 'Decorative Pelmets and Drapes'),
    'lead': T2('2021: dekoratif alınlık, dekoratif kapamalı fon perdeler ve banyoda ahşap jaluzi.', '2021: decorative pelmets, drapes with a decorative cover and a wooden blind in the bathroom.'),
    'h2': T2('Alınlıkla tamamlanan pencereler', 'Windows finished with a pelmet'),
    'intro': T2('2021 yılında yaptığımız bu evde rayları dekoratif alınlıkla kapattık; fon perdeler alınlığın altından tavana yakın başlıyor ve '
                'pencereyi olduğundan yüksek gösteriyor. Fonlarda dekoratif kapamalı dikim kullandık. Banyoda boydan koyu ahşap jaluzi var.',
                'In this 2021 project the tracks are hidden behind decorative pelmets; drapes start just under the pelmet near the ceiling and make the windows look taller. '
                'The drapes have a decorative cover finish. The bathroom has a tall dark wooden Venetian blind.'),
    'groups': [
        {'h': T2('Salon ve yatak odası', 'Living room and bedroom'),
         'p': T2('Dekoratif alınlığın altında kahverengi ve gri fonlar, beyaz tül.', 'Brown and grey drapes with white sheers under decorative pelmets.'),
         'items': [
             ('salon', T2('Salonda alınlık altında fon ve tül', 'Drapes and sheers under a pelmet in the living room')),
             ('yatak-odasi', T2('Yatak odasında gri fon ve tül', 'Grey drapes and sheer in the bedroom')),
             ('banyo-jaluzi', T2('Banyoda ahşap jaluzi', 'Wooden Venetian blind in the bathroom')),
         ]},
    ],
}

MDOFIS = {
    'slug': 'md-ofis', 'short': 'M.D Ofis',
    'hero': 'projeler/md-ofis/kemerler',
    'products': ['jaluzi-perde'],
    'location': T2('İstanbul', 'Istanbul'),
    'h1': T2('Ofis Projesi M.D Ofis', 'M.D Office Project'),
    'title_tail': T2('Metal Jaluzi', 'Metal Venetian Blinds'),
    'lead': T2('Kemerli ofis pencerelerinde metal jaluzi: kemerin camı açık kalıyor, alt camlar jaluziyle kontrol ediliyor.',
               'Metal Venetian blinds on arched office windows: the arch stays clear while the lower panes are controlled by the blinds.'),
    'h2': T2('Kemerli camda düzenli bir ofis', 'A tidy office with arched windows'),
    'intro': T2('Ofisin bütün pencereleri kemerli. Kemerin yarım dairesini açık bıraktık, altındaki dikdörtgen camlara metal jaluzi taktık. '
                'Böylece gün ışığı yukarıdan girmeye devam ediyor, çalışma masalarına gelen güneş ve dışarıdan görünürlük lamellerle ayarlanıyor. '
                'Tüm pencerelerde aynı renk jaluzi kullanıldığı için ofis düzenli ve sade görünüyor.',
                'Every window in the office is arched. We left the half-round arch clear and fitted metal Venetian blinds to the rectangular panes below, '
                'so daylight still comes in from above while sun on the desks and privacy are controlled by the slats. The same colour throughout keeps the office calm and tidy.'),
    'groups': [
        {'h': T2('Kemerli pencerelerde metal jaluzi', 'Metal blinds on arched windows'),
         'p': T2('Toplantı alanı, çalışma alanı, mutfak köşesi ve merdiven boşluğundaki pencerelerin hepsi aynı sistemle.', 'Meeting area, desks, kitchenette and stairwell all use the same system.'),
         'items': [
             ('kemerler', T2('Kemerli pencerelerde metal jaluzi', 'Metal blinds on arched windows')),
             ('toplanti', T2('Toplantı masasının arkasında jaluzi', 'A blind behind the meeting table')),
             ('genel', T2('Ofisin genel görünümü', 'The office')),
             ('calisma', T2('Çalışma alanı', 'Work area')),
             ('masa', T2('Toplantı masası ve jaluzi', 'Meeting table and blind')),
             ('merdiven', T2('Merdiven boşluğundaki kemerli pencere', 'The arched stairwell window')),
             ('mutfak', T2('Mutfak köşesinde jaluzi', 'A blind in the kitchenette')),
         ]},
    ],
}

MODALEMDAG = {
    'slug': 'modalemdag', 'short': 'ModAlemdağ',
    'hero': 'projeler/modalemdag/yemek',
    'products': ['fon-perde', 'tul-perde', 'perde-aksesuarlari'],
    'location': T2('ModAlemdağ, Çekmeköy, İstanbul', 'ModAlemdağ, Çekmeköy, Istanbul'),
    'h1': T2('ModAlemdağ Projesi K.H Evi', 'ModAlemdağ K.H House'),
    'title_tail': T2('Dekoratif Alınlık ve Fon', 'Decorative Pelmets and Drapes'),
    'lead': T2('Yüksek tavanlı salon ve yemek alanında beyaz dekoratif alınlık, koyu dokulu fonlar ve oturma odasında kiremit rengi fon.',
               'White decorative pelmets with dark textured drapes in the tall living and dining room, and terracotta drapes in the sitting room.'),
    'h2': T2('Alınlık ve dekoratif fon', 'Pelmet and decorative drapes'),
    'intro': T2('Tavanı yüksek salonda rayı beyaz dekoratif alınlıkla kapattık. Alınlık hem rayı gizliyor hem de pencerenin üst çizgisini düzgün bir çerçeveye dönüştürüyor. '
                'Koyu dokulu fonlar alınlığın hemen altından yere kadar iniyor, ortada beyaz tül ışığı yumuşatıyor. Oturma odasında ise kiremit rengi fon, koltuklardaki renkle uyumlu seçildi.',
                'In the tall living room the track is hidden behind a white decorative pelmet, which also frames the top of the window neatly. Dark textured drapes fall from just under it to the floor, '
                'with a white sheer softening the light between them. In the sitting room terracotta drapes pick up the colour of the sofa.'),
    'groups': [
        {'h': T2('Salon ve yemek alanı', 'Living and dining'),
         'p': T2('Beyaz dekoratif alınlık, koyu fon ve tül.', 'White decorative pelmet, dark drapes and sheer.'),
         'items': [
             ('yemek', T2('Yemek alanında alınlık, fon ve tül', 'Pelmet, drapes and sheer by the dining table')),
             ('salon', T2('Salonda alınlık altında fon', 'Drapes under the pelmet in the living room')),
             ('yemek-2', T2('Avizenin yanında yüksek pencere', 'The tall window beside the chandelier')),
         ]},
        {'h': T2('Oturma odası', 'Sitting room'),
         'p': T2('Kiremit rengi fon ve tül.', 'Terracotta drapes and sheer.'),
         'items': [
             ('oturma', T2('Kiremit rengi fon ve tül', 'Terracotta drapes and sheer')),
             ('oturma-2', T2('Oturma odasının genel görünümü', 'The sitting room')),
         ]},
    ],
}

SURAT = {
    'slug': 'surat-kargo', 'short': 'Sürat Kargo',
    'hero': 'projeler/surat-kargo/toplanti',
    'products': ['stor-perde'],
    'location': T2('Kartal, İstanbul', 'Kartal, Istanbul'),
    'h1': T2('Sürat Kargo Kartal Projesi', 'Sürat Kargo Kartal Project'),
    'title_tail': T2('Stor Perde Uygulaması', 'Roller Blinds'),
    'lead': T2('Ofis katında her cama ayrı stor perde: her çalışan kendi penceresini ayarlayabiliyor.',
               'A separate roller blind on every pane of the office floor, so each person can set their own window.'),
    'h2': T2('Her cama ayrı stor', 'A blind for every pane'),
    'intro': T2('Ofisin cepheleri geniş ve kavisli. Tek parça büyük storlar yerine her cama ayrı stor taktık; '
                'böylece güneş alan tarafta perde inerken diğer camlar açık kalabiliyor ve kavisli köşelerde bile storlar cama tam oturuyor. '
                'Toplantı odaları ve çalışma alanlarının hepsinde aynı kumaş kullanıldı.',
                'The office façades are wide and curved. Instead of a few large blinds we fitted a separate roller blind to every pane, '
                'so the sunny side can be lowered while others stay open, and even on the curved corners each blind sits neatly on its glass. All rooms use the same fabric.'),
    'groups': [
        {'h': T2('Toplantı ve çalışma alanları', 'Meeting and work areas'),
         'p': T2('Her cama ayrı stor; kavisli köşelerde bile düzgün hizalı.', 'One blind per pane, aligned even on the curves.'),
         'items': [
             ('toplanti', T2('Toplantı alanında her cama ayrı stor', 'A blind per pane in the meeting area')),
             ('calisma', T2('Çalışma alanında storlar', 'Blinds in the work area')),
             ('kose', T2('Kavisli köşede storlar', 'Blinds on the curved corner')),
             ('oval', T2('Kavisli cephede yarıya inmiş storlar', 'Half-lowered blinds on the curved façade')),
             ('oda', T2('Toplantı odasında storlar', 'Blinds in a meeting room')),
             ('kose-yakin', T2('Köşedeki storların yakından görünümü', 'Close-up of the corner blinds')),
         ]},
    ],
}

GREENLAND = {
    'slug': 'greenland-villalari-bgc-evi', 'short': 'Greenland B.G.Ç',
    'hero': 'projeler/greenland-villalari-bgc-evi/salon',
    'products': ['tul-perde', 'fon-perde', 'katlamali-perde', 'plicell-perde', 'rustik-perde', 'perde-aksesuarlari'],
    'location': T2('Greenland Villaları, İstanbul', 'Greenland Villas, Istanbul'),
    'h1': T2('Greenland Villaları B.G.Ç Evi', 'Greenland Villas – B.G.Ç Home'),
    'title_tail': T2('Dalga Fon Perde, Tül ve Rustik', 'Wave Curtains, Sheers and Rods'),
    'lead': T2('Salon ve yemek alanında tül ile gri fon, odalarda dalga dikişli fon perdeler, mutfakta katlamalı perde ve merdiven boşluğunda siyah rustik.',
               'Sheers and grey drapes in the living and dining areas, wave curtains in the rooms, a Roman blind in the kitchen and a black rod in the stairwell.'),
    'h2': T2('Bir villanın tüm odaları', 'Every room of a villa'),
    'intro': T2('Bu villada salondan çocuk odasına kadar bütün pencereleri yaptık. Salon ve yemek alanında tavandaki ışıklı nişe gömülü raylara tül ve gri fon astık. '
                'Yatak odalarında perdeleri dalga (wave) dikişle hazırladık: kumaş, rayın ya da rustiğin altında eşit aralıklı, yumuşak dalgalar halinde iner ve açıkken de kapalıyken de aynı düzenli görünümü korur. '
                'Mutfakta siyah şeritli katlamalı perde, banyoda kumaş bağlı fon ile plicell, merdiven boşluğundaki uzun pencerede ise siyah rustik, keten görünümlü fon ve yaprak formlu metal rensolar var. Aşağıdaki videoda evi gezebilirsiniz.',
                'We did every window in this villa, from the living room to the children\'s room. In the living and dining areas sheers and grey drapes hang from tracks recessed into the lit ceiling niche. '
                'The bedroom curtains have wave heading: the fabric falls in soft, evenly spaced waves below the track or rod and keeps the same tidy look open or closed. '
                'The kitchen has a Roman blind with black borders, the bathroom a drape with fabric tiebacks over a pleated blind, and the tall stairwell window a black rod, a linen-look curtain and leaf-shaped metal holdbacks. The video below walks through the house.'),
    'video': {'src': '/video/projeler/greenland.mp4', 'poster': 'projeler/greenland-villalari-bgc-evi/video-kapak',
              'h': T2('Evden görüntüler', 'Around the house'),
              'p': T2('Merdiven boşluğu, dalga perdeler ve kış bahçesindeki tül.', 'The stairwell, the wave curtains and the sheer in the winter garden.')},
    'groups': [
        {'h': T2('Salon ve yemek alanı', 'Living and dining'),
         'p': T2('Tavandaki ışıklı nişe gömülü rayda boydan boya tül ve gri fon.', 'Full-height sheers and grey drapes on tracks recessed into the lit ceiling niche.'),
         'items': [
             ('salon', T2('Salonda tül ve gri fon perde', 'Sheer and grey drape in the living room')),
             ('yemek', T2('Yemek alanında tavandan tül ve fon', 'Ceiling-hung sheer and drape in the dining area')),
         ]},
        {'h': T2('Dalga dikişli fon perdeler', 'Wave-heading curtains'),
         'p': T2('Eşit aralıklı dalgalar; tavana yakın taşıyıcı ve çift rustik.', 'Evenly spaced waves, on a near-ceiling track and on a double rod.'),
         'items': [
             ('dalga-genis', T2('Çift rustikte dalga dikişli fon perde', 'Wave curtains on a double rod')),
             ('adacayi-dalga', T2('Beşik tavanlı odada adaçayı yeşili dalga perde', 'Sage wave curtain under a gabled ceiling')),
             ('yatak-kemerli', T2('Kemerli pencerede tül ve dalga fon', 'Sheer and wave drape at an arched window')),
             ('dalga-mermer', T2('Mermer ve çıtalı duvarın yanında tavandan dalga perde', 'Ceiling-hung wave curtain beside marble and slatted wall')),
             ('dalga-yakin', T2('Dalga kıvrımlarının yakından görünümü', 'Close-up of the waves')),
         ]},
        {'h': T2('Mutfak, banyo ve çocuk odası', 'Kitchen, bathroom and children\'s room'),
         'p': T2('Siyah şeritli katlamalı perde, banyoda fon ile plicell, çocuk odasında tül ve fon.', 'A black-bordered Roman blind, a drape over a pleated blind in the bathroom, and sheer and drape in the children\'s room.'),
         'items': [
             ('mutfak-katlamali', T2('Mutfakta siyah şeritli katlamalı perde', 'Roman blind with black borders in the kitchen')),
             ('mutfak-katlamali-yan', T2('Katlamalı perdenin yandan görünümü', 'The Roman blind from the side')),
             ('banyo', T2('Banyoda kumaş bağlı fon ve plicell', 'Drape with fabric tiebacks over a pleated blind')),
             ('cocuk-odasi', T2('Çocuk odasında tül ve fon', 'Sheer and drape in the children\'s room')),
         ]},
        {'h': T2('Rustik ve renso detayları', 'Rods and holdbacks'),
         'p': T2('Top başlıklı çift rustik; merdiven boşluğunda siyah rustik ve yaprak formlu metal renso.', 'A double rod with ball finials; in the stairwell, a black rod and leaf-shaped metal holdbacks.'),
         'items': [
             ('cift-rustik', T2('Top başlıklı çift rustik ve dalga dikiş', 'Double rod with ball finials and wave heading')),
             ('merdiven', T2('Merdiven boşluğunda fon perde ve metal renso', 'Stairwell curtain with metal holdbacks')),
         ]},
    ],
}

MBEVI = {
    'slug': 'beykasri-konaklari-mb-evi', 'short': 'Beykasrı',
    'hero': 'projeler/beykasri-konaklari-mb-evi/salon',
    'products': ['tul-perde', 'fon-perde', 'pile-cesitleri', 'rensolar'],
    'location': T2('Beykasrı Konakları, Kavaklı, Beylikdüzü, İstanbul', 'Beykasrı Konakları, Kavaklı, Beylikdüzü, Istanbul'),
    'h1': T2('Beylikdüzü Kavaklı Beykasrı Konakları M.B Evi', 'Beykasrı Konakları, Beylikdüzü – M.B Home'),
    'title_tail': T2('Pileli Fon Perde ve Tül', 'Pleated Drapes and Sheers'),
    'lead': T2('Tavana gömülü raylarda boydan boya tül, pileli fon perdeler, çizgili ve desenli dokuma fonlar, top başlıklı rensolar.',
               'Full-height sheers on recessed ceiling tracks, pleated drapes, striped and patterned woven drapes and ball-end holdbacks.'),
    'h2': T2('Işıklı bir dairede yumuşak dokular', 'Soft textures in a bright flat'),
    'intro': T2('Bu dairenin pencereleri geniş ve gün boyu ışık alıyor. Tavana gömülü raylarda içte boydan boya tül, önde pileli fon perde kullandık; fonun pileleri raydan itibaren düzenli aralıklarla iniyor. '
                'Odalarda farklı dokular seçtik: bir odada gri zemin üzerinde krem şeritli fon, salonda desenli dokuma fon. Fonları top başlıklı beyaz rensolarla topladık. Videoda odaları görebilirsiniz.',
                'The windows in this flat are wide and get light all day. On recessed ceiling tracks we hung full-height sheers behind pleated drapes whose folds drop evenly from the track. '
                'Each room has its own texture: a grey drape with cream stripes in one, a patterned woven drape in the living room. The drapes are gathered with white ball-end holdbacks. The video shows the rooms.'),
    'video': {'src': '/video/projeler/beykasri-mb.mp4', 'poster': 'projeler/beykasri-konaklari-mb-evi/video-kapak',
              'h': T2('Odalar', 'The rooms'), 'p': T2('Tül, çizgili fon ve pile detayları.', 'Sheers, striped drapes and pleat details.')},
    'groups': [
        {'h': T2('Salon', 'Living room'),
         'p': T2('Tavana gömülü rayda boydan boya tül ve desenli dokuma fon.', 'Full-height sheer and a patterned woven drape on a recessed track.'),
         'items': [
             ('salon', T2('Salonda tül ve rensoyla toplanmış fon', 'Sheer and a gathered drape in the living room')),
             ('desenli-fon', T2('Desenli dokuma fonun pileleri', 'The pleats of the patterned drape')),
             ('renso-top', T2('Top başlıklı beyaz renso', 'White ball-end holdback')),
         ]},
        {'h': T2('Çizgili fon perde', 'Striped drape'),
         'p': T2('Gri zemin üzerinde krem şeritler; arkada keten görünümlü tül.', 'Cream stripes on grey, with a linen-look sheer behind.'),
         'items': [
             ('cizgili-tul', T2('Balkon kapısında tül ve çizgili fon', 'Sheer and striped drape at the balcony door')),
             ('cizgili-fon', T2('Yere kadar inen çizgili fon', 'The striped drape to the floor')),
             ('cizgili-detay', T2('Şerit detayı yakından', 'Close-up of the stripes')),
         ]},
        {'h': T2('Pile detayları', 'Pleat details'),
         'p': T2('Tavana gömülü raydan düzenli aralıklarla inen pileler.', 'Pleats dropping evenly from the recessed track.'),
         'items': [
             ('pile-tavan', T2('Tavan rayında pileli fon', 'Pleated drape on the ceiling track')),
             ('pile-ray', T2('Pilelerin raydan görünümü', 'The pleats from below the track')),
             ('pile-tul', T2('Tül ve pileli fon birlikte', 'Sheer and pleated drape together')),
         ]},
    ],
}

SILE = {
    'slug': 'sile-balibey-he-evi', 'short': 'Şile',
    'hero': 'projeler/sile-balibey-he-evi/salon-somine',
    'products': ['tul-perde', 'fon-perde', 'jaluzi-perde', 'rustik-perde'],
    'location': T2('Balibey, Şile, İstanbul', 'Balibey, Şile, Istanbul'),
    'h1': T2('Şile Balibey H.E Evi', 'Şile Balibey – H.E Home'),
    'title_tail': T2('Dalga Tül, Fon ve Jaluzi', 'Wave Sheers, Drapes and Blinds'),
    'lead': T2('Salonda dalga dikişli tül ve keten dokulu fon, file dokulu tül, mutfakta beyaz jaluzi.',
               'Wave-heading sheers and linen-texture drapes in the living room, a mesh sheer, and white Venetian blinds in the kitchen.'),
    'h2': T2('Şömineli salonda sade bir düzen', 'A calm set-up around the fireplace'),
    'intro': T2('Salonda şöminenin iki yanındaki pencerelerde tül ve fonu aynı rustiğe astık; ikisi de dalga (wave) dikişli, bu yüzden açıkken de kapalıyken de eşit aralıklı kıvrımlarla iniyor. '
                'Fon için hafif parıltılı, keten dokulu bir kumaş seçtik; başka bir pencerede file dokulu tül, oymalı top başlıklı rustikte duruyor. '
                'Açık mutfakta tezgâh arkasındaki pencereye beyaz jaluzi taktık, yemek alanının kapısında ise yine tül var. Videoda salonu ve mutfağı görebilirsiniz.',
                'In the living room the windows either side of the fireplace carry sheer and drape on the same rod, both with wave heading, so they fall in evenly spaced folds open or closed. '
                'The drape is a linen-texture fabric with a soft sheen; another window has a mesh sheer on a rod with carved ball finials. '
                'In the open kitchen the window behind the worktop has a white Venetian blind and the dining-area door a sheer. The video shows the living room and kitchen.'),
    'video': {'src': '/video/projeler/sile-balibey-he.mp4', 'poster': 'projeler/sile-balibey-he-evi/video-kapak',
              'h': T2('Salon ve mutfak', 'Living room and kitchen'), 'p': T2('Dalga tül, fon ve jaluzi.', 'Wave sheers, drapes and blinds.')},
    'groups': [
        {'h': T2('Salon', 'Living room'),
         'p': T2('Şöminenin iki yanında dalga dikişli tül ve fon.', 'Wave-heading sheers and drapes either side of the fireplace.'),
         'items': [
             ('salon-somine', T2('Şöminenin iki yanında tül ve fon', 'Sheers and drapes either side of the fireplace')),
             ('tul-fon', T2('Rustikte dalga dikişli tül ve fon', 'Wave-heading sheer and drape on one rod')),
             ('dalga-fon-yakin', T2('Keten dokulu fonun dalgaları', 'Waves of the linen-texture drape')),
             ('dalga-rustik', T2('Rustik ve dalga dikiş', 'Rod and wave heading')),
             ('file-tul-rustik', T2('Oymalı top başlıklı rustikte file tül', 'Mesh sheer on a rod with carved finials')),
         ]},
        {'h': T2('Mutfak', 'Kitchen'),
         'p': T2('Tezgâh penceresinde beyaz jaluzi, yemek alanında tül.', 'A white Venetian blind over the worktop and a sheer in the dining area.'),
         'items': [
             ('mutfak-genel', T2('Mutfakta jaluzi ve yemek alanında tül', 'Blind in the kitchen and sheer in the dining area')),
             ('mutfak-jaluzi', T2('Tezgâh penceresinde beyaz jaluzi', 'White blind over the worktop')),
             ('jaluzi-yakin', T2('Jaluzi kanatları yakından', 'Close-up of the slats')),
         ]},
    ],
}

OMERLI = {
    'slug': 'omerli-kasaba-bg-evi', 'short': 'Ömerli',
    'hero': 'projeler/omerli-kasaba-bg-evi/salon-stor-tul',
    'products': ['stor-perde', 'tul-perde', 'rustik-perde', 'rensolar'],
    'location': T2('Kasaba, Ömerli, Çekmeköy, İstanbul', 'Kasaba, Ömerli, Çekmeköy, Istanbul'),
    'h1': T2('Ömerli Kasaba B.G Evi', 'Ömerli Kasaba – B.G Home'),
    'title_tail': T2('Stor, Tül ve Renso', 'Roller Blinds, Sheers and Holdbacks'),
    'lead': T2('Bahçe kapılarında kutulu stor ve tül, mutfakta çapraz toplanmış file tül, oturma odasında yaprak formlu renso.',
               'Boxed roller blinds and sheers on the garden doors, crossed mesh sheers in the kitchen and leaf-shaped holdbacks in the sitting room.'),
    'h2': T2('Bahçeye açılan geniş bir ev', 'A house that opens onto the garden'),
    'intro': T2('Kirişli tavanlı salonun bahçeye açılan kapılarında, üstteki kutunun içine gizlenen storlar ve yanlarda yere kadar inen tüller var; stor gün ışığını ayarlıyor, tül yumuşak bir çerçeve veriyor. '
                'Mutfakta file dokulu tülü çapraz toplayarak pencereyi açık bıraktık. Oturma odasında tüller, kanal başlıklı rustiklerde duruyor ve yaprak formlu metal rensolarla yana toplanıyor. Videoda evi gezebilirsiniz.',
                'On the garden doors of the beamed living room, roller blinds hide in boxes above and sheers fall to the floor at the sides: the blind controls the daylight, the sheer softens the frame. '
                'In the kitchen the mesh sheer is gathered diagonally to keep the window clear. In the sitting room the sheers hang from fluted rods and are held back with leaf-shaped metal holdbacks. The video walks through the house.'),
    'video': {'src': '/video/projeler/omerli-kasaba-bg.mp4', 'poster': 'projeler/omerli-kasaba-bg-evi/video-kapak',
              'h': T2('Evden görüntüler', 'Around the house'), 'p': T2('Salon, mutfak ve odalar.', 'Living room, kitchen and rooms.')},
    'groups': [
        {'h': T2('Salon ve bahçe kapıları', 'Living room and garden doors'),
         'p': T2('Kutulu stor ve yere kadar tül.', 'Boxed roller blinds and floor-length sheers.'),
         'items': [
             ('salon-stor-tul', T2('Bahçe kapılarında stor ve tül', 'Roller blinds and sheers on the garden doors')),
             ('salon-genis', T2('Kirişli tavanlı salonun genel görünümü', 'The beamed living room')),
             ('bahce-kapisi', T2('Bahçe kapısında stor ve tül', 'Roller blind and sheer on a garden door')),
         ]},
        {'h': T2('Mutfak', 'Kitchen'),
         'p': T2('File dokulu tül, kordonla çapraz toplanmış.', 'Mesh sheer gathered diagonally with a cord.'),
         'items': [
             ('mutfak-capraz-tul', T2('Mutfak penceresinde çapraz tül ve stor', 'Crossed sheer and roller blind at the kitchen window')),
             ('mutfak-yemek', T2('Yemek alanında tüller', 'Sheers in the dining area')),
             ('file-tul-yakin', T2('File tülün dokusu', 'Texture of the mesh sheer')),
         ]},
        {'h': T2('Oturma odası', 'Sitting room'),
         'p': T2('Kanal başlıklı rustikte tül, yaprak formlu metal renso.', 'Sheers on fluted rods with leaf-shaped metal holdbacks.'),
         'items': [
             ('somine-odasi', T2('Şöminenin iki yanında tül ve renso', 'Sheers and holdbacks either side of the fireplace')),
             ('tul-yaprak-renso', T2('Yaprak formlu rensoyla toplanmış tül', 'Sheer gathered with a leaf-shaped holdback')),
             ('tul-stor-renso', T2('Tül, stor ve renso bir arada', 'Sheer, roller blind and holdback together')),
         ]},
    ],
}

GREENLANDAE = {
    'slug': 'greenland-villalari-ae-evi', 'short': 'Greenland A.E',
    'hero': 'projeler/greenland-villalari-ae-evi/salon-tul',
    'products': ['tul-perde', 'fon-perde', 'rustik-perde', 'rensolar'],
    'location': T2('Greenland Villaları, İstanbul', 'Greenland Villas, Istanbul'),
    'h1': T2('Greenland Villaları A.E Evi', 'Greenland Villas – A.E Home'),
    'title_tail': T2('Tül, Dokulu Fon ve Rustik', 'Sheers, Textured Drapes and Rods'),
    'lead': T2('Salonun boydan boya camlarında dalga tül, beşik tavanlı odalarda tül ve dokulu fon, kemerli pencerede bukle fon, püsküllü kordonla toplanmış tül ve merdivende büzgülü fon.',
               'Sheers and textured drapes under gabled ceilings, a bouclé drape at an arched window, a sheer gathered with a tasselled cord and a gathered drape in the stairwell.'),
    'h2': T2('Yüksek tavanlara uzun perdeler', 'Long curtains for tall rooms'),
    'intro': T2('Villanın çatı katındaki odalar beşik tavanlı ve pencereler yüksek. Bu odalarda tül ve fonu çift kanallı koyu rustiklere astık; fon için iri dokulu, keten görünümlü bir kumaş seçtik ve dalga dikişle düzenli kıvrımlar verdik. '
                'Kemerli pencereli odada tülün yanında bukle dokulu kahve bir fon var. Salonda tül, püsküllü kordonla çapraz toplanıyor; merdiven boşluğunda ise uzun fon, gümüş rengi süslü rustikte büzgülü başlıkla duruyor ve rensolarla iki yana açılıyor.',
                'The top-floor rooms have gabled ceilings and tall windows. Here sheers and drapes hang from dark double rods; the drapes are a coarse, linen-look weave with wave heading for even folds. '
                'The room with the arched window pairs the sheer with a brown bouclé drape. In the living room a sheer is gathered diagonally with a tasselled cord, and in the stairwell a long drape with a gathered heading hangs from an ornate silver rod and is held back on both sides.'),
    'groups': [
        {'h': T2('Salon ve havuz cephesi', 'Living room and pool side'),
         'p': T2('Boydan boya camlarda tavana yakın raydan inen dalga dikişli tül.', 'Wave-heading sheers from a near-ceiling track across the full-height glazing.'),
         'items': [
             ('salon-tul', T2('Salonun üç cephesinde boydan boya tül', 'Full-height sheers on three sides of the living room')),
             ('havuz-tul', T2('Havuz ve orman manzarasının önünde tül', 'Sheer in front of the pool and forest view')),
             ('tul-kolon', T2('Tülün dokusu ve dış cephe', 'Sheer texture against the façade')),
             ('oda-tul', T2('Tavan nişinden inen tül', 'Sheer falling from the ceiling recess')),
         ]},
        {'h': T2('Çatı katı odaları', 'Top-floor rooms'),
         'p': T2('Beşik tavanlı odalarda çift kanallı rustikte tül ve dokulu fon.', 'Sheer and textured drape on double rods under gabled ceilings.'),
         'items': [
             ('cati-odasi', T2('Beşik tavanlı odada tül ve fon', 'Sheer and drape under a gabled ceiling')),
             ('cati-yuksek', T2('Yüksek tavana uzanan perde', 'Curtains reaching up to the tall ceiling')),
             ('yatak-odasi', T2('Rustikte dalga dikişli fon ve tül', 'Wave drape and sheer on the rod')),
             ('fon-rustik', T2('Fonun dokusu ve rustik başlığı', 'Drape texture and rod finial')),
             ('bukle-dalga', T2('Beşik tavan altında bukle dokulu dalga fon', 'Bouclé wave drape under the gabled ceiling')),
         ]},
        {'h': T2('Kemerli pencere ve bukle fon', 'Arched window and bouclé drape'),
         'p': T2('Tülün yanında kahve tonlarında bukle dokulu fon.', 'A brown bouclé drape beside the sheer.'),
         'items': [
             ('kemerli-pencere', T2('Kemerli pencerede tül ve bukle fon', 'Sheer and bouclé drape at the arched window')),
             ('kemer-yuksek', T2('Yüksek kemerli pencerede tül ve fon', 'Sheer and drape at the tall arched window')),
             ('tul-fon-doku', T2('Tül ve bukle fon yakından', 'Sheer and bouclé drape close up')),
         ]},
        {'h': T2('Salon ve merdiven', 'Living room and stairwell'),
         'p': T2('Püsküllü kordonla toplanmış tül; merdivende büzgülü fon ve süslü rustik.', 'A sheer gathered with a tasselled cord; a gathered drape on an ornate rod in the stairwell.'),
         'items': [
             ('salon-tul-puskul', T2('Salonda püsküllü kordonla toplanmış tül', 'Sheer gathered with a tasselled cord')),
             ('puskul-renso', T2('Püsküllü renso yakından', 'The tassel holdback close up')),
             ('merdiven', T2('Merdiven boşluğunda büzgülü fon ve renso', 'Gathered drape and holdbacks in the stairwell')),
         ]},
    ],
}

FYEVI = {
    'slug': 'fy-evi', 'short': 'F.Y Evi',
    'hero': 'projeler/fy-evi/salon',
    'products': ['tul-perde', 'fon-perde', 'rensolar'],
    'location': T2('İstanbul', 'Istanbul'),
    'h1': T2('F.Y Evi', 'F.Y Home'),
    'title_tail': T2('Tül, Fon ve Püsküllü Renso', 'Sheers, Drapes and Tassel Holdbacks'),
    'lead': T2('Tavan nişinden inen krem tül ve gri fon, mercan formlu püsküllü rensolar, mutfakta çapraz toplanmış tül.',
               'Cream sheers and grey drapes from the ceiling recess, coral-shaped tassel holdbacks and a diagonally gathered sheer in the kitchen.'),
    'h2': T2('Gri ve altın tonlarında bir salon', 'A living room in grey and gold'),
    'intro': T2('Salonda tülü ve fonu ışıklı tavan nişinin altındaki raya astık. Gri, keten görünümlü fon iki yana açılıyor ve kordonlu, mercan formlu altın püsküllü rensolarla toplanıyor; ortada krem tül pencereyi yumuşak bir ışıkla dolduruyor. '
                'Yemek alanının balkon kapısında tül çapraz toplanarak kapıyı açık bırakıyor. Mutfakta da aynı fikri gri tül ve gümüş tonlu püsküllü rensoyla uyguladık.',
                'In the living room the sheer and drape hang from a track beneath the lit ceiling recess. The grey, linen-look drape opens to both sides and is gathered with corded, coral-shaped gold tassel holdbacks, while a cream sheer fills the window with soft light. '
                'At the dining-area balcony door the sheer is gathered diagonally to keep the door clear, and the kitchen repeats the idea with a grey sheer and a silver-toned tassel holdback.'),
    'groups': [
        {'h': T2('Salon', 'Living room'),
         'p': T2('Krem tül, gri fon ve altın püsküllü renso.', 'Cream sheer, grey drape and gold tassel holdbacks.'),
         'items': [
             ('salon', T2('Salonda tül ve iki yana toplanmış fon', 'Sheer with the drape gathered to both sides')),
             ('fon-renso', T2('Fonda kordonlu, mercan formlu püsküllü renso', 'Corded coral-shaped tassel holdback on the drape')),
             ('fon-tul-renso', T2('Fon ve tül, ikisi de püsküllü rensoyla toplanmış', 'Drape and sheer, both gathered with tassel holdbacks')),
         ]},
        {'h': T2('Yemek alanı ve mutfak', 'Dining area and kitchen'),
         'p': T2('Balkon kapılarında çapraz toplanmış tül.', 'Sheers gathered diagonally at the balcony doors.'),
         'items': [
             ('yemek-tul', T2('Yemek alanında çapraz toplanmış tül', 'Diagonally gathered sheer in the dining area')),
             ('mutfak-balkon', T2('Mutfak balkon kapısında gri tül', 'Grey sheer at the kitchen balcony door')),
             ('renso-yakin', T2('Gümüş tonlu püsküllü renso yakından', 'Silver-toned tassel holdback close up')),
         ]},
    ],
}

PGVILLA = {
    'slug': 'korupark-konaklari-pg-villa', 'short': 'Korupark',
    'hero': 'projeler/korupark-konaklari-pg-villa/salon',
    'products': ['tul-perde', 'fon-perde', 'rustik-perde', 'rensolar'],
    'location': T2('Korupark Konakları, İstanbul', 'Korupark Konakları, Istanbul'),
    'h1': T2('Korupark Konakları P.G Villa', 'Korupark Konakları – P.G Villa'),
    'title_tail': T2('Pliseli Fon, Tül ve Altın Rustik', 'Pleated Drapes, Sheers and Gold Rods'),
    'lead': T2('Salonda altın kanallı rustikte metalik desenli pliseli fon ve keten tül, havuza bakan odada püsküllü file tül.',
               'Metallic-patterned pleated drapes and linen sheers on a fluted gold rod in the living room, and a tasselled mesh sheer in the room facing the pool.'),
    'h2': T2('Altın detaylar ve doğal dokular', 'Gold details and natural textures'),
    'intro': T2('Salonda kanallı, taç başlıklı altın rustiğin önünde halkalarla asılı, metalik varak desenli pliseli fon; arkadaki ince çubukta keten görünümlü tül var. Fonlar aynı başlıktaki altın rensolarla yana toplanıyor. '
                'Havuza bakan odada iki katmanlı file tül kullandık: arkada bal rengi, iri dokulu file; önde püsküllü krem file tül, kordonla çapraz toplanarak cam kapıyı açık bırakıyor. Videoda bu odayı görebilirsiniz.',
                'In the living room a pleated drape with a metallic foil pattern hangs on rings from a fluted gold rod with crown finials, with a linen-look sheer on a slim rod behind it. Matching gold holdbacks gather the drapes. '
                'The room facing the pool has two layers of mesh sheer: a honey-coloured coarse mesh behind and a tasselled cream mesh in front, gathered diagonally with a cord to keep the glass door clear. The video shows this room.'),
    'video': {'src': '/video/projeler/korupark-pg.mp4', 'poster': 'projeler/korupark-konaklari-pg-villa/video-kapak',
              'h': T2('Havuza bakan oda', 'The room facing the pool'), 'p': T2('Püsküllü file tül ve bal rengi file.', 'Tasselled mesh sheer and honey-coloured mesh.')},
    'groups': [
        {'h': T2('Salon', 'Living room'),
         'p': T2('Altın kanallı rustik, pliseli metalik fon ve keten tül.', 'Fluted gold rod, pleated metallic drape and linen sheer.'),
         'items': [
             ('salon', T2('Salonda pliseli fon ve tül', 'Pleated drapes and sheer in the living room')),
             ('salon-gece', T2('Akşam ışığında salon', 'The living room in the evening')),
             ('fon-renso', T2('Taç başlıklı rensoyla toplanmış fon', 'Drape gathered with a crown-finial holdback')),
             ('fon-tul', T2('Çift rustikte fon ve tül', 'Drape and sheer on a double rod')),
             ('cift-rustik', T2('Kanallı altın rustik ve taç başlık', 'Fluted gold rod and crown finial')),
             ('fon-doku', T2('Metalik desenli fonun dokusu', 'Texture of the metallic drape')),
         ]},
        {'h': T2('Havuza bakan oda', 'Room facing the pool'),
         'p': T2('İki katmanlı file tül, kordonla çapraz toplanmış.', 'Two layers of mesh sheer, gathered diagonally with a cord.'),
         'items': [
             ('file-tul-kapi', T2('Cam kapıda püsküllü file tül', 'Tasselled mesh sheer at the glass door')),
             ('file-tul-capraz', T2('Çapraz toplanmış tül ve bal rengi file', 'Gathered sheer and honey-coloured mesh')),
             ('file-tul-puskul', T2('Püsküllü tül yakından', 'Tasselled sheer close up')),
             ('file-tul-yakin', T2('File dokusu', 'Mesh texture')),
         ]},
    ],
}

SILEFY = {
    'slug': 'sile-fy-villa', 'short': 'Şile F.Y',
    'hero': 'projeler/sile-fy-villa/yatak-sacakli',
    'products': ['tul-perde', 'fon-perde', 'stor-perde', 'plicell-perde', 'rensolar'],
    'location': T2('Şile, İstanbul', 'Şile, Istanbul'),
    'h1': T2('Şile F.Y Villa', 'Şile – F.Y Villa'),
    'title_tail': T2('Saçaklı Tül, Stor ve Plicell', 'Fringed Sheers, Roller Blinds and Pleated Blinds'),
    'lead': T2('Yatak odasında altın saçaklı tül ve altın şeritli stor, salonda desenli ve siyah fon, mutfakta tül ile stor, kış bahçesinde plicell.',
               'A gold-fringed sheer and a gold-trimmed roller blind in the bedroom, patterned and black drapes in the living room, sheer and blind in the kitchen, and pleated blinds in the winter garden.'),
    'h2': T2('Her odada farklı bir çözüm', 'A different answer in every room'),
    'intro': T2('Yatak odasında tavana gömülü raydan inen tülün kenarına altın saçak diktik ve tülü püsküllü kordonla çapraz topladık; arkasında alt kenarı altın şeritli beyaz stor var. '
                'Salonda bir pencerede gri zemin üzerine geometrik desenli fon, diğerinde siyah fon ve boydan tül kullandık. Mutfak ve yemek alanında tül, gümüş başlıklı püsküllü rensoyla toplanıyor ve arkada stor duruyor. '
                'Merdiven kapısında tek kanat tül, kış bahçesinin cam panellerinde ise her kanada ayrı plicell var. Videoda yatak odasını görebilirsiniz.',
                'In the bedroom the sheer on a recessed ceiling track has a gold fringe along its edge and is gathered diagonally with a tasselled cord, with a white roller blind with a gold bottom strip behind it. '
                'In the living room one window has a grey drape with a geometric pattern, the other a black drape over a full-height sheer. In the kitchen and dining area the sheer is gathered with a silver-capped tassel holdback over a roller blind. '
                'The stair door has a single sheer panel and the winter garden glazing a pleated blind on every pane. The video shows the bedroom.'),
    'video': {'src': '/video/projeler/sile-fy.mp4', 'poster': 'projeler/sile-fy-villa/video-kapak',
              'h': T2('Yatak odası', 'The bedroom'), 'p': T2('Saçaklı tül, püsküllü renso ve şeritli stor.', 'Fringed sheer, tassel holdback and trimmed roller blind.')},
    'groups': [
        {'h': T2('Yatak odası', 'Bedroom'),
         'p': T2('Altın saçaklı tül, püsküllü kordon ve altın şeritli stor.', 'Gold-fringed sheer, tasselled cord and gold-trimmed roller blind.'),
         'items': [
             ('yatak-sacakli', T2('Altın saçaklı, çapraz toplanmış tül', 'Gold-fringed sheer gathered diagonally')),
             ('yatak-sacakli-yan', T2('Tülün arkasında şeritli stor', 'Trimmed roller blind behind the sheer')),
         ]},
        {'h': T2('Salon', 'Living room'),
         'p': T2('Geometrik desenli fon, siyah fon ve boydan tül.', 'Geometric drape, black drape and full-height sheer.'),
         'items': [
             ('salon-desenli-fon', T2('Geometrik desenli fon ve tül', 'Geometric-patterned drape and sheer')),
             ('salon-siyah-fon', T2('Siyah fon ve tül', 'Black drape and sheer')),
             ('salon-capraz-tul', T2('Kış bahçesi kapısında çift kanat çapraz tül', 'Double sheer gathered at the winter-garden door')),
         ]},
        {'h': T2('Mutfak, merdiven ve kış bahçesi', 'Kitchen, stairs and winter garden'),
         'p': T2('Tül ile stor, merdivende tek kanat tül, camlarda plicell.', 'Sheer with roller blind, a single sheer on the stairs, pleated blinds on the glazing.'),
         'items': [
             ('mutfak-tul-stor', T2('Mutfakta tül ve stor', 'Sheer and roller blind in the kitchen')),
             ('puskul-renso', T2('Gümüş başlıklı püsküllü renso', 'Silver-capped tassel holdback')),
             ('merdiven-tul', T2('Merdiven kapısında tül', 'Sheer at the stair door')),
             ('kis-bahcesi-plicell', T2('Kış bahçesinde plicell', 'Pleated blinds in the winter garden')),
         ]},
    ],
}

BEYKOZFD = {
    'slug': 'beykoz-fd-villa', 'short': 'Beykoz',
    'hero': 'projeler/beykoz-fd-villa/salon',
    'products': ['tul-perde', 'fon-perde', 'plicell-perde', 'rustik-perde', 'rensolar'],
    'location': T2('Beykoz, İstanbul', 'Beykoz, Istanbul'),
    'h1': T2('Beykoz F.D Villa', 'Beykoz – F.D Villa'),
    'title_tail': T2('Ahşap Rustik, Fon ve Tül', 'Wooden Rods, Drapes and Sheers'),
    'lead': T2('Salonda bej fon ve boydan tül, yatak odasında ahşap rustikte haki fon ve ahşap renso, çocuk odasında renkli püsküllü fon, mutfakta büzgülü farbela.',
               'Beige drapes and full-height sheers in the living room, a khaki drape on a wooden rod with a wooden holdback in the bedroom, tasselled drapes in the children\'s room and a gathered valance in the kitchen.'),
    'h2': T2('Ahşap ve doğal tonlar', 'Wood and natural tones'),
    'intro': T2('Bu villada doğal malzemeleri öne çıkardık. Salon ve yemek alanının bahçeye bakan geniş camlarında boydan tül ve keten dokulu bej fon var; fonlar seramik top başlıklı rensolarla toplanıyor. '
                'Yatak odasında ahşap rustiğe büzgülü başlıkla asılan haki fonu, ahşap parçalardan dizilmiş bir rensoyla yana topladık. Çocuk odasında krem fonun kenarına sarı, pembe ve beyaz püsküller diktik. '
                'Mutfakta ahşap rustikte kısa, büzgülü bir farbela ve camda plicell kullandık. Videoda odaları görebilirsiniz.',
                'This villa leans on natural materials. The wide garden-facing windows of the living and dining areas have full-height sheers and a linen-texture beige drape, held back with ceramic ball holdbacks. '
                'In the bedroom a khaki drape with a gathered heading hangs from a wooden rod and is held back with a holdback made of wooden segments. The children\'s room has cream drapes edged with yellow, pink and white tassels. '
                'The kitchen has a short gathered valance on a wooden rod and a pleated blind on the glass. The video shows the rooms.'),
    'video': {'src': '/video/projeler/beykoz-fd.mp4', 'poster': 'projeler/beykoz-fd-villa/video-kapak',
              'h': T2('Odalar', 'The rooms'), 'p': T2('Salon, yatak odası, çocuk odası ve mutfak.', 'Living room, bedroom, children\'s room and kitchen.')},
    'groups': [
        {'h': T2('Salon ve yemek alanı', 'Living and dining'),
         'p': T2('Boydan tül, bej fon ve seramik başlıklı renso.', 'Full-height sheer, beige drape and ceramic holdbacks.'),
         'items': [
             ('salon', T2('Salon ve yemek alanında tül ve fon', 'Sheers and drapes in the living and dining areas')),
             ('kose-pencere', T2('Köşe pencerede çapraz tül ve fon', 'Gathered sheer and drape at the corner window')),
             ('fon-seramik-renso', T2('Seramik top başlıklı renso', 'Ceramic ball holdback')),
         ]},
        {'h': T2('Yatak odası', 'Bedroom'),
         'p': T2('Ahşap rustik, haki fon, ahşap renso ve tül.', 'Wooden rod, khaki drape, wooden holdback and sheer.'),
         'items': [
             ('yatak-fon-tul', T2('Ahşap rustikte haki fon ve tül', 'Khaki drape and sheer on a wooden rod')),
             ('fon-ahsap-rustik', T2('Büzgülü başlık ve ahşap renso', 'Gathered heading and wooden holdback')),
             ('ahsap-renso', T2('Ahşap parçalı renso yakından', 'Segmented wooden holdback close up')),
         ]},
        {'h': T2('Çocuk odası ve mutfak', 'Children\'s room and kitchen'),
         'p': T2('Renkli püsküllü krem fon; mutfakta büzgülü farbela.', 'Cream drapes with colourful tassels; a gathered valance in the kitchen.'),
         'items': [
             ('cocuk-odasi', T2('Çocuk odasında püsküllü fonlar', 'Tasselled drapes in the children\'s room')),
             ('puskullu-fon', T2('Rensoyla toplanmış püsküllü fon', 'Tasselled drape held back')),
             ('puskul-yakin', T2('Püsküller yakından', 'The tassels close up')),
             ('mutfak-farbela', T2('Mutfakta ahşap rustikte farbela', 'Valance on a wooden rod in the kitchen')),
         ]},
    ],
}

AOEVI = {
    'slug': 'ormankoy-ao-evi', 'short': 'Ormanköy A.O',
    'hero': 'projeler/ormankoy-ao-evi/salon-tul-fon',
    'products': ['tul-perde', 'fon-perde', 'perde-aksesuarlari'],
    'location': T2('Dap Yapı Ormanköy Evleri, Çekmeköy, İstanbul', 'Dap Yapı Ormanköy Evleri, Çekmeköy, Istanbul'),
    'h1': T2('Dap Yapı Ormanköy Evleri A.O Evi', 'Dap Yapı Ormanköy – A.O Home'),
    'title_tail': T2('Bahçe Dubleks, Dalga Fon ve Tül', 'Garden Duplex, Wave Drapes and Sheers'),
    'lead': T2('Bahçe dubleksinde siyah raylarda boydan keten tül ve antrasit, dokulu dalga fon.',
               'Full-height linen sheers and textured charcoal wave drapes on black tracks in a garden duplex.'),
    'h2': T2('Bahçeye açılan camlar', 'Glass that opens onto the garden'),
    'intro': T2('Bu bahçe dubleksin geniş camları doğrudan bahçeye ve sitenin yeşil alanına bakıyor. Tavana yakın siyah çift kanallı raylara önde antrasit, iri dokulu bir fon, arkada keten görünümlü boydan tül astık. '
                'Fonu dalga (wave) dikişle hazırladık; açıkken camın yanında düzenli, dar bir sütun gibi toplanıyor, kapalıyken eşit kıvrımlarla iniyor. Tül gün boyu bahçe ışığını yumuşatıyor. Videoda odaları görebilirsiniz.',
                'The wide windows of this garden duplex look straight onto the garden and the green of the estate. On black double tracks close to the ceiling we hung a coarse charcoal drape in front and a full-height linen-look sheer behind. '
                'The drape has wave heading, so open it stacks into a neat narrow column beside the glass and closed it falls in even folds. The sheer softens the garden light all day. The video shows the rooms.'),
    'video': {'src': '/video/projeler/ormankoy-ao.mp4', 'poster': 'projeler/ormankoy-ao-evi/video-kapak',
              'h': T2('Odalar', 'The rooms'), 'p': T2('Dalga fon ve tül, bahçe manzarası.', 'Wave drapes and sheers, with the garden view.')},
    'groups': [
        {'h': T2('Salon', 'Living room'),
         'p': T2('Siyah rayda boydan tül ve antrasit dalga fon.', 'Full-height sheer and charcoal wave drape on a black track.'),
         'items': [
             ('salon-tul-fon', T2('Bahçeye bakan camda tül ve dalga fon', 'Sheer and wave drape on the garden-facing glass')),
             ('tul-genis', T2('Boydan keten tül', 'Full-height linen sheer')),
             ('pencere-fon', T2('Açık fon ve bahçe manzarası', 'Open drape and the garden view')),
         ]},
        {'h': T2('Detaylar', 'Details'),
         'p': T2('Çift kanallı ray, dalga dikiş ve dokulu kumaş.', 'Double track, wave heading and textured fabric.'),
         'items': [
             ('fon-kose', T2('Köşede dalga fon ve tül', 'Wave drape and sheer in the corner')),
             ('fon-ray', T2('Rayda dalga dikiş', 'Wave heading on the track')),
             ('fon-tul-doku', T2('Fon ve tülün dokusu', 'Drape and sheer textures')),
             ('dis-cephe', T2('Bahçe dubleksin dış cephesi', 'The garden duplex from outside')),
         ]},
    ],
}

CINARKOY = {
    'slug': 'cinarkoy-av-evi', 'short': 'Çınarköy',
    'hero': 'projeler/cinarkoy-av-evi/salon',
    'products': ['tul-perde', 'fon-perde', 'blackout-perde'],
    'location': T2('Çınarköy Evleri, İstanbul', 'Çınarköy Evleri, Istanbul'),
    'h1': T2('Çınarköy Evleri A.V Evi', 'Çınarköy Evleri – A.V Home'),
    'title_tail': T2('Pileli Fon, Tül ve Püsküllü Karartma', 'Pleated Drapes, Sheers and Tasselled Blackout'),
    'lead': T2('Salonda antrasit pileli fon ve boydan tül, çocuk odasında püsküllü lacivert fon.',
               'Charcoal pleated drapes and full-height sheers in the living room, and navy drapes with tassels in the children\'s room.'),
    'h2': T2('Sade ve aydınlık bir daire', 'A calm, bright flat'),
    'intro': T2('Salon ve oturma odasında tavana gömülü raylara önde antrasit, düzenli pileli fon, arkada boydan beyaz tül astık; tül gün ışığını yumuşatırken fon odaya derinlik veriyor. '
                'Çocuk odasında ışığı iyi kesen lacivert fonun kenarına mavi ve krem püsküller diktik; arkada yine boydan tül var. Videoda çocuk odasını görebilirsiniz.',
                'In the living and sitting rooms we hung charcoal drapes with even pleats in front and full-height white sheers behind on recessed ceiling tracks; the sheer softens the daylight while the drape gives the room depth. '
                'In the children\'s room the navy drapes, which block the light well, are edged with blue and cream tassels, again with a full-height sheer behind. The video shows the children\'s room.'),
    'video': {'src': '/video/projeler/cinarkoy-av.mp4', 'poster': 'projeler/cinarkoy-av-evi/video-kapak',
              'h': T2('Çocuk odası', 'The children\'s room'), 'p': T2('Püsküllü lacivert fon ve tül.', 'Tasselled navy drapes and sheer.')},
    'groups': [
        {'h': T2('Salon ve oturma odası', 'Living and sitting room'),
         'p': T2('Antrasit pileli fon ve boydan tül.', 'Charcoal pleated drapes and full-height sheer.'),
         'items': [
             ('salon', T2('Salonda pileli fon ve tül', 'Pleated drapes and sheer in the living room')),
             ('salon-genis', T2('Salonun genel görünümü', 'The living room')),
             ('oturma-odasi', T2('Oturma odasında fon ve tül', 'Drapes and sheer in the sitting room')),
         ]},
        {'h': T2('Çocuk odası', 'Children\'s room'),
         'p': T2('Kenarı püsküllü lacivert fon.', 'Navy drapes edged with tassels.'),
         'items': [
             ('cocuk-odasi', T2('Çocuk odasında püsküllü lacivert fon ve tül', 'Tasselled navy drapes and sheer in the children\'s room')),
         ]},
    ],
}

OMERLIFY = {
    'slug': 'omerli-fy-villa', 'short': 'Ömerli F.Y',
    'hero': 'projeler/omerli-fy-villa/kis-bahcesi',
    'products': ['stor-perde', 'plicell-perde', 'jaluzi-perde', 'tul-perde'],
    'location': T2('Ömerli, Çekmeköy, İstanbul', 'Ömerli, Çekmeköy, Istanbul'),
    'h1': T2('Ömerli F.Y Villa', 'Ömerli – F.Y Villa'),
    'title_tail': T2('Kış Bahçesinde Stor, Plicell ve Jaluzi', 'Roller Blinds, Pleated Blinds and Venetians in the Winter Garden'),
    'lead': T2('Cam tavanlı kış bahçesinde tavanda plicell, camlarda stor ve jaluzi; bahçeye bakan yemek alanında köşe stor, mutfakta boydan tül.',
               'In the glass-roofed winter garden, pleated blinds on the roof and roller blinds and venetians on the glazing; corner roller blinds in the garden-facing dining area and full-height sheers in the kitchen.'),
    'h2': T2('Camla çevrili alanlarda ışık kontrolü', 'Light control in glass rooms'),
    'intro': T2('Bu villanın kış bahçesinin hem tavanı hem duvarları cam. Tavan camlarına plicell taktık; böylece yukarıdan gelen güneşi kesip odanın ısınmasını azaltıyor. Geniş cam duvarlarda ışığı süzen storlar, yan cephede ise kanat açısı ayarlanan jaluziler var. '
                'Bahçeye açılan yemek alanında iki cepheyi köşeden birleşen, zincirli beyaz storlarla kapattık. Mutfak ve salonun cam kapılarında boydan tül kullandık. Videoda kış bahçesini ve mutfağı görebilirsiniz.',
                'Both the roof and the walls of this villa\'s winter garden are glass. The roof panes have pleated blinds that cut the overhead sun and keep the room from heating up. The wide glass walls have light-filtering roller blinds and the side façade venetian blinds with adjustable slats. '
                'In the garden-facing dining area, two sides are covered with white chain-operated roller blinds that meet at the corner. The glass doors of the kitchen and living room have full-height sheers. The video shows the winter garden and kitchen.'),
    'video': {'src': '/video/projeler/omerli-fy.mp4', 'poster': 'projeler/omerli-fy-villa/video-kapak',
              'h': T2('Kış bahçesi ve mutfak', 'Winter garden and kitchen'), 'p': T2('Plicell, stor, jaluzi ve tül.', 'Pleated blinds, roller blinds, venetians and sheers.')},
    'groups': [
        {'h': T2('Kış bahçesi', 'Winter garden'),
         'p': T2('Cam tavanda plicell, camlarda stor ve jaluzi.', 'Pleated blinds on the glass roof, roller blinds and venetians on the walls.'),
         'items': [
             ('kis-bahcesi', T2('Cam tavanda plicell, duvarlarda stor ve jaluzi', 'Pleated roof blinds, roller blinds and venetians')),
         ]},
        {'h': T2('Bahçeye bakan yemek alanı', 'Garden-facing dining area'),
         'p': T2('Köşede birleşen zincirli beyaz storlar.', 'White chain-operated roller blinds meeting at the corner.'),
         'items': [
             ('stor-kose', T2('Köşede birleşen storlar', 'Roller blinds meeting at the corner')),
             ('stor-bahce', T2('Yarıya indirilmiş stor ve bahçe', 'Half-lowered roller blind and the garden')),
             ('stor-zincir', T2('Stor zinciri ve ağırlığı', 'Roller blind chain and weight')),
             ('stor-mekanizma', T2('Stor mekanizması yakından', 'The roller mechanism close up')),
         ]},
    ],
}

PROJECTS = [OMERLIFY, CINARKOY, AOEVI, SILEFY, BEYKOZFD, PGVILLA, FYEVI, MBEVI, GREENLAND, GREENLANDAE, SILE, OMERLI, ORMANKOY, RAPSODI, YENIBOSNA, ALEMDAG, MODALEMDAG, BIRBAHCE, SUADIYE, MDOFIS, SURAT, AKCEKESE]
