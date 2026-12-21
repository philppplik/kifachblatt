"""Build-time, title-only links from a small fixed list of public RSS feeds."""
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from html import escape, unescape
import json
import re
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
import xml.etree.ElementTree as ET

FEEDS = {
    'iw': ('Intelligenz Welt', 'https://intelligenz-welt.de/feed.xml', 'intelligenz-welt.de', '/artikel/'),
    'hf': ('Hugging Face Blog', 'https://huggingface.co/blog/feed.xml', 'huggingface.co', '/blog/'),
    'pytorch': ('PyTorch Blog', 'https://pytorch.org/feed/', 'pytorch.org', '/blog/'),
}
# The News page adds research sources without changing search or the homepage.
NEWS_ONLY = {
    'bair': ('Berkeley AI Research', 'https://bair.berkeley.edu/blog/feed.xml', 'bair.berkeley.edu', '/blog/'),
    'apple': ('Apple Machine Learning Research', 'https://machinelearning.apple.com/rss.xml',
              'machinelearning.apple.com', '/research/'),
}
NEWS_FEEDS = {**FEEDS, **NEWS_ONLY}
LIMIT = 24
MAX_BYTES = 2_000_000
MAX_AGE = 45 * 86400


def valid_url(value, host, prefix):
    if not value or re.search(r'[\x00-\x20\x7f<>"\\]', value):
        return False
    try:
        u = urlsplit(value)
        return u.scheme == 'https' and u.netloc == host and u.path.startswith(prefix)
    except ValueError:
        return False


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def download(url):
    request = Request(url, headers={'User-Agent': 'KI Fachblatt RSS/1.0', 'Accept': 'application/rss+xml, application/xml, text/xml'})
    with build_opener(NoRedirect()).open(request, timeout=6) as response:
        return response.read(MAX_BYTES + 1)


def clean_rows(rows, key, now):
    _, _, host, prefix = NEWS_FEEDS[key]
    good = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        u, title, ts = (row.get(k) for k in ('u', 't', 'ts'))
        if (not isinstance(u, str) or not valid_url(u, host, prefix)
                or not isinstance(title, str) or not title.strip() or len(title) > 300
                or type(ts) is not int or not now - MAX_AGE <= ts <= now):
            continue
        url = urlsplit(u)._replace(query='', fragment='').geturl()
        if url not in good or ts > good[url]['ts']:
            good[url] = {'u': url, 't': title, 'ts': ts}
    return sorted(good.values(), key=lambda x: (-x['ts'], x['u']))[:LIMIT]


def parse(data, key, now):
    if len(data) > MAX_BYTES or re.search(br'<!\s*(?:DOCTYPE|ENTITY)\b', data, re.I):
        raise ValueError('unsupported RSS document')
    # Accept UTF-8 publisher feeds only; reject alternate encodings before XML parsing.
    text = data.decode('utf-8-sig')
    if '\x00' in text:
        raise ValueError('unsupported RSS encoding')
    root = ET.fromstring(text)
    if root.tag != 'rss' or root.find('channel') is None:
        raise ValueError('not RSS')
    rows = []
    for node in root.findall('./channel/item'):
        try:
            date = parsedate_to_datetime(node.findtext('pubDate', ''))
            if date.tzinfo is None:
                continue
            ts = int(date.timestamp())
        except (ValueError, TypeError, OverflowError):
            continue
        title = ' '.join(unescape(node.findtext('title', '')).split())
        rows.append({'u': node.findtext('link', '').strip(), 't': title, 'ts': ts})
    return clean_rows(rows, key, now)


def refresh(root, now, fetch=download):
    p = Path(root) / 'data/search-rss.json'
    try:
        previous = json.loads(p.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        previous = {}
    if not isinstance(previous, dict):
        previous = {}

    def get(key):
        try:
            rows = parse(fetch(NEWS_FEEDS[key][1]), key, now)
            if rows:
                return key, rows
        except (OSError, URLError, ValueError, ET.ParseError) as exc:
            print(f'KIFB RSS: {key} unavailable ({type(exc).__name__})')
        cached = previous.get(key)
        return key, clean_rows(cached if isinstance(cached, list) else [], key, now)

    with ThreadPoolExecutor(max_workers=len(NEWS_FEEDS)) as pool:
        feeds = dict(pool.map(get, NEWS_FEEDS))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(feeds, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    return feeds


def index_docs(feeds):
    return [{**r, 'ext': True, 'k': NEWS_FEEDS[key][0], 'i': f'/assets/search-rss/{key}.png'}
            for key in FEEDS for r in feeds.get(key, [])]


def favicon(key):
    return (f'<img class="kfb-rss-icon" src="/assets/search-rss/{key}.png" '
            'width="22" height="22" alt="" loading="lazy" decoding="async">')


def source_box(key, rows):
    label = NEWS_FEEDS[key][0]
    icon = favicon(key)
    links = ''.join(f'<li><a rel="external" href="{escape(r["u"], quote=True)}">{icon}'
                    f'<span>{escape(r["t"])}<span aria-hidden="true">&nbsp;↗</span></span></a></li>' for r in rows)
    return f'<div class="kfb-rss-source"><h3>{escape(label)}</h3><ul>{links}</ul></div>'


def news_entries(feeds):
    """Keep the source quotas, but spread IW evenly through a mixed list."""
    iw = [('iw', row) for row in feeds.get('iw', [])[:6]]
    others = {key: feeds.get(key, [])[:2] for key in NEWS_FEEDS if key != 'iw'}
    keys = sorted((key for key in others if others[key]), key=lambda key: (-others[key][0]['ts'], key))
    rest = [(key, others[key][i]) for i in range(2) for key in keys if i < len(others[key])]
    total = len(iw) + len(rest)
    first, second = iter(iw), iter(rest)
    return [next(first if (i + 1) * len(iw) // total > i * len(iw) // total else second)
            for i in range(total)]


def news_section(feeds):
    entries = news_entries(feeds)
    if not entries:
        return ''
    links = ''.join(
        f'<li><a rel="external" href="{escape(row["u"], quote=True)}">{favicon(key)}'
        f'<span><span class="kfb-news-rss-title">{escape(row["t"])}<span aria-hidden="true">&nbsp;↗</span></span>'
        f'<small>{escape(NEWS_FEEDS[key][0])}</small></span></a></li>'
        for key, row in entries)
    return ('<section class="kfb-rss kfb-news-rss" aria-labelledby="kfb-news-rss-title">'
            '<h2 id="kfb-news-rss-title">Aktuell aus den RSS-Quellen</h2>'
            '<p>Externe Meldungen und Analysen zur KI. Die Titel verlinken direkt zum Original.</p>'
            '<ul class="kfb-news-rss-mixed">' + links + '</ul></section>')


def shelf(feeds, homepage=False):
    groups = [source_box(key, feeds[key][:2]) for key in FEEDS if feeds.get(key)]
    if not groups:
        return ''
    title = 'Aus anderen Redaktionen' if homepage else 'Aus externen RSS-Quellen'
    return (f'<section class="kfb-rss" id="kfb-rss" aria-labelledby="kfb-rss-title"><div class="wrap">'
            f'<h2 id="kfb-rss-title">{title}</h2><p>Externe Beiträge. Die Links führen direkt zur Quelle.</p>'
            '<div class="kfb-rss-grid">' + ''.join(groups) + '</div></div></section>')


def install(root, feeds):
    for filename in ('index.html', 'suche.html'):
        page = Path(root) / filename
        content = page.read_text(encoding='utf-8')
        content = re.sub(r'<section class="kfb-rss" id="kfb-rss"[^>]*>.*?</section>', '', content, flags=re.S)
        html = shelf(feeds, homepage=filename == 'index.html')
        if html:
            if content.count('</main>') != 1:
                raise ValueError(f'RSS insertion marker missing in {filename}')
            content = content.replace('</main>', html + '</main>', 1)
        page.write_text(content, encoding='utf-8')
