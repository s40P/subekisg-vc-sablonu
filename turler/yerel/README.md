# VC Ornek Proje

VC ornek proje amaci

Bu proje yalnız bu bilgisayarda çalışır ve yayınlanmaz; Docker gerekmez, gereken Python ve Node.js (ekranı çalıştıran program). Girilen bilgi tarayıcının belleğinde durur; tarayıcı verisini silmek bilgiyi de siler. Önemli bilgiyi ekrandaki dışarı alma düğmesiyle (varsa) ya da paketle yedekleyin.

## Açmak ve kapatmak

Terminal bilmeniz gerekmez. Proje klasöründe çift tıklanan iki dosya vardır (Windows'ta `.bat`, macOS'ta
`.command`, Linux'ta `.sh`). Bu dosyalar Git'e girmez; her bilgisayarda Claude ya da `python vc.py hazirlik` o
bilgisayarın sistemine göre yazar:

| Dosya | Ne yapar |
|---|---|
| `Projeyi-Ac` | Bilgisayarı denetler, eksik program varsa ne yapılacağını söyler; Projeyi açar ve tarayıcıda gösterir (ilk açılışta ekranın paketleri bir iki dakikada iner) |
| `Projeyi-Kapat` | Projeyi durdurur |

Pencere kapansa da proje açık kalır; kapatmak için `Projeyi-Kapat`. 8080 portu başka bir uygulamadaysa boş bir
portu kendisi seçer ve adresi yazar. macOS'ta dosya ilk kez açılırken uyarı çıkarsa dosyaya sağ tıklayıp "Aç" deyin.

## Claude ile çalışmak

Claude masaüstü uygulamasında bu klasörü açın ve ne istediğinizi yazın; komutları asistan çalıştırır. Temayı
değiştirmek ya da yan tema eklemek için Claude'a "temaları göster" demeniz yeterli.

## Paylaşmak ve yedek

Claude'a "projeyi paketle" deyin: proje klasörünün yanına bir zip yapılır. Zip'i Drive gibi bu bilgisayarın dışında
bir yere koyun. Alan kişi zip'teki `ONCE-BENI-OKU.txt` dosyasındaki adımlarla projeyi açar.

## Komutlar

| İş | Komut |
|---|---|
| Bilgisayar hazır mı | `python vc.py hazirlik` |
| Aç, kapat | `python vc.py ac`, `python vc.py kapat` |
| Denetim | `python vc.py denetle` (teslimden önce `denetle tam`) |
| Temalar | `python vc.py tema onizle`, `python vc.py tema sec <ana> [yan,yan]` |
| Ortak ekran parçalarının canlı örnekleri | http://localhost:8080/tasarim |

## Belgeler

- `CLAUDE.md` — asistanın bu projede uyacağı kısa yönerge
- `docs/standart/` — ekip standardı; `docs/temalar/` — renk temaları
- `docs/kilavuz/kategori.md` — bu projenin ekran kılavuzu
- `docs/sicil.md`, `docs/kararlar.md` — projenin kimliği, aşaması ve kararları
- `specs/` — alan tanımı, yol haritası ve gereksinim belgeleri
