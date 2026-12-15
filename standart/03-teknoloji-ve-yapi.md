# Teknoloji ve yapı

Projenin türü kurulumda seçilir ve teknolojiyi belirler. Bu belge önce türleri, sonra her türün sabit
teknolojisini ve klasör düzenini anlatır. Proje bunlara baştan uyar.

## Proje türleri

| Tür | Ne zaman | Gelen | Gelmeyen |
|---|---|---|---|
| **tam** — yayınlanacak uygulama | Proje kurum ortamında başkalarına açılacak; kayıt, giriş, yetki gerekiyor | Ön yüz, arka uç, PostgreSQL, giriş, Docker, kurum şablonuna geçiş | — |
| **yerel** — yerel uygulama | Ekranlı, etkileşimli bir araç; yalnız bu bilgisayarda kullanılacak, yayınlanmayacak | Ön yüz (React), ortak parçalar, temalar, testler | Arka uç, veritabanı, giriş, Docker, kurum şablonuna geçiş |
| **statik** — statik sayfa | Bir ya da birkaç sayfalık rapor, sunum, tanıtım; derleme gerekmiyor | HTML, CSS, JavaScript; ortak görünümün CSS dosyaları, temalar | Derleme, paket, sunucu, veritabanı, giriş, Docker |

Yayınlanmayacak projenin hiçbirinde Docker yoktur. Kararsız kalındığında soru şudur: **proje kurum ortamında
başkalarına açılacak mı?** Evetse tam; hayırsa ekranda veri girilip işleniyorsa yerel, okunan sayfaysa statik.

Tür sonradan değişirse (ör. yerel araç yayınlanacaksa) taslaktan yeni türde proje kurulur ve ekranlar oraya
taşınır; yerel türün ekranları tam türle aynı parçaları kullandığı için taşıma kısadır. Tür, sicilde
(`docs/sicil.md`) yazılıdır.

Bu belgenin geri kalanı tam türü anlatır; yerel ve statik tür en alttaki iki bölümdedir.

## Sabit teknoloji

| Katman | Teknoloji | Not |
|---|---|---|
| Ön yüz | React 19, Vite 8, TypeScript (sıkı) | Tek sayfalı uygulama; sunucu tarafında sayfa üretimi yok |
| Arka uç | Python 3.12+, FastAPI, Pydantic | Uçlar `async`; bağımlılıklar `Annotated[..., Depends(...)]` ile |
| Veritabanı | PostgreSQL 17 | Kayıtların tek asıl kaynağı |
| Veritabanı erişimi | SQLAlchemy 2 (async), Alembic | Şema yalnız geçişle değişir: `python vc.py sema ...` |
| Giriş | Uygulama hesapları, JWT (PyJWT), roller | Kurum hesabıyla giriş ayrı bir yetenektir (aşağıda) |
| Test | pytest, Vitest, Playwright | |
| Grafik | ECharts 6.1+ | Yalnız grafik gereken projede eklenir |
| Veri analizi | DuckDB, pandas, NumPy, SciPy, scikit-learn, pyarrow, holidays | Kabul edilmiş; kalıcı kayıt yine PostgreSQL'e yazılır |

**Yasak:** Next.js, sunucu tarafında sayfa üretimi, Node.js arka ucu, NestJS, Prisma, başka bir Python web
çatısı, başka bir veritabanı ya da ORM, `python-jose`. Bunlar gereksinim belgesiyle de açılamaz.

## Klasör düzeni

```text
app/backend/app/
  api/<alan>/          uçlar ve bağımlılıkları (taşıma, doğrulama, yanıt eşleme)
  services/            iş kuralları, kiracı kapsamı, işlem sınırı
  infrastructure/repositories/   veritabanı sorguları ve dış bağlantılar
  domain/models/       tablolar ve alan tipleri
  schemas/             istek ve yanıt modelleri
  core/, db/, middleware/        ortak altyapı
app/backend/tests/{unit,integration}/
app/frontend/src/
  pages/               <Ad>Page.tsx; rota ve veri yönlendirmesi
  components/ui/       ortak ekran parçaları
  components/          sayfaya özgü parçalar
  services/            API çağrıları (sayfalar doğrudan fetch çağırmaz)
  lib/                 biçimleme, istemci, yardımcılar
  tasarim/             renk, ölçü ve bileşen biçimleri
  locales/             ekran metni kataloğu
app/infra/             Docker dosyaları
schema/alembic/        veritabanı geçişleri
specs/<alan>/          alan tanımı, yol haritası, gereksinim belgeleri
specs/openapi/         kayıtlı API sözleşmesi
e2e/<alan>/            tarayıcı senaryoları
```

Bağımlılık yönü içe doğrudur: `api → services → repositories → domain`. Uç kodu veritabanını doğrudan
sorgulamaz; `domain` hiçbir üst katmanı içe aktarmaz.

## İlk günden uyulacak kurallar

Bunlar entegrasyonda denetlenir. Sonradan düzeltmek pahalıdır; ilk projede en çok emeği bunlar aldı.

- **Tipler eksiksiz.** Arka uç `mypy` sıkı kipte, ön yüz `any` kullanmadan geçer.
- **SQL her zaman parametreli.** Metin birleştirerek (f-string) sorgu yazılmaz.
- **Fonksiyon 50 satırı, karmaşıklık 15'i geçmez.** Uzayan fonksiyon bölünür.
- **Ayar adları İngilizce ve ön ekli** (`<ÖNEK>DATABASE_URL`). Ayarlar yalnız tek ayar nesnesinden okunur;
  kodda doğrudan ortam değişkeni okunmaz. Yeni ayar `.env.example` ve Docker dosyasına birlikte eklenir.
- **API ön eki tek yerde** (`/api`). Kaynak adları çoğuldur (`/subeler/{public_id}`).
- **Dışarıya iç kimlik çıkmaz.** Kayıtlar `public_id` ile adreslenir.
- **Hata zarfı tek biçim:** `{"detail": {"code": "kararlı_kod", "message": "güvenli açıklama"}}`.
- **Liste uçları sayfalıdır** ve sıralaması bellidir.
- **Her tablo zorunlu sütunları taşır:** iç kimlik, `public_id`, `props`, oluşturma/güncelleme zamanı ve kişisi,
  yazılımsal silme alanları. Ortak karışımdan (`mixin`) gelir, elle kopyalanmaz.
- **API değişince sözleşme yenilenir:** `python vc.py sozlesme`. Ön yüz tipleri elle yazılmaz.
- **Yetkiyi arka uç denetler.** Menüde gizlemek yetki denetimi değildir.

## Paket ekleme

Yeni paket eklemek entegrasyonda kurum kabulü gerektirir. Bu yüzden:

- Önce mevcut paketlerle çözülüp çözülmediğine bakılır.
- Eklenen paket tam sürümle sabitlenir ve `docs/bagimliliklar.md` dosyasına yazılır: ad, sürüm, lisans, neden.
- Yukarıdaki tabloda olmayan bir paket ürün sahibine sorulur; kabul edilmeme olasılığı söylenir.

## İsteğe bağlı kurumsal yetenekler

E-posta gönderimi, Outlook takvimi, kurum hesabıyla giriş (LDAP), kurum içi dil modeli ve vektör araması
şablonda hazır kurallarla tanımlıdır ve kurum ortamının değerlerine ihtiyaç duyar. Proje bunlardan birine
ihtiyaç duyuyorsa:

- İhtiyaç ilk gün gereksinim belgesine yazılır.
- Geliştirmede bağlantının arkası sahte bir uyarlayıcıyla doldurulur; iş mantığı tipli bir bağlantı noktasını
  çağırır.
- Gerçek bağlantı entegrasyondan sonra, şablonun ilgili kuralına göre kurulur.

## Yerel uygulama

Ön yüz tam türdekiyle aynıdır (React 19, Vite 8, TypeScript; `app/frontend/src/` düzeni, ortak parçalar, temalar,
`format.ts`, Vitest). Farklar:

- Sunucu, veritabanı ve giriş yoktur; `services/`, `components/auth/`, giriş sayfası ve API tipleri gelmez.
- Bilgi tarayıcıda saklanır: `src/lib/depo.ts` (`oku`, `kaydet`, `sil`). Hazır veri
  `app/frontend/public/veri/` altındaki JSON dosyalarından `hazirVeri()` ile okunur. Tarayıcı verisi silinirse
  girilen bilgi gider; kalıcı olması gereken bilgi için ekranda dışarı alma (JSON ya da Excel) ve geri yükleme
  sunulur.
- Ön yüz bilgisayardaki Node.js ile çalışır (`python vc.py ac`); Docker gerekmez. Yeni paket önce sorulur.

## Statik sayfa

```text
index.html, <sayfa>.html   sayfalar (kökte)
css/renk.css, olcu.css, temel.css, bilesen.css   ortak görünüm: bütün projelerle aynı, değiştirilmez
css/sayfa.css              bu projeye özel biçim; yalnız belirteçlerle (var(--...))
js/tema.js, js/temalar.js  tema seçici; `python vc.py tema` yazar
js/<ad>.js                 sayfanın davranışı (düz JavaScript)
veri/<ad>.json             sayfanın okuduğu hazır veri
```

- Çatı, paket, derleme ve dışarıdan yüklenen dosya (CDN, yazı tipi, görsel) yoktur; kurum ağında çalışmaz.
- Ortak parçaların sınıf adları React parçalarıyla aynıdır (`kart`, `kpi`, `tablo`, `rozet`…; bkz.
  [04-tasarim.md](04-tasarim.md)). Sayfa `python vc.py ac` ile açılır; `denetle` ekip kurallarını ve kırık
  bağlantıları tarar.

