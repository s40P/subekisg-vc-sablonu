/**
 * Yerel geliştirme hesabı: `python vc.py ac` bu hesabı her açılışta kendiliğinden kurar (`vc.py` içindeki
 * YEREL_YONETICI ile aynı kalmalı). Gizli değildir; yalnız geliştirme sunucusunda (`import.meta.env.DEV`)
 * giriş ekranında gösterilir. Canlı ortamda bu hesap kurulmaz ve derlenen uygulamaya bu metin girmez.
 */
export const YEREL_HESAP = {kullanici: 'yonetici', parola: 'yerel-gelistirme-parolasi'} as const;
