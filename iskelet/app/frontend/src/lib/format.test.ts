import {describe, expect, it} from 'vitest';
import {ayAd, katYaDaDegisim, kisa, oranDegisim, para, sayi, tarih, tarihSaat, yuzde} from './format';

describe('sayı biçimleri', () => {
  it('binlik ayırıcı nokta, ondalık virgül', () => {
    expect(sayi(1234567.8)).toBe('1.234.568');
    expect(sayi(12.345, 2)).toBe('12,35');
  });
  it('büyük sayıyı kısaltır', () => {
    expect(kisa(1_234_567_890)).toBe('1,23 Mr');
    expect(kisa(45_600_000, 1)).toBe('45,6 Mn');
    expect(kisa(12_300)).toBe('12 bin');
    expect(para(2_500_000_000, 'TL', 1)).toBe('2,5 Mr TL');
  });
  it('eksik değeri çizgiyle gösterir', () => {
    for (const bos of [null, undefined, Number.NaN]) expect(sayi(bos)).toBe('–');
    expect(tarih(null)).toBe('–');
  });
});

describe('yüzde ve değişim', () => {
  it('yüzde işareti başta, eksi gerçek eksi karakteri', () => {
    expect(yuzde(12.4)).toBe('%12,4');
    expect(yuzde(-3.26, 1, true)).toBe('−%3,3');
    expect(yuzde(5, 0, true)).toBe('+%5');
  });
  it('çarpan yerine yüzde değişim, büyük katlar "kat"', () => {
    expect(oranDegisim(1.36)).toBe('+%36');
    expect(oranDegisim(0.8)).toBe('−%20');
    expect(katYaDaDegisim(3.2)).toBe('3,2 kat');
    expect(katYaDaDegisim(1.36)).toBe('+%36');
  });
});

describe('tarih biçimleri', () => {
  it('gün.ay.yıl; saat varsa eklenir, yoksa boş saat yazılmaz', () => {
    expect(tarih('2026-08-31')).toBe('31.08.2026');
    expect(tarihSaat('2026-01-15T10:42:00')).toBe('15.01.2026 10:42');
    expect(tarihSaat('2026-01-15')).toBe('15.01.2026');
  });
  it('ay adı', () => {
    expect(ayAd('2026-08-01')).toBe('Ağu 2026');
  });
});
