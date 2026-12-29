# Cross-lab hostile review of z126 UNROLL R2 (fdc4e0cea): Opus, review E

Reviewed: `git show fdc4e0cea:notes/z126/UNROLL.md` and `git diff efe487c08..fdc4e0cea` restricted to the lane files. Those
are the note (§0 R2 lines, new §§7–12) and `scripts/z126_unroll.py` (+18 lines: 2521 checks). No data files changed.
Reviewer: Claude Opus (author: Astra). Focus, as requested: R2 §§7–12. That means costs, sieve, exponents, the scope of the
partial payment, the §8 assembly and the §9 interfaces. §§1–6 were reviewed earlier (A, B). Here I assumed them, apart from
the identities R2 uses.

## Verdict: **ACCEPT-WITH-FIXES** (all fixes are labelling or framing; no mathematical error found)

* **No CLAIMED proof, no major flaw.** R2 says plainly that the exact test (14) is unpaid. §11's counting warning correctly
  shows that the frozen 401-prime construction cannot complete at almost all p. §12 says that its approximation has zero
  payment content.
* **Triage.** I agree with METHOD-CX / BARRIER-SCOPED for the note. For R2 specifically: METHOD-CX/NULL, i.e. a supply
  construction with no payment. **STATUS delta: none** is right.
* **What I verified.** Every elementary identity in §7 (by hand and numerically). Every finite R2 claim, with independent
  code. The exponent arithmetic of §§8, 10 and 12. The logic of the §9 → §10 → §11 interfaces at the level of a referee's
  sketch check.
* **What I did not verify.** The analytic estimates are standard-shaped but are not proved in full detail. In particular I
  did not check (16), the explicit-formula and hybrid bound, line by line beyond its structure. I did not check the GRH
  prime-ideal or Chebotarev error terms beyond their shape. These depend on the campaign's adopted Dedekind ERH input
  (reported Lean-checked, unrefereed; z99 `LIT_UPDATE.md` §1).

## 1. Coverage: what I checked and how

All runs used scratch `mktemp -d` (`/tmp/tmp.NwA4OlscWO`), one process, `ulimit -v` ≤ 1.5 GB, each run < 35 s.

**Author replay.** `git show fdc4e0cea:scripts/z126_unroll.py` passes in 33 s with a 36 MB RSS. It prints "2521: last
separating modulus 1189", 1330 walks at 753001, last separating moduli 421 and 475, and the 20521 and 2521 controls.

**Independent engines (mine, Python, no code shared with the author):**

1. **`cut.py`: 2521 component cut (§7 table, "same full cut as §3").** It enumerates all walks from (2), with `p/4<X<p`,
   coprime `a≤b`, `ab|4X²`, `F|a+b` and `max(a,b)≤2hX`. That gives **107 walks**. Exactly one has N=2: `(2173,3445,2)` with
   `(a,b,h)=(2809,3362,1)`. Against each of the other 106 walks it checks four things. First, the N's differ. Second, the
   six mod-p slot ratios are disjoint, with `X₊/X ≡ ρ` and ratio set `{ρ^±1,(1+ρ)^±1,(ρ/(1+ρ))^±1}`. Third, for each of
   the comparisons X:X, X:S, S:X and S:S separately, some modulus has disjoint residue sets over the full period. Fourth,
   there is some modulus with `S·N′/g` and `S′·N/g` disjoint. **No failure was found. The worst first separating modulus is
   1189**, matching the author.
2. **`pay.py`: nonpayment at 2521.** It enumerates all ES triples: least denominator x in `(p/4,3p/4]`, and all divisors of
   `(px)²` with the congruence. That gives **9 triples**, matching earlier reviews. The 11 walk terms `<2p²`
   (`2173 … 3727515`, identical to the author's list) and all adjacent sums `<2p²` hit **no** denominator of any triple.
3. **`chk.py`.**
   * **2521 transfers.** At walk indices 54, 30 and 26 (two-sided recurrence from the stated `(X₀,X₁)`), 159 divides
     both terms and 318 divides the sum. These are the **first** such indices from 0 upward. `(636, 28p, 2226p)` is an ES
     triple, so (8) II holds with `A,B=2,159`, `e=23`, `g=2`, `t=7`. The pair (2173, 4551) is `u(2u∓v)` with
     `(u,v)=(41,29)`, `p=2u²−v²`.
   * **753001 (≡361 mod 840, hard).**
     * The start t satisfies (1), and `4/p = 1/t + 1/(T−t) + 4/(p(p+1))`. So the rational denominator `p(p+1)/4` really
       is shared with (9).
     * `X=(p+11)/4` has `3|X`. With `d=3X`, `11 | 4d+1`, and the residuals `(pX+X²/d)/11` and `(pX+p²d)/11` are integers
       that give an exact ES triple.
     * `19 | 3p+2`, `g=4954`, and the triple `(2g·19, 3pg·19, 6pg)` is exact.
     * λ has order 20 in `𝔽₁₉[√2]`. On the walk `(648351,1036453,2)`, 19 divides `X₋₂` and `X₋₁`. On the tie, `19|X₉,X₁₀`.
   * **§7.1, (10).** At p = 2521, 20521 and 753001, for i < 200, `X_i+X_{i+1}` equals D times a square for even i, and D²
     times a square for odd i. For every prime `ℓ≡3 (4)` below 400 with `(p/ℓ)=(D/ℓ)=−1` (11, 10 and 13 primes
     respectively), ℓ divides both `X_i` and `X_{i+1}` at `i=(ℓ−1)/2`, and ℓ² divides their sum. For `ℓ<40`, ℓ² divides
     both terms at `i=ℓ(ℓ−1)/2`. **No failures.**
   * **§7.2 parity criterion.** Same three p, every `ℓ≡3 (8)` below 300 with `(p/ℓ)=−1`, full λ-order and `ℓ∤2upD`. The
     indices j with `ℓ|u_j`, computed by iterating `(u,v)→(3u+2v,4u+3v)`, form **one class mod (ℓ+1)/2**. Its parity is
     even **iff** `2(v+c)/c` is a square mod ℓ. **0 failures.**
   * **§8 Jacobi sign.** 2858 random instances at p=20521. In each, AB has an odd number of primes and C some primes, all
     with `(p/ℓ)=−1` and `ℓ≡3 (4)`, and `F=8ABC−p>0`. Every instance has `F≡7 (8)` and `(−2AB/F)=+1`.
   * **Exponents.**

     | check | value |
     |---|---|
     | all-error margin `.31+.15−399/802` | −0.0375 |
     | error-block margin `26/401−.05` | 0.0148 |
     | `P^{1/2}` exponent | 0.00125 |
     | §12 Brun–Titchmarsh fraction `8·.88/.25·log(.4225/.4175)` | 0.335 < .4 |
     | `1.5·.84−1.004` | 0.256 ≥ .25 |
     | `2·.84−1.001` | .679 |
     | summed Chebotarev error exponent | .516 < .6785 |
     | `Ω(R)` bound `.645/.0004` | 1612.5 |
     | `291/401−.69` | 0.0357 > 0 |

**Hand checks (line by line).**
* **§7.** The start: `F=3`, `J=N=2t²`, `S=4t²`, `T=2t²`. The interpretation-I denominator. The tie: `F=p+2`, `J=N=D`,
  `T=D`, `T−X=X`. The p-valuations of `N(N−1)` (1 versus 0, using `2t²−1≡1/8`). The legality of `(9,2,1)` from `p≡1 (12)`.
* **§7.1.** `C_{±1}=√D`. The recurrence and the invariant `C_i²+C_{i−1}²=2√D C_iC_{i−1}−p` (at i=1 it reads `D+1=2D−p`).
  Odd-i integrality. `z^ℓ=−z` from Frobenius negating both roots, so `z^{ℓ−1}=−1` at the odd index `(ℓ−1)/2`. The
  binomial lift `(−1+ℓw)^{ℓ^{b−1}}≡−1 (ℓ^b)`. An odd common multiple preserves −1.
* **§7.2.**
  * The exchange identities: `X_{2j}+X_{2j+1}=4u_j²` and `X_{2j+1}+X_{2j+2}=2(2u_j+v_j)²`. Their product equals `4·2·X²` and
    their sum equals `2F`.
  * Positivity for every j. The signs of `π_j` and `π̄_j` are preserved under multiplication by λ, so `u_j>0` and
    `|v_j|<√2u_j`.
  * Both prime ideals above p give the same walk (up to reflection).
  * `ℓ|u_j ⇔ λ^jα=±1`. `−1=λ^{(ℓ+1)/2}` is a square because `4∥ℓ+1`.
  * The (12) equivalence. For the converse, `β=(1+α)/s` has norm 1 and `β²=α`. The c-sign independence.
* **§7.3.** `e≡7 (8)` from `ℓ+2≡5` and `h≡3`. `ℓ∤h`. The reciprocity derivation of (11) for `h=b²+2`: `(h/ℓ)=−(−2/h)=−1`,
  `(p/ℓ)=−(−2/ℓ)=−1`, and `(D/ℓ)=(b²/h|ℓ)=−1`.
* **§8.**
  * (17) implies (13), and `d|A+2B`.
  * (14) is exactly F | A+2B for these letters and `g=C`, `e=F`.
  * The F window: `8ABC/p∈(e^Δ,e^{1.5Δ})`, so `pΔ<F<2pΔ`.
  * The Jacobi argument: `(ℓ/F)=(−F/ℓ)=(p/ℓ)=−1` by reciprocity with both ≡3 (4); 345 primes in AB; `(−2AB/d)=(u²/d)`.
  * The mod-3 trap and its avoidance: `F≡8−1≡1 (3)`.
  * The F2 screen: the denominators `(2ABC, pCAt, 2pCBt)`, the middle one odd.

## 2. Substance: main deductions and stress points

**§7 (elementary transfers): correct.** The statement "the second component always contains the tie" is a correct
re-entry by a retained rational interpretation-I denominator. That is a legal §3 move ("any one denominator … even a
rational one"). The (p+11)/4 re-entry is legal at every hard p.

**§7.1–7.2: correct, including all powers on the tie.** Exceptional lifting really is excluded: the lift is in an
unramified extension. On the norm walk, the "parities agree + `(ℓ+1)/4` pairwise coprime" CRT is exactly what is needed.
The claim is first powers only, which is correctly scoped.

**§7.3: correct, but its novelty is overstated by its label.** With `(ℓ,h)` fixed, the hit is the classical Type II
congruence `p ≡ −e (mod 4AB)`, `e|A+B`. At `(19,3)` this is `p≡145 (mod 152)`, a fixed modular identity, and 753001 is
in it. The note does say "a fixed-quotient congruence family … not a new covering theorem". However, §0's label "§7.3
infinitude … relative to Dedekind ERH" is misleading: **the infinitude of hard p admitting the key is unconditional.**
* Take `ℓ=19`, `h=3` (b=1).
* λ has order 20 mod 19. I checked this, and the order is independent of p.
* (11) follows from the two displayed tests, by the note's own reciprocity paragraph.
* Dirichlet then applies in `p≡12 (19)` intersected with the hard classes.

ERH is needed only for "positive lower density of eligible ℓ for each fixed h" (fix R1).

**§8 theorem: the statement is accurate as scoped. Its content is weaker than its wording suggests.** I could not break any
deduction. The decisive framing point is the following. By §§7.1–7.2, *every* prime ℓ in the Frobenius set divides an
adjacent pair on both walks: ℓ≡3 (8), (11), full λ-order, a common (12) value, and `(ℓ+1)/4` pairwise coprime. So the
statement "M takes all its prime factors from the tie and from the N=2 walk" is *equivalent* to building M from primes of
a fixed Chebotarev set (plus pairwise conditions). The walks contribute no constraint and no information beyond those
tests. They are a relabelling, and (11) is sufficient but not necessary for tie divisibility.

The note's "The passage to M is factor extraction" points at this, but neither §0 nor §8 says it. A reader of the R2
Result line could take the walks for a supply *mechanism* (fix R2). The "prescribed part of the payment" is the class
mod d, with `d≤p^.05` against `F≍p^.69`. Any construction can arrange that by a congruence on its letters. Its nontrivial
content is that it coexists with roughness of R, the narrow F window and the Frobenius set. The "prescribed u" is a
cosmetic freedom: only `A≡−2B (d)` matters for payment. These are stated correctly, but they should not be read as
progress on (14).

**§9 interfaces: consistent.** Here is where each requirement that §7.2/§8 imposes on the positions is enforced.

| requirement | where enforced | status |
|---|---|---|
| ℓ≡3 (8), (p/ℓ)=−1, single (12) value | §9 Frobenius class in E | ✓; E is Galois, since the conjugate radicands multiply to `8u²/p`, a square in `ℚ(ζ₈,√p)`; Frobenius fixes c |
| (D/ℓ)=−1 | §9 via `(m/ℓ)=(ℓ/m)` (`m≡1 (4)`), digits mod W squares, extra sign at m′ | ✓; `(2/ℓ)=−1` is used correctly |
| ℓ∤2upD | §9 omission | ✓ |
| no odd prime ≤K in ℓ+1; F prime to 2W | §9 digits (1, or last position y a square, `y≠−1`, `8y≠p`) | ✓; mod 3 and mod 5 by the hard classes (I checked F mod 5 for all six classes) |
| distinct primes, pairwise-coprime `(ℓ+1)/4` | §11 period interference, paid in (18) units | ✓ |
| full λ order | §11 Hooley in the nonsplit torus | ✓; I checked the central involution, the degree `2r(r−1)` and the 2-part `λ^{(ℓ+1)/2}=−1` |
| (17) mod d, F rough | §10 | ✓ |
| d not exceptional | `d∤p+1 ⇒ d∤m` | ✓ |

(15) feeds (18). The exceptional quadratic mean in (16) occurs exactly when `m′|l`. That holds by the ramification
argument: an intersection with `ℚ(ζ_l)` must ramify at every prime of m′. The sieve omits `w_*`, so (19) never meets that
case. Then `w_*` is handled: if m′ is prime, the multiplier is 0 or 2; otherwise there is an upper sieve omitting a second
prime. Both are correct.

**§10: no gap found at sketch level.** The all-error, error-block and "group by the four characters first" bookkeeping is
right. The pitfall it fixes is real: a mixed block with one error saves only `P^{1/2}`. The fix uses the actual principal
sums for H_j. That is legitimate, and H_j is independent of s, since no position prime divides ds. In the "otherwise"
bullet, the mixed blocks with principal characters must be bounded by re-expanding each actual sum as mean + error inside
the t-integral. That is what "only improve that saving" must mean, and it works: (decay) Δ for any mean, or the full
error product. It should be said (fix R4). Sieve level `p^.005` against `s≤p^.006`, with sieve parameter 12.5, and
`g(w)=1/(w−1)`: fine.

**§11: correct shape.** The orders of quantifiers are right: K, then T after W, then p large. The deletion costs are
correctly normalized by fixing ≤2 positions in (18). The B–T, GRH split-prime and norm cutoffs are consistent. The
counting warning is a correct elementary argument. Each M has `O(1)` labels, each label has `O(1)` rough divisors, and F
determines p. That gives `O(x/log^{401}x)` successes in `(x,2x]`.

**§12: correct.** I checked the disjointness of the intervals (`24ℓ>L`), `d|F` from `C≡−p/16`, and the density
`≥1/(4φ(V))` (the D-sign is automatic or independent, since `d∤m`). I checked every band cost against (21). Note that
`ℓ∤u` is automatic, since `ℓ>p^.84≫u`. The theorem is a pure approximation statement. The exact hit `T=0` is equivalent to
a factorization `3p+2=ℓ·k` with `k≡23 (mod 24)`, `ℓ∈[1.125Y,1.25Y]` in the Frobenius set. "Small nonnegative T" carries no
partial credit toward ES. The note says this in its closing paragraph.

## 3. Required fixes (by location)

* **R1. §0 "Label R2" and the §7.3 last paragraph.** Split the label. The infinitude of hard p paid by §7.3 is
  **unconditional**: `(ℓ,h)=(19,3)`, λ-order 20 checked, Dirichlet in `p≡145 (152)` intersected with the hard classes. The
  positive lower density of eligible ℓ for each h is CONDITIONAL on ERH, via §11. Also name the family explicitly in §7.3:
  it is the classical Type II congruence `p≡−e (mod 4AB)`, `e|A+B`, with `A,B=ℓ,2`. Walk visibility is not used.
* **R2. §0 "Result R2" and the §8 lead paragraph.** Add one sentence. By §§7.1–7.2, every prime satisfying the stated
  Frobenius and order tests (with pairwise `(ℓ+1)/4` coprime and a common (12) value) divides both walks at one index. So
  the R2 supply statements are Chebotarev-sieve statements about M built from such primes, and the walks add no constraint
  or information beyond these tests. Also say that the mod-d part of the payment is the trivial part (the choice of u is
  immaterial). The nontrivial content is its coexistence with the roughness of R and the F window.
* **R3. §0 "Label R2: EVIDENCE §7 finite addition, author Python".** This can become CERTIFIED with an independent check
  (this review §1: 107 walks, worst modulus 1189, 9 triples, no hit, the 159 indices first at 54/30/26). Update the §0
  Review line, which still says "R2 §§7–12: none yet".
* **R4. §10, "Otherwise" bullet.** State that the mixed blocks with principal characters are bounded by re-expanding their
  actual sums as mean + error inside the t-integral, and that m′∤s is in force there.
* **R5 (minor wording). §8 item 1, "the 2 in M may come from the sum, not the odd X's".** The tie terms
  `X_i=Dc_iC_{i−1}/2` need not be odd. Say instead: the factor 2 of M is supplied through `M²|` adjacent sums (`4|`sums);
  no claim is made about the X's.

None of these changes a theorem. R1 and R2 are required, because they affect how R2 would be read in a WAVES line. R3–R5
are recommended.

## 4. Not checked

* The full proof of (16): the Murty–Murty–Saradha-type induction reduction is structurally correct, with the class
  indicator equal to `(|⟨c⟩|/|C_G(c)|)·Ind(1_c)`. I did not check the explicit-formula constants and uniformity in t and l
  in detail.
* The linear-sieve and Brun–Titchmarsh constants beyond the stated forms.
* The upstream z99/z113 ERH adoption.
* Priority. These are routine Chebotarev/sieve constructions, so the priority stakes are low.
* §§1–6, except the identities R2 uses.
* The lifting claims at 20521 (reviews A and B).
* I did not reproduce the 753001 cut (review A did). I did reproduce the 2521 cut in full.

## Appendix: replay scripts (scratch only, not committed elsewhere)

`cut.py` (usage `python cut.py 2521 1300`; ~0.5 s): enumerate the walks via (2) with the minimum condition. For the N=2
walk against every other walk, check the N's differ, the six mod-p ratio sets are disjoint, the per-comparison residue
sets X:X, X:S, S:X, S:S over the full pair period mod m (`m=2..1300`) are disjoint, and the `S·N′/g` against `S′·N/g` sets
are disjoint. Report the worst first separating m.

`pay.py`: for all `x∈(p/4,3p/4]`, the divisors δ of `(px)²` with `δ≡−px (mod 4x−p)` give all ES triples. Intersect their
denominators with the walk terms and adjacent sums `<2p²`.
