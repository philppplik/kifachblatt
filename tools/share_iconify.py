#!/usr/bin/env python3
"""Replace only existing branded share SVGs; never adds a share UI or changes destinations."""
import json,re,sys
from itertools import count as sequence
from pathlib import Path
ICONS=json.loads((Path(__file__).parent/'share-icons/logos.json').read_text())
def patch(root):
 count=0
 for p in Path(root).rglob('*.html'):
  if any(x in p.parts for x in ['.git','tools','content']):continue
  text=p.read_text(encoding="utf-8");old=text
  for name,label in [('X','Auf X teilen'),('LinkedIn','Auf LinkedIn teilen'),('WhatsApp','Per WhatsApp teilen'),('Facebook','Auf Facebook teilen'),('Reddit','Auf Reddit teilen')]:
   icons = sequence(1)
   def render(match):
    svg = ICONS[name]
    prefix = f'share-{name}-{next(icons)}-'
    for key in re.findall(r' id="([^"]+)"',svg):
     svg = svg.replace(f'id="{key}"', f'id="{prefix}{key}"').replace('#'+key, '#'+prefix+key)
    return match.group(1)+svg
   text=re.sub(r'(<a\b[^>]*aria-label="'+label+r'[^"]*"[^>]*>)<svg\b.*?</svg>',render,text,flags=re.S)
  if text!=old:p.write_bytes(text.encode('utf-8'));count+=1
 print('iconify share: updated',count,'pages')
if __name__=='__main__':patch(sys.argv[1])
