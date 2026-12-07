#!/usr/bin/env python3
"""KI Fachblatt Partner-API v1 (statische JSON-Dateien zur Build-Zeit). Doku: /api/
Wird von tools/build.py aufgerufen und schreibt api/v1/{articles,articles-no-overview,latest}.json
sowie api/index.html. Format v1 eingefroren: Änderungen nur als /api/v2 mit Vorankündigung. Stdlib only."""
import json, os

SITE = 'KI Fachblatt'
IDP = 'kfb'
FIELDS = ['id', 'title', 'url', 'published', 'updated', 'category', 'kind', 'summary', 'image', 'source']

def entry(base, a):
    s = a['slug']
    return {
        'id': '%s:%s' % (IDP, s),
        'title': a['title'],
        'url': '%s/%s' % (base, s),
        'published': a['published'],
        'updated': a['modified'],
        'category': a['section'],
        'kind': 'ueberblick' if a['section'] == 'ueberblick' else 'artikel',
        'summary': a['dek'],
        'image': '%s/assets/articles/%s.jpg' % (base, s),
        'source': SITE,
    }

def payload(base, arts, now):
    return {'version': '1', 'site': SITE, 'base': base,
            'generated_at': now.isoformat(timespec='seconds'),
            'count': len(arts), 'articles': [entry(base, a) for a in arts]}

def check(base, p):
    # Frozen-contract self-test: a violation here fails the build.
    for k in ('version', 'site', 'base', 'generated_at', 'count', 'articles'):
        assert k in p, 'payload missing %s' % k
    assert p['count'] == len(p['articles'])
    for e in p['articles']:
        assert list(e.keys()) == FIELDS, 'fields changed: %s' % list(e.keys())
        assert e['id'].startswith(IDP + ':') and e['kind'] in ('artikel', 'ueberblick')
        assert e['url'].startswith('https://') and e['image'].startswith('https://') and e['source'] == SITE
    return p

def write(base, arts, now):
    d = os.path.join('api', 'v1')
    os.makedirs(d, exist_ok=True)
    noov = [a for a in arts if a['section'] != 'ueberblick']
    for name, p in (('articles', payload(base, arts, now)),
                    ('articles-no-overview', payload(base, noov, now)),
                    ('latest', payload(base, noov[:5], now))):
        with open(os.path.join(d, name + '.json'), 'w', encoding='utf-8') as f:
            json.dump(check(base, p), f, ensure_ascii=False, indent=1)
            f.write('\n')
    return len(arts), len(noov)

def docs_inner(base):
    rows = ''.join('<tr><td><code>%s</code></td><td>%s</td></tr>' % r for r in [
        ('id', 'Stabile Kennung des Artikels (Format <code>kfb:slug</code>). Ändert sich nie, auch nicht bei einer neuen URL.'),
        ('title', 'Titel des Artikels.'),
        ('url', 'Kanonical-URL des Artikels.'),
        ('published', 'Erstveroeffentlichung, ISO 8601 mit Zeitzone.'),
        ('updated', 'Letzte inhaltliche Aktualisierung, ISO 8601 mit Zeitzone.'),
        ('category', 'Rubrik-Schlüssel (z. B. <code>analyse</code>, <code>modelle</code>, <code>ueberblick</code>).'),
        ('kind', '<code>artikel</code> oder <code>ueberblick</code> (Nachrichten-Überblick).'),
        ('summary', 'Kurzbeschreibung (Dek) des Artikels.'),
        ('image', 'Absolute URL des Titelbilds (1600x900).'),
        ('source', 'Herausgeber, hier <code>KI Fachblatt</code>.'),
    ])
    return ('<div class="legal"><div class="kicker">Schnittstelle</div><h1>Partner-API (JSON)</h1>'
            '<p>Ueber diese Schnittstelle rufen Partner wie Stöckl &amp; Co. die Artikel des KI Fachblatts stabil ab - unabhaengig von URL-Mustern. '
            'Die Dateien sind statisch und werden bei jedem Site-Build neu erzeugt. CORS ist offen (<code>Access-Control-Allow-Origin: *</code>), ein API-Schlüssel ist nicht nötig.</p>'
            '<h2>Endpunkte (Version 1, eingefroren)</h2><ul>'
            '<li><code><a href="/api/v1/articles.json">/api/v1/articles.json</a></code> - alle Artikel, neueste zuerst.</li>'
            '<li><code><a href="/api/v1/articles-no-overview.json">/api/v1/articles-no-overview.json</a></code> - ohne die Nachrichten-Überblicke (serverseitig ausgeschlossen).</li>'
            '<li><code><a href="/api/v1/latest.json">/api/v1/latest.json</a></code> - die fünf neuesten Artikel ohne Überblicke, als Dauer-Adresse für "aktuellste Beiträge".</li></ul>'
            '<p>Antwortformat: Objekt mit <code>version</code>, <code>site</code>, <code>base</code>, <code>generated_at</code>, <code>count</code> und dem Array <code>articles</code>.</p>'
            '<h2>Felder je Artikel</h2><table><thead><tr><th>Feld</th><th>Bedeutung</th></tr></thead><tbody>%s</tbody></table>'
            '<h2>Artikel-Seiten maschinenlesbar finden</h2><p>Jede Seite verweist im <code>head</code> mit einem <code>link</code>-Element (<code>rel="alternate"</code>, <code>type="application/json"</code>) auf die JSON-Liste.</p>'
            '<h2>Stabilitätszusage</h2><p>Version 1 ist eingefroren: Felder, Endpunkte und Formate bleiben unverändert erreichbar. Änderungen erscheinen nur als neue Version unter <code>/api/v2/</code> und werden vorab auf dieser Seite angekündigt; bisherige URLs bleiben bestehen.</p>'
            '<h2>Nutzung</h2><p>Bitte Titel und Quellenangabe "KI Fachblatt" mit Link zum Originalartikel beibehalten. Die API ist keine Lizenz zur unveränderten Vollübernahme von Texten oder Bildern. Alternativ stehen der <a href="/feed.xml">RSS-Feed</a> und das <a href="/embed-rss-feed/">Einbettungs-Widget</a> zur Verfügung. Die gleiche Schnittstelle bietet das Schwesterprojekt <a href="https://intelligenz-welt.de/api/">Intelligenz Welt</a> an.</p></div>') % rows

def write_docs(base, simple_page, shell_top, shell_bottom):
    os.makedirs('api', exist_ok=True)
    open(os.path.join('api', 'index.html'), 'w', encoding='utf-8').write(
        simple_page('Partner-API (JSON) | KI Fachblatt', 'Stabile JSON-Schnittstelle der Artikel des KI Fachblatts für Partner: /api/v1/articles.json, ohne Überblicke und die fünf neuesten. Version 1 eingefroren, CORS offen.', base + '/api/', docs_inner(base), shell_top, shell_bottom))
