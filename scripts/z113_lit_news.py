"""z113 LIT: Dec 15-20 2026 literature metadata screen (arXiv, Hexagon, GitHub, DataCite).

--fetch DIR   download raw responses into DIR (network), then rebuild
--cache DIR   rebuild data/z113/lit/{index,sources}.tsv from raw responses in DIR
--grep RE     search the committed index (offline)
With no option, print per-catalog totals of the committed index.
"""
import argparse
import collections
import csv
import hashlib
import html
import json
from pathlib import Path
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[1] / 'data/z113/lit'
START = '2026-12-15'
END = '2026-12-20'
CATS = ['NT', 'CO', 'AG', 'LO', 'GM', 'HO']
KEYS = ['Erdos-Straus', 'Erdős-Straus', 'Erdos Straus', 'Egyptian fraction', 'Egyptian fractions', 'unit fractions',
        'Birch Swinnerton-Dyer', 'Tate-Shafarevich', 'Beal conjecture', 'Riemann hypothesis elliptic',
        'Lean formalization', 'Mordell curve', 'Sierpinski 5/n']
UA = {'User-Agent': 'es-campaign-lit/1.0 (mailto:pasky@ucw.cz)'}


def clean(s):
    return ' '.join(html.unescape(s or '').split())


def arxiv_url(q, n):
    return 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(
        {'search_query': q, 'sortBy': 'lastUpdatedDate', 'sortOrder': 'descending', 'max_results': n})


def fetch(cache):
    cache.mkdir(parents=True, exist_ok=True)
    urls = {}
    d0, d1 = START.replace('-', ''), END.replace('-', '')
    for c in CATS:
        urls[f'cat-{c}.xml'] = arxiv_url(f'cat:math.{c} AND submittedDate:[{d0}0000 TO {d1}2359]', 1000)
    for k in KEYS:
        urls[f"kw-{k.replace('/', '_')}.xml"] = arxiv_url(f'all:"{k}"', 60)
    for k in ['erdos-straus', 'erdos+straus', 'egyptian+fraction']:
        urls[f'gh-{k}.json'] = f'https://api.github.com/search/repositories?q={k}+pushed%3A%3E%3D{START}&sort=updated&per_page=100'
    for k in ['Erdős-Straus', 'Erdos-Straus', 'Egyptian fraction']:
        q = urllib.parse.quote(f'titles.title:"{k}" AND updated:[{START} TO {END}]')
        urls[f'dc-{k}.json'] = f'https://api.datacite.org/dois?query={q}&page%5Bsize%5D=100'
    for name, url in urls.items():
        if (cache / name).exists():
            continue
        data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        (cache / name).write_bytes(data)
        print(name, len(data))
        time.sleep(3.5)
    # Hexagon: paginate until older than START
    url, i = 'https://hexagonmath.org/api/v1/works?limit=100', 0
    while url:
        data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        name = f'hex{i:02d}.json'
        (cache / name).write_bytes(data)
        urls[name] = url
        page = json.loads(data)
        oldest = min(max(w['publishedAt'], w['versionCreatedAt'])[:10] for w in page['works'])
        print(name, len(page['works']), oldest)
        if not page['page']['has_more'] or oldest < START or i > 40:
            break
        url = 'https://hexagonmath.org/api/v1/works?limit=100&cursor=' + page['page']['next_cursor']
        i += 1
        time.sleep(1)
    with (cache / 'urls.tsv').open('w') as f:
        for name, url in urls.items():
            print(name, url, sep='\t', file=f)


def rebuild(cache):
    records = {}
    for path in sorted(cache.glob('*.xml')):
        root = ET.parse(path)
        for x in root.findall('{*}entry'):
            day = x.findtext('{*}updated')[:10]
            if day < START:
                continue
            key = ('arXiv', x.findtext('{*}id').split('/abs/')[-1])
            cats = [c.get('term') for c in x.findall('{*}category')]
            item = records.setdefault(key, [day, set(), clean(x.findtext('{*}title'))])
            item[1].add(path.stem)
            item[1].update(c for c in cats if c.startswith('math.'))
    for path in sorted(cache.glob('hex*.json')):
        for w in json.loads(path.read_text())['works']:
            day = max(w['publishedAt'], w['versionCreatedAt'])[:10]
            if day >= START:
                records['Hexagon', w['identifier'] + 'v' + str(w['versionNumber'])] = [
                    day, {str(w.get('subject')), str(w.get('status'))}, clean(w['title'])]
    for path in sorted(cache.glob('gh-*.json')):
        for repo in json.loads(path.read_text()).get('items', []):
            records['GitHub', repo['full_name']] = [repo['pushed_at'][:10], {path.stem},
                                                   clean(repo['description']) or '(no description)']
    for path in sorted(cache.glob('dc-*.json')):
        for rec in json.loads(path.read_text()).get('data', []):
            a = rec['attributes']
            records['DataCite', rec['id']] = [a['updated'][:10], {path.stem}, clean(a['titles'][0]['title'])]
    BASE.mkdir(parents=True, exist_ok=True)
    with (BASE / 'index.tsv').open('w') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['catalog', 'id', 'date', 'scope', 'title_or_description'])
        for (src, key), (day, scope, title) in sorted(records.items()):
            w.writerow([src, key, day, ','.join(sorted(scope)), title])
    urls = dict(r.split('\t') for r in (cache / 'urls.tsv').read_text().splitlines())
    with (BASE / 'sources.tsv').open('w') as f:
        print('cache_name', 'sha256', 'url', sep='\t', file=f)
        for name in sorted(urls):
            print(name, hashlib.sha256((cache / name).read_bytes()).hexdigest(), urls[name], sep='\t', file=f)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--fetch', type=Path)
    ap.add_argument('--cache', type=Path)
    ap.add_argument('--grep')
    a = ap.parse_args()
    if a.fetch:
        fetch(a.fetch)
        rebuild(a.fetch)
    elif a.cache:
        rebuild(a.cache)
    tot = collections.Counter()
    with (BASE / 'index.tsv').open() as f:
        for row in csv.DictReader(f, delimiter='\t'):
            if a.grep:
                if re.search(a.grep, row['title_or_description'] + ' ' + row['scope'], re.I):
                    print(row['catalog'], row['id'], row['date'], row['title_or_description'][:150])
            else:
                tot[row['catalog']] += 1
    if not a.grep:
        print(dict(tot))


if __name__ == '__main__':
    main()
