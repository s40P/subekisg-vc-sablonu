import {config} from '@/lib/config';

// Bu projede sunucu ve veritabanı yoktur. Kullanıcının girdiği bilgi tarayıcının belleğinde (localStorage)
// proje başına saklanır; tarayıcı verisi silinirse kaybolur. Kalıcı olması gereken bilgi için dışarı alma
// (JSON ya da Excel) ve geri yükleme sunulur. Hazır veri public/veri/ altındaki JSON dosyalarından okunur.
const onEk = `vc:${config.primaryDomain}:`;

/** Kayıtlı değeri okur; yoksa ya da bozuksa varsayılanı döndürür. */
export function oku<T>(anahtar: string, varsayilan: T): T {
  const ham = window.localStorage.getItem(onEk + anahtar);
  if (ham === null) return varsayilan;
  try {
    return JSON.parse(ham) as T;
  } catch {
    return varsayilan;
  }
}

/** Değeri kaydeder. */
export function kaydet<T>(anahtar: string, deger: T): void {
  window.localStorage.setItem(onEk + anahtar, JSON.stringify(deger));
}

/** Kaydı siler. */
export function sil(anahtar: string): void {
  window.localStorage.removeItem(onEk + anahtar);
}

/** public/veri/ altındaki hazır veri dosyasını okur (ör. hazirVeri<Sube[]>('subeler.json')). */
export async function hazirVeri<T>(dosya: string): Promise<T> {
  const yanit = await window.fetch(`/veri/${dosya}`);
  if (!yanit.ok) throw new Error(`${dosya} okunamadı (${yanit.status})`);
  return (await yanit.json()) as T;
}
