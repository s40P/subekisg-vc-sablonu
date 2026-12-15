# Proje akışı: fikirden canlıya

Bir projenin ilk günden canlıya çıkışına kadar hangi aşamalardan geçtiğini, her aşamada kimin ne yaptığını ve
aşamanın ne zaman bittiğini anlatır. Ayrıntılı kurallar bu klasördeki diğer belgelerdedir; bu rehber sırayı ve
geçişleri verir.

**Dayanağı.** Rehber ilk projemizden (nakit işlemler panosu) çıkarıldı. O projede geliştirme, kurum şablonuna
geçiş, yerel kurulumun yükseltilmesi, deponun GitHub'a gönderilmesi ve kuruma destek talebi yaşandı; bu kısımlar
deneyime dayanır. Kurumun kendi ortamındaki adımlar (kümeye dağıtım, güvenlik taraması, gerçek veriyle ilk
çalıştırma) henüz yaşanmadı; o kısımlar kurum şablonunun kurallarından yazıldı ve metinde
**(henüz yaşanmadı)** diye işaretlendi. İlk canlı çıkıştan sonra bu işaretler deneyimle değiştirilmelidir.

## Bir bakışta

| Aşama | Amaç | Aşama ne zaman biter |
|---|---|---|
| 1. Kurulum | Projeyi tanımlamak ve çalışır hâlde açmak | Proje açılıyor, sicil ve yol haritası yazılı, ilk kayıt alınmış |
| 2. Geliştirme | Yol haritasındaki yetenekleri tek tek yapmak | İlk sürümün bütün yetenekleri çalışıyor ve ürün sahibi görmüş |
| 3. Teslim | Projeyi olgunlaştırmak: tam denetim, uçtan uca deneme, belgeler | Ürün sahibi "kuruma gönderilebilir" diyor |
| 4. Entegrasyon | Kurum şablonunun denetim katmanını projeye takmak | Şablonun kalite kapısı ve yönetilen incelemesi geçiyor |
| 5. Kuruma gönderme | Depoyu paylaşmak ve canlıya alma desteği istemek | Kurum projeyi sürecine almış |
| 6. Canlıya çıkış | Kurum ortamında gerçek veriyle çalıştırmak | Kullanıcılar giriş yapıp gerçek veriyi görüyor |
| 7. Canlıdan sonra | Değişiklik, yeni veri ve güncellemeleri yönetmek | Sürekli |

Yayınlanmayan projede (yerel uygulama ve statik sayfa; [03-teknoloji-ve-yapi.md](03-teknoloji-ve-yapi.md))
akış teslimde biter: 4-7. aşamalar ve giriş adımları yoktur.

Aşamanın başlangıç ve bitiş tarihi projenin `docs/sicil.md` dosyasına yazılır; sicildeki "Kurumda" satırı
buradaki 5, 6 ve 7. aşamaları kapsar. Bir aşamadan çıkış koşulu
sağlanmadan sonrakine geçilmez; en pahalı hatalar atlanan aşamalardan çıktı.

## Kim ne yapar

| Rol | Sorumluluk |
|---|---|
| **Ürün sahibi** | Kapsamı, ekran metinlerini, görünümü ve önceliği belirler. Gereksinim belgelerini onaylar. Her aşamanın bittiğine o karar verir. |
| **Geliştiren** | Asistanla çalışan kişi. Çoğu projede ürün sahibiyle aynı kişidir. Projeyi açar, asistana işi anlatır, sonucu kontrol eder. |
| **Asistan (Claude Code)** | Belgeyi ve kodu yazar, denetimleri çalıştırır, seçenekleri sonuçlarıyla sunar. Karar vermez; kararı kayda geçirir. |
| **Şablonu yöneten ekip** | Kurum şablonunun (boilerplate) sahibidir. Şablondaki sorunlar ve istisnalar onlara iletilir. |
| **Kurumdaki canlıya alma ekibi** | Depoyu kurum hesabına alır, güvenlik taramasını ve dağıtımı yapar, ortam bilgilerini verir. |

---

## 1. Kurulum

**Amaç.** Kod yazmadan önce projenin ne olduğunu netleştirmek ve boş projeyi çalışır hâlde açmak.

**Adımlar**

1. **Kurulumu başlat.** Kullanıcı Claude masaüstü uygulamasında boş bir klasör açar, içine ekipten aldığı
   kurulum dosyasını (`CLAUDE.md`) koyar ve "Dosyaları incele ve kurulumu başlat" yazar. Ayrıntı taslağın
   `README.md` ve `KURULUM.md` dosyalarındadır.
2. **Türü belirle ve bilgisayarı hazırla.** Asistan anlatımdan projenin türünü (tam, yerel, statik) önerir ve
   onaylatır; tür, kurulacak programı belirler (Docker yalnız tam türde). Asistan eksik programları
   (`python vc.py hazirlik`) bulur ve kullanıcının onayıyla kurar. Kullanıcı yalnız bilgisayarın izin
   penceresini onaylar.
3. **Projeyi anlat ve görüş.** Asistan teknik olmayan sorular sorar (`/vc-yeni-proje` yöntemiyle):
   - amaç ve başarı ölçüsü;
   - kullanıcılar;
   - ekranlar;
   - tutulacak bilgi;
   - görünüm;
   - ilk sürümün kapsamı;
   - istenmeyenler.
4. **İlk gün kararlarını ver.** Bunlar sonradan değiştirilmesi pahalı kararlardır:
   - **Tür** (tam, yerel, statik): hangi parçaların geleceğini belirler.
   - **Kategori** (rapor, dashboard, süreç takip, operasyon): yerleşimi ve ekran dilini belirler.
   - **Adlar** (ürün adı, kısa ad, iş alanı, ayar ön eki): yüzlerce dosyaya yazılır.
   - **Geliştirme verisi** (uydurma ya da ürün sahibinin verdiği örnek dosya; gerçek veri yalnız kurum
     ortamında): [07-veri-ve-guvenlik.md](07-veri-ve-guvenlik.md).
   - **Yetkiler** (yalnız tam türde): kim görür, kim değiştirir.

   Tema da kurulumda seçilir: asistan temaları tarayıcıda gösterir, kullanıcı ana temayı ve isterse yan
   temaları seçer ([04-tasarim.md](04-tasarim.md)). Tema sonradan tek komutla değişir.
5. **Kur ve görüşmeyi belgelere yaz.** Asistan projeyi açılan klasöre kurar. Kararlar `docs/kararlar.md`, alan
   tanımı `specs/<alan>/DOMAIN.md`, ilk sürümün yetenekleri sırasıyla `specs/<alan>/roadmap.md` dosyasına girer.
6. **Aç ve giriş yap.** Proje tarayıcıda açılır. Tam türde giriş için yerel geliştirme hesabı kendiliğinden
   kurulur; kullanıcı hesap ya da parola uydurmaz ([07-veri-ve-guvenlik.md](07-veri-ve-guvenlik.md)). Yerel ve
   statik türde giriş yoktur.
7. **İlk kaydı al** (`commit`: değişikliklerin proje geçmişine kalıcı olarak eklenmesi).

**Biter:** proje tarayıcıda açılıyor, sicil ve yol haritası yazılı, ilk kayıt alınmış.

**İlk projeden dersler**

- İlk proje kurum şablonu olmadan başladı ve sonradan taşındı; taşıma 75 kayıt sürdü. Taslakla kurulan proje
  baştan şablonla aynı yapıdadır.
- "İstenmeyenler" listesi baştan yazılmadığı için aynı öneriler tekrar tekrar gündeme geldi. Kapsam dışı
  bırakılan her konu `docs/kararlar.md` dosyasına yazılır ve asistan onu bir daha önermez.

---

## 2. Geliştirme

**Amaç.** Yol haritasındaki yetenekleri sırayla, her biri baştan sona çalışır biçimde yapmak.

**Bir yeteneğin döngüsü** (`/vc-ozellik`; ayrıntı: [02-calisma-yontemi.md](02-calisma-yontemi.md))

1. **Tanım.** Ürün sahibi ne istediğini anlatır; asistan belirsiz noktaları seçenekleriyle sorar.
2. **Kısa gereksinim belgesi.** Tek sayfa: ne yapar, nasıl kabul edilir, hangi kararlar alındı. Ürün sahibi
   onaylar; onaysız belgeyle koda başlanmaz.
3. **Kod.** Veritabanı, arka uç, API ve ekran aynı iş paketinde yapılır; yarım katman bırakılmaz.
4. **Hızlı denetim.** `python vc.py denetle` (saniyeler).
5. **Görsel kalite denetimi.** Ekran değiştiyse `/vc-gorsel-denetim`: gerçek tarayıcıda, üç genişlikte.
6. **Göster.** Ürün sahibi ekranı kendi gözüyle görür. Beğenmediğini söyler; görsel denemeler ayrı kayıt olduğu
   için tek başına geri alınır.
7. **Kayıt.** Ürün sahibi isteyince iş paketi tek kayıt olarak alınır.

**Bu aşamada sürekli geçerli olanlar**

- **Kararlar yazılır.** Sohbette kalan karar bir sonraki oturumda yoktur.
- **Toplu metin değişikliği önce/sonra listesiyle onaya sunulur** ([05-metin-ve-dil.md](05-metin-ve-dil.md)).
- **Bir şey kaldırıldığında her yerde taranır:** bütün sayfalar, filtreler, indirilen dosyalar, API yanıtları.
- **Eklenen her paket `docs/bagimliliklar.md` dosyasına yazılır**; entegrasyonda kurum kabulü gerekir.
- **Uydurma veriden çıkan rakam gerçek bulgu sayılmaz**, ekran metnine konmaz.
- **Ürün sahibinin açık bıraktığı uygulamaya dokunulmaz**; deneme ayrı portta yapılır.

**Ara gösterimler.** Proje, hedef kitlesinden birine (ilk projede genel müdür yardımcısı düzeyine) erken
gösterilir. Bu gösterim kapsamı en çok değiştiren olaydı: bazı analizler kapsam dışı kaldı, gösterim dili
değişti (çarpan yerine yüzde, istatistik terimi yerine sade ad). Geri bildirim aynı gün karara çevrilir ve
yazılır.

**Biter:** yol haritasındaki ilk sürüm yeteneklerinin hepsi çalışıyor ve ürün sahibi her birini görmüş.

**İlk projeden dersler**

- **Sade, yapının aynı kalıp fazlalığın azalmasıdır.** Sadeleştirme istenince kartlar ve ayrıntı silindi; ürün
  sahibi "metinler azalsın demiştik, her şeyi azalttın" dedi. Sıfırdan yeni iskelet önerisi de reddedildi.
- **Kaldırma yarım kaldı.** Üç bölge yalnız bir sayfadan kaldırılıp "kaldırıldı" dendi; başka üç sayfada
  duruyordu. Ürün sahibi kendisi fark etti.
- **Altmış metin sormadan değiştirildi.** Liste sonradan gösterilince hepsi onaylandı, ama güven zedelendi.
- **Bir biçim değişikliği başka sayfalardaki içeriği gizledi.** Değişiklikten sonra bütün sayfalarda görünen
  içerik eskisiyle karşılaştırılmalıdır.
- **Belgeler sona bırakıldı.** On üç gereksinim belgesi şablona geçerken koddan geriye doğru yazıldı; içlerinde
  eski dosya yolları ve yanlış vaatler çıktı. Belge koddan önce yazılırsa bu iş hiç doğmaz.

---

## 3. Teslim

**Amaç.** Çalışan projeyi kuruma gönderilecek olgunluğa getirmek. Bu aşamada yeni yetenek eklenmez. Projede bu
işi `/vc-teslim` yürütür; ölçütler [06-kalite.md](06-kalite.md) içindedir.

**Adımlar**

1. **Tam denetim.** `python vc.py denetle tam`: testler, veritabanı uyumu, API sözleşmesi, yayın derlemesi.
2. **Uçtan uca deneme.** Ana akışlar gerçek tarayıcıda, yerel geliştirme hesabıyla baştan sona yürütülür.
   Kalıcı senaryoları `/vc-akis-testi` yazar ve çalıştırır; şablonun kalite kapısı her alanın senaryosunu arar.
   Her rol ayrı denenir; en az yetkili rolün göremediği sayfaların arka uçta da kapalı olduğu doğrulanır.
3. **Bağımsız inceleme.** `vc-inceleyici` ajanı bu teslimin değişikliklerini gereksinim belgelerine ve
   standarda göre inceler; önemli bulgu düzeltilmeden "hazır" denmez.
4. **Hata ve durum metinleri turu.** Bütün hata, boş durum ve uyarı iletileri tek seferde gözden geçirilir:
   ne olduğunu ve kullanıcının ne yapabileceğini söylüyor mu, teknik ayrıntı sızdırıyor mu.
5. **Güvenlik gözden geçirmesi.** Dosya yükleme sınırları, parametreli sorgular, kullanıcının girdiği her
   alanın denetimi, kayıtlarda (log) hassas veri olmaması ([07-veri-ve-guvenlik.md](07-veri-ve-guvenlik.md)).
6. **Belgeleri güncelle.** Her gereksinim belgesi bugünkü davranışı anlatıyor ve onaylı. Kod ile belge
   uyuşmuyorsa hangisinin doğru olduğuna ürün sahibi karar verir.
7. **Kurulum ve kullanım belgesi.** Projeyi ilk kez gören biri yalnız belgeye bakarak açabilmelidir.
8. **Temiz kurulum provası.** Proje boş bir klasöre ve boş bir veritabanına baştan kurulur. Daha önce çalışan
   bir kurulum varsa yükseltme de prova edilir: yedek, yükseltme, verinin korunduğunun kontrolü.
9. **Ürün sahibi kabulü.** Ürün sahibi projeyi kendi hesabıyla gezer ve "kuruma gönderilebilir" der.

**Biter:** tam denetim temiz, ana akış senaryoları geçiyor, prova başarılı, belgeler onaylı, ürün sahibi kabul
etmiş.

**İlk projeden dersler**

- **Prova işe yaradı.** Yükseltme üç kez prova edildi. Prova döneminde iki sorun canlıdan önce düzeltildi:
  eski verinin birden çok kez aktarılabilmesi ve bir ayar eksikliği yüzünden arayüzden başlatılan
  hesaplamanın çalışmaması.
- **Asistan yalnız yerel geliştirme hesabıyla girer.** Gerçek hesapların parolasını yazmaz; kurum ortamındaki
  gerçek hesapla son kontrol ürün sahibinindir.
- **Komutla denenen ile kullanıcının çalıştırdığı aynı olmalı.** İlk projede testler ayrı bir ortamda geçti;
  ürün sahibinin kullandığı açılış betiği yeni kodla ilk kez onun elinde çalıştı ve eski paket klasörü
  yüzünden hata verdi. Kullanıcının çalıştıracağı yol, teslimden önce aynen o yolla denenir.
- **Kaldırılacak görünen dosyalar geliştirme için gerekli olabilir.** Temizlik teslimde değil, karar verilerek
  yapılır.

---

## 4. Entegrasyon

**Amaç.** Kurum şablonunun denetim katmanını projeye takmak. Ayrıntı ve adımlar:
[08-sablona-entegrasyon.md](08-sablona-entegrasyon.md); projede `/vc-entegrasyon`.

**Önce bilinmesi gerekenler**

- Entegrasyondan sonra her kayıt yönetilen incelemeden (12 uzman ajanın denetimi) geçer. Bu yavaş ve kullanım
  kotasını tüketen bir adımdır. İlk projede tek günde kota sınırı aşıldı.
- Bu yüzden entegrasyon, geliştirme bittikten sonra yapılır ve sonrasında işler az sayıda, dolu kayıtla
  ilerletilir.
- **Geçiş öncesi tarama.** Başlamadan önce `vc-inceleyici` ajanı bütün projeyi "geçiş öncesi" kipinde tarar.
  Bulgular projenin kendi klasöründe, yönetilen inceleme olmadan ucuza düzeltilir; önemli bulgu kalmadan
  entegrasyona başlanmaz.
- Windows'ta şablonun yönetilen incelemesi çalışmaz; proje bir kez WSL'e (Windows'un içinde çalışan Linux
  ortamı) taşınır ve orada sürer.

**Adımların özeti**

1. Şablonun güncel sürümüyle boş proje üretilir; projenin kodu, geçişleri ve belgeleri içine alınır.
2. Taslağa özgü araçlar ayrılır; yerlerini şablonun betikleri alır.
3. Eklenen paketler kurumun kabul kaydına işlenir.
4. Her gereksinim belgesine plan ve görev listesi eklenir.
5. Dağıtım değerleri yazılır (kurumdan alınır, uydurulmaz).
6. Şablonun kalite kapısı çalıştırılır, bulgular düzeltilir.
7. Değişiklikler yönetilen incelemeden geçirilerek kayda alınır.

**Biter:** şablonun sapma denetimi, kabul denetimi ve kalite kapısı temiz; son kayıt yönetilen incelemeden
`PASS` (geçti) almış.

**İlk projeden dersler**

- **Kayıtları birleştir.** Her küçük değişikliği ayrı kayda almak 12 uzmanı her seferinde çalıştırır. Bağlı
  işler tek kayıtta toplanır.
- **Görev dosyasıyla çalış.** Yapılacak işler tek bir dosyaya, ürün sahibinin kararlarıyla birlikte yazılır;
  inceleme oturumu o dosyadan ilerler. Kararlar dosyaya yazılmadan önce ürün sahibine sorulur.
- **Şablon güncellemesi iş sırasında gelebilir.** Güncelleme aracı projenin değiştirdiği dosyaları çakışma
  sayar; ilk projede dört dosya geçici olarak eski hâline döndürülüp güncellemeden sonra geri kondu.
- **Şablonun kendi sorunları proje kusuru değildir.** Kayıtlı doğru sürdürülür, sorun not edilip şablonu
  yöneten ekibe iletilir. Yönetilen dosya elle değiştirilmez, denetim atlatılmaz.
- **İnceleme yarıda kalırsa** aynı koşum sürdürülür ya da yeni koşum açılır; yardımcı betikle rapor üretilmez.

---

## 5. Kuruma gönderme

**Amaç.** Depoyu kurumdaki ekiple paylaşmak ve canlıya alma desteğini istemek.

**Göndermeden önce**

1. İzlenen dosyalarda ve geçmiş kayıtlarda gizli değer ve veri dosyası taranır.
2. Depo **gizli** açılır: geliştirenin kendi GitHub hesabında, yeni bir depo olarak. Kurum sonra kendi
   hesabına alır.
3. Yalnız ana dal gönderilir (`push`: yerel kayıtların ortak sunucuya gönderilmesi). Deneme dalları gitmez.
4. Kayıtlardaki yazar e-postasının depoya eklenen herkese görüneceği bilinir.

**Gönderdikten sonra**

- Kurumdaki ekip depoya ortak çalışan olarak eklenir.
- **Otomatik işler çalışmaya başlar.** Kişisel hesapta "Build & Push" işi (uygulamanın paketlenmiş hâlini
  derleyip yayımlayan iş) kırmızı görünür; kurum hesabında çalışır. Bu projenin kusuru değildir.
- **Otomatik paket yükseltme önerileri (Dependabot) birleştirilmez.** Yükseltme şablon güncellemesiyle gelir.
  Öneriler `main` dalını kendiliğinden değiştirmez.

**Destek talebi.** Kurumdaki ekibe kısa bir ileti gönderilir. İçinde şunlar bulunur:

- projenin ne olduğu ve mevcut durumu (şablona uygun, denetimler temiz, belgeler onaylı);
- deponun adresi;
- kurumdan beklenenler:
  - deponun kurum hesabına alınması;
  - test ortamı için ad alanı, adres ve depolama sınıfı;
  - güvenlik taraması ve uçtan uca tarayıcı testinin kurum ağında çalıştırılması;
  - gerçek veriyle ilk çalıştırmanın birlikte planlanması;
- bilinen sınırlar: geliştirmede hangi verinin kullanıldığı, hangi denetimlerin yapılamadığı.

Şablonla ilgili bulunan sorunlar bu iletiye konmaz; şablonu yöneten ekibe ayrıca iletilir.

**Biter:** kurum projeyi sürecine almış ve sıradaki adımı söylemiş.

---

## 6. Canlıya çıkış (henüz yaşanmadı)

Bu bölüm kurum şablonunun dağıtım kurallarından yazıldı. İlk canlı çıkıştan sonra deneyimle güncellenmelidir.

**Kurum tarafında olanlar**

1. Depo kurumun hesabına alınır. Ana dala her gönderimde uygulamanın kalıpları derlenip kurumun kayıt deposuna
   yayımlanır.
2. Kurum ortamının değerleri projenin dağıtım dosyasına yazılır: adres, sertifika, depolama sınıfı, veritabanı.
   Gizli değerler dosyaya yazılmaz; kümede ayrıca hazırlanır.
3. Güvenlik taraması ve uçtan uca tarayıcı testleri kurum ağında çalıştırılır. Bulgular projede düzeltilir;
   denetim kaldırılarak ya da susturularak çözülmez.
4. Dağıtım tek komutla yapılır. Veritabanı geçişi yeni sürümden önce çalışır; geçiş başarısız olursa yeni
   sürüm devreye girmez, önceki sürüm çalışmaya devam eder.
5. İlk yönetici hesabı kurum ortamında oluşturulur; parolası hiçbir dosyaya yazılmaz.

**İlk gün kontrol listesi**

- [ ] Yedek alındı ve okunabildiği doğrulandı (önceki bir kurulum varsa).
- [ ] Uygulama sağlık denetimlerine olumlu yanıt veriyor.
- [ ] Yönetici girişi çalışıyor.
- [ ] En az yetkili rolle giriş denendi; göremeyeceği sayfalar kapalı.
- [ ] Gerçek veri yüklendi ve ilk hesaplama hatasız bitti.
- [ ] Ekrandaki rakamlar, ürün sahibinin bildiği birkaç gerçek değerle karşılaştırıldı.
- [ ] Çalışma kayıtlarında hata yok.
- [ ] Geri dönüş yolu belli: sorun çıkarsa hangi sürüme, nasıl dönülecek.

**Gerçek veriyle ilk çalıştırma.** Proje o güne kadar yalnız uydurma veri görmüştür. İlk gerçek veri ürün
sahibiyle birlikte yüklenir. Beklenmesi gerekenler: veri biçiminde küçük farklar, uydurma veride hiç oluşmayan
uç durumlar, hesaplama süresinin değişmesi, bazı eşiklerin gerçek veriye göre ayarlanması.

**Yerel kurulumun yükseltilmesinden öğrenilenler (yaşandı).** İlk projede çalışan bir kurulum yeni sürüme
yükseltildi; aynı sıra kurum ortamı için de geçerlidir:

1. Veritabanı, veri alanı ve gizli değerler proje klasörünün dışına yedeklenir; yedek açılıp okunur.
2. Yükseltme, eski kurulumun kendi klasöründe yapılır; gizli değerler oradan bulunur.
3. Eski veri bir kez aktarılır; aktarım yarıda kalırsa kaldığı yerden sürer.
4. Hesaplama yeni sürümle baştan yapılır.
5. Sağlık, giriş ve sayfalar kontrol edilir.
6. Eski veri alanı hemen silinmez; birkaç gün sorunsuz çalıştıktan sonra silinir. Veritabanı alanı silinmez.

---

## 7. Canlıdan sonra

- **Her değişiklik aynı yoldan geçer:** belge (gerekiyorsa), kod, şablonun kalite kapısı, yönetilen inceleme,
  kayıt, dağıtım. Canlıdaki projede kestirme yol yoktur.
- **Küçük düzeltmeler biriktirilir** ve tek kayıtta gönderilir. İlk projede canlı öncesine yetişmeyen beş
  düzeltme bilerek canlı sonrasına, tek kayda bırakıldı.
- **Veritabanı değişiklikleri genişletici yazılır:** önce yeni yapı eklenir, sonra kullanılır, eski yapı ayrı
  bir adımda kaldırılır. Böylece bir önceki sürüme dönülebilir; geri dönüşte şema geri alınmaz.
- **Şablon güncellemeleri** şablonun kendi aracıyla alınır. Paket yükseltmeleri de bu yolla gelir.
- **Yeni veri** uygulamanın kendi yükleme ekranından girer; hesaplama oradan başlatılır.
- **Şablona geri bildirim.** Projede karşılaşılan şablon sorunları tek listede tutulur ve şablonu yöneten
  ekibe iletilir.
- **Taslağa geri bildirim.** Projede işe yarayan yeni bir ortak parça, kural ya da ders taslağa işlenir ki
  sonraki proje ondan başlasın.

---

## Aşamalar arasında en sık yapılan beş hata

1. **Belgeyi sona bırakmak.** Koddan geriye belge yazmak hem pahalı hem hatalıdır.
2. **Entegrasyonu erken yapmak.** Denetim katmanı takıldıktan sonra her küçük değişiklik pahalılaşır.
3. **Teslim aşamasını atlamak.** Prova yapılmayan yükseltme, hatasını canlıda gösterir.
4. **Kararı sohbette bırakmak.** Yazılmayan karar bir sonraki oturumda yeniden sorulur ya da unutulur.
5. **"Bitti" demeden önce kullanıcının yoluyla denememek.** Testlerin geçmesi, kullanıcının çift tıkladığı
   dosyanın çalıştığını göstermez.
