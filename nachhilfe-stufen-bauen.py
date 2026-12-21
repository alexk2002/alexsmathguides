# Baut die drei Stufenseiten der Nachhilfe aus nachhilfe.html:
#   nachhilfe-unterstufe.html, nachhilfe-oberstufe.html, nachhilfe-abitur.html
# Gleicher Aufbau wie die Uebersicht, aber eigene Ueberschriften, nur die Tarife der
# Stufe und ein Buchungsformular mit fester Stufe (body data-stufe).
#
# Nach jeder Aenderung an nachhilfe.html neu laufen lassen:
#   python nachhilfe-stufen-bauen.py
# Preise muessen zu server/lib/nachhilfeTarife.js passen (Kursserver).
from pathlib import Path

hier = Path(__file__).parent
QUELLE = (hier / "nachhilfe.html").read_text(encoding="utf-8")

KARTEN = """        <div class="preise">
          <div class="preis">
            <h3>Basic</h3>
            <div class="umfang">4 Stunden im Monat</div>
            <div class="betrag"><span data-preis="basic-stunde">{bs}</span>&nbsp;&euro;<span class="je">/ Stunde</span></div>
            <div class="takt"><span data-preis="basic-monat">{bm}</span>&nbsp;&euro; im Monat, monatlich kündbar</div>
            <ul>
              <li>Eine Stunde pro Woche</li>
              <li>Feste Lehrkraft</li>
              <li>Termine frei vereinbar</li>
              <li>Für regelmäßige Unterstützung und kontinuierliche Begleitung im Schuljahr</li>
            </ul>
            <a class="btn btn-secondary" href="#buchen" data-paket="basic">Basic buchen</a>
          </div>

          <div class="preis preis--empfohlen">
            <span class="preis-marke">Meine Empfehlung</span>
            <h3>Intensiv</h3>
            <div class="umfang">8 Stunden im Monat</div>
            <div class="betrag"><span data-preis="intensiv-stunde">{is_}</span>&nbsp;&euro;<span class="je">/ Stunde</span></div>
            <div class="takt"><span data-preis="intensiv-monat">{im}</span>&nbsp;&euro; im Monat, monatlich kündbar</div>
            <ul>
              <li>Zwei Stunden pro Woche</li>
              <li>Feste Lehrkraft</li>
              <li>Termine frei vereinbar</li>
              <li>Ideal, um größere Wissenslücken systematisch zu schließen und sich intensiv auf Prüfungen vorzubereiten</li>
            </ul>
            <a class="btn btn-primary" href="#buchen" data-paket="intensiv">Intensiv buchen</a>
          </div>

          <div class="preis">
            <h3>Individuell</h3>
            <div class="umfang">Dein eigener Plan</div>
            <div class="betrag">auf Anfrage</div>
            <div class="takt">nach Absprache</div>
            <ul>
              <li>Mehr als 8 Stunden im Monat</li>
              <li>Gruppenunterricht mit Freunden</li>
              <li>Intensivwochen vor einer Prüfung</li>
              <li>Alles andere, was du brauchst</li>
            </ul>
            <a class="btn btn-secondary" href="#kontakt">Anfrage schreiben</a>
          </div>
        </div>

"""

STUFEN = {
    "unterstufe": dict(
        stufe="unter", bs=33, bm=132, is_=28, im=224, ab=28,
        titel="Online-Nachhilfe 5. bis 10. Klasse im Monatsabo: Mathe, Englisch, Physik, Informatik | alexsmathguides",
        beschreibung="Online-Nachhilfe für die 5. bis 10. Klasse in Mathe, Englisch, Physik und Informatik mit fester Lehrkraft: 4 oder 8 Stunden im Monat, ab 28 € pro Stunde, monatlich kündbar. Probestunde 19 €.",
        eyebrow="Online-Nachhilfe für die 5. bis 10. Klasse",
        h1="Lücken schließen, bevor sie groß werden.",
        lead="Individuelle Online-Nachhilfe für die 5. bis 10. Klasse. Mit einer festen Lehrkraft, die die Grundlagen geduldig erklärt und dein Kind sicher durch die nächste Klassenarbeit begleitet.",
        fakten="60 Minuten Einzelunterricht &middot; Online über Zoom &middot; 5. bis 10. Klasse",
        h2="Die Tarife für die 5. bis 10. Klasse.",
    ),
    "oberstufe": dict(
        stufe="ober", bs=35, bm=140, is_=30, im=240, ab=30,
        titel="Online-Nachhilfe Oberstufe im Monatsabo: Mathe, Englisch, Physik, Informatik | alexsmathguides",
        beschreibung="Online-Nachhilfe für die Oberstufe in Mathe, Englisch, Physik und Informatik mit fester Lehrkraft: 4 oder 8 Stunden im Monat, ab 30 € pro Stunde, monatlich kündbar. Probestunde 19 €.",
        eyebrow="Online-Nachhilfe für die Oberstufe",
        h1="Sicher durch die Oberstufe.",
        lead="Online-Nachhilfe für die 11. bis 13. Klasse. Mit einer festen Lehrkraft, die den Oberstufenstoff sicher beherrscht und ihn so erklärt, dass er in der nächsten Klausur sitzt.",
        fakten="60 Minuten Einzelunterricht &middot; Online über Zoom &middot; 11. bis 13. Klasse",
        h2="Die Tarife für die Oberstufe.",
    ),
    "abitur": dict(
        stufe="abi", bs=39, bm=156, is_=34, im=272, ab=34,
        titel="Online-Nachhilfe zur Abiturvorbereitung im Monatsabo | alexsmathguides",
        beschreibung="Gezielte Online-Nachhilfe zur Abiturvorbereitung in Mathe, Englisch, Physik und Informatik mit fester Lehrkraft: 4 oder 8 Stunden im Monat, ab 34 € pro Stunde, monatlich kündbar. Probestunde 19 €.",
        eyebrow="Online-Nachhilfe zur Abiturvorbereitung",
        h1="Gut vorbereitet ins Abitur.",
        lead="Gezielte Online-Nachhilfe für die Abiturprüfung. Mit einer festen Lehrkraft, die die Prüfungsformate kennt, alte Abituraufgaben mit dir durchgeht und deine Lücken gezielt schließt.",
        fakten="60 Minuten Einzelunterricht &middot; Online über Zoom &middot; Abiturvorbereitung",
        h2="Die Tarife für die Abiturvorbereitung.",
    ),
}


def ersetzen(s, alt, neu):
    n = s.count(alt)
    if n != 1:
        raise SystemExit(f"Erwartet 1x, gefunden {n}x: {alt[:70]!r}")
    return s.replace(alt, neu)


for datei, d in STUFEN.items():
    s = QUELLE
    s = ersetzen(s, "<title>Online-Nachhilfe im Monatsabo: Mathe, Englisch, Physik, Informatik | alexsmathguides</title>", f"<title>{d['titel']}</title>")
    a = s.index('<meta name="description" content="'); b = s.index('" />', a)
    s = s[:a] + f'<meta name="description" content="{d["beschreibung"]}' + s[b:]
    s = ersetzen(s, '<link rel="canonical" href="https://alexsmathguides.de/nachhilfe.html">', f'<link rel="canonical" href="https://alexsmathguides.de/nachhilfe-{datei}.html">')
    s = ersetzen(s, "\n<body>", f'\n<body data-stufe="{d["stufe"]}">')
    s = ersetzen(s, '<span class="eyebrow">Online-Nachhilfe mit fester Lehrkraft</span>', f'<span class="eyebrow">{d["eyebrow"]}</span>')
    s = ersetzen(s, "<h1>Bessere Noten beginnen mit der richtigen Unterstützung.</h1>", f"<h1>{d['h1']}</h1>")
    a = s.index('<p class="hero-lead">'); b = s.index("</p>", a)
    s = s[:a] + f'<p class="hero-lead">{d["lead"]}' + s[b:]
    s = ersetzen(s, '<p class="hero-preis">Ab 28&nbsp;&euro; pro Stunde</p>', f'<p class="hero-preis">Ab {d["ab"]}&nbsp;&euro; pro Stunde</p>')
    s = ersetzen(s, '<p class="hero-fakten">60 Minuten Einzelunterricht &middot; Online über Zoom &middot; Klasse 5 bis Abitur</p>', f'<p class="hero-fakten">{d["fakten"]}</p>')
    a = s.index("        <!--STUFENWAHL-->"); b = s.index("        <!--/STUFENWAHL-->") + len("        <!--/STUFENWAHL-->\n")
    block = (f"        <h2>{d['h2']}</h2>\n"
             '        <p style="max-width:62ch; color:var(--muted); margin:0 0 22px;">Alle Preise für 60 Minuten Einzelunterricht, alle Tarife monatlich kündbar.</p>\n\n'
             + KARTEN.format(bs=d["bs"], bm=d["bm"], is_=d["is_"], im=d["im"])
             + '        <p class="stufe-zurueck">Andere Klassenstufe? <a href="nachhilfe.html#preise">Alle Stufen ansehen</a></p>\n\n')
    s = s[:a] + block + s[b:]
    (hier / f"nachhilfe-{datei}.html").write_text(s, encoding="utf-8")
    print("gebaut:", f"nachhilfe-{datei}.html")
