# VC Ornek Proje

VC ornek proje amaci

## Açmak ve kapatmak

Terminal bilmeniz gerekmez. Proje klasöründe çift tıklanan üç dosya vardır (Windows'ta `.bat`, macOS'ta
`.command`, Linux'ta `.sh`). Bu dosyalar Git'e girmez; her bilgisayarda Claude ya da `python vc.py hazirlik` o
bilgisayarın sistemine göre yazar:

| Dosya | Ne yapar |
|---|---|
| `Projeyi-Ac` | Bilgisayarı denetler, eksik program varsa ne yapılacağını söyler; projeyi açar ve tarayıcıda gösterir |
| `Projeyi-Kapat` | Projeyi durdurur; veri silinmez |

Giriş için hazır bir yerel geliştirme hesabı vardır: kullanıcı adı `yonetici`, parola
`yerel-gelistirme-parolasi`. Giriş ekranındaki "Bilgileri doldur" düğmesi bunları doldurur. Hesap yalnız bu
bilgisayardadır; canlı ortamda gerçek hesaplar kurulur.

İlk açılış birkaç dakika sürer; sonrakiler hızlıdır. Projeyi arka planda Docker Desktop çalıştırır; kapalıysa proje
komutları onu kendiliğinden açar, sizin bir şey yapmanız gerekmez. 8080 portu
başka bir uygulamadaysa boş bir portu kendisi seçer ve adresi yazar.

macOS'ta dosya ilk kez açılırken uyarı çıkarsa dosyaya sağ tıklayıp "Aç" deyin. Linux'ta dosya yöneticisi çift
tıklanan dosyayı çoğunlukla çalıştırmaz, metin olarak açar: dosyayı proje klasöründe açılan terminalde
`./Projeyi-Ac.sh` biçiminde çalıştırın.

## Claude ile çalışmak

Claude masaüstü uygulamasında bu klasörü açın ve ne istediğinizi yazın; komutları asistan çalıştırır. Eksik
program varsa "eksik programları kur" diyebilirsiniz: asistan kurulumu sizin onayınızla başlatır, bilgisayarın
izin penceresini siz onaylarsınız.

## Paylaşmak

`python vc.py paketle` (ya da asistana "projeyi paketle" deyin) proje klasörünün yanına bir zip dosyası yapar.
Pakette gizli değerler ve yerel veritabanı yoktur; alan kişi zip'i açar, `Projeyi-Ac` dosyasına çift tıklar ve
yerel geliştirme hesabıyla girer.

## Komutlar

Terminal kullananlar için bütün işler `python vc.py …` ile yapılır (`python3` ya da Windows'ta `py` de olur). Liste:
`python vc.py`.

| İş | Komut |
|---|---|
| Bilgisayar hazır mı | `python vc.py hazirlik` |
| Aç, kapat | `python vc.py ac`, `python vc.py kapat` |
| Her değişiklikten sonra hızlı denetim | `python vc.py denetle` |
| Teslimden önce tam denetim | `python vc.py denetle tam` |
| Veritabanı değişikliği | `python vc.py sema uret <ad>`, sonra `python vc.py sema uygula` |
| API değiştiyse sözleşme ve ön yüz tipleri | `python vc.py sozlesme` |
| Ortak ekran parçalarının canlı örnekleri | http://localhost:8080/tasarim |

## Yedek

Proje, kuruma gönderilene kadar yalnız bu bilgisayarda durur; bilgisayar bozulursa iş kaybolur. Haftada bir
Claude'a "projeyi paketle" deyin ve oluşan zip'i Drive gibi bu bilgisayarın dışında bir yere koyun. Son paket bir
haftadan eskiyse Claude bunu hatırlatır. Zip'i alan kişi içindeki `ONCE-BENI-OKU.txt` dosyasındaki adımlarla
projeyi açar.

## Belgeler

- `CLAUDE.md` — asistanın bu projede uyacağı kısa yönerge
- `docs/standart/` — ekip standardı
- `docs/kilavuz/kategori.md` — bu projenin ekran kılavuzu: yararlandığı kategori kılavuzları ve projeye özgü yerleşim
- `docs/sicil.md` — projenin kimliği ve hangi aşamada olduğu
- `docs/kararlar.md` — ürün sahibinin kararları
- `specs/` — alan tanımı, yol haritası ve gereksinim belgeleri

Proje kurum şablonuyla (kt-scaffold) aynı yapıdadır; şablonun denetim katmanı henüz takılı değildir. `app/`,
`schema/` ve `e2e/` altındaki bazı belgeler şablonun `scripts/` betiklerinden söz eder; o betikler
entegrasyonla gelir, o güne kadar aynı işleri `vc.py` yapar. Entegrasyon:
`docs/standart/08-sablona-entegrasyon.md`.
