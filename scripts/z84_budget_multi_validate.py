"""Independent divisor-pair oracle for record primes + small apex census.
No fixed machine-word arithmetic, no reuse of the segmented tables."""
from collections import Counter
from math import gcd
from pathlib import Path
from sympy import primerange
from sympy.external.ntheory import jacobi
from z83_jug_dyadic import divisors,factors,prime


def first_force(p):
    assert prime(p);failed=[]
    for q in primerange(3,4004):
        if q%4!=3 or jacobi(p,q)!=-1:continue
        x=(p+q)//4;ds=divisors(x);s={d%q:d for d in ds}
        s.update({p*d%q:p*d for d in ds})
        for a in s:
            if -a%q in s:
                A,B=s[a],s[-a%q];v=gcd(A,B);A//=v;B//=v
                assert (p*x)%(A*B)==(A+B)%q==0
                return failed,(q,A,B)
        failed.append(q)
    raise AssertionError(p)


def baseline():
    h=Counter();early=Counter()
    for p in primerange(5,300001):
        if p%840 not in (1,121,169,289,361,529):continue
        for k in range(7,min(1607,2*p)+1,8):
            x=(p+k)//4;fs=factors(x);v=fs[2]
            B={pow(p,e,k)*pow(2,j,k)%k for e in (-1,0,1) for j in range(-v,v+1)}
            if k-1 in B:c=0
            elif any(-pow(l,i,k)%k in B for l,w in fs.items() if l!=2 for i in range(-w,w+1)):
                c=(1 if jacobi(p,k)<0 else 2) if all(i in B for i in range(1,k) if jacobi(i,k)==1) else 3
            else:continue
            h[c]+=1;early[min(k,31)]+=1;break
        else:raise AssertionError(p)
    print('small [5,300001) direct,forced1,measured1,specific',*[h[i] for i in range(4)],'early 7,15,23,later',*[early[i] for i in (7,15,23,31)])


def main():
    baseline();D=Path('data/z84/budget_multi');ns={3361,231472081,983880241}
    for f in D.glob('forced*.txt'):
        for line in f.read_text().splitlines():
            if line.startswith('record index='):
                _,idx,q,p=line.split();p=int(p[2:]);ns.add(p)
                failed,hit=first_force(p);assert len(failed)+1==int(idx[6:]) and hit[0]==int(q[2:])
    for p in sorted(ns):
        failed,hit=first_force(p);print('p',p,'index',len(failed)+1,'failed',*failed,'hit(q,A,B)',hit)


if __name__=='__main__':main()
