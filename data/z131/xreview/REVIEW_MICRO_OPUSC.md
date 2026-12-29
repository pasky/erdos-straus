# REVIEW_MICRO_OPUSC — hostile cross-lab review of z131 MICRO at `cace352f9`

Reviewer: Claude Opus (author: Astra). Object: `git show cace352f9:notes/z131/MICRO.md`. The diff
`a0563abc2..cace352f9` restricted to notes/scripts/data adds `notes/z131/{COVER,TWO,MICRO}.md`; MICRO is the object;
COVER and TWO were read as context. **No scripts or data in the diff.** Pinned inputs read at their pins for interface
checks only: CORREL `48288297a` (§§1,5,6 in full), FLIP `56f6ae5e3` §§2.2–3.1 (incl. F-only uniform variant), DENSE
`76f61b8d4` §§1–3, COUNT `e3bf33684` §§2–3, CHARGE §3 at `a0563abc2`. The pins themselves were **not** re-reviewed
(they have separate Opus reviews on main, e.g. CORREL OPUSF/OPUSG for §6).

## Verdict: **ACCEPT-WITH-FIXES** (form and precision; no mathematical gap found in MICRO's own deductions)

No CLAIMED proof of ES; nothing here approaches one. Triage **NULL for STATUS** (pointwise partial descent) agreed;
STATUS delta none. A WAVES line suffices; FRONTIER §7 may optionally name (M) as the precise polylog-scale gap.

## 1. Coverage

| item | how | result |
|---|---|---|
| §2 g-twist: Gram `I+o(1)`, Bessel count `≤16(1+o(1))/δ²` per block, overlap uniqueness of `(g,s)`, `O(δ⁻¹)` mass losers, `(1±δ)hw` accounting (δ/4 corr + δ/4 deletion + o) | line by line by hand | correct |
| §2 overlap identity `r|n, r|F ⇒ r|1+64pgs²`; `gs²` distinct by squarefree part when `r>(max g)l²` | hand + 2000 random replays | correct |
| §2 (M) ⇒ `ν(A)≥l^−.12302`; `I_b≤Q_bW(b)`; `Q_b≤(1+o(1))L/l≤l^{1/19}<l^{.053}` for `l≥L^.95` | hand | correct (threshold .95 is exactly where `(1−θ)/θ≤.053`) |
| §2 supply: q-equidistribution (GRH, relative cost `A L²/√Q`, `A≤P·O(L³²)`), t-pool (`t≡1 mod g` so `g∤t+1`, hence `g∤x₀` and no clash with `g|H`), `t∤P`, automatic exclusion at `r|P`, first/second moment in t, cosine second moment `≤1/2` (needs `r>2l`), Erdős–Turán, Stirling | line by line | correct; small-X overlaps `t∈M`, `r|(t+1)/4` in P handled |
| supply exponent `−1+τa(1−log a+log(1−δ))` | mpmath | `−0.069992 > −.07001` |
| level algebra: integrality, `≡3 mod 4`, `t x₀=p(t+1)/4+H²`, `x₁=HV, mV=p+(H/g)b²`, `(b,V)=1`, credit/debt `(1,H),(H,b),(bs,c)`; `x₂=bsV₂`, `(c,V₂)=1` | hand + toy instance (`p=1000000000841, g=3, t=43, H=12720, m=50879, b=1622, s=2, c=394`) | all identities hold |
| CHARGE §3 mapping (`R=gU²` with g/e squarefree, `W>1`, both sides of (2) `≤p^{.7+o(1)}`) | hand vs CHARGE text | correct; **minimality not replayed numerically** (toy p far too small for (2)) |
| (3) exponent `η+101δ<.000003`; `D_τ≥D−η` | hand | correct |
| (4) via FLIP uniform variant at `a=.65∈[.5,1]`, `h≤ε/2` | interface vs FLIP text | hypotheses met; see F2 |
| `H(z)−1≤.693D(z)`, `z≥.65` | mpmath | max `−0.0003001` at `z=1.85984`; `g(1.86)=−.000300`, `|g′(1.86)|=.000103`; signs at 1.859/1.861 as stated |
| (5) Hölder `min(A,B)≤A^{.307}B^{.693}` absorption; `D(.5)=.1534, D(1.6)=.1520` | hand + mpmath | correct |
| (6) rank: reciprocity `(r/n)=1`, `(−p/n)=−(n/p)`; annihilator `⇒ f=min(t,n/t)≤√n`, odd nonsquare, `(r/f)=1`; GRH for `(·/f)`, `f<X`; binomial convolution `(2τw)^{m₀}/m₀!`; non-M Euler product `l^{η+o(1)}`; `3η+101δ+.00003<.00005` | hand + random Jacobi replays | correct |
| §4 CORREL interface: `μ≥l^{−1}`, `S⊂[1,l]`, `M⊂(l¹⁹,X^{1/w²}]`, bands in M, `D_τ(ρ)≤D(ρ)` | vs CORREL §§1,5,6 | correct |
| §4 margins on a v-grid of 11001 points with actual floored/capped ρ | mpmath | CORREL cost exponent `≥.12536>.124`; bad-pair exponent `≥.12918`; `σ−D(ρ)≥.15185`; `f(.75)=.127280`, `f′(.75)=.000446`, `f″≥.347`; cap branch `.18993`; rounding `.0000441`; `1−2^{−.45}−.2λ=.12933`; `.307·.41−.00004=.12583` |
| COVER transfer to `l=log X`; interval `D n l^{−γ}≤8X l^{−.0045}<Y l^{−.001}` | hand | correct |
| CORREL §6 itself, FLIP moment proof, COVER §1, Hughes | **not checked** (pins) | — |

## 2. Attacks that failed (debate record)

* **Bias of `(−p/r)` on M at small X.** At `X=L^1000` almost every block of M lies below `L⁴`, where GRH says nothing
  about `(−p/·)`. MICRO never uses it there: the supply and (3) use only the g-selected `(−pg/r)` block sums, (6) uses
  GRH only for `(·/f)`, `f<X`, the t-pool uses GRH at `t>L⁸`, CORREL §6 takes the saving on large primes. Survives.
* **Bessel with a non-orthonormal system.** `Σ_g⟨e,v_g⟩²≤‖G‖_op‖e‖²` with K fixed and Gram entries `O(1/(hw log l))`.
  The list is fixed independently of p, X, so `C_g`, `φ(g)` and "eventually `r>(max g)l²`" are uniform. Survives.
* **n–F overlaps beyond M′.** F-hits are counted only on M′; on `M∖M′` F is unconstrained, so no independence is
  claimed there. The deletion covers `s≤l`, and every s used is `≤l^{.618}`. Survives.
* **Selection of ρ by v.** The CORREL exceptions are per fixed ρ, finitely many ρ, charged on each v-profile via (5). No
  conditional signed estimate is used. Survives.
* **Rank deletion sums over all s, not only the CORREL s.** This is an upper bound, so it is harmless. Survives.
* **Is (M) secretly needed above `exp(L^.95)`?** No: there `Q_b≤l^{1/19}(1+o(1))`. Below it, (M) is the only missing
  input; I confirmed that every other estimate holds down to `L^1000` (CORREL §6 needs `X≥L^100`; GRH moduli
  `≤L³²·X^{o(1)}` against `√Q≥X^{.49}`).

## 3. Required fixes

* **F1 (§0 Label/Result).** Split the label into two clauses: PROVED rel. pins for `exp(L^.95)≤X≤p^.05`, **uniformly
  in X**; CONDITIONAL on (M) for `L^1000≤X<exp(L^.95)`. Rewrite "CONDITIONAL on (M), not the incidence supply or the
  upper estimates" as "(2) and §§3–4 hold on the whole range; only (M) is assumed". Make Result one sentence.
* **F2 (§3 "Weight").** The moment constant is `200+C` with `C=100` in FLIP's F-only variant, so it is 300, not "200 …
  as there". This is harmless as q→large, but state it correctly.
* **F3 (notation, throughout).** t names the lock prime, the profile `t_i` and the annihilator divisor in §3 "Rank". q
  names the prime and the moment order. D names `D(z)`, the modulus `D≤l^{.001}` and CHARGE's D. H names the debt and
  `H(z)`. M names the prime set, hypothesis (M) and CORREL's multiplier count. At least rename the annihilator t and the
  moment q.
* **F4 (§2).** Pin BIT §2 (`a0563abc2`). Note that `t∤P` is forced anyway by the unit orientation.
* **F5 (§1 Theorem).** State the second-drop factor `b/c>l^{.0025}/2`, for comparison with TWO's `L^{.01}/2`.
* **F6 (§0 Scope).** Add an onset remark. `⌊ahw⌋≥1` needs `w≳10⁶`, and `w l^τ=o(l)` needs `log l=o(l^{10⁻⁶})`. The
  statement therefore has no numerical content at any accessible p. This is already implied by "No effective onset", but
  it is worth one clause.

Optional: in §5, say that (M) is plausible heuristically (`Q_b≥2` needs two primes `≍X` dividing `F≍p`), and that
neither a proof nor a falsifier is offered.

## 4. Not checked

The pinned inputs' proofs (CORREL §6 restricted bilinear lemma, the FLIP near-subset moment, COVER §1 growth, Hughes),
and whether the minimum at each level is attained (CHARGE §3, which needs `X^{14}≪p`; it was checked only symbolically).
I made no asymptotic simulation.
