# İlk sürümdeki 35 konunun sadeleştirilmiş anlatımı: kimlik -> (tek cümlelik özet, [Başlık|satırlar])
SADE = {
'tur-kelime': ('Bilmediğin kelimenin anlamını çevresindeki ipuçlarından bulabilirsin.', [
    'Hemen durma, okumaya devam et|Önce cümlenin tamamını oku.\nSonra bir önceki ve bir sonraki cümleye bak.',
    'İpucu ara|Açıklama: “yani, demek ki”.\nZıtlık: “ama, oysa”.\nÖrnek: “örneğin, gibi”.\nNeden-sonuç: “bu yüzden”.',
    'Tahminini dene|Kelimenin yerine tahminini koy. Cümle anlamlıysa büyük olasılıkla doğrudur.\nSon olarak sözlüğe bak.']),
'tur-cikarim': ('Çıkarım = metindeki kanıt + bildiklerin.', [
    'Çıkarım nedir?|Yazarın açıkça söylemediği ama sezdirdiği şeyi bulmaktır.',
    'Yüzey anlam, derin anlam|Yüzey: Metinde yazan. “Fırın kapandı.”\nDerin: Satır arasındaki. “Mahalleli fırıncıyı seviyordu.”',
    'Kanıtını göster|Kendine sor: “Bunu metnin neresinden anladım?”\nKanıt gösteremiyorsan o çıkarım değil, hayal gücüdür.']),
'tur-anahtar': ('Anahtar kelimeler, metnin konusunu tek başına anlatan birkaç kelimedir.', [
    'Şöyle düşün|Bu metni internette aramak istesen ne yazardın? İşte onlar anahtar kelimedir.',
    'Nasıl bulurum?|Tekrar eden kelimelere bak.\n“Bunu çıkarırsam konu değişir mi?” diye sor. Değişiyorsa anahtardır.',
    'Yazılıda|Kelimenin metinle ilişkisini de yaz: “Arı, çünkü bütün cümleler arıların görevini anlatıyor.”']),
'tur-dusunce': ('Yazar düşüncesini tanım, örnek, karşılaştırma, tanık, sayı veya benzetmeyle güçlendirir.', [
    'Tanımlama ve örnekleme|Tanımlama: “Nedir?” sorusuna cevap verir.\nÖrnekleme: “örneğin, mesela” ile somutlaştırır.',
    'Karşılaştırma ve benzetme|Karşılaştırma: “daha, ise, oysa” ile iki şeyi kıyaslar.\nBenzetme: “gibi, sanki” ile bir şeyi başka şeye benzetir.',
    'Tanık ve sayı|Tanık gösterme: Tanınan birinin sözünü aktarır.\nSayısal veri: Sayı, oran, araştırma sonucu kullanır.']),
'tur-sanat': ('Söz sanatları anlatımı daha canlı ve etkili yapar.', [
    'Benzetme|Bir şeyi, özelliği daha güçlü olana benzetir: Pamuk gibi elleri vardı.',
    'Kişileştirme ve konuşturma|Kişileştirme: İnsan özelliği verir. Rüzgâr şarkı söylüyordu.\nKonuşturma: İnsan dışındaki varlığı konuşturur. Her konuşturmada kişileştirme de vardır.',
    'Abartma ve karşıtlık|Abartma: Olduğundan çok büyük veya küçük gösterir. Dünya kadar işim var.\nKarşıtlık: Zıt kavramları birlikte kullanır. Ağlarım, güleriz.']),
'tur-ikna': ('Reklamlar ve konuşmalar bizi inandırmak için belli teknikler kullanır.', [
    'Duygu ve mantık|Duygulara seslenme: Sevgi, korku, acıma uyandırır.\nMantığa seslenme: Neden, kanıt ve veri sunar.',
    'Güvenilir kişi ve çoğunluk|Güvenilir kişi: “Doktorlar öneriyor.”\nÇoğunluk: “Herkes bunu kullanıyor.”',
    'Aciliyet ve tekrar|Aciliyet: “Son gün, kaçırma!”\nTekrar: Aynı sözü yineleyip akılda kalır.']),
'tur-yazma': ('Önce plan yap: Kime yazıyorum, neden yazıyorum, hangi üç şeyi söyleyeceğim?', [
    'Plan yap|Yazılının en yüksek puanlı sorusu yazmadır: 24 puan.\nBaşlamadan önce 2 dakika plan yap.',
    'Üç bölüm yaz|Giriş: Konuyu tanıt.\nGelişme: Neden ve örnekle açıkla.\nSonuç: Bir cümleyle topla.\nHer bölüm ayrı paragraf olsun.',
    'Hitap ve bitiş|Müdüre: “Sayın Müdürüm, … Saygılarımla.”\nArkadaşa: “Sevgili Ece, … Sevgiler.”']),
'tur-yorum': ('Cümle yorumlama, cümlenin asıl ne demek istediğini bulmaktır.', [
    'Üç soru sor|Kimden veya neden söz ediyor?\nNe söylüyor?\nHangi koşulla söylüyor?',
    'Küçük sözlere dikkat|“yalnızca, en, her, hiç, bile, artık, da” anlamı değiştirir.\n“Ali de geldi.” → Başkaları da gelmiş.',
    'Yakın anlam|Kelimeler farklı olabilir. Mesaj aynıysa cümleler yakın anlamlıdır.']),
'tur-anlatim': ('Öznel kişiye göre değişir, nesnel kanıtlanabilir.', [
    'Öznel ve nesnel|Öznel: Kars çok güzel bir şehirdir. (Yorum)\nNesnel: Kars, Doğu Anadolu Bölgesi’ndedir. (Kanıtlanır)',
    'Doğrudan ve dolaylı anlatım|Doğrudan: Annem, “Erken gel.” dedi. (Söz değişmez)\nDolaylı: Annem erken gelmemi söyledi. (Kendi cümlemiz)',
    'Tanım, üslup, içerik|Tanım: “Nedir?” sorusuna cevap verir.\nÜslup: Eser nasıl anlatılmış?\nİçerik: Eserde ne anlatılmış?']),
'tur-islev': ('Her sözü bir amaçla söyleriz. İşlev, sözün ne işe yaradığıdır.', [
    'Görüş ve itiraz|Görüş: bence, bana göre, kanımca.\nİtiraz: katılmıyorum, tam tersine.',
    'Rica ve öneri|Rica: lütfen, verebilir misin?\nÖneri: gitsek iyi olur, gitmeye ne dersin?',
    'Söz varlığı|Deyim: etekleri zil çalmak.\nİkileme: yavaş yavaş.\nKalıp söz: geçmiş olsun, kolay gelsin.']),
'tur-baglanti': ('Bağlantı ifadeleri cümleleri bağlar ve okura sırada ne olduğunu söyler.', [
    'Karşıtlık ve ekleme|Karşıtlık: ama, fakat, oysa, buna rağmen.\nEkleme: ayrıca, üstelik, bunun yanında.',
    'Neden ve sonuç|Çünkü: ardından neden gelir.\nBu yüzden, bu nedenle: ardından sonuç gelir.',
    'Örnek, özet, sıra|Örnek: örneğin, mesela.\nÖzet: kısacası, sonuç olarak.\nSıra: önce, ardından, son olarak.']),
'tur-kavram': ('Bir cümle öneri, eleştiri, varsayım, tahmin veya ön yargı bildirebilir.', [
    'Öneri ve eleştiri|Öneri: Erken yatsan iyi olur.\nEleştiri: Bir şeyin iyi veya kötü yönünü söyler.\nÖz eleştiri: Kişi kendini eleştirir. “Yeterince çalışmadım.”',
    'Varsayım ve tahmin|Varsayım: Olmamışı olmuş sayar. “Diyelim ki, farz edelim ki.”\nTahmin: İpucuna dayanır. “Bulutlara bakılırsa yağacak.”',
    'Ön yargı|Denemeden, kanıtsız verilen karardır: “Bu film kesin sıkıcıdır.”']),
'tur-anlam': ('Cümleler neden, amaç, koşul, karşılaştırma veya bir duygu anlatır.', [
    'Dört anlam ilişkisi|Neden: Uyuyakaldığı için geç kaldı.\nAmaç: Kazanmak için çalışıyor.\nKoşul: Çalışırsan kazanırsın.\nKarşılaştırma: Bugün dünden sıcak.',
    '“İçin” hilesi|“İçin” yerine “amacıyla” koy. Uyuyorsa amaç, uymuyorsa nedendir.',
    'Duygular|Sitem: Yakınına kırgınlık. “İnsan bir arar.”\nPişmanlık: “Keşke gitseydim.”\nÖzlem: “Ah o eski bayramlar!”\nYakınma: “Bu gürültüden bıktım.”']),
'mat-rasyonel': ('Toplarken paydaları eşitle. Çarparken pay ile payı, payda ile paydayı çarp.', [
    'Toplama ve çıkarma|1. Paydaları eşitle.\n2. Payları topla veya çıkar.\n3. Paydayı aynen yaz.',
    'Çarpma ve bölme|Çarpma: pay × pay, payda × payda.\nBölme: Birinciyi yaz, ikinciyi ters çevir, çarp.',
    'İşaret kuralı|Çarpma ve bölmede aynı işaretler artı, farklı işaretler eksi verir.',
    '“Kalanın” sözüne dikkat|Oran bütünden değil, kalandan alınır. Önce kalanı bul.']),
'mat-gorunum': ('Bir yapıya tam önden, üstten veya yandan bakınca yalnızca kareler görürsün.', [
    'Üstten görünüm|Tabanda dolu olan yerleri say. Yükseklik görünmez.',
    'Önden ve yandan görünüm|Her sütunda en yüksek yeri say.',
    'En kolay yol|1. Tabanı kuş bakışı çiz.\n2. Her kareye, orada üst üste kaç küp olduğunu yaz.\n3. Sayıları toplarsan küp sayısını bulursun.']),
'mat-yuzey': ('Yüzey alanı, kutuyu kaplamak için gereken kâğıttır.', [
    'Kutuyu aç|6 dikdörtgen yüz görürsün. Karşılıklı yüzler eştir.',
    'Formül|Ayrıtlar a, b, c ise: 2 × (a×b + a×c + b×c).\nKüpte: 6 × a × a.',
    'Ne zaman kullanılır?|Kaplama, boyama ve paketleme sorularında.\nBirimi karedir: cm², m².']),
'mat-hacim': ('Hacim, cismin içine ne kadar şey sığdığıdır: en × boy × yükseklik.', [
    'Hacmi bulma|En × boy × yükseklik. Birimi küptür: cm³, m³.',
    'Birim çevirme|1 m³ = 1000 dm³.\n1 dm³ = 1000 cm³.\nHer adım 1000’dir.',
    'Sıvılar|1 dm³ = 1 litre.\n1 m³ = 1000 litre.\n1 cm³ = 1 mL.']),
'mat-veri': ('Ortalama, ortanca ve tepe değer bir veri grubunu tek sayıyla özetler.', [
    'Üç özet sayı|Ortalama: toplam ÷ veri sayısı.\nOrtanca: Sıralayınca ortada kalan. (İki tane varsa ortalamaları)\nTepe değer: En çok tekrar eden.',
    'Yayılma|Açıklık: en büyük − en küçük.\nOrtalama mutlak sapma: Verilerin ortalamaya uzaklıklarının ortalaması. Küçükse veriler birbirine yakındır.',
    'Hangisini kullanmalı?|Çok uçta bir değer varsa ortalama yanıltır. Ortanca daha iyi anlatır.\nZamanla değişim için çizgi grafiği çiz.']),
'mat-acinim': ('Bir kutuyu kesip düz açarsan açınımını elde edersin.', [
    'Açınımda ne var?|6 dikdörtgen vardır. İkişer ikişer eştir.',
    'Karşılıklı yüzler|Aynı şeritte bir atla: 1 ile 3, 2 ile 4 karşılıklıdır.\nŞeridin iki yanındaki yüzler de birbirinin karşısına gelir.',
    'Kapanır mı?|Üst üste gelecek kenarların uzunlukları eşit olmalıdır.']),
'mat-problem': ('Kaplama ve boyama yüzey alanı, doldurma ve sığdırma hacim sorusudur.', [
    'Önce karar ver|Kaplama, boyama, karton → yüzey alanı.\nDoldurma, su, kum → hacim.',
    'Sonra çiz|Şekli çiz, ölçüleri yaz, birimleri eşitle.\nKapak var mı? Taban boyanıyor mu? Pencere çıkacak mı?',
    'Suya batan cisim|Cismin hacmi = taban alanı × suyun yükselmesi.']),
'fen-is': ('İş = kuvvet × yol. Hareket eden cisimde kinetik, yüksekte duran cisimde potansiyel enerji vardır.', [
    'İş için iki şart|1. Kuvvet uygulanmalı.\n2. Cisim o kuvvetin doğrultusunda yol almalı.\nİş = kuvvet × yol. Birimi joule (J).',
    'Kinetik enerji|Hareket enerjisidir. Kütle ve sürat arttıkça artar.',
    'Potansiyel enerji|Çekim: Yüksekten kaynaklanır. Ağırlık ve yükseklik arttıkça artar.\nEsneklik: Gerilen veya sıkışan yay ve lastikte bulunur.']),
'fen-enerji': ('Enerji yok olmaz, yalnızca başka bir türe dönüşür.', [
    'Enerjinin korunumu|Enerji yoktan var olmaz, vardan da yok olmaz. Tür değiştirir.',
    'Düşen top|Potansiyel enerjisi azalır, kinetik enerjisi artar.\nYukarı atılan topta tersi olur.',
    'Sürtünme|Enerjinin bir kısmı ısıya dönüşür. Salıncak bu yüzden yavaşlar.']),
'fen-sindirim': ('Sindirim, besinleri kana geçebilecek kadar küçük parçalara ayırmaktır.', [
    'Besinin yolu|ağız → yutak → yemek borusu → mide → ince bağırsak → kalın bağırsak → anüs',
    'İki tür sindirim|Mekanik: Enzim yok. Çiğneme, midenin çalkalaması.\nKimyasal: Enzimler parçalar.',
    'Nerede başlar?|Karbonhidrat: ağızda.\nProtein: midede.\nYağ: ince bağırsakta.',
    'Yardımcılar ve emilim|Karaciğer safra üretir. Pankreas enzimli öz su üretir.\nBesinler ince bağırsaktaki villuslardan kana geçer.']),
'fen-dolasim': ('Kalp kanı pompalar, damarlar taşır, kan da oksijen ve besini hücrelere götürür.', [
    'Kalp|4 odacığı vardır: üstte 2 kulakçık, altta 2 karıncık.\nSağ tarafta kirli, sol tarafta temiz kan bulunur.',
    'Damarlar|Atardamar: Kalpten götürür.\nToplardamar: Kalbe getirir.\nKılcal damar: Madde alışverişi yapar.',
    'Küçük ve büyük dolaşım|Küçük: kalp ↔ akciğer (kan temizlenir).\nBüyük: kalp ↔ vücut (hücreler beslenir).',
    'Kan ve kan bağışı|Alyuvar oksijen taşır. Akyuvar mikropla savaşır. Kan pulcukları pıhtılaştırır.\nKan fabrikada üretilemez. İhtiyacı olan için tek yol bağıştır.']),
'fen-solunum': ('Solunumla oksijen alır, karbondioksit veririz.', [
    'Havanın yolu|burun → yutak → gırtlak → soluk borusu → bronşlar → bronşçuklar → alveoller',
    'Burun ve alveol|Burun havayı ısıtır, nemlendirir, temizler.\nAlveolde oksijen kana, karbondioksit havaya geçer.',
    'Soluk alma|Diyafram kasılır ve düzleşir. Göğüs genişler, hava girer.',
    'Soluk verme|Diyafram gevşer ve kubbeleşir. Göğüs daralır, hava çıkar.']),
'fen-bosaltim': ('Böbrekler kanı süzer, zararlı atıkları idrarla dışarı atar.', [
    'İdrarın yolu|böbrek → idrar borusu (üreter) → idrar kesesi → idrar kanalı (üretra)',
    'Böbrek ne yapar?|Kanı süzer. Süzen küçük birimlere nefron denir.\nYararlı maddeler geri alınır. Üre, fazla su ve tuz atılır.',
    'Yardımcı organlar|Akciğer: karbondioksit ve su buharı.\nDeri: terle su, tuz ve biraz üre.\nKaraciğer: Amonyağı daha az zararlı üreye çevirir.']),
'fen-organ': ('Sağlıklı alışkanlıklar sistemlerimizi korur, organ bağışı hayat kurtarır.', [
    'Organ bağışı|Kişi hayattayken izin verir, organları ölümünden sonra nakledilir.\nBöbrek ve karaciğerin bir bölümü canlı kişiden de alınabilir.',
    'Hangi organlar?|Kalp, akciğer, karaciğer, böbrek, pankreas.\nBir bağışçı birden çok kişiyi kurtarabilir.',
    'Sistemlerini koru|Sindirim: lifli besin, temizlik.\nDolaşım: hareket, az tuz.\nSolunum: sigaradan uzak durmak.\nBoşaltım: yeterli su.\nYeşilay bağımlılıkla mücadele eder.']),
'sos-kuresel': ('Küreselleşme, ülkelerin birbirine daha çok bağlanmasıdır.', [
    'Küreselleşme|Ulaşım, iletişim ve ticaret geliştikçe ülkeler birbirine yaklaştı.\nOlumlu: Bilgiye ve ürünlere kolay erişim.\nOlumsuz: Yerel kültürlerin zayıflaması, sorunların hızla yayılması.',
    'Küresel sorunlar|Tek ülkenin çözemeyeceği sorunlardır: iklim değişikliği, salgın, açlık, göç, savaş.\nBu yüzden iş birliği gerekir.',
    'Türkiye’nin rolü|TİKA: Kalkınma projeleri yapar.\nKızılay ve AFAD: Afet ve savaş bölgelerine yardım eder.\nTürkiye sığınmacılara ev sahipliği ve ara buluculuk da yapar.']),
'sos-cihan': ('Osmanlı, fethettiği yerde kalıcı olmayı ve halkın gönlünü kazanmayı bildi.', [
    'Küçük beylikten cihan devletine|1299’da kuruldu, üç kıtaya yayıldı.\n1453’te İstanbul’u fethetti.',
    'İskân|Fethedilen yerlere Türkmen aileler yerleştirildi. Fetihler kalıcı oldu.',
    'İstimalet|Halka hoşgörülü davranıldı. Din ve gelenekleri serbest bırakıldı.',
    'Tımar ve gaza|Tımar: Toprak işlenir, hazineden para çıkmadan asker yetişir.\nGaza ve cihat anlayışı fetihleri destekledi.']),
'sos-yenilik': ('Avrupa değişince Osmanlı da orduda, eğitimde ve yönetimde yenilikler yaptı.', [
    'Avrupa’da ne oldu?|Coğrafi Keşifler: Ticaret yolları değişti.\nRönesans ve Reform: Düşünce, sanat ve din değişti.\nSanayi İnkılabı: Makineli üretim başladı.\nFransız İhtilali (1789): Milliyetçilik, eşitlik, özgürlük yayıldı.',
    'Osmanlı ne yaptı?|Lale Devri: İlk Türk matbaası (1727).\nIII. Selim: Nizam-ı Cedit ordusu.\nII. Mahmut: Yeniçeri Ocağı’nı kaldırdı (1826), ilk resmî gazeteyi çıkardı.',
    'Haklar genişledi|1839 Tanzimat Fermanı: Kanun önünde eşitlik.\n1876 Kanun-i Esasi: İlk anayasa.']),
'ing-past': ('Bitmiş olayları Simple Past ile anlatırız: She worked. She went.', [
    'Düzenli ve düzensiz fiiller|Düzenli: -ed alır. work → worked, study → studied.\nDüzensiz: Ezberlenir. go → went, win → won, write → wrote, have → had.',
    'Olumsuz ve soru|“Did” gelir, fiil yalın kalır.\nShe didn’t go. / Did she go?',
    'Hayat hikâyesi|was born (doğdu), grew up (büyüdü), graduated from (mezun oldu)\ngot married (evlendi), died (öldü)\nYılla “in”: in 1990. Günle “on”: on Monday.']),
'ing-animals': ('“Should” ile öneri verir, “because” ile nedenini söyleriz.', [
    'Kelimeler|habitat (yaşam alanı), prey (av), hunt (avlanmak)\nendangered (nesli tehlikede), extinct (nesli tükenmiş)\npoison (zehir), protect (korumak), harm (zarar vermek)',
    'Öneri|should + yalın fiil: We should protect forests.\nshouldn’t + yalın fiil: We shouldn’t hunt animals.',
    'Neden ve sonuç|because + neden: Tigers are endangered because people hunt them.\nso + sonuç: People cut down trees, so animals lose their habitats.']),
'ing-appearance': ('“What does she look like?” görünüşü, “What is she like?” kişiliği sorar.', [
    'Görünüş|tall (uzun), short (kısa), slim (ince), bald (kel), beard (sakal)\ncurly (kıvırcık), straight (düz), wavy (dalgalı), blonde (sarışın)',
    'Kişilik|generous (cömert), selfish (bencil), honest (dürüst), stubborn (inatçı)\npunctual (dakik), outgoing (sosyal), shy (utangaç)\nthoughtful (düşünceli), clumsy (sakar), easygoing (uyumlu)',
    'Karşılaştırma|Kısa sıfat: taller than.\nUzun sıfat: more generous than.\nDüzensiz: good → better, bad → worse.']),
'ing-sports': ('“Play” topla, “go” -ing ile, “do” diğer sporlarla kullanılır.', [
    'Spor türleri|Bireysel: swimming, archery, tennis, running.\nTakım: football, basketball, volleyball.',
    'play, go, do|play tennis\ngo swimming\ndo karate, do gymnastics',
    'Sıklık zarfları|never < rarely / seldom < sometimes < often < usually < always\nFiilden önce: I usually play tennis.\nam, is, are’dan sonra: She is always early.',
    'Kelimeler|beat (yenmek), win (kazanmak), medal (madalya)\nequipment (malzeme), opponent (rakip)']),
'ing-tv': ('Tercihi “prefer A to B” ile söyleriz.', [
    'Program türleri|the news (haberler), documentary (belgesel), series (dizi), sitcom (durum komedisi)\nquiz show (yarışma), cartoon (çizgi film), weather forecast (hava durumu)',
    'Tercih|I prefer documentaries to series. (Belgeseli diziye tercih ederim.)\nWhat do you prefer watching?',
    'Geçmiş ve görüş|I watched a documentary last night.\neducational (eğitici), boring (sıkıcı), exciting (heyecanlı), amusing (eğlenceli)']),
}
