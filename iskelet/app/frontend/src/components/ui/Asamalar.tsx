export interface Asama {
  ad: string;
  /** Aşamanın altındaki kısa bilgi: sorumlu ya da tarih. */
  aciklama?: string;
}

/** Adım adım ilerleyen bir işin aşamaları. `suanki` sıfırdan başlar; öncekiler tamamlanmış gösterilir. */
export function Asamalar({asamalar, suanki, etiket}: {asamalar: Asama[]; suanki: number; etiket: string}) {
  return (
    <ol className="asamalar" aria-label={etiket}>
      {asamalar.map((asama, sira) => (
        <li
          key={asama.ad}
          className="asama"
          data-durum={sira < suanki ? 'bitti' : sira === suanki ? 'suruyor' : 'bekliyor'}
          aria-current={sira === suanki ? 'step' : undefined}
        >
          <strong>{asama.ad}</strong>
          {asama.aciklama}
        </li>
      ))}
    </ol>
  );
}
