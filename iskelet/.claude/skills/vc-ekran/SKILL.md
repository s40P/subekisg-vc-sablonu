---
name: vc-ekran
description: Yeni bir ekranı ya da bir ekranın yeni bölümünü kategorinin yerleşimine ve ortak parçalara göre kurar; örnek olarak /tasarim sayfasının yalnız ilgili bölümünü okur. Sayfa, form, kayıt görünümü, rapor ya da pano bölümü yazılacağında kullan.
---

# Ekran kurma

Ekranı sıfırdan tasarlama; işine en yakın örnek ekranı kalıp al. Örneklerin hepsi
`app/frontend/src/pages/TasarimPage.tsx` dosyasındadır; dosyanın tamamını okuma, yalnız gereken bölümü oku.
Hiçbir örnek uymuyorsa ekranı ortak parçalarla kur; örneğe uydurmak için istenen içeriği kısma.

## 1. Kalıbı seç

| Kurulacak ekran | Kalıp |
|---|---|
| Yeni kayıt türünün liste sayfası | `python vc.py yeni sayfa …` (üretici; `/vc-ozellik` adım 3) |
| Rapor sayfası (okuma sütunu, bulgu, öneri) | `TasarimPage.tsx` içinde `function Rapor()` |
| Pano sayfası (göstergeler, grafik ve tablo kartları) | `function Pano()` |
| Kayıt görünümü (aşamalar, geçmiş, işlemler) | `function Surec()` |
| Form (alanlar, doğrulama, kaydet ve vazgeç) | `function Operasyon()` |
| Tek bir ortak parçanın kullanımı | `function Parcalar()` içinde parçanın adı |

Bölümü bulmak için `Grep` ile `^function <Ad>` satırını ara ve bir sonraki `^function` satırına kadar oku.
Parçaların aldığı değerler için `src/components/ui/<Parça>.tsx` dosyasının yalnız imza kısmına bak.

## 2. Yerleşimi uydur

- `docs/kilavuz/kategori.md` dosyasını oku: ekranın yararlandığı kılavuz ve "Bu projeye özgü yerleşim" notu
  oradadır. Adı geçen kılavuzun yalnız "Yerleşim" ve "Zorunlu parçalar" bölümlerini oku. Kılavuzda karşılığı
  olmayan ekranın yerleşim kararını kullanıcıyla verip aynı nota ekle.
- Giriş yapılmış sayfalar `Yerlesim` içinde açılır; kenar çubuğu (`Kabuk`) orada hazırdır, sayfa yalnız
  içeriği döndürür. Rapor sayfası istisnadır: `RaporKabugu` ile, `Yerlesim` dışında kurulur.
- Rota `src/generated/routes.tsx` (üretici kullanıldıysa) ya da `src/App.tsx` içine, menü öğesi
  `src/lib/menu.ts` içine birlikte eklenir.

## 3. Kur

- Yalnız `src/components/ui/` parçalarını ve `src/tasarim/` belirteçlerini kullan. Gereken parça yoksa yeni bir
  sayfaya özgü parça yazmadan önce kullanıcıya sor; ortak sete eklenen parçanın örneği `/tasarim` sayfasına da
  konur.
- Her veri bölümünde `Yukleniyor`, `BosDurum` ve `HataDurumu` bulunur.
- Sayı ve tarih `src/lib/format.ts` ile yazılır; ekran metni `docs/standart/05-metin-ve-dil.md` kurallarıyla.
- Bir ekranda en fazla bir ana düğme olur.

## 4. Bitir

`python vc.py denetle`, sonra `/vc-gorsel-denetim`.
