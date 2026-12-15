import subprocess, sys
from fractions import Fraction
B=724634171; E=2648045843; T=207444810506743291
P=15350915980075480561; Q=P-114240
al=[2,3,5,7,B,E,T]
def gen(lim):
    out=[(1,())]
    for r in al:
        new=[]
        for x,ex in out:
            e=0
            while x<=lim:
                new.append((x,ex+(e,))); x*=r; e+=1
        out=new
    return out
for p in (P,Q):
    xs=[(x,ex) for x,ex in gen(3*p//4) if 4*x>p]
    inp=''.join(f"{x} {' '.join(map(str,ex))}\n" for x,ex in xs)
    r=subprocess.run([sys.argv[1] if len(sys.argv)>1 else './ind',str(p)],input=inp,capture_output=True,text=True,check=True)
    sols=set()
    for l in r.stdout.split('\n'):
        if not l: continue
        x,a=map(int,l.split()); N=p*x; k=4*x-p
        assert (N+a)%k==0 and (N*N)%a==0 and (N+N*N//a)%k==0
        y=(N+a)//k; z=(N+N*N//a)//k
        assert Fraction(1,x)+Fraction(1,y)+Fraction(1,z)==Fraction(4,p)
        if y>=x: sols.add((x,y,z))
    print(p,len(xs),r.stderr.strip(),sorted(sols))
    for s in sols: print('  p-multiples:',sum(v%p==0 for v in s),'x factor',[ (q,) for q in al if s[0]%q==0])
