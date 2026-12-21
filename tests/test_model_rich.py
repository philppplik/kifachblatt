import unittest,sys,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import model_rich as m
class ModelRichTests(unittest.TestCase):
 def profiles(self):
  d=json.loads((ROOT/'content/portraits.json').read_text(encoding='utf8'))
  profiles=[x for x in d['models'] if x.get('rich_model')]
  self.assertGreaterEqual(len(profiles),3)
  for x in profiles:
   yield d,x,x['rich_model'],m.render(x,d,True)

 def test_visible_faq_matches_schema(self):
  for d,x,p,t in self.profiles():
   with self.subTest(model=x['slug']):
    schemas=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',t,re.S)[1])
    faq=[s for s in schemas if s['@type']=='FAQPage']
    self.assertEqual(len(faq),1)
    pairs=[(q['name'],q['acceptedAnswer']['text']) for q in faq[0]['mainEntity']]
    self.assertTrue(pairs)
    self.assertEqual(pairs,[tuple(row) for row in p['faq']])
    visible=re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',t.split('class="mr-faq">')[1].split('</div>')[0])
    self.assertEqual(visible,[(m.E(q),m.E(a)) for q,a in pairs])

 def test_price_caveats(self):
  for d,x,p,t in self.profiles():
   with self.subTest(model=x['slug']):
    numeric=m.is_num(p.get('input')) and m.is_num(p.get('output'))
    has_price=numeric or any(p.get(k) for k in ('pricing_note','price_table','tiered_token_prices'))
    self.assertEqual('id="preise"' in t,has_price)
    if p.get('pricing_note'):self.assertIn(m.E(p['pricing_note']),t)
    if p.get('tiered_token_prices'):self.assertIn(m.tiered_prices(p['tiered_token_prices']),t)
    elif p.get('price_table'):
     self.assertIn(m.fmt_dot(p['price_table']['checked']),t)
     self.assertIn(m.E(p['price_table']['source']),t)
    elif numeric:
     self.assertIn(m.E(p.get('price_unit') or 'je 1 Mio. Texttoken · Basisrate'),t)
     self.assertIn('Preisstand '+m.fmt_dot(p.get('price_checked') or p.get('checked') or x.get('checked') or d['reviewed']),t)
     for value in (p['input'],p['output']):self.assertIn(str(value)+' '+m.E(p.get('price_currency') or 'USD'),t)
 def test_no_unverified_typo_pages(self):
  d=json.loads((ROOT/'content/portraits.json').read_text());self.assertFalse(any('atsra' in x['slug'] or 'flable' in x['slug'] for x in d['models']))
if __name__=='__main__':unittest.main()
