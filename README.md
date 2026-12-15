# VC Proje Taslağı

Ekibin yeni projelere başlarken kullandığı taslak. İçinde üç şey var: ortak standart, sık karşılaşılan ekran
kategorileri için yol gösterici kılavuzlar ve çalışan bir başlangıç projesi.

Proje üç türden biri olarak kurulur; her tür yalnız kendi parçalarını getirir:

| Tür | Ne için | Bilgisayara kurulan |
|---|---|---|
| Yayınlanacak uygulama (tam) | Kurumda başkalarının kullanacağı, girişli uygulama | Python, Git, Docker |
| Yerel uygulama | Yalnız bu bilgisayarda çalışan, yayınlanmayan ekranlı araç | Python, Git, Node.js |
| Statik sayfa | Rapor, sunum, tanıtım gibi yalnız HTML sayfalar | Python, Git |

Tema da kurulumda seçilir: Claude temaları tarayıcıda gösterir, beğendiğiniz ana tema olur; isterseniz başka
temaları yan tema olarak ekler.

Yayınlanacak projeler kişisel ya da geliştirme bilgisayarlarında bu taslaktan kurulur ve geliştirilir. Kurulan proje kurum
şablonuyla (kt-scaffold) aynı klasör yapısında ve aynı teknolojiyle gelişir. Şablonun denetim katmanını ise
taşımaz; bu sayede geliştirme hızlı ve ucuz kalır. Proje olgunlaşınca geliştiren kişinin GitHub hesabında yeni
bir depoya yüklenir ve kurum şablonuna entegre edilir. Ardından şablonun denetimlerinden geçer ve kurum
ortamında gerçek veriyle çalışır. Taslağın kendisi kurum ortamına gitmez.

> **Claude için:** Bu depoyu bir kullanıcı için indirdiysen ya da klonladıysan `KURULUM.md` dosyasını oku ve
> adımlarını uygula. Klasörde `.taslak-gelistirme` dosyası varsa burası bakım kopyasıdır; `CLAUDE.md`
> dosyasına uy.

## Yeni proje kurmak

Terminal ya da GitHub bilmeniz gerekmez.

1. Bilgisayarınızda proje için **boş bir klasör** oluşturun.
2. Ekipten aldığınız kurulum dosyasını (`CLAUDE.md`) bu klasörün içine koyun. Dosya bu depoda
   [`paylasim/CLAUDE.md`](paylasim/CLAUDE.md) adıyla durur; GitHub'da dosyayı açıp indirme düğmesiyle
   alabilirsiniz.
3. Claude masaüstü uygulamasını açın:
   1. **Code** sekmesine geçin.
   2. Modelinizi seçin.
   3. Yeni oturum açın ve klasör olarak bu klasörü seçin.
4. Claude'a şunu yazın: **Dosyaları incele ve kurulumu başlat**. İsterseniz aynı mesajda projenizi de
   anlatın; uzunluk sınırı yok, ne kadar ayrıntı verirseniz o kadar az soru gelir.

> **İzin pencereleri.** Claude bilgisayarınızda bir komut çalıştırmadan önce izin ister; pencere İngilizce
> olabilir. Claude her seferinde ne yaptığını Türkçe söyler. Söylediği iş sizin istediğinizse **Allow** (izin
> ver) deyin. Emin olmadığınızda Claude'a "bu ne işe yarıyor?" diye sorabilirsiniz.

Gerisini Claude yürütür:
- **Projenin türünü sorar** ve bilgisayarı ona göre hazırlar. Eksik program varsa söyler ve sizin onayınızla kurar.
- **Projeyi tanımak için sorular sorar.** Sorular teknik değildir. Bilmediğiniz ya da önemsemediğiniz soruyu
  "sen karar ver" diyerek Claude'a bırakabilirsiniz.
- **Temaları gösterir.** Hangisini istediğinizi sorar; seçtiğiniz ana tema olur, isterseniz yan tema eklenir.
- **Projeyi kurar ve açar.** Proje, açtığınız klasöre kurulur ve tarayıcıda gösterilir. Yayınlanacak uygulamada
  giriş için hesap uydurmanız gerekmez: bilgisayarınızda hazır bir deneme hesabı kurulur, giriş ekranındaki
  "Bilgileri doldur" düğmesi onu doldurur.
- **Sonunda sorar:** "Kurulum aşamasını tamamlandı olarak işaretleyeyim mi?"

Kurulum yarıda kalırsa, örneğin bir programın kurulumundan sonra bilgisayar yeniden başlarsa, aynı klasörü
Claude'da yeniden açıp "devam et" yazmanız yeterli.

Kurulum dosyası projenizi bu depodaki en güncel taslaktan kurar. Bu yüzden elinizdeki dosya eski olsa da işe
yarar.

## Gerekenler

- Claude masaüstü uygulaması.
- Windows, macOS ya da Linux. Üçü de resmî olarak desteklenir.
- Python 3.10 ya da üstü ve Git. Yerel uygulamada ayrıca Node.js; yayınlanacak uygulamada projeyi arka planda
  çalıştıran yardımcı program Docker Desktop. Eksik olanları Claude kurulum sırasında bulur ve sizin onayınızla
  kurar. Docker'ı kurduktan sonra onunla ilgilenmeniz gerekmez: proje açılırken kapalıysa kendiliğinden açılır.
  İlk açılışta lisans ekranını onaylayın; hesap açmanız gerekmez.
- Diskte yayınlanacak uygulama için en az 10 GB, diğerleri için 2 GB boş yer.

GitHub'a erişemeyenler için taslağın zip'i ekibin Drive klasöründe durur. Bu zip'i kurulum dosyasıyla aynı
klasöre koymanız yeterli; Claude onu kullanır.

## Klasörde ne var

| Klasör ya da dosya | İçerik |
|---|---|
| `KURULUM.md` | Claude'un yeni proje kurarken izlediği adımlar |
| `paylasim/CLAUDE.md` | Arkadaşlarla paylaşılan kurulum dosyası |
| `standart/` | Ekip standardı: ilkeler, çalışma yöntemi, teknoloji, tasarım, metin, kalite, veri, entegrasyon, proje akışı |
| `kategoriler/` | Dört ekran kategorisinin yol gösterici kılavuzu ve onlardan nasıl yararlanılacağı |
| `iskelet/` | Yeni projeye kopyalanan başlangıç: şablonun uygulama çekirdeği, tasarım seti, `vc.py`, asistan yönergeleri |
| `turler/` | Yerel uygulama ve statik sayfa türünün iskeletten farkı ve Docker'sız `vc.py` |
| `temalar/` | Renk temaları; kurulumda biri ana tema, isteğe göre diğerleri yan tema olur |
| `araclar/` | `yeni_proje.py` iskeletten yeni proje kurar; `yayin.py` taslağı yayına hazırlar |
| `.github/workflows/` | Her değişiklikte taslağı üç sistemde deneyen otomatik denetim |
| `ACIK-KARARLAR.md` | Verilen ve henüz verilmemiş kararlar, tamamlanmamış işler |
| `SURUM` | Taslağın sürümü; kurulan her projeye yazılır |

## Önce bunları okuyun

1. [standart/01-ilkeler.md](standart/01-ilkeler.md): on ilke, tek sayfa.
2. [standart/09-proje-akisi.md](standart/09-proje-akisi.md): bir projenin kurulumdan canlıya aşamaları, kimin ne
   yaptığı ve her aşamanın ne zaman bittiği.
3. [standart/03-teknoloji-ve-yapi.md](standart/03-teknoloji-ve-yapi.md): üç proje türü ve her birinin teknolojisi.
4. [kategoriler/README.md](kategoriler/README.md): dört ekran kategorisi ve kılavuzlardan nasıl yararlanıldığı.
5. [standart/04-tasarim.md](standart/04-tasarim.md): ekranların ortak dili ve temalar.
6. [ACIK-KARARLAR.md](ACIK-KARARLAR.md): sizden beklenen kararlar.

## Taslağın kaynağı

- **Uygulama çekirdeği** kurum şablonunun 0.4.0 sürümünün ürettiği boş projeden alındı. Giriş, roller, sağlık
  denetimi, veritabanı geçişi ve testler buradan gelir. Şablon ilerlediğinde çekirdek yenilenir; nasıl
  yapılacağı [CLAUDE.md](CLAUDE.md) içinde yazılı.
- **Standart ve tasarım** ilk projemizden (nakit işlemler panosu) çıkarıldı. Kaynakları ürün sahibinin
  kararları, şablona geçişte öğrenilenler ve beğenilen görünüm.
