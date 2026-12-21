import json
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://kifachblatt.de'


def read(path):
    return (ROOT / path).read_text(encoding='utf8')


class Magazine(unittest.TestCase):
    def setUp(self):
        self.urls = [row[0].text for row in ElementTree.parse(ROOT / 'sitemap.xml').getroot()]

    def test_sitemap(self):
        self.assertEqual(len(set(self.urls)), len(self.urls))
        for url in self.urls:
            path = url.removeprefix(BASE + '/')
            file = path + ('index.html' if not path or path.endswith('/') else '.html')
            head = read(file).split('</head>')[0]
            self.assertIn('property="og:image"', head, file)
            self.assertIn('application/ld+json', head, file)
            self.assertNotRegex(head, r'<meta [^>]*content="noindex')
            for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', head, re.S):
                json.loads(ld)

    def test_voices(self):
        names = json.loads(read('content/stimmen.json'))
        self.assertEqual(len(names), 20)
        directory = read('redakteur/index.html')
        self.assertEqual(directory.count('<div'), directory.count('</div>'))
        for i, (name, *_) in enumerate(names):
            url = '/redakteur/' + name.lower().replace(' ', '-')
            self.assertIn(f'href="{url}"', directory)
            self.assertNotIn(BASE + url, self.urls)
            page = read(url[1:] + '.html')
            self.assertIn('content="noindex,follow"', page)
            self.assertNotIn('Fiktives Autorenprofil', page)
            self.assertIn('Name, Porträt und Profil sind erfunden.', page)
            self.assertIn(f'profil-{i}.webp', page)
            self.assertNotIn('rel="author"', page)

    def test_topics(self):
        search = json.loads(read('search-index.json'))['docs']
        for d in json.loads(read('content/dossiers.json')):
            url = '/thema/' + d['slug']
            self.assertIn(BASE + url, self.urls)
            self.assertIn(BASE + url, read('llms.txt'))
            self.assertEqual(sum(row['u'] == url for row in search), 1)
            page = read(url[1:] + '.html')
            self.assertEqual(page.count('<main'), 1)
            self.assertEqual(page.count('<h1'), 1)
            self.assertIn(d['answer'], page)
            self.assertEqual(page.count('/assets/magazin/site.js'), 1)
