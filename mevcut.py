# Aralık 2026 konuları ve küp, kutu, açınım şekilleri. Sıra ve "şu anki konu" sira.py dosyasındadır.


# ------------------------------------------------------------ ŞEKİLLER (SVG)
def _svg(w, h, ic, ad):
    return (f'<svg viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" role="img" aria-label="{ad}" '
            f'font-family="Segoe UI,sans-serif" font-size="15" fill="#17302b" stroke-linejoin="round">{ic}</svg>')


def _cok(p, renk):
    return '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in p) + f'" fill="{renk}" stroke="#17302b" stroke-width="1.5"/>'


def _yazi(x, y, t):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle">{t}</text>'


def kupler(h):
    """h[sıra][sütun] = küp sayısı. h[0] en öndeki sıradır."""
    s, k, tepe, D, C = 40, 18, max(map(max, h)), len(h), len(h[0])
    W, H = C * s + D * k + 20, tepe * s + D * k + 40
    ic = ''
    for d in reversed(range(D)):
        for z in range(tepe):
            for c in range(C):
                if h[d][c] <= z:
                    continue
                x, y = 10 + c * s + d * k, H - 30 - z * s - d * k
                ic += _cok([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], '#dcefe9')
                ic += _cok([(x, y - s), (x + s, y - s), (x + s + k, y - s - k), (x + k, y - s - k)], '#f7fbfa')
                ic += _cok([(x + s, y), (x + s + k, y - k), (x + s + k, y - s - k), (x + s, y - s)], '#8fc4b5')
    return _svg(W, H, ic + _yazi(10 + C * s / 2, H - 8, 'ön'), 'Eş küplerden oluşan yapı')


def kutu(a, b, c, birim='cm'):
    """a: en (önde), b: derinlik, c: yükseklik"""
    o = min(26, 170 / max(a, c)); s, k = o, o * .5
    x, y = 62, 14 + b * k + c * s
    W, H = x + a * s + b * k + 62, y + 30
    ic = _cok([(x, y), (x + a * s, y), (x + a * s, y - c * s), (x, y - c * s)], '#dcefe9')
    ic += _cok([(x, y - c * s), (x + a * s, y - c * s), (x + a * s + b * k, y - c * s - b * k), (x + b * k, y - c * s - b * k)], '#f7fbfa')
    ic += _cok([(x + a * s, y), (x + a * s + b * k, y - b * k), (x + a * s + b * k, y - b * k - c * s), (x + a * s, y - c * s)], '#8fc4b5')
    ic += _yazi(x + a * s / 2, y + 20, f'{a} {birim}') + _yazi(x - 32, y - c * s / 2 + 5, f'{c} {birim}') + _yazi(x + a * s + b * k / 2 + 32, y - b * k / 2 + 10, f'{b} {birim}')
    return _svg(W, H, ic, f'{a}, {b}, {c} {birim} ayrıtlı prizma')


def acinim(a, b, c, sayi=False):
    """Dikey şerit: arka(c), taban(b), ön(c), tavan(b). Tabanın iki yanında yan yüzler (c x b)."""
    s = 20
    x0, y = 56 + c * s, 24
    ic, no, bas = '', 1, {}
    for yuk in (c, b, c, b):
        ic += _cok([(x0, y), (x0 + a * s, y), (x0 + a * s, y + yuk * s), (x0, y + yuk * s)], '#dcefe9' if no % 2 else '#f7fbfa')
        bas[no] = (y, yuk)
        if sayi:
            ic += _yazi(x0 + a * s / 2, y + yuk * s / 2 + 5, str(no))
        y += yuk * s
        no += 1
    ty = bas[2][0]
    for i, x in ((5, x0 - c * s), (6, x0 + a * s)):
        ic += _cok([(x, ty), (x + c * s, ty), (x + c * s, ty + b * s), (x, ty + b * s)], '#8fc4b5')
        if sayi:
            ic += _yazi(x + c * s / 2, ty + b * s / 2 + 5, str(i))
    if not sayi:
        ic += _yazi(x0 + a * s / 2, 17, f'{a} cm') + _yazi(x0 + a * s + 30, 24 + c * s / 2 + 5, f'{c} cm') + _yazi(x0 - c * s - 28, ty + b * s / 2 + 5, f'{b} cm')
        ic += _yazi(x0 - c * s / 2, ty + b * s + 18, f'{c} cm')
    return _svg(x0 + (a + c) * s + 40, y + 12, ic, 'Dikdörtgenler prizmasının açınımı')


def ekle(konu, ek, sekil, MAT, TUR, FEN, ING):
    # ======================================================== TÜRKÇE
    konu('tur-yorum', TUR, 'Cümle yorumlama', [
        'Cümle yorumlama, bir cümlenin asıl ne demek istediğini bulmaktır. Üç soru sor: Kimden veya neden söz ediyor? Ne söylüyor? Bunu hangi koşulla söylüyor?',
        'Kesinlik bildiren sözlere dikkat et: “yalnızca, en, her, hiç, bile, artık, da”. Bu küçük sözler anlamı değiştirir. “Ali de geldi.” cümlesinden başkalarının da geldiğini anlarız.',
        'Yakın anlamlı cümle ararken kelimeler aynı olmak zorunda değildir. Mesaj aynı olmalıdır.'],
        '“Bu sokakta artık çocuk sesi duyulmuyor.” cümlesinden kesin olarak ne çıkarılır?',
        '“Artık” sözü değişimi gösterir: Eskiden bu sokakta çocuk sesi duyuluyordu. Çocukların neden gittiği ise cümlede yok, onu kesin söyleyemeyiz.',
        '“Kesin olarak çıkarılabilir” diyorsa tahmin değil, cümlenin kendisinden gelen bilgi istenir.', [
        ('“Yarışmaya bu yıl Elif de katıldı.” cümlesinden kesin olarak hangisi çıkarılır?', 'Yarışmaya Elif’ten başka katılanlar da vardır.', ['Elif yarışmayı kazanmıştır.', 'Elif geçen yıl da katılmıştır.', 'Yarışma ilk kez yapılmıştır.'], '“Elif de” sözündeki “de”, başkalarının da katıldığını bildirir.'),
        ('“Toprağı işlemeyen, kışın ambarına bakıp üzülür.” cümlesinde anlatılmak istenen nedir?', 'Zamanında çalışmayan, sonra sıkıntı çeker.', ['Çiftçilik zor bir meslektir.', 'Kışın toprak işlenmez.', 'Herkesin bir ambarı olmalıdır.'], 'Toprak ve ambar örneğiyle emek ile sonuç arasındaki bağ anlatılıyor.'),
        ('“İyi bir kitap, son sayfası kapandığında bitmez.” cümlesine anlamca en yakın olan hangisidir?', 'İyi kitapların etkisi okuduktan sonra da sürer.', ['İyi kitaplar çok uzun olur.', 'İyi kitapların sonu yazılmaz.', 'İyi kitaplar birkaç kez basılır.'], '“Bitmez” sözü burada etkisinin sürmesi anlamındadır.'),
        ('“Takımın en genç oyuncusu bile antrenmana herkesten erken geliyor.” cümlesinden hangisi kesin olarak çıkarılamaz?', 'Takım bu yıl şampiyon olacaktır.', ['Takımda ondan büyük oyuncular vardır.', 'Oyuncu antrenmanlara erken gelir.', 'Bu durum konuşan kişinin dikkatini çekmiştir.'], 'Şampiyonlukla ilgili hiçbir bilgi yok.'),
        ('“Sınavı ancak düzenli çalışanlar kazanabilir.” cümlesine göre hangisi doğrudur?', 'Düzenli çalışmayan sınavı kazanamaz.', ['Çalışan herkes mutlaka kazanır.', 'Sınav çok kolaydır.', 'Düzenli çalışmak gerekli değildir.'], '“Ancak” burada “yalnızca” demektir. Düzenli çalışmak gerekli koşuldur ama kazanmayı garanti etmez.')])

    konu('tur-anlatim', TUR, 'Anlatımına göre cümleler', [
        'Öznel cümle kişiden kişiye değişir, beğeni ve yorum içerir: “Kars çok güzel bir şehirdir.” Nesnel cümle kanıtlanabilir: “Kars, Doğu Anadolu Bölgesi’ndedir.”',
        'Doğrudan anlatımda söz hiç değiştirilmez: Annem, “Erken gel.” dedi. Dolaylı anlatımda söz kendi cümlemizle aktarılır: Annem erken gelmemi söyledi.',
        'Tanım cümlesi “Nedir?” sorusuna cevap verir. Üslup cümlesi bir eserin nasıl anlatıldığını (dilini), içerik cümlesi ne anlattığını (konusunu) söyler.'],
        'Öğretmenim, “Kitaplarınızı getirin.” dedi. Bu cümleyi dolaylı anlatıma çevir.',
        'Öğretmenim kitaplarımızı getirmemizi söyledi. Tırnak kalktı, söz bizim cümlemizin içine girdi, anlam aynı kaldı.',
        'Bir cümleye katılıyor olman onu nesnel yapmaz. “Kanıtlayabilir miyim?” diye sor.', [
        ('Aşağıdaki cümlelerin hangisi nesneldir?', 'Roman, üç bölümden oluşmaktadır.', ['Romanın en etkileyici yeri sonudur.', 'Yazar kahramanı çok başarılı çizmiş.', 'Bu romanı okumak büyük bir keyifti.'], 'Bölüm sayısı sayılarak kanıtlanır. Diğerleri kişisel yorumdur.'),
        ('Aşağıdakilerin hangisinde doğrudan anlatım vardır?', 'Kaptan, “Bu maçı kazanacağız.” dedi.', ['Kaptan maçı kazanacaklarını söyledi.', 'Kaptan maçı kazanacaklarına inanıyor.', 'Kaptanın dediğine göre maçı kazanacaklarmış.'], 'Söz değiştirilmeden, tırnak içinde verilmiş.'),
        ('Doktor, “Bol su iç.” dedi. Bu cümlenin dolaylı anlatımı hangisidir?', 'Doktor bol su içmemi söyledi.', ['Doktor “Bol su içsin.” dedi.', 'Doktor, bol su iç, dedi.', 'Doktor suyu çok seviyor.'], 'Söz, anlamı korunarak konuşanın kendi cümlesine katılmış.'),
        ('“Yazar, kısa cümleler ve günlük konuşma dili kullanmış.” cümlesi neyle ilgilidir?', 'Üslup', ['İçerik', 'Tanım', 'Karşılaştırma'], 'Cümle eserin nasıl anlatıldığını, yani dilini belirtiyor.'),
        ('Aşağıdakilerin hangisi bir eserin içeriğiyle ilgilidir?', 'Kitap, göç eden bir ailenin yaşadıklarını anlatıyor.', ['Kitapta sade bir dil kullanılmış.', 'Yazarın benzetmeleri çok canlı.', 'Cümleler kısa ve akıcı.'], 'İçerik “Ne anlatılıyor?” sorusunun cevabıdır.'),
        ('Aşağıdakilerin hangisi tanım cümlesidir?', 'Pusula, yön bulmaya yarayan araçtır.', ['Pusula eskiden çok kullanılırdı.', 'Pusulayı çantama koydum.', 'Pusula telefondan daha güvenlidir.'], '“Pusula nedir?” sorusuna cevap veriyor.')])

    konu('tur-islev', TUR, 'İşlevlerine göre söz varlığı ve dil yapıları', [
        'İşlev, bir sözün ne işe yaradığıdır. Konuşurken ve yazarken her sözü bir amaçla kullanırız: rica etmek, özür dilemek, görüş bildirmek, itiraz etmek, öneride bulunmak.',
        'Görüş bildirme: bence, bana göre, kanımca. Rica: lütfen, -ebilir misin, rica etsem. Öneri: -sen iyi olur, ne dersin, -meye ne dersin. İtiraz: katılmıyorum, öyle değil, tam tersine.',
        'Söz varlığı yalnızca kelimelerden oluşmaz. Deyimler, atasözleri, ikilemeler (yavaş yavaş) ve kalıp sözler (geçmiş olsun, kolay gelsin) de söz varlığıdır.'],
        '“Pencereyi kapatabilir misin?” cümlesi gerçekten bir soru mudur?',
        'Biçimi soru gibi ama işlevi ricadır. Konuşan kişi cevap değil, pencerenin kapatılmasını bekliyor.',
        'Cümlenin biçimine değil, söyleyenin amacına bak.', [
        ('“Bana göre okul bahçesine daha çok ağaç dikilmeli.” cümlesindeki “bana göre” sözünün işlevi nedir?', 'Görüş bildirmek', ['Özür dilemek', 'Teşekkür etmek', 'Örnek vermek'], '“Bence, bana göre, kanımca” kişisel görüş bildirir.'),
        ('Hasta bir arkadaşa söylenecek en uygun kalıp söz hangisidir?', 'Geçmiş olsun.', ['Kolay gelsin.', 'Hayırlı olsun.', 'Gözün aydın.'], '“Kolay gelsin” çalışana, “hayırlı olsun” yeni bir işe veya eşyaya, “gözün aydın” sevinçli habere söylenir.'),
        ('“Hafta sonu müzeye gitmeye ne dersin?” cümlesinin işlevi nedir?', 'Öneride bulunmak', ['İtiraz etmek', 'Uyarmak', 'Özür dilemek'], '“-meye ne dersin” kalıbı öneri bildirir.'),
        ('Aşağıdaki cümlelerin hangisinde ikileme kullanılmıştır?', 'Yavaş yavaş merdivenden indi.', ['Çok yavaş yürüyordu.', 'Merdiven oldukça dikti.', 'Aşağı hızla koştu.'], 'İkileme, anlamı güçlendirmek için sözcüğün yinelenmesiyle kurulur.'),
        ('“Söylediklerine katılmıyorum, tam tersine bence bu plan işe yarar.” diyen kişinin amacı nedir?', 'Karşı görüş bildirmek', ['Rica etmek', 'Özetlemek', 'Teşekkür etmek'], '“Katılmıyorum” ve “tam tersine” itiraz bildirir.'),
        ('“Etekleri zil çalmak” deyimi hangi durumda kullanılır?', 'Çok sevinince', ['Çok korkunca', 'Çok yorulunca', 'Çok kızınca'], 'Deyimler kalıplaşmış ve çoğunlukla mecaz anlamlı söz varlığıdır.')])

    konu('tur-baglanti', TUR, 'Geçiş ve bağlantı ifadeleri', [
        'Bu ifadeler cümle ve paragrafları birbirine bağlar, okura “şimdi ne geliyor” der.',
        'Karşıtlık: ama, fakat, ancak, oysa, buna rağmen. Neden-sonuç: çünkü, bu yüzden, bu nedenle. Ekleme: ayrıca, üstelik, bunun yanında.',
        'Örnekleme: örneğin, mesela. Özetleme: kısacası, özetle, sonuç olarak. Açıklama: yani, başka bir deyişle. Sıralama: önce, ardından, son olarak.'],
        '“Çok çalıştı ____ istediği puanı alamadı.” Boşluğa ne gelir?',
        'İki bölüm birbirinin beklenmeyen karşıtı: çalıştı, alamadı. Karşıtlık bildiren “ama / fakat / ancak” gelir.',
        '“Çünkü”den sonra neden, “bu yüzden”den sonra sonuç gelir. Yerlerini karıştırma.', [
        ('“Bütün gün yağmur yağdı, ____ pikniğe gidemedik.” Boşluğa hangisi gelmelidir?', 'bu yüzden', ['oysa', 'örneğin', 'çünkü'], 'İkinci bölüm birincinin sonucudur.'),
        ('“Bu telefon çok hızlı, ____ pili de uzun gidiyor.” Boşluğa hangisi gelmelidir?', 'üstelik', ['oysa', 'buna rağmen', 'çünkü'], 'Olumlu bir özelliğe bir olumlu özellik daha ekleniyor.'),
        ('“Kısacası” ifadesi bir paragrafta hangi amaçla kullanılır?', 'Söylenenleri özetlemek', ['Örnek vermek', 'Karşı görüş sunmak', 'Neden bildirmek'], '“Kısacası, özetle, sonuç olarak” toparlama ifadeleridir.'),
        ('“Sporun pek çok yararı vardır. ____ yüzmek bütün kasları çalıştırır.” Boşluğa hangisi gelmelidir?', 'Örneğin', ['Ancak', 'Oysa', 'Bu yüzden'], 'Genel düşünceden sonra örnek veriliyor.'),
        ('“Geç kaldı, çünkü otobüsü kaçırdı.” cümlesinde “çünkü” neyi bağlar?', 'Sonucu nedene', ['Düşünceyi örneğe', 'Özeti ayrıntıya', 'İki karşıt durumu'], 'Geç kalmak sonuç, otobüsü kaçırmak nedendir.'),
        ('Hangi cümlede bağlantı ifadesi yanlış kullanılmıştır?', 'Hava çok soğuktu, bu yüzden incecik giyindi.', ['Hava çok soğuktu, bu yüzden kalın giyindi.', 'Hava çok soğuktu ama incecik giyindi.', 'Kalın giyindi çünkü hava çok soğuktu.'], 'Soğukta ince giyinmek beklenen sonuç değildir, karşıtlık bildiren “ama” gerekir.')])

    konu('tur-kavram', TUR, 'Cümlede kavramlar', [
        'Bir cümle öneri, eleştiri, varsayım, tahmin, ön yargı gibi bir kavram bildirebilir.',
        'Öneri: bir sorun için yol gösterir (“Erken yatsan iyi olur.”). Eleştiri: iyi veya kötü yönü değerlendirir. Öz eleştiri: kişi kendini eleştirir (“Yeterince çalışmadım.”).',
        'Varsayım: olmamış bir şeyi olmuş sayar (“Diyelim ki, farz edelim ki, tut ki”). Tahmin: ipucuna dayanır (“Bulutlara bakılırsa yağmur yağacak.”). Ön yargı: denemeden, kanıtsız verilen karardır (“Bu film kesin sıkıcıdır.”).'],
        '“Diyelim ki uzaya gittin, yanına ne alırdın?” ile “Trafik var, geç kalır herhalde.” arasındaki fark nedir?',
        'İlki varsayım, çünkü gerçek olmayan bir durum gerçekmiş gibi kabul ediliyor. İkincisi tahmin, çünkü trafik ipucuna dayanıyor.',
        'Eleştiri her zaman olumsuz değildir. “Yazar, karakterleri ustaca işlemiş.” de eleştiridir.', [
        ('“Farz edelim ki elektrik hiç bulunmadı.” cümlesinde hangi kavram vardır?', 'Varsayım', ['Tahmin', 'Öneri', 'Öz eleştiri'], '“Farz edelim ki” gerçek olmayan bir durumu gerçek sayar.'),
        ('“Yeni gelen öğrenciyle hiç konuşmadım ama kesin kendini beğenmiştir.” cümlesinde hangisi vardır?', 'Ön yargı', ['Öneri', 'Varsayım', 'Öz eleştiri'], 'Tanımadan, kanıtsız olarak kesin hüküm verilmiş.'),
        ('Aşağıdakilerin hangisi öz eleştiridir?', 'Arkadaşımı dinlemeden konuşmakla hata ettim.', ['Arkadaşım beni hiç dinlemedi.', 'Arkadaşını dinlesen iyi olur.', 'Arkadaşım galiba bana kızdı.'], 'Kişi kendi yanlışını değerlendiriyor.'),
        ('“Metni yüksek sesle okursan yanlışlarını daha kolay bulursun.” cümlesi ne bildirir?', 'Öneri', ['Ön yargı', 'Öz eleştiri', 'Varsayım'], 'Karşısındakine işe yarar bir yol gösteriyor.'),
        ('“Işıkları yanmıyor, evde yoklar galiba.” cümlesi ne bildirir?', 'Tahmin', ['Varsayım', 'Öneri', 'Eleştiri'], 'Işıkların yanmaması ipucudur, “galiba” kesin olmadığını gösterir.'),
        ('Aşağıdakilerin hangisi olumlu eleştiridir?', 'Yönetmen, duyguyu müzikle çok iyi desteklemiş.', ['Film iki saat sürüyor.', 'Filmin sonu aceleye getirilmiş.', 'Bu filmi sen de izlemelisin.'], 'Eserin iyi yönü değerlendiriliyor. Süre bilgisi nesnel, “sonu aceleye getirilmiş” olumsuz eleştiri, “izlemelisin” sözü öneridir.')])

    konu('tur-anlam', TUR, 'Anlamlarına göre cümleler ve duygular', [
        'Neden-sonuç: bir olay diğerine yol açar (“Uyuyakaldığı için geç kaldı.”). Amaç-sonuç: bir hedef vardır (“Kazanmak için çalışıyor.”). Koşul: bir şey diğerine bağlıdır (“Çalışırsan kazanırsın.”). Karşılaştırma: iki şey kıyaslanır (“Bugün dünden sıcak.”).',
        '“İçin” hem neden hem amaç bildirebilir. “Amacıyla” sözünü koy: uyuyorsa amaçtır.',
        'Duygu cümleleri: sitem (yakınına kırgınlık: “İnsan bir arar.”), pişmanlık (“Keşke gitseydim.”), özlem (“Ah o eski bayramlar!”), yakınma (şikâyet: “Bu gürültüden bıktım.”), kaygı, sevinç, şaşırma.'],
        '“Kardeşi uyansın diye perdeyi açtı.” Neden mi, amaç mı?',
        '“Kardeşini uyandırmak amacıyla” diyebiliyoruz ve uyanma henüz gerçekleşmedi. Bu amaç-sonuç cümlesidir.',
        'Sitem yakınlık duyduğun kişiye kırgınlıktır. Yakınma ise bir durumdan şikâyettir.', [
        ('Aşağıdakilerin hangisi amaç-sonuç cümlesidir?', 'Trene yetişmek için erken çıktı.', ['Yorgun olduğu için erken uyudu.', 'Kar yağdığı için yol kapandı.', 'Terlediği için hasta oldu.'], '“Yetişmek amacıyla” denebilir. Diğerlerinde neden zaten gerçekleşmiştir.'),
        ('“Ödevini bitirirsen dışarı çıkabilirsin.” cümlesinde hangi anlam ilişkisi vardır?', 'Koşul-sonuç', ['Neden-sonuç', 'Amaç-sonuç', 'Karşılaştırma'], '“-se/-sa” eki dışarı çıkmayı ödeve bağlıyor.'),
        ('“Bunca yıllık dostumsun, bir kez olsun halimi sormadın.” cümlesinde hangi duygu vardır?', 'Sitem', ['Sevinç', 'Pişmanlık', 'Özlem'], 'Yakın birine duyulan kırgınlık dile getiriliyor.'),
        ('“Keşke o gün sana bağırmasaydım.” cümlesinde hangi duygu vardır?', 'Pişmanlık', ['Yakınma', 'Şaşırma', 'Kaygı'], '“Keşke” ve geçmişte yapılan yanlış pişmanlık bildirir.'),
        ('“Kardeşim benden daha sabırlıdır.” cümlesinde hangi anlam ilişkisi vardır?', 'Karşılaştırma', ['Koşul-sonuç', 'Amaç-sonuç', 'Neden-sonuç'], '“Benden daha” iki kişiyi sabır yönünden kıyaslıyor.'),
        ('“Ya sınavda heyecandan her şeyi unutursam?” cümlesinde hangi duygu ağır basar?', 'Kaygı', ['Özlem', 'Sitem', 'Sevinç'], 'Gelecekte olabilecek kötü bir şeyden endişe duyuluyor.')])

    # ======================================================== MATEMATİK
    konu('mat-acinim', MAT, 'Dikdörtgenler prizmasının açınımı', [
        'Bir kutunun kenarlarını kesip düz bir yüzeye açarsan açınımını elde edersin. Dikdörtgenler prizmasının açınımında 6 dikdörtgen vardır ve bunlar ikişer ikişer eştir.',
        'Açınımda arka arkaya dizili dört yüzde birer atlayarak giden yüzler karşılıklıdır: 1. ile 3., 2. ile 4. Şeridin iki yanındaki yüzler de birbirinin karşısına gelir.',
        'Kapanınca üst üste gelen kenarların uzunlukları eşit olmalıdır. Bir açınımın kapanıp kapanmayacağını buna bakarak anlarsın.'],
        'Şekildeki açınımda 2 numaralı yüzün karşısına hangi yüz gelir?',
        '1, 2, 3, 4 aynı şeritte. 2’den bir atlayınca 4 gelir. Yani 2 ile 4 karşılıklıdır.',
        '6 dikdörtgen olması yetmez. Yanlış dizilmişse yüzler üst üste biner ve kutu kapanmaz.', [
        ('Şekildeki açınım kapatıldığında 5 numaralı yüzün karşısına hangi yüz gelir?', '6', ['1', '2', '4'], '5 ve 6 şeridin iki yanındadır, kapanınca karşı karşıya gelirler.'),
        ('Şekildeki açınım kapatıldığında 1 numaralı yüzün karşısına hangi yüz gelir?', '3', ['2', '4', '5'], 'Aynı şeritte birer atlayan yüzler karşılıklıdır: 1 ile 3.'),
        ('Şekilde açınımı verilen dikdörtgenler prizmasının yüzey alanı kaç cm²’dir?', '108', ['54', '72', '144'], 'Yüzler 6×4 = 24, 6×3 = 18, 4×3 = 12. Toplam 54, ikişer tane olduğu için 108.'),
        ('Hangi dizilişteki 6 eş kare kapatılınca küp oluşturmaz?', '2 sıra ve 3 sütunlu dikdörtgen biçiminde dizilenler', ['Artı (haç) biçiminde dizilenler', 'Dördü bir sırada, ikisi bu sıranın iki yanında olanlar', 'T harfi biçiminde (üstte 3, altta 3) dizilenler'], '2 × 3 dizilişte katlayınca bazı yüzler üst üste biner, küp açık kalır.'),
        ('Tabanı 5 cm × 3 cm, yüksekliği 8 cm olan prizmanın yan yüzleri açılınca tek bir dikdörtgen oluşuyor. Alanı kaç cm²’dir?', '128', ['120', '64', '158'], 'Uzunluğu taban çevresi 2 × (5 + 3) = 16 cm, genişliği 8 cm. 16 × 8 = 128.'),
        ('20 cm × 16 cm kartonun dört köşesinden, kenarı 3 cm olan kareler kesilip üstü açık kutu yapılıyor. Kutunun hacmi kaç cm³’tür?', '420', ['960', '663', '140'], 'Taban 20−6 = 14 ve 16−6 = 10, yükseklik 3. 14 × 10 × 3 = 420.')])
    sekil('mat-acinim', acinim(6, 4, 3, True), {1: acinim(6, 4, 3, True), 2: acinim(6, 4, 3, True), 3: acinim(6, 4, 3)})

    konu('mat-problem', MAT, 'Yüzey alanı ve hacim problemleri', [
        'Önce problemin ne istediğine karar ver. Kaplama, boyama, paketleme, karton: yüzey alanı. Doldurma, sığdırma, su, kum: hacim.',
        'Sonra şekli çiz ve ölçüleri yaz. Birimleri eşitle. Hangi yüzlerin hesaba katılacağını işaretle: kapak var mı, taban boyanıyor mu, pencere çıkarılacak mı?',
        'Suya tamamen batan cisim, kendi hacmi kadar suyu yükseltir: cismin hacmi = taban alanı × yükselme miktarı.'],
        'Boyutları 3 m, 2 m ve 1,5 m olan depo, dakikada 100 litre akıtan muslukla kaç dakikada dolar?',
        'Doldurma var, yani hacim: 3 × 2 × 1,5 = 9 m³ = 9000 litre. 9000 ÷ 100 = 90 dakika.',
        'İki cismi birbirine yapıştırınca hacimler toplanır ama yüzey alanları tam toplanmaz. Yapışan yüzler kaybolur.', [
        ('Boyutları 4 m, 3 m ve 2 m olan boş havuz, dakikada 200 litre su akıtan muslukla kaç dakikada dolar?', '120', ['24', '12', '240'], '24 m³ = 24 000 L. 24 000 ÷ 200 = 120 dakika.'),
        ('Tabanı 5 m × 4 m, yüksekliği 3 m olan odanın tavanı ve dört duvarı boyanacak. Boyanmayacak kapı ve pencereler toplam 4 m² ise kaç m² boyanır?', '70', ['74', '90', '56'], 'Tavan 20, duvarlar 2×15 + 2×12 = 54. Toplam 74 − 4 = 70.'),
        ('Bir ayrıtı 3 cm olan iki eş küp birer yüzünden tam yapıştırılıyor. Oluşan prizmanın yüzey alanı kaç cm²’dir?', '90', ['108', '99', '54'], 'Ayrı ayrı 54 + 54 = 108. Yapışan iki yüz (9 + 9) kaybolur: 90.'),
        ('Tabanı 50 cm × 40 cm olan akvaryuma tamamen batan bir taş atılınca su 2 cm yükseliyor. Taşın hacmi kaç cm³’tür?', '4000', ['2000', '180', '400'], '50 × 40 × 2 = 4000.'),
        ('Bir ayrıtı 6 cm olan küp ile tabanı 9 cm × 4 cm olan prizmanın hacimleri eşittir. Prizmanın yüksekliği kaç cm’dir?', '6', ['8', '24', '36'], 'Küp 216 cm³. 216 ÷ 36 = 6.'),
        ('30 cm × 20 cm × 10 cm boyutlarındaki kutular, ek yeri payı olmadan kaplanacak. 1 m² kâğıtla en fazla kaç kutu kaplanabilir? (Yalnız alanı düşün.)', '4', ['5', '9', '1'], 'Bir kutu 2 × (600 + 300 + 200) = 2200 cm². 10 000 ÷ 2200 işleminde 4 tam kutu çıkar.')])

    A = [[3, 1, 2], [1, 1, 2]]          # ön sıra, arka sıra
    B = [[1, 2], [1, 3], [0, 3]]
    onA, yanA = [max(r[c] for r in A) for c in range(3)], [max(r) for r in A]
    onB = [max(r[c] for r in B) for c in range(2)]
    assert (sum(onA), sum(map(sum, A)), sum(yanA), sum(onB)) == (6, 10, 5, 4)
    ek('mat-gorunum', [
        ('Şekildeki yapının önden görünümünde kaç kare vardır?', '6', ['10', '5', '3'], 'Sütunların en yüksekleri soldan sağa 3, 1, 2. Toplam 6.'),
        ('Şekildeki yapı iki sıradan oluşuyor. Ön sırada soldan sağa 3, 1, 2; arka sırada 1, 1, 2 küp var. Yapıda toplam kaç küp vardır?', '10', ['6', '8', '12'], 'Ön sıra 6, arka sıra 4. Toplam 10. Arkada gizlenen küpleri unutma.'),
        ('Şekildeki yapıda ön sırada soldan sağa 3, 1, 2; arka sırada 1, 1, 2 küp var. Yandan görünümde kaç kare vardır?', '5', ['6', '3', '10'], 'Yandan iki sütun görünür: ön sıranın en yükseği 3, arka sıranınki 2. Toplam 5.'),
        ('Üç sıralı şekilde, önden arkaya sıralardaki küp sayıları (sol, sağ) sırasıyla 1 ve 2, 1 ve 3, 0 ve 3’tür. Önden görünüm hangisidir?', 'Solda 1, sağda 3 kare', ['Solda 2, sağda 3 kare', 'Solda 1, sağda 2 kare', 'Solda 2, sağda 8 kare'], 'Her sütunda en yüksek olan görünür: sol sütunda 1, sağ sütunda 3.')])
    sekil('mat-gorunum', kupler([[2, 1]]), {5: kupler(A), 6: kupler(A), 7: kupler(A), 8: kupler(B)})
    ek('mat-yuzey', [
        ('Şekildeki dikdörtgenler prizmasının yüzey alanı kaç cm²’dir?', '148', ['74', '120', '94'], '6×5 = 30, 6×4 = 24, 5×4 = 20. Toplam 74, iki katı 148.'),
        ('Yüzey alanı 150 cm² olan küpün bir ayrıtı kaç cm’dir?', '5', ['25', '6', '10'], 'Bir yüz 150 ÷ 6 = 25 cm². 5 × 5 = 25.')])
    sekil('mat-yuzey', kutu(6, 2, 3), {5: kutu(6, 5, 4)})
    ek('mat-hacim', [
        ('Şekildeki prizmanın hacmi kaç cm³’tür?', '84', ['14', '122', '42'], '7 × 4 × 3 = 84. 122 ise yüzey alanıdır.'),
        ('3500 cm³ kaç litredir?', '3,5', ['35', '0,35', '350'], '1000 cm³ = 1 L. 3500 ÷ 1000 = 3,5.')])
    sekil('mat-hacim', None, {5: kutu(7, 4, 3)})

    # ======================================================== FEN
    ek('fen-sindirim', [
        ('Yağların kimyasal sindirimi nerede başlar?', 'İnce bağırsakta', ['Ağızda', 'Midede', 'Kalın bağırsakta'], 'Safra yağı küçültür, pankreas enzimi ince bağırsakta kimyasal olarak parçalar.'),
        ('Kalın bağırsağın görevi hangisidir?', 'Su ve bazı mineralleri geri emmek', ['Proteinleri sindirmek', 'Safra üretmek', 'Oksijeni kana vermek'], 'Kalan posa buradan anüse iletilir. Kalın bağırsakta besinlerin enzimle sindirimi yapılmaz.'),
        ('Besinin izlediği yol hangi seçenekte doğrudur?', 'Ağız – yutak – yemek borusu – mide – ince bağırsak – kalın bağırsak', ['Ağız – yemek borusu – yutak – mide – kalın bağırsak – ince bağırsak', 'Ağız – yutak – mide – yemek borusu – ince bağırsak – kalın bağırsak', 'Ağız – yutak – yemek borusu – karaciğer – mide – ince bağırsak'], 'Karaciğer ve pankreastan besin geçmez, onlar yardımcı organdır.'),
        ('Karaciğer ve pankreas için hangisi doğrudur?', 'Salgılarını ince bağırsağa gönderirler.', ['Besinler içlerinden geçer.', 'İkisi de safra üretir.', 'Villuslar bu organlarda bulunur.'], 'Karaciğer safra, pankreas enzimli öz su üretir. İkisi de ince bağırsağa dökülür.')])

    konu('fen-bosaltim', FEN, 'Boşaltım sistemi', [
        'Hücrelerde oluşan zararlı atıkların vücuttan atılmasına boşaltım denir. İdrarın yolu: böbrek → idrar borusu (üreter) → idrar kesesi → idrar kanalı (üretra).',
        'Böbrekler kanı süzer. Süzme işini böbreklerdeki milyonlarca küçük birim, yani nefronlar yapar. Gerekli maddeler geri emilir; üre, fazla su ve tuz idrarla atılır.',
        'Boşaltıma yardım eden organlar da var: akciğer karbondioksit ve su buharı, deri terle su, tuz ve bir miktar üre atar. Karaciğer zehirli amonyağı daha az zararlı üreye çevirir.'],
        'Yazın çok terleyince neden daha az idrara çıkarız?',
        'Vücut fazla suyu deri yoluyla terle atar. Su dengesini korumak için böbrekler daha az idrar oluşturur.',
        'İdrar borusu ile idrar kanalını karıştırma. Boru böbrekten keseye, kanal keseden dışarıya götürür.', [
        ('Kanın süzüldüğü organ hangisidir?', 'Böbrek', ['İdrar kesesi', 'İdrar borusu', 'Kalın bağırsak'], 'İdrar kesesi yalnızca idrarı bir süre depolar.'),
        ('İdrarın izlediği yol hangi seçenekte doğrudur?', 'Böbrek – idrar borusu – idrar kesesi – idrar kanalı', ['Böbrek – idrar kesesi – idrar borusu – idrar kanalı', 'İdrar kesesi – böbrek – idrar kanalı – idrar borusu', 'Böbrek – idrar kanalı – idrar kesesi – idrar borusu'], 'Boru keseye getirir, kanal dışarı götürür.'),
        ('Böbreklerde süzme işini yapan küçük birimlere ne denir?', 'Nefron', ['Alveol', 'Villus', 'Nöron'], 'Alveol akciğerde, villus ince bağırsakta bulunur. Nöron sinir hücresidir.'),
        ('Terleme yoluyla boşaltıma yardım eden organ hangisidir?', 'Deri', ['Mide', 'Kalp', 'Yemek borusu'], 'Terle su, tuz ve az miktarda üre atılır.'),
        ('Sağlıklı bir insanın idrarında hangisinin bulunması beklenmez?', 'Protein ve kan hücreleri', ['Su', 'Üre', 'Tuz'], 'Bunlar süzülmeden kanda kalmalıdır. İdrarda bulunmaları bir sağlık sorununu gösterebilir.')])

    konu('fen-organ', FEN, 'Sistemlerin sağlığı ve organ bağışı', [
        'Organ bağışı, kişinin hayattayken kendi isteğiyle organlarının ölümünden sonra başkalarına verilmesine izin vermesidir. Böbrek ve karaciğerin bir bölümü canlı vericiden de alınabilir.',
        'Kalp, akciğer, karaciğer, böbrek ve pankreas nakledilebilen organlardandır. Bir bağışçı birden çok insanın hayatını kurtarabilir.',
        'Sistemlerimizi korumak için: sindirim için lifli besin ve temizlik, dolaşım için hareket ve az tuz, solunum için sigaradan uzak durmak, boşaltım için yeterli su içmek önemlidir. Bağımlılıkla mücadelede Yeşilay çalışır.'],
        'Sigara hangi sistemlere nasıl zarar verir?',
        'Solunumda alveolleri bozar, oksijen alışverişini azaltır. Dolaşımda damarları daraltır, kalp krizi riskini artırır. Yani tek alışkanlık birden çok sistemi etkiler.',
        'Kan bağışı sağlıklı kişi tarafından belirli aralıklarla yapılır. Organ bağışı ise çoğunlukla ölümden sonrası için verilen izindir.', [
        ('Bağımlılıkla mücadele eden kuruluşumuz hangisidir?', 'Yeşilay', ['Kızılay', 'TEMA', 'AFAD'], 'Kızılay kan bağışı ve yardım, TEMA toprak ve doğa, AFAD afetlerle ilgilenir.'),
        ('Böbrek sağlığı için en uygun davranış hangisidir?', 'Yeterli su içmek', ['Çok tuzlu beslenmek', 'İdrarı uzun süre tutmak', 'Doktora sormadan ilaç kullanmak'], 'Su, atıkların idrarla uzaklaştırılmasını kolaylaştırır. Diğerleri böbrekleri yorar.'),
        ('Hangi organ canlı bir vericiden alınarak nakledilebilir?', 'Böbrek', ['Kalp', 'Mide', 'Yemek borusu'], 'İnsan tek böbrekle yaşayabilir. Kalp ancak hayatını kaybetmiş vericiden alınabilir.'),
        ('Organ bağışının önemini en iyi açıklayan ifade hangisidir?', 'Bir bağışçı birden çok hastaya yaşama umudu olabilir.', ['Bağış yalnızca aynı ailede yapılabilir.', 'Organlar fabrikada üretildiği için bağış gereksizdir.', 'Bağış yalnızca doktorları ilgilendirir.'], 'Nakil bekleyen hastalar için çoğu zaman tek seçenek bağıştır.'),
        ('Koşan bir insanda hangi iki sistem kaslara oksijen ulaştırmak için birlikte çalışır?', 'Solunum ve dolaşım', ['Sindirim ve boşaltım', 'Boşaltım ve solunum', 'Yalnızca sindirim'], 'Solunum oksijeni alır, dolaşım kanla taşır.')])

    # ======================================================== İNGİLİZCE
    konu('ing-appearance', ING, 'Appearance and Personality', [
        'Dış görünüş: tall (uzun), short (kısa), slim (ince), curly / straight / wavy hair (kıvırcık / düz / dalgalı saç), bald (kel), beard (sakal), blonde (sarışın).',
        'Kişilik: generous (cömert), selfish (bencil), honest (dürüst), stubborn (inatçı), punctual (dakik), outgoing (sosyal), shy (utangaç), thoughtful (düşünceli), clumsy (sakar), easygoing (uyumlu).',
        'Soru: “What does she look like?” görünüşü, “What is she like?” kişiliği sorar. Karşılaştırma: kısa sıfat + -er than (taller than), uzun sıfat: more … than (more generous than). Düzensizler: good → better, bad → worse.'],
        '“Ali is 160 cm. Can is 170 cm.” Karşılaştıran cümleyi yaz.',
        'Can is taller than Ali. Ya da: Ali is shorter than Can.',
        '“She is tall and has curly hair.” Boy ve kişilikte “is”, saç ve gözde “has” kullan.', [
        ('– What does your sister look like?  – ____', 'She is tall and slim.', ['She is honest and kind.', 'She likes music.', 'She is at school.'], 'Soru dış görünüşü soruyor. “Honest, kind” kişilik sözcükleridir.'),
        ('My brother always shares his things. He is very ____.', 'generous', ['selfish', 'shy', 'bald'], '“Shares his things” eşyalarını paylaşır demektir: cömert.'),
        ('Elif is ____ than her cousin.', 'more outgoing', ['outgoinger', 'most outgoing', 'the outgoing'], 'Uzun sıfatlarda “more … than” kullanılır.'),
        ('Mert is never late. He is ____.', 'punctual', ['clumsy', 'stubborn', 'selfish'], 'Hiç geç kalmayan kişi dakiktir.'),
        ('She ____ long, straight hair.', 'has', ['is', 'have', 'are'], 'Saç için “have / has got” kullanılır. She ile “has”.'),
        ('Who is taller?', 'Deniz', ['Ece', 'They are the same.', 'We don’t know.'], 'Ece’nin Deniz’den kısa olduğu yazıyor, yani Deniz daha uzun.', 'Ece and Deniz are best friends. Ece is shorter than Deniz, but she is more hardworking. Deniz has got curly hair and he is very funny.')])

    konu('ing-sports', ING, 'Sports', [
        'Bireysel sporlar (individual): swimming, archery, tennis, running. Takım sporları (team): football, basketball, volleyball.',
        'play + topla oynananlar (play tennis), go + -ing (go swimming), do + diğerleri (do karate, do gymnastics).',
        'Sıklık zarfları azdan çoğa: never, rarely / seldom, sometimes, often, usually, always. Fiilden önce, “am / is / are”dan sonra gelir: I usually play tennis. She is always early. Kelimeler: beat (yenmek), win (kazanmak), medal (madalya), equipment (malzeme), opponent (rakip).'],
        '“Can / basketball / twice a week” sözleriyle cümle kur.',
        'Can plays basketball twice a week. “Can” tekil olduğu için “plays”.',
        '“How often” ne sıklıkla demektir. Cevapta “three times a week, every day, never” gibi ifadeler beklenir.', [
        ('She ____ karate at weekends.', 'does', ['plays', 'goes', 'is'], 'Dövüş sporlarında “do” kullanılır, she ile “does” olur.'),
        ('– How often do you train?  – ____', 'Three times a week.', ['At the gym.', 'With my coach.', 'Because I like it.'], '“How often” sıklık sorar.'),
        ('Which one is a team sport?', 'Volleyball', ['Archery', 'Swimming', 'Weightlifting'], 'Voleybol takım hâlinde oynanır.'),
        ('Hangi cümlede sıklık zarfı doğru yerdedir?', 'He usually goes swimming on Sundays.', ['He goes usually swimming on Sundays.', 'Usually he on Sundays goes swimming.', 'He goes swimming usually on every.'], 'Sıklık zarfı asıl fiilden önce gelir.'),
        ('Our team scored more goals, so we ____ the match.', 'won', ['beat', 'lost', 'trained'], 'Maç “win” edilir, rakip “beat” edilir: We won the match. We beat them.'),
        ('How often does Zeynep go running?', 'Every morning', ['Twice a week', 'At weekends', 'Never'], 'Metinde “goes running every morning” yazıyor.', 'Zeynep is a good athlete. She goes running every morning before school. She plays tennis twice a week and she sometimes goes swimming at weekends.')])

    konu('ing-tv', ING, 'Television', [
        'Program türleri: the news (haberler), documentary (belgesel), series (dizi), sitcom (durum komedisi), quiz show (yarışma), cartoon (çizgi film), talk show, weather forecast (hava durumu).',
        'Tercih: “I prefer documentaries to series.” (Belgeseli diziye tercih ederim.) Soru: “What do you prefer watching?”',
        'Geçmişte izlenen: “I watched a documentary last night.” Görüş: educational (eğitici), boring (sıkıcı), exciting (heyecanlı), amusing (eğlenceli). “Which channel is it on?” hangi kanalda olduğunu sorar.'],
        '“Tuna / prefer / cartoons / the news” sözleriyle “Tuna çizgi filmi haberlere tercih eder.” cümlesini yaz.',
        'Tuna prefers cartoons to the news. Tuna tekil olduğu için “prefers”.',
        '“Prefer” ile “than” değil “to” kullanılır: I prefer tea to coffee.', [
        ('I love animals, so I often watch ____ about wildlife.', 'documentaries', ['quiz shows', 'weather forecasts', 'sitcoms'], 'Yabani yaşamı belgeseller anlatır.'),
        ('I prefer series ____ talk shows.', 'to', ['than', 'from', 'for'], 'Kalıp: prefer A to B.'),
        ('____ you watch the match last night?', 'Did', ['Do', 'Are', 'Were'], '“Last night” geçmiş zaman, fiil yalın: Did.'),
        ('Will it rain tomorrow? Let’s watch the ____.', 'weather forecast', ['cartoon', 'quiz show', 'series'], 'Hava durumunu “weather forecast” verir.'),
        ('– What do you think about this programme?  – I think it’s ____. I learn a lot from it.', 'educational', ['boring', 'late', 'short'], '“I learn a lot” çok şey öğreniyorum demektir: eğitici.'),
        ('What did Arda watch after dinner?', 'A quiz show', ['The news', 'A football match', 'A documentary'], '“After dinner he watched a quiz show.” cümlesinde yazıyor.', 'Yesterday evening Arda watched the news with his father. After dinner he watched a quiz show and answered many questions. He didn’t watch the football match because he was tired.')])

    ek('ing-past', [
        ('Atatürk ____ in Thessaloniki in 1881.', 'was born', ['born', 'is born', 'did born'], '“Doğdu” anlamı “was born” ile verilir.'),
        ('She didn’t ____ to the concert.', 'go', ['went', 'goes', 'going'], '“Didn’t”ten sonra fiil yalın kalır.'),
        ('– When did he graduate from high school?  – ____', 'In 2010.', ['In İzmir.', 'With his friends.', 'By bus.'], '“When” zaman sorar.'),
        ('Which one happened FIRST?', 'She moved to Ankara.', ['She became a doctor.', 'She got married.', 'She opened a hospital.'], 'Taşınma 1998 ile en eski olaydır.', 'Leyla moved to Ankara in 1998. She became a doctor in 2006 and got married in 2009. She opened a small hospital in 2015.')])
    ek('ing-animals', [
        ('Hangi sözcük “av” anlamına gelir?', 'prey', ['pray', 'habitat', 'skin'], '“Prey” av, “habitat” yaşam alanı, “skin” deri, “pray” dua etmek demektir.'),
        ('Pandas are ____. There are only a few of them in the wild.', 'in danger', ['extinct', 'poisonous', 'common'], 'Hâlâ yaşıyorlar ama az sayıdalar. Hiç kalmasaydı “extinct” olurdu.'),
        ('We should ____ forests to save animals.', 'protect', ['destroy', 'to protect', 'protecting'], '“Should”dan sonra fiil yalın gelir ve anlam “korumak” olmalı.'),
        ('What do owls do at night?', 'They hunt.', ['They sleep.', 'They swim.', 'They eat leaves.'], 'Metinde “hunt at night” yazıyor.', 'Owls sleep during the day and hunt at night. They can see very well in the dark. They eat mice and small birds.')])
