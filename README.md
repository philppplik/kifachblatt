# KI Fachblatt

Deutschsprachiges Fachmagazin über künstliche Intelligenz. Statische Seite, live auf https://kifachblatt.de

## Lokal ansehen

Im Stammverzeichnis `python -X utf8 tools/preview.py` ausführen und [Magazin](http://127.0.0.1:8241/), [Archiv](http://127.0.0.1:8241/#archiv) oder [Artikelwerkstatt](http://127.0.0.1:8241/artikelwerkstatt) öffnen. Die Werkstatt liest bei jedem Aufruf die Beispieldatei neu. Den Server mit Strg+C beenden.

## Redaktion

- [Artikel verfassen und formatieren](docs/ARTIKEL.md) mit [vollständigem JSON-Beispiel](docs/beispiel.json)
- [Titelbilder in fünf Farben und täglicher Stilprompt](docs/THUMBNAILS.md)
- [Startseite und gemeinsames Archiv](docs/HOME-EDITORIAL.md)
- [Relaunch, Seitenstruktur und Google Search Console](docs/RELAUNCH.md)
- [Veröffentlichungsablauf und Ressorts](docs/EDITORIAL.md)

## Technik

Artikel liegen als JSON unter `content/articles/`. Der Python-Generator schreibt HTML, eingebettete SVG-Diagramme und JSON-LD vor der Auslieferung. Die Blocktypen in `tools/article_blocks.py` werden auch in Spalten und Galerien ausgewertet. Das Archiv ist statisch durchblätterbar und lädt den Suchindex erst beim Filtern. Die Browserfunktionen liegen unter `assets/magazin/`.

Die Generatoren und Daten sind die dauerhaften Quellen. Der vollständige Build über `python -X utf8 tools/build.py` aktualisiert auch Feeds und Druckausgaben. Die Ausgabe vor Veröffentlichung im Diff prüfen. Für Änderungen am Artikelformat gibt es einen eigenen Testlauf mit `python -X utf8 -m unittest discover -s tests -p test_article_blocks.py`.
