#!/usr/bin/env python3
"""English pilot (/en/) for KI Fachblatt: handpicked portraits, translated by hand,
subdirectory + hreflang. Mirrors the IW pilot. Runs after tools/portraits.py.
Usage: python3 tools/en_pilot.py [output-directory, default .]
Stdlib only. Only German pages that have an English counterpart get hreflang;
nothing is auto-translated and nothing else changes."""
import sys, json, re, datetime, email.utils
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import portraits as P
ROOT = P.ROOT; E = P.E; BASE = 'https://kifachblatt.de'
KIND = {'companies': ('Companies', 'companies'), 'models': ('AI models', 'models'), 'benchmarks': ('Benchmarks', 'benchmarks')}
LOGO_EN = {
    'OpenAI-Logo': 'OpenAI logo',
    'Anthropic-Logo': 'Anthropic logo',
    'Google DeepMind-Logo': 'Google DeepMind logo',
    'OpenAI-Logo (Unternehmenslogo; ein separates GPT-6-Astra-Logo liegt nicht vor)': 'OpenAI logo (company logo; no separate GPT-6 Astra logo exists)',
    'Claude-Familienlogo, kein eigenes Opus-5-Logo': 'Claude family logo, not a model-specific Opus 5 logo',
    'Claude-Familienlogo, kein eigenes Sonnet-5-Logo': 'Claude family logo, not a model-specific Sonnet 5 logo',
    'Gemini-Familienlogo, kein eigenes Argon-Logo': 'Gemini family logo, not a model-specific Argon logo',
}
def fdate(iso):
    day = datetime.date.fromisoformat(str(iso))
    return day.strftime('%B ') + str(day.day) + day.strftime(', %Y')
def mark(x):
    lg = x.get('logo')
    if not lg or not lg.get('asset'):
        return P.portrait_mark(x, True)
    en = dict(x); en['logo'] = dict(lg, label=LOGO_EN.get(lg['label'], lg['label']))
    return P.portrait_mark(en, True)
def main(out='.'):
    out = Path(out)
    d = json.loads((ROOT / 'content/portraits.json').read_text())
    en = json.loads((ROOT / 'content/en/pilot.json').read_text())
    titles = en['source_titles']; rev = en['reviewed']
    template = (out / 'halluzinationen.html').read_text()
    shell_top = template[template.index('<body>'):template.index('<main id="main">')]
    foot = template[template.index('</main>') + 7:]
    head0 = template[:template.index('<body>')].replace('<html lang="de"', '<html lang="en"', 1)
    def de_url(g, s=''):
        return '/' + P.KINDS[g][1] + ('/' + s if s else '')
    def en_path(g, s=''):
        return '/en/' + KIND[g][1] + ('/' + s if s else '') + '/'
    def alt(de, e):
        return '<link rel="alternate" hreflang="de" href="%s"><link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="x-default" href="%s">' % (BASE + de, BASE + e, BASE + de)
    def write(p, title, desc, inner, ld, de):
        h = re.sub(r'<title>.*?</title>', '<title>' + E(title + ' | KI Fachblatt') + '</title>', head0, flags=re.S)
        h = h.replace('<link rel="alternate" type="application/rss+xml" title="KI Fachblatt" href="/feed.xml">',
                      '<link rel="alternate" type="application/rss+xml" title="KI Fachblatt (English)" href="/en/feed.xml">', 1)
        h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)
        h = re.sub(r'<meta (?:name="description"|property="og:[^"]*"|name="twitter:[^"]*")[^>]*>', '', h)
        h = re.sub(r'<link rel="canonical"[^>]*>', '', h)
        ldj = json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')
        x = ('<meta name="description" content="%s"><link rel="canonical" href="%s"><meta property="og:title" content="%s">'
             '<meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:locale" content="en_US">'
             '<link rel="stylesheet" href="/assets/portraits.css">%s<script type="application/ld+json">%s</script>'
             % (E(desc), BASE + p, E(title), E(desc), BASE + p, alt(de, p) if de else '', ldj))
        h = h.replace('</head>', x + '</head>')
        t = out / (p.strip('/') + '/index.html'); t.parent.mkdir(parents=True, exist_ok=True)
        t.write_text(h + shell_top + '<main id="main"><div class="wrap portraits">' + inner + '</div></main>' + foot)
    def refs(keys):
        return ('<section class="p-panel"><h2>Sources &amp; date</h2><ol class="p-source">'
                + ''.join('<li><a href="%s" rel="noopener">%s</a><br>Checked: %s</li>'
                          % (E(d['sources'][k]['url']), E(titles.get(k, d['sources'][k]['title'])), d['sources'][k]['accessed'])
                          for k in dict.fromkeys(keys))
                + '</ol><p class="p-source">Editorial summary with AI assistance, translated from the German original and edited under the responsibility of Philipp Paulik. No own performance test. Vendor claims apply to the stated source date.</p></section>')
    def note(x):
        lg = x.get('logo')
        if not lg or not lg.get('asset') or lg['label'] not in LOGO_EN:
            return ''
        return ('<p class="p-source">%s · <a href="%s">Logo source / rights note</a>. Trademarks belong to their respective owners. '
                'Editorial identification only, no partnership with or endorsement by the trademark owner.</p>'
                % (E(LOGO_EN[lg['label']]), E(P.logo_manifest()[lg['asset']]['source'])))
    made = []
    for g in ('companies', 'models', 'benchmarks'):
        for x in d[g]:
            t = en[g].get(x['slug'])
            if not t:
                continue
            p = en_path(g, x['slug']); de = de_url(g, x['slug']); label = KIND[g][0]
            keys = list(x['sources'])
            checked = x.get('checked') or (x.get('rich_model') or {}).get('checked') or d['reviewed']
            body = '<nav class="p-breadcrumb" aria-label="Breadcrumb"><a href="/en/">English pilot</a> / %s / %s</nav>' % (label, E(x['name']))
            body += mark(x) + note(x)
            body += ('<div class="p-topline">%s · Portrait</div><h1>%s</h1><p class="p-lead">%s</p>'
                     '<p class="p-stand">Sources checked on %s · Editor: Philipp Paulik · <a href="%s" hreflang="de" lang="de">Deutsche Version</a></p>'
                     % (label, E(x['name']), E(t['summary']), fdate(checked), de))
            if g == 'models':
                co = next(c for c in d['companies'] if c['slug'] == x['company'])
                if co['slug'] in en['companies']:
                    body += '<p><a class="p-link" href="%s">Developer: %s →</a></p>' % (en_path('companies', co['slug']), E(co['name']))
            body += '<div class="p-layout"><div><section class="p-panel"><h2>In brief</h2><p>%s</p></section>' % E(t['detail'])
            if g == 'models':
                body += '<section class="p-panel"><h2>Access &amp; use</h2><p>%s</p><p>%s</p></section>' % (E(t['access']), E(t['license']))
            if g == 'benchmarks':
                body += '<section class="p-panel"><h2>What it measures</h2><p>%s</p></section>' % E(t['metric'])
            body += '<section class="p-panel"><h2>Limits &amp; how to read this</h2><p>%s</p></section>' % E(t['limits'])
            if g == 'companies':
                lm = [m for m in d['models'] if m['company'] == x['slug'] and m['slug'] in en['models']]
                if lm:
                    body += ('<section class="p-panel"><h2>Models in this pilot</h2><ul>'
                             + ''.join('<li><a href="%s">%s</a> · %s</li>' % (en_path('models', m['slug']), E(m['name']), E(en['models'][m['slug']]['summary'])) for m in lm)
                             + '</ul></section>')
            body += '</div><aside>'
            if t.get('facts'):
                body += '<section class="p-panel"><h2>Fact sheet</h2><dl class="p-facts">'
                for f, (lab, val) in zip(x['facts'], t['facts']):
                    keys.append(f['source'])
                    body += '<div><dt>%s</dt><dd>%s</dd></div>' % (E(lab), E(val))
                body += '</dl><p class="p-source">Details as given in the primary sources linked below.</p></section>'
            body += refs(keys) + '</aside></div>'
            ld = {'@context': 'https://schema.org', '@type': 'Article', 'inLanguage': 'en', 'headline': x['name'] + ' at a glance',
                  'description': t['summary'], 'datePublished': rev, 'dateModified': rev,
                  'author': {'@type': 'Person', 'name': 'Philipp Paulik'},
                  'citation': [d['sources'][k]['url'] for k in dict.fromkeys(keys)],
                  'mainEntityOfPage': BASE + p, 'translationOfWork': BASE + de}
            write(p, x['name'] + ' at a glance', t['summary'], body, ld, de)
            made.append((g, x, t, p))
            # German counterpart: hreflang + visible link (re-injected every build; portraits.py re-renders the German pages).
            df = out / (P.KINDS[g][1]) / (x['slug'] + '.html')
            if df.exists():
                s = df.read_text()
                if 'hreflang="en"' not in s:
                    s = s.replace('</head>', alt(de, p) + '</head>', 1)
                    s = s.replace('<div class="p-topline">', '<p class="p-source"><a href="%s" hreflang="en" lang="en">English version</a></p><div class="p-topline">' % p, 1)
                    df.write_text(s)
    hub = ('<div class="p-topline">English pilot</div><h1>AI companies, models and benchmarks, with sources</h1>'
           '<p class="p-lead">A small English selection of our German AI portraits. Each page is a translated and checked edition '
           'of the German original, with primary sources and clear limits. The rest of the site is in German.</p>')
    hub += '<div class="p-grid">' + ''.join(
        '<article class="p-card">%s<span class="p-type">%s</span><h2><a href="%s">%s</a></h2><p>%s</p><a class="p-link" href="%s">Read the portrait →</a></article>'
        % (mark(x), KIND[g][0], p, E(x['name']), E(t['summary']), p) for g, x, t, p in made) + '</div>'
    hub += ('<p class="p-note">Vendor claims are not independent measurements. Source dates are shown on every page. '
            '<a href="/unternehmen" hreflang="de" lang="de">All portraits (German)</a> · <a href="/en/feed.xml">RSS feed (English)</a></p>')
    write('/en/', 'AI companies, models and benchmarks, with sources',
          'A small English selection of KI Fachblatt AI portraits with primary sources.', hub,
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'inLanguage': 'en',
           'name': 'AI companies, models and benchmarks, with sources', 'url': BASE + '/en/'}, None)
    # Own sitemap + feed for /en/ (one sitemap and one feed per language).
    (out / 'en').mkdir(exist_ok=True)
    urls = ['/en/'] + [p for *_, p in made]
    (out / 'en/sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                        + '\n'.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>' % (BASE, u, rev) for u in urls) + '</urlset>\n')
    revdt = datetime.datetime.fromisoformat(rev + 'T09:00:00+01:00')
    items = ''.join('<item><title>%s</title><link>%s</link><guid>%s</guid><description>%s</description><pubDate>%s</pubDate><author>Philipp Paulik</author></item>'
                    % (E(x['name'] + ' at a glance'), BASE + p, BASE + p,
                       E(t['summary'] + ' Sources: ' + ', '.join(dict.fromkeys(d['sources'][k]['url'] for k in x['sources'] if k in d['sources']))),
                       email.utils.format_datetime(revdt)) for g, x, t, p in made)
    (out / 'en/feed.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>KI Fachblatt (English)</title>'
                                     '<link>%s/en/</link><description>English pilot: curated AI company, model and benchmark portraits with primary sources.</description>'
                                     '<language>en</language>%s</channel></rss>\n' % (BASE, items))
    # Keep /en/ URLs out of the German sitemap; register the English one in robots.txt.
    sp = out / 'sitemap.xml'
    if sp.exists():
        t = sp.read_text(); t2 = re.sub(r'<url>\s*<loc>' + re.escape(BASE) + r'/en/.*?</url>\n?', '', t, flags=re.S)
        if t2 != t:
            sp.write_text(t2)
    rb = out / 'robots.txt'
    if rb.exists():
        r = rb.read_text()
        if '/en/sitemap.xml' not in r:
            rb.write_text(r.rstrip('\n') + '\nSitemap: %s/en/sitemap.xml\n' % BASE)
    # llms.txt: index the English pages too (outside the generated markers, so it survives rebuilds).
    lp = out / 'llms.txt'
    if lp.exists():
        s = lp.read_text()
        if '## English pilot' not in s:
            s = s.rstrip('\n') + ('\n\n## English pilot\n\n- [English pilot hub](%s/en/): curated English editions of selected AI portraits\n'
                                  '- [English RSS feed](%s/en/feed.xml): updates to the English pages\n') % (BASE, BASE)
            for g, x, t, p in made:
                s += '- [%s](%s%s): %s\n' % (x['name'].replace('[', '(').replace(']', ')'), BASE, p, t['summary'].replace('\n', ' '))
            lp.write_text(s)
    print('en pilot: %d pages + hub' % len(made))
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
