# Kalite

Hız önceliklidir: her denetim her seferinde çalışmaz. Dört basamak vardır.

| Basamak | Ne zaman | Ne çalışır |
|---|---|---|
| 0. Her dosya | Asistan dosyayı yazar yazmaz | Düzenleme kancası: renk, ölçü, `any`, biçimleme, katman, SQL, fonksiyon boyu (milisaniyeler) |
| 1. Her değişiklik | Kayıttan önce | `python vc.py denetle` (saniyeler; kancanın taramasını bütün dosyalarda yineler). Ekran değiştiyse görsel kalite denetimi. |
| 2. Teslim | Ürün sahibine "hazır" denmeden, bir sürüm verilmeden önce | `python vc.py denetle tam`, tarayıcıda uçtan uca deneme |
| 3. Entegrasyon | Kurum şablonuna geçerken | Şablonun kendi kalite kapısı ve yönetilen incelemesi |

## Görsel kalite denetimi (zorunlu)

Değişen her ekran, ürün sahibine gösterilmeden önce gerçek tarayıcıda açılır ve aşağıdaki listeyle kontrol
edilir. Derlemenin geçmesi ekranın doğru göründüğü anlamına gelmez.

**Düzen**
- [ ] Sol kenarlar aynı çizgide; kartlar ve sütunlar hizalı.
- [ ] Boşluklar basamaklardan (4, 8, 12, 18, 24, 36, 56); aynı tür öğeler arasında aynı boşluk.
- [ ] 1440, 1024 ve 760 piksel genişlikte taşma, üst üste binme ve yatay kaydırma yok.
- [ ] Sayılar sağa hizalı ve alt alta; uzun metin kutuyu bozmuyor.

**Yazı ve renk**
- [ ] Yalnız tanımlı yazı boyutları; sayfada tek bir sayfa başlığı.
- [ ] Sabit renk kodu yok; yazı zeminden rahatça okunuyor.
- [ ] Ekranda en fazla bir ana düğme; vurgu rengi az.

**İçerik**
- [ ] Metinler kılavuza uygun ([05](05-metin-ve-dil.md)): tam cümle, terim yok, yarım ifade yok.
- [ ] Bölüm başına en fazla bir açıklama satırı; aynı bilgi iki yerde tekrarlanmıyor.
- [ ] Sayım rakamı gösterge yapılmamış; sayı ve tarihler ortak biçimde.

**Durumlar**
- [ ] Yükleniyor, boş ve hata durumları var ve denendi.
- [ ] Klavyeyle gezilebiliyor; odak çerçevesi görünüyor; tıklanan her şeyin erişilebilir adı var.
- [ ] Değişiklik başka bir ekranda görünen içeriği gizlemedi ya da kaydırmadı.

**Karakter**
- [ ] [04-tasarim.md](04-tasarim.md) içindeki "yapay zekâ işi görünümü" listesinden hiçbiri yok.
- [ ] Ekran `/tasarim` sayfasındaki en yakın örnekle aynı aileden görünüyor.

Projede bu denetimi `/vc-gorsel-denetim` komutu yürütür: ekranları `vc-gorsel-denetci` ajanı açıp denetler,
bulguları ana oturum düzeltir. Sonuç ürün sahibine ekran görüntüsüyle ve bulunan sorunlarla birlikte bildirilir.

## Testler

- Yeni davranış, onu sınayan testle birlikte gelir: iş kuralı, yetki denetimi, hata durumu.
- Güven gerektiren sınırlar gerçek parçayla sınanır: gerçek PostgreSQL, gerçek HTTP uygulaması.
- Hata düzeltmesi, düzeltme olmadan kalan bir test içerir.
- Çatının kendi davranışı için test yazılmaz. Geçmeyen test zayıflatılmaz, atlanmaz, silinmez.

## Teslimden önce

- `python vc.py denetle tam` geçer.
- Değişiklikleri `vc-inceleyici` ajanı yazandan bağımsız olarak, gereksinim belgesine ve bu standarda göre
  inceler. Önemli bulgu düzeltilmeden "hazır" denmez.
- Ana akış gerçek tarayıcıda, gerçek girişle baştan sona denenir. Kalıcı senaryo `e2e/<alan>/` altına
  yazılır (`/vc-akis-testi`); her sayfa için ayrı senaryo zorunlu değildir, ana akışlar yeterlidir. Kurum
  şablonunun kalite kapısı her alanın senaryosunu arar; senaryosu olmayan alan geçişte eksik sayılır.
- Kaldırılan bir öğe varsa bütün sayfalarda ve API yanıtlarında tarandığı doğrulanır.

## Sonucu bildirme

- İlk cümle sonucu söyler.
- Çalıştırılan denetim ve görülen sayılar yazılır ("42 testin 42'si geçti"). Çalıştırılmayan şey için
  sayı uydurulmaz; çalıştırılmadığı söylenir.
- Düzeltilmeyen kusur, denenemeyen durum ve ürün sahibinin karar vermesi gereken nokta açıkça yazılır.
