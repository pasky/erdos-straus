# Hostile cross-model review: z126 DIAMOND (Astra) — Opus 5.5

Target: `notes/z126/DIAMOND.md` at `0524054c3` (diff `c284767f2..0524054c3`: note, `scripts/z126_diamond.{c,py}`).
Primary scope: §§1–4 (ordering, action identity and exclusion (1), the full-rectangle compression test and (2),
conserved product (3), flat strips (4), winding-three trichotomy, the 47881 and 1790401 controls). §5 is reviewed
separately; I add some replays of it as a bonus (§C below), without taking it over.

**Verdict: ACCEPT-WITH-FIXES** (§§1–4). No mathematical error found in any main deduction. There is no claimed proof of
ES, and no major flaw. The fixes are about labels, links, notation and proof density, not the theorems.
**Triage:** agree, NULL (structural) for §§1–4 and METHOD-CX for §5. STATUS delta: none.

## A. Line-by-line audit, §§1–4

**§1 strict Monge law: correct.** `h_j=E(i+1,j)−E(i,j)` satisfies `h_{j−1}+h_{j+1}=b_{j+1}h_j` with `b≥2`. We have
`h_0=K(a₁..a_{i+1})−K(a₁..a_i)>0` because continuants with digits ≥2 strictly increase, and `h_m<0` by reversal. The two
contradiction branches are right: forward, `h_{j+2}≥2h_{j+1}−h_j≥h_{j+1}≥0`; backward, symmetrically. So h strictly
decreases. The differences are odd (labels alternate parity with depth), which gives `q+q′−a−c≥2`.
*Wording:* "exactly one pair of consecutive rows across which its slope changes sign" should say "exactly one j with
`h_j>0>h_{j+1}`".

**§1 global flip law: correct.** `D(i+1,j)−D(i,j)=(a_{i+2}−2)E(i+1,j)+[H(i,j)−H(i,j+1)]>0`, from convexity plus Monge;
the j direction is symmetric. Thresholds are monotone, so the order is a valid shuffle. At the path point `(i,j)`:
* the last used H against the first unused V gives `E(i,j)≤E(i−1,j+1)`;
* the last used V against the first unused H gives `E(i,j)<E(i+1,j−1)`.

So the order is the minimum of every layer. This is the classical greedy for Monge arrays, and the note correctly makes
no priority claim. Ties on zeros are independent, as stated.

**§2 action identity: correct.** I re-derived it: on an f step, `t+(d+ty−z)/d′−(x+y)/d=S(d,d′)` reduces to `xy−dz=p`.
Start 0; at the end `x+y` equals the last two digits. The total equals the sum of all digits, i.e. twice the length.
The cost `S(a,q)+S(q,c)=(1/a+1/c)(q+P/q)` checks out, and so does (1): it is a strict decrease exactly on the open
interval between b and `P/b`. The replacement validity rests on TILT §3 (both selectors, either middle-step type, tape
exchange). The minimality argument (same winding, strictly shorter) is sound *relative to TILT/EISEN closure*.
*Challenge:* (1) is only meaningful under a hypothesis (global odd minimum `r>1`) that no known prime satisfies. At
`r=1` it is a true statement with little bite. The note does not overclaim this; §6 says so.

**§3 full-rectangle compression test: correct, both directions.** The cleanest check is that E is a rank-2 bilinear form:

    E_ij = (α_i, α′_i) diag(1,−p) (β_j, β′_j)ᵀ,

so every selected 2×2 minor is `−p·K(a_{i+2}..a_{i′})·K(b_{j+2}..b_{j′})`. This matches the note's `−pU_hV_k`. From
there:
* The unit-square law forces `λ_hλ_{h+1}U_h=t` and `μ_kμ_{k+1}V_k=1/t`. The far corner is independent of t because N
  and M are even.
* The half-digit lists L and H scale as `t` and `1/t`. A rational t exists iff every product `lh` is integral, by a
  valuation-by-valuation argument.
* The axes plus the unit-square law determine the interior, and closure follows by TILT §1.

The phrase "applying the straight recurrence to its row gap and then its column gap" is a thinner gloss than this, but
it is correct.

**(2) collapse to one: correct; necessity re-derived, sufficiency checked numerically.**
* *Necessity:* the far corner gives `uv=u′v′`. The new centre `q/W=e` is `4·(power)(power)−p≡3 (4)`, and it is
  t-invariant at odd/odd.
* *Sufficiency:* I followed the `v|S, u|T` and `X+Z≡0 (e)` steps. The parity case split (odd/odd; odd/even with
  halving t) is terse but agrees with the brute-force comparison in §B.
* *Symmetric remark:* for `G=rev F` the line `i+j=n` has `U₀=V₁` and `U₁=V₀`, by reversal invariance of continuants.
  Verified.

**(3) conserved product and one-turn criterion: correct.** `AB=1+pK(a₂..a_n)K(b₂..b_m)`; both factors are even (an odd
count of even digits), so 4J is integral. The product is preserved under compression: `λ_Nμ_M=1` at even indices.

For one-turn pairs I re-derived the criterion directly. A one-turn pair is equivalent to a factorisation `AB=1+4pvt`
with `A≡−1 (4v)` and `B≡−1 (4t)`. Then `A≡−1 (4·lcm(v,t))` because `AB≡1 (4vt)`. Positivity is automatic:
* `E(1,1)>0` because `a₁b₁>AB/(4vt)>p`;
* the terminal digits are `(B+1)/(2v)` and `(A+1)/(2t)`.

Minimising `lcm` gives `4J/s`, and `J/s | lcm(v,t)` since `gcd(v,t)|s`. Both directions hold.

**(4) flat strips: correct.** The entries are bilinear, `c=XY−p=−L`, closure gives `L=X/m+Y/n`, and `AB=1+nmp`. The
terminal digits are as stated.
* *n=m=2r, r odd:* `A,B≡1+2r (4r)`. The "multiply by the other corner" trick works, since `(2r−1)(2r+1)≡−1 (4r)`.
* *Reduction of (2) to `j|A, i|B`:* holds via `ST=p·ij+q`, `gcd(S,i)=gcd(T,j)=1`. The odd indices and `e≡3 (4)` follow.

**Winding-three trichotomy: correct (hand proof).**
* *(6,6):* divisors `≡11 (12)` exist iff some prime factor of 36p+1 is `2 (3)`. A prime `5 (12)` paired with the cofactor
  of its corner gives `11`.
* *(2,10):* I re-did the `(ℤ/20)^× ≅ ⟨3⟩×⟨11⟩` bag argument. The i-sum constraint, the exclusion of 13 by the actual 3,
  the exclusion of 11 via `3·3·11≡19`, and "−1 entry =17" are all right. The converse is right: in the two-3/two-17 case
  every i-sum-2 product is ≡9, never 19.
* *(4,8) and (8,4):* the terminal digit `1+2Y` is odd, so these are impossible. Verified.

**Controls: all re-verified by an independent script** (my own Miller–Rabin and trial division).
* *47881:* prime and `≡1 (840)`. `20p+1=3·7·31·1471` with corners 31 and 30891 (X=15, Y=3089, L=1546). `36p+1=727·2371`
  with X=121, Y=395, L=86. The Type I tuple `(1,4354,13,921)` satisfies `4Dabc=p(a+b)+c`.
* *1790401:* prime, `≡1 (12)`. `36p+1=47·173·7927`, corners `7927` and `8131=47·173`. Neither corner is divisible by 3
  or 5, and `47≡11 (12)`.

## B. Independent computations (scratch `mktemp -d`; scripts not committed)

| check | result |
|---|---|
| Random formal closed rectangles: 930 of them (shapes (2,2),(2,6),(6,2),(4,4),(2,10),(6,6),(4,8),(8,4); integer p≡1 (4), not necessarily prime; built by solving `αβ−pα′β′=1`) | unit-square law, Monge ≥2, D monotone in both indices, greedy flip order = sum of layer minima, and the action identity on 5 random shuffles each: **all pass** |
| (2) against the full §3 test with `[0,i,n]×[0,j,m]`, every interior cell | 184 positive / 10,366 negative, **0 disagreements**; every positive case rebuilds |
| §3 test on random even-length index subsets | 5,968 pass and all rebuild; 1,671 fail and none rebuild; 10,961 fail the corner condition. **0 disagreements**. Rebuild means: choose t by valuations, rescale, form the new digits, recompute the rectangle from TILT (1), check entrywise equality, corner 1, even digits |

## C. Bonus: §5 replays (outside primary scope)

* **Author pipeline:** reproduced byte-for-byte (C 11 s, Python 1.5 s): 98/84/140 hits, 1602/3965/0, min 17760.
* **Independent explicit-join verifier.** My own code builds the arms with all TILT §2 scalings, from both orientations,
  with tape exchange, for b=0,1,2:
  * depth ≥2 arms, with middle labels iterated over the full CRT class up to `p+ac`;
  * fresh depth-1 arms, any even `a<p`; for b=2 the bound `q≤(p+c)/2` comes from the smaller-intermediate argument,
    which I checked by hand: `(p−c)(p−c−4)≥0`.

  Each candidate is closed by TILT (3) and **actually verified**: rectangle rebuilt, positive, corner 1, terminal digits
  consistent. **The only outputs are the two orientations, length 15792.** This independently confirms closure.
* **Flat winding-3 words:** all five `(n,m)` enumerated directly from divisors of `1+nmp`. Only the `(6,6)` pair and its
  exchange exist.
* **Least-letter claim, without the ET list.** A one-turn pair has `f₁g₁, f₃g₃>p/4`, so its length is at least
  `2·7891+v+t`. A length ≤15792 would therefore force `v+t≤10`. Direct enumeration of that range gives a minimum of 29376.
  So "least-letter odd returns = the displayed pair" is certified *relative only to EXIT (11) for r≥5*. The 17760 pair
  is realised: powers `(2108,111,4922),(7383,74,3162)`.
* **ET enumerator logic:** a Python port of the C loops equals brute-force `4/p=1/x+1/y+1/z` at 18 primes, 13 to 1009.
  Direct one-turn pairs (J≤p²) equal the Type II tuples with `k|D` at 7 primes. This confirms the length formula
  `(k+D/k)(a+b+c)` and that the II target list contains every non-base one-turn entry.

## D. Required fixes (by location)

1. **§0 Label, for §5** (secondary scope, but it affects the label line): the §5 exclusions are exact finite
   computations, so the label should be **CERTIFIED** and not EVIDENCE. State the coverage:
   * single C engine for the ET list at p;
   * Opus replay of the pipeline;
   * independent explicit-join closure and flat/one-turn checks;
   * ET loop logic validated against brute force at small primes;
   * no independent engine for the 325-tuple list at p.
2. **F3 screen:** `[MIN](MIN.md)` does not exist at `0524054c3` or on the main HEAD. It lives on the lane branch
   `6e991fc9f`. Either land MIN together with DIAMOND, or drop/redirect the link.
3. **§3 proof notation:** the labels `X,Z,Y,D` and `S,T` collide with ET D, `diag(p,1)`, the §2 action S, and §4's flat
   X,Y. Rename them (e.g. `ℓ₁..ℓ₄`, `σ,τ`).
4. **§3 (2) sufficiency:** spell out the odd/even case. Show the half-digits after halving t and why `2e` divides both
   sums. As written it is hard to check by hand; it holds numerically (§B).
5. **§1 wording:** see the Monge line in §A. Also say explicitly that ties `D=0` lie on a strictly increasing chain.
6. **§4 "unconditional alternatives for hard primes":** reword to "for any p≡1 (12) admitting a flat winding-3 word".
   The statements are conditional on that word, not on minimality.
7. **§5 Replay:** "a preliminary unpruned C version gave identical lists" is not reproducible. Commit that version or
   drop the sentence.
8. **Review line:** update it to this review.

## E. Coverage pins: what was NOT checked

* EISEN §§5,6,8,10 realization and odd-sheet parity; SPLICE normalization; SWITCH no-wrap; TILT §§1–3 themselves
  (taken as inputs; I used formula (1), recurrence (2) and join (3) as given).
* EXIT §6 (11), used for r≥5 in §5.
* WINDSEMI (3) and SWITCH (1)/§§5–6. I did not check the claimed coverage of the I/II target lists and the source
  residues, nor the comparisons with EXIT §9.
* The 4545 / MIN claim in F3.
* "This specialization cannot pay at 3361" (end of §3).
* An independent engine for the 325 ET tuples at 62253361.
* Priority. The §1 ordering is classical Monge-greedy.
* No prime with r>1 is known, so (1) and the §3 consequences were never exercised on their intended hypothesis.
