# Türkçe: müfredattaki eksik konular (özgün metin, anlatım ve sorular).
SIIR = 'Yel eser yaylalardan,\nToz kaldırır yollardan.\nBir haber bekler gözüm,\nUzak düşmüş ellerden.'
OYKU = 'O sabah iskelede sis vardı. Küçük Zehra, dedesinin sandalını arıyordu. Dedesi her gün bu saatte dönerdi ama bugün gecikmişti. Zehra korkusunu yenip fenerin çanını çalmaya başladı. Sesi duyan dedesi yönünü buldu ve kıyıya yanaştı.'
CINI = 'Çini, üzeri desenlenip sırlanan pişmiş topraktır. İznik çinilerinde mercan kırmızısı öne çıkar. Kütahya çinilerinde ise daha çok mavi tonları görülür. İkisi de cami ve sarayları yüzyıllardır süslemektedir.'


def ekle(yeni, sekil, D):
    # ---------------------------------------------------------- 1. TEMA
    yeni('tur-noktalama', D, 'İkilemeler, noktalı virgül ve üç nokta',
        'Noktalı virgül cümle içinde büyük ayırma yapar. Üç nokta ise sözün bitmediğini gösterir.', [
        'İkilemeler|Anlamı güçlendirmek için yan yana kullanılan sözcüklerdir: yavaş yavaş, eğri büğrü, ev bark.\nAyrı yazılır ve aralarına virgül konmaz.',
        'Noktalı virgül (;)|İçinde virgül bulunan grupları ayırır:\nErkeklere Ali, Can; kızlara Ece, Elif adı verildi.\nİçinde virgül bulunan sıralı cümleleri de ayırır.',
        'Üç nokta (…)|Tamamlanmamış cümlenin sonuna konur: Bir de baktım ki…\nBenzer örneklerin sürdüğünü gösterir: Elma, armut, kiraz…\nSöylenmek istenmeyen yerde kullanılır.',
        'Hangisi gelir?|Söz bitti mi? Nokta.\nSöz yarım mı kaldı? Üç nokta.\nVirgüllü iki grup mu var? Noktalı virgül.'],
        '“Pazardan domates, biber ( ) manavdan elma, armut aldık.” Ayraca hangi işaret gelir?',
        'İki grup var ve ikisinin içinde de virgül kullanılmış. Grupları ayırmak için noktalı virgül (;) gelir.',
        '“Vb., vs.” sözlerinden sonra üç nokta konmaz. İkisi aynı işi yapar.', [
        ('“Kapıyı açtım, bir de ne göreyim ( )” cümlesinin sonuna hangi işaret gelir?', 'Üç nokta (…)', ['Nokta (.)', 'Noktalı virgül (;)', 'Virgül (,)'], 'Söz tamamlanmamış, okurun hayaline bırakılmış.'),
        ('Hangi cümlede ikilemenin yazımı yanlıştır?', 'Yavaş, yavaş yürüdü.', ['Adım adım ilerledi.', 'Eğri büğrü bir yoldu.', 'Bizi sıcak sıcak karşıladı.'], 'İkilemenin arasına virgül konmaz.'),
        ('“Sınıfta Ali, Can ( ) bahçede Ece, Elif kaldı.” Ayraca hangisi gelir?', 'Noktalı virgül (;)', ['İki nokta (:)', 'Üç nokta (…)', 'Ünlem (!)'], 'Virgüllü iki grup birbirinden ayrılıyor.'),
        ('“Çantasında defter, kalem, silgi…” cümlesinde üç nokta neden kullanılmıştır?', 'Benzer örneklerin sürdüğünü göstermek için', ['Bir sözü aktarmak için', 'Şaşırma bildirmek için', 'Cümleyi soruya çevirmek için'], 'Çantada başka eşyaların da olduğu anlaşılıyor.'),
        ('Aşağıdakilerin hangisinde ikileme vardır?', 'Çoluk çocuk pikniğe gittik.', ['Çocuklar pikniğe gitti.', 'Çok güzel bir piknikti.', 'Pikniğe erken gittik.'], '“Çoluk çocuk” kalıplaşmış bir ikilemedir.'),
        ('Hangi cümlenin noktalaması doğrudur?', 'Kırtasiyeden kalem, defter; marketten süt, ekmek aldım.', ['Kırtasiyeden kalem; defter, marketten süt; ekmek aldım.', 'Kırtasiyeden; kalem defter, marketten süt ekmek; aldım.', 'Kırtasiyeden kalem, defter… marketten süt, ekmek aldım;'], 'Grupların içinde virgül, arasında noktalı virgül olur.')])

    # ---------------------------------------------------------- 2. TEMA
    yeni('tur-ek', D, 'İsim ve fiil çekim ekleri',
        'Çekim eki sözcüğün anlamını değiştirmez. Onu cümleye bağlar; sayı, kişi veya zaman bildirir.', [
        'İsimlere gelenler|Çoğul: kitap-lar.\nHâl: ev-i, ev-e, ev-de, ev-den.\nİyelik (kimin?): kalem-im, kalem-in, kalem-i.\nİlgi: Ece-nin kalemi.\nSoru: Kitap mı?',
        'Fiillere gelenler: kip|Haber kipleri zaman bildirir: geldi, gelmiş, geliyor, gelecek, gelir.\nDilek kipleri istek bildirir: gelse, gelmeli, gele, gel.',
        'Fiillere gelenler: kişi|gel-di-m (ben), gel-di-n (sen), gel-di (o), gel-di-k (biz), gel-di-niz (siz), gel-di-ler (onlar).',
        'Nasıl ayırırım?|Sözcük iş, oluş bildiriyorsa fiildir. “-mek” ekleyebiliyorsan fiildir: gel-mek.\n“Kitap-mek” olmaz, demek ki isimdir.'],
        '“Kitaplarımı okudum.” cümlesindeki çekim eklerini bul.',
        'Kitap-lar-ım-ı: çoğul, iyelik (benim), hâl eki. Oku-du-m: görülen geçmiş zaman ve ben kişisi.',
        '“Evi güzel” (onun evi) iyelik ekidir. “Evi gördüm” (neyi?) hâl ekidir. Aynı görünür, görevi farklıdır.', [
        ('“Defterlerim” sözcüğündeki ekler hangi sırayladır?', 'Çoğul eki – iyelik eki', ['İyelik eki – çoğul eki', 'Hâl eki – çoğul eki', 'Zaman eki – kişi eki'], 'Defter-ler (çoğul) -im (benim).'),
        ('Hangi cümlede fiil gelecek zamanlıdır?', 'Yarın teyzemler gelecek.', ['Dün teyzemler geldi.', 'Teyzemler şimdi geliyor.', 'Teyzemler her yaz gelir.'], '“-ecek / -acak” gelecek zaman ekidir.'),
        ('“Okuldan geç çıktık.” cümlesinde fiili yapan kişi kimdir?', 'Biz', ['Siz', 'Onlar', 'Ben'], 'Çık-tı-k: “-k” biz kişisini gösterir.'),
        ('Hangi seçenekte ayraç içindeki sözcük iyelik eki almıştır?', 'Bisikletim bozuldu. (bisikletim)', ['Bisikletten indim. (bisikletten)', 'Bisiklete bindim. (bisiklete)', 'Bisikletler dizildi. (bisikletler)'], '“Benim bisikletim” denebilir: iyelik. Diğerleri hâl ve çoğul ekidir.'),
        ('Hangi fiil dilek kipindedir?', 'çalışmalı', ['çalıştı', 'çalışıyor', 'çalışır'], '“-meli / -malı” gereklilik bildirir, dilek kipidir.'),
        ('“Kapının kolu kırıldı.” cümlesinde “kapının” sözcüğündeki ek hangisidir?', 'İlgi eki', ['Çoğul eki', 'Zaman eki', 'Kişi eki'], '“Kimin, neyin kolu?” → kapı-nın. İlgi (tamlayan) ekidir.')])

    # ---------------------------------------------------------- 3. TEMA
    yeni('tur-ozet', D, 'Özetleme ve eleştirme',
        'Özet, metnin en önemli yerlerini kendi cümlelerinle kısaca anlatmaktır. Eleştiri ise gerekçeli değerlendirmedir.', [
        'Özet nasıl yazılır?|1. Metni iki kez oku.\n2. Her paragrafın ana fikrini tek cümleyle yaz.\n3. Bu cümleleri kendi sözlerinle birleştir.',
        'Özette ne olmaz?|Küçük ayrıntılar, uzun örnekler ve senin yorumun olmaz.\nMetinden cümleleri aynen kopyalama.',
        'Eleştiri nedir?|İyi ve zayıf yönleri nedenini söyleyerek değerlendirmektir.\n“Beğenmedim.” yetmez. “Sonu aceleye gelmiş, çünkü kahramana ne olduğu anlatılmıyor.” eleştiridir.',
        'Kırıcı olma|Kişiyi değil, eseri veya davranışı eleştir. Bir de öneri ekle.'],
        '“Dün parkta kırmızı montlu, sarı bereli bir çocuk kaybolan köpeğini buldu ve sevinçten ağladı.” cümlesini özetle.',
        'Bir çocuk kaybolan köpeğini buldu ve çok sevindi. Montun ve berenin rengi ayrıntıdır, özete girmez.',
        'Özetin sırası metnin sırasıyla aynı olmalıdır.', [
        ('Özet yazarken hangisi yapılmamalıdır?', 'Kendi yorumunu eklemek', ['Ana düşünceleri seçmek', 'Olay sırasını korumak', 'Kendi cümlelerini kurmak'], 'Özet metinde olanı anlatır, yorum içermez.'),
        ('Metnin en uygun özeti hangisidir?', 'Zehra, siste geciken dedesine çan çalarak yol gösterdi.', ['Zehra sabah erkenden kalktı ve iskeleye gitti.', 'Sisli havalarda denize çıkmak çok tehlikelidir.', 'Zehra’nın dedesi iyi bir balıkçıydı.'], 'Kişi, sorun ve çözüm tek cümlede var. Diğerleri ayrıntı veya metinde olmayan bilgi.', OYKU),
        ('Hangisi gerekçeli bir eleştiridir?', 'Şiir etkileyici, çünkü kısa dizelerle güçlü bir özlem veriyor.', ['Şiiri hiç sevmedim.', 'Şiir dört dizeden oluşuyor.', 'Şiiri dün okudum.'], '“Çünkü” ile nedeni açıklanmış.'),
        ('Arkadaşının sunumunu eleştirirken en uygun söz hangisidir?', 'Görsellerin çok iyiydi, biraz yavaş konuşursan daha iyi anlaşılır.', ['Sunumun çok kötüydü.', 'Sen zaten hiç konuşamıyorsun.', 'Herkes sıkıldı, bir daha yapma.'], 'İyi yönü söylüyor, öneri de veriyor.'),
        ('Özet ile asıl metin arasındaki ilişki için hangisi doğrudur?', 'Özet daha kısadır ama ana düşünce aynıdır.', ['Özet metinden uzundur.', 'Özette yeni kahramanlar olur.', 'Özetin konusu farklı olabilir.'], 'Kısaltılır ama anlam korunur.'),
        ('“Film iki saat sürüyor. Yönetmen ışığı çok iyi kullanmış, bu yüzden gerilim artıyor.” Eleştiri olan bölüm hangisidir?', 'Işığın kullanımıyla ilgili cümle', ['Filmin süresiyle ilgili cümle', 'İki cümle de değil', 'Yalnızca “film” sözcüğü'], 'Süre bir bilgidir. Işık için gerekçeli değerlendirme yapılmış.')])

    yeni('tur-siir', D, 'Şiirin biçim özellikleri',
        'Şiirin her satırına dize, dize gruplarına kıta denir. Dize sonlarındaki ses benzerliği kafiyedir.', [
        'Dize ve kıta|Dize (mısra): şiirin bir satırı.\nKıta: genellikle dört dizelik bölüm.',
        'Kafiye ve redif|Kafiye (uyak): dize sonlarında, sözcüklerin köklerindeki ses benzerliği.\nRedif: aynı görevdeki eklerin veya aynı sözcüğün tekrarı.\n“yaylalardan / yollardan”: “-lardan” rediftir.',
        'Ölçü|Hece ölçüsünde dizelerin hece sayısı eşittir.\nSerbest şiirde hece sayısı ve kafiye aranmaz.',
        'Tema|Şiirin verdiği temel duygudur: özlem, sevgi, yalnızlık.'],
        '“Gül dalında bülbül öter / Ayrılık ölümden beter” Kafiyeyi bul.',
        'öter / beter: sonda “-ter” sesleri ortak. Kafiye “ter”dir.',
        'Hece sayısı, dizedeki ünlü harf sayısına eşittir. Ünlüleri say, bitti.', [
        ('Dörtlüğün teması hangisidir?', 'Özlem', ['Kızgınlık', 'Korku', 'Neşe'], '“Haber bekler gözüm, uzak düşmüş eller” özlemi anlatır.', SIIR),
        ('Şiirin her bir satırına ne denir?', 'Dize', ['Kıta', 'Paragraf', 'Redif'], 'Dize ya da mısra denir.'),
        ('“Bir haber bekler gözüm” dizesi kaç hecedir?', '7', ['6', '8', '4'], 'Bir-ha-ber-bek-ler-gö-züm: 7 hece.', SIIR),
        ('Hece sayısı ve kafiye kuralına bağlı olmadan yazılan şiire ne denir?', 'Serbest şiir', ['Mâni', 'Koşma', 'Ninni'], 'Diğerleri hece ölçüsüyle söylenen türlerdir.'),
        ('“Dağlar başı kar olur / Garip gönlüm dar olur” dizelerinde redif hangisidir?', 'olur', ['ar', 'dağlar', 'gönlüm'], '“Olur” iki dizede de aynı sözcük olarak tekrarlanıyor. “kar / dar” içindeki “ar” ise kafiyedir.'),
        ('Dört dizelik şiir bölümüne ne denir?', 'Kıta (dörtlük)', ['Dize', 'Kafiye', 'Başlık'], 'Dörtlük de denir.')])

    yeni('tur-zaman', D, 'Zaman bildiren yapılar',
        'Zaman; fiildeki eklerle ve “dün, şimdi, yarın, -ken, -ince” gibi sözlerle anlatılır.', [
        'Fiildeki zaman|Geçmiş: okudu, okumuş.\nŞimdiki: okuyor.\nGelecek: okuyacak.\nGeniş (her zaman): okur.',
        'Zaman sözcükleri|dün, bugün, yarın, az önce, birazdan, akşamleyin.',
        'Zaman ekleri|-ken: Eve giderken yağmur başladı.\n-ince: Zil çalınca çıktık.\n-dıkça: Okudukça öğrenir.\n-meden önce, -dikten sonra: sıra bildirir.',
        'Süreklilik|İşin sürdüğünü gösterir: hâlâ, sürekli, hep, okuyup duruyor, bakakaldı.'],
        '“Yemeğini yedikten sonra dişlerini fırçaladı.” Hangi iş önce yapıldı?',
        '“-dikten sonra” kendisinden önceki işin önce olduğunu gösterir. Önce yemek yedi, sonra dişlerini fırçaladı.',
        '“Yarın Ankara’ya gidiyorum.” Ek şimdiki zaman ama anlam gelecek. “Yarın” sözüne dikkat et.', [
        ('“Işıklar sönünce film başladı.” cümlesinde “-ince” eki ne bildirir?', 'Zaman', ['Amaç', 'Karşıtlık', 'Benzerlik'], '“Ne zaman başladı?” sorusuna cevap veriyor.'),
        ('Hangi cümlede iş hâlâ sürmektedir?', 'Annem şu an kek yapıyor.', ['Annem kek yaptı.', 'Annem kek yapacak.', 'Annem kek yapmıştı.'], '“-yor” şimdiki zaman ekidir.'),
        ('“Ödevimi bitirmeden dışarı çıkmam.” Önce hangi iş yapılacaktır?', 'Ödev bitirilecek', ['Dışarı çıkılacak', 'İkisi aynı anda olacak', 'Hiçbiri yapılmayacak'], '“-meden” sıranın ödevde olduğunu gösterir.'),
        ('Hangi cümlede süreklilik anlamı vardır?', 'Çocuk hâlâ pencereden bakıyor.', ['Çocuk pencereyi kapattı.', 'Çocuk pencereye yaklaşacak.', 'Çocuk pencereden bir kez baktı.'], '“Hâlâ” işin devam ettiğini gösterir.'),
        ('“Haftaya sınavımız var, konuları tekrar ediyoruz.” cümlesinde gelecek zaman hangi sözle anlatılmıştır?', 'haftaya', ['konuları', 'tekrar', 'var'], '“Haftaya” gelecek hafta demektir.'),
        ('“Eve gelirken ekmek al.” cümlesinde “-ken” hangi anlamı verir?', 'O sırada', ['Yüzünden', 'Buna rağmen', 'Bunun için'], 'İki iş aynı zaman diliminde olacak.')])

    yeni('tur-isaret', D, 'Pekiştirme, ünlem, kısa çizgi ve eğik çizgi',
        'Pekiştirmeler bitişik yazılır. Ünlem duygu, kısa çizgi ayırma, eğik çizgi seçenek veya tarih gösterir.', [
        'Pekiştirme|Anlamı güçlendirir ve bitişik yazılır: masmavi, sapsarı, tertemiz, güpegündüz.',
        'Ünlem işareti (!)|Sevinç, korku, seslenme: Eyvah! Arkadaşlar!\nAyraç içinde (!) alay veya inanmama bildirir: Çok çalışkan (!) biri.',
        'Kısa çizgi (-)|Satır sonunda sözcüğü bölmek için: kitap-lık.\n“…den …ye kadar” anlamında: Ankara-İzmir yolu, 2020-2024.',
        'Eğik çizgi (/)|Adreslerde: No: 12/4.\nTarihlerde: 29/12/2026.\nMatematikte bölme: 70/2 = 35.\nŞiir dizelerini yan yana yazarken.'],
        '“Bu akıllı (!) çocuk kapıyı açık bırakmış.” cümlesinde ünlem ne anlatıyor?',
        'Ayraç içindeki ünlem alay bildirir. Yazar aslında çocuğun akıllıca davranmadığını söylüyor.',
        'Pekiştirmeyi “mas mavi” diye ayırma. Doğrusu “masmavi”.', [
        ('Hangi sözcüğün yazımı yanlıştır?', 'yem yeşil', ['sapsarı', 'bembeyaz', 'upuzun'], 'Pekiştirme bitişik yazılır: yemyeşil.'),
        ('“Ne kadar cömert (!) biri, bir kalem bile vermedi.” Ünlem neden ayraç içindedir?', 'Alay bildirmek için', ['Sevinç bildirmek için', 'Seslenmek için', 'Korku bildirmek için'], 'Söylenenin tersi kastediliyor.'),
        ('“2018( )2022 yılları arasında burada oturduk.” Ayraca hangi işaret gelir?', 'Kısa çizgi (-)', ['Eğik çizgi (/)', 'Ünlem (!)', 'Üç nokta (…)'], '“2018’den 2022’ye kadar” anlamı var.'),
        ('Eğik çizgi hangisinde doğru kullanılmıştır?', 'Çiçek Sokak No: 5/3', ['Eyvah/ Düştü.', 'mas/mavi', 'Ali/ Ece/ Can geldi.'], 'Adreste bina ve daire numarası arasına konur.'),
        ('“Yaşasın( ) Maçı kazandık.” Ayraca hangi işaret gelir?', 'Ünlem (!)', ['Kısa çizgi (-)', 'Noktalı virgül (;)', 'Eğik çizgi (/)'], 'Güçlü bir sevinç anlatılıyor.'),
        ('Satır sonuna sığmayan “kalemlik” sözcüğü nasıl bölünebilir?', 'kalem-lik', ['kaleml-ik', 'k-alemlik', 'kal-emlik'], 'Sözcük hecelerinden bölünür: ka-lem-lik.')])

    # ---------------------------------------------------------- 4. TEMA
    yeni('tur-zitlik', D, 'Karşılaştırma ve zıtlık bildiren yapılar',
        '“Ama, oysaki, -e rağmen” gibi sözler beklenenin tersini anlatır. “Daha, ise, en” ise karşılaştırır.', [
        'Zıtlık sözleri|ama, fakat, ancak, oysaki, hâlbuki, meğerse, buna rağmen, aksine.',
        'Zıtlık ekleri|-e rağmen, -e karşın: Yağmura rağmen yürüdük.\nBeklenen: yağmurda yürümemek. Olan: yürümek.',
        'Meğerse|Sonradan öğrenilen şaşırtıcı gerçeği anlatır: Uyuyor sandım, meğerse kitap okuyormuş.',
        'Karşılaştırma|daha, en, kadar, ise, göre: Ece, Ali’den daha hızlı.\nBenzer yönleri ve farkları birlikte bul.'],
        '“Çok yorgundu. Yine de ödevini bitirdi.” cümlelerini “rağmen” ile birleştir.',
        'Çok yorgun olmasına rağmen ödevini bitirdi.',
        '“Ancak” bazen “yalnızca” demektir: Buraya ancak üç kişi sığar. Burada zıtlık yoktur.', [
        ('“Soğuk havaya ____ montunu giymedi.” Boşluğa hangisi gelir?', 'rağmen', ['göre', 'kadar', 'için'], 'Beklenenin tersi olmuş: zıtlık.'),
        ('Hangi cümlede “ancak” zıtlık bildirir?', 'Çok koştu ancak yetişemedi.', ['Bu işi ancak sen yaparsın.', 'Depoya ancak beş kutu sığar.', 'Oraya ancak akşam varırız.'], '“Ama” ile değiştirilebiliyor. Diğerlerinde “yalnızca, en erken” anlamı var.'),
        ('Metne göre İznik ve Kütahya çinilerinin farkı nedir?', 'Öne çıkan renkleri', ['Yapıldıkları malzeme', 'Kullanıldıkları yapı türü', 'Sırlanıp sırlanmamaları'], 'Birinde kırmızı, diğerinde mavi öne çıkıyor.', CINI),
        ('Metinde karşılaştırma yaptıran sözcük hangisidir?', 'ise', ['çini', 'pişmiş', 'yüzyıllardır'], '“Kütahya çinilerinde ise” sözü iki türü karşılaştırır.', CINI),
        ('“Onu evde sanıyordum, ____ çoktan çıkmış.” Boşluğa hangisi gelir?', 'meğerse', ['çünkü', 'örneğin', 'bu yüzden'], 'Sanılandan farklı bir gerçek sonradan öğrenilmiş.'),
        ('Hangi cümlede karşılaştırma vardır?', 'Bu yıl geçen yıldan daha çok kitap okudum.', ['Bu yıl çok kitap okudum.', 'Kitapları raflara dizdim.', 'Kitap okumayı severim.'], 'Bu yıl ile geçen yıl kıyaslanıyor.')])

    yeni('tur-ortuk', D, 'Açık ve örtük ifade',
        'Açık ifade söylemek istediğini doğrudan söyler. Örtük ifadeyi ise senin sezmen gerekir.', [
        'Açık ifade|“Camı kapat, üşüyorum.” Ne istendiği bellidir.',
        'Örtük ifade|“Burası biraz soğuk oldu.” Aslında “Camı kapatır mısın?” denmek isteniyor.',
        'İpuçları|Kim, kime, nerede söylüyor?\nSes tonu ve durum ne anlatıyor?\n“Bile, da, artık” gibi sözler gizli anlam taşır.',
        'Neden örtük konuşuruz?|Kibar olmak, espri yapmak, sitem etmek veya anlatımı etkili kılmak için.'],
        '“Ali de sınavı geçti.” cümlesindeki örtük anlam nedir?',
        '“De” sözü, Ali’den başka geçenlerin de olduğunu sezdirir.',
        'Örtük anlamı söylerken cümlenin sınırını aşma. Kanıtı yine cümlede olmalı.', [
        ('Annesi, müziği çok açan çocuğuna “Komşular da bu şarkıyı ezberledi.” diyor. Aslında ne demek istiyor?', 'Müziğin sesini kıs.', ['Şarkıyı çok sevdim.', 'Komşular müzik öğreniyor.', 'Başka şarkı aç.'], 'Sesin komşulara gittiği örtük biçimde söyleniyor.'),
        ('Hangisi açık ifadedir?', 'Yarın saat dokuzda okulda ol.', ['Saat de ne çabuk ilerliyor.', 'Birileri yine geç kalacak galiba.', 'Erken kalkan yol alır, derler.'], 'İstenen doğrudan söylenmiş.'),
        ('“Bu soruyu Mert bile çözdü.” cümlesinde hangi örtük anlam vardır?', 'Mert’in çözmesi beklenmiyordu.', ['Soruyu yalnız Mert çözdü.', 'Mert soruyu çözemedi.', 'Mert soruyu ilk çözen kişidir.'], '“Bile” beklenmeyen bir durumu sezdirir.'),
        ('“Artık bu parkta oynamıyoruz.” cümlesinden hangisi sezilir?', 'Eskiden bu parkta oynuyorlardı.', ['Park yeni açıldı.', 'Parka hiç gitmediler.', 'Park çok kalabalık.'], '“Artık” bir değişimi gösterir.'),
        ('Misafir “Saat de epey geç olmuş.” diyor. Büyük olasılıkla ne demek istiyor?', 'Kalkıp gitmek istiyor.', ['Saatini kaybetmiş.', 'Saatin bozuk olduğunu düşünüyor.', 'Yemek istiyor.'], 'Gitme isteği kibarca, örtük olarak söyleniyor.'),
        ('Örtük anlamı doğru bulmak için en önemlisi hangisidir?', 'Sözün söylendiği duruma bakmak', ['Cümledeki harfleri saymak', 'Yalnızca ilk sözcüğü okumak', 'Sözcükleri sözlükte aramak'], 'Aynı söz farklı durumda farklı anlam taşır.')])

    # ---------------------------------------------------------- 5. TEMA
    yeni('tur-zarf', D, 'Zarflar',
        'Zarf, fiilin nasıl, ne zaman, ne kadar veya nereye yapıldığını söyler.', [
        'Durum zarfı|Fiile “Nasıl?” diye sor: Sessizce oturdu.',
        'Zaman zarfı|“Ne zaman?” diye sor: Dün geldi.',
        'Miktar zarfı|“Ne kadar?” diye sor: Çok çalıştı.',
        'Yer-yön ve soru zarfı|Yer-yön, “Nereye?” sorusuna cevap verir ve ek almaz: içeri girdi, aşağı indi.\nSoru zarfı fiili sorar: Neden güldün? Nasıl geldin?'],
        '“Güzel konuştu.” ve “Güzel bir ev.” cümlelerinde “güzel” aynı tür müdür?',
        'İlkinde “Nasıl konuştu?” sorusuna cevap verir, fiili niteler: zarf. İkincisinde evi niteler: sıfat.',
        'Yer-yön sözcüğü ek alırsa isim olur: “İçeri girdi.” zarf, “İçeriye girdi.” isim.', [
        ('“Çocuk hızlı koşuyordu.” cümlesinde zarf hangisidir?', 'hızlı', ['çocuk', 'koşuyordu', 'Zarf yoktur'], '“Nasıl koşuyordu?” → hızlı.'),
        ('Hangi cümlede zaman zarfı vardır?', 'Sabahleyin erken kalktı.', ['Sessizce kalktı.', 'Yukarı çıktı.', 'Az konuştu.'], '“Ne zaman?” → sabahleyin.'),
        ('Hangi cümlede yer-yön zarfı vardır?', 'Kedi aşağı atladı.', ['Kedi aşağıdan geldi.', 'Kedi aşağıda uyuyor.', 'Kedi aşağıya baktı.'], 'Yalnız burada sözcük ek almamış.'),
        ('Hangi cümlede “iyi” sözcüğü zarftır?', 'Bugün iyi oynadın.', ['O iyi bir oyuncudur.', 'İyi insanlar çoktur.', 'İyi bir fikir buldum.'], '“Nasıl oynadın?” → iyi. Diğerleri ismi niteler, sıfattır.'),
        ('“Bu haberi neden sakladın?” cümlesindeki “neden” hangi tür zarftır?', 'Soru zarfı', ['Zaman zarfı', 'Miktar zarfı', 'Yer-yön zarfı'], 'Saklama işinin nedenini soruyor.'),
        ('“Dün çok yoruldum.” cümlesinde hangi zarflar vardır?', 'Zaman ve miktar', ['Durum ve yer-yön', 'Yalnızca zaman', 'Soru ve miktar'], 'Dün: ne zaman? Çok: ne kadar?')])

    yeni('tur-istek', D, 'İstek bildiren yapılar',
        '“Keşke, bari, -se, -eyim” gibi yapılar bir şeyin olmasını istediğimizi anlatır.', [
        'İstek ekleri|-eyim / -elim: Gidelim. Bakayım.\n-se / -sa: Bir kar yağsa!',
        'Keşke|Geçmiş için pişmanlık: Keşke söyleseydim.\nŞimdi veya gelecek için dilek: Keşke yarın gelse.',
        'Bari|“Hiç olmazsa” demektir: Bari bir bardak su iç.',
        'İstek mi, emir mi?|Emir: Otur.\nRica: Oturur musun?\nİstek: Otursak!'],
        '“Keşke dün gelseydin.” ile “Keşke yarın gelsen.” arasındaki fark nedir?',
        'İlki olup bitmiş bir şey için pişmanlık veya sitemdir. İkincisi gelecek için dilektir.',
        '“-se” her zaman istek değildir. “Yağmur yağarsa gitmeyiz.” koşuldur.', [
        ('Hangi cümlede istek anlamı vardır?', 'Ah, bir tatil olsa!', ['Tatil iki hafta sürdü.', 'Tatilde köye gideriz.', 'Tatil olursa gideriz.'], 'Konuşan kişi tatil olmasını istiyor. “Tatil olursa gideriz” ise koşuldur.'),
        ('“Yemek yemiyorsun, ____ çorbanı iç.” Boşluğa hangisi gelir?', 'bari', ['oysa', 'çünkü', 'meğerse'], '“Hiç olmazsa çorbanı iç” anlamındadır.'),
        ('“Keşke o kitabı satmasaydım.” cümlesinde hangi duygu vardır?', 'Pişmanlık', ['Sevinç', 'Merak', 'Korku'], 'Geçmişte yapılan bir işin yapılmamış olması isteniyor.'),
        ('“Hadi, sahilde yürüyelim.” cümlesindeki “-elim” eki ne bildirir?', 'İstek', ['Zorunluluk', 'Karşıtlık', 'Neden'], 'Birlikte yürüme isteği var.'),
        ('Hangi cümlede “-se” eki koşul bildirir?', 'Erken yatarsan dinç kalkarsın.', ['Keşke erken yatsan.', 'Şöyle bir uyusam!', 'Ah, güneş bir çıksa!'], 'Dinç kalkmak erken yatmaya bağlı.'),
        ('Hangi cümle ricadır?', 'Kapıyı kapatır mısın?', ['Kapıyı kapat!', 'Kapı kapandı.', 'Keşke kapı kapansa.'], 'Kibarca istenmiş. “Kapat!” emir, “kapandı” bilgi, “keşke” dilek bildirir.')])

    yeni('tur-sayi', D, 'Sayıların yazımı, tırnak ve ayraçlar',
        'Metinde sayılar çoğunlukla yazıyla, ölçü ve saat gibi yerlerde rakamla yazılır. Tırnak aktarılan sözü gösterir.', [
        'Sayıların yazımı|Yazıyla yazılan sayılarda her sözcük ayrıdır: yirmi beş, iki yüz.\nÖlçü, saat, para ve tarihte rakam kullanılır: 25 kg, saat 14.30.',
        'Ekler ve sıra|Rakama gelen ek kesme işaretiyle ayrılır: 5’i, 2026’da.\nSıra: 3. sınıf veya 3’üncü sınıf. İkisi birden (3.’üncü) olmaz.\nÜleştirme yazıyla yazılır: ikişer, onar.',
        'Tırnak işareti (“ ”)|Başkasından aynen aktarılan söz tırnağa alınır. Kitap ve yazı adları da tırnakla gösterilebilir.',
        'Ayraçlar|Yay ayraç ( ): ek açıklama verir.\nKöşeli ayraç [ ]: ayraç içinde ayraç gerekince dışa konur. Aktarılan söze sonradan eklenen açıklamada da kullanılır.'],
        '“Sınıfta 5’er kişilik gruplar kurduk.” cümlesindeki yanlışı düzelt.',
        'Üleştirme sayıları yazıyla yazılır: “beşer kişilik gruplar”.',
        'Çek ve senet gibi belgelerde sayılar bitişik yazılır. Bu özel durumu normal metinde kullanma.', [
        ('Hangi sayının yazımı doğrudur?', 'otuz iki', ['otuziki', 'Otuz-iki', 'otuz’iki'], 'Yazıyla yazılan sayılar ayrı yazılır.'),
        ('Hangi yazım yanlıştır?', '4.’üncü kat', ['4. kat', '4’üncü kat', 'dördüncü kat'], 'Nokta ile ek birlikte kullanılmaz.'),
        ('Öğretmen ( ) Yarın müzeye gidiyoruz ( ) dedi. Ayraçlara hangi işaret gelir?', 'Tırnak işareti (“ ”)', ['Köşeli ayraç [ ]', 'Kısa çizgi (-)', 'Eğik çizgi (/)'], 'Öğretmenin sözü aynen aktarılmış.'),
        ('“Ankara (Türkiye’nin başkenti) kalabalık bir şehirdir.” Yay ayraç neden kullanılmıştır?', 'Ek açıklama vermek için', ['Alay etmek için', 'Söz aktarmak için', 'Soru sormak için'], 'Ayraç içindeki bilgi çıkarılsa da cümle bozulmaz.'),
        ('Hangi cümlede sayının yazımı doğrudur?', 'Çocuklara ikişer elma verdik.', ['Çocuklara 2’şer elma verdik.', 'Çocuklara iki’şer elma verdik.', 'Çocuklara 2.şer elma verdik.'], 'Üleştirme sayıları yazıyla yazılır.'),
        ('Hangisinde rakam kullanmak daha uygundur?', 'Toplantı saati 14.30', ['“Bin bir gece” masalı', '“İki yüzlü” insan', '“Dört gözle” beklemek'], 'Saat, ölçü ve tarihte rakam kullanılır. Diğerleri kalıplaşmış sözlerdir.')])

    # ---------------------------------------------------------- 6. TEMA
    yeni('tur-hikaye', D, 'Hikâye unsurları',
        'Her hikâyede kişi, yer, zaman ve olay vardır. Bir sorun çıkar, sonra çözülür.', [
        'Dört unsur|Kişiler: Kim?\nYer: Nerede?\nZaman: Ne zaman?\nOlay: Ne oldu?',
        'Olay sırası|Serim: Kişi ve yer tanıtılır.\nDüğüm: Sorun çıkar, merak artar.\nÇözüm: Sorun çözülür.',
        'Anlatıcı|1. kişi, olayı yaşayan anlatır: Koştum, gördüm.\n3. kişi, dışarıdan anlatır: Koştu, gördü.',
        'Ana duygu|Hikâyenin sana hissettirdiği şeydir: cesaret, dostluk, özlem.'],
        '“Dün gece çadırda bir ses duydum. Fenerimi yaktım, minik bir kirpiymiş.” Unsurları bul.',
        'Kişi: anlatıcı ve kirpi. Yer: çadır. Zaman: dün gece. Olay: bir sesin kaynağını bulmak. Anlatıcı 1. kişi.',
        'Yazar ile anlatıcı aynı kişi değildir. Anlatıcı, yazarın kurduğu sestir.', [
        ('Hikâyenin geçtiği yer neresidir?', 'İskele', ['Orman', 'Okul', 'Pazar yeri'], 'İlk cümlede “iskelede sis vardı” deniyor.', OYKU),
        ('Hikâyedeki sorun (düğüm) nedir?', 'Dedenin siste gecikmesi', ['Zehra’nın uyuyakalması', 'Çanın bozulması', 'Sandalın satılması'], 'Merak uyandıran durum budur.', OYKU),
        ('Hikâye kaçıncı kişi ağzından anlatılmıştır?', '3. kişi', ['1. kişi', '2. kişi', 'Belli değildir'], '“Arıyordu, başladı” fiilleri dışarıdan anlatımı gösterir.', OYKU),
        ('Zehra için en uygun nitelik hangisidir?', 'Cesur', ['Bencil', 'Umursamaz', 'Kıskanç'], '“Korkusunu yenip” çan çalması cesaret gösterir.', OYKU),
        ('Sorunun çözüldüğü bölüme ne denir?', 'Çözüm', ['Serim', 'Düğüm', 'Başlık'], 'Serim tanıtır, düğüm merak uyandırır, çözüm sonuca bağlar.'),
        ('“Pencereden baktım, kar başlamıştı. Hemen dışarı fırladım.” Anlatıcı kaçıncı kişidir?', '1. kişi', ['2. kişi', '3. kişi', 'Anlatıcı yoktur'], '“Baktım, fırladım” ben anlatımıdır.')])

    yeni('tur-olumsuz', D, 'Olumsuzluk ve sınırlama bildiren yapılar',
        '“-me, değil, yok, ne… ne” olumsuzluk; “sadece, yalnız, -e kadar” sınırlama bildirir.', [
        'Olumsuzluk|-me / -ma: gelmedi.\ndeğil: güzel değil.\nyok: param yok.\n-meden: Yemeden çıktı.',
        'Ne… ne…|İkisini de olumsuz yapar: Ne aradı ne sordu. (Aramadı, sormadı.)\nFiil olumlu yazılır.',
        'Güya, sözde|“Öyle deniyor ama inanmıyorum” anlamı verir: Güya ders çalışıyormuş.',
        'Sınırlama|sadece, yalnız, yalnızca: Yalnızca Ece geldi. (Başkası gelmedi.)\n-e kadar: Beşe kadar bekledim. (Sonrasında beklemedim.)'],
        '“Ne kitap okudu ne de televizyon izledi.” cümlesinin anlamı nedir?',
        'Kitap okumadı, televizyon da izlemedi. İki iş de yapılmadı.',
        'Biçimi olumlu, anlamı olumsuz cümleler vardır: “Bu havada dışarı mı çıkılır?” Çıkılmaz demektir.', [
        ('Hangi cümle anlamca olumsuzdur?', 'Ne uyudu ne dinlendi.', ['Uyudu ve dinlendi.', 'Hem uyudu hem dinlendi.', 'Uyuyunca dinlendi.'], '“Ne… ne” iki işi de olumsuz yapar.'),
        ('Hangi cümlede sınırlama vardır?', 'Partiye yalnızca akrabalar çağrıldı.', ['Partiye herkes çağrıldı.', 'Partiye gitmedim.', 'Parti çok güzeldi.'], 'Akrabalar dışındakiler çağrılmamış.'),
        ('“Güya bize yardım edecekti.” cümlesinden ne anlaşılır?', 'Yardım etmediği', ['Çok yardım ettiği', 'Yarın yardım edeceği', 'Yardım istediği'], '“Güya” söylenenin gerçekleşmediğini sezdirir.'),
        ('“Kahvaltı yapmadan okula gitti.” cümlesindeki “-madan” eki ne bildirir?', 'Olumsuzluk', ['İstek', 'Karşılaştırma', 'Benzetme'], 'Kahvaltı yapılmamış.'),
        ('“Saat altıya kadar kütüphanedeyim.” Bu kişi saat yedide için ne düşündürür?', 'Kütüphanede olmayacağını', ['Kütüphanede olacağını', 'Kütüphanenin kapanacağını', 'Hiç gitmeyeceğini'], '“-e kadar” süreyi altı ile sınırlar.'),
        ('Hangi cümle biçimce olumlu, anlamca olumsuzdur?', 'Bu kadar işi bir günde kim bitirebilir?', ['Bu işi bitirdim.', 'Bu işi bitirmedim.', 'İş bitti mi acaba?'], '“Kimse bitiremez” anlamındadır.')])


def ekler(ek):
    ek('tur-kelime', [
        ('“Köyün en cömert insanıydı, varını yoğunu paylaşırdı; kardeşi ise tam tersine pintiydi.” “Pinti” ne demektir?', 'Cimri', ['Eli açık', 'Yoksul', 'Yaşlı'], '“Tam tersine” sözü cömertin zıddını gösterir.'),
        ('“Deney sonuçları müphemdi; kimse kesin bir şey söyleyemedi.” “Müphem” sözcüğünün anlamı nedir?', 'Belirsiz', ['Açık', 'Yararlı', 'Çok uzun'], '“Kesin bir şey söyleyemedi” açıklaması ipucudur.')])
    ek('tur-cikarim', [
        ('“Tabaklar boşalınca annem gülümsedi, tencerede hiç yemek kalmamıştı.” Bu cümleden ne çıkarılabilir?', 'Yemek beğenilmiştir.', ['Yemek yanmıştır.', 'Herkes aç kalmıştır.', 'Yemek dışarıdan gelmiştir.'], 'Tabakların boşalması ve annenin gülümsemesi kanıttır.'),
        ('“Dükkânın camında ‘Devren satılık’ yazıyordu, raflar yarı boştu.” En güçlü çıkarım hangisidir?', 'Dükkân sahibi işi bırakmayı düşünüyor.', ['Dükkân yeni açılmıştır.', 'Dükkânda indirim vardır.', 'Dükkân çok kazanıyor.'], '“Devren satılık” yazısı ve boş raflar bunu gösterir.')])
    ek('tur-anahtar', [
        ('“Depreme hazırlık evde başlar. Eşyaları sabitlemek ve deprem çantası bulundurmak hayat kurtarır.” Anahtar kelimeler hangisidir?', 'deprem, hazırlık, deprem çantası', ['evde, başlar, kurtarır', 've, bulundurmak, eşya', 'hayat, ev, çanta'], 'Metnin konusu depreme hazırlıktır.'),
        ('“Bisiklet hem çevreyi korur hem sağlığa iyi gelir. Şehirde bisiklet yolları artmalıdır.” Hangi sözcük anahtar kelime olamaz?', 'hem', ['bisiklet', 'çevre', 'sağlık'], '“Hem” konuyu anlatmayan bir bağlaçtır.')])
    ek('tur-dusunce', [
        ('“Göl, dağların arasına bırakılmış bir ayna gibiydi.” cümlesinde hangi yol kullanılmıştır?', 'Benzetme', ['Tanımlama', 'Sayısal verilerden yararlanma', 'Tanık gösterme'], 'Göl aynaya benzetilmiş, “gibi” ipucudur.'),
        ('“Bazı hayvanlar kış uykusuna yatar. Ayı, kirpi ve yarasa bunlardandır.” Hangi yol kullanılmıştır?', 'Örnekleme', ['Karşılaştırma', 'Benzetme', 'Tanık gösterme'], 'Genel düşünce hayvan adlarıyla örneklenmiş.')])
    ek('tur-sanat', [
        ('“Bir bakışı var ki dağları deler.” cümlesinde hangi sanat vardır?', 'Abartma', ['Karşıtlık', 'Konuşturma', 'Kişileştirme'], 'Bakışın dağ delmesi olamayacak kadar büyütülmüştür.'),
        ('“Bir gün gülsem üç gün ağlarım.” dizesinde hangi sözler karşıtlık oluşturur?', 'gülsem – ağlarım', ['bir – gün', 'üç – gün', 'bir – üç'], 'Gülmek ve ağlamak zıt anlamlıdır, bir arada kullanılmıştır.')])
    ek('tur-ikna', [
        ('“Ünlü voleybolcu da bu ayakkabıyı giyiyor.” Hangi teknik kullanılmıştır?', 'Tanınan kişiye başvurma', ['Aciliyet', 'Mantığa seslenme', 'Tekrar'], 'Tanınan birinin güvenilirliğinden yararlanılıyor.'),
        ('Bir reklamda “Temiz, temiz, tertemiz!” deniyor. Amaç nedir?', 'Tekrarla akılda kalmak', ['Kanıt sunmak', 'Acıma duygusu uyandırmak', 'Uzman görüşü vermek'], 'Aynı söz yinelenerek akılda tutulması sağlanır.')])
    ek('tur-yazma', [
        ('Yazının sonuç bölümünde hangisi yapılır?', 'Ana düşünce kısaca toparlanır.', ['Yeni bir konu açılır.', 'Hitap sözü yazılır.', 'Kahramanlar tanıtılır.'], 'Sonuç bölümü yazıyı bağlar.'),
        ('Hangi cümlenin yazımı doğrudur?', 'Bence o da haklı.', ['Bence oda haklı.', 'Bence o’da haklı.', 'Bence o da haklımı?'], '“Dahi” anlamındaki “da” ayrı yazılır.')])
