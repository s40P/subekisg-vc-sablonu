// Bu dosyayı `python vc.py tema sec` yazar. İlk tema ana temadır; diğerleri ekrandaki tema
// seçiciyle açılan yan temalardır. Tek tema varsa seçici görünmez.
export interface TemaBilgisi {
  ad: string;
  baslik: string;
}

export const TEMALAR: TemaBilgisi[] = [{ad: 'orman', baslik: 'Orman'}];
