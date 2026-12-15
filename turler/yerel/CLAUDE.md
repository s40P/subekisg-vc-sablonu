# VC Ornek Proje

VC ornek proje amaci

- **Tür:** yerel uygulama (yalnız bu bilgisayarda çalışır, yayınlanmaz) · **Kategori:** {{KATEGORI}} (kılavuz: `docs/kilavuz/kategori.md`)
- **Standart:** `docs/standart/` (taslak {{TASLAK_SURUMU}}) · **Sicil ve aşama:** `docs/sicil.md` · **Kararlar:** `docs/kararlar.md`
- **Gereksinim belgeleri:** `specs/`

Bu projede sunucu, veritabanı, giriş ekranı ve Docker yoktur. Ekran React ile yazılır ve Node.js ile bu
bilgisayarda çalışır; bilgi tarayıcıda (`src/lib/depo.ts`) ya da `app/frontend/public/veri/` altındaki dosyalarda
durur. Proje ileride yayınlanacaksa bu bir tür değişikliğidir: ürün sahibine sor; taslaktan "tam" türünde yeni
proje kurulup ekranlar oraya taşınır.

## Her zaman

- Ürün sahibiyle **Türkçe ve sade dille** konuş. Teknik terim kaçınılmazsa yanına kısa açıklamasını yaz.
  Yanıta sonuçla başla; yapılanı ve yapılamayanı ayrı söyle; süre tahmini verme.
- **Karar ürün sahibinindir.** Ürünü etkileyen seçimi seçenekleri ve sonuçlarıyla sor, önerini belirt. Verilen
  kararı `docs/kararlar.md` dosyasına ya da ilgili gereksinim belgesine işle. Reddedilen öneriyi yeniden getirme.
- **Teknoloji ve klasör düzeni sabittir** (`docs/standart/03-teknoloji-ve-yapi.md`, "Yerel uygulama"). Sunucu,
  veritabanı ya da yeni paket önerme; yeni paket gerekiyorsa önce sor.
- **İsteneni yap, fazlasını yapma.** Standardın zorunlu kıldığı parçalar (yükleniyor, boş ve hata durumu; test)
  fazlalık sayılmaz, eksiltilmez.
- **Yeni davranış önce kısa gereksinim belgesiyle tanımlanır** ve ürün sahibi onaylar (`/vc-ozellik`).
  Becerilerdeki arka uç, veritabanı, API, giriş ve Docker adımları bu projede yoktur; atla.
- **Kayıt (`commit`), gönderme (`push`) ve dal değiştirme yalnız istenince.** İş paketi başına bir kayıt;
  görsel deneme ayrı kayıt. Mesaj Türkçe.
- **Kullanıcı terminal bilmeyebilir.** Komutları sen çalıştır; ona komut yazdırma.
- **"Bitti" kanıtla söylenir.** Çalıştırdığın denetimi ve gördüğün sonucu yaz; çalıştıramadığını açıkça söyle.

## Komutlar

```text
python vc.py ac            projeyi açar: http://localhost:8080  (örnek ekranlar: /tasarim)
python vc.py kapat         projeyi kapatır
python vc.py denetle       her değişiklikten sonra (hızlı)
python vc.py denetle tam   teslimden önce: testler ve derleme
python vc.py tema          temalar: onizle (tarayıcıda gösterir), sec <ana> [yan,yan]
python vc.py               bütün komutlar (hazirlik: eksik program, çift tıklanan dosyalar; paketle: zip)
```

`python` yoksa `python3` (Windows'ta `py`). Ürün sahibinin açık bıraktığı uygulamayı kapatma.
Düzenleme kancasının uyarısını aynı anda düzelt; kuralı atlatma.

## İşe göre oku

| İş | Belge |
|---|---|
| Ekran tasarlamak ya da değiştirmek, tema | `docs/kilavuz/kategori.md`, `docs/standart/04-tasarim.md` |
| Ekran metni yazmak | `docs/standart/05-metin-ve-dil.md` |
| Klasör düzeni, bilginin saklanması | `docs/standart/03-teknoloji-ve-yapi.md` |
| Teslim, denetim, sonuç bildirme | `docs/standart/06-kalite.md` |
| Çalışma düzeni, kayıt, karar | `docs/standart/02-calisma-yontemi.md` |

Ekran değiştiren her işin sonunda `/vc-gorsel-denetim` çalıştırılır.
