---
name: vc-teslim
description: Bir sürümü ürün sahibine ya da kullanıcılara teslim etmeden önce tam denetimi, ana akış denemesini, bağımsız incelemeyi ve belgelerin güncelliğini yürütür; sonucu kanıtla bildirir. Kullanıcı "teslime hazırla", "sürüm çıkaralım", "kullanıcılara açalım" dediğinde kullan.
---

# Teslim

Teslim, ürün sahibine "hazır" demeden önceki son kapıdır. Ayrıntılı ölçüt `docs/standart/06-kalite.md` →
"Teslimden önce" bölümündedir.

## 1. Kapsamı belirle

- `specs/<alan>/roadmap.md` dosyasından bu teslime giren yetenekleri ve gereksinim belgelerini çıkar. Her
  belgede `Status: Accepted` olmalı; olmayanı kullanıcıya söyle.
- Son teslimden bu yana değişenleri gör: `git log --oneline` ve `git status`. Kayda alınmamış değişiklik varsa
  teslimden önce kullanıcıya sor.

## 2. Denetle

1. `python vc.py denetle tam`. Kalan bir adım varsa düzelt ve yeniden çalıştır.
2. **Ana akışlar:** her yeteneğin ana akışını gerçek tarayıcıda, gerçek girişle baştan sona dene. Giriş için
   yerel geliştirme hesabını kullan (`CLAUDE.md`); başka parola isteme. Kalıcı senaryoyu `/vc-akis-testi` ile
   `e2e/<alan>/` altına yaz; her sayfa için değil, ana akışlar için.
3. **Görsel denetim:** bu teslimde değişen ekranlar için `/vc-gorsel-denetim`.
4. **Bağımsız inceleme:** `vc-inceleyici` ajanına bu teslimin kapsamını (kayıt aralığı) ve gereksinim
   belgelerini ver. Önemli bulguyu düzeltmeden teslim etme.
5. **Kaldırılanlar:** bu teslimde kaldırılan bir alan, terim ya da sayfa varsa bütün ekranlarda ve API
   yanıtlarında tarandığını doğrula.

## 3. Belgeleri güncelle

- Kabul kriterlerini karşılanan belgelerde işaretle (`- [x] Acceptance n`).
- `specs/<alan>/roadmap.md` içinde teslim edilen yeteneklerin durumunu güncelle.
- Yeni paket eklendiyse `docs/bagimliliklar.md` dosyasında olduğunu doğrula.
- Ürün sahibi teslimi kabul ederse `docs/sicil.md` dosyasında Teslim satırına tarihi yaz.

## 4. Bildir

Kullanıcıya ilk cümlede sonucu söyle ("Teslime hazır" ya da "Hazır değil: …"). Sonra:

- hangi yetenekler teslim ediliyor;
- çalıştırılan denetimler ve sayıları ("85 testin 85'i geçti"), denenen ana akışlar;
- incelemenin bulduğu ve düzeltilenler;
- düzeltilmeyen kusur, denenemeyen durum ve ürün sahibinin karar vermesi gereken noktalar.

Kayıt (`commit`) ve gönderme (`push`) yalnız kullanıcı isterse.
