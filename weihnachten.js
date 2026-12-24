// Weihnachtsaktion XMAS24 (24 % auf Abitur-Kurs und Lern-PDFs), gilt bis 26.12.2026 23:59 Uhr.
// Danach schaltet sich alles von selbst ab und die Leiste zeigt wieder das Bootcamp.
(function () {
  var ENDE = Date.UTC(2026, 11, 26, 23, 0, 0); // 27.12.2026 00:00 Uhr deutscher Zeit
  if (Date.now() >= ENDE) return;
  document.documentElement.classList.add('weihnacht');
  var css = document.createElement('link');
  css.rel = 'stylesheet'; css.href = '/weihnachten.css';
  document.head.appendChild(css);

  var aufSkripte = /skripte/.test(location.pathname);
  var ziel = aufSkripte ? '#kasse' : '/abitur-kurs.html#preis';
  var knopf = aufSkripte ? 'Skript wählen' : 'Zum Kurs';
  var html =
    '<span class="eb-lang"><b>Weihnachtsaktion:</b> 24&nbsp;% auf den Abitur-Kurs und alle Lern-PDFs mit dem Code ' +
    '<span class="xm-code">XMAS24</span>. Nur bis 26.12.</span>' +
    '<span class="eb-kurz"><b>Weihnachten:</b> 24&nbsp;% mit <span class="xm-code">XMAS24</span>, bis 26.12.</span>' +
    '<a href="' + ziel + '">' + knopf + '</a>';

  var leiste = document.querySelector('.eb-banner');
  if (!leiste) {
    var kopf = document.querySelector('.site-header');
    if (!kopf) return;
    leiste = document.createElement('div');
    leiste.className = 'eb-banner';
    kopf.parentNode.insertBefore(leiste, kopf);
  }
  leiste.setAttribute('aria-label', 'Weihnachtsaktion');
  leiste.classList.add('xm-leiste');
  leiste.innerHTML = html;

  // Nikolausmuetze auf Geodreiecki im Logo
  var logo = document.querySelector('.site-header .brand');
  if (logo && !logo.querySelector('.xm-muetze')) {
    var m = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    m.setAttribute('class', 'xm-muetze');
    m.setAttribute('viewBox', '0 0 40 34');
    m.setAttribute('aria-hidden', 'true');
    m.innerHTML =
      '<path d="M4 27 C 9 12, 20 4, 31 9 C 27 13, 28 20, 30 25 Z" fill="#d6283b"/>' +
      '<circle cx="32" cy="9" r="4.2" fill="#fff" stroke="#e3e9f1" stroke-width="1"/>' +
      '<rect x="1" y="24" width="32" height="8" rx="4" fill="#fff" stroke="#e3e9f1" stroke-width="1"/>';
    logo.appendChild(m);
  }

  // Gutschein-Kaesten auf Kurs- und Skripteseite
  function euro(x) { return x.toFixed(2).replace('.', ',').replace(',00', '') + '\u00a0\u20ac'; }
  function gutschein(zeile) {
    var d = document.createElement('div');
    d.className = 'xm-gutschein';
    d.innerHTML = '<div class="xm-g-kopf">Weihnachtsaktion bis 26.12.</div>' +
      '<div class="xm-g-haupt">24&nbsp;% Rabatt mit dem Code <span class="xm-code">XMAS24</span></div>' +
      '<div class="xm-g-zeile">' + zeile + '</div>';
    return d;
  }
  function davor(sel, el) { var z = document.querySelector(sel); if (z) z.parentNode.insertBefore(el, z); }
  function danach(sel, el) { var z = document.querySelector(sel); if (z) z.parentNode.insertBefore(el, z.nextSibling); }

  function kaesten() {
    if (/abitur-kurs/.test(location.pathname)) {
      var kp = document.querySelector('data.kp');
      var preis = kp ? parseFloat(kp.getAttribute('value')) : 79;
      var z = 'Kurs für <s>' + euro(preis) + '</s> <b>' + euro(Math.round(preis * 76) / 100) + '</b>. Code einfach an der Kasse eingeben.';
      davor('.hero .hero-kauf', gutschein(z));
      danach('#preis .form-card-voll .price', gutschein(z));
    } else if (aufSkripte) {
      var z2 = 'Einzelnes Skript <s>10&nbsp;€</s> <b>7,60&nbsp;€</b>, Oberstufen-Paket <s>25&nbsp;€</s> <b>19&nbsp;€</b>. Code an der Kasse eingeben.';
      davor('.sk-hero .btn-primary', gutschein(z2));
      danach('#kasse-form h2', gutschein(z2));
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', kaesten); else kaesten();
})();
