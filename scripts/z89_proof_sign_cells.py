import itertools, collections
def jac(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
# sample actual words to get cell -> sign for n = 1 mod 8
cells={}
for t in range(2,60):
  for u in range(2,60):
    for v in range(2,60):
      n=t*u*v-u-v
      if n%8!=1: continue
      A=t*u-1
      import math
      if math.gcd(A,n)!=1: continue
      key=(t%8,u%8,v%8); s=jac(A,n)
      cells.setdefault(key,set()).add(s)
plus=sorted(k for k,s in cells.items() if s=={1}); minus=sorted(k for k,s in cells.items() if s=={-1}); mixed=[k for k,s in cells.items() if len(s)>1]
print(len(plus),len(minus),len(mixed))
# summarise plus cells mod 4
print(sorted(set((t%4,u%4,v%4) for t,u,v in plus)))
print(sorted(set((t%4,u%4,v%4) for t,u,v in minus)))
