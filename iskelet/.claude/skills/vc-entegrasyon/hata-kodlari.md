# Şablonun hata kodları: sade Türkçe karşılıkları

Şablon bir işi durdurduğunda İngilizce bir kod yazar. Bu dosya o kodların ne anlama geldiğini ve ne
yapılacağını sade Türkçe söyler. Kullanıcıya kodu değil, sağdaki açıklamayı aktar. Bir kancayı atlatmak,
`--no-verify` kullanmak ya da şablonun yönettiği bir dosyayı elle değiştirmek hiçbir satırda çözüm değildir.
Kaynak: şablonun `docs/tr/11-sorun-giderme.md` belgesi ve ilk projenin notları.

| Kod ya da ileti | Anlamı | Ne yapılır |
|---|---|---|
| `GOVERNED_REVIEW_REQUIRED` | Kayıt, 12 uzmanlı incelemenin onayı olmadan alınmak istendi. | Önce yönetilen incelemeyi çalıştır; onay gelince kaydı al. |
| `PROMPT_METADATA_MISSING` | Oturumun mesaj kaydı bulunamadı. Çoğunlukla oturum proje kökünde ya da aynı sistemde (Windows / WSL) açılmamıştır. | Oturumu projenin kökünde ve WSL içinde aç; mesajı yeniden gönder. |
| `BLOCKED_INCOMPLETE` | İnceleme eksik bilgi yüzünden tamamlanamadı. | Hangi adımın eksik kaldığını iletiden oku; adımı tamamlayıp incelemeyi yeniden başlat. |
| `GOVERNANCE_RECORD_UNAVAILABLE`, `root-not-writable` | Şablonun ortak kayıt klasörü yok ya da yazılamıyor. | Windows'ta `python vc.py wsl hazirla` (WSL'de `/var/lib/kt-scaffold/governance` klasörünü açar). Klasörü projeye ya da ana klasöre taşıma. |
| `python-runtime-mismatch`, `venv-missing` | Şablonun Python ortamı kurulmamış ya da Python sürümü 3.12'den eski. | Proje kökünde `python3 .kt-scaffold/hooks/python_environment.py hazirla`; sonra yeni mesaj gönder. |
| `not-a-repository`, `no-commit` | Proje bir Git deposu değil ya da ilk kayıt yok. | Şablonun ilk kayıt adımını tamamla; kancayı kapatma. |
| `GOVERNANCE_DRIFT_DETECTED`, "yönetişim yüzeyi kanonik özetten saptı" | Şablonun yönettiği bir dosya değişti. | İletideki `python3 .kt-scaffold/hooks/governance_client.py restore <yol>` komutuyla dosyayı doğru hâline döndür. |
| `GOVERNANCE_SURFACE_PROTECTED` | Şablonun yönettiği bir dosya düzenlenmek istendi. | Dosyayı elle değiştirme. Gerekirse şablonun güncelleme yolu (`kt-iskelet guncelle`) kullanılır. |
| `UNSAFE_DIRECT_COMMIT_SHAPE` | Kayıt kancası bileşik bir kabuk komutunu kayıt girişimi sandı. | Komutu parçalara böl; dosyaya yazmayı düzenleme aracıyla yap. |
| `consultation-unrecorded`, `review-artifact-invalid`, `prompt-metadata-invalid` | İnceleme kaydı yazılamadı ya da okunamadı. Windows'ta bu, şablonun bilinen hatasıdır. | Windows'taysan işi WSL'deki kopyaya taşı (`python vc.py wsl tasi`). WSL'de çıkarsa kayıt klasörünün sahibini ve kipini (1777) denetle. |
| `conflict` (`guncelle`) | Şablonun yönettiği bir dosya projede değiştirilmiş. | Üzerine yazma. Şablonun davranışıyla projenin kayıtlı kararını birleştir; çözemezsen kullanıcıya sor. |

## İlk projede görülen tuzaklar

- **`dependency-admission.json` kendiliğinden eski hâline dönebiliyor.** Şablonun eşitleme aracı bu dosyayı
  oturum açılışında ve beş dakikada bir şablonun kayıtlı hâline çeviriyor. Projenin kayıtlı hâli
  `git checkout -- dependency-admission.json` ile geri alınır. Bu şablonun sorunudur; ekibe bildirildi.
- **Oturum alt klasörde açılırsa kancalar yüklenmez.** O zaman kayıtlar denetimsiz geçer. Oturum her zaman
  projenin kökünde açılır.
- **Windows oturumundan WSL'deki projede inceleme çalıştırılamaz.** Mesaj kaydı Windows'a yazılır, WSL ise
  kendi klasörüne bakar. İnceleme yalnız WSL oturumunda çalışır.
- **Kişisel GitHub hesabında "Build & Push" işi çalışmaz.** Bu iş kurum hesabında çalışır; kişisel depoda
  kırmızı görünmesi proje kusuru değildir.
