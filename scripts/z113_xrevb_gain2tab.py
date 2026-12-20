# z113 XREVB independent replay (see data/z112/xreview/*_OPUS.md)
import math
S0=0.5*math.log(2/math.sqrt(3)); S1=S0+0.5*math.log(3); u=[math.exp(-S0),math.exp(-S1)]
def I1(b,c,d): return min(b/2,c-b/2)
def I2(b,c,d): return min(b,d,2*c-b)
def Rg(w,prof,c,d,S,n=4000):
    tot=0
    for (lo,hi,a) in prof:
        # integrate in log scale
        for i in range(n):
            z=lo*(hi/lo)**((i+0.5)/n); dz=z*math.log(hi/lo)/n
            tot+=(I2 if a==2 else I1)(w*z,c,d)*dz/z**2
    return tot-S*w
PD=[(1,2,2),(2,5,1)]; PX=[(1,4,2)]
for m in (1,2):
  for j in (0,1):
    c=m/2; d=c-1
    best=max(Rg(w/400,PD,c,d,[S0,S1][j],600) for w in range(0,800))
    pred=(5/13)*(m/2-1)+(5*m/13)*max(0,u[j]/math.sqrt(10)-0.2)
    print("D m",m,"j",j,"num",best/1.3,"pred",pred)
# X over A, m=2: two quarters vertex short/long c=m=2,d=1 ; nonvertex half -(1-m/3)/4 contribution
m=2;c=2;d=1
vals=[]
for j in (0,1):
    best=max(Rg(w/400,PX,c,d,[S0,S1][j],600) for w in range(0,1200))
    vals.append(best/1.5)
print("X A m2 short,long",vals, "pred short",(math.sqrt(3*u[0])-1)/1.5,"long",(u[1]-0.25)/1.5)
tot=(vals[0]+vals[1])/4 - (1-m/3)/4*(1/1)  # check mixing
print("row pred",(math.sqrt(3*u[0])-1+u[1]-0.25)/6-1/12)
