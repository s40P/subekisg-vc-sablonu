import type {ReactNode} from 'react';
import {useIntl} from '@/contexts/IntlContext';

/** Raporun bir bulgusu. Başlık bulgunun kendisidir (tam cümle); altındaki metin kanıtı verir. */
export function Bulgu({baslik, children}: {baslik: string; children?: ReactNode}) {
  return (
    <div className="bulgu">
      <h3>{baslik}</h3>
      {children && <p>{children}</p>}
    </div>
  );
}

/** Bulgudan çıkan aksiyon önerisi: ne yapılmalı, kim yapmalı, ne kazandırır. */
export function Oneri({
  baslik,
  sorumlu,
  etki,
  children,
}: {
  baslik: string;
  sorumlu?: string;
  etki?: string;
  children?: ReactNode;
}) {
  const {t} = useIntl();
  return (
    <div className="oneri">
      <div className="oneri-etiket">{t('ui.recommendation.label')}</div>
      <h3>{baslik}</h3>
      {children && <p>{children}</p>}
      {(sorumlu || etki) && (
        <dl>
          {sorumlu && (
            <div>
              <dt>{t('ui.recommendation.owner')}</dt>
              <dd>{sorumlu}</dd>
            </div>
          )}
          {etki && (
            <div>
              <dt>{t('ui.recommendation.impact')}</dt>
              <dd>{etki}</dd>
            </div>
          )}
        </dl>
      )}
    </div>
  );
}
