# Kategori 4 — Operasyonel yönetim uygulaması

Günlük işin içinden yapıldığı araçtır: kayıt girilir, bildirim gider, başka sistemlere bağlanır.
Örnek ekran: `/tasarim` → **Operasyon**.

## Okur ve dil

Kullanıcı işi her gün, çoğu zaman saatlerce yapan kişidir; hız ve hatasızlık ister. **İş dili** kullanılır:
kısa etiket, işin kendi terimleri, net komutlar. Açıklama paragrafı yoktur; gerekli bilgi alanın yardım
satırındadır.

## Yerleşim

- `Kabuk`: menü işe göre düzenlenir (kayıt türleri, tanımlar, yönetim), ekip yapısına göre değil.
- Üç ekran türü:
  1. **Liste** — arama, süzme, sıralama; satırdan kayda geçiş; üstte "Yeni kayıt".
  2. **Form** — `Alan` parçalarıyla; ilgili alanlar yan yana, bölümler kartlarla ayrılır; altta
     "Kaydet" (ana) ve "Vazgeç".
  3. **Kayıt görünümü** — alanlar, durum, geçmiş ve o kayıtta yapılabilecek işlemler.
- Yoğunluk öteki kategorilerden yüksektir: aynı belirteçler, daha sıkı satırlar. Yazı boyutu küçültülmez.

## Zorunlu parçalar

- **Klavyeyle tam kullanım:** alanlar arası sekme sırası mantıklı, Enter kaydeder, odak görünür.
- **Doğrulama iki yerde:** alanın yanında anında, sunucuda kesin. Hata iletisi ne yazılacağını söyler
  ("Tutarı 12.500,00 biçiminde yazın").
- **Kaydın sonucu açıkça söylenir** (`Uyari`): ne kaydedildi, sonra ne oldu ("Sorumluya bildirim gönderildi").
- **Kaydedilmemiş değişiklik uyarısı:** sayfadan çıkarken sorulur.
- **Geri alınamayan işlem onay ister**; silme yerine pasife alma tercih edilir.
- **Sayı ve tarih girişi Türkçe biçimde** kabul edilir (12.500,00 · 31.08.2026).
- İlişki, kimlik yazdırarak değil aranabilir seçimle kurulur.

## Veri ve arka uç

- Her tablo zorunlu sütunları taşır: kim, ne zaman oluşturdu ve değiştirdi; yazılımsal silme.
- **Değişiklik izi:** önemli kayıtlarda neyin neye çevrildiği saklanır.
- **Eşzamanlı düzenleme:** iki kişi aynı kaydı değiştirirse ikincisi uyarılır; sessizce üzerine yazılmaz.
- **Yinelenen istek** aynı sonucu verir (çift tıklama iki kayıt açmaz).
- Liste uçları sayfalıdır; arama ve süzme sunucuda yapılır.
- **Başka sistemlere bağlantı** (e-posta, takvim, kurum dizini, başka uygulamanın servisi) tek bir uyarlayıcının
  arkasındadır. Geliştirmede sahtesi kullanılır; bağlantı koptuğunda ana işlem yine tamamlanır ve gönderim
  sonra yeniden denenir. Gerçek bağlantı entegrasyondan sonra kurulur
  ([03](../standart/03-teknoloji-ve-yapi.md)).
- Toplu işlem (içe aktarma, toplu güncelleme) arka planda çalışır; kaç kaydın işlendiği ve kaçının neden
  işlenemediği raporlanır.

## Giriş ve yetki

Giriş, roller ve kayıt düzeyinde yetki ilk günden vardır. Her işlem için "kim yapabilir" gereksinim belgesinde
yazılıdır ve arka uçta denetlenir. Yönetici işlemleri (kullanıcı, tanım, toplu silme) ayrı bir izne bağlıdır.

## Kaçınılacaklar

- Gösterge panosu gibi açılış sayfası: kullanıcı işine tek tıkla ulaşmalı.
- Tek uzun form; adım adım sihirbaz yalnız gerçekten sıralı işlerde kullanılır.
- Her alan için açılır pencere; işlem sonrası başa dönen liste (süzme ve sayfa korunur).
- Sunucudan gelen ham hata metni.

## İlk gün

- [ ] Kayıt türleri ve alanları (zorunlu, biçim, sınır) tablo olarak yazıldı.
- [ ] Her işlem için yetkili rol belirlendi.
- [ ] Bağlanılacak sistemler ve her biri için "bağlantı yokken ne olur" kararı yazıldı.
- [ ] Bildirim gidecek anlar listelendi.
- [ ] Veri kararı verildi.
