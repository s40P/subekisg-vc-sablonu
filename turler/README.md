# Proje türleri: iskeletten farklar

Türlerin ne olduğu ve hangisinin ne zaman seçildiği `standart/03-teknoloji-ve-yapi.md` içindedir. Bu klasör
taslağın bakımı içindir: yerel ve statik türün iskeletten nasıl kurulduğunu tutar. Kurmayı
`araclar/yeni_proje.py` yapar.

| Tür | Nasıl kurulur |
|---|---|
| tam | `iskelet/` olduğu gibi |
| yerel | `iskelet/` kopyalanır; `yeni_proje.py` içindeki `YERELDE_YOK` listesi (arka uç, Docker, giriş, şema, kurum şablonu kaydı) silinir; `yerel/` üstüne konur; kökteki `vc.py` bu klasördeki `vc.py` olur |
| statik | `iskelet/` içinden yalnız `STATIKTE_OLAN` parçalar (asistan dosyaları, belgeler, tema aracı) ve ortak görünümün CSS dosyaları (`css/`) alınır; `statik/` üstüne konur; `vc.py` bu klasördeki olur |

İki türde de tema `vc_tema.py` ile yazılır ve `.claude/settings.json` izinleri bu klasördeki `vc.py`'nin
komutlarına daraltılır.

Bakım kuralları:

- `vc.py` içindeki çift tıklanan dosyalar ve paketleme bölümü `iskelet/vc.py` ile aynıdır; biri değişirse öteki
  de değişir.
- Ön yüzün ortak parçası (`components/ui/`, `tasarim/`) iskelette tek yerde durur; `yerel/` yalnız giriş
  olmadan çalışmak için değişen dosyaları (`App.tsx`, `main.tsx`, `Yerlesim.tsx`) ve tarayıcı deposunu taşır.
  Ortak parça giriş bilgisine (`useAuth`) bağlanmaz; giriş `Yerlesim` üzerinden verilir.
- Değişiklikten sonra üç türde de deneme projesi kurulur (otomatik denetim üçünü de kurar).
