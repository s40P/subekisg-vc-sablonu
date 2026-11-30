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

## 4. Çalıştır ve bildir

- Her dosyada `node --check <dosya>` çalıştır.
- Senaryoları yerel geliştirme hesabıyla çalıştır. Hesabın adı ve parolası `vc.py` içindeki `YEREL_YONETICI`
  satırındadır; gizli değildir ve yalnız bu bilgisayardaki veritabanında bulunur. Uygulama açık olmalıdır
  (`python vc.py ac`). `e2e` klasöründe:
  1. `npm ci`; tarayıcı ilk kez gerekiyorsa `npx playwright install chromium` (bir kez, birkaç dakika).
  2. `APP_E2E_BASE=<projenin adresi> APP_E2E_SUPER_ADMIN_USER=<ad> APP_E2E_SUPER_ADMIN_PASS=<parola> npm run <alan>`
     (Windows'ta ortam değerlerini PowerShell'de `$env:AD="..."` ile ver).
- Paket Node.js 22 ister (`e2e/.nvmrc`); başka sürümde `npm ci` durur. Node.js 22 yoksa ya da indirme
  engelleniyorsa senaryoları çalıştırmadan bırak: akışı aynı oturumda gerçek tarayıcıda baştan sona yürüt ve
  kullanıcıya senaryoların şablonun kalite kapısında çalışacağını söyle. Node'u sormadan kurma.
- Bir senaryo kalırsa önce uygulamada mı yoksa senaryoda mı hata olduğunu ayır. Uygulama hatasını `/vc-hata`
  ile düzelt. Testi zayıflatma.
- Kullanıcıya şunu söyle: hangi akışlar yazıldı, kaç senaryo çalıştırıldı ve kaçı geçti, hangisi
  çalıştırılamadı ve neden. `e2e/node_modules` ve `e2e/test-results` Git'e girmez.
