export interface Olay {
  /** Ekranda görünecek biçimde zaman ("12.03.2026 14:20"). */
  zaman: string;
  baslik: string;
  aciklama?: string;
}

/** Bir kaydın geçmişi: en yeni olay üstte. */
export function ZamanCizgisi({olaylar}: {olaylar: Olay[]}) {
  return (
    <ol className="zaman-cizgisi">
      {olaylar.map((olay, sira) => (
        <li key={sira}>
          <time>{olay.zaman}</time>
          <strong>{olay.baslik}</strong>
          {olay.aciklama && <p>{olay.aciklama}</p>}
        </li>
      ))}
    </ol>
  );
}
