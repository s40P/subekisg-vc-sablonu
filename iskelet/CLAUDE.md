# VC Ornek Proje

VC ornek proje amaci

- **Kategori:** {{KATEGORI}} (kılavuz: `docs/kilavuz/kategori.md`) · **Standart:** `docs/standart/` (taslak {{TASLAK_SURUMU}})
- **Sicil ve aşama:** `docs/sicil.md` · **Kararlar:** `docs/kararlar.md` · **Gereksinim belgeleri:** `specs/`

Proje kurum şablonuyla aynı yapıda ve teknolojide gelişir; şablonun denetim katmanı bilerek takılı değildir.
Entegrasyon ürün sahibi istediğinde ayrı bir adımdır (`/vc-entegrasyon`).

## Her zaman

- Ürün sahibiyle **Türkçe ve sade dille** konuş. Teknik terim kaçınılmazsa yanına kısa açıklamasını yaz.
  Yanıta sonuçla başla; yapılanı ve yapılamayanı ayrı söyle; süre tahmini verme.
- **Karar ürün sahibinindir.** Ürünü etkileyen seçimi seçenekleri ve sonuçlarıyla sor, önerini belirt. Verilen
  kararı `docs/kararlar.md` dosyasına ya da ilgili gereksinim belgesine işle. Reddedilen öneriyi yeniden getirme.
- **Teknoloji ve klasör düzeni sabittir** (`docs/standart/03-teknoloji-ve-yapi.md`). Başka çatı, veritabanı ya
  da paket önerme; yeni paket gerekiyorsa önce sor.
- **İsteneni yap, fazlasını yapma.** İstenmeyen seçenek, soyutlama ve "ileride lazım olur" kodu yazma. Standardın
  zorunlu kıldığı parçalar (yükleniyor, boş ve hata durumu; test; yetki; sayfalama) fazlalık sayılmaz, eksiltilmez.
- **Yeni davranış önce kısa gereksinim belgesiyle tanımlanır** ve ürün sahibi onaylar (`/vc-ozellik`).
  Küçük düzeltme belge gerektirmez.
- **Kayıt (`commit`), gönderme (`push`) ve dal değiştirme yalnız istenince.** İş paketi başına bir kayıt;
  görsel deneme ayrı kayıt. Mesaj Türkçe.
- **Kalıcı silme onay ister.** `python vc.py sifirla` ve veri silen her işlem için hedefi söyleyip sor.
- **Kullanıcı terminal bilmeyebilir.** Komutları sen çalıştır; ona komut yazdırma. Giriş için yerel
  geliştirme hesabı `yonetici` / `yerel-gelistirme-parolasi` kullanılır; gizli değildir. Başka parolayı yineleme.
- **"Bitti" kanıtla söylenir.** Çalıştırdığın denetimi ve gördüğün sonucu yaz; çalıştıramadığını açıkça söyle.

## Komutlar

```text
python vc.py ac            projeyi açar: http://localhost:8080  (örnek ekranlar: /tasarim)
python vc.py denetle [tam] her değişiklikten sonra (hızlı), teslimden önce tam; biçimi `vc.py bicim` düzeltir
python vc.py sema uret <ad> | uygula      veritabanı değişikliği
python vc.py sozlesme      API değiştiyse sözleşme ve ön yüz tipleri
python vc.py tema onizle | sec <ana> [yan,yan]   temaları tarayıcıda gösterir; ana ve yan temaları seçer
python vc.py yeni alan|sayfa <PRD> ...   yeni varlık ya da liste sayfası: önce üret, sonra elle tamamla
python vc.py               bütün komutlar (hazirlik: eksik program, çift tıklanan dosyalar; paketle: zip)
```

`python` yoksa `python3` (Windows'ta `py`). Ürün sahibinin açık bıraktığı uygulamayı kapatma; deneme için
komutun önüne ayrı ad ve port yaz: `COMPOSE_PROJECT_NAME=vc-ornek-deneme APP_HTTP_PORT=8091 python vc.py ac`.
Düzenleme kancasının uyarısını aynı anda düzelt; kuralı atlatma.

## İşe göre oku

Aşağıdaki belgeler yalnız ilgili iş yapılırken okunur; her oturumda hepsini okuma.

| İş | Belge |
|---|---|
| Ekran tasarlamak ya da değiştirmek, tema | `docs/kilavuz/kategori.md`, `docs/standart/04-tasarim.md` |
| Ekran metni yazmak | `docs/standart/05-metin-ve-dil.md` |
| Arka uç, veritabanı, API | `docs/standart/03-teknoloji-ve-yapi.md` |
| Teslim, denetim, sonuç bildirme | `docs/standart/06-kalite.md` |
| Veri, gizli değer, depoyu paylaşma | `docs/standart/07-veri-ve-guvenlik.md` |
| Çalışma düzeni, kayıt, karar; sıradaki aşama | `docs/standart/02-calisma-yontemi.md`, `docs/standart/09-proje-akisi.md` |
| Kurum şablonuna geçiş | `docs/standart/08-sablona-entegrasyon.md` |

Ekran değiştiren her işin sonunda `/vc-gorsel-denetim` çalıştırılır.
