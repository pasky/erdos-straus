"""Finite exact collision and independent inverse-parameter checks, OVERLAP §§12–14."""
from collections import Counter
from itertools import product
from math import gcd,prod
from z86_wild import jac
from z88_overlap_rank import prove_prime, trial_factors


def divisors(fs, power=1):
    counts=Counter(fs)
    for es in product(*(range(1+power*m) for m in counts.values())):
        yield prod(f**e for f,e in zip(counts,es))


def remove(fs,n):
    out=[]
    for f in fs:
        if n%f==0:
            n//=f
        else:
            out.append(f)
    assert n==1
    return out


def check():
    p=746711268909775849
    u,L=327,2
    NN=[5,5,5,7,23,41,103,241,92581,128767]
    N=prod(NN)
    assert N==p*u+L
    d_factors={2575:[7,587,22715723683067],4223:[3,31112969537907503]}
    for f in [p]+NN+sum(d_factors.values(),[]):
        prove_prime(f)
    outputs=[]
    for B,dd in d_factors.items():
        d=prod(dd)
        X=L*d
        vv=remove(NN,B)
        V=prod(vv)
        b=(V+u)//L
        Y=d*V
        assert 4*X==p+B and 4*Y==p*b+1 and 4*u*d==B*b-1
        assert jac(d,p)==jac(B,p)==jac(V,p)==-1
        alpha=-pow(p,-1,B)%B
        assert 2*alpha-B==u and X%alpha and X*L%u
        # No completion at X or pY, by the full two-residual test.
        assert all((D+p*X)%B for D in divisors([p,2]+dd,2))
        assert all((D+Y)%b for D in divisors(dd+vv,2))
        print('entry',B,b,'alpha',alpha,'shared gcd',gcd(d,V))
        exits=[]
        for H in sorted(divisors(NN)):
            if (H+1)%(4*u*L):
                continue
            e=(H+1)//(4*u*L)
            z=gcd(B,H)
            k,h=B//z,H//z
            t=V//h
            J=k*L*e
            v=(d+L*e)//z
            C=4*J*t-p
            assert C>0 and C*b==4*t*v+1 and J*b-v==h*d
            assert k*b==4*u*v-h and k*t+L==u*C and k*d+J==v*B
            assert h*B*C==p*k+4*L*J and H*C==p+4*e*L*L
            # Genuine denominator output, without any condition on its signs.
            a=J*t
            y=u*p*J//k
            w=u*p*(J//L)*t
            assert 4*a*y*w==p*(a*y+a*w+y*w)
            exits.append((H,C,a,y,w))
            if H==47679215:
                assert jac(C,p)==jac(t,p)==-1
                assert gcd(d,J,v)==1 and v>C
                print('signed companion',B,C,k,t,J,v)
        outputs.append(exits)
    assert outputs[0]==outputs[1]
    print('shared triples',outputs[0])


def small_divisors(n):
    fs=[]
    for r in trial_factors(n):
        while n%r==0:
            fs.append(r)
            n//=r
    assert n==1
    return list(divisors(fs))


def inverse_check():
    # Independently enumerate fixed-b companions, including all common-factor
    # allocations, then compare the direct charge test with the H parametrization.
    checked=0
    for p in (193,241,409):
        for b in range(3,40,4):
            Y=(p*b+1)//4
            dd=small_divisors(Y)
            for d in dd:
                V=Y//d
                L=V//b+1
                u=L*b-V
                B=4*L*d-p
                assert B*b==4*u*d+1
                direct=set()
                for dp in dd:
                    vp=Y//dp
                    for g in small_divisors(gcd(d,dp)):
                        if Y*g%(d*dp):
                            continue
                        h=Y*g//(d*dp)
                        for J in range(vp//b+1,36):
                            v=J*b-vp
                            k,rem=divmod(4*g*u*v-h,b)
                            assert not rem
                            if k>0 and g*J%(k*L)==0:
                                direct.add((dp,J,v,g,h,k))
                via_H=set()
                for H in small_divisors(p*u+L):
                    e,rem=divmod(H+1,4*u*L)
                    if rem:continue
                    z=gcd(B,H)
                    k0,h0=B//z,H//z
                    t0=V//h0
                    v0=(d+L*e)//z
                    for s in small_divisors(t0):
                        for g in small_divisors(gcd(d,s*k0*L*e,s*v0)):
                            J=s*k0*L*e//g
                            if J<=35:
                                via_H.add((g*(t0//s),J,s*v0//g,g,s*h0,s*k0))
                assert via_H==direct
                checked+=len(direct)
    print('inverse dictionary compatible cases',checked)
    for p in (193,2521,66529):
        assert not any((p+4*e)%H==0 for H in range(3,(p+1)//2+1,4)
                       for e in small_divisors((H+1)//4))


if __name__=='__main__':
    check()
    inverse_check()
