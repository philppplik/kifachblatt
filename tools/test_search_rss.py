from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main

from search_rss import FEEDS, NEWS_FEEDS, index_docs, install, news_entries, news_section, parse, refresh

NOW = 1797836400  # 2026-12-21 07:00 UTC
GOOD_URL = 'https://intelligenz-welt.de/artikel/test/'
GOOD_ITEM = ('<item><title>&lt;em&gt;A&amp;B&lt;/em&gt;</title>'
             f'<link>{GOOD_URL}</link><pubDate>Mon, 21 Dec 2026 06:59:00 GMT</pubDate>'
             '<description>Do not syndicate me</description></item>')


def rss(*items):
    return ('<rss><channel>' + ''.join(items) + '</channel></rss>').encode()


class TitleOnlyFeedTest(TestCase):
    def test_only_approved_source_links_and_fields(self):
        rows = parse(rss(GOOD_ITEM,
                         GOOD_ITEM.replace(GOOD_URL, GOOD_URL + '?tracking=x'),
                         GOOD_ITEM.replace(GOOD_URL, 'https://intelligenz-welt.de.evil.invalid/artikel/test/'),
                         GOOD_ITEM.replace(GOOD_URL, 'javascript:alert(1)'),
                         GOOD_ITEM.replace(GOOD_URL, 'https://intelligenz-welt.de/not-an-article/'),
                         GOOD_ITEM.replace('06:59:00', '07:01:00'),
                         GOOD_ITEM.replace('Dec 2026', 'Oct 2026')), 'iw', NOW)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['u'], GOOD_URL)
        self.assertEqual(rows[0]['t'], '<em>A&B</em>')
        self.assertEqual(set(rows[0]), {'u', 't', 'ts'})

    def test_news_mixes_sources_and_keeps_new_sources_out_of_search(self):
        feeds = {key: [{'u': f'https://{host}{prefix}{i}', 't': f'{name} {i}', 'ts': NOW - i}
                        for i in range(10)] for key, (name, _, host, prefix) in NEWS_FEEDS.items()}
        html = news_section(feeds)
        self.assertEqual(html.count('rel="external"'), 14)
        order = [key for key, _ in news_entries(feeds)]
        self.assertNotEqual(order[0], 'iw')
        self.assertNotIn(('iw', 'iw'), list(zip(order, order[1:])))
        self.assertEqual(html.count('class="kfb-news-rss-mixed"'), 1)
        self.assertEqual({key: order.count(key) for key in NEWS_FEEDS},
                         {key: 6 if key == 'iw' else 2 for key in NEWS_FEEDS})
        self.assertEqual(news_entries({}), [])
        self.assertEqual(len(news_entries({'iw': feeds['iw']})), 6)
        self.assertEqual(html.count('/assets/search-rss/iw.png'), 6)
        self.assertEqual(html.count('/assets/search-rss/apple.png'), 2)
        self.assertEqual({row['k'] for row in index_docs(feeds)}, {f[0] for f in FEEDS.values()})

    def test_feed_dtd_is_not_allowed(self):
        with self.assertRaises(ValueError):
            parse(b'<!DOCTYPE rss [<!ENTITY test "value">]>' + rss(GOOD_ITEM), 'iw', NOW)

    def test_build_uses_cache_on_source_failure_and_install_is_idempotent(self):
        def unavailable(_):
            raise TimeoutError

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            initial = refresh(root, NOW, fetch=lambda url: rss(GOOD_ITEM) if url == FEEDS['iw'][1] else rss())
            self.assertEqual(initial, refresh(root, NOW + 10, fetch=unavailable))
            for page in ['index.html', 'suche.html']:
                (root / page).write_text('<html><main></main></html>')
            install(root, initial)
            first = (root / 'index.html').read_text()
            self.assertIn('Weitere Analysen', first)
            self.assertNotIn('<em>A&B</em>', first)
            self.assertIn('&lt;em&gt;A&amp;B&lt;/em&gt;', first)
            install(root, initial)
            self.assertEqual(first, (root / 'index.html').read_text())


if __name__ == '__main__':
    main()
