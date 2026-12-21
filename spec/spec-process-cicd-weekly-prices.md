# Wöchentlicher Preisabgleich

Montags 05:37 UTC sowie manuell unter Actions → API-Preise wöchentlich prüfen → Run workflow auf main. Änderungen am Import oder Workflow starten ebenfalls eine Prüfung.

## Ablauf und Grenzen

1. Die sechs offiziellen Preislisten aus data/llm-api-preise.json und den täglichen EUR/USD-Referenzkurs der EZB abrufen.
2. USD je Million Texttoken für die hinterlegten Modelle prüfen, einschließlich ausgewiesener Cache-, Langkontext- und Nebenzeittarife. Neue Modelle, geänderte Rabattregeln, Kontextgrenzen und zusätzliche Gebühren redaktionell prüfen.
3. Erst nach vollständigem Abgleich Abrufdatum, Preise, EZB-Kurs und Quellenblock aktualisieren. Auch unveränderte Preise erhalten ein neues Prüfdatum.
4. Preisimport und Rechner testen. Feste Rechenbeispiele in tests/reference-rates.json unabhängig vom Marktpreis pflegen.
5. Nur JSON und Rechner-HTML auf main übernehmen. Bei Konflikten abbrechen. GitHub Pages bei abweichenden Live-Daten neu bauen und JSON vergleichen.

## Störungen

Fehlende Modelle, unerwartete Tabellen, Preisänderungen außerhalb des Faktors 0,5 bis 2 oder fehlerhafte Tests verhindern den Push. Fehler unter Actions prüfen, Quelle mit den protokollierten Werten vergleichen, bei Bedarf Parser und Tests anpassen und erneut starten. Bei Fehler nach dem Push kann der Commit bereits vorliegen. Erneuter Start prüft auch die Auslieferung.

Der Workflow nutzt das temporäre GitHub-Token für Repository-Inhalte und Pages. Keine Anbieter-Schlüssel erforderlich.
