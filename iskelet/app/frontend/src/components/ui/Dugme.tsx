import type {ButtonHTMLAttributes} from 'react';

type Ozellik = ButtonHTMLAttributes<HTMLButtonElement> & {
  /** ana: ekrandaki tek asıl işlem. sade: metin düğmesi. tehlike: silme gibi geri alınamayan işlem. */
  tur?: 'ana' | 'ikincil' | 'sade' | 'tehlike';
  boyut?: 'kucuk';
};

/** Düğme. Bir ekranda en fazla bir "ana" düğme bulunur. */
export function Dugme({tur = 'ikincil', boyut, type = 'button', ...ozellik}: Ozellik) {
  return <button type={type} className="dugme" data-tur={tur} data-boyut={boyut} {...ozellik} />;
}
