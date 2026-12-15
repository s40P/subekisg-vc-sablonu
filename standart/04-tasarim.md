# Tasarım

Ekranların ortak dili. Amaç: projeler yan yana konduğunda aynı ekibin işi olduğu anlaşılsın; her ekran sade,
okunaklı ve özenli dursun.

Canlı örnekler: proje açıkken `http://localhost:8080/tasarim` (yalnız geliştirme kipinde). Yeni ekran
tasarlamadan önce oradaki en yakın örneğe bakılır.

## Karakter

- **Sakin renk.** Açık zemin, yüzey ve koyu yazı; kimlik rengi az kullanılır. Renkleri temanın belirler
  (aşağıda "Temalar").
- **Kimlik rengi arayüzündür.** Menü, seçili öğe ve ana düğme içindir. Veri serileri ayrı renklerle
  (`--s1` … `--s8`) çizilir.
- **Başlık serif, metin sans.** Başlıklar kitap yazısıyla, metin ve sayılar sistem yazısıyla yazılır. Dışarıdan
  yazı tipi indirilmez; kurum ağında çalışmaz.
- **Sakin yüzey.** İnce çizgi, hafif gölge, 14 piksel köşe. Süs yoktur.

Tema değişir; düzen, yazı ve boşluk değişmez. Bu yüzden renkler ayrı dosyadadır.

## Belirteçler

Sabit renk kodu, yazı boyutu ya da boşluk değeri sayfaya yazılmaz; belirteç kullanılır.

| Dosya | İçerik |
|---|---|
| `src/tasarim/renk.css` | Zemin, yüzey, yazı, çizgi, kimlik, durum ve veri renkleri; ana tema ve yan temalar (`python vc.py tema` yazar) |
| `src/tasarim/olcu.css` | Yazı aileleri ve boyutları, boşluk basamakları, köşe, gölge, hareket |
| `src/tasarim/temel.css` | Sıfırlama, başlıklar, bağlantı, odak çerçevesi |
| `src/tasarim/bilesen.css` | Ortak parçaların biçimi |

Statik sayfa projesinde aynı dosyalar `css/` altındadır ve sınıf adları aynıdır.

Boşluk yalnız yedi basamaktan seçilir: 4, 8, 12, 18, 24, 36, 56 piksel (`--b1` … `--b7`). Yeni bir değer
gerekiyorsa önce belirteç olarak eklenir; ürün sahibine sorulur.

## Temalar

Temalar `docs/temalar/` altındadır; her tema aynı belirteçlerin bir değer takımıdır. Bugünkü temalar:

| Tema | Karakter |
|---|---|
| Orman | Saman zemin, koyu yeşil kimlik; varsayılan |
| Lacivert | Soğuk gri zemin, lacivert kimlik |
| Grafit | Nötr gri zemin, petrol yeşili kimlik |
| Kurum | Kurumun yeşili (#399624); yazı ve düğmede koyu tonu |
| Gece | Koyu tema |

- **Kurulumda seçilir.** Asistan temaları tarayıcıda aynı örnek ekran üzerinde yan yana gösterir
  (`python vc.py tema onizle`) ve kullanıcıya hangisini istediğini sorar. Seçilen tema **ana tema** olur:
  `renk.css` içindeki `:root` bloğuna yazılır.
- **Yan tema isteğe bağlıdır.** Kullanıcı başka temaları da isterse onlar `[data-tema="<ad>"]` blokları olarak
  eklenir ve kenar çubuğunun altında (rapor yerleşiminde başlıkta) `TemaSecici` belirir. Yan tema yoksa seçici
  görünmez. Seçilmeyen tema projeye girmez.
- **Sonradan değiştirmek tek komuttur:** `python vc.py tema sec <ana> [yan,yan]`. Sayfalar ve parçalar renk
  adı değil belirteç kullandığı için başka dosya değişmez. Değişiklik `docs/kararlar.md` "Görünüm" satırına
  yazılır.
- **Yeni tema** `docs/temalar/` altına aynı biçimde bir dosya olarak eklenir (başta `/* Tema: Ad` yorumu ve
  `:root` bloğu) ve seçilir. Bütün belirteçler doldurulur; yazı renkleri zemine en az 4,5:1, çizgi ve veri
  renkleri en az 3:1 karşıtlık taşır. Yeni renk takımı kullanıcıya sorulur; taslağa eklenecek tema taslağın
  `temalar/` klasörüne konur.

## Ortak parçalar

`src/components/ui/` altındadır. Aynı işi gören ikinci bir parça yazılmaz; eksik varsa buraya eklenir.

| Parça | Ne için |
|---|---|
| `Kabuk` | Kenar çubuklu uygulama yerleşimi |
| `RaporKabugu`, `RaporBolum` | Okuma sütunlu rapor yerleşimi |
| `SayfaBasligi`, `Bolum` | Sayfa ve bölüm başlığı, tek satır açıklama |
| `Kart` | İçerik kutusu: başlık, açıklama, işlem, not |
| `Kpi` | Tek gösterge: değer ve değişim |
| `BilgiCipleri` | Paragraftan çıkarılan rakamlar için kısa cümleler |
| `Tablo` | Sıralanabilir tablo; ilk 10 satır, kalanı "Tümünü göster" |
| `CubukListesi` | Az sayıda kalemin sıralı karşılaştırması |
| `Dugme`, `Alan` | Düğme ve form alanı (etiket, yardım, hata) |
| `Rozet`, `Asamalar`, `ZamanCizgisi` | Durum, aşama ve geçmiş |
| `Yukleniyor`, `BosDurum`, `HataDurumu`, `Uyari` | Durumlar ve bilgi şeridi |
| `Ipucu` | "?" işaretiyle açılan açıklama |
| `TemaSecici` | Ana tema ile yan temalar arasında geçiş; yalnız yan tema varsa görünür |
| `Belir` | Ekrana girince yumuşak görünme |
| `Bulgu`, `Oneri` | Rapor bulgusu ve aksiyon önerisi |

Sayı ve tarih her zaman `src/lib/format.ts` ile yazılır.

## Sayfa kuralları

- **Sade = yapı aynı, fazlalık az.** Sadeleştirirken metin azalır; kart, grafik ve ayrıntı silinmez.
- Bölüm ya da grafik başına **en fazla bir kısa açıklama satırı**. Paragraftaki rakamlar çiplere taşınır.
- **Grafik katlanır bölüme konmaz**; sayfada görünür durur.
- Uzun tablo **ilk 10 satır + "Tümünü göster"**; indirme her zaman tam listeyi verir.
- **Sayım rakamı gösterge olmaz.** "18 bölge" bir bulgu değildir; başlığa karar verdiren bilgi konur.
- Bir ekranda **en fazla bir ana düğme**.
- Her veri bölümünün **yükleniyor, boş ve hata** durumu vardır.
- Geniş ekranda içerik ortalanır; dar ekranda tek sütuna iner. Sabit piksel konumu kullanılmaz.
- İç veritabanı kimliği kullanıcıya yazdırılmaz; ilişki aranabilir bir seçimle kurulur.

## Grafik

- Kitaplık ECharts'tır; renkleri belirteçlerden okur. Sabit renk verilmez.
- Tek seri `--s1`; karşılaştırmada `--s1` ve `--s2`. Sıralı büyüklük `--seq-1` … `--seq-7`.
  Artı ve eksi `--pos` / `--neg`. Sarı ve turuncu veri rengi olarak kullanılmaz (uyarı rengiyle karışır).
- Her grafiğin tablo görünümü ve indirme seçeneği vardır.
- Eksen etiketi kısaltılmış sayıyla yazılır (2,5 Mr); çarpan (×1,36) yerine yüzde değişim (+%36) gösterilir.
- Az kalemli kıyas için grafik yerine `CubukListesi` yeter.

## Hareket

Hareket azdır ve bilgi taşır: ekrana girince belirme, sayı ve çizgi animasyonu. Süre 140–240 ms. Kullanıcı
işletim sisteminde hareketi azaltmışsa animasyon oynamaz. İçerik animasyon yüzünden hiçbir koşulda gizli
kalmaz; kapsayıcıya içeriği kesen `overflow: hidden` konmaz.

## "Yapay zekâ işi" görünümünden kaçınma

Aşağıdakiler hazır kalıp izlenimi verir; kullanılmaz:

- Mor-mavi renk geçişleri, renkli parlama, buzlu cam yüzeyler.
- Düğme, başlık ya da menüde emoji; her kartın başında süs simgesi.
- Her şeyin ortalandığı sayfa; dev "karşılama" başlığı; üç simgeli özellik kutusu.
- Her öğede gölge, kalın çerçeve ve büyük köşe yuvarlaması bir arada.
- Aynı ekranda dörtten fazla vurgu rengi; anlamsız renkli rozetler.
- "Güçlü içgörüler", "akıllı analiz" gibi pazarlama dili; ünlemli başlık.
- "Özet: …" biçiminde iki noktalı yarım başlık; "443 · şube" gibi yarım ifade.
- Yer tutucu metin ve uydurma rakam (gerçek sanılır).
- Aynı bilginin hem başlıkta hem açıklamada hem çipte tekrarı.

## Kategoriye göre fark

Bütün projeler aynı belirteçleri ve parçaları kullanır; yerleşim ekranın işine göre değişir. Rapor okuma
sütunuyla, pano kart ızgarasıyla, süreç takip aşama ve geçmişle, operasyon uygulaması yoğun form ve tabloyla
kurulur. Bir proje birden çok yerleşimi taşıyabilir; her ekran kendi işine en yakın yerleşimle kurulur, birinin
yerleşimi ötekine zorla benzetilmez. Hangi ekranın neye dayandığı projenin `docs/kilavuz/kategori.md`
dosyasındadır.
