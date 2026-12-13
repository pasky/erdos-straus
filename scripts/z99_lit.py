"""Index a December 13 public-metadata cache, or screen the committed title index.

Default: no network or optional dependencies. --index CACHE regenerates the index
from the raw API pages described in notes/z99/LIT_UPDATE.md (not distributed).
"""
import argparse
import collections
import csv
import hashlib
import html
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[1] / 'data/z99/lit'
CATS = 'NT CO AG LO DS RT GR CA FA'.split()
FIRST = '2026-12-03'
PATTERN = (r'straus|egyptian|unit fraction|unit equation|goldb|schanuel|riemann|abc\b|vojta|'
           r'kloosterman|exponential sums|[sz]aremba|inverse theorem|davenport|additive (basis|energy)|'
           r'shifted prime|quadratic nonresidue|continued fraction|[a-z]ieve|chowla|class group|'
           r'prime gap|character sum|diophantine|divisors?|twist|integral points|reciprocal|'
           r'hilbert.s tenth|elliptic curve|s-unit|subspace theorem|sum.product|multiplicative function')


def index(c):
    def clean(t):
        return ' '.join(html.unescape(t).split()) or '(no title)'

    records = {}
    for tag in CATS + [f'updates{i}' for i in range(10)]:
        root = ET.parse(c / (tag+'.xml'))
        entries = root.findall('{*}entry')
        if tag in CATS:
            assert len(entries) == int(root.findtext('{*}totalResults')) > 0
        for x in entries:
            day = x.findtext('{*}updated')[:10]
            if day < FIRST:
                continue
            key = ('arXiv', x.findtext('{*}id').split('/')[-1])
            if key not in records:
                records[key] = [day, [], clean(x.findtext('{*}title'))]
            records[key][1].append(tag)
    works = {}
    for i in range(100):
        page = json.loads((c / f'hex{i}.json').read_text())
        for w in page['works']:
            works[w['identifier']] = w
        if not page['page']['has_more']:
            break
    assert len(works) == page['page']['total'] and not page['page']['has_more']
    for k, w in works.items():
        day = max(w['publishedAt'], w['versionCreatedAt'])[:10]
        if day >= FIRST:
            records['Hexagon', k+'v'+str(w['versionNumber'])] = [day, [w['subject'], w['status']], clean(w['title'])]
    for name in (c/'aimlist').read_text().splitlines():
        s = (c/('aim'+name[13:17])).read_text()
        for i, t in enumerate(re.findall('<span class="notice-title">(.*?)</span>', s), 1):
            records['AIM', name+':'+str(i)] = ['2026-12-'+name[15:17], ['issue'], clean(t)]
    md = (c/'md').read_text()
    cards = re.findall(r'data-slug="([^"]+)"[^>]*?data-title="([^"]+)"', md)
    assert len(cards) == md.count(' data-title=') > 0
    for slug, title in cards:
        records['MathDiscoveries', slug] = ['2026-12-13', ['snapshot'], clean(title)]
    for name in ['ghrepo','githubgold']:
        obj = json.loads((c/name).read_text())
        assert len(obj['items']) == obj['total_count']
        for item in obj['items']:
            records['GitHub',item['full_name']] = [item['pushed_at'][:10],[name],clean(item['description'] or '(no description)')]
    with (BASE / 'index.tsv').open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['catalog','id','date','scope','title_or_description'])
        for (src,k),(day,scope,title) in sorted(records.items()):
            writer.writerow([src,k,day,','.join(scope),title])


def sources(c):
    """Record bytes consulted separately from the publication metadata."""
    oai = 'https://raw.githubusercontent.com/openai/math/0a7d702ba75db81ba09de7600adeefcd637588c1/'
    md = 'https://mathdiscoveries.org/static/papers/erdos-straus-type-ii/2026-12-06-v5/erdos-straus-type-ii-2026-12-06-v5-'
    mur = 'https://raw.githubusercontent.com/planicrand/erdos-straus-depth-lean/'
    qb = mur + 'fbb8285101fc8c8fe4fcb91f1a691c131ac4c0c8/'
    files = {
        'hug.pdf':md+'paper.pdf', 'dos.pdf':md+'verification-dossier.pdf',
        'mdg.pdf':md.replace('erdos-straus-type-ii','goldbach-residue-coverings')+'paper.pdf',
        'ald.pdf':'https://hexagonmath.org/pdf/2612.00589v2',
        'mur.pdf':'https://hexagonmath.org/pdf/2612.00768v1',
        'qbar.pdf':qb+'preprint/quarter-barrier-v0.7.1.pdf',
        'qbar.readme':qb+'lean/quarter-barrier-v0.7.1/verification-v071/README.md',
        'V16Audit.log':mur+'ec31050cd1741f8e2cd9e6aca1184473a6f22e6c/lean/quarter-range/verification/axiom-audit.log',
        'mur_log':mur+'4de76f3c4d8707825460281c26db6ba6381ac051/ESCDepthEndpoint_build_log.txt',
        'kri.tex':'https://zenodo.org/api/records/25137344/files/erdos_straus_super_order.tex/content',
        'ap.tar.gz':'https://alpo.ge/statements_only.tar.gz',
    }
    # Second-pass PDFs are separate: arXiv and Hexagon share the ID syntax.
    for tag in ['2612.00850v1','2612.00847v1','2612.00795v2','2612.01240v1']:
        files['aux/'+tag+'.pdf'] = 'https://hexagonmath.org/pdf/'+tag
    for tag in ['2612.11578v1','2612.15257v1','2612.15621v1']:
        files['aux/'+tag+'.pdf'] = 'https://arxiv.org/pdf/'+tag
    ct = 'https://raw.githubusercontent.com/cktang88/erdos-strauss-conjecture/1a8921852059473890d4013f9869c494e35c52ce/'
    for path in ['research/NormRotation.md','research/reviews/TwoResidues.md','STATE.md']:
        files['ct'+Path(path).name] = ct+path
    for path in ['research/ReflectMark.md','research/reviews/NormRotation.md','WORKQUEUE.md']:
        files['ct2'+Path(path).name] = ct+path
    for tag in ['schanuel','abc','erh','exotic4sphere']:
        files[tag+'mit'] = 'https://math.mit.edu/~drew/'+tag+'/'
    for tag in ['381','382','383','384']:
        files[tag+'.md'] = oai+'lean/docs/'+tag+'.md'
    for tag in ['Schanuel','PadicSchanuel','PadicLogarithms','ComplexLogarithms','ClassicalABC','EffectiveABC','SharpHigherABC','TruncatedVojta','EffectiveVojta','ExtendedRiemannHypothesis','HeckeArtin']:
        files[tag+'.lean'] = oai+'lean/ComparatorChallenges/'+tag+'.lean'
    for path in c.glob('*.pdf'):
        if path.name in files:
            continue
        if path.name.startswith('ar26'):
            url = 'https://arxiv.org/pdf/'+path.stem[2:]
        elif path.name.startswith('26'):
            url = 'https://hexagonmath.org/pdf/'+path.stem
        elif path.name.startswith('z2'):
            data = (c/path.stem) if path.stem!='z24695011' else (c/'z24695010')
            url, = [f['links']['self'] for f in json.loads(data.read_text())['files'] if f['key'].endswith('.pdf')]
        else:
            url = oai+'preprints/'+path.stem+'-December-11-2026/paper.pdf'
        files[path.name] = url
    with (BASE / 'sources.tsv').open('w') as f:
        print('sha256','url',sep='\t',file=f)
        for name,url in sorted(files.items()):
            with (c/name).open('rb') as src:
                print(hashlib.file_digest(src,'sha256').hexdigest(),url,sep='\t',file=f)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--index', type=Path)
    ap.add_argument('--grep', metavar='REGEX', help='print matching records instead of totals')
    args = ap.parse_args()
    if args.index:
        index(args.index)
        sources(args.index)
    totals = collections.Counter()
    match = collections.Counter()
    cats = collections.Counter()
    pattern = re.compile(args.grep or PATTERN, flags=re.I)
    with (BASE / 'index.tsv').open() as f:
        rows = csv.reader(f, delimiter='\t')
        next(rows)
        for src,k,day,scope,title in rows:
            if src == 'arXiv':
                tags = [s for s in scope.split(',') if s in CATS]
                cats.update(tags)
                if not tags:
                    src = 'arXiv-update-only'
            totals[src] += 1
            if pattern.search(title):
                match[src] += 1
                if args.grep:
                    print(src, k, day, title)
    if not args.grep:
        print('category counts', dict(cats))
        for src in totals:
            print(src, totals[src], 'title-filter', match[src])


if __name__ == '__main__':
    main()
