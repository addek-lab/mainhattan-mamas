# Logo „Gemeinsam statt einsam“ (Entwurf, 14.12.2026)

Bildmarke: Zwei Erwachsene (Mütter und/oder Väter) bilden gemeinsam ein Herz, in der Mitte ist ein Kind geborgen.
Farben und Schrift wie die Website: Grün #1A332F, Rosé #D27D77, Creme #F5F3E6; Lora (Titel), Nunito Sans (Absender).
Die Schrift ist in Pfade umgewandelt, die Dateien sehen also überall gleich aus, auch ohne installierte Schriften.

| Datei | Wofür |
|---|---|
| `…-gestapelt` | Flyer-Titel, Plakat, Social Media (Zeichen oben, Schrift darunter) |
| `…-quer` | Website, Briefkopf, Flyer-Fuß (Zeichen links, Schrift rechts) |
| `…-zeichen` | nur das Zeichen, z. B. Profilbild, Stempel, sehr kleine Flächen |
| `…-hell` | Fassung für dunkle Hintergründe (z. B. auf Grün) |

- **SVG** für Druckerei, Canva, Affinity, Illustrator (beliebig skalierbar).
- **PNG** (transparenter Hintergrund, 3000 px bzw. 1500 px breit) für Word, Pages, PowerPoint.

Neu erzeugen nach Änderungen: `logo_erzeugen.py` (braucht `fonttools[woff]`):
`python -I logo_erzeugen.py ../../src/fonts .` – PNGs danach neu exportieren.

## Entwürfe mit Farblogik (14.12.2026)
Ordner `entwuerfe/`: vier Bildmarken (A Herz, B Umarmung, C Halt, D Geborgen), jeweils gestapelt, quer und als Zeichen, farbig und hell.
Die zwei Großen sind grün wie „Gemeinsam“, die kleine Figur ist rosé wie „einsam“; „statt“ grün, „einsam“ rosé.
Übersicht: `entwuerfe/vergleich.html` im Browser öffnen oder `entwuerfe/vergleich.png`. Erzeugt mit `entwuerfe_erzeugen.py`.
Die Dateien im Hauptordner sind der erste Entwurf (zweifarbige Erwachsene) und folgen der Farblogik noch nicht.
