# Kategori 2 — Dashboard

Veriyi sürekli izlemek, gösterge takibi, tahmin ve strateji için kullanılır. Filtre ve grafik ağırlıklıdır.
Örnek ekran: `/tasarim` → **Pano**. İlk projemiz (nakit işlemler panosu) bu kategoridedir.

## Okur ve dil

Okur yönetici ve analisttir; sayfaya tekrar tekrar gelir, hızlı okumak ister. **Yönetici dili** kullanılır:
teknik ve istatistik terimi ekranda sade adıyla geçer ("yoğun gün"), hesap yöntemi "?" ipucunda durur.
Ekranda "dashboard" yerine "pano" denir.

## Yerleşim

- `Kabuk`: solda menü, sağda içerik. Menü gruplara ayrılır: **Genel bakış** (yöneticinin baktığı özet sayfalar),
  **İnceleme** (ayrıntı ve karşılaştırma), **Yönetim** (veri, kullanıcılar). Yeni analiz Genel bakışa değil
  İnceleme grubuna eklenir.
- Sayfa sırası:
  1. `SayfaBasligi` — başlık, tek satır açıklama, sağda indirme.
  2. Filtre satırı — dönem, bölge, ölçü. Seçim adres çubuğunda tutulur; sayfa yenilenince kaybolmaz.
  3. Gösterge satırı — en fazla dört `Kpi`.
  4. Bölümler — her biri bir soruya cevap verir; grafik ve tablo kartları.
- Gösterge değişimi yüzdeyle yazılır; artışın iyi mi kötü mü olduğu (`iyiYon`) göstergeye göre verilir.

## Zorunlu parçalar

- Her grafik kartında **tablo görünümü ve indirme** (Excel ve CSV). İndirme her zaman tam listeyi verir.
- Uzun tablo ilk 10 satır + "Tümünü göster".
- Her veri bölümünün yükleniyor, boş ve hata durumu.
- Verinin **hangi tarihe kadar** olduğu ve son güncelleme zamanı ekranda görünür.
- Açıklanması gereken her terim için ipucu: ad, sade açıklama, nasıl hesaplandığı.

## Veri ve arka uç

- Kalıp: **yükle → hesapla → sun.** Veri yönetim sayfasından yüklenir; hesaplama arka uçta çalışır ve
  hazır sonuç tablolarını PostgreSQL'e yazar; sayfalar hazır sonucu okur.
- Büyük veride analiz için DuckDB ve pandas kullanılabilir; kalıcı kayıt yine PostgreSQL'dedir.
- Hesaplama uzun sürer: arka planda çalışır, ilerlemesi ve sonucu (başarılı ya da neden başarısız) ekranda
  görünür. Hesaplama sürerken eski sonuç gösterilmeye devam eder.
- Her hesaplama bir sürüm üretir; yarım kalan hesaplama görünen sonucu bozmaz.
- Eşikler ve katsayılar kodun içine dağılmaz; tek bir parametre dosyasında durur.
- Grafik kitaplığı ECharts'tır ve renkleri belirteçlerden okur ([04](../standart/04-tasarim.md)).

## Giriş ve yetki

En az iki rol: **izleyici** (yalnız okur) ve **veri yöneticisi** (veri yükler, hesaplama başlatır).
İzleyicinin göremeyeceği sayfa menüde görünmez ve ucu arka uçta da kapalıdır.

## Kaçınılacaklar

- Sayım rakamını gösterge yapmak ("18 bölge").
- Grafiği katlanır bölüme saklamak; her grafiğe paragraf yazmak.
- Çarpan ("×1,36") ve ham istatistik terimi ("P95").
- Sadeleştirirken kartları ve ayrıntıyı silmek: sade, metnin azalmasıdır.
- Ürün sahibinin kapsam dışı bıraktığı analizi yeniden önermek.

## İlk gün

- [ ] Genel bakışın cevaplayacağı üç–beş soru yazıldı.
- [ ] Menü grupları ve ilk sayfalar belirlendi.
- [ ] Veri kararı verildi; uydurma veri kullanılacaksa üretici araç planlandı.
- [ ] Roller belirlendi (izleyici, veri yöneticisi).
- [ ] ECharts `docs/bagimliliklar.md` dosyasına yazıldı.
