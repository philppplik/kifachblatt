"""Run from the root with python -X utf8 -m unittest discover -s tests -p test_article_blocks.py."""
import datetime
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import ads_slots
import article_blocks as blocks
import build
import footer


def example():
    return json.loads(Path('docs/beispiel.json').read_text(encoding='utf8'))


class Blocks(unittest.TestCase):
    def setUp(self):
        self.a = example()
        build.CITE.update(n=len(self.a['sources']), ids={}, seq=0)

    def test_examples(self):
        blocks.validate(self.a['body'])
        blocks.check_asset(self.a['thumbnail'],'image')
        text, toc = build.body_html(self.a)
        self.assertEqual(len(toc),4)
        self.assertEqual(text.count('Daten als Tabelle'),5)
        for tag in ('<video controls', '<audio controls', '<track kind="captions"', 'class="process flow"',
                    'class="process timeline"', 'class="ring"', 'class="stacked"', 'data-manual'):
            self.assertIn(tag,text)
        self.assertNotIn('autoplay',text)

    def test_search_and_jsonld(self):
        self.a['_pub'] = datetime.datetime.fromisoformat(self.a['published'])
        article = next(x for x in json.loads(build.jsonld(self.a))['@graph'] if x['@id'].endswith('#article'))
        self.assertEqual(article['video'][0]['@type'],'VideoObject')
        self.assertEqual(article['audio'][0]['@type'],'AudioObject')
        doc = build.article_doc(self.a)['x']
        for b in blocks.walk(self.a['body']):
            if b['t']=='metric':
                self.assertIn(b['label'],doc)
            if b['t']=='audio':
                self.assertIn(b['transcript'],doc)

    def test_columns_and_escapes(self):
        chart = next(b for b in self.a['body'] if b['t']=='chart')
        self.a['body']=[{'t':'columns','columns':[[chart],[chart],[{'t':'p','x':'<script>test</script>'}]]},chart]
        blocks.validate(self.a['body'])
        text, _ = build.body_html(self.a)
        self.assertIn('&lt;script&gt;',text)
        self.assertEqual(re.findall(r'id="chart-(\d+)"',text),['1','2','3'])

    def test_reject_bad_media_and_nesting(self):
        img = next(b for b in blocks.walk(self.a['body']) if b['t']=='image')
        for path in ('https://example.org/a.jpg','/assets/../index.html','/assets/missing.webp','/assets/media/kosten.mp4'):
            with self.assertRaisesRegex(ValueError,'body'):
                blocks.validate([dict(img,src=path)])
        ad = {'t':'ad','slot':'inline'}
        for body in ([ad,ad],[{'t':'columns','columns':[[img],[ad]]}],[dict(img,alt='')],[{'t':'xyz'}]):
            with self.assertRaises(ValueError):
                blocks.validate(body)

    def test_bad_values(self):
        chart = next(b for b in self.a['body'] if b.get('kind')=='donut')
        for values in ([1,-2],[None,1],[0,0],[1],[2,True],[1,float('nan')]):
            with self.assertRaises(ValueError):
                blocks.validate([dict(chart,labels=['A','B'],series=[{'name':'TEST','values':values}])])

    def test_ad_slots(self):
        text = '<article>'+ads_slots.BODY_MARK+'<p>Text</p>'*10
        end = '</div></article></body>'
        self.assertIn(ads_slots.INLINE,ads_slots.patch(text+end))
        manual = blocks.render({'t':'ad','slot':'inline3'},None,None)
        page = ads_slots.patch(text+manual+end)
        self.assertEqual(page.count('data-ad-slot="inline'),1)
        self.assertIn(manual,page)
        self.assertEqual(ads_slots.patch(page) or page,page)

    def test_footer(self):
        result = footer.replace('<footer class="kfbf">alt</footer>')
        self.assertIn('Gogure Interactive Media',result)
        self.assertNotIn('von Philipp Paulik',result)
        self.assertEqual(footer.replace(result),result)

    def test_existing_articles(self):
        for path in Path('content/articles').glob('*.json'):
            with self.subTest(path=path):
                article = json.loads(path.read_text(encoding='utf8'))
                blocks.validate(article['body'])
                page = Path(article['slug']+'.html')
                if page.exists():
                    html = page.read_text(encoding='utf8')
                    self.assertIn(blocks.GUIDE.format(slug=article['slug']),html)
                    self.assertEqual(html.count('<!-- Artikel-JSON'),1)
