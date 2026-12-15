# Açık kararlar ve eksikler

Taslakta henüz verilmemiş kararlar, yapılmamış işler ve denenmemiş kısımlar. Bir madde
kapandığında buradan silinir ve sonucu ilgili belgeye işlenir.

## Verilen kararlar

| Konu | Karar |
|---|---|
| Şablonla ilişki | Proje şablonla aynı yapıda gelişir; şablona doğrudan entegre edilmez. Entegrasyon istenince yapılır. |
| Kategoriler | Dört kategori kılavuzu (analiz ve rapor sitesi, dashboard, süreç takip platformu, operasyonel yönetim uygulaması) yol göstericidir, sınır değildir. Proje birden çoğundan yararlanabilir ya da serbest kurulur; kapsam bir kategoriye uydurmak için daraltılmaz. |
| Görünüm | Düzen ve yazı projeler arasında aynı; renk temaya bağlı. Beş tema var (Orman, Lacivert, Grafit, Kurum, Gece; `temalar/`). Kurulumda temalar tarayıcıda gösterilir, kullanıcının seçtiği ana tema olur; isterse yan temalar eklenir ve ekranda tema seçici belirir. Seçilmeyen tema projeye girmez; sonradan `python vc.py tema` ile değişir. Her ekran kendi işine en yakın yerleşimle kurulur. |
| Proje türleri | Üç tür: yayınlanacak uygulama (tam), yalnız bu bilgisayarda çalışan uygulama (yerel), yalnız HTML sayfa (statik). Tür kurulumun başında seçilir ve yalnız gereken parçalar kurulur; yayınlanmayacak projede Docker, arka uç, veritabanı ve giriş yoktur (`standart/03-teknoloji-ve-yapi.md`). |
| İçerik | Belge ve çalışan başlangıç kodu birlikte. |
| Bilgisayarlar | Windows, macOS ve Linux resmî olarak desteklenir; araçlar üçünde de çalışmalı. Geliştirme bilgisayarlarında yönetici izni vardır; izinsiz bilgisayar şablonda ele alınmaz. |
| Projenin yeri | Proje, kullanıcının Claude oturumunu açtığı klasöre kurulur. |
| Kurulumu başlatma | Kullanıcı boş bir klasör açar, içine paylaşılan kurulum talimatı dosyasını koyar, klasörü Claude'a bağlar ve "Dosyaları incele ve kurulumu başlat" yazar. Talimat dosyası kısadır: taslağı çeker ve taslağın içindeki kurulum adımlarına yönlendirir; ayrıntı taslakta durur. |
| Windows'ta entegrasyon | Şablonun yönetilen incelemesi Windows'ta çalışmıyor (`governance_client.py` içinde korumasız `os.O_NOFOLLOW` ve `os.geteuid()`). Şablonu yöneten ekibe düzeltme notu gönderilir; düzeltme gelene kadar geliştirme Windows'ta sürer, entegrasyonda proje bir kez WSL'deki Ubuntu'ya taşınır ve iş orada tek kopyada, WSL oturumunda yapılır. |
| Kuruma gönderilen depo | Proje, incelemeye gönderilmek üzere geliştiren kişinin kendi GitHub hesabında yeni bir depoya yüklenir. |
| Geliştirme yeri | Projeler kişisel ya da geliştirme bilgisayarlarında geliştirilir; kurum şablonuna entegre edilip şablonun denetimlerinden geçtikten sonra kurum ortamında gerçek veriyle çalışır. Taslak kurum ortamına gitmez. |
| Taslağın dağıtımı | Taslak herkese açık bir GitHub deposunda durur (`s40P/subekisg-vc-sablonu`); kişiler oradan bilgisayarlarına çeker. GitHub'a erişemeyenler için Drive'da zip bulunur. |
| Kullanıcılar | Terminal ve GitHub bilmeyen kişiler de kullanır: Claude masaüstü uygulaması, çift tıklanan dosyalar ve `vc.py hazirlik` bunun içindir. |
| Proje görüşmesi | Kurulumdan önce asistan projeye özel, teknik olmayan sorular sorar; kullanıcının bıraktığı kararları kendisi verir ve işaretler. |
| Asistan | Yalnız Claude Code. |
| Çalıştırma | Tam türde Docker ile tek yol; kullanıcıdan gizlenir. `vc.py` Docker kapalıysa kendisi açar, iletilerde Docker terimleri kullanılmaz. Docker'sız ya da SQLite'lı yerel çalışma yok: çekirdek PostgreSQL ister ve kurum şablonu Docker ile çalışır. Taslak yalnız kurum şablonuyla uyumlu bir geliştirme ortamı hazırlar; kurum şemasına bağlı kalındıkça Docker Desktop lisansı ayrıca ele alınmaz. |
| Yerel giriş | Geliştirme bilgisayarında herkesin bildiği sabit bir hesap (`yonetici` / `yerel-gelistirme-parolasi`) kendiliğinden kurulur ve giriş ekranında gösterilir; kullanıcı hesap uydurmaz. Gerçek hesaplar ve parola kuralları canlı ortamda kurum şablonuyla gelir. |
| Kayıt düzeni | İş paketi başına bir kayıt; görsel deneme ayrı kayıt. |
| Geliştirme verisi | Proje başında karar verilir; varsayılan uydurma veridir. Kişisel veri bulunması karara etki etmez ve ayrıca denetlenmez. |
| Ekran dili | Türkçe; ekranın okuruna göre yönetici dili ya da iş dili. |
| Kalite | Görsel kalite denetimi her ekranda zorunlu; diğer denetimler teslimden önce. Hız öncelikli. |
| Belge yükü | Özellik başına kısa gereksinim belgesi (şablonun kalıbında). |

## Bekleyen kararlar

1. **Kurum adı ve logo.** Kenar çubuğunda kurum adı için yer var (`Kabuk` parçasının `kurum` özelliği); logo
   yok. Ad her projede mi sorulsun, taslağa sabit mi yazılsın?
2. **Proje başına ürün sahibi.** Gereksinim belgelerini kimin onaylayacağı her projede ayrı mı belirlenecek?
3. **Yayınlanacak rapor ve pano projelerinde giriş.** Şablonun çekirdeği girişle gelir; tam türdeki rapor ve pano
   projelerinde de giriş kalıyor. Yalnız bu bilgisayarda kullanılan rapor yerel ya da statik türde girişsiz kurulur;
   kurumda girişsiz yayınlanan rapor isteniyorsa ayrıca ele alınmalı.
4. **Tarayıcı senaryoları.** Teslimden önce "ana akışlar" için senaryo yazılıyor. Hangi akışların zorunlu
   olduğu kategoriye göre netleştirilebilir.
5. **"Fonksiyon 50 satır" kuralının ölçüsü.** Şablonun ürettiği `app/scripts/create_super_admin.py` içinde
   120 satırlık bir fonksiyon var; şablonun kalite kapısı satırı nasıl saydığı (satır mı, deyim mi, hangi
   klasörler) belli değil. Düzenleme kancası şimdilik satır sayar ve `app/scripts/` klasörünü atlar. Şablonu
   yöneten ekibe sorulmalı.
6. **Üretilen liste ucunda sayfalama.** Şablonun üreticisi liste ucunu sayfasız, en çok 100 kayıtla üretir;
   ekip standardı (ve şablona geçişteki bulgular) sayfalı liste ister. `vc.py yeni alan` şablonla aynı kalsın
   diye değiştirilmedi; sayfalama projede eklenir ve üretici bunu "Sıradaki adımlar"da söyler. Şablonu
   yöneten ekibe sorulmalı.

## Yayından önce yapılacaklar

- **Şablon ekibine not.** `_notlar/sablon-ekibine-windows-duzeltmesi.md` dosyası hazır; ekibe iletilmeli.
  Klasör Git'e girmez.

## Eksik parçalar

İlk projede var olan, taslağa henüz genelleştirilip alınmayan parçalar. Kaynak:
`nakit-dashboard/app/frontend/src/`.

| Parça | İlk projedeki yeri | Not |
|---|---|---|
| Grafik katmanı (ECharts) | `charts/Grafik.tsx`, `charts/kurucu.ts`, `lib/tema.ts` | Renkleri belirteçlerden okur; belirteç adları taslakta aynı bırakıldı. `echarts` paketinin eklenmesi gerekir. |
| Grafik kartı: tablo görünümü, indirme, tam ekran | `components/Kart.tsx`, `IndirMenu.tsx`, `TamEkran.tsx` | Taslaktaki `Kart` sade hâlidir. |
| Excel ve CSV indirme | `lib/tabloIndir.ts`, `lib/xlsx.ts` | Kitaplıksız `.xlsx` yazıcısı. |
| Filtre çubuğu | `components/FiltreCubugu.tsx`, `lib/filtre.ts` | Seçimi adres çubuğunda tutar. |
| Terim sözlüğü ve otomatik ipucu | `lib/sozluk.ts`, `components/Soru.tsx` | Taslaktaki `Ipucu` elle verilen metni gösterir. |
| Arka planda uzun iş ve ilerleme | `app/backend/app/api/arkaplan.py` | Dashboard ve operasyon kategorileri için. |
| Uydurma veri üretici kodu | (depo dışında) | Kuralları `/vc-veri` becerisinde ve `python vc.py veri` komutu hazır; ortak kod yok, her proje kendi kayıt türleri için yazıyor. |
| Bildirim için giden kutusu | — | Süreç takip ve operasyon kılavuzlarında tarif edildi; kodu yok. |

## Denenmemiş kısımlar

- **Yerel ve statik tür gerçek bilgisayarda.** İki tür bulutta Linux'ta kuruldu, açıldı, tema değiştirildi ve
  denetimden geçti; otomatik denetim üç sistemde kurar. Windows'ta Node.js'in `winget` ile kurulması, açılan
  sunucunun pencere kapanınca da açık kalması ve `Projeyi-Kapat` ile kapanması elle denenmeli.

- **macOS.** Araçlar üç sistem için yazıldı; macOS'ta hiç çalıştırılmadı. Mac'te ilk kullanımda kurulum
  dosyasıyla baştan sona bir kurulum yapılmalı: taslağın indirilip açılması, `hazirlik`, üretilen
  `Projeyi-Ac.command`, `ac` ve `denetle tam`.
- **Masaüstünden çift tıklama (Linux).** `.sh` başlatıcılar terminalden çalıştı; Linux masaüstünde çift
  tıklamayla denenmedi.
- **WSL'e taşıma.** `python vc.py wsl` (durum) gerçek Ubuntu'da çalıştı. `wsl tasi` komutunun iki koruması
  (açık uygulama, kayda alınmamış değişiklik) denendi. `wsl hazirla` ve gerçek taşıma, kullanıcının Ubuntu'sunu
  değiştirdiği için çalıştırılmadı. İlk entegrasyonda izlenmeli.
- **Kurulum akışı gerçek oturumda.** Paylaşılan `CLAUDE.md` ile boş klasörde açılan bir Claude oturumu ve
  `KURULUM.md` adımları gerçek bir kullanıcıyla denenmedi. Adımlar komut düzeyinde denendi: Drive biçimli
  zip'in açılması, `hazirlik` (taslak kipinde), kurulumun açılan klasöre yapılması, oturum notunun eksikleri
  göstermesi, işaretleme ve ilk kayıt.
- **Yerel geliştirme hesabı** `vc.py ac` içinde kendiliğinden kuruluyor; Docker'lı tam açılışta ve tarayıcıdan
  girişte denenmeli. `python vc.py yonetici` ile elle parola sorma yolu da denenmedi.
- **Proje görüşmesi.** `/vc-yeni-proje` görüşmesi gerçek bir kullanıcıyla denenmedi; ilk projede soruların
  sayısı ve teknik olmayışı gözlenmeli.
- **Kancalar canlı oturumda.** `.claude/settings.json` içindeki iki kancanın komutu Windows'ta Git Bash
  üzerinden elle çalıştırıldı; gerçek bir Claude Code oturumunda, macOS'ta ve Git Bash'siz Windows'ta (kancalar
  o zaman PowerShell'de çalışır ve bu komut çalışmaz) denenmedi.
- **Ajanlar proje oturumunda.** `vc-gorsel-denetci` ve `vc-inceleyici` talimatları taslak oturumundan, bilerek
  kusur konmuş deneme projelerinde denendi; ikisi de konan kusurların hepsini buldu. Bir proje oturumunda ajan
  olarak kendiliğinden yüklenmeleri ve görsel denetçinin Chrome uzantısıyla çalışması denenmedi (deneme uygulama
  içi tarayıcıyla yapıldı). Gerçek bir özellikte harcanan token ilk projede ölçülmeli.
- **Entegrasyon adımları.** `standart/08-sablona-entegrasyon.md` ilk projedeki deneyime dayanıyor; bu taslakla
  kurulmuş bir projede henüz uygulanmadı.

## Otomatik denetim

GitHub'a gönderilen her değişiklikte ve her PR'da `.github/workflows/denetim.yml` çalışır; sonucu PR sayfasında
görünür:

- yayın denetimi (`araclar/yayin.py denetle`, sürüm artışı dahil);
- ön yüzün kod kuralları, tipleri, testleri ve derlemesi;
- Windows, macOS ve Linux'ta Python 3.10 ile her üç türde deneme projesi kurulumu (yerel türde ön yüz
  denetimi, statik türde açılış ve bağlantı denetimi dahil), çift tıklanan dosyalar, `hazirlik`
  (Docker'sız; çökmemeli), ekip kuralları taraması ve `paketle`;
- Linux'ta Docker Engine ile tam deneme: `ac`, `denetle`, `denetle tam`, `yeni alan`, `sema uret | uygula |
  dogrula`, `sozlesme`, `yeni sayfa`, üretilen kodla yeniden `denetle tam`, `yonetici` ve tarayıcı senaryoları
  (`e2e/auth`).

macOS ve Windows denemesi Docker'sızdır; Docker'lı açılış bu iki sistemde yine elle denenir.

## Denenen kısımlar (26.11.2026, Windows)

Taslaktan geçici bir deneme projesi kuruldu ve Docker'da çalıştırıldı:

- `python vc.py ac`: kalıplar derlendi, veritabanı geçişi uygulandı, sunucu hazır yanıtı verdi.
- `python vc.py denetle tam`: arka uç kod kuralları ve tipler, gerçek PostgreSQL ile 79 testin 79'u, şema uyumu,
  API sözleşmesi, ön yüz derlemesi ve 42 testin 42'si geçti.
- `python vc.py yonetici`, `sema durum | dogrula | uret`, `sozlesme`, `durum`, `kapat` çalıştı.
- Oluşturulan yönetici hesabıyla tarayıcıdan giriş yapıldı; ana sayfa ve `/tasarim` örnekleri açıldı, konsolda
  hata yok. Örnek ekranlar 1440, 1180, 760 ve 480 piksel genişlikte bakıldı.
- Kod değişince arka ucun ve ekranın kendiliğinden yenilendiği doğrulandı.

Denemenin bulduğu ve düzeltilen dört sorun:

| Sorun | Düzeltme |
|---|---|
| Windows'ta Docker bütün dosyaları çalıştırılabilir gösterdiği için kod kuralları denetimi 55 yanlış bulgu verdi | `vc.py` yalnız Windows'ta o tek kuralı (`EXE002`) atlar |
| Ürün adında Türkçe harf olunca kayıtlı API sözleşmesi arka ucun ürettiğiyle uyuşmadı | `yeni_proje.py` sözleşme dosyasına adı arka ucun yazdığı biçimde yazar |
| Windows'ta kod değişikliği çalışan uygulamaya yansımadı | `vc.py` Windows'ta dosyaları düzenli aralıkla yoklatır (`WATCH_POLLING`) |
| Dar ekranda kenar çubuğu gereğinden yüksek göründü | `bilesen.css` düzeltildi |
