export interface CubukOgesi {
  ad: string;
  deger: number;
  /** Ekranda görünecek biçimlenmiş değer ("1,2 Mr TL"). */
  metin: string;
}

/** Sıralı karşılaştırma: ad, değer ve değerle orantılı çubuk. Az sayıda kalemi (en çok 8–10) kıyaslamak için. */
export function CubukListesi({ogeler, etiket}: {ogeler: CubukOgesi[]; etiket: string}) {
  const enBuyuk = Math.max(...ogeler.map((oge) => oge.deger), 0);
  return (
    <ol className="cubuk-listesi" aria-label={etiket}>
      {ogeler.map((oge) => (
        <li key={oge.ad}>
          <span>{oge.ad}</span>
          <span className="deger">{oge.metin}</span>
          <span className="iz" aria-hidden="true">
            <span className="dolgu" style={{width: enBuyuk > 0 ? `${(oge.deger / enBuyuk) * 100}%` : 0}} />
          </span>
        </li>
      ))}
    </ol>
  );
}
