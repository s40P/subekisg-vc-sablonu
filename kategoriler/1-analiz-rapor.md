# Kategori 1 — Analiz ve rapor sitesi

Bir konuyu derinlemesine inceler; bulguları ve aksiyon önerilerini sunar. Sunum ya da rapor gibi baştan sona
okunur. Örnek ekran: `/tasarim` → **Rapor**.

## Okur ve dil

Okur karar veren yöneticidir; sayfayı bir kez, dikkatle okur. **Yönetici dili** kullanılır: tam cümle, teknik
terim yok, hesap yöntemi yalnız "?" ipucunda ya da sondaki "Yöntem" bölümünde.

## Yerleşim

- `RaporKabugu`: dar okuma sütunu (720 piksel), yanında içindekiler. Kenar çubuklu `Kabuk` kullanılmaz.
- Sayfa sırası sabittir:
  1. **Başlık** — raporun konusu değil, ana sonucu ("Gecikmenin yarısı üç şubede toplanıyor").
  2. **Özet paragrafı** — okur yalnız bunu okusa ana bulguyu ve öneriyi öğrenmeli.
  3. **Künye** — dönem, veri kaynağı, hazırlayan.
  4. **Numaralı bölümler** — genel durum, bulgular, öneriler, yöntem ve sınırlar.
- Bölüm içinde metin, `Bulgu`, grafik ya da tablo kartı ve `Oneri` sırayla gelir. Grafik ve tablo okuma
  sütunundan iki yana taşabilir (`rapor-genis`).
- Birden çok rapor varsa bir liste sayfası (başlık, dönem, tek cümle sonuç) eklenir.

## Zorunlu parçalar

- Her bölümde en az bir **bulgu**: başlığı tam cümledir ve bulgunun kendisidir; altında kanıtı durur.
- Her bulgu grubunun sonunda **öneri**: ne yapılmalı, kim yapmalı, ne kazandırır.
- Her grafiğin tek satırlık başlığı gördüğünü söyler ("Marmara başvuruların üçte birini alıyor"), eksen
  adını değil.
- **Yöntem ve sınırlar** bölümü: veri hangi dönemi kapsıyor, ne dışarıda bırakıldı, hangi varsayım yapıldı.
- Yazdırma düzgün çalışır (içindekiler gizlenir, kartlar bölünmez).

## Veri ve arka uç

- İçerik çoğunlukla bir kez hesaplanır. Hesaplama arka uçta yapılır ve sonuç PostgreSQL'e yazılır; sayfa hazır
  sonucu okur. Tarayıcıda ağır hesap yapılmaz.
- Rakamlar metne elle yazılmaz; API'den gelir ve `lib/format.ts` ile biçimlenir. Veri yenilendiğinde metindeki
  rakam da yenilenir.
- Bulgu cümlesi veriye bağlıysa koşulu kodda açıkça durur; veri değişince yanlış kalan cümle bırakılmaz.

## Giriş ve yetki

Rapor kurum içinde herkese açıksa bile giriş kalır (şablon tabanı). Roller çoğunlukla tektir: okuyucu.
İçeriği güncelleyen kişi için ayrı bir yönetim rolü gerekiyorsa gereksinim belgesine yazılır.

## Kaçınılacaklar

- Raporu dashboard'a çevirmek: filtre paneli, sekmeler, onlarca gösterge.
- Bulgu söylemeyen başlık ("Bölgesel analiz").
- Yorumsuz grafik yığını; aynı sayının metinde, çipte ve grafikte tekrarı.
- Uydurma veriden çıkan rakamı sabit metne yazmak.

## İlk gün

- [ ] Raporun cevaplayacağı soru tek cümleyle yazıldı ve ürün sahibi onayladı.
- [ ] Bölüm başlıkları (içindekiler) çıkarıldı.
- [ ] Veri kararı verildi ([07](../standart/07-veri-ve-guvenlik.md)).
- [ ] `Yerlesim` yerine rapor sayfası `RaporKabugu` ile kuruldu.
