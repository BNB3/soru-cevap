# MEB'in 7. sınıf bursluluk sınavları (A kitapçığı). Soru metinleri burada YOKTUR: kitapçıkların hakları MEB'dedir,
# uygulama resmî PDF'e bağlantı verir. Burada yalnızca cevap anahtarı ve soruların bu yılki konularla eşleşmesi durur.
# Konu satırlarında "-": bu yılın konusu değil (Din Kültürü soruları aşağıdaki DIN tablosundadır). "tam*3": art arda 3 soru.
# Cevap anahtarları resmî PDF'lerin son sayfasından programla alındı. Konu eşleştirmesi elle yapıldı.
O = 'https://odsgm.meb.gov.tr/meb_iys_dosyalar/'
DERS = [('Türkçe', 'tur-'), ('Matematik', 'mat-'), ('Fen Bilimleri', 'fen-'), ('Sosyal Bilgiler', 'sos-')]
# (yıl, tarih, dakika, adres, [dört dersin cevap anahtarı], [dört dersin konuları])
HAM = [
    (2025, '27 Nisan 2025', 100, O + '2025_04/28174101_7_sinif_a_25.pdf',
     ['DACABADDCBDBCCABBCDC', 'BDCDACADCABDABCDCBDA', 'ADCABCDCBBBACCCDBADB', 'DBCBACACDABDACDBBADC'],
     [
      'kelime kelime hikaye - anlam sanat cikarim anlatim yorum cikarim anlam - sanat - ek - cikarim cikarim - cikarim',
      'tam - tam tam ondalik ondalik rasyonel*4 cebir denklem denklem cebir oranti denklem oran oran yuzde yuzde',
      'uzay uzay yildiz yildiz - is enerji - - kirilma atom periyodik element cozunme ayirma karisim -*4',
      'iletisim iletisim cihan iletisim cihan yenilik yenilik -*6 yenilik - cihan -*4',
     ]),
    (2024, '21 Nisan 2024', 100, O + '2024_04/22174119_7_sinif_a_24.pdf',
     ['ADBACCBDCABADADBCBBC', 'CBADADCCBBDCACBDADBC', 'DDABCCABDCBBADCBABDC', 'ABCDDCBADABCDCABABCA'],
     [
      'kelime kelime sanat - sanat cikarim baglanti kelime yorum siir cikarim - anlam ek ek - cikarim cikarim noktalama cikarim',
      'tam - - tam tam sirala rasyonel*4 cebir cebir denklem denklem denklem oranti oran - yuzde cebir',
      'yildiz uzay yildiz uzay is - enerji - - - atom periyodik element karisim cozunme ayirma -*4',
      'iletisim*3 cihan*4 yenilik kultur -*4 yenilik kalkinma - -*4',
     ]),
    (2023, '3 Eylül 2023', 120, O + '2023_09/04171811_7_SINIF_YOKBS.pdf',
     ['CBCADADBCBDCDADACABDBABCC', 'ABBDADACDDCDCCACBBADCACDB', 'CDABCABCDBADCBDDACBACBBDA', 'CDBABDCAADBCDDACBBCACDBAB'],
     [
      'kelime cikarim kelime anlam baglanti sanat kelime anahtar cikarim*3 sanat yorum hikaye cikarim kelime yorum cikarim cikarim - cikarim ek ek cikarim cikarim',
      'tam*5 - tam - ondalik ondalik tam sirala ondalik rasyonel*6 cebir*3 denklem cebir denklem',
      'uzay uzay yildiz*3 uzay is - - is is is enerji atom element element periyodik cozunme karisim -*6',
      'iletisim iletisim kultur iletisim*4 - cihan*6 yenilik yenilik -*9',
     ]),
    (2022, '4 Eylül 2022', 120, O + '2022_09/05173504_7_SINIF_A.pdf',
     ['DABDCDBCCAACBACCBDACCDBBD', 'DABDCCAADBDAACDBCBADCBBDC', 'BADBACABDABCABDBCDBCADBCD', 'CACBBDADBCADBCDADBACABDAC'],
     [
      'kelime cikarim kelime anlam baglanti sanat kelime anahtar cikarim - cikarim - cikarim hikaye cikarim anlatim yorum cikarim sayi noktalama zarf ek - cikarim cikarim',
      'tam*3 - tam - sirala rasyonel sirala rasyonel rasyonel cebir cebir denklem denklem - oranti oranti oran yuzde yuzde - - yamuk dilim',
      'uzay uzay yildiz - is is -*4 kirilma mercek - - atom element cozunme ayirma periyodik -*6',
      'iletisim*3 - cihan cihan yenilik kultur -*7 kalkinma gelecek - - kuresel -*5',
     ]),
    (2021, '5 Eylül 2021', 120, O + '2021_09/08165645_7_SINIF_A.pdf',
     ['CBAACBCDADCDCABACDABDBCBB', 'CBDCCACDDABDCDBABACBBACBA', 'DBCDCBCBACCAADABDDBABDACD', 'BDCCDABDACBAADBCBADCCBBAD'],
     [
      'kelime*3 yorum yorum cikarim baglanti baglanti sanat cikarim*5 - anlam cikarim cikarim - hikaye - cikarim anlam cikarim cikarim',
      'tam - tam*3 ondalik oranti rasyonel sirala rasyonel rasyonel cebir cebir denklem denklem oran oranti - oran yuzde yuzde - - yamuk dilim',
      'uzay*3 yildiz - is*3 enerji -*4 mercek - atom element*3 cozunme ayirma dolasim -*3',
      'iletisim*3 - cihan yenilik*4 -*7 yenilik cihan yenilik demokrasi -*5',
     ]),
    (2020, '5 Eylül 2020', 120, O + '2020_09/08170551_7_SINIF_A_C.pdf',
     ['ADBDDCBCBAADDADDCADABCCCD', 'CDCBDABCDDAADBDCABACABCCB', 'DBACDCDBCBAABCABACBADBADD', 'BCCDBADBACBCBDADDBCADABAC'],
     [
      'cikarim*4 baglanti cikarim cikarim baglanti cikarim baglanti cikarim anlam anlatim kelime kelime yorum kelime kelime sanat hikaye zarf - zarf ek cikarim',
      'tam*4 - tam tam - ondalik sirala ondalik rasyonel*6 cebir cebir denklem*6',
      'uzay*3 yildiz yildiz - is enerji is is enerji is is atom element periyodik*3 -*7',
      'iletisim*6 cihan cihan yenilik cihan kultur yenilik -*13',
     ]),
    (2019, '2 Haziran 2019', 120, O + '2019_06/10205924_7_SINIF_A.pdf',
     ['DCBACBBADDCABBDBACCBADACB', 'ADBDCDACABACDCABCBDBBACAD', 'CABCBABCACACDCBBDDDABDCDA', 'CDBBCDAABADBBCBCDBCDABADC'],
     [
      'kelime*3 sanat yorum cikarim anlam anlam anlatim cikarim*4 baglanti anlam hikaye - - isaret ek - zarf - - cikarim',
      'tam tam tam sirala ondalik sirala rasyonel*3 denklem cebir - cebir denklem oran oranti oranti yuzde yuzde -*3 dilim daire veri',
      'uzay yildiz yildiz - is enerji -*3 kirilma mercek atom periyodik element karisim ayirma cozunme surdur -*7',
      'iletisim iletisim - cihan cihan yenilik yenilik -*6 yenilik cihan yenilik - demokrasi nitelik - -*5',
     ]),
    (2018, '3 Haziran 2018', 120, O + '2018_06/05142454_7_SINIF_A.pdf',
     ['CADBCDBADCDBAADCBDBAACDCB', 'CBDCDADBABCACABACDCDDCBAA', 'CBACCDAABCBDCABCBDBAACDBD', 'BACDADBCABCDDACBCDABACDBC'],
     [
      'yorum cikarim kelime kelime anlam sanat kelime anlam dusunce cikarim - cikarim yorum cikarim - cikarim*3 - istek olumsuz - zarf - -',
      '- tam rasyonel rasyonel sirala rasyonel rasyonel denklem denklem oran cebir - yuzde yuzde - dilim veri oran veri -*3 yansima - -',
      '-*3 enerji -*5 yildiz - element atom element ayirma cozunme surdur - sindirim bosaltim -*3 besin -',
      '-*3 cihan cihan kultur yenilik cihan -*5 iletisim iletisim nitelik - - kultur -*6',
     ]),
    (2017, '10 Haziran 2017', 120, O + '2017_06/12165251_7_SINIF_A.pdf',
     ['CACBDBDDCABCBDCBCBDBCDAAA', 'DACDACABBDCDABDBCBBCCBDCA', 'BDCCBDCBBADBCADCACDABAABD', 'BCBDCADBDBADADABCCADBCADB'],
     [
      'kelime*5 yorum sanat anlam yorum anlatim anahtar cikarim - cikarim cikarim - cikarim dusunce hikaye - - noktalama zarf ek -',
      'tam ondalik - tam sirala yansima denklem - denklem - - oran denklem yuzde rasyonel yuzde - - dilim veri veri oran -*3',
      '- - is -*4 enerji - yildiz atom - element karisim cozunme ayirma - surdur sindirim -*3 organ - -',
      '- - cihan cihan cihan yenilik yenilik -*11 iletisim -*6',
     ]),
    (2016, '21 Mayıs 2016', 120, O + '2016_05/25015919_7_sinif_a.pdf',
     ['CCDBBDACDADCCBADBCADDABDC', 'ADCBBDCADABBCCDACBBADACBD', 'CDCDCBBDADDABCABBABCACBDB', 'CDCDBCBADACABBCADBDCCDACB'],
     [
      'kelime kelime - kelime kelime anlatim anlam kelime yorum - baglanti yorum cikarim cikarim sanat dusunce cikarim anlatim cikarim anahtar zarf - - - noktalama',
      'tam veri tam - rasyonel*3 denklem - - denklem oran - yuzde yuzde - - yamuk dilim daire oran rasyonel - veri -',
      '- - enerji -*5 karisim element ayirma element cozunme periyodik - atom surdur - sindirim sindirim -*5',
      '- - yenilik yenilik cihan yenilik cihan yenilik -*5 yenilik - iletisim - yenilik - demokrasi -*5',
     ]),
    (2015, '13 Haziran 2015', 120, O + '2015_06/16091404_7_sinif_a.pdf',
     ['BBADDDABCBADBCDCDBCCADCDA', 'CDADBCBACBCBADDADCDBDBCAA', 'ADCBCDADCAABABBDBDBBCCCAD', 'BDCACDBDBACBDBACBACBADBCC'],
     [
      'kelime*4 anlam yorum anlam anlam kelime sanat dusunce - cikarim yorum zaman sanat cikarim*3 - ek -*4',
      'tam tam sirala rasyonel oran yuzde - - - gorunum -*3 rasyonel dilim - - olasilik - veri - cebir denklem - dilim',
      '- is - elektriklenme -*3 kirilma mercek yildiz - - element - - - element -*3 bosaltim sindirim besin - -',
      'cihan - iletisim*3 - yenilik cihan kultur - kultur - - yenilik cihan -*3 yenilik -*6',
     ]),
    (2014, '22 Haziran 2014', 120, 'https://www.meb.gov.tr/meb_iys_dosyalar/2014_06/burssinav2014/7_SINIF_A.pdf',
     ['BCDBDADCCBADBACACDBCDAACB', 'BCDADACCDABDBCCBDABCACDAB', 'DCBAABCABDCCDBABDCDADBCAA', 'BCABBADABDDCCACABDCABCBDC'],
     [
      'kelime*3 cikarim anlatim cikarim cikarim hikaye cikarim anlam cikarim - cikarim sanat cikarim kavram cikarim*4 - - ek - -',
      'tam rasyonel oranti - - olasilik - daire cebir gorunum - veri -*4 veri - rasyonel - rasyonel oran denklem - -',
      '- - is elektriklenme -*5 uzay uzay periyodik atom atom - karisim - sindirim - - bosaltim - - besin -',
      'iletisim iletisim - cihan - cihan cihan kultur - - yenilik yenilik cihan kultur -*5 gelecek -*5',
     ]),
]


# Sosyal Bilgiler testinin sonundaki Din Kültürü sorularından bu yılki konularla eşleşenler: yıl -> {soru no: konu}
DIN = {
    2014: {22: 'ahiret'}, 2015: {24: 'ahiret', 25: 'melek'}, 2016: {21: 'melek'}, 2017: {24: 'melek', 25: 'yorum'},
    2018: {21: 'melek', 22: 'ahiret'}, 2019: {21: 'melek', 22: 'ahiret', 23: 'hac'}, 2020: {21: 'ahiret', 22: 'hac', 23: 'hac', 24: 'melek'},
    2021: {21: 'melek', 24: 'yorum', 25: 'hac'}, 2022: {21: 'ahiret', 22: 'hac', 25: 'yorum'},
    2023: {21: 'melek', 22: 'melek', 23: 'ahiret', 24: 'hac', 25: 'kurban'}, 2024: {18: 'hac', 19: 'ahiret'}, 2025: {17: 'melek', 18: 'hac'},
}


def _din(yil, sos):
    for no, ad in DIN[yil].items():
        assert sos[no - 1] is None, (yil, no)
        sos[no - 1] = 'din-' + ad
    return sos


def _ac(satir, on):
    out = []
    for x in satir.split():
        ad, _, n = x.partition('*')
        out += [None if ad == '-' else on + ad] * int(n or 1)
    return out


SINAV = [(f'cikmis-{y}', f'{y} Bursluluk Sınavı', f'{tarih}. {sum(map(len, anahtar))} soru, {dk} dakika.', url, dk,
          {d: (a, _din(y, _ac(k, on)) if on == 'sos-' else _ac(k, on)) for (d, on), a, k in zip(DERS, anahtar, konu)}) for y, tarih, dk, url, anahtar, konu in HAM]
