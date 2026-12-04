"""Parse arXiv API Atom dumps (data/z84/lit_scout/raw/*.xml) into TSV listings."""
import sys, glob, os, xml.etree.ElementTree as ET
ns = {'a': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}
d = 'data/z84/lit_scout'
seen = {}
for f in sorted(glob.glob(f'{d}/raw/*.xml')):
    root = ET.parse(f).getroot()
    for e in root.findall('a:entry', ns):
        aid = e.find('a:id', ns).text.rsplit('/abs/', 1)[1]
        pub = e.find('a:published', ns).text[:10]
        upd = e.find('a:updated', ns).text[:10]
        prim = e.find('arxiv:primary_category', ns).get('term')
        cats = ','.join(c.get('term') for c in e.findall('a:category', ns))
        title = ' '.join(e.find('a:title', ns).text.split())
        auth = '; '.join(a.find('a:name', ns).text for a in e.findall('a:author', ns))
        abst = ' '.join(e.find('a:summary', ns).text.split())
        seen[aid] = (aid, pub, upd, prim, cats, title, auth, abst)
with open(f'{d}/listing.tsv', 'w') as o:
    for v in sorted(seen.values(), key=lambda v: v[1]):
        o.write('\t'.join(v) + '\n')
print(len(seen), 'unique entries')
