"""Small benchmark method blocks and explicitly licensed, frozen examples."""
from html import escape
from urllib.parse import urlsplit


def _url(url):
    p = urlsplit(url)
    if p.scheme != 'https' or not p.hostname or p.username or p.password:
        raise ValueError('Expected an HTTPS benchmark source')
    return escape(url, quote=True)


def method(row, css):
    sections = row.get('method_sections', [])
    if not sections:
        return ''
    return (f'<section class="{css}"><h2>Methodik im Detail</h2>'
            + ''.join(f'<h3>{escape(title)}</h3><p>{escape(text)}</p>' for title, text in sections)
            + '</section>')


def example(row, css):
    chart = row.get('leaderboard_example')
    if not chart:
        return ''
    rows = ''.join(f'<tr><th scope="row">{escape(name)}</th><td>{escape(coding)}</td>'
                   f'<td>{escape(design)}</td></tr>' for name, coding, design in chart['rows'])
    return (f'<section class="{css}"><h2>Lesebeispiel: Coding und Design</h2>'
            '<p>Zwei Spalten derselben Ausgabe. Sie messen unterschiedliche Aufgaben und sind keine gemeinsame Rangliste.</p>'
            '<table class="bench-example"><caption>LiveBench 2.0 · Ausgabe vom 6. November 2026 · Punkte (0–100)</caption>'
            '<thead><tr><th scope="col">Modell</th><th scope="col">Coding</th><th scope="col">Design</th></tr></thead>'
            f'<tbody>{rows}</tbody></table><p><a href="{_url(chart["release"])}">LiveBench 2.0</a> · '
            f'<a href="{_url(chart["source"])}">Feste Quelldatei</a> · '
            f'<a href="{_url(chart["license"])}">CC BY 4.0</a> · Auszug, Werte nicht umgerechnet.</p></section>')


CSS = '''
.bench-example{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;margin:12px 0;line-height:1.4}
.bench-example caption{display:table-caption!important;text-align:left;font-weight:600;margin:4px 0}
.bench-example thead{display:table-header-group!important}.bench-example tbody{display:table-row-group!important}
.bench-example tr{display:table-row!important}.bench-example :is(th,td){display:table-cell!important;text-align:right;padding:7px 5px;border-bottom:1px solid var(--line)}
.bench-example th:first-child{text-align:left;overflow-wrap:anywhere}
'''
