# Proje görüşmesi

Kurulumdan önce kullanıcıyla yapılan görüşmenin yöntemi. Amaç, projenin tasarımını ve kapsamını kod yazılmadan
netleştirmek. Soruları **bu projeye göre sen üretirsin**; aşağıdaki konular neyin kapsanması gerektiğini söyler,
hazır bir liste değildir.

## Nasıl sorulur

- Kullanıcının anlattığından yola çık: o projede gerçekten belirsiz olanı sor, bilinen ya da anlatımdan açıkça
  çıkan şeyi sorma (özette "anlatımınızdan" diye göster).
- Bol soru sor; ama her soru projenin tasarımını, ekranlarını ya da kapsamını değiştirecek bir cevap aramalı.
  Genel bir anket değil, bu projenin ayrıntısını çıkaran bir görüşme yap.
- Sorular turlar hâlinde gelir. Seçenekli sorular `AskUserQuestion` ile, tur başına en çok dört soru; açık uçlu
  sorular düz mesajla. Bir turun cevabı sonraki turun sorularını belirler.
- Her seçenekli soruda ilk seçenek senin önerindir ve "(Önerilen)" diye işaretlenir. Öneriyi o ana kadar
  öğrendiklerinden çıkar.
- Kullanıcı bir soruyu ya da turu sana bırakabilir ("sen karar ver", "bilmiyorum", "fark etmez"); o zaman önerin
  karar olur ve özette "asistanın önerisi" diye işaretlenir. "Gerisini sen belirle" derse kalan konuları
  önerilerinle doldur ve doğrudan özete geç.
- Sorular teknik değildir. "Veritabanı, API, uç, rol, kiracı" gibi sözcükler kullanma; "bilgi, kayıt, ekran,
  kullanıcı grubu, birim" de. Teknoloji sorusu sorma; teknoloji sabittir (`standart/03-teknoloji-ve-yapi.md`).
- Kapsamı daraltacak yönde yönlendirme. Kullanıcının istediği bir şey kategorilere ya da örnek ekranlara
  uymuyorsa bu bir sorun değildir; nasıl görüneceğini ve çalışacağını sor.

## Kapsanacak konular

Her konuda projeye göre birkaç soru üret. Sıra önerilen sıradır; cevaplara göre değiştirebilirsin.

1. **Amaç ve bugünkü durum.** Hangi sorunu çözüyor, iş bugün nasıl yapılıyor, neyi kolaylaştıracak, başarı
   nasıl anlaşılacak.
2. **Kullanıcılar.** Kimler kullanacak, her grup ne için gelecek, kaç kişi, ne sıklıkla, hangi cihazda; kim
   neyi görebilmeli, kim neyi değiştirebilmeli.
3. **Ekranlar ve akış.** İlk açılışta ne görülmeli; ana ekranlar; en sık yapılacak işler adım adım; onay,
   aşama, bildirim, hatırlatma var mı; neyin dışarı alınacağı (Excel, PDF, yazdırma).
4. **Bilgi.** Hangi bilgiler tutulacak ve her birinde ne var; nereden gelecek (dosya yükleme, elle giriş, başka
   bir sistem); ne sıklıkla yenilenecek; geçmişin ne kadarı görülecek; hesaplanması gereken göstergeler.
   Geliştirme bu bilgisayarda yapılır, gerçek veriyle çalışma kurum ortamındadır; geliştirmede hangi veriyle
   çalışılacağını (uydurma, örnek dosya) sor. Yerel ve statik türde sunucu ve veritabanı yoktur: girilen bilgi
   tarayıcıda, hazır veri proje içindeki dosyalarda durur; bu, kullanıcının cevaplarıyla çelişiyorsa (ör.
   birden çok kişi aynı kayda yazacak) türü yeniden konuş.
5. **Görünüm ve dil.** Yoğunluk (ferah ya da bir ekranda çok bilgi), açık ya da koyu ekran, kurum adı, ekran
   dilinin tonu (yönetici dili ya da işin kendi dili), beğenilen ya da istenmeyen bir örnek. Renk teması burada
   sorulmaz; 5. adımda temalar tarayıcıda gösterilerek seçtirilir. Buradaki cevaplar o seçimde önerin olur.
6. **Kapsam ve öncelik.** Cevaplardan bir yetenek listesi çıkar (her biri tek cümle); hangileri ilk sürümde,
   hangileri sonra; açıkça istenmeyen ya da bu projenin işi olmayan şey; giriş biçimi (yalnız tam türde);
   kararları kim verecek;
   varsa teslim tarihi (süre tahmini verme, yalnız tarihi not al).

## Kategori

İlk iki konudan sonra `kategoriler/README.md` dosyasını oku ve projenin hangi kategori kılavuzlarından
yararlanacağını öner. Kategoriler yol göstericidir, sınır değildir:

- Proje bir kategoriye uyuyorsa onu öner.
- Birden çok kategoriden parça taşıyorsa hepsini öner ve hangi ekranın hangisinden yararlanacağını söyle.
- Hiçbirine uymuyorsa "serbest" öner; ekranlar ortak standartla ve görüşmenin kararlarıyla kurulur.
- Kapsamı bir kategoriye sığdırmak için hiçbir isteği çıkarma ya da değiştirme.

## Özet

Görüşmenin sonunda tek ekranlık bir özet yaz ve onaylat:

- amaç ve başarı ölçüsü; kullanıcı grupları ve kimin neyi görüp değiştirebileceği;
- yararlanılacak kategori kılavuzları (ya da "serbest") ve gerekçesi;
- ana ekranlar ve akışlar; bilginin kaynağı ve geliştirme verisi;
- ilk sürüm yetenekleri; sonraki sürüme kalanlar; kapsam dışı;
- proje türü (tam, yerel, statik) ve gerekçesi;
- görünüm, kurum adı, ekran dili, giriş biçimi; ürün sahibi ve varsa tarih.

Her kararın yanına kaynağını yaz: "sizin kararınız", "anlatımınızdan" ya da "asistanın önerisi". Kullanıcı bir
öneriyi değiştirmek isterse özeti güncelleyip yeniden sun.
