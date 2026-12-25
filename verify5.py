import json,glob,sys
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET
import requests
from bs4 import BeautifulSoup as BS
H={'iw':'https://intelligenz-welt.de','kfb':'https://kifachblatt.de'}
def get(u,status=200):
    r=requests.get(u,timeout=25,headers={'Cache-Control':'no-cache'}); assert r.status_code==status,(u,r.status_code); return r
def walk(v):
    if isinstance(v,dict):
        yield v
        for x in v.values(): yield from walk(x)
    elif isinstance(v,list):
        for x in v: yield from walk(x)
maps={'iw':ET.fromstring(get(H['iw']+'/sitemap.xml').content),'iw-en':ET.fromstring(get(H['iw']+'/en/sitemap.xml').content),'kfb':ET.fromstring(get(H['kfb']+'/sitemap.xml').content)}
def check(job):
    site,path,route=job
    a=json.load(open(path)); key='iw-en' if route.startswith('/en/') else site
    url=H[site]+route
    h=BS(get(url).content,'html.parser')
    assert h.select_one('h1').get_text(strip=True)==a['title'],(route,'h1')
    assert h.select_one('link[rel=canonical]')['href']==url,(route,'canonical')
    assert h.select_one("time[datetime='%s']"%a['published']),(route,'visible time')
    assert h.select_one('meta[property="article:published_time"]')['content']==a['published'],(route,'pub')
    assert h.select_one('meta[property="article:modified_time"]')['content']==a['modified'],(route,'mod')
    sch=[v for t in h.select('script[type="application/ld+json"]') for v in walk(json.loads(t.string)) if v.get('@type') in ('NewsArticle','Article')]
    assert len(sch)==1 and sch[0]['datePublished']==a['published'] and sch[0]['dateModified']==a['modified'],(route,'schema')
    for src in a['sources']:
        assert h.select_one('a[href="'+src['url']+'"]'),(route,'source',src['url'])
    hits=[x for x in maps[key].findall('{*}url') if x.findtext('{*}loc')==url]
    assert len(hits)==1 and hits[0].findtext('{*}lastmod')==a['modified'],(route,'sitemap')
    print('OK',url,a['published'],a['modified'],flush=True)
which=sys.argv[1]
jobs=[]
if which=='kfb':
    for p in sorted(glob.glob('/tmp/sakfb/content/articles/seed-asr-2-5-*.json')):
        a=json.load(open(p)); jobs.append(('kfb',p,'/'+a['slug']))
else:
    for p in sorted(glob.glob('/tmp/saiw/content/articles/seed-asr-*.json')):
        a=json.load(open(p)); jobs.append(('iw',p,'/artikel/%s/'%a['slug']))
    for p in sorted(glob.glob('/tmp/saiw/content/en/articles/seed-asr-*.json')):
        a=json.load(open(p)); jobs.append(('iw',p,'/en/articles/%s/'%a['slug']))
with ThreadPoolExecutor(6) as e: list(e.map(check,jobs))
print('ALL',len(jobs),'ok')
