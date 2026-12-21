"""Editorial layouts applied after the individual static generators."""
import re

NEWSLETTER = '''<div class="wrap letters">
<header class="edition-head">
<div><div class="cap">Newsletter · Kostenfrei</div>
<h1>Das Fachblatt <br>im Postfach</h1>
<p>Welche KI-Nachrichten zählen heute? Was bleibt am Ende der Woche? Lies den Tagesbericht als PDF und hol dir auf Wunsch den Wochenrückblick dazu.</p>
<a class="edition-link" href="/tagesbericht-anmelden">Kostenlos anmelden <span aria-hidden="true">→</span></a></div>
<img src="/assets/magazin/brief.webp" width="800" height="450" alt="Ein Papierflieger aus Zeitungspapier zieht eine Schleife." fetchpriority="high"></header>
<section class="editions" aria-label="Ausgaben">
<article><img src="/assets/magazin/zeitung.webp" width="800" height="450" alt="" loading="lazy">
<div><span class="cap">Täglich · PDF</span><h2>KI-Tagesbericht</h2>
<p>Die wichtigsten Meldungen des Tages mit Quellen und Einordnung. Als PDF zum Lesen, Teilen und Archivieren.</p>
<a href="/berichte">Zum Tagesbericht <span aria-hidden="true">→</span></a></div></article>
<article><img src="/assets/magazin/klang.webp" width="800" height="450" alt="" loading="lazy">
<div><span class="cap">Wöchentlich · Optional</span><h2>Wochenrückblick</h2>
<p>Welche Modelle, Studien und Debatten haben die Woche geprägt? Wähle den Rückblick bei der Anmeldung zusätzlich aus.</p>
<a href="/tagesbericht-anmelden#lw-form">Zur Auswahl <span aria-hidden="true">→</span></a></div></article></section>
<section class="letter-info"><div><span class="cap">Versand</span><h2>Gut zu wissen</h2></div>
<div><details open><summary>Wie melde ich mich an?</summary>
<p>Gib auf der <a href="/tagesbericht-anmelden">Anmeldeseite</a> deine E-Mail-Adresse an. Bestätige deine Auswahl über den Link in der Bestätigungsmail.</p></details>
<details><summary>Wie melde ich mich wieder ab?</summary><p>In jeder Ausgabe findest du einen Abmeldelink. Den Wochenrückblick kannst du separat abbestellen.</p></details>
<details><summary>Was passiert mit meinen Daten?</summary><p>Die <a href="/datenschutz#tagesbericht-anmeldung">Datenschutzerklärung</a> erläutert den Versand, die Speicherung und deine Rechte.</p></details></div></section>
</div>'''

ATLAS = '''<header class="edition-head">
<div><div class="cap">KI-Datenbank · Prototyp</div><h1>Modell-Atlas</h1>
<p>Vergleiche Preise, Kontextfenster und Zugangsarten. In den Modellprofilen findest du Lizenzen, Benchmark-Quellen und Angaben zum Datenschutz.</p>
<a class="edition-link" href="#vergleich">Modelle vergleichen <span aria-hidden="true">↓</span></a></div>
<img src="/assets/magazin/welt.webp" width="800" height="450" alt="Eine Himmelskugel mit feinen Umlaufbahnen." fetchpriority="high"></header>'''


def install(text, path):
    if path == 'newsletter.html':
        text = re.sub(r'(<main id="main">(?:<div data-ad-slot="top"></div>)?).*?((?:<div data-ad-slot="bottom"></div>)?</main>)',
                      lambda m:m[1]+NEWSLETTER+m[2],text,count=1,flags=re.S)
        text = re.sub(r'<div class="dispatch">.*?</div></div>\s*','',text,count=1,flags=re.S)
    elif path == 'modell-atlas.html':
        text = re.sub(r'(<div class="wrap modell-atlas">).*?(?=<div class="ma-kpis">)',
                      lambda m:m[1]+ATLAS,text,count=1,flags=re.S)
        if 'id="vergleich"' not in text:
            text = text.replace('<div class="ma-filter">','<h2 id="vergleich">Modelle im Vergleich</h2><div class="ma-filter">',1)
    if path in ('newsletter.html','modell-atlas.html'):
        image = 'brief' if path=='newsletter.html' else 'welt'
        text = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]+',
                      lambda m:m[1]+'https://kifachblatt.de/assets/magazin/'+image+'.jpg',text)
    return text
