# KI Fachblatt · Bildserie in fünf Farben

Für die tägliche Produktion eine Kernaussage, eine Bildidee und eine der fünf Farben auswählen. Ein Bild der Serie als Referenz für Licht, Papierstruktur und Kontrast mitgeben. Den folgenden Prompt zusammen mit dem Titel und dem Vorspann verwenden.

## Kopiervorlage

> Gestalte ein einzelnes randloses 16:9-Aufmacherbild für das KI Fachblatt. Thema ist [TITEL UND VORSPANN]. Verdichte die zentrale Aussage zu einem konkreten Bild, das man ohne Überschrift versteht. Zeige [HAUPTMOTIV] im Moment [HANDLUNG] aus [PERSPEKTIVE]. Als visuelles Verfahren dient [EFFEKT]. Nutze genau einen Effekt, dessen Form etwas über den Inhalt erzählt.
>
> Verwende die Druckästhetik der Referenz. Eine satte, flächige Hintergrundfarbe [FARBE UND HEXCODE] trifft auf warmes Elfenbein und tiefes Rußschwarz. Wähle dafür eine der fünf CI-Farben passend zum Motiv und mit Abstand zu den Farben der benachbarten Cover. Fotografisch präzise Freisteller, markante Schatten, feines Halbtonraster, dezente Papierstruktur und analoge Druckkörnung. Monumentale Nahaufnahme mit klarer Silhouette. Halte den entscheidenden Teil im mittleren Bereich von 70 Prozent. Lass an einer Seite freie Farbfläche. Bei 180 Pixeln Breite muss die Bildidee erkennbar bleiben.
>
> Keine Schrift, Zahlen, Logos, Rahmen, Wasserzeichen, Benutzeroberflächen, Farbverläufe oder dekorativen Symbole. Keine Pixelstörung, außer wenn für dieses Motiv ausdrücklich „Glitch“ gewählt wurde. Gib nur die fertige Illustration aus.

## Acht Beispiele für den Motivwechsel

| Motiv | CI-Farbe | Gestaltung |
|---|---|---|
| Springer · Agenten | Koralle #FA494C | Ein mechanischer Greifer setzt einen Springer. Sein Schlagschatten zeichnet den Kopf eines Pferdes. |
| Lupe · Recherche | Blau #3067FF | Die Lupe über dem Buch vergrößert das Druckraster und macht einzelne Punkte sichtbar. |
| Klang · Audio | Violett #9740CD | Ein Ohr aus Marmor liegt im Zentrum konzentrischer Schallwellen. |
| Tempo · Benchmarks | Gold #FABF49 | Eine Stoppuhr mit drei geschwungenen Bewegungsspuren. |
| Prozessor · Rechenkosten | Orange #D67900 | Eine technische Explosionszeichnung legt die Schichten eines Prozessors frei. |
| Brief · Newsletter | Gold #FABF49 | Ein Papierflieger aus Zeitungspapier zeichnet mit seiner Flugbahn eine Schleife. |
| Welt · Modell-Atlas | Blau #3067FF | Eine Himmelskugel mit feinen elliptischen Satellitenbahnen. |
| Zeitung · Tagesbericht | Koralle #FA494C | Einzelne Zeitungsblätter verwandeln sich im Flug in stilisierte Vögel. |

## Für den täglichen Wechsel

1. Frage zuerst nach drei verschiedenen Metaphern zum selben Beitrag. „Lies Titel und Vorspann. Nenne drei visuell eigenständige Ideen. Gib je ein Hauptmotiv, eine Handlung, die Perspektive, eine Farbe und ein Verfahren an. Begründe in einem Satz, warum das Bild den Kern trifft.“
2. Wähle die klarste Idee und setze sie in den Prompt ein. Variiere neben den Beispielen etwa mit Papierschnitt, Negativraum, Doppelbelichtung, Prägung oder Spiegelung. Ein Glitch eignet sich für Datenverlust oder Signalfehler. Prüfe die neue Serie zusammen mit den benachbarten Startseitenmotiven. Variiere die Hintergrundfarbe sichtbar zwischen den Beiträgen und vermeide Blöcke aus roten oder rot-orangefarbenen Covern. Koralle und Orange sind zwei Optionen der Fünferpalette, keine Vorgabe.
3. Überprüfe Silhouette, Beschnitt und kleine Details in der Ausgabe. Farbwerte in der Bildgenerierung sind Zielwerte. Die verbindlichen Farben für Text und Flächen liegen in `assets/magazin/site.css`.
4. Sichere eine unbeschriftete Arbeitsfassung. Illustrative Cover bleiben unbeschriftet; nur fotorealistische KI-Bilder bekommen nach dem Rendern unten rechts die Kennzeichnung „KI-generiert“ und im Artikel `"photoreal": true`. JPEG in 1600 × 900 Pixeln mit maximal 350 KiB als `content/images/<slug>.jpg` ablegen. In `hero` Alt-Text und Bildunterschrift schreiben und `ai_generated` auf `true` setzen.
5. Als Kartenmotiv optional ein WebP mit 800 × 450 Pixeln unter `assets/magazin/` hinterlegen, etwa `"thumbnail": "/assets/magazin/lupe.webp"`. Für Dossiers steuert `cover` in `content/dossiers.json` den Dateinamen ohne Endung.

## English master prompt

Use this KI Fachblatt-specific prompt for new generated covers. The shared screen-print direction carries over from Intelligenz Welt, while this edition uses the five-color palette and one visual device chosen for the story. The blank artwork is the master; add the publication AI disclosure separately as in step 4 above.

```text
Create one full-bleed landscape 16:9 editorial illustration for KI Fachblatt.

ARTICLE: [HEADLINE AND DECK]
CORE IDEA: [CENTRAL MESSAGE]
SUBJECT: [ICONIC SUBJECT]
ACTION: [ACTION]
VIEWPOINT: [CAMERA ANGLE]
CI COLOR: [ONE OF THE FIVE HEX COLORS, SELECTED FOR THE STORY AND VARIED ACROSS THE BATCH]
VISUAL DEVICE: [SELECT ONE EFFECT]

Choose one visual metaphor that communicates the central idea of the article.

Use a single saturated background color, warm ivory highlights and deep carbon black shadows.
Rotate the five CI colors across adjacent covers. Avoid clusters of coral and orange covers;
neither is the default.

Precise photographic cutouts, vintage screen-print aesthetics, fine halftone texture,
restrained analog paper grain and dramatic editorial cropping.

Possible visual devices: optical magnification, cast shadows, concentric waves, paper folding,
exploded views, double exposure, negative space, motion trails, engraving or glitch.

Use exactly one visual device per illustration.

Keep the subject recognizable at thumbnail size. Maintain a strong silhouette and generous
negative space. Keep essential details in the central 70%.

No typography, letters, logos, watermarks, borders, gradients, UI elements or decorative
clutter.

Return the finished illustration only.
```
