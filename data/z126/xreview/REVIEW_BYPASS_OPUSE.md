# REVIEW_BYPASS_OPUSE — hostile cross-lab recheck of BYPASS R2 §11 and its §§4–6 interface

Reviewer: Claude Opus (side agent z126-rbypasse). Object: `notes/z126/BYPASS.md` at `bf773f574` (diff `eb9b6ad05..bf773f574`;
the only changed file is the note, with no new scripts or data). The scope was set by the orchestrator: a narrow analytic
recheck of §11's final simultaneous-family argument, in particular the extension of §6's ABL step to growing moduli and the
interface with the locks and exclusions of §§4–6. R1 and the §§8–10 algebra were reviewed separately and are **not**
re-audited here.

**Verdict: ACCEPT-WITH-FIXES.** All the fixes concern form and scope. I found no mathematical gap in §11. Nothing here is a
CLAIMED proof of ES. §11's primes are soluble by construction, which the note's Scope already says.

## 1. Source check: Assing–Blomer–Li, Theorem 2.1

I downloaded arXiv:2005.13915v1 into a private scratch directory and extracted the text with pdftotext; the theorem is at
p. 3, lines 167–190. The repository has only a 10-line excerpt (`sources/lit2026f/…`), which covers Theorem 1.1 and not
Theorem 2.1.

What the theorem says:
* There is an absolute δ>0. For x≥2 and C>0 it takes `c,d∈ℕ` with `d|c^∞` and `(d₀,d)=(c₀,c)=1`, and `a₁,a₂∈ℤ∖{0}`
  with `Q≤x^{1/2+δ}`, `a₁≤x^{1+δ}`, `a₂≤x^δ` and `c,d≤(log x)^C`.
* It sums over `q≤Q` with `(q,a₁a₂)=1` and `q≡c₀ (c)` the quantity
  `Σ_{n≤x, n≡a₁ā₂ (q), n≡d₀ (d)} Λ(n) − φ(qd)^{-1} Σ_{n≤x,(n,qd)=1} Λ(n)`. There are no absolute values.
* The bound is `≪_{C,A} x(log x)^{-A}`.
* Under GRH the error is `x^{1−δ′}` for `c,d≤x^{δ′}`.

The key point for §11 is that the implied constant depends **only on C and A**. It is uniform in `a₁,a₂,c₀,d₀` and in
`c,d` up to `(log x)^C`. So moduli that grow with X are legitimate, provided their size is polylogarithmic with a **fixed**
exponent. (The extracted text shows `a₁≤`; the bar on `ā₂` is lost in extraction, but `(q,a₁a₂)=1` forces that reading.
Opus B made the same reading.)

## 2. §11's ABL step, line by line

Notation as in §11: `c_i=840·2^i`, `d_i=15c_i−1`, `k_i=16c_i−1` and `K_*=∏k_i` for `i≤B₀=⌊√(log log X)⌋`, with
`Z=7K_*∏d_i`. The p-modulus is `d=8c_{B₀}K_*` and the q-modulus is `c′=lcm(240Z,12d)`.

* **Coprimality.** Since 840 divides `c_i`, both `k_i` and `d_i` are `≡−1 (mod 2,3,5,7)`, so they are coprime to 210.
  * The p-class `p≡1 (8c_{B₀})` with `p≡−16^{-1} (K_*)` is a unit class mod d.
  * The q-class `q≡7 (240)` with `5q≡−1 (Z)` is consistent, because `gcd(240,Z)=1`, and it is a unit class. Lifting it to
    `c′` is fine.
  * `d|12d|c′`, so `d|c′^∞`. `(q,36)=1`.
  * The ABL main term is positive whatever the classes are, because `(q,d)=1`.
* **The map m↔q.** `q=(12m−1)/5` needs `m≡3 (5)`. Then `m≡3 (100)` corresponds to `q≡7 (240)`, and `Z|m` corresponds to
  `5q≡−1 (Z)` (here `(12,Z)=1`). Checked.
* **Size of the moduli.** `log K_* = B₀ log 13440 + (log 2)B₀(B₀+1)/2`. With `B₀²≤log log X` this gives
  `K_*, ∏d_i ≤ (log X)^{0.35+o(1)}`, so `c′d ≤ (log X)^{1.1}` for large X. One absolute C works, and §11's "O(log log X)"
  is correct.
* **Main term.**
  * There are `≍6Tρ/c′` moduli q in `(6T(1+ρ),6T(1+2ρ)]`.
  * Each contributes `≥ρX/(qd)` through `φ(qd)≤qd`.
  * The total is therefore `≫ρ²X/(c′d) ≫ X/(log X)^{16}`, with `ρ≍(log X)^{-7}`. Taking A=20 beats the error.
  * The four sharp cutoffs (two in q, two in x) are differenced exactly as in §6. Both q-cutoffs are `≤x^{1/2+δ}`.
* **Counting distinct primes.** Prime powers contribute `X^{1/2+o(1)}`. Each p has weight `≤ log p·τ(36p+1)=X^{o(1)}`. That
  leaves `X^{1−o(1)}` distinct p. Subtracting §5.3's exceptions, `O(HX^{5/6+o(1)})+O(H^7X^{3/4+o(1)})` with `H=⌊log X⌋`,
  leaves `X^{1−o(1)}`. The §5.3 bounds are over all (9)-pairs, so restricting to a congruence subfamily can only shrink the
  exceptional set. Checked.
* **(9).** As §6 gives:
  * `q>6T(1+ρ)` and `Q<6T` give `U>V`, with `U−V≍ρT` (Q falls in `(6T/(1+2ρ),6T]`).
  * `a<2.5·10^{-7}T/H^7 < λ/(10^5H^6)` with `λ≈T/3`, and `4H<a`.
  * `Q≡q^{-1}≡7 (12)`, so U and V are odd, and `p≡1 (4)` makes λ even.
* **(19) for every i.**
  * `d_i≡−1 (20)` and `m≡3 (20)`, so `m/d_i≡−3 (20)`. Since `m≍T` and `d_i=X^{o(1)}`, we get `a≥1`.
  * The labels `k_i` are distinct and `X^{o(1)}<min(U,V)`, so they are absent from the old rectangle by the corner argument
    (min of `i+j−ij/3` is `min(i,6−i)`, which is ≥1 away from (0,0) and (6,6)). I re-derived this.
  * `8c_i|8c_{B₀}|p−1` and `k_i|16p+1`. Checked.

## 3. The payments and the refit, re-derived by hand

* **★ identity.** `k|16p+1` gives `k|16(p+c)`, so `B=(p+c)/k`. Then `p=16cB−c−B`, and the identity
  `4/p=1/(4cB)+1/(4cp)+1/(4Bp)` holds because `p+B+c=16cB`.
* **Type II and Type I denominators.**
  * `S=(p+k)/4` is divisible by 2c, because `p≡1` and `k≡−1 (8c)`.
  * `4S=8cb≡p≡−c (k)` and `(c,k)=1` give `8b≡−1`, so `b≡−2c`. With `A=2b|S`, `4A≡−1 (k)`.
  * The congruences for all four entries reduce to `16c²≡c`, `4S≡p` and `4A≡−1 (mod k)`.
  * The standard identity `1/S+k/(pS+d₁)+k/(pS+d₂)=4/p` then holds for `d₁d₂=(pS)²`.
  * The p-multiplicities are 2 and 1, because `k,S<p` with p prime. So there is one Type II and one Type I. Checked.
* **Refit.** I checked these continuant identities over a grid `1≤a,c≤39` (1521 cases, all pass):
  * `K(L)=K(M)=48da−108c+7`, `X=24d`, `Y=(15q+3)/(2d)` and `XY=36+180q`;
  * `5q+1=12d(20a−3)`;
  * `K(c,4)=16c−1`.

  Also `pXY≡36p≡−1 (q)`.
* **The real bottleneck.** `k|16p+1` is the classical ★ test with `(u,C)=(c,4)`. The fresh labels are classical small-modulus
  ★ residues, which §11 shows are rectangle labels of an equal-cost tie. Every constructed p therefore has global odd
  winding one (EISEN: winding one decodes full II). This confirms the Scope's "§11's paid threes are **not** global minima"
  and the "construction of soluble primes" wording. The note should say this explicitly (F3).

## 4. Interface with §§4–5: consistency of the new pair with the locks

A cost-3 refit that keeps the diagonal q has to be consistent with three earlier results.
* **§4 item 1** (cost R with a marked exterior forces P). The new exteriors are:
  * `a≈T/(120c)`, `c`, and two appended powers of size `≈15p/(4d)` and larger.
  * None of these lies within H of `u,w≈T/2`.
  * So item 1 is not contradicted.
* **§5.1** (keeping q with opposite diagonal `<Q+4p` forces cost ≥R, with equality only for P). The new opposite diagonal is
  `Q+180p`, which is not below `Q+4p`. No contradiction.
* **§5.3.**
  * *Static exclusion.* It covers only old labels `E_ij`, and `k_i` is not one of them.
  * *Additive window (13).* I checked that S cannot coincide with any `M=(u+t)(w−t)`, `|t|≤H`. Equality would force
    `k=5λ+1−2t(U−V)−4t²≍T`, but `k=X^{o(1)}`.
  * So no constructed prime contradicts its own exclusions. This was a plausible failure point, and it is checked.

## 5. Replays (CERTIFIED-style spot checks, single Python/sympy engine)

Scratch was created with `mktemp -d`. Each run used `ulimit -v 2 GB` and took under 10 s. The scripts are in the
Appendix.
* **DIAMOND control** (`p=62253361`).
  * Primality: p, q=47119 and Q=47563 are prime.
  * The original pair `(3927,1,1,1,1,1,3964)` and its reverse satisfies `D F=(J G J)D` **exactly**, with sign +.
  * The new pair `(34,2,1,1,18,1,8050038)`, `(459776,1,1,136,1,4,2)` also satisfies the exact equation.
  * Its rectangle has min 1 and `p∤E`. `E(6,4)=31`, the only occurrence of 31, which is absent from the old rectangle.
  * `31|16p+1` and `p≡1 (16)`.
* **Full §11 chain.** I built it at actual primes with `B₀=1` (two primes, 71–73 bits), `B₀=2` (119 bits) and `B₀=3`
  (172 bits). Each prime is found by CRT on the p-class, the q-class and `q|36p+1`.
* **What was checked for all 7 labels:**
  * the original symmetric three satisfies the exact tape equation;
  * `d_i|m` and `m/d_i≡17 (20)`;
  * the new pair satisfies the exact tape equation, with a positive rectangle and no label divisible by p;
  * `E(6,4)=k_i`, and `k_i` is not an old label;
  * the diagonals are `q` and `Q+180p`;
  * the ★ identity, and the Type II/Type I identities with p-multiplicities 2 and 1, hold as exact fractions.

  All 7 labels passed.

## 6. Required fixes (by location)

* **F1 (§11 proof; notation).**
  * The symbol d means four things in §11 alone: §1's label, the ABL p-modulus `d=8c_{B₀}K_*`, the `d=15c−1` in the
    proof of (19), and the `d_i`. Rename the ABL modulus (e.g. `𝔡`).
  * `B₀` also clashes with §6's `H=(log X)^{B₀}`. Here §6 is used with exponent 1. Rename the §11 count (e.g. `N₀`).
  * `c` (ABL q-modulus in §6) also clashes with `c`/`c_i` in (19).
* **F2 (§11 proof; precision).**
  * State that `k_i,d_i≡−1 (mod 2,3,5,7)`, which is what the unit classes use.
  * State the explicit bound `c′d≤(log X)^{1.1}`, so that one absolute C is visibly fixed.
  * Explain or drop the two superfluous strengthenings: only `m≡3 (20)` is needed, not `3 (100)`, and the factor 7 in Z
    is unused. They are harmless.
* **F3 (§0 Result R2 and §11 "Actual payment"; scope).**
  * Say that the payments are **imposed** by the p-class (`k_i|16p+1`, `8c_i|p−1`).
  * Say that the static exit is exactly ★ with `(u,C)=(c,4)`, so each constructed p has winding one.
  * So the "paid labels" are classical small-modulus ★ residues, shown to be equal-cost-tie labels. The content is a
    METHOD-CX against old-rectangle locks, not new supply.
* **F4 (§0 Label R2).** "rel. §§4–6" silently imports R1's dependencies: WINDSEMI §9 and EISEN §8 via §1 (2) inside §4
  item 2, and PNT plus the divisor bound in §6. Write "rel. R1 Label for §§4–6".
* **F5 (optional, §11).** `c_i=840·i` would give `N₀≍log log X/log log log X` labels. The product of the `k_i` stays
  polylogarithmic, and `8c_i|p−1` becomes `8·840·lcm(1..N₀)|p−1`. Not required.

## 7. Triage

* §11 is **METHOD-CX / NULL**. It shows that static exclusions and locks on the original rectangle do not survive equal-cost
  ties, which expose fresh labels.
* No STATUS delta, which matches the note.
* Nothing CLAIMED.

## 8. Coverage and what was not checked

* **Checked:**
  * §11 in full: the propagation construction, the "actual payment", the DIAMOND control, and the family theorem with its
    proof;
  * §6's ABL hypotheses against the primary source text;
  * the consistency of §11's output with §4 items 1–2, §5.1 and both §5.3 exclusions.
* **Not checked:**
  * the proofs of §4 and §5.3 beyond reading their statements and the counting interface (prior reviews A and B covered
    them);
  * §§8–10, apart from the §9 remark that points to §11;
  * the ABL proof itself, EISEN §10 realization, the WINDSEMI no-wrap, FREEFORM, priority, and the GRH variant.
* The replays are one engine with no second implementation. They also don't test the asymptotic inequalities in (9) at
  these sizes: the sample primes are far too small for `H=log X`, so (9) was checked by hand only.

## Appendix: replay scripts (run as `uv run --offline --no-project --with sympy python fam.py` beside `chk.py`)

```python
# chk.py
from sympy import isprime
def mm(X,Y): return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0],X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],[X[1][0]*Y[0][0]+X[1][1]*Y[1][0],X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def word(pw):
    M=[[1,0],[0,1]]
    for i,e in enumerate(pw):
        M=mm(M,[[1,0],[2*e,1]] if i%2==0 else [[1,-2*e],[0,1]])
    return M
def pairok(p,f,g):   # exact D F = (J G J) D
    J=[[0,1],[1,0]]; D=[[p,0],[0,1]]
    return mm(D,word(f))==mm(mm(mm(J,word(g)),J),D)
def K(ds):
    a,b=1,0
    for x in ds: a,b=x*a-b,a
    return a
def rect(p,f,g):     # TILT (1)
    a=[2*x for x in f]; b=[2*x for x in g]
    return {(i,j):K(a[:i])*K(b[:j])-p*(K(a[1:i])*K(b[1:j]) if i and j else 0)
            for i in range(len(a)) for j in range(len(b))}
def append_rev(p,q,L,M,X,Y):   # construction below (12)
    Xp=K([2*x for x in L][:-1]); Yp=K([2*x for x in M][:-1])
    assert (p*Y+Xp)%(2*q)==0 and (p*X+Yp)%(2*q)==0
    return L+[(p*Y+Xp)//(2*q)], (M+[(p*X+Yp)//(2*q)])[::-1]

# fam.py: builds p,q for B0 labels by CRT (q≡7 mod 240, 5q≡-1 mod Z; p≡1 mod 8c_B0,
# 16p≡-1 mod K*, 36p≡-1 mod q; first prime in the progression), then for each i:
# a=(m/d_i+3)/20, L=[a,2,1,1,9c,1], M=[c,4,1,4a,1,1], checks K(L)=q, XY=36+180q,
# pairok on the refit, rectangle min>0 and p∤E, E(6,4)=k_i ∉ old rectangle,
# diagonals {q, Q+180p}, the ★ identity and both S-pair identities as exact Fractions,
# and the p-multiplicities (2,1).  Run for (B0,qmult) in (1,0),(1,3),(2,0),(3,1): 7/7 pass.
```
