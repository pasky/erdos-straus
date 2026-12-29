# Hostile cross-lab review (Opus, F) of z132 PUSH at `cf719fe83`

Reviewed: `git show cf719fe83:notes/z132/PUSH.md`. The new material is the diff `f4b35986b..cf719fe83`: the §0 Result/Label/Scope for §5 and the new §5 (5.1–5.3). §5 depends on §1 (Lemma, parametrization (3)), so I re-checked §1 line by line. §§2–3 matter only through the "alternative tail" (§5.1, last paragraph). For those I checked the interface, not the conditional THREE/MESH stack. No external priority check (as instructed).

## Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** is right. STATUS delta: none.

The mathematics of §5 is correct as far as I checked it: §5.1 line by line, §5.2–5.3 at careful-sketch level for the BV/moment steps. §1's Lemma is true, but its proof has a gap in one sub-case. It is repairable in one line and is not triggered by §§3,5 (R2). The serious problem is **significance and scope (R1)**: every prime in the populations constructed in §5.2 and §5.3 already has an **explicit elementary ordinary ES solution**. This is the WILD §2 exit, which PUSH §4 itself cites. §5.2–5.3 therefore describe sterile locked levels at primes where ES is already solved. Once that exit is excluded the constructed sets are **empty**, not merely "unclaimed". The §0 headline "At almost all hard primes a common gcd supplies (log p)^{log 2−o(1)} … debts" must say so. No CLAIMED proof. The parent was alerted mid-run about R1.

## 1. Line-by-line checks

### §1 Lemma and (3)
* (3): with `4hG=m+y²` and `m|ph+1`, `k=4Gd−p` is automatically an integer, and `kh=(m+y²)d−ph=1+dy²` holds identically. I checked the identities `k=(py²+4G)/m` and `k≡−p≡3 (4)`. The bound `k<p` follows from `m>y²` and `4G<p`. ✓
* The congruences `I: k|y²v−4Gaz²` and `II: k|v+az²` follow from `4x≡p`, `py²≡−4G (k)` and `(p,k)=1`. ✓ The I-equality case gives `dy²=4Fa²z²`, `F=ge²`, `e a z=ty`, `ea|(ty,4Gt²)`, hence `z≥W₁` (with `S(d/4)=t`, g squarefree). ✓ The large-a case uses `Fv²≤16C²G²W⁴/F`. The multiplier is **`Fvy²`**, not `Fv` as written. I and II are then as displayed, and `y′²|G` gives `z≥W₂`. ✓
* **Gap (R2).** The proof uses the single split "`v≥k/(2y²)` or `a≥k/(4GW²)`" for both types. It then bounds `Fa²z²y²≤4C²y⁶W²` in the II large-v branch. That is `<k` by (2) only if `y²≤4G²W²`. The condition holds when `W=W₂`, since then `y≤√G·W₂`. It can fail when `W=W₁<W₂`, e.g. `G=1, y=27, W₁=3`. **Repair:** in II, `k|v+az²` gives `v≥k/2` or `a≥k/(2W²)`. Then `Fa=x/v≤2C`, `Fa²z²y²≤4C²W²y²<k` by (2), and the rest is unchanged. Large a in II still implies `a≥k/(4GW²)`. With this repair the Lemma is proved as stated. §3 (`W=H`) and §5 (`W=y`) only use `W=W₂=y`.

### §5.1
* For hard p mod 840, `p≡1 (24)`, so `5p+1≡6 (24)`. For prime `m>3` this gives `6|d`, `4∤d`, and `d/6` odd. ✓
* `y=3a`, a odd: `y²≡9 (20)`, so `m+y²≡0 (20)`. `d≡1/m≡1 (5)`, so `5|1+dy²`, and `5k=1+dy²` holds. ✓
* `(G_y,y)=1`: a common prime ℓ divides `20G−y²=m`, forcing `ℓ=m>y`. ✓ Hence `W=W₂=y` (`W₁=∞`).
* (2): `C=(p+k)/(4k)<p/(2k)≤m/(2y²)` and `G<m/10`. The left side of (2) is `≤0.04m⁴y⁴+…`, and `k>py²/m`, so the ratio is `≤0.04m⁶/p`. This is `o(1)` for `m≤p^.124`. ✓
* The exhibited lift is `F=G, u=dy`, with `a=(dy,d)=d`, debt y and credit `x_y`. Every `y′=3a′` divides `d/2`, hence `x_y`. The k's increase with y. The "complete graph" and "end at 3" (`a=1`) claims hold. ✓
* Alternative tail: `x_H=Gd` has the same d, and any `y′>17X>H` from (7) divides d. Strictness and distinctness of levels hold. ✓ The tail then carries §§2–3's conditional labels, as stated.
* Remark (optional): `a≡±1 (5)` suffices for `y²≡9 (20)`. The replay below locked 15 levels with `a≡4 (5)` (e.g. y=27, 57).

### §5.2
* Anchor ranges `r_i<Y^.003<Y^.052<r₀≤Y^.053<Y^.119<m` are disjoint. Each product modulus therefore arises from one unordered set. The modulus is `≤840Y^.176`, within BV. Masses: `(1/8)log(.12/.119)`, `(1/4)log(.053/.052)`, `((1/4)log 1.5)^j/j!`. There are `O_j(1)` choices per p, since `5p+1` has `≤500j+O(1)` prime factors above `Y^{.002/j}`. Positive lower proportion. ✓
* I first worried about the gaps. Over different p the group ranges overlap for j≥2, because r₀'s range has width `Y^.001≥Y^{.002/j}`. At a **fixed p**, however, the r's are fixed. Group i is `{3r₀⋯r_iB}` with `B≤Z₇`, so (min of group i+1)/(max of group i) `≥r_{i+1}/Z₇≥p^{.001/j}`. The claim is correct, but the sentence "ratio of the smallest element of each higher group to the largest element of the next lower one" should say "at fixed p (fixed r_i)". Ranges: y lies in `(Y^.052, 3Y^.056 Z₇)`, inside `(p^.051,p^.057)`, `>17X` and `<√m`. ✓
* (4) holds at these m: `Y^.119≥1024(2Y)^.1` and `Y^.12≤p^.124`. ✓

### §5.3 and the count `(log p)^{log 2−o(1)}`
* Moments for primes `7<r≤Z₈` dividing `5p+1`, all r or `r≡2 (5)`: means `~w₀` and `~w₀/4`, variance `O(w₀)`. These follow from BV at `840r, 840rs`, all moduli `≤Z₈²=Y^{o(1)}` (Siegel–Walfisz alone would not reach `Z₈`). Markov on `Σlog r` gives `P(>log Z₇)=O(1/w₀)`. ✓
* m and r₀ have means `(1/8)log w₀` and `(1/4)log w₀`, both `→∞`, with variance of the order of the mean. Chebyshev then gives existence with probability `→1`. ✓ (Slow, but no rate is claimed.)
* Correction by reserved primes: the group `(Z/5)^×` is cyclic of order 4, generated by 2, so the count `c∈{0,1,2,3}` is unique. Distinct subsets give distinct B. The number of B is `2^{(1+o(1))w₀−3}=(log p)^{log 2−o(1)}`. ✓
* `3Z₄Z₇<√Z₃` holds. The lower end: `y≥3r₀>2Z₅≥exp(log p/(log log p)⁵)`, using `log p≤U+log 2` and `log log p≥w₀`. ✓ "Distinct": B determines y. ✓
* Not stated, but it should be (R3): `log 2` is also the almost-all **upper** limit of this construction. Every y comes from a divisor of `5p+1`, and `τ(5p+1)≤(log p)^{log 2+o(1)}` for almost all p (Erdős, shifted primes). So the count is sharp and is a divisor count, not descent length.

## 2. Main finding (R1): the §5.2–5.3 populations are ES-paid

**Identity** (elementary, my derivation; it is WILD §2/§2.1's exit). Suppose `q|5p+1`, `q<p` and `q≡−p (mod 20)`. Then `x=(p+q)/4` is an integer divisible by 5, and

    4/p = 1/x + 1/(x(5p+1)/(5q)) + 1/(p x(5p+1)/q),

because `4/p−1/x=q/(px)`, and the two-divisor test with `e=5p`, `f=1` gives `q|e+f`.

* At `p≡4 (5)`, i.e. the hard classes 169, 289, 529 mod 840, `p≡9 (20)`, and `q=m≡11 (20)` itself works. So **every** prime satisfying §4/§5's hypothesis in these classes is ES-paid, as §4 already notes.
* At `p≡1 (5)`, i.e. classes 1, 121, 361, `p≡1 (20)` and `q≡19 (20)` is needed. The primes `r≡2 (5)` are 7 or 17 mod 20. Among the **three reserved primes that §5.2–5.3 require**, either a 7 and a 17 occur (`7·17≡19`), or two 17's occur (`m·17·17≡19`), or two 7's occur (`m·7·7≡19`). So q always exists and is tiny compared with p.

Hence every prime produced by §5.2 and §5.3 has an explicit ES solution. This is not a flaw in the theorem as literally stated, and §5.2 does say "No … claim of positive proportion after excluding earlier ES exits". But the truth is stronger and must be stated: after excluding this exit the constructed sets are empty. Even without the reserved primes, the almost-all set would lie in the paid set up to density zero. The WILD residual (`p≡1 (5)`, all prime factors of `(5p+1)/6` congruent to 1 mod 5, including 3 when `9|5p+1`) has density zero. On it only §5.1's pointwise criterion applies, and no count is proved there.

## 3. What is new relative to RELAY and RANK

* **RELAY §§1–3** (BV, almost all `p≡1 (4)`, exceptional count `H exp(−(log H)^c)`) gives every arrow `D→h` with `D,h≤(log p)^{3−ε}`, including arrows to 1, i.e. ES. PUSH §5.3 is weaker in count (exponent 0.69 against nearly 3), in terminal debt (3 against 1) and in exception rate. It is new in three respects: the debts exceed every polylog, they share one actual gcd d, and the credit is full (the whole x).
* **RANK §§4–7** is **conditional on Dirichlet GRH**. It gives, at almost all `p≡1 (8)` with a power-saving exceptional set, any fixed number of power drops with exact credit, mixed II/I. PUSH §5.2 is **unconditional** (BV, fixed-AP PNT and Mertens, elementary moments), but it holds only on a positive proportion, all steps are II, and the credits are multiples. It also has `(log p)^{log 2}` debts per group. The note does not state the unconditional-versus-GRH difference, which is the real label distinction (R3).
* **Structural content.** All the y divide d and every credit contains d, so the "chain" is a set of independently locked levels. Any order, including increasing, is admissible. Its length is the number of divisors of `d/6` in a class below `√m/3`. The only new mechanism is §1's lock applied at `h=5` over one divisor m of `5p+1`.

## 4. Required fixes (by location)

* **R1 (§0 Result §5, §5.2 last sentence, §5.3).** State that every prime in the §5.2–5.3 sets has the explicit elementary ES solution above (`q=m` at `p≡4 (5)`, `q∈{rr′, m rr′}` from the reserved primes at `p≡1 (5)`). The sets are therefore entirely ES-paid and empty off WILD §2's exit. The §0 headline must carry this caveat, for example: "… at almost all hard primes (all of them already ES-paid by the elementary WILD §2 exit)". Replace "No … claim of positive proportion after excluding earlier ES exits" with the emptiness statement.
* **R2 (§1 proof).** In II use `v≥k/2` or `a≥k/(2W²)`, giving `Fa≤2C`. Without this the large-v II step fails when `W=W₁<W₂` and `y²>4G²W²`. Also change "multiplying by Fv" to "by Fvy²".
* **R3 (§5 intro, §0 Label).** State that the chain is a complete graph, i.e. a divisor census of `d/6`, and that `log 2` is the almost-all upper limit of the construction. State that §5.2–5.3 are unconditional, unlike RANK §§4–7 (GRH). Add Mertens in fixed progressions to the §0 Label list.
* **Minor.** §5.2: say "at fixed p" in the gap sentence. §5.1: `a≡±1 (5)` suffices (optional).

## 5. Replays (independent; uv/sympy; `ulimit -v 2000000`; each run under 90 s, one process, scratch `mktemp -d`)

* **A, §5.1 family.** Random m prime, `m≡11 (20)`, `31≤m<4000`; p in hard classes by CRT with `m|5p+1`, plus optional forced small factors of `5p+1`. All identities of (3)/(7) were asserted. The unrestricted minimum debt was brute-forced over both types, all `Fa|x`, all `z≤y` with `(z,x/(Fa))=1`. Result: **131/131 levels locked** at debt exactly y with the minimizer `(II,F=G,a=d)`. The y values were 3 (88), 27 (6), 33 (28) and 57 (9); 15 had `a≡4 (5)`, and 19 lay outside (2) and still locked. No failures.
* **B, §1 Lemma, general h.** Random instances of (3) with `h≤40`, `G≤12`, `y≤45`, some forced to `4|d` with square parts. All 12,491 satisfied (2), **all had minimum exactly W**, including 3,380 with `W₁<W₂` and **292 in the gap sub-case** `y²>4G²W²`. This is consistent with the repaired proof.
* **C/D, R1 exit.** All 1,559 hard primes `10⁵<p<5·10⁶` that have a prime `m>11`, `m≡11 (20)`, `m|5p+1` were checked. The identity pays exactly off the WILD residual (224 unpaid). The single apparent mismatch at p=3753961 had `3⁵|5p+1`, i.e. 3 is a prime of `(5p+1)/6` not ≡1 (5), as in WILD. Then 300 CRT-planted §5.2/5.3-shaped primes (m and three `r≡2 (5)` dividing `5p+1`, `p∈[10¹⁵,10³⁰]`) were tested: **300/300 explicit triples** were verified exactly with `Fraction`, with q chosen as in R1.

**Not checked:** the conditional §§2–3 stack (THREE, MESH, Hughes adaptations, GRH inputs) beyond its interface with §5.1; §4's BV count beyond plausibility; numerical realization of the asymptotic ranges; WILD §2's general proof beyond the explicit identity and the residual match above; external priority.
