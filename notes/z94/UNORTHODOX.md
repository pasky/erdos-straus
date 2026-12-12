# z94 UNORTHODOX — independent direct attack on ES at a prescribed prime (Opus lane)

```
Result: R1b checkpoint. The finite-field polynomial mechanism (restricted Chevalley–Warning in grids) cannot force
        an exact (★)/k-form certificate: grid size Σ|A_i| ≳ deg·p vs exactness volume ∏|A_i| ≲ p. No positive lemma.
Label: PROVED (the FF-1 dimension count, elementary) | Assessment (screens §2–§3)
Scope: ordinary ES at a fixed prime p ≡ 1 (4). Nothing here proves ES for any infinite family or eventually.
Review: none
Triage: NULL (so far)
STATUS delta: none
```

## 1. Reformulation used (known; `Z62_INVERSEF.md` and ET Prop 1.6 have the k-form)
Fix a prime p ≡ 1 (4). Type II (p ∤ x, p | y, p | z): with k = 4x−p > 0 (gcd(k,x) = gcd(p,x) = 1) a solution exists iff
there are coprime a,b ≥ 1 with ab | x and k | a+b. Type I (p | x = p·x₁, p ∤ yz): forces p | 4x₁−1, k = (4x₁−1)/p,
then the same criterion for k/x₁. Cross-check `scripts/z94_unorthodox_kform.py 600` (0 mismatches vs brute force).
(Round-1 Lemmas 1.1–1.2 and the old §2 geometry paragraph are withdrawn: 1.2 wrongly assumed a,b unitary, and §2
asserted facts about all curves and automorphism groups without proof.)

## 2. Finite-field polynomial mechanism (R1b): forcing attempts and the exact failure point
Target object. For α ∈ [1,p) let ᾱ ∈ [1,p) be its inverse and r(α) = (αᾱ−1)/p. Then (★) with both factors < p
⟺ ∃α: 4 | r(α), r(α) | α+1 (equivalently α = rs−1, ᾱ = rt−1, rst−s−t = p).

**FF-1 (restricted Chevalley–Warning / Nullstellensatz in grids).** Restricted CW (Brink, Schauz): for
f₁…f_m ∈ F_p[x₁…x_n] and grids A_i ⊂ F_p, if Σ_j (p−1)deg f_j < Σ_i (|A_i|−1) the number of common grid zeros
is ≡ 0 (mod p), so one zero forces another. *Forcing step:* a grid zero of rst−s−t ≡ 0 (mod p) on integer grids
with 0 < rst−s−t < 2p is an exact (★) word. *Failure (PROVED, one line):* exactness needs the grids inside the
hyperbolic region rst ≲ 2p, so take positive integer grids with maxima R (4 | r), S, T and all grid values rst−s−t < 2p, in particular
RST−S−T < 2p. If S = T = 1 then R < 2p+2; otherwise ST ≥ 2, so R ≤ (2p+S+T)/(ST) and
S+T ≤ ST+1 < (2p+S+T)/4+1, which gives S+T < (2p+4)/3. In both cases Σ(|A_i|−1) ≤ R+S+T−3 ≤ 2p+1 < 3(p−1) =
(p−1)·deg for p ≥ 5. So the hypothesis of restricted CW never holds. Adding auxiliary
variables does not help: a new variable with full grid (|A| = p) contributes p−1 to the right side and
(p−1)·d to the left through its defining equation of degree d ≥ 1. The same count kills every formulation
whose exactness is enforced by sizes: CW needs Σ |A_i| ≳ deg·p, exactness needs ∏ |A_i| ≲ p.

**FF-2 (Weil/Kloosterman on the modular hyperbola).** Points (α,ᾱ) in a region Ω are counted with error
O(p^{1/2+ε}) per smooth piece; the level-r strip with α ≡ ᾱ ≡ −1 (mod r) has expected mass ≍ log p / r².
Gap: p^{1/2} at every r. Not new (B3); recorded only as the size comparison for FF-1.

**FF-3 (square roots in F_p).** Using i = √−1 or √c for small c gives finitely many hyperbola points per p
(a Gaussian menu), barred by `GAUSSIAN_PELL_MENU.md`.

Conclusion (Assessment). The finite-field structure enters only through mod-p counts, while the certificate is
an archimedean carry condition (the level r). Grid polynomial methods need power-size grids, and exactness
allows only grids of volume ≲ p. I found no positive forcing lemma; the line is closed for this lane.

## 3. Candidate mechanisms screened in round 1 (core forcing step and where it breaks)
| route | forcing step | breaks at |
|---|---|---|
| U-A CRT highly-composite x in the consecutive window x=(p+k)/4 | x ≡ 0 mod primorial P ≤ window | k ≍ P ≫ 3^{ω} unitary ratios (M1b/B3) |
| U-B Pell/unit orbits on curves of S_p | orbit visits bounded positive arc | no such curve found; not proved impossible |
| U-C Thue lattice for (★) | lattice + size ⇒ exact equation | (★) is a split norm XY=4Cp+1; lattices do not find divisors |
| U-D signed all-level identity Σ_t(D_t⁻−D_t⁺)(tp+1) | exact identity, positivity | = (J)101/METAPLECTIC K; t∤4 terms dominate |
| U-E Zolotarev sign of an arithmetic permutation | sign −1 ⇒ even cycle ⇒ certificate | already `BRAINSTORM/bsB_zolotarev_transpose.md` |
| U-F conditional on a standard conjecture (Cramér, H, GRH, abc) | prime/prime-value input | bottleneck is divisibility of one integer, not primality; H gives no uniform bound in p |

## 4. Next
The strongest remaining lead is not finite-field. Leave it to steering.
