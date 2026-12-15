// Ortak ekran parçalarının canlı örnekleri. Yalnız geliştirme kipinde /tasarim adresinde açılır.
// Buradaki bütün adlar ve rakamlar uydurmadır; gerçek bir bulgu ya da kayıt değildir.
// Yeni bir ekran tasarlarken önce buradaki en yakın örneğe bakın ve aynı parçaları, aynı sırayla kullanın.
import {useState, type ComponentType, type CSSProperties} from 'react';
import {
  Alan,
  Asamalar,
  Belir,
  BilgiCipleri,
  Bolum,
  BosDurum,
  Bulgu,
  CubukListesi,
  Dugme,
  HataDurumu,
  Ipucu,
  Kabuk,
  Kart,
  Kpi,
  Oneri,
  RaporBolum,
  RaporKabugu,
  Rozet,
  SayfaBasligi,
  Tablo,
  TemaSecici,
  Uyari,
  Yukleniyor,
  ZamanCizgisi,
  type MenuGrubu,
  type Sutun,
} from '@/components/ui';
import {kisa, sayi, tarihSaat, yuzde} from '@/lib/format';
import {TEMALAR} from '@/tasarim/temalar';

const GORUNUMLER = [
  ['parcalar', 'Parçalar'],
  ['rapor', 'Rapor'],
  ['pano', 'Pano'],
  ['surec', 'Süreç takip'],
  ['operasyon', 'Operasyon'],
] as const;
type Gorunum = (typeof GORUNUMLER)[number][0];

const MENU: MenuGrubu[] = [
  {ogeler: [{yol: '/tasarim', ad: 'Genel bakış'}]},
  {
    baslik: 'İnceleme',
    ogeler: [
      {yol: '/tasarim/bolgeler', ad: 'Bölgeler'},
      {yol: '/tasarim/subeler', ad: 'Şubeler'},
    ],
  },
  {baslik: 'Yönetim', ogeler: [{yol: '/tasarim/kullanicilar', ad: 'Kullanıcılar'}]},
];

interface Sube {
  ad: string;
  bolge: string;
  basvuru: number;
  sure: number;
  zamaninda: number;
}
const SUBELER: Sube[] = [
  ['Çınarlı', 'Marmara', 1284, 1.8, 96.2],
  ['Yeniköy', 'Marmara', 1102, 2.1, 94.0],
  ['Kordon', 'Ege', 987, 2.0, 93.4],
  ['Meydan', 'İç Anadolu', 941, 2.6, 90.1],
  ['Sahil', 'Akdeniz', 902, 2.3, 92.7],
  ['Çarşı', 'Karadeniz', 866, 3.1, 86.5],
  ['Bağlar', 'Güneydoğu', 811, 2.9, 88.0],
  ['İstasyon', 'İç Anadolu', 790, 2.4, 91.3],
  ['Liman', 'Ege', 745, 2.2, 92.9],
  ['Kale', 'Doğu Anadolu', 702, 3.4, 84.2],
  ['Köprü', 'Marmara', 688, 2.5, 90.8],
  ['Bahçe', 'Akdeniz', 654, 2.7, 89.6],
].map(([ad, bolge, basvuru, sure, zamaninda]) => ({ad, bolge, basvuru, sure, zamaninda}) as Sube);

const SUBE_SUTUNLARI: Sutun<Sube>[] = [
  {anahtar: 'ad', baslik: 'Şube', hucre: (s) => s.ad, sirala: (s) => s.ad},
  {anahtar: 'bolge', baslik: 'Bölge', hucre: (s) => s.bolge, sirala: (s) => s.bolge},
  {anahtar: 'basvuru', baslik: 'Başvuru', sayi: true, hucre: (s) => sayi(s.basvuru), sirala: (s) => s.basvuru},
  {anahtar: 'sure', baslik: 'Ortalama süre (gün)', sayi: true, hucre: (s) => sayi(s.sure, 1), sirala: (s) => s.sure},
  {anahtar: 'zamaninda', baslik: 'Zamanında sonuçlanan', sayi: true, hucre: (s) => yuzde(s.zamaninda), sirala: (s) => s.zamaninda},
];

const BOLGELER = [
  {ad: 'Marmara', deger: 3074, metin: sayi(3074)},
  {ad: 'Ege', deger: 1732, metin: sayi(1732)},
  {ad: 'İç Anadolu', deger: 1731, metin: sayi(1731)},
  {ad: 'Akdeniz', deger: 1556, metin: sayi(1556)},
  {ad: 'Karadeniz', deger: 866, metin: sayi(866)},
];

function Pano() {
  return (
    <Kabuk menu={MENU} kurum="Kurum adı">
      <SayfaBasligi
        baslik="Genel bakış"
        aciklama="Kasım ayında gelen başvurular ve sonuçlanma süreleri."
        aksiyon={<Dugme>Excel olarak indir</Dugme>}
      />
      <div className="izgara izgara-kpi">
        <Kpi etiket="Gelen başvuru" deger={sayi(12480)} degisimYuzde={8.2} alt="geçen aya göre" />
        <Kpi
          etiket="Ortalama sonuçlanma süresi"
          deger="2,4 gün"
          degisimYuzde={-12}
          iyiYon="asagi"
          alt="geçen aya göre"
          ipucu="Başvurunun alındığı gün ile sonuçlandığı gün arasındaki iş günü sayısının ortalaması."
        />
        <Kpi etiket="Zamanında sonuçlanan" deger={yuzde(91.3)} degisimYuzde={1.4} alt="geçen aya göre" />
        <Kpi etiket="Bekleyen başvuru" deger={sayi(318)} degisimYuzde={6.5} iyiYon="asagi" alt="geçen aya göre" />
      </div>
      <Bolum baslik="Bölgeler ve şubeler" aciklama="Başvuruların üçte biri Marmara'dan geliyor.">
        <BilgiCipleri
          cipler={[
            <>
              <strong>12</strong> şube bu ay başvuru aldı
            </>,
            <>
              En yoğun gün <strong>14 Kasım</strong>
            </>,
            <>
              Günlük ortalama <strong>{sayi(594)}</strong> başvuru
            </>,
          ]}
        />
        <div className="izgara izgara-1-2" style={{marginTop: 'var(--b4)'}}>
          <Kart baslik="Bölgelere göre başvuru" alt="Kasım 2026">
            <CubukListesi etiket="Bölgelere göre başvuru sayısı" ogeler={BOLGELER} />
          </Kart>
          <Belir className="kart" gecikme={60}>
            <Tablo etiket="Şubelere göre başvurular" sutunlar={SUBE_SUTUNLARI} satirlar={SUBELER} satirAnahtari={(s) => s.ad} />
          </Belir>
        </div>
      </Bolum>
    </Kabuk>
  );
}

function Rapor() {
  return (
    <RaporKabugu
      kurum="Kurum adı"
      baslik="Başvuru sürelerinde bölgesel fark"
      ozet="Başvuruların onda dokuzu zamanında sonuçlanıyor; gecikmenin yarısından fazlası üç şubede toplanıyor."
      kunye="Dönem: Ocak – Kasım 2026 · Kaynak: başvuru kayıtları · Hazırlayan: Analiz ekibi"
      bolumler={[
        {id: 'durum', baslik: 'Genel durum'},
        {id: 'bulgular', baslik: 'Bulgular'},
        {id: 'oneriler', baslik: 'Öneriler'},
      ]}
    >
      <RaporBolum id="durum" baslik="Genel durum">
        <p>
          Yılın ilk on bir ayında {sayi(131540)} başvuru alındı. Ortalama sonuçlanma süresi 2,4 gün; bu süre geçen yılın
          aynı döneminde 2,9 gündü.
        </p>
        <p>Süre kısalırken bölgeler arasındaki fark açıldı: en hızlı ve en yavaş bölge arasında 1,6 gün var.</p>
        <Kart baslik="Bölgelere göre başvuru" alt="Ocak – Kasım 2026" className="rapor-genis">
          <CubukListesi etiket="Bölgelere göre başvuru sayısı" ogeler={BOLGELER} />
        </Kart>
      </RaporBolum>
      <RaporBolum id="bulgular" baslik="Bulgular">
        <Bulgu baslik="Gecikmenin yarısından fazlası üç şubeden kaynaklanıyor.">
          Geciken {sayi(11400)} başvurunun {sayi(6150)} tanesi Kale, Çarşı ve Bağlar şubelerinde. Bu şubelerde ortalama süre
          3 günün üzerinde.
        </Bulgu>
        <Bulgu baslik="Gecikme ay sonlarında yoğunlaşıyor.">
          Ayın son beş iş gününde alınan başvuruların zamanında sonuçlanma oranı {yuzde(82.4)}; ayın geri kalanında{' '}
          {yuzde(93.6)}.
        </Bulgu>
      </RaporBolum>
      <RaporBolum id="oneriler" baslik="Öneriler">
        <Oneri baslik="Üç şubede ay sonu için ek inceleme desteği planlayın." sorumlu="Bölge müdürlükleri" etki="Gecikmede yaklaşık üçte bir azalma">
          Destek yalnız ayın son beş iş gününü kapsarsa aynı kadroyla karşılanabilir.
        </Oneri>
      </RaporBolum>
    </RaporKabugu>
  );
}

function Surec() {
  return (
    <Kabuk menu={MENU} kurum="Kurum adı">
      <SayfaBasligi
        baslik="Başvuru 2026-00418"
        aciklama={
          <>
            Çınarlı Şubesi · Sorumlu: A. Yılmaz · <Rozet ton="uyari">İncelemede</Rozet>
          </>
        }
        aksiyon={
          <>
            <Dugme>Geri gönder</Dugme>
            <Dugme tur="ana">Onaya sun</Dugme>
          </>
        }
      />
      <div className="kart">
        <Asamalar
          etiket="Başvurunun aşamaları"
          suanki={2}
          asamalar={[
            {ad: 'Başvuru alındı', aciklama: '18.11.2026'},
            {ad: 'Ön kontrol', aciklama: '19.11.2026'},
            {ad: 'İnceleme', aciklama: 'A. Yılmaz'},
            {ad: 'Onay'},
            {ad: 'Sonuç bildirimi'},
          ]}
        />
      </div>
      <div className="izgara izgara-2" style={{marginTop: 'var(--b4)'}}>
        <Kart baslik="Geçmiş">
          <ZamanCizgisi
            olaylar={[
              {zaman: tarihSaat('2026-11-20T09:12:00'), baslik: 'İncelemeye alındı', aciklama: 'A. Yılmaz üstlendi.'},
              {zaman: tarihSaat('2026-11-19T16:40:00'), baslik: 'Ön kontrol tamamlandı', aciklama: 'Eksik belge yok.'},
              {zaman: tarihSaat('2026-11-18T10:05:00'), baslik: 'Başvuru alındı'},
            ]}
          />
        </Kart>
        <Kart baslik="Bekleyen işler" alt="Bu başvuruda sizden beklenenler">
          <BosDurum baslik="Bekleyen iş yok" aciklama="İnceleme tamamlandığında başvuruyu onaya sunabilirsiniz." />
        </Kart>
      </div>
    </Kabuk>
  );
}

function Operasyon() {
  const [tutar, setTutar] = useState('12.500,00');
  const hata = /^\d{1,3}(\.\d{3})*(,\d{1,2})?$/.test(tutar) ? null : 'Tutarı 12.500,00 biçiminde yazın.';
  return (
    <Kabuk menu={MENU} kurum="Kurum adı">
      <SayfaBasligi baslik="Yeni kayıt" aciklama="Kayıt kaydedildiğinde sorumluya bildirim gider." />
      <div className="izgara izgara-2">
        <Kart baslik="Kayıt bilgileri">
          <form className="form" onSubmit={(olay) => olay.preventDefault()}>
            <div className="form-satir">
              <Alan etiket="Şube">
                {(o) => (
                  <select {...o} defaultValue="Çınarlı">
                    {SUBELER.slice(0, 5).map((sube) => (
                      <option key={sube.ad}>{sube.ad}</option>
                    ))}
                  </select>
                )}
              </Alan>
              <Alan etiket="Tutar (TL)" hata={hata}>
                {(o) => <input {...o} inputMode="decimal" value={tutar} onChange={(olay) => setTutar(olay.target.value)} />}
              </Alan>
            </div>
            <Alan etiket="Açıklama" yardim="Kaydı sonradan arayan kişinin anlayacağı kısa bir not.">
              {(o) => <textarea {...o} placeholder="Örneğin: Kasım dönemi düzeltme kaydı" />}
            </Alan>
            <div className="form-alt">
              <Dugme tur="ana" type="submit" disabled={Boolean(hata)}>
                Kaydet
              </Dugme>
              <Dugme tur="sade">Vazgeç</Dugme>
            </div>
          </form>
        </Kart>
        <div className="izgara" style={{alignContent: 'start'}}>
          <Uyari ton="iyi" baslik="Kayıt 2026-00417 kaydedildi.">
            Sorumluya bildirim gönderildi.
          </Uyari>
          <Uyari ton="uyari" baslik="Bu şubede bugün 3 kayıt onay bekliyor." />
          <Kart baslik="Son kayıtlar">
            <Tablo
              etiket="Son kayıtlar"
              satirAnahtari={(s) => s.ad}
              satirlar={SUBELER.slice(0, 4)}
              sutunlar={[
                {anahtar: 'ad', baslik: 'Şube', hucre: (s) => s.ad},
                {anahtar: 'tutar', baslik: 'Tutar', sayi: true, hucre: (s) => kisa(s.basvuru * 1250, 1) + ' TL'},
                {anahtar: 'durum', baslik: 'Durum', hucre: (s) => (s.zamaninda > 92 ? <Rozet ton="iyi">Onaylandı</Rozet> : <Rozet ton="uyari">Onay bekliyor</Rozet>)},
              ]}
            />
          </Kart>
        </div>
      </div>
    </Kabuk>
  );
}

const RENKLER = ['--page', '--surface', '--surface-2', '--ink', '--ink-2', '--muted', '--accent', '--accent-soft', '--kenar-bg'];
const SERILER = ['--s1', '--s2', '--s3', '--s4', '--s5', '--s6', '--s7', '--s8'];
const ornek: CSSProperties = {width: 44, height: 44, borderRadius: 'var(--radius-s)', border: '1px solid var(--border)'};

function Renkler({adlar}: {adlar: string[]}) {
  return (
    <div style={{display: 'flex', flexWrap: 'wrap', gap: 'var(--b3)'}}>
      {adlar.map((ad) => (
        <div key={ad} style={{fontSize: 'var(--yazi-xs)', color: 'var(--muted)'}}>
          <div style={{...ornek, background: `var(${ad})`}} />
          {ad.slice(2)}
        </div>
      ))}
    </div>
  );
}

function Parcalar() {
  return (
    <main className="icerik">
      <SayfaBasligi baslik="Ortak parçalar" aciklama="Her ekran bu parçalardan kurulur. Renk, yazı ve boşluk değerleri tek yerden gelir." />
      <div className="izgara izgara-2">
        <Kart baslik="Renkler" alt="Arayüz renkleri ve veri serileri">
          <Renkler adlar={RENKLER} />
          <div style={{height: 'var(--b4)'}} />
          <Renkler adlar={SERILER} />
        </Kart>
        <Kart baslik="Yazı" alt="Başlıklar serif, metin ve sayılar sans">
          <h1>Sayfa başlığı</h1>
          <h2 style={{marginTop: 'var(--b2)'}}>Bölüm başlığı</h2>
          <h3 style={{marginTop: 'var(--b2)'}}>Kart başlığı</h3>
          <p style={{marginTop: 'var(--b2)', color: 'var(--ink-2)'}}>
            Metin tam cümleyle yazılır ve en fazla bir satır açıklama taşır. <span className="num">1.234.567,89</span>
          </p>
        </Kart>
        <Kart baslik="Düğmeler" alt="Bir ekranda en fazla bir ana düğme">
          <div style={{display: 'flex', flexWrap: 'wrap', gap: 'var(--b2)'}}>
            <Dugme tur="ana">Kaydet</Dugme>
            <Dugme>İndir</Dugme>
            <Dugme tur="sade">Vazgeç</Dugme>
            <Dugme tur="tehlike">Sil</Dugme>
            <Dugme disabled>Devre dışı</Dugme>
            <Dugme boyut="kucuk">Küçük</Dugme>
          </div>
        </Kart>
        <Kart baslik="Durum rozetleri" ipucu="Renk tek başına anlam taşımaz; durum her zaman yazıyla da söylenir.">
          <div style={{display: 'flex', flexWrap: 'wrap', gap: 'var(--b2)'}}>
            <Rozet>Taslak</Rozet>
            <Rozet ton="vurgu">Yeni</Rozet>
            <Rozet ton="iyi">Tamamlandı</Rozet>
            <Rozet ton="uyari">İncelemede</Rozet>
            <Rozet ton="ciddi">Gecikti</Rozet>
            <Rozet ton="kritik">Reddedildi</Rozet>
          </div>
        </Kart>
        <Kart baslik="Yükleniyor">
          <Yukleniyor />
        </Kart>
        <Kart baslik="Boş ve hata durumları">
          <div className="izgara izgara-2">
            <BosDurum baslik="Kayıt bulunamadı" aciklama="Seçtiğiniz dönemde kayıt yok. Dönemi genişletmeyi deneyin." />
            <HataDurumu yenidenDene={() => undefined} />
          </div>
        </Kart>
        <Kart baslik="Uyarı şeritleri">
          <div className="izgara" style={{gap: 'var(--b2)'}}>
            <Uyari baslik="Veriler dün akşam güncellendi." />
            <Uyari ton="iyi" baslik="Değişiklikler kaydedildi." />
            <Uyari ton="uyari" baslik="Son üç günün verisi eksik.">
              Rakamlar bu günleri içermiyor.
            </Uyari>
            <Uyari ton="kritik" baslik="Dosya yüklenemedi.">
              Dosyayı kontrol edip yeniden yükleyin.
            </Uyari>
          </div>
        </Kart>
        <Kart
          baslik="Tema seçici"
          alt="Projeye yan tema eklenince kenar çubuğunun ve rapor başlığının altında kendiliğinden görünür."
        >
          {TEMALAR.length > 1 ? (
            <div className="kenar" style={{position: 'static', height: 'auto', borderRadius: 'var(--radius)'}}>
              <div className="kenar-alt" style={{marginTop: 0, borderTop: 0}}>
                <TemaSecici />
              </div>
            </div>
          ) : (
            <Uyari baslik="Bu projede tek tema var; seçici görünmez.">
              Yan tema eklemek için Claude'a "tema ekle" deyin (python vc.py tema).
            </Uyari>
          )}
        </Kart>
        <Kart baslik="İpucu">
          <p>
            Yoğun gün <Ipucu>Yılın en yoğun yirmi gününden biri. Hesap: günlük işlem sayısına göre sıralama.</Ipucu> sayısı
            geçen yıla göre arttı.
          </p>
        </Kart>
      </div>
    </main>
  );
}

const EKRANLAR: Record<Gorunum, ComponentType> = {parcalar: Parcalar, rapor: Rapor, pano: Pano, surec: Surec, operasyon: Operasyon};

export default function TasarimPage() {
  const [gorunum, setGorunum] = useState<Gorunum>('parcalar');
  const Ekran = EKRANLAR[gorunum];
  return (
    <>
      <Ekran />
      <div className="segment" role="group" aria-label="Örnek ekran" style={{position: 'fixed', right: 16, bottom: 16, zIndex: 30, boxShadow: 'var(--shadow-ust)'}}>
        {GORUNUMLER.map(([anahtar, ad]) => (
          <button key={anahtar} type="button" aria-pressed={gorunum === anahtar} onClick={() => setGorunum(anahtar)}>
            {ad}
          </button>
        ))}
      </div>
    </>
  );
}
