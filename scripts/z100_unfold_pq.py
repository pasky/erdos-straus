"""z100 UNFOLD R1b: level-1 boxes of the (P) and (Q) families of POINTWISE_MORDELL17 Lemma 1.1 on the
ell-generic line (x_q=1 for q!=ell), to check the scope of U2 (which used only (U),(U^-1)).
(P): ell∤f, f|4a^2d+1, 4(ad)'|f+1, (ad)_ell=ell  -> box -f mod ell.
(Q): f=ell*g, ell∤g, 4ad|f+1, g|4a^2d+1          -> boxes -4a^2d, -1/(4a^2d) mod ell.
usage: ell AMAX"""
import sys
ell, AMAX = int(sys.argv[1]), int(sys.argv[2])
P, Q = {}, {}
for a in range(1, AMAX+1):
    for d in range(1, AMAX*ell//a + 1):
        ad = a*d
        if ad % ell == 0 and (ad//ell) % ell != 0:   # (P) with (ad)_ell = ell
            adp = ad//ell; N = 4*a*a*d+1; m = 4*adp
            f = m - 1
            while f <= N:
                if N % f == 0 and f % ell: P.setdefault((-f) % ell, (a, d, f))
                f += m
        if ad % ell:                                   # (Q)
            N = 4*a*a*d+1; m = 4*ad; f = m - 1
            while f <= ell*N:
                if f % ell == 0 and (f//ell) % ell and N % (f//ell) == 0:
                    r = (-4*a*a*d) % ell
                    Q.setdefault(r, (a, d, f)); Q.setdefault(pow(r, -1, ell), (a, d, f, 'inv'))
                f += m
nr = sorted(v for v in range(1, ell) if pow(v, (ell-1)//2, ell) == ell-1)
print(f"ell={ell} nonres={nr}\n P level1: {sorted(P.items())}\n Q level1: {sorted(Q.items())}")
