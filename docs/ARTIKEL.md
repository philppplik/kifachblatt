# Artikel mit JSON gestalten

Der einfachste Einstieg ist die [vollständige Beispieldatei](beispiel.json). In der [Artikelwerkstatt](http://127.0.0.1:8241/artikelwerkstatt) sieht man ihre Blöcke mit denselben Vorlagen und Stilen wie im Magazin. Die Zahlen sind erfunden. Die Werkstatt erzeugt keinen öffentlichen Beitrag.

## Ohne Veröffentlichung ausprobieren

1. Im Repository `python -X utf8 tools/preview.py` starten. Falls die Vorschau bereits läuft, direkt die Artikelwerkstatt öffnen.
2. In `docs/beispiel.json` einen Block in `body` bearbeiten, speichern und den Browser neu laden. Die Werkstatt liest die Datei bei jedem Aufruf. Ein neuer Python-Prozess ist erst nach Änderungen an den Python-Modulen nötig.
3. Das Muster vor dem Commit wiederherstellen, sofern die Änderungen nur ein Versuch waren. Die Tests verwenden es als Referenz. Die Werkstatt prüft nur die Blöcke. Der vollständige Build prüft zusätzlich Kopfdaten, Quellen und Titelbild.

## Einen Beitrag vorbereiten

Die Quelle liegt unter `content/articles/<slug>.json`. Im fertigen HTML führt ein Kommentar direkt vor dem Artikelteil zur Quelldatei. Nach `<!-- Artikel-JSON` suchen. JSON selbst erlaubt keine Kommentare und keine abschließenden Kommas.

| Feld | Inhalt |
|---|---|
| `slug` | Kleinbuchstaben a–z, Ziffern und einzelne Bindestriche. Muss zum Dateinamen passen. |
| `title`, `dek` | Überschrift bis 70 Zeichen, Vorspann mit 100 bis 160 Zeichen. |
| `type`, `section` | `news`, `analysis` oder `explainer`. Ressort aus der [Ressortliste](EDITORIAL.md). |
| `published`, `modified` | ISO 8601 mit Zeitzone. Änderungen frühestens ab Erstveröffentlichung. Zukünftige Beiträge werden zurückgestellt. |
| `author`, `tags` | Bestehende Autorenkennung `philipp-paulik` und Liste von Themen. Nur redaktionell verantwortete Beiträge zuordnen. Die fiktiven Stimmen bleiben getrennt. |
| `key_takeaways`, `sources` | Je mindestens drei Einträge. Quellen mit `title`, `publisher`, `url` über HTTPS und optional `accessed`. |
| `hero` | `alt`, `caption`, optional `credit` und `ai_generated`. Das JPEG liegt in `content/images/<slug>.jpg`, 1600 × 900 Pixel, höchstens 350 KiB. [Bildstil und Kennzeichnung](THUMBNAILS.md). |
| `thumbnail` | Optionaler lokaler Kartenpfad, z. B. `/assets/magazin/chip.webp`. Der Artikel und seine Open-Graph-Vorschau behalten das große Titelbild. |
| `body` | Nicht leere Liste von Blöcken in Lesereihenfolge. Jeder Block hat einen Typ `t`. |
| Weitere Felder | Optional `method`, `limitations`, `faq` mit `q` und `a` sowie `related` mit Artikel-Slugs. |

## Text und Quellen

```json
[
  {"t":"h2","x":"Wie wurde gemessen?"},
  {"t":"p","x":"Wir prüfen **100 Texte** anhand derselben *Kriterien* [1]. Mehr zur [Methode](/redaktion)."},
  {"t":"metric","value":"60 %","label":"ohne Änderung freigegeben","source":"Beispielrechnung"},
  {"t":"details","title":"Was zählt als Änderung?","x":"Jede fachliche Korrektur."}
]
```

Der Generator maskiert HTML. Im Fließtext funktionieren `**fett**`, `*kursiv*`, Links der Form `[Text](https://…)` und Quellen wie `[1]`, `[1, 2]` oder `[^1]`. Für Rücksprünge aus dem Quellenverzeichnis die Form `[1]` bevorzugen. Die Reihenfolge in `sources` beginnt bei 1.

Der Seitenname in der Quellen-Pill öffnet die Originalquelle. Die danebenstehende Zahl springt zur vollständigen Quellenangabe. Dort führen Pfeile zurück zu den Textstellen. Das Beispiel `{"t":"p","x":"Die Messung verwendet dieselbe Stichprobe [1]."}` verweist auf den ersten Eintrag in `sources`.

Der Generator [quellen.py](../tools/quellen.py) verwendet lokal gespeicherte Favicons unter `assets/quellen/<hostname>.svg`, ohne führendes `www.`. Für eine neue Quelle ein geprüftes, skriptfreies SVG auf weißem Grund mit 32 × 32 Pixeln ablegen und neu bauen. Wenn kein passendes Icon vorhanden ist, erscheint der Anfangsbuchstabe. Die Darstellung braucht keine externe Bildabfrage im Browser.

| Typ | Felder und Zweck |
|---|---|
| `h2`, `h3`, `p` | `x` für Zwischenüberschrift, Unterüberschrift oder Absatz. H2 erzeugt einen Eintrag im Inhaltsverzeichnis. |
| `ul`, `ol` | `items` mit Texten für Aufzählung oder nummerierte Schritte. |
| `quote`, `pullquote` | `x` und optional `cite` für die Urheberschaft. `quote` akzeptiert zusätzlich `url`. Für hervorgehobene Zitate die äußeren Anführungszeichen weglassen. |
| `callout`, `details` | `x` für den Inhalt. `title` für die Überschrift, bei `details` erforderlich. |
| `metric` | `value` als Text mit Einheit, `label` und optional `source`. |
| `table` | `head` als Kopfzeile und `rows` als Liste gleich langer Zeilen, optional `caption`. |
| `code` | `x` mit Quelltext und optional `lang`. |

## Diagramme und Daten

```json
{
  "t":"chart", "kind":"stacked", "title":"Anteil der Freigaben",
  "labels":["Lauf A","Lauf B"],
  "series":[{"name":"Freigabe","values":[60,90]},{"name":"Zurückgestellt","values":[40,10]}],
  "alt":"Lauf B erzielt 30 Prozentpunkte mehr Freigaben.",
  "caption":"Je 100 Texte pro Lauf.", "source":"Beispielrechnung"
}
```

Die Anzahl der Werte jeder Reihe muss zur Anzahl der Beschriftungen passen. Eingabewerte sind JSON-Zahlen mit Dezimalpunkt. Die Ausgabe verwendet ein Dezimalkomma. Zu jedem Diagramm gehören `alt` und `caption`. Eine aufklappbare Tabelle zeigt die Originalwerte. Optionale Felder sind `title`, `source`, `unit`, `x_label` und `y_label`.

| `kind` | Verwendung |
|---|---|
| `bar` | Waagerechte Balken, auch bei langen Beschriftungen und negativen Werten. Standard. |
| `column` | Säulen für den Vergleich weniger kurzer Kategorien. |
| `line` | Verlauf über gleich weit auseinanderliegende Messpunkte. `min` und `max` können die Achsengrenzen festlegen. |
| `donut` | Ein Ring mit genau einer Reihe und bis zu fünf nicht negativen Anteilen. Summe größer null. |
| `stacked` | Auf 100 Prozent normierte Balken mit bis zu fünf Reihen. Jede Kategorie braucht eine positive Summe und nicht negative Werte. |

Bei Balken, Säulen und Linien ist `null` für fehlende Werte erlaubt. Die Linie verbindet die vorhandenen Punkte. Bei einer echten Datenlücke im Text darauf hinweisen. Für zeitliche oder logische Abläufe reicht eine Liste mit mindestens zwei Stationen. Mit `timeline` wird daraus eine senkrechte Zeitachse.

```json
{"t":"diagram","kind":"flow","title":"Prüfablauf","caption":"Zwei Stationen.",
 "steps":[{"title":"Auswählen","x":"Stichprobe ziehen."},{"title":"Prüfen","x":"Belege vergleichen."}]}
```

## Bilder, Video und Ton

```json
[
  {"t":"image","src":"/assets/magazin/chip.webp","width":800,"height":450,
   "alt":"Ein Prozessor löst sich in Leiterbahnen auf.","caption":"Symbolbild für Rechenaufwand.",
   "credit":"KI Fachblatt","ai_generated":true},
  {"t":"video","src":"/assets/media/kosten.mp4","poster":"/assets/media/kosten.webp",
   "width":960,"height":540,"track":"/assets/media/kosten.vtt",
   "caption":"Preis je freigegebenem Text.","transcript":"Lauf A kostet 20 Cent, Lauf B rund 17 Cent."},
  {"t":"audio","src":"/assets/media/vergleich.mp3","caption":"Zwei Prüftöne.",
   "transcript":"Auf einen tiefen Ton folgt ein höherer."}
]
```

Dateien unter `/assets/` mit einfachen Namen ablegen, Bild- und Videoabmessungen in Originalpixeln angeben. Bilder akzeptieren JPEG, PNG, WebP und AVIF. Die ältere Form `figure` mit `file` verweist auf ein JPEG in `content/images/`. Für `gallery` zwei bis sechs vollständige `image`-Blöcke in `images` ablegen und eine gemeinsame `caption` ergänzen.

Audio unterstützt MP3, OGG, M4A und WAV, Video MP4 und WebM. Beide brauchen eine Bildunterschrift und die Textfassung `transcript`. Bei Video sind `poster` und `track` optional. Für gesprochene Inhalte deutsche Untertitel im WebVTT-Format mitliefern. Die Wiedergabe startet erst per Klick. Die Artikelvorlage erzeugt auch VideoObject und AudioObject im JSON-LD.

## Spalten und Anzeigen

```json
[
  {"t":"columns","ratio":"2:1","columns":[
    [{"t":"p","x":"Der Stückpreis bezieht sich auf freigegebene Texte."}],
    [{"t":"metric","value":"0,20 €","label":"pro Text"}]
  ]},
  {"t":"ad","slot":"inline"}
]
```

Jede Spalte enthält ihre eigene Blockliste. Zwei Spalten erlauben `equal`, `1:2` oder `2:1`. Drei Spalten sind gleich breit. Mobil stehen sie in Lesereihenfolge untereinander. Weitere Spalten, H2 und Anzeigen sind innerhalb einer Spalte gesperrt.

Jeder Platz `inline`, `inline2` oder `inline3` darf höchstens einmal vorkommen. Ab dem ersten manuellen Platz entfällt die automatische Platzierung im Fließtext dieses Artikels. Die bisherigen Plätze oben, unten und neben dem Text bleiben unabhängig. Die Werkstatt zeigt eine Markierung. Die lokale Vorschau sperrt externe Anzeigenskripte. Bei einem normalen Artikel ohne Kampagne bleibt der Platz leer.

## Technische Prüfung

```sh
python -X utf8 -m unittest discover -s tests -p test_article_blocks.py
python -X utf8 tools/build.py
```

Der erste Befehl überprüft das Beispiel und den Bestand. Der zweite baut die gesamte Publikation einschließlich Suchindex, Feeds und Druckausgaben neu auf und kann Netzwerkzugriff benötigen. Vor dem Commit die erzeugten Dateien und die Vorschau prüfen. Bei `body[4]` ist der fünfte Block gemeint.

Die Validierung und die zusätzlichen Blöcke stehen in [article_blocks.py](../tools/article_blocks.py), die Artikelseite und der Suchindex in [build.py](../tools/build.py), die Platzierung in [ads_slots.py](../tools/ads_slots.py) und das Layout in [article.css](../assets/magazin/article.css). Diagramme werden als HTML und SVG generiert. Sie benötigen keine externe Diagrammbibliothek.
