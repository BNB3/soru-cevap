# Çözgü'nün bütün konu anlatımları ve soruları bu dosyadadır.
# Değiştirdikten sonra:  python icerik.py   (icerik/ klasörünü yeniden oluşturur)
import json, random, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
KONU, TEST = [], []
MAT, TUR, FEN, SOS, ING, DIN = 'Matematik', 'Türkçe', 'Fen Bilimleri', 'Sosyal Bilgiler', 'İngilizce', 'Din Kültürü'


def soru(id, ders, konu, s, dogru, yanlis, acik, metin=None):
    sec = [dogru] + yanlis
    random.Random('cozgu' + id).shuffle(sec)
    q = dict(id=id, ders=ders, konu=konu, soru=s, secenekler=sec, dogru=sec.index(dogru), aciklama=acik)
    if metin:
        q['metin'] = metin
    return q


def konu(id, ders, baslik, anlatim, ornek, cozum, dikkat, sorular):
    qs = [soru(f'{id}-{i}', ders, baslik, *s) for i, s in enumerate(sorular, 1)]
    KONU.append(dict(id=id, ders=ders, baslik=baslik, anlatim=anlatim, ornek=ornek, cozum=cozum, dikkat=dikkat, testId='k-' + id))
    TEST.append(dict(id='k-' + id, tur='konu', baslik=baslik, aciklama='', sorular=qs))


def _bul(id):
    return next(k for k in KONU if k['id'] == id), next(t for t in TEST if t['id'] == 'k-' + id)


def ek(id, sorular):
    k, t = _bul(id)
    n = len(t['sorular'])
    t['sorular'] += [soru(f'{id}-{i}', k['ders'], k['baslik'], *s) for i, s in enumerate(sorular, n + 1)]


def sekil(id, konu_sekli, soru_sekilleri):
    k, t = _bul(id)
    if konu_sekli:
        k['sekil'] = konu_sekli
    for i, svg in soru_sekilleri.items():
        t['sorular'][i - 1]['sekil'] = svg


# ---------------------------------------------------------------- TÜRKÇE
konu('tur-kelime', TUR, 'Kelimenin anlamını metinden tahmin etme', [
    'Bilmediğin bir kelimeyle karşılaşınca hemen durma. Önce cümlenin tamamını, sonra bir önceki ve bir sonraki cümleyi oku. Yazar çoğu zaman ipucu bırakır.',
    'İpucu türleri: açıklama (“yani”, “demek ki”), zıtlık (“ama”, “oysa”), örnek (“gibi”, “örneğin”) ve neden-sonuç (“bu yüzden”).',
    'Tahminini kontrol et: Kelimenin yerine tahminini koy. Cümle hâlâ anlamlıysa tahminin büyük olasılıkla doğrudur. Son olarak sözlüğe bak.'],
    '“Dedem çok kanaatkâr bir insandı. Azla yetinir, elindekine şükrederdi.” Kanaatkâr ne demektir?',
    'İkinci cümle kelimeyi açıklıyor: azla yetinen. Yerine koyalım: “Dedem azla yetinen bir insandı.” Anlamlı, demek ki tahmin doğru.',
    'Yazılıda yalnızca anlamı yazma. “Çünkü metinde … deniyor” diyerek ipucunu da göster.', [
    ('“Yolculuk o kadar meşakkatliydi ki köye vardıklarında hiçbirinin adım atacak gücü kalmamıştı.” Bu cümlede “meşakkatli” sözcüğünün anlamı nedir?', 'Zorlu, yorucu', ['Kısa', 'Eğlenceli', 'Sessiz'], 'Kimsenin gücünün kalmaması, yolculuğun yorucu olduğunu gösteren ipucudur.'),
    ('“Kardeşi çok konuşkandı, o ise ketumdu; sır verdiğinizde kimseye söylemezdi.” “Ketum” sözcüğünün anlamı nedir?', 'Sır saklayan', ['Çok gülen', 'Çabuk kızan', 'Sırları anlatan'], '“O ise” zıtlık bildirir, “kimseye söylemezdi” de sözcüğü açıklar.'),
    ('Bilmediğimiz bir sözcüğün anlamını tahmin ederken ilk olarak ne yapmalıyız?', 'Cümledeki ve çevresindeki ipuçlarına bakmalıyız.', ['Sözcüğü atlayıp unutmalıyız.', 'Metni okumayı bırakmalıyız.', 'Sözcüğün harf sayısına bakmalıyız.'], 'Önce metnin bağlamından tahmin edilir, sonra sözlükten kontrol edilir.'),
    ('“Usta, yıllarca aynı titizlikle çalıştı; en küçük bir kusuru bile gözden kaçırmadı.” “Titizlik” sözcüğüne en yakın anlam hangisidir?', 'Özen', ['Acele', 'Korku', 'Merak'], 'Küçük kusurları bile kaçırmamak, özenli çalışmayı anlatır.')])

P1 = 'Mahallemizdeki eski fırın kapanınca herkes üzüldü. Fırıncı Hasan Usta son gün ekmekleri parasız dağıttı. Kapıya astığı kâğıtta tek bir cümle vardı: “Ekmeğimin tadı sizin selamınızdandı.” O günden sonra marketten aldığımız ekmek hep biraz eksik geldi.'
konu('tur-cikarim', TUR, 'Metinden çıkarım yapma', [
    'Çıkarım, yazarın açıkça söylemediği ama ipuçlarıyla sezdirdiği şeyi bulmaktır. Formülü basit: metindeki kanıt + bildiklerin = çıkarım.',
    'Yüzey anlamı metinde yazılı olandır (“Fırın kapandı.”). Derin anlam ise satır aralarındadır (“Mahalleli ile fırıncı arasında bir bağ vardı.”).',
    'Her çıkarımını metinden bir kanıtla destekle. Kanıt gösteremiyorsan o çıkarım değil, hayal gücüdür.'],
    '“Ayşe pencereden baktı, şemsiyesini alıp çıktı.” Hava nasıldır?',
    'Metin “yağmur yağıyor” demiyor. Kanıt: pencereden baktıktan sonra şemsiye aldı. Bildiğim: şemsiye yağmurda kullanılır. Çıkarım: hava yağmurlu ya da yağmak üzere.',
    'Metinde hiç söz edilmeyen bir bilgiyi çıkarım gibi yazma.', [
    ('Bu metinden aşağıdakilerden hangisi çıkarılabilir?', 'Hasan Usta mahalleliyle bağına değer veriyordu.', ['Hasan Usta yeni bir fırın açacaktı.', 'Mahalleli ekmeğin fiyatından şikâyetçiydi.', 'Marketin ekmekleri bayattı.'], 'Kâğıttaki cümle ve ekmekleri parasız dağıtması bunu gösterir. Diğerlerinin metinde kanıtı yok.', P1),
    ('“Marketten aldığımız ekmek hep biraz eksik geldi.” cümlesiyle anlatılmak istenen nedir?', 'Fırındaki samimiyetin özlendiği', ['Ekmeklerin küçüldüğü', 'Marketin yanlış tarttığı', 'Ekmeğin pahalılaştığı'], 'Eksik olan ekmeğin gramajı değil, selamlaşma ve yakınlıktır.', P1),
    ('Bu metinde açıkça yazan, çıkarım gerektirmeyen bilgi hangisidir?', 'Son gün ekmekler parasız dağıtıldı.', ['Hasan Usta duygusal bir insandı.', 'Mahallede insanlar birbirini tanıyordu.', 'Yazar eski günleri özlüyordu.'], 'Diğerleri doğru olabilir ama satır aralarından çıkarılır. Parasız dağıtıldığı doğrudan yazıyor.', P1),
    ('“Emre sınav kâğıdını katlayıp çantasının en dibine koydu, evde de sınavdan hiç söz etmedi.” Bu cümleden Emre için ne çıkarılabilir?', 'Sınavı muhtemelen kötü geçmiştir.', ['Sınava hiç girmemiştir.', 'Çantası çok doludur.', 'Sınavdan tam puan almıştır.'], 'Kâğıdı saklaması ve konuyu açmaması, sonuçtan hoşnut olmadığını düşündürür.')])

P2 = 'Arılar yalnızca bal yapmaz. Çiçekten çiçeğe konarken polen taşır, böylece bitkilerin çoğalmasını sağlar. Yediğimiz pek çok meyve ve sebze bu tozlaşma sayesinde oluşur. Tarım ilaçlarının bilinçsiz kullanımı ise arıların sayısını azaltmaktadır.'
konu('tur-anahtar', TUR, 'Anahtar kelimeler', [
    'Anahtar kelimeler, metnin konusunu tek başına anlatabilen birkaç kelimedir. İnternette bu metni aramak istesen yazacağın kelimeleri düşün.',
    'Nasıl bulunur? Tekrar eden ya da eş anlamlısıyla geçen kelimelere bak. Sonra kendine sor: “Bu kelimeyi çıkarırsam metnin konusu değişir mi?” Değişiyorsa anahtardır.',
    'Yazılıda anahtar kelimenin metinle ilişkisini de yazman istenebilir: “Arı, çünkü bütün cümleler arıların doğadaki görevini anlatıyor.”'],
    '“Geri dönüşüm, atıkların yeniden ham maddeye çevrilmesidir. Cam ve kâğıt atıklar kumbaralara atılmalıdır.” Anahtar kelimeleri bul.',
    'Geri dönüşüm, atık, ham madde. “Atılmalıdır” ya da “yeniden” gibi kelimeler konuyu tek başına anlatmaz.',
    '“Ve, çok, için, daha” gibi her metinde geçebilen kelimeler anahtar kelime olmaz.', [
    ('Bu metnin anahtar kelimeleri hangi seçenekte doğru verilmiştir?', 'arı, polen, tozlaşma', ['yalnızca, böylece, pek çok', 'yediğimiz, sayısını, konarken', 'bal, sebze, ilaç'], 'Metnin konusu arıların tozlaşmadaki görevidir.', P2),
    ('Anahtar kelimenin özelliği hangisidir?', 'Metnin konusunu yansıtması', ['Metindeki en uzun kelime olması', 'Her zaman ilk cümlede geçmesi', 'Mutlaka özel isim olması'], 'Anahtar kelime uzunluğuna ya da yerine göre değil, konuyla ilişkisine göre seçilir.'),
    ('“Uyku sırasında beyin, gün içinde öğrenilenleri düzenler. Yeterince uyumayan öğrencilerin hafızası zayıflar.” Bu metnin anahtar kelimeleri hangisidir?', 'uyku, beyin, hafıza', ['sırasında, içinde, gün', 'öğrenci, zayıf, yeterince', 'düzen, okul, gece'], 'Metin uykunun beyin ve hafızayla ilişkisini anlatıyor.'),
    ('Bu metne en uygun başlık hangisidir?', 'Arıların Görünmeyen Emeği', ['Balın Faydaları', 'Çiçek Yetiştirme Yolları', 'Sağlıklı Beslenme'], 'Metin baldan çok, arıların pek bilinmeyen tozlaşma görevini anlatır.', P2)])

konu('tur-dusunce', TUR, 'Düşünceyi geliştirme yolları', [
    'Yazar düşüncesini inandırıcı ve anlaşılır kılmak için bazı yollara başvurur.',
    'Tanımlama: “Nedir?” sorusuna cevap verir. Örnekleme: “örneğin, mesela, gibi” ile somutlaştırır. Karşılaştırma: iki şeyi benzerlik veya farkla ele alır (“daha, ise, oysa”).',
    'Tanık gösterme: alanında tanınan birinin sözünü aktarır. Sayısal verilerden yararlanma: sayı, oran, araştırma sonucu kullanır. Benzetme: bir şeyi başka bir şeye benzetir (“gibi, sanki”).'],
    '“Kitap, bilginin saklandığı araçtır. Örneğin romanlar bize başka hayatları gösterir.” Hangi yollar kullanılmış?',
    'İlk cümle “Kitap nedir?” sorusunu cevaplıyor: tanımlama. İkinci cümlede “örneğin” var: örnekleme.',
    'Birinin adının geçmesi tek başına tanık gösterme değildir. O kişinin sözü, düşünceyi desteklemek için aktarılmalıdır.', [
    ('“Deneme, yazarın bir konudaki kişisel görüşlerini anlattığı yazı türüdür.” cümlesinde hangi yola başvurulmuştur?', 'Tanımlama', ['Karşılaştırma', 'Tanık gösterme', 'Sayısal verilerden yararlanma'], 'Cümle “Deneme nedir?” sorusuna cevap veriyor.'),
    ('“Araştırmaya göre öğrencilerin yüzde 62’si günde yarım saatten az kitap okuyor.” cümlesinde hangi yol kullanılmıştır?', 'Sayısal verilerden yararlanma', ['Benzetme', 'Tanımlama', 'Karşılaştırma'], 'Yüzde ve süre bilgisi sayısal veridir.'),
    ('“Köyde sabah horoz sesiyle başlar, şehirde ise korna sesiyle.” cümlesinde hangi yol kullanılmıştır?', 'Karşılaştırma', ['Tanık gösterme', 'Tanımlama', 'Sayısal verilerden yararlanma'], 'Köy ile şehir farkları yönünden karşılaştırılmış. “İse” ipucudur.'),
    ('Aşağıdakilerin hangisinde tanık gösterme vardır?', 'Atatürk’ün “Hayatta en hakiki mürşit ilimdir.” sözü, bilime verilmesi gereken önemi anlatır.', ['Atatürk 1881 yılında Selanik’te doğdu.', 'Bilim, sistemli bilgi birikimidir.', 'Bilim insanları karıncalar gibi çalışır.'], 'Düşünceyi desteklemek için tanınan birinin sözü aktarılmış.')])

konu('tur-sanat', TUR, 'Söz sanatları', [
    'Söz sanatları anlatımı daha etkili ve canlı yapar.',
    'Benzetme: bir varlık, özelliği daha güçlü olana benzetilir (“Pamuk gibi elleri vardı.”). Kişileştirme: insan dışındaki varlığa insan özelliği verilir (“Rüzgâr şarkı söylüyordu.”). Konuşturma: insan dışındaki varlık konuşturulur; her konuşturmada kişileştirme de vardır.',
    'Abartma: bir durum olduğundan çok büyük ya da küçük gösterilir (“Dünya kadar işim var.”). Karşıtlık: zıt kavramlar bir arada kullanılır (“Ağlarım, güleriz birlikte.”).'],
    '“Yaşlı çınar, bütün gün gelip geçeni süzdü.” Hangi sanat var, anlatıma ne katıyor?',
    'Süzmek (dikkatle bakmak) insana özgüdür, çınara verilmiş: kişileştirme. Ağacı mahallenin bir üyesi gibi canlı gösteriyor.',
    'Yazılıda sanatın adını yazıp bırakma. Hangi sözle yapıldığını ve anlatıma ne kattığını da yaz.', [
    ('“Güneş, dağların ardından gülümseyerek bize baktı.” cümlesinde hangi söz sanatı vardır?', 'Kişileştirme', ['Abartma', 'Karşıtlık', 'Konuşturma'], 'Gülümsemek ve bakmak insana özgüdür. Güneş konuşmadığı için konuşturma değildir.'),
    ('“Bir ah çeksem karşıki dağlar yıkılır.” dizesinde hangi söz sanatı vardır?', 'Abartma', ['Konuşturma', 'Benzetme', 'Karşıtlık'], 'Bir ahla dağların yıkılması gerçekte olamayacak kadar büyütülmüştür.'),
    ('“Karınca, ‘Yazın çalışan kışın rahat eder.’ dedi.” cümlesindeki sanat hangisidir?', 'Konuşturma', ['Abartma', 'Karşıtlık', 'Benzetme'], 'İnsan dışındaki bir varlık konuşturulmuştur.'),
    ('Aşağıdakilerin hangisinde benzetme vardır?', 'Çocuk ceylan gibi koşuyordu.', ['Çocuk okula koşarak gitti.', 'Bahar kapımızı çaldı.', 'Bin kere söyledim, dinlemedin.'], 'Çocuk hızı yönünden ceylana benzetilmiş. Kapı çalan bahar kişileştirme, bin kere ise abartmadır.')])

konu('tur-ikna', TUR, 'İkna etme teknikleri', [
    'Reklamlar, konuşmalar ve köşe yazıları bizi bir şeye inandırmaya çalışır. Bunun için bazı teknikler kullanır.',
    'Duygulara seslenme: sevgi, korku, acıma gibi duyguları harekete geçirir. Mantığa seslenme: kanıt, neden-sonuç ve veri sunar. Güvenilir kişiye başvurma: uzman ya da tanınan birini kullanır.',
    'Çoğunluğa uyma: “Herkes bunu yapıyor.” der. Aciliyet: “Son gün, kaçırma!” der. Tekrar: aynı sözü yineleyerek akılda kalır.'],
    '“Diş hekimleri öneriyor: Günde iki kez fırçalayın, çürük riskini azaltın.” Hangi teknikler var?',
    'Diş hekimleri: güvenilir kişiye başvurma. Çürük riskinin azalması: mantığa seslenme. İkisi birbirini destekliyor; uzman söylüyor, nedenini de açıklıyor.',
    '“Herkes yapıyor” demek bir şeyin doğru olduğunu kanıtlamaz.', [
    ('“Milyonlarca kişi bu uygulamayı kullanıyor, sen hâlâ indirmedin mi?” Bu reklamda hangi ikna tekniği kullanılmıştır?', 'Çoğunluğa uyma', ['Güvenilir kişiye başvurma', 'Mantığa seslenme', 'Acıma duygusuna seslenme'], 'Çok kişinin kullanması, senin de kullanman için neden olarak gösteriliyor.'),
    ('“Bu gece sokakta üşüyen yavru bir kedi var. Bir kap mama onun umudu olabilir.” Hangi teknik kullanılmıştır?', 'Duygulara seslenme', ['Aciliyet', 'Çoğunluğa uyma', 'Sayısal kanıt sunma'], 'Okurun merhamet duygusu harekete geçiriliyor.'),
    ('“Emniyet kemeri takın; çünkü kaza anında öne savrulmanızı engeller.” Hangi teknik kullanılmıştır?', 'Mantığa seslenme', ['Çoğunluğa uyma', 'Tekrar', 'Tanınan kişiye başvurma'], 'Öneri, nedeni açıklanarak sunuluyor.'),
    ('“Yalnızca bugün! Son 3 ürün!” ifadesi insanı neden etkiler?', 'Fırsatı kaçırma kaygısı oluşturduğu için', ['Ürünün kalitesini kanıtladığı için', 'Uzman görüşü sunduğu için', 'Ürünü tanımladığı için'], 'Aciliyet tekniği, düşünmeden hızlı karar vermeye iter.')])

konu('tur-yazma', TUR, 'Yazma: plan, hitap ve düzen', [
    'Yazılının en yüksek puanlı sorusu yazma sorusudur: 24 puan. Yazmaya başlamadan önce 2 dakika plan yap: Kime yazıyorum? Neden yazıyorum? Hangi üç şeyi söyleyeceğim?',
    'Düzen: Girişte konuyu tanıt. Gelişmede düşünceni neden ve örnekle açıkla. Sonuçta düşünceni bir cümleyle topla. Her bölüm ayrı paragraf olsun.',
    'Mektup ve e-postada hitapla başla, uygun bir sözle bitir. Müdüre “Sayın Müdürüm, … Saygılarımla.”, arkadaşına “Sevgili Ece, … Sevgiler.” yazılır.'],
    'Okul müdürüne, okula bisiklet park yeri yapılmasını isteyen kısa bir yazı yaz.',
    'Sayın Müdürüm,\nBirçok öğrenci okula bisikletle geliyor ancak bisikletlerimizi bırakacak güvenli bir yer yok. Geçen hafta iki arkadaşımızın bisikleti yağmurda paslandı. Bahçeye üstü kapalı bir park yeri yapılırsa hem bisikletlerimiz korunur hem de daha çok öğrenci bisiklet kullanır. İlginiz için teşekkür ederim.\nSaygılarımla,\n7-A sınıfı öğrencisi',
    'Son 3 dakikayı kontrole ayır: büyük harf, nokta, “de/da” ve “ki” yazımı, soru eki “mi”.', [
    ('Belediye başkanına yazılacak bir e-posta için en uygun başlangıç hangisidir?', 'Sayın Başkanım,', ['Selam başkan,', 'Canım başkanım,', 'Hey, bir şey diyecektim.'], 'Resmî yazışmada saygılı hitap kullanılır.'),
    ('Yazmaya başlamadan önce ilk yapılması gereken hangisidir?', 'Amacı ve kime yazılacağını belirlemek', ['Sonuç cümlesini yazmak', 'Yazım yanlışlarını düzeltmek', 'Süslü sözcükler seçmek'], 'Konu, dil ve hitap; amaca ve okura göre seçilir.'),
    ('Aşağıdaki cümlelerin hangisinin yazımı doğrudur?', 'Sen de bizimle gelecek misin?', ['Sende bizimle gelecek misin?', 'Sen de bizimle gelecekmisin?', 'Sen de bizim le gelecek misin?'], '“Dahi” anlamındaki “de” ve soru eki “mi” ayrı yazılır.'),
    ('Gelişme bölümünde ne yapılır?', 'Düşünce nedenler ve örneklerle açıklanır.', ['Yalnızca hitap yazılır.', 'Yazı tek cümleyle bitirilir.', 'Konuyla ilgisiz bilgiler eklenir.'], 'Giriş tanıtır, gelişme açıklar, sonuç toparlar.')])

# ---------------------------------------------------------------- MATEMATİK
konu('mat-rasyonel', MAT, 'Rasyonel sayılarla işlemler ve problemler', [
    'Toplama ve çıkarmada paydalar eşitlenir, paylar toplanır veya çıkarılır, payda aynen kalır.',
    'Çarpmada pay ile pay, payda ile payda çarpılır. Bölmede birinci sayı aynen yazılır, ikinci ters çevrilip çarpılır.',
    'İşaret kuralı (çarpma ve bölme): aynı işaretliler artı, farklı işaretliler eksi verir. Problemlerde “kalanın” sözüne dikkat et; oran bütünden değil, kalandan alınır.'],
    '60 sayfalık kitabın önce 1/4’ünü, sonra kalanın 2/3’ünü okuyan birinin kaç sayfası kalır?',
    'İlk gün: 60 × 1/4 = 15, kalan 45. İkinci gün: 45 × 2/3 = 30, kalan 15 sayfa.',
    'Toplamada paydaları toplama: 1/2 + 1/3 = 2/5 değildir, 5/6’dır.', [
    ('(−3/4) + 1/2 işleminin sonucu kaçtır?', '−1/4', ['1/4', '−2/6', '−5/4'], '1/2 = 2/4. −3/4 + 2/4 = −1/4.'),
    ('(−2/3) × 9/4 işleminin sonucu kaçtır?', '−3/2', ['3/2', '−11/7', '−2/3'], 'Çarpım −18/12, sadeleşince −3/2 olur.'),
    ('3/5 ÷ (−6/10) işleminin sonucu kaçtır?', '−1', ['1', '−9/25', '−3'], '3/5 × (−10/6) = −30/30 = −1.'),
    ('120 TL’si olan Zeynep, parasının 2/5’iyle kitap, kalan parasının 1/3’üyle kalem alıyor. Geriye kaç TL’si kalır?', '48', ['24', '32', '72'], 'Kitap 48 TL, kalan 72 TL. Kalem 24 TL, geriye 72 − 24 = 48 TL kalır.'),
    ('Deniz seviyesine göre −120,5 metrede olan bir denizaltı 45,5 metre yükseliyor. Yeni konumu kaç metredir?', '−75', ['−166', '75', '−85'], '−120,5 + 45,5 = −75.')])

konu('mat-gorunum', MAT, 'Eş küplerle yapılar ve görünümleri', [
    'Bir yapıya tam üstten, önden ve yandan bakınca derinlik kaybolur, yalnızca kareler görünür.',
    'Üstten görünüm: tabanda dolu olan yer sayısı kadar kare. Yükseklik görünmez. Önden ve yandan görünüm: her sütunun en yüksek küpü kadar kare.',
    'En kolay yol: tabanı kuş bakışı çiz ve her karenin içine o sütunda kaç küp olduğunu yaz. Bütün sayıları toplarsan küp sayısını bulursun.'],
    'Yan yana 2 küp var, soldakinin üstüne 1 küp daha konuyor. Önden ve üstten görünümde kaçar kare vardır?',
    'Önden: sol sütun 2, sağ sütun 1, toplam 3 kare. Üstten: 2 dolu yer, 2 kare.',
    'Arkada kalan küpler görünmeyebilir ama yapıda vardır. Yalnızca gördüğünü sayma.', [
    ('Tabanda 2 × 2 düzeninde 4 küp var, bir köşesinin üstüne 1 küp daha konuyor. Üstten görünümde kaç kare vardır?', '4', ['5', '1', '3'], 'Üstten bakınca yükseklik görünmez, tabandaki 4 yer görünür.'),
    ('Aynı yapının (2 × 2 taban, bir köşesinin üstünde 1 küp) önden görünümünde kaç kare vardır?', '3', ['4', '5', '2'], 'Bir sütun 2, diğer sütun 1 yüksekliktedir: 2 + 1 = 3.'),
    ('Yan yana dizili 3 küpün ortadakinin üstüne 2 küp daha konuyor. Yapıya soldan bakıldığında kaç kare görünür?', '3', ['5', '1', '2'], 'Soldan tek sütun görünür ve en yüksek yer 3 küptür.'),
    ('Aşağıdaki yapılardan hangisinin önden, üstten ve yandan görünümleri aynıdır?', '2 × 2 × 2 düzeninde 8 küp', ['Yan yana 3 küp', 'Üst üste 2 küp', '2 × 3 düzeninde tek kat 6 küp'], 'Bütün yönlerden 2 × 2’lik kare görünür.')])

konu('mat-yuzey', MAT, 'Dikdörtgenler prizmasının yüzey alanı', [
    'Prizmayı kutu gibi düşün. Açarsan 6 dikdörtgen yüz görürsün ve karşılıklı yüzler eştir.',
    'Ayrıtlar a, b, c ise yüzey alanı = 2 × (a×b + a×c + b×c). Küpte 6 yüz de aynıdır: 6 × a × a.',
    'Kaplama, boyama, paketleme soruları yüzey alanı sorar. Birim karedir: cm², m².'],
    'Ayrıtları 6 cm, 3 cm ve 2 cm olan kutuyu kaplamak için en az kaç cm² kâğıt gerekir?',
    '6×3 = 18, 6×2 = 12, 3×2 = 6. Toplam 36, iki katı 72 cm².',
    'Kutunun kapağı yoksa ya da tabanı boyanmıyorsa o yüzü hesaba katma.', [
    ('Ayrıtları 5 cm, 4 cm ve 3 cm olan dikdörtgenler prizmasının yüzey alanı kaç cm²’dir?', '94', ['47', '60', '120'], '2 × (20 + 15 + 12) = 94. 60 ise hacmidir.'),
    ('Bir ayrıtı 4 cm olan küpün yüzey alanı kaç cm²’dir?', '96', ['64', '16', '48'], 'Bir yüz 16 cm², 6 yüz 96 cm².'),
    ('Tabanı 10 cm × 6 cm, yüksekliği 5 cm olan üstü açık bir kutunun dışı kaplanacak. Taban dâhil kaç cm² kâğıt gerekir?', '220', ['280', '160', '300'], 'Taban 60, yan yüzler 2×50 + 2×30 = 160. Toplam 220. Kapak olmadığı için bir 60 eksiktir.'),
    ('Bir küpün ayrıt uzunluğu 2 katına çıkarılırsa yüzey alanı kaç katına çıkar?', '4', ['2', '6', '8'], 'Her yüzün iki kenarı da 2 katına çıkar: 2 × 2 = 4 kat.')])

konu('mat-hacim', MAT, 'Hacim ve hacim birimleri', [
    'Hacim, cismin kapladığı yerdir. Dikdörtgenler prizmasında hacim = en × boy × yükseklik. Birimi küptür: cm³, m³.',
    '1 m³ = 1000 dm³, 1 dm³ = 1000 cm³. Her adım 1000’dir, çünkü üç boyut da 10 kat değişir.',
    'Sıvı bağlantısı: 1 dm³ = 1 litre, 1 m³ = 1000 litre, 1 cm³ = 1 mL.'],
    'Boyutları 40 cm, 25 cm ve 20 cm olan akvaryum kaç litre su alır?',
    '40 × 25 × 20 = 20 000 cm³. 1000 cm³ = 1 L olduğundan 20 litre.',
    'İşleme başlamadan önce bütün uzunlukları aynı birime çevir.', [
    ('2 m³ kaç litredir?', '2000', ['20', '200', '20 000'], '1 m³ = 1000 L, 2 m³ = 2000 L.'),
    ('İçten boyutları 50 cm, 30 cm ve 40 cm olan akvaryumun yarısı suyla dolu. İçinde kaç litre su vardır?', '30', ['60', '3', '300'], '50×30×40 = 60 000 cm³ = 60 L. Yarısı 30 L.'),
    ('8 cm × 6 cm × 4 cm boyutlarındaki kutuya, ayrıtı 2 cm olan küplerden en çok kaç tane sığar?', '24', ['96', '192', '48'], '8÷2 = 4, 6÷2 = 3, 4÷2 = 2. 4 × 3 × 2 = 24.'),
    ('Hacmi 180 cm³, taban ayrıtları 9 cm ve 5 cm olan prizmanın yüksekliği kaç cm’dir?', '4', ['45', '14', '20'], 'Taban alanı 45. 180 ÷ 45 = 4.')])

konu('mat-veri', MAT, 'Veri: ortalama, ortanca, tepe değer, grafik', [
    'Aritmetik ortalama: toplam ÷ veri sayısı. Ortanca: veriler sıralanınca ortada kalan (iki tane varsa ortalamaları). Tepe değer: en çok tekrar eden. Açıklık: en büyük − en küçük.',
    'Ortalama mutlak sapma, verilerin ortalamaya ne kadar uzak olduğunu gösterir: her verinin ortalamaya uzaklığını bul, bunların ortalamasını al. Küçükse veriler birbirine yakındır.',
    'Zamanla değişen veriler çizgi grafiğiyle gösterilir. Çok uçta bir değer varsa ortalama yanıltabilir, ortanca daha iyi temsil eder.'],
    '3, 5, 5, 8, 9 verisinin ortalaması, ortancası, tepe değeri ve açıklığı kaçtır?',
    'Ortalama 30 ÷ 5 = 6. Ortanca 5. Tepe değer 5. Açıklık 9 − 3 = 6.',
    'Ortancayı bulmadan önce veriyi mutlaka küçükten büyüğe sırala.', [
    ('13, 7, 4, 9, 7 verisinin ortancası kaçtır?', '7', ['4', '8', '9'], 'Sıralayalım: 4, 7, 7, 9, 13. Ortadaki 7. 8 ise ortalamadır.'),
    ('Ortalaması 12 olan 5 sayılık bir veri grubuna 18 sayısı ekleniyor. Yeni ortalama kaç olur?', '13', ['15', '12', '18'], 'Eski toplam 60, yeni toplam 78. 78 ÷ 6 = 13.'),
    ('Harçlıklar (TL): 10, 11, 12, 13, 94. Grubu en iyi hangisi temsil eder?', 'Ortanca', ['Aritmetik ortalama', 'Açıklık', 'En büyük değer'], '94 uç değerdir ve ortalamayı 28’e çıkarır. Ortanca 12, gruba çok daha yakındır.'),
    ('2, 4, 6, 8 verisinin ortalama mutlak sapması kaçtır?', '2', ['5', '0', '6'], 'Ortalama 5. Uzaklıklar 3, 1, 1, 3. Toplam 8, 8 ÷ 4 = 2.'),
    ('Bir şehrin bir haftalık sıcaklık değişimini göstermek için en uygun grafik hangisidir?', 'Çizgi grafiği', ['Nesne grafiği', 'Daire grafiği', 'Sıklık tablosu'], 'Zamana bağlı değişim en iyi çizgi grafiğinde görülür.')])

# ---------------------------------------------------------------- FEN
konu('fen-is', FEN, 'İş, kinetik ve potansiyel enerji', [
    'Fende iş yapılması için iki şart var: cisme kuvvet uygulanmalı ve cisim o kuvvetin doğrultusunda yol almalı. İş = kuvvet × yol. Birimi joule (J).',
    'Kinetik enerji hareket enerjisidir. Kütle ve sürat arttıkça artar.',
    'Çekim potansiyel enerjisi yüksekten kaynaklanır; ağırlık ve yükseklik arttıkça artar. Esneklik potansiyel enerjisi ise gerilen veya sıkışan yay ve lastikte bulunur.'],
    'Bir kutu 20 N’luk kuvvetle kuvvet yönünde 5 m itiliyor. Yapılan iş kaç joule’dür?',
    'İş = 20 × 5 = 100 J.',
    'Duvarı itip yorulsan da duvar kıpırdamadıysa fen anlamında iş yapmamış olursun.', [
    ('Aşağıdakilerden hangisinde fen anlamında iş yapılmıştır?', 'Market arabasını iterek ilerletmek', ['Duvarı itmek ama kıpırdatamamak', 'Çantayı elinde tutup beklemek', 'Masada oturup ders çalışmak'], 'Araba kuvvet yönünde yol alıyor. Diğerlerinde kuvvet yönünde yol yok.'),
    ('30 N’luk kuvvet bir cismi kendi yönünde 4 m hareket ettiriyor. Yapılan iş kaç J’dür?', '120', ['34', '7,5', '26'], '30 × 4 = 120 J.'),
    ('Aynı süratle giden kamyon ile bisikletten hangisinin kinetik enerjisi daha büyüktür, neden?', 'Kamyonun, çünkü kütlesi daha büyüktür.', ['Bisikletin, çünkü daha hafiftir.', 'Eşittir, çünkü süratleri aynıdır.', 'İkisinin de kinetik enerjisi yoktur.'], 'Süratler eşitken kütlesi büyük olanın kinetik enerjisi büyüktür.'),
    ('Özdeş iki kitaptan biri 1. rafta, diğeri 3. rafta duruyor. Hangisi doğrudur?', '3. raftakinin çekim potansiyel enerjisi daha büyüktür.', ['1. raftakinin çekim potansiyel enerjisi daha büyüktür.', 'Çekim potansiyel enerjileri eşittir.', '3. raftakinin kinetik enerjisi daha büyüktür.'], 'Ağırlıklar eşit, yüksekte olanın potansiyel enerjisi fazladır. İkisi de durduğu için kinetik enerjileri yoktur.')])

konu('fen-enerji', FEN, 'Enerji dönüşümü ve korunumu', [
    'Enerji yok olmaz, yoktan da var olmaz; bir türden başka bir türe dönüşür. Buna enerjinin korunumu denir.',
    'Yüksekten bırakılan top düşerken potansiyel enerjisi azalır, kinetik enerjisi artar. Yukarı atılan topta tersi olur.',
    'Sürtünme varsa enerjinin bir kısmı ısı enerjisine dönüşür. Salıncağın yavaşlaması enerjinin yok olduğunu değil, ısıya dönüştüğünü gösterir.'],
    'Sürtünmesiz ortamda en üst noktada 80 J potansiyel enerjisi olan top durgunken bırakılıyor. Potansiyel enerjisi 30 J iken kinetik enerjisi kaç J’dür?',
    'Toplam 80 J olarak korunur. 80 − 30 = 50 J.',
    '“Enerji bitti” yerine “başka enerjiye dönüştü” demelisin.', [
    ('Sürtünmesiz ortamda bırakılan bir top düşerken hangisi gerçekleşir?', 'Potansiyel enerji azalır, kinetik enerji artar.', ['İkisi de azalır.', 'Potansiyel enerji artar, kinetik enerji azalır.', 'Toplam enerji artar.'], 'Yükseklik azalıyor, sürat artıyor, toplam değişmiyor.'),
    ('Sürtünmesiz ortamda toplam enerjisi 120 J olan cismin potansiyel enerjisi 45 J ise kinetik enerjisi kaç J’dür?', '75', ['165', '45', '120'], '120 − 45 = 75 J.'),
    ('Fren yapan bisikletin frenleri ısınıyor. Bunun nedeni nedir?', 'Kinetik enerjinin ısı enerjisine dönüşmesi', ['Isının kinetik enerjiye dönüşmesi', 'Enerjinin yok olması', 'Potansiyel enerjinin artması'], 'Sürtünme, hareket enerjisinin bir kısmını ısıya dönüştürür.'),
    ('Gerilmiş yaydan fırlayan okta enerji dönüşümü nasıldır?', 'Esneklik potansiyel → kinetik', ['Kinetik → esneklik potansiyel', 'Isı → kinetik', 'Kinetik → çekim potansiyel'], 'Gerilen yayda depolanan enerji, okun hareket enerjisine dönüşür.')])

konu('fen-sindirim', FEN, 'Sindirim sistemi', [
    'Besinlerin kana geçebilecek kadar küçük parçalara ayrılmasına sindirim denir. Yol: ağız → yutak → yemek borusu → mide → ince bağırsak → kalın bağırsak → anüs.',
    'Mekanik (fiziksel) sindirim: çiğneme ve midenin çalkalaması gibi, enzim kullanılmadan küçültme. Kimyasal sindirim: enzimlerle parçalama.',
    'Karbonhidrat sindirimi ağızda, protein sindirimi midede, yağların kimyasal sindirimi ince bağırsakta başlar. Karaciğer safra, pankreas ise enzim içeren öz su üretir. Besinler ince bağırsaktaki villuslardan kana geçer.'],
    'Ekmeği uzun süre çiğneyince neden tatlı gelir?',
    'Tükürükteki enzim, ekmekteki nişastayı (karbonhidrat) daha küçük şekerlere parçalamaya başlar. Yani kimyasal sindirim ağızda başlamıştır.',
    'Karaciğer ve pankreas yardımcı organdır, besinler içlerinden geçmez. Safra enzim içermez, yağları küçük damlalara ayırır.', [
    ('Proteinlerin kimyasal sindirimi nerede başlar?', 'Midede', ['Ağızda', 'Kalın bağırsakta', 'Yemek borusunda'], 'Ağızda karbonhidrat, midede protein sindirimi başlar.'),
    ('Besinlerin kana geçtiği villuslar hangi organdadır?', 'İnce bağırsak', ['Mide', 'Kalın bağırsak', 'Karaciğer'], 'Villuslar ince bağırsağın emilim yüzeyini artırır.'),
    ('Aşağıdakilerden hangisi mekanik sindirime örnektir?', 'Besinlerin dişlerle parçalanması', ['Nişastanın tükürükteki enzimle parçalanması', 'Proteinin mide enzimiyle parçalanması', 'Yağın pankreas enzimiyle parçalanması'], 'Mekanik sindirimde enzim görev almaz.'),
    ('Safranın görevi nedir?', 'Yağları küçük damlalara ayırmak', ['Proteinleri kana geçirmek', 'Suyu geri emmek', 'Karbonhidratı ağızda parçalamak'], 'Karaciğerde üretilen safra, yağların fiziksel olarak küçülmesini sağlar.')])

konu('fen-dolasim', FEN, 'Dolaşım sistemi ve kan bağışı', [
    'Dolaşım sistemi kalp, damarlar ve kandan oluşur. Kalp dört odacıklıdır: üstte iki kulakçık, altta iki karıncık. Sağ tarafta oksijence fakir (kirli), sol tarafta oksijence zengin (temiz) kan bulunur.',
    'Atardamar kanı kalpten götürür, toplardamar kalbe getirir, kılcal damar madde alışverişi yapar. Küçük dolaşım kalp-akciğer, büyük dolaşım kalp-vücut arasındadır.',
    'Alyuvar oksijen taşır, akyuvar mikroplarla savaşır, kan pulcukları pıhtılaşmayı sağlar. Kan fabrikada üretilemez; ameliyat, kaza ve bazı hastalıklarda ihtiyaç yalnızca bağışla karşılanır. Bağış, toplumsal dayanışmadır.'],
    'Küçük dolaşımın amacı ve yolu nedir?',
    'Amaç kanı oksijenlendirmek. Yol: sağ karıncık → akciğer atardamarı → akciğer → akciğer toplardamarı → sol kulakçık.',
    'Genelde atardamar temiz kan taşır, ama akciğer atardamarı kirli, akciğer toplardamarı temiz kan taşır.', [
    ('Vücuda giren mikroplarla savaşan kan hücresi hangisidir?', 'Akyuvar', ['Alyuvar', 'Kan pulcukları', 'Kan plazması'], 'Alyuvar oksijen taşır, kan pulcukları pıhtılaşmada görev alır.'),
    ('Kanı kalpten vücuda veya akciğere götüren damarlar hangileridir?', 'Atardamarlar', ['Toplardamarlar', 'Kılcal damarlar', 'Lenf damarları'], 'Atardamar götürür, toplardamar getirir.'),
    ('Büyük dolaşım kalbin hangi odacığından başlar?', 'Sol karıncık', ['Sağ karıncık', 'Sol kulakçık', 'Sağ kulakçık'], 'Temiz kan sol karıncıktan aort ile vücuda gönderilir ve sağ kulakçığa döner.'),
    ('Kan bağışının toplum için önemini en iyi açıklayan ifade hangisidir?', 'Kan yapay olarak üretilemediği için ihtiyacı olanların hayatı bağışa bağlıdır.', ['Bağış yapanın kanı tamamen yenilenmez.', 'Yalnızca akrabalar arasında kan verilebilir.', 'Kan bağışı sadece bağışçıya yarar sağlar.'], 'Bağış, tanımadığımız insanların bile hayatını kurtaran bir dayanışmadır.')])

konu('fen-solunum', FEN, 'Solunum sistemi', [
    'Hava yolu: burun → yutak → gırtlak → soluk borusu → bronşlar → bronşçuklar → alveoller (akciğer).',
    'Burun havayı ısıtır, nemlendirir ve temizler. Alveoller, oksijenin kana, karbondioksidin havaya geçtiği küçük keseciklerdir.',
    'Soluk alırken diyafram kasılıp düzleşir, göğüs boşluğu genişler, hava içeri girer. Soluk verirken diyafram gevşeyip kubbeleşir, göğüs boşluğu daralır.'],
    'Neden ağızdan değil burundan nefes almalıyız?',
    'Burundaki kıllar ve sümük tozu tutar, damarlar havayı ısıtır, nemli yüzey nemlendirir. Ağızda bu kadar koruma yoktur.',
    'Akciğerin kendi kası yoktur. Onu genişleten diyafram ve kaburga kaslarıdır.', [
    ('Soluk alırken hangisi gerçekleşir?', 'Diyafram kasılır, göğüs boşluğu genişler.', ['Diyafram gevşer, göğüs boşluğu daralır.', 'Diyafram kasılır, göğüs boşluğu daralır.', 'Diyafram kubbeleşir, akciğer küçülür.'], 'Hacim artınca hava içeri dolar.'),
    ('Oksijenin kana geçtiği yapı hangisidir?', 'Alveol', ['Gırtlak', 'Soluk borusu', 'Bronş'], 'Alveollerin çevresi kılcal damarlarla sarılıdır.'),
    ('Soluk verdiğimiz havada, aldığımız havaya göre hangisi daha fazladır?', 'Karbondioksit', ['Oksijen', 'Toz', 'Azot'], 'Hücrelerde oluşan karbondioksit soluk vererek dışarı atılır.'),
    ('Havanın izlediği yol hangi seçenekte doğru sıralanmıştır?', 'Burun – yutak – gırtlak – soluk borusu – akciğer', ['Burun – gırtlak – yutak – akciğer – soluk borusu', 'Yutak – burun – soluk borusu – gırtlak – akciğer', 'Burun – yemek borusu – gırtlak – akciğer – bronş'], 'Yutaktan sonra ses tellerinin de bulunduğu gırtlak gelir.')])

# ---------------------------------------------------------------- SOSYAL
konu('sos-kuresel', SOS, 'Küreselleşme, küresel sorunlar ve Türkiye', [
    'Küreselleşme; ulaşım, iletişim ve ticaretin gelişmesiyle ülkelerin birbirine daha çok bağlanmasıdır. Olumlu yanı bilgiye ve ürünlere kolay erişim, olumsuz yanı yerel kültürlerin zayıflaması ve sorunların hızla yayılmasıdır.',
    'Küresel sorunlar tek ülkenin çözemeyeceği sorunlardır: iklim değişikliği, salgınlar, açlık, göç, savaş ve terör. Bu yüzden iş birliği gerekir.',
    'Türkiye bu sorunlarda insani yardımla öne çıkar. TİKA kalkınma projeleri yürütür, Kızılay ve AFAD afet ve savaş bölgelerine yardım ulaştırır, Türkiye çok sayıda sığınmacıya ev sahipliği yapar, ülkeler arasında ara buluculuk da yapar.'],
    'İklim değişikliği neden küresel bir sorundur?',
    'Çünkü bir ülkede salınan gazlar bütün dünyanın atmosferini etkiler. Tek ülke önlem alsa bile yetmez, ortak hareket gerekir.',
    'Bölgesel sorun belirli bir bölgeyi, küresel sorun bütün dünyayı etkiler.', [
    ('Aşağıdakilerden hangisi küreselleşmenin olumsuz sonuçlarındandır?', 'Yerel kültürlerin zayıflaması', ['Bilgiye hızlı ulaşılması', 'Ülkeler arası ticaretin artması', 'Ulaşımın kolaylaşması'], 'Diğerleri olumlu sonuçlardır.'),
    ('Bir sorunun “küresel” sayılması için hangisi gerekir?', 'Etkilerinin ülke sınırlarını aşıp dünyayı ilgilendirmesi', ['Yalnızca bir şehirde görülmesi', 'Tek bir ülkenin çözebilmesi', 'Geçmişte yaşanmış olması'], 'Küresel sorunlar ortak çözüm gerektirir.'),
    ('Türkiye’nin başka ülkelerde okul, hastane ve su kuyusu gibi kalkınma projeleri yürüten kurumu hangisidir?', 'TİKA', ['TÜİK', 'TEMA', 'TDK'], 'TİKA, Türk İş Birliği ve Koordinasyon Ajansıdır.'),
    ('Türkiye’nin deprem yaşayan bir ülkeye arama kurtarma ekibi göndermesi neyi gösterir?', 'İnsani dış politika izlediğini', ['Yalnızca ticaret yaptığını', 'Sorunlara karışmadığını', 'Yardımı karşılıksız yapmadığını'], 'İnsani dış politika, zor durumdaki insanlara yardımı öne alır.')])

konu('sos-cihan', SOS, 'Osmanlı’yı cihan devleti yapan politikalar', [
    'Osmanlı 1299’da küçük bir uç beyliği olarak kuruldu ve üç kıtaya yayıldı. Bunda konumu kadar izlediği politikalar da etkili oldu.',
    'İskân politikası: fethedilen yerlere Türkmenler yerleştirildi, böylece bölge Türkleşti, fetihler kalıcı oldu. İstimalet politikası: halka hoşgörülü davranıldı, din ve gelenekleri serbest bırakıldı, isyanların önüne geçildi.',
    'Gaza ve cihat anlayışı fetihleri destekledi. Tımar sistemiyle hem toprak işlendi hem de hazineden para çıkmadan asker yetiştirildi. 1453’te İstanbul’un fethi imparatorluğa geçişin dönüm noktası oldu.'],
    'Balkan halkı neden Osmanlı yönetimini büyük ölçüde benimsedi?',
    'İstimalet politikasıyla din ve gelenekleri serbest kaldı, can ve mal güvenlikleri korundu, eski ağır vergilerden bazıları hafifledi.',
    'İskân yerleştirmek, istimalet gönül almak ve hoşgörü demektir. İkisini karıştırma.', [
    ('Fethedilen yerlere Anadolu’dan Türkmen ailelerin yerleştirilmesi hangi politikadır?', 'İskân', ['İstimalet', 'Kapitülasyon', 'Lonca'], 'İskân, yerleştirme demektir.'),
    ('Fethedilen yerlerdeki halkın din ve geleneklerine karışılmaması hangi politikanın gereğidir?', 'İstimalet', ['İskân', 'Tımar', 'Devşirme'], 'İstimalet, halkın gönlünü kazanmaya dayanır.'),
    ('Tımar sisteminin devlete yararı hangisidir?', 'Hazineden maaş ödemeden asker yetiştirilmesi', ['Denizcilikte ilerlenmesi', 'Matbaanın yayılması', 'Padişahın yetkilerinin azalması'], 'Tımar sahibi, topraktan aldığı vergiyle atlı asker (cebelü) beslerdi.'),
    ('İskân politikasının en önemli sonucu hangisidir?', 'Fetihlerin kalıcı hâle gelmesi', ['Osmanlı topraklarının küçülmesi', 'Göçebeliğin artması', 'Ticaretin tamamen durması'], 'Yerleşen Türk nüfus, bölgenin elde tutulmasını kolaylaştırdı.')])

konu('sos-yenilik', SOS, 'Değişen dünya ve Osmanlı’da yenilikler', [
    'Avrupa’da Rönesans düşünce ve sanatı, Reform dini, Aydınlanma akla dayalı düşünceyi geliştirdi. Coğrafi keşifler ticaret yollarını değiştirdi. Sanayi İnkılabı makineli üretimi başlattı. Fransız İhtilali (1789) milliyetçilik, eşitlik ve özgürlük düşüncelerini yaydı.',
    'Osmanlı bu değişime yeniliklerle karşılık verdi. Lale Devri’nde ilk Türk matbaası (1727) kuruldu. III. Selim Nizam-ı Cedit ordusunu kurdu. II. Mahmut Yeniçeri Ocağı’nı kaldırdı (1826) ve ilk resmî gazeteyi çıkardı.',
    'Tanzimat Fermanı (1839) kanun önünde eşitlik ve can-mal güvenliği getirdi. 1876’da ilk anayasa Kanun-i Esasi ilan edilip Meşrutiyet’e geçildi.'],
    'Sanayi İnkılabı Osmanlı’yı nasıl etkiledi?',
    'Neden: Avrupa’da makineyle ucuz ve çok ürün üretildi. Sonuç: bu ürünler Osmanlı pazarına girdi, elle üretim yapan yerli tezgâhlar rekabet edemeyip kapandı.',
    'Yazılıda yeniliği ezbere yazma; nedenini ve sonucunu birlikte açıkla.', [
    ('Milliyetçilik düşüncesinin yayılarak çok uluslu Osmanlı’yı zayıflatmasına yol açan gelişme hangisidir?', 'Fransız İhtilali', ['Rönesans', 'Coğrafi Keşifler', 'Reform'], 'Milletler kendi devletlerini kurmak için ayaklandı.'),
    ('Aşağıdakilerden hangisi II. Mahmut dönemi yeniliğidir?', 'Yeniçeri Ocağı’nın kaldırılması', ['İlk Türk matbaasının kurulması', 'Nizam-ı Cedit ordusunun kurulması', 'Kanun-i Esasi’nin ilan edilmesi'], 'Matbaa Lale Devri, Nizam-ı Cedit III. Selim, Kanun-i Esasi II. Abdülhamit dönemindedir.'),
    ('Tanzimat Fermanı ile getirilen ilke hangisidir?', 'Kanun önünde eşitlik', ['Cumhuriyet yönetimi', 'Kadınlara seçme hakkı', 'Halifeliğin kaldırılması'], 'Diğerleri Cumhuriyet dönemindedir.'),
    ('Avrupa’da makineli üretimin yaygınlaşmasının Osmanlı ekonomisine etkisi hangisidir?', 'Yerli küçük üretim zayıfladı.', ['Yerli tezgâhlar Avrupa’yı geçti.', 'Osmanlı’da ithalat tamamen bitti.', 'Loncalar güçlendi.'], 'Ucuz fabrika ürünleriyle rekabet edilemedi.')])

# ---------------------------------------------------------------- İNGİLİZCE
konu('ing-past', ING, 'Simple Past: geçmişi ve hayat hikâyelerini anlatma', [
    'Bitmiş olaylar Simple Past ile anlatılır. Düzenli fiiller -ed alır: work → worked, study → studied. Düzensizler ezberlenir: go → went, win → won, write → wrote, have → had.',
    'Olumsuz ve soruda “did” gelir, fiil yalın kalır: She didn’t go. / Did she go?',
    'Hayat hikâyesinde sık geçenler: was born (doğdu), grew up (büyüdü), graduated from (mezun oldu), got married (evlendi), died (öldü). Yıllarla “in”, günlerle “on” kullanılır.'],
    '“Aziz Sancar was born in 1946 in Mardin. He won the Nobel Prize in 2015.” When did he win the Nobel Prize?',
    'Soru “ne zaman?” diye soruyor. Cevap: He won it in 2015.',
    '“Did” kullandığında fiile bir daha -ed ekleme: Did she worked? yanlış, Did she work? doğru.', [
    ('Marie Curie ____ born in 1867 in Poland.', 'was', ['were', 'did', 'is'], 'Tekil ve geçmiş zaman: was born.'),
    ('____ he graduate from university in 1990?', 'Did', ['Was', 'Does', 'Were'], 'Yıl geçmişte ve fiil yalın hâlde, soru “Did” ile kurulur.'),
    ('They ____ to Ankara last summer.', 'went', ['go', 'goed', 'gone'], '“Go” düzensizdir, geçmişi “went” olur.'),
    ('What did Cahit Arf study?', 'Mathematics', ['In 1910', 'In Germany and France', 'Scientists'], '“What did … study?” ne okuduğunu sorar.', 'Cahit Arf was born in 1910. He studied mathematics in France and Germany. He became one of the most famous scientists in Türkiye.')])

konu('ing-animals', ING, 'Wild animals: tehlike ve öneriler', [
    'Kelimeler: habitat (yaşam alanı), prey (av), hunt (avlanmak), endangered (nesli tehlikede), extinct (nesli tükenmiş), poison (zehir), protect (korumak), harm (zarar vermek).',
    'Öneri: “should / shouldn’t” + yalın fiil. We should protect forests. We shouldn’t hunt animals.',
    'Neden-sonuç: because + neden, so + sonuç. Tigers are endangered because people hunt them. People cut down trees, so animals lose their habitats.'],
    '“Polar bears are losing their habitats because the ice is melting.” Kutup ayılarının sorunu ve nedeni nedir?',
    'Sorun: yaşam alanlarını kaybediyorlar. “Because” nedeni gösterir: buz eriyor.',
    '“Should”dan sonra “to” gelmez: We should to help yanlıştır.', [
    ('We ____ harm wild animals.', 'shouldn’t', ['should', 'did', 'are'], 'Yabani hayvanlara zarar vermememiz gerekir.'),
    ('Dinosaurs are ____. There are no dinosaurs today.', 'extinct', ['endangered', 'dangerous', 'wild'], 'Bugün hiç kalmadığı için nesli tükenmiş (extinct) denir.'),
    ('People cut down trees, ____ animals lose their habitats.', 'so', ['because', 'but', 'or'], 'İkinci bölüm sonuçtur, “so” kullanılır.'),
    ('Why are tigers in danger?', 'Because people hunt them.', ['Because they live in Asia.', 'Because they eat meat.', 'Because they are fast.'], 'Metinde neden “hunt” olarak verilmiş.', 'Tigers live in Asia. They are strong and fast animals and they eat meat. They are endangered because people hunt them for their fur.')])

# ---------------------------------------------------------------- LGS TARZI KARMA
L = [
    (TUR, 'Paragrafta ana düşünce', 'Bu parçada asıl anlatılmak istenen hangisidir?', 'Hatalar, ders çıkarıldığında gelişmeyi sağlar.', ['Bilim insanları hiç hata yapmaz.', 'Ampul çok zor üretilen bir araçtır.', 'Başarı yalnızca yeteneğe bağlıdır.'], 'Ampul örneği, denemelerden öğrenmenin önemini göstermek için verilmiş.', 'Ampul üzerinde çalışan mucitler yüzlerce malzeme denedi. Her başarısız deneme onlara neyin işe yaramadığını öğretti. Defterlerine yalnızca sonuçları değil, yanlışlarını da yazdılar. Aradıkları cevap, o yanlışların arasından çıktı.'),
    (TUR, 'Sözel mantık', 'Buna göre cuma günü nöbet tutan kimdir?', 'Can', ['Ali', 'Banu', 'Derya'], 'Ali pazartesi. Banu, Ali’den hemen sonra: salı. Derya perşembe. Çarşamba kimse yok. Can’a cuma kalır.', 'Ali, Banu, Can ve Derya hafta içi farklı günlerde birer kez nöbet tutmuştur. Çarşamba günü nöbet tutulmamıştır. Ali haftanın ilk nöbetini pazartesi tutmuştur. Banu, Ali’den hemen sonraki gün; Derya ise perşembe günü nöbet tutmuştur.'),
    (MAT, 'Rasyonel sayı problemi', 'Buna göre deponun tamamı kaç litredir?', '60', ['45', '48', '80'], 'Kullanılan 3/4 − 1/3 = 5/12. Deponun 5/12’si 25 L ise 1/12’si 5 L, tamamı 60 L.', 'Bir su deposunun 3/4’ü doludur. 25 litre su kullanılınca deponun 1/3’ü dolu kalıyor.'),
    (MAT, 'Hacim problemi', 'Buna göre en fazla kaç bardak tamamen doldurulabilir?', '80', ['8', '100', '800'], 'Hacim 40×20×20 = 16 000 cm³ = 16 L = 16 000 mL. 16 000 ÷ 200 = 80.', 'Boyutları 40 cm, 20 cm ve 20 cm olan bir kap tamamen limonata doludur. Limonata 200 mL’lik bardaklara boşaltılacaktır.'),
    (MAT, 'Veri yorumlama', 'Ortalamasının 80 olması için Ece beşinci sınavdan kaç almalıdır?', '90', ['80', '85', '100'], 'Gereken toplam 5 × 80 = 400. Dört sınavın toplamı 310. 400 − 310 = 90.', 'Ece’nin ilk dört sınav notu 70, 75, 80 ve 85’tir.'),
    (FEN, 'Enerji dönüşümü', 'Sürtünme önemsenmediğine göre hangisi doğrudur?', 'K noktasındaki toplam enerji, L noktasındakine eşittir.', ['L noktasında kinetik enerji en küçüktür.', 'K noktasında kinetik enerji en büyüktür.', 'K’den L’ye inerken toplam enerji azalır.'], 'Sürtünme yoksa toplam enerji korunur. L en alt nokta olduğundan kinetik enerji orada en büyüktür.', 'Durgun hâlden bırakılan bir kaykaycı, rampanın en üst noktası K’den en alt noktası L’ye iniyor.'),
    (FEN, 'Deney tasarlama', 'Öğrenci hangi soruya cevap aramaktadır?', 'Yükseklik, çekim potansiyel enerjisini etkiler mi?', ['Ağırlık, çekim potansiyel enerjisini etkiler mi?', 'Kumun türü çukurun derinliğini etkiler mi?', 'Topun rengi sürati etkiler mi?'], 'Değiştirilen yalnızca yüksekliktir. Top ve kum aynı tutulmuştur.', 'Bir öğrenci aynı metal topu, aynı kum havuzuna önce 50 cm, sonra 100 cm yükseklikten bırakıyor ve kumda oluşan çukurların derinliğini karşılaştırıyor.'),
    (FEN, 'Sistemlerin birlikte çalışması', 'Koşu sırasında kalp atışının ve soluk sayısının artmasının nedeni nedir?', 'Kaslara daha çok oksijen ve besin ulaştırmak', ['Sindirimi hızlandırmak', 'Kandaki akyuvarları azaltmak', 'Vücuda daha çok karbondioksit almak'], 'Çalışan kas daha çok enerji ister. Solunum oksijeni alır, dolaşım taşır.'),
    (SOS, 'Kaynak yorumlama', 'Bu uygulama öncelikle hangi amaca hizmet eder?', 'Farklı inançlardan halkın devlete bağlılığını artırmaya', ['Hazineye yeni topraklar katmaya', 'Orduya devşirme almaya', 'Halkı başka bölgelere göç ettirmeye'], 'İnanç özgürlüğü ve güvenlik, istimalet politikasının temelidir.', 'Osmanlı yönetimi fethedilen bir şehirde kilisenin açık kalacağını, halkın canının, malının ve ibadetinin güvende olacağını duyurmuştur.'),
    (ING, 'Okuduğunu anlama', 'Which question does the text NOT answer?', 'How old is Selin’s brother?', ['Where did Selin go?', 'Who did she go with?', 'What animals did she see?'], 'Metinde kardeşinin yaşı yok. Nereye, kiminle gittiği ve gördüğü hayvanlar yazıyor.', 'Last Saturday Selin went to a national park with her brother. They saw deer and foxes. The guide said, “You shouldn’t feed the animals.”'),
]
TEST.append(dict(id='lgs-1', tur='lgs', baslik='LGS tarzı karma 1', aciklama='Yorum gerektiren 10 soru. Acele etme, metni iki kez oku.',
                 sorular=[soru(f'lgs1-{i}', *q) for i, q in enumerate(L, 1)]))

# ---------------------------------------------------------------- TÜRKÇE YAZILI PROVASI (açık uçlu)
M1 = ('Kütüphanemizin emektar görevlisi Nermin Hanım, kitapları yalnızca raflara dizmez, onlarla konuşur gibi ilgilenirdi. Ona göre kitap, “sayfaları olan bir dost”tu. '
      'Sınıfça ilk gittiğimiz gün eski ansiklopediler bize göz kırptı. Nermin Hanım, “Araştırmalar her gün yirmi dakika okuyan çocukların kelime hazinesinin belirgin biçimde geliştiğini gösteriyor.” dedi. '
      'Sonra sesini alçaltarak ekledi: “Bugün bir kitabı rafta yalnız bırakırsanız belki de sizi en iyi anlayacak dostu kaçırırsınız.” '
      'O gün eve dönerken çantam ağırlaşmıştı ama adımlarım hafifti. Televizyon bana hazır görüntüler sunuyordu, kitap ise görüntüyü bana kurduruyordu.')


def acik(i, konu_, puan, s, ornek, olcut, metin=None):
    q = dict(id=f'prova1-{i}', tip='acik', ders=TUR, konu=konu_, puan=puan, soru=s, ornek=ornek, olcut=olcut)
    if metin:
        q['metin'] = metin
    return q


TEST.append(dict(id='prova-turkce-1', tur='prova', sure=40, baslik='Türkçe yazılı provası 1',
    aciklama='Gerçek yazılı gibi: 7 açık uçlu soru, 40 dakika, 100 puan.', sorular=[
    acik(1, 'Kelime anlamı tahmini', 10, 'Metinde geçen “emektar” kelimesinin anlamını tahmin ediniz. Tahmininize sizi götüren ipucunu yazınız.',
         'Emektar, bir işte uzun süre çalışıp emek vermiş kişi demektir. Nermin Hanım’ın kitaplarla dost gibi ilgilenmesi, bu işe yıllarını verdiğini düşündürüyor.', ['Anlamı doğru tahmin ettim (5)', 'Metinden ipucu gösterdim (5)'], M1),
    acik(2, 'Çıkarım', 14, '“Çantam ağırlaşmıştı ama adımlarım hafifti.” cümlesinden, anlatıcının yaşadıkları ve duyguları hakkında ne çıkarırsınız? Açıklayınız.',
         'Çantanın ağırlaşması, kütüphaneden kitap aldığını gösterir. Adımlarının hafif olması mutlu ve hevesli olduğunu anlatır. Yani ziyaret onu okumaya isteklendirmiştir.', ['Kitap aldığını çıkardım (5)', 'Mutlu ya da hevesli olduğunu çıkardım (5)', 'Çıkarımımı cümleyle ilişkilendirdim (4)'], M1),
    acik(3, 'Anahtar kelimeler', 12, 'Metnin içeriğini yansıtan üç anahtar kelime yazınız. Birinin metinle ilişkisini açıklayınız.',
         'Kitap, okumak, dost. “Dost” anahtar kelimedir, çünkü metinde kitabın insana arkadaşlık ettiği düşüncesi baştan sona işlenir.', ['Üç uygun kelime yazdım (6)', 'Birinin metinle ilişkisini açıkladım (6)'], M1),
    acik(4, 'Düşünceyi geliştirme yolları', 14, 'Metnin son cümlesinde ve kitabın “sayfaları olan bir dost” olarak anlatıldığı bölümde hangi düşünceyi geliştirme yolları kullanılmıştır? Bunlar metne ne katmıştır?',
         'Son cümlede televizyon ile kitap karşılaştırılmıştır. “Sayfaları olan bir dost” sözünde benzetme vardır; kitabın ne olduğu kişisel bir bakışla tanımlandığı için tanımlama da denebilir. Bunlar kitabın değerini daha açık ve etkili anlatır.', ['Karşılaştırmayı buldum (5)', 'Benzetme veya tanımlamayı buldum (5)', 'Metne katkısını yazdım (4)'], M1),
    acik(5, 'Söz sanatları', 12, '“Eski ansiklopediler bize göz kırptı.” cümlesindeki söz sanatını yazınız. Bu sanatın anlatıma katkısını açıklayınız.',
         'Kişileştirme vardır, çünkü göz kırpmak insana özgüdür ve ansiklopedilere verilmiştir. Kitapları canlı ve davetkâr göstererek anlatımı etkili yapar.', ['Kişileştirme yazdım (6)', 'Neden kişileştirme olduğunu veya katkısını açıkladım (6)'], M1),
    acik(6, 'İkna etme teknikleri', 14, 'Nermin Hanım çocukları okumaya ikna etmek için hangi iki tekniği kullanmıştır? Her birini metinden bir ifadeyle gösteriniz.',
         'Mantığa seslenme: “Araştırmalar … gösteriyor.” sözüyle kanıt sunar. Duygulara seslenme: “sizi en iyi anlayacak dostu kaçırırsınız” sözüyle kaçırma kaygısı ve dostluk duygusu uyandırır. İkisi birlikte hem aklı hem duyguyu etkiler.', ['Birinci tekniği örneğiyle yazdım (7)', 'İkinci tekniği örneğiyle yazdım (7)'], M1),
    acik(7, 'Yazma', 24, 'Okulunuzda her sabah 20 dakikalık okuma saati yapılmasını önermek için okul müdürünüze bir e-posta yazınız. Uygun hitap ve bitiş ifadeleri kullanınız, önerinizi en az iki nedenle destekleyiniz.',
         'Konu: Sabah okuma saati önerisi\n\nSayın Müdürüm,\n\nOkulumuzda her sabah ilk dersten önce 20 dakikalık bir okuma saati yapılmasını önermek istiyorum.\n\nBirçok arkadaşım evde kitap okumaya zaman ayıramıyor. Okulda ortak bir saat olursa okumak alışkanlığa dönüşür. Ayrıca güne sessizce okuyarak başlamak derslere daha dikkatli girmemizi sağlar.\n\nÖnerimi değerlendirirseniz çok sevinirim.\n\nSaygılarımla,\n7-A sınıfı öğrencisi',
         ['Uygun hitap ve bitiş ifadesi kullandım (6)', 'Önerimi açıkça yazdım (4)', 'En az iki neden yazdım (8)', 'Yazım, noktalama ve paragraf düzenine dikkat ettim (6)'])]))

# ---------------------------------------------------------------- DİĞER İÇERİK DOSYALARI
import mevcut, yeni_mat, yeni_tur, yeni_fen, yeni_sos, yeni_ing, yeni_din, denemeler, cikmis, sade, sira
mevcut.ekle(konu, ek, sekil, MAT, TUR, FEN, ING)


def yeni(id, ders, baslik, ozet, *a):
    konu(id, ders, baslik, *a)
    KONU[-1]['ozet'] = ozet


for dosya, ders in ((yeni_tur, TUR), (yeni_mat, MAT), (yeni_fen, FEN), (yeni_sos, SOS), (yeni_ing, ING), (yeni_din, DIN)):
    dosya.ekle(yeni, sekil, ders)
for dosya in (yeni_tur, yeni_fen, yeni_sos):
    dosya.ekler(ek)
ek('tur-yorum', [('“Bu kitabı bitirmeden uyumayacağım.” cümlesinden kesin olarak ne çıkarılır?', 'Kitap henüz bitmemiştir.', ['Kitap çok sıkıcıdır.', 'Kişi hiç uyumaz.', 'Kitap bugün alınmıştır.'], '“Bitirmeden” sözü kitabın sürdüğünü gösterir.')])
ek('mat-rasyonel', [
    ('(−5/6) + 1/3 işleminin sonucu kaçtır?', '−1/2', ['1/2', '−4/9', '−7/6'], '1/3 = 2/6. −5/6 + 2/6 = −3/6 = −1/2.')])
ek('mat-veri', [('Bir haftada okunan sayfalar: 10, 20, 10, 30, 20, 10, 40. Tepe değer kaçtır?', '10', ['20', '40', '30'], '10 üç kez tekrar ediyor.')])

# Sadeleştirilmiş anlatımlar, ünite sırası ve kaynaklar
for id, (ozet, anlatim) in sade.SADE.items():
    k = _bul(id)[0]
    k['ozet'], k['anlatim'] = ozet, anlatim
by = {k['id']: k for k in KONU}
SIRALI = []
no = {}
for ders, unite, donem, ids, kaynak in sira.UNITE:
    no[ders] = no.get(ders, 0) + 1
    for i in ids:
        k = by.pop(i)
        assert k['ders'] == ders, i
        k.update(unite=f'{no[ders]}. {unite}', donem=donem, kaynak=[dict(ad=a, url=u) for a, u in kaynak])
        SIRALI.append(k)
assert not by, f'sira.py içinde olmayan konular: {list(by)}'
KONU = SIRALI
for d, i in sira.VARSAYILAN.items():
    k = next(k for k in KONU if k['id'] == i)
    assert k['ders'] == d
    k['varsayilan'] = True

for id, baslik, acik_, sorular in denemeler.DENEME:
    sure = int(re.search(r'(\d+) dakika', acik_)[1])
    qs = []
    for n, (kid, s, dogru, yanlis, acikla, *metin) in enumerate(sorular, 1):
        k = next(k for k in KONU if k['id'] == kid)
        qs.append(soru(f'{id}-{n}', k['ders'], k['baslik'], s, dogru, yanlis, acikla, *metin))
    assert len(qs) == 25
    TEST.append(dict(id=id, tur='deneme', sure=sure, baslik=baslik, aciklama=acik_, sorular=qs))

kisa = {TUR: 'tur', MAT: 'mat', FEN: 'fen', SOS: 'sos'}
for id, baslik, aciklama, url, sure, dersler in cikmis.SINAV:
    qs = []
    for ders, (anahtar, konular_) in dersler.items():
        assert len(anahtar) == len(konular_) and set(anahtar) <= set('ABCD'), (id, ders, len(anahtar), len(konular_))
        for n, (harf, kid) in enumerate(zip(anahtar, konular_), 1):
            ad = next(k for k in KONU if k['id'] == kid and k['ders'] == (DIN if kid.startswith('din-') else ders))['baslik'] if kid else 'Bu yılın konusu değil'
            qs.append(dict(id=f'{id}-{kisa[ders]}-{n}', tip='cikmis', ders=ders, konu=ad, k=kid, no=n, soru=f'{ders} {n}. soru', secenekler=list('ABCD'), dogru='ABCD'.index(harf), aciklama=''))
    TEST.append(dict(id=id, tur='cikmis', sure=sure, baslik=baslik, aciklama=aciklama, url=url, sorular=qs))

# ---------------------------------------------------------------- DENETİM VE KAYIT
if os.path.exists('icerik/seviye-1.json'):
    TEST.append(json.load(open('icerik/seviye-1.json', encoding='utf-8-sig')) | dict(tur='seviye'))
ids = [q['id'] for t in TEST for q in t['sorular']]
assert len(ids) == len(set(ids)), 'aynı soru kimliği iki kez kullanılmış'
for t in TEST:
    for q in t['sorular']:
        if q.get('tip'):
            continue
        assert len(set(q['secenekler'])) == 4, q['id']
        assert q['aciklama'], q['id']
        assert 'altı çizili' not in q['soru'], q['id']
for k in KONU:
    n = len(next(t for t in TEST if t['id'] == k['testId'])['sorular'])
    assert n >= 6 and k['ozet'] and all('|' in a for a in k['anlatim']), (k['id'], n)
prova = next(t for t in TEST if t['id'] == 'prova-turkce-1')
assert sorted(q['puan'] for q in prova['sorular']) == [10, 12, 12, 14, 14, 14, 24]  # MEB kılavuzu, s. 10
import re
for q in prova['sorular']:
    assert sum(int(re.search(r'\((\d+)\)$', o)[1]) for o in q['olcut']) == q['puan'], q['id']
# Çözüm botu: cozum/*.txt içinde her satır "soru kimliği: ipucu // adım // adım"
COZUM = {}
DOGRU = {q['id']: 'ABCD'[q['dogru']] for t in TEST for q in t['sorular'] if q.get('tip') == 'cikmis'}
for ad in sorted(os.listdir('cozum')):
    for satir in open(f'cozum/{ad}', encoding='utf-8'):
        if satir.strip():
            kimlik, metin = satir.strip().split(': ', 1)
            if ad.startswith('cikmis-'):
                # Çıkmış sınav satırı "mat-1 B: ..." biçimindedir. Harf, soruyu çözünce bulunan cevaptır ve MEB'in anahtarıyla karşılaştırılır.
                kisa, harf = kimlik.split(' ')
                kimlik = ad[:-4] + '-' + kisa
                assert DOGRU[kimlik] == harf, ('anahtarla uyuşmuyor', kimlik, harf, DOGRU[kimlik])
            assert kimlik in ids and kimlik not in COZUM, (ad, kimlik)
            if ad.startswith('cikmis-'):  # doğru şıkkı bot zaten söyler
                metin = re.sub(r'( // )?\s*Cevap [A-D]\.', '', metin)
            COZUM[kimlik] = metin.split(' // ')
            assert len(COZUM[kimlik]) >= 2 and all(COZUM[kimlik]), (ad, kimlik)
for t in TEST:
    for q in t['sorular']:
        if q['id'] in COZUM:
            q['cozum'] = COZUM[q['id']]
        else:
            assert q.get('tip'), ('çözümü yok', q['id'])
json.dump(KONU, open('icerik/konular.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(TEST, open('icerik/testler.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(KONU), 'konu,', len(TEST), 'test,', len(ids), 'soru')
