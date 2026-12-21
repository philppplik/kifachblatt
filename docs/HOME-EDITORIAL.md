# Startseite: redaktionelle Karten

Die Startseite kombiniert eine Titelgeschichte mit fünf aktuellen Artikeln. Unter „Im Magazin“ erscheinen alle Artikel, die sechs ursprünglichen handgeschriebenen Beiträge und die Dossiers im gleichen Kartenraster. Die aktuelle Auswahl darf auch im Archiv gefunden werden.

`tools/home_editorial.py` sortiert die JSON-Artikel nach Veröffentlichung und ergänzt die handgeschriebenen Einträge aus `content/home-legacy.json` anhand ihrer Slugs. `merge_dossiers` mischt die sechs Dossiers aus `content/dossiers.json` an den Positionen 1, 4, 7, 10, 13 und 16 ein. `cover` verweist auf den Basisnamen einer WebP-Datei in `assets/magazin/`. Das erste Dossier liefert das Titelbild.

Jede Archivseite enthält bis zu zwölf statische Karten. `assets/home-archive-search.js` lädt erst nach Eingabe oder Themenwahl die Datei `thema/archiv/index.json`. Die Filter durchsuchen das ganze Archiv. Das Leeren der beiden Felder stellt die ursprünglichen Karten wieder her. Für die Volltextsuche steht `/suche` bereit.

Die [Artikelanleitung](ARTIKEL.md) beschreibt das optionale Feld `thumbnail`. Bei einem Artikel mit eigener Miniatur erscheint dieses Motiv auch in der Rubrik „Aktuell“. Die Karten sind als Ganzes verlinkt, der Alternativtext für das dekorative Bild bleibt leer, damit die Überschrift den Link beschreibt.

Der Abschnitt "Datenblick" wurde am 05.12.2026 auf Wunsch entfernt und wird nicht mehr erzeugt.
