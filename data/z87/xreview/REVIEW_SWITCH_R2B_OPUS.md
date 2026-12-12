# Opus hostile review — z87 SWITCH, R2b supplement (final)

Audited range: `9a1fdf89b..513f02a49`, one commit `513f02a49`. It changes `notes/z87/SWITCH.md` (§0 Review/Label line, §4 wording, §7 relabel, new §§10–12) and adds `scripts/z87_switch_reseed.py`. I read it via `git diff` / `git show`. The replay used exact files at `513f02a49`, extracted by `git archive` into `/tmp/rsw3`; no switch or merge.

Earlier reviews: R1 `REVIEW_SWITCH_OPUS.md` (`35d3f2e00`) and R2a `REVIEW_SWITCH_R2_OPUS.md` (`a9ee65f43`).

## Verdict summary

| item | verdict |
|---|---|
| R2a required fix R2-1 (§7 mixed identity relabelled to the `p|x,y` branch) | **done correctly**, with the valuation reason `1+8v_p(u)` given (p>3) |
| R2a optional fixes (§4 "non-allowed packet (e.g. even root; see §8)"; §0 Review line) | **done** |
| §10 core seed ⇔ integral λ prime to p | **correct** |
| §10 same-C-packet incompatibility (incl. the uniform "all integral points, p>25, d>2" clause) | **correct** |
| §10 "changing g on the same s splits both old factors", `s^{1/3}≪A,B,C,E≪s^{5/3}` | **correct**. One implicit coprimality step (optional). |
| §10 no rational-function core transfer (rel. Siegel); field inert at 2; no map from integral points of a C conic | **correct**; pole hypotheses checked (below) |
| §11 cap endpoint: cap 0 and cap 1 impossible at the last step; `(4a−v_ℓ(t))₊`; gcds divide `λ−p` | **correct** |
| §11 single 2-adic local test (any v≥1) | **correct** |
| §11 fixed-p supply (rel. Pell), the 1009/4729 launches, the 2521 method counterexample, the 2521 reroute | **correct**; independently replayed |
| §12 fresh factors `gcd(Φ(w),k⁵+1) | C⁵−1`, and the three no-second-core certificates | **correct**; independently replayed |
| §12 no infinite chain on a finite trace menu (rel. Siegel) | **correct** |
| Scripts | all three run clean at `513f02a49` (`z87_switch.py`, `z87_switch_even.py`, `z87_switch_reseed.py`) |

**No required fixes in this round.** No ES proof or disproof is claimed or implied. All new results are fixed-p method statements about packet caps and supply, and are correctly scoped as BARRIER-SCOPED / METHOD. `STATUS delta: none` remains appropriate.

## 1. §10 checked

* **Core identity.** `λ=((s+t)²−s−t−1)/g∈ℤ` holds because `s²(T²−T−1)−Φ(s)` lies in `(st−1)` (sympy in R1), and `st≡1 mod g`. λ is odd because `T²−T−1` is always odd. The converse needs `p∤λ` to get `p|st−1`, and then the same ideal identity. ✓
* **Same packet.** `g=dF/(s+1)`, and `gcd((s+1)/d,F)|Φ(−1)=5`, so `(s+1)/d|5`. Under C's digits this contradicts `(s+1)/d≡3 (4)`.
  * In general it forces `s+1≤5d`. Then the value of the b-quadratic at 1 is `s²+(1−L)s+L−1<0`, so the integral root is `b=(R+3)s+1` (since `5s/R<1` when `p>25`).
  * Hence `sb≡2 mod d`, which contradicts `R|sb−1`. ✓
  * A numeric sweep (`26<p<200`, `3≤d<60`, `s<5d`) found no integral points at all, which is consistent with this.
* **Split of both factors.**
  * Lower bounds: `g|Φ(t)` with `t≍pg/s` gives `g≫s^{4/3}`, and `m'|Φ_hom(p,h)` gives `m'≫s^{4/3}`.
  * Congruences: `B/A≡R/p=d` and `E/C≡pR mod s`.
  * Nonvanishing: B is odd and d even; E is odd and `pRC` even.
  * Each congruence pair therefore has a member `≫s`, and the ratio window `s^{±2/3}` gives `≫s^{1/3}`. ✓
  * *Optional:* `m'|Φ_hom(p,h)` silently uses `gcd(h,m')=1`. This holds because a common prime would be p, and `p∤Φ(s)` in C. Say so.
* **Rational-function transfer (pole hypotheses).**
  * Siegel on the image `(s,t,g,λ)` leaves one pole or two real conjugate poles. Two rational poles are excluded as in §3.
  * If λ varies it has poles at every end (equal orders at conjugate ends), so `λ→+∞` on the samples.
  * Vieta descent: the root sum `(L−2)t+1>0` and product `t²−t−1+L>0` keep the samples positive. A constant coordinate c would force `Φ(c)=0` at `t=1/c`, impossible for real `c>0`. `ord L≤a−b` follows from the pole count of the trace identity. The mate has order `≤max(2b,a−b)−a<a`, so the descent strictly decreases. ✓
  * Hence λ is constant. `L=4` is excluded since λ is odd. For odd L, `L(L−4)≡5 (8)`, so the field is inert at 2.
  * Graph curve: any image pole at an affine source point adds a third point at infinity, which Siegel rules out. So source poles map to target poles, the fields of definition coincide, and the z86 C conic (`W=pf` orientation, split at 2: R1 §3) is excluded. ✓
  * The scope sentence (integral source points with integral images only) is accurate.

## 2. §11 checked

* **Endpoint formulae.** `x=k(k⁴+t)/(4f)`, `y=pk(k⁴+t)/4`, `z=p(k⁴+t)/(4k⁴)` follow from §8 row 3 (sympy-verified in R2a).
  * Cap ≤1 with odd denominator needs `v_ℓ(t)≥2a` at odd ℓ and `v₂(t)=4v₂(k)` at 2, so `k²|t`. But `k=s(t+1)−1>t`. So cap two is sharp. ✓
* **Exact valuation.** `(4a−v_ℓ(t))₊` is exact, including the tie case `v_ℓ(t)=4a`. ✓
* **gcd divisibility.** `(t,s−1)` and `(s,t−1)` both divide `λ−p`, by reducing the trace equation at `(s,t)≡(1,0)` and `(0,1)`. ✓
* **2-adic test.** `v₂(k)=v`, and `k⁴≡2^{4v} mod 2^{4v+4}`, so `2^{4v+2}|k⁴+t` and `v₂(x)≥5v`. The first row is integral since `(s−1)(s²+1)≡0 (4)`. For v=2 this recovers §8's digits, and the v=1 remark (`t∤x_t`) is right. ✓
* **Supply.**
  * The negative g=1 seeds `(−a,−b)` with `ab=p+1` are *all* negative g=1 cores.
  * `H=(a−b)²+a+b+3`, and `p/H<min(a,b)` puts the seed in the negative centred cone.
  * The row sums give `≡−u·p mod H`, so integrality is exactly `u≡−1 mod H`.
  * The outer minus is forced for positivity: `−ε^n` would reverse the sign. Totally positive norm-one units are exactly `ε^n`, so the necessary condition is `x≡−1 mod H`, and `x²≡1` makes powers useless.
  * The `𝔽₄` cube argument for half-integral units is correct.
* **Independent replays.**
  * **2521 misses.** My own continued-fraction (PQa) code reproduces all four (period, `x mod H`) pairs: 56902/2724842, 48130/679862, 128/1 and 246/1. For the two small periods I verified the exact unit.
  * **Launches.** My own code reproduces `n=25` at 4729 and `n=−5` at 1009 in full: integer `(s,t)` positive, core and `λ` identities, `g|Φ(s)`, gcd tests with `v=2,1`, final denominator exactly `w⁴`, and the exact identity `4/p=1/x+1/y+1/z`. Both p are hard (529 and 169 mod 840).
  * **Reroute at 2521.** For `(107,26176,1111)`, `λ=621755`, `ε^{−4}` modulo `1024·H·(λ−p)` (period 15068) gives `u≡1 mod H`, `s,t≡171,944 (1024)`, `gcd(s−1,t,λ−p)=2` and `gcd(s,t−1,λ−p)=1`. Here `v₂(λ−p)=1`. Without the outer minus the positive cone is preserved, so the class `n≡−4` gives arbitrarily large exact v=1 corridor seeds. As the note says, only residues are evaluated, not a cap.

## 3. §12 checked

* **Fresh factors.** `k⁵+1≡1−C⁵ mod δ` for `δ|Φ(w)`, so `gcd(Φ(w),g)` and `gcd(Φ(w),m_kf_k)` divide `C⁵−1`. For C=4 that is `1023=3·11·31`, and `3∤Φ`. ✓
* **No-second-core certificates.**
  * Primality: sympy `isprime` confirms both 33-digit cofactors, and the script's Pocklington certificate (full factorization of N−1, a witness per prime) is valid.
  * Complete factorizations: sympy `factorint` of `Φ(w)` matches the script's lists.
  * Enumeration over all divisors gives no g' with `w|pg'+1` at 110881, 12103561 and 2359316048161. ✓
* **Infinite chain.**
  * C is drawn from a finite set because `C|λ−p`.
  * Each joined family gives a curve. By Siegel and §10 it has exactly two conjugate poles (a single pole would make the coordinates polynomials, and a constant norm then forces them constant).
  * Over ℂ the two centred trace factors are Laurent units, hence monomials. That gives `s=αu^j+βu^{−j}−q` and `t=ραu^j+ρ^{−1}βu^{−j}−q` with `αβ≠0`, because the product is a nonzero constant.
  * sympy coefficients of `st+s−1` in `U=u^j`: `ρα²`, `α(1−q−qρ)`, const, `β(1−q−q/ρ)`, `β²/ρ`. Both middle terms vanish only if `ρ²=1`, i.e. `L∈{0,4}`, which is excluded.
  * So `w` would carry at least three nonconstant monomials, not the required two plus a constant. ✓
  * Growth `w>s` holds since `C≤t`. The scope ("no exclusion of unrelated factorizations on unbounded traces") is accurate.

## 4. Not checked

* Siegel itself.
* A full (non-residue) evaluation of the 2521 reroute and its cap. The note does not claim this.
* Any power-free property of the launched w. The note explicitly disclaims this; its q<300 square test is not a certificate.
* The asymptotic constants in the §10 split bounds (logic only).
* Literature priority (none claimed).

## Recommendations (all optional)

* Make the `gcd(h,m')=1` step in §10 explicit.
* After this review, update §0 Review to cite R2b, and consider adding a §§10–12 clause to the Result line ("fixed-p reseeding limits: no rational-function core transfer, cap 2 sharp at the endpoint, no infinite finite-trace chain").
* Clarify that "Pell convergent count" means the continued-fraction index (period or twice the period).

**Promotion.** §§1–12, as amended through `513f02a49`, support scoped FRONTIER §6 lines. The R2a lines can be extended with:
* the §10 rigidity: rational-function core transfer forces a constant trace on a 2-inert field;
* the §11 sharp cap-2 endpoint and the `λ−p` confinement of cancellable primes;
* the §12 finite-trace-chain exclusion.

Nothing belongs in STATUS §1. This completes the Opus review series for SWITCH.
