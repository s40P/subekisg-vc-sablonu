import {BosDurum, SayfaBasligi} from '@/components/ui';
import {useIntl} from '@/contexts/IntlContext';
import {config} from '@/lib/config';

export default function HomePage() {
  const {t} = useIntl();
  return (
    <>
      <SayfaBasligi baslik={config.productName} aciklama={config.projectIntent} />
      <div className="kart">
        <BosDurum baslik={t('home.empty.title')} aciklama={t('home.empty.body')} />
      </div>
    </>
  );
}
