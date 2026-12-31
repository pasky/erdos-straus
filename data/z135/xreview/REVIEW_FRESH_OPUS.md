# Hostile cross-lab review: z135 FRESH (`notes/z135/FRESH.md` at `642ed233b`)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show 642ed233b:notes/z135/FRESH.md`; the diff
`f5a0ead89..642ed233b` touches only this note (no scripts or data were committed).

**Verdict: ACCEPT-WITH-FIXES (minor; no fix changes a statement).** Triage BARRIER-SCOPED is right; STATUS delta none is right.
No CLAIMED proof of ES and no major flaw.

## 1. What I checked, line by line (hand proofs)

* **(1)–(3).** `Ak−bX=B` is immediate. (2): `1/X+b/(CX)=4A/(Ap+B)` and `4/p−4A/(Ap+B)=4B/(p(Ap+B))=4/(p(ph+1))` when `A=hB`;
  integrality needs `b|Ap+B` and `ph≡3 mod 4`, which holds because the six Mordell classes are `≡1 mod 8`. (3): the
  reciprocal sum is `(p+k)/(pEαβ)=4/p` because `X=Eα(ck−α)` follows from (1). ✓
* **§1.** `T|XY`, `T|X+Y` (using `p∤T`), `h≡3 mod 4`, `T|X²`, `T≡−4X² mod k`, `T(hk−1)=4X²`: all ✓. The sign `χ(T)=−1`:
  `n|g`, `χ(gn)=χ(g/n)=χ(xy)`, odd `r|xy` gives `χ(r)=(−h/r)=(r/h)` (reciprocity with `h≡3 mod 4`), `r=2` gives `h≡7 mod 8`,
  and `(xy/h)=(−x²/h)=−1` with `(x,h)=1`. ✓ L is integral (`4B²≡4b²X²`, `b²T≡−4b²X² mod k`). The four identities (4) were
  checked symbolically (sympy, all residuals 0). `Δ=0 ⇒ A=hB, T=4BX/b, Y=CX/b` ✓. `Δ>0, p∤b ⇒ Δ≥ℓ` ✓ (the case
  `p|4AB−L` is excluded by `p∤Δb²T`). (5) from `h,L≤hL=4A²+Δ` ✓.
* **§2.** Type II shape `X=Eαβ, α+β=ck`: this needs `k|α+β`, which holds because `(k,X)=(4X−p,X)=(p,X)=1`; the note only
  cites GEOM_LATTICE (fix F3). `Ecα≤2X/k`, `B≡bEα² mod k`, `X/k<(A+1)/b`, `bEα²≤4(A+1)²/b` (via `Eα²≤(Ecα)²`) ✓, hence
  (6) ⇒ (3) ✓. The reduced `α/c=B/A` is unique since `(α,c)|(α,α+β)=1` ✓.
* **Pointwise constants.** `p>1000H⁵ ⇒ k≥p/H−4>100H⁴`; RHS of (5) with `ℓ≥2` is `≤8H⁴+10H²+1<19H⁴`; RHS of (6) is
  `≤H+16H²`. ✓ δ-version: `k≥δp` forces `b>0` automatically (`b≤0` gives `k≤4H/C` or `k<0`) and `δp>1000(1+δ)H⁴` is far more
  than needed ✓. `B≠0, p∤B, p∤b, b<0⇒k<0` at these heights ✓.
* **Observation (simplification, not an error).** The pointwise classification does not need the character at all:
  `Δ≥1` already gives `k≤(1+4A²)(1+4B²)+8A|B|≤33H⁴<100H⁴`. Reciprocity is only needed for the ℓ-strength of (5) and for
  the sign facts in §4. The label "elementary §§1–3, including reciprocity" is still correct, just stronger than needed.
* **§3.** Type I: `4B=C` by reduction mod p ✓ (`|4B−C|≤5H<p`). Type II: `Qβ=pc+α` ⇔ the Type II identity ✓;
  `4Ap=CQ−F`, `Q|4Aα−Fc` ✓; bounds `Q≤9H·max`, `E·min≤3H`, `|16AEα²−F|≤144H³+5H`, `|4A−4FEc²|≤4H+180H³`, both `<Q`
  since `Q≥4000H³−5` ✓. (i)–(iii) displayed β values re-derived: in (iii), `4Aα−Fc=FcQ` gives `β=(F+C)c/(4A)=Bc/A` ✓.
* **§4 Theorem, exclusion.** `n=4(21p+1)−84p=4` ✓. Coefficients `A=21u,B=u,C=1739v`, `H≤1739R`,
  `1000·1739⁵/10²⁰≈0.16<1` so `p>1000H⁵` ✓. X: `b<0` impossible, (2) fails as `21≡1 mod 4`, (3) gives `α=1,c=21`,
  `1739vE=u(84E−1)`, hence `(84E−1)β=21p+1`, `E≤u` ✓. pX: (i) `1/21` not integral, (ii) `0<16AEα²` vs `F<4u≤16AEα²`, (iii)
  `β=c/21 ⇒ β|α ⇒ β=1,c=21 ⇒ α(84E−1)=21p+1`, `E=u/(21F)≤u` ✓. Residues: every divisor `d≤84R<P^.201` of
  `21p+1=2·37·47·(D/2)` is `2^a37^b47^c·(1 mod 84)` with `a,b,c≤1` (2∥D, `(D/2,J)=1`), so odd d lie in `{1,37,47,59} mod 84`
  (`1739≡59`), never 83 ✓. The rescaling corollary (height `≤R/1739` on each of `37D, 47D, 1739pD/4`) ✓.
* **§4 Theorem, item 1.** Replayed the note's Python block verbatim: all asserts pass. Every competitor class
  `−p(i+j) mod 4ij` is fixed by `p mod 4J²` since `4ij|4J²`, so the check transfers to the whole class (9) ✓ (worth saying,
  fix F4). Also `528|M`, `840|M`, `37²|M` (needed for `(D/2,37)=1`) ✓. ★ form `4·3·44·m−3−44=p` ✓ (coprime `3,44`).
  The fresh-max notion matches z102 RECORD §10 (inverse slope `x/n`, strict over earlier budgets, maximal at its budget);
  dropping the competitors' sign/p-unit conditions only enlarges the competitor set ✓. `4∤D` ⇒ unpaid ✓.
* **§5 sieve.** Sifting primes `l∈(47,P^.201)`, `l≢1 mod 84` (dimension 23/24, so the κ=1 product condition holds a
  fortiori by Mertens) ✓; `g(l)=1/(l−1)`; main term `V/φ(d)` with `V≍P/(log P)²` (`Σ_r 1/r≍1/log P`) ✓; moduli `Mrd≤2MP^.495`
  inside BV, each modulus from at most one `(r,d)` because r is the only prime factor `>47, ≡1 mod 84` ✓; `s=.415/.201≈2.065`,
  `f(s)=2e^γ log(s−1)/s≈0.11>0` ✓; `V(z)≫1/log P` ✓; `≤12` values of r per p ✓. Result `≫P/(log P)³` ✓. Supply count
  `(1739/126+o(1))r≈13.8r>p^.08`, `u≤83P^.08≤R` eventually ✓.
* **§6.** Replayed both rows for `t=0,1,2`: exact `4/p=1/X+1/Y+1/Z`, `L=1, Δ=11`, `0<T<p`, X,Y p-free, `X<Y`,
  `p+1=C²(1+bC/11)` and `p=121s²(1+(11s−2)s)−1` in row 4, residues 1 and 529 mod 840, `p/H⁵≈0.05`, `p/H⁴≈0.09`, `k/p→1` in
  row 4 ✓. Irreducibility: coefficient lists mod 13 and 19, the remainders of `z^{l²}−z` (`2,9,3,5,1` and `2,3,8,5`) and the
  Euclidean chains reproduce **exactly**; sympy also factors both as irreducible mod l and over ℚ ✓. Fixed-divisor argument ✓.
  **Extra:** `p(0)=2876161` and `p(0)=138256295209` are both prime (sympy), so each row has one unconditional instance; only
  infinitude needs Schinzel H (fix F5).

## 2. Stress tests (independent code, `mktemp -d`, <2 GB, each <45 s)

* Classification at `H≤3`, six Mordell primes `≈3·10⁵ > 1000·3⁵`: all 204 admissible X, complete divisor enumeration of
  completions vs prediction of (2)–(3): 0 mismatches (only 1 completion exists — weak but consistent). pX slots: none exist.
* Core lemmas at arbitrary height, 8 Mordell primes `2·10⁴–2.2·10⁴`, X near `p/4` and sampled across `(p/4,p)`, every
  representation with `C<25`: 4763 Type I (completion, representation) pairs, Δ≥0 always, every Δ>0 obeys `Δ≥ℓ` and (5);
  Type II (6)⇒(3) exercised only 3 times, 0 failures. Type II necessity rests mainly on the hand proof above.

**Not checked:** no census or sweep; no direct ES search at a prime of the class (9) (`M` has 42 digits); the BV/JR inputs
were checked as applications of the standard theorems, not reproved; the novelty of the §§1–3 classification against
Mordell/Elsholtz–Tao polynomial-family literature was not searched (the note claims no priority).

## 3. Debate and challenge

* **Is the barrier meaningful?** The trap primes all pay on ★, so the result says nothing about hard primes. It only rules
  out one uniform payment device ("pay by rescaling one slot of a fresh unpaid maximum by a small rational"). §0 says "at
  soluble primes" and "not a prescribed prime chosen in advance", so the scope is honest. BARRIER-SCOPED, one FRONTIER §6
  line at most (or merge with z132 ISLAND / z96 CONV rounding no-gos, which have the same root cause: small-height
  perturbations of a near miss are rigid).
* **Positive value.** §§1–3 are a clean, correct, elementary rigidity lemma: near `Ap/C` at height `H≪p^{1/5}` (or `p^{1/4}`
  at `k≫p`) only the two polynomial identities (2)–(3) pay, and §6 shows the exponents are sharp. As a pointwise test it is
  sound. It is also a negative for "small-coefficient affine charts": they can only reproduce the known parametric families.
* **Sharpest claim:** "no ES triple contains any `Du/v`, `pDu/v`, `u,v≤R`" — it survived every line check; the weakest
  spots are only presentational (F1, F3).

## 4. Required fixes (by location)

* **F1 (§4 proof, X case `b=0` and pX Type I):** "forces `84|v`" / "forces `4|v`" should finish the argument: "contradicting
  `v|D`, `4∤D`".
* **F2 (§2 pointwise / §0 Label):** optionally note that `Δ≥1` already suffices for the classification (no reciprocity).
* **F3 (§2, first line):** give the one-line reason `k|α+β`: `(k,X)=(p,X)=1`.
* **F4 (§4, after the Python block):** say that the check depends only on `p mod 4J²` (all `4ij|M`), so it holds for every
  p in (9).
* **F5 (§6):** record that `p(0)` is prime in both rows (unconditional single examples). Only infinitude, i.e. the
  sharpness of the exponent, is CONDITIONAL on Schinzel H.
* **F6 (§2, "gap of order √p"):** say that this is the Type I side; Type II is rigid up to `|B|≈k` by (6). Reword the unclear
  "does not substitute generation for positive factors of X".

Triage: **BARRIER-SCOPED** (agree). STATUS delta: none (agree).
