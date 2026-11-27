import type {ReactNode} from 'react';

/** Sayfanın başlığı, en fazla bir kısa açıklama satırı ve sağda sayfa düzeyindeki işlemler. */
export function SayfaBasligi({baslik, aciklama, aksiyon}: {baslik: string; aciklama?: ReactNode; aksiyon?: ReactNode}) {
  return (
    <header className="sayfa-baslik">
      <div>
        <h1>{baslik}</h1>
        {aciklama && <p>{aciklama}</p>}
      </div>
      {aksiyon && <div className="aksiyon">{aksiyon}</div>}
    </header>
  );
}

/** Sayfa içi bölüm: başlık, en fazla bir kısa açıklama satırı ve içerik. */
export function Bolum({baslik, aciklama, children}: {baslik: string; aciklama?: ReactNode; children: ReactNode}) {
  return (
    <section className="bolum">
      <h2>{baslik}</h2>
      {aciklama && <p className="aciklama">{aciklama}</p>}
      {children}
    </section>
  );
}
