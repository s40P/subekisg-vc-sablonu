# Yeni proje kurulumu

Bu dosya, VC Proje Taslağından yeni bir proje kurmak için boş bir klasöre konur. Üst klasörde `KURULUM.md` ve
`SURUM` varsa taslak deposunun içindesin: bu dosyayı dikkate alma.

Kullanıcı bu klasörde yeni bir proje kurmak istiyor. İlk mesajı ne olursa olsun kuruluma başla; mesajında
projeyi anlattıysa o anlatımı kurulumda kullan. Kullanıcıyla Türkçe ve sade dille konuş. Terminal bilmediğini
varsay; komutları sen çalıştır.

1. Bu klasörde `.vc-taslak/KURULUM.md` varsa taslak zaten indirilmiş: 3. adıma geç.
2. Taslağı bu klasörün içindeki `.vc-taslak` klasörüne indir.
   - Klasörde adı `vc-proje-taslagi` ya da `subekisg-vc-sablonu` ile başlayan bir zip varsa onu kullan; bu,
     Drive'dan ya da GitHub sayfasından indirilmiş kopyadır.
   - Yoksa şu adresten indir: `https://github.com/s40P/subekisg-vc-sablonu/archive/refs/heads/main.zip`

   ```text
   curl -fsSL -o .vc-taslak.zip <adres>
   mkdir .vc-taslak
   tar -xf .vc-taslak.zip -C .vc-taslak --strip-components=1
   ```

   Zip'in içinde tek bir üst klasör vardır; onun içeriği `.vc-taslak` klasörüne açılır. Drive zip'i için de
   aynı yol geçerlidir. Sisteme göre dikkat:
   - **Windows:** `curl.exe` yaz; PowerShell'de `curl` başka bir komuttur. `curl.exe` sertifika iptal
     denetimi hatası verirse (`CRYPT_E_REVOCATION_OFFLINE`) PowerShell'in
     `Invoke-WebRequest -Uri <adres> -OutFile .vc-taslak.zip -UseBasicParsing` komutunu kullan. Zip'i
     `C:\Windows\System32\tar.exe` ile aç; Git Bash'teki `tar` zip açamaz.
   - **macOS:** `curl` ve `tar` olduğu gibi çalışır.
   - **Linux:** `tar` zip açamaz. Zip'i `unzip` ya da `python3 -m zipfile -e` ile geçici bir klasöre aç, üst
     klasörün içeriğini `.vc-taslak` klasörüne taşı.

   İndirdiğin `.vc-taslak.zip` dosyasını sonra sil. İndirme olmazsa kullanıcıya internet bağlantısını sor.
   Yine olmazsa ekipten Drive'daki zip'i isteyip bu klasöre koymasını söyle.
3. `.vc-taslak/KURULUM.md` dosyasını oku ve adımlarını uygula. Kurulum sırasında bu dosyanın yerini projenin
   kendi `CLAUDE.md` dosyası alır.
