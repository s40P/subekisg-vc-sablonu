import type {ReactNode} from 'react';
import {useIntl} from '@/contexts/IntlContext';
import {Dugme} from './Dugme';

/** Veri gelene kadar içeriğin yerini tutar; boş alan ya da dönen simge yerine kullanılır. */
export function Yukleniyor({satir = 3}: {satir?: number}) {
  const {t} = useIntl();
  return (
    <div className="iskelet" role="status">
      <span className="gorsel-gizli">{t('ui.state.loading')}</span>
      {Array.from({length: satir}, (_, sira) => (
        <div key={sira} className="iskelet-satir" style={{width: `${92 - sira * 14}%`}} />
      ))}
    </div>
  );
}

/** Gösterilecek kayıt yokken: neden boş olduğunu ve varsa sıradaki adımı söyler. */
export function BosDurum({baslik, aciklama, aksiyon}: {baslik: string; aciklama?: ReactNode; aksiyon?: ReactNode}) {
  return (
    <div className="durum">
      <h3>{baslik}</h3>
      {aciklama && <p>{aciklama}</p>}
      {aksiyon}
    </div>
  );
}

/** Bölüm yüklenemediğinde: sade bir ileti ve yeniden deneme. Teknik hata metni kullanıcıya gösterilmez. */
export function HataDurumu({
  baslik,
  aciklama,
  yenidenDene,
}: {
  baslik?: string;
  aciklama?: ReactNode;
  yenidenDene?: () => void;
}) {
  const {t} = useIntl();
  return (
    <div className="durum" role="alert">
      <h3>{baslik ?? t('ui.state.errorTitle')}</h3>
      <p>{aciklama ?? t('ui.state.errorBody')}</p>
      {yenidenDene && <Dugme onClick={yenidenDene}>{t('ui.state.retry')}</Dugme>}
    </div>
  );
}
