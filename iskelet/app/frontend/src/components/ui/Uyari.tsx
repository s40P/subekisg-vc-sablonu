import type {ReactNode} from 'react';

/** Sayfa içi bilgi şeridi: işlemin sonucu ya da dikkat edilecek bir durum. */
export function Uyari({ton, baslik, children}: {ton?: 'iyi' | 'uyari' | 'kritik'; baslik: string; children?: ReactNode}) {
  return (
    <div className="uyari" data-ton={ton} role={ton === 'kritik' ? 'alert' : 'status'}>
      <div>
        <strong>{baslik}</strong>
        {children && <p>{children}</p>}
      </div>
    </div>
  );
}
