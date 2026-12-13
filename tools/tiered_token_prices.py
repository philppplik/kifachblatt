"""Render sourced short/long context text prices without guessing cache tiers."""
from html import escape as E

CSS = '''
.tier-price-panel{border:1px solid var(--p-line);border-radius:12px;padding:clamp(9px,4vw,20px);min-width:0}
.tier-price-table{display:table!important;width:100%;border-collapse:collapse;line-height:1.28;font-size:clamp(13px,2.5vw,16px);font-variant-numeric:tabular-nums}
.tier-price-table caption{text-align:left;font-weight:600;margin-bottom:10px}
.tier-price-table thead{display:table-header-group!important}.tier-price-table tbody{display:table-row-group!important}.tier-price-table tr{display:table-row!important}.tier-price-table caption{display:table-caption!important}
.tier-price-table :is(td,th){display:table-cell!important;padding:8px 3px;border-bottom:1px solid var(--p-line);text-align:right}
.tier-price-table :is(td,th):first-child{text-align:left}
.tier-price-table td{white-space:nowrap}
.tier-price-table th[scope=rowgroup]{padding-top:15px;color:var(--p-fg);background:var(--p-soft)}
@media print{.tier-price-panel{break-inside:avoid}.tier-price-table :is(td,th){padding:5px 3px}}
'''


def usd(value):
    return f'{value:.2f}'.replace('.', ',')


def row(label, input_price, output_price):
    return f'<tr><th scope="row">{E(label)}</th><td>{usd(input_price)}</td><td>{usd(output_price)}</td></tr>'


def head(a, b, c):
    return f'<tr><th scope="col">{a}</th><th scope="col">{b}</th><th scope="col">{c}</th></tr>'


def group(label):
    return f'<tbody><tr><th colspan="3" scope="rowgroup">{label}</th></tr>'


def render(prices):
    threshold = f'{prices["threshold"]:,}'.replace(',', '.')
    out = ('<div class="tier-price-panel"><table class="tier-price-table">'
           '<caption>OpenAI API · Textpreise in US-Dollar je 1 Mio. abgerechnete Tokens</caption>'
           '<thead>' + head('Tarif', 'Eingabe', 'Ausgabe') + '</thead>')
    for idx, (i, o) in enumerate(prices['standard']):
        bound = ['Bis einschließlich', 'Über'][idx]
        star = '*' if idx else ''
        out += group(f'{bound} {threshold} Eingabe-Tokens')
        out += row('Standard', i, o) + row('Batch' + star, i / 2, o / 2) + row('Fast' + star, i * 2, o * 2)
        out += '</tbody>'
    out += group('Prompt-Cache im Standardtarif') + head('Vorgang', 'Bis ' + threshold, 'Über ' + threshold)
    out += ''.join(row(*values) for values in prices['cache']) + '</tbody></table>'
    y, m, d = prices['checked'].split('-')
    return out + (
        '<p class="mr-note">Die Langkontextrate gilt für die gesamte Anfrage. '
        '* Nach Herstellerangabe berechnet: Batch halbiert, Fast verdoppelt den Standardtarif der jeweiligen Kontextstufe. '
        'Kein Flex oder Ultrafast. Audio, regionale Aufschläge und Werkzeugkosten sind nicht enthalten.</p>'
        f'<p class="mr-note">Stand {d}.{m}.{y} · <a href="{E(prices["model_url"])}">OpenAI: Modellseite</a>'
        f' · <a href="{E(prices["pricing_url"])}">OpenAI: API-Preise</a></p></div>')
