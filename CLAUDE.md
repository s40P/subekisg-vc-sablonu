# VC Proje Taslağı — asistan yönergesi

Bu klasör bir proje değil, ekibin yeni projelere başlarken kullandığı taslaktır. Giriş: `README.md`.

## Bu kopya kimin

- **Klasörde `.taslak-gelistirme` dosyası varsa** burası taslağın bakım kopyasıdır. Aşağıdaki güncelleme
  kurallarıyla çalış; kullanıcı proje kurmak istediğini açıkça söylemedikçe kurulumu başlatma.
- **Dosya yoksa** kullanıcı taslaktan proje kurmak istiyordur. İlk mesajı ne olursa olsun `KURULUM.md`
  dosyasını oku ve uygula. Kullanıcı taslağın kendisini değiştirmek istediğini açıkça söylerse güncelleme
  kurallarıyla çalış.

## Her zaman

- Kullanıcıyla Türkçe ve sade dille konuş; teknik terimin yanına kısa açıklamasını yaz. Sonuçla başla.
- Karar kullanıcınındır: seçenekleri sonuçlarıyla sor, önerini belirt. Verilen kararı ilgili belgeye işle;
  bekleyen karar `ACIK-KARARLAR.md` dosyasında durur.
- Kayıt (`commit`) ve gönderme (`push`) yalnız istenince.
- Kurum şablonu için "fabrika" deme; "şablon" ya da "boilerplate", sahipleri için "şablonu yöneten ekip".

## İki tür iş

**Yeni proje kurmak:** `KURULUM.md` (ya da `/vc-yeni-proje`). Proje bu klasörün içine kurulmaz. Kullanıcılar
kurulumu boş bir klasöre koydukları `paylasim/CLAUDE.md` dosyasıyla başlatır; o dosya kısa kalır, adımlar
`KURULUM.md` içinde durur. Oturum bu klasörde açıldıysa kurulum, `KURULUM.md` 0. adımda anlatıldığı gibi proje
klasöründe açılan yeni oturuma taşınır.

**Taslağı güncellemek:** aşağıdaki kurallarla.

## Taslağı güncelleme kuralları

- **Tek sahip.** Her kuralın tek bir evi vardır: ilke ve yöntem `standart/`, kategoriye özgü fark
  `kategoriler/`, her oturumda yüklenen kısa özet `iskelet/CLAUDE.md` ve `iskelet/.claude/rules/`. Proje
  türlerinin tanımı `standart/03-teknoloji-ve-yapi.md`, yerel ve statik türün iskeletten farkı `turler/`
  (bkz. `turler/README.md`), renk temaları `temalar/`. Aynı kuralı iki yere uzun uzun yazma; özet ayrıntıya
  bağlantı verir.
- **Kısa tut.** `iskelet/CLAUDE.md`, `turler/yerel/CLAUDE.md` ve `turler/statik/CLAUDE.md` her oturuma
  yüklenir; 60 satırı geçmesin. Kural dosyaları yalnız ilgili
  klasörde çalışırken yüklenir; her biri bir ekranı geçmesin.
- **Belge sade Türkçedir**, tam cümleyle yazılır. Değişiklik günlüğü ve "tarihsel" bölüm eklenmez; belge bugün
  geçerli olanı söyler.
- **Örnek adlar korunur.** `iskelet/` ve `turler/` içindeki `VC Ornek Proje`, `VC ornek proje amaci`, `vc-ornek`,
  `vc_ornek`, `VCORNEK_`, `ornek-alan` ile `CLAUDE.md`, `docs/kararlar.md` ve `docs/sicil.md` içindeki
  `{{KATEGORI}}`, `{{TASLAK_SURUMU}}`, `{{KURULUM_TARIHI}}`, `{{ISLETIM_SISTEMI}}`, `{{PROJE_TURU}}`, `{{TEMA}}`
  yer tutucudur;
  `araclar/yeni_proje.py` bunları değiştirir. Yeni dosyada ürün adı gerekiyorsa aynı yer tutucuyu kullan.
  `paylasim/CLAUDE.md` deponun adresini (`s40P/subekisg-vc-sablonu`) içerir; depo taşınırsa orada güncellenir.
- **Tasarım değişikliği canlı örnekle gelir.** Yeni ortak parça ya da belirteç eklenirse
  `iskelet/app/frontend/src/pages/TasarimPage.tsx` içine örneği, `standart/04-tasarim.md` içine satırı eklenir.
  Yeni renk, yazı boyutu ya da boşluk basamağı kullanıcıya sorulur. Belirteç eklenirse `temalar/` altındaki
  bütün temalara değeri yazılır; yeni tema kullanıcıya sorulur ve karşıtlık kuralına uyar.
- **Değişiklikten sonra dene.** `iskelet/app/frontend` içinde `npm ci`, `npm run lint`, `npm run typecheck`,
  `npm test`; ekran değiştiyse tarayıcıda `/tasarim`. `vc.py`, `vc_uret.py`, `vc_wsl.py`, `vc_tema.py`,
  `turler/` ya da `yeni_proje.py` değiştiyse taslağın dışındaki geçici bir klasöre her tür için deneme projesi
  kurup `python vc.py ac` ve `python vc.py denetle tam` çalıştır. Deneme klasörünü, `node_modules` ve `dist` klasörlerini taslakta bırakma.
- **Otomatik denetim.** GitHub'a gönderilen her değişiklikte `.github/workflows/denetim.yml` bu denemelerin
  aynısını üç sistemde çalıştırır. PR'ı birleştirmeden önce sonucunun yeşil olduğuna bak; elle deneme yine yapılır.
- **Sürüm.** Projeleri etkileyen değişiklikte `SURUM` dosyasındaki numarayı artır.
- **Dağıtım.** Taslak herkese açık bir GitHub deposunda durur (https://github.com/s40P/subekisg-vc-sablonu); Drive'daki zip yedektir. GitHub'a göndermeden
  önce `python araclar/yayin.py denetle` çalıştır; Drive zip'ini `python araclar/yayin.py zip` yapar. Çift
  tıklanan dosyalar iskelette durmaz, `vc.py` her bilgisayarda o sisteme göre yazar. Taslağı kullananlar
  terminal bilmeyebilir; yeni bir adım eklerken Claude'a söyleyerek nasıl yapılacağını da yaz.
- **Üç sistem.** Windows, macOS ve Linux resmî olarak desteklenir; sisteme göre değişen her davranış `vc.py`
  içinde koşulludur.

## Uygulama çekirdeğini şablondan yenileme

`iskelet/app`, `iskelet/schema`, `iskelet/e2e` ve `iskelet/specs` kurum şablonunun ürettiği boş projeden gelir
(sürüm: `iskelet/.kt-scaffold/answers.yml` içindeki `generator_version`). Şablon ilerlediğinde:

1. Şablonun güncel sürümüyle boş bir klasöre proje üret (`kt-iskelet baslat`, örnek adlarla:
   `--urun-adi "VC Ornek Proje" --urun-kisa-adi vc-ornek --ana-alan ornek-alan --ortam-oneki VCORNEK_`).
2. Üretilen `app/`, `schema/`, `e2e/`, `specs/` ile taslaktakini karşılaştır. Şablonun değiştirdiği dosyaları
   al; taslağın kendi eklediği ya da değiştirdiği dosyaları koru: `src/tasarim/`, `src/components/ui/`,
   `src/components/Yerlesim.tsx`, `src/lib/format.ts`, `src/lib/menu.ts`, `src/pages/` altındaki sayfalar,
   `src/App.tsx`, `src/globals.css`, `src/locales/tr.json`, `index.html`.
3. Şablonun denetim katmanını (kurallar, ajanlar, kancalar, `scripts/`, `helm/`) taslağa alma.
4. `iskelet/vc_uret.py` içindeki "ŞABLONDAN ALINAN" bölümünü şablonun `src/kt_scaffold/operations.py`
   dosyasındaki karşılığıyla (`_slug`, `_insert_before_marker` … `_python_domain_files`) değiştir; elle
   düzeltme yapma. Şablonun ön yüz sayfası üreticisi (`frontend_page_new_operation`) değiştiyse dosya düzeni,
   rota kaydı ve test farklarını `sayfa` üreticisine işle.
5. Denemeleri çalıştır (deneme projesinde `python vc.py yeni alan` ve `yeni sayfa` dahil) ve `SURUM` numarasını
   artır.

Şablonun kendi klasörüne hiçbir şey yazma; yalnız oku.
