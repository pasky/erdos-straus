"""Full coefficient e progression and reduced switches after splitting z."""
from math import gcd
from sympy import divisors, factorint, sqrt_mod


def verify(p,T,F,v):
    a=(p*F+T)//v
    e=(a+1)//(4*T*F)
    assert 4*e*T*F*v==p*F+T+v
    x,y,z=e*T*v,p*e*T*F,p*e*v*F
    assert 4*x*y*z==p*(x*y+y*z+z*x)
    return (x,min(y,z),max(y,z))


def test(p):
    total=direct=shift=normalized=changed=0
    old,new=set(),set()
    first=None
    for B in range(7,1500,4):
        if gcd(B,p)>1 or any(v != 1 for v in factorint(B).values()):continue
        for e in divisors((B+1)//4):
            if e==1:continue
            for t in sqrt_mod(-p*pow(4*e,-1,B),B,all_roots=True):
                f=(-t*pow(p,-1,B))%B
                if max(t,f)*2>=B: continue
                z,w=(p*f+t)//B,(4*e*t*f-1)//B
                assert p*f+t==B*z and 4*e*t*f==B*w+1
                total+=1
                direct+=z%w==0
                dz=divisors(z)
                ap=[d for d in dz if (d-w)%(4*t*f)==0]
                shift+=bool(ap)
                for d in ap:old.add(verify(p,t,f,z//d))
                g=gcd(t,f); T,F=t//g,f//g
                all_hits=[a for a in divisors(p*F+T) if (a+1)%(4*T*F)==0]
                normalized+=bool(all_hits)
                for a in all_hits:old.add(verify(p,T,F,(p*F+T)//a))
                for v in dz:
                    if v>=min(t,f):break
                    if v==1 or gcd(t*f,v)>1:continue
                    b,c=t%v,f%v
                    a=(p*c+b)//v
                    assert p*c+b==a*v
                    if (a+1)%(4*b*c):continue
                    tri=verify(p,b,c,v)
                    new.add(tri)
                    if not all_hits and v%2:
                        changed+=1
                        if first is None or v>first[0]:first=(v,B,e,t,f,z,b,c,(a+1)//(4*b*c),tri)
    print(p,total,direct,shift,normalized,len(old),len(new),len(new-old),changed,first)


def double():
    p,B,C,t,f,e=11119687681,4451,5,6476,4109,1191
    A=B*C
    z,w=(p*f+t)//A,(4*e*t*f-1)//A
    assert p*f+t==A*z and 4*e*t*f-1==A*w
    assert gcd(t,f)==1 and z>4*t*f
    assert not any((d+1)%(4*t*f)==0 for d in divisors(A*z))
    print('double',p,B,C,z,w,factorint(z))
    for v in (13,37):
        assert z%v==0
        b,c=t%v,f%v
        print(v,b,c,((p*c+b)//v+1)//(4*b*c),verify(p,b,c,v))


if __name__=='__main__':
    double()
    for p in (193,409,577,2521,3361,66529,8813281,11119687681,3153419441929,3189177846574333650961):
        test(p)
