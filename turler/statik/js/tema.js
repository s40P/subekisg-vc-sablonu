// Tema: ana tema css/renk.css içindeki :root bloğudur; yan temalar [data-tema="<ad>"] bloklarıdır.
// Projede yan tema varsa data-tema-secici işaretli yere tema seçici konur; yoksa hiçbir şey görünmez.
// Seçim tarayıcıda proje başına saklanır. Temaları `python vc.py tema` değiştirir; bu dosya elle değişmez.
(function () {
  var temalar = window.VC_TEMALAR || [];
  var anahtar = 'vc-tema:' + location.pathname.split('/').slice(0, -1).join('/');
  function uygula(ad) {
    if (!temalar.length || ad === temalar[0].ad) {
      delete document.documentElement.dataset.tema;
      localStorage.removeItem(anahtar);
    } else {
      document.documentElement.dataset.tema = ad;
      localStorage.setItem(anahtar, ad);
    }
  }
  var kayitli = localStorage.getItem(anahtar);
  var secili = temalar.some(function (t) { return t.ad === kayitli; }) ? kayitli : temalar.length ? temalar[0].ad : '';
  uygula(secili);
  if (temalar.length < 2) return;
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('[data-tema-secici]').forEach(function (yer) {
      var etiket = document.createElement('label');
      etiket.className = 'tema-secici';
      etiket.innerHTML = '<span>Tema</span>';
      var secim = document.createElement('select');
      temalar.forEach(function (t) {
        var secenek = document.createElement('option');
        secenek.value = t.ad;
        secenek.textContent = t.baslik;
        secim.appendChild(secenek);
      });
      secim.value = secili;
      secim.addEventListener('change', function () { uygula(secim.value); });
      etiket.appendChild(secim);
      yer.prepend(etiket);
    });
  });
})();
