# Proje kategorileri

Dört kategori kılavuzu, sık karşılaşılan proje türleri için hazır yerleşim, ekran dili ve ilk gün listesi
sunar. Kılavuzlar **yol göstericidir, sınır değildir**: proje bir kılavuza uyuyorsa ondan, birkaçından parça
taşıyorsa hepsinden yararlanır; hiçbirine uymuyorsa serbest kurulur. Projenin kapsamı bir kategoriye sığdırmak
için daraltılmaz.

Proje kurulurken dört kılavuz da projenin `docs/kilavuz/` klasörüne kopyalanır; `docs/kilavuz/kategori.md`
bu projenin hangilerinden yararlandığını ve kılavuzlarda karşılığı olmayan ekranların nasıl kurulacağını söyler.

| | Kategori | Bir cümleyle | Okur |
|---|---|---|---|
| 1 | [Analiz ve rapor sitesi](1-analiz-rapor.md) | Bir konuyu derinlemesine inceler; bulgu ve aksiyon önerisi sunar. Rapor gibi okunur. | Karar veren yönetici |
| 2 | [Dashboard](2-dashboard.md) | Veriyi sürekli izlemek, gösterge takibi, tahmin ve strateji için. Filtre ve grafik ağırlıklı. | Yönetici ve analist |
| 3 | [Süreç takip platformu](3-surec-takip.md) | Adım adım ilerleyen bir işi izler: durum, sorumlu, aşama, bildirim. | İşi yürüten ve onaylayan kişiler |
| 4 | [Operasyonel yönetim uygulaması](4-operasyonel-yonetim.md) | Günlük işin içinden yapıldığı araç: kayıt girilir, bildirim gider, başka sistemlere bağlanır. | İşi her gün yapan kişi |

## Kılavuz seçme

Asistan proje görüşmesinde yararlanılacak kılavuzları gerekçesiyle önerir ve onaylatır. Yol gösteren sorular:

1. **Kullanıcı ekrana ne için geliyor?**
   Okumak ve sonuç çıkarmak için → 1. İzlemek ve karşılaştırmak için → 2.
   Bir işin nerede kaldığını görmek ve ilerletmek için → 3. Kayıt girmek ve iş yapmak için → 4.
2. **İçerik ne sıklıkla değişiyor?**
   Bir kez hazırlanıp okunuyor → 1. Veri geldikçe yenileniyor → 2. Her işlemle değişiyor → 3 ya da 4.
3. **Kullanıcı veri giriyor mu?**
   Hayır → 1 ya da 2. Evet, bir akışın adımı olarak → 3. Evet, işin kendisi olarak → 4.
4. **Başka sisteme yazıyor ya da bildirim gönderiyor mu?** Evet → 3 ya da 4.

## Birden çok kılavuz ya da hiçbiri

- **Karma proje** (örneğin içinde rapor sayfası olan bir pano): her ekran kendine en yakın kılavuzun yerleşimi
  ve diliyle kurulur. Hangi ekranın hangi kılavuzdan yararlandığı `docs/kilavuz/kategori.md` dosyasına yazılır.
- **Hiçbirine uymayan proje** (`serbest`): ekranlar ortak standartla (`standart/04-tasarim.md`,
  `standart/05-metin-ve-dil.md`) ve görüşmenin kararlarıyla kurulur; kılavuzların uygun düşen kuralları
  (örneğin süreç takipteki "her geçiş kayda geçer") yine kullanılabilir.
- Kılavuzda olmayan bir ekran ya da yetenek istenmesi sorun değildir; nasıl kurulacağı ürün sahibiyle
  kararlaştırılır ve `docs/kilavuz/kategori.md` dosyasına yazılır.

## Kategoriler arasında ortak olan

Belirteçler, ortak parçalar, sayı ve tarih biçimi, kalite denetimi, kayıt düzeni ve teknoloji bütün projelerde
aynıdır (`standart/` klasörü). Kılavuzlar yalnız farkları anlatır.
