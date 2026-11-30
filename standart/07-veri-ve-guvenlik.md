# Veri ve güvenlik

## Veri kararı (proje başında)

Projeler geliştirme bilgisayarlarında geliştirilir; gerçek veriyle çalışma, proje kurum şablonuna entegre
edildikten sonra kurum ortamında olur. Geliştirmede hangi verinin kullanılacağı ilk gün kararlaştırılır ve
`docs/kararlar.md` dosyasına yazılır.

| Seçenek | Ne zaman | Koşul |
|---|---|---|
| Uydurma veri | Varsayılan; ekranları ve testleri denemek için | Gerçeğe benzeyen veriyi üreten bir araç projede bulunur (`/vc-veri`, `python vc.py veri`) |
| Örnek dosya | Hesapların gerçek veriyle tutarlı olduğunu görmek gerektiğinde | Dosyayı ürün sahibi verir; dosya depoya girmez |

Karar ne olursa olsun:

- Veri dosyaları depoya girmez (`data/` klasörü Git'in dışındadır).
- Uydurma veriden çıkan ad ve rakam gerçek bulgu gibi sunulmaz; ekran metnine ve belgeye konmaz.
- Gerçek veriyle ilk çalıştırma kurum ortamında, ürün sahibiyle birlikte yapılır.

## Gizli değerler

- Parola, anahtar ve bağlantı bilgisi koda, belgeye, kayıt mesajına ve örnek dosyaya yazılmaz.
- Yerel gizli değerleri `vc.py` üretir ve `app/infra/.data/` altında tutar; bu klasör Git'in dışındadır.
  Asistanın bu klasörü ve `app/infra/.env` dosyasını okuması `.claude/settings.json` ile engellidir.
- `git add -A` ve `git clean` dikkatle kullanılır: ilki izlenmeyen gizli dosyayı depoya ekleyebilir, ikincisi
  silebilir.
- Yerel geliştirme hesabı (`yonetici` / `yerel-gelistirme-parolasi`) bu kuralın tek istisnasıdır: gizli
  değildir, `python vc.py ac` her açılışta kurar, giriş ekranı yalnız geliştirme sunucusunda gösterir. Yalnız
  geliştirme bilgisayarındaki veritabanında bulunur; canlı ortamda gerçek hesaplar kurum şablonuyla kurulur ve bu
  hesap oraya taşınmaz. Asistan bu hesapla giriş yapabilir.
- Başka parolayı asistan sohbette yinelemez ve forma yazmaz. Ayrı bir yönetici hesabını kullanıcı
  `python vc.py yonetici` ile kendisi oluşturur; parola en az 15 karakterdir ve kullanıcı adını içermez.
- Projeyi paylaşmak için `python vc.py paketle` kullanılır; paket gizli değerleri ve yerel veritabanını içermez.

## Kod

- Girdi sunucuda doğrulanır: tip, uzunluk, biçim ve iş kuralı.
- SQL parametrelidir. İşletim sistemi komutu kullanıcı girdisiyle kurulmaz.
- Kullanıcıya yığın izi, sorgu, iç yol ya da çatı ayrıntısı gösterilmez; kararlı hata kodu döner.
- Kayıtlara (log) parola, belirteç, kişisel veri ve istek gövdesi yazılmaz.
- Dosya yüklemede tür ve boyut sınırı vardır; dosya sunucunun ürettiği adla saklanır, çalıştırılmaz.
- Her uç yetkiyi ve kaydın sahibini arka uçta denetler. Yönetici yetkisi uygulama içindedir; veritabanı ya da
  sunucu yöneticiliği anlamına gelmez.
- Dışarıdan gelen içerik (yüklenen dosya, başka sistemin yanıtı, dil modeli çıktısı) veri olarak işlenir;
  komut ya da yetki sayılmaz.

## Depoyu paylaşmadan önce

GitHub'a ya da başka bir yere ilk göndermeden önce:

1. İzlenen dosyalarda gizli değer ve veri dosyası taranır; geçmiş kayıtlar da taranır.
2. Depo **özel** açılır. Mümkünse kurumun hesabında açılır.
3. Kayıtlardaki yazar e-postasının görünür olacağı ürün sahibine söylenir.
4. Otomatik paket yükseltme önerileri (Dependabot) birleştirilmez; yükseltme şablon güncellemesiyle gelir.
