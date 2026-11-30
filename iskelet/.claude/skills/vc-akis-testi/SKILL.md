---
name: vc-akis-testi
description: Bir alanın ana akışları için kalıcı tarayıcı senaryolarını e2e/<alan>/ altına, şablonun tarayıcı paketi biçiminde yazar. Teslimden önce, kurum şablonuna geçişten önce ya da kullanıcı "uçtan uca test", "akış testi" dediğinde kullan.
---

# Ana akış senaryosu

Kurum şablonunun kalite kapısı her `e2e/*/run-all.mjs` dosyasını bulur ve çalıştırır; senaryosu olmayan alan
geçişte eksik sayılır. Senaryoyu teslimde, akış henüz akılda tazeyken yaz; geçişte koddan geriye yazma.
Ölçüt: `docs/standart/06-kalite.md` → "Teslimden önce".

## 1. Akışları seç

- `specs/<alan>/roadmap.md` ve `Status: Accepted` gereksinim belgelerinden ana akışları çıkar: her yeteneğin
  baştan sona en sık izlenen yolu (ör. kayıt ekle → listede gör → aç → durumunu değiştir). Her sayfa için
  senaryo yazma.
- Rolü olan projede en az yetkili rolün göremeyeceği bir sayfanın arka uçta da kapalı olduğunu gösteren bir
  adım ekle.
- Listeyi kullanıcıya tek satırlarla göster; onaylamasını bekleme, itiraz ederse düzelt.

## 2. Kalıbı kopyala

Örnek: `e2e/auth/`. Okuman gereken yalnız iki dosya: `e2e/shared/harness.mjs` ve
`e2e/auth/01-super-admin-login.mjs`.

- `e2e/<alan>/01-<akis-adi>.mjs`, `02-…`: her dosya bir akıştır ve `withBrowser("<akış adı>", …)` çağırır.
- `e2e/<alan>/run-all.mjs`: dosyaları sırayla `await import(...)` eder, sonunda `console.log("<n> <alan>
  scenarios passed")` yazar.
- `e2e/package.json` içindeki `scripts` bölümüne `"<alan>": "node <alan>/run-all.mjs"` satırını ekle.
- `e2e/QUALITY_MANIFEST.md` tablosuna her senaryo için bir satır ekle (yüzey, dosya, neyi kanıtladığı).

## 3. Yazım kuralları

- Ekran metnini elle yazma; `message("<anahtar>")` ile `src/locales/tr.json` dosyasından al. Öğeyi rol ve
  etiketle bul (`getByRole`, `getByLabel`); CSS sınıfıyla bulma.
- Kullanıcı adı ve parola yalnız ortamdan gelir (`harness.mjs` okur). Dosyaya, belgeye ya da sohbete yazma.
- Senaryo kendi kaydını kendisi oluşturur; uydurma veriye ya da önceki senaryonun bıraktığı kayda güvenmez.
  Oluşturduğu kaydın adına benzersiz bir ek koy (`Date.now()`).
- Konsol hatası, 5xx yanıtı ve dış adrese istek senaryoyu düşürür (harness denetler). Bilerek 4xx beklenen
  istek sayfa dışından gönderilir (`page.request`), örnekteki gibi.
- Kısa ve sıralı tut: bir akış, bir dosya; bekleme süresi yazma, `waitForURL` ve `waitFor` kullan.

## 4. Dene ve bildir

- Her dosyada `node --check <dosya>` çalıştır.
- Akışın kendisini aynı oturumda gerçek tarayıcıda baştan sona yürüt (kullanıcı tarayıcıda giriş yapar;
  parolayı isteme). Senaryodaki adımlar ve metinler orada gördüğünle aynı olmalı.
- Senaryonun tamamı yönetici parolası gerektirdiği için şablonun kalite kapısında ve kurum ortamında çalışır.
  Kullanıcıya bunu, yazılan senaryoları ve tarayıcıda yürütülen akışları ayrı ayrı söyle; çalışmayanı
  "çalıştı" diye yazma.
