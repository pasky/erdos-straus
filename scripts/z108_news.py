"""Recount/search Dec 15 literature metadata offline. --cache rebuilds from original raw responses."""
import argparse
import collections
import csv
import hashlib
import html
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[1] / 'data/z108/news'
START = '2026-12-13'


def clean(s):
    return ' '.join(html.unescape(s or '').split())


def rebuild(cache):
    records = {}
    for path in sorted(cache.glob('*.xml')):
        root = ET.parse(path)
        entries = root.findall('{*}entry')
        tag = path.stem
        category = len(tag) == 2
        if category:
            assert len(entries) == int(root.findtext('{*}totalResults')) > 0
        for x in entries:
            day = x.findtext('{*}updated')[:10]
            key = ('arXiv', x.findtext('{*}id').split('/abs/')[-1])
            if not category and day < START:
                continue
            item = records.setdefault(key, [day, [], clean(x.findtext('{*}title'))])
            item[1].append(tag)
    works = {}
    for i in range(60):
        page = json.loads((cache / f'hex{i}').read_text())
        for w in page['works']:
            works[w['identifier']] = w
        if not page['page']['has_more']:
            break
    assert len(works) == page['page']['total'] and not page['page']['has_more']
    for k, w in works.items():
        day = max(w['publishedAt'], w['versionCreatedAt'])[:10]
        if day >= START:
            records['Hexagon', k+'v'+str(w['versionNumber'])] = [day, [w['subject'], w['status']], clean(w['title'])]
    for name in ['gh', 'gh2']:
        obj = json.loads((cache / name).read_text())
        for repo in obj['items']:
            records['GitHub', repo['full_name']] = [repo['pushed_at'][:10], [name], clean(repo['description']) or '(no description)']
    for name in ['dc0', 'dc1', 'dc2']:
        obj = json.loads((cache / name).read_text())
        for rec in obj['data']:
            a = rec['attributes']
            records['DataCite', rec['id']] = [a['updated'][:10], [name], clean(a['titles'][0]['title'])]
    for path in sorted(cache.glob('2026*.html')):
        for i, t in enumerate(re.findall('<span class="notice-title">(.*?)</span>', path.read_text()), 1):
            records['AIM', f'{path.name}:{i}'] = ['2026-12-'+path.name[6:8], ['issue'], clean(t)]
    BASE.mkdir(parents=True, exist_ok=True)
    with (BASE / 'index.tsv').open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['catalog', 'id', 'date', 'scope', 'title_or_description'])
        for (src, key), (day, scope, title) in sorted(records.items()):
            writer.writerow([src, key, day, ','.join(scope), title])
    sources = {}
    for path in cache.glob('url-*'):
        for row in path.read_text().splitlines():
            key, digest, url = row.split('\t')
            assert hashlib.sha256((cache / key).read_bytes()).hexdigest() == digest
            sources[key] = (digest, url)
    with (BASE / 'sources.tsv').open('w') as f:
        print('cache_name', 'sha256', 'url', sep='\t', file=f)
        for key in sorted(sources):
            print(key, *sources[key], sep='\t', file=f)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path)
    parser.add_argument('--grep', help='regex on title/description or scope')
    args = parser.parse_args()
    if args.cache:
        rebuild(args.cache)
    totals = collections.Counter()
    with (BASE / 'index.tsv').open() as f:
        for row in csv.DictReader(f, delimiter='\t'):
            if args.grep:
                if re.search(args.grep, row['title_or_description']+' '+row['scope'], re.I):
                    print(row['catalog'], row['id'], row['title_or_description'])
            else:
                totals[row['catalog']] += 1
    if not args.grep:
        print(dict(totals))


if __name__ == '__main__':
    main()
