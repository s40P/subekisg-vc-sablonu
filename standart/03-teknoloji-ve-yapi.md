# Teknoloji ve yapı

Kurum şablonunun (kt-scaffold 0.4.0) sabitlediği teknoloji ve klasör düzeni. Proje bunlara baştan uyar.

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
