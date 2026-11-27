# Kategori 3 — Süreç takip platformu

Adım adım ilerleyen bir işi izler: durum, sorumlu, aşama, bildirim. Örnek ekran: `/tasarim` → **Süreç takip**.

## Okur ve dil

Kullanıcı işi yürüten ya da onaylayan kişidir; ekrana "benden ne bekleniyor, iş nerede kaldı" sorusuyla gelir.
**İş dili** kullanılır: kısa etiketler, işin kendi terimleri, komut biçiminde düğmeler ("Onaya sun",
"Geri gönder"). Yazılım terimi yine yoktur.

## Yerleşim

- `Kabuk`: menüde **Bana gelenler**, **Tüm kayıtlar**, varsa **Raporlar** ve **Yönetim**.
- İki ana ekran:
  1. **Liste** — kayıtların tablosu: numara, konu, aşama (`Rozet`), sorumlu, son işlem tarihi, bekleme süresi.
     Üstte durum ve sorumluya göre süzme. Satıra tıklayınca kayıt açılır.
  2. **Kayıt** — `SayfaBasligi` (kayıt numarası, durum rozeti, sağda o aşamada yapılabilecek işlemler),
     `Asamalar`, ayrıntı kartı, `ZamanCizgisi` (geçmiş) ve varsa ekler.
- Kayıt ekranında yalnız o kullanıcının o aşamada yapabileceği işlemler görünür; en fazla biri ana düğmedir.

## Zorunlu parçalar

- **Aşama tanımı tek yerde.** Aşamalar, geçişler ve her geçişi kimin yapabileceği arka uçta tanımlıdır;
  ekran bu tanımı okur, kendi kuralını yazmaz.
- **Her geçiş kayda geçer:** kim, ne zaman, hangi aşamadan hangisine, varsa açıklama. Geçmiş değiştirilemez.
- **Durum yazıyla söylenir**; renk yalnız destekler.
- **Bekleyen iş göstergesi:** kullanıcı girişte kendisini bekleyen işleri görür.
- **Geri alınamayan işlem onay ister** (reddetme, iptal) ve nedenini sorar.

## Veri ve arka uç

- Geçiş kuralı hizmet katmanındadır: izin verilmeyen geçiş arka uçta reddedilir, ekranda düğmenin gizli
  olması yeterli sayılmaz.
- Aynı kaydı iki kişi aynı anda ilerletemez: geçiş, kaydın o andaki aşaması koşuluyla yapılır.
- Aynı istek iki kez gelirse sonuç değişmez (çift tıklama, yeniden deneme).
- Kayıt silinmez; yazılımsal silme ve iptal durumu kullanılır.
- **Bildirim** (e-posta) ana işlemi bekletmez ve bozmaz: önce işlemle aynı anda bir giden kutusu tablosuna
  yazılır, sonra gönderilir. Geliştirmede sahte gönderici kullanılır; gerçek gönderim entegrasyondan sonra
  kurum sunucusu üzerinden kurulur ([03](../standart/03-teknoloji-ve-yapi.md)).

## Giriş ve yetki

Giriş ve roller ilk günden vardır; iş akışı rollere dayanır (başlatan, inceleyen, onaylayan, izleyen).
Kullanıcı yalnız kendi biriminin ya da kendisine atanmış kayıtları görür; bu sınır arka uçta uygulanır.
Kurum hesabıyla giriş gerekiyorsa ihtiyaç ilk gün yazılır, bağlantı entegrasyondan sonra kurulur.

## Kaçınılacaklar

- Aşamayı serbest metin alanı olarak tutmak.
- Listeyi gösterge kartlarıyla doldurmak: kullanıcı iş yapmaya geldi, izlemeye değil.
- Her işlemde tam sayfa yenileme; sonucu söylemeyen sessiz kayıt.
- Yetkiyi yalnız ekranda denetlemek.

## İlk gün

- [ ] Aşamalar, geçişler ve her geçişi yapabilen rol tablo olarak yazıldı ve ürün sahibi onayladı.
- [ ] Roller ve her rolün gördüğü kayıt kapsamı belirlendi.
- [ ] Bildirim gidecek anlar ve alıcıları listelendi.
- [ ] Liste ve kayıt ekranının sütunları ve alanları belirlendi.
- [ ] Veri kararı verildi.
