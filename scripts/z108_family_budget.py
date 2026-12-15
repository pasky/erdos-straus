"""z108 FAMILY round 2: budget comparison of family-385 sharp parameters vs the z99 ENDPOINT contacts.
Prints the EMW A:progression constants at both frequency intervals, the asymptotic per-log gain of a deep
r-power at the centre, the forced auxiliary costs, the Beal cover-D single-term rate vs its height cost, and the
abc-exponent thresholds of the ENDPOINT contacts. Pure arithmetic; no inputs.
"""
from math import sqrt
for name, b in (("sqrt3", sqrt(3)), ("b*", 1 + sqrt(5/8))):
    Y = 2 - 2/b; R = 8*b/3 - 1/b; A = Y - R/6
    A0 = 2 - 2/sqrt(3) - (8*sqrt(3)/3 - 1/sqrt(3))/6
    gain = A + 1.801*A0          # per unit log of r^L at the centre, L -> infinity (W_* exponent 3.09+1.801(L-3))
    print(f"b={name}: Y={Y:.4f} R={R:.4f} A={A:.4f} A0={A0:.4f} | centre deep-power gain/log={gain:.4f} | "
          f"neighbour simple-part cost R/2={R/2:.4f} | step cost 5R/6={5*R/6:.4f} | "
          f"deficit ratios: (R/2)/gain={R/2/gain:.2f}, (5R/6)/gain={5*R/6/gain:.2f}")
T0h, G13 = 0.146745, 0.04202
print(f"Beal cover D: single high-power term rate T0/2={T0h} < height cost 1/6={1/6:.6f}; shortfall {1/6-T0h:.6f}; "
      f"order-<=2 'exceptional' primes cost 0.235/log, order-3 in C gains only G1(3)={G13}")
# abc_kappa informativeness at the ENDPOINT contacts (exponent bookkeeping, see note section 7.2)
for kappa in (1.00001, 1.0002, 1.1, 4/3, 2.0, 4.023, 7.46):
    q3 = (4*kappa - 4)/(3*kappa - 2)   # Q3: f <= F^{q3} * (bounded data)
    p1 = 3*kappa - 1                    # P1 in the regime a ~ 1 (m ~ U, w ~ U): RHS ~ U^{3kappa-1}; in all regimes >= U^{2kappa}
    print(f"kappa={kappa:.5g}: Q3 gives f <= F^{q3:.4f}*(...) [trivial f<=F+2; informative iff <1]; "
          f"P1 RHS U-exponent >= {2*kappa:.4f} (={p1:.4f} when a~1) vs LHS 2 [U-powers cancel only at kappa=1]")
for delta in (1e-5, 1e-4, 1.9e-4):
    print(f"ENDPOINT cutoff exponent with explicit (K,delta): 500/(1-5000*delta) = {500/(1-5000*delta):.1f} at delta={delta}")
# Beal cover X (paper B §§4-7): measured largest term, high-order rate T_X vs height cost 1/12
TX, G4 = 0.1162675, 0.10729
print(f"cover X: T_X={TX}, G(4)={G4}, 1/12={1/12:.6f}; margin T_X-1/12={TX-1/12:.6f}; "
      f"deep share needed rho>(1/12)/T_X={(1/12)/TX:.4f}; deep <= cofactor^{(1/12)/(TX-1/12):.3f} (zero losses)")
for alpha in (0.0, 0.21, 0.3, 0.5, 1.0):   # P1 extreme regime M=ma ~ U, a ~ U^alpha: N ~ U^2, w ~ U^(1-alpha)
    rho = 2/(3-alpha); margin = TX*2 - (3-alpha)/12   # m ~ U^(1-alpha), e ~ a: simple-prime volume log m + log e ~ log U
    print(f"  P1 alpha={alpha}: rho={rho:.4f}, zero-loss margin per log U = {margin:+.4f}; "
          f"simple-prime volume ~1.0 log U -> break-even loss rate {max(margin,0):.4f} (D proxy 0.235)")
print(f"  Q1: zero-loss margin per log m = {TX-1/12:+.4f} vs simple primes of m at proxy 0.235 -> net {TX-1/12-0.235:+.4f}")
for phi in (0.0, 0.5, 0.605, 0.8):     # Q3: F^2 w with w ~ (F/f)^2, f = F^phi
    rho = 2/(4-2*phi); print(f"  Q3 f=F^{phi}: rho={rho:.4f} ({'>' if rho>(1/12)/TX else '<='} {(1/12)/TX:.4f})")
