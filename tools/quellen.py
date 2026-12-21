"""Static citations with a direct source link and a separate footnote anchor."""
from functools import lru_cache
from html import escape
from pathlib import Path
import re
from urllib.parse import urlsplit

NAMES = {
    'arxiv.org':'arXiv', 'huggingface.co':'Hugging Face', 'github.com':'GitHub',
    'openai.com':'OpenAI', 'anthropic.com':'Anthropic', 'elastic.co':'Elastic',
    'ai.google.dev':'Google AI', 'blog.google':'Google', 'research.google':'Google Research',
    'deepmind.google':'Google DeepMind', 'genai.owasp.org':'OWASP', 'heise.de':'heise',
    'ark.volcengine.com':'Volcano Engine', 'crfm.stanford.edu':'Stanford CRFM',
    'techcrunch.com':'TechCrunch', 'ai.meta.com':'Meta AI', 'dev.meta.ai':'Meta',
}
ICONS = {f.stem for f in Path('assets/quellen').glob('*.svg')}
CITE = re.compile(r'<sup(?: class="cr")?>\s*\[?<a (?:id="cr\d+-\d+" )?href="#q\d+"[^>]*>.*?</sup>')
LINK = re.compile(r'<a (?:id="(cr\d+-\d+)" )?href="#q(\d+)"[^>]*>.*?</a>')


@lru_cache(maxsize=1024)
def site(url, publisher=''):
    host = (urlsplit(url).hostname or '').removeprefix('www.')
    name = NAMES.get(host)
    if not name:
        name = publisher if 1 < len(publisher) <= 23 and publisher != 'Primärquelle' else host
    key = host
    if key not in ICONS and key.endswith('.github.io'):
        key = 'github.com'
    if key not in ICONS:
        key = max((h for h in ICONS if host.endswith('.'+h)),key=len,default=host)
    icon = (f'<img src="/assets/quellen/{key}.svg" width="16" height="16" alt="" loading="lazy" decoding="async">'
            if key in ICONS else f'<i aria-hidden="true">{escape(name[:1].upper())}</i>')
    return f'{icon}<span>{escape(name)}</span>'


def pill(url, title, publisher='', number='', anchor=None):
    if not url.startswith('https://'):
        raise ValueError('Quellenlink benötigt HTTPS')
    prefix = f' id="{anchor}"' if anchor else ''
    note = f'<a class="source-no" href="#q{number}" aria-label="Zum Beleg {number}">{number}</a>' if number else ''
    return (f'<span class="source-pill"{prefix}><a href="{escape(url)}" rel="external noopener" '
            f'title="{escape(title)}">{site(url,publisher)}</a>{note}</span>')


def install(text, sources):
    def group(match):
        links = []
        for anchor, num in LINK.findall(match[0]):
            if not 0 < int(num) <= len(sources):
                return match[0]
            s = sources[int(num)-1]
            links.append(pill(s['url'],s['title'],s.get('publisher',''),num,anchor))
        return ' '.join(links)

    text = CITE.sub(group,text)
    def ref(match):
        s = sources[int(match[1])-1]
        return match[0] + pill(s['url'],s['title'],s.get('publisher','')) + ' '
    return re.sub(r'<li id="q(\d+)">(?=<a href="https://)',ref,text)
