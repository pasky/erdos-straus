# REVIEW_SHELTER_OPUSC — hostile cross-lab review (Claude Opus) of z136 SHELTER at `14ddd1f90`

Object: `git show 14ddd1f90:notes/z136/SHELTER.md` (Astra), focus on the new §4 (double-square count and sharpness) and the
wording edits `ad9fd087b..14ddd1f90`. §§1–3 are under separate review; I re-derived the §2 Jacobi/dyadic chain only as far as
§4 depends on it. Context: THROAT at `25c551dd9` §§6–8, CARRY §2 (6), RECUR §2 (GRH prime estimate).
The `fe0055107..14ddd1f90` diff contains **no SHELTER/THROAT scripts or data**; the lane commits touch only the note.

**Verdict: ACCEPT-WITH-FIXES.** No proof of ES is claimed, and none is implied. I found no mathematical error in §4. The
fixes are about scope and form: the sharpness range, the prime class in the Label, a duplicated equation number, dangling
links, and the §4 triage.

## 1. §4 upper bound (3): line-by-line

* **Summands.** For ratio `w=u/v`, `(u,v)=1`, the two summands are `R u/(Z(u+v))` and `R v/(Z(u+v))`. The gcd of the first
  numerator and denominator is `(R,u+v)(u,Z)`, because `(R,Z)=(u,u+v)=1`. The product of the reduced numerators is therefore
  `λ² uv/(uv,Z)` with `λ=R/(R,u+v)`. This is exactly CARRY §2 (6). ✔ I also replayed it by brute force (§4 below).
* **Height.** `uv/(uv,Z)=(rs/λ)²≤Y²≤H²` and `Z | nX ≤ H·H/4`, so `uv≤H⁴`. The theorem is applied at `H'=H⁴`. Its
  hypotheses then hold: `a≤mX≤H≤H'`, `Y≤H'`, and `∏S≤n≤H'`. ✔
* **(1) at x.** `n` is odd and `4|m`, so `a=mX/(n,mX)` has `4|a`. Also `x>1`, `(a,b)=1`, and `b | n`; the root condition
  on b is assumed. ✔
* **The three local conditions** at primes `l∉primes(n)∪primes(rs)`:
  * `l∤b`, since `b|n`.
  * `l|uv`: if `l∤rs` then `v_l(uv)≤v_l(Z)`, so `l|Z|nX`, so `l|X`, so `l|a`.
  * `l|a−b`: here `l∤n`, so `l∤X`, so `v_l(R)=v_l(mX−n)=v_l(a−b)`. Also `λ|rs` (λ² divides the square `(rs)²`), so
    `l∤λ`, which gives `l^{v_l(R)}|u+v`. Then `l∤v` and `w≡−1`.

  All three ✔. Every violating prime divides rs, so the exceptional radical is `≤rs≤Y`. ✔
* **Dyadic case (the "lost dyadic case" query).** None is lost.
  * `4∥a` together with `4|m` forces `v₂(m)=2` and X odd, so Z is odd. Then `v₂(uv)=2v₂(rs)−2v₂(λ)` is even, and
    `v₂(w)=±v₂(uv)` is even. ✔
  * For `8|a`, (1) asks nothing.
  * At `l=2` the three local conditions hold automatically: b is odd, `2|a`, and `a−b` is odd. So putting 2 among the
    exceptions (when `2|rs`) waives nothing that is needed.
  * The §2 use is consistent: `v₂(c)=2d+v₂(w)` at `4∥a`. I checked by hand that `(2/s)=−(2/b)` when `4∥a`, and `=(2/b)`
    when `8|a`. ✔
* **Multiplicity.** `(m,X)` ranges over factorizations of `nx=mX≤H`, at most `τ` of them. w fixes the ordered pair.
  The result `≪ Y H^{4ε'+o(1)}` is uniform in n. ✔
* **"Only needs the product to be a square of root ≤Y."** ✔ Squareness is used only for the dyadic parity and for `λ|rs`.
* **Non-triviality.** At `Y=1` (both numerators 1, i.e. a paid packet), (3) is THROAT's conditional subpower count, here
  over all `4|m` at composite n. Unconditionally only the much weaker Elsholtz–Tao-type bounds are known. Hence (3) is a
  genuine conditional upper statement, not something trivial dressed up.

## 2. Sharpness: replayed by hand and by computer

* The identity `4/p−1/X=(r²+l)/(pX)` holds with `X=(p+R)/4`.
* `p≡1 (8)`, `l≡3 (8)` and `16|r²` give `p+R≡4 (8)`, so X is odd. Also `l|X` because `r²≡−p (l)`. ✔
* `(−p/l)=(−1/l)(p/l)=(−1)(−1)=1`, so r exists. ✔
* `(r,pX)=1`: `r<p`, and `(r,X)` divides `(r,p+l)`, whose odd part is excluded; X is odd. ✔
* `R<p` for large p, `4X<2p=H`, and `b=p`. ✔
* The reduced numerators are `1` and `r²`, so `rs=r≤Y`. The two slots are distinct because `l≠r²`.
* Count: there are two residues mod l, so two progressions mod 4l. Using only one (as the note does) gives main term
  `Y/(8l)·φ(q)/q` with error `O(τ(p+l))`. That is `Y p^{−o(1)}` once `l=p^{o(1)}`. ✔
* GRH input: RECUR §2's estimate with modulus 8 and twisting by `(·/p)` gives main term ≍ `x/8` and error
  `O(√x log²p)`. At `x=(log p)^8` this is `(log p)^8` against `(log p)^6`. ✔
* `l=11` works because `(6/11)=−1` and `11≡3 (8)`. ✔ CRT then needs `p≡1 (840)` and `6 (11)`, which Dirichlet supplies. ✔

**What "sharp" actually proves.** For `Y=p^δ` with fixed `0<δ<1/2`, `n=p`, `m=4` and `H=2p`, the count is `≥Y^{1−o(1)}`.
The upper bound is `≪Y H^ε`. So no uniform bound `Y^θ H^ε` with `θ<1` is possible, which is exactly §4's sentence "the
exponent of Y cannot be lowered". ✔

The construction needs `r²<p`, so it says **nothing for `H^{1/2}≤Y≤H`**. There, monotonicity only gives `≥H^{1/2−o(1)}`
against `≪Y H^ε`. §0's "linear dependence … is sharp up to subpower factors" therefore overstates the range (Fix 1).

## 3. The wording edits `ad9fd087b..14ddd1f90`

* **§2, constant B.** "Constant B would have to be −1, giving `J=−x<0` at t" is correct: J is nonconstant, so it has a root,
  and there `B=−1`. This repairs the old unjustified "B is therefore nonconstant too". ✔
* **Credit paragraph.** The new claim "even a sign ambiguity would suffice since `(−1/b₀)=1`" is correct: a sign of −1 gives
  `c^v≡−a^u`, and the symbol is then `(−1/b₀)=1`. ✔

  The joint-discovery credit sentence was removed. At `25c551dd9`, THROAT §7 only proves `lc(J)/lc(A)^h=±1` via the
  resultant, and only for integral h; it uses positivity solely to exclude constant J and B. So SHELTER's real-sign step
  and its `u/v` grouping are its own. Removing the sentence is acceptable. Optionally add "THROAT §7 treats integral h, up
  to sign" for transparency.
* **§3.** The added "For general odd n we say nothing about tuples failing the root condition" is good scoping. ✔
* **Y→Y₂** removes a clash with the exception budget Y. ✔
* **"No positive lower bound for ES is inferred"** is consistent with §4's lower bound for *unpaid* splits. ✔
* **§0 Result, Label, STATUS delta.** See Fixes 1, 2 and 5.

## 4. Replays

Scratch: `mktemp -d`, uv, `ulimit -v 2000000`, `timeout 45`, one process each, both under 45 s.

**(a) Reduction lemma.** n ∈ {5,13,17,65,85,221,125,3}, m ∈ {4,8,12,20}, `X<60`, `u,v<80` coprime.
* At every split I asserted `num(q₁)num(q₂)=λ²uv/(uv,Z)`.
* At the **213 262** splits with square product (71 894 of them with `4∥a`) I checked v₂ parity and all three local
  conditions at every prime outside n and rs.
* Result: **0 violations**.
* This tests the reduction only; it does not use the root condition, so n=3 is included deliberately.

**(b) Sharpness family.**
* For p = 924000123481, 924000132721 and 924000188161 (`≡1 (840)`, `≡6 (11)`), with l=11 and `Y=⌊p^{0.45}⌋=242411`, I
  asserted the exact Fraction identity, X odd, `l|X`, `(r,pX)=1`, the reduced numerators `1,r²`, `R<p` and `4X≤2p`
  for every admissible r.
* There were **3673, 3673 and 3667** examples, against a one-progression main term of 2754 (two progressions times
  `φ(q)/q` ≈ 3690). Consistent.
* For p=1801 and p=6841 (`≡121 (840)`, another hard class) the same construction works, with l=11 and r=16, 32. This
  supports Fix 2.

**Not checked:** BP Cor. 1.4 or the Vojta input; THROAT §7's disk/tree calculation; §1's Rankin/dilate counting step
beyond plausibility; RECUR §2 beyond its displayed estimate; priority; asymptotic constants.

## 5. Required fixes, by location

1. **§0 Result (sharpness range).** Replace "sharp up to subpower factors" with: "sharp up to subpower factors for
   `Y≤H^{1/2−η}` (examples at n=p prime, m=4); open for `Y≥H^{1/2}`". The lower bound is unconditional at infinitely many
   p and needs GRH for every large p in the class.
2. **§0 Label vs §4 (prime class).** The Label says "every large hard prime", but §4 takes `p≡1 (840)`, which is only one
   of the six hard classes. The construction uses only `p≡1 (8)`. Either state §4 for `p≡1 (8)`, which covers every hard
   prime and was replayed at 121 mod 840, or narrow the Label to `p≡1 (840)`.
3. **Equation labels.** §2's display "(3)" and §4's bound "(3)" collide. Renumber §4 as (4), and its references.
4. **Links.** At `14ddd1f90`, `notes/z136/THROAT.md` and `notes/z136/PRIORITY.md` do not exist; they live on other
   branches. THROAT is pinned in the Label as `25c551dd9`, but the links dangle. Merge SHELTER only together with or after
   THROAT and PRIORITY, or link the pinned commits.
5. **Triage / STATUS delta for §4.** §0 classifies only §§1–3. Add that §4's upper bound folds into the same conditional
   clause with no new row. The sharpness is NULL/DATA (WAVES line only): it prices unpaid splits and gives no ES
   information.
6. **Minor wording.** In §4 the phrase "integral unit fraction" should be just "unit fraction". "Review: none" needs
   updating after reviews.

## 6. Triage

The proposed STATUS delta for §§1–3 is acceptable once the §§1–3 review passes. §4 has no STATUS row of its own and goes
to a WAVES line. No CLAIMED proof, no major flaw.
