---
paths:
  - specs/**
  - docs/kararlar.md
---

# Belge kuralları

- Gereksinim belgesi `specs/<alan>/PRDs/<nnn>-<ad>/PRD.md` dosyasıdır; kalıp `specs/TEMPLATE-PRD.md`,
  yazım kılavuzu `specs/KISA-PRD.md`. Tek sayfayı geçmez.
- Başlıklar ve `Status:`, `Version:`, `Requirement <n>`, `Acceptance <n>`, `Decision <n>`,
  `Open Question <n>` etiketleri kalıptaki gibi kalır; kurum şablonu bunları okur.
- `Status: Accepted` satırını yalnız ürün sahibinin açık onayıyla yaz. Onaysız belgeyle koda başlanmaz.
- Davranış değişirse belge yerinde güncellenir ve yeniden onaylanır. Değişiklik günlüğü, "tarihsel" bölüm ya da
  eski sürüm paragrafı eklenmez; geçmiş Git'te durur.
- Geçerli olmayan başlık silinmez: `Uygulanamaz — <neden>` yazılır.
- Her belge `specs/<alan>/roadmap.md` içinde bir satıra bağlıdır.
- Ürün sahibinin kararı `Decision <n>`, açık kalan soru `Open Question <n>` olarak yazılır. Belgeye bağlı
  olmayan kararlar `docs/kararlar.md` dosyasına tarihle eklenir.
- Belgede adı geçen dosya ve yol gerçekten var olmalıdır; yazmadan önce kontrol et.
