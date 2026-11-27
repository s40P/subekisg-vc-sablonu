# Kısa gereksinim belgesi nasıl yazılır

Her özellik koddan önce tek sayfalık bir belgeyle tanımlanır. Kalıp `TEMPLATE-PRD.md` dosyasıdır ve kurum
şablonunun kalıbıyla aynıdır; başlıkları ve etiketleri değiştirilmez. Entegrasyonda belgeye yalnız `plan.md`
ve `tasks.md` eklenir.

## Yer ve ad

```text
specs/<alan>/PRDs/<nnn>-<kisa-ad>/PRD.md      örnek: specs/kredi-analizi/PRDs/003-sube-karsilastirma/PRD.md
```

Numara sıradaki boş sayıdır. Belge `specs/<alan>/roadmap.md` içinde bir satıra bağlanır.

## Bölümler

| Bölüm | Ne yazılır | Uzunluk |
|---|---|---|
| Amaç | Özellik kime, hangi sonucu sağlar | 1–2 cümle |
| Aktörler ve sonuçlar | Kim kullanır, ne görür ya da ne yapar | Kısa liste |
| Değişmezler ve sınırlar | Her zaman doğru kalması gereken kurallar; kapsam dışı olanlar | Kısa liste |
| İşlevsel gereksinimler | `Requirement 1`, `Requirement 2` … Her biri ölçülebilir tek bir davranış | 3–7 madde |
| Güvenlik ve yetkilendirme | Hangi rol görür, hangi rol değiştirir | 1–3 satır |
| Veri ve geçiş | Yeni tablo ya da alan, kaynağı, saklama | 1–3 satır |
| Vektör ve gömme sözleşmesi | Çoğu projede her satır `Uygulanamaz` kalır | Dokunulmaz |
| Kabul kriterleri | `Acceptance 1` … Özelliğin bittiği nasıl anlaşılır | 2–5 madde |

Geçerli olmayan bölüm silinmez; `Uygulanamaz — <neden>` yazılır.

## Kararlar ve açık sorular

Ürün sahibinin bu özellik için verdiği karar belgeye eklenir:

```text
Decision 1: Tabloda müşteri şubesi gösterilmez; yalnız işlem şubesi yer alır. (Ürün sahibi, 18.11.2026)
Open Question 1: Excel dosyasına saat sütunu eklensin mi?
```

Açık soru cevaplanınca `Decision` satırına dönüşür; ayrı bir yapılacaklar listesi tutulmaz.

## Durum

- `Status: Draft` — yazılıyor ya da onay bekliyor. Koda başlanmaz.
- `Status: Accepted` — ürün sahibi onayladı. Bu satırı yalnız onun açık onayıyla yazın.

Davranış değişirse belge yerinde güncellenir, `Version` artırılır ve yeniden onaylanır. Belgeye değişiklik
günlüğü eklenmez.

## İyi gereksinim, kötü gereksinim

| Kötü | İyi |
|---|---|
| Sayfa hızlı açılmalı. | Requirement 2: Liste 10.000 kayıtta ilk sayfayı 2 saniyenin altında gösterir. |
| Kullanıcılar kayıtları yönetebilir. | Requirement 1: İnceleyen rolü, kendi birimine ait kaydı "İncelemede" aşamasından "Onay" aşamasına geçirebilir. |
| Modern bir tasarım olmalı. | (Tasarım ekip standardından gelir; belgeye yazılmaz.) |
