# Hostile cross-lab review of z133 DASH (Opus, of Astra work)

Target: `notes/z133/DASH.md` at `b09c49574` (the only lane file in `64dabdfcc..b09c49574` belonging to DASH; no scripts or
data were committed with it). Compared against FALL at `a7d4abc1f` (§§5–6 differ from DASH's pin `8e5b3c8a8` only in
wording, checked by `diff`), and the lock in [z129 CHARGE](../../../notes/z129/CHARGE.md) §3 at `b09c49574`.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and no major flaw. The balanced-norm lemma (§2), the dichotomy
(§3) and the two-level link (§1, completed by §4) are correct, up to one wrong size bound (fix 1) that does not affect
any conclusion. The exponent improvement over FALL §5, `(ℓ^{3},ℓ^{5}) → (ℓ^{5/2},ℓ^{4})`, is genuine. Its source is
`M≈G^{3/2}` from the balanced form, against the GRH barrier `M≈G²` for products of split primes in a progression
modulo `4G≈ℓ`. Fixes 2 and 3, on scope and wording, are required.

Triage: I agree with **NULL for STATUS** (a pointwise partial link; no payment, no ES). It is a note-level improvement of
FALL §5's linked exponent, and the WAVES line should say so (fix 2). STATUS delta: none.

## 1. Coverage

**Checked by hand, line by line:**
* **§1 transfer identity.** I rederived `kc=V+(p/ϑ)h(u/h)²` for both types from `4x=p+k` and `(k,x)=1`, and the
  identity `4/p=1/x+1/(pFhc)+(u/h)²/(ϑFVc)`.
* **Both levels.**
  * Level 0: integrality of `k₀` and `V₀`, which is equivalent to `n|H²+4pG` via `4Gd≡1 (n)`; `k₀≡3 (4)`; `x₀=(p+k₀)/4`;
    `(H,V₀)=1`; and the G₀-reduction `gcd(adH,a²dV₀)=ad` from `(a,H)=1`.
  * Level 1: integrality from `4H≡1 (m)` and `m|b²+4pg`; credit H and debt b, with `(b,V₁)=1`.
  * Hence `(Gd,H)→(H,b)`.
* **k₂ partial reduction.** `mV=pJ+Dw²`; `(w,V)=(w,J)` by a valuation check that uses `(w,m)=1` (from `m|b²+4pg`,
  `(m,g)=1`); and the same debt `w/c` for coefficient g with root `4Dw` (w odd).
* **Lock interface.** CHARGE §3 (2), with `R_lock=G₀(adH)²`, `W=H` at k₀, `R_lock=g(Hb/g)²`, `W=b` at k₁, and FALL's
  `R_lock` and `D_lock` at k₂. All left sides are `ℓ^{O(1)}=p^{o(1)}` by Ankeny/GRH, and the k's are `p^{1−o(1)}`.
* **§2 lemma, in full.**
  * The existence of A by GRH, with character-expansion coefficient sum 1 and an `O(G^{1/4}log²G)` error.
  * `ψ_G(A)=ψ_G(α)` via reciprocity for Jacobi symbols. ψ_G depends only on u mod 4 and on `(u/r)` for `r|G`.
  * A∤G is automatic from the sign condition.
  * `(−G/A)=ψ_G(A)=1`, so B exists.
  * Integrality, primitivity (`A∤2B`) and discriminant `−4G` of the form.
  * The linear parametrisation, and `AM=Z²+Gy²≡Aα (4G)` from y even.
  * The coprimality sieve: one class at primes of Z (the unit step `−2B` in x at `r=A`) and two classes at primes of
    `ℓgD`, with ℓ and the primes of gD separated from A by size for large ℓ.
  * The inclusion–exclusion count `2·3^s−3^s>0`.
  * `ψ_G(r)=1` for every `r|M`.
* **§3 dichotomy.**
  * It is exhaustive.
  * *No-negative branch:*
    * The CRT range `[ℓ,5gDℓ]` against the modulus `2gDℓ`.
    * `ψ_G(ℓ)=(p/ℓ)=−1`, which gives `ψ_G(α)=1`.
    * `M<Y₀` for large ℓ (this needs `R^{o(1)}<R`, which is true). Hence every prime of M is positive.
  * *Second-negative branch:*
    * The selection of G modulo q.
    * `ψ_G(r)=ψ_G(−1)ψ_G(q)⁻¹=1`.
    * `(−4pG/q)=ψ_G(q)χ(q)=1`.
    * `(n,m)=1` from sizes and exclusions.
    * `a=1`.
  * In both branches (5) implies (1), including the shared congruence at ℓ from `64pG≡−1 (ℓ)`.
* **§4 sampler.**
  * The pairwise coprimality of `64gD,M,P,rad(a)`.
  * The ψ_g sign of the class mod 64gD.
  * The four-prime GRH error `R^{o(1)}ℓ^{−3/2}R^{−5}` against the main term.
  * `Y<ℓ/2` and `Y≥R`, as required by FALL (5).
  * `m=ℓ^{4+o(1)}`.
  * The CRT cosine bound and its conditional average.
  * The Markov and union counts: `2^{−500√l}=E^{−346}` beats `E^{120}`.
  * The normalised interval length `≥E^{−4}`.
  * The subcube deletion: two bad b would agree modulo `ℓm/P>m`.
  * `2^{J₀}=E^{693}≥E^{600}·E^{4}`.
* **Sizes.** `n≤ℓ^{5/2+o(1)}` in both branches, and debts `o(log p)` for `ℓ≤(log p)^{1/4−ε}`.

**Replayed (toy algebra, EVIDENCE only; scratch `mktemp -d`; the script is in the appendix; ~40 s, one process, under
`ulimit -v 2000000`):**
* **§2 lemma, 300 random trials.** Odd G in `[101,20001]`, some of them non-squarefree, a random unit α with
  `ψ_G(α)=1`, and three random avoid-primes. All passed: `M≡α (4G)`, M odd, `(M,avoid)=1`, `AM=Z²+Gy²`, and
  `ψ_G(r)=1` at every prime of M.
  * Toy deviation: at these small G a prime A in `(√G,2√G]` with the required signs often does not exist, so the
    search was widened to `60√G`. The worst value was `A/√G=18.5`, giving `M/G^{3/2}≤197`. This is consistent with the
    lemma, which is asymptotic (its proportion `1/(4·2^{ω(G)})` needs `√G` to be large).
* **Six full toy chains at p≈10³⁵⁰.** Hard primes were built by CRT with least nonresidue `ℓ∈{43,59,71}`, `g∈{11,3}`,
  `D=2`. Each ℓ was run in both branches: the no-negative branch (p forced positive at the primes of M) and the
  second-negative branch (q the least negative prime above ℓ).
  * Up to 3 standard-shape b per chain were checked for: every level identity; `k₀,k₁≡3 (4)`; credit/debt gcds at k₀
    (including G₀), k₁ and k₂; `(w,V)=(w,J)`; `ℓ∥p+4gz²`; the exact transfer identity as a rational equality; and the
    **CHARGE §3 (2) inequalities at k₀, k₁ and k₂ (all held)**.
  * Signed shape: m divides `(p+gz²)/4`, with valuation one at ℓ for most roots (4–8 per chain).
  * Toy deviations: m/ℓ was allowed primes above ℓ (only splitting for `−4pg` was required), and b was taken as a CRT
    representative rather than in `(H/E²,2H/E²)`. The toy exponents `log n/log ℓ`, `log m/log ℓ` are therefore
    meaningless.

**Not checked:** the proofs of CHARGE §3, Erdős–Turán, Ankeny or the GRH prime-character estimate. FALL §6's mixing
lemma (5) was checked at its interface only. FALL §§1–4 and §§7–9 were checked only for consistency with DASH. There was
no numerical test in the asymptotic range (the onset is astronomically large, see §2 item 6) and no priority audit.

## 2. Findings

1. **Wrong bound in the second-negative branch (minor, substantive statement).** In (4), "M≤Y₀R^{o(1)}" is false
   there. With `q≤Y₀` and `r∈(R,2R]`, `M=n=qr≤2Y₀R=2ℓ^{3/2}R²`. Likewise §4's "main term ≥ℓ^{−3/2}R^{−1−o(1)} by §3"
   becomes `ℓ^{−3/2}R^{−2−o(1)}` in this branch.
   * Harmless: the error is `ℓ^{−3/2}R^{−5+o(1)}`, and the n-size claim `n≤ℓ^{5/2+o(1)}` still holds.
   * Fix: either state `M≤Y₀R^{1+o(1)}` and correct the §4 sentence, or take `r∈(l³⁰,2l³⁰]`. GRH needs only
     `r≫G²l^{O(1)}`; P already excludes divisors of M. Either way `M≤Y₀R^{o(1)}` then holds as written.
2. **Scope relative to FALL `a7d4abc1f` (required).**
   * (a) Repin "compared at `8e5b3c8a8`" to `a7d4abc1f`. §§5–6 changed only in wording, but §0's scope did change.
   * (b) Import FALL `a7d4abc1f`'s caveats into §0.
     * "Relative to Dirichlet GRH, every hard p with least nonresidue `ℓ≥ℓ₀`".
     * "these primes have relative density tending to zero among hard primes as ℓ₀ grows".
     * DASH's "At each hard prime as the least nonresidue ℓ grows" is the pre-fix wording that FALL just corrected.
   * (c) State explicitly that DASH supersedes FALL §5's linked exponents. FALL §0's "gap from 2 to 5" becomes "from 2 to
     4" for the larger label, against the §7 exclusion through `ℓ^{2−ε}`.
     * The two are compatible. §7's primes have no negative prime in `(ℓ,ℓ²)`, so they are in DASH's no-negative branch,
       where `(n,m)=ℓ`.
     * The orchestrator should add a forward pointer in FALL at export. It is an improvement, not an erratum.
   * (d) Optionally: combined with FALL §8 (fixed ℓ), this gives `≪_{ε,D,K}ℓ^{4+ε}` labels at every sufficiently large
     hard p. Either state it with FALL §8's quantifiers or say that it is not claimed.
3. **Ambiguous headline phrase (required).** "if only the second label must contain ℓ" reads as a hypothesis. Replace it
   with the actual dichotomy:
   * `(n,m)=ℓ` when no prime in `(ℓ,Y₀]` is negative;
   * otherwise `(n,m)=1`, and n contains the negative prime `q∈(ℓ,Y₀]`.

   Both branches give the stated sizes. FALL's "sharing the same negative prime ℓ" is thus dropped only in the second
   branch.
4. **Notation collisions (form).**
   * T (the type numerator in §1) clashes with FALL's own rename to ϑ at `a7d4abc1f`. Use ϑ.
   * `Q(x,y)` (§2) vs Q, the product of four primes (§4).
   * B (the §2 root) vs B (the Fourier modulus in §4).
   * A (the §2 prime) vs the coefficients A,B of FALL's lists.
   * r, used for the primes of M, for the branch-1 prime in `(R,2R]` and for the primes of P.

   Rename at least `Q(x,y)`, the §2 B and T.
5. **§2 size sentence (form).**
   * "gives (3)'s size from `Z>4G`": the upper bound uses `Z<8G` and the lower bound `Z>4G`. Say both.
   * `s=O(l/log l)` needs `Z<8G=ℓ^{1+o(1)}` and the maximal order of ω. Say so, and add the latter to the inputs.
   * "Choose a prime A … `A≡α (8)`": only mod 4 is needed, since the 2-part of 4G is 4. This is harmless.
6. **Onset (comment).** `M<Y₀` in the no-negative branch needs `C(gD)^{3/2}81^{s}<R`, i.e. roughly `√log l>6`. The onset
   for ℓ is therefore of size `exp(exp(e^{36}))`. This is consistent with "no effective onset", but the generous
   t-range `2·9^s` makes it worse than necessary. Optional.
7. **Label and review lines.**
   * The label inputs are complete: GRH for G, r and A selections, Ankeny, PNT, divisor bound, Mertens, CRT,
     reciprocity, Hensel, ET and CHARGE. Add the maximal order of ω (see 5).
   * Change "Review: none" to cite this file and its scope.
8. **Falsifier screens.** F1–F4 are adequate. ℓ is a genuine nonresidue at every label (F1). No numerator-eight claim
   (F2). Primality is used (F3). No restricted prediction (F4). The **sign remark** ("a further negative prime >ℓ occurs
   in each actual integer, not necessarily in a useful class") is correctly limited: it relies on m/ℓ having only primes
   below ℓ, which §4 ensures.

## 3. Debate points considered and rejected

* *"Branch 1 can't apply the norm lemma, so the dichotomy is circular."* No. Branch 1 does not use §2. It uses a G
  chosen against q and a single prime r in a progression mod `4G`, where `4G` is only polylogarithmic.
* *"`(a,H)=1` might fail since a shares primes with P or Q."* No. `a|G`, and G is coprime to `2gD`. P and Q exclude the
  divisors of G, and `(m+1,a)=1` is sampled explicitly.
* *"ψ_g of the mod-64gD class could be −1."* No: `ψ_g(−1/(ℓP))=(−1)(−1)(1)=1`.
* *"M could contain a negative prime above Y₀."* No: `M<Y₀` for large ℓ.
* *"The improvement could be had from FALL by retuning."* Not with split-prime products. Under GRH a product of j split
  primes of size Y in a class mod `4G≈ℓ` needs `Y^j≫G²`. The norm form is the new input.

## 4. Required fixes, by location

| loc | fix |
|---|---|
| §0 Result/Scope | Fix 2(b),(c) and 3: `ℓ≥ℓ₀` with the density caveat, the explicit branch statement for `(n,m)`, and "supersedes FALL §5 exponents; gap (2,4]" |
| §0 Label | Repin FALL to `a7d4abc1f`; add the maximal order of ω |
| §0 Review | Cite this review |
| §3 (4), branch 1 | Fix 1: the bound on `M=qr`, or shrink the range of r |
| §4, last sentence of the (6) paragraph | The main term in branch 1 is `ℓ^{−3/2}R^{−2−o(1)}`, unless fix 1 shrinks r |
| §1, §2, §4 | Fix 4: notation |
| §2, size sentence | Fix 5 |

## Appendix: toy replay script (as run)

```python
# Toy replay of DASH (b09c49574) §§1-3 algebra: §2 norm lemma (random G,alpha) and both dichotomy branches.
# Not in asymptotic range: E, R, J0 replaced by toy values; m/l allowed primes above l (sign remark untested).
import random, math
from fractions import Fraction as Fr
from sympy import isprime, factorint, nextprime, primerange
from sympy.ntheory import sqrt_mod
from sympy.ntheory.modular import crt
from sympy import jacobi_symbol as J

def kron(a, n): return J(a % n, n)          # (a/n), n odd > 0
def psi(d, u): return kron(-4*d, u) if math.gcd(u, 2*d) == 1 else 0

random.seed(133); Aratio = 0
def norm_lemma(G, alpha, avoid):
    global Aratio
    rs = sorted(factorint(G)); lo = math.isqrt(G); A = None
    for c in primerange(lo + 1, 60*lo + 2):          # toy: widened from (sqrt G, 2 sqrt G]
        if c*c <= G: continue
        if c % 8 == alpha % 8 and all(kron(c, r) == kron(alpha, r) for r in rs):
            A = c; Aratio = max(Aratio, c/math.sqrt(G)); break
    assert A is not None and psi(G, A) == 1
    B = sqrt_mod((-G) % A, A, all_roots=True)[0]
    if B > A//2: B -= A
    Z = [z for z in range(4*G+1, 8*G) if (z*z - A*alpha) % (4*G) == 0][0]
    y0 = (Z*pow(B, -1, A)) % A
    if y0 % 2: y0 += A
    for t in range(1, 10**6):
        y = y0 + 2*A*t; x = (Z - B*y)//A; assert Z - B*y == A*x
        if math.gcd(x, y) != 1: continue
        M = A*x*x + 2*B*x*y + ((B*B + G)//A)*y*y
        if math.gcd(M, avoid) != 1: continue
        assert A*M == Z*Z + G*y*y
        return M, x, y, A, B, t

worst = 0
for trial in range(300):
    G = random.randrange(101, 20001) | 1
    if G % 3 == 0 and random.random() < .5: G = 9 * (G//9 | 1)
    while True:
        al = random.randrange(1, 4*G)
        if math.gcd(al, 4*G) == 1 and psi(G, al) == 1: break
    avoid = 1
    for _ in range(3):
        q = nextprime(random.randrange(3, 3000))
        if G % q: avoid *= q
    M, *_ = norm_lemma(G, al, avoid)
    assert M % (4*G) == al % (4*G) and M % 2 == 1 and math.gcd(M, avoid) == 1
    assert all(psi(G, r) == 1 for r in factorint(M))
    worst = max(worst, M / G**1.5)
print("norm lemma: 300 OK, max M/G^1.5 = %.1f, max A/sqrtG = %.1f" % (worst, Aratio))

def make_p(l, pos=(), digits=350):   # hard p: 1 mod 8, squares mod odd q<l and at pos, nonsquare at l
    mods, res = [8], [1]
    for q in list(primerange(3, l)) + list(pos):
        mods.append(q); res.append(random.choice([(s*s) % q for s in range(1, q)]))
    mods.append(l); res.append(random.choice([a for a in range(1, l) if J(a, l) == -1]))
    r0, Mo = map(int, crt(mods, res)); k = 10**digits // Mo
    while not isprime(r0 + k*Mo): k += 1
    return r0 + k*Mo

def lock(k, x, R, W):   # CHARGE §3 (2)
    return 1 + 16*x*x*W*W/Fr(k*k) + 4*R < k and 64*x*x*R*R*W**4/Fr(k*k) + 4*R*R*W*W < k

def check_chain(p, l, g, D, G, n, Mpart, Hs):
    a = max(d for d in range(1, math.isqrt(G)+1) if G % (d*d) == 0); G0 = G//(a*a)
    d = (n + 1)//(4*G); assert (n + 1) % (4*G) == 0
    m = None
    for H0 in Hs:
        r, mo = map(int, crt([64*g*D, Mpart], [-1 % (64*g*D), (4*H0 - 1) % Mpart]))
        mm = r
        while mm < 10**12 and m is None:
            mm += mo
            if mm % l or (mm//l) % l == 0 or math.gcd(mm + 1, a) != 1: continue
            if all(J(p % q, q) == 1 and kron(-g, q) == 1 and math.gcd(q, 2*g*D*G*Mpart) == 1
                   for q in factorint(mm//l)): m = mm
        if m: break
    H = (m + 1)//4; Jq = H//(16*g*D); assert H % (16*g*D) == 0
    assert (H*H + 4*p*G) % n == 0 and math.gcd(a, H) == 1 and math.gcd(n, m) in (1, l)
    k0 = (p + 4*G*d*d*H*H)//n; assert (p + 4*G*d*d*H*H) % n == 0 and (p + d*H*H) % n == 0
    V0 = (p + d*H*H)//n; x0 = G*d*V0; assert 4*x0 == p + k0 and k0 % 4 == 3
    assert math.gcd(d*H, x0//G) == d and math.gcd(a*d*H, x0//G0) == a*d
    for b0 in sqrt_mod((-4*p*g) % m, m, all_roots=True):
        bs = int(crt([m, 4*g], [b0, 2*g])[0]); zs = bs//(2*g)
        assert zs % 2 and (p + g*zs*zs) % (4*m) == 0          # signed shape
        b = int(crt([m, 32*g*D], [b0, 16*g*D])[0])            # standard shape
        if (b*b + 4*p*g) % (l*l) == 0: continue
        k1 = (p + 4*H*H*b*b//g)//m; V1 = (p + (H//g)*b*b)//m
        x1 = H*V1; assert 4*x1 == p + k1 and k1 % 4 == 3 and (p + (H//g)*b*b) % m == 0
        u1 = (H//g)*b; assert math.gcd(u1, x1//g) == H//g and math.gcd(b, V1) == 1
        hh = math.gcd(u1, x1//g); VV = x1//(g*hh); cc = (VV + hh*(u1//hh)**2)//k1
        assert Fr(4, p) == Fr(1, x1) + Fr(1, p*g*hh*cc) + Fr((u1//hh)**2, p*g*VV*cc)
        z = b//(4*g); w = z//(4*D); k2 = (p + 4*g*z*z)//m; V2 = (p*Jq + D*w*w)//m
        assert w % 2 and (p + 4*g*z*z) % m == 0 and 4*16*g*D*V2 == p + k2
        c = math.gcd(w, Jq); assert math.gcd(w, V2) == c and math.gcd(4*D*w, 16*D*V2) == 4*D*c
        assert (p + 4*g*z*z) % l == 0 and (p + 4*g*z*z) % (l*l)
        assert lock(k1, x1, g*u1*u1, b) and lock(k0, x0, G0*(a*d*H)**2, H)
        if w//c > 1: assert lock(k2, 16*g*D*V2, g*(4*D*w)**2, w//c)

for l in (43, 59, 71):
    g = next(q for q in primerange(3, 200) if q % 4 == 3 and kron(-q, l) == -1); D = 2
    pmod = make_p(l, digits=30) % l                                   # no-negative branch
    G = next(G for G in range(l, 5*g*D*l + 1) if (64*pmod*G + 1) % l == 0 and G % (2*g*D) == 1)
    M, *_ = norm_lemma(G, (-pow(l, -1, 4*G)) % (4*G), l*g*D)
    while True:
        p = make_p(l, pos=[r for r in factorint(M) if r > l])
        if p % l == pmod: break
    check_chain(p, l, g, D, G, l*M, M,
                [h for h in sqrt_mod((-4*p*G) % M, M, all_roots=True) if math.gcd(4*h-1, M) == 1][:4])
    p = make_p(l)                                                     # second-negative branch
    q = next(q for q in primerange(l + 1, 10**6) if J(p % q, q) == -1)
    G = next(G for G in primerange(11, 10**5) if math.gcd(G, 2*g*D) == 1 and kron(-G, q) == -1)
    r = next(r for r in primerange(5, 10**7) if (r*q + 1) % (4*G) == 0 and math.gcd(r, g*D) == 1
             and r != G and J(p % r, r) == 1)
    check_chain(p, l, g, D, G, q*r, q*r,
                [h for h in sqrt_mod((-4*p*G) % (q*r), q*r, all_roots=True) if math.gcd(4*h-1, q*r) == 1][:4])
print("six chains OK")
```
(The appendix is a condensed transcription of the scratch script. I re-ran it as extracted from this file, in about 39 s,
and it printed `norm lemma: 300 OK, max M/G^1.5 = 196.9, max A/sqrtG = 18.5` and `six chains OK`.)
