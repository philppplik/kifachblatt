"""Sourced model answer pages. Static markup and visible structured data.

Portable patch (2026-10-31):
- Token-Cards/Skala nur bei numerischen Werten; Textwerte (z. B. Videomodelle)
  werden als reine Textkarten ohne Token-Einheiten gezeigt.
- Fehlende Preise/Kontextwerte erzeugen keine Karten und keine erfundenen Einheiten.
- Waehrung/Einheit pro Eintrag: rich_model.price_currency / price_unit (Default USD
  bzw. 'je 1 Mio. Texttoken · Basisrate', reproduziert die bisherige Ausgabe).
- Leere sections/migration/faq werden samt Ueberschrift ausgeblendet; FAQPage-JSON-LD
  nur bei vorhandenen Fragen.
- Pruef-/Preisdatum kommen aus rich_model.checked / rich_model.price_checked,
  Rueckfall auf portraits.json reviewed. Alte Eintraege ohne diese Felder rendern
  unveraendert (IW reviewed 2026-10-19, KIFB reviewed 2026-10-20).
"""
import html,json
from tiered_token_prices import CSS as TIERED_CSS, render as tiered_prices
E=lambda s:html.escape(str(s),quote=True)
MONTHS=['','Januar','Februar','Maerz','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember']
def fmt_dot(iso):
 y,m,dd=str(iso).split('-');return '%d.%d.%s'%(int(dd),int(m),y)
def is_num(v):return isinstance(v,(int,float)) and not isinstance(v,bool)
CSS='''.mr{margin:30px 0}.mr h2{font-size:clamp(26px,3.7vw,38px);line-height:1.2;letter-spacing:-.025em;margin:35px 0 20px}.mr h3{font-size:20px;line-height:1.35;margin:0 0 14px}.mr p,.mr li{font-size:15px;line-height:1.85;color:var(--p-muted)}.mr-answer{padding:30px;border:1px solid var(--p-line);border-radius:12px;background:var(--p-soft)}.mr-answer p{font-size:18px;color:var(--p-fg)}.mr-kicker{font-size:11px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;color:var(--p-ac)}.mr-nav{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0}.mr-nav a{font-size:13px;padding:10px 14px;border:1px solid var(--p-line);border-radius:7px;text-decoration:none}.mr-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:24px 0}.mr-card{border:1px solid var(--p-line);border-radius:12px;padding:26px;min-width:0}.mr a{color:var(--p-ac);overflow-wrap:anywhere}.mr-stat{display:block;font-size:32px;font-weight:700;line-height:1.2;margin:12px 0}.mr-unit{font-size:12px;color:var(--p-muted)}.mr-visual svg{width:100%;height:auto;display:block}.mr-visual{padding:24px;background:var(--p-soft);border-radius:12px}.mr-visual p{font-size:12px}.mr-faq details{border:1px solid var(--p-line);border-radius:10px;margin:12px 0;padding:0 20px}.mr-faq summary{font-size:17px;font-weight:700;cursor:pointer;padding:18px 0}.mr-faq p{margin:0 0 20px}.mr-note{font-size:12px!important}.mr-checklist{padding-left:22px}.mr-related{display:flex;flex-wrap:wrap;gap:15px}.mr-related a{padding:14px;border:1px solid var(--p-line);border-radius:8px;font-size:14px}@media(max-width:650px){.mr-grid{grid-template-columns:minmax(0,1fr)}.mr-card,.mr-answer{padding:22px}.mr-nav a{flex:1 1 calc(50% - 12px);text-align:center;min-width:0;box-sizing:border-box}.mr-visual{padding:15px}.mr-visual svg{display:none}.mr-visual .mr-textchart{display:block}}.mr-textchart{display:none}'''
CSS += """
.mr-price-panel,.mr-bench-card{border:1px solid var(--p-line);border-radius:12px;background:var(--p-bg);padding:20px;min-width:0}.mr-price-table{width:100%;border-collapse:collapse;font-size:clamp(13px,2.5vw,16px);font-variant-numeric:tabular-nums;line-height:1.4}.mr-price-table caption{text-align:left;font-size:13px;color:var(--p-muted);padding-bottom:10px}.mr-price-panel .mr-price-table :is(th,td){display:table-cell;font-size:inherit;background:transparent;border-bottom:1px solid var(--p-line);padding:10px 4px;text-align:right;vertical-align:top}.mr-price-table :is(th,td):first-child{text-align:left}.mr-price-panel .mr-price-table thead th{font-size:.85em}.mr-price-table tbody th{font-weight:600}.mr-model-card .mr-price-table :is(th,td){text-align:left;overflow-wrap:anywhere}.mr-model-card .mr-price-table thead th:last-child{text-align:right}.mr-model-card .mr-price-table tbody th{width:50%;text-transform:uppercase;letter-spacing:.025em;color:var(--p-muted)}.mr-bench-card,.mr-price-panel{break-inside:avoid}.mr-price-panel .mr-cache-body tr:first-child th{padding-top:18px;color:var(--p-fg)}.mr-price-panel .mr-price-table .mr-cache-labels th,.mr-price-panel .mr-price-table tbody:first-of-type tr:first-child th{font-size:.85em}.mr-price-more{margin-top:10px;border-top:1px solid var(--p-line)}.mr-price-more summary{display:list-item;min-height:44px;line-height:24px;padding:10px 0;cursor:pointer;font-weight:700}.mr-price-more ul{padding-left:1.1em;margin:0}.mr-price-more li{line-height:1.5;margin:0 0 .45em}.mr-price-panel .mr-note{margin:12px 0 0}.mr-bench{margin:30px 0}.mr-bench .mr-grid{margin:12px 0}.mr-bench-card h3{margin:0 0 14px}.mr-bench-card ul{list-style:none;padding:0;margin:0}.mr-bench-card li{margin:0 0 10px;line-height:1.35}.mr-bench-label{display:flex;justify-content:space-between;gap:8px;font-size:14px}.mr-bench-value{font-variant-numeric:tabular-nums;white-space:nowrap}.mr-bench-focus .mr-bench-label{font-weight:700;color:var(--p-fg)}.mr-bench-bar{display:block;background:var(--p-soft);height:8px;margin-top:4px;border-radius:8px;overflow:hidden}.mr-bench-bar i{display:block;height:100%;background:var(--p-muted);opacity:.58;border-radius:8px}.mr-bench-focus .mr-bench-bar i{background:var(--p-ac);opacity:1}.mr-bench-axis{display:flex;justify-content:space-between;color:var(--p-muted);font-size:12px}.mr-dot{margin:12px 0;break-inside:avoid}.mr-dot figcaption{font-size:14px;color:var(--p-muted)}.mr-dot svg{display:block;width:100%;max-width:550px;height:auto;margin:10px auto;color:var(--p-fg)}.mr-dot svg text{font:14px system-ui;fill:currentColor}.mr-dot-stroke{stroke:var(--p-line);stroke-width:1}.mr-dot-dot{fill:var(--p-muted);stroke:var(--p-bg);stroke-width:2}.mr-dot-focus{fill:var(--p-ac)}.mr-dot-key{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 20px;font-size:14px;color:var(--p-fg)}.mr-dot-key b{color:var(--p-ac)}.mr-bench .mr-note{margin:4px 0}.mr-source-line a{text-decoration:underline;text-underline-offset:2px}@media(max-width:390px){.mr-price-panel,.mr-bench-card{padding:14px}}
"""

def de_num(value):
 return ('%.2f' % value).replace('.',',')

def price_table(table):
 items=''.join('<tr><th scope="row">'+E(label)+'</th><td>'+de_num(input_price)+'</td><td>'+de_num(output_price)+'</td></tr>' for label,input_price,output_price in table['rows'])
 source='<p class="mr-note mr-source-line">Geprüft am '+fmt_dot(table['checked'])+' · <a href="'+E(table['source'])+'">'+E(table['provider'])+': API-Preise</a>'
 cache=table.get('cache');cache_rows='';details=''
 if cache:
  cache_rows='<tbody class="mr-cache-body"><tr><th colspan="3" scope="rowgroup">Prompt-Cache im Standardtarif</th></tr><tr class="mr-cache-labels"><th scope="col" colspan="2">Vorgang</th><th scope="col">Preis</th></tr>'+''.join('<tr><th colspan="2" scope="row">'+E(label)+'</th><td>'+de_num(value)+'</td></tr>' for label,value in cache['rows'])+'</tbody>'
  source+=' · <a href="'+E(cache['source'])+'">Cache-Dokumentation</a>'
  modifiers=''.join('<li>'+E(note)+'</li>' for note in table.get('modifiers',[]))
  details='<p class="mr-note">'+E(cache['note'])+'</p><details class="mr-price-more"><summary>Aufschläge und Limits</summary><ul>'+modifiers+'</ul><p class="mr-note"><a href="'+E(table['limits_source'])+'">Modelldokumentation</a> · <a href="'+E(table['source'])+'">Preisdokumentation</a></p></details>'
 return '<div class="mr-price-panel"><table class="mr-price-table"><caption>Direkt bei '+E(table['provider'])+' · US-Dollar je 1 Mio. der jeweils abgerechneten Token</caption><tbody><tr><th scope="col">Tarif</th><th scope="col">Eingabe</th><th scope="col">Ausgabe</th></tr>'+items+'</tbody>'+cache_rows+'</table>'+source+'</p>'+details+'</div>'

def benchmark_scatter(charts):
 if len(charts)<2:return ''
 x_title=charts[0]['title'].split(' · ')[0];y_title=charts[1]['title'].split(' · ')[0]
 y_scores=dict(charts[1]['scores']);marks=[];legend=[]
 for index,(name,x) in enumerate(charts[0]['scores'],1):
  if name not in y_scores:continue
  y=y_scores[name];px=51+x*2.86;py=213-y*1.81
  marks.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" class="mr-dot-dot' + (' mr-dot-focus' if index==1 else '') + f'"/><text x="{px+9:.1f}" y="{py+4:.1f}">{index}</text>')
  legend.append('<span><b>'+str(index)+'</b> '+E(name)+' · '+E(x_title)+' '+str(x).replace('.',',')+' / '+E(y_title)+' '+str(y).replace('.',',')+'</span>')
 if len(legend)<2:return ''
 grid=''.join(f'<path d="M{51+v*2.86:.1f} 32V213 M51 {213-v*1.81:.1f}H337" class="mr-dot-stroke"/><text x="{51+v*2.86:.1f}" y="234" text-anchor="middle">{v}</text><text x="43" y="{218-v*1.81:.1f}" text-anchor="end">{v}</text>' for v in range(0,101,25))
 return '<figure class="mr-bench-card mr-dot"><h3>Punktplot: '+E(x_title)+' und '+E(y_title)+'</h3><figcaption>Ein Punkt je Modell. Beide Achsen zeigen 0–100 Punkte.</figcaption><svg viewBox="0 0 376 263" aria-hidden="true" focusable="false">'+grid+''.join(marks)+'<text x="51" y="18">'+E(y_title)+'</text><text x="337" y="256" text-anchor="end">'+E(x_title)+'</text></svg><div class="mr-dot-key">'+''.join(legend)+'</div></figure>'

def benchmark_charts(bench):
 charts=[]
 for chart in bench['charts']:
  rows=[]
  for i,(model,score) in enumerate(chart['scores']):
   if not is_num(score) or not 0 <= score <= 100:
    raise ValueError('Benchmark score outside 0–100')
   rows.append('<li'+(' class="mr-bench-focus"' if i==0 else '')+'><div class="mr-bench-label"><span>'+E(model)+'</span><span class="mr-bench-value">'+('%.1f' % score).replace('.',',')+'</span></div><span class="mr-bench-bar" aria-hidden="true"><i style="width:'+str(float(score))+'%"></i></span></li>')
  charts.append('<section class="mr-bench-card"><h3>'+E(chart['title'])+'</h3><ul>'+''.join(rows)+'</ul><div class="mr-bench-axis" aria-hidden="true"><span>0</span><span>100 Punkte</span></div></section>')
 return '<section class="mr-bench" aria-labelledby="benchmarks"><h2 id="benchmarks">Benchmark-Ergebnisse</h2><p>'+E(bench['name'])+' · Leaderboard-Ausgabe '+fmt_dot(bench['release'])+' · Skala 0–100 Punkte</p><div class="mr-grid">'+''.join(charts)+'</div>'+benchmark_scatter(bench['charts'])+'<p class="mr-note">Vergleichsauswahl aus derselben Leaderboard-Ausgabe. Messdatum je Modell nicht ausgewiesen.</p><p class="mr-note mr-source-line">Quelle: <a href="'+E(bench['source'])+'">'+E(bench['name'])+'</a> · <a href="'+E(bench['data_source'])+'">Originalwerte</a> · <a href="'+E(bench['license'])+'">CC BY 4.0</a> · Auswahl und Darstellung der Redaktion.</p></section>'

def model_card(name, card, url):
 rows=''.join('<tr><th scope="row">'+E(label)+'</th><td>'+E(value)+'</td></tr>' for label,value in card['rows'])
 return '<section class="mr-model-card" aria-labelledby="modelldaten"><h2 id="modelldaten">'+E(name)+': Modelldaten</h2><div class="mr-price-panel"><table class="mr-price-table"><caption>Herstellerangaben für die Claude API</caption><thead><tr><th scope="col">Merkmal</th><th scope="col">Angabe</th></tr></thead><tbody>'+rows+'</tbody></table><p class="mr-note mr-source-line">Stand '+E('.'.join(reversed(card['checked'].split('-'))))+' · <a href="'+E(url)+'">Anthropic: Modelldokumentation</a></p></div></section>'

def render(m,d,technical):
 p=m['rich_model'];name=p['name'];source='<a href="'+E(p['url'])+'">Offizielle Dokumentation: '+E(name)+'</a>';base='https://kifachblatt.de' if technical else 'https://intelligenz-welt.de';path='/ki-modelle/'+m['slug']+('' if technical else '/')
 checked=fmt_dot(p.get('checked') or m.get('checked') or d['reviewed']);price_checked=fmt_dot(p.get('price_checked') or p.get('checked') or m.get('checked') or d['reviewed'])
 num_ctx=is_num(p.get('context')) and is_num(p.get('maxout'))
 num_price=is_num(p.get('input')) and is_num(p.get('output'))
 ctx_partial=not num_ctx and (is_num(p.get('context')) or is_num(p.get('maxout')))
 text_spec=any(isinstance(p.get(k),str) and p.get(k) for k in ('input','output','context','maxout'))
 has_daten=num_ctx or ctx_partial or text_spec
 has_preise=num_price or bool(p.get('pricing_note')) or bool(p.get('tiered_token_prices')) or bool(p.get('price_table'))
 has_migration=bool(p.get('migration'))
 has_faq=bool(p.get('faq'))
 nav=[('einsatz','Einsatz & Grenzen')]
 if has_daten:nav.append(('daten','Kontext & Ausgabe' if (num_ctx or ctx_partial) and not text_spec else 'Ein- & Ausgaben'))
 if p.get('model_card'):nav.append(('modelldaten','Modelldaten'))
 if has_preise:nav.append(('preise','API-Preise'))
 if p.get('benchmark_charts'):nav.append(('benchmarks','Benchmarks'))
 if has_faq:nav.append(('faq','Fragen & Antworten'))
 out='<section class="mr"><div class="mr-answer"><div class="mr-kicker">'+('Technisches Modellportrait' if technical else 'Das Modell einfach erklärt')+'</div><h2>'+E(p['headline'])+'</h2><p>'+E(p['answer'])+'</p>'+source+'<p class="mr-note">Quellen geprüft: '+checked+'. Herstellerangaben, kein eigener Modelltest.</p></div><nav class="mr-nav" aria-label="Auf dieser Modellseite">'+''.join('<a href="#'+i+'">'+t+'</a>' for i,t in nav)+'</nav><h2 id="einsatz">Wofür eignet sich '+E(name)+'?</h2><p>'+E(p['technical'] if technical else p['practical'])+'</p>'
 if p.get('sections'):
  out+='<div class="mr-grid">'
  for title,text in p['sections']:out+='<article class="mr-card"><h3>'+E(title)+'</h3><p>'+E(text)+'</p>'+source+'</article>'
  out+='</div>'
 if has_daten:
  out+='<h2 id="daten">'+('Kontextfenster ist nicht Ausgabelimit.' if num_ctx else 'Kontext und Ausgabe.' if ctx_partial and not text_spec else 'Ein- und Ausgaben im Überblick.')+'</h2>'
  if num_ctx:
   out+='<div class="mr-grid">'
   for value,label in [(f"{p['context']:,}".replace(',','.'),'Token Kontextfenster'),(f"{p['maxout']:,}".replace(',','.'),'maximale Ausgabe-Token, synchron')]:out+='<div class="mr-card"><span class="mr-stat">'+value+'</span><span class="mr-unit">'+label+'</span></div>'
   out+='</div><div class="mr-visual"><svg viewBox="0 0 650 180" role="img" aria-label="'+E(name)+' hat '+str(p['context'])+' Token Kontext und '+str(p['maxout'])+' maximale Ausgabe-Token. Gemeinsame Skala, nicht addieren."><title>Kontext und maximale Ausgabe, in Token</title><text x="0" y="22" font-size="17">Kontext</text><rect x="0" y="35" width="550" height="20" rx="4" fill="#7040cd"/><text x="0" y="90" font-size="17">Maximale Ausgabe (synchron)</text><rect x="0" y="105" width="'+str(p['maxout']/p['context']*550)+'" height="20" rx="4" fill="#ac97ce"/><text x="0" y="165" font-size="14">0</text><text x="550" y="165" text-anchor="end" font-size="14">'+str(p['context'])+' Token</text></svg><div class="mr-textchart"><b>Kontext: '+str(p['context'])+' Token</b><p>Maximale Ausgabe synchron: '+str(p['maxout'])+' Token</p></div><p>Zwei unterschiedliche Grenzen auf gemeinsamer Nullskala, nicht addieren. '+source+'</p></div>'
  else:
   out+='<div class="mr-grid">'
   if is_num(p.get('context')):out+='<div class="mr-card"><span class="mr-stat">'+f"{p['context']:,}".replace(',','.')+'</span><span class="mr-unit">Token Kontextfenster</span></div>'
   if is_num(p.get('maxout')):out+='<div class="mr-card"><span class="mr-stat">'+f"{p['maxout']:,}".replace(',','.')+'</span><span class="mr-unit">maximale Ausgabe-Token, synchron</span></div>'
   for value,label in [(p.get('input'),'Eingabe'),(p.get('output'),'Ausgabe'),(p.get('context') if not is_num(p.get('context')) else None,'Kontext / Grenzen'),(p.get('maxout') if not is_num(p.get('maxout')) else None,'Maximale Ausgabe')]:
    if isinstance(value,str) and value:out+='<div class="mr-card"><h3>'+label+'</h3><p>'+E(value)+'</p></div>'
   out+='</div>'
 if p.get('model_card'):out+=model_card(name,p['model_card'],p['url'])
 if has_preise:
  out+='<h2 id="preise">Was kostet '+E(name)+' über die API?</h2>'
  if p.get('tiered_token_prices'):
   out+=tiered_prices(p['tiered_token_prices'])
  elif p.get('price_table'):
   out+=price_table(p['price_table'])
  elif num_price:
   currency=str(p.get('price_currency') or 'USD');unit=str(p.get('price_unit') or 'je 1 Mio. Texttoken · Basisrate')
   out+='<div class="mr-grid">'
   for price,label in [(p['input'],'Standard-Eingabe'),(p['output'],'Standard-Ausgabe')]:out+='<div class="mr-card"><h3>'+label+'</h3><span class="mr-stat">'+str(price)+' '+E(currency)+'</span><span class="mr-unit">'+E(unit)+'</span></div>'
   out+='</div>'
  if p.get('pricing_note'):out+='<p>'+E(p['pricing_note'])+'</p>'
  if num_price and not p.get('price_table'):out+='<p class="mr-note">Preisstand '+price_checked+'. '+source+'</p>'
 if p.get('benchmark_charts'):out+=benchmark_charts(p['benchmark_charts'])
 if has_migration:
  out+='<h2>'+('Technische Prüfliste vor der Migration' if technical else 'Vor dem Einsatz prüfen')+'</h2><ul class="mr-checklist">'+''.join('<li>'+E(t)+'</li>' for t in p['migration'])+'</ul>'
 if has_faq:
  out+='<h2 id="faq">Häufige Fragen zu '+E(name)+'</h2><div class="mr-faq">'
  for q,a in p['faq']:out+='<details><summary>'+E(q)+'</summary><p>'+E(a)+'</p></details>'
  out+='</div><p class="mr-note">Alle Antworten beziehen sich auf die verlinkte Herstellerdokumentation und den angegebenen Stand. Kein unabhängiger Benchmark, keine Garantie für Verfügbarkeit oder Ergebnisqualität.</p>'
 out+='<h2>Weiterlesen und vergleichen</h2><div class="mr-related">'
 for x in d['models']:
  if x.get('rich_model') and x['slug']!=m['slug']:out+='<a href="/ki-modelle/'+x['slug']+('' if technical else '/')+'">'+E(x['name'])+' im Portrait ↗</a>'
 out+='</div></section>'
 lds=[]
 if has_faq:lds.append({'@context':'https://schema.org','@type':'FAQPage','@id':base+path+'#faq','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in p['faq']]})
 lds.append({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Start','item':base+'/'},{'@type':'ListItem','position':2,'name':'KI-Modelle','item':base+'/ki-modelle'+('' if technical else '/')},{'@type':'ListItem','position':3,'name':name,'item':base+path}]})
 return out+'<script type="application/ld+json">'+json.dumps(lds,ensure_ascii=False).replace('</','<\/')+'</script>'

CSS += TIERED_CSS
