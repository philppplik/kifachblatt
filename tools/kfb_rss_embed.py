#!/usr/bin/env python3
"""KI Fachblatt: Doku-Seite und skriptfreies Build-Zeit-Widget fuer den RSS-Feed (wie bei Intelligenz Welt).
Schreibt embed-rss-feed/index.html (Doku) und embed-rss-feed/de/index.html (Widget). Stdlib only."""
from base64 import b64encode
from datetime import timezone
from email.utils import parsedate_to_datetime
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

PATH = '/embed-rss-feed/'
LOGO_PATH = 'assets/logo-192.png'
FEED = '/feed.xml'

WIDGET_STYLE = """
:root{color-scheme:light dark;--bg:#fff;--fg:#1d1a16;--mut:#5d5648;--line:#e6dfd2;--accent:#8a5a00}
@media(prefers-color-scheme:dark){:root{--bg:#17140f;--fg:#f5efe4;--mut:#c9bfa9;--line:#453d2d;--accent:#f0c46a}}
*{box-sizing:border-box}body{margin:0;padding:16px 18px;font:14px/1.5 system-ui,sans-serif;background:var(--bg);color:var(--fg)}
header{display:flex;align-items:center;gap:10px}header img{width:32px;height:32px;flex:none}h1{font-size:19px;margin:0 0 2px;letter-spacing:-.02em}a{color:inherit;text-underline-offset:.19em;overflow-wrap:anywhere}
a:hover,a:focus-visible{color:var(--accent)}p{margin:0}ul{list-style:none;padding:0;margin:10px 0 0}
li{padding:10px 0;border-top:1px solid var(--line)}li a{font-weight:620}.meta{font-size:12px;color:var(--mut);margin-top:3px}
"""

def snippet(base):
    return (f'<iframe src="{base}{PATH}de/"\n'
            '  title="KI-News vom KI Fachblatt"\n'
            '  loading="lazy" referrerpolicy="no-referrer"\n'
            '  sandbox="allow-popups allow-popups-to-escape-sandbox"\n'
            '  style="width: 100%; height: 430px; border: 0;">\n</iframe>')

def allowed(url):
    try:
        u = urlsplit(url)
        return u.scheme == 'https' and u.hostname and not u.username and not u.password
    except ValueError:
        return False

def add_channel_image(path, base):
    raw = path.read_text(encoding='utf-8')
    root = ElementTree.fromstring(raw)
    channel = root.find('channel')
    if channel is None:
        raise ValueError('RSS channel missing in feed.xml')
    if channel.find('image') is None:
        if '</language>' not in raw:
            raise ValueError('RSS language missing in feed.xml')
        title = escape(channel.findtext('title') or 'KI Fachblatt')
        website = escape(channel.findtext('link') or base)
        image = f'<image><url>{base}/assets/favicon-32.png</url><title>{title}</title><link>{website}</link><width>32</width><height>32</height></image>'
        # Keep the existing XML feed byte-for-byte, apart from the channel image.
        path.write_text(raw.replace('</language>', '</language>' + image, 1), encoding='utf-8')
    return root

def write_widget(root_dir, base):
    root_dir = Path(root_dir)
    logo = b64encode((root_dir / LOGO_PATH).read_bytes()).decode('ascii')
    root = add_channel_image(root_dir / 'feed.xml', base)
    items, seen = [], set()
    for item in root.findall('./channel/item'):
        title = (item.findtext('title') or '').strip()
        url = (item.findtext('link') or '').strip()
        if not title or not allowed(url) or url in seen:
            continue
        seen.add(url)
        source = (item.findtext('source') or urlsplit(url).hostname or 'KI Fachblatt').strip()
        date = ''
        ts = 0
        try:
            parsed = parsedate_to_datetime(item.findtext('pubDate') or '')
            ts = (parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)).timestamp()
            dt = parsed.date()
            date = ' \u00b7 <time datetime="' + dt.isoformat() + '">' + dt.strftime('%d.%m.%Y') + '</time>'
        except (ValueError, TypeError, OverflowError):
            pass
        items.append((ts, f'<li><a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(title)}</a><p class="meta">{escape(source)}{date}</p></li>'))
    items = [fragment for _, fragment in sorted(items, key=lambda row: row[0], reverse=True)[:5]]
    if not items:
        items.append('<li>Derzeit keine Eintraege</li>')
    path = root_dir / 'embed-rss-feed' / 'de' / 'index.html'
    path.parent.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<meta name="robots" content="noindex,follow"><meta name="referrer" content="no-referrer">'
            """<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">"""
            f'<title>KI-News vom KI Fachblatt</title><style>{WIDGET_STYLE}</style></head><body><main><header><img src="data:image/png;base64,{logo}" alt="" width="32" height="32"><div><h1>KI-News vom KI Fachblatt</h1>'
            f'<p class="meta"><a href="{base}{FEED}" target="_blank" rel="noopener noreferrer">RSS (DE)</a></p></div></header><ul>'
            + ''.join(items) + '</ul></main></body></html>')
    path.write_text(page, encoding='utf-8')

def docs_inner(base):
    return ('<div class="legal"><div class="kicker">Einbetten</div><h1>RSS-Feed einbetten</h1>'
            '<p>Binde die aktuellen KI-Schlagzeilen des KI Fachblatts in deine Website ein.</p>'
            '<section><h2>Feed-Adresse fuer Reader und CMS</h2>'
            f'<p><a href="{FEED}"><code>{base}{FEED}</code></a></p>'
            '<p>Kopiere die XML-Adresse in deinen RSS-Reader oder in ein RSS- bzw. Feed-Modul deines CMS. Die XML-Adresse liefert Daten, aber kein fertiges Design. Behalte beim Anzeigen den Link zur Originalquelle und die Quellenangabe bei. Der Feed ist keine pauschale Lizenz zur Uebernahme ganzer Beitraege oder Bilder.</p></section>'
            '<section><h2>Widget per HTML einbauen</h2>'
            '<p>Kopiere den Code in einen HTML-Block. Das Widget zeigt bis zu fuenf Eintraege mit Links. Passe die Hoehe nach Bedarf an. Wenn dein CMS iframes blockiert, nutze stattdessen sein RSS-Modul oder verlinke den Feed. Falls deine Website eine Content Security Policy verwendet, muss sie <code>https://kifachblatt.de</code> in <code>frame-src</code> zulassen.</p>'
            f'<pre tabindex="0"><code>{escape(snippet(base))}</code></pre>'
            '<p>Das Widget kommt ohne Skripte und Tracking aus. Beim Einbetten laedt der Browser trotzdem eine Seite vom KI Fachblatt; wenn du das vermeiden willst, binde stattdessen einen normalen Link ein.</p>'
            f'<p><a href="{PATH}de/">Widget oeffnen</a></p></section></div>')

def write_docs(root_dir, base, simple_page, shell_top, shell_bottom):
    p = Path(root_dir) / 'embed-rss-feed'
    p.mkdir(parents=True, exist_ok=True)
    (p / 'index.html').write_text(simple_page('RSS-Feed einbetten | KI Fachblatt',
        'KI-Schlagzeilen des KI Fachblatts einbetten: RSS-Feed-Adresse fuer Reader und CMS plus skriptfreies iframe-Widget.',
        base + PATH, docs_inner(base), shell_top, shell_bottom), encoding='utf-8')
