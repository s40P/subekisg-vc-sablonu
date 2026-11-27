---
name: vc-ozellik
description: Yeni bir özelliği ekip standardına göre baştan sona yürütür - tanım, kısa gereksinim belgesi, onay, kod, denetim. Kullanıcı yeni bir sayfa, yetenek ya da davranış istediğinde kullan.
---

# Yeni özellik

Kullanıcının istediği özelliği aşağıdaki sırayla yürüt. Küçük düzeltmede (yazım, hizalama, mevcut davranışa geri
döndüren hata düzeltmesi) bu akışı kullanma; doğrudan düzelt.

## 1. Anla

- `docs/kilavuz/kategori.md`, `docs/kararlar.md`, `specs/<alan>/DOMAIN.md` ve `specs/<alan>/roadmap.md`
  dosyalarını oku; proje görüşmesinde alınan kararlar oradadır, aynı soruyu yeniden sorma. İsteği kapsam dışı
  bırakılmış ya da daha önce reddedilmiş bir konuya değiyorsa bunu söyle ve dur.
- Belirsiz noktaları sor: kim kullanacak, hangi sonucu görecek, hangi veri, kim yetkili. Her soruda seçenekleri
  ve sonuçlarını yaz, önerini belirt. Teknik ayrıntıyı sorma, kendin çöz.

## 2. Kısa gereksinim belgesi

- `specs/KISA-PRD.md` kılavuzuna göre `specs/<alan>/PRDs/<nnn>-<ad>/PRD.md` dosyasını yaz (`Status: Draft`).
- `specs/<alan>/roadmap.md` dosyasına satırını ekle.
- Belgeyi kullanıcıya sade bir özetle sun: ne yapacak, nasıl kabul edilecek, hangi kararlar açık.
- Kullanıcı onaylayınca `Status: Accepted` yap. Onay gelmeden koda başlama.

## 3. Yap

Etkilenen katmanları tek iş paketinde tamamla. Özellik yeni bir kayıt türü getiriyorsa kalıp kodu elle yazma;
üreticiyle başla, üreticinin yazdırdığı "Sıradaki adımlar" listesini izle:

1. `python vc.py yeni alan <PRD yolu>` (kayıtlar kiracıya bağlı değilse `--kiracisiz`); modeli belgedeki
   alanlarla tamamla;
2. tablo ve geçiş (`python vc.py sema uret <ad>`, üretilen geçişi oku, `sema uygula`);
3. depo, hizmet, uç ve şemalarda işin kendisi (sayfalama, süzme, yazma işlemleri); testleri;
4. `python vc.py sozlesme`;
5. ekran gerekiyorsa `python vc.py yeni sayfa <PRD yolu> <sayfa-adi> <rota> --baslik "<başlık>"`; sonra
   sütunlar, metinler (`docs/standart/05-metin-ve-dil.md`) ve menü.

Var olan bir kayıt türüne ekleme yapılıyorsa üretici kullanılmaz; mevcut dosyalar düzenlenir.

## 4. Denetle

- `python vc.py denetle`.
- Ekran değiştiyse `/vc-gorsel-denetim`.
- Denetimler geçince `vc-inceleyici` ajanına kayda alınmamış değişiklikleri ve bu özelliğin gereksinim
  belgesini ver. Önemli bulguları düzelt ve `python vc.py denetle` ile yeniden dene; küçük bulguları düzelt ya da
  bildirimde say; ürün kararı gerektirenleri kullanıcıya sor. Yeniden inceleme yalnız önemli bulgu düzeltildiyse
  ve yalnız o noktalar için istenir.

## 5. Bildir

Kullanıcıya şunları söyle: ne yapıldı, hangi denetim çalıştı ve sonucu, bağımsız incelemenin bulduğu ve
düzeltilenler, ne denenemedi, hangi karar onu bekliyor.
Kayıt (`commit`) önerme; kullanıcı isterse iş paketini tek kayıt olarak al.
