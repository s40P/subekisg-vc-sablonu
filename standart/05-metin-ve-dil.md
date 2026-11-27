# Metin ve dil

Ekranda görünen her yazının kuralları. Ekran dili Türkçedir.

## Okura göre iki dil

| | Yönetici dili | İş dili |
|---|---|---|
| Kategori | Analiz ve rapor sitesi, dashboard | Süreç takip platformu, operasyonel yönetim uygulaması |
| Okur | Sonuca bakan, karar veren kişi | İşi her gün yapan kişi |
| Terim | Teknik ve istatistik terimi yok; sade adı kullanılır | İşin kendi terimleri serbest (ör. "onaya sun", "iade") |
| Cümle | Tam cümle; bulgu söyler | Kısa; etiket ve komut ağırlıklı |
| Hesap yöntemi | Yalnız "?" ipucunda | Gerekiyorsa alanın yardım satırında |

Bir proje iki tür ekran içeriyorsa her ekran kendi okurunun diliyle yazılır.

## Ortak kurallar

- **Yazılım terimi yok.** "Veri hattı", "pipeline", "endpoint", "cache", "dashboard", "notebook" ekrana yazılmaz.
  Karşılığı: hesaplama, sayfa, kayıt, güncelleme.
- **Başlık bulgu ya da konu söyler.** "Özet: şubeler" gibi iki noktalı yarım başlık kullanılmaz.
- **Çip ve etiket kendi başına okunur.** "443 şube işlem yaptı" doğru; "443 · şube" yanlış.
- **Çarpan yerine yüzde.** "×1,36" yerine "+%36"; iki katın üstü "3,2 kat".
- **İstatistik terimi sade adla.** "P95" yerine "yoğun gün"; tanımı ipucunda durur.
- **Sayım bulgu değildir.** "15 olay" yerine o olayların ne söylediği yazılır.
- **Dosya yolu, tablo adı, hata kodu ekrana çıkmaz.** Yönetim ekranında gerekiyorsa ürün sahibine sorulur.
- **Uydurma veriden çıkan rakam metne yazılmaz.** Geliştirme verisindeki şube adı ve tutar gerçek bulgu
  değildir; sabit metne, örnek cümleye ya da yardım yazısına konmaz.

## Sayı ve tarih

Hepsi `src/lib/format.ts` ile yazılır; sayfada elle biçimleme yapılmaz.

| Tür | Örnek |
|---|---|
| Sayı | 1.234.568 |
| Kısaltılmış tutar | 1,23 Mr TL · 45,6 Mn TL · 12 bin |
| Yüzde | %12,4 · +%5 · −%3,3 (eksi işareti gerçek eksi karakteri) |
| Tarih | 31.08.2026 |
| Tarih ve saat | 15.01.2026 10:42 (saat yoksa yalnız gün; boş saat yazılmaz) |
| Ay | Ağu 2026 |
| Eksik değer | – |

## Durum ve hata iletileri

Her ileti iki şeyi söyler: ne oldu, kullanıcı ne yapabilir.

- Boş durum: "Seçtiğiniz dönemde kayıt yok. Dönemi genişletmeyi deneyin."
- Hata: "Bu bölüm yüklenemedi. Biraz sonra yeniden deneyin."
- Doğrulama: "Tutarı 12.500,00 biçiminde yazın."
- Başarı: "Kayıt 2026-00417 kaydedildi."

Suçlayıcı dil ("geçersiz giriş yaptınız"), belirsiz ileti ("bir hata oluştu") ve sunucudan gelen ham hata
metni kullanılmaz. Arka uç kararlı bir hata kodu döndürür; ekran bu kodu kendi iletisine çevirir.

## Metin değiştirme

- Tek bir cümle düzeltmesi doğrudan yapılır.
- **Toplu değişiklik** (tarama, çeviri kokan ifadeleri düzeltme, terim değiştirme) uygulanmadan önce
  önce/sonra listesi olarak ürün sahibine sunulur; onaydan sonra uygulanır.
- Bir terim değiştiğinde ya da kaldırıldığında kullanıldığı bütün ekranlar, çipler, ipuçları ve indirilen
  dosyaların başlıkları taranır.

## Katalog

Giriş, ana sayfa, yetkisiz erişim ve bulunamadı ekranları ile ortak parçaların metinleri
`src/locales/tr.json` kataloğundadır. Tek dilli projede sayfaya özgü metin doğrudan Türkçe yazılabilir.
İkinci dil eklenecekse bütün metin kataloğa taşınır; bu yüzden cümleler parça birleştirerek kurulmaz.
