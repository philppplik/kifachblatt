import unittest,sys,json,tempfile,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import company_rich as c,portrait_snapshots as s
class RichTests(unittest.TestCase):
 def test_all_company_profiles(self):
  d=json.loads((ROOT/'content/portraits.json').read_text(encoding='utf8'))
  profiles={x['slug']:x for x in d['companies'] if x.get('rich')}
  self.assertTrue({'openai','anthropic','google-deepmind'} <= profiles.keys())
  for slug,x in profiles.items():
   with self.subTest(company=slug):
    p=x['rich']
    h=c.render(x,d,True)
    self.assertEqual(h.count('class="co-block"'),len(p['sections'])+len(p.get('offerings',[])))
    if p.get('layers'):
     self.assertIn('role="img"',h)
     self.assertIn('co-layers-text',h)
    snapshots=ROOT/'content/portrait-snapshots'/('github-'+p['repo'])
    self.assertEqual('Snapshot abgerufen' in h,any(snapshots.glob('*.json')))
 def test_all_portraits_archived(self):
  current=json.loads((ROOT/'content/portraits.json').read_text());self.assertTrue(any(json.loads(p.read_text())==current for p in (ROOT/'content/portrait-snapshots/editorial').glob('*.json')))
 def test_append_only(self):
  old=s.ROOT
  with tempfile.TemporaryDirectory() as tmp:
   s.ROOT=Path(tmp);a=s.store('test',{'v':1});data=a.read_bytes();b=s.store('test',{'v':2});self.assertNotEqual(a,b);self.assertEqual(a.read_bytes(),data);self.assertEqual(s.store('test',{'v':1}),a)
  s.ROOT=old
 def test_six_api_snapshots(self):
  for key in s.REPOS:self.assertTrue(list((ROOT/'content/portrait-snapshots'/('github-'+key)).glob('*.json')))
if __name__=='__main__':unittest.main()
