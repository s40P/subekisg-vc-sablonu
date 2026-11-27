import {useId, type ReactNode} from 'react';

export interface GirdiOzelligi {
  id: string;
  'aria-describedby'?: string;
  'aria-invalid'?: boolean;
}

/** Form alanı: etiket, girdi, yardım satırı ve hata iletisi. Girdi, verilen özellikleri alarak çizilir:
 *  <Alan etiket="Tutar" hata={hata}>{(o) => <input {...o} inputMode="decimal" />}</Alan> */
export function Alan({
  etiket,
  yardim,
  hata,
  children,
}: {
  etiket: string;
  yardim?: string;
  /** Doluysa alan hatalı gösterilir ve ileti ekran okuyucuya duyurulur. */
  hata?: string | null;
  children: (ozellik: GirdiOzelligi) => ReactNode;
}) {
  const id = useId();
  const aciklama = hata ? `${id}-hata` : yardim ? `${id}-yardim` : undefined;
  return (
    <div className="alan" data-hata={Boolean(hata)}>
      <label htmlFor={id}>{etiket}</label>
      {children({id, 'aria-describedby': aciklama, 'aria-invalid': hata ? true : undefined})}
      {hata ? (
        <div id={`${id}-hata`} className="alan-hata" role="alert">
          {hata}
        </div>
      ) : (
        yardim && (
          <div id={`${id}-yardim`} className="alan-yardim">
            {yardim}
          </div>
        )
      )}
    </div>
  );
}
