# Ekip ilkeleri

Bu sayfa ekip standardının özetidir. Ayrıntı ilgili belgededir; çelişki olursa ayrıntı belgesi geçerlidir.

## Neden bu taslak var

İlk projemiz önce serbest geliştirildi, sonra kurum şablonuna taşındı. Taşıma 75 kayıt sürdü ve işin en pahalı
kısmı oldu. Bu taslak iki şeyi birlikte sağlar:

- **Proje baştan şablonla aynı yapıda gelişir.** Klasörler, teknoloji, katmanlar ve adlar şablondakiyle aynıdır.
  Entegrasyon günü geldiğinde taşınacak bir şey kalmaz.
- **Şablonun denetim katmanı geliştirme sırasında takılı değildir.** O katman her oturuma uzun kural metni
  yükler ve her kaydı 12 uzman denetiminden geçirir; hız ve kullanım kotası buna gider. Entegrasyon, proje
  olgunlaşınca ayrı bir adım olarak yapılır ([08-sablona-entegrasyon.md](08-sablona-entegrasyon.md)).

## On ilke

1. **Şablonla aynı yapı.** Teknoloji ve klasör düzeni sabittir; proje ya da asistan başka bir çatı seçmez
   ([03](03-teknoloji-ve-yapi.md)).
2. **Tek çalıştırma yolu.** Proje bilgisayarda yalnız Docker ile çalışır; her iş `python vc.py ...` ile yapılır.
   İkinci bir "Docker'sız kip" kurulmaz.
3. **Önce kısa gereksinim belgesi.** Her özellik koddan önce tek sayfalık bir belgeyle tanımlanır: ne yapar, nasıl
   kabul edilir, hangi kararlar alındı ([02](02-calisma-yontemi.md)).
4. **Kararlar yazılır.** Ürün sahibinin verdiği her karar `docs/kararlar.md` dosyasına ya da ilgili gereksinim
   belgesine işlenir; sohbette kalan karar verilmemiş sayılır.
5. **Ekran ortak parçalardan kurulur.** Renk, yazı, boşluk ve bileşenler tek yerden gelir. Yeni bir değer ya da
   parça gerekiyorsa önce ortak sete eklenir, sonra kullanılır ([04](04-tasarim.md)).
6. **Metin okura göre yazılır.** Yönetici ekranında teknik terim yoktur; işi yapan kişinin ekranında iş terimi
   serbesttir. Toplu metin değişikliği önce/sonra listesiyle onaya sunulur ([05](05-metin-ve-dil.md)).
7. **Görsel kalite her ekranda denetlenir.** Diğer denetimler (tam test, tarayıcı senaryosu, erişilebilirlik)
   her değişiklikte değil, teslimden önce çalışır ([06](06-kalite.md)).
8. **Veri kararı proje başında verilir.** Geliştirmede gerçek, maskelenmiş ya da uydurma veriden hangisinin
   kullanılacağı ilk gün kararlaştırılır ve yazılır ([07](07-veri-ve-guvenlik.md)).
9. **İş paketi başına bir kayıt.** Birbirine bağlı değişiklikler tek kayıtta toplanır; görsel denemeler ayrı kayıt
   olur ki beğenilmeyen tek başına geri alınabilsin.
10. **"Bitti" kanıtla söylenir.** Çalıştırılan denetim ve görülen sonuç yazılır; yapılamayan adım açıkça
    belirtilir. Bir şey kaldırıldıysa göründüğü her yerde tarandığı da söylenir.

## Ürün sahibinin rolü

Her projede kararları veren tek bir ürün sahibi vardır. Kapsamı, ekran metinlerini, görünümü ve gereksinim
belgelerinin kabulünü o belirler. Asistan seçenekleri sonuçlarıyla sunar, önerisini söyler ve kararı bekler;
kendi başına kapsam genişletmez, reddedilmiş bir öneriyi yeniden getirmez.
