---
name: vc-gorsel-denetim
description: Değişen ekranları vc-gorsel-denetci ajanına gerçek tarayıcıda denetletir, bulguları düzeltir ve sonucu ekran görüntüsüyle bildirir. Ekran değiştiren her işin sonunda ya da kullanıcı "ekrana bak", "görsel denetim" dediğinde kullan.
---

# Görsel kalite denetimi

Derlemenin geçmesi ekranın doğru göründüğünü göstermez. Denetimi `vc-gorsel-denetci` ajanı yapar: ekran
görüntüleri onun belleğinde kalır, ana sohbete yalnız bulgu listesi döner. Düzeltme ana oturumun işidir, çünkü
kodu yazan bağlam buradadır.

## 1. Hazırla

1. Proje açık mı bak (oturum notu ya da `python vc.py durum`); değilse `python vc.py ac`. Kullanıcının açık
   bıraktığı uygulamayı kapatma ya da yeniden başlatma.
2. Denetlenecek ekranları belirle: değişen sayfalar ve değişen ortak parçayı kullanan diğer sayfalar
   (`Grep` ile parçanın adını ara). Her biri için adresi ve neyin değiştiğini tek satırla yaz.

## 2. Denetlet

`vc-gorsel-denetci` ajanını çağır ve ona şunları ver: projenin adresi, ekran listesi (adres ve değişiklik),
projenin kategorisi. Giriş gerektiren ekranlar varsa önce kullanıcıdan tarayıcıda giriş yapmasını iste; parolayı
isteme ve forma yazma.

## 3. Düzelt

- Ajanın bulduğu sorunları düzelt. Ürün kararı gerektirenleri (metin, kapsam, yeni renk ya da boşluk değeri)
  düzeltme; kullanıcıya seçenekleriyle sor.
- Düzelttiğin ekranları ajana yalnız o ekranlarla bir kez daha denetlet. İkinci turdan sonra kalan sorunu
  yeniden denetletmek yerine kullanıcıya bildir.

## 4. Bildir

Kullanıcıya kısa bir sonuç yaz:

- hangi ekranlara, hangi genişliklerde bakıldı;
- bulunan ve düzeltilen sorunlar;
- düzeltilmeyen ya da kullanıcının karar vermesi gereken noktalar;
- bakılamayan durumlar ve nedeni.

Her ekranın son hâlinin 1440 piksel genişlikte tek bir ekran görüntüsünü kendin al ve göster. Görüntüleri depoya
kaydetme.
