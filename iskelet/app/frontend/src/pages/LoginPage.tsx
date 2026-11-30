import {useState, type FormEvent} from 'react';
import {Navigate, useNavigate} from 'react-router';
import {Alan, Dugme, Uyari} from '@/components/ui';
import {useAuth} from '@/contexts/AuthContext';
import {useIntl} from '@/contexts/IntlContext';
import {ApiError} from '@/lib/apiClient';
import {config} from '@/lib/config';
import {YEREL_HESAP} from '@/lib/yerelHesap';

/** Stable catalog key for each login failure the backend distinguishes. */
function loginErrorKey(error: unknown): string {
  if (error instanceof ApiError && error.status === 401) return 'auth.login.invalidCredentials';
  if (error instanceof ApiError && error.status === 429) return 'auth.login.tooManyAttempts';
  return 'auth.login.unavailable';
}

function languageName(locale: string): string {
  try {
    return new Intl.DisplayNames([locale], {type: 'language'}).of(locale) ?? locale;
  } catch {
    return locale;
  }
}

export default function LoginPage() {
  const {user, login} = useAuth();
  const {locale, locales, setLocale, t} = useIntl();
  const navigate = useNavigate();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [errorKey, setErrorKey] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  if (user) return <Navigate to="/" replace />;

  async function submit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setErrorKey(null);
    try {
      await login(username, password);
      navigate('/', {replace: true});
    } catch (error) {
      setErrorKey(loginErrorKey(error));
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="giris">
      <section className="giris-kimlik">
        <div>
          <h1>{config.productName}</h1>
          <p>{config.projectIntent}</p>
        </div>
      </section>
      <section className="giris-form">
        <div>
          <h2>{t('auth.login.title')}</h2>
          <p className="alt">{t('auth.login.subtitle')}</p>
          <form className="form" onSubmit={submit}>
            <Alan etiket={t('auth.login.username')}>
              {(ozellik) => (
                <input {...ozellik} autoComplete="username" value={username} onChange={(e) => setUsername(e.target.value)} />
              )}
            </Alan>
            <Alan etiket={t('auth.login.password')}>
              {(ozellik) => (
                <input
                  {...ozellik}
                  type="password"
                  autoComplete="current-password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                />
              )}
            </Alan>
            {errorKey && <div role="alert">{t(errorKey)}</div>}
            <Dugme tur="ana" type="submit" disabled={busy}>
              {busy ? t('auth.login.busy') : t('auth.login.submit')}
            </Dugme>
          </form>
          {import.meta.env.DEV && (
            <div style={{marginTop: 'var(--b5)'}}>
              <Uyari baslik={t('auth.login.localAccount.title')}>
                {t('auth.login.localAccount.body', YEREL_HESAP)}
              </Uyari>
              <Dugme
                tur="sade"
                style={{marginTop: 'var(--b3)'}}
                onClick={() => {
                  setUsername(YEREL_HESAP.kullanici);
                  setPassword(YEREL_HESAP.parola);
                }}
              >
                {t('auth.login.localAccount.fill')}
              </Dugme>
            </div>
          )}
          {locales.length > 1 && (
            <div className="alan" style={{marginTop: 'var(--b5)'}}>
              <label htmlFor="language">{t('common.language.label')}</label>
              <select id="language" value={locale} onChange={(e) => setLocale(e.target.value)}>
                {locales.map((option) => (
                  <option key={option} value={option} lang={option}>
                    {languageName(option)}
                  </option>
                ))}
              </select>
            </div>
          )}
        </div>
      </section>
    </main>
  );
}
