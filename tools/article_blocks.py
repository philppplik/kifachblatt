"""Editorial JSON blocks, stdlib only. See docs/ARTIKEL.md and docs/beispiel.json."""
import math
import re
from html import escape as esc
from pathlib import Path

COLORS = ['#3067ff', '#fa494c', '#9740cd', '#fabf49', '#d67900']
MEDIA = {
    'image': ('jpg','jpeg','png','webp','avif'), 'video': ('mp4','webm'),
    'audio': ('mp3','ogg','m4a','wav'), 'track': ('vtt',)
}
TEXT = {
    'p': 'x', 'h2': 'x', 'h3': 'x', 'callout': 'x', 'quote': 'x', 'code': 'x',
    'figure': 'alt caption', 'image': 'alt caption', 'chart': 'alt caption',
    'video': 'caption transcript', 'audio': 'caption transcript', 'details': 'title x',
    'pullquote': 'x', 'metric': 'value label', 'ad': 'slot', 'diagram': 'title caption',
    'columns': '', 'ul': '', 'ol': '', 'table': '', 'gallery': 'caption'
}
GUIDE = ('<!-- Artikel-JSON · content/articles/{slug}.json · body in Lesereihenfolge. '
         'Beispiel: {{"t":"columns","ratio":"2:1","columns":[[{{"t":"p","x":"Text"}}],'
         '[{{"t":"metric","value":"42 %","label":"Anteil"}}]]}}. '
         'chart: bar, column, line, donut, stacked. diagram: flow, timeline. '
         'image, gallery, video, audio, ad, details und weitere Blöcke: '
         'docs/ARTIKEL.md und docs/beispiel.json. -->')


def walk(blocks):
    for b in blocks:
        yield b
        if b['t'] == 'columns':
            for column in b['columns']:
                yield from walk(column)
        if b['t'] == 'gallery':
            yield from b['images']


def text_parts(block):
    for key in ('x','title','caption','transcript','label','value','alt','credit','source'):
        if block.get(key):
            yield str(block[key])
    yield from block.get('items', [])
    for step in block.get('steps', []):
        yield step['title']
        yield step['x']
    for row in block.get('rows', []):
        yield from map(str, row)


def check_asset(path, kind):
    if not isinstance(path, str) or not re.fullmatch(r'/assets/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.[a-z0-9]+',path):
        raise ValueError(f'{kind}: lokaler Pfad /assets/… erforderlich')
    if path.rsplit('.',1)[1] not in MEDIA[kind] or not Path(path[1:]).is_file():
        raise ValueError(f'{kind}: Dateityp oder Datei prüfen ({path})')


def require_text(obj, fields):
    for key in fields.split():
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            raise ValueError(f'{key}: Text fehlt')


def check_chart(b):
    labels, series, kind = b.get('labels'), b.get('series'), b.get('kind','bar')
    if kind not in ('bar','column','line','donut','stacked'):
        raise ValueError('unbekannter Diagrammtyp')
    if not isinstance(labels,list) or not labels or not all(isinstance(s,str) for s in labels):
        raise ValueError('labels: Textliste erwartet')
    if not isinstance(series,list) or not series:
        raise ValueError('series fehlt')
    nums = []
    for row in series:
        require_text(row,'name')
        values = row.get('values')
        if not isinstance(values,list) or len(values) != len(labels):
            raise ValueError('Anzahl der Werte muss zu labels passen')
        for v in values:
            if v is None and kind in ('bar','column','line'):
                continue
            if type(v) not in (int,float) or not math.isfinite(v):
                raise ValueError('nur endliche Zahlen erlaubt')
            nums.append(v)
    if not nums:
        raise ValueError('keine Messwerte')
    if kind in ('donut','stacked'):
        if min(nums)<0 or len(series)>5:
            raise ValueError('nur positive Anteile oder Null, maximal fünf Serien')
        if kind=='donut' and (len(series)!=1 or len(labels)>5 or not sum(nums)):
            raise ValueError('donut braucht eine Serie, 1 bis 5 Anteile und eine positive Summe')
        if kind=='stacked' and any(sum(row)<=0 for row in zip(*(s['values'] for s in series))):
            raise ValueError('jede Gruppe braucht eine positive Summe')
    for key in ('min','max'):
        if key in b and (type(b[key]) not in (int,float) or not math.isfinite(b[key])):
            raise ValueError(f'{key}: Zahl erwartet')
    if b.get('max',max(nums)) < max(nums) or (kind=='line' and b.get('min',min(nums))>min(nums)):
        raise ValueError('Achsenbereich schneidet Werte ab')


def validate(blocks):
    slots = set()

    def check(b, nested=False):
        if not isinstance(b,dict) or b.get('t') not in TEXT:
            raise ValueError('unbekannter Block')
        t = b['t']
        require_text(b,TEXT[t])
        if nested and t in ('columns','ad','h2'):
            raise ValueError(f'{t} ist nur auf oberster Ebene erlaubt')
        if t == 'chart':
            check_chart(b)
        elif t == 'figure':
            file = b.get('file','')
            if not re.fullmatch(r'[\w.-]+\.jpe?g',file,re.I) or not (Path('content/images') / file).is_file():
                raise ValueError('JPEG unter content/images fehlt')
        elif t in ('image','video','audio'):
            check_asset(b.get('src'),t)
            if t != 'audio':
                for key in ('width','height'):
                    if type(b.get(key)) is not int or b[key] <= 0:
                        raise ValueError(f'{key}: positive ganze Zahl erwartet')
            if t=='video':
                if b.get('poster'):
                    check_asset(b['poster'],'image')
                if b.get('track'):
                    check_asset(b['track'],'track')
        elif t=='columns':
            cols=b.get('columns')
            if not isinstance(cols,list) or len(cols) not in (2,3):
                raise ValueError('zwei oder drei Spalten erwartet')
            if b.get('ratio','equal') not in (('equal','1:2','2:1') if len(cols)==2 else ('equal',)):
                raise ValueError('ungültiges Spaltenverhältnis')
            for col in cols:
                if not isinstance(col,list) or not col:
                    raise ValueError('Spalte braucht eine Blockliste')
                for child in col:
                    check(child,True)
        elif t=='gallery':
            images=b.get('images')
            if not isinstance(images,list) or not 2 <= len(images) <= 6:
                raise ValueError('Galerie braucht 2 bis 6 Bilder')
            for image in images:
                if image.get('t')!='image':
                    raise ValueError('Galerie erwartet image')
                check(image,True)
        elif t=='diagram':
            if b.get('kind','flow') not in ('flow','timeline') or not isinstance(b.get('steps'),list) or len(b['steps'])<2:
                raise ValueError('flow oder timeline mit mindestens zwei Schritten erwartet')
            for step in b['steps']:
                require_text(step,'title x')
        elif t=='ad':
            if b['slot'] not in ('inline','inline2','inline3') or b['slot'] in slots:
                raise ValueError('eindeutiger Slot inline, inline2 oder inline3 erwartet')
            slots.add(b['slot'])
        elif t in ('ul','ol') and (not isinstance(b.get('items'),list) or not all(isinstance(x,str) for x in b['items'])):
            raise ValueError('items: Textliste erwartet')
        elif t=='table':
            head, rows = b.get('head'), b.get('rows')
            if not isinstance(head,list) or not head or not isinstance(rows,list) or not rows:
                raise ValueError('Tabellenkopf und Zeilen als Listen angeben')
            if any(not isinstance(row,list) or len(row)!=len(head) for row in rows):
                raise ValueError('Tabellenkopf und Zeilen müssen gleich lang sein')
        if 'ai_generated' in b and not isinstance(b['ai_generated'],bool):
            raise ValueError('ai_generated braucht true oder false')
        if 'ai_label' in b and not isinstance(b['ai_label'],bool):
            raise ValueError('ai_label braucht true oder false')
        if t=='quote' and b.get('url') and not re.fullmatch(r'https?://[^\s]+|/(?!/)[^\s]+',b['url']):
            raise ValueError('ungültiger Zitatlink')
        for name in ('title','source','credit','cite','unit','x_label','y_label','caption','lang'):
            if name in b and not isinstance(b[name],str):
                raise ValueError(f'{name}: Text erwartet')

    if not isinstance(blocks,list) or not blocks:
        raise ValueError('body muss eine nichtleere Liste sein')
    for i,b in enumerate(blocks):
        try:
            check(b)
        except (ValueError,TypeError,AttributeError,OverflowError) as exc:
            raise ValueError(f'body[{i}]: {exc}') from exc


def proportions(b, fmt):
    """Use the same legend, source and accessible data table as standard charts."""
    labels, series = b['labels'], b['series']
    label = esc(b['alt'])
    if b['kind']=='donut':
        values = series[0]['values']
        start = 0
        circles, key = [], []
        for i,(name,v) in enumerate(zip(labels,values)):
            pct=v/sum(values)*100
            circles.append(f'<circle cx="60" cy="60" r="46" fill="none" stroke="{COLORS[i]}" stroke-width="23" '
                           f'pathLength="100" stroke-dasharray="{pct} {100-pct}" stroke-dashoffset="{-start}"/>')
            key.append(f'<li><i style="background:{COLORS[i]}"></i>{esc(name)} · {fmt(v)}{esc(b.get("unit",""))} ({fmt(pct)} %)</li>')
            start+=pct
        return (f'<div class="ring"><svg viewBox="0 0 120 120" role="img" aria-label="{label}">'
                f'<g transform="rotate(-90 60 60)">{"".join(circles)}</g></svg><ul>{"".join(key)}</ul></div>')
    rows=[]
    for name, row in zip(labels,zip(*(s['values'] for s in series))):
        segments=''.join(f'<span style="flex:{v};background:{COLORS[i]}"></span>'
                         for i,v in enumerate(row) if v)
        values=' · '.join(f'{esc(s["name"])} {fmt(v/sum(row)*100)} %' for s,v in zip(series,row))
        rows.append(f'<b>{esc(name)}</b><div aria-hidden="true">{segments}</div><small>{values}</small>')
    return f'<div class="stacked">{"".join(rows)}</div>'


def render(b, inline, children):
    t = b['t']
    if t=='columns':
        ratio={'equal':'even','2:1':'left','1:2':'right'}[b.get('ratio','equal')]
        cols=''.join('<div>'+children(col)+'</div>' for col in b['columns'])
        return f'<div class="story-grid {ratio}">{cols}</div>'
    if t=='ad':
        return f'<!-- Redaktioneller Anzeigenplatz --><div data-ad-slot="{b["slot"]}" data-manual></div>'
    if t=='details':
        return f'<details class="explain"><summary>{esc(b["title"])}</summary><p>{inline(b["x"])}</p></details>'
    if t=='pullquote':
        by=f'<figcaption>{esc(b["cite"])}</figcaption>' if b.get('cite') else ''
        return f'<figure class="pull"><blockquote>{inline(b["x"])}</blockquote>{by}</figure>'
    if t=='metric':
        note=f'<small>{inline(b["source"])}</small>' if b.get('source') else ''
        return f'<div class="stat"><strong>{esc(b["value"])}</strong>{inline(b["label"])}{note}</div>'
    if t=='diagram':
        steps=''.join(f'<li><b>{esc(step["title"])}</b>{inline(step["x"])}</li>' for step in b['steps'])
        return (f'<figure class="process {b.get("kind","flow")}"><figcaption><b>{esc(b["title"])}</b>'
                f'{inline(b["caption"])}</figcaption><ol>{steps}</ol></figure>')
    if t=='gallery':
        return f'<figure class="gallery"><div>{children(b["images"])}</div><figcaption>{inline(b["caption"])}</figcaption></figure>'
    if t not in ('image','audio','video'):
        raise ValueError(t)
    src = esc(b['src'])
    size = '' if t=='audio' else f' width="{b["width"]}" height="{b["height"]}"'
    if t=='image':
        media=f'<img src="{src}"{size} alt="{esc(b["alt"])}" loading="lazy" decoding="async">'
    else:
        poster=f' poster="{esc(b["poster"])}"' if t=='video' and b.get('poster') else ''
        track=f'<track kind="captions" src="{esc(b["track"])}" srclang="de" label="Deutsch" default>' if t=='video' and b.get('track') else ''
        media=(f'<{t} controls preload="none" src="{src}"{size}{poster}>{track}<a href="{src}">Datei öffnen</a></{t}>'
               f'<details><summary>Textfassung</summary><p>{inline(b["transcript"])}</p></details>')
    credit = ' · '+esc(b['credit']) if b.get('credit') else ''
    if b.get('ai_generated') and b.get('ai_label', True):
        credit += ' · KI-generiert'
    return f'<figure class="fig story-media">{media}<figcaption>{inline(b["caption"])}{credit}</figcaption></figure>'
