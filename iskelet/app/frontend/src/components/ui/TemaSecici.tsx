import {useState} from 'react';
import {useIntl} from '@/contexts/IntlContext';
import {kayitliTema, temaUygula} from '@/tasarim/tema';
import {TEMALAR, type TemaBilgisi} from '@/tasarim/temalar';

/** Ana tema ile yan temalar arasında geçiş. Projede yan tema yoksa hiç görünmez (`python vc.py tema`). */
export function TemaSecici({temalar = TEMALAR}: {temalar?: TemaBilgisi[]}) {
  const {t} = useIntl();
  const [secili, setSecili] = useState(kayitliTema);
  if (temalar.length < 2) return null;
  return (
    <label className="tema-secici">
      <span>{t('ui.theme.label')}</span>
      <select
        value={secili}
        onChange={(olay) => {
          temaUygula(olay.target.value);
          setSecili(olay.target.value);
        }}
      >
        {temalar.map((tema) => (
          <option key={tema.ad} value={tema.ad}>
            {tema.baslik}
          </option>
        ))}
      </select>
    </label>
  );
}
