"""z108 FAMILY (revised after data/z108/xreview/REVIEW_FAMILY_ASTRA.md): arithmetic only.
Prints (a) EMW A:progression constants and the two necessary size conditions for a violation in the
reduced placement of note §5.2, (b) the Q1 example of the review checked exactly, (c) the ENDPOINT cutoff
exponent obtained by solving V <= T^500 for explicit (K, delta) with 5000*delta < 1, (d) the threshold above
which paper H's opening bound follows from b2 <= (2*sqrt2-2)c and sum n_v c_v <= 2 h2. No ES claims.
"""
from math import sqrt
for name, b in (("sqrt3", sqrt(3)), ("b*", 1 + sqrt(5/8))):
    Y = 2 - 2/b; R = 8*b/3 - 1/b; A = Y - R/6
    A0 = 2 - 2/sqrt(3) - (8*sqrt(3)/3 - 1/sqrt(3))/6
    g = A + 1.801*A0
    print(f"b={name}: Y={Y:.4f} R={R:.4f} A={A:.4f} A0={A0:.4f} g=A+1.801A0={g:.4f}; "
          f"violation needs D < N^{6*g/(5*R):.4f} and P(N+D) < 2N^{2*g/R:.4f}")
# review's Q1 example: (r,k,p,q,a,b,c,d,e) = (7,3,160,1,3,206,1,29,209)
r,k,p,q,a,b,c,d,e = 7,3,160,1,3,206,1,29,209
F, m = r**k, 4*d; M = m*a
assert M*b == F*e + 1 and a + b == c*e and (p*a + q*b) % F == 0 and (p*q) % r
N = p*m*a*a + q
print(f"Q1 example: centre {N} = {F}*{N//F}, step D=q={q}, N-D={N-q}, aux N+D={N+q} = 2*{(N+q)//2} (= 2*17^4: {N+q == 2*17**4})")
for delta in (1e-5, 1e-4):
    print(f"ENDPOINT cutoff exponent 500/(1-5000*delta) = {500/(1-5000*delta):.1f} at delta={delta}")
print(f"H opening bound automatic once h2 > 0.8588/(6-4*sqrt2) = {0.8588/(6-4*sqrt(2)):.4f}")
