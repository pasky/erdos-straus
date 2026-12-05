"""One Proth-certified hard prime with three simultaneous private packets.
No large integer factorisation or numerical character sum is used.
"""
from math import gcd,isqrt
from sympy import primerange,isprime
from z84_word_sign_check import check_es


def box(q,ls):
    g=4*q;B={1:1}
    for l in ls:
        B.update({a*l%g:d*l for a,d in list(B.items())})
    return B


def main():
    Q=[(11,11),(13,91),(17,459)];U=set();pack={}
    mod=105;v=1
    def crt(a,b):
        nonlocal v,mod
        assert gcd(b,mod)==1
        v+=mod*((a-v)*pow(mod,-1,b)%b);mod*=b
    for q,k in Q:
        crt(next(i for i in range(2,q) if pow(i,q//2,q)==q-1),q)
        ls=[]
        for l in primerange(2003,10000):
            if l in U:continue
            ls.append(l);U.add(l);crt(l-k,l*l)
            phi=sum(gcd(i,4*k)==1 for i in range(4*k))
            if all(len(box(k,ls[:j]+ls[j+1:]))==phi for j in range(len(ls))):break
        assert len(box(k,ls[1:]))==phi
        pack[q,k]=ls
    h=mod.bit_length()+20;P=1<<h;a=(v-1)*pow(P,-1,mod)%mod
    while a%2==0:a+=mod
    while a<P and not isprime(a*P+1):a+=2*mod
    p=a*P+1;assert 0<a<P and a%2 and p%840==1
    # Proth proof: every prime divisor has a unit of order divisible by 2^h,
    # hence exceeds sqrt(p); sympy isprime only proposes the candidate.
    b=next(w for w in range(2,1000) if pow(w,(p-1)//2,p)==p-1)
    print('p=a*2^h+1; a,h,Proth witness:',a,h,b)
    for (q,k),ls in pack.items():
        assert pow(q,(p-1)//2,p)==p-1
        assert all((p+k)%(l*l)==l for l in ls)
        B=box(k,ls[1:]);D=next(d for u,d in B.items() if u%4==1 and u%k==k-1)
        m=(D+1)//k;t=(p+k)//D;e=t//4
        assert m*k*t==p+k+t and m%4==2 and t%8==4 and e%ls[0]==0 and e%(ls[0]**2)!=0 and isqrt(e)**2!=e
        check_es(p,m,k,t);print('q,k,private primes,D,m,pc size mod k:',q,k,ls,D,m,len({a%k for a in B}))

if __name__=='__main__':main()
