#!/usr/bin/env python3
"""Localized versions of articles under /en/, /es/ and /nl/.

Source of truth: content/i18n/<lang>/<slug>.json with the translated head fields,
key takeaways, FAQ and body blocks (same block schema as docs/ARTIKEL.md). The
German original stays in content/articles/<slug>.json; sources and hero image are
shared, so a translation never introduces a new claim or a new picture.

Runs after tools/build.py (which renders the German pages and the /en/ portrait
pilot) and after tools/hreflang.py:

    python3 -X utf8 tools/i18n.py

For every article it
  * writes <lang>/<slug>/index.html with lang attribute, translated metadata,
    Article + FAQPage + Breadcrumb JSON-LD in the page language and a language
    switcher,
  * replaces the German hreflang block with the complete group
    (de, de-DE, de-AT, de-CH, en, es, nl, x-default),
  * rebuilds <lang>/sitemap.xml from the files on disk and <lang>/feed.xml from
    the translated articles,
  * appends the new URLs to data/indexnow-urls.txt.

Stdlib only. Idempotent: pages are rewritten from scratch on every run.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import article_blocks as blocks  # noqa: E402
from quellen import install as render_citations  # noqa: E402

BASE = build.BASE
ROOT = Path('.')
SRC = ROOT / 'content' / 'i18n'

LANGS = {
    'en': {
        'dir': 'en', 'hreflang': 'en', 'locale': 'en_US', 'html': 'en',
        'name': 'English', 'tldr': 'Key takeaways', 'toc': 'Contents',
        'sources': 'Sources', 'faq': 'Frequently asked questions', 'related': 'Read next',
        'byline': 'Philipp Paulik, KI Fachblatt editorial team · produced with AI support, editorially reviewed',
        'mins': 'min read', 'switch': 'This article is also available in',
        'de': 'German', 'machine': 'Machine translation, editorially checked.',
        'names': {'de': 'German', 'en': 'English', 'es': 'Spanish', 'nl': 'Dutch'},
        'accessed': 'accessed', 'all': 'All articles', 'start': 'Home',
    },
    'es': {
        'dir': 'es', 'hreflang': 'es', 'locale': 'es_ES', 'html': 'es',
        'name': 'Español', 'tldr': 'Puntos clave', 'toc': 'Contenido',
        'sources': 'Fuentes', 'faq': 'Preguntas frecuentes', 'related': 'Seguir leyendo',
        'byline': 'Philipp Paulik, redacción de KI Fachblatt · elaborado con apoyo de IA y revisado editorialmente',
        'mins': 'min de lectura', 'switch': 'Este artículo también está disponible en',
        'de': 'alemán', 'machine': 'Traducción automática, revisada editorialmente.',
        'names': {'de': 'alemán', 'en': 'inglés', 'es': 'español', 'nl': 'neerlandés'},
        'accessed': 'consultado', 'all': 'Todos los artículos', 'start': 'Inicio',
    },
    'nl': {
        'dir': 'nl', 'hreflang': 'nl', 'locale': 'nl_NL', 'html': 'nl',
        'name': 'Nederlands', 'tldr': 'Kernpunten', 'toc': 'Inhoud',
        'sources': 'Bronnen', 'faq': 'Veelgestelde vragen', 'related': 'Verder lezen',
        'byline': 'Philipp Paulik, redactie KI Fachblatt · gemaakt met AI-ondersteuning, redactioneel gecontroleerd',
        'mins': 'min leestijd', 'switch': 'Dit artikel is ook beschikbaar in',
        'de': 'Duits', 'machine': 'Automatische vertaling, redactioneel gecontroleerd.',
        'names': {'de': 'Duits', 'en': 'Engels', 'es': 'Spaans', 'nl': 'Nederlands'},
        'accessed': 'geraadpleegd', 'all': 'Alle artikelen', 'start': 'Home',
    },
}
ORDER = ['de', 'en', 'es', 'nl']


MONTHS = {'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
          'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
          'nl': ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december']}


def date_fmt(iso, lang):
    d = datetime.fromisoformat(iso)
    if lang == 'es':
        return '%d de %s de %d' % (d.day, MONTHS[lang][d.month - 1], d.year)
    return '%d %s %d' % (d.day, MONTHS[lang][d.month - 1], d.year)


def de_url(slug):
    return '%s/%s' % (BASE, slug)


def loc_url(lang, slug):
    if lang == 'de':
        return de_url(slug)
    return '%s/%s/%s/' % (BASE, LANGS[lang]['dir'], slug)


def hreflang_block(slug, langs):
    out = []
    for lang in ORDER:
        if lang not in langs:
            continue
        if lang == 'de':
            for code in ('de', 'de-DE', 'de-AT', 'de-CH'):
                out.append('<link rel="alternate" hreflang="%s" href="%s">' % (code, de_url(slug)))
        else:
            out.append('<link rel="alternate" hreflang="%s" href="%s">' % (LANGS[lang]['hreflang'], loc_url(lang, slug)))
    if 'de' in langs:
        out.append('<link rel="alternate" hreflang="x-default" href="%s">' % de_url(slug))
    else:
        out.append('<link rel="alternate" hreflang="x-default" href="%s">' % loc_url([l for l in ORDER if l in langs][0], slug))
    return ''.join(out)


def shell():
    page = (ROOT / 'halluzinationen.html').read_text(encoding='utf-8')
    return page, page[page.index('<body>'):page.index('<main id="main">')], page[page.index('</main>') + len('</main>'):]


def head_fresh(art, lang, slug, langs):
    cfg = LANGS[lang]
    url = loc_url(lang, slug)
    img = '%s/assets/articles/%s.jpg' % (BASE, slug)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': url + '#article', 'mainEntityOfPage': {'@type': 'WebPage', '@id': url}, 'url': url,
         'headline': art['title'], 'description': art['dek'], 'inLanguage': lang,
         'datePublished': art['published'], 'dateModified': art.get('modified', art['published']),
         'author': {'@type': 'Person', '@id': build.PERSON, 'name': 'Philipp Paulik', 'url': build.AUTHOR_URL},
         'publisher': {'@id': build.ORG}, 'image': [img], 'isAccessibleForFree': True,
         'citation': [{'@type': 'CreativeWork', 'name': s['title'], 'url': s['url']} for s in art['sources']]},
        {'@type': 'BreadcrumbList', '@id': url + '#crumbs', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': cfg['start'], 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': art['title'], 'item': url}]}]}
    if art.get('faq'):
        ld['@graph'].append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': q['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': q['a']}} for q in art['faq']]})
    ldj = json.dumps(ld, ensure_ascii=False).replace('<', r'\u003c')
    return ('<!doctype html>\n<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>%s | KI Fachblatt</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n'
            '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">\n<meta name="theme-color" content="#100f0d">\n'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48">\n'
            '<link rel="alternate" type="application/rss+xml" title="KI Fachblatt (%s)" href="/%s/feed.xml">\n'
            '%s<meta property="og:type" content="article"><meta property="og:site_name" content="KI Fachblatt"><meta property="og:locale" content="%s">\n'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s">\n'
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%s">\n'
            '<link rel="stylesheet" href="/style.css">\n<link rel="author" href="%s"><script type="application/ld+json">%s</script></head>\n') % (
        cfg['html'], build.esc(art['title']), build.esc(art['dek']), url, cfg['name'], cfg['dir'],
        hreflang_block(slug, langs), cfg['locale'], build.esc(art['title']), build.esc(art['dek']), url, img, img,
        build.AUTHOR_URL, ldj)


def jsonld(art, lang, slug, langs):
    cfg = LANGS[lang]
    url = loc_url(lang, slug)
    img = '%s/assets/articles/%s.jpg' % (BASE, slug)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': url + '#article', 'mainEntityOfPage': {'@type': 'WebPage', '@id': url}, 'url': url,
         'headline': art['title'], 'description': art['dek'], 'inLanguage': lang,
         'datePublished': art['published'], 'dateModified': art.get('modified', art['published']),
         'author': {'@type': 'Person', '@id': build.PERSON, 'name': 'Philipp Paulik', 'url': build.AUTHOR_URL},
         'publisher': {'@id': build.ORG}, 'image': [img], 'isAccessibleForFree': True,
         'citation': [{'@type': 'CreativeWork', 'name': x['title'], 'url': x['url']} for x in art['sources']]},
        {'@type': 'BreadcrumbList', '@id': url + '#crumbs', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': cfg['start'], 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': art['title'], 'item': url}]}]}
    if art.get('faq'):
        ld['@graph'].append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': q['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': q['a']}} for q in art['faq']]})
    return json.dumps(ld, ensure_ascii=False).replace('<', r'\u003c')


def head(art, lang, slug, langs):
    """Head of the German original, with language-specific fields swapped.

    Reusing the rendered German head keeps every stylesheet and script that the
    generators added (magazin CSS, reveal script, consent) in the localized page.
    """
    cfg = LANGS[lang]
    de = ROOT / ('%s.html' % slug)
    if not de.exists() and art.get('template'):
        de = ROOT / ('%s.html' % art['template'])
    if not de.exists():
        return head_fresh(art, lang, slug, langs)
    src = de.read_text(encoding='utf-8')
    h = src[:src.index('</head>') + len('</head>')]
    url = loc_url(lang, slug)
    h = h.replace('<html lang="de"', '<html lang="%s"' % cfg['html'], 1)
    h = re.sub(r'<title>.*?</title>', '<title>%s | KI Fachblatt</title>' % build.esc(art['title']), h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % build.esc(art['dek']), h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, h, count=1)
    h = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">)+', hreflang_block(slug, langs), h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % build.esc(art['title']), h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % build.esc(art['dek']), h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, h, count=1)
    h = re.sub(r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="%s">' % cfg['locale'], h, count=1)
    h = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % build.esc(art['title']), h, count=1)
    h = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % build.esc(art['dek']), h, count=1)
    h = re.sub(r'<link rel="alternate" type="application/rss\+xml"[^>]*>',
               '<link rel="alternate" type="application/rss+xml" title="KI Fachblatt (%s)" href="/%s/feed.xml">' % (cfg['name'], cfg['dir']), h, count=1)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">%s</script>' % jsonld(art, lang, slug, langs), h, count=1, flags=re.S)
    return h


def switcher(lang, slug, langs):
    cfg = LANGS[lang]
    names = {}
    if lang != 'de':
        names['de'] = cfg['names']['de']
    for l in ('en', 'es', 'nl'):
        if l in langs and l != lang:
            names[l] = cfg['names'][l]
    items = ''.join('<a href="%s" hreflang="%s" lang="%s">%s</a>%s' % (
        loc_url(l, slug), l, 'de' if l == 'de' else LANGS[l]['html'], n, '' if i == len(names) - 1 else ' · ')
        for i, (l, n) in enumerate(names.items()))
    return '<p class="lang-switch"><b>%s</b> %s</p>' % (cfg['switch'], items)


def render(lang, art, slug, langs, shell_top, shell_bottom):
    cfg = LANGS[lang]
    url = loc_url(lang, slug)
    a = {'slug': slug, 'body': art['body']}
    build.CITE.update(n=len(art['sources']), ids={}, seq=0)
    body, toc = build.body_html(a)
    words = sum(len(part.split()) for b in blocks.walk(art['body']) for part in blocks.text_parts(b))
    mins = max(1, round(words / 200))
    img = '/assets/articles/%s.jpg' % slug
    loc_img = ROOT / 'content' / 'images' / ('%s-%s.jpg' % (slug, lang))
    if loc_img.exists():
        (ROOT / 'assets' / 'articles' / ('%s-%s.jpg' % (slug, lang))).write_bytes(loc_img.read_bytes())
        img = '/assets/articles/%s-%s.jpg' % (slug, lang)
    out = [head(art, lang, slug, langs), shell_top]
    out.append('<main id="main"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">%s</a> › <a href="/%s">%s</a></nav>' % (cfg['start'], cfg['dir'], cfg['name']))
    out.append('<article itemscope itemtype="https://schema.org/Article"><div class="art-head"><div class="kicker">%s</div><h1 itemprop="headline">%s</h1><p class="deck">%s</p>' % (
        build.esc(art['kicker']), build.esc(art['title']), build.esc(art['dek'])))
    out.append('<p class="byline">%s · <time datetime="%s">%s</time> · %d %s</p></div>' % (
        build.esc(cfg['byline']), art['published'], date_fmt(art['published'], lang), mins, cfg['mins']))
    out.append('<figure class="hero-fig"><img src="%s" alt="%s" width="1600" height="900" fetchpriority="high" decoding="async"><figcaption>%s</figcaption></figure>' % (
        img, build.esc(art['hero']['alt']), build.esc(art['hero']['caption'])))
    out.append(switcher(lang, slug, langs))
    out.append('<div class="tldr"><b>%s</b><ul>%s</ul></div>' % (cfg['tldr'], ''.join('<li>%s</li>' % build.inline(k) for k in art['key_takeaways'])))
    tocs = ''.join('<a href="#%s">%s</a>' % (i, build.esc(t)) for i, t in toc)
    extra_toc = '<a href="#quellen">%s</a>' % cfg['sources'] + ('<a href="#faq">%s</a>' % cfg['faq'] if art.get('faq') else '')
    out.append('<div class="art"><aside class="toc" aria-label="%s"><b>%s</b>%s%s</aside><div class="body" itemprop="articleBody">%s' % (cfg['toc'], cfg['toc'], tocs, extra_toc, body))
    out.append('<h2 id="quellen">%s</h2><ol class="refs">%s</ol>' % (cfg['sources'], ''.join(
        '<li id="q%d"><a href="%s" rel="noopener">%s</a>, %s%s</li>' % (
            i + 1, build.esc(s['url']), build.esc(s['title']), build.esc(s['publisher']),
            (' (%s %s)' % (cfg['accessed'], build.esc(s['accessed']))) if s.get('accessed') else '')
        for i, s in enumerate(art['sources']))))
    out.append('</div></div></article>')
    if art.get('faq'):
        out.append('<section class="faq" id="faq"><div class="wrap"><div class="sec-h"><h2>%s</h2></div>%s</div></section>' % (
            cfg['faq'], ''.join('<details><summary>%s</summary><p>%s</p></details>' % (build.esc(q['q']), build.inline(q['a'])) for q in art['faq'])))
    out.append('<section class="block"><div class="wrap"><p class="lang-switch"><b>%s</b> <a href="%s" hreflang="de" lang="de">%s</a> · <a href="/%s">%s</a></p>'
               '<p class="method-note">%s</p></div></section>' % (cfg['switch'], de_url(slug), 'Deutsch', cfg['dir'], cfg['all'], cfg['machine']))
    out.append('</div></main>')
    out.append(shell_bottom)
    return render_citations('\n'.join(out), art['sources'])


def patch_german(slug, langs):
    p = ROOT / ('%s.html' % slug)
    if not p.exists():
        return False
    html = p.read_text(encoding='utf-8')
    html = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">)+', hreflang_block(slug, langs), html, count=1)
    cfg_de = {'switch': 'Diesen Beitrag gibt es auch auf'}
    de_names = {'en': 'Englisch', 'es': 'Spanisch', 'nl': 'Niederländisch'}
    names = ', '.join('<a href="%s" hreflang="%s" lang="%s">%s</a>' % (
        loc_url(l, slug), l, LANGS[l]['html'], de_names.get(l, LANGS[l]['name'])) for l in ORDER if l in langs and l != 'de')
    line = '<p class="lang-switch"><b>%s</b> %s</p>' % (cfg_de['switch'], names)
    if re.search(r'<p class="lang-switch">.*?</p>', html, re.S):
        html = re.sub(r'<p class="lang-switch">.*?</p>', line, html, count=1, flags=re.S)
    elif '<div class="tldr">' in html:
        html = html.replace('<div class="tldr">', line + '<div class="tldr">', 1)
    p.write_text(html, encoding='utf-8')
    return True


def write_sitemap(lang):
    cfg = LANGS[lang]
    d = ROOT / cfg['dir']
    urls = []
    for f in sorted(d.rglob('index.html')):
        rel = f.parent.relative_to(d)
        urls.append('%s/%s/%s' % (BASE, cfg['dir'], (str(rel) + '/') if str(rel) != '.' else ''))
    body = ''.join('<url><loc>%s</loc></url>' % u for u in urls)
    (d / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n' % body, encoding='utf-8')
    return len(urls)


def write_feed(lang, arts):
    cfg = LANGS[lang]
    # Deterministic: newest article date, so a nightly rebuild does not churn the feed.
    newest = max((datetime.fromisoformat(a['published']) for a in arts), default=datetime.now().astimezone())
    now = newest.strftime('%a, %d %b %Y %H:%M:%S %z')
    items = ''.join('<item><title>%s</title><link>%s</link><guid>%s</guid><description>%s</description><pubDate>%s</pubDate></item>' % (
        build.esc(a['title']), loc_url(lang, a['slug']), loc_url(lang, a['slug']), build.esc(a['dek']),
        datetime.fromisoformat(a['published']).strftime('%a, %d %b %Y %H:%M:%S %z')) for a in arts)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>KI Fachblatt (%s)</title><link>%s/%s/</link>'
           '<description>KI Fachblatt, %s</description><language>%s</language><lastBuildDate>%s</lastBuildDate>%s</channel></rss>\n') % (
        cfg['name'], BASE, cfg['dir'], cfg['name'], cfg['hreflang'], now, items)
    (ROOT / cfg['dir'] / 'feed.xml').write_text(xml, encoding='utf-8')


def main():
    if not SRC.exists():
        print('i18n: no content/i18n, nothing to do')
        return
    page, shell_top, shell_bottom = shell()
    by_lang = {}
    slugs = set()
    for f in sorted(SRC.glob('*/*.json')):
        art = json.loads(f.read_text(encoding='utf-8'))
        lang = f.parent.name
        if lang not in LANGS:
            print('i18n: unknown language folder %s' % lang)
            continue
        art['slug'] = f.stem
        by_lang.setdefault(lang, []).append(art)
        slugs.add(f.stem)
    new_urls = []
    for slug in sorted(slugs):
        has_de = (ROOT / ('%s.html' % slug)).exists()
        langs = (['de'] if has_de else []) + [l for l in ORDER[1:] if any(a['slug'] == slug for a in by_lang.get(l, []))]
        for lang in langs:
            if lang == 'de':
                continue
            art = next(a for a in by_lang[lang] if a['slug'] == slug)
            out = ROOT / LANGS[lang]['dir'] / slug / 'index.html'
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render(lang, art, slug, langs, shell_top, shell_bottom), encoding='utf-8')
            new_urls.append(loc_url(lang, slug))
        if has_de:
            patch_german(slug, langs)
        print('i18n: %s -> %s' % (slug, ', '.join(langs)))
    for lang in by_lang:
        n = write_sitemap(lang)
        write_feed(lang, sorted(by_lang[lang], key=lambda a: a['published'], reverse=True))
        print('i18n: %s sitemap with %d urls, feed with %d items' % (lang, n, len(by_lang[lang])))
    idx = ROOT / 'data' / 'indexnow-urls.txt'
    if idx.exists() and new_urls:
        have = set(x.strip() for x in idx.read_text(encoding='utf-8').splitlines())
        with idx.open('a', encoding='utf-8') as fh:
            for u in new_urls:
                if u not in have:
                    fh.write(u + '\n')


if __name__ == '__main__':
    main()
