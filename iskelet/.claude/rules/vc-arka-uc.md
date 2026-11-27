---
paths:
  - app/backend/**
  - schema/**
---

# Arka uç kuralları

Ayrıntı: `docs/standart/03-teknoloji-ve-yapi.md`, `docs/standart/07-veri-ve-guvenlik.md`.

- Katman yönü: `api → services → infrastructure/repositories → domain`. Uç kodu veritabanını doğrudan sorgulamaz.
- Uçlar `async`; bağımlılıklar `Annotated[..., Depends(...)]`. Uç içinde depo, ayar ya da oturum kurulmaz.
- Her girdi ve çıktı tiplidir (`app/schemas/`). `mypy` sıkı kipte geçer.
- SQL her zaman parametrelidir; metin birleştirerek sorgu yazılmaz.
- Fonksiyon 50 satırı, karmaşıklık 15'i geçmez.
- Ayar yalnız `app/core/config.py` içindeki ayar nesnesinden okunur. Yeni ayar İngilizce ve ön eklidir;
  `app/backend/.env.example` ve `app/infra/docker-compose.local.yml` ile birlikte eklenir.
- Yollar çoğul ve API ön eki tek yerdedir. Dışarıya iç kimlik çıkmaz; `public_id` kullanılır.
- Hata zarfı: `{"detail": {"code": "kararli_kod", "message": "güvenli açıklama"}}`. Yığın izi, sorgu ve iç yol
  dönmez. Liste uçları sayfalı ve sıralıdır.
- Her uç yetkiyi ve kiracı kapsamını denetler; kayıt sahipliği hizmet katmanında doğrulanır.
- Tablolar zorunlu sütunları ortak karışımdan (`app/domain/models/mixins.py`) alır. Silme yazılımsaldır.
- Şema yalnız geçişle değişir: modeli değiştir → `python vc.py sema uret <ad>` → üretilen geçişi oku →
  `python vc.py sema uygula`. Çalışan uygulama tablo oluşturmaz.
- API değiştiyse `python vc.py sozlesme`.
- Yeni davranış testiyle gelir: başarılı yol, bozuk girdi, yetkisiz erişim, bulunamadı. Geçmeyen test
  zayıflatılmaz ya da atlanmaz.
- Kayıtlara parola, belirteç, kişisel veri ve istek gövdesi yazılmaz.
- Yeni paket eklemeden önce sor; eklenen paket tam sürümle sabitlenir ve `docs/bagimliliklar.md` dosyasına yazılır.
