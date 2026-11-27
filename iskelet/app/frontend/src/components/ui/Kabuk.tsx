import {useState, type ReactNode} from 'react';
import {NavLink} from 'react-router';
import {useAuth} from '@/contexts/AuthContext';
import {useIntl} from '@/contexts/IntlContext';
import {config} from '@/lib/config';

export interface MenuOgesi {
  yol: string;
  ad: string;
  /** Verilirse öğe yalnız bu izne sahip kullanıcıya görünür (yetkiyi yine arka uç denetler). */
  izin?: string;
}
export interface MenuGrubu {
  baslik?: string;
  ogeler: MenuOgesi[];
}

/** Uygulama kabuğu: solda kenar çubuğu (kimlik, menü, oturum), sağda sayfa içeriği. */
export function Kabuk({menu, kurum, children}: {menu: MenuGrubu[]; kurum?: string; children: ReactNode}) {
  const {user, logout, hasPermission} = useAuth();
  const {t} = useIntl();
  const [acik, setAcik] = useState(false);
  // Altında başka menü öğesi bulunan yol (ör. "/" ya da "/kayitlar") yalnız tam eşleşmede seçili görünür
  const yollar = menu.flatMap((grup) => grup.ogeler.map((oge) => oge.yol));
  const tamEslesme = (yol: string) => yollar.some((diger) => diger !== yol && diger.startsWith(yol === '/' ? '/' : `${yol}/`));
  return (
    <div className="uygulama">
      <aside className="kenar" data-acik={acik}>
        <div className="marka">
          <div>
            {kurum && <div className="marka-kurum">{kurum}</div>}
            <div className="marka-ad">{config.productName}</div>
          </div>
          <button type="button" className="kenar-menu-dugme" aria-expanded={acik} onClick={() => setAcik(!acik)}>
            {t('ui.shell.menu')}
          </button>
        </div>
        <nav className="menu" aria-label={t('ui.shell.navigation')}>
          {menu.map((grup, sira) => {
            const ogeler = grup.ogeler.filter((oge) => !oge.izin || hasPermission(oge.izin));
            if (ogeler.length === 0) return null;
            return (
              <div key={grup.baslik ?? sira} className="menu">
                {grup.baslik && <div className="menu-baslik">{grup.baslik}</div>}
                {ogeler.map((oge) => (
                  <NavLink key={oge.yol} to={oge.yol} end={tamEslesme(oge.yol)} onClick={() => setAcik(false)}>
                    {oge.ad}
                  </NavLink>
                ))}
              </div>
            );
          })}
        </nav>
        <div className="kenar-alt">
          <div>
            <strong>{user?.username}</strong>
          </div>
          <button type="button" onClick={logout}>
            {t('auth.session.signOut')}
          </button>
        </div>
      </aside>
      <main className="icerik">{children}</main>
    </div>
  );
}
