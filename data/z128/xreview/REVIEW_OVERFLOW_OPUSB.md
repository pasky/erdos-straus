# Hostile cross-lab review B of z128 OVERFLOW (Opus 5.5 on Astra)

Candidate: `notes/z128/OVERFLOW.md` at `b5f76135a`. The diff `752b47eba..b5f76135a` touches only this note: no scripts or data.
Reviewer: Opus 5.5 side agent `z128-roverflowb`, independent of the author and of other reviewers.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–6. The required fixes are scope and wording (STATUS delta, §0 definitions, two opaque §1/§4 sentences) and small inaccuracies that do no harm. **No CLAIMED ES proof:** the result is a capped relaxation at a varying window, and the note says so.

**Triage: RECORD qualifier.** Merge it into the existing §1B z127 RECORD sentence (LEAST §§5–8). Do not add a new row. The cross-lab review owed for RECORD is supplied by this report together with any sibling reviews.

## 1. What is claimed, restated

For large primes `p≡1 (8)` and any `N≥N₀` (N may depend on p), the note claims:
* a packet `4/p=1/x+1/y+1/z` with `k=4x−p≤p^{θ+ε}`, `den z=r²`, `(r,2p)=1` and `rad r|y`;
* `ω(r)≤N`, with all primes of r at most `(log p)^C`;
* `log(1+cap)≤(2θ+ε)log p/N+O((log log p)^C)`.

In the large-ℓ branch the construction runs as follows:
* `k=qS`, with q a negative prime in `[ℓ,p^{θ+ε/2}]`;
* S is a product of `≈Jn/1000` pool primes in `(X,2X]`;
* `F=b∏v_i | x`, `W=x/b`, `w=W∏v_i^{2d_i}≡−1 (k)`.

The small-ℓ branch uses z81 Cor. P. The new ingredient compared with LEAST §§5–8 is that W enters **once**, and not as a squarefree kernel raised to the common odd power T₁. This is possible because the `v_i²` generate the **full** square group `G_q×∏_{t|S}G_t`. The disjoint-order pools of §2 confine every prime-order obstruction to a single block plus q.

## 2. Line-by-line findings

### 2.1 Packet algebra and the old-coordinates claim (§6 and (2)): correct

* `y=px(1+w)/k` is an integer because `k|1+w`. The identity follows from `1/y+1/z=(1+w)/y=k/(px)`.
* `z=y/w=pb·((1+w)/k)/∏v_i^{2d_i}`. Each `v_i` divides W (since `v_i|x` and `v_i≠b`), so `v_i∤1+w`. Also `v_i∤pb`. Hence `den z=(∏v_i^{d_i})²` **exactly**, including when x is even, because `v₂(w)=v₂(x)=v₂(y)`.
* The large unknown primes of x appear in w with exactly their valuation in y, so there is no excess. The claim "W is spent once; large primes never enter the excess" holds.
* `rad r|y` because `v_i|x|y`. `r` is odd and prime to p.

**Replay** (`uv`, `ulimit -v 2000000`, under 90 s, scratch `mktemp -d`):
* At random primes `p∈[10⁴,10⁶]`, `p≡1 (8)`, I imposed the residue conditions that "below ℓ" supplies:
  * `(q/p)=−1`, `(b/p)=1`, `b≡1 (4)`, `(b/q)=−(−1/q)`;
  * `t≡3 (4)`, `(p/t)=1`, `(t/b)=−1`, `qS≡3 (4)`, `b|x`.
* I then took the odd primes of W as the list and found exponents by BFS in `⟨v²⟩ mod k`.
* Results: 664 configurations, 510 exact `Fraction` packets, 0 failures of `den z=r²`, `rad r|y` or `(r,2p)=1`.

This tests the algebra and signs only, not the asymptotics.

### 2.2 Pointwise signs (§4 (5) and §6): correct

I derived every sign by hand:
* **At q.** `(x/q)=(p/q)=(q/p)=−1`, so `(W/q)=(x/q)(b/q)=(−1/q)` by (4). Hence `−1/W` is a square mod q.
* **At `t|S`.** `(x/t)=(p/t)=(t/p)=1` since `t<ℓ`. `(b/t)=(t/b)=−1` since `b≡1 (4)`. So `(W/t)=−1`, and `(−1/t)=−1` gives a square.
* **η-coset.** `η(−p/q)=(b/p)(q/b)=(b/q)` since `b<ℓ` and `b≡1 (4)`. Also `qS≡3 (4)` forces `(−1)^{ω(S)}=−q mod 4=−(−1/q)=(b/q)`. The parity choice therefore **automatically** gives the correct η-coset, so (5) is never sign-obstructed.
* **Replay:** 0 sign failures and 0 parity failures over the 664 configurations.

### 2.3 §2 disjoint order blocks: correct, given z85 D and the z85 §3 Gallagher input

**Family membership.**
* `de`, with e an odd squarefree product of primes `≤M`, is in z85's 𝒟: it is squarefree because the letters exceed `Z/2>M`, it is `X^δ`-smooth, and it lies in `[X^{.5+δ},X^{.5+2δ}]` because e is bounded.
* `d↦de` is injective, so Prop. D's absolute sum covers each e. There are `2^{π(M)}=O_M(1)` values of e.

**Inclusion–exclusion error.**
* The Gallagher error is a sum over all primitive characters of conductor `≤4T`, independent of `d,e`. This gives `O(e^{−c/δ})X/φ(de)` per modulus.
* Summing over e with weight `1/φ(e)` gives `∏(1+1/(s−1))≍log M`. The error relative to `V≍1/log M` is therefore `e^{−c/δ}log²M`, as claimed. With `M=δ^{−40}` this is small for small δ.

**Exceptional character.**
* Conductors whose odd part has only primes `≤M` are finitely many fixed characters, so they are not exceptional for large X.
* Otherwise, omitting one alphabet prime suffices, or no omission is needed when the conductor cannot divide `4de`. This is correct.

**Deletions.** I checked each cost by Brun–Titchmarsh at `4ds` and Mertens:
* alphabet primes in a: `o(1)`;
* harmonic weight above `M^{−1/3}`: `O(M^{−2/3})`;
* earlier a's: `O(JM^{−1/3})`.

All three must be small compared with `V≍1/log M`. With `J≍δ^{−3}`-scale constants and `M=δ^{−40}`, `JM^{−1/3}log M≈10^{−45}` at `δ=10^{−6}`.

**Pool size.** The pool has at least `X^{.5+1.5δ−(.5+1.5δ)/C₁+o(1)}≥X^{.5+δ}` primes. The cross-pool coprimality of `(t−1)/2=d·a_j` holds: alphabets are disjoint, a avoids all alphabets, and the a's are coprime by sequential avoidance. `log H≪(log X)^{100/δ}`.

### 2.4 §3 selection of q, b and the list: correct

**Thin-bad count.**
* `K≤2P^i i!X^{.02i}/|pop|^i≤(C₂iX^{.02}log P)^i`, with `P^i≥(2L)²`.
* For `i≥2`, `i log(…)≤4log(2L)(.02+4/A)log X/log P≪.1 log L`, since `log P≥B log X`.
* For `i=1`, `X^{.02}log P≪(X/2)^{.1}`.

**q-discards.**
* Conductors `≤Q²` divisible by q cost `O(Q^{.2})`. In fact each conductor has at most **one** prime in `(Q,2Q]`, not two, which is harmless.
* The q-discards do not depend on p. The diameter discard costs `O(Q/U³)` after Markov over lists.
* The reciprocal mass from dyads with `Q≥ℓ/2` is `O(1/log²ℓ)=o(1)`.

**Burgess–Mertens without a lower cutoff.** `log((1/4+ξ)/(θ+ε/2))<1/2` exactly when `ξ<√e·ε/2`. Numerically it is 0.49968 at ε=.01. This is the LEAST §2/BANK argument and is correct.

**Choice of b (4).**
* The quadratic character mod q and its χ₄ twist have conductors `q,4q`, which are covered by the q-discard. This gives density 1/4.
* Pool-bad b are negligible: `O(L^{1−γ})` against `L/log L`, with `X^B/2≥X^{100/γ}`.

**List admissibility.** For each h:
* bad conductors number `(bY^h)^{1−γ}`;
* each costs `(C₂n log Y/Y)^h`;
* `b≤Y^{γ/100}` and `n log Y≤Y^{γ/4}` then give a sum of `o(1)`. All conductors are `≤exp(U³)`.

**Collision and diameter.** `Σ_qC_q=O(QI+RI²)` with `I≥Q`. The image is `≥Q/(RU³)`. The difference bound `O(RU)` is actually `o(RU)`, which is harmless.

**Ranges.** All b, v and t lie below `U^{AE}≤(log p)^{AE}<ℓ`, as required.

### 2.5 §4 common conditioning: correct

* For `ψ≠1,η` mod F, ψ and ψη are both nonprincipal. Their inducers have conductor b, a product of v's, or b times a product of v's. All of these are excluded from pool-bad by (4) and by admissibility, with the conductor lower bound `X^{100/γ}` holding.
* Restricted means are `≤4X^{−ρ}`. I re-derived the z85 §4 permutation bound `≤Σ_i k^i(4X^{−ρ})^{k−i}N^{−i/2}≤X^{−ρk/2}`; it is valid even when `ψ^c` is principal.
* With one block dropped, `ρ(J−1)m/2≥3(B+nE)` (checked numerically). Inversion then gives relative error `≤F^{−2}`, and the marginal of each single block is `≤(1+o(1))` times its unconditioned law. η-coset consistency follows from 2.2.

### 2.6 §5 joint generation: correct

**Reduction to one block.** A proper subgroup is detected by a character of prime order r. `r|(t−1)/2` holds for t in at most one pool, so support is confined to one block plus q.

**Union bound.** `P(adm∧fail)=E_list[1_adm P_{S|list}(…)]≤2E_list E_{block j}[…]`, after which `1_adm` is dropped. This is valid, but the order of operations should be written out (fix R5).

**Good block.** Thin-bad conductors number `(2X)^{.1h}`, and each has occurrence probability `(3(m+1)/X^{.5+γ})^h`, so the total is `o(1)`. Conductors involving q satisfy `2Q(2X)^{m+1}≤Q²`.

**Annihilation probability.**
* `(1/r+X^{−.01})^n≤r^{−.9n}` for `2≤r≤X^{.005}`, using `1+X^{−.005}≤2^{.1}`.
* There are `≤r^{m+2}` characters per block (cyclic components, `m_j≤m+1`, plus q).
* Large r: at most `2X·(2X)^{m+2}(2X^{−.005})^n=o(1)` once `n≥N₀≈10³`.
* q alone: one character per prime `r|(q−1)/2`, with `O(U)` large primes, cost `o(1)`.
* Choosing `N₀` after J, so that `(2J+1)Σr^{m+2−.9n}<1/10`, is a legitimate choice of absolute constants.

**r-rank.** For `r|a_j` the rank is `m_j+1≤n`, so generation is not obstructed by rank. This is the point of `m=⌈n/1000⌉`.

### 2.7 §6 digits and the promised exponent: correct, with the loss accounted for

* **Diameter.** The cube image Σ is symmetric and generates `G_q`. Disjoint balls give diameter `≤3|G_q|/|Σ|≤3RU³`; the note says 6, which is harmless. This gives `B₀≈6R²U³`.
* **Schreier generators.** `c(g)+e_i−c(gv_i²)` generates the kernel because `c(1)=0`. By (6) their images cover the S-part. At most `log₂S` of them are kept, with coefficients mod H since the exponent of `∏G_t` divides H.
* **Box.** The box is `B₁=B₀+(2B₀+1)H log S/log 2`, and translating it keeps coverage.
* **Exponent.** `log(1+2B₁)≤2U/n+O(log U)+O((log X)^{100/δ})`.
  * If `n=N`, then `U≤(θ+ε/2)log p` gives `(2θ+ε)log p/N`.
  * If `n=⌊U/D³⌋`, the main term is `O(D³)` and is absorbed.
  * `log S≪Jn A log U/1000=o(U)`, so `k≤p^{θ+ε}`.

  **The promised exponent is met.**
* **Where the factor 2 comes from.** It is the radius-times-diameter `R²`. §7's pigeonhole floor `(1+max d)^n≥(q−1)/2` shows this full-coverage method cannot beat `θ log p/N`. So 2θ is within a factor 2 of the method's own floor. This is worth one sentence in the note (optional).

### 2.8 Small-ℓ branch: correct

* z81 Cor. P applies at `p≡1 (8)` with `s=ℓ` an odd prime nonresidue. It gives root a power of ℓ, `e≤13(q'−1)/4=O(ℓ^L)` and `k=m≤q'Φ₆(ℓ)≪ℓ^{L+2}`.
* The note's `O(ℓ^{L+12})` is a valid but unexplained over-bound (fix R4).
* With `ℓ≤(log p)^{AE+2}`, all of (1) holds after increasing C.

### 2.9 Screens and comparisons

* **F1 replay.** At odd squares `m²` (`m<200`, coprime `k<1500`, `k≡3 (4)`), every prime of x has Jacobi symbol `(l/k)=+1`: 67,427 prime checks, 0 violations. The F1 claim holds.
* **The 2521 example (§7).** The divisors of `2521·3·211` are `{1,2,3,4,6}` mod 11, disjoint from their negatives. Replayed.
* **Comparisons.** The z120 P, BANK and LEAST §8 comparisons in §1 agree with those notes' §0s.
* **Not in the note: BANK subsumption.** At `N≍√(log p/log log p)`, OVERFLOW reproduces BANK's packet trade (`ω(r)≍√(L/log L)`, log-cap `≍√(L log L)`, polylog support), though not BANK's full-unit conclusion. The genuinely new point is the regime `N≍log p/(log log p)^3`: it gives **both** LEAST's polylog log-cap **and** polylog root support, in the Burgess window. STATUS should say exactly this.
* **Not checked:** the z116 REMDESC §22.4 characterisation in §7.

## 3. Required fixes (by location)

* **R1 (§0 STATUS delta).** "their count to N≥N₀" reads as a requirement and "the same shift bound with …" reads as the same cap. Suggested replacement:

  > (z128) Moreover, for every N≥N₀ (N may depend on p), one such packet has ≤N root primes, all ≤(log p)^C, with log(1+cap) ≤ (2θ+ε)log p/N + O((log log p)^C); at N≍log p/(log log p)³ this keeps the polylog log-cap with polylog root support (BANK's √-trade is the case N≍√(log p/log log p)). `notes/z128/OVERFLOW.md` §§1–6, rel. z85 D, §3 Gallagher input, §4 bounds, primitive large sieve, PNT, BT, Burgess, Mertens, reciprocity, z81 P; no GRH, no effective onset, no cap-only gain.

  Merge this into the existing z127 RECORD sentence; it is not a new row.
* **R2 (§0 Result / (1)).** Point to z85 CAP §0 for "linked packet" and "overdraw", or define them through (1). Say "at most N".
* **R3 (§1, last paragraph; §4, last sentence).** Rewrite or delete "Conditioning on the prescribed digit … almost nothing to that marginal. A short set of relations at q can now be spent on S" and "We do not condition the list itself on a uniform unweighted count of successes." As written they cannot be checked.
* **R4 (§6, small ℓ).** Replace `O(ℓ^{L+12})` with `≪ℓ^{L+2}` (`m≤q'Φ₆(ℓ)`, z81 Lemma I / Cor. P), or explain the 12.
* **R5 (§5, second paragraph).** Write the order of the experiment and the union bound explicitly:
  1. the list (unconditioned) and admissibility;
  2. S given the list, conditioned on (5);
  3. `P(adm∧fail)≤2E_{list}E_{block}`, with `1_adm` dropped after the majorization;
  4. the diameter and admissibility failures added.
* **R6 (§2, cosmetic).** H is used as a common multiple; call it that rather than the "lcm". In the Gallagher step, state that the primitive-error sum is uniform in `d,e`, and give the weight `∏(1+1/(s−1))≍log M`.
* **R7 (§3, cosmetic).** "At most two such large divisors per conductor" should be "at most one". The off-diagonal log-size `O(RU)` is in fact `o(RU)`.

**Optional:**
* State the q-form `log(1+cap)≤2log q/N+O(…)`.
* Note that §7's floor shows 2θ is within a factor 2 of what full coverage can give.

## 4. Coverage and what was not checked

**Checked by hand, line by line:**
* §§1–6, including all sign and valuation claims;
* the constants chain `δ→(γ,ρ,B,E,J,M,A)→C,N₀→p`;
* the thin-bad and pool-bad counts, the inclusion–exclusion and deletion costs, the without-replacement bound, the Schreier/diameter/box bookkeeping, and the exponent `2U/n`;
* the interface with z81 Cor. P;
* the comparisons with LEAST §§5–8, BANK §0–2 and z120 P;
* the F1 screen.

**Toy computation** (algebra only): 664 configurations and 510 exact packets; the F1 check of 67,427 primes; the 2521 residues. Small constant inequalities were checked numerically.

**Not checked:**
* the internals of z85 Prop. D (dispersion, Weil) and of the Gallagher (G0)/(G1) inputs; I used them as stated in z85 §§1–3 and H4 §5;
* Burgess;
* z116 REMDESC §22.4;
* external priority;
* any numerical onset;
* whether N₀ or the onset in p is effective (the note claims neither);
* any asymptotic estimate by numerics. The toys impose the "below ℓ" residue conditions directly and use the primes of W as the list. They do not test (6) generation by random small lists, which fails at toy sizes as expected.
