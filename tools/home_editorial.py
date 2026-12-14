#!/usr/bin/env python3
"""Homepage editorial cards and source-grounded visuals; stdlib, no network."""
import json,re,html,datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
E=lambda x:html.escape(str(x),quote=True)
SOURCE='https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/'
def dec(v):return ('%.3f'%v).rstrip('0').rstrip('.').replace('.',',')
def chart(title,description,labels,series,maxv,unit,anchor):
 colors=['#c4afdF','#7040cd'];W=540;row=72;H=58+len(labels)*row
 svg=['<svg viewBox="0 0 %d %d" role="img" aria-label="%s"><title>%s</title>'%(W,H,E(description),E(title))]
 for i,label in enumerate(labels):
  y=28+i*row;svg.append('<text x="0" y="%d" font-size="12" fill="#64646f">%s</text>'%(y,E(label)))
  for j,(name,values) in enumerate(series):
   yy=y+9+j*20;val=values[i];width=val/maxv*405
   svg.append('<rect x="0" y="%d" width="405" height="13" rx="3" fill="#f3f1f8"/><rect x="0" y="%d" width="%.2f" height="13" rx="3" fill="%s"/><text x="425" y="%d" font-size="12" fill="#151519">%s%s</text>'%(yy,yy,width,colors[j],yy+11,dec(val),E(unit)))
 svg.append('<line x1="0" y1="%d" x2="405" y2="%d" stroke="#dedee4"/><text x="0" y="%d" font-size="10" fill="#64646f">0</text><text x="405" y="%d" text-anchor="end" font-size="10" fill="#64646f">%s%s</text></svg>'%(H-25,H-25,H-8,H-8,dec(maxv),E(unit)))
 legend='<div class="hv-legend">'+''.join('<span><i style="background:%s"></i>%s</span>'%(colors[i],E(n)) for i,(n,_) in enumerate(series))+'</div>'
 table='<details class="hv-data"><summary>Alle Werte als Text</summary><ul>'+''.join('<li>'+E(l)+': '+ '; '.join(E(n)+' '+dec(v[i])+E(unit) for n,v in series)+'</li>' for i,l in enumerate(labels))+'</ul></details>'
 return '<article class="hv-card"><div class="hv-kicker">Herstellerbericht · Nemotron 3.5 Super</div><h3>'+title+'</h3><p>'+description+'</p>'+legend+'<figure>'+''.join(svg)+'</figure>'+table+'<p class="hv-source"><a href="'+SOURCE+'">Quelle: NVIDIA Research</a> · geprüft 19.10.2026. Kein eigener Test. Die Setups gelten nur für diesen Bericht.</p><a class="hv-more" href="/nemotron-3-5-super-lightning-analyse">Analyse mit Methode &amp; Grenzen ↗</a></article>'
def card(a,lead=False):
 image=a.get('image');media='<img src="%s" alt="%s" width="800" height="450" loading="lazy" decoding="async">'%(E(image),E(a.get('alt',''))) if image else '<div class="hc-abstract" aria-hidden="true"><span>'+E(a['topic'])+'</span><b>'+E(a.get('initial','KI'))+'</b></div>'
 return '<article class="hc-card%s" data-topic="%s"><a class="hc-media" href="/%s" tabindex="-1" aria-hidden="true">%s</a><div class="hc-copy"><div class="hc-meta"><span>%s</span><span>%s</span></div><h3><a href="/%s">%s</a></h3><p>%s</p><a class="hc-read" href="/%s">Analyse lesen <span aria-hidden="true">↗</span></a></div></article>'%(' hc-lead' if lead else '',E(a['topic']),a['slug'],media,E(a['topic']),E(a['date']),a['slug'],E(a['title']),E(a['dek']),a['slug'])
PAGE_SIZE = 12
FEATURED = 3
STYLE = '<link rel="stylesheet" href="/assets/home-editorial.css?v=2">'
SEARCH_SCRIPT = '<script src="/assets/home-archive-search.js" defer></script>'


def render(arts=None):
 from home_pager import archive_intro, pager, route, write_pages
 if arts is None:
  import build
  from zoneinfo import ZoneInfo
  build.generated_before=json.loads((ROOT/'.generated.json').read_text(encoding='utf-8'))
  arts=build.load_articles(datetime.datetime.now(ZoneInfo('Europe/Berlin')))
  if build.errors:raise ValueError(build.errors)
 arts=sorted(arts,key=lambda a:datetime.datetime.fromisoformat(a['published']),reverse=True)
 cards=[]
 for a in arts:
  image='/assets/articles/'+a['slug']+'-800.jpg'
  if not (ROOT/image.lstrip('/')).exists():image='/assets/articles/'+a['slug']+'.jpg'
  topic={'modelle':'Modelle','evals':'Evaluation'}.get(a['section'],a['section'].capitalize())
  d=datetime.date.fromisoformat(a['published'][:10]).strftime('%d.%m.%Y')
  cards.append(dict(slug=a['slug'],title=a['title'],dek=a['dek'],topic=topic,date=d,image=image,alt=a['hero']['alt']))
 seen={a['slug'] for a in cards}
 cards += [a for a in json.loads((ROOT/'content/home-legacy.json').read_text(encoding='utf-8')) if a['slug'] not in seen]
 featured=cards[:FEATURED]
 rest=cards[FEATURED:]
 chunks=[rest[i:i+PAGE_SIZE] for i in range(0,len(rest),PAGE_SIZE)] or [[]]
 total=len(chunks)
 topics=sorted({x['topic'] for x in cards})
 controls=('<div class="hc-controls" id="home-filter" hidden><label>Alle Analysen durchsuchen<input id="archive-search" type="search" placeholder="Modell, Thema oder Begriff …" autocomplete="off"></label>'
           '<label>Thema<select id="archive-topic"><option value="">Alle Themen</option>'+''.join('<option>'+E(t)+'</option>' for t in topics)+'</select></label><span id="archive-count" role="status"></span></div>')
 lead=card(featured[0],lead=True) if featured else ''
 briefs=''.join(f'<a href="/{E(a["slug"])}"><div class="hc-meta"><span>{E(a["topic"])}</span><span>{E(a["date"])}</span></div><strong>{E(a["title"])}</strong></a>' for a in featured[1:])
 cover='<div class="hc-cover" id="home-cover">'+lead+'<aside class="hc-cover-brief" aria-label="Ebenfalls aktuell"><p class="hv-kicker">Ebenfalls aktuell</p>'+briefs+'</aside></div>' if featured else ''
 def card_section(rows,n):
  return ('<div class="hc-grid" id="archive-cards">'+''.join(card(a) for a in rows)+'</div>'
          '<p id="archive-empty" hidden>Keine Analyse gefunden. Versuche einen anderen Suchbegriff.</p>'+pager(n,total))
 intro=('<div class="hc-section-head"><div><div class="hv-kicker">Die aktuelle Ausgabe</div><h2>Analysen mit Substanz.</h2></div><p>Modelle einordnen. Zahlen nachrechnen.<br>Grenzen sichtbar machen.</p></div>')
 listing=('<div class="hc-list-head" id="archiv"><h3 id="home-list-title">Weitere Analysen</h3><a href="/suche">Zur Volltextsuche ↗</a></div>')
 end='<p class="hc-method">Quellen, Methode und Grenzen stehen in jeder Analyse. Redaktionell eingeordnete Beiträge, keine ungeprüfte Live-Bestenliste.</p>'
 editorial='<section class="home-editorial" id="themen"><div class="wrap">'+intro+cover+listing+controls+card_section(chunks[0],1)+end+'</div></section>'
 p=ROOT/'index.html';s=p.read_text(encoding='utf-8')
 s,n=re.subn(r'<section class="(?:block|home-editorial)" id="themen">.*?</section>',lambda _:editorial,s,count=1,flags=re.S)
 if n!=1:raise RuntimeError('Homepage editorial anchor not found')
 s=re.sub(r'<link rel="stylesheet" href="/assets/home-editorial\.css(?:\?v=\d+)?">','',s)
 s=s.replace('</head>',STYLE+'</head>',1)
 if SEARCH_SCRIPT not in s:s=s.replace('</body>',SEARCH_SCRIPT+'</body>',1)
 p.write_text(s,encoding='utf-8')
 data=[{k:a.get(k,'') for k in ('slug','topic','title','dek','date','image','alt','initial')} for a in cards]
 index=ROOT/'thema'/'archiv'/'index.json'
 index.parent.mkdir(parents=True,exist_ok=True)
 index.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
 from build import simple_page, BASE
 top=s[s.index('<body>'):s.index('<main id="main">')]
 bottom=s[s.index('</main>')+len('</main>'):]
 # Do not copy the homepage-only search hook to archive pages.
 bottom=bottom.replace(SEARCH_SCRIPT,'')
 def page(n,rows):
  title=f'Analysearchiv · Seite {n}'
  desc=f'Ältere redaktionelle Analysen des KI Fachblatts, Seite {n} von {total}.'
  inner='<section class="home-editorial" id="archiv">'+archive_intro('KI Fachblatt',title,desc)+'<div class="hc-list-head"><h2>Analysen dieser Seite</h2><a href="/suche">Zur Volltextsuche ↗</a></div>'+card_section(rows,n)+end+'</section>'
  return simple_page(title+' | KI Fachblatt',desc,BASE+route(n),inner,top,bottom).replace('</head>',STYLE+'</head>',1)
 write_pages(ROOT,chunks[1:],page)
 print(f'home editorial: {len(cards)} cards across {total} pages')
 return total

if __name__=='__main__':render()
