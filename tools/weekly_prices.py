from pathlib import Path
import re,html
def clean(s):
    s = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s, flags=re.S|re.I)
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', s)).split()).replace('$ ', '$')

import argparse
import json
import time
import urllib.request
from datetime import date, datetime, timezone
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/llm-api-preise.json'
PAGE = ROOT / 'llm-kostenrechner.html'
ECB = 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml'
USD = r'\$(\d+(?:\.\d+)?)(?![\d.,])'
FIELDS = ('input', 'output', 'cached_input')


def fetch(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; KIFachblatt/1.0; +https://kifachblatt.de)'})
            with urllib.request.urlopen(req, timeout=30) as response:
                return response.read(5000000).decode('utf8')
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))


def one(pattern, text):
    matches = re.findall(pattern, text)
    if len(matches) != 1:
        raise ValueError(f'Erwartet genau einen Treffer für {pattern[:70]}, gefunden {len(matches)}')
    return matches[0]


def section(text, header, end=None):
    if header not in text:
        raise ValueError('Tabellenkopf fehlt: ' + header)
    part = text.split(header, 1)[1]
    return part.split(end, 1)[0] if end else part


def assign(target, values):
    for key, raw in zip(FIELDS, values, strict=True):
        new = float(raw) if raw is not None else None
        old = target[key]
        if new == old:
            continue
        if not old or not new or not 0.5 <= new / old <= 2:
            raise ValueError(f'{key}: {old} → {new} muss geprüft werden')
        print(f'  {key}: {old} → {new}')
        target[key] = new


def google(text, model, today):
    block = section(text, '## ' + model['name'] + ' {#' + model['id'] + '}', '## ')
    table = section(block, 'Standard Feature Free Tier Paid Tier, per 1M tokens in USD', 'Grounding')
    current, future = [], []
    for label in ('Input price', 'Output price (including thinking tokens)', 'Context caching price'):
        cell = section(table, label)
        price = re.match(r' (?:Free of charge|Not available) ' + USD, cell)
        if not price:
            raise ValueError(label)
        current.append(price[1])
        tail = cell[price.end():]
        if tail.startswith(' through'):
            future.append(one(r'^ through December 31, 2026\. ' + USD + r' starting January 1, 2027\.', tail))
    if future:
        if len(future) != 3 or model.get('scheduled', {}).get('date', '2027-01-01') != '2027-01-01':
            raise ValueError('Unvollständige Preisstaffel')
        if today >= '2027-01-01':
            current = future
        else:
            if list(map(float, future)) != [model['scheduled'][k] for k in FIELDS]:
                raise ValueError('Angekündigte Preise geändert')
    elif 'scheduled' in model and today < model['scheduled']['date']:
        raise ValueError('Ankündigung fehlt')
    assign(model, current)
    if 'scheduled' in model and today >= model['scheduled']['date']:
        del model['scheduled']


def update(provider, raw, today):
    kind = provider['id']
    text = clean(raw)
    if kind == 'google':
        text = clean(text)
    for model in provider['models']:
        name = re.escape(model['name'])
        print(kind, model['id'])
        if kind == 'openai':
            section(text, 'up to 272,000 input tokens')
            table = section(text, 'Model Input Output Cached input 30m write 12h write', 'All models')
            rates = one(re.escape(model['id']) + (' Short ' + USD + ' Long ' + USD) * 3, table)
            for i, tier in enumerate(model['tiers']):
                assign(tier, rates[i::2])
        elif kind == 'anthropic':
            table = section(text, 'Input Output 5m writes 1h writes Hits and refreshes', 'Additional notes')
            rates = one(name + r' (?:For [^$]{1,140}|The [^$]{1,140})?' + ' '.join([USD + ' / MTok'] * 5), table)
            assign(model, (rates[0], rates[1], rates[4]))
        elif kind == 'google':
            google(text, model, today)
        elif kind == 'mistral':
            table = section(text, 'Model Input Cached input Output')
            inp, cached, out = one(name + ' ' + USD + ' (?:-|'+ USD + ') ' + USD, table)
            assign(model, (inp, out, cached or None))
        elif kind == 'deepseek':
            section(text, 'MODEL deepseek-flash (1) deepseek-v4-pro')
            col = {'deepseek-flash': 0, 'deepseek-v4-pro': 1}[model['id']]
            labels = ('INPUT TOKENS (CACHE MISS)', 'OUTPUT TOKENS', 'INPUT TOKENS (CACHE HIT)')
            rows = [one('1M ' + re.escape(label) + ' OFF-PEAK ' + USD + ' ' + USD + ' PEAK ' + USD + ' ' + USD, text) for label in labels]
            assign(model, [r[col+2] for r in rows])
            assign(model['offpeak'], [r[col] for r in rows])
        elif kind == 'xai':
            section(text, model['name'])
            table = section(text, 'Pricing Standard context Long context Real-time Batch API')
            inp, cached, out = one('Input tokens ' + USD + ' / 1M tokens Cached input tokens ' + USD + ' / 1M tokens Output tokens ' + USD + ' / 1M tokens', table)
            assign(model, (inp, out, cached))
        else:
            raise ValueError(kind)
    provider['stand'] = provider['source']['retrieved'] = today


def refresh(data, page, today, download=fetch):
    for provider in data['providers']:
        update(provider, download(provider['source']['url']), today)
    fx = data['fx']
    daily = ElementTree.fromstring(download(ECB)).find('.//{*}Cube[@time]')
    rate = float(daily.find("{*}Cube[@currency='USD']").get('rate'))
    day = daily.get('time')
    if not (fx['stand'] <= day <= today and 0.85 <= rate / fx['usd_per_eur'] <= 1.15):
        raise ValueError('EZB-Kurs prüfen')
    def fmt(iso):
        return date.fromisoformat(iso).strftime('%d.%m.%Y')
    def quote(value, stamp):
        return '(' + str(value).replace('.', ',') + '), Stand ' + fmt(stamp)
    old = quote(fx['usd_per_eur'], fx['stand'])
    if page.count(old) != 1 or page.count(fmt(data['stand'])) < 8:
        raise ValueError('Quellenblock prüfen')
    page = page.replace(old, '@@ECB@@').replace(fmt(data['stand']), fmt(today))
    page = page.replace('@@ECB@@', quote(rate, day))
    page = page.replace('"dateModified":"' + data['stand'] + '"', '"dateModified":"' + today + '"')
    fx.update(stand=day, usd_per_eur=rate)
    data['stand'] = today
    return page


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding='utf8'))
    page = refresh(data, PAGE.read_text(encoding='utf8'), datetime.now(timezone.utc).date().isoformat())
    if args.write:
        DATA.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode())
        PAGE.write_bytes(page.encode())
