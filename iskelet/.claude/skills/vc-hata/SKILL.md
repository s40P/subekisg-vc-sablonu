---
name: vc-hata
description: Bir hatayı önce bir testle gösterip sonra düzeltir; kök nedeni bulur, düzeltmeyi kanıtla bildirir. Kullanıcı bir şeyin yanlış çalıştığını, bir hata iletisini ya da beklenmeyen bir sonucu anlattığında kullan.
---

# Hata düzeltme

Belirtiyi değil nedeni düzelt. Hatanın gerçekten düzeldiğinin kanıtı, düzeltmeden önce kalan ve sonra geçen
testtir.

## 1. Anla

- Kullanıcıdan şunları öğren (bilinmiyorsa sor, tahmin etme): hangi ekranda ya da işlemde, ne bekliyordu, ne
  oldu, her seferinde mi yoksa bazen mi.
- Kayıtlara bak: `python vc.py kayit backend` (son satırlar). Ekran hatasıysa tarayıcı konsoluna bak.
- Hatanın ürün kararıyla mı (istenen davranış belirsiz) yoksa kod hatasıyla mı ilgili olduğunu ayır. Davranış
  belirsizse önce gereksinim belgesine bak; belgede yoksa kullanıcıya sor.

## 2. Testle göster

- Hatayı gösteren en küçük testi yaz: arka uçta `app/backend/tests/` altında, ön yüzde sayfanın ya da
  hizmetin yanındaki `.test.ts(x)` dosyasında. Veritabanına bağlı hata gerçek PostgreSQL'le sınanır
  (`tests/integration/`).
- Testin **kaldığını gör** (`python vc.py denetle tam` ya da yalnız ilgili test). Test kalmıyorsa hatayı henüz
  yakalamadın; nedeni yeniden ara.

## 3. Düzelt

- Kök nedeni düzelt; aynı nedenin başka yerlerde de olup olmadığına `Grep` ile bak ve kullanıcıya söyle.
- Testi zayıflatma, atlama ya da silme. Düzeltme başka bir testi bozuyorsa nedenini anla.
- Davranış değiştiyse ilgili gereksinim belgesini güncelle; küçük düzeltme yeni belge gerektirmez.

## 4. Kanıtla

- `python vc.py denetle` ve testin artık geçtiğini gör. Ekran değiştiyse `/vc-gorsel-denetim`.
- Kullanıcıya bildir: neden olmuştu, ne değişti, hangi test bunu artık koruyor, başka etkilenen yer var mı.
