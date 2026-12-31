#!/usr/bin/env python3
"""Zwei Uebersichtsseiten fuer Modell-Suchanfragen, aus den Portraet-Daten erzeugt.

/neue-ki-modelle  Die juengsten Veroeffentlichungen (Datum, Anbieter, Lizenz, Quelle).
/lokale-ki-modelle  Modelle mit herunterladbaren Gewichten (Lizenz, Zugang, Hinweise).

Beide Seiten sind reine Ableitungen aus content/portraits.json, damit sie bei jedem
Build den aktuellen Stand zeigen und keine zweite Datenquelle gepflegt werden muss.
Keine erfundenen Werte: jede Zeile nennt nur Felder, die im Portraet belegt sind.

Aufruf: python3 tools/model_hubs.py   (stdlib, kein Netz)
Laeuft nach tools/portraits.py, weil die Seiten dessen Shell und CSS-Variablen nutzen.
"""
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://kifachblatt.de'
E = lambda s: html.escape(str(s), quote=True)
MONTHS = ['', 'Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August',
          'September', 'Oktober', 'November', 'Dezember']


def fmt_dot(iso):
    y, m, d = str(iso).split('-')
    return '%d.%d.%s' % (int(d), int(m), y)


def fmt_de(iso):
    y, m, d = str(iso).split('-')
    return '%d. %s %s' % (int(d), MONTHS[int(m)], y)


def short(text, limit=120):
    """Erster Satz eines Quellentexts, hart gekuerzt, ohne Aussage zu veraendern."""
    text = re.sub(r'\s+', ' ', (text or '').strip())
    cut = re.split(r'(?<=[.;:])\s', text, maxsplit=1)[0]
    if len(cut) > limit:
        cut = cut[:limit].rsplit(' ', 1)[0] + ' …'
    return cut


def load():
    data = json.loads((ROOT / 'content/portraits.json').read_text())
    cfg_path = ROOT / 'content/model-hubs.json'
    cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
    return data, cfg


# ---------------------------------------------------------------- Auswahlregeln

NC = re.compile(r'non-?commercial|nichtkommerziell|nur nichtkommerziell|cc by-nc|'
                r'research license|nicht für kommerzielle|nicht fuer kommerzielle', re.I)
# Eigene Lizenz des Anbieters: hat Vorrang vor "Apache"/"MIT", weil viele Karten beides nennen
# ("eigene Lizenz, kein Apache/MIT" oder "Apache 2.0, Basis unter Qwen Community License").
OWN = re.compile(r'eigene lizenz|eigene [a-z0-9.+-]+-lizenz|eigene meta-lizenz|community license|'
                 r'model license|gemischte komponenten|nicht Apache 2\.0', re.I)
OPEN = re.compile(r'apache|mit\b|cc by 4\.0|cc-by|openmdw|bsd', re.I)
WEIGHTS = re.compile(r'gewichte|checkpoint|safetensors', re.I)
BLOCKED_ACCESS = re.compile(
    r'keine öffentlich|keine offenen gewichte|keine gewichte|keine modellgewichte|nicht verfügbar|nur über die schnittstelle|'
    r'zugangsbeschränkung|zugangsantrag|automatischer freigabe|zugang über ein konto', re.I)
BLOCKED_LICENSE = re.compile(r'keine lizenzangabe|keine lizenz hinterlegt|kein lizenzfeld|proprietär', re.I)


def lic_cat(lic):
    """Grobe Leshilfe, kein Rechtsurteil: nichtkommerziell vor eigener Lizenz vor permissiv."""
    lic = lic or ''
    if NC.search(lic):
        return 'nc'
    if OWN.search(lic):
        return 'community'
    if OPEN.search(lic):
        return 'open'
    return 'community'


def is_local(m, cfg):
    if m['slug'] in set(cfg.get('local_exclude', [])):
        return False
    if m['slug'] in set(cfg.get('local_include', [])):
        return True
    a = m.get('access') or ''
    lic = m.get('license') or ''
    if not WEIGHTS.search(a):
        return False
    if BLOCKED_ACCESS.search(a) or BLOCKED_ACCESS.search(lic) or BLOCKED_LICENSE.search(lic):
        return False
    return True


def company_name(data, slug):
    for c in data['companies']:
        if c['slug'] == slug:
            return c['name']
    return slug


# ---------------------------------------------------------------- Bausteine

def model_cell(m):
    return ('<td data-l="Modell"><b><a href="/ki-modelle/%s">%s</a></b>'
            '<br><small>%s</small></td>' % (E(m['slug']), E(m['name']), E(company_name(DATA, m['company']))))


def date_cell(m):
    p = m.get('published')
    if not p:
        return '<td data-l="Veröffentlicht"><small>nicht erfasst</small></td>'
    return '<td data-l="Veröffentlicht"><time datetime="%s">%s</time></td>' % (E(p), fmt_dot(p))


def license_cell(m, limit=110):
    return '<td data-l="Lizenz"><small>%s</small></td>' % E(short(m.get('license'), limit))


def table(rows, head):
    return ('<div class="hub-tablewrap"><table class="hub-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (''.join('<th scope="col">%s</th>' % h for h in head), ''.join(rows)))


def faq_html(faq):
    return ''.join('<details class="faq"><summary>%s</summary><p>%s</p></details>' % (E(q), E(a)) for q, a in faq)


def page(path, title, desc, body, ld, stand):
    t = (ROOT / 'lokale-modelle.html').read_text()
    rep = lambda pat, val, s: re.sub(pat, lambda m: m.group(1) + val, s, 1, re.S)
    t = re.sub(r'<title>.*?</title>', lambda m: '<title>%s | KI Fachblatt</title>' % E(title), t, 1, re.S)
    t = rep(r'(<meta name="description" content=")[^"]*', E(desc), t)
    t = rep(r'(<link rel="canonical" href=")[^"]*', BASE + path, t)
    t = rep(r'(<meta property="og:title" content=")[^"]*', E(title), t)
    t = rep(r'(<meta property="og:description" content=")[^"]*', E(desc), t)
    t = rep(r'(<meta property="og:url" content=")[^"]*', BASE + path, t)
    t = rep(r'(<meta name="twitter:title" content=")[^"]*', E(title), t) if 'name="twitter:title"' in t else t
    t = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', t, 1, re.S)
    if '/assets/hubs/hubs.css' not in t:
        t = t.replace('</head>', '<link rel="stylesheet" href="/assets/hubs/hubs.css"></head>', 1)
    t = re.sub(r'<main id="main">.*?</main>', lambda m: body, t, 1, re.S)
    (ROOT / (path.strip('/') + '.html')).write_text(t)
    return len(t)


def common_ld(path, title, desc, faq, items, stand):
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": BASE + "/#org", "name": "KI Fachblatt", "url": BASE + "/",
         "logo": {"@type": "ImageObject", "url": BASE + "/assets/logo-512.png"}},
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "KI Fachblatt",
         "inLanguage": "de-DE", "publisher": {"@id": BASE + "/#org"}},
        {"@type": "CollectionPage", "@id": BASE + path, "url": BASE + path, "name": title,
         "description": desc, "inLanguage": "de-DE", "dateModified": stand,
         "isPartOf": {"@id": BASE + "/#site"},
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(items),
                        "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                             "url": BASE + "/ki-modelle/" + s, "name": n}
                                            for i, (s, n) in enumerate(items[:60])]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Start", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "KI-Modelle", "item": BASE + "/ki-modelle"},
            {"@type": "ListItem", "position": 3, "name": title, "item": BASE + path}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
                                             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}


def head_block(kicker, h1, deck, stand):
    return ('<div class="art-head"><div class="kicker">%s</div><h1>%s</h1><p class="deck">%s</p>'
            '<p class="byline"><a rel="author" href="%s/redakteur/philipp-paulik">Philipp Paulik</a>, Redaktion KI Fachblatt'
            ' · mit KI-Unterstützung erstellt, redaktionell verantwortet (<a href="/transparenz">so arbeiten wir</a>)'
            ' · <time datetime="%s">Stand %s</time></p></div>'
            % (E(kicker), E(h1), E(deck), BASE, stand, fmt_de(stand)))


def sources_note():
    return ('<p class="hub-note">Alle Angaben stammen aus den Quellen der jeweiligen Porträtseite, '
            'die dort mit Abrufdatum und Link aufgeführt sind. Anbieterangaben sind keine unabhängigen Messungen. '
            'Diese Übersicht bewertet keine Modelle und stellt keine Rangliste auf.</p>')


# ---------------------------------------------------------------- Seite 1: neue Modelle

def build_new(data, stand):
    dated = [m for m in data['models'] if m.get('published')]
    dated.sort(key=lambda m: m['published'], reverse=True)
    today = date.fromisoformat(stand)
    days30 = [m for m in dated if (today - date.fromisoformat(m['published'])).days <= 30]
    recent = dated[:24]
    top = dated[:5]
    top_txt = ', '.join('%s (%s)' % (m['name'], fmt_dot(m['published'])) for m in top[:3])
    vendors = {}
    for m in days30:
        vendors[m['company']] = vendors.get(m['company'], 0) + 1
    top_vendors = sorted(vendors.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    vendor_txt = ', '.join('%s: %d' % (company_name(data, s), n) for s, n in top_vendors) or 'keine Schwerpunkte'

    rows = ''.join('<tr>%s%s%s</tr>' % (model_cell(m), date_cell(m), license_cell(m)) for m in recent)
    tbl = table(rows, ['Modell', 'Veröffentlicht', 'Lizenz'])

    # Monate: die sechs juengsten Monate ohne die bereits oben gezeigten Modelle
    shown = {m['slug'] for m in recent}
    by_month = {}
    for m in dated:
        if m['slug'] in shown:
            continue
        by_month.setdefault(m['published'][:7], []).append(m)
    months = sorted(by_month)[::-1][:6]
    month_blocks = ''
    for key in months:
        y, mo = key.split('-')
        items = by_month[key]
        mrows = ''.join('<tr>%s%s%s</tr>' % (model_cell(m), date_cell(m), license_cell(m)) for m in items[:40])
        month_blocks += ('<details class="hub-month"><summary>%s %s <small>(%d)</small></summary>%s</details>'
                         % (MONTHS[int(mo)], y, len(items), table(mrows, ['Modell', 'Veröffentlicht', 'Lizenz'])))

    faq = [
        ('Welche neuen KI-Modelle gibt es gerade?',
         'Die jüngsten Einträge im Verzeichnis sind %s. Insgesamt sind %d Modelle mit einem Veröffentlichungsdatum '
         'in den letzten 30 Tagen erfasst (Stand %s). Jede Zeile führt zum Porträt mit Zugang, Lizenz und Grenzen.'
         % (top_txt, len(days30), fmt_de(stand))),
        ('Wie aktuell ist diese Übersicht?',
         'Die Seite wird bei jedem Build aus den Porträts neu erzeugt, zuletzt am %s. Das Datum je Modell stammt aus '
         'der Veröffentlichung, die im Porträt belegt ist; das Prüfdatum der Quellen steht auf der Porträtseite.'
         % fmt_de(stand)),
        ('Warum fehlen manche neuen Modelle?',
         'Aufgenommen wird nur, was ein Porträt mit belastbaren Quellen hat. Ankündigungen ohne prüfbare Quelle, '
         'Gerüchte und Modelle, deren Angaben sich widersprechen, bleiben draußen. Diese Liste ist deshalb keine '
         'vollständige Marktübersicht, sondern der redaktionell geprüfte Ausschnitt.'),
        ('Sind neue Modelle automatisch besser?',
         'Nein. Neue Versionen bringen oft mehr Kontext, andere Preise oder neue Modalitäten, aber viele Zahlen sind '
         'Herstellerangaben ohne unabhängige Prüfung. Für eine Entscheidung zählen Aufgabe, Lizenz, Kosten und eigene '
         'Tests mehr als das Veröffentlichungsdatum.'),
        ('Welche neuen Modelle laufen lokal?',
         'Modelle mit herunterladbaren Gewichten stehen in der Übersicht <a href="/lokale-ki-modelle">Lokale KI-Modelle</a>. '
         'Dort sind Lizenz, Zugang und Hinweise zum Betrieb je Modell aufgeführt.'),
        ('Wo finde ich alle Modelle?',
         'Das vollständige Verzeichnis steht unter <a href="/ki-modelle">KI-Modelle im Portrait</a>, mit Filter nach '
         'Anbieter und Suche. Unternehmensseiten stehen unter <a href="/unternehmen">Unternehmen im Portrait</a>.'),
    ]

    body = ('<main id="main"><div class="wrap hub">%s'
            '<section class="hub-answer" aria-labelledby="kurz"><h2 id="kurz">Kurz gesagt</h2><p>'
            'Im Verzeichnis stehen <b>%d Modelle</b>, davon <b>%d</b> mit einem Veröffentlichungsdatum in den letzten 30 Tagen. '
            'Die jüngsten sind <b>%s</b>. Zuletzt am häufigsten vertreten: %s. Jeder Eintrag führt zum Porträt mit Zugang, '
            'Lizenz und Grenzen.</p></section>'
            '<nav class="hub-toc" aria-label="Inhalt"><a href="#neu">Die letzten 30 Tage</a><a href="#monate">Nach Monat</a>'
            '<a href="#methode">Wie die Liste entsteht</a><a href="#einordnen">Modelle einordnen</a>'
            '<a href="#lokal">Lokal testen</a><a href="#faq">Häufige Fragen</a></nav>'
            '<section id="neu"><h2>Die letzten 30 Tage</h2>%s%s</section>'
            '<section id="monate"><h2>Frühere Neuerscheinungen nach Monat</h2>%s</section>'
            '<section id="methode"><h2>Wie diese Liste entsteht</h2>'
            '<p>Grundlage sind die Modellporträts des KI Fachblatts. Aufgenommen wird ein Modell, sobald ein Porträt mit '
            'Primärquellen vorliegt: Modellkarte, Repository, Anbieterdokumentation. Das Datum ist die Veröffentlichung, '
            'die diese Quellen belegen, nicht der Tag der Berichterstattung. Sortiert wird nach Datum, nicht nach Bedeutung.</p>'
            '<p>Die Übersicht ersetzt keine Marktbeobachtung: Große Anbieter veröffentlichen mehr Modelle als kleine '
            'Forschungsteams, und nicht jede Veröffentlichung bekommt hier ein Porträt. Was fehlt, ist deshalb keine '
            'Aussage über das Modell.</p></section>'
            '<section id="einordnen"><h2>Neue Modelle einordnen: fünf Prüfungen</h2>'
            '<ol class="hub-list"><li><b>Zugang.</b> Offene Gewichte zum Download oder nur eine API? Das entscheidet über '
            'Kosten, Datenschutz und Abhängigkeit.</li>'
            '<li><b>Lizenz.</b> Apache 2.0 und MIT erlauben kommerzielle Nutzung meist ohne Zusatzbedingungen. '
            'Community- und Forschungs­lizenzen schränken ein, oft auf nichtkommerzielle Nutzung.</li>'
            '<li><b>Belege.</b> Benchmarkzahlen in Modellkarten sind Herstellerangaben. Unabhängige Auswertungen '
            'erscheinen später, wenn überhaupt.</li>'
            '<li><b>Reife.</b> Preview, Beta oder allgemein verfügbar? Preise und Limits ändern sich in den ersten Wochen.</li>'
            '<li><b>Aufgabe.</b> Ein Spitzenwert im Benchmark sagt wenig über den eigenen Anwendungsfall. Kleine Tests '
            'mit eigenen Daten sind aussagekräftiger.</li></ol></section>'
            '<section id="lokal"><h2>Neue Modelle lokal ausprobieren</h2>'
            '<p>Viele Neuerscheinungen sind offene Gewichte. Welche Modelle sich lokal betreiben lassen und welche Lizenz '
            'gilt, steht in <a href="/lokale-ki-modelle">Lokale KI-Modelle</a>. Wie Quantisierung und Speicherbedarf '
            'zusammenhängen, erklärt <a href="/lfm">LFM lokal ausführen</a>; der Rechner auf Intelligenz Welt schätzt den '
            'Speicherbedarf für eigene Hardware: <a href="https://intelligenz-welt.de/werkzeuge/lokale-ki-rechner/" '
            'rel="noopener">Lokale-KI-Rechner</a>.</p></section>'
            '<section id="faq"><h2>Häufige Fragen</h2>%s</section>'
            '<section id="stand">%s</section></div></main>'
            % (head_block('Modelle · Übersicht', 'Neue KI-Modelle: was zuletzt erschienen ist',
                          'Jede Woche erscheinen neue Sprach-, Bild-, Audio- und Robotermodelle. Diese Übersicht sammelt '
                          'die zuletzt veröffentlichten Modelle aus dem Verzeichnis, mit Datum, Anbieter, Lizenz und Quelle.',
                          stand),
               len(data['models']), len(days30), top_txt, vendor_txt, tbl,
               '<p class="hub-note">%d Modelle aus den letzten 30 Tagen. Ältere Einträge stehen nach Monat gruppiert.</p>' % len(days30),
               month_blocks or '<p class="hub-note">Keine weiteren Monate erfasst.</p>',
               faq_html(faq), sources_note()))

    title = 'Neue KI-Modelle: die jüngsten Veröffentlichungen im Überblick'
    desc = ('Welche KI-Modelle sind neu? %d Modelle aus den letzten 30 Tagen im KI-Fachblatt-Verzeichnis, mit Datum, '
            'Anbieter, Lizenz und Quelle. Stand %s.' % (len(days30), fmt_de(stand)))
    items = [(m['slug'], m['name']) for m in recent]
    n = page('/neue-ki-modelle', title, desc, body, common_ld('/neue-ki-modelle', title, desc, faq, items, stand), stand)
    return {'path': '/neue-ki-modelle', 'title': title, 'desc': desc, 'n': n, 'count': len(days30)}


# ---------------------------------------------------------------- Seite 2: lokale Modelle

def build_local(data, stand):
    local = [m for m in data['models'] if is_local(m, CFG) and m.get('published')]
    local.sort(key=lambda m: m['published'], reverse=True)
    cats = {'open': [], 'community': [], 'nc': []}
    for m in local:
        cats[lic_cat(m.get('license'))].append(m)
    label = {'open': 'offene Lizenz', 'community': 'eigene Lizenz', 'nc': 'nichtkommerziell'}
    top = ', '.join(m['name'] for m in local[:3])

    rows = []
    for m in local:
        c = lic_cat(m.get('license'))
        rows.append('<tr>%s%s<td data-l="Lizenz-Typ"><span class="hub-badge hub-%s">%s</span></td>%s</tr>'
                    % (model_cell(m), date_cell(m), c, label[c], license_cell(m)))
    tbl = table(rows, ['Modell', 'Veröffentlicht', 'Lizenz-Typ', 'Lizenz'])

    faq = [
        ('Welche KI-Modelle laufen lokal?',
         'Von den %d porträtierten Modellen erfüllen %d die Bedingung dieser Seite: Die Gewichte sind herunterladbar '
         'und das Modell lässt sich auf eigener Hardware betreiben (Stand %s). Die jüngsten sind %s. Die Lizenz steht '
         'in jeder Zeile, der vollständige Lizenztext im Porträt.' % (len(data['models']), len(local), fmt_de(stand), top)),
        ('Was bedeutet "offene Gewichte"?',
         'Die Dateien mit den trainierten Gewichten liegen zum Download bereit, meist auf Hugging Face oder ModelScope. '
         'Man kann das Modell dann selbst betreiben, ohne die API des Anbieters. Offene Gewichte bedeuten nicht '
         'automatisch eine freie Lizenz: Nutzungsumfang und Kommerzialisierung regelt der Lizenztext.'),
        ('Reicht eine offene Lizenz für kommerziellen Einsatz?',
         'Nicht immer. Apache 2.0 und MIT erlauben kommerzielle Nutzung in der Regel ohne Zusatzbedingungen. Eigene '
         'Community-Lizenzen enthalten oft Zusätze, etwa Namensnennung, Nutzungsgrenzen oder Tantiemen ab einer '
         'Größenordnung. Bei nichtkommerziellen Lizenzen ist ein Einsatz im Unternehmen ausgeschlossen. Der '
         'Lizenztext des konkreten Checkpoints gilt, nicht die Lizenz einer ähnlichen Modellversion.'),
        ('Wie viel Speicher braucht ein lokales Modell?',
         'Das hängt von der Zahl der Parameter und vom Speicherformat ab. Faustregel: Gewichte plus Zwischenspeicher für '
         'den Kontext plus Laufzeit-Overhead. Eine 4-Bit-Fassung braucht grob ein Viertel des Speichers der '
         '16-Bit-Fassung. Der <a href="https://intelligenz-welt.de/werkzeuge/lokale-ki-rechner/" rel="noopener">'
         'Lokale-KI-Rechner</a> schätzt den Bedarf; die Annahmen stehen dort offen.'),
        ('Welche Modelle sind nicht lokal verfügbar?',
         'Modelle, die nur über eine API oder Konsole zugänglich sind, und Modelle, deren Lizenz den Download '
         'ausschließt. Sie stehen im vollständigen Verzeichnis unter <a href="/ki-modelle">KI-Modelle</a> mit dem '
         'Vermerk zum Zugang.'),
        ('Warum steht ein Modell hier, obwohl der Download eine Zustimmung verlangt?',
         'Ein Zustimmungs- oder Freigabeschritt vor dem Download ändert nichts daran, dass die Gewichte lokal laufen. '
         'Ausgeschlossen sind nur Modelle, deren Anbieter keine Gewichte herausgibt oder die eine manuelle Freigabe '
         'verlangt, die im Porträt als solche dokumentiert ist.'),
    ]

    cat_rows = ''.join('<tr><td data-l="Lizenz-Typ"><span class="hub-badge hub-%s">%s</span></td><td data-l="Anzahl">%d</td>'
                       '<td data-l="Bedeutung">%s</td></tr>'
                       % (k, label[k], len(cats[k]),
                          {'open': 'Apache 2.0, MIT oder CC BY: kommerzielle Nutzung meist erlaubt, Bedingungen prüfen.',
                           'community': 'Eigene Lizenz des Anbieters: Zusätze zu Namensnennung, Nutzungsumfang oder Vergütung möglich.',
                           'nc': 'Nur nichtkommerzielle oder Forschungsnutzung: Einsatz im Unternehmen ausgeschlossen.'}[k])
                       for k in ('open', 'community', 'nc'))

    body = ('<main id="main"><div class="wrap hub">%s'
            '<section class="hub-answer" aria-labelledby="kurz"><h2 id="kurz">Kurz gesagt</h2><p>'
            'Lokal heißt: Die Gewichte liegen zum Download bereit und laufen auf eigener Hardware, ohne Anbieter-API. '
            'Auf <b>%d von %d</b> porträtierten Modellen trifft das zu: <b>%d</b> unter einer offenen Lizenz, '
            '<b>%d</b> unter einer eigenen Community-Lizenz und <b>%d</b> nur für nichtkommerzielle Nutzung. '
            'Die jüngsten sind %s.</p></section>'
            '<nav class="hub-toc" aria-label="Inhalt"><a href="#liste">Liste</a><a href="#definition">Was lokal heißt</a>'
            '<a href="#lizenzen">Lizenzen</a><a href="#speicher">Speicher und Quantisierung</a>'
            '<a href="#faq">Häufige Fragen</a></nav>'
            '<section id="liste"><h2>Modelle mit herunterladbaren Gewichten</h2>%s'
            '<p class="hub-note">Sortiert nach Veröffentlichungsdatum. Die Lizenz ist auf den ersten Satz gekürzt, '
            'maßgeblich ist der Lizenztext, der im Porträt verlinkt ist.</p></section>'
            '<section id="definition"><h2>Was hier als lokal gilt</h2>'
            '<p>Aufgenommen ist ein Modell, wenn das Porträt belegt, dass Gewichte zum Download bereitstehen und sich '
            'das Modell ohne die API des Anbieters betreiben lässt. Nicht aufgenommen sind Modelle, die nur über eine '
            'Konsole oder Schnittstelle zugänglich sind, Modelle ohne Lizenzangabe und Modelle, deren Anbieter keine '
            'Gewichte herausgibt. Ein Zustimmungsschritt vor dem Download ist kein Ausschlusskriterium, eine manuelle '
            'Freigabe durch den Anbieter schon.</p>'
            '<p>Die Liste sagt nichts über Qualität. Ein Modell, das lokal läuft, ist nicht besser als ein gehostetes. '
            'Sie sagt auch nichts über den Speicherbedarf: Ein 500-Milliarden-Modell mit offenen Gewichten läuft '
            'theoretisch lokal und praktisch auf keiner einzelnen Grafikkarte.</p></section>'
            '<section id="lizenzen"><h2>Drei Lizenzklassen, drei Folgen für den Einsatz</h2>%s'
            '<p class="hub-note">Die Einordnung folgt dem Lizenztext im Porträt. Sie ist eine Lesehilfe, keine '
            'Rechtsberatung.</p></section>'
            '<section id="speicher"><h2>Speicher, Quantisierung und Betrieb</h2>'
            '<p>Ein Modell mit 8 Milliarden Parametern belegt in 16 Bit rund 16 Gigabyte, in 4 Bit grob ein Viertel davon. '
            'Dazu kommen Zwischenspeicher für den Kontext und der Overhead der Laufzeitumgebung. Kleine Modelle laufen '
            'auf einem Laptop, mittlere auf einer einzelnen Grafikkarte, große nur verteilt. Welches Format welche Folge '
            'hat, erklärt <a href="/lfm">LFM lokal ausführen</a>; den Speicherbedarf für ein Gerät schätzt der '
            '<a href="https://intelligenz-welt.de/werkzeuge/lokale-ki-rechner/" rel="noopener">Lokale-KI-Rechner</a>. '
            'Ob sich der eigene Betrieb überhaupt lohnt, wägt <a href="/lokale-modelle">Lokale Modelle: Wann sich der '
            'eigene Rechner lohnt</a> ab.</p></section>'
            '<section id="faq"><h2>Häufige Fragen</h2>%s</section>'
            '<section id="stand">%s</section></div></main>'
            % (head_block('Modelle · Lokal betreiben',
                          'Lokale KI-Modelle: welche Modelle du selbst betreiben kannst',
                          'Offene Gewichte, eigene Hardware, keine API: Diese Übersicht listet die Modelle im Verzeichnis, '
                          'bei denen das laut Quellen zutrifft, mit Lizenz und Zugang.', stand),
               len(local), len(data['models']), len(cats['open']), len(cats['community']), len(cats['nc']), top,
               tbl, table(cat_rows, ['Lizenz-Typ', 'Modelle', 'Bedeutung']), faq_html(faq), sources_note()))

    title = 'Lokale KI-Modelle: offene Gewichte, Lizenzen und Voraussetzungen'
    desc = ('Welche KI-Modelle laufen lokal? %d Modelle mit herunterladbaren Gewichten im Verzeichnis, mit Lizenz, '
            'Zugang und Quelle. Stand %s.' % (len(local), fmt_de(stand)))
    items = [(m['slug'], m['name']) for m in local]
    n = page('/lokale-ki-modelle', title, desc, body, common_ld('/lokale-ki-modelle', title, desc, faq, items, stand), stand)
    return {'path': '/lokale-ki-modelle', 'title': title, 'desc': desc, 'n': n, 'count': len(local)}


# ---------------------------------------------------------------- Integration

def integrate(pages, stand):
    """Sitemap, Suchindex, llms.txt und die Verzeichnisseite nachziehen (idempotent)."""
    sp = ROOT / 'sitemap.xml'
    if sp.exists():
        sm = sp.read_text()
        for p in pages:
            sm = re.sub(r'<url><loc>' + re.escape(BASE) + re.escape(p['path']) + r'</loc>.*?</url>\n?', '', sm, flags=re.S)
        if '</urlset>' not in sm:  # defekte Vorstufe nicht weiterreichen
            sm = sm.rstrip('\n') + '\n</urlset>\n'
        entries = ''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (BASE, p['path'], stand) for p in pages)
        sm = sm.replace('</urlset>', entries + '</urlset>', 1)
        assert sm.rstrip().endswith('</urlset>') and all(p['path'] in sm for p in pages)
        sp.write_text(sm)
    ip = ROOT / 'search-index.json'
    if ip.exists():
        pl = json.loads(ip.read_text())
        paths = {p['path'] for p in pages}
        pl['docs'] = [x for x in pl['docs'] if x.get('u') not in paths]
        pl['docs'] += [{'t': p['title'], 'u': p['path'], 'k': 'Modelle', 'd': p['desc'], 'g': p['title'] + ' KI Modelle Übersicht',
                        'x': p['desc'], 'ts': 0, 'dt': fmt_dot(stand)} for p in pages]
        ip.write_text(json.dumps(pl, ensure_ascii=False, separators=(',', ':')))
    lp = ROOT / 'llms.txt'
    if lp.exists():
        ll = lp.read_text()
        block = ('<!--HUBS-->\n## Modell-Übersichten\n\n'
                 + '\n'.join('- [%s](%s%s): %s' % (p['title'], BASE, p['path'], p['desc']) for p in pages)
                 + '\n<!--/HUBS-->')
        if '<!--HUBS-->' in ll:
            ll = re.sub(r'<!--HUBS-->.*?<!--/HUBS-->', lambda m: block, ll, flags=re.S)
        else:
            ll = ll.replace('## Beiträge\n\n', block + '\n\n## Beiträge\n\n', 1)
        lp.write_text(ll)
    # Startseite: die beiden Uebersichten neben dem Portrait-Verzeichnis verlinken
    hp = ROOT / 'index.html'
    if hp.exists():
        h = hp.read_text()
        link = ('<p class="p-source hub-home"><a href="/neue-ki-modelle">Neue KI-Modelle im Überblick</a> · '
                '<a href="/lokale-ki-modelle">Lokale KI-Modelle mit offenen Gewichten</a></p>')
        h = re.sub(r'<p class="p-source hub-home">.*?</p>', '', h, flags=re.S)
        if 'hub-home' not in h:
            h = re.sub(r'(<section[^>]*id="portrait-verzeichnis".*?</nav>)', lambda m: m.group(1) + link, h, count=1, flags=re.S)
        hp.write_text(h)

    # Verzeichnisseite /ki-modelle: Kurzantwort und Verweise auf die beiden Uebersichten
    kp = ROOT / 'ki-modelle.html'
    if kp.exists():
        t = kp.read_text()
        block = ('<p class="hub-jump" id="hub-jump"><b>%d Modelle von %d Anbietern</b>, jedes mit Quelle, Zugang und '
                 'Grenzen. Übersichten: <a href="/neue-ki-modelle">Neue KI-Modelle</a> · '
                 '<a href="/lokale-ki-modelle">Lokale KI-Modelle</a> · <a href="/unternehmen">Unternehmen</a>.</p>'
                 % (len(DATA['models']), len(DATA['companies'])))
        t = re.sub(r'<p class="hub-jump".*?</p>\n?', '', t, flags=re.S)
        m = re.search(r'<nav class="p-tabs"[^>]*>.*?</nav>', t, flags=re.S)
        if m:
            t = t[:m.end()] + block + t[m.end():]
        else:
            t = re.sub(r'(<p class="p-lead">.*?</p>)', lambda mm: mm.group(1) + block, t, count=1, flags=re.S)
        kp.write_text(t)


DATA, CFG = load()
STAND = (CFG.get('stand') or DATA.get('reviewed') or '2026-12-31')


def main():
    pages = [build_new(DATA, STAND), build_local(DATA, STAND)]
    integrate(pages, STAND)
    for p in pages:
        print('%s: %d Modelle, %d Bytes' % (p['path'], p['count'], p['n']))
    return pages


if __name__ == '__main__':
    main()
