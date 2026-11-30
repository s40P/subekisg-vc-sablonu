# Çalışma yöntemi

Asistanla (Claude Code) bir projenin nasıl yürütüleceğini anlatır.

## Bir özelliğin yolu

1. **Tanım.** Ürün sahibi ne istediğini anlatır. Asistan belirsiz noktaları sorar; her soruda seçenekleri ve
   sonuçlarını yazar, önerdiğini belirtir.
2. **Kısa gereksinim belgesi.** `specs/<alan>/PRDs/<nnn>-<ad>/PRD.md` dosyası yazılır
   (kalıp: `specs/TEMPLATE-PRD.md`, kılavuz: `specs/KISA-PRD.md`). Tek sayfayı geçmez. Ürün sahibi okuyup
   onaylar; onay belgede `Status: Accepted` satırıdır. Onaysız belgeyle koda başlanmaz.
3. **Kod.** Arka uç, veritabanı, API ve ekran aynı iş paketinde birlikte yapılır; yarım katman bırakılmaz.
   Yeni bir kayıt türünün kalıp kodu elle yazılmaz: `python vc.py yeni alan` ve `yeni sayfa`, onaylı belgeden
   kurum şablonunun ürettiğiyle aynı yapıda başlangıç kodu üretir; asistan yalnız işin kendisini yazar.
4. **Denetim.** `python vc.py denetle` (hızlı). Ekran değiştiyse görsel kalite denetimi ([06](06-kalite.md)).
5. **Kayıt.** İş paketi tek kayıt olarak proje geçmişine alınır.

Küçük düzeltme (yazım hatası, hizalama, mevcut davranışa geri döndüren hata düzeltmesi) yeni belge gerektirmez.
Davranış değişiyorsa mevcut belge güncellenir ve yeniden onaylanır; yeni bir yetenekse yeni belge açılır.

## Karar sorma

- Karar ürün sahibinindir. Asistan teknik ayrıntıyı kendisi çözer, ürünü etkileyen seçimi sorar.
- Soru tek başına anlaşılır yazılır: seçenekler, her birinin sonucu ve önerilen.
- Verilen karar aynı gün `docs/kararlar.md` dosyasına ya da ilgili gereksinim belgesine `Decision <n>` olarak
  işlenir. Açık kalan soru belgede `Open Question <n>` olarak durur; ayrı bir "yapılacaklar" günlüğü tutulmaz.
- Reddedilen öneri ve kapsam dışı bırakılan konu da yazılır; asistan bunları yeniden önermez.

## Proje geçmişi (Git)

- **İş paketi başına bir kayıt** (`commit`: değişikliklerin proje geçmişine kalıcı olarak eklenmesi).
- **Görsel deneme ayrı kayıt.** Beğenilmezse `git revert` ile tek başına geri alınır.
- Kayıt mesajı Türkçedir: ilk satır ne değiştiğini, gövde nedenini ve varsa ürün sahibinin sözünü yazar.
- Kayıt, gönderme (`push`) ve dal değiştirme yalnız ürün sahibi istediğinde yapılır.
- Depoya değişiklik günlüğü, "tarihsel" bölüm ya da önce/sonra ekran görüntüsü konmaz; geçmiş Git'te durur.
- Bir şeyin yenisi geldiğinde eskisi her yerden silinir; geriye dönük uyum katmanı bırakılmaz.

## Asistanın uyacağı kurallar

- **Okurun dili.** Ürün sahibine yazılan her metin sade Türkçedir; teknik terim kaçınılmazsa yanında kısa
  açıklaması yazılır. Komut ve dosya adları olduğu gibi kalır.
- **Önce sonuç.** Yanıt sonuçla başlar; yapılan ve yapılamayan ayrı ayrı söylenir. Süre tahmini verilmez.
- **Kullanıcı terminal bilmeyebilir.** Kullanıcı projeyi Claude masaüstü uygulamasından ve çift tıklanan
  dosyalardan (`Projeyi-Ac`, `Projeyi-Kapat`) kullanır. Komutları asistan çalıştırır; kullanıcıya terminal
  komutu yazdırılmaz. Giriş için hazır yerel geliştirme hesabı vardır
  ([07-veri-ve-guvenlik.md](07-veri-ve-guvenlik.md)).
- **Docker görünmez kalır.** Kullanıcıya Docker'ı yalnız "projeyi arka planda çalıştıran yardımcı program"
  olarak anlat; kalıp, parça, konteyner, compose gibi terimleri kullanma. Docker kapalıysa `vc.py` onu
  kendiliğinden açar; açamazsa söylediği adımı kullanıcıya aktar.
- **Eksik program.** `python vc.py hazirlik` eksik programı ve kurulum yolunu söyler. Asistan kurulumu yalnız
  kullanıcının açık onayıyla başlatır (Windows'ta `winget`); bilgisayarın izin penceresini kullanıcı onaylar.
  Linux'ta yönetici parolası isteyen komutu kullanıcı kendi terminalinde çalıştırır.
- **Sicil ve aşama.** Projenin kimliği ve aşaması `docs/sicil.md` dosyasındadır: kurulum, geliştirme, teslim,
  entegrasyon, kurumda. Aşamaların sırası ve bitiş koşulları [09-proje-akisi.md](09-proje-akisi.md) içindedir.
  Aşama değişince asistan satırı tarihiyle günceller. Kurulum bitmeden açılan oturumda
  oturum notu eksikleri söyler ve asistan kaldığı yerden devam eder.
- **İsteneni yap, fazlasını yapma.** İstenmeyen seçenek, ayar, soyutlama ve "ileride lazım olur" kodu yazılmaz;
  en basit doğru çözüm seçilir. Standardın zorunlu kıldığı parçalar (yükleniyor, boş ve hata durumu; test;
  yetki denetimi; sayfalama; hata zarfı) fazlalık sayılmaz ve eksiltilmez.
- **Çalışan sunucuya dokunma.** Ürün sahibinin açık bıraktığı uygulama kapatılmaz; deneme ayrı portta yapılır
  (komutun önünde ayrı `COMPOSE_PROJECT_NAME` ve `APP_HTTP_PORT`).
- **Kalıcı silme onay ister.** Veri, veritabanı ya da dosya silen işlem hedefi adıyla söylenerek sorulur.
- **Kaldırma her yerde taranır.** Bir öğe (alan, terim, sayfa, bölge) kaldırıldığında onu gösteren bütün
  sayfalar, filtreler ve API yanıtları taranır; hangi yerlerin değiştiği ürün sahibine söylenir.
- **Büyük dosyalar proje dışında.** Deneme kopyaları, indirilenler ve önbellekler proje klasörünün dışındaki bir
  çalışma klasöründe tutulur; depoya girmez.

## Kullanım kotasını koruma

- Proje yönergesi (`CLAUDE.md`) kısadır; kılavuzlar yalnız ilgili iş yapılırken okunur.
- Kesin denetlenebilen kuralları kancalar yürütür (`.claude/settings.json`): her dosya değişikliğinden sonra
  hızlı kural taraması, oturum başında kısa proje durumu. Kilit dosyaları ve gizli değerler okunmaz.
- `vc.py` başarılı adımı tek satırla, başarısız adımı yalnız ilgili çıktıyla yazar; uzun kayıt sohbete dökülmez.
- Her değişiklikte hızlı denetim, teslimde tam denetim çalışır; tam denetim alışkanlıkla çalıştırılmaz.
- Geniş arama ve bağımsız incelemeler alt ajana verilir; birkaç dosyalık iş doğrudan yapılır. Görsel denetim
  (`vc-gorsel-denetci`) ve teslim öncesi inceleme (`vc-inceleyici`) ajanlarla yapılır: ekran görüntüleri ve
  okunan dosyalar ajanın belleğinde kalır, ana sohbete yalnız bulgu döner. Kodu yazmak ve düzeltmek katmanlara
  bölünmez; özelliği baştan sona tek oturum yapar.
- Aynı iş paketindeki değişiklikler tek kayıtta toplanır; entegrasyondan sonra her kayıt ayrı denetimden geçer.
