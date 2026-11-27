import {useMemo, useState, type KeyboardEvent, type ReactNode} from 'react';
import {useIntl} from '@/contexts/IntlContext';
import {Dugme} from './Dugme';

export interface Sutun<T> {
  anahtar: string;
  baslik: string;
  hucre: (satir: T) => ReactNode;
  /** Sayı sütunu sağa hizalanır ve rakamlar alt alta gelir. */
  sayi?: boolean;
  /** Verilirse sütun başlığına tıklanarak sıralanır. */
  sirala?: (satir: T) => number | string;
}

interface Siralama {
  anahtar: string;
  yon: 'ascending' | 'descending';
}

function sirali<T>(satirlar: T[], sutun: Sutun<T> | undefined, yon: Siralama['yon']): T[] {
  const deger = sutun?.sirala;
  if (!deger) return satirlar;
  const carpan = yon === 'ascending' ? 1 : -1;
  return [...satirlar].sort((a, b) => {
    const x = deger(a);
    const y = deger(b);
    return carpan * (typeof x === 'number' && typeof y === 'number' ? x - y : String(x).localeCompare(String(y), 'tr'));
  });
}

/** Tablo. Uzun listede ilk `ilk` satır görünür, kalanı "Tümünü göster" ile açılır; indirme her zaman tam listeyi verir. */
export function Tablo<T>({
  etiket,
  sutunlar,
  satirlar,
  satirAnahtari,
  ilk = 10,
  satirTikla,
}: {
  /** Tablonun ne gösterdiği; ekran okuyucu için. */
  etiket: string;
  sutunlar: Sutun<T>[];
  satirlar: T[];
  satirAnahtari: (satir: T) => string | number;
  ilk?: number;
  satirTikla?: (satir: T) => void;
}) {
  const {t} = useIntl();
  const [siralama, setSiralama] = useState<Siralama | null>(null);
  const [tumu, setTumu] = useState(false);
  const duzenli = useMemo(
    () => (siralama ? sirali(satirlar, sutunlar.find((s) => s.anahtar === siralama.anahtar), siralama.yon) : satirlar),
    [satirlar, sutunlar, siralama],
  );
  const gorunen = tumu ? duzenli : duzenli.slice(0, ilk);

  function sirala(anahtar: string) {
    setSiralama((onceki) =>
      onceki?.anahtar === anahtar && onceki.yon === 'descending' ? {anahtar, yon: 'ascending'} : {anahtar, yon: 'descending'},
    );
  }
  function tus(olay: KeyboardEvent, satir: T) {
    if (olay.key !== 'Enter' && olay.key !== ' ') return;
    olay.preventDefault();
    satirTikla?.(satir);
  }

  return (
    <>
      <div className="tablo-kap">
        <table className="tablo" aria-label={etiket}>
          <thead>
            <tr>
              {sutunlar.map((sutun) => (
                <th
                  key={sutun.anahtar}
                  scope="col"
                  className={sutun.sayi ? 'sayi' : undefined}
                  aria-sort={sutun.sirala ? (siralama?.anahtar === sutun.anahtar ? siralama.yon : 'none') : undefined}
                >
                  {sutun.sirala ? (
                    <button type="button" onClick={() => sirala(sutun.anahtar)}>
                      {sutun.baslik}
                    </button>
                  ) : (
                    sutun.baslik
                  )}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {gorunen.map((satir) => (
              <tr
                key={satirAnahtari(satir)}
                data-tiklanir={satirTikla ? '' : undefined}
                tabIndex={satirTikla ? 0 : undefined}
                onClick={satirTikla ? () => satirTikla(satir) : undefined}
                onKeyDown={satirTikla ? (olay) => tus(olay, satir) : undefined}
              >
                {sutunlar.map((sutun) => (
                  <td key={sutun.anahtar} className={sutun.sayi ? 'sayi' : undefined}>
                    {sutun.hucre(satir)}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {satirlar.length > ilk && (
        <div className="tablo-alt">
          <span className="num">{t('ui.table.rows', {shown: gorunen.length, total: satirlar.length})}</span>
          <Dugme tur="sade" boyut="kucuk" onClick={() => setTumu(!tumu)}>
            {tumu ? t('ui.table.showFirst', {count: ilk}) : t('ui.table.showAll')}
          </Dugme>
        </div>
      )}
    </>
  );
}
