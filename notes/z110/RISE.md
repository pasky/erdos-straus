# RISE — the genus search Γ′: the weakest consequence of ES over U, and where construction stops

## 0. Checkpoint

```
Result: No constructive proof of ES and no decision. The note isolates one true ∀E₁ sentence Γ′ ("every n≡1 (4), n>1, has a proper factor or a genus certificate (G)") with U⊢ES ⇒ U⊢Γ′, shows that U⊬Γ′ is equivalent to a U-model with a prime ≡1 (4) missing (G), enlarges the all-squares target to every residue field with F^×=F²∪−F² (including formally real ones and an automorphism-twist shape), and records a bit-length PLS witnessing bound for all ∀E₁ theorems of U+DC.
Label: §1 PROVED (rel. Linnik's theorem and quadratic reciprocity in ℕ; flat exits in IOpen). §2 PROVED rel. z108 COMPLEX §§2–2.1 as quoted in z109 MODEL §5, z109 MODEL §§3,4,6 (K), z83 IE1_DECIDER §10, first-order completeness. §3 PROVED rel. z105 CLOSURE §§19–22. §4 Assessment with one CERTIFIED null (parity census, one engine). §5 Assessment.
Scope: Signed models of U. No U-model with the stated properties is constructed, no U-proof of Γ′ is given, and no complexity lower bound is claimed. §2 is a reformulation and enlargement of the existing nonsquare target, not a new barrier; §3 is a necessary condition only. Nothing about ES in ℕ.
Review: cross-model, data/z110/xreview/REVIEW_RISE.md (coverage per report).
Triage: TARGET (proposed refinement of the logic target, §2); §3 BARRIER-SCOPED; §4 NULL.
STATUS delta: §2 item 4, replace "a U-model with every unit square at one odd prime would refute IE₁ provability of ES" by "a U-model with a prime P≡1 (4) missing (G) would refute it; equivalently U⊬Γ′ (`notes/z110/RISE.md` §2). All-squares, or any residue field with F^×=F²∪−F², suffices." No other change.
```

Inputs at main `8167c131b`: `notes/z109/MODEL.md` §§1,3–6 (the data (G), the exclusion K, the decoder statement); `notes/z108/COMPLEX.md` §§2–2.1 (decoder computations, used only through MODEL §5); `notes/z105/CLOSURE.md` §§19–22 (flattening, (Sink), the `U+DC` remark); `notes/z83/IE1_DECIDER.md` §10 (U, conservation). Ordinary inputs: Linnik's theorem on the least prime in a progression, Dirichlet's theorem, Jacobi reciprocity with both supplements. No priority claim; §3 is the standard `T¹₂`/PLS pattern (compare the precedents listed in CLOSURE §19) read off the z105 normal form.

| Screen (`data/z58/screens`) | Application |
|---|---|
| F1 odd squares | Γ′ has a factor exit; Prop. 1.1(b) proves that a perfect square has **no** (G), so on squares only that exit is available. Nothing here derives a solution or a certificate from a square-blind step. |
| F2 numerator 8 | No solution of any numerator is produced; (G) uses the actual window `n+d=4tu`. No statement at 131, 241 or on the C-even line. |
| F3 composites | Γ′ exits on any proper factorization; no `(★)` claim at the listed composites. |
| F4 restricted primes | No restricted count is used. (G) holds at every nonsquare `n≡1 (4)` in ℕ, in particular at the 14 `(★)` zeros; that is not an ES statement. |

`FRONTIER` §4 preflight: items 1–3 as above; 4,8–10 a genus certificate is explicitly **not** a tied divisor (z108 PID: (G) without ES); 5–7,16 no averages; 18 this is the logic screen. Replay:

```
ulimit -v 3000000; timeout 900 uv run --offline --no-project python scripts/z110_rise_gamma.py 4000 4000    # data/z110/rise/gamma_lt4000.txt
ulimit -v 3000000; timeout 900 uv run --offline --no-project python scripts/z110_rise_parity.py 3000        # data/z110/rise/parity_lt3000.txt
```

## 1. The genus search

**(G) at n** (z109 MODEL §1): positive `d,t,u` and `r`, with `n,d` odd, `n+d=4tu`, `(d,t)=1` (a Bézout row), `r²≡−t (d)` (a quotient). All four are bounded by `n^C` for a fixed ordinary C in what follows (C≥ the exponent produced by the ES bound `2(n+1)^4` through the decoder, and ≥ the exponent in Prop. 1.1); the bounded statement is written `(G)_C`.

**Γ′:** for every `n>1`, `n≡1 (4)`: either `n=ab` with `1<a,b<n`, or `(G)_C` holds at n. This is a `∀E₁` sentence.

**Proposition 1.1 (ℕ).** (a) If `n≡1 (4)` and (G) holds at n then the Jacobi symbol `(t/n)=−1`. (b) Hence no perfect square has (G). (c) Every prime `p≡1 (4)` has `(G)_C`; so Γ′ is true.

*Proof.* (a) `d≡−n≡3 (4)`. Write `t=2^a t'`, `t'` odd. Since `t'∣n+d`, `(t'/d)=(d/t')(−1/t')=(−d/t')=(n/t')=(t'/n)`. If `a≥1` then `8∣n+d` and `(2/d)=(2/n)`. So `1=(−t/d)=−(2/n)^a(t'/n)=−(t/n)`; note `(n,t)=1` because a common divisor divides d. (b) follows. (c) Take a class `a mod 4p` with `a≡3 (4)` and a nonresidue mod p; by Linnik there is a prime `ℓ≡a`, `ℓ≪p^L`. Then `(−p/ℓ)=−(ℓ/p)=1`; let `ρ²≡−p (ℓ)`, `r≡ρ/2 (ℓ)`, `0<r<ℓ`, and replace r by `ℓ−r` if `p∣r`. Put `ℓ=4s−1`, `d=(p+4r²)/ℓ`, `t=ds−r²`, `u=1`. Then `4t=d(ℓ+1)−4r²=p+d`, d is odd, `(d,t)=(d,r²)=1` since a common prime would divide p, and `r²≡−t (d)`. ∎

Replay: all 968 nonsquares `n≡1 (4)` below 4000 have (G) with `d≤27`; the 31 squares have none with `d<4000`; every witness found has `(t/n)=−1`; the recipe of (c) verifies at the 269 primes.

**Proposition 1.2 (flat exits; IOpen).** For each ordinary odd prime ℓ, IOpen proves Γ′ on `{n≡1 (4) : n is a nonresidue mod ℓ}`, and on `n≡5 (8)`.
First split off the finitely many cases in which an ordinary prime `q≤ℓ` divides n (factor exit, or n is the numeral q). Otherwise, for `ℓ≡3 (4)` use the construction of (c) with this ℓ: `0<r<ℓ` depends only on `n mod ℓ`, and `(d,r)=1` because a common prime would be an ordinary prime `<ℓ` dividing n; the Bézout row for `(d,t)=(d,r²)` is obtained from `d mod r²`. For `ℓ≡1 (4)` take `t=ℓ` and an ordinary prime `d₀≡−n (4ℓ)` chosen by the class of n; then `(−ℓ/d₀)=−(d₀/ℓ)=−(n/ℓ)=1`, so `(d₀,ℓ,(n+d₀)/4ℓ,r₀)` is (G). For `n≡5 (8)`: `(d,t,u,r)=(3,2,(n+3)/8,1)`. Only divisions by ordinary numbers occur.
So the inputs on which Γ′ has content are the **infinite pseudosquares**: `n≡1 (8)` that are nonzero squares modulo every ordinary odd prime (if an ordinary prime divides `n>ℓ` the factor exit applies). There every component of a certificate is forced to carry nonstandard information: by (a) t is a Jacobi nonresidue of n.

## 2. Γ′ is the pivot of the nonsquare programme

**Theorem 2.1.** `U⊢ES ⇒ U⊢Γ′`, and `IE₁⊢Γ′ ⇔ IE₁⁻⊢Γ′ ⇔ U⊢Γ′`.
*Proof.* MODEL §5: in U, at odd `n>1`, `n≡1 (4)`, an ES answer yields a proper factor of n or (G) with `t∣x`, `d=4x−n`, by gcd exits and ring identities; the outputs are polynomially bounded in the ES bound. Γ′ is `∀E₁`, so z83 §10 applies. ∎

**Theorem 2.2.** The following are equivalent.
1. `U⊬Γ′`.
2. Some signed model of U has a prime `P≡1 (4)` at which `(G)_C` fails.

They follow from

3. some signed model R of U has a prime `P≡1 (4)` such that the field `F=R/PR` satisfies `F^×=F^{×2}∪−F^{×2}`,

and each of 1–3 implies `IE₁⊬ES`.
*Proof.* `1⇔2`: completeness; an element without proper factorization is irreducible, hence prime by Bézout (z80 `IE1_SPLIT` §7), and conversely. `3⇒2`: K (MODEL §§3,6) says that (G) at `n=P` makes both `t` and `−t` nonsquares modulo P, and t is a unit there; so under 3 there is no (G) at all, bounded or not. Last claim: Theorem 2.1. ∎

**What is gained.** `¬(G)_C` at P is a **universal** condition on P, so a countermodel has no `∀∃` obligation at P beyond U itself; all-squares is the special case `−1∈F²` of 3. The other case `−1∉F²` is not excluded by anything in the repository that I could find, and it behaves differently:

* If F is a Euclidean field (formally real with every element or its negative a square, for example real closed), then 3 holds, `P≡1` modulo every ordinary m is not excluded, and the z110 QUAD cyclotomic exclusion (`b237acdd2`, §§1–4) is vacuous at P: a formally real field receives no homomorphism from an order of a totally imaginary number field. Such a P is not a sum of two squares, and no nontrivial sum of four squares is divisible by P.
* **Twist (PROVED rel. MODEL §§4,6).** Let `(R,≤)⊨U`, σ a ring automorphism of R, `Q>0` a prime with `Q≡3 (4)` and `P:=−σ(Q)>0`. Then P is a prime, `P≡1 (4)`, and `−1` is a nonsquare modulo P. If moreover `R/QR` has exactly two squareclasses, then `ES(P)` fails in `(R,≤)`. Indeed σ fixes ℤ, so `P−1=−4σ((Q+1)/4)`; `PR=σ(QR)` and `R/PR≅R/QR`; U proves that `−1` is a nonsquare modulo a positive `Q≡3 (4)` (MODEL §4, binary step), a ring-theoretic statement about `R/QR`; with two squareclasses 3 holds. Such a model cannot satisfy Lagrange's four-square theorem (the order would be ring-definable and σ monotone). **No such R is constructed**; the statement only says which symmetry would suffice and which U-theorem (`every positive element is a sum of boundedly many squares`) would kill it.

So the three candidate shapes for the nonsquare route are: all-squares; Euclidean residue field; a prime `≡3 (4)` seen through an order-reversing automorphism. All are instances of 2, and Γ′ is exactly the sentence a constructive lane has to prove to close all of them at once.

## 3. A necessary condition in bit length

**Theorem 3.1.** Let `W(n,y)` be open with its polynomial bounds. If `U+DC⊢∀n∃y W(n,y)` (DC = all true universal sentences; in particular if `IE₁⊢∀n∃y W`), then the search problem "given n in binary, find y with `W(n,y)`" is in **PLS with respect to the bit length of n**. More precisely it reduces, by the identity on instances and a coordinate projection on solutions, to a fixed-dimensional (Sink) problem of CLOSURE §21.
*Proof.* CLOSURE §19 `(1)⇒(3)`, run over `DOR+DC` as in §22: there are an ordinary dimension k, a polynomial L, an update F and a cost c, piecewise affine in the registers with integer-polynomial coefficients in n, tests by signs of affine expressions and equalities `z_i z_j=z_k`, and a projection π, such that over ℤ every z in the box `|z_j|≤L(n)` with `c(n,F(n,z))≥c(n,z)` has `W(n,π(z))`. A state has `O(k log n)` bits; F and c are computed with a fixed number of arithmetic operations on such numbers; the cost is a nonnegative integer that F strictly decreases off the sinks. That is a PLS instance with neighbourhood `{F(z)}`, and its local optima are the sinks. ∎

**Corollary 3.2.** `IE₁⊢ES` would put the search for Erdős–Straus triples in PLS (binary input); `IE₁⊢Γ′` would put "a proper factor or a genus certificate", hence at primes `p≡1 (4)` a certified quadratic nonresidue, in PLS by a deterministic reduction.

**Limits.** No lower bound follows. Certified nonresidues are found in deterministic polynomial time under GRH (Prop. 1.1(c) with `ℓ≪log²p`), so 3.2 for Γ′ contradicts nothing believed. The magnitudes in U remain polynomial in n; 3.1 says only that the *verification structure* is polylogarithmic. I could not strengthen PLS to FP: an integer unit-neighbour minimum of a fixed-degree polynomial can be found in polynomial time in dimension ≤2 by the standard separator recursion with exact univariate minimization on rows (not written out here, not used), and I have neither an algorithm nor a hardness argument from dimension 3 on.

## 4. Constructive routes tried, and the exact step where each stops

A U-proof of ES or of Γ′ is a polynomial landscape `P_n(z)` (CLOSURE §24) every one of whose coordinate-unit local minima reads a witness. Global minima are free (the squared defect of the equation has them iff the statement is true); the whole content is the absence of spurious local minima. (Reviewer's correction to my first live note: the description of local minima as the tube `|∂_iP|≤½∂_i²P` is exact only at interior coordinates of separately quadratic energies; in general use the forward and backward differences.)

| route | test | where it stops |
|---|---|---|
| P. Parity/involution (Zagier type): find a finite set with an odd count whose second involution fixes ES solutions | exact census of unordered solutions `f=f_I+f_II` at the 46 primes `p≡1 (24)`, `p<3000` | all four parity patterns of `(f_I,f_II)` occur (14, 8, 14, 10 primes); no solution has two equal denominators, so the `S₃` action gives no fixed point; `R(p)` is even. CERTIFIED null (one engine). No odd invariant was found to anchor an involution. |
| R. Reduction with free roots (Legendre–Holzer, Minkowski in U as announced in z110 HOLZER `467966872`, not audited by me) | which moduli come with a root of `−n` or of a prescribed unit without a search | From `n=k²+j` the free roots modulo n are those of integers `a²−bn`; by K every divisor A of `n+B²` that comes with a square root modulo n is `≡1 (4)`. A conic `nx²+uy²=cz²` through a supplied point has the roots Legendre needs, but in the cases I worked out (ordinary u, base point with `z=1`) its z-values are values of ambiguous forms `[u₁,0,nu₂]` of discriminant `−4nu`, and at a pseudosquare n the required congruence `z≡−n (4u)` fails at a place of `2u` (product formula for the positive form `⟨u₁,u₂,1⟩`). Sketch only, not a theorem about all constructions: every one I tried needs a nonresidue as **input**. |
| S. Scan for the nonresidue t (or the window k) with a certified exit | — | "t is a square mod n" is certified by a root, "t is a nonresidue" by (G), but the last state of a scan certifies nothing false, so it is a valid stuck state. The dichotomy "root or (G)" for a given t is not known in U (it is two squareclasses plus the second genus). |
| D. Descent on n from a least failing prime (IE₁ has `LU₁`) | — | ES below P gives uncontrolled triples for other denominators; I found no implication from `ES(m)`, `m<P`, to (G) or ES at P. |

**Why Γ′ looks unprovable (Assessment).** In ℕ the second genus of discriminant `−4p`, `p≡1 (8)`, exists because `|Cl/Cl²|=|Cl[2]|` or by Dirichlet; `−1` is a square modulo p by Wilson, by counting, or by the Legendre–Zagier end-of-path argument on the principal cycle of reduced forms of discriminant p. The first two are counting principles; in the third, a walker started on the cycle of a non-principal class (class number `>1`, e.g. `p=229`) never meets a symmetric form, and the invariants available to an open validity predicate (`±Q` square mod p) are genus invariants, which do not separate the classes when there is one genus. This is the PPA/PPP-versus-PLS pattern. It is not a proof: the relativized separations do not apply to an interpreted ring.

## 5. Assessment and next step

* The constructive lane did not produce ES, Γ′, or even `−1∈F²` at primes `≡1 (4)` in U. I do not see a route that does not first construct a nonresidue, and every mechanism now available in U (Bézout, fixed-rank LLL, exact fixed-dimensional Minkowski, Legendre–Holzer) consumes roots without producing one at a new prime.
* The decision therefore sits on Theorem 2.2(2). Proposed order for a model lane: (i) decide whether U proves a bounded Pythagoras number (if yes, the twist is dead and the order is ring-definable; if no, the proof of failure is likely to exhibit the symmetry); (ii) decide whether a prime of a U-model can have a formally real residue field; (iii) all-squares as now.
* Retirement of routes P, R, S, D as constructive strategies is recommended unless a root-producing principle is proved in U. Feedback for QUAD: constraints derived from roots of unity do not touch case `−1∉F²` of 2.2(3).
