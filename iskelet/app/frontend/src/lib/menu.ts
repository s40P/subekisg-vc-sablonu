import type {MenuGrubu} from '@/components/ui';

/** Kenar çubuğundaki menü. Yeni sayfa eklendiğinde buraya ve App.tsx içindeki rotalara birlikte eklenir.
 *  Çok sayfalı projede öğeler başlıklı gruplara ayrılır: {baslik: 'İnceleme', ogeler: [...]} */
export const MENU: MenuGrubu[] = [{ogeler: [{yol: '/', ad: 'Genel bakış'}]}];
