# Hostile cross-lab review: z134 OPPOSITE (`notes/z134/OPPOSITE.md` @ `930a83fe9`)

Reviewer: Claude Opus (side agent z134-ropposite), independent of the Astra author.
Object: `git show 930a83fe9:notes/z134/OPPOSITE.md`; diff `2585d112f..930a83fe9` touches **only** this note (no scripts or data).
Commits: `e54d40eb2` (base), `930a83fe9` (FIBRE widening, guard (5′), companion test (11a)).
Dependency for §5: `523e83d29:notes/z134/FIBRE.md`. It is **not an ancestor** of `930a83fe9`, so the `FIBRE.md` link does not resolve in this tree; the note admits this.

## Verdict

**ACCEPT-WITH-FIXES.** The fixes are minor: form, attribution and triage. I found no mathematical error in §§1–4, and the §5 interface to FIBRE is sound as stated. No CLAIMED proof, and no ES conclusion; the note does not overclaim one.

Proposed triage: **BARRIER-SCOPED** for §§1–3 (one FRONTIER §6 line), **METHOD-CX** for §4, and **NULL** for §5 (a conditional widening of an unreviewed conditional). STATUS delta: none. I agree with the author's delta.

## Coverage

### Checked by hand, line by line
* §1, the payment definition and the reverse map: payment ⇔ a debt-one lift, with both orientations. I checked that the `(G,d,v,y)`, `(v,y)=1` parametrisation matches FIBRE §1's `d=(u,x/G)` and debt `u/d` convention.
* §1, the general inverse. I checked:
  * the identity (3), `4nx=(m+n)k−A`;
  * the Type I case split and both size exclusions;
  * the derivation of (4) and its converse with `Q=1`;
  * `A|m+n`, `(A,n)=1` and `A|V−c` via `A=c(m+n)+n(V−c)`;
  * that I is impossible for `c>0`, and the `c=0` case `n=y=1, V|x`;
  * II rows (a) and (b) in both directions, including the identities `4Gd(v+dy²)=(m+1)k` and `4nGv(v+dy²)=(m+n)ky²`;
  * `4nA|(V−c)²y²` for both rows (for (a) via `4|A` and `2|m+1`);
  * that `c=0` forces `n=1` (via `4nGvh=(m+n)y²` giving `n|y²`).
* (5′): every dividend bound used in the proof is dominated by the guard. The scaling `≪m⁴p^{o(1)}` against `k≫np/m≥p^{4/5+ε}` holds.
* §2:
  * the converse "D|x ⇒ c=V shape";
  * (6) and its converse (G and d are integral; `Gdv=HD`);
  * `V|H` at debt one in both rows;
  * the cofactor theorem in both directions, through normalisation `m′=m/n, D′=nD`;
  * (7)–(9): the minimum `y₀=√(nr)` with `r=sf(n)`, and `m*=mr≡−y₀² mod 4V`;
  * the squarefree-`m`, `n=y²` corollary: `e=(m,y²)` divides y, `sf(y²/e)=e`, `y₀=y`, and `V|H/e` because `(e,V)=1`.
* §3:
  * the c=0 test `b|m+1` and its converse `G=g, u=t₀`;
  * `V/4|x² ⇔ b|4x` (g squarefree);
  * (10) as F₂-duality, with kernel = unit squares mod `A₀=4V` (`8|A₀`);
  * the parity remarks on `7 mod 8` and `3 mod 8` primes;
  * that `[F]≠[p]` mod 8 at `4∥V` and `[F]=[p]` in the sign group at `8|V`;
  * the complementation `m≡−1 ⇒ F/m≡−p mod b`;
  * the `4B|m+1` remark, and that the Type I donor level `V+pdy²>p`.
* §4:
  * (11) from (4) at `c=−1`, with `m+n=A(na−1)` and `4x=A[(an−1)D−a]`;
  * the exact identity `m[(an−1)D−a]=(an−1)p+1`, which gives (11a) with a odd;
  * the infinite construction: reciprocity `(17/r)=(r/17)=(3/17)=−1`; `840r|V`; `17|V+1`; the CRT classes for m on V and on V+1 (`−17`, `−18`); `(m,n)=(n,a)=1`; the parity of the last Dirichlet prime and its r-sign; the D class `−a/(1−an)` and `(−a/r)=+1`; `p≡1 mod 840r`; and that `mD−V` is a unit at the primes of n.
  * The sieve skeleton:
    * the density `1/(l−1)`;
    * dimension ½ by Dirichlet;
    * the BV level for a fixed base modulus;
    * the semilinear `f(s)=2√(e^γ/(πs))·asinh√(s−1)`, which matches the standard `1≤s≤3` formula `√(e^γ/(πs))∫₁^s dt/√(t(t−1))`;
    * the parity argument for exactly two large bad factors (`z³>2N`);
    * the local class counts in the two-form upper sieve;
    * the bookkeeping `O(δ)·O(√(δ log N))` against `≫√δ`, giving `δ^{3/2}` against `√δ`.
* §5 against FIBRE `523e83d29` §§1–5 (text). I checked:
  * the thinning of m₀ to an independent C with at most `r₀` primes, and the bound on `r₀`;
  * the zero-sign padding, of more than `h−r₀` primes and product above `Y³`;
  * the kernel fibres `N_i≥2^{h−r₀}/A₀>Y⁵`;
  * that `[m]=[C]=[−1]`;
  * the size bound `m≤m₀e^{O(t³)}`;
  * that deleting B sharing a prime with C costs `O(t log Z(P′/Y+1/Z))=o(1/log λ)` (zero for `z|P′`, since then `z|4pg′`);
  * that the block primes are below Z and so are automatically units at B;
  * that FIBRE §2's (3)–(4) hypotheses still hold for each kernel fibre separately: log `O(t³)`, distinct squarefree subsets so `aa′` is a nonsquare, primes below Z;
  * the factorisation `|E_mχ(m)|=|w₁(χ)||w₂(χ)|` (C and the padding are unit phases), then Cauchy for (14);
  * that FIBRE §3 uses only (14) and `A=Y^{o(1)}`, never `log m`;
  * that FIBRE §4 is independent of the donor;
  * the final level: `B|G`, `(B,4V)=1`, the gcd equals D even if `(y,m)>1`, `p^{4/5+ε/2}≤k<p`, and the guard at `m≤p^{1/5−ε/2}`;
  * that FIBRE §5's GRAFT-based donor lock is correctly **replaced** by OPPOSITE §2, which is elementary and valid up to height `p^{1/5}`;
  * that the terminal step is untouched.

### Replayed computations
All runs used `mktemp -d` scratch `/tmp/oppo_rev.S7AKk2`, `uv run --offline --no-project`, `ulimit -v ≤3 GB`, and `timeout 45`, one process each.
1. **§4 small check.** `t₀=36, V=5184, A=17, a=305, n=72, m=373231, D=8263`:
   * p=3084002569 is ≡529 mod 840; p, m and D are prime and all ≡1 mod 3.
   * `k=594935`, `x=771149376`, `G=630024`, and `4n|(an−1)D−a`.
   * The exact `Fraction` identity `4/p=1/x+1/(pGnm)+1/(GAm)` holds, and (11a) holds: `72|p−1` and `(p−1)/72≡1≡a mod 4`.
2. **§1 inverse, brute force against prediction.** For every factorisation `x=Gdv` and every `y≤Y_max` with `(v,y)=1`, I tested `k|v+αdy²` directly. I compared the resulting set with the predicted set {I: `nv=Ady², n|dy²`; II: row (a) ∪ row (b)}, in normalised notation. Data:
   * hard p in two windows, near 10⁸ and near 10¹⁰;
   * `V∈{2,…,36}`, odd `m₀|F` up to 40 or 120;
   * every x with `k=nD+c`, `|c|≤12`, `0<n≤3m`;
   * only cases where a guard at least as permissive as (5′) holds (I used 1 in place of the k² term after clearing denominators).

   Results:
   * **104,220 guarded cases** (14,963 at `Y_max=3`, 89,257 at `Y_max=2`), with 256 Type I and 344 Type II lifts present: **0 mismatches**.
   * No Type I lift at `c>0`, no failure of `4nA|(V−c)²y²`, and no `c=0` lift with `n>1`.
   * All 14 payments at `c=V` had `n=1` and `4V|m+1`, and were all Type II (the cofactor theorem).
   * Control: the same test near p≈10⁵ **without** the guard gave 29 mismatches. So the test discriminates, and the size or guard hypothesis is genuinely needed.
3. **§2 minimality in the shared-prime case** (the case §5 relies on). For `(V,m,y)=(2,39,3)` and `(4,55,5)` (so `e=3` and `e=5` respectively), at two hard primes near 10¹⁰ each, I exhaustively listed lifts with debt `≤y` at `k=V+Dy²`. In each case exactly one lift exists: the predicted `(II, G=(m+y²)/4V, d=D, v=V, y)`, with minimum debt y.
4. **§4 residues at r=71** (≡3 mod 4, ≡3 mod 17). I checked:
   * `(17/r)=(−1/r)=−1`;
   * `t₀=29820`;
   * `m≡7 mod 8`, `(m/r)=1`, `(n,m)=(n,a)=1`, `m≡−18 mod V+1`;
   * for the D class, `(D/r)=+1`, `p≡1 mod 840r`, and `4n|(an−1)D−a`.

   This does not exhibit an actual separation prime p at r=71.

### Not checked
* The analytic input in §4 was not verified independently of the standard theorems: BV, the lower semilinear sieve, the two-dimensional upper sieve, and Mertens in APs. The citation "Opera de Cribro Thm 11.13" was **not** checked against the book. It is the campaign's standard citation (z83 G11_OMEGA2 §7).
* The positivity constants as δ→0 were checked structurally, not numerically.
* None of FIBRE's own proofs was rechecked: the §2 collision and order-two estimates, the §3 GRH twist bound, the §4 Kummer/Hecke/Kneser covering, and the §5 terminal CHARGE lock. Nor were their imports: PINCH, CHARGE, BACKBANK §10, KIT §7.2 and GRAFT (4). **FIBRE at `523e83d29` is itself "Review: none".**
* The asymptotic uniformity statements of §1 were not checked beyond the guard (5′).
* The prose remarks in §3 on Type I donor switches and complementation, which are not used in any deduction.

## Substance: stress points examined

1. **Does the inverse really cover all lifts, including changes of type, gcd and coefficient?** Yes. The proof is a two-range size argument on `k|v+αdy²`, and each range is closed by an exact equality once the guard holds. The brute force confirms it exactly, and fails without the guard.
2. **Normalisation by `gcd(m,n)`.** The normalising factor g is odd because `g|m|F`, so D′ stays odd and `H=(m+n)/4` is integral. The original D dividing x is correctly translated: `n=4x/D−m`; `n≤0` is excluded.
3. **§2 corollary when y shares primes with m.** This is the point §5 needs when the pool prime meets C or the padding. Both the algebra and the replay (`e>1`) confirm minimum y and credit GD. FIBRE's own §3 avoided only `ABP`, not m, so this corollary is exactly what makes "no avoidance of C" legitimate.
4. **§5 at height p^{1/5}.** The only place where FIBRE used `log m=O(t³)` was its §5 GRAFT lock and its `k=p^{1−o(1)}` "direct" size. The collision estimates see only the varying fibres, as the note says. The new level has `p^{4/5+ε/2}≤k<p`, which is still direct (`0<k<p`, `k≡3 mod 4`), and its lock is §2's elementary minimality. I found no hidden use of the small height elsewhere: the PINCH first arrow is independent of the donor.
5. **The kernel restriction.** It is necessary: with a single witness C, nothing else may carry sign. It costs only `2^{r₀}=e^{O(t)}` in fibre size, and it does not disturb FIBRE §2's hypotheses (distinct subsets, height, prime range).
6. **The §4 separation.** It is genuinely all-factor:
   * F=mD;
   * every prime of m has r-sign +1 by construction;
   * D's primes have r-sign +1 by the sieve;
   * p≡1 mod r;
   * χ=(·/r) factors through b because r|t₀.

   The sieve's parity step depends on (D/r)=+1, which holds because `D≡−a mod r` and `a≡1/17 mod r`, so `(−a/r)=(−1/r)(17/r)=(−1)(−1)=+1`; replayed at r=71. The note's own §6 caveat is accurate: the example chooses p last, and forces nothing at a prescribed p or bank.

## Required fixes (all minor)

* **F1 (§0, comparisons).** MICRO §5 appears in the §0 comparison list but is never compared in the body. Either add one sentence (MICRO §5 / FUSE §1 test `m≡−1 mod b`, against (2)'s stronger `m′≡−1 mod 4V` at the specific `D|x`) or drop it from the list.
* **F2 (§1 cofactor theorem, §3 c=0 test; attribution).** The sufficiency directions are classical Elsholtz–Tao Type II parametrisations, cited in FUSE §5 as ET 2013 Prop 2.7. Say so, and state that the new content is the *exclusivity* (inverse) under the size guard. The same goes for §4's Type I sufficiency, which is an instance of the standard Type I identity. The note disclaims priority, but this sentence should be added.
* **F3 (§0 Result).** "Sections 1–3 classify all …" should read "§1 classifies …; §§2–3 specialise to c=V and c=0". The §0 Result is several sentences long; AGENTS asks for one sentence plus Scope.
* **F4 (§0 Triage).** Make it explicit: BARRIER-SCOPED (§§1–3), METHOD-CX (§4: an all-factor quadratic veto at the shift F does not block payment through F's divisors at c=−1), NULL (§5). The current "NULL for forcing" is vaguer.
* **F5 (§0 Result/Label §5).** Add that the pinned FIBRE is unreviewed, so §5 is conditional on an unreviewed note. Optionally, also name FIBRE's remaining §0 inputs (ordinary GRH prime-character estimate, reciprocity, Kneser) or just say "all of FIBRE §0's inputs". The phrase "its §0 inputs" is already present and acceptable.
* **F6 (§4 sieve, cosmetic).** The range `l≤2N^{.5+δ}` can be `l≤√(2N/e)` (taking `l≤l′`). This is harmless as written. State that `l=l′` is included in the upper count.
* **F7 (optional).** Commit the small check as a replay script. At present it is prose only; my replay matched it.

## Bottom line

I independently confirmed §§1–4 (elementary, plus standard sieve inputs for the §4 infinitude), and the §5 interface is correct conditional on FIBRE. These are a scoped exclusion, a scoped counterexample to a method, and a conditional null. Nothing here moves ES.
