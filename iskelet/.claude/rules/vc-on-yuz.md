---
paths:
  - app/frontend/**
---

# Ön yüz kuralları

Ayrıntı: `docs/standart/04-tasarim.md`, `docs/standart/05-metin-ve-dil.md`, `docs/kilavuz/kategori.md`.

- Ekran `src/components/ui/` altındaki ortak parçalarla kurulur. Aynı işi gören ikinci bir parça yazma; eksik
  varsa ortak sete ekle ve `/tasarim` sayfasına örneğini koy.
- Sabit renk kodu, yazı boyutu ve boşluk değeri yazma; `src/tasarim/` altındaki belirteçleri kullan. Yeni
  belirteç ürün sahibine sorulur.
- Sayı ve tarihi yalnız `src/lib/format.ts` ile yaz.
- Sayfalar `fetch` çağırmaz; `src/services/` altındaki hizmeti çağırır. API tipleri `src/types/api.d.ts`
  dosyasından türetilir, elle yazılmaz. `any` kullanılmaz.
- Her veri bölümünün yükleniyor, boş ve hata durumu vardır (`Yukleniyor`, `BosDurum`, `HataDurumu`).
- Sayfa dosyası `<Ad>Page.tsx`; rota `App.tsx`, menü `src/lib/menu.ts` içinde birlikte eklenir.
- Menüde gizlemek yetki değildir; uç arka uçta da korunur.
- Giriş, ana sayfa, yetkisiz ve bulunamadı ekranları ile ortak parçaların metni `src/locales/tr.json`
  kataloğundadır.
- Toplu metin değişikliğini uygulamadan önce önce/sonra listesiyle sor.
- Bölüm başına en fazla bir açıklama satırı; grafik katlanır bölüme konmaz; uzun tablo ilk 10 satır.
- İçeriği gizleyebilecek `overflow: hidden` kapsayıcıya konmaz.
- Ekran değiştiyse iş `/vc-gorsel-denetim` ile biter.
