"""Shared publication footer. Generated for all magazine pages."""
import re
from pathlib import Path

PATTERN = re.compile(r'<footer (?:class="kfbf"|class="publisher" data-kfbf)[^>]*>.*?</footer>', re.S)
GOOGLE_FAVORITES = "https://www.google.com/preferences/favorites?q=kifachblatt.de"
FAVORITES_DE = '<a class="pub-favorites" href="%s" rel="noreferrer" lang="de">Zu Google-Favoriten hinzufügen</a>' % GOOGLE_FAVORITES
FAVORITES_EN = '<a class="pub-favorites" href="%s" rel="noreferrer" lang="en">Add to Google favorites</a>' % GOOGLE_FAVORITES


def render(favorites=FAVORITES_DE):
    return '''<footer class="publisher" data-kfbf id="verlag" data-portrait-footer-done>
<div class="dispatch"><div class="wrap"><div><strong>Das Fachblatt im Postfach</strong>
<p>Der tägliche KI-Bericht und auf Wunsch der Wochenrückblick. Kostenlos per E-Mail.</p></div>
<a href="/newsletter">Zum Newsletter <span aria-hidden="true">↗</span></a></div></div>
<div class="wrap">
<div class="pub-grid"><div class="pub-intro">
<a href="/" class="pub-logo"><img src="/assets/logo-mark-white.svg" width="46" height="46" alt="">KI Fachblatt</a>
<p>Einordnen statt Hype.<br>Ein deutschsprachiges Fachmagazin über künstliche Intelligenz.</p>
@@FAVORITES@@
<div class="ink-strip" aria-hidden="true"></div></div>
<nav aria-label="Magazin im Footer"><h2>Magazin</h2>
<a href="/#archiv">Alle Beiträge</a><a href="/news/">KI-News</a><a href="/themen">Dossiers</a>
<a href="/berichte">KI-Tagesbericht</a><a href="/glossar">Glossar</a><a href="/lernpfade">Lernpfade</a>
<a href="/llm-kostenrechner">Kostenrechner</a></nav>
<nav aria-label="Fachwissen"><h2>Verzeichnis</h2>
<a href="/modell-atlas">Modell-Atlas</a><a href="/ki-modelle">KI-Modelle</a><a href="/unternehmen">Unternehmen</a>
<a href="/benchmarks">Benchmarks</a><a href="/feed.xml">RSS-Feed</a><a href="/api/">API-Dokumentation</a><a href="/llms.txt">llms.txt</a></nav>
<nav aria-label="Verlag"><h2>Verlag</h2>
<a href="/ueber">Über das Magazin</a><a href="/redakteur/">Redaktion &amp; Mitwirken</a>
<a href="/redaktion">Grundsätze</a><a href="/quellen">Quellen</a><a href="/korrekturen">Korrekturen</a>
<a href="/transparenz">KI-Transparenz</a><a href="/werben">Werben &amp; Kooperationen</a></nav></div>
<div class="pub-legal"><a href="/impressum">Impressum</a><a href="/datenschutz">Datenschutz</a>
<a href="/werbung">Werbung &amp; Affiliate</a><a href="/cookies">Cookies</a>
<button type="button" class="kfb-consent-open" data-kfb-consent-open>Datenschutzeinstellungen</button>
<span id="kfb-consent-status" class="kfb-sr" role="status"></span></div>
<p class="pub-note">Beiträge entstehen mit KI-Unterstützung. Preise, Versionen und Rechtslage können sich ändern. Prüfe wichtige Angaben bei der Quelle.</p>
<p class="pub-copy">© 2026–2027 KI Fachblatt Verlagsgruppe, ein Teil der Gogure Interactive Media</p></div>
<div class="pub-type" aria-hidden="true"></div></footer>'''.replace('@@FAVORITES@@', favorites)


def replace(text):
    return PATTERN.sub(lambda _: render(), text, count=1)


def main(root='.'):
    for path in Path(root).rglob('*.html'):
        if path.relative_to(root).parts[0] in ('content','tools','docs','tests'):
            continue
        old = path.read_text(encoding='utf8')
        fav = FAVORITES_EN if path.relative_to(root).parts[0] == 'en' else FAVORITES_DE
        new = PATTERN.sub(lambda _: render(fav), old, count=1)
        if old != new:
            path.write_bytes(new.encode('utf8'))


if __name__ == '__main__':
    import sys
    main(*sys.argv[1:])
