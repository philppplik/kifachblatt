#!/usr/bin/env python3
"""Schwerpunkt KI 2027: rendert die Seiten und zieht Sitemap- und Suchindex-Eintraege nach.
Idempotent. Nach dem normalen Build ausfuehren: python3 tools/kfb_trends_2027.py
Inhalte stehen in tools/trends_2027_content.py.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://kifachblatt.de'
STAND = '2026-12-31'
DT = '31. Dezember 2026'
ISO = '2026-12-31T17:30:00+01:00'
HUB = 'ki-trends-2027'
SHELL = 'was-macht-eine-ki-agentur.html'      # Spender fuer Kopf, Navigation und Fuss
HUBREF = 'ki-agenturen.html'                  # Spender fuer das Karten-CSS

# Cluster-Navigation fuer den Ueberblick: (Titel, Kurzbeschreibung, Slugs in Reihenfolge).
# Seiten, die hier nicht auftauchen, landen automatisch unter "Weitere Seiten in diesem Schwerpunkt".
CLUSTERS = [
    ('Einordnung und Prognosen', 'Die Kurzfassung in Fragen, der Blick auf das AI-2027-Szenario und die Prognosen im Vergleich.',
     ['was-passiert-2027-mit-ki', 'ai-2027-szenario', 'ki-prognosen-2027']),
    ('Markt und Zahlen', 'Was 2027 ausgegeben wird, woher die Zahlen kommen und wie sie sich prüfen lassen.',
     ['ki-markt-2027', 'gartner-ki-trends-2027', 'ki-zahlen-2027', 'ki-investitionen-2027',
      'ki-adoption-2027', 'ki-branchen-2027', 'ki-wettbewerb-2027']),
    ('Kosten und Nutzen', 'Was KI im Betrieb kostet und was sie einbringt.',
     ['ki-roi-2027', 'ki-budget-2027']),
    ('Technik und Modelle', 'Modelle, Agenten, offene Gewichte und die Daten darunter.',
     ['ki-modelle-2027', 'ki-agenten-2027', 'ki-agenten-technik-2027', 'small-language-models-2027',
      'open-weight-modelle-2027', 'ki-weltmodelle-2027', 'ki-datenqualitaet-2027']),
    ('Forschung, Robotik und Hardware', 'Was die Labore bauen, was davon messbar ist und wo die Rechenleistung herkommt.',
     ['ki-forschung-2027', 'ki-benchmarks-2027', 'ki-robotik-2027', 'ki-chips-2027', 'ki-rechenzentren-2027']),
    ('Steuerung, Recht und Sicherheit', 'Regeln, Fristen, Richtlinien und der Umgang mit Angriffen.',
     ['ki-governance-2027', 'ki-richtlinie-vorlage', 'eu-ai-act-2027-fahrplan', 'ki-datenschutz-2027',
      'deepfakes-2027', 'ki-urheberrecht-2027', 'ki-sicherheit-2027', 'ki-betriebsrat-2027',
      'ki-souveraenitaet-2027']),
    ('Arbeit, Bildung und Branchen', 'Was auf Beschäftigte, Auszubildende und kleine Betriebe zukommt.',
     ['ki-arbeitsmarkt-2027', 'ki-ausbildung-2027', 'ki-kompetenz-2027', 'ki-schule-pruefungen-2027',
      'ki-im-handwerk-2027', 'ki-kleinunternehmen-2027', 'ki-foerderung-2027']),
]

CLUSTER_CSS = ('<style>.cluster{margin:30px 0 0}'
               '.cluster>h3{font:650 20px/1.3 var(--serif);letter-spacing:-.01em;margin:28px 0 6px}'
               '.cluster>p.cluster-dek{color:var(--mute);font-size:14px;margin:0;max-width:62ch}'
               '.cluster .pillar-grid{margin-top:14px}.cluster-intro{max-width:70ch}</style>')

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from trends_2027_content import PAGES  # noqa: E402

# Erweiterungsmodule trends_2027_content_*.py einsammeln (Parallel-Pakete, je ein Modul pro Strang).
# Jedes Modul exportiert PAGES; doppelte Slugs werden ignoriert.
import importlib as _importlib  # noqa: E402
_seen = {_p['slug'] for _p in PAGES}
for _f in sorted(pathlib.Path(__file__).resolve().parent.glob('trends_2027_content_*.py')):
    try:
        _m = _importlib.import_module(_f.stem)
    except Exception as _e:  # noqa: BLE001
        print('WARNUNG: %s nicht ladbar: %s' % (_f.name, _e))
        continue
    for _p in getattr(_m, 'PAGES', []):
        if _p['slug'] not in _seen:
            _seen.add(_p['slug'])
            PAGES.append(_p)


def _read(name):
    p = ROOT / name
    return p.read_text(encoding='utf8') if p.exists() else ''


def shell():
    src = _read(SHELL) or _read(HUBREF)
    i = src.find('<main id="main">')
    head_start = src.find('<body>')
    header = src[head_start + len('<body>'):i]
    footer = src[src.find('</main>') + len('</main>'):]
    m = re.search(r'<style id="report-breaker-style">.*?</style>', src, re.S)
    breaker_css = m.group(0) if m else ''
    m = re.search(r'<aside class="report-breaker".*?</aside>', src, re.S)
    breaker = m.group(0) if m else ''
    hub = _read(HUBREF)
    m = re.search(r'<style>\s*\.pillar-grid.*?</style>', hub, re.S)
    pillar_css = m.group(0) if m else ''
    return header, footer, breaker_css, breaker, pillar_css


def esc(t):
    return html.escape(t, quote=True)


def head(page):
    slug = page['slug']
    url = '%s/%s' % (BASE, slug)
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'Organization', '@id': BASE + '/#org', 'name': 'KI Fachblatt', 'url': BASE + '/',
             'logo': {'@type': 'ImageObject', 'url': BASE + '/assets/logo-512.png'}},
            {'@type': 'WebSite', '@id': BASE + '/#site', 'url': BASE + '/', 'name': 'KI Fachblatt',
             'inLanguage': 'de-DE', 'publisher': {'@id': BASE + '/#org'}},
            {'@type': 'Article', '@id': url + '#article',
             'mainEntityOfPage': {'@type': 'WebPage', '@id': url}, 'url': url,
             'headline': page['title'], 'description': page['dek'], 'inLanguage': 'de-DE',
             'datePublished': ISO, 'dateModified': ISO,
             'author': {'@type': 'Person', '@id': 'https://philipp-paulik.de/#person', 'name': 'Philipp Paulik',
                        'url': BASE + '/redakteur/philipp-paulik'},
             'publisher': {'@id': BASE + '/#org'},
             'image': [{'@type': 'ImageObject', 'url': '%s/assets/guides/%s.jpg' % (BASE, slug),
                        'width': 1600, 'height': 900, 'caption': page['hero_caption']}],
             'articleSection': page['section'], 'keywords': page['keywords'], 'isAccessibleForFree': True,
             'citation': [{'@type': 'CreativeWork', 'name': s['title'], 'url': s['url'],
                           'publisher': {'@type': 'Organization', 'name': s['publisher']}}
                          for s in page['sources']]},
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Start', 'item': BASE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'KI 2027', 'item': '%s/%s' % (BASE, HUB)},
                {'@type': 'ListItem', 'position': 3, 'name': page['title'], 'item': url}]},
            {'@type': 'FAQPage', '@id': url + '#faq',
             'mainEntity': [{'@type': 'Question', 'name': f['q'],
                             'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in page['faq']]},
        ],
    }
    if page.get('hub_grid'):
        ld['@graph'].append({'@type': 'ItemList', '@id': url + '#schwerpunkt',
                             'name': 'Schwerpunkt KI 2027',
                             'itemListElement': [{'@type': 'ListItem', 'position': i + 1,
                                                  'url': '%s/%s' % (BASE, x['slug']), 'name': x['title']}
                                                 for i, x in enumerate([y for y in PAGES if y['slug'] != HUB])]})
    ldjson = json.dumps(ld, ensure_ascii=False, separators=(', ', ': '))
    return (
        '<!doctype html>\n<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<script>document.documentElement.className="js";if(/\\.html$/.test(location.pathname))history.replaceState(null,"",location.pathname.replace(/\\.html$/,"")+location.search+location.hash)</script>\n'
        '<title>%(title)s | KI Fachblatt</title>\n'
        '<meta name="description" content="%(dek)s">\n'
        '<link rel="canonical" href="%(url)s"><link rel="alternate" hreflang="de" href="%(url)s"><link rel="alternate" hreflang="de-DE" href="%(url)s"><link rel="alternate" hreflang="de-AT" href="%(url)s"><link rel="alternate" hreflang="de-CH" href="%(url)s"><link rel="alternate" hreflang="x-default" href="%(url)s">\n'
        '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">\n'
        '<meta name="theme-color" content="#100f0d">\n'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"><link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">\n'
        '<link rel="alternate" type="application/rss+xml" title="KI Fachblatt" href="/feed.xml">\n'
        '<link rel="alternate" type="application/json" title="Alle Artikel als JSON (API v1)" href="/api/v1/articles.json">\n'
        '<meta property="og:type" content="article"><meta property="og:site_name" content="KI Fachblatt"><meta property="og:locale" content="de_DE">\n'
        '<meta property="og:title" content="%(title)s | KI Fachblatt"><meta property="og:description" content="%(dek)s"><meta property="og:url" content="%(url)s"><meta property="og:image" content="%(img)s"><meta property="og:image:width" content="1600"><meta property="og:image:height" content="900"><meta property="og:image:alt" content="%(alt)s"><meta property="article:published_time" content="%(iso)s"><meta property="article:modified_time" content="%(iso)s"><meta property="article:author" content="%(base)s/redakteur/philipp-paulik"><meta property="article:section" content="%(section)s">\n'
        '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%(img)s">\n'
        '<link rel="stylesheet" href="/style.css">\n'
        '<script type="application/ld+json">%(ld)s</script>\n'
        '<link rel="author" href="%(base)s/redakteur/philipp-paulik">\n'
        '%(pillar_css)s\n%(breaker_css)s\n'
        '<link rel="stylesheet" href="/assets/monetization/consent.css"><link rel="stylesheet" href="/assets/magazin/site.css"><script defer src="/assets/magazin/site.js"></script><link rel="stylesheet" href="/assets/magazin/article.css"></head>'
    ) % {
        'title': esc(page['title']), 'dek': esc(page['dek']), 'url': url, 'img': '%s/assets/guides/%s.jpg' % (BASE, slug),
        'alt': esc(page['hero_alt']), 'iso': ISO, 'section': esc(page['section']), 'ld': ldjson,
        'base': BASE, 'pillar_css': page['_pillar_css'], 'breaker_css': page['_breaker_css'],
    }


def toc(page):
    out = []
    for s in page['sections']:
        out.append('<a href="#%s">%s</a>' % (s['id'], s['h2']))
    if page.get('hub_grid'):
        out.append('<a href="#schwerpunkt">Alle Seiten in diesem Schwerpunkt</a>')
    out.append('<a href="#faq">Häufige Fragen</a>')
    out.append('<a href="#quellen">Quellen</a>')
    return ''.join(out)


def grid(slugs, pages_by_slug):
    items = []
    for slug in slugs:
        p = pages_by_slug.get(slug)
        if not p:
            continue
        items.append('<li><a href="/%s"><span class="pg-k">%s</span><b>%s</b><span>%s</span></a></li>'
                     % (slug, esc(p['card_kind']), esc(p['card_title']), esc(p['card_text'])))
    if not items:
        return ''
    return '<ul class="pillar-grid">%s</ul>' % ''.join(items)


def cluster_grid(pages_by_slug):
    """Karten-Grid des Ueberblicks, nach Clustern gruppiert. Unbekannte Slugs werden uebersprungen."""
    out, seen = [], set()
    for label, dek, slugs in CLUSTERS:
        present = [x for x in slugs if x in pages_by_slug]
        if not present:
            continue
        seen.update(present)
        out.append('<div class="cluster"><h3>%s</h3><p class="cluster-dek">%s</p>%s</div>'
                   % (esc(label), esc(dek), grid(present, pages_by_slug)))
    rest = [x['slug'] for x in PAGES if x['slug'] not in seen and x['slug'] != HUB]
    if rest:
        out.append('<div class="cluster"><h3>Weitere Seiten in diesem Schwerpunkt</h3>%s</div>'
                   % grid(rest, pages_by_slug))
    return ''.join(out)


def resolve_links(html, slugs):
    """[[slug|Text]] wird zum Link, wenn die Seite existiert, sonst nur zum Text. Keine toten Links."""
    def rep(m):
        slug, text = m.group(1), m.group(2)
        return ('<a href="/%s">%s</a>' % (slug, text)) if slug in slugs else text
    return re.sub(r'\[\[([a-z0-9\-]+)\|([^\]]+)\]\]', rep, html)


def page_html(page, pages_by_slug, sh):
    header, footer, breaker_css, breaker, pillar_css = sh
    page = dict(page)
    page['_pillar_css'] = pillar_css
    if page.get('hub_grid'):
        page['_pillar_css'] = pillar_css + CLUSTER_CSS
    page['_breaker_css'] = breaker_css
    slug = page['slug']
    body = []
    body.append('<div class="answer-box"><b>Kurz beantwortet</b>%s</div><div data-ad-slot="top"></div>' % page['answer'])
    if breaker:
        body.append(breaker)
    body.append('<div class="tldr"><b>Kurz gesagt</b><ul>%s</ul></div>'
                % ''.join('<li>%s</li>' % x for x in page['tldr']))
    if page.get('hub_grid'):
        body.append('<h2 id="schwerpunkt">Alle Seiten in diesem Schwerpunkt</h2>')
        body.append('<p class="cluster-intro">Die %d Seiten dieses Schwerpunkts sind nach Thema sortiert. '
                    'Wer wenig Zeit hat, liest zuerst diesen Überblick und danach die Frage-Antwort-Seite '
                    '<a href="/was-passiert-2027-mit-ki">Was passiert 2027 mit KI?</a>.</p>'
                    % max(len(PAGES) - 1, 0))
        body.append(cluster_grid(pages_by_slug))
    for s in page['sections']:
        body.append('<h2 id="%s">%s</h2>%s' % (s['id'], s['h2'], s['html']))
    body.append('<h2 id="faq">Häufige Fragen</h2>')
    for f in page['faq']:
        body.append('<details class="faq"><summary>%s</summary><p>%s</p></details>' % (f['q'], f['a']))
    body.append('<h2 id="quellen">Quellen</h2><ol class="refs">')
    for i, s in enumerate(page['sources'], 1):
        extra = (' · %s' % s['date']) if s.get('date') else ''
        body.append('<li id="q%d"><a href="%s" rel="noopener">%s</a> · %s%s · abgerufen %s</li>'
                    % (i, s['url'], esc(s['title']), esc(s['publisher']), extra, DT))
    body.append('</ol>')
    rel = [x for x in page.get('related', []) if x in pages_by_slug]
    if rel:
        body.append('<h2 id="weiter">Weiterlesen</h2><ul>%s</ul>' % ''.join(
            '<li><a href="/%s">%s</a></li>' % (r, esc(pages_by_slug[r]['title'])) for r in rel))
    crumbs = ('<nav class="crumbs" aria-label="Brotkrumen"><a href="/">Start</a> › '
              '<a href="/%s">KI 2027</a></nav>' % HUB)
    main = (
        '<main id="main"><div class="wrap">%s\n'
        '<article itemscope itemtype="https://schema.org/Article"><div class="art-head"><div class="kicker">%s</div>'
        '<h1 itemprop="headline">%s</h1><p class="deck">%s</p>\n'
        '<p class="byline"><a rel="author" href="%s/redakteur/philipp-paulik">Philipp Paulik</a>, Redaktion KI Fachblatt · mit KI-Unterstützung erstellt, redaktionell verantwortet (<a href="/transparenz">so arbeiten wir</a>) · <time datetime="%s">Stand %s</time> · %d Min. Lesezeit</p></div>\n'
        '<figure class="hero-fig"><img src="/assets/guides/%s.jpg" alt="%s" width="1600" height="900" fetchpriority="high" decoding="async"><figcaption>%s</figcaption></figure>\n'
        '<div class="art"><aside class="toc" aria-label="Inhalt"><b>Inhalt</b>%s<div data-ad-slot="skyscraper"></div></aside>'
        '<div class="body" itemprop="articleBody">\n%s\n</div></div></article><div data-ad-slot="bottom"></div></div></main>'
    ) % (crumbs, page['kicker'], page['title'], page['dek'], BASE, ISO, DT, page['minutes'], slug,
         esc(page['hero_alt']), page['hero_caption'], toc(page), resolve_links('\n'.join(body), set(pages_by_slug)))
    return head(page) + '<body>' + header + main + footer


def write_pages():
    sh = shell()
    by_slug = {p['slug']: p for p in PAGES}
    missing = [p['slug'] for p in PAGES if not (ROOT / ('assets/guides/%s.jpg' % p['slug'])).exists()]
    for p in PAGES:
        out = page_html(p, by_slug, sh)
        (ROOT / (p['slug'] + '.html')).write_text(out, encoding='utf8')
    print('gerendert: %d Seiten' % len(PAGES))
    if missing:
        print('WARNUNG: Hero fehlt für: %s' % ', '.join(missing))


def sitemap():
    p = ROOT / 'sitemap.xml'
    s = p.read_text(encoding='utf8')
    for page in PAGES:
        s = re.sub(r'<url><loc>%s/%s</loc>.*?</url>\n?' % (re.escape(BASE), re.escape(page['slug'])), '', s, flags=re.S)
    entries = ''.join(
        '<url><loc>%s/%s</loc><lastmod>%s</lastmod><image:image><image:loc>%s/assets/guides/%s.jpg</image:loc>'
        '<image:title>%s</image:title></image:image></url>\n'
        % (BASE, page['slug'], STAND, BASE, page['slug'], esc(page['title']))
        for page in PAGES)
    s = s.replace('</urlset>', entries + '</urlset>', 1)
    p.write_text(s, encoding='utf8')
    print('sitemap: %d Eintraege' % len(PAGES))


def search_index():
    p = ROOT / 'search-index.json'
    if not p.exists():
        print('search-index.json fehlt, uebersprungen')
        return
    data = json.loads(p.read_text(encoding='utf8'))
    slugs = {'/' + x['slug'] for x in PAGES}
    data['docs'] = [d for d in data['docs'] if d.get('u') not in slugs]
    for page in PAGES:
        data['docs'].append({'t': page['title'], 'u': '/' + page['slug'], 'k': page['section'],
                             'd': page['dek'], 'g': page['keywords'], 'x': page['dek'], 'ts': 0, 'dt': DT})
    p.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
    print('search-index: %d Dokumente' % len(data['docs']))


if __name__ == '__main__':
    write_pages()
    sitemap()
    search_index()
