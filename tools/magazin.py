"""Static magazine templates. Run from repository root after the editorial build."""
import html
import footer
import editions
import quellen
import json
import re
from datetime import datetime
from pathlib import Path

from build import BASE, head, slugify

E = html.escape
ASSETS = '/assets/magazin/'
voices = json.loads(Path('content/stimmen.json').read_text(encoding='utf8'))
PAUL = '/assets/philipp-paulik-portrait-bibliothek-gruene-lampen-400.jpg'


def read(path):
    return Path(path).read_text(encoding='utf8')


def write(path, text):
    p = Path(path)
    if not p.exists() or read(p) != text:
        p.write_bytes(text.encode('utf8'))


def data(path):
    return json.loads(read(path))


def schema(obj):
    return json.dumps({'@context': 'https://schema.org', **obj}, ensure_ascii=False).replace('<', '\\u003c')


def icon(name):
    paths = {
        'Suche': '<circle cx="10.5" cy="10.5" r="7.5"/><path d="m16 16 5 5"/>',
        'Merkliste': '<path d="M5 21V4q0-1 1-1h12q1 0 1 1v17l-7-5z"/>',
        'Newsletter': '<rect x="2" y="4" width="20" height="16" rx="1"/><path d="m3 6 9 7 9-7"/>',
        'Menü': '<path d="M2 5h20M2 12h20M2 19h20"/>',
        'Trend': '<path d="M2 18l7-7 4 4 9-10m-7 0h7v7"/>',
        'Weiter': '<path d="M3 12h18m-7-7 7 7-7 7"/>',
        'Hören': '<path d="M3 17v-5a9 9 0 0 1 18 0v5M3 13h4v8H5a2 2 0 0 1-2-2zM21 13h-4v8h2a2 2 0 0 0 2-2z"/>'
    }
    return ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8" aria-hidden="true">'
            + paths[name] + '</svg>')


def mast():
    links = [('/', 'Magazin'), ('/news/', 'KI-News'), ('/themen', 'Themen'),
             ('/modell-atlas', 'Modell-Atlas'), ('/glossar', 'Glossar'), ('/redakteur/', 'Redaktion')]
    nav = ''.join(f'<a href="{url}">{name}</a>' for url, name in links)
    return f'''<header class="mast"><div class="wrap imprint">
<a class="brand" href="/"><img src="/assets/logo.svg" alt="" width="44" height="44">KI Fachblatt</a>
<button class="nav-toggle" aria-label="Menü" aria-expanded="false" aria-controls="menu" hidden>{icon("Menü")}</button>
<nav id="menu" aria-label="Hauptnavigation">{nav}<a class="nav-letter" href="/newsletter">Newsletter</a></nav>
<div class="utilities"><a href="/suche" aria-label="Suche">{icon("Suche")}</a><a href="/merkliste" aria-label="Merkliste">{icon("Merkliste")}</a>
<a class="letter" href="/newsletter" aria-label="Newsletter">{icon("Newsletter")}<span>Newsletter</span></a></div>
</div></header>'''


def title_image():
    return (f'<img class="cover-art" src="{ASSETS}titel-1560.webp" srcset="{ASSETS}titel-720.webp 720w, '
            f'{ASSETS}titel-1560.webp 1560w" sizes="(max-width: 860px) 94vw, (max-width: 1340px) 58vw, 760px" '
            'width="1560" height="780" alt="Ein antiker Marmorkopf löst sich in digitale Fragmente auf." fetchpriority="high">')


def tile(number, lazy=True):
    loading = ' loading="lazy"' if lazy else ''
    return f'<img src="{ASSETS}bild-{number}.webp" width="412" height="412" alt=""{loading}>'


def controls(url):
    return (f'<div class="story-tools"><button data-save="{url}" aria-pressed="false" hidden>{icon("Merkliste")}<span>Merken</span></button>'
            f'<button data-voice="{url}" hidden>{icon("Hören")}<span>Anhören</span></button><small role="status"></small></div>')


def heading(title, url, label):
    return f'<div class="rubric"><h2>{title}</h2><a href="{url}">{label} {icon("Weiter")}</a></div>'


def dossier_image(d):
    if d['slug']=='sprachmodelle':
        return f'<img src="{ASSETS}titel-720.webp" width="720" height="360" alt="Marmorkopf mit digitaler Tonspur." loading="lazy">'
    if d.get('cover'):
        return f'<img src="{ASSETS}{d["cover"]}.webp" width="800" height="450" alt="{E(d["alt"])}" loading="lazy">'
    return tile(d["image"])


def dossier_grid(items):
    return '<div class="features">' + ''.join(
        f'<article><a href="/thema/{d["slug"]}">{dossier_image(d)}<span class="cap">{E(d["name"])}</span>'
        f'<h3>{E(d["title"])}</h3></a><p>{E(d["intro"])}</p></article>' for d in items) + '</div>'


def front(cards, dossiers):
    d = dossiers[0]
    date = datetime.strptime(cards[0]['date'], '%d.%m.%Y')
    day = 'Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag'.split()[date.weekday()]
    month = 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split()[date.month-1]
    topics = ''.join(f'<a href="/thema/{t["slug"]}">{E(t["name"])}</a>' for t in dossiers[:5])
    news = ''
    pool = [4, 0, 3, 5, 2, 1, 8, 7, 6]
    for item in cards[:5]:
        slug = item['slug']
        story = data('content/articles/' + slug + '.json')
        time = story['published']
        label = 'Forschung' if item['topic'] == 'Überblick' else item['topic']
        tags = ('server|such|elastic', 'sprache|audio', 'agent|roboter|modell', 'chip|onnx|tensor',
                'pdf|dokument', 'weltmodell|3d|video', 'orbit', 'benchmark|test', 'bild')
        art = next((i for i in pool if re.search(tags[i], item['title'], re.I)), pool[0])
        pool.remove(art)
        picture = tile(art,False)
        if item.get('custom'):
            picture = f'<img src="{E(item["image"])}" alt="" width="800" height="450">'
        stamp = time[11:16] + ' Uhr' if item['date'] == cards[0]['date'] else item['date'][:6]
        news += f'''<li><a href="/{slug}"><div><div class="stamp"><time datetime="{time}">{stamp}</time> · <span>{E(label)}</span></div>
<h3>{E(item["title"])}</h3></div>{picture}</a></li>'''
    return f'''<div class="wrap edition">
<div class="dateline"><nav aria-label="Im Fokus"><strong>{icon("Trend")}Im Fokus</strong>{topics}</nav>
<time datetime="{date.date()}">{day}, {date.day}. {month} {date.year}</time></div>
<div class="spread">
<article class="lead-story"><a href="/thema/sprachmodelle">{title_image()}
<div class="cue"><span class="cap">Titelgeschichte</span><span>Sprachmodelle</span></div>
<h1>{E(d["title"])}</h1></a><p>{E(d["intro"])}</p>
<div class="signature"><a href="/redakteur/"><img src="/assets/logo-mark-color.svg" width="24" height="24" alt="">Redaktion KI Fachblatt</a>{controls("/thema/sprachmodelle")}</div></article>
<section class="bulletin" aria-label="Aktuelle Beiträge">{heading("Aktuell", "/#archiv", "Alle Beiträge")}<ol>{news}</ol></section>
</div>
</div>'''


def article_link(slug):
    body = read(slug+'.html')
    text = re.search(r'<h1\b[^>]*>(.*?)</h1>', body, re.S)[1]
    label = E(html.unescape(re.sub('<[^>]+>', ' ', text)).strip())
    return f'<a class="reading" href="/{slug}">{label}{icon("Weiter")}</a>'


def dossier_page(d, neighbor):
    slug = '/thema/' + d['slug']
    parts = ''.join(f'<h2 id="teil-{i}">{E(h)}</h2>' + ''.join(f'<p>{E(s)}</p>' for s in ps)
                    for i, (h, *ps) in enumerate(d['sections'], 1))
    toc = ''.join(f'<a href="#teil-{i}">{E(section[0])}</a>' for i, section in enumerate(d['sections'], 1))
    links = ''.join(article_link(s) for s in d['links'])
    source = ''
    if d.get('source'):
        label, url = d['source']
        source = f'<p class="reference">Hintergrund · {quellen.pill(url,label)} {E(label)}</p>'
    if d['slug'] == 'sprachmodelle':
        exercise = """<div class="exercise"><span class="cap">Selbsttest · Beleg oder Annahme?</span>
        <strong>„Der Zug fuhr am Mittwoch in Köln ab.“ Was lässt sich daraus sicher schließen?</strong>
        <details><summary>Der Zug kam am Mittwoch an.</summary><p>Das bleibt offen. Der Wochentag bezieht sich nur auf die Abfahrt.</p></details>
        <details><summary>Am Mittwoch gab es eine Abfahrt in Köln.</summary><p>Richtig. Ort und Wochentag stehen im Satz. Für diese Antwort brauchst du keine Zusatzannahme.</p></details>
        <details><summary>Der Zug fuhr nach Bonn.</summary><p>Die Frage nennt Bonn. Der Satz verrät aber kein Ziel. Eine Ortsangabe in der Frage ist noch kein Beleg.</p></details></div>"""
        parts = parts.replace('<h2 id="teil-4">', exercise + '<h2 id="teil-4">')
    picture = title_image() if slug.endswith('/sprachmodelle') else dossier_image(d)
    return f'''<article class="dossier">
<nav class="crumbs" aria-label="Brotkrumen"><a href="/">Magazin</a> / <a href="/themen">Themen</a> / {E(d["name"])}</nav>
<div class="opener"><div><div class="cap">Dossier · {E(d["name"])}</div><h1>{E(d["title"])}</h1><p>{E(d["intro"])}</p>
{controls(slug)}</div>{picture}</div>
<div class="columns"><aside class="contents"><b>In diesem Dossier</b>{toc}<a href="#weiter">Weiterlesen</a></aside>
<div class="prose"><div class="answer"><b>Kurz erklärt</b><p>{E(d["answer"])}</p></div>
{parts}{source}<p class="reference"><a href="/redaktion">Redaktion KI Fachblatt</a> · Mit KI-Unterstützung erstellt · <a href="/transparenz">Transparenz</a></p>
<h2 id="weiter">Weiterlesen</h2>{links}<a class="next-story" href="/thema/{neighbor["slug"]}"><span class="cap">Nächstes Dossier</span>{E(neighbor["title"])} {icon("Weiter")}</a></div></div></article>'''


def portrait(i):
    return f'<img src="{ASSETS}profil-{i}.webp" width="244" height="244" alt="Illustration von {E(voices[i][0])}" loading="lazy">'


def voice_url(i):
    return '/redakteur/' + slugify(voices[i][0])


def voice_page(i):
    name, beat, question, bio, theme, link = voices[i]
    other = (i+1) % len(voices)
    return f'''<nav class="crumbs" aria-label="Brotkrumen"><a href="/redakteur/">Redaktion</a> / Stimmen</nav>
<article class="profile"><div class="person">{portrait(i)}<div><div class="cap">{E(beat)}</div>
<h1>{E(name)}</h1><p>{E(bio)}</p><a href="/thema/{theme}">Dossier entdecken {icon("Weiter")}</a></div></div>
<div class="perspective"><div><span class="cap">Leitfrage</span><blockquote>{E(question)}</blockquote></div>
<div><h2>Lesetipps zum Schwerpunkt</h2>{article_link("thema/"+theme)}{article_link(link)}</div></div>
<p class="reference">Name, Porträt und Profil sind erfunden. Die Lesetipps stammen aus dem Archiv. Verantwortlich ist <a href="/redakteur/philipp-paulik">Philipp Paulik</a>.</p>
<a class="reading" href="{voice_url(other)}">Nächstes Profil · {E(voices[other][0])}{icon("Weiter")}</a></article>'''


def directory():
    people = ''.join(f'<a href="{voice_url(i)}">{portrait(i)}<strong>{E(name)}</strong><span>{E(beat)}</span></a>'
                     for i, (name, beat, *_) in enumerate(voices))
    return f'''<div class="person" id="profile"><img src="{PAUL}" alt="Philipp Paulik" width="400" height="400">
<div><span class="cap">Herausgeber · Philipp Paulik</span><h1>Die Redaktion</h1><p>Wer hinter dem KI Fachblatt steht, wie wir arbeiten und wie du uns erreichst.</p>
<a href="/redakteur/philipp-paulik">Zum Profil {icon("Weiter")}</a> · <a href="/redaktion">Grundsätze</a></div></div>
<section class="voices"><h2>Stimmen des Fachblatts</h2><p>20 fiktive Autorenprofile mit illustrierten Porträts. Jede Figur stellt eine Frage und führt zu passenden Beiträgen im Archiv.</p><div>{people}</div></section>'''


def responsive(match):
    image = match[1]
    thumb = image[:-4] + '-800.jpg'
    if not Path(thumb[1:]).is_file():
        return match[0]
    sizes = '(max-width: 1050px) 94vw, 1000px'
    return f'<img src="{image}" srcset="{thumb} 800w, {image} 1600w" sizes="{sizes}"'


def metadata(body, path):
    """Fill missing fields, keeping article-specific images and JSON-LD intact."""
    head, sep, rest = body.partition('</head>')
    if not sep or 'name="robots" content="noindex' in head:
        return body
    canonical = re.search(r'<link [^>]*rel="canonical"[^>]*>',head)
    title = re.search(r'<title>(.*?)</title>',head,re.S)
    if not canonical or not title:
        return body
    url = re.search('href="([^"]+)"',canonical[0])[1]
    description = re.search(r'<meta [^>]*name="description"[^>]*>',head)
    desc = re.search('content="([^"]*)"',description[0])[1] if description else title[1]
    if 'application/ld+json' not in head:
        node = {'@type':'WebPage','name':html.unescape(title[1]),'url':url,
                'description':html.unescape(desc),'isPartOf':{'@type':'WebSite','url':BASE+'/','name':'KI Fachblatt'}}
        head += f'<script type="application/ld+json">{schema(node)}</script>'
    directory = path.parts[0].removesuffix('.html')
    cover = {'unternehmen':'unternehmen','modell-atlas':'atlas','ki-modelle':'modelle','benchmarks':'tests'}.get(directory)
    fallback = BASE + (ASSETS + cover + '.jpg' if cover else '/assets/kifachblatt-og.png')
    image = re.search(r'<meta [^>]*property="og:image"[^>]*>',head)
    src = re.search('content="([^"]*)"',image[0])[1] if image else fallback
    fields = {'og:site_name':'KI Fachblatt','og:type':'website','og:title':title[1],
              'og:description':desc,'og:url':url,'og:image':src,
              'twitter:card':'summary_large_image','twitter:image':src}
    for key, value in fields.items():
        attr = 'property' if key.startswith('og:') else 'name'
        if f'{attr}="{key}"' not in head:
            head += f'<meta {attr}="{key}" content="{value}">'
    return head + sep + rest


def install():

    dossiers = data('content/dossiers.json')
    shell = read('halluzinationen.html')
    top = shell[shell.index('<body>'):shell.index('<main id="main">')]
    bottom = shell[shell.index('</main>'):]
    index = data('search-index.json')
    sitemap = re.sub(r'<url><loc>https://kifachblatt\.de/suche</loc>.*?</url>\s*','', read('sitemap.xml'),flags=re.S)
    llms = []
    docs = []

    def page(url, title, description, body, graph=None, image=None, searchable=True, text=''):
        nonlocal sitemap
        canon = BASE + url
        robots = 'index,follow,max-image-preview:large,max-snippet:-1' if searchable else 'noindex,follow'
        meta = head(title + ' | KI Fachblatt', description, canon, ld=schema(graph) if graph else None,
                    image=image, robots=robots)
        meta = re.sub('<link rel="author"[^>]+>', '', meta)
        style = '<link rel="stylesheet" href="/assets/monetization/consent.css">'
        content = meta.replace('</head>', style+'</head>') + top + '<main id="main"><div class="wrap">' + body + '</div>' + bottom
        write(url[1:] + '.html', content)
        if searchable:
            if f'<loc>{canon}</loc>' not in sitemap:
                sitemap = sitemap.replace('</urlset>', f'<url><loc>{canon}</loc></url>\n</urlset>')
            docs.append(dict(t=title,u=url,k='Dossier',d=description,g='',x=text,ts=0,dt=''))
            llms.append(f'- [{title}]({canon}): {description}')

    hub = '<div class="hub"><div class="cap">Dossiers</div><h1>KI-Themen</h1><p>Sechs Einstiege mit Beispielen, Quellen und weiterführenden Analysen.</p>' + dossier_grid(dossiers) + '</div>'
    entries = [{'@type':'ListItem','position':i,'name':d['title'],'url':BASE+'/thema/'+d['slug']} for i,d in enumerate(dossiers,1)]
    page('/themen','KI-Themen und Dossiers','Sprachmodelle, KI-Agenten, RAG, Benchmarks, Kosten und multimodale KI anhand konkreter Beispiele verstehen.',hub,
         {'@type':'CollectionPage','url':BASE+'/themen','name':'KI-Themen','mainEntity':{'@type':'ItemList','itemListElement':entries}})
    for i, d in enumerate(dossiers):
        url = '/thema/'+d['slug']
        image = BASE+ASSETS+('sprache.jpg' if i == 0 else d['slug']+'.jpg')
        trail = [('/', 'KI Fachblatt'), ('/themen','Themen'), (url,d['name'])]
        crumbs = [{'@type':'ListItem','position':n,'item':BASE+p,'name':t} for n,(p,t) in enumerate(trail,1)]
        graph = {'@graph':[{'@type':'WebPage','url':BASE+url,'name':d['title'],'description':d['answer'],'inLanguage':'de-DE',
                  'image':image,'isPartOf':{'@type':'CollectionPage','url':BASE+'/themen','name':'KI-Themen'}},
                  {'@type':'BreadcrumbList','itemListElement':crumbs}]}
        page(url,d['title'],d['intro'],dossier_page(d,dossiers[(i+1)%len(dossiers)]),graph,image,
             text=d['answer']+' '+' '.join(' '.join(s) for s in d['sections']))
    for i, (name, beat, _, bio, *_) in enumerate(voices):
        page(voice_url(i),name+' – '+beat,bio,voice_page(i),searchable=False)
    page('/merkliste','Merkliste','Deine auf diesem Gerät gespeicherten Artikel.',
         '<section class="hub"><span class="cap">Persönliches Archiv</span><h1>Merkliste</h1><p>Gespeichert in diesem Browser.</p>'
         '<div id="saved" aria-live="polite"><noscript>Bitte aktiviere JavaScript für deine Merkliste.</noscript></div></section>',searchable=False)
    paths = {d['u'] for d in docs}
    index['docs'] = [d for d in index['docs'] if d['u'] not in paths] + docs
    write('search-index.json',json.dumps(index,ensure_ascii=False,separators=(',',':')))
    write('sitemap.xml',sitemap)
    ll = re.sub(r'<!--DOSSIERS-->.*?<!--/DOSSIERS-->\s*','',read('llms.txt'),flags=re.S)
    write('llms.txt',ll.replace('## Lernpfade','<!--DOSSIERS-->\n## Dossiers\n\n'+'\n'.join(llms)+'\n<!--/DOSSIERS-->\n\n## Lernpfade',1))
    home = read('index.html')
    cards = [c for c in data('thema/archiv/index.json') if not c['slug'].startswith('thema/')]
    spread = front(cards, dossiers)
    def home_schema(match):
        graph = json.loads(match[1])
        for node in graph.get('@graph', []):
            if node.get('@type') == 'CollectionPage':
                node['hasPart'] = [
                    {'@type':'WebPage','name':dossiers[0]['title'],'url':BASE+'/thema/sprachmodelle'}
                ] + [{'@type':'Article','headline':a['title'],'url':BASE+'/'+a['slug']} for a in cards[:5]]
        return '<script type="application/ld+json">' + schema(graph) + '</script>'
    home = re.sub(r'<script type="application/ld\+json">(.*?)</script>',home_schema,home,count=1,flags=re.S)
    home = re.sub(r'<!--AUSGABE-->.*?<!--/AUSGABE-->',lambda _: '<!--AUSGABE-->'+spread+'<!--/AUSGABE-->',home,flags=re.S)
    write('index.html',home)
    staff = read('redakteur/index.html')
    invitation = re.search(r'<section class="er-callout">.*?</section>',staff,re.S)[0]
    staff = (staff[:staff.index('<main ')] + '<main id="main"><div class="wrap">' +
             directory() + invitation + '</div>' + staff[staff.index('</main>'):])
    staff = re.sub(r'<meta (?:property="og:image|name="twitter:image)[^>]*>', '', staff)
    staff = staff.replace('</head>',f'<meta property="og:image" content="{BASE}{PAUL}"><meta name="twitter:image" content="{BASE}{PAUL}"></head>')
    for path in ('redakteur/index.html','redakteur.html'):
        write(path,staff)
    header = mast()
    for path in Path('.').rglob('*.html'):
        if path.parts[0] == 'content':
            continue
        body = read(path)
        if '<header class="mast">' not in body:
            continue
        # Serve the same canonical URLs as the static host, including legacy references.
        body = body.replace('href="/berichte/"','href="/berichte"').replace('/datenschutz/#tagesbericht-anmeldung','/datenschutz#tagesbericht-anmeldung')
        body = re.sub(r'href="/artikel/([a-z0-9-]+)/"',lambda m: f'href="/{m[1]}"' if Path(m[1]+'.html').is_file() else m[0],body)
        if path.name == 'berichte.html':
            body = body.replace('<main class="rlp"', '<div class="rlp"').replace('</main><script src="/assets/leadwall.js','</div><script src="/assets/leadwall.js')
        if path.name == 'suche.html':
            body = re.sub(r'<meta name="robots" content="[^"]+">','<meta name="robots" content="noindex,follow">',body)
        if path != Path('index.html'):
            body = body.replace('<script src="/assets/home-archive-search.js" defer></script>', '')
        body = body.replace('Philipp Paulik.</h1>','Philipp Paulik</h1>')
        body = re.sub(r'<header class="mast">.*?</header>',lambda _:header,body,count=1,flags=re.S)
        body = body.replace('<main class="er">','<main id="main" class="er">')
        body = re.sub(r'<link rel="stylesheet" href="/assets/magazin/site.css">|<script defer src="/assets/magazin/site.js"></script>', '', body)
        if 'id="kfb-consent"' in body and '/assets/monetization/consent.css' not in body:
            body = body.replace('</head>', '<link rel="stylesheet" href="/assets/monetization/consent.css"></head>',1)
        body = body.replace('</head>','<link rel="stylesheet" href="/assets/magazin/site.css"><script defer src="/assets/magazin/site.js"></script></head>',1)
        body = re.sub(r'<img src="(/assets/articles/[^"]+\.jpg)"(?= alt="[^"]*" width="1600" height="900" fetchpriority="high")',responsive,body)
        body = footer.replace(body)
        body = editions.install(body, path.as_posix())
        chart_style = '<link rel="stylesheet" href="/assets/magazin/article.css">'
        body = body.replace(chart_style, '')
        if 'itemprop="articleBody"' in body:
            body = body.replace('</head>', chart_style+'</head>',1)
        body = body.replace('id="kfb-rss-title">Weitere Analysen','id="kfb-rss-title">Aus anderen Redaktionen')
        write(path, metadata(body, path))


if __name__ == '__main__':
    install()
