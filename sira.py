# Ünitelerin sırası (MEB 2026-2027 taslak planı) ve her ünitenin ücretsiz kaynakları.
# Okulun sırası farklıysa yalnızca buradaki satırların yerini değiştirmek yeterlidir.
K = 'https://tymm.meb.gov.tr/kitap/'
P = 'https://phet.colorado.edu/tr/simulations/'
MAT1, MAT2 = ('MEB Matematik ders kitabı 1', K + '280/matematik-7sinif-ders-kitabi-1kitap'), ('MEB Matematik ders kitabı 2', K + '281/matematik-7sinif-ders-kitabi-2kitap')
FEN1, FEN2 = ('MEB Fen Bilimleri ders kitabı 1', K + '272/fen-bilimleri-7sinif-ders-kitabi-1kitap'), ('MEB Fen Bilimleri ders kitabı 2', K + '273/fen-bilimleri-7sinif-ders-kitabi-2kitap')
SOS1, SOS2 = ('MEB Sosyal Bilgiler ders kitabı 1', K + '289/sosyal-bilgileri-7sinif-ders-kitabi-1kitap'), ('MEB Sosyal Bilgiler ders kitabı 2', K + '290/sosyal-bilgileri-7sinif-ders-kitabi-2kitap')
TUR1, TUR2 = ('MEB Türkçe ders kitabı 1', K + '287/turkce-7sinif-ders-kitabi-1kitap'), ('MEB Türkçe ders kitabı 2', K + '288/turkce-7sinif-ders-kitabi-2kitap')
DIN1 = ('MEB Din Kültürü ders kitabı', K + '516/din-kulturu-ve-ahlak-bilgisi-7sinif-ders-kitabi')
NOKTA, SAYI = ('TDK noktalama işaretleri', 'https://tdk.gov.tr/icerik/yazim-kurallari/noktalama-isaretleri-aciklamalar/'), ('TDK sayıların yazılışı', 'https://tdk.gov.tr/icerik/yazim-kurallari/sayilarin-yazilisi/')
KHAN = ('Khan Academy 7. sınıf matematik', 'https://tr.khanacademy.org/math/cc-seventh-grade-math')
BC = 'https://learnenglishteens.britishcouncil.org/grammar/a1-a2-grammar/'

KIDS = 'https://learnenglishkids.britishcouncil.org/grammar-vocabulary/grammar-practice/'

# (ders, ünite adı, dönem, [konular], [kaynaklar])
UNITE = [
    ('Türkçe', 'Hayat Boyu Gelişim', 1, ['tur-kelime', 'tur-noktalama'], [TUR1, NOKTA]),
    ('Türkçe', 'Bir Hilal Uğruna', 1, ['tur-cikarim', 'tur-anahtar', 'tur-dusunce', 'tur-sanat', 'tur-ikna', 'tur-ek'], [TUR1]),
    ('Türkçe', 'İletişim ve Sosyal İlişkiler', 1, ['tur-yazma', 'tur-yorum', 'tur-anlatim', 'tur-islev', 'tur-baglanti', 'tur-kavram', 'tur-anlam', 'tur-ozet', 'tur-siir', 'tur-zaman', 'tur-isaret'], [TUR1, NOKTA]),
    ('Türkçe', 'Türk Sanatı', 2, ['tur-zitlik', 'tur-ortuk'], [TUR2]),
    ('Türkçe', 'Okuma Kültürü', 2, ['tur-zarf', 'tur-istek', 'tur-sayi'], [TUR2, SAYI, NOKTA]),
    ('Türkçe', 'Hak ve Sorumluluklar', 2, ['tur-hikaye', 'tur-olumsuz'], [TUR2]),
    ('Matematik', 'Sayılar ve Nicelikler 1', 1, ['mat-tam', 'mat-ondalik', 'mat-sirala', 'mat-rasyonel'], [MAT1, KHAN]),
    ('Matematik', 'Geometrik Nicelikler 1', 1, ['mat-gorunum', 'mat-acinim', 'mat-yuzey', 'mat-hacim', 'mat-problem'], [MAT1, KHAN]),
    ('Matematik', 'İstatistiksel Araştırma Süreci', 1, ['mat-arastirma', 'mat-veri'], [MAT1, KHAN]),
    ('Matematik', 'Dönüşüm', 1, ['mat-yansima', 'mat-insa'], [MAT1, KHAN]),
    ('Matematik', 'Geometrik Şekiller', 2, ['mat-ucgen'], [MAT2, KHAN]),
    ('Matematik', 'Sayılar ve Nicelikler 2', 2, ['mat-oran', 'mat-oranti', 'mat-yuzde'], [MAT2, KHAN]),
    ('Matematik', 'Veriden Olasılığa', 2, ['mat-olasilik', 'mat-olay'], [MAT2, KHAN]),
    ('Matematik', 'Cebirsel Düşünme ve Değişimler', 2, ['mat-cebir', 'mat-denklem', 'mat-esitsizlik', 'mat-ispat', 'mat-algoritma'], [MAT2, KHAN]),
    ('Matematik', 'Geometrik Nicelikler 2', 2, ['mat-daire', 'mat-dilim', 'mat-yamuk'], [MAT2, KHAN]),
    ('Fen Bilimleri', 'Uzay Çağı', 1, ['fen-uzay', 'fen-yildiz'], [FEN1]),
    ('Fen Bilimleri', 'Kuvvet ve Enerjiyi Keşfedelim', 1, ['fen-is', 'fen-enerji'], [('Deney: Enerji Kaykay Parkı', P + 'energy-skate-park-basics'), FEN1]),
    ('Fen Bilimleri', 'Vücudumuzdaki Sistemler', 1, ['fen-sindirim', 'fen-dolasim', 'fen-solunum', 'fen-bosaltim', 'fen-organ'], [FEN1]),
    ('Fen Bilimleri', 'Işığın Kırılması ve Mercekler', 2, ['fen-kirilma', 'fen-mercek'], [('Deney: Bükülen Işık', P + 'bending-light'), FEN2]),
    ('Fen Bilimleri', 'Maddenin Doğasına Yolculuk', 2, ['fen-atom', 'fen-element', 'fen-periyodik', 'fen-karisim', 'fen-cozunme', 'fen-ayirma'], [('Deney: Atom Oluştur', P + 'build-an-atom'), FEN2]),
    ('Fen Bilimleri', 'Elektriklenme', 2, ['fen-yuk', 'fen-elektriklenme'], [('Deney: Balonlar ve Durgun Elektrik', P + 'balloons-and-static-electricity/about'), FEN2]),
    ('Fen Bilimleri', 'Sürdürülebilir Yaşam ve Enerji', 2, ['fen-besin', 'fen-surdur'], [FEN2]),
    ('Sosyal Bilgiler', 'Birlikte Yaşamak', 1, ['sos-iletisim', 'sos-firsat', 'sos-milli'], [SOS1]),
    ('Sosyal Bilgiler', 'Evimiz Dünya', 1, ['sos-kuresel'], [SOS1]),
    ('Sosyal Bilgiler', 'Ortak Mirasımız', 1, ['sos-cihan', 'sos-yenilik', 'sos-kultur'], [SOS1]),
    ('Sosyal Bilgiler', 'Yaşayan Demokrasimiz', 2, ['sos-nitelik', 'sos-yonetim', 'sos-demokrasi', 'sos-sorun'], [SOS2]),
    ('Sosyal Bilgiler', 'Hayatımızdaki Ekonomi', 2, ['sos-kalkinma', 'sos-dongu'], [SOS2]),
    ('Sosyal Bilgiler', 'Teknoloji ve Sosyal Bilimler', 2, ['sos-gelecek', 'sos-bilimler', 'sos-problem'], [SOS2]),
    ('İngilizce', 'Appearance and Personality', 1, ['ing-appearance'], [('British Council: Comparatives', BC + 'comparative-superlative-adjectives')]),
    ('İngilizce', 'Sports', 1, ['ing-sports'], [('British Council: Adverbs of frequency', BC + 'adverbs-frequency'), ('British Council: Present simple', BC + 'present-simple')]),
    ('İngilizce', 'Biographies', 1, ['ing-past'], [('British Council: Past simple, düzenli fiiller', BC + 'past-simple-regular-verbs'), ('British Council: Past simple, düzensiz fiiller', BC + 'past-simple-irregular-verbs')]),
    ('İngilizce', 'Wild Animals', 1, ['ing-animals'], [('British Council: Must, should', BC + 'have-must-should-obligation-advice')]),
    ('İngilizce', 'Television', 1, ['ing-tv'], [('British Council Kids: Like + -ing', KIDS + 'like-ing'), ('British Council Kids: Past simple soruları', KIDS + 'past-simple-questions')]),
    ('İngilizce', 'Celebrations', 2, ['ing-celebrations'], [('British Council Kids: Much ve many', KIDS + 'much-many'), ('British Council Kids: Sayılabilen ve sayılamayan isimler', KIDS + 'nouns-countable-uncountable')]),
    ('İngilizce', 'Dreams', 2, ['ing-dreams'], [('British Council: Will', KIDS + 'will-future-predictions')]),
    ('İngilizce', 'Public Buildings', 2, ['ing-public'], [('British Council Kids: Infinitives (to + fiil)', KIDS + 'infinitives')]),
    ('İngilizce', 'Environment', 2, ['ing-environment'], [('British Council: Have to, must', BC + 'have-must-should-obligation-advice')]),
    ('Din Kültürü', 'Melek ve Ahiret İnancı', 1, ['din-melek', 'din-ahiret', 'din-kazanim', 'din-nas'], [DIN1]),
    ('Din Kültürü', 'Hac, Umre ve Kurban', 1, ['din-hac', 'din-kurban', 'din-kultur', 'din-kafirun'], [DIN1]),
    ('Din Kültürü', 'İslam Düşüncesinde Yorumlar', 1, ['din-yorum'], [DIN1]),
    ('İngilizce', 'Planets', 2, ['ing-planets'], [('British Council: Comparatives', BC + 'comparative-superlative-adjectives')]),
]
# Öğrenci henüz seçim yapmadıysa varsayılan "şu anki konu" (29 Aralık 2026 listesine göre).
VARSAYILAN = {'Türkçe': 'tur-anlam', 'Matematik': 'mat-problem', 'Fen Bilimleri': 'fen-organ', 'Sosyal Bilgiler': 'sos-yenilik', 'İngilizce': 'ing-tv', 'Din Kültürü': 'din-yorum'}
