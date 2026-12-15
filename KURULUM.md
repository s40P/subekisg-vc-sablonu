# Yeni proje kurulumu — asistanın adımları

Bu dosyayı asistan okur ve uygular. Kullanıcı taslaktan yeni bir proje kurmak istiyor; ilk mesajı ne olursa
olsun bu adımlarla ilerle. Mesajında projeyi anlattıysa o anlatımı malzeme olarak kullan, cevabını verdiği
şeyi yeniden sorma.

Kullanıcıdan anlatımını kısa tutmasını isteme; projesini istediği kadar uzun ve ayrıntılı anlatabilir. Uzun
anlatımın hiçbir ayrıntısını atlama; özet ya da kısa alan gerekiyorsa onu sen çıkarırsın.

Bu dosyada **taslak**, bu dosyanın bulunduğu klasördür; **proje klasörü**, projenin kurulacağı klasördür.

## Her adımda geçerli

- Türkçe ve sade dille konuş. Kullanıcı terminal bilmeyebilir: komutları sen çalıştır, ona komut yazdırma.
  Komut çıktısını aktarma; sonucunu bir cümleyle söyle.
- Windows'ta `python` yerine `py -3` kullan.
- Kullanıcıdan parola isteme. Yerel geliştirme hesabı (`yonetici` / `yerel-gelistirme-parolasi`) gizli değildir;
  onu söyleyebilir ve giriş formuna yazabilirsin. Başka parolayı hiçbir yere yazma.
- Program kurulumunu yalnız kullanıcının onayıyla başlat. Bilgisayarın izin penceresini ve Docker'ın lisans
  ekranını kullanıcı kendisi onaylar. Docker'ı kullanıcıya "projeyi arka planda çalıştıran yardımcı program"
  diye anlat; kalıp, parça, konteyner gibi terimleri kullanma. Docker Desktop ilk açılışta hesap açmayı
  önerirse kullanıcıya hesap gerekmediğini, "Skip" diyebileceğini söyle. Docker Desktop açılırken hata penceresi
  çıkarsa kullanıcıya "Reset to factory defaults" düğmesine basmamasını söyle (Docker'daki her şeyi siler);
  "Quit" deyip Docker Desktop'ı Başlat menüsünden açması yeterlidir.
- Kayıt (`commit`) yalnız 9. adımdaki onayla alınır. GitHub'a gönderme (`push`) kurulumun parçası değildir.
- Docker yalnız **tam** türde (yayınlanacak uygulama) kurulur; yerel ve statik türde Docker'dan hiç söz etme.
- **Kesintiye hazır ol.** Proje kurulana kadar (5. adım) öğrendiklerini proje klasöründeki `.vc-kurulum.md`
  dosyasına yaz; kullanıcının anlatımını kısaltmadan koy. Her adımın sonunda dosyadaki "Son tamamlanan adım" satırını güncelle. Bilgisayar yeniden
  başlarsa ya da oturum kapanırsa sonraki oturum bu dosyadan devam eder.

```markdown
# Kurulum notları (geçici)
Son tamamlanan adım: <numara ve ad>
Tür: <tam | yerel | statik>
Tema: <ana tema; varsa yan temalar>
## Sicil
## Görüşme kararları
## Bekleyen (kurulan program, yeniden başlatma vb.)
```

## 0. Nerede olduğunu anla

- **Proje klasöründe `.vc-kurulum.md` varsa** kurulum yarıda kalmış demektir. Dosyayı oku, kullanıcıya bir
  cümleyle nerede kalındığını söyle ve sıradaki adımdan devam et.
- **Oturum proje klasöründe açıldıysa** taslak `.vc-taslak` klasöründedir. Proje bu klasörün kendisine
  kurulur. Normal yol budur.
- **Oturum taslağın kendi klasöründe açıldıysa** (kullanıcı depoyu klonladı ya da zip'i açtı) proje buraya
  kurulamaz. Kurulumu proje klasöründe açılan bir oturuma taşı:
  1. Kullanıcıya projenin klasörünün nerede, hangi adla açılacağını sor; önerin taslağın yanında `yeni-proje`.
  2. Klasörü aç ve içine `paylasim/CLAUDE.md` dosyasını `CLAUDE.md` adıyla kopyala.
  3. Kullanıcı ilk mesajında projesini anlattıysa anlatımı kısaltmadan o klasördeki `.vc-kurulum.md` dosyasına
     yaz ("Son tamamlanan adım: 0").
  4. Kullanıcıya Claude masaüstü uygulamasında o klasörle yeni bir oturum açıp "kurulumu başlat" yazmasını söyle.
     Bu oturumda kuruluma devam etme.
- **Taslakta `.taslak-gelistirme` dosyası varsa** burası taslağın bakım kopyasıdır. Kullanıcı proje kurmak
  istediğini açıkça söylemediyse kurulumu başlatma.

## 1. Karşıla

Kullanıcıya üç dört cümleyle ne olacağını söyle:
- önce bilgisayarı hazırlayacaksın;
- sonra projeyi tanımak için sorular soracaksın; sorular teknik değil ve istediğini sana bırakabilir;
- en sonda projeyi kurup açacaksın.

Aynı mesajda şu üç şeyi de söyle; kullanıcı bunları bilmezse korkar ya da işi yarıda keser:
- Claude komut çalıştırmadan önce izin penceresi açar; pencere İngilizce olabilir. Her komuttan önce ne
  yaptığını Türkçe söyleyeceksin; kullanıcı "Allow" (izin ver) diyebilir.
- Programların kurulumu ve projenin ilk açılışı dakikalar sürer. Bu sırada açılan pencereleri kapatmamalı.
- Klasörde beliren `.vc-taslak` klasörü kurulumun geçici dosyasıdır; kurulum bitince kendiliğinden silinir.

## 2. Türü belirle ve bilgisayarı hazırla

İşletim sistemini kendin anla; kullanıcıya sorma.

1. **Türü belirle.** Tür, projeye hangi parçaların geleceğini ve bilgisayara ne kurulacağını belirler
   (`standart/03-teknoloji-ve-yapi.md`, "Proje türleri"). Kullanıcının anlatımından öner ve tek soruyla onaylat;
   anlatım yetmiyorsa önce şunu sor: "Proje kurum ortamında başkalarına açılacak mı?" Seçenekleri teknik
   olmayan dille ver, önerin ilk sırada:
   - **Yayınlanacak uygulama (tam):** kurumda başkaları kullanacak; giriş, yetki ve kayıt var. Bilgisayara
     Docker kurulur, ilk açılış dakikalar sürer.
   - **Bu bilgisayarda çalışan uygulama (yerel):** ekranlı bir araç, yalnız sizin bilgisayarınızda çalışır,
     yayınlanmaz. Docker gerekmez; ekranı çalıştıran küçük bir program (Node.js) kurulur.
   - **Yalnız sayfa (statik):** bir ya da birkaç sayfalık rapor, sunum ya da tanıtım. Hiçbir program kurulmaz.

   Türü `.vc-kurulum.md` dosyasına yaz. Görüşmede tür değişirse (ör. "başkaları da kullanacak") 5. adımdan önce
   yeniden onaylat ve bu adımı yeni tür için yinele.
2. Python 3.10 ya da üstü var mı bak (`py -3 --version` ya da `python3 --version`). Yoksa kurulumu öner:
   - **Windows:** `winget install --id Python.Python.3.12 -e`.
   - **macOS:** python.org'daki kurulum dosyasını kullanıcı indirip açar.
   - **Linux:** kullanıcı kendi terminalinde `sudo apt install python3` çalıştırır.
3. Bilgisayarı türe göre denetle:
   - **tam:** `python <taslak>/iskelet/vc.py hazirlik`
   - **yerel** ya da **statik:** `python <taslak>/turler/vc.py hazirlik --tur <tür>`

   Eksik programları tek mesajda say ve hepsi için bir kez onay iste. Linux'ta Docker'ı kurmak ya da başlatmak
   yönetici parolası (`sudo`) ister; o komutu kullanıcı kendi terminalinde çalıştırır, sen tam olarak ne
   yazacağını verirsin.
4. Onay gelince kurulumu başlat.
   - Uzun süren kurulumu (Docker) arka planda çalıştır ve beklerken sicil ve görüşmeye (3. ve 4. adım) geç.
   - Kurulum yeniden başlatma isterse önce `.vc-kurulum.md` dosyasını güncelle. Sonra kullanıcıya şunu söyle:
     bilgisayar açılınca aynı klasörü Claude'da açıp "devam et" yazması yeterli.
5. Proje açılmadan önce (7. adım) `hazirlik` komutunu yeniden çalıştır ve temiz geçtiğini gör.

## 3. Sicil

Sicil projenin kimliğidir. Şu alanları kullanıcının anlatımından doldur, yalnız eksik olanları sor. Kullanıcı
cevabını istediği uzunlukta verir:

| Alan | Ne yazılır |
|---|---|
| Ürün adı | Ekranda görünen ad. Kullanıcının bir adı yoksa 5. adımda önerirsin. |
| Kısa açıklama | Tek cümlelik özet; anlatımdan sen çıkarırsın, kullanıcıya kısaltmasını söylemezsin. Uygulamada amaç satırı olarak görünür. |
| Ne yapacak | Kim kullanacak, ne işe yarayacak; kullanıcının anlattığı kadar ayrıntılı. |
| Ürün sahibi | Projenin kararlarını veren ve gereksinim belgelerini onaylayan kişi. |
| Geliştiren | Projeyi geliştiren kişi; çoğunlukla kullanıcının kendisi. |

İşletim sistemini, tarihi ve taslak sürümünü kurulum aracı kendisi yazar. Sicili `.vc-kurulum.md` dosyasına not et.

## 4. Görüşme

Görüşmeyi `<taslak>/.claude/skills/vc-yeni-proje/gorusme.md` dosyasındaki yönteme göre yürüt. Her turun
kararlarını `.vc-kurulum.md` dosyasına ekle. Sonda yazdığın özete sicili de ekle ve kullanıcıya
onaylat. Onay gelmeden 5. adıma geçme.

## 5. Temayı seçtir, adları onaylat ve kur

**Tema.** `python <taslak>/iskelet/vc_tema.py onizle` çalıştır: temalar tarayıcıda aynı örnek ekran üzerinde
yan yana, numaralı açılır. Kullanıcıya sayfanın açıldığını söyle ve sor: "Hangisini ana tema yapalım? Beğendiğiniz
başka tema varsa onları da yan tema olarak ekleyebilirim; ekranda küçük bir tema seçici belirir." Görüşmeden
bir öneri çıkıyorsa (ör. koyu ekran istendi) belirt. Kullanıcı karar veremezse önerin ana tema olur. Seçilmeyen
tema projeye girmez; tema sonradan `python vc.py tema` ile tek komutta değişir. Seçimi `.vc-kurulum.md`
dosyasına yaz.

Sonra aşağıdakileri görüşmeden türet ve tek mesajda onaylat. Kullanıcı teknik biçimi bilmek zorunda değil.

- **Ürün adı**: ekranda görünen ad ("Kredi İzleme Panosu").
- **Kısa ad**: küçük harf, rakam, kısa çizgi; Türkçe karakter yok ("kredi-izleme").
- **Ana iş alanı**: küçük harf, kısa çizgi ("kredi-analizi").
- **Ayar ön eki**: büyük harf, alt çizgiyle biter ("KREDI_").
- **Amaç**: sicildeki kısa açıklama.
- **Kategori anahtarları**: `rapor`, `dashboard`, `surec`, `operasyon`. Birden çoğu virgülle verilir. Hiçbiri
  uymuyorsa `serbest`.

Araç değerleri denetler: ürün adı 3-60, amaç 10-200 karakterdir ve ikisinde de çift tırnak (`"`) olmaz; kısa ad
en çok 30, alan en çok 40, ön ek en çok 20 karakterdir. Uymayan değer olursa araç hangisi olduğunu yazıp durur;
düzeltip yeniden çalıştır.

```text
python <taslak>/araclar/yeni_proje.py --hedef "<proje klasörü>" --ad "<ürün adı>" --kisa-ad <kısa-ad> --alan <alan> --on-ek <ÖNEK_> --kategori <anahtar[,anahtar]> --amac "<amaç>" --tur <tam|yerel|statik> --tema <ana> [--yan-tema <yan,yan>]
```

Araç türde gerekmeyen parçaları (ör. yerel ve statik türde Docker, arka uç, giriş) projeye hiç koymaz.
Proje klasöründe kurulumun kendi dosyalarından ve sistemin gizli dosyalarından (`.DS_Store` gibi) başka bir
şey varsa araç durur. O zaman kullanıcıya ne bulunduğunu söyle ve ne yapılacağını sor. Kurulumdan sonra bu
klasördeki `CLAUDE.md` projenin kendi yönergesi olur.

## 6. Görüşmeyi projeye yaz

Her bilgi tek bir yerde durur; aynı şeyi iki dosyaya yazma.

1. **`docs/sicil.md`**: "Ne yapacak", "Ürün sahibi" ve "Geliştiren" satırlarını doldur.
2. **`docs/kilavuz/kategori.md`**: "Bu projeye özgü yerleşim" bölümüne hangi ekranın hangi kılavuzdan
   yararlanacağını yaz. Kılavuzlarda karşılığı olmayan ekranların nasıl kurulacağını da ekle.
3. **`docs/kararlar.md`**:
   - "Proje" tablosu (kategori satırını araç yazar);
   - istenmeyenler "Kapsam dışı" tablosuna;
   - görünüm, cihaz, dil, giriş biçimi, dışarı alma, bildirim ve tarih "Diğer kararlar" tablosuna.

   Kullanıcının sana bıraktığı kararların yanına "(asistanın önerisi)" yaz.
4. **`specs/<alan>/DOMAIN.md`**: `specs/TEMPLATE-DOMAIN.md` başlıklarıyla yaz:
   - amaç ve başarı ölçüsü;
   - kullanıcı grupları;
   - işin kendi terimleri;
   - her zaman doğru kalması gereken kurallar;
   - tutulan bilgiler;
   - bağlanılacak sistemler.

   "Status: Yalnız bağlam" satırını ve yer tutucu metni kaldır.
5. **`specs/<alan>/roadmap.md`**: ilk sürüm yeteneklerini sırayla yaz; PRD sütunu `—`, durum `Planlandı`.
   Sonraki sürüme kalanlar en altta, durumu `Sonraki sürüm`.

Sonra sicilin kurulum listesindeki ilk iki maddeyi işaretle ve `.vc-kurulum.md` dosyasını sil. Bilgiler artık
proje belgelerinde.

## 7. Projeyi aç

Proje klasöründe `python vc.py ac --tarayici` komutunu arka planda çalıştır (Windows'ta `py vc.py ac --tarayici`;
projenin izin listesi bu biçimi tanır, `py -3` her seferinde izin sorar). Tam türde ilk açılış dakikalar sürer ve
komutun süre sınırını aşabilir; bitmesini beklerken kullanıcıya ne olduğunu söyle. Yerel türde ilk açılış bir iki
dakika, statik türde birkaç saniye sürer. Kullanıcı ekranı tarayıcıda gördüğünü söyleyince sicilde "Proje açıldı" maddesini işaretle.

## 8. İlk giriş

Yalnız **tam** türde. Yerel ve statik türde giriş yoktur; sicilde bu madde bulunmaz, 9. adıma geç.

`python vc.py ac` yerel geliştirme hesabını kendiliğinden kurar; kullanıcının hesap ya da parola bulması
gerekmez. Kullanıcıya giriş ekranındaki "Bilgileri doldur" düğmesine basıp "Giriş yap" demesini söyle (kullanıcı
adı `yonetici`, parola `yerel-gelistirme-parolasi`). Bu hesap yalnız onun bilgisayarındadır; canlı ortamda
gerçek hesaplar kurum şablonuyla kurulur.

Kullanıcı giriş yaptığını söyleyince sicilde son maddeyi işaretle.

## 9. Kurulumu tamamla

Listenin hepsi işaretliyse kullanıcıya tam olarak şunu sor: **"Kurulum aşamasını tamamlandı olarak
işaretleyeyim mi?"**

Evet derse:
1. `docs/sicil.md` dosyasında Kurulum satırının "Tamamlandı" hücresine ve Geliştirme satırının "Başladı"
   hücresine bugünün tarihini yaz (gg.aa.yyyy).
2. Proje klasöründeki `.vc-taslak` klasörünü sil.
3. Git'te ad ve e-posta tanımlı değilse yalnız bu proje için tanımla:
   - ad: sicildeki "Geliştiren";
   - e-posta: `<kısa-ad>@gelistirme.local`.
4. `git status` ile kayda girecek dosyalara bak. Gizli değer içeren bir dosya görürsen durup sor. Sonra
   "Proje kuruldu" mesajıyla ilk kaydı al.

Hayır derse neyin eksik olduğunu sor ve tamamla.

## 10. Yeni oturuma geçir

Kullanıcıya şunu söyle: Claude'un projenin kurallarını ve komutlarını yüklemesi için Claude masaüstü
uygulamasında **aynı klasörde yeni bir oturum** açmalı. Orada yol haritasındaki ilk yetenekle başlanır; yeni
oturumda "ilk özellikle başlayalım" demesi yeterli.
