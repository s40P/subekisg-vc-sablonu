import {Outlet} from 'react-router';
import {Kabuk} from '@/components/ui';
import {useAuth} from '@/contexts/AuthContext';
import {useIntl} from '@/contexts/IntlContext';
import {MENU} from '@/lib/menu';

/** Giriş yapılmış sayfaların ortak yerleşimi: kenar çubuğu, içerik alanı ve altta oturum bilgisi. */
export function Yerlesim() {
  const {user, logout, hasPermission} = useAuth();
  const {t} = useIntl();
  return (
    <Kabuk
      menu={MENU}
      izinVar={hasPermission}
      alt={
        <>
          <div>
            <strong>{user?.username}</strong>
          </div>
          <button type="button" onClick={logout}>
            {t('auth.session.signOut')}
          </button>
        </>
      }
    >
      <Outlet />
    </Kabuk>
  );
}
