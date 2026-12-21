# KI Fachblatt · Relaunch und Google Search Console

## Lokale Vorschau

Die [Artikelwerkstatt](http://127.0.0.1:8241/artikelwerkstatt) illustriert die [JSON-Blöcke](ARTIKEL.md). Sie ist ausschließlich eine lokale Route. Die [Bildanleitung](THUMBNAILS.md) enthält den Serienprompt und drei Varianten.

Die historische Bildmarke bleibt auf weißem Grund schwarz. Die fünf aus dem gelieferten PNG ausgelesenen Farben sind Gold `#FABF49`, Koralle `#FA494C`, Orange `#D67900`, Violett `#9740CD` und Blau `#3067FF`. Sie liegen als CSS-Variablen in `assets/magazin/site.css` und als Vektor in `assets/logo-mark-color.svg`. Bei kleinen Schriften werden dunklere Abstufungen für ausreichenden Kontrast eingesetzt.

Im Repository unter Windows mit `python tools/preview.py` starten. Die [lokale Startseite](http://127.0.0.1:8241/) unterstützt URLs ohne Dateiendung. Die Vorschau bindet nur an die lokale Adresse, untersagt externe Skripte und Formularversand und sendet einen Noindex-Header. Der Vorschau-Server gehört weder auf den Webserver noch in die Google Search Console.

Die Startseite verknüpft das erste Dossier mit den fünf neuesten Beiträgen aus dem Archiv. Die Meldungen behalten die Originaltitel und Zeitangaben. Die Datumszeile verwendet den Stand der letzten Veröffentlichung. Das Titelmotiv und die Dossiers werden redaktionell gepflegt.

| Änderung | Quelle |
|---|---|
| Dossiertexte, Reihenfolge und interne Links | `content/dossiers.json` |
| Fiktive Stimmen, Fragen und Lesetipps | `content/stimmen.json` |
| Autorenverzeichnis und echtes Profil | `tools/author_rich.py` und `tools/magazin.py` |
| Layout, Bilddateien und Lesefunktionen | `assets/magazin/` |
| HTML, Metadaten und Suchindex | `tools/magazin.py` |
| Beschränkter Neuaufbau für Änderungen am Magazin | `python -X utf8 tools/magazin.py` |
| Vollständiger redaktioneller Build einschließlich Feeds und Druckausgaben | `python -X utf8 tools/build.py` |
| Regressionstests für das Magazin | `python -X utf8 -m unittest discover -s tests -p test_magazin.py` |

Die Titelgeschichte hat eigene Bilder, einen Selbsttest und einen festen Link. Bei einem Titelwechsel auch die Vorlage in `tools/magazin.py` aktualisieren. Die Nummer eines Porträts ergibt sich aus der Reihenfolge in `stimmen.json`. Die gezeichneten Porträts und redaktionellen Collagen wurden mit KI erzeugt. Die Schriftdateien sind mit Lizenz lokal abgelegt.

## Vor dem Push

1. Den Branch mit dem dann aktuellen Stand von `main` abgleichen. Im Repository werden regelmäßig neue Meldungen, Berichte und Suchdaten eingespielt. Bei Konflikten die neuen Inhalte und die überarbeiteten Generatoren zusammenführen und die Seiten neu erzeugen.
2. Dossiertexte, Bildzuordnungen und Profile redaktionell abnehmen. Preise, Datenstand im Modell-Atlas und externe Links vor einer aktiven Bewerbung prüfen.
3. Mobilansicht, Einwilligung, Newsletter, Formularziele und Vorlesen in einer freigegebenen Testumgebung prüfen. Die tatsächliche Stimme hängt von Browser und Betriebssystem ab. Eine Leseliste ist nur in dem Browser verfügbar, in dem sie angelegt wurde.
4. Nach Veröffentlichung auf der echten Domain die Startseite, ein Dossier, ein Autorenprofil und einen aktuellen Artikel abrufen. Status 200, kanonische HTTPS-Adresse, Vorschaubild und sichtbaren Hauptinhalt prüfen. Den lokalen Vorschau-Header `X-Robots-Tag: noindex` darf die veröffentlichte Website nicht übernehmen.

## Welche Sitemaps einreichen?

In der [Google Search Console](https://search.google.com/search-console/) die Property für `kifachblatt.de` auswählen. Unter **Indexierung → Sitemaps** die Einträge prüfen. Fehlende Sitemaps unter **Neue Sitemap hinzufügen** einreichen. Bei einer URL-Präfix-Property nur den Teil hinter dem vorgegebenen Präfix ergänzen. Nach dem Relaunch den Status und den Zeitpunkt des letzten Abrufs kontrollieren. [Google erklärt den Sitemaps-Bericht](https://support.google.com/webmasters/answer/7451001?hl=de).

| Sitemap | Zweck |
|---|---|
| [sitemap.xml](https://kifachblatt.de/sitemap.xml) | Zuerst einreichen. Enthält im lokalen Stand 748 eindeutige URLs einschließlich der sechs Dossiers. |
| [news-sitemap.xml](https://kifachblatt.de/news-sitemap.xml) | Aktuelle redaktionelle Nachrichten und Analysen aus dem automatischen Build. Der Inhalt wechselt. |
| [en/sitemap.xml](https://kifachblatt.de/en/sitemap.xml) | Englische Ausgabe mit eigener Themenauswahl. |

## Welche Seiten einzeln prüfen?

Erst nach dem Deployment eine vollständige Live-URL in die **URL-Prüfung** eingeben. **Live-URL testen** auswählen und Abruf, Indexierbarkeit und gerenderten Inhalt prüfen. Für neue oder deutlich geänderte Seiten **Indexierung beantragen** wählen. Bereits beantragte URLs brauchen keine täglichen Wiederholungen. Für das Archiv reicht die Sitemap. Eine Anfrage garantiert keine Aufnahme. [Anleitung zur URL-Prüfung](https://support.google.com/webmasters/answer/9012289?hl=de) und [Googles Hinweise zum erneuten Crawling](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl).

| Priorität | Seiten |
|---|---|
| 1 · Einstieg und Titelgeschichte | [Startseite](https://kifachblatt.de/), [Themenübersicht](https://kifachblatt.de/themen), [Sprachmodelle](https://kifachblatt.de/thema/sprachmodelle) |
| 2 · Neue Dossiers | [KI-Agenten](https://kifachblatt.de/thema/ki-agenten), [RAG](https://kifachblatt.de/thema/rag), [KI-Kosten](https://kifachblatt.de/thema/ki-kosten), [Benchmarks](https://kifachblatt.de/thema/benchmarks), [Bild und Audio](https://kifachblatt.de/thema/multimodal) |
| 3 · Stichproben | [Redaktion](https://kifachblatt.de/redakteur/), [Philipp Paulik](https://kifachblatt.de/redakteur/philipp-paulik), [Glossar](https://kifachblatt.de/glossar), [Modell-Atlas](https://kifachblatt.de/modell-atlas) und eine aktuelle Analyse |

Die 20 fiktiven Stimmen, die Merkliste, die interne Suche und die externe RSS-Übersicht unter `/news/` bleiben auf `noindex`. Keine Suchparameter, alternativen HTML-Endungen oder Anker zur Indexierung einreichen. Die fiktiven Personen erhalten keine Autorenrolle in den strukturierten Daten der bisherigen Beiträge.

## Nachkontrolle

- Nach einigen Tagen in **Seitenindexierung** die eingereichten URLs prüfen. Bei Abweichungen die von Google ausgewählte kanonische URL mit der vorgesehenen Adresse vergleichen.
- Die Darstellung eines eigenen Artikels im [Test für Rich-Suchergebnisse](https://search.google.com/test/rich-results) kontrollieren. Überschrift, Autor, Datum und Bild mit dem sichtbaren Artikel abgleichen. [Google-Dokumentation zu Artikeln](https://developers.google.com/search/docs/appearance/structured-data/article).
- Nach vier Wochen im Leistungsbericht die letzten 28 Tage mit dem Zeitraum davor vergleichen. Neue Dossiers nach Seitenpfad und Suchanfragen auswerten. Klicks, Impressionen und Klickrate getrennt für Desktop und Mobil beobachten. Bei neuen URLs zunächst die ersten Impressionen als Ausgangswert verwenden.
- Die [Core Web Vitals](https://support.google.com/webmasters/answer/9205520?hl=de) und Ladezeiten mit echten Besucherdaten prüfen. Ein lokaler Test kann die Entwicklung der Live-Werte nicht vorhersagen.
- `llms.txt` bietet eine zusätzliche Übersicht für Dienste, die sie auslesen. Google verwendet sie laut [Leitfaden zu generativen Suchfunktionen](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) nicht für das Ranking. Die verlinkten Originaltexte, verständlichen Antworten und überprüfbaren Quellen sind auch ohne die Datei direkt im HTML zugänglich.
