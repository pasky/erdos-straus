# Hostile delta review — z132 EIGHTH at `fe02eeb19` (Opus, reviewer D)

Reviewed: `git show fe02eeb19:notes/z132/EIGHTH.md` and the delta `d0e2ee4bf..fe02eeb19` for that note. The commit
touches only `notes/z132/EIGHTH.md` (+16/−3). It adds the §0 Result/Label sentences, the §1 paragraphs **Rigidity at the
threshold** and **Power sparsity even above the threshold**, and in §3 the requirement that s be a unit at primes dividing
**e** (as well as M and `be−c`). Dependency checked against `git show df7bb0aa9:notes/z132/FIVE.md` §§1–2. No scripts or
data belong to EIGHTH in this range: `scripts/z132_open.py` and the other files in the diff belong to OPEN/ISLAND/FORCE and
were not reviewed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording and label fixes only. I found no mathematical error in the delta. The
§3 fix closes a real gap in the `d0e2ee4bf` version. No CLAIMED proof of ES; nothing to escalate.

## 1. Dependency: FIVE (2) and the factorization (hand-checked)
FIVE (2): `L=5Y−4MB`, `J=dL−5M>0`, `5GJ=B(dY−M)`. Then
`J(5GL−YB)=L·B(dY−M)−YB(dL−5M)=BM(5Y−L)=BM·4MB=(2MB)²`. Hence `V:=5GL−YB>0` because `J>0`. `L>0` gives `MB<5Y/4`, so
`(2MB)²<25Y²/4` bounds both `J₀` and `V`. Then `d=(J₀+5M)/L` and `m=20G−Y=4(V+YB)/L−Y`, so **individually**
`d,m≪Y²/L` and `pL²≪Y⁴` (explicitly `m<4(25/4+5/56)Y²/L` using `M≥14`, and `d≤(25Y²+25Y)/(4L)`). The base bound
`y≫p^{1/8}` is correct. I did not re-prove FIVE §1's equivalence "retaining payment ⇔ (2)". It is used as given; FIVE's own
§0 says `Review: none` (see fix F3).

## 2. Rigidity at the threshold (new §1): correct
Assume `y≤Cp^{1/8}`, so `Y²≤C⁴√p`.
* `pL²≪Y⁴≤C⁸p` ⇒ `L≪C⁴`.
* `m,d≪Y²` and `md>5p` ⇒ each is `≫p/Y²≥√p/C⁴≫_C Y²`. So `m,d≍_C Y²`.
* `dL=J₀+5M` with `5M≤25Y/4=o(Y²)` ⇒ `J₀≫_C Y²` (large p).
* `V=(2MB)²/J₀<(25Y²/4)/J₀≪_C 1`.
* `m+Y−4V/L=4YB/L` ⇒ `B≫_C Y` ⇒ `M<5Y/(4B)≪_C 1`. So the level `(M+1)/5` is bounded.

Reconstruction from (M,L,V): `B=(5Y−L)/(4M)`, `J₀=(2MB)²/V`, `d=(J₀+5M)/L`, `m=4(V+YB)/L−Y`, `p=(md−1)/5`. Sympy confirms
`deg_y p = 8` with leading coefficient `25/(4L²MV)≠0`. Hence the count of such p ≤ P is `O_C(P^{1/8})`: there are finitely
many polynomials, and each y gives one p. As a consistency check, the general sparsity bound at `D=CP^{1/8}` gives
`C⁵P^{1/8+o(1)}`, and rigidity removes the `o(1)`.

I also checked consistency with §2. On the family (3), the FIVE quantities are `L=5`, `B=5sz`, `J₀=20sz²` and
**`V=5M²s`** (sympy: `5Y−4MB−5=0`, `V−5M²s=0`, `J₀V=(2MB)²`, `5GJ₀=B(dY−M)`). So (M,L,V) is fixed along the family, as
rigidity requires.

## 3. Power sparsity (new §1): correct
For given y, `L≤cY²/√p<cy⁴/√P` gives at most `cy⁴/√P` choices of L (zero if that is below 1). Then `4MB=5Y−L>0` has at
most `τ(5Y−L)≤P^{o(1)}` splittings (since `Y≤D²≤P`). Next, `J₀V=(2MB)²` has at most `τ((2MB)²)≤P^{o(1)}` splittings.
Reconstruction then determines p. Summing over `y≤D` gives `D⁵P^{−1/2+o(1)}`, and the bound is uniform because the divisor
bound is. With `D=(2P)^{.3−ε}` this is `P^{1−5ε+o(1)}`, i.e. power-sparse. The `.30=3/10` cutoff is exactly where
`D⁵/√P=P`. The claim "no minimality of y needed" is right: the argument is per representation. The caveat about the
absolute bound is accurate. The residual branch itself has about `P/(log P)^{7/4}` primes, so the bound is power-sparse
inside the branch too.

## 4. §3 delta: s a unit at primes dividing e — correct and necessary
Sympy reduction of (3) written in z, at `s≡0 mod r`: `d≡M`, `U≡(M²+z)/5`, `m≡−1`, and **`p≡−e` for every z**. So at a
prime r | gcd(s,e), p is divisible by r whatever y-progression is chosen. That is a fixed prime divisor, fatal to Schinzel H.
The `d0e2ee4bf` text required coprimality only to M and `be−c`, so it **had a gap**, which is now closed. Shifts:
`bp+c≡c−be` (needs `r∤be−c`); `W≡M/6` and `U≡M²/5` (with z≡0) need `r∤6M`. Since `c≤J<e≤be`, we get `be−c>0`. All prime
factors of s exceed `max(D+10,100)`, because s is a local unit at every prescribed prime, so `r∤30(b+c)`.

Other checks:
* Prescribed primes dividing e, e.g. 7 (`M≡6` ⇒ `7|e`), are harmless: there p=1 locally and s is already a unit.
* Primes r | e with `r∤Ms` fall under the generic "remaining primes" argument. Leading coefficients are `1/(4M²s)`, `1/M`,
  `1/(20Ms)`, `1/(5T)`, units there.
* At r | M, sympy gives the reductions `4sz²`, `z/5`, `4sz−1`, `(16s²z³−4sz²−1)/5`, as stated. The forbidden z-residues
  number at most `9+3·#shifts<D<r`.
* Imposing the unit conditions at primes of M, e and `be−c` only intersects the s-progression with unit classes, so the
  squarefree-density and HIT density steps are unaffected.

## 5. Replays (scratch `/tmp/rev8.IetU3I`, sympy via `uv --offline`, ulimit 4 GB, <30 s each)
* Symbolic: (4) all four identities = 0; `4G(d−z)−p=e`; payment (5) = 0; (1) = 0; `5de−(d−z)=5U`. The T-discriminant
  formula matches, and its Y-discriminant is `−16f(M−f)²`. Family FIVE-data and reductions are as in §§2 and 4 above.
* Brute force: primes `<3·10⁶` in the §1 branch (669 primes). Over all m | 5p+1 with `m≡11 mod 20`, all `Y≡9 mod 20`
  with `Y<m`, and all (M,B) satisfying FIVE (2), there are **zero** retaining payments. This is consistent with
  `p≫Y⁴` (y≥3 impossible by FIVE, so roughly `p≳10⁵–10⁷` is needed even at the smallest y with the constants above). It
  is only a sanity check; it gives no examples for testing the bounds.

## 6. Required fixes (form / labels)
* **F1 (§1 Rigidity, last sentence).** "The result below chooses C after…" is cryptic. Replace it with something like:
  "§2's family has L=5, V=5M²s, M fixed, consistent with this; its C (and e) depend on N,J."
* **F2 (Limit paragraph, end of §4).** "not an escape with a freely varying level at that sharp exponent" is now
  understated. By §1 rigidity, **no** sequence with `y≤Cp^{1/8}` can have unbounded level. Cite it, so the fixed e is
  shown to be forced, not a construction artifact.
* **F3 (§0 Label).** Write "PROVED elementary rel. FIVE §1 criterion (internal, unreviewed at `df7bb0aa9`)". Also update
  `Review: none` to list the z132 xreviews once they are in.
* **F4 (§0 Result).** State the bound itself: "#{P<p≤2P with some retaining payment from y≤D} ≤ D⁵P^{−1/2+o(1)}, any y,
  not only minimal". Also note that it is new only for exponents in (1/8, 3/10); below 1/8, (2) already gives finiteness.
* **F5 (cosmetic).** `O_ε(P^{1−5ε+o(1)})`: the `O_ε` is redundant next to `o(1)`. Write `≤P^{1−5ε+o(1)}`.

## 7. Triage
NULL for STATUS (delta none) is appropriate. Optionally, the rigidity and sparsity could become one FRONTIER §6 line
(BARRIER-SCOPED, merged with the FIVE/PUSH retention line): "retaining 5px on the inverse-five branch needs `y≫p^{1/8}`,
bounded level at that size, and `≤D⁵P^{−1/2+o(1)}` primes for y≤D". This is the orchestrator's call.

## 8. Coverage
Checked: the full delta (§0 Result/Label, §1 Rigidity, §1 Power sparsity, §3 e-unit condition), the FIVE (2) factorization
by hand, and the §2/§3 algebra by sympy.

Not checked:
* FIVE §1's equivalence proof;
* §3's Hensel local data at 2 and 5, and the full HIT/Gauss-lemma irreducibility argument (only the discriminant
  identities were checked);
* §4 (old direct minimum, the cubic-field argument);
* any non-EIGHTH files in the diff.
