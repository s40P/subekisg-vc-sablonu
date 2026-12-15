import {Outlet} from 'react-router';
import {Kabuk} from '@/components/ui';
import {MENU} from '@/lib/menu';

/** Sayfaların ortak yerleşimi: kenar çubuğu ve içerik alanı. Bu projede giriş olmadığı için oturum bilgisi yoktur. */
export function Yerlesim() {
  return (
    <Kabuk menu={MENU}>
      <Outlet />
    </Kabuk>
  );
}
