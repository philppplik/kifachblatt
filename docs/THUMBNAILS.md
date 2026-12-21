# KI Fachblatt · Bildserie in fünf Farben

Für die tägliche Produktion eine Kernaussage, eine Bildidee und eine der fünf Farben auswählen. Ein Bild der Serie als Referenz für Licht, Papierstruktur und Kontrast mitgeben. Den folgenden Prompt zusammen mit dem Titel und dem Vorspann verwenden.

## Kopiervorlage

> Gestalte ein einzelnes randloses 16:9-Aufmacherbild für das KI Fachblatt. Thema ist [TITEL UND VORSPANN]. Verdichte die zentrale Aussage zu einem konkreten Bild, das man ohne Überschrift versteht. Zeige [HAUPTMOTIV] im Moment [HANDLUNG] aus [PERSPEKTIVE]. Als visuelles Verfahren dient [EFFEKT]. Nutze genau einen Effekt, dessen Form etwas über den Inhalt erzählt.
>
> Verwende die Druckästhetik der Referenz. Eine satte, flächige Hintergrundfarbe [FARBE UND HEXCODE] trifft auf warmes Elfenbein und tiefes Rußschwarz. Fotografisch präzise Freisteller, markante Schatten, feines Halbtonraster, dezente Papierstruktur und analoge Druckkörnung. Monumentale Nahaufnahme mit klarer Silhouette. Halte den entscheidenden Teil im mittleren Bereich von 70 Prozent. Lass an einer Seite freie Farbfläche. Bei 180 Pixeln Breite muss die Bildidee erkennbar bleiben.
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
2. Wähle die klarste Idee und setze sie in den Prompt ein. Variiere neben den Beispielen etwa mit Papierschnitt, Negativraum, Doppelbelichtung, Prägung oder Spiegelung. Ein Glitch eignet sich für Datenverlust oder Signalfehler. Vermeide Wiederholungen benachbarter Farben und Motive auf der Startseite.
3. Überprüfe Silhouette, Beschnitt und kleine Details in der Ausgabe. Farbwerte in der Bildgenerierung sind Zielwerte. Die verbindlichen Farben für Text und Flächen liegen in `assets/magazin/site.css`.
4. Sichere eine unbeschriftete Arbeitsfassung. Für den Artikel die Kennzeichnung „KI-generiert“ nach dem Rendern unten rechts ergänzen. JPEG in 1600 × 900 Pixeln mit maximal 350 KiB als `content/images/<slug>.jpg` ablegen. In `hero` Alt-Text und Bildunterschrift schreiben und `ai_generated` auf `true` setzen.
5. Als Kartenmotiv optional ein WebP mit 800 × 450 Pixeln unter `assets/magazin/` hinterlegen, etwa `"thumbnail": "/assets/magazin/lupe.webp"`. Für Dossiers steuert `cover` in `content/dossiers.json` den Dateinamen ohne Endung.

## English master prompt

Create one full-bleed landscape 16:9 editorial illustration for KI Fachblatt. Read [ARTICLE HEADLINE AND DECK]. Convey [ONE CORE IDEA] by showing [ONE ICONIC SUBJECT] in [ACTION] from [VIEWPOINT]. Use exactly one visual device, [DEVICE], to express that meaning. Choose a single flat field of [CI COLOUR AND HEX VALUE] with warm ivory paper highlights and deep carbon black shadows. Match the reference’s precise photographic cutout, fine halftone screen print, restrained paper grain and dramatic crop. Make the subject legible at 180 pixels wide. Keep its essential part inside the central 70 percent, with deliberate negative space. No glitch unless explicitly chosen. No text, numbers, labels, logos, borders, watermarks, gradients, UI or unrelated decorative elements. Return the artwork alone.
