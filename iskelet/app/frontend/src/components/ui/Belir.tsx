import {useLayoutEffect, useRef, type ReactNode} from 'react';
import {classes} from '@/lib/utils';

/** İçeriği ekrana girdiğinde yumuşakça gösterir. İlk ekranda görünen içerik bekletilmez; tarayıcı desteklemiyorsa
 *  ya da kullanıcı hareketi azaltmayı seçtiyse içerik baştan görünür durur. İçerik hiçbir koşulda gizli kalmaz. */
export function Belir({children, gecikme = 0, className}: {children: ReactNode; gecikme?: number; className?: string}) {
  const kutu = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => {
    const oge = kutu.current;
    if (!oge || typeof IntersectionObserver === 'undefined') return;
    if (oge.getBoundingClientRect().top < window.innerHeight) return;
    oge.dataset.gorundu = 'false';
    const gozcu = new IntersectionObserver(
      ([giris]) => {
        if (!giris.isIntersecting) return;
        oge.dataset.gorundu = 'true';
        gozcu.disconnect();
      },
      {rootMargin: '0px 0px -6% 0px'},
    );
    gozcu.observe(oge);
    return () => {
      gozcu.disconnect();
      oge.dataset.gorundu = 'true';
    };
  }, []);
  return (
    <div ref={kutu} className={classes('belir', className)} style={gecikme ? {transitionDelay: `${gecikme}ms`} : undefined}>
      {children}
    </div>
  );
}
