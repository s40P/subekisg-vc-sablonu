import type {ReactNode} from 'react';

/** Bir kaydın durumu. Renk tek başına anlam taşımaz; metin durumu her zaman söyler. */
export function Rozet({ton, children}: {ton?: 'iyi' | 'uyari' | 'ciddi' | 'kritik' | 'vurgu'; children: ReactNode}) {
  return (
    <span className="rozet" data-ton={ton}>
      {children}
    </span>
  );
}
