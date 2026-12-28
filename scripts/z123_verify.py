#!/usr/bin/env python3
"""Exact directed quadrangle walks, negative fixed cells and shortest costs."""
from collections import Counter, deque
from array import array
from itertools import groupby
from math import gcd, isqrt
import sys

# Original g chart. A,B on f and B^-1,A^-1 on g are labels 0,1,2,3.

def steps(m):
    a,b,c,d=m
    return ((a+2*b,b,c+2*d,d),(a,b-2*a,c,d-2*c),
            (a-2*c,b-2*d,c,d),(a,b,c+2*a,d+2*b))


def arcs(x,y):
    if y==0:return 9
    if y<0:x,y=-x,-y
    if x < -y: return 1
    if x == -y: return 3
    if x < 0: return 2
    if x == 0: return 6
    if x < y:return 4
    if x == y:return 12
    return 8


def crosses(a,b,c,d):
    # f: [0,1], [infty,-1] mapped into g; g: [infty,1], [0,-1] into f
    return (not arcs(b,d)&arcs(a+b,c+d), not arcs(a,c)&arcs(b-a,d-c),
            not arcs(d,-c)&arcs(d-b,a-c), not arcs(-b,a)&arcs(-b-d,a+c))


def graph(p):
    assert p>1 and p%4==1 and all(p%a for a in range(2,isqrt(p)+1))
    O=(p,0,0,1)
    ind={O:0}
    cells=[O]
    out=array('i'); inc=array('i',[ -1 ]*4)
    for i,m in enumerate(cells):
        for k,(ok,n) in enumerate(zip(crosses(*m),steps(m))):
            if ok:
                j=ind.get(n)
                if j is None:
                    j=ind[n]=len(cells)
                    cells.append(n)
                    inc.extend((-1,)*4)
                assert inc[4*j+k]==-1
                inc[4*j+k]=i
            else:
                j=-1
            out.append(j)
    neg=[]
    for i,(a,b,c,d) in enumerate(cells):
        if a<0 and b==c:
            assert a*d-b*c==p and abs(b)<min(-a,-d)
            neg.append(i)
        t=ind[a,c,b,d]
        for k in range(4):
            j=out[4*i+k]
            h=inc[4*t+(k^2)]
            if j<0:
                assert h<0
            else:
                x,y,z,w=cells[j]
                assert ind[x,z,y,w]==h
    return cells,out,inc,neg


# state 4*i + last f letter (low bit) + last g letter (high bit).
BITS=(1,1,2,2)
NEXT=[[(s&~b)|((k&1)*b) for k,b in enumerate(BITS)] for s in range(4)]

def costs(out):
    q=deque([0]); d=bytearray([255])*len(out); d[0]=0
    while q:
        t=q.popleft(); i=t&~3; s=t&3
        for k in range(4):
            j=out[i+k]
            if j<0:continue
            v=NEXT[s][k]; u=4*j+v
            z=d[t]+(s!=v)
            if d[u]>z:
                d[u]=z
                if s!=v:q.append(u)
                else:q.appendleft(u)
    return d


def pred(t,d,inc):
    s=t&3
    for k,b in enumerate(BITS):
        if NEXT[s][k]!=s:continue
        i=inc[(t&~3)+k]
        if i<0:continue
        h=4*i+s
        if d[h]==d[t]:yield h,k
        if d[h^b]+1==d[t]:yield h^b,k


def top(i,d):
    w=[d[4*i+s]+(s in (1,2)) for s in range(4)]
    z=min(w)
    assert z%4==2
    return z//2,[4*i+s for s in range(4) if w[s]==z]


def allpairs(indices,d,inc):
    # Hash-consed word pairs on only the needed predecessor cones.
    succ={}; count={}; q=list(indices)
    for t in q:
        if t in count:continue
        count[t]=0
        for h,k in pred(t,d,inc):
            succ.setdefault(h,[]).append((t,k))
            count[t]+=1
            q.append(h)
    assert count[0]==0
    q=[0]; pairs={0:{(0,0)}}; extends={}; words=[None]
    for h in q:
        for t,k in succ.get(h,()):
            ps=pairs.setdefault(t,set())
            a=k>>1; b=k&1
            for u in pairs[h]:
                v=u[a],b
                j=extends.get(v)
                if j is None:
                    j=extends[v]=len(words)
                    words.append(v)
                ps.add((u[0],j) if a else (j,u[1]))
            count[t]-=1
            if not count[t]:q.append(t)
    assert len(q)==len(count)
    def decode(h):
        runs=[]
        while h:
            h,b=words[h]
            runs.append('AB'[b])
        return ''.join(reversed(runs))
    return {i: sorted((decode(x),decode(y)) for x,y in pairs[i]) for i in indices}


def runs(s):
    return tuple(len(list(g)) for _,g in groupby(s))


def demo3361(cells,out,result):
    # Start with a signed word, not a Type II enumeration.
    p=3361
    S,n,j,h,Z=2,3,2,4,5
    R=4*n*S-1; q=4*h*Z-1
    assert p==j*R*q-R*Z-q*S
    t=4*n*j*h-n-h
    u=t*Z-n*j; w=t*S-h*j
    assert (u,w)==(439,170)
    def go(m,f,g):
        for k,count in (*f,*g):
            for _ in range(count):m=steps(m)[k]
        return m
    O=cells[0]
    y=go(O,[(0,u)],[(2,S),(3,n),(2,j)])
    x=go(O,[(0,25),(1,1)],[(2,34),(3,1)])
    assert x==(-39,10,-28,-79) and y==(-39,88,-28,-23)
    assert out[4*cells.index(x)+1]==cells.index(y)
    assert go(x,[(0,w)],[(3,h),(2,Z)])==O
    M=go(y,[(1,24)],[(2,1),(3,1),(2,8)])
    assert M==(-79,6,6,-43)
    r,pairs=result[cells.index(M)]
    assert r==3
    data={(runs(a),runs(b)) for a,b in pairs}
    assert ((25,26),(34,1,1,1,8)) in data
    assert ((439,24),(2,3,3,1,8)) in data
    print('signed T', (u,-1,w), (S,n,j,h,Z), 'loan',x,'->',y)


def ii_control(p):
    # Full ET II control only. Put u=kb, v=dm, w=ka; p=4uma-(a+b)/d.
    def letters(u,v,w):
        return 'A'*u+'B'*v+'A'*w
    targets=set()
    for u in range(1,(p+1)//3+1):
        for m in range(1,(p+1)//(3*u)+1):
            for a in range(p//(4*u*m)+1,(p+u)//(4*u*m-1)+1):
                e=4*u*m*a-p
                for k in range(1,u+1):
                    if u%k or gcd(m,k)!=1:continue
                    b=u//k
                    d,r=divmod(a+b,e)
                    if r:continue
                    targets.add((letters(u,d*m,k*a),letters(m*a,d*k,m*b)))
    return sorted(targets)


def cp(s,t):
    return next((i for i,(a,b) in enumerate(zip(s,t)) if a!=b),min(len(s),len(t)))


def min_loan(pairs,targets):
    # Minimum actual first-half length for a surviving loan, via (4).
    if len(pairs)==1:return None
    cost=None
    for f,g in pairs:
        left={(cp(f,u),cp(g,v)) for u,v in targets}
        right={(len(f)-cp(f[::-1],u[::-1]),len(g)-cp(g[::-1],v[::-1]))
               for u,v in pairs if (u,v)!=(f,g)}
        for a,b in right:
            assert any(a>x or b>y for x,y in left)
            for x,y in left:
                ll=max(a-x,0)+max(b-y,0)
                if ll and (cost is None or ll<cost):cost=ll
    return cost


def execute(p):
    cells,out,inc,neg=graph(p); d=costs(out)
    mid={i:top(i,d) for i in neg}
    res=allpairs([t for r,indices in mid.values() for t in indices],d,inc)
    result={i:(r,[xy for t in indices for xy in res[t]]) for i,(r,indices) in mid.items()}
    print('p',p,'cells',len(cells),'neg',len(neg),'(r,#pairs):#M',sorted(Counter((r,len(q)) for r,q in result.values()).items()))
    if p==3361:demo3361(cells,out,result)
    targets=ii_control(p)
    assert sum(len(q) for r,q in result.values() if r==1)==sum(f==g[::-1] for f,g in targets)
    print('full II control',len(targets))
    for i,(r,q) in sorted(result.items(),key=lambda z:cells[z[0]]):
        if cells[i][1]>0:print(cells[i],r,len(q),min_loan(q,targets))
    return cells,out,inc,neg,d,result

def divisors(n):
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            yield d
            if d*d<n:yield n//d


def screen(p):
    # Only the local tests (5) and (7); no terminal test, no graph or II list.
    assert p>1 and p%4==1 and all(p%d for d in range(2,isqrt(p)+1))
    count=0; hit=[]
    for R in range(3,isqrt(3*p)+1,4):
        for S in divisors((R+1)//4):
            n=(R+1)//(4*S)
            for D in range(1+(-n*p-1)%R,1+(3*p//R-R)//4,R):
                q=R+4*D
                assert (p+q*S)%R==0
                for Z in divisors((q+1)//4):
                    h=(q+1)//(4*Z)
                    j,rem=divmod((p+q*S)//R+Z,q)
                    P=j*R-S; E=P-Z
                    if rem or E<=0:continue
                    assert j>0 and p==R*E+4*P*D and h*Z==D+n*S
                    count+=1
                    for a in divisors((h*E+D)*Z):
                        s,rem=divmod(a+D,E)
                        if not rem and (s+h)*Z%a==0:
                            hit.append((S,n,j,h,Z))
                            break
    print('p',p,'frames',count,'passing arrival',len(hit),sorted(hit))


if __name__=='__main__':
    if sys.argv[1:2]==['--screen']:
        for p in map(int,sys.argv[2:]):screen(p)
    else:
        for p in map(int,sys.argv[1:]):execute(p)
