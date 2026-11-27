import type {ReactNode} from 'react';
import {classes} from '@/lib/utils';
import {Ipucu} from './Ipucu';

/** İçerik kartı: başlık, isteğe bağlı tek satır açıklama, sağ üstte işlemler, altta not. */
export function Kart({
  baslik,
  alt,
  ipucu,
  aksiyon,
  not,
  className,
  children,
}: {
  baslik: string;
  alt?: ReactNode;
  /** Başlığın yanındaki "?" işaretinde görünen açıklama (ör. hesabın nasıl yapıldığı). */
  ipucu?: ReactNode;
  aksiyon?: ReactNode;
  not?: ReactNode;
  className?: string;
  children: ReactNode;
}) {
  return (
    <section className={classes('kart', className)}>
      <div className="kart-ust">
        <div>
          <h3>
            {baslik}
            {ipucu && <Ipucu>{ipucu}</Ipucu>}
          </h3>
          {alt && <div className="alt">{alt}</div>}
        </div>
        {aksiyon && <div className="kart-aksiyon">{aksiyon}</div>}
      </div>
      {children}
      {not && <div className="kart-not">{not}</div>}
    </section>
  );
}
