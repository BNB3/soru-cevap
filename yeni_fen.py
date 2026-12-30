# Fen Bilimleri: müfredattaki eksik konular (özgün anlatım ve sorular).
from yeni_mat import _s, _t, _l, _p


def ok(x1, y1, x2, y2, r):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    m = ((x1 + x2) / 2, (y1 + y2) / 2)
    u = [(m[0] + 9 * math.cos(a), m[1] + 9 * math.sin(a))] + [(m[0] + 9 * math.cos(a + k), m[1] + 9 * math.sin(a + k)) for k in (2.4, -2.4)]
    return _l(x1, y1, x2, y2, r, 3) + '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in u) + f'" fill="{r}"/>'


def kirilma():
    ic = '<rect x="10" y="110" width="280" height="100" fill="#cfe6f5"/>' + _l(10, 110, 290, 110) + _l(150, 15, 150, 205, '#536b65', 1.5, '6 5')
    ic += ok(60, 20, 150, 110, '#a8321f') + ok(150, 110, 200, 205, '#a8321f')
    ic += _t(24, 100, 'hava', 'start') + _t(24, 200, 'su', 'start') + _t(158, 26, 'normal', 'start') + _t(92, 84, 'gelen ışın', 'end') + _t(212, 180, 'kırılan ışın', 'start')
    return _s(310, 220, ic, 'Havadan suya geçen ışığın normale yaklaşarak kırılması')


def mercek():
    ic = '<path d="M90 30Q115 90 90 150Q65 90 90 30Z" fill="#cfe6f5" stroke="#17302b" stroke-width="2"/>'
    ic += '<path d="M275 30H325Q300 90 325 150H275Q300 90 275 30Z" fill="#cfe6f5" stroke="#17302b" stroke-width="2"/>'
    for y in (60, 90, 120):
        ic += ok(15, y, 90, y, '#a8321f') + _l(90, y, 165, 90 + (90 - y) * .0, '#a8321f', 3)
        ic += ok(225, y, 300, y, '#a8321f') + _l(300, y, 385, y + (y - 90) * 1.1, '#a8321f', 3)
    ic += '<circle cx="165" cy="90" r="5" fill="#17302b"/>' + _t(178, 78, 'F') + _t(90, 175, 'ince kenarlı: toplar') + _t(300, 175, 'kalın kenarlı: dağıtır')
    return _s(400, 188, ic, 'İnce ve kalın kenarlı mercekte ışığın yolu')


def atom(p, n, katman):
    import math
    ic = ''
    for i, e in enumerate(katman):
        r = 42 + 28 * i
        ic += f'<circle cx="120" cy="115" r="{r}" fill="none" stroke="#536b65" stroke-width="1.5"/>'
        for k in range(e):
            a = 2 * math.pi * k / e - math.pi / 2
            ic += f'<circle cx="{120 + r * math.cos(a):.1f}" cy="{115 + r * math.sin(a):.1f}" r="6" fill="#0b6b58"/>'
    ic += '<circle cx="120" cy="115" r="25" fill="#fdf1d6" stroke="#17302b" stroke-width="1.5"/>' + _t(120, 112, f'{p} p') + _t(120, 128, f'{n} n')
    ic += '<circle cx="245" cy="90" r="6" fill="#0b6b58"/>' + _t(258, 95, 'elektron', 'start') + _t(238, 120, 'p: proton', 'start') + _t(238, 142, 'n: nötron', 'start')
    return _s(325, 230, ic, f'{p} protonlu atom modeli')


def piramit():
    ic, ad = '', ['yılan', 'fare', 'çekirge', 'buğday']
    ic = ''
    for i, (a, r) in enumerate(zip(ad, ['#fbe6e1', '#fdf1d6', '#dcefe9', '#8fc4b5'])):
        y, w1, w2 = 15 + 42 * i, 38 * i, 38 * (i + 1)
        ic += _p([(170 - w1, y), (170 + w1, y), (170 + w2, y + 42), (170 - w2, y + 42)], r) + _t(170, y + (33 if i == 0 else 27), a)
    return _s(340, 195, ic, 'Ekoloji piramidi: en altta buğday, üstte çekirge, fare ve yılan')


def ekle(yeni, sekil, D):
    # ---------------------------------------------------------- 1. ÜNİTE
    yeni('fen-uzay', D, 'Uzay araştırmaları ve Türkiye',
        'Uydular, teleskoplar ve uzay araçları uzayı tanımamızı sağlar. Türkiye’nin de uyduları ve astronotu var.', [
        'Uzay teknolojileri|Yapay uydu: Dünya çevresinde dolanır. Haberleşme, hava durumu, yer gözlemi yapar.\nUzay sondası: Uzak gök cisimlerine gönderilen insansız araç.\nUzay istasyonu: Astronotların yaşayıp deney yaptığı yer.',
        'Teleskop|Uzaktaki gök cisimlerini gözlemlememizi sağlar.\nMercekli teleskoplar ışığı mercekle, aynalı teleskoplar aynayla toplar.\nIşık kirliliği az, yüksek ve havası temiz yerlere kurulur.',
        'Türkiye uzayda|TÜRKSAT uyduları haberleşme içindir. TÜRKSAT 6A yerli haberleşme uydumuzdur.\nRASAT, GÖKTÜRK-2 ve İMECE yer gözlemi yapar.\nTürkiye Uzay Ajansı 2018’de kuruldu. Alper Gezeravcı 2024’te uzaya giden ilk Türk astronot oldu.',
        'Uzay kirliliği|Görevi biten uydular ve roket parçaları Dünya çevresinde dolanır.\nÇalışan uydulara çarpıp zarar verebilir.'],
        'Uzay için geliştirilen teknolojiler günlük hayatımızda ne işe yarar?',
        'Uydularla telefonda konum bulur, hava durumunu öğrenir, televizyon izleriz. Uzay çalışmaları yeni malzemelerin gelişmesine de katkı sağlar.',
        'Uydu ile sonda aynı değildir. Uydu bir gök cisminin çevresinde dolanır, sonda uzağa araştırmaya gider.', [
        ('Uzaya giden ilk Türk astronot kimdir?', 'Alper Gezeravcı', ['Aziz Sancar', 'Cahit Arf', 'Ali Kuşçu'], '2024’te Uluslararası Uzay İstasyonu’na gitti.'),
        ('Hangi uydumuzun görevi haberleşmedir?', 'TÜRKSAT 6A', ['RASAT', 'GÖKTÜRK-2', 'İMECE'], 'Diğer üçü yer gözlem uydusudur.'),
        ('Gözlemevi için en uygun yer hangisidir?', 'Işığı az, yüksek ve havası temiz bir tepe', ['Işıklı bir şehir merkezi', 'Sisli bir deniz kıyısı', 'Dumanlı bir sanayi bölgesi'], 'Işık ve hava kirliliği görüntüyü bozar.'),
        ('Uzay kirliliğinin en önemli zararı hangisidir?', 'Çalışan uydulara çarpabilmesi', ['Denizleri tuzlu yapması', 'Yıldızları söndürmesi', 'Mevsimleri değiştirmesi'], 'Çok hızlı dolanan parçalar uydulara zarar verir.'),
        ('Uzak bir gezegeni incelemek için gönderilen insansız araca ne denir?', 'Uzay sondası', ['Uzay istasyonu', 'Gözlemevi', 'Yapay uydu'], 'Sondalar uzun yolculuklarla veri gönderir.'),
        ('Uzay kirliliğini azaltmak için hangisi yapılabilir?', 'Görevi biten uyduları yörüngeden çıkarmak', ['Daha çok uydu bırakmak', 'Teleskopları kapatmak', 'Uyduları boyamak'], 'Kullanılmayan uydular kontrollü biçimde yörüngeden alınabilir.')])

    yeni('fen-yildiz', D, 'Yıldızlar, galaksiler ve evren',
        'Yıldızlar doğar, yaşar ve ölür. Milyarlarca yıldız galaksiyi, bütün galaksiler evreni oluşturur.', [
        'Yıldız nedir?|Çok sıcak gazlardan oluşur, kendi ışığını yayar. Güneş bir yıldızdır.\nRengi sıcaklığını gösterir: mavi en sıcak, kırmızı en soğuk olanlardır.',
        'Yıldızın yaşamı|1. Bulutsu denen gaz ve toz bulutunda doğar.\n2. Uzun süre parlar.\n3. Yakıtı bitince ölür. Çok büyük kütleli olanlar kara deliğe dönüşebilir.',
        'Takımyıldız|Dünya’dan bakınca bir şekle benzetilen yıldız grubudur: Büyük Ayı, Orion.\nBu yıldızlar aslında birbirinden çok uzakta olabilir.',
        'Küçükten büyüğe|Dünya < Güneş < Güneş Sistemi < galaksi < evren.\nGalaksimizin adı Samanyolu’dur.'],
        'Işık yılı neyin birimidir?',
        'Zaman değil, uzaklık birimidir. Işığın bir yılda aldığı yoldur. Uzay çok büyük olduğu için kilometre yerine kullanılır.',
        'Kara delik gerçek bir delik değildir. Çekimi çok güçlü olduğu için ışık bile ondan kaçamaz.', [
        ('Hangisi küçükten büyüğe doğru sıralanmıştır?', 'Güneş – Samanyolu – evren', ['Evren – Güneş – Samanyolu', 'Samanyolu – evren – Güneş', 'Güneş – evren – Samanyolu'], 'Güneş, Samanyolu’nun içindedir. Samanyolu da evrenin içindedir.'),
        ('Yıldızlar hangi yapının içinde doğar?', 'Bulutsu', ['Kara delik', 'Gezegen', 'Takımyıldız'], 'Bulutsu, gaz ve toz bulutudur.'),
        ('Işık yılı neyi ölçer?', 'Uzaklığı', ['Zamanı', 'Sıcaklığı', 'Kütleyi'], 'Işığın bir yılda aldığı yoldur.'),
        ('Hangi renkteki yıldızın yüzeyi en sıcaktır?', 'Mavi', ['Kırmızı', 'Sarı', 'Turuncu'], 'Mavi yıldızlar en sıcak olanlardır.'),
        ('Güneş için hangisi doğrudur?', 'Orta büyüklükte bir yıldızdır.', ['En büyük gezegendir.', 'Evrenin merkezindedir.', 'Işığını Ay’dan alır.'], 'Güneş kendi ışığını yayan bir yıldızdır.'),
        ('Takımyıldızla ilgili hangisi doğrudur?', 'Dünya’dan bakınca bir şekle benzetilir.', ['Bütün yıldızları birbirine çok yakındır.', 'Bir gezegenin uydularıdır.', 'Yalnızca gündüz görülür.'], 'Yakın görünen yıldızlar aslında çok uzak olabilir.')])

    # ---------------------------------------------------------- 4. ÜNİTE
    yeni('fen-kirilma', D, 'Işığın kırılması',
        'Işık bir saydam ortamdan diğerine eğik geçerken yön değiştirir. Buna kırılma denir.', [
        'Neden kırılır?|Işığın hızı her ortamda farklıdır. Havada hızlı, suda yavaş, camda daha yavaştır.\nHızı değişince yönü de değişir.',
        'Terimler|Normal: Yüzeye dik çizilen hayalî çizgi.\nGelme açısı: Gelen ışın ile normal arasındaki açı.\nKırılma açısı: Kırılan ışın ile normal arasındaki açı.',
        'Kural|Az yoğundan çok yoğuna (hava → su): normale yaklaşır.\nÇok yoğundan az yoğuna (su → hava): normalden uzaklaşır.\nDik gelirse yön değiştirmez.',
        'Günlük hayatta|Bardaktaki kaşık kırık görünür. Havuz olduğundan sığ görünür. Sudaki balık gerçek yerinden yukarıda görünür.'],
        'Işık havadan cama geçerken gelme açısı 40° ise kırılma açısı 40°’den büyük mü, küçük müdür?',
        'Cam daha yoğundur, ışın normale yaklaşır. Bu yüzden kırılma açısı 40°’den küçüktür.',
        'Açıları yüzeyle değil, normalle ölç.', [
        ('Şekilde ışık havadan suya geçiyor. Hangisi doğrudur?', 'Işın normale yaklaşmıştır.', ['Işın normalden uzaklaşmıştır.', 'Işın geri yansımıştır.', 'Işın yön değiştirmemiştir.'], 'Su havadan daha yoğundur.'),
        ('Işığın kırılmasının nedeni nedir?', 'Hızının ortama göre değişmesi', ['Renginin değişmesi', 'Yok olması', 'Her cisimden geri dönmesi'], 'Ortam değişince hız, hız değişince yön değişir.'),
        ('Su yüzeyine dik gelen ışın nasıl ilerler?', 'Yön değiştirmeden devam eder.', ['Normale yaklaşır.', 'Normalden uzaklaşır.', 'Geri döner.'], 'Dik gelen ışın kırılmaz, yalnızca hızı değişir.'),
        ('Hangisi kırılma olayına örnektir?', 'Su dolu bardaktaki kaşığın kırık görünmesi', ['Aynada kendini görmek', 'Gölgenin oluşması', 'Duvara çarpan ışığın dağılması'], 'Ayna ve duvar yansımadır, gölge ışığın doğrusal yayılmasıyla oluşur.'),
        ('Işık sudan havaya eğik geçerken ne olur?', 'Normalden uzaklaşır.', ['Normale yaklaşır.', 'Hiç değişmez.', 'Suda durur.'], 'Çok yoğundan az yoğuna geçiyor.'),
        ('Havuzdaki madeni parayı almak isteyen biri neye dikkat etmelidir?', 'Paranın göründüğünden daha derinde olduğuna', ['Paranın göründüğünden daha yukarıda olduğuna', 'Paranın büyüdüğüne', 'Işığın suya girmediğine'], 'Kırılma nedeniyle cisimler yüzeye yakın görünür.')])
    sekil('fen-kirilma', kirilma(), {1: kirilma()})

    yeni('fen-mercek', D, 'Mercekler ve kullanım alanları',
        'İnce kenarlı mercek ışığı toplar, kalın kenarlı mercek ışığı dağıtır.', [
        'İnce kenarlı mercek|Ortası kalın, kenarı incedir.\nParalel ışınları bir noktada toplar. Bu noktaya odak noktası denir.\nYakındaki cismi büyük gösterir: büyüteç.',
        'Kalın kenarlı mercek|Ortası ince, kenarı kalındır.\nParalel ışınları dağıtır.\nCisimleri küçük gösterir.',
        'Göz kusurları|Miyop: Uzağı net göremez. Kalın kenarlı mercek kullanılır.\nHipermetrop: Yakını net göremez. İnce kenarlı mercek kullanılır.',
        'Nerede kullanılır?|Büyüteç, mikroskop, fotoğraf makinesi, dürbün, gözlük, projeksiyon.'],
        'Ormana atılan cam şişe neden yangına yol açabilir?',
        'Cam parçası ince kenarlı mercek gibi davranıp Güneş ışığını bir noktada toplayabilir. Orada sıcaklık artar ve kuru otlar tutuşabilir.',
        'Mercek ışığı kırar, ayna ise yansıtır. İkisini karıştırma.', [
        ('Işığı bir noktada toplayan mercek hangisidir?', 'İnce kenarlı mercek', ['Kalın kenarlı mercek', 'Düz cam', 'Düz ayna'], 'Toplanan nokta odak noktasıdır.'),
        ('Uzağı net göremeyen birinin gözlüğünde hangi mercek bulunur?', 'Kalın kenarlı', ['İnce kenarlı', 'Düz cam', 'Çukur ayna'], 'Bu kusur miyoptur, ışığı dağıtan mercekle düzeltilir.'),
        ('Büyüteçte hangi mercek kullanılır?', 'İnce kenarlı', ['Kalın kenarlı', 'Düz ayna', 'Buzlu cam'], 'Yakındaki cismi büyük gösterir.'),
        ('Paralel ışınların ince kenarlı mercekten geçince toplandığı noktaya ne denir?', 'Odak noktası', ['Normal', 'Gelme noktası', 'Yansıma noktası'], 'Şekilde F harfiyle gösterilir.'),
        ('Ormana cam şişe atmak neden tehlikelidir?', 'Işığı toplayıp yangın çıkarabilir.', ['Işığı soğutup buz yapar.', 'Ağaçların boyunu kısaltır.', 'Yağmuru engeller.'], 'Cam, mercek gibi davranabilir.'),
        ('Ortası ince, kenarları kalın olan mercekle yazıya bakılırsa yazı nasıl görünür?', 'Küçük', ['Büyük', 'Ters ve büyük', 'Renkli'], 'Kalın kenarlı mercek cisimleri küçük gösterir.')])
    sekil('fen-mercek', mercek(), {4: mercek()})

    # ---------------------------------------------------------- 5. ÜNİTE
    yeni('fen-atom', D, 'Atomun yapısı',
        'Her madde atomlardan oluşur. Ortada çekirdek, çevresinde hareket eden elektronlar vardır.', [
        'Üç temel parçacık|Proton: artı (+) yüklü, çekirdekte.\nNötron: yüksüz, çekirdekte.\nElektron: eksi (−) yüklü, çekirdeğin çevresindeki katmanlarda.',
        'Nötr atom|Proton sayısı ile elektron sayısı eşitse atom nötrdür. Artılar ve eksiler birbirini dengeler.',
        'Atomun kimliği|Atomun türünü proton sayısı belirler. 6 protonu olan her atom karbondur.',
        'Atom modeli değişti|Democritus, Dalton, Thomson, Rutherford ve Bohr farklı fikirler sundu.\nYeni kanıt bulununca bilimsel bilgi değişebilir.'],
        'Nötr bir atomda 8 proton var. Kaç elektronu vardır?',
        'Nötr atomda proton ve elektron sayısı eşittir. 8 elektronu vardır.',
        'Elektronun kütlesi çok küçüktür. Atomun kütlesinin neredeyse tamamı çekirdektedir.', [
        ('Çekirdekte hangi parçacıklar bulunur?', 'Proton ve nötron', ['Elektron ve proton', 'Yalnızca elektron', 'Elektron ve nötron'], 'Elektronlar çekirdeğin çevresindedir.'),
        ('Şekildeki nötr atomun kaç elektronu vardır?', '6', ['4', '12', '2'], 'Birinci katmanda 2, ikinci katmanda 4 elektron var. 6 protonla eşit.'),
        ('Atomun türünü ne belirler?', 'Proton sayısı', ['Nötron sayısı', 'Katmanların rengi', 'Atomun hızı'], 'Proton sayısı değişirse element de değişir.'),
        ('Yüksüz olan parçacık hangisidir?', 'Nötron', ['Proton', 'Elektron', 'Molekül'], 'Adı “nötr” sözünden gelir.'),
        ('Atom modellerinin zamanla değişmesi neyi gösterir?', 'Bilimsel bilginin yeni kanıtlarla gelişebildiğini', ['Bilimin hiçbir işe yaramadığını', 'Atomların zamanla değiştiğini', 'İlk bilim insanlarının çalışmadığını'], 'Bilim, kanıtla yenilenir.'),
        ('11 protonu ve 11 elektronu olan atomun yükü nedir?', 'Nötr', ['Artı', 'Eksi', '22'], 'Artı ve eksi yükler birbirine eşittir.')])
    sekil('fen-atom', atom(6, 6, [2, 4]), {2: atom(6, 6, [2, 4])})

    yeni('fen-element', D, 'Element, bileşik ve molekül',
        'Element tek tür atomdan oluşur. Bileşikte farklı atomlar birleşmiştir.', [
        'Element|Tek cins atom içerir: demir, oksijen, altın.\nSembolle gösterilir: H, O, Fe.',
        'Bileşik|Farklı cins atomların belirli oranda birleşmesiyle oluşur.\nFormülle gösterilir: H₂O (su), CO₂ (karbondioksit), NaCl (sofra tuzu).',
        'Molekül|İki veya daha çok atomun bağ yapıp oluşturduğu gruptur.\nO₂ element molekülü, H₂O bileşik molekülüdür.',
        'Formül okuma|H₂O: 2 hidrojen, 1 oksijen, toplam 3 atom.\nSağ alttaki küçük sayı atom sayısını söyler. Sayı yoksa 1’dir.'],
        'CO₂ molekülünde kaç çeşit ve toplam kaç atom vardır?',
        'C ve O olmak üzere 2 çeşit atom var. 1 karbon + 2 oksijen = 3 atom.',
        'Co kobalt elementidir, CO ise karbonmonoksit bileşiğidir. Büyük-küçük harfe dikkat et.', [
        ('Hangisi bileşiktir?', 'H₂O', ['O₂', 'Fe', 'N₂'], 'Su, hidrojen ve oksijenden oluşur. Diğerleri tek cins atom içerir.'),
        ('NH₃ (amonyak) molekülünde toplam kaç atom vardır?', '4', ['3', '2', '1'], '1 azot + 3 hidrojen = 4.'),
        ('Elementler neyle gösterilir?', 'Sembolle', ['Formülle', 'Denklemle', 'Grafikle'], 'Bileşikler formülle, elementler sembolle gösterilir.'),
        ('O₂ için hangisi doğrudur?', 'Element molekülüdür.', ['Bileşik molekülüdür.', 'Karışımdır.', 'Tek atomdur.'], 'İki atom da oksijendir, tek cinstir.'),
        ('Sofra tuzunun formülü hangisidir?', 'NaCl', ['H₂O', 'CO₂', 'NH₃'], 'Sodyum ve klordan oluşur.'),
        ('C₆H₁₂O₆ (glikoz) kaç çeşit element içerir?', '3', ['24', '6', '12'], 'Karbon, hidrojen ve oksijen: 3 çeşit. Toplam atom sayısı 24’tür.')])

    yeni('fen-periyodik', D, 'Element sembolleri ve periyodik tablo',
        'Periyodik tabloda yatay sıralara periyot, dikey sütunlara grup denir.', [
        'İlk 18 element|1 H hidrojen, 2 He helyum, 3 Li lityum, 4 Be berilyum, 5 B bor, 6 C karbon,\n7 N azot, 8 O oksijen, 9 F flor, 10 Ne neon, 11 Na sodyum, 12 Mg magnezyum,\n13 Al alüminyum, 14 Si silisyum, 15 P fosfor, 16 S kükürt, 17 Cl klor, 18 Ar argon.',
        'Sık görülenler|Au altın, Ag gümüş, Cu bakır, Fe demir, Zn çinko, Pb kurşun, Hg cıva, Pt platin, I iyot.',
        'Sembol yazma|İlk harf büyük, varsa ikinci harf küçük yazılır: Ca doğru, CA yanlış.\nBütün dünyada aynı semboller kullanılır.',
        'Grup ve periyot|7 periyot (yatay) ve 18 grup (dikey) vardır.\nElementler atom numarasına (proton sayısına) göre dizilir.\nAynı gruptakilerin özellikleri çoğunlukla benzerdir.'],
        'Atom numarası 11 olan elementin adı ve sembolü nedir?',
        'Sodyum, Na. 11 protonu vardır.',
        'Potasyum (K) ile fosforu (P), sodyum (Na) ile azotu (N) karıştırma.', [
        ('Altının sembolü hangisidir?', 'Au', ['Ag', 'Al', 'Ar'], 'Ag gümüş, Al alüminyum, Ar argondur.'),
        ('Periyodik tablodaki dikey sütunlara ne denir?', 'Grup', ['Periyot', 'Sembol', 'Katman'], 'Yatay sıralar periyottur.'),
        ('N sembolü hangi elemente aittir?', 'Azot', ['Sodyum', 'Neon', 'Nikel'], 'Sodyum Na, neon Ne, nikel Ni’dir.'),
        ('Elementler periyodik tabloda neye göre sıralanır?', 'Proton sayısına', ['Rengine', 'Bulunduğu yıla', 'Alfabeye'], 'Proton sayısı atom numarasıdır.'),
        ('Magnezyumun sembolü hangi seçenekte doğru yazılmıştır?', 'Mg', ['MG', 'mg', 'mG'], 'İlk harf büyük, ikinci harf küçük.'),
        ('Hangi eşleştirme yanlıştır?', 'Fe – flor', ['Cu – bakır', 'Hg – cıva', 'S – kükürt'], 'Fe demirdir, florun sembolü F’dir.')])

    yeni('fen-karisim', D, 'Karışımlar ve çözeltiler',
        'Karışımda maddeler özelliklerini kaybetmez. Her yeri aynı görünen karışıma homojen denir.', [
        'Karışım nedir?|Birden çok maddenin özelliklerini kaybetmeden bir araya gelmesidir. Salata, tuzlu su, hava.\nBelirli formülü ve oranı yoktur.',
        'Heterojen karışım|Her yeri aynı değildir, maddeler fark edilir: salata, ayran, kumlu su.',
        'Homojen karışım (çözelti)|Her yeri aynı görünür: tuzlu su, hava, sirke, çelik.',
        'Çözücü ve çözünen|Tuzlu suda su çözücü, tuz çözünendir.\nTuz erimez, çözünür. Erime ısıyla hâl değişimidir.'],
        'Şekerli çayda çözücü ve çözünen nedir?',
        'Çözen su (çay) çözücü, içinde dağılan şeker çözünendir.',
        '“Şeker suda eridi” deme, “çözündü” de.', [
        ('Hangisi homojen karışımdır?', 'Tuzlu su', ['Salata', 'Kumlu su', 'Ayran'], 'Tuz suda eşit dağılır.'),
        ('Karışımlar için hangisi yanlıştır?', 'Belirli bir formülleri vardır.', ['Maddeler özelliğini korur.', 'Fiziksel yolla ayrılabilir.', 'Birden çok madde içerir.'], 'Formülü olan bileşiktir.'),
        ('Kolonyada su ve alkol eşit dağılmıştır. Kolonya nedir?', 'Çözelti', ['Element', 'Heterojen karışım', 'Bileşik'], 'Her yeri aynı olan karışım çözeltidir.'),
        ('Limonata yaparken suya atılan şeker için doğru ifade hangisidir?', 'Suda çözünür.', ['Suda erir.', 'Suda buharlaşır.', 'Yeni bir elemente dönüşür.'], 'Erime için ısıyla hâl değişimi gerekir.'),
        ('Karışım ile bileşiğin ortak yönü hangisidir?', 'Birden çok cins atom içerebilmeleri', ['Belirli oranda birleşmeleri', 'Formülle gösterilmeleri', 'Yalnızca kimyasal yolla ayrılmaları'], 'Diğer üçü yalnızca bileşikler için doğrudur.'),
        ('Hangisi heterojen karışımdır?', 'Zeytinyağı ve su', ['Hava', 'Sirke', 'Tuzlu su'], 'Yağ suyun üstünde ayrı katman oluşturur.')])

    yeni('fen-cozunme', D, 'Çözünme hızını etkileyenler',
        'Sıcaklığı artırmak, karıştırmak ve maddeyi küçük parçalara ayırmak çözünmeyi hızlandırır.', [
        'Sıcaklık|Sıcak suda şeker daha hızlı çözünür.',
        'Karıştırma|Karıştırınca çözünen madde suyun her yerine ulaşır, hız artar.',
        'Tanecik boyutu|Toz şeker, küp şekerden hızlı çözünür. Küçük parçaların suya değen yüzeyi daha fazladır.',
        'Deney yaparken|Yalnız bir şeyi değiştir (bağımsız değişken).\nÖlçtüğün şey bağımlı değişkendir: çözünme süresi.\nDiğer her şeyi aynı tut (kontrol edilen).'],
        'Sıcaklığın etkisini araştırmak için iki bardağı nasıl hazırlarsın?',
        'Su miktarı, şeker miktarı ve türü aynı olmalı, ikisi de karıştırılmamalı. Yalnızca su sıcaklıkları farklı olmalı.',
        'Çözünme hızı ile çözünen madde miktarını karıştırma. Karıştırmak hızı değiştirir.', [
        ('Hangi durumda şeker en hızlı çözünür?', 'Sıcak suda toz şeker, karıştırarak', ['Soğuk suda küp şeker, karıştırmadan', 'Sıcak suda küp şeker, karıştırmadan', 'Soğuk suda toz şeker, karıştırarak'], 'Üç etken de hızı artırıyor.'),
        ('Toz şeker neden küp şekerden hızlı çözünür?', 'Suya değen yüzeyi daha fazladır.', ['Daha tatlıdır.', 'Kütlesi yoktur.', 'Başka bir maddedir.'], 'Tanecikler küçüldükçe temas yüzeyi artar.'),
        ('Eşit miktarda, aynı sıcaklıkta iki suya eşit toz tuz atılıyor. Yalnız biri karıştırılıyor. Hangi etken araştırılıyor?', 'Karıştırmanın etkisi', ['Sıcaklığın etkisi', 'Tanecik boyutunun etkisi', 'Su miktarının etkisi'], 'Farklı olan tek şey karıştırmadır.'),
        ('Bu deneyde bağımlı değişken hangisidir?', 'Çözünme süresi', ['Suyun sıcaklığı', 'Şeker miktarı', 'Bardağın boyu'], 'Ölçülen sonuç bağımlı değişkendir.', 'Ela, eşit miktarda şekeri 20 °C ve 60 °C sıcaklıktaki eşit miktar sulara atıyor. Çözünme sürelerini ölçüyor.'),
        ('Tanecik boyutunun etkisini araştıran deneyde ne farklı olmalıdır?', 'Birinde küp, birinde toz şeker kullanılması', ['Su sıcaklıkları', 'Su miktarları', 'Karıştırma hızları'], 'Yalnız araştırılan etken değiştirilir.'),
        ('Hangisi çözünme hızını artırmaz?', 'Suyu soğutmak', ['Suyu ısıtmak', 'Karıştırmak', 'Şekeri ezmek'], 'Soğuk suda çözünme yavaşlar.')])

    yeni('fen-ayirma', D, 'Karışımları ayırma',
        'Karışımı ayırırken maddelerin farklı özelliğini kullanırız: kaynama noktası veya yoğunluk gibi.', [
        'Buharlaştırma|Katı-sıvı çözeltiden katıyı almak için. Tuzlu suyu ısıtınca su uçar, tuz kalır.\nTuz göllerinde tuz böyle elde edilir.',
        'Damıtma|Sıvıyı da geri almak için. Buhar soğutulup yeniden sıvı yapılır.\nKaynama noktaları farklı sıvılar da böyle ayrılır: su ve alkol.',
        'Yoğunluk farkı|Birbirine karışmayan sıvılar ayırma hunisiyle ayrılır: su ve zeytinyağı. Yoğun olan altta kalır.\nKatılarda biri suda yüzer, diğeri batar: kum ve talaş.',
        'Nasıl seçerim?|Karışımın türüne ve neyi geri istediğine bak.'],
        'Tuzlu sudan hem tuzu hem saf suyu nasıl elde edersin?',
        'Damıtma yaparım. Su buharlaşır, soğutulunca başka kapta saf su olur. Tuz ilk kapta kalır.',
        'Buharlaştırmada su havaya karışır ve kaybolur. Suyu da istiyorsan damıtma gerekir.', [
        ('Su ve zeytinyağı nasıl ayrılır?', 'Ayırma hunisiyle', ['Mıknatısla', 'Buharlaştırmayla', 'Elemeyle'], 'Birbirine karışmazlar ve yoğunlukları farklıdır.'),
        ('Tuzlu sudan yalnızca tuz elde etmek için hangi yöntem yeterlidir?', 'Buharlaştırma', ['Ayırma hunisi', 'Yüzdürme', 'Süzme'], 'Su uçar, tuz kalır.'),
        ('Alkol ve su karışımı hangi özellik farkıyla ayrılır?', 'Kaynama noktası', ['Renk', 'Koku', 'Mıknatıslık'], 'Damıtmada önce kaynama noktası düşük olan alkol buharlaşır.'),
        ('Kum ve talaş karışımı nasıl kolayca ayrılır?', 'Suya atarak', ['Isıtarak', 'Karıştırarak', 'Damıtarak'], 'Talaş yüzer, kum dibe çöker.'),
        ('Ayırma hunisinde musluk açılınca önce hangi sıvı akar?', 'Yoğunluğu büyük olan', ['Yoğunluğu küçük olan', 'Rengi koyu olan', 'Kaynama noktası düşük olan'], 'Yoğun sıvı altta durur.'),
        ('Deniz suyundan içme suyu elde etmek için hangi yöntem uygundur?', 'Damıtma', ['Buharlaştırıp buharı uçurmak', 'Ayırma hunisi', 'Yüzdürme'], 'Buhar toplanıp yoğunlaştırılırsa saf su elde edilir.')])

    # ---------------------------------------------------------- 6. ÜNİTE
    yeni('fen-yuk', D, 'Elektrik yükleri',
        'Aynı yükler birbirini iter, zıt yükler çeker. Yüklenme, elektronların yer değiştirmesiyle olur.', [
        'Yük çeşitleri|Pozitif (+) ve negatif (−).\nElektron eksi yüklüdür ve hareket edebilir. Proton çekirdektedir, yer değiştirmez.',
        'Cisimlerin yükü|Nötr: proton = elektron.\nNegatif: elektron fazla (elektron almış).\nPozitif: elektron az (elektron vermiş).',
        'Çekme ve itme|(+) ile (+) iter.\n(−) ile (−) iter.\n(+) ile (−) çeker.\nYüklü cisim nötr cismi de çekebilir.',
        'Örnek|Balonu saçına sür. Balon elektron alıp eksi, saçın artı yüklenir ve birbirini çeker.'],
        'Bir cisimde 10 proton, 7 elektron var. Yükü nedir?',
        'Proton fazla: 10 − 7 = 3. Cisim pozitif yüklüdür.',
        'Nötr cisim “yükü olmayan” cisim değildir. Artı ve eksi yükleri eşittir.', [
        ('Hangi cisimler birbirini iter?', 'İki negatif yüklü cisim', ['Pozitif ve negatif cisim', 'Pozitif ve nötr cisim', 'Negatif ve nötr cisim'], 'Aynı cins yükler iter.'),
        ('Elektron veren nötr cismin yükü ne olur?', 'Pozitif', ['Negatif', 'Nötr', 'Yükü yok olur'], 'Eksi yük azalınca artı fazla kalır.'),
        ('12 protonu ve 15 elektronu olan cismin yükü nedir?', 'Negatif', ['Pozitif', 'Nötr', 'Belirlenemez'], 'Elektron sayısı fazladır.'),
        ('Elektriklenmede hangi parçacık yer değiştirir?', 'Elektron', ['Proton', 'Nötron', 'Çekirdek'], 'Proton ve nötron çekirdektedir.'),
        ('K cismi L’yi itiyor. L negatif yüklü ise K’nin yükü nedir?', 'Negatif', ['Pozitif', 'Nötr', 'Pozitif veya nötr'], 'İtme yalnız aynı yükler arasında olur.'),
        ('Yüklü bir çubuk, bir cismi çekiyor. Cisim için hangisi söylenebilir?', 'Zıt yüklü veya nötr olabilir.', ['Kesinlikle nötrdür.', 'Aynı yüklüdür.', 'Kesinlikle zıt yüklüdür.'], 'Yüklü cisim hem zıt yüklü hem nötr cismi çeker.')])

    yeni('fen-elektriklenme', D, 'Elektriklenme çeşitleri ve elektroskop',
        'Sürtünme ve dokunma temaslı elektriklenmedir. Etki ile elektriklenmede cisimler dokunmaz.', [
        'Sürtünme ile|İki farklı cisim sürtünür, biri elektron verir, diğeri alır.\nSonunda zıt yüklenirler: yün kumaş ve plastik tarak.',
        'Dokunma ile|Yüklü cisim nötr cisme dokunur.\nİkisi de aynı cins yüklenir.',
        'Etki ile (temassız)|Yüklü cisim yaklaştırılır ama değmez.\nNötr cisimde yükler bir yana kayar. Cisim uzaklaşınca eski hâline döner.',
        'Elektroskop|Cismin yüklü olup olmadığını gösterir.\nYüklüyse yaprakları açılır, nötrse kapalıdır.'],
        'Yıldırım ile elektriklenmenin ilişkisi nedir?',
        'Bulutlardaki su ve buz tanecikleri sürtünerek yüklenir. Biriken yük bulutla yer arasında boşalınca yıldırım oluşur. Paratoner bu yükü güvenle toprağa iletir.',
        'Sürtünmede zıt, dokunmada aynı cins yüklenme olur.', [
        ('Yün kumaşa sürtülen plastik kalem ile kumaşın yükleri için hangisi doğrudur?', 'Zıt yüklenirler.', ['Aynı cins yüklenirler.', 'İkisi de nötr kalır.', 'Yalnız kalem yüklenir.'], 'Biri elektron verir, diğeri alır.'),
        ('Negatif küre nötr özdeş küreye dokundurulup ayrılıyor. Son yükler nasıl olur?', 'İkisi de negatif', ['İkisi de pozitif', 'Biri pozitif, biri negatif', 'İkisi de nötr'], 'Dokunmada aynı cins yük paylaşılır.'),
        ('Nötr elektroskobun yaprakları nasıldır?', 'Kapalıdır.', ['Açıktır.', 'Biri açık, biri kapalıdır.', 'Sürekli hareketlidir.'], 'Yük olmayınca yapraklar birbirini itmez.'),
        ('Temassız elektriklenme hangisidir?', 'Etki ile elektriklenme', ['Sürtünme ile elektriklenme', 'Dokunma ile elektriklenme', 'Hiçbiri'], 'Yüklü cisim yalnızca yaklaştırılır.'),
        ('Hangisi elektriklenmeye örnek değildir?', 'Mıknatısın demiri çekmesi', ['Kazağı çıkarırken çıtırtı duyulması', 'Taranan saçın tarağa yapışması', 'Yıldırım oluşması'], 'Mıknatısta manyetik kuvvet etkilidir.'),
        ('Yakıt taşıyan araçların arkasında yere değen zincir neden bulunur?', 'Biriken yükü toprağa iletmek için', ['Aracı yavaşlatmak için', 'Ses çıkarmak için', 'Yolu temizlemek için'], 'Buna topraklama denir, kıvılcım tehlikesini azaltır.')])

    # ---------------------------------------------------------- 7. ÜNİTE
    yeni('fen-besin', D, 'Besin zinciri ve enerji akışı',
        'Enerji bitkilerden otçullara, onlardan etçillere geçer. Her basamakta azalır.', [
        'Kim kimdir?|Üretici: Besinini kendi yapar (bitkiler).\nTüketici: Besinini başka canlıdan alır (hayvanlar).\nAyrıştırıcı: Ölü canlıları parçalar (bazı bakteri ve mantarlar).',
        'Besin zinciri|Buğday → çekirge → fare → yılan.\nOk, enerjinin gittiği yönü gösterir: yenen → yiyen.\nBirçok zincir birleşince besin ağı olur.',
        'Ekoloji piramidi|En altta üreticiler vardır.\nYukarı çıktıkça enerji ve canlı sayısı çoğunlukla azalır.\nHer basamağa enerjinin yaklaşık %10’u geçer.',
        'Biyolojik birikim|Zehirli maddeler vücuttan atılamaz, zincirde yukarı çıktıkça birikir.\nEn çok en üstteki canlıda bulunur.'],
        'Buğday → çekirge → fare → yılan zincirinde çekirgeler yok olursa ne olur?',
        'Fareler besinsiz kalıp azalır, onlarla beslenen yılanlar da azalır. Çekirge yemediği için buğday önce artar.',
        'Ok işareti “yer” demek değildir. Enerjinin kime gittiğini gösterir.', [
        ('Besin zincirinin ilk basamağında hangisi bulunur?', 'Üretici', ['Etçil', 'Ayrıştırıcı', 'Otçul'], 'Enerjiyi ilk olarak bitkiler Güneş’ten alır.'),
        ('Piramitte enerjinin en az olduğu canlı hangisidir?', 'Yılan', ['Fare', 'Çekirge', 'Buğday'], 'Yukarı çıktıkça aktarılan enerji azalır.'),
        ('Piramitte tarım ilacı en çok hangi canlının vücudunda birikir?', 'Yılan', ['Buğday', 'Çekirge', 'Fare'], 'Biyolojik birikim üst basamakta en fazladır.'),
        ('Ölü bitki ve hayvanları parçalayıp toprağa madde kazandıran canlılar hangileridir?', 'Ayrıştırıcılar', ['Üreticiler', 'Otçullar', 'Etçiller'], 'Bazı bakteri ve mantarlar bu görevi yapar.'),
        ('Üreticilerde 10 000 birim enerji varsa, %10 kuralına göre birincil tüketicilere yaklaşık kaç birim geçer?', '1000', ['100', '9000', '10 000'], '10 000’in %10’u 1000’dir.'),
        ('Birden çok besin zincirinin birbirine bağlanmasına ne denir?', 'Besin ağı', ['Ekoloji piramidi', 'Biyolojik birikim', 'Yaşam alanı'], 'Doğada canlılar genellikle birden çok besinle beslenir.')])
    sekil('fen-besin', piramit(), {2: piramit(), 3: piramit()})

    yeni('fen-surdur', D, 'Sürdürülebilir yaşam ve su ayak izi',
        'Kaynakları, gelecekteki insanlara da yetecek biçimde kullanmaya sürdürülebilir yaşam denir.', [
        'Neden tasarruf?|Dünya’daki suyun çok azı tatlı sudur ve hepsine ulaşamayız.\nKömür ve petrol gibi kaynaklar da bir gün biter.',
        'Su ayak izi|Kullandığın toplam sudur. İçtiğin suyla sınırlı değildir.\nYediğin yemeğin ve giydiğin tişörtün üretiminde harcanan su da sayılır.',
        'Evde neler yapabilirim?|Diş fırçalarken musluğu kapat.\nMakineyi dolunca çalıştır.\nKullanmadığın ışığı söndür.\nYemeğini israf etme.',
        'Atık su ve geri dönüşüm|Atık su arıtılıp yeniden kullanılabilir.\nKâğıt, cam, plastik ve metali ayrı topla.'],
        'Bir musluktan dakikada 6 litre su akıyor. 3 dakika diş fırçalarken musluğu kapatırsan kaç litre tasarruf edersin?',
        '6 × 3 = 18 litre. Günde iki kez yaparsan 36 litre eder.',
        'Az su içmek tasarruf değildir. Vücudun için yeterli su içmelisin, israfı azaltmalısın.', [
        ('Su ayak izi neyi gösterir?', 'Doğrudan ve dolaylı kullanılan toplam suyu', ['Yalnızca içilen suyu', 'Denizdeki su miktarını', 'Yağan yağmuru'], 'Ürünlerin yapımında harcanan su da dâhildir.'),
        ('Hangisi su tasarrufu sağlar?', 'Çamaşır makinesini dolunca çalıştırmak', ['Araba yıkarken hortumu açık bırakmak', 'Bulaşığı akan suyun altında yıkamak', 'Damlayan musluğu bırakmak'], 'Daha az yıkama, daha az su demektir.'),
        ('Sürdürülebilir yaşam için hangisi doğrudur?', 'Kaynakları gelecek nesilleri düşünerek kullanmak', ['Bütün kaynakları hemen tüketmek', 'Hiç kaynak kullanmamak', 'Yalnızca kendini düşünmek'], 'Amaç bugünün ihtiyacını, geleceği tehlikeye atmadan karşılamaktır.'),
        ('Damlayan musluk günde 15 litre su harcıyor. 30 günde kaç litre boşa gider?', '450', ['45', '150', '500'], '15 × 30 = 450.'),
        ('Atık suyun arıtılmasının yararı hangisidir?', 'Yeniden kullanılabilmesi ve doğanın kirlenmemesi', ['Suyun yok edilmesi', 'Deniz suyunun artması', 'Musluk suyunun ısınması'], 'Arıtılan su örneğin sulamada kullanılabilir.'),
        ('Hangi davranış enerji tasarrufu sağlar?', 'Çıkarken ışıkları kapatmak', ['Buzdolabının kapağını açık tutmak', 'Televizyonu boşuna açık bırakmak', 'Pencere açıkken ısıtıcı çalıştırmak'], 'Kullanılmayan aydınlatma kapatılır.')])


def ekler(ek):
    ek('fen-is', [
        ('Bir öğrenci 50 N ağırlığındaki çantayı 2 m yukarı kaldırıyor. Kuvvet yönünde yaptığı iş kaç J’dür?', '100', ['25', '52', '48'], '50 × 2 = 100 J.'),
        ('Hangisinde esneklik potansiyel enerjisi vardır?', 'Gerilmiş lastik', ['Rafta duran kitap', 'Yerde duran top', 'Akan su'], 'Gerilen cisimlerde esneklik potansiyel enerjisi depolanır.')])
    ek('fen-enerji', [
        ('Salıncak en yüksek noktadan en alt noktaya inerken hangisi olur?', 'Çekim potansiyel enerjisi kinetik enerjiye dönüşür.', ['Kinetik enerji çekim potansiyel enerjisine dönüşür.', 'Enerji yok olur.', 'İki enerji de sıfır olur.'], 'Yükseklik azalır, sürat artar.'),
        ('Ellerimizi birbirine sürtünce ısınmasının nedeni nedir?', 'Hareket enerjisinin ısıya dönüşmesi', ['Isının yoktan oluşması', 'Potansiyel enerjinin artması', 'Enerjinin yok olması'], 'Sürtünme, hareket enerjisini ısıya çevirir.')])
    ek('fen-dolasim', [
        ('Kan ile hücreler arasında madde alışverişi hangi damarlarda olur?', 'Kılcal damarlarda', ['Atardamarlarda', 'Toplardamarlarda', 'Aortta'], 'Kılcal damarların duvarı çok incedir.'),
        ('Koşarken nabzın artmasının nedeni nedir?', 'Kalbin kaslara daha çok kan pompalaması', ['Kanın azalması', 'Kalbin dinlenmesi', 'Damarların kapanması'], 'Nabız, kalp atışının damarda hissedilmesidir.')])
    ek('fen-solunum', [
        ('Burnun görevlerinden hangisi yanlıştır?', 'Oksijeni kana geçirmek', ['Havayı ısıtmak', 'Havayı nemlendirmek', 'Tozları tutmak'], 'Oksijen kana alveollerde geçer.'),
        ('Akciğerleri genişleten yapılar hangileridir?', 'Diyafram ve kaburga kasları', ['Akciğerin kendi kasları', 'Mide kasları', 'Kol kasları'], 'Akciğerde kas bulunmaz.')])
    ek('fen-bosaltim', [('Karaciğerin boşaltımdaki görevi hangisidir?', 'Amonyağı daha az zararlı üreye çevirmek', ['İdrarı depolamak', 'Ter üretmek', 'Kanı pompalamak'], 'Üre daha sonra böbreklerden atılır.')])
    ek('fen-organ', [('Akciğer sağlığı için hangisi yapılmalıdır?', 'Sigara dumanından uzak durmak', ['Kapalı yerde hiç hava almamak', 'Ağızdan solumak', 'Hareketsiz kalmak'], 'Sigara dumanı içmeyenlere de zarar verir.')])
