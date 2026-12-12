"""Symbolic positive Type I row checks for OVERLAP §8, not a prime census."""
from math import gcd
from z86_wild import jac
from z88_overlap import divisors
from z88_overlap_rank import row, prove_prime


HARD = (1,121,169,289,361,529)


def verify(P,K,left,r,M,d0,e,u):
    # p=P+kK, k>=0. R=R0+k*step. Check polynomial congruences, not samples.
    assert P>0 and K>0 and r%4==3 and K%(4*M)==0 and d0>0 and M*M%d0==0
    assert e in (0,1,2) and u>=1 and jac(u,r)==1
    R0,rem=divmod(P+r if left else P*r+1,4*M)
    step=K//(4*M)*(1 if left else r)
    assert rem==0 and R0>0 and (e==0 or step%r==0)
    assert (4*u*d0*R0**e+1)%r==0


def single(q):
    K=840*q
    # The fixed payment cases: enumerate ONLY positive factorizations D=M*h,
    # h|M, with 4M|K and q|M. For such rows there is no private factor.
    recipes={}
    for m in sorted(divisors(210)):
        M=m*q
        for h in sorted(divisors(M)):
            for a in sorted(divisors(4*M*h+1)):
                if a%4!=3:continue
                for P in range(-a%(4*M),K,4*M):
                    recipes.setdefault(P,(True,a,M,M*h,0,1))
    extra={11:{2041:(119,330,9,1,3),3361:(119,330,9,1,3),2521:(27,77,11,2,4),5161:(115,77,539,0,4)},
           13:{1009:(47,78,52,2,2),1201:(239,390,6084,1,3),2641:(19,65,13,0,4),3361:(11,39,9,1,3),
               4201:(19,65,13,0,4),5569:(31,130,25,1,1),5881:(239,390,6084,1,3),6001:(47,78,52,2,2),
               7561:(47,78,52,2,2),9601:(11,39,9,1,3),10249:(31,130,25,1,1),10369:(47,78,52,2,2)}}[q]
    result={}
    for P in range(K):
        if P%840 not in HARD or jac(P,q)!=-1: continue
        if P in recipes:
            assert P not in extra
            data=recipes[P]
        else:
            data=(False,*extra[P])
        verify(P,K,*data)
        result[P]=data[-1]
    print(q,'ranks 1..4', [list(result.values()).count(u) for u in range(1,5)])
    return result


def both():
    L=single(11); R=single(13)
    K=840*11*13
    both={P:min(L[P%9240],R[P%10920]) for P in range(K) if P%9240 in L and P%10920 in R}
    for P,b,M,d0,e in [(49561,31,286,52,2),(66721,31,286,52,2),(60601,203,429,117,2),(94921,203,429,117,2)]:
        assert both[P]>1
        verify(P,K,False,b,M,d0,e,1)
        both[P]=1
    left={P:u for P,u in both.items() if u>1}
    print('both',len(both),'remaining',left)
    windows={3361:(11,39),20521:(11,39),40321:(27,77),57961:(11,39),
             58801:(19,65),79081:(19,65),104161:(239,390),113401:(19,65)}
    assert left.keys()==windows.keys() and len(both)==180
    count=0
    for P in left:
        hit=[]
        for p in range(P,9*K,K):
            paid = p%9240==3361 and p%27!=1
            for b,M,d0 in [(119,330,9),(11,39,9),(239,390,6084)]:
                if (b*p+1)%(12*M)==0:
                    assert 9*K%(12*M)==0
                    verify(p,9*K,False,b,M,d0,1,3)
                    paid=True
            if paid:
                hit.append(p%27)
                count+=1
            else:
                r,M=windows[P]
                if r==27:
                    assert p%27==1 and p%9240==3361
                    assert (p+r)%(4*M)==0 and 9*K%(4*M*r)==0
                else:
                    assert (p*r+1)%(4*M)==0 and 9*K%(4*M)==0
        print(P,'additionally paid mod 27',sorted(hit))
    assert count==33


def private():
    data=[(4,11,2),(1,77,2),(1,5929,1),(1,49,1),None,(1,7,1),(1,539,2),(1,847,1),(1,11,2)]
    for P in range(3361,9240*9,9240):
        c=data[(P%27-1)//3]
        if c:
            u,d0,e=c
            verify(P,9240*9,True,27,77,d0,e,u)
        else:
            verify(P,9240*9,True,599,990,17820,0,1)
    P=746711268909775849
    prove_prime(P)
    M=153944190; R=522644857367
    verify(P,4*M,False,431,M,28836,1,1)
    assert R==59*8858387413 and (431*P+1)==4*M*R
    row(P,139869949949279,431,1,28836*R)
    print('private rows OK')


def remaining():
    for M,r,R in [(39,11,6),(65,19,3),(77,27,5),(390,239,184)]:
        assert 4*M*R%r==1
        allowed=[]
        for f in range(1,r):
            if gcd(f,r)>1:continue
            g=R*pow(f,-1,r)%r
            if all((4*d*f**i*g**j+1)%r for d in divisors(M*M)
                   for i in range(3) for j in range(3)):
                allowed.append(f)
        print('factor restriction',M,r,len(allowed),allowed[:4])
        if r==239:continue
        cases=[[R]]
        if r!=11:
            inv=pow(R,-1,r)
            assert pow(R,9,r)==r-1 and pow(R,6,r)!=1
            cases += [[inv,R,R],[inv,R**2]]
        for fs in cases:
            D=divisors(M*M)
            for f in fs:
                D={d*e%r for d in D for e in [1,f,f*f]}
            assert all((4*d+1)%r for d in D)


if __name__=='__main__':
    both()
    private()
    remaining()
