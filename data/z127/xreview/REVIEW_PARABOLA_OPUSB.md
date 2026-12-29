# REVIEW_PARABOLA_OPUSB — independent hostile review of `notes/z127/PARABOLA.md` at `b258956fb`

Reviewer: Claude Opus (cross-lab, the note is Astra-authored). Emphasis as requested: §§4–6 analytic and arithmetic
details, especially the prime program (§4.1) and the deterministic outputs (§4.2); §1 rule and §3 checked as inputs.
Diff `446540a69..b258956fb` touches only `notes/z127/PARABOLA.md` (208 lines added). There are no lane scripts or data.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error in §§1, 3, 4.1–4.2, 5 or 6. The main theorem of §4, an
existence/separation statement at constructed and soluble primes, follows from the stated inputs. All the fixes are about
form or transparency: the absolute constants are astronomically small and should be stated, notation is overloaded, and
two proof steps are compressed. **No CLAIMED proof or disproof of ES**, and no major flaw. Triage
**BARRIER-SCOPED / NULL (positive transfer)** agreed. **STATUS delta: none** agreed. A one-line FRONTIER §6 entry
("integer-slope / short-rational-slope Type I tests on a fixed small fan are not sufficient, even with every frame") is
appropriate at export.

## 1. What was checked, and how

### 1.1 Symbolic replay (sympy, exact rational simplification)
The following were all verified as identities in the free integers `q,Q,A,k,c,U,V`, with `p=qQ+4Akc`:
* every identity in (3) (`qt+Qs=4kVj`, `x+y=hj`, `4kxy=ph+1`, `Ux+V=hAt`, `Uy−V=hcs`, `Uj=At+cs`);
* `4kH²+s²=ND`, `qH+As=VN`, `d=D/s=s(4kx²+1)/N`, `4kx²+1=h(4kjx−p)`, `DQ−Ut=4kV(VQ+Uc)`, `det[[q,A],[−4kc,Q]]=p`;
* §5: `p=4kxj−Nt/s`, `A²t=(xj−Ac)s−qVj` and `(xj−Ac)(VQ+Uc)=Vj(xQ−c)+Acxt` (the second line of (9));
  the first line of (9), `t|VQj+c²s`, was checked by hand: `j(VQ+Uc)=VQj+c²s+Act`;
* §6: `q²D=4kNV²−8kAsV+s²`. The quadratic has discriminant `−16kq²s²`, its value at `As/N` is `s²q²/N`, and
  `disc R₀ = −16 s⁶ k q⁶ N² ≠ 0`.

### 1.2 Brute-force replay of the two-division rule (§1, (5))
I compared rule (5), implemented literally (guards, one integer solution `Q₀,c₀`, `M=4kH`, `T` and `J`, recover the frame,
positivity), with an exhaustive search over **all** positive frames `(Q,c)` of (1) for a payment of (2). Each payment
found was asserted to satisfy `4kxy=ph+1`, `x+y=hj`, `j>0`, `h≡3 (4)` and `(k/p)=−1`, and the Type I triple
`(kjx,kjy,pkxy)` was asserted to sum to `4/p`.
* Range: primes `5≤p<400` with `p≡1 (4)`; odd `q<12`; `A≤5` with `(q,A)=1`; `k≤15`; `V≤6`; every reduced `U` with
  `s>0`. That is **2,371,989 slope tests, of which 122 pay, with 0 mismatches** in the paying/non-paying decision, and the
  rule's frames always formed a subset of the brute-force frames.
* On the subrange `p<200, q<8, A≤3, k≤9, V≤4` the frame **sets** agree exactly (0 inequalities).
* All of the §1 side claims held throughout (the sign, `h≡3 mod 4` and the ES identity).

### 1.3 A toy replay of the §4.1/§4.2 planting
I used `k₀=43`, `N₀=181` and `h=251` (`h≡3 (8)`, `(−h/k₀)=−1`, so `(−k₀/h)=1`). Then `l₀=29201`, with
`3l₀≡−1 (N₀)` and `4k₀l₀²≡−1 (h)`, and four primes `l_i≡1 (N₀h)`. A prime p was found by CRT with `p≡1 (8)` and
`p≡−1/h` at `k₀` and at every `l`. For all 16 subsets the following were asserted and hold: (6), integrality in (7),
`4kAV−qU=1`, `Q,c>0`, `p=3Q+4k₀c`, `s=1`, `H=x`, `t=UQ−4kVc`, `VQ+Uc=ty`, and the ES identity. The result is
**16 distinct traces**. The additional §4.2 claims (`t<2Q`, and U is the least odd numerator with `t>0`) hold exactly when
`4k₀x²≲p`, as the proof says (`x≤X^.001`). In the toy they fail for the 8 largest x because the toy p is not large
relative to x. This is consistent with the note and is **not** a defect.

### 1.4 Root-count lemma of §6
I tested `ρ(ℓ^e)≤3ℓ^(e−⌈e/3⌉)` on 3000 random primitive near-degenerate cubics (`ℓ≤7`, `e≤6`). There were 0 violations
and the bound was attained (ratio 1.0). I also checked the Lagrange-interpolation argument by hand: four roots in distinct
classes mod `ℓ^f`, `f=⌈e/3⌉`, give denominators of valuation `≤3(f−1)<e`, so ℓ would divide every coefficient.

### 1.5 Hand checks, line by line
* **§1:**
  * The sign `(k/p)=−1` (Jacobi symbol from `4kx²+1=h(4kjx−p)`, reciprocity for the odd part, `h≡−p (8)` for the even
    part).
  * `p∤N`.
  * `(t,4k)=1` (Q is odd, and ℓ|k⇒ℓ∤Q).
  * `Δt=Mn`.
  * The "both representatives exceed M" bound `d<(4kH)²`.
  * Sufficiency: `(t,V)=1` via `t|D`, `(U,V)=1`.
  * `s|qN`: from `s|VN` and `g=(s,V)|q`, using `(s/g,V/g)=1`.
* **§3:**
  * Integrality in (7).
  * `c>0` (`q(x+y)<4kxy−1` for `k>q`).
  * `(−k/h)=−(−h/k)=−(k/p)`.
* **§4.1:**
  * Reciprocity gives `(k₀/p)=(−h/k₀)=−1` and `(−k₀/h)=+1`, so the root `4k₀l₀²≡−1 (h)` exists.
  * `3∤N₀` because `k₀>3`.
  * `ph+1≡4 (8)`, so `(ph+1)/4` is odd (F2 screen).
  * h is coprime to N₀, and l₀ and the `l_i` lie in disjoint classes (`3≢−1 mod N₀`).
  * The ranges `(b,2b]…(4b,5b]`, `(E,2E]` and `h≤b^C` are pairwise disjoint for large b, so all digits are units and
    compatible with the small square digits.
  * The six hard classes mod 840 are squares mod 3, 5 and 7 and are `1 mod 8`, so they are consistent with "square-unit
    digits through b".
  * `log L≤(1+o(1))b+(m+1)log 2E=(2+o(1))b`.
  * L is 8 times an odd squarefree number, as SEED Theorem D needs.
  * The Siegel–Walfisz modulus `N₀h≤b^(C+1)=(log E)^((C+1)/(2δ))` is a fixed power once δ is fixed. This is fine, and
    ineffective.
* **§4.2:**
  * The R row is exactly SEED (8) with `r=3`, `h=79>72`, and `q=R≡2hr−1=473 (4hr=948)`. `n≡2 (4)`, K is an integer
    (`79p+9≡0 mod 8`), and `K≈79X/(12b)` far exceeds SEED's explicit threshold `((R+1)r)⁴/h`. So the SEED §5
    no-completion conclusion applies verbatim (checked against SEED §5 at `b258956fb`).
  * w row: if `w|p+1` with `m=(p+1)/w` and `n=(w+1)/4`, then `4/p=1/(mn)+1/(pn)+1/(pmn)` (checked by hand). The MIN-sense
    "odd minimum one" interpretation was **not** checked.
  * §2's depth-three state: from (1,0,0,−p), with an f digit `2(p+2)/3` and then two g digits 2, the TILT (2) recurrences
    give `(d,x,y,z)=(4,3,(p+8)/3,2)` with `xy−dz=p`. This was checked by hand.
  * Double traces: SEED Theorem D (3) with `B=b`, `ε=1/2`. Its hypotheses (`L≤X^.001`, `a≡1 (4)`, L eight times
    squarefree) hold, and every kernel with `(K/p)=−1` exceeds b by the square digits. The error `X^.998` is
    `o(X^.999/log X)`.
* **§5:**
  * `k>b` at a payment, `A≤W` (since `B≥k`) and `q≤AW` (via `j>0` when `Q≤W`).
  * (8), including `U>V`, which needs `4kA−q>q+A`. This is true because `k>b>2W+1`.
  * Uniqueness of the class mod M: `Uj≡At (s)` with `(U,s)=1`, and `p≡4kxj−Nt/s` mod `4kxs=M`.
  * Range `k∈(X^.2,X^.8]`: `X^o(1)∑(1+X/k²)≪X^(.8+o(1))`, using `Y=exp(b^δ)=X^o(1)`.
  * `k>X^.8`: `c≪X/K` and `Q≪Wc` (from `y≥1`), `min(s,x)≤√H`, `xj>Ac⇒A(xQ−c)>qxc>0`, so both integers in (9) are
    nonzero. Each fixed letter together with t determines U, s and k, so the total is `X^o(1)(X/K)²√K≤X^(.8+o(1))`.
* **§6:**
  * Cost (10), via Brun–Titchmarsh at `lcm(L,M)≤X^.42`, the identity `φ(L)/φ(lcm)=φ(g)/φ(M)`, the factor `2/(ℓ−1)` at
    square digits and `M/φ(M)≤τ(M)`.
  * The four independent table expectations `O(1+ω(M)log b)`.
  * The sampling-without-replacement bound `(m/n)^j`, and the band expansion
    `(1+2b^(C″))^(log M/log E)≪k^ε`.
  * (11): the `τ³→∑_{d≤Z}τ(d)^99` grouping (at most 32 prime factors above `√Z`, at most 33 greedy blocks, then
    submultiplicativity), the size `R₀(V)≤Z^16` (which uses `s|qN≤5k⁴`, not `s≤4kAV`), the Euler products, and the final
    exponent `−1/4+(4+C)δ+2ε` with `W³≍b^(3/4)`.
* **Assembly:**
  * The candidates do not depend on the schedule. The expected excluded/acceptable ratio is `o(1)`, so some schedule has
    survivors. The deterministic `X^.8` and Theorem D losses are uniform in the schedule.
  * `Y>exp((log p)^(δ/2))` and `W≥(log p)^(1/4)` for `p∈(X,2X]`.

### 1.6 Not checked
* §2's realization claims beyond the depth-three state: SEAM/CROSS correspondence, the z₀ depth-five joining "exact three"
  (TILT (7)), and the "global minimum" alternatives.
* CROSS (7)–(9) identification.
* The MIN-sense meaning of ★ and "unrestricted odd minimum one".
* The upstream analytic inputs, which I took as stated: STEER §4 clean scales, SEED Theorem D's proof, Linnik,
  Siegel–Walfisz, Brun–Titchmarsh.
* Constants in §3's limiting-distribution argument beyond the sign algebra.
* No large-scale numeric replay of §4 is possible: it is an asymptotic existence statement.

## 2. Challenges and debate (resolved unless marked)

1. **Is "every test (2) with V≤Y" genuinely exhaustive?** Yes. Payments need `(k/p)=−1`, so `k>b`. All k up to `X/2`
   are covered: `(b,X^.2]` in §6, `(X^.2,X^.8]` and `(X^.8,X]` in §5. All frames are covered because the class mod M
   absorbs Q and c. All s are covered because `s|qN` is necessary. All t are covered because `t|D`. Both orderings are
   covered because only `min` bounds are used.
2. **Is "a single fan with exponentially many traces" consistent with the exclusion?** Yes. The planted payments have
   `V=(3x+1)/N₀≥E/O(b)=exp(b^(2δ))/O(b)≫Y=exp(b^δ)`. The gap between Y and E is engineered and honestly described ("not
   two bounds for the same slope").
3. **Could the averaging be circular**, with candidates chosen after the schedule? No. The candidates depend only on
   `(q,A,k,V,s,t)`. The schedule enters only through `gcd(M,L_*)` and the unit.
4. **Hidden dependence of δ.** The proof is valid, but `C` in (11) is about `3·2^99+1≈1.9·10^30` (the good-prime Euler
   factor is `1+3·2^99/ℓ`). This forces `δ<1/(4(4+C))≈10^(−31)` and so `κ=δ/2≈10^(−31)`. "Some absolute δ" is
   true, but it understates how weak the advertised denominator floor `exp((log p)^κ)` is. The trace count
   `exp(c(log p)^(1−2δ))` is, in contrast, almost `p^c`. **Fix F1.**
5. **Labels and scope.** PROVED, ineffective, with the listed inputs, is appropriate. The scope correctly states that these
   primes are soluble by construction (they have the w-★ hit and the planted Type I payments) and that this proves
   nothing about ES. It is not a selection theorem at an arbitrary prime. "Review: none" must be updated.
6. **§0 Result readability.** "On a specific depth-three prefix this tests the same fan as at a lone root-three inverse
   mark" and the jargon ("paying traces", "lone mark") are opaque to someone who reads only the note's §0. **Fix F5**
   (optional).

## 3. Required fixes (by location)

* **F1 (§4 Theorem, §6 end, §0):** state explicitly that `C=3·2^99+O(1)` in (11) (or "an absolute C of size about
  2^100"). State that any `δ<1/(4(4+C))` works, so κ is of order `10^(−31)`, and say so in §0 next to "some absolute κ".
  Optionally note that a sharper τ-moment would improve it.
* **F2 (notation, §§4.1, 6):**
  * C is used for three things: the Linnik exponent (`h≤b^C`), the divisor-moment exponent in (11), and the `C′,C″`
    sample constants. Rename, e.g. `C_L` and `C_τ`.
  * `R` is both the table prime and the cubic `R(v)`/`R₀`. Rename the polynomial P.
  * In §6, "a specified subset of j distinct primes" clashes with `j=AQ−qc`.
  * d is both `D/s` and the divisor variable in the τ-moment.
  * h is used for the generic ES multiplier, the planted h, and SEED's `h₀=79`.
  * B is both the frame entry and SEED's B=b.
* **F3 (§1 proof, "whence p|V, impossible by (2) and p∤q"):** spell out the contradiction. `p|s⇒p|V` (since `p∤N`).
  Then `s=4kAV−qU` gives `p|qU`, so `p|U`, contradicting `(U,V)=1`.
* **F4 (§4.1, "choose a residue at k₀ giving the sign and not 3"):** say that this excludes `h=3`. Then `h≡3 mod 2^e`
  with `2^e>N₀` and `h≠3` gives `h>N₀`.
* **F5 (§5, "Thus U>V"; §6 sampling):** add the one-line reasons. U>V uses `k>b>2W`. In §6, the subset probability must
  also cover subsets containing `l₀`, which costs at most a factor `2^j`.
* **F6 (§0 Review line):** record this review and the other one owed.

None of F1–F6 changes a result. F1 is the only substantive transparency fix.

## 4. Triage

BARRIER-SCOPED / NULL (positive transfer), as proposed. It is a scoped METHOD-CX against "short rational slope / integer
slope on a small fixed fan" Type I tests. It goes on one FRONTIER §6 line, merged with any existing CROSS integer-slope
line. STATUS delta: none.
