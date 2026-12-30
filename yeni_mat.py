# Matematik: müfredattaki eksik konular (özgün anlatım ve sorular).
import math


def _s(w, h, ic, ad):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{ad}" font-family="Segoe UI,sans-serif" '
            f'font-size="15" fill="#17302b" stroke-linejoin="round" stroke-linecap="round">{ic}</svg>')


def _t(x, y, t, a='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{a}">{t}</text>'


def _l(x1, y1, x2, y2, r='#17302b', w=2, d=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>'


def _p(p, r='#dcefe9'):
    return '<polygon points="' + ' '.join(f'{x},{y}' for x, y in p) + f'" fill="{r}" stroke="#17302b" stroke-width="2"/>'


def dogru(a, b, isaret):
    s = 44
    ic = _l(12, 40, 28 + (b - a) * s, 40)
    for i in range(a, b + 1):
        x = 20 + (i - a) * s
        ic += _l(x, 34, x, 46) + _t(x, 66, str(i).replace('-', '−'))
    for v, ad in isaret:
        x = round(20 + (v - a) * s, 1)
        ic += f'<circle cx="{x}" cy="40" r="6" fill="#0b6b58"/>' + _t(x, 24, ad)
    return _s(40 + (b - a) * s, 76, ic, 'Sayı doğrusu')


def yansima():
    ic = _p([(50, 40), (50, 140), (110, 140)]) + _p([(250, 40), (250, 140), (190, 140)], '#fdf1d6')
    ic += _l(150, 14, 150, 166, '#a8321f', 2, '6 5') + _t(150, 184, 'simetri doğrusu') + _t(40, 36, 'A') + _t(262, 36, 'A′')
    ic += _l(50, 40, 250, 40, '#536b65', 1, '3 4') + _t(100, 32, '5 birim') + _t(200, 32, '5 birim')
    return _s(300, 194, ic, 'Bir üçgen ve doğruya göre yansıması')


def ortadikme():
    ic = _l(40, 90, 260, 90) + _l(150, 14, 150, 166, '#0b6b58', 2) + _l(150, 40, 40, 90, '#536b65', 1.5, '5 4') + _l(150, 40, 260, 90, '#536b65', 1.5, '5 4')
    ic += '<path d="M150 78h12v12" fill="none" stroke="#17302b" stroke-width="1.5"/><circle cx="150" cy="40" r="5" fill="#0b6b58"/>'
    ic += _t(30, 95, 'A') + _t(272, 95, 'B') + _t(166, 36, 'P') + _t(138, 110, 'M')
    return _s(300, 180, ic, 'AB doğru parçasının orta dikmesi')


def ucgen():
    ic = _p([(30, 170), (270, 170), (90, 30)])
    ic += _l(90, 30, 90, 170, '#a8321f') + _l(90, 30, 150, 170, '#0b6b58') + _t(90, 22, 'A') + _t(22, 186, 'B') + _t(280, 186, 'C') + _t(90, 190, 'H') + _t(150, 190, 'D')
    ic += '<path d="M90 160h10v10" fill="none" stroke="#17302b" stroke-width="1.5"/>'
    return _s(300, 200, ic, 'ABC üçgeninde AH yükseklik, AD kenarortay')


def daire(r_yazi, aci=None):
    ic = '<circle cx="110" cy="105" r="85" fill="#dcefe9" stroke="#17302b" stroke-width="2"/>'
    if aci:
        t = math.radians(aci)
        x, y = 110 + 85 * math.cos(t), 105 - 85 * math.sin(t)
        ic += f'<path d="M110 105L195 105A85 85 0 {int(aci > 180)} 0 {x:.1f} {y:.1f}Z" fill="#8fc4b5" stroke="#17302b" stroke-width="2"/>' + _t(138, 97, f'{aci}°')
    else:
        ic += _l(110, 105, 195, 105)
    ic += '<circle cx="110" cy="105" r="3"/>' + _t(152, 123, r_yazi) + _t(98, 110, 'O')
    return _s(220, 205, ic, 'Daire')


def yamuk(ust, alt, h):
    ic = _p([(80, 30), (200, 30), (260, 140), (30, 140)]) + _l(80, 30, 80, 140, '#a8321f', 2, '5 4')
    ic += _t(140, 22, ust) + _t(145, 160, alt) + _t(90, 92, h, 'start')
    return _s(290, 170, ic, 'Yamuk')


def eskenar(e, f):
    ic = _p([(20, 90), (140, 20), (260, 90), (140, 160)]) + _l(20, 90, 260, 90, '#a8321f', 2, '5 4') + _l(140, 20, 140, 160, '#a8321f', 2, '5 4')
    return _s(280, 185, ic + _t(205, 84, e) + _t(148, 60, f, 'start'), 'Eşkenar dörtgen ve köşegenleri')


def cizgi(baslik, x, y, ust):
    W, H = 60 + 60 * len(x), 210
    f = lambda v: round(170 - v / ust * 140, 1)
    ic = _l(45, 20, 45, 170) + _l(45, 170, W - 5, 170) + _t(W / 2, 14, baslik)
    for k in range(0, ust + 1, ust // 4):
        ic += _l(45, f(k), W - 5, f(k), '#cfdcd7', 1) + _t(38, f(k) + 5, str(k), 'end')
    pts = [(75 + 60 * i, f(v)) for i, v in enumerate(y)]
    ic += '<polyline points="' + ' '.join(f'{a},{b}' for a, b in pts) + '" fill="none" stroke="#0b6b58" stroke-width="3"/>'
    for (a, b), n in zip(pts, x):
        ic += f'<circle cx="{a}" cy="{b}" r="5" fill="#0b6b58"/>' + _t(a, 192, n)
    return _s(W, H, ic, baslik)


def ekle(yeni, sekil, D):
    # ---------------------------------------------------------- 1. TEMA
    yeni('mat-tam', D, 'Tam sayılar ve mutlak değer',
        'Sıfırın sağındaki sayılar pozitif, solundakiler negatiftir. Mutlak değer, sayının sıfıra uzaklığıdır.', [
        'Tam sayı nedir?|…, −3, −2, −1, 0, 1, 2, 3, … sayılarına tam sayı denir.\nPozitif sayılar sıfırın sağında, negatif sayılar solundadır.\nSıfır ne pozitif ne negatiftir.',
        'Günlük hayatta|Sıfırın altında 5 derece: −5.\nZemin katın 2 kat altı: −2.\n10 TL borç: −10.',
        'Hangisi büyük?|Sayı doğrusunda sağda olan her zaman büyüktür.\nBu yüzden −2, −7’den büyüktür. −2 derece, −7 dereceden daha sıcaktır.',
        'Mutlak değer|Sayının sıfıra olan uzaklığıdır ve |x| ile gösterilir.\nUzaklık eksi olamaz. |−4| = 4 ve |4| = 4.'],
        'Hava sıcaklığı sabah −6 °C, öğlen 3 °C. Sıcaklık kaç derece arttı?',
        '−6’dan 0’a kadar 6 derece, 0’dan 3’e kadar 3 derece var. 6 + 3 = 9 derece arttı.',
        'Negatif sayılarda rakamı büyük olan küçüktür: −9 < −4.', [
        ('−8, −3, 0, 2 sayılarından en küçüğü hangisidir?', '−8', ['−3', '0', '2'], 'Sayı doğrusunda en solda olan −8’dir.'),
        ('|−7| + |2| işleminin sonucu kaçtır?', '9', ['−5', '5', '−9'], '|−7| = 7 ve |2| = 2. Toplam 9.'),
        ('Bir dalgıç deniz yüzeyinin 12 metre altında. Bunu gösteren tam sayı hangisidir?', '−12', ['12', '0', '−1'], 'Deniz yüzeyi 0 kabul edilir, altı negatiftir.'),
        ('Mutlak değeri 5 olan tam sayılar hangileridir?', '−5 ve 5', ['Yalnız 5', 'Yalnız −5', '0 ve 5'], 'Sıfıra 5 birim uzakta iki sayı vardır: −5 ve 5.'),
        ('Sıcaklık −4 °C iken 7 derece düşüyor. Yeni sıcaklık kaç °C olur?', '−11', ['3', '−3', '11'], 'Düşmek çıkarmaktır: −4 − 7 = −11.'),
        ('Şekilde A ile B noktaları arasındaki uzaklık kaç birimdir?', '6', ['2', '4', '8'], 'A −4’te, B 2’de. −4’ten 0’a 4, 0’dan 2’ye 2 birim. Toplam 6.')])
    sekil('mat-tam', dogru(-4, 4, [(-3, '−3'), (3, '3')]), {6: dogru(-5, 4, [(-4, 'A'), (2, 'B')])})

    yeni('mat-ondalik', D, 'Rasyonel sayılar ve ondalık gösterim',
        'Kesir olarak yazılabilen her sayı rasyoneldir. Payı paydaya bölersen ondalık gösterimi bulursun.', [
        'Rasyonel sayı nedir?|Payı ve paydası tam sayı olan, paydası 0 olmayan sayılardır.\n3/4, −2/5, 0,7 ve 6 rasyoneldir. Çünkü 0,7 = 7/10 ve 6 = 6/1.',
        'Kesri ondalığa çevirme|1. yol: Paydayı 10, 100 veya 1000 yap. 3/5 = 6/10 = 0,6.\n2. yol: Payı paydaya böl. 1 ÷ 4 = 0,25.',
        'Devirli ondalık|Bazen bölme hiç bitmez. 1/3 = 0,333…\nTekrar eden rakamın üstüne çizgi konur. Bu uygulamada devreden kısmı ayraçla gösteriyoruz: 0,(3).\n5/11 = 0,454545… = 0,(45).',
        'Eksi işareti|−1/2, −(1/2) ve 1/(−2) aynı sayıdır. İşaret payda da olsa sayı negatiftir.'],
        '7/20 sayısını ondalık yaz.',
        'Paydayı 100 yapalım. Pay ve paydayı 5 ile çarpınca 35/100 olur. Yani 0,35.',
        'Payda hiçbir zaman 0 olamaz. 5/0 diye bir sayı yoktur, ama 0/5 = 0’dır.', [
        ('3/8 sayısının ondalık gösterimi hangisidir?', '0,375', ['0,38', '3,8', '0,83'], '3 ÷ 8 = 0,375. Kontrol: 8 × 0,375 = 3.'),
        ('0,45 sayısının en sade kesir gösterimi hangisidir?', '9/20', ['45/10', '4/5', '9/10'], '45/100, 5 ile sadeleşince 9/20 olur.'),
        ('Aşağıdakilerden hangisinin ondalık gösterimi devirlidir?', '2/3', ['1/4', '3/5', '7/10'], '2 ÷ 3 = 0,666… bitmez. Diğerleri 0,25; 0,6 ve 0,7’dir.'),
        ('Aşağıdakilerden hangisi rasyonel sayı belirtmez?', '4/0', ['0/4', '−4', '0,4'], 'Payda 0 olamaz.'),
        ('−1/5 sayısına eşit olan hangisidir?', '−0,2', ['−0,5', '0,2', '−1,5'], '1/5 = 2/10 = 0,2. İşaret eksi kalır.'),
        ('0,(6) = 0,666… sayısı hangi kesre eşittir?', '2/3', ['6/10', '3/5', '1/6'], '2 ÷ 3 = 0,666… 6/10 ise yalnızca 0,6’dır.')])

    yeni('mat-sirala', D, 'Rasyonel sayıları karşılaştırma ve sıralama',
        'Sayıları aynı biçime getir, sonra karşılaştır. Negatiflerde sıfıra yakın olan büyüktür.', [
        'Önce işarete bak|Pozitif her sayı negatiften büyüktür.\n1/100 bile −50’den büyüktür.',
        'İki pozitif sayı|Paydaları eşitle, payı büyük olan büyüktür. 2/3 = 8/12 ve 3/4 = 9/12. Yani 3/4 büyük.\nİstersen ondalığa çevirip bak.',
        'İki negatif sayı|Önce işaretsiz karşılaştır, sonra sonucu ters çevir.\n3/4 > 2/3 olduğu için −3/4 < −2/3.',
        'Kısa yol|Yarıma (1/2) göre karşılaştır. 3/7 yarımdan küçük, 5/9 yarımdan büyük. Hemen 5/9 > 3/7 diyebilirsin.'],
        '−0,5; 1/4; −3/4 sayılarını küçükten büyüğe sırala.',
        'Ondalık yazalım: −0,5; 0,25; −0,75. En solda −0,75 var. Sıra: −3/4 < −0,5 < 1/4.',
        'Negatif sayılarda sıralama ters döner. −0,9, −0,1’den küçüktür.', [
        ('Aşağıdakilerden hangisi en büyüktür?', '5/6', ['1/2', '2/3', '3/4'], 'Payda 12: 10/12, 6/12, 8/12, 9/12. En büyük 5/6.'),
        ('Hangi karşılaştırma doğrudur?', '−1/2 < −1/4', ['−1/2 > −1/4', '−3 > −2', '1/5 > 1/4'], '−0,5 daha soldadır, yani −0,25’ten küçüktür.'),
        ('−1,2; −0,8; 0,3 sayılarının büyükten küçüğe sıralanışı hangisidir?', '0,3 > −0,8 > −1,2', ['−1,2 > −0,8 > 0,3', '0,3 > −1,2 > −0,8', '−0,8 > 0,3 > −1,2'], 'Pozitif en büyük. Negatiflerde sıfıra yakın olan −0,8 daha büyüktür.'),
        ('2/5 ile 3/5 arasında olan sayı hangisidir?', '0,5', ['0,3', '0,7', '1/5'], '2/5 = 0,4 ve 3/5 = 0,6. Arada 0,5 vardır.'),
        ('Dört yüzücünün 50 metre süreleri 31,25; 31,2; 31,08 ve 31,5 saniyedir. En hızlı yüzücünün süresi hangisidir?', '31,08', ['31,2', '31,25', '31,5'], 'En hızlı olan en kısa sürede bitirir. 31,08 < 31,20 < 31,25 < 31,50.'),
        ('Dört şehrin sıcaklıkları −2,5; −3; 1 ve −0,5 °C’dir. En soğuk şehirde sıcaklık kaç °C’dir?', '−3', ['−2,5', '−0,5', '1'], 'En soğuk, en küçük sayıdır: −3.')])

    # ---------------------------------------------------------- İSTATİSTİK
    yeni('mat-arastirma', D, 'Veri türleri, evren ve örneklem',
        'Bir soruyu veri toplayarak cevaplarız. Kime soracağımızı ve hangi grafiği kullanacağımızı doğru seçmek gerekir.', [
        'İki tür veri|Kategorik veri: gruplara ayrılır, sayı değildir. Göz rengi, sevilen ders.\nNicel veri: ölçülür veya sayılır. Boy, sıcaklık, kardeş sayısı.',
        'Evren ve örneklem|Evren: Merak ettiğin grubun tamamı. Okuldaki 800 öğrenci.\nÖrneklem: Evrenden seçip sorduğun küçük grup. 80 öğrenci.',
        'İyi örneklem|Evreni iyi temsil etmelidir. Her sınıftan rastgele öğrenci seçmek iyidir.\nYalnız futbol takımına “En sevdiğin spor ne?” diye sormak yanıltır.',
        'Hangi grafik?|Nokta grafiği: her veri bir noktadır, tekrarları gösterir.\nÇizgi grafiği: zamanla değişimi gösterir.\nSütun grafiği: grupları karşılaştırır.'],
        'Bir okulda öğrencilerin uyku süresi araştırılıyor. Her sınıftan 5 öğrenciye soruluyor. Evren, örneklem ve veri türü nedir?',
        'Evren okulun bütün öğrencileri, örneklem soru sorulan öğrencilerdir. Uyku süresi ölçüldüğü için nicel veridir.',
        'Grafiklerde dikey eksen 0’dan başlamıyorsa küçük fark büyük görünür. Önce eksendeki sayılara bak.', [
        ('Aşağıdakilerden hangisi nicel veridir?', 'Öğrencilerin boy uzunluğu', ['Öğrencilerin göz rengi', 'Sevilen müzik türü', 'Doğulan şehir'], 'Boy ölçülür ve sayıyla ifade edilir.'),
        ('Bir ilçedeki 5000 öğrencinin okuma alışkanlığı için 250 öğrenciye soru soruluyor. Örneklem hangisidir?', 'Soru sorulan 250 öğrenci', ['5000 öğrencinin tamamı', 'İlçedeki öğretmenler', 'Okunan kitaplar'], '5000 öğrenci evren, seçilen 250 öğrenci örneklemdir.'),
        ('“Okulumuzda en sevilen ders hangisi?” sorusu için en uygun örneklem hangisidir?', 'Her sınıftan rastgele seçilen öğrenciler', ['Yalnızca matematik kulübü', 'Yalnızca 5. sınıflar', 'Yalnızca öğretmenler'], 'Her gruptan rastgele seçim, okulu daha iyi temsil eder.'),
        ('Grafiğe göre sıcaklık en çok hangi iki gün arasında artmıştır?', 'Salı – Çarşamba', ['Pazartesi – Salı', 'Çarşamba – Perşembe', 'Perşembe – Cuma'], 'Artışlar: 4→6 (2), 6→14 (8). Çarşambadan perşembeye düşüyor, sonra 2 artıyor.'),
        ('Grafiğe göre beş günlük sıcaklığın açıklığı kaç derecedir?', '10', ['14', '8', '4'], 'En büyük 14, en küçük 4. Fark 10.'),
        ('Bir reklam “Ürünümüzü kullananların %90’ı memnun” diyor. Yalnızca 10 kişiye sorulmuş. En doğru yorum hangisidir?', 'Örneklem çok küçük, sonuç yanıltıcı olabilir.', ['Herkes üründen memnundur.', 'Ürün kesinlikle kötüdür.', 'Yüzde verildiği için sonuç kesindir.'], 'Az kişiye sorulan sonuç herkese genellenemez.')])
    g = cizgi('Öğle sıcaklığı (°C)', ['Pzt', 'Sal', 'Çar', 'Per', 'Cum'], [4, 6, 14, 10, 12], 16)
    sekil('mat-arastirma', None, {4: g, 5: g})

    # ---------------------------------------------------------- DÖNÜŞÜM
    yeni('mat-yansima', D, 'Yansıma (simetri)',
        'Yansıma, şeklin aynadaki görüntüsüdür. Şeklin boyu değişmez, yönü ters döner.', [
        'Ayna gibi düşün|Simetri doğrusu aynadır. Şekil ile görüntüsü aynaya eşit uzaklıktadır.\nAynanın 3 birim solundaki nokta, 3 birim sağa gider.',
        'Ne değişmez?|Kenar uzunlukları, açılar ve alan aynı kalır. Şekil ile görüntüsü eştir.',
        'Ne değişir?|Yön ters döner. Sağ el, aynada sol el gibi görünür.',
        'Nasıl çizilir?|1. Her köşeden simetri doğrusuna dik in.\n2. Aynı uzaklık kadar öbür tarafa geç.\n3. Bulduğun noktaları sırayla birleştir.'],
        'Bir nokta simetri doğrusunun 4 birim sağında. Görüntüsü ile arasındaki uzaklık kaç birimdir?',
        'Görüntü 4 birim solda olur. Aradaki uzaklık 4 + 4 = 8 birimdir.',
        'Uzaklığı doğruya eğik değil, dik olarak ölç.', [
        ('Şekildeki üçgenin görüntüsüyle ilgili hangisi yanlıştır?', 'Görüntünün alanı iki katına çıkar.', ['Kenar uzunlukları aynıdır.', 'Açıları aynıdır.', 'Simetri doğrusuna uzaklıkları eşittir.'], 'Yansımada boyut değişmez, alan aynı kalır.'),
        ('Bir nokta simetri doğrusuna 7 birim uzaktadır. Görüntüsünün doğruya uzaklığı kaç birimdir?', '7', ['14', '3,5', '0'], 'Nokta ile görüntüsü doğruya eşit uzaklıktadır.'),
        ('Simetri doğrusunun üzerindeki bir noktanın yansıması nerededir?', 'Aynı yerdedir.', ['Bir birim sağdadır.', 'Şeklin merkezindedir.', 'Yansıması olmaz.'], 'Doğruya uzaklığı 0’dır, görüntü de 0 uzaklıkta, yani kendisidir.'),
        ('Dikey bir aynada hangi büyük harfin görüntüsü değişmez?', 'A', ['B', 'F', 'K'], 'A harfinin sağı ve solu birbirinin aynısıdır.'),
        ('Çevresi 18 cm olan üçgenin yansımasının çevresi kaç cm’dir?', '18', ['9', '36', '27'], 'Kenarlar değişmediği için çevre de değişmez.'),
        ('Bir karenin kaç simetri doğrusu vardır?', '4', ['2', '1', '8'], 'İkisi karşılıklı kenarların ortasından, ikisi köşegenlerden geçer.')])
    sekil('mat-yansima', yansima(), {1: yansima()})

    yeni('mat-insa', D, 'Orta dikme ve açıortay inşası',
        'Orta dikme doğru parçasını dik olarak ikiye böler. Açıortay açıyı iki eş parçaya ayırır.', [
        'Orta dikme|Bir doğru parçasının tam ortasından dik geçen doğrudur.\nÜzerindeki her nokta, doğru parçasının iki ucuna eşit uzaklıktadır.',
        'Orta dikme nasıl çizilir?|1. Pergeli yarıdan fazla aç.\n2. Bir uçtan yay çiz.\n3. Aynı açıklıkla öbür uçtan yay çiz.\n4. Yayların kesiştiği iki noktayı birleştir.',
        'Açıortay|Açıyı iki eşit açıya bölen ışındır.\nÜzerindeki her nokta, açının iki koluna eşit uzaklıktadır.',
        'Kâğıt katlama|Kâğıdı iki uç üst üste gelecek biçimde katlarsan kat izi orta dikmedir.\nAçının iki kolu üst üste gelirse kat izi açıortaydır.'],
        '70 derecelik bir açının açıortayı çizilirse kaç derecelik açılar oluşur?',
        'Açıortay eşit böler: 70 ÷ 2 = 35. İki tane 35 derecelik açı oluşur.',
        'Orta dikme çizerken pergel açıklığı parçanın yarısından küçük olursa yaylar kesişmez.', [
        ('Şekilde P noktası, AB doğru parçasının orta dikmesi üzerindedir. PA = 9 cm ise PB kaç cm’dir?', '9', ['4,5', '18', '3'], 'Orta dikmedeki her nokta iki uca eşit uzaklıktadır.'),
        ('Açıortay ile ikiye bölünen açının bir parçası 28° ise açının tamamı kaç derecedir?', '56', ['28', '14', '62'], 'İki eş parça var: 28 × 2 = 56.'),
        ('14 cm uzunluğundaki AB doğru parçasının orta dikmesi AB’yi M’de kesiyor. AM kaç cm’dir?', '7', ['14', '28', '3,5'], 'M orta noktadır: 14 ÷ 2 = 7.'),
        ('Orta dikme ile doğru parçası arasındaki açı kaç derecedir?', '90', ['45', '60', '180'], 'Dikme olduğu için açı 90 derecedir.'),
        ('10 cm’lik doğru parçasının orta dikmesini çizmek için pergel hangi açıklıkta olabilir?', '7 cm', ['3 cm', '4 cm', '2 cm'], 'Yayların kesişmesi için açıklık yarıdan (5 cm) büyük olmalıdır.'),
        ('İki köye eşit uzaklıkta bir çeşme yapılacak. Çeşme nerede olabilir?', 'Köyleri birleştiren parçanın orta dikmesi üzerinde', ['Köylerden birinin yanında', 'Köyleri birleştiren parçanın herhangi bir yerinde', 'Yalnızca bir köyün kuzeyinde'], 'İki noktaya eşit uzaklıktaki noktalar orta dikme üzerindedir.')])
    sekil('mat-insa', ortadikme(), {1: ortadikme()})

    # ---------------------------------------------------------- 2. DÖNEM
    yeni('mat-ucgen', D, 'Üçgende kenarortay, açıortay ve yükseklik',
        'Kenarortay kenarı, açıortay açıyı ikiye böler. Yükseklik ise köşeden kenara dik iner.', [
        'Kenarortay|Köşeyi karşı kenarın orta noktasına birleştirir.\nÜç kenarortay tek noktada kesişir: ağırlık merkezi. Üçgen kartonu bu noktadan dengede tutabilirsin.',
        'Açıortay|Köşedeki açıyı iki eşit açıya böler.',
        'Yükseklik|Köşeden karşı kenara (veya uzantısına) dik iner.\nGeniş açılı üçgende yükseklik üçgenin dışına çıkabilir.',
        'Özel üçgenler|İkizkenar üçgende tepe köşesinden inen kenarortay, aynı zamanda açıortay ve yüksekliktir.\nEşkenar üçgende bu, üç köşe için de geçerlidir.'],
        'ABC üçgeninde AD kenarortay ve BC = 12 cm. BD kaç cm’dir?',
        'Kenarortay BC’yi iki eşit parçaya böler: 12 ÷ 2 = 6 cm.',
        'Kenarortay açıyı ikiye bölmek zorunda değildir. Bu yalnızca ikizkenar ve eşkenar üçgende tepe köşesinde olur.', [
        ('Köşeyi karşı kenarın orta noktasına birleştiren doğru parçası hangisidir?', 'Kenarortay', ['Yükseklik', 'Açıortay', 'Köşegen'], 'Adı üstünde: kenarı ortalar.'),
        ('Şekilde D noktası BC’nin ortasıdır. AH ⊥ BC ise AH nedir?', 'Yükseklik', ['Kenarortay', 'Açıortay', 'Orta dikme'], 'Köşeden kenara dik indiği için yüksekliktir. AD ise kenarortaydır.'),
        ('Üçgenin üç kenarortayının kesiştiği noktaya ne denir?', 'Ağırlık merkezi', ['Tepe noktası', 'Dik merkez', 'Taban noktası'], 'Karton üçgen bu noktadan dengede durur.'),
        ('ABC üçgeninde A açısı 80°’dir ve AN açıortaydır. BAN açısı kaç derecedir?', '40', ['80', '100', '20'], '80 ÷ 2 = 40.'),
        ('AB = AC olan üçgende A’dan inen yükseklik BC’yi D’de kesiyor. BD = 5 cm ise BC kaç cm’dir?', '10', ['5', '15', '2,5'], 'İkizkenar üçgende tepeden inen yükseklik aynı zamanda kenarortaydır: 5 + 5 = 10.'),
        ('Hangi üçgende her köşeden çizilen yükseklik aynı zamanda kenarortay ve açıortaydır?', 'Eşkenar üçgen', ['Dik üçgen', 'Çeşitkenar üçgen', 'Geniş açılı üçgen'], 'Bütün kenar ve açılar eşit olduğu için.')])
    sekil('mat-ucgen', ucgen(), {2: ucgen()})

    yeni('mat-oran', D, 'Oran ve birim oran',
        'Oran, iki çokluğu bölerek karşılaştırmaktır. Birim oran “bir tanesine ne düşer?” sorusunun cevabıdır.', [
        'Oran nedir?|Sınıfta 12 kız, 18 erkek var. Kızların erkeklere oranı 12/18 = 2/3.\nYani her 2 kıza 3 erkek düşer.',
        'Sıra önemlidir|Kızın erkeğe oranı 2/3, erkeğin kıza oranı 3/2’dir.',
        'Birimli ve birimsiz|Aynı tür çoklukların oranı birimsizdir: 2 m / 6 m = 1/3.\nFarklı türlerin oranı birimlidir: 180 km / 3 saat = 60 km/saat.',
        'Birim oran|4 defter 60 TL ise 1 defter 60 ÷ 4 = 15 TL. Alışverişte hangisinin ucuz olduğunu böyle bulursun.'],
        '5 kg elma 150 TL, 3 kg elma 96 TL. Hangisi daha uygun?',
        'Birim fiyat: 150 ÷ 5 = 30 TL ve 96 ÷ 3 = 32 TL. 5 kg’lık paket daha uygun.',
        'Oran yazmadan önce birimleri eşitle: 50 cm / 2 m = 50/200 = 1/4.', [
        ('Bir sınıfta 10 kız, 15 erkek var. Kızların sınıf mevcuduna oranı kaçtır?', '2/5', ['2/3', '3/5', '3/2'], 'Mevcut 25. 10/25 = 2/5. 2/3 ise kızların erkeklere oranıdır.'),
        ('Bir araç 4 saatte 320 km yol alıyor. Birim oran hangisidir?', '80 km/saat', ['1280 km/saat', '40 km/saat', '324 km/saat'], '320 ÷ 4 = 80.'),
        ('40 cm’nin 1 metreye oranı kaçtır?', '2/5', ['40', '1/40', '4/1'], '1 m = 100 cm. 40/100 = 2/5.'),
        ('Hangi oran 3/4 oranına denktir?', '15/20', ['6/12', '9/16', '12/15'], 'Pay ve payda 5 ile çarpılmış.'),
        ('Dört pakette kalem satılıyor. Tane fiyatı en ucuz olan hangisidir?', '10 kalem 70 TL', ['5 kalem 40 TL', '4 kalem 36 TL', '2 kalem 15 TL'], 'Tane fiyatları 7; 8; 9 ve 7,5 TL.'),
        ('Boya için mavi ile beyaz 2/5 oranında karıştırılıyor. 10 L mavi için kaç litre beyaz gerekir?', '25', ['4', '13', '50'], 'Mavi 2’den 10’a 5 katına çıkmış. Beyaz da 5 × 5 = 25.')])

    yeni('mat-oranti', D, 'Doğru orantı',
        'İki çokluktan biri kaç katına çıkarsa diğeri de o kadar katına çıkıyorsa doğru orantılıdır.', [
        'Orantı nedir?|İki oranın eşitliğidir: 2/3 = 6/9.\nİçler ve dışlar çarpımı eşittir: 3 × 6 = 2 × 9.',
        'Doğru orantı|2 ekmek 30 TL ise 4 ekmek 60 TL. Ekmek 2 katına çıkınca para da 2 katına çıktı.\nBölümleri hep aynıdır: 30/2 = 60/4 = 15.',
        'Orantılı değilse|Yaşın 2 katına çıkınca boyun 2 katına çıkmaz.\nTaksi açılış ücreti alıyorsa yol ile ücret de orantılı değildir.',
        'Problem çözme|1. yol: Önce bir tanesini bul, sonra çarp.\n2. yol: Orantı kur, içler dışlar çarpımı yap.'],
        '3 kg pirinç 120 TL ise 5 kg pirinç kaç TL’dir?',
        '1 kg: 120 ÷ 3 = 40 TL. 5 kg: 5 × 40 = 200 TL.',
        'Orantı kurarken aynı birimleri alt alta yaz: kg altına kg, TL altına TL.', [
        ('6/8 = 9/x orantısında x kaçtır?', '12', ['11', '10', '14'], '6 × x = 72, x = 12.'),
        ('4 işçi günde 20 m duvar örüyor. Aynı hızla 7 işçi günde kaç metre örer?', '35', ['23', '28', '140'], '1 işçi 5 m örer. 7 × 5 = 35.'),
        ('Hangi tablo doğru orantıyı gösterir? (x: 1, 2, 3)', 'y: 4, 8, 12', ['y: 4, 5, 6', 'y: 12, 6, 4', 'y: 1, 4, 9'], 'y/x hep 4’tür.'),
        ('Haritada 1 cm, gerçekte 5 km’yi gösteriyor. Haritada 7 cm olan yol kaç km’dir?', '35', ['12', '7', '57'], '7 × 5 = 35.'),
        ('250 g un ile 10 kurabiye yapılıyor. 24 kurabiye için kaç gram un gerekir?', '600', ['500', '264', '625'], '1 kurabiye 25 g. 24 × 25 = 600.'),
        ('Hangi iki çokluk doğru orantılıdır?', 'Aynı kalemden alınan sayı ile ödenen para', ['Kişinin yaşı ile boyu', 'Yolda hız ile varış süresi', 'Açılış ücreti olan takside yol ile ücret'], 'Kalem sayısı kaç katına çıkarsa para da o kadar artar. Hız artınca süre azalır.')])

    yeni('mat-yuzde', D, 'Yüzde problemleri',
        'Yüzde, 100 parçadan kaçını aldığını söyler. %25, 25/100 demektir.', [
        'Yüzdeyi bulma|80’in %25’i: 80 × 25/100 = 20.\nKısa yol: %50 yarısı, %25 çeyreği, %10 ise 10’a bölümüdür.',
        'Artırma ve indirim|200 TL’ye %10 zam: 200 + 20 = 220 TL.\n200 TL’ye %10 indirim: 200 − 20 = 180 TL.',
        'Yüzde kaçı?|20 sorudan 17 doğru: 17/20 = 85/100, yani %85.',
        'Tamamını bulma|Bir sayının %20’si 30 ise %100’ü 5 katıdır: 150.'],
        '400 TL’lik ayakkabıda %15 indirim var. Kaç TL ödenir?',
        '%10’u 40, %5’i 20 TL. İndirim 60 TL. 400 − 60 = 340 TL.',
        'Önce %20 zam, sonra %20 indirim yapılırsa eski fiyata dönülmez. 100 → 120 → 96.', [
        ('150’nin %30’u kaçtır?', '45', ['30', '50', '120'], '%10’u 15, üç katı 45.'),
        ('600 TL’lik montta %20 indirim yapılıyor. Montun yeni fiyatı kaç TL’dir?', '480', ['120', '580', '500'], 'İndirim 120 TL. 600 − 120 = 480.'),
        ('25 soruluk testte 20 doğru yapan öğrencinin başarısı yüzde kaçtır?', '%80', ['%20', '%75', '%85'], '20/25 = 80/100.'),
        ('Bir sayının %40’ı 60 ise sayı kaçtır?', '150', ['24', '100', '240'], '%10’u 15, %100’ü 150.'),
        ('100 TL’lik ürüne önce %10 zam, sonra %10 indirim yapılıyor. Son fiyat kaç TL’dir?', '99', ['100', '101', '110'], '100 → 110. 110’un %10’u 11. 110 − 11 = 99.'),
        ('40 kişilik sınıfın %60’ı kızdır. Sınıfta kaç erkek vardır?', '16', ['24', '60', '20'], '%60’ı 24 kız. 40 − 24 = 16.')])

    yeni('mat-olasilik', D, 'Bir olayın olasılığı',
        'Olasılık = istediğim sonuçların sayısı ÷ olabilecek bütün sonuçların sayısı.', [
        'Örnek uzay|Olabilecek bütün sonuçlardır. Zarda: 1, 2, 3, 4, 5, 6. Parada: yazı, tura.',
        'Olasılığı bulma|Zarda çift gelmesi: 2, 4, 6. Üç sonuç var.\nOlasılık 3/6 = 1/2.',
        'En az 0, en çok 1|Olamayacak olayın olasılığı 0’dır. Zarda 7 gelmesi.\nKesin olayın olasılığı 1’dir. Zarda 7’den küçük gelmesi.',
        'Tümleyen|Bir olayın olmaması, onun tümleyenidir. İkisinin toplamı 1’dir.\nYağmur olasılığı 0,3 ise yağmama olasılığı 0,7’dir.'],
        'Torbada 3 kırmızı, 5 mavi top var. Rastgele çekilen topun kırmızı olma olasılığı kaçtır?',
        'Bütün sonuçlar 3 + 5 = 8, istenen 3. Olasılık 3/8.',
        'Kırmızının olasılığı 3/5 değildir. Paydaya bütün topları yaz.', [
        ('Bir zar atılıyor. 4’ten büyük gelme olasılığı kaçtır?', '1/3', ['1/2', '2/3', '1/6'], '5 ve 6 olur. 2/6 = 1/3.'),
        ('Bir olayın olasılığı 2/7 ise tümleyeninin olasılığı kaçtır?', '5/7', ['2/7', '7/2', '1/7'], '1 − 2/7 = 5/7.'),
        ('Torbada 4 sarı, 6 yeşil top var. Yeşil çekme olasılığı kaçtır?', '3/5', ['2/3', '2/5', '6/4'], '6/10 = 3/5.'),
        ('Hangisi bir olayın olasılığı olamaz?', '1,2', ['0', '0,45', '1'], 'Olasılık 0 ile 1 arasındadır.'),
        ('“KİTAP” kelimesinin harfleri kartlara yazılıyor. Çekilen kartta ünlü harf olma olasılığı kaçtır?', '2/5', ['3/5', '1/5', '2/3'], 'Ünlüler İ ve A: 2 harf. Toplam 5 harf.'),
        ('İki madenî para atılıyor. İkisinin de tura gelme olasılığı kaçtır?', '1/4', ['1/2', '1/3', '2/3'], 'Sonuçlar YY, YT, TY, TT. Yalnız TT istenir.')])

    yeni('mat-olay', D, 'Eşit olasılıklı, ayrık ve ayrık olmayan olaylar',
        'Aynı anda olamayan olaylar ayrıktır. Sonuç sayıları eşitse olaylar eşit olasılıklıdır.', [
        'Eşit olasılıklı olaylar|Sonuç sayıları aynıdır.\nZarda tek gelmesi (1, 3, 5) ile çift gelmesi (2, 4, 6) eşit olasılıklıdır.',
        'Ayrık olaylar|Ortak sonuçları yoktur, aynı anda olamazlar.\nZarda hem 2 hem 5 gelemez.',
        'Ayrık olmayan olaylar|En az bir ortak sonuçları vardır.\n“Çift gelmesi” ile “3’ten büyük gelmesi” olaylarında 4 ve 6 ortaktır.',
        'Nasıl anlarım?|İki olayın sonuçlarını alt alta yaz. Ortak olan varsa ayrık değildir.'],
        'Zarda “tek sayı” ve “asal sayı” olayları ayrık mıdır?',
        'Tek: 1, 3, 5. Asal: 2, 3, 5. Ortak olan 3 ve 5 var. Ayrık değildir.',
        'Bir olay ile tümleyeni her zaman ayrıktır. Ama her ayrık olay çifti birbirinin tümleyeni değildir.', [
        ('Zar atıldığında hangi iki olay ayrıktır?', 'Çift gelmesi – 5 gelmesi', ['Çift gelmesi – 2 gelmesi', 'Tek gelmesi – 3 gelmesi', '4’ten küçük gelmesi – tek gelmesi'], '5 çift değildir, ortak sonuç yoktur.'),
        ('Zarda hangi iki olay eşit olasılıklıdır?', '3’ten küçük – 4’ten büyük', ['Çift – 6 gelmesi', 'Tek – 5’ten küçük', '1 gelmesi – asal gelmesi'], '3’ten küçük: 1, 2. 4’ten büyük: 5, 6. İkisi de 2 sonuçludur.'),
        ('Bir olay ile tümleyeni için hangisi her zaman doğrudur?', 'Ayrık olaylardır.', ['Eşit olasılıklıdır.', 'Olasılıkları toplamı 0’dır.', 'Ortak sonuçları vardır.'], 'Olay ya olur ya olmaz, ikisi birden olamaz.'),
        ('1’den 10’a kadar numaralı kartlardan biri çekiliyor. “Çift sayı” ile “5’in katı” olaylarının ortak sonucu hangisidir?', '10', ['5', '2', '8'], '5’in katları 5 ve 10. Çift olan 10’dur.'),
        ('Torbada 3 kırmızı, 3 mavi, 2 sarı top var. Hangi iki rengin çekilmesi eşit olasılıklıdır?', 'Kırmızı – mavi', ['Kırmızı – sarı', 'Mavi – sarı', 'Hiçbiri'], 'İkisinden de 3’er top var.'),
        ('Sınıftan bir öğrenci seçiliyor. Hangi iki olay ayrık olmayabilir?', 'Gözlüklü olması – kız olması', ['Ocakta doğması – mayısta doğması', '7-A’da olması – 7-B’de olması', '12 yaşında olması – 13 yaşında olması'], 'Gözlüklü bir kız öğrenci seçilebilir. Diğerleri aynı anda olamaz.')])

    yeni('mat-cebir', D, 'Cebirsel ifadelerle işlemler',
        'Harf, bilmediğimiz bir sayının yerini tutar. Yalnızca aynı harfli terimler toplanır.', [
        'Harf ne işe yarar?|Bir kalem x TL ise 3 kalem 3x TL. 3x, “3 çarpı x” demektir.',
        'Terim ve katsayı|5x + 2 ifadesinde terimler 5x ve 2’dir. 5 katsayı, 2 sabit terimdir.',
        'Toplama ve çıkarma|Benzer terimlerin katsayıları toplanır: 3x + 2x = 5x.\n3 elma + 2 elma = 5 elma gibi düşün. 3x + 2 toplanmaz.',
        'Çarpma|Ayracın önündeki sayı içerideki her terimle çarpılır: 2(x + 3) = 2x + 6.'],
        '4x + 5 − x + 2 ifadesini sadeleştir.',
        'x’li terimler: 4x − x = 3x. Sayılar: 5 + 2 = 7. Sonuç 3x + 7.',
        'Ayraç önünde eksi varsa içerideki bütün işaretler değişir: −(x − 4) = −x + 4.', [
        ('5a + 3 − 2a + 4 ifadesinin en sade hâli hangisidir?', '3a + 7', ['7a + 7', '10a', '3a + 1'], '5a − 2a = 3a ve 3 + 4 = 7.'),
        ('3(x − 2) ifadesinin eşiti hangisidir?', '3x − 6', ['3x − 2', 'x − 6', '3x + 6'], '3 hem x ile hem −2 ile çarpılır.'),
        ('x = 4 için 2x + 5 kaçtır?', '13', ['11', '29', '18'], '2 × 4 + 5 = 13.'),
        ('Bir kenarı (x + 2) cm olan karenin çevresi hangisidir?', '4x + 8', ['4x + 2', 'x + 8', '4x + 4'], '4 × (x + 2) = 4x + 8.'),
        ('(6x + 4) − (2x + 1) işleminin sonucu hangisidir?', '4x + 3', ['4x + 5', '8x + 5', '4x − 3'], '6x − 2x = 4x ve 4 − 1 = 3.'),
        ('Tanesi x TL olan 5 defter ve 20 TL’lik bir kalem alan kişi kaç TL öder?', '5x + 20', ['25x', 'x + 25', '20x + 5'], 'Defterler 5x TL, kalem 20 TL.')])

    yeni('mat-denklem', D, 'Birinci dereceden denklemler',
        'Denklem bir terazidir. Bir tarafa ne yaparsan öbür tarafa da aynısını yap.', [
        'Denklem nedir?|İçinde bilinmeyen olan eşitliktir: x + 5 = 12.\nAmaç x’i yalnız bırakmaktır.',
        'Terazi kuralı|İki taraftan 5 çıkar: x = 7.\n3x = 18 ise iki tarafı 3’e böl: x = 6.',
        'Adım adım|1. Sayıları bir tarafa topla.\n2. x’in katsayısına böl.\n3. Bulduğunu yerine koyup kontrol et.',
        'Problemi denkleme çevirme|Bilinmeyene x de. “2 katının 3 fazlası 15” → 2x + 3 = 15.'],
        '2x + 3 = 15 denklemini çöz.',
        'İki taraftan 3 çıkar: 2x = 12. 2’ye böl: x = 6. Kontrol: 2 × 6 + 3 = 15.',
        'Karşıya geçen terimin işareti değişir. +3 karşıya −3 olarak geçer.', [
        ('x − 9 = 14 ise x kaçtır?', '23', ['5', '−5', '126'], 'İki tarafa 9 ekle: 14 + 9 = 23.'),
        ('4x + 1 = 29 ise x kaçtır?', '7', ['8', '6', '28'], '4x = 28, x = 7.'),
        ('5x − 4 = 2x + 11 ise x kaçtır?', '5', ['3', '15', '7'], '3x = 15, x = 5.'),
        ('Hangi sayının 3 katının 4 eksiği 20’dir?', '8', ['6', '12', '24'], '3x − 4 = 20, 3x = 24, x = 8.'),
        ('Ali’nin yaşı kardeşinin yaşının 2 katıdır. Yaşları toplamı 21 ise Ali kaç yaşındadır?', '14', ['7', '10', '18'], 'Kardeş x, Ali 2x. 3x = 21, x = 7. Ali 14.'),
        ('Uzun kenarı kısa kenarından 3 cm fazla olan dikdörtgenin çevresi 26 cm’dir. Kısa kenar kaç cm’dir?', '5', ['8', '10', '13'], '2(x + x + 3) = 26, 2x + 3 = 13, x = 5.')])

    yeni('mat-esitsizlik', D, 'Eşitsizlikler',
        'Eşitsizlik “en az, en çok, büyük, küçük” gibi durumları anlatır. Cevap tek sayı değil, bir sürü sayı olabilir.', [
        'İşaretler|< küçük, > büyük.\n≤ küçük veya eşit (en çok), ≥ büyük veya eşit (en az).',
        'Cümleden eşitsizliğe|“Lunaparka binmek için boy en az 120 cm” → b ≥ 120.\n“Asansör en çok 400 kg” → a ≤ 400.',
        'Çözme|Denklem gibi çözülür: x + 3 < 10 → x < 7.',
        'Dikkat edilecek kural|İki taraf negatif sayıyla çarpılır veya bölünürse işaret yön değiştirir: −2x < 6 → x > −3.'],
        '20 TL’si olan Ece, tanesi 6 TL olan şekerden en çok kaç tane alabilir?',
        '6x ≤ 20 → x ≤ 3,33… Tam sayı olmalı. En çok 3 tane.',
        'x < 5’te 5 yoktur, x ≤ 5’te 5 vardır.', [
        ('“Bir sayının 2 fazlası 9’dan küçüktür.” ifadesi hangisidir?', 'x + 2 < 9', ['x + 2 > 9', '2x < 9', 'x − 2 < 9'], '2 fazlası x + 2, küçüktür < ile gösterilir.'),
        ('3x < 15 eşitsizliğinin çözümü hangisidir?', 'x < 5', ['x > 5', 'x < 12', 'x < 45'], 'İki taraf 3’e bölünür.'),
        ('x ≥ 4 eşitsizliğini sağlayan en küçük tam sayı kaçtır?', '4', ['5', '3', '0'], '≥ işaretinde eşitlik de vardır.'),
        ('−3x < 12 eşitsizliğinin çözümü hangisidir?', 'x > −4', ['x < −4', 'x > 4', 'x < 4'], '−3’e bölünce işaret yön değiştirir.'),
        ('Bir asansör en çok 320 kg taşır. Her biri 80 kg olan kaç kişi en fazla binebilir?', '4', ['3', '5', '8'], '80x ≤ 320, x ≤ 4.'),
        ('2x + 1 ≤ 9 eşitsizliğini sağlayan kaç tane pozitif tam sayı vardır?', '4', ['5', '3', '9'], 'x ≤ 4. Pozitif tam sayılar 1, 2, 3, 4.')])

    yeni('mat-ispat', D, 'Sayılarla ispat',
        'Birkaç örnek denemek kanıt değildir. Harf kullanarak bütün sayılar için gösterirsen ispat olur.', [
        'Varsayım|Örneklere bakıp yaptığın tahmindir. “İki çift sayının toplamı çifttir.”',
        'Örnekle yanlışlama|Bir varsayımı çürütmek için tek ters örnek yeter.\n“Bütün asal sayılar tektir.” Yanlış, çünkü 2 asal ve çift.',
        'Sayıları harfle yazma|n bir tam sayı olsun. Çift sayı: 2n. Tek sayı: 2n + 1. Ardışık sayılar: n, n + 1.',
        'İspat|2n + 2m = 2(n + m). Sonuç 2’nin katı, yani her zaman çift.'],
        'Ardışık iki tam sayının toplamının tek olduğunu ispatla.',
        'Sayılar n ve n + 1. Toplam 2n + 1. Bu, tek sayının genel yazılışıdır. Demek ki toplam her zaman tektir.',
        'On örnek doğru çıksa bile on birinci yanlış olabilir. İspat bütün sayıları kapsar.', [
        ('n tam sayı ise hangisi her zaman tek sayıdır?', '2n + 1', ['2n', 'n + 1', '3n'], '2n çifttir, 1 fazlası tektir.'),
        ('“3’ün katı olan her sayı tektir.” ifadesini hangi örnek çürütür?', '6', ['3', '9', '15'], '6, 3’ün katıdır ama çifttir.'),
        ('İki tek sayının toplamı: (2n + 1) + (2m + 1) = 2(n + m + 1). Buna göre toplam için ne söylenir?', 'Her zaman çifttir.', ['Her zaman tektir.', 'Bazen çifttir.', '3’ün katıdır.'], '2’nin katı olduğu için çifttir.'),
        ('Ardışık üç tam sayı n, n + 1, n + 2’dir. Toplamları hangisidir?', '3n + 3', ['3n', '3n + 2', 'n + 3'], 'n + n + 1 + n + 2 = 3n + 3 = 3(n + 1). Yani her zaman 3’ün katıdır.'),
        ('Bir ifadenin yanlış olduğunu göstermek için en az kaç ters örnek gerekir?', '1', ['2', '10', '100'], 'Bir tane ters örnek yeter.'),
        ('“Bir sayının karesi her zaman kendisinden büyüktür.” ifadesini çürüten sayı hangisidir?', '1', ['2', '5', '−3'], '1’in karesi 1’dir, büyük değildir.')])

    yeni('mat-algoritma', D, 'Algoritma ve akış şeması',
        'Algoritma, bir işi bitirmek için sırayla yapılacak adımlardır. Tarif gibi düşün.', [
        'Algoritma nedir?|Sıralı ve açık adımlardır. Sırası bozulursa sonuç da değişir.',
        'Nasıl yazılır?|Cümlelerle, kısa komutlarla (sözde kod) veya şekillerle (akış şeması) yazılır.',
        'Akış şeması şekilleri|Oval: başla ve bitir.\nParalelkenar: bilgi al veya yaz.\nDikdörtgen: işlem yap.\nEşkenar dörtgen: karar ver (evet / hayır).',
        'Denklem kurma|“Sayıyı al, 2 ile çarp, 3 ekle, yaz.” Bu algoritma 2x + 3 ifadesidir.'],
        'Algoritma: Sayıyı al. 5 ekle. Sonucu 2 ile çarp. Yaz. Girilen sayı 4 ise ne yazılır?',
        '4 + 5 = 9. 9 × 2 = 18. Ekrana 18 yazılır. İfadesi 2(x + 5)’tir.',
        'Adımların sırasını değiştirme. Önce çarpıp sonra ekleseydik 4 × 2 + 5 = 13 çıkardı.', [
        ('Akış şemasında karar verme hangi şekille gösterilir?', 'Eşkenar dörtgen', ['Oval', 'Dikdörtgen', 'Paralelkenar'], 'Karar kutusundan “evet” ve “hayır” okları çıkar.'),
        ('“Sayıyı al, 3 ile çarp, 4 çıkar, yaz.” Sayı 6 ise sonuç kaçtır?', '14', ['6', '18', '22'], '6 × 3 = 18, 18 − 4 = 14.'),
        ('“Sayıyı al, 2 ekle, 5 ile çarp, yaz.” algoritmasının ifadesi hangisidir?', '5(x + 2)', ['5x + 2', '2x + 5', 'x + 10'], 'Önce toplama yapıldığı için ayraç gerekir.'),
        ('“Sayıyı al, 4 ile çarp, 1 ekle, yaz.” Ekranda 21 yazıyorsa girilen sayı kaçtır?', '5', ['85', '4', '6'], 'Tersten git: 21 − 1 = 20, 20 ÷ 4 = 5.'),
        ('“Sayı 50’den küçükse ‘tekrar et’, değilse ‘geçti’ yaz.” 50 girilirse ne yazılır?', 'geçti', ['tekrar et', '50', 'Hiçbir şey'], '50, 50’den küçük değildir.'),
        ('Çift sayıyı bulan algoritmada karar kutusuna hangisi yazılmalıdır?', 'Sayının 2’ye bölümünden kalan 0 mı?', ['Sayı 2’den büyük mü?', 'Sayının 2 katı kaç?', 'Sayı pozitif mi?'], 'Çift sayılar 2’ye kalansız bölünür.')])

    yeni('mat-daire', D, 'Dairenin alanı',
        'Dairenin alanı π × r × r’dir. r, merkezden kenara olan uzaklıktır.', [
        'Hatırla|Yarıçap r: merkezden çembere uzaklık. Çap: 2r.\nÇemberin uzunluğu (çevre): 2 × π × r.',
        'Alan nereden gelir?|Daireyi pizza gibi çok ince dilimlere ayırıp yan yana dizersen dikdörtgene benzer.\nUzunluğu çevrenin yarısı (π × r), genişliği r olur. Alan = π × r × r.',
        'π kaç alınır?|Soruda ne yazıyorsa o: 3 veya 3,14.',
        'Çap verilirse|Önce ikiye bölüp yarıçapı bul.'],
        'Yarıçapı 5 cm olan dairenin alanı kaç cm²’dir? (π = 3)',
        '3 × 5 × 5 = 75 cm².',
        'Çevre ile alanı karıştırma. Çevre cm, alan cm² ile ölçülür.', [
        ('Yarıçapı 4 cm olan dairenin alanı kaç cm²’dir? (π = 3)', '48', ['24', '12', '144'], '3 × 4 × 4 = 48. 24 ise çevresidir.'),
        ('Çapı 20 cm olan dairenin alanı kaç cm²’dir? (π = 3,14)', '314', ['1256', '62,8', '628'], 'r = 10. 3,14 × 100 = 314.'),
        ('Alanı 108 cm² olan dairenin yarıçapı kaç cm’dir? (π = 3)', '6', ['36', '18', '9'], 'r × r = 108 ÷ 3 = 36, r = 6.'),
        ('Yarıçap 2 katına çıkarsa dairenin alanı kaç katına çıkar?', '4', ['2', '3', '8'], 'r iki kez çarpıldığı için 2 × 2 = 4.'),
        ('Kenarı 10 cm olan karenin içine çizilen en büyük dairenin dışında kalan alan kaç cm²’dir? (π = 3)', '25', ['75', '100', '40'], 'Kare 100, daire r = 5 ile 75. Fark 25.'),
        ('Yarıçapları 5 m ve 3 m olan iç içe iki dairenin arasındaki yolun alanı kaç m²’dir? (π = 3)', '48', ['75', '12', '102'], '75 − 27 = 48.')])
    sekil('mat-daire', daire('r'), {1: daire('4 cm')})

    yeni('mat-dilim', D, 'Yay uzunluğu ve daire diliminin alanı',
        'Daire dilimi, dairenin bir parçasıdır. Merkez açı 360’ın kaçta kaçıysa alan da o kadardır.', [
        'Pizza dilimi gibi|90 derecelik dilim, dairenin 90/360 = 1/4’üdür.\n60 derecelik dilim 1/6’sıdır.',
        'Yay uzunluğu|Dilimin eğri kenarıdır.\nYay = çevre × açı/360.',
        'Dilimin alanı|Alan = dairenin alanı × açı/360.',
        'Kolay yol|Önce açının 360’a oranını sadeleştir, sonra çarp.'],
        'Yarıçapı 6 cm, merkez açısı 60° olan dilimin alanı kaç cm²’dir? (π = 3)',
        'Dairenin alanı 3 × 36 = 108. 60/360 = 1/6. 108 ÷ 6 = 18 cm².',
        'Dilimin çevresi sorulursa yaya iki yarıçapı da eklemeyi unutma.', [
        ('120 derecelik daire dilimi dairenin kaçta kaçıdır?', '1/3', ['1/4', '1/2', '2/3'], '120/360 = 1/3.'),
        ('Şekildeki dilimin alanı kaç cm²’dir? (π = 3)', '12', ['48', '6', '24'], 'Daire 3 × 16 = 48. 90/360 = 1/4. 48 ÷ 4 = 12.'),
        ('Yarıçapı 12 cm, merkez açısı 30° olan yayın uzunluğu kaç cm’dir? (π = 3)', '6', ['72', '36', '12'], 'Çevre 72. 30/360 = 1/12. 72 ÷ 12 = 6.'),
        ('8 eş dilime ayrılan pizzanın bir diliminin merkez açısı kaç derecedir?', '45', ['60', '8', '90'], '360 ÷ 8 = 45.'),
        ('Alanı 100 cm² olan dairenin 72 derecelik diliminin alanı kaç cm²’dir?', '20', ['72', '25', '50'], '72/360 = 1/5. 100 ÷ 5 = 20.'),
        ('Yarıçapı 4 cm, merkez açısı 90° olan dilimin çevresi kaç cm’dir? (π = 3)', '14', ['6', '24', '10'], 'Yay 24 ÷ 4 = 6. İki yarıçap 8. Toplam 14.')])
    sekil('mat-dilim', daire('r', 60), {2: daire('4 cm', 90)})

    yeni('mat-yamuk', D, 'Eşkenar dörtgen ve yamuğun alanı',
        'Eşkenar dörtgende köşegenleri çarpıp 2’ye böl. Yamukta tabanları topla, yükseklikle çarp, 2’ye böl.', [
        'Eşkenar dörtgen|Dört kenarı eşittir. Köşegenleri birbirini dik ortalar.\nAlan = köşegen × köşegen ÷ 2.\nTaban × yükseklik de olur.',
        'Yamuk|Yalnız iki kenarı paraleldir. Bunlara alt taban ve üst taban denir.\nAlan = (alt taban + üst taban) × yükseklik ÷ 2.',
        'Neden 2’ye bölünür?|İki eş yamuğu ters çevirip birleştirirsen paralelkenar olur. Bir tanesi bunun yarısıdır.',
        'Günlük hayatta|Masa tablası, çatı yüzü ve tarla gibi yerlerde yamuk görürsün.'],
        'Tabanları 10 cm ve 6 cm, yüksekliği 5 cm olan yamuğun alanı kaç cm²’dir?',
        '(10 + 6) × 5 ÷ 2 = 16 × 5 ÷ 2 = 40 cm².',
        'Yükseklik, tabanlara dik olan uzunluktur. Eğik kenarı yükseklik sanma.', [
        ('Şekildeki yamuğun alanı kaç cm²’dir?', '44', ['88', '28', '22'], '(8 + 14) × 4 ÷ 2 = 44.'),
        ('Şekildeki eşkenar dörtgenin köşegenleri 12 cm ve 7 cm’dir. Alanı kaç cm²’dir?', '42', ['84', '19', '38'], '12 × 7 ÷ 2 = 42.'),
        ('Bir kenarı 9 cm, yüksekliği 6 cm olan eşkenar dörtgenin alanı kaç cm²’dir?', '54', ['27', '36', '30'], 'Taban × yükseklik: 9 × 6 = 54.'),
        ('Alanı 60 cm², tabanları 7 cm ve 13 cm olan yamuğun yüksekliği kaç cm’dir?', '6', ['3', '12', '10'], '20 × h ÷ 2 = 60, 10h = 60, h = 6.'),
        ('Yamuk biçimli bir bahçenin tabanları 20 m ve 30 m, yüksekliği 16 m’dir. m² başına 5 TL’lik tohum ekilirse kaç TL gerekir?', '2000', ['400', '4000', '800'], 'Alan 50 × 16 ÷ 2 = 400 m². 400 × 5 = 2000.'),
        ('Alanı 48 cm² olan eşkenar dörtgenin bir köşegeni 8 cm ise diğeri kaç cm’dir?', '12', ['6', '24', '40'], '8 × e ÷ 2 = 48, 4e = 48, e = 12.')])
    sekil('mat-yamuk', yamuk('üst taban', 'alt taban', 'yükseklik'), {1: yamuk('8 cm', '14 cm', '4 cm'), 2: eskenar('12 cm', '7 cm')})
