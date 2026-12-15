# VC Ornek Proje

VC ornek proje amaci

- **Tür:** statik sayfa (yalnız HTML, CSS ve JavaScript; yayınlanmaz) · **Kategori:** {{KATEGORI}} (kılavuz: `docs/kilavuz/kategori.md`)
- **Standart:** `docs/standart/` (taslak {{TASLAK_SURUMU}}) · **Sicil ve aşama:** `docs/sicil.md` · **Kararlar:** `docs/kararlar.md`

Bu projede derleme, paket, sunucu, veritabanı, giriş ekranı ve Docker yoktur. Sayfalar kökteki `.html`
dosyalarıdır; biçim `css/`, davranış `js/` altındadır. Veri gerekiyorsa `veri/` altında JSON dosyası olarak durur.
Proje ileride uygulamaya dönüşecekse bu bir tür değişikliğidir: ürün sahibine sor.

## Her zaman

- Ürün sahibiyle **Türkçe ve sade dille** konuş. Teknik terim kaçınılmazsa yanına kısa açıklamasını yaz.
  Yanıta sonuçla başla; yapılanı ve yapılamayanı ayrı söyle; süre tahmini verme.
- **Karar ürün sahibinindir.** Ürünü etkileyen seçimi seçenekleri ve sonuçlarıyla sor, önerini belirt. Verilen
  kararı `docs/kararlar.md` dosyasına işle. Reddedilen öneriyi yeniden getirme.
- **Teknoloji sabittir** (`docs/standart/03-teknoloji-ve-yapi.md`, "Statik sayfa"): düz HTML, CSS ve JavaScript.
  Çatı, paket ya da dışarıdan yüklenen dosya (CDN, yazı tipi) önerme; kurum ağında çalışmaz.
- **Ortak görünüm:** `css/` altındaki `renk.css`, `olcu.css`, `temel.css`, `bilesen.css` bütün ekip projeleriyle
  aynıdır; sınıf adları `docs/standart/04-tasarim.md` içindedir. Bunları değiştirme; sayfaya özel biçim
  `css/sayfa.css` dosyasına belirteçlerle (`var(--...)`) yazılır, sabit renk ve basamak dışı boşluk yazılmaz.
- **İsteneni yap, fazlasını yapma.** Becerilerdeki arka uç, veritabanı, API, giriş, Docker ve test adımları bu
  projede yoktur; atla.
- **Kayıt (`commit`), gönderme (`push`) yalnız istenince.** Mesaj Türkçe.
- **Kullanıcı terminal bilmeyebilir.** Komutları sen çalıştır; ona komut yazdırma.
- **"Bitti" kanıtla söylenir.** Sayfayı tarayıcıda açıp baktığını ve denetimin sonucunu yaz.

## Komutlar

```text
python vc.py ac            sayfayı açar: http://localhost:8080
python vc.py kapat         kapatır
python vc.py denetle       ekip kuralları ve kırık bağlantılar
python vc.py tema          temalar: onizle (tarayıcıda gösterir), sec <ana> [yan,yan]
python vc.py               bütün komutlar (hazirlik: çift tıklanan dosyalar; paketle: zip)
```

`python` yoksa `python3` (Windows'ta `py`). Düzenleme kancasının uyarısını aynı anda düzelt.

## İşe göre oku

| İş | Belge |
|---|---|
| Sayfa tasarlamak, tema | `docs/kilavuz/kategori.md`, `docs/standart/04-tasarim.md` |
| Sayfa metni yazmak | `docs/standart/05-metin-ve-dil.md` |
| Teslim ve sonuç bildirme | `docs/standart/06-kalite.md` |

Sayfa değiştiren her işin sonunda `/vc-gorsel-denetim` çalıştırılır.
