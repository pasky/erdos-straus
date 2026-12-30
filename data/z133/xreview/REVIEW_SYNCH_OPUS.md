# REVIEW — z133 SYNCH at `945977ee0` (independent hostile cross-lab Opus review)

Reviewed: `git show 945977ee0:notes/z133/SYNCH.md` (the only file of that commit; no lane scripts or data were added). Context read: CHARGE §§1,3 (`945977ee0`), BEND at `ef7026559` and its reviewed revision `70d8cff89` (diff), BEND reviews A/B verdict lines, RESONANCE §4 and THREE §0 (`945977ee0`).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions (§1 reduction and converse, the four rows of §2, the new shift lock, the §3 opening prime, the progression digits, the sieve and the BEND interface budgets). The required fixes concern one scope overstatement by implication (level-2 minimizers need not carry G), pins and links (BEND is on a sibling branch, and its reviewed revision changed its label), one misstated multiplier, and replayability/wording. **No CLAIMED proof of ES. No major flaw.** The note claims no ES conclusion and is honest that (1) is not supplied at any p.

**Triage: NULL (partial descent on a branch).** I agree. STATUS delta none. This is at most a WAVES line; no FRONTIER entry is needed. If one is wanted, it would be a §7 comparison phrased as conditional on the unsupplied per-p input (1).

## 1. Coverage

* **By hand, line by line:** §1 (identities `kh=v+dH²`, `md=ph+v`, `m=4Ghv−H²`, the `4/p` identity, `(m,a)=1`, the parity consequences, normalization by `s₀`, the even-H exclusion at `v=1`, both directions of the equivalence); §2 (integrality, directness and `3 mod 4` of all four levels, exact credits/debts, the CHARGE §3 lock inputs at levels 1, 3 and 4, and the new shift lock in both types and both cases, including both equality cases); §3 (Δ not a square, its 2- and 3-adic parts, independence of the sign conditions, root selection mod t, every digit of the `N₀` progression, `N≤T^1.81`, the q-count, the sieve parameters and the large-prime tail, the pre-sieve discrepancy transfer, the incidence and multiplicity count, and the deletion budget against BEND §3); §4 (the `m≡−1 mod 4hv` payment and the remarks).
* **Replays** (uv, `ulimit -v 2000000`, `timeout 45`, one process each, scratch `mktemp -d`):
  1. *Toy of §3:* every datum of (1) and (3), the four levels `5373335, 101506835, 459535, 252311`, the alternative forms of k, the `4/p` identity, and the displayed credits/debts `(1,131),(16960963,28),(56,6),(102,4)`. I also checked **exhaustively** that no lift of either type has a smaller debt at any of the four levels. I enumerated every `C|x, D|C, 1≤z<debt, (z,x/C)=1` and tested both `1+4CDz²` and `p+4CDz²` mod k. This enumeration is exhaustive (put `D=a′`, `C=Fa′`, `z=u/a′`). All four agree with the note, with 0 cheaper lifts.
  2. *Shift-lock falsifier test (new, not in the note):* 40 random instances at primes `p∈[10¹²,10¹³]` in the Mordell classes. Each had `h,v≤6` coprime, `m|ph+v` with `20≤m<400`, `−m≡H² mod 4a`, `(H,Gv)=1`, `(H,d)=1` at `v=1`, and odd m or `v>1`; 6 of them were on the even branch `4|m`. I filtered to the instances where the shift lock's explicit size inequalities hold (26 others were skipped). On each I exhaustively enumerated competitors with debt `<H` at `k=4Gdv−p`. Result: **0 failures**, and the displayed lift was confirmed each time.
  3. *Level-2 alternative minimizer (supports fix F1):* two instances with `v=1, h=3`, where `4|d`. In both, the Type I lift `F=d/4, u=H` has debt exactly H and credit `d/4` **not** divisible by G. For example, at `p=4777455672361, m=227, H=5, G=21` the credit is 15784545173.
* **Not checked:** BEND §§2–3 internals, PRIMITIVE/WIDE/CORREL/Hughes adaptations (inherited; BEND's own reviews also did not re-prove them); GRH prime-character and lower-linear-sieve statements beyond parameter/size level; the comparison claims to PUSH/SHOULDER beyond a glance at RESONANCE §4 and THREE §0; priority; any test inside the asymptotic ranges (impossible numerically).

## 2. Main deductions — hand checks

### §1
* `x=Gdv`, `u=dH`, `(u,x/G)=d(H,v)`; `(x,k)|p` and `k<p`, so `k|v+dH²` ✓. `kh=v+dH²` and `4Gdv=p+k` give `d(4Ghv−H²)=ph+v` ✓, `km=pH²+4Gv²` ✓, and `4/p=1/x+1/(pGdh)+H²/(pGvh)` ✓ (replayed).
* `(m,a)=1`: a prime of m dividing h would divide v; one dividing v would divide ph, hence be p, but `v<p` ✓. Even m forces a odd and `−m≡□ mod 4`, so `4|m` ✓.
* Given (1): `h|v+dH²`, because `m(v+dH²)≡v(m+H²)≡0 mod h` and `(m,h)=1` ✓. `4x=p+k` checks ✓.
* Normalization: `s₀|dH²` and `(s₀,H)=1` give `s₀|d` ✓. The new lift `F=Gs₀²`, `u=dH/s₀` has gcd `d/s₀` (using `(H,v)=1`), the same k-condition, the same debt H, the same m, and credit `Gds₀` ✓. A minimizer stays a minimizer; iterate if needed.
* Even H at `v=1` is beaten by the Type I lift `(d, H/2)` ✓. Hence a minimizer normalized to `v=1` has odd H and `m≡3 mod 4` ✓. The converse is correct and actually needs minimality **only** to exclude this case.

### §2 rows
* Level 1: `k₀≡3 mod 4` for `t≡3 mod 8`, `p≡1 mod 8` ✓. `tx₀=pt₁+G²` and `(G,t₁)=1` give `D=1` ✓. Since `G<m/(2a)≤p^{1/8}/(2L⁴)`, CHARGE (2) has left side `≤p/(16L¹⁶)` against `k₀≥p/(2L⁸)` ✓.
* Level 2: `0<k<p` because `pH²/m≤.29p` and `4Gv²/m<2v/h` ✓. `k≡−p≡3 mod 4` holds directly from `k=4Gdv−p`, which is simpler than the note's argument ✓. `k≥p^.875` ✓.
* Levels 3 and 4: the integrality, `≡3 mod 4`, `x=BI`, `jI=p+(B/A)y²`, the gcds `B/A` and `f(bs/F)`, and the CHARGE (2) sizes `≤p^{.56+o(1)}` against `p^{.96−o(1)}` all check ✓.

### The shift lock (new; the heart of the note)
* I: multiplying `1+4AD²z²` by `BH²` gives `k|H²B−4RDz²` ✓. II: multiplying by B gives `k|B+Dz²` ✓.
* I-equality ⇒ `dH²=4vAD²z²` ⇒ `v|d` ⇒ `v=1` (`(d,v)=1` by the same argument as `(m,a)=1`) ⇒ `H|z` (H odd and coprime to x) ✓. So `z≥H`; the equality `z=H` is **allowed**, see F1.
* Case `B≥k/(2H²)`: `AD²≤x²/B²≤4C²H⁴`; the I dividend is `≤1+16C²H⁶<k` ✓. II: `k|AD²z²H²−R`, of size `≤4C²H⁸+R`, so equality holds, which contradicts `(R,H)=1, H>1` ✓.
* Case `D≥k/(8RH²)`: `AB²≤64C²R²H⁴` ✓. The congruences are correct, **but the multipliers are `AB²H⁴` (I) and `AB²H²` (II), not "`ABH²`"** (F2). The sizes `≤p^{.82+o(1)}` and `p^{.74+o(1)}` are both below `p^{.875}` ✓. II-equality gives `H|z` ✓.
* The margin is comfortable, since in fact `C≤m/(2H²)`. Replay 2 found no counterexample, including on the even branch.

### §3
* Δ is not a square, since both factors would be positive and `<p` ✓. `p∤Δ`, the parity of `Δ` resp. `Δ/4`, and `3∤Δ` all check, so Δ's squarefree part has a prime outside 6p ✓. `(Δ/t)` is a character ramified at that prime, independent of `t mod 24` and of `(t/p)` ✓. GRH count `≫L⁸` against `O(L⁶)` ✓.
* Root step: `p+4G²≡0 ⇔ 2G≡±z ⇔ m+H²≡±2az`. `(Δ/t)=−1` makes exactly one of `−m±2az` a nonzero square ✓.
* Digits: at `r|a`, H is a unit and the sign choice avoids `8H≡1` ✓. At `r|(a,t₁)`, the extra digit moves G by a unit multiple ✓. At `r|t₁, r∤a`, at most 4 classes are excluded (`r≥5`) ✓. At 2 both branches work, with `v>1` forced in the even case ✓. `N≤T^1.81` uses `T^.01≥L^{10¹³}` ✓. The class for `Pq` is reduced ✓.
* The coprimality bookkeeping is complete: an odd common prime of G and H outside N divides m; v's primes lie in N; `(H,d)` at 2 for `v=1` comes from odd H ✓. The condition `t∤d` in (5) is superfluous (harmless).
* Sieve: dimension 1, level `X^.1` against sifting range `L³`, remainders `X^{.1}√Q L²=o(Q/(NP))`, tail `O(L(Q/(NL³)+1))` against `Q/(Nl log L)` (using `l≤L`) ✓. The trick of proving the discrepancy **before** the sieve and transferring the exceptional mass `exp(−.15J)` against survivor density `1/log L` is valid; Markov actually gives `exp(−.2J)` ✓.
* Budgets: normalized arc `1/(128R₀V)≫exp(−.001J)` ✓. Distinct b `≥|Ω|/(NL log L)≥|Ω|T^{−1.82}` ✓. BEND §3 deletions are `O(|Ω|T^{−1.98})`, absolute over Ω and independent of H/t (checked against BEND §3 text), so the margin is `T^{.16}` ✓. `|Ω|T^{−1.82}=X exp(−O(w²))` ✓.
* The chain conditions hold: `G>H>b>c>1`, `G/H≥m/(68aVX)`, `b/c>T/2`, and transfers `G|Gd`, `H|2H`, `b|bs` ✓.

## 3. Challenges and plausible failure points

1. **Level-2 minimizers (substantive scope).** The shift lock proves the minimum debt is H, not that every minimizer credits G. The I-equality case is realised: whenever `v=1` and `4|d` (e.g. `h≡3 mod 4`, since `d≡(h+1)m⁻¹ mod 8`), the lift `(d/4, H)` is a Type I minimizer whose credit generally omits G (replay 3). So "whole transfer" at the first arrow holds for the **displayed** minimizer only. The note flags non-coverage only at the last level, which by contrast suggests the other levels are fine. Level 1 (unique minimizer, `D=1`) and level 3 (every minimizer credits a multiple of `g₀·2H/g₀=2H` by CHARGE's equality case) are fine.
2. **Strength of the input (1).** (1) is equivalent, essentially tautologically, to the existence of one Type II minimizer of this shape at some level. The theorem's content is that **one** such seed, of any debt, yields a three-drop chain. That is a fair "backward test", but it does not supply anything at a given p, and the note says so. The §4 phrase "can be tested ... factor one ph+v" is only in principle: the range of X starts at `exp(exp(10²⁰√W log W))`, so (1) is untestable at any computable p (F5).
3. **The direction (1) ⇒ minimizer.** At level 2 alone this direction only needs H in a class with coprimality and size conditions. That is elementary up to a sieve, not BEND. The note puts the whole equivalence under the conditional supply label. That is safe but blurs which half is elementary (optional F6).
4. **Inherited inputs.** BEND's reviewed revision `70d8cff89` relabels §§1–4 as "PROVED rel. PRIMITIVE **and correctness of the adaptations here**". It stresses that §3's multiplier range `S=⌊T²⌋` is a new adaptation that no PRIMITIVE review covered. SYNCH relies on exactly that §3 with the same S. Its label lists "adaptations of Hughes … through proofs (unrefereed)", which is close, but it pins the pre-review `ef7026559` (F3).
5. **Uniformity.** All estimates appear uniform in `(h,v,m)` within (1) and in X: conductors are `≤p^{O(1)}` and the counts do not depend on m beyond `ω(md)=O(L)`. The note should say so, since "given (1)" quantifies after "sufficiently large" (F7).
6. **Overlap with prior work.** The first two levels, the launch prime `t≡3 mod 8` with `(G,t₁)=1`, and the identity are those of RESONANCE §4. SYNCH's comparison paragraph describes RESONANCE §4 accurately. Its real additions are three: dropping `a≡1 mod 4` and the unit condition on r (the even branch), a shift lock valid at this range, and splicing in BEND's two moves via the label `8H−1`. That is a modest but genuine increment.

## 4. Required fixes (by location)

* **F1 (§1 Theorem, last sentence, and §0 Scope).** Add: "At the second level only the displayed minimizer is asserted to credit G. When `v=1` and `4|d`, the Type I lift `(d/4,H)` also attains H (the I-equality case of the shift lock) and need not cover G. Every third-level minimizer credits a multiple of 2H; the first-level minimizer is unique." Say "exhibited/displayed minimizers" in §0 Result, as in BEND's fixed wording.
* **F2 (§2, shift lock, second case).** Replace "Multiplying by `A B H²`" with "Multiplying the I resp. II dividend by `A B² H⁴` resp. `A B² H²`". The displayed congruences are correct for those multipliers.
* **F3 (§0 Label and links).** `notes/z133/BEND.md` does not exist in the tree at `945977ee0` (`ef7026559` is not an ancestor; BEND is on a sibling branch), so the link is broken. Pin the reviewed revision `70d8cff89` (or state why `ef7026559`), add "link resolves on integration", and adopt BEND's revised label wording: rel. PRIMITIVE **and** correctness of BEND §3's new `S=T²` range adaptation, which no PRIMITIVE review covered. Also record that BEND's reviews A/B (ACCEPT-WITH-FIXES) did not re-prove the inherited inputs.
* **F4 (§3 Toy check).** There is no archived script. Either archive it under `scripts/` or relabel it "illustration only, not a computational certificate" (as BEND did after review). This review's replay (§1 above) confirms all the numbers and the exhaustive minima.
* **F5 (§4 first paragraph).** State that the "test" of (1) is in principle only: the X-range is empty for every computable p, and factoring `ph+v` at such p is not feasible.
* **F7 (§1 Theorem).** State that the onset is uniform over X in the range and over all data satisfying (1).

Recommended, not required:
* **F6.** Split the equivalence in the label: the minimizer ⇒ (1) direction is elementary; the (1) ⇒ level-2 minimizer direction is elementary with a sieve; only the four-level chain needs BEND.
* Drop the superfluous `t∤d` in (5), or say what it is for.
* §3, "Markov at `exp(−.1J)`" gives `exp(−.2J)`; the stated `exp(−.15J)` is fine but loose.

## 5. Falsifier screens
* F1: at an odd square n, `(−n/t)=(−1/t)=−1` for `t≡3 mod 4`, so no launch prime ✓.
* F2: the coefficient-4 arithmetic and the labels `8H−1`, `4bs−1` are literal ✓.
* F3: primality is used in `(m,a)=1`, `(d,v)=1`, the twists and `(x,k)=1` ✓.
* F4: no restricted claim ✓.
* Labels: §1/§2 elementary PROVED rel. CHARGE §3 is right. The supply is CONDITIONAL as stated, modulo F3.
