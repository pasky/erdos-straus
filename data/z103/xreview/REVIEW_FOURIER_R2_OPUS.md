# Cross-lab hostile review R2 (Claude Opus): z103 `notes/z103/FOURIER.md` §§7–8 at d505d69f0

Reviewer: Claude Opus 5.5.
* **Assigned commit:** **d505d69f0bdbb73aea6e7074ca18e538e1f50e5e**.
* **Diff reviewed:** `git diff aef5b53c2 d505d69f0`, which covers §0, the edits to §§2, 4 and 6, the new §§7–8, `scripts/z103_fourier_lp.py` and
  `data/z103/fourier/joint.txt`. I extracted these with `git archive` into `/tmp/z103r2`.
* **Baseline:** my R1 review `70ac7b4b0:data/z103/xreview/REVIEW_FOURIER_OPUS.md` (§§1–6).
* **Process limits:** STOP was absent at the start and at the end. At most one compute process ran at a time, and every run was bounded (`timeout` and `ulimit -v`).

## 0. Verdict

**ACCEPT, with one required wording fix in §0. I found no mathematical error.**
* **§7.** This is a genuine *separation* for the constructed hard prime. Every pair (μ,ν) of measures admissible for the two proper systems violates (3),
  so at least one of the two windows hits. The lower box is the one that hits, and the only hit there is `a` against `K/a`.
* **§8.** The unbounded-dimension family is correct, and so is the honest analysis of why this is **not a universal mechanism**.
  * Under saturation the exact zero in (5) is equivalent to an occupancy argument.
  * Once the lower proper tests pass, the zero forces the tied unitary divisor `a|C` with `L/a≡−a`.
  * The examples are also caught by §3's one-row complementation-parity shortcut.
* **What is not shown.** Nothing here is a universal proof. Nothing shows that some window separates at every hard p, and no CLAIMED status arises.
* **Triage.** METHOD-CX, with STATUS delta none (I agree).

| item | verdict |
|---|---|
| "proper" relaxation definition, logic "both miss ⇒ (μ,ν)∈X×Y satisfying (3)" | correct |
| dual (4), AM–GM + Sion | correct (and, as stated, unnecessary) |
| saturation certificate (5) | correct; uses only the singleton lower bound (even original z99 strength) |
| §7 exact example (primes, boxes, C=a, D,D′,W,\|R\|,e, both proper systems feasible) | correct; replayed independently |
| §8 family for odd s≥3 (realisation, L≡L′≡−a², subbox (3), proper feasibility, (5)) | correct; s=5 instance replayed |
| §8 direct occupancy proof and reduction to a tied unitary divisor | correct |
| §8 perturbation price and `D≤17` | correct (scoped to that single-word bound) |
| edits to §§0,2,4,6 | consistent with R1 optional fixes; correct |

## 1. Logic of the separation

**Proper systems and the logic.**
* "Proper" covers all B strictly smaller than the tested box, the PSD test with the leakage diagonal, both bounds in (1), and the atom cap.
* If both windows miss, the true spectral measures lie in X×Y and satisfy (3). This is §5, re-derived in R1.
* So if no pair in X×Y satisfies (3), at least one window hits. No common measure is assumed, and μ, ν live on different groups and are coupled
  only through inflation. ✔

**(5).** Take q to be a single occurrence with `D′_q=D′`.
* The lower bound in (1) gives `D′ E Reχ′(q) ≥ 2D′−H′_q ≥ D′`. So ν-a.s. χ′(q)=1, and ν is supported on characters trivial on U.
* If some u∈U has πu=−1, then every inflated odd character takes the value −1 at u and so has ν-mass 0. The left side of (3) is then 0 for **every** admissible pair.
* With `2|R|>W` the right side is positive. ✔
* Note: neither leakage (H′_q) nor any multi-column block is used. The original singleton bound already gives this.

**Dual (4).**
* √(ab) = inf_w ½(wa+b/w), including the boundary cases taken as limits.
* The weights are separate per χ. The pay-off is affine in (μ,ν) on a compact convex product and convex in w>0, so Sion applies.
* The constant-w bound c/2<c is a valid strict certificate. ✔ It is optional, as the note says.

## 2. §7 exact example (independently replayed)

Primality was checked with sympy (BPSW), independently of the author's Lucas chains: p, a=113, b=151, d, q, r and t=43 are all prime.

**Setup.**
* `p≡289 (840)`, so p is a hard class. `t′=77787=43·1809≡3 (4)` and `m=1809≡1 (4)`.
* `K=(p+43)/4=abd` and `K′=(p+t′)/4=a²q²r`, both exact.
* `C=gcd(K,K′)=gcd(K,(m−1)/4)=113=a`.

**Lower row.**
* 21 has order 7 mod 43, and (a,b,d) mod 43 = (−x³,−x,−x²) = (27,22,32).
* μ is uniform on the 18 odd characters nontrivial on ⟨x⟩. Its atoms are 1/18 ≤ 7/21.
* Moments: `E χ(±x^k)=±1` for k≡0 and `∓1/6` otherwise. Hence `M_B=(7Id−ss*)/6` on any k-face, where s is the alternating vector, which is ⊥ to the constants.
* Isolation counts are 0, because A is all of projective ⟨x⟩.
* The test passes: on the constants 49/6 ≥ 8 = D_B·2^k; on s we get 7(7−2^k)/6 ≥ 0; elsewhere 49/6.
* My numerical check of all 7 proper blocks, with moments computed by explicit character sums rather than the formula, gives min eigenvalue 0. The 0 comes
  from B=1, which is an equality. ✔
* The only opposite pair in the whole lower box is `(a, bd)=(a, K/a)`. ✔

**Upper row.**
* q≡r≡−1 (43) and ≡1 (1809), so r≡q (t′) and q²≡1 with q≢±1.
* Six classes `a^i q^j`. Reduction mod 43 fixes i, because ⟨x⟩ has odd order and 3i is not ≡0 (mod 7) for 0<|i|≤2.
* The six classes are projectively distinct and opposite-free, so the window is a **genuine miss**. This holds independently of the formula, by brute
  force on residues.
* `D′_q=D′=6` (deleting one q keeps both parities), and q↦−1 mod 43. So (5)'s premise holds.
* I computed the true f̂ directly at all 21 inflated odd characters. Its maximum modulus is 6e−14, i.e. zero: **the true ν has no inflated mass**. ✔

**Overlap counts.**
* W=6. R={1,a,K′≡a²q,K′/a≡aq}, so |R|=4.
* e=φ(77787)/42=1188.
* The required affinity² is 4/49896=1/12474, against a maximum of 0. ✔

**Replay.** `scripts/z103_fourier_lp.py` reproduces `joint.txt` byte-identically.
* The exact Schur-complement PSD routine is correct: it checks symmetry, and requires a zero pivot to come with a zero row.
* The `genuine` moments equal the true Gram, `(1/D′)Σ_{x∈pos} f(vx)`.

## 3. §8: unbounded dimension, the role of C and subboxes, non-universality

**Realisation.**
* For odd s, H₀=2^s−1. Choose t≡3 (4), t≡1 (H₀). Use axes −x^{2^i}, with the last one inverted and called a.
* Then `L=x^{2^{s−1}−1}·(−x^{−2^{s−1}})=−x^{−1}=−a²` (mod t). The sign is +1 because s is odd. `L′=a²q³≡−a²`. ✔
* The `m=4ac+1` dodge works: c=1 and c=2 cannot both give t|m.
* The CRT data for p agree at a, and mod a² as well, since t′−t=t(m−1)≡0 (mod a).
* gcd(L′,t′)=1, and all primes are >7, so they are coprime to 840. ✔

**Subbox (3).** The §5 proof uses exactly three things:
* d|C divides both boxes;
* L′/d reduces to L/d (by L′≡L mod t);
* the two measures are those of the two **subbox** windows.

Here the common part is `a`. ✔

**Lower feasibility.**
* Proper subset sums are distinct integers below H₀, so every proper subcube is injective.
* `M_B=(H₀Id−ss*)/(H₀−1)`. On the constants `H₀²/(H₀−1) ≥ H₀+1=2^s`; on s the value is `H₀(H₀−2^k)/(H₀−1) ≥ 0`.
* The cap holds.

**Upper side.** The six classes give a genuine miss and are saturated. W=6, |R|=4.

**Independent s=5 instance.** I used t=311, actual primes [673,509,293,1231,1601] with a=1601, m=6405, and an actual prime q.
* L≡−a² holds, and the upper window is a genuine miss with D′=D′_q=6, W=6, |R|=4.
* All 31 proper lower blocks pass, with min eigenvalue 0 from B=1.
* The only lower hit is again `(a, L/a)`. ✔

**Non-universality (checked).**
* *Saturated q preserve the actual signed support.* q times a positive representative of L′/q is a positive representative. So π(u)=−1 permutes the W overlap classes, and
  `2|R|>W` forces R∩uR≠∅.
* *An actual lower opposite pair follows.* By uniqueness of positive representatives on a miss, this gives an actual lower opposite pair among {d, L/d : d|C}. It is distinct, because u≢1.
* *Once the lower proper tests pass:*
  * No strict subbox hits. Columns u≡−v give the 2×2 block `[[1,−1],[−1,1]]`, which fails against `D_B J`.
  * Same-half pairs would live in C<L, which is a strict subbox.
  * Mixed pairs `d, L/f` cancel to coprime divisors that must exhaust L. This gives `v(d)+v(f)∈{0,2v(L)}`, hence `d=f=a`, unitary, with `L/a≡−a`. ✔

So under saturation the "joint spectral" separation is exactly the tied-divisor occupancy argument, as the note states. In the examples, §3's odd-D/negative-label
shortcut also fires on the lower row alone (`K≡−a²`, so the Jacobi symbol is −1 and D=7 is odd).

**Perturbation price.**
* `‖1−χ′(q)‖²_ν = 2−2E Reχ′(q) ≤ 2r_q/D′` by (1). Telescoping and L² triangle inequality give `4ν(infl) ≤ 2(Σ|n_q|√r_q)²/D′`, and Cauchy–Schwarz gives affinity² ≤ ν(infl). ✔
* With r_q≥1 the bound is at least 1/(2D′), and `2|R|−W ≤ |R| ≤ 2τ(j)`, so contradicting (3) this way needs `D<8τ(j)²/e`.
* Constants.
  * max τ^5/j² = 16·(32/9)·(32/25), from 2³, 3 and 5. I checked per prime power.
  * min φ(m)^5/m⁴ = 32/81 over odd m, attained only at 3¹.
  * With m>4j and e≥φ(m), this gives `(8τ²/e)^5 ≤ 268435456·324/50625 = 1073741824/625 < 18^5`. So **D≤17**. ✔
* Correctly scoped as a limit of *this* bound only.

## 4. Changes to §§0, 2, 4, 6

* **§2.** Adds that `H_q=D_q=2^{s−1}` on the cube and that s=3 is special (s·cos(π/s) wins for s≥4). This is correct and is my R1 optional fix 2.
* **§4.** σ_73=+1 is forced, because 73 has odd order 21 mod 127, so (73/127)=+1. Consequently A_127 actually hits and the I_23 subbox misses. This is correct and is R1 optional fix 1.
* **§6.** The pivot is now answered by §7.
* **§0.** The Review line cites R1 correctly. The checks.txt and `z103_fourier.py` files are unchanged.

## 5. Fixes

**Required (wording, §0).** The Result line ("violates their joint spectral bound for every pair of measures") should carry a scope clause along these
lines: "via the saturation zero (5); under saturation this is equivalent to an occupancy argument forcing a tied unitary divisor a|C with L/a≡−a (§8), and the
examples are also caught by the one-row complementation-parity shortcut; no new detection mechanism at unprogrammed p." Without this, a FRONTIER
summary could read §7 as new detecting power of the joint PSD relaxation. §8 states the limit, but the headline does not.

**Optional:**
1. In §7, say that (5) needs only the original singleton bound. Leakage and multi-column blocks play no role in the certificate.
2. In §7 or §8, state the realised lower hit explicitly (`a+bd≡0 mod 43`; `a+L/a≡0`), so a reader sees which pair the separation certifies.
3. In §8, write that the "C" of (3) in the subbox version is the common divisor part gcd(L,L′)=a.

## 6. Not checked

* The author's recursive Lucas chains themselves. I relied on sympy BPSW for primality.
* The Dirichlet/CRT realisation for every odd s beyond the s=5 residue instance.
* Whether *non-saturated* separations exist. Neither the note nor this review claims an answer, and it is the note's stated next test.

No provider, auth or quota error occurred.
