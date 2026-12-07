import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from search_focus import install, pick

NOW = datetime.datetime(2026, 12, 7, 17, tzinfo=datetime.timezone.utc)
OWN = dict(slug='modelltest', title='Neues & Modelle', dek='Ein Teaser', section='modelle',
           _pub=NOW - datetime.timedelta(days=1), body=[dict(t='p', x='Ein [Test](/foo) mit Daten.')])
EXTERNAL = dict(license_key='heise', url='https://www.heise.de/news/KI-foo.html',
                title='KI-Update & Modelle', teaser='Unveränderter & sicher ausgegebener Anriss',
                ts=NOW.timestamp() - 300)
FIXTURE = '<html><head></head><body><main><div class="legal"><form></form><p id="sstatus"></p></div></main></body></html>'


class SearchFocusTest(unittest.TestCase):
    def test_selects_alternating_fresh_editorial_and_licensed_items(self):
        rows = pick([OWN, dict(OWN, slug='zukunft', _pub=NOW+datetime.timedelta(days=1)),
                     dict(OWN, slug='werbung', sponsored=True)],
                    [EXTERNAL, dict(EXTERNAL, title='KI Webinar'), 
                     dict(EXTERNAL, url='https://www.heise.de/news/KI-foo.html#dup'),
                     dict(EXTERNAL, url='https://example.test/news/KI-foo.html'),
                     dict(EXTERNAL, url='https://www.heise.de/news/KI-alt.html', ts=0)], NOW)
        self.assertEqual([(i['url'], i['external']) for i in rows],
                         [('/modelltest',False),(EXTERNAL['url'],True)])
        self.assertEqual(rows[1]['excerpt'],EXTERNAL['teaser'])
        self.assertNotIn('/foo',rows[0]['excerpt'])

    def test_generates_once_under_form_and_stays_idempotent(self):
        import json
        with TemporaryDirectory() as d:
            root=Path(d); page=root/'suche.html'; page.write_text(FIXTURE)
            (root/'data').mkdir(); (root/'data/news-pages.json').write_text(json.dumps([EXTERNAL]))
            self.assertEqual(install(root,[OWN],NOW),2)
            result=page.read_text()
            self.assertEqual(install(root,[OWN],NOW),2)
            self.assertEqual(result,page.read_text())
            self.assertLess(result.index('</form>'),result.index('<section class="kfb-focus"'))
            self.assertLess(result.index('<section class="kfb-focus"'),result.index('id="sstatus"'))
            self.assertIn('target="_blank" rel="noopener noreferrer"',result)
            self.assertIn('KI-Update &amp; Modelle',result)

    def test_empty_preserves_plain_search(self):
        with TemporaryDirectory() as d:
            root=Path(d); page=root/'suche.html'; page.write_text(FIXTURE)
            self.assertEqual(install(root,[],NOW),0); self.assertEqual(page.read_text(),FIXTURE)


if __name__ == '__main__':
    unittest.main()
