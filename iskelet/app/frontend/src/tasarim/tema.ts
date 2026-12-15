import {config} from '@/lib/config';
import {TEMALAR} from './temalar';

// Seçilen yan tema tarayıcıda proje başına saklanır; ana tema seçiliyse kayıt silinir.
const ANAHTAR = `vc-tema:${config.primaryDomain}`;

/** Kullanıcının son seçtiği tema; kayıt yoksa ya da tema projeden çıkarıldıysa ana tema. */
export function kayitliTema(): string {
  const kayitli = window.localStorage.getItem(ANAHTAR);
  return TEMALAR.some((tema) => tema.ad === kayitli) ? (kayitli as string) : TEMALAR[0].ad;
}

/** Temayı sayfaya uygular: ana tema renk.css içindeki :root, yan tema [data-tema="<ad>"] bloğudur. */
export function temaUygula(ad: string): void {
  const kok = document.documentElement;
  if (ad === TEMALAR[0].ad) {
    delete kok.dataset.tema;
    window.localStorage.removeItem(ANAHTAR);
  } else {
    kok.dataset.tema = ad;
    window.localStorage.setItem(ANAHTAR, ad);
  }
}
