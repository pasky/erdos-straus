"""One fixed CRT group. Arithmetic checks exact, FFT and span optimization floating."""
from math import gcd, isqrt, log, exp, prod
from pathlib import Path
import sys
import numpy as np

full = '--packet' in sys.argv
parts = (9,5,11,41) if full else (9,5,7,11,13)
roots = (2,2,2,6) if full else (2,2,3,2,2)
order = (6,4,10,40) if full else (6,4,6,10,12)
primes = [3,*parts[1:]]
M, size = prod(parts), prod(order)
# 17280 group elements, 24 x 17280 rows at most; no dense group operator.
idx = np.indices(order, dtype=np.int64).reshape(len(parts), size)
units = np.zeros(size, dtype=np.int64)
cond = np.ones(size, dtype=np.int64)
for i,(a,g,h) in enumerate(zip(parts,roots,order)):
    powers = [pow(g,t,a) for t in range(h)]
    assert len(set(powers)) == h
    units += (M//a)*pow(M//a,-1,a)*np.array(powers)[idx[i]]
    cond *= np.where(idx[i]==0,1,np.where((a==9) & (idx[i]%3==0),3,a))
units %= M
lookup = {int(x):j for j,x in enumerate(units)}
assert len(lookup)==size
odd = np.where(idx.sum(axis=0)%2==1)[0]
small = cond[odd]**2 <= M
real = np.where(((2*idx) % np.array(order)[:,None] == 0).all(axis=0))[0]
F = idx[ :,odd].T / np.array(order)[None,:]
Y = round(4*log(M)**2)
weights = np.zeros(size)
for j in range(2,Y):
    if gcd(j,M)!=1 or any(j%d==0 for d in range(2,isqrt(j)+1)):
        continue
    x = j/Y
    weights[lookup[j]] = log(j)*exp(1-1/(4*x*(1-x)))
weights /= weights.sum()
lam = np.fft.fftn(weights.reshape(order)).ravel().real[odd]
print('M Y |G| max_odd min_odd', M,Y,size,lam.max(),lam.min())
ks = [k for k in range(3,M+1,4) if not M%k]


def divisors(n):
    out = [1]
    j = 2
    while j*j <= n:
        t = 1
        count = len(out)
        while n%j==0:
            n //= j
            t *= j
            out.extend(t*u for u in out[:count])
        j = 3 if j==2 else j+2
    if n>1:
        out.extend(n*u for u in out[:])
    return out


def spectrum(n):
    rows = []
    labels = []
    forced = []
    hits = []
    for k in ks:
        if k>=n or gcd(k,n)>1:
            continue
        x = (n+k)//4
        V = set(d%k for d in divisors(x))
        if any(-a%k in V for a in V):
            hits.append(k)
            continue
        v = np.zeros(k)
        indices = list(V)
        v[indices] = 1
        v[[-a for a in indices]] = -1
        c = x%k
        assert all((c*pow(a,-1,k))%k in V for a in V)
        z = v[units%k]
        # Direct full-group coefficient vector, normalized to unit energy.
        ft = np.fft.fftn(z.reshape(order)).ravel()/np.sqrt(size*(z@z))
        assert np.max(abs(ft[k%cond!=0]), initial=0)<2e-12
        assert abs(np.linalg.norm(ft[odd])-1)<2e-12
        # Character value at c on this row, including real-odd vanishing test.
        ck = next(i for i,t in enumerate(units) if t%k == c)
        phase = np.exp(-2j*np.pi*(F @ idx[:,ck]))
        assert np.max(abs(ft[odd]-phase*ft[odd].conj())) < 1e-11
        rneg = (np.round((idx[:,real].T*2/np.array(order)) @ idx[:,ck]).astype(int)%2==1)
        assert np.max(abs(ft[real][rneg]),initial=0)<2e-12
        labels.append(k)
        forced.append(prod(1 if pow(n,(p-1)//2,p)==1 else -1
                           for p in primes if k%p==0 and k%(p*p)!=0)<0)
        rows.append(ft[odd])
    if full:
        print(n, 'tested',len(rows)+len(hits), 'hits',hits,'forcedmiss',np.array(labels)[np.array(forced,dtype=bool)].tolist())
    if not rows:
        return {}
    f = np.array(rows)
    g = (f @ f.conj().T).real
    r = ((f*lam) @ f.conj().T).real
    l = (f[:,small] @ f[:,small].conj().T).real
    if full:
        for d in (3,5,9,11,41,123):
            a = f[:,cond[odd]==d].sum(axis=0)
            print('mass',d,round(float(np.vdot(a,a).real/g.sum()),6))
    out = {}
    for name,subset in [('all',np.ones(len(rows),dtype=bool)),('large',np.array(labels)**2>M),('forced',np.array(forced))]:
        if not subset.any():
            continue
        sub = np.ix_(subset,subset)
        G,R,L = g[sub],r[sub],l[sub]
        s,U = np.linalg.eigh(G)
        keep = s>1e-10
        if not keep.all() and name=='all':
            v = U[:,0]
            print('null',n,[(int(k),float(round(a,6))) for k,a in zip(np.array(labels)[subset],v) if abs(a)>1e-5])
        assert min(s)>-1e-10 and G.sum()>1e-10
        W = U[:,keep]/np.sqrt(s[keep])[None,:]
        best = np.linalg.eigvalsh(W.T @ R @ W)[-1]
        assert best <= lam.max()+1e-10
        out[name] = np.array([len(G),G.sum()/len(G),L.sum()/G.sum(),R.trace()/len(G),R.sum()/G.sum(),best,np.max(abs(R-np.diag(np.diag(R))))])
    return out


def inputs(name):
    return [int(s.split()[0]) for s in (Path('data/z58/screens')/(name+'.txt')).read_text().splitlines() if s and not s.startswith('#')]


def square(n):
    a = isqrt(n) | 1
    while gcd(a,M)>1:
        a += 2
    return a*a


panels = {k:inputs(k) for k in ('star_prime_zeros','gstar_zeros','r8_zeros_1e10','composite_zeros_le8e6')}
panels['near_square'] = [square(n) for n in panels['star_prime_zeros']+panels['gstar_zeros']+panels['r8_zeros_1e10']]
panels['stress'] = [31121,3361,11119687681,3153419441929,6955940568721]
if full:
    panels = {str(n):[n] for n in (3153419441929,square(3153419441929),4545,31121)}
for panel,ns in panels.items():
    vals = [spectrum(n) for n in ns]
    for name in ['all','large','forced']:
        mat = [s[name] for s in vals if name in s]
        if not mat:
            print(panel,name,'empty');continue
        med = np.median(mat,axis=0)
        hi = np.max(mat,axis=0)
        print(panel,name,len(mat),*[f'{x:.5f}' for x in med], 'max R/best',*[f'{x:.5f}' for x in hi[4:6]])
    if panel=='stress':
        for n,s in zip(ns,vals):
            print(n,'large',s.get('large'))
