import type {ReactNode} from 'react';

/** Paragraftan çıkarılan rakamların taşındığı kısa cümleler. Her çip kendi başına okunur:
 *  "443 şube işlem yaptı" doğru, "443 · şube" (yarım ifade) yanlış. Vurgulanacak sayı <strong> içine alınır. */
export function BilgiCipleri({cipler}: {cipler: ReactNode[]}) {
  return (
    <div className="cipler">
      {cipler.map((cip, sira) => (
        <span key={sira} className="cip">
          {cip}
        </span>
      ))}
    </div>
  );
}
