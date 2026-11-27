// Türkçe sayı ve tarih biçimleri. Ekrana yazılan her sayı ve tarih buradan geçer; sayfalarda elle biçimleme yapılmaz.
// Kısaltmalar: bin, Mn (milyon), Mr (milyar), Tn (trilyon). Eksik değer her yerde "–" olarak görünür.

const nf = (min: number, max: number) =>
  new Intl.NumberFormat('tr-TR', {minimumFractionDigits: min, maximumFractionDigits: max});

export const AY_KISA = ['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'];
export const AY_UZUN = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];
export const GUN_KISA = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt', 'Paz'];

type Sayi = number | null | undefined;
const yok = (v: Sayi): v is null | undefined => v === null || v === undefined || Number.isNaN(v);

/** 1234567.8 → "1.234.568" */
export function sayi(v: Sayi, ondalik = 0): string {
  return yok(v) ? '–' : nf(ondalik, ondalik).format(v);
}

/** 1.234.567.890 → "1,23 Mr" */
export function kisa(v: Sayi, ondalik = 2): string {
  if (yok(v)) return '–';
  const a = Math.abs(v);
  const f = nf(ondalik, ondalik);
  if (a >= 1e12) return `${f.format(v / 1e12)} Tn`;
  if (a >= 1e9) return `${f.format(v / 1e9)} Mr`;
  if (a >= 1e6) return `${f.format(v / 1e6)} Mn`;
  if (a >= 1e4) return `${nf(0, 0).format(v / 1e3)} bin`;
  return nf(0, 0).format(v);
}

/** Tutar: "1,23 Mr TL" */
export function para(v: Sayi, birim = 'TL', ondalik = 2): string {
  return yok(v) ? '–' : `${kisa(v, ondalik)} ${birim}`;
}

/** 12.4 → "%12,4"; isaret verilirse artış "+" ile yazılır. Eksi işareti tire değil gerçek eksi (−) karakteridir. */
export function yuzde(v: Sayi, ondalik = 1, isaret = false): string {
  if (yok(v)) return '–';
  const on = v < 0 ? '−' : isaret && v > 0 ? '+' : '';
  return `${on}%${sayi(Math.abs(v), ondalik)}`;
}

/** Bir düzeye oranı değişim olarak yazar: 1,36 → "+%36", 0,8 → "−%20". Çarpan (×1,36) ekranda kullanılmaz. */
export function oranDegisim(v: Sayi, ondalik = 0): string {
  return yok(v) ? '–' : yuzde((v - 1) * 100, ondalik, true);
}

/** Büyük katlar "3,2 kat", 2'nin altı yüzde değişim ("+%36"). */
export function katYaDaDegisim(v: Sayi, ondalik = 1): string {
  if (yok(v)) return '–';
  return v >= 2 ? `${sayi(v, ondalik)} kat` : oranDegisim(v);
}

/** "2026-08-31" ya da "2026-08-31T10:42:00" → "31.08.2026" */
export function tarih(s: string | null | undefined): string {
  if (!s) return '–';
  const [y, m, d] = s.slice(0, 10).split('-');
  return `${d}.${m}.${y}`;
}

/** "2026-01-15T10:42:00" → "15.01.2026 10:42"; metin saat taşımıyorsa yalnız gün yazılır (boş saat gösterilmez). */
export function tarihSaat(s: string | null | undefined): string {
  if (!s) return '–';
  const saat = /^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}/.test(s) ? s.slice(11, 16) : '';
  return saat ? `${tarih(s)} ${saat}` : tarih(s);
}

/** "2026-08" ya da "2026-08-01" → "Ağu 2026" */
export function ayAd(s: string): string {
  const [y, m] = s.split('-');
  return `${AY_KISA[Number(m) - 1]} ${y}`;
}
