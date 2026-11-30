---
name: vc-entegrasyon
description: Projeyi kurum şablonuna (kt-scaffold) entegre etme adımlarını yürütür; Windows'ta projeyi WSL'e taşır, sonunda projeyi geliştirenin GitHub hesabında yeni bir depoya yükler. Yalnız kullanıcı açıkça şablona geçişi, entegrasyonu ya da kuruma göndermeyi istediğinde kullan.
---

# Kurum şablonuna entegrasyon

Bu adım geri dönüşü zahmetli ve kota tüketen bir iştir. Kullanıcı açıkça istemeden başlatma. Şablon bir kodla
durursa bu klasördeki `hata-kodlari.md` dosyasına bak ve kullanıcıya sade Türkçe karşılığını söyle.

## Başlamadan önce

1. `docs/standart/08-sablona-entegrasyon.md` belgesinin tamamını oku.
2. Kullanıcıya sade dille şunu söyle ve onay al:
   - entegrasyondan sonra her kayıt 12 uzmanlı denetimden geçer;
   - işler yavaşlar ve kota harcaması artar;
   - bu yüzden entegrasyon yalnız proje olgunlaşınca yapılır.
3. Ön koşulları kontrol et ve eksikleri bildir:
   - `python vc.py denetle tam` temiz geçiyor;
   - `vc-inceleyici` ajanının "geçiş öncesi" taraması önemli bulgu döndürmüyor; bulguları geçişten önce,
     projenin kendi klasöründe düzelt (orada her kayıt 12 uzmanlı denetimden geçmez);
   - gereksinim belgeleri güncel ve `Status: Accepted`;
   - şablonun güncel kopyası ve `kt-iskelet` aracı erişilebilir. Sürümü `.kt-scaffold/answers.yml` içindeki
     `generator_version` ile karşılaştır.
4. Şablonun kopyasını ya da `kt-iskelet` aracını kendin kurma; kullanıcıdan şablonu yöneten ekibin yoluyla
   edinmesini iste.
5. `docs/sicil.md` dosyasında Entegrasyon satırına başlangıç tarihini yaz.

## Windows'ta: önce WSL'e taşı

Şablonun yönetilen incelemesi Windows'ta çalışmıyor. Şablonu yöneten ekip düzeltene kadar entegrasyon, projenin
WSL'deki Ubuntu'ya taşınmış tek kopyasında yapılır.

1. `python vc.py wsl` ile durumu gör.
2. Ubuntu yoksa kullanıcıya kurulumu öner. Kurulum yönetici izni ister. Linux kullanıcı adını ve parolasını
   kullanıcı kendi penceresinde belirler; parolayı sohbete yazmaz.
3. Kullanıcının onayıyla `python vc.py wsl hazirla` çalıştır.
4. Docker eksikse kullanıcıya Docker Desktop'ta bu dağıtımın WSL bağlantısını açtır.
5. Kayda alınmamış değişiklik varsa kullanıcıya sorup kayıt al.
6. Uygulama açıksa kullanıcıya sorup kapat.
7. `python vc.py wsl tasi` çalıştır.
8. Kullanıcıya şunu söyle: Claude masaüstü uygulamasında yeni bir oturum açmalı; ortam olarak WSL'i, klasör
   olarak komutun yazdığı yolu seçmeli. Bundan sonraki her adım o oturumda yapılır. Windows'taki kopya
   arşivdir; orada çalışılmaz.

macOS ve Linux'ta proje yerinde kalır.

## Yürütme

Belgedeki adımları sırayla uygula. Her adımın sonunda ne yapıldığını ve neyin kaldığını söyle.

- Entegrasyonu projenin kendi klasöründe değil, **yeni bir klasörde** yap; eski klasör dokunulmadan kalır.
- Şablonun yönettiği dosyaların üzerine yazma, onları elle düzenleme, denetim kancalarını atlatma.
- Kurum ortamının değerlerini (adres, depolama sınıfı, sunucu adı) uydurma; kullanıcıdan ya da şablonu yöneten
  ekipten iste.
- Şablon kendi kararıyla çelişirse durup sorma: projenin kayıtlı doğrusunu sürdür, çelişkiyi not et ve
  kullanıcıya şablon ekibine iletmesi için bildir.
- Entegrasyondan sonraki kayıtları az sayıda ve dolu tut.

## Kuruma gönderme: geliştirenin GitHub hesabında yeni depo

1. Kullanıcının GitHub hesabı yoksa github.com'da hesap açmasını iste; hesabı kullanıcı kendisi açar.
2. GitHub komut aracı (`gh`) yoksa kurulumunu öner ve kullanıcının onayıyla kur.
3. `gh auth status` ile bağlı mı bak. Bağlı değilse `gh auth login --web` çalıştır. Kullanıcı tarayıcıda kendi
   hesabıyla onaylar; tek kullanımlık kodu kullanıcı girer.
4. Depo adı (kısa ad önerilir) ve görünürlük için kullanıcıya sor. Önerin gizli depodur.
5. Kullanıcının açık onayıyla `gh repo create <ad> --private --source . --push` çalıştır; kullanıcı açık depo
   seçtiyse `--public`.
6. İnceleyecek kişilerin GitHub adlarını kullanıcıdan al ve onayıyla erişim ver.
7. Depo adresini `docs/sicil.md` dosyasındaki "GitHub deposu" satırına yaz. Entegrasyon satırına bitiş
   tarihini, Kurumda satırına başlangıç tarihini yaz.

## Bitince

Kullanıcıya şunları bildir:
- hangi adımların tamamlandığı;
- hangi denetimlerin geçtiği;
- deponun adresi;
- kurum tarafında kalan işler: güvenlik taraması, uçtan uca tarayıcı testi, dağıtım değerleri, gerçek veriyle
  ilk çalıştırma;
- şablon ekibine iletilecek notlar.
