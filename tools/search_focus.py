"""KIFB search landing recommendations from editorial and licensed feed data."""
import datetime
import hashlib
import html
import json
import re
from itertools import zip_longest
from pathlib import Path
from urllib.parse import urlsplit

from licensed_news import AI, valid

CSS = """
.legal.kfb-search{max-width:none}
.kfb-search>p:first-of-type{max-width:70ch}
.kfb-focus{margin:28px 0 32px;--shown:1;--gap:12px}
.kfb-focus[hidden],.kfb-focus-controls[hidden]{display:none}
.kfb-focus-head{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.legal .kfb-focus-head h2{font-size:clamp(20px,3vw,27px);letter-spacing:-.025em;line-height:1.15;margin:0}
.kfb-focus-controls{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.kfb-focus-controls button{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:4px 10px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:13px;font-weight:650;background:var(--bg);color:var(--ink);cursor:pointer}
.kfb-focus-controls button:hover{border-color:var(--amber);color:var(--amber)}
.kfb-focus-controls button:focus-visible,.kfb-focus-card:focus-visible,.kfb-focus-track:focus-visible{outline:2px solid var(--amber);outline-offset:2px}.kfb-focus-card:focus-visible{outline-offset:-3px}
.kfb-focus-track{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - (var(--shown) - 1) * var(--gap)) / var(--shown));gap:var(--gap);overflow-x:auto;overscroll-behavior-inline:contain;scroll-snap-type:x mandatory;list-style:none;padding:5px 0 10px;margin:0}
.kfb-focus-track>li{min-width:0;scroll-snap-align:start}
.kfb-focus-card{display:flex;flex-direction:column;min-width:0;height:100%;padding:14px;border:1px solid var(--line);border-radius:13px;background:var(--bg2);color:var(--ink);overflow-wrap:anywhere;text-decoration:none}
.kfb-focus-card:hover{border-color:var(--amber);color:var(--ink)}.kfb-focus-card:hover strong{color:var(--amber)}
.kfb-focus-title{display:flex;gap:8px;align-items:flex-start;font-size:15px;line-height:1.3}
.kfb-focus-title strong{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;overflow:hidden}
.kfb-focus-title img,.kfb-focus-dot{width:20px;height:20px;display:inline-flex;align-items:center;justify-content:center;flex:none;object-fit:contain}
.kfb-focus-dot{border-radius:5px;background:var(--bg);color:var(--mute);font-size:12px;font-weight:750}
.kfb-focus-sub,.kfb-focus-excerpt{margin:8px 0 0;color:var(--mute);font-size:13px;line-height:1.38;display:-webkit-box;-webkit-box-orient:vertical;overflow:hidden}
.kfb-focus-sub{-webkit-line-clamp:2;color:var(--ink)}.kfb-focus-excerpt{-webkit-line-clamp:3}
.kfb-focus-domain{margin-top:auto;padding-top:12px;color:var(--mute);font-size:12px}
@media(min-width:800px){.kfb-focus{--shown:3;--gap:14px}}
@media(min-width:1050px){.kfb-focus{--shown:4}}
@media(min-width:1280px){.kfb-focus{--shown:5}}
"""
JS = r"""(() => {
  const box=document.querySelector('.kfb-focus'), input=document.getElementById('sq');
  if(!box||!input)return;
  const track=box.querySelector('.kfb-focus-track'), controls=box.querySelector('.kfb-focus-controls');
  const toggle=box.querySelector('[data-focus-toggle]');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  let paused=reduced.matches;
  controls.hidden=false;
  function paint() {
    toggle.textContent=paused?'Rotation starten':'Rotation pausieren';
  }
  function showWhenEmpty() { box.hidden=Boolean(input.value.trim()); }
  function move(direction,animate=true) {
    if(box.hidden)return;
    const items=[...track.children];
    if(items.length<2)return;
    const max=Math.max(0,track.scrollWidth-track.clientWidth);
    const step=items[1].offsetLeft-items[0].offsetLeft;
    if(max<2||step<1)return;
    const x=track.scrollLeft;
    const next=direction>0?(x>max-3?0:Math.min(max,x+step)):(x<3?max:Math.max(0,x-step));
    track.scrollTo({left:next,behavior:animate&&!reduced.matches?'smooth':'instant'});
  }
  function pause() {paused=true;paint();}
  toggle.addEventListener('click',()=>{paused=!paused;paint();});
  box.querySelector('[data-focus-prev]').addEventListener('click',()=>move(-1));
  box.querySelector('[data-focus-next]').addEventListener('click',()=>move(1));
  track.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'||e.pointerType==='pen')pause();},{passive:true});
  track.addEventListener('keydown',e=>{
    if(e.target===track&&(e.key==='ArrowLeft'||e.key==='ArrowRight')){
      e.preventDefault();move(e.key==='ArrowRight'?1:-1);
    }
  });
  input.addEventListener('input',showWhenEmpty);
  input.closest('form')?.addEventListener('submit',showWhenEmpty);
  input.addEventListener('search',showWhenEmpty);
  window.addEventListener('pageshow',showWhenEmpty);
  reduced.addEventListener?.('change',()=>{if(reduced.matches)pause();});
  let visible=true;
  if('IntersectionObserver' in window)new IntersectionObserver(items=>{
    visible=items.some(item=>item.isIntersecting);
  },{threshold:0.1}).observe(box);
  window.setInterval(()=>{
    if(!paused&&visible&&!document.hidden&&!box.hidden&&!box.matches(':hover')&&!box.contains(document.activeElement))move(1);
  },7000);
  paint(); showWhenEmpty();
})();"""


def esc(x):
    return html.escape(str(x),quote=True)


def plain(value, limit=230):
    s = str(value or '')
    s = re.sub(r'\[([^\]]+)\]\((?:https?://|/)[^)]*\)', r'\1', s)
    s = re.sub(r'\[\^?\d+(?:[ ,–-]+\d+)*\]', '', s)
    s = re.sub(r'\s+', ' ', re.sub(r'<[^>]*>|[*_`]', '', html.unescape(s))).strip()
    return s if len(s) <= limit else s[:limit].rsplit(' ', 1)[0] + ' …'


OWN_MARK = '<img width="20" height="20" src="/assets/favicon-32.png" alt="" decoding="async">'
EXTERNAL_MARK = ('<span class="kfb-focus-dot" aria-hidden="true">'
                 '<svg viewBox="0 0 16 16" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.5" '
                 'stroke-linecap="round" stroke-linejoin="round"><path d="M4 12 12 4M6 4h6v6"/></svg></span>')


def pick(articles, feed, now):
    own = []
    floor = now - datetime.timedelta(days=14)
    used = set()
    for a in sorted(articles, key=lambda a: a['_pub'], reverse=True):
        slug = a.get('slug', '')
        if a.get('sponsored') or a.get('section') == 'ueberblick' or not floor <= a['_pub'] <= now:
            continue
        if slug in used or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug) or not a.get('title'):
            continue
        excerpt = next((plain(b.get('x')) for b in a.get('body', []) if b.get('t') == 'p' and b.get('x')), '')
        subtitle = plain(a.get('dek'), 155)
        own.append(dict(url='/' + slug, title=plain(a['title'], 155), subtitle=subtitle,
                        excerpt=excerpt if excerpt != subtitle else '', domain='kifachblatt.de', external=False, mark=OWN_MARK))
        used.add(slug)
        if len(own) == 5:
            break

    external = []
    seen = set()
    latest = now.timestamp()
    earliest = (now - datetime.timedelta(days=7)).timestamp()
    denied = re.compile(r'heise-Angebot|Webinar|Anzeige|Gesponsert|Rabatt', re.I)
    # Use only the existing publisher-authorized RSS archive, not the searchable
    # internet or any unrelated aggregate. Use the feed teaser unmodified.
    candidates = sorted((i for i in feed if valid(i, 'kfb')), key=lambda i: i['ts'], reverse=True)
    for i in candidates:
        title = i['title']
        if not earliest <= i['ts'] <= latest or not AI.search(title) or denied.search(title):
            continue
        u = urlsplit(i['url'])
        clean = u._replace(query='', fragment='').geturl()
        if clean in seen:
            continue
        seen.add(clean)
        external.append(dict(url=i['url'], title=title, subtitle='', excerpt=i.get('teaser', ''),
                             domain='heise.de', external=True, mark=EXTERNAL_MARK))
        if len(external) == 5:
            break
    return [card for pair in zip_longest(own, external) for card in pair if card]


def card(row):
    subtitle = f'<span class="kfb-focus-sub">{esc(row["subtitle"])}</span>' if row['subtitle'] else ''
    excerpt = f'<span class="kfb-focus-excerpt">{esc(row["excerpt"])}</span>' if row['excerpt'] else ''
    attrs = ' target="_blank" rel="noopener noreferrer"' if row['external'] else ''
    return (f'<li><a class="kfb-focus-card" href="{esc(row["url"])}"{attrs}>'
            f'<span class="kfb-focus-title">{row["mark"]}<strong>{esc(row["title"])}</strong></span>'
            + subtitle + excerpt + f'<span class="kfb-focus-domain">{esc(row["domain"])}</span></a></li>')


def install(root, articles, now):
    root = Path(root)
    target = root / 'suche.html'
    content = target.read_text(encoding='utf-8')
    # Repeated render (used by local fixtures) stays idempotent.
    content = re.sub(r'<section class="kfb-focus"[^>]*>.*?</section>', '', content, flags=re.S)
    content = re.sub(r'<link rel="stylesheet" href="/assets/kfb-search-focus\.css\?v=[0-9a-f]+">', '', content)
    content = re.sub(r'<script src="/assets/kfb-search-focus\.js\?v=[0-9a-f]+" defer></script>', '', content)
    content = content.replace('<div class="legal kfb-search">','<div class="legal">',1)
    archive = root / 'data/news-pages.json'
    feed = json.loads(archive.read_text(encoding='utf-8')) if archive.is_file() else []
    rows = pick(articles, feed, now)
    if not rows:
        target.write_text(content, encoding='utf-8')
        return 0
    links = {}
    (root/'assets').mkdir(exist_ok=True)
    for ext, source in [('css', CSS), ('js', JS)]:
        path = f'assets/kfb-search-focus.{ext}'
        (root/path).write_text(source, encoding='utf-8')
        links[ext] = '/' + path + '?v=' + hashlib.sha256(source.encode()).hexdigest()[:12]
    controls = ('<div class="kfb-focus-controls" hidden><button type="button" data-focus-prev aria-label="Vorherige Meldung">←</button>'
                '<button type="button" data-focus-next aria-label="Nächste Meldung">→</button>'
                '<button type="button" data-focus-toggle aria-controls="kfb-focus-track">Rotation pausieren</button></div>')
    section = ('<section class="kfb-focus" aria-labelledby="kfb-focus-title">'
               '<div class="kfb-focus-head"><h2 id="kfb-focus-title">Aktuell im Fokus</h2>' + controls + '</div>'
               '<ul id="kfb-focus-track" class="kfb-focus-track" tabindex="0" aria-label="Aktuelle Artikel und Meldungen">'
               + ''.join(map(card, rows)) + '</ul></section>')
    marker = '<p id="sstatus"'
    if content.count(marker) != 1 or content.count('<div class="legal">') < 1:
        raise ValueError('Search carousel insertion marker missing')
    content = content.replace('<div class="legal">','<div class="legal kfb-search">',1)
    content = content.replace(marker,section+marker,1)
    content = content.replace('</head>',f'<link rel="stylesheet" href="{links["css"]}"></head>',1)
    content = content.replace('</body>',f'<script src="{links["js"]}" defer></script></body>',1)
    target.write_text(content, encoding='utf-8')
    return len(rows)
