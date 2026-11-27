# Kurum şablonuna entegrasyon

Proje olgunlaşıp canlıya alma süreci başlayacağı zaman yapılır. Kararı ürün sahibi verir. Projede bu işi
`/vc-entegrasyon` komutu adım adım yürütür.

## Entegrasyon ne getirir

- Şablonun kuralları, uzman ajanları ve denetim kancaları (mesaj gönderme ya da dosya yazma anında
  kendiliğinden çalışan denetimler) projeye eklenir.
- Her kayıt yönetilen incelemeden (12 uzman ajanın denetimi) geçer. Bu yavaş ve kota tüketen bir adımdır;
  entegrasyondan sonra işler az sayıda, dolu kayıtla ilerletilir.
- Dağıtım paketi (Helm) ve kurumun derleme hattı gelir.

Proje baştan şablonla aynı yapıda olduğu için kod taşınmaz; şablonun dosyaları projenin etrafına eklenir.

## Ön koşullar

- Şablonun güncel sürümü ve `kt-iskelet` aracı. Projenin üretildiği sürüm `.kt-scaffold/answers.yml`
  içindeki `generator_version` satırındadır; şablon ilerlediyse fark önce okunur.
- **Windows kullanan kişi için WSL** (Windows'un içinde çalışan Linux ortamı). Şablonun yönetilen incelemesi
  Windows'ta çalışmıyor: `governance_client.py` Windows'ta bulunmayan `os.O_NOFOLLOW` ve `os.geteuid()`
  çağrılarını korumasız kullanıyor. Şablonu yöneten ekibe bildirildi. Düzeltme gelene kadar proje
  entegrasyonun başında bir kez WSL'deki Ubuntu'ya taşınır ve iş orada, tek kopyada yürür:
  - `python vc.py wsl hazirla` Ubuntu'yu hazırlar: Git, Python araçları ve şablonun ortak kayıt klasörü.
  - `python vc.py wsl tasi` projeyi `~/projeler/<kısa-ad>` klasörüne taşır.
  - Claude masaüstü uygulamasında oturum WSL ortamında, o klasörde açılır.
  - Windows'taki kopya arşiv olur.

  Geliştirme bu adıma kadar Windows'ta sürer. macOS ve Linux'ta proje yerinde kalır.
- `python vc.py denetle tam` temiz geçiyor olmalı.
- Gereksinim belgeleri güncel ve ürün sahibince onaylı olmalı.

## Adımlar

1. **Boş proje üret.** Boş bir klasörde `kt-iskelet baslat`, projenin `.kt-scaffold/answers.yml` dosyasındaki
   aynı değerlerle çalıştırılır (ürün adı, kısa ad, alan, ön ek, dil).
2. **Projeyi içine al.** Şunlar üretilen klasöre kopyalanır: `app/`, `schema/alembic/versions/` altındaki proje
   geçişleri, `specs/<alan>/`, `specs/openapi/`, `e2e/<alan>/`, `docs/`. Şablonun yönettiği dosyaların
   (kurallar, `scripts/`, `helm/`, kökteki ayar dosyaları) üzerine yazılmaz.
3. **Taslağa özgü dosyaları ayır.** `vc.py`, `vc_uret.py`, `vc_wsl.py`, çift tıklanan `Projeyi-Ac`,
   `Projeyi-Kapat`, `Yonetici-Olustur` dosyaları, taslağın `CLAUDE.md` dosyası, `.claude/settings.json` ve
   `.claude/` altındaki `vc-` ile başlayan kural, komut, ajan ve kancalar yeni klasöre alınmaz; şablonun kendi
   ayarları ve kancaları kullanılır. Ekip standardı `docs/standart/` altında belge olarak
   kalır. Bundan sonra işleri şablonun `scripts/` betikleri yapar.
4. **Paketleri kabul kaydına işle.** `docs/bagimliliklar.md` içindeki her paket şablonun kabul kaydına
   (`dependency-admission.json`) şablonun kendi yöntemiyle eklenir.
5. **Belgeleri tamamla.** Her gereksinim belgesinin yanına `plan.md` ve `tasks.md` eklenir. Şablon tam belge
   seti ister; kısa belge bunun çekirdeğidir.
6. **Dağıtım değerlerini yaz.** `helm/<kısa-ad>/values-project.yaml`: adres, depolama sınıfı, veritabanı ve
   geçiş anahtarları, gizli olmayan ayarlar. Değerler kurumdan alınır; uydurulmaz.
7. **Şablonun kalite kapısını çalıştır** (`scripts/quality-gate.sh all`) ve bulguları düzelt.
8. **Yönetilen incelemeden geçirerek kaydet.** Az sayıda, anlamlı kayıt.
9. **Kuruma gönder.** Proje, geliştiren kişinin kendi GitHub hesabında yeni bir depoya yüklenir. Önerilen
   gizli depodur; inceleyecek kişilere erişim verilir. Deponun adresi `docs/sicil.md` dosyasına yazılır.
   Güvenlik taraması, uçtan uca tarayıcı testi ve gerçek veriyle ilk çalıştırma kurum ortamında yapılır.

## İlk projeden dersler

**Şablonun kendi sorunları** (şablonu yöneten ekibe bildirildi; proje kusuru değildir):

- Şablonun eşitleme aracı `dependency-admission.json` dosyasını kendiliğinden eski hâline çevirebiliyor.
  Projenin kayıtlı hâli `git checkout -- dependency-admission.json` ile geri alınır.
- Güncelleme aracı projenin kendi dosyalarını çakışma sayabiliyor.
- Kişisel GitHub hesabında "Build & Push" işi çalışmaz; kurum hesabında çalışır.
- Şablon kendi kararıyla çelişirse proje kendi kayıtlı doğrusunu sürdürür ve çelişki ekibe bildirilir.
  Yönetilen dosyalar elle değiştirilmez, kancalar atlatılmaz.

**Baştan uyulursa entegrasyonda çıkmayan bulgular** (ilk projede en çok emeği bunlar aldı):

- Metin birleştirerek yazılmış SQL.
- Tipi eksik kod (`mypy` sıkı kip).
- 50 satırı ya da karmaşıklık sınırını aşan fonksiyonlar.
- Uç kodunun veritabanını doğrudan sorgulaması.
- Türkçe ya da ön eksiz ayar adları; kodda doğrudan ortam değişkeni okuma.
- Tekil yol adları, sayfalanmamış listeler, farklı hata biçimleri.
- Elle yazılmış API tipleri; güncellenmemiş sözleşme dosyası.
- Belgesi sonradan yazılan özellikler (13 gereksinim belgesi tek seferde yazılmak zorunda kaldı).
- İki ayrı çalıştırma kipi (Docker'lı ve Docker'sız) ve bunun doğurduğu farklar.

Bu maddeler [03-teknoloji-ve-yapi.md](03-teknoloji-ve-yapi.md) içinde ilk gün kuralı olarak yer alır.

**Ortam**

- Windows'ta Docker, bağlanan klasördeki dosyaları çalıştırılabilir gösterir ve dosya değişikliğini uygulamaya
  bildirmez. `vc.py` ikisini de kendisi çözer; şablonun betikleri çözmez. Entegrasyondan sonra Windows'ta
  çalışan kişi projeyi WSL içinde tutmalıdır.
- Sistem diski doluysa sanal ortam, önbellek ve kalıplar başka diske yönlendirilir.
- Şablonun kancaları yalnız oturum proje kökünde açıldığında çalışır; entegrasyondan sonra oturum hep proje
  kökünde açılır.
- Canlıya çıkıştan önce eski kurulumun yedeği alınır; eski veri alanı birkaç gün silinmez.
