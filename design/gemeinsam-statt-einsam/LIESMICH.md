# Logo „Gemeinsam statt einsam“ (final: Entwurf D „Geborgen“, gewählt am 15.12.2026)

Bildmarke: Zwei grüne Blätter (die zwei Großen, Grün wie „Gemeinsam“) wölben sich um einen kleinen rosé Kreis
(das Kind, Rosé wie „einsam“). Schriftzug: „Gemeinsam statt“ grün, „einsam“ rosé, darunter „MAINHATTAN MAMAS E.V.“.
Farben und Schrift wie die Website: Grün #1A332F, Rosé #D27D77, Creme #F5F3E6; Lora (Titel), Nunito Sans (Absender).
Die Schrift ist in Pfade umgewandelt, die Dateien sehen also überall gleich aus, auch ohne installierte Schriften.

| Datei | Wofür |
|---|---|
| `gemeinsam-statt-einsam-gestapelt` | Flyer-Titel, Plakat, Social Media (Zeichen oben, Schrift darunter) |
| `gemeinsam-statt-einsam-quer` | Website, Briefkopf, Flyer-Fuß (Zeichen links, Schrift rechts) |
| `gemeinsam-statt-einsam-zeichen` | nur das Zeichen, z. B. Profilbild, Stempel, sehr kleine Flächen |
| `…-hell` | Fassung für dunkle Hintergründe (z. B. auf Grün) |

- **SVG** für Druckerei, Canva, Affinity, Illustrator (beliebig skalierbar).
- **PNG** (transparenter Hintergrund, 3000 px bzw. 1500 px breit) für Word, Pages, PowerPoint.
- Auf der Website: `src/logo_gemeinsam_statt_einsam.svg` (= Querformat) auf `alleinerziehende.html`.

Flyer für Kooperationspartner und Förderer (DIN A4, 1 Seite): `flyer/gemeinsam-statt-einsam-partner-flyer.pdf`.
Texte ändern in `flyer/flyer.html`, dann in Chrome öffnen → Drucken → „Als PDF speichern“ (Ränder: Keine, Hintergrundgrafiken an).

Neu erzeugen: `entwuerfe_erzeugen.py` (braucht `fonttools[woff]`), Dateien `entwuerfe/d-geborgen-*` hierher kopieren.
Ordner `entwuerfe/`: alle vier Entwürfe (A Herz, B Umarmung, C Halt, D Geborgen) und `vergleich.html`.
Ordner `verworfen-erster-entwurf/`: erster Entwurf (zweifarbiges Herz), nicht mehr verwenden.
