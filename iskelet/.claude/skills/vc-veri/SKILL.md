---
name: vc-veri
description: Geliştirme için gerçeğe benzeyen uydurma veri üreticisini kurar ya da genişletir; üretici her çalıştırmada aynı veriyi üretir ve yalnız geliştirme ortamında çalışır. Proje uydurma veriyle geliştiriliyorsa ve ekranları denemek için kayıt gerektiğinde kullan.
---

# Uydurma veri

Gerçek veri kullanılmayan projede ekranlar ve testler gerçeğe benzeyen uydurma veriyle denenir. Karar
`docs/kararlar.md` içindeki "Geliştirme verisi" satırındadır; orada "uydurma" yazmıyorsa bu beceriyi kullanma ve
kullanıcıya sor. Kurallar: `docs/standart/07-veri-ve-guvenlik.md`.

## Üreticinin yeri ve çalıştırılması

- Tek dosya: `app/backend/app/scripts/uydurma_veri.py`. Yoksa oluştur; varsa yeni kayıt türünü ekle.
- Çalıştırma: `python vc.py veri`. Komut, uygulama açıkken bu dosyayı arka uçta çalıştırır.

## Üreticinin uyacağı kurallar

1. **Yalnız geliştirmede çalışır.** İlk iş ayar nesnesindeki `environment` değerine bakar; `development`
   değilse hiçbir şey yazmadan durur.
2. **Her çalıştırmada aynı veri.** Rastgelelik sabit bir tohumla (`random.Random(<sabit sayı>)`) başlar; aynı
   ekran her açılışta aynı görünür, hata yeniden üretilebilir.
3. **Yeniden çalıştırılabilir.** Üretilen her kaydın `props` alanında `{"uydurma": true}` bulunur. Üretici
   başlarken yalnız bu işaretli kayıtları siler, sonra yeniden yazar; elle girilmiş kayda dokunmaz.
4. **Kurallara uygun yazar.** Kayıtlar depo ve hizmet katmanı üzerinden, platform kiracısına yazılır; SQL
   elle kurulmaz.
5. **Gerçeğe benzer ama gerçek değildir.** Ad, unvan ve şube adları uydurmadır; gerçek bir kişi, müşteri,
   kimlik ya da hesap numarası kullanılmaz. Dağılım gerçeğe yakındır: dönemsel dalgalanma, birkaç uç değer,
   seyrek boş alan.
6. **Denemeye yetecek kadar.** Liste uçlarının sayfalamasını ve "Tümünü göster"i sınamaya yetecek sayıda kayıt
   (100'den fazla); her ekranın boş durumu için kaydı olmayan en az bir birim ya da dönem.
7. **Sonucu tek satırla söyler:** hangi türden kaç kayıt yazıldığı.

## Sonra

- `python vc.py veri`, ardından ekranlara bak.
- Uydurma veriden çıkan ad ve rakamı ekran metnine, örnek cümleye, ipucuna, belgeye ya da kayıt mesajına
  yazma. Rakam her zaman API'den gelir.
- Gerçek veriyle ilk çalıştırma kurum ortamında, ürün sahibiyle yapılır; bu üretici orada çalışmaz.
