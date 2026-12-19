# Baut abi-bootcamp.html (Landingpage fuer bezahlte Werbung) aus index.html.
# Gleiche Texte wie die Startseite, aber ohne Menue, ohne weitere Angebote und
# mit einer festen Anmelde-Leiste auf dem Handy.
#
# Nach jeder Aenderung an index.html neu laufen lassen:
#   python abi-bootcamp-bauen.py
import re
from pathlib import Path

hier = Path(__file__).parent
s = (hier / "index.html").read_text(encoding="utf-8")


def ersetzen(alt, neu, anzahl=1):
    global s
    n = s.count(alt)
    if n != anzahl:
        raise SystemExit(f"Erwartet {anzahl}x, gefunden {n}x: {alt[:70]!r}")
    s = s.replace(alt, neu)


def weg_regex(muster, beschreibung):
    global s
    neu, n = re.subn(muster, "", s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"Nicht gefunden: {beschreibung}")
    s = neu


# Nicht in Google, die Startseite bleibt die kanonische Seite.
ersetzen('<meta name="theme-color" content="#0b2a4a">',
         '<meta name="theme-color" content="#0b2a4a">\n  <meta name="robots" content="noindex, follow">')

# Menue raus: nur Logo und ein Knopf.
weg_regex(r'\s*<button class="menue-knopf".*?</button>', "Menue-Knopf")
weg_regex(r'\s*<nav class="nav-links" id="hauptmenue">.*?</nav>', "Hauptmenue")
ersetzen('<span>alexsmathguides</span>\n      </a>',
         '<span>alexsmathguides</span>\n      </a>\n      <a class="nav-cta lp-kopf-cta" href="#kurse">Platz sichern</a>')

# Weitere Angebote und die Umleitung alter Startseiten-Links brauchen wir hier nicht.
weg_regex(r'\s*<!-- Weitere Angebote -->\s*<section class="section" id="angebote".*?</section>', "Weitere Angebote")
weg_regex(r'\s*<script>\s*// Alte Links auf die Nachhilfe-Abschnitte.*?</script>', "Umleitungsskript")
weg_regex(r'\s*<script src="/menue.js" defer></script>', "menue.js")
ersetzen('<a class="fuss-login" href="https://kurs.alexsmathguides.de/login">Zum Kurs einloggen</a>\n', '')

# Server soll nach Abbruch oder Fehler hierher zurueckleiten.
ersetzen('<input type="hidden" name="seite" value="start">',
         '<input type="hidden" name="seite" value="abi-bootcamp">')

# Feste Anmelde-Leiste auf dem Handy.
leiste = '''
  <div class="lp-leiste" id="lp-leiste" hidden>
    <span class="lp-leiste-text"><b>129&nbsp;&euro;</b> einmalig<small>Early Bird statt 149&nbsp;&euro;</small></span>
    <a class="btn btn-gelb" href="#kurse">Platz sichern</a>
  </div>
  <style>
    .lp-kopf-cta { margin-left: auto; }
    .lp-leiste { display: none; }
    @media (max-width: 760px) {
      .lp-leiste:not([hidden]) { position: fixed; left: 0; right: 0; bottom: 0; z-index: 70; display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 10px 14px calc(10px + env(safe-area-inset-bottom, 0px)); background: var(--primary); color: #fff; box-shadow: 0 -6px 18px rgba(0,0,0,.15); }
      .lp-leiste-text { font-size: 15px; line-height: 1.2; }
      .lp-leiste-text b { color: #facc15; font-size: 19px; }
      .lp-leiste-text small { display: block; color: #c9d8ea; font-size: 12.5px; }
      .lp-leiste .btn { padding: 11px 18px; white-space: nowrap; }
      body.lp-mit-leiste .wa-knopf { bottom: 84px; }
      body.lp-mit-leiste { padding-bottom: 72px; }
    }
  </style>
  <script>
    // Leiste erst nach dem ersten Bildschirm zeigen, und nicht, solange das Formular sichtbar ist.
    (function () {
      var leiste = document.getElementById('lp-leiste');
      var hero = document.querySelector('.lp-hero');
      var form = document.getElementById('anmelden');
      if (!('IntersectionObserver' in window) || !hero || !form) return;
      var heroSichtbar = true, formSichtbar = false;
      function setzen() {
        var zeigen = !heroSichtbar && !formSichtbar;
        leiste.hidden = !zeigen;
        document.body.classList.toggle('lp-mit-leiste', zeigen);
      }
      new IntersectionObserver(function (e) { heroSichtbar = e[0].isIntersecting; setzen(); }).observe(hero);
      new IntersectionObserver(function (e) { formSichtbar = e[0].isIntersecting; setzen(); }).observe(form);
    })();
  </script>
'''
ersetzen('</body>', leiste + '</body>')

ziel = hier / "abi-bootcamp.html"
ziel.write_text(s, encoding="utf-8")
print("geschrieben:", ziel.name, len(s), "Zeichen")
