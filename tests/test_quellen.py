from pathlib import Path
import sys
import re
import json
from html import unescape
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import quellen
import editions


class Sources(unittest.TestCase):
    def test_pill(self):
        src = dict(url='https://arxiv.org/abs/example?a=1&b=2',title='Ein "Zitat"')
        html = '<sup class="cr">[<a id="cr1-1" href="#q1">1</a>]</sup>'
        new = quellen.install(html,[src])
        for expected in ('assets/quellen/arxiv.org.svg','arXiv','a=1&amp;b=2','id="cr1-1"','href="#q1"','&quot;Zitat&quot;'):
            self.assertIn(expected,new)
        self.assertEqual(quellen.install(new,[src]),new)
        self.assertIn('<i aria-hidden',quellen.site('https://new.example/'))

    def test_all_references(self):
        for f in Path("content/articles").glob("*.json"):
            path = Path(f.stem+'.html')
            if not path.exists():
                continue
            page = path.read_text(encoding="utf-8")
            sources = json.loads(f.read_text(encoding='utf-8'))['sources']
            self.assertNotIn('<sup class="cr">',page,f)
            ids = set(re.findall(r' id="([^"]+)"',page))
            for anchor in re.findall(r'href="#(cr\d+-\d+|q\d+)"',page):
                self.assertIn(anchor,ids,f)
            for url,number in re.findall(r'<span class="source-pill"[^>]*><a href="([^"]+)"[^>]*>[^<]*(?:<img [^>]+>|<i [^>]+>.*?</i>)<span>[^<]*</span></a><a class="source-no" href="#q(\d+)"',page):
                self.assertEqual(unescape(url),sources[int(number)-1]['url'],f)
            self.assertEqual(page.count('class="refs"'),1,f)
            self.assertEqual(len(re.findall(r'<li id="q\d+"><span class="source-pill"',page)),len(sources),f)

    def test_static_layouts_are_stable(self):
        for name in ('newsletter.html','modell-atlas.html'):
            page = Path(name).read_text(encoding='utf-8')
            self.assertEqual(page.count('class="edition-head"'),1)
            self.assertEqual(editions.install(page,name),page)
            self.assertEqual(page.count('<main'),1)
            self.assertEqual(page.count('<h1'),1)
