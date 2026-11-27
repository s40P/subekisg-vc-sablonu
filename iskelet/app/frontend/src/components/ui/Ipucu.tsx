import {useId, type ReactNode} from 'react';
import {useIntl} from '@/contexts/IntlContext';

/** Küçük "?" işareti: üzerine gelince ya da klavyeyle odaklanınca açıklama görünür.
 *  Ekrandaki metin sade kalır; hesap yöntemi ve terim açıklaması burada durur. */
export function Ipucu({children}: {children: ReactNode}) {
  const id = useId();
  const {t} = useIntl();
  return (
    <span className="ipucu">
      <button type="button" aria-label={t('ui.hint.label')} aria-describedby={id}>
        ?
      </button>
      <span id={id} role="tooltip" className="ipucu-kutu">
        {children}
      </span>
    </span>
  );
}
