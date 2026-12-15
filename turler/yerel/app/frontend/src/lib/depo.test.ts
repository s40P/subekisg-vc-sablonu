import {beforeEach, describe, expect, it} from 'vitest';
import {kaydet, oku, sil} from './depo';

describe('tarayıcı deposu', () => {
  beforeEach(() => window.localStorage.clear());

  it('kaydedilen değeri geri okur', () => {
    kaydet('liste', [1, 2]);
    expect(oku('liste', [])).toEqual([1, 2]);
  });

  it('kayıt yoksa ya da bozuksa varsayılanı verir', () => {
    expect(oku('yok', 'varsayilan')).toBe('varsayilan');
    window.localStorage.setItem('vc:ornek-alan:bozuk', '{');
    expect(oku('bozuk', 0)).toBe(0);
  });

  it('silinen kayıt varsayılana döner', () => {
    kaydet('sayi', 3);
    sil('sayi');
    expect(oku('sayi', 0)).toBe(0);
  });
});
