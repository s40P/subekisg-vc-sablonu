import type {ReactNode} from 'react';
import {yuzde} from '@/lib/format';
import {Ipucu} from './Ipucu';

/** Tek bir gösterge: etiket, değer ve isteğe bağlı değişim. Karar verdirmeyen sayım rakamı gösterge yapılmaz. */
export function Kpi({
  etiket,
  deger,
  degisimYuzde,
  iyiYon = 'yukari',
  alt,
  ipucu,
}: {
  etiket: string;
  deger: ReactNode;
  /** Önceki döneme göre değişim, yüzde olarak (12,4 → "+%12,4"). */
  degisimYuzde?: number | null;
  /** Değerin artması mı azalması mı iyidir: rengi belirler. */
  iyiYon?: 'yukari' | 'asagi';
  alt?: ReactNode;
  ipucu?: ReactNode;
}) {
  const degisim = degisimYuzde === undefined || degisimYuzde === null || Number.isNaN(degisimYuzde) ? null : degisimYuzde;
  const olumlu = degisim !== null && degisim !== 0 && degisim > 0 === (iyiYon === 'yukari');
  const yon = degisim === null || degisim === 0 ? undefined : olumlu ? 'arti' : 'eksi';
  return (
    <div className="kpi">
      <div className="kpi-etiket">
        {etiket}
        {ipucu && <Ipucu>{ipucu}</Ipucu>}
      </div>
      <div className="kpi-deger">{deger}</div>
      {(degisim !== null || alt) && (
        <div className="kpi-alt">
          {degisim !== null && (
            <span className="degisim" data-yon={yon}>
              {yuzde(degisim, 1, true)}
            </span>
          )}
          {degisim !== null && alt && ' '}
          {alt}
        </div>
      )}
    </div>
  );
}
