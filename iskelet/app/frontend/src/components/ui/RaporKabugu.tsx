import type {ReactNode} from 'react';
import {useIntl} from '@/contexts/IntlContext';
import {config} from '@/lib/config';
import {TemaSecici} from './TemaSecici';

export interface RaporBasligi {
  id: string;
  baslik: string;
}

/** Rapor kabuğu: dar okuma sütunu, yanında içindekiler. Sunum ya da rapor gibi baştan sona okunan sayfalar için. */
export function RaporKabugu({
  baslik,
  ozet,
  kunye,
  bolumler,
  kurum,
  children,
}: {
  baslik: string;
  /** Raporun tek paragraflık sonucu: okur yalnız bunu okusa ana bulguyu öğrenmeli. */
  ozet?: ReactNode;
  /** Dönem, veri kaynağı, hazırlayan gibi künye satırı. */
  kunye?: ReactNode;
  bolumler: RaporBasligi[];
  kurum?: string;
  children: ReactNode;
}) {
  const {t} = useIntl();
  return (
    <>
      <div className="rapor-ust">
        <span className="marka-ad">{config.productName}</span>
        {kurum && <span className="marka-kurum">{kurum}</span>}
        <TemaSecici />
      </div>
      <div className="rapor">
        <nav className="rapor-icindekiler" aria-label={t('ui.report.contents')}>
          <h2>{t('ui.report.contents')}</h2>
          <ol>
            {bolumler.map((bolum) => (
              <li key={bolum.id}>
                <a href={`#${bolum.id}`}>{bolum.baslik}</a>
              </li>
            ))}
          </ol>
        </nav>
        <article className="rapor-govde">
          <header>
            <h1>{baslik}</h1>
            {ozet && <p className="ozet">{ozet}</p>}
            {kunye && <p className="kunye">{kunye}</p>}
          </header>
          {children}
        </article>
      </div>
    </>
  );
}

/** Raporun numaralı bir bölümü; `id` içindekiler listesindeki bağlantının hedefidir. */
export function RaporBolum({id, baslik, children}: {id: string; baslik: string; children: ReactNode}) {
  return (
    <section id={id} className="rapor-bolum">
      <h2>{baslik}</h2>
      {children}
    </section>
  );
}
