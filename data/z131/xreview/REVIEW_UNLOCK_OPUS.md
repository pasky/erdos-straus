# Hostile cross-lab review: `notes/z131/UNLOCK.md` at `1957ca0c9`

Reviewer: Claude Opus (side agent z131-runlock). Author lane: Astra. Object: `git show 1957ca0c9:notes/z131/UNLOCK.md`
(122 lines). The diff `a0563abc2..1957ca0c9` adds **no** scripts or data for UNLOCK. Only the note was reviewed, together
with its cited inputs SMALL §§1,4,5 (`1957ca0c9`), CHARGE §3 and SEEDS §§2–5.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. Every identity in §1 and every elementary step in §2
and §4 checks by hand and by exact replay. The required fixes are about attribution/overlap, labels and wording. There is
one missing worked example. Triage METHOD-CX (with §1 NULL, a partial transfer) and STATUS delta `none` are right. Nothing
here is a CLAIMED proof, and nothing is a major flaw.

## 1. What was checked, and how

**§1 by hand, line by line.** I used the setup `p+16=qk`, `q=4λ−1`, `k=4μ−1`, λ,μ odd.
* `x=λk−4` is odd. The lift `G=1,u=2` has debt 2. `pλ` is sterile by SMALL §5, since `q≡3 mod 8` and `λ≥3`.
* Interpolation: `nK=qk+16s(μ−λ)−16s²=p+4R`, and `n=4C−1` gives `X=x−s=KC−R`.
* `4/p−1/X−1/(pC)=(C(4X−p)−X)/(pXC)=(CK−X)/(pXC)=R/(pXC)`. Since `R|XC ⇔ R|KC²`, `R|C²` is sufficient. It is not
  necessary, and the note does not claim it is.
* General form: `qk=M²−4N²` gives `(M²−p)/4=N²+h²`. The interpolation keeps `N′²+h′²=N²+h²` with `N′=N−2s`.
  `N′≡N mod 2` is exactly the condition `M±2N′≡3 mod 4`. The debt formula is `gcd(h′,X)=gcd(h′,KC−h′²)=gcd(h′,C)`.
  At p≡1 mod 8, `N≡h mod 2` follows from `8|M²−p`, so the swap is legitimate.
* Second two: s even makes C odd. `R=4U²` and `X=U(KL−4U)` have an odd parenthesis, so `(2U,X)=U` and the debt is 2.
  The match with SMALL (1) is `G=1,d=U,h=2,λ_SMALL=L,V=KL−4U`.
* Recurrence (1) is SMALL (10) at `G=J=1,b=1`. The step matrix `[[1,a],[4,1+4a]]` has det 1. `m<L/4` after each step,
  so `a=⌊U/L⌋`. `(U,L)=1`. `a|m`. m is odd exactly after an odd number of steps, so U is odd iff j is even. That is why j
  is taken even.
* (2): `n(K−4a)=p+4(4U²−an)=p+4aL²`. `W=(pU/a+L)/n` is integral because `4UL²≡L mod n`, and `W=(K−4a)U/a−L`, so
  `X−a=aLW`. The unit-fraction identity follows from the R-identity with `R′=aL²`.
* (3): `C=UL`, and `μ−λ−s=b`, so `1+sb=U²`. Parities, `3≤λ<μ`, `0<s<μ−λ` and p≡1 mod 8 are all automatic. Mod-M
  arithmetic: away from 5 it gives `9+20s≡1` at `s≡−2/5`; on the 5-part it gives `−7−12s≡1` at `s≡−2/3`. `U²≡1 mod 2Ms`
  gives `b≡0 mod 2M`.

**§2 by hand.**
* Divisors of `p+16=17·q·B` all lie in the subgroup {1,3} mod 8, so every divisor `r≡3 mod 4` is ≡3 mod 8.
* Least nonresidue: `(q/p)=(−16/q)=−1`. Every prime `<q` sees p as a unit square. This works because n's primes are
  `>100A>q`, primes of M see p≡1, and 2 sees p≡1 mod 8.
* The minimum at a direct r is exactly two: `x=(p+r)/4` is odd and debt one is excluded by §4.
* The tie: `qk=n(n+4b−4s)−16sb`, so `n|p+16U² ⇔ sb≡U²−1 mod n` (16 is a unit).
* (5): at `ℓ|n` we have `4UL≡1` and `4U²≡aL²`, hence `64U⁴≡a`, and `16U²≡r` forces `r²≡4a`. The proof via numerators of
  `n(r²/4)` plus `U≡0,n≡−1` at all divisors of a is correct. Its quantifier order (δ,β, then q, then a, then Y,W) is
  consistent.
* Local digits: at odd ℓ|M we get `17,2,18`. `17∥p+16` holds via `p≡1 mod 17²`. `q≡1 mod 27` gives `9∥(p+A)`. At 2,
  `p+q≡p+A≡4 mod 8`. Primes ≥11 have ≥5 unit squares, which leaves room after avoiding 3 classes.

**§3.** Checked at the same "careful sketch" level as SEEDS §4, which it adapts.
* Density bookkeeping: `V≍T/(φ(W)H)(log Y/H)³β^{−5/2}` via `W/φ(W)≍log Y`.
* The semilinear factor is `√β`, the lower coefficient `f(s)≫√δ` at `s−1≍δ`, and the moduli are `≤WT^{1/2−δ/4}` (in BV
  range).
* Parity: `B≡3 mod 8` and inert ⇔ 5,7 mod 8 for −2, so the inert count is even. It is ≤3 by size, hence exactly 2.
* Deletion: `(log Y/H)⁴β^{−2}·O(δ)·O((δ/β)^{1/2})=O(δ^{3/2}V)`.
* I did not re-derive the semilinear-sieve constants or the BV/Cauchy step independently.

**§4, line by line.**
* (6) agrees with CHARGE §3 (3) at `h=1,R=4`: II gives `r|v+d`, I gives `r|v−16d`.
* Large r: oddness gives `max(d,v)≥r/16`. The four dividends `Gd²−4`, `1+4Gd²`, `Gv²−4`, `Gv²+64` follow from `x≡−4`
  and are nonzero by oddness. The count is `T^{1−β+o(1)}`.
* Small r: only r=q and r=17q survive. The single-slot cases are bounded absolutely (all dividends are ≤325). In the
  two-slot case the exponent difference lies in {±1,±2}, so P′ falls in ≤2 classes. The P-interval is dyadic, so its
  length is `≫T^β`.
* Repeated values: they are handled correctly without the squarefree reduction that SEEDS uses. The class restriction
  is on P′ given the *other* occurrences, so it holds for actual values.
* The order "q large before W" is correctly emphasised.

## 2. Exact replays

All runs used `uv run --offline --no-project --with sympy`, in the scratch directory `/tmp/tmp.vDgc5Kqb5s`, with one
process, each run under 90 s and <1 GB. The ES test for reduced `m/N` asks whether some coprime pair `a,b` with `ab|N`
has `m|a+b`. It is computed on residues over the prime-exponent assignments.

| check | coverage | result |
|---|---|---|
| (1) properties + SMALL (9) `4U²−an=aL²`, `a=⌊U/L⌋`, `J=1`, `m<L` | a odd <60, j∈{2,4,6,8}: 120 | all pass; j=3 gives U even, as predicted |
| (3)+§1 all identities, (2) exact in `Fraction`, tie `sb=U²−1` | a odd <40, j∈{2,4,6}, ≤6 admissible s each: 360 | all pass |
| general `N′,h′` relabelling and debt formula `gcd(h′,X)=gcd(h′,C)` | primes p≡1 (8) in [10⁵,1.3·10⁵], h≤6, all factorisations and representations: 29,534 | all pass |
| (3) reaches 1 mod M (via CRT for s and a, j a multiple of the order of the SL₂ step mod 2Ms) | M=840, 840·143, 840·289·27·11, 5027400 | `p≡1 mod M`, `b≡0 mod 2M` in all 4 |
| (5) construction | toy q∈{11,19}, j∈{2,4}, 2 multiples of a: 8 | (5) holds and n is coprime to primes ≤100A and to M; **control**: arbitrary odd a<2000 at j=2, q=11 fail (5) in 457/1000 |
| SMALL §5 complementary sterility on the `p+16` list | p≡1 (840) in [10⁴,6·10⁶], all primes of p+16 ≡1,3 (8), with a 3 mod 4 factor: 408 primes, 1,038 divisors r | 0 complementary completions; all r≡3 (8); all direct faces already sterile at 228/408 even without the sieve |
| §2 planted exit, a=105, j=2 (`n=41·44179·7336081`), p≡1 (840), p≡−16U² (n) | 6 primes ≈2·10¹⁷–7·10¹⁷ | (2) exact at all 6; `pUL` pays at all 6; X itself paid at 2 of 6 (far below CHARGE §3 (2) threshold, ≈10⁷⁰ here: **not** a counterexample) |
| prime values of (3) | a<30 odd, j∈{2,4}, p<10¹³ | 5 primes, none in Mordell classes; at all 5: x, pλ, X sterile, pC pays |

The canonical parameters `a=1,j=2,s=2` give `U=35`, `L=29`, `n=4059`, `b=612`, `λ=1013`, `μ=1627`, `q=4051`, `k=6507`.
They yield the **prime** `p=26359841` (`p≡641 mod 840`, which is not hard). This prime already displays the §1 picture:
the old x and pλ are sterile, X is sterile at debt two, and `4/p=1/(X−1)+1/(1015p)+1/(35pW)`.

## 3. Critique and debate

1. **Overlap with SEEDS is under-attributed (substance of novelty).** SEEDS §2 already proves sterility of the direct
   offset `k=q` at the least nonresidue (`x=(p+q)/4`) for infinitely many hard primes, using rough cofactors. UNLOCK §4's
   small-r argument is SEEDS §5's two-class device: two exponents differ, so `P′` lies in ≤2 classes mod q, with cost
   O(1/q). The note cites only SEEDS §4 for the sieve.
   * What is new is that q divides p+16, so that the same prime closes the complementary face. Also new: the
     large-r count over **all** composite r|p+16, the closing of every face by the {1,3} mod 8 subgroup, and the
     repeated-value handling.
   * Overlap with SMALL: the "exit" is SMALL §5's "every depth" family transplanted. That family plants `p≡−4λ²…`, and
     here it is `p≡−16U²` at `G=1` with general a. The coprimality comes from `a≡0` instead of `210|G`. The note says
     the exit is "planted separately" but does not say it is SMALL §5's construction.
2. **The title and opening oversell the link.** "one way out" and "an anti-diagonal change … produces a second debt two
   that pays" read as if the sterile p+16 faces lead to the exit. In fact §2 decouples them: the tie
   `sb≡U²−1 mod n` is bought by varying p. §0 and the last paragraph do say this honestly, so this is a form issue only.
3. **The integer-family congruence sentence is trivial and easily misread.** "No fixed finite congruence menu missing
   the unit-square class covers this family" follows directly from hitting 1 mod M. The family has unbounded depth j
   and varying a and s, so it is not a polynomial identity, and there is no tension with the Mordell/Schinzel
   obstruction. Its members are mostly composite, and ES for them is not at issue. This needs scoping.
4. **Why 17?** I first suspected A=17q was gratuitous. It is not: for arbitrary M with 17|M, p≡1 mod M forces 17|p+16.
   Fixing `17∥p+16` uniformly is therefore needed. The note never says this; one sentence would save every reader the
   detour. The same holds for 27 (`3|p+A` is forced).
5. **The lock is astronomically ineffective.** At a=1, j=2, CHARGE §3 (2) needs p ≳ 10⁷⁰. Data show X sterile already
   at small primes (5/5 prime values of (3), and 4/6 planted primes). The second fact means the locked debt two is
   genuinely asymptotic. That is consistent with the note, which says "ineffective here".
6. **Falsifier screens.** F1 is correct (`m²+4²` with m odd is a primitive sum of two squares, so no direct label
   exists at odd squares). F2–F4 are adequate.

## 4. Required fixes (by location)

1. **§0 Label / §2 Preparation / §4 Small r.** Cite SEEDS §§2,5 explicitly. The direct q-face sterility at the least
   nonresidue and the two-class small-prime deletion are adapted from there. State what is new: q|p+16 (so the
   complementary face is shut too), the large-r count over all composite r, and all faces at once.
2. **§2 Theorem, third bullet.** Say that the planted exit is SMALL §5's "every depth" construction at `G=1` with
   general a, with coprimality supplied by a instead of `210|G`.
3. **§0 Label.** Add SMALL §5 (used in §1 "sterile by SMALL §5" and in §4) and the two-divisor criterion
   (CHARGE §3 / SCARCITY §1) to the dependencies of §1 and §§2–4. Note that §3 is at SEEDS-sketch level.
4. **§1 "Equivalently…".** Change "by any integer sum of two squares" to "by any other representation of the same
   integer `(M²−p)/4` as `N′²+h′²`".
5. **§1 heading "A second two, not paid at X".** Change it to "…not paid by the `R|C²` test at X". At integers no
   sterility is claimed, and at primes it is §2's lock.
6. **§1, after (1).** State `m<L/4`, hence `a=⌊U/L⌋`, and `J=(U,L)=1`. Both are needed to invoke SMALL (9)/(10).
   Mark "Assume p≡1 mod 8" as automatic from λ,μ odd.
7. **§1 last paragraph.** Scope the congruence-menu sentence as the trivial consequence of hitting 1 mod M. Say it has
   no bearing on polynomial-identity obstructions (unbounded depth) and makes no claim about prime values.
8. **§2 Preparation.** Add one sentence: 17 and 27 enter because p≡1 mod M forces `17|p+16` when 17|M, and `3|p+A`.
9. **§2 Theorem, second bullet.** Move "(3 does not divide p+16)" to where it is used, namely `λ=(r+1)/4>1` for
   SMALL §5. It is not about directness.
10. **Triage.** Change "Type II complementary faces" to "complementary faces (completions of any type, SMALL §1)". The
    theorem is stronger than the triage wording.
11. **Add a worked example.** Use `a=1,j=2,s=2 → p=26359841` (prime, not hard): sterile x, pλ, X and the explicit (2).
    Optionally add a hard planted prime, e.g. `p=390644466129685321` at a=105, j=2.

## 5. Not checked

* An independent re-derivation of the semilinear sieve, the BV/Cauchy remainder step, and the fundamental-lemma
  constants. These were checked for consistency with SEEDS §4 only.
* The proof of CHARGE §3, and the proofs of SMALL §§2–4. These are cited and were previously reviewed (SMALL A–E, CHARGE
  A–E).
* The asymptotic lock regime (no toy can reach it).
* Priority beyond SEEDS, SMALL, CHARGE and REMDESC as named. In particular z84 BUDGET_MULTI, which SEEDS names as an
  overlap, was not opened.

**Triage:** METHOD-CX (all faces of `p+16`; overlap with SEEDS as above); §1 NULL (partial transfer). **STATUS delta:**
none.
