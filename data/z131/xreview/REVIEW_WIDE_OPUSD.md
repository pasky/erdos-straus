# REVIEW_WIDE_OPUSD — hostile cross-lab review of z131 WIDE §§4–6 (and the §1 handoff)

Reviewer: Claude Opus (side agent z131-rwided). Target: `notes/z131/WIDE.md` at `0c563b8d6`. The diff `2e93b544e..0c563b8d6`
touches only that note (no scripts or data): §0 gains a second Result/Label and a scope clause; §§4–6 are new. Per the brief,
§§1–3 (the Hughes adaptation) were reviewed separately. Here §1 is taken as a black box and its **hypotheses are checked at the
point of use**.

**Verdict: ACCEPT-WITH-FIXES** (the fixes concern form and scope; no mathematical gap found in §§4–6 relative to the cited
inputs). **Triage:** I agree with NULL (partial descent input), with a WAVES line. The improvement in the distinct-debt count over
COSINE §4 is real: from `X exp(−L^.60)` to `X exp(−10⁶ w(log w)²)`. Even so it is a superpolylogarithmic loss and not a
statement about ES. No CLAIMED proof. No major flaw.

## 1. What was checked, line by line

### §4 setup and the theorem's three lifts (hand check plus toy replay)
* **Level 0** (`T=p, G=1, u=H`): `4t x₀ = tp+tk₀ = p(t+1)+4H²`, so `t x₀ = p(t+1)/4+H²`. From `t≡3 mod 8` and `tk₀≡1 mod 4` we get `k₀≡3 mod 4`.
  Then `(H,x₀) | (H, p(t+1)/4)`, with `t∤H` (else `t|p`) and `p∤H`. Hence `(H,(t+1)/4)=1` gives credit 1 and debt H. ✓
* **Level 1** (`G=g₀, u=(H/g₀)b`): `m x₁ = H(p+Hb²/g₀)` and `(m,H)=1`. So `m | p+Hb²/g₀ ⇔ m | b²+4pg₀` (multiply by `4g₀` and use
  `4H≡1`). Then `x₁=HV`, and `(V,b)=1` because a common prime would divide p. Hence `d=H/g₀`, credit H and debt b. For `g₀=2`,
  H is even, so `4H²b²/2≡0 mod 8` and `k₁≡3 mod 4`. ✓
* **Level 2** (`G=g, u=(bs/g)c`): the same computation with `n=4bs−1` gives `n | c²+4pg`, `x₂=bsV′`, `(V′,c)=1`, credit bs and
  debt c. g is odd and squarefree, and it divides `D | b`. ✓
* **Lock** (CHARGE §3 (2) at `a0563abc2`): I recomputed both left sides at all three levels. At level 0, `x/k≈t/4`, `R=H²`, `W=H`,
  so the left sides are `p^{.4+o(1)}` and `p^{.3+o(1)}`. At levels 1 and 2, `x/k=p^{.05+o(1)}`, `R≤p^{.2+o(1)}`, `W≤p^{.05}`, so the
  larger side is `p^{.7+o(1)}`, against `k≥p^{.95−o(1)}`. ✓ CHARGE also identifies the minimizer, so the minimum debt is exactly W.
* **Toy replay** (scratch `mktemp -d`, one process, under 90 s, `ulimit -v 2e6`): 25 random primes in `[10¹³,10¹⁴]` in the six
  classes, both `g₀`, small H, b and s. All 65 level-0/1 and 46 level-2 chains pass the integrality, `3 mod 4`, credit and debt
  assertions computed from `d=(u,x/G)`. At the 18 levels where CHARGE (2) held numerically, a brute-force unrestricted minimum
  (over `T∈{1,p}`, all `G|x`, `d|x/G`, `h<W`) equalled the exhibited debt 18/18. At the other 120 levels (2) failed at toy scale,
  as expected; there no minimality was tested.

### §4.1 the bank D and (5)
* **Small range** `f≤exp(300 w log w)`: `r↦(r/f)` is a character mod f, nonprincipal for nonsquare f. GRH at size `y=w²⁰` has
  relative error `≪ w^{−10}(300 w log w)²→0`, so `P((r/f)=1)≤.51`. Then `E ≤ O(w log w)·.51^{⌈10w⌉} = L^{−6.73+o(1)}`.
  Collisions are `O(w²/w²⁰)`. Markov gives `≤L^{−4}` outside probability `L^{−2.7}`. ✓
* **Large range**: by Jacobi reciprocity at fixed `f mod 4`, each `r|D` admits `(r−1)/2` of the r classes of f. The qualifying
  fraction mod `4D` is `≤2^{−⌈10w⌉}`. In a dyad `[F,2F]` with `F≥exp(300 w log w) ≫ 4D=exp(≤210 w log w+O(1))` the harmonic cost is
  `O(2^{−10w})`. Over `O(L)` dyads this gives `L^{1−6.93}`. ✓ `log D≤⌈10w⌉log(2w²⁰)≤210 w log w` ✓.

### §4.2 the tiny split bank Q₀ (this is the key new device)
* Correct and GRH-free: if `(2/r)=−1`, exactly one of `−p, −2p` is a QR mod r, and the majority value of `g₀` covers at least half
  of the primes. Primes `≡±3 mod 8` in `(w³⁰,2w³⁰]` number `≍w³⁰/log w ≫ J₀`. The note is right that GRH says nothing about
  splitting of `−p` at polylog-log scale. ✓
* `log Q₀ ≤ ⌈5000 w log w⌉·log(2w³⁰) ≈ 150000 w(log w)²` ✓. `|Ω|∼X2^{J₀}/B` with `B=p^{o(1)}` ✓.
  `|Ω| ≥ X exp(−170000 w(log w)²)` ✓.
* **`B≤U` (the §1 hypothesis)** needs `160000 w(log w)²+210 w log w ≤ w^{5/4}`. Numerically this first holds at `w≈10³⁷`
  (checked for `w=10^e`, e=30…39: true from 37 on), i.e. only for `log log p ≳ 10^{36.5}`. This is asymptotically fine, but the
  onset is astronomically vacuous (fix F4).

### §5 the AP launch relative to Ω
* **Supply/old locks**: these are DENSE §2 (`265005188`) with `m=Q₀Pq` and the extra congruence `m≡−1 mod 4g₀`. I rechecked
  reciprocity compatibility. If every prime of m is split for `−pg₀` and `m≡3 mod 4` (respectively `7 mod 8` for `g₀=2`), the
  Jacobi product forces `(m/p)=−1`. That is a condition on q mod p, absorbed by the p-ramified twist, so there is no
  obstruction. The t and Q₀ primes are disjoint from P (`w³⁰<L⁸<t≤L¹⁶<L²⁰`) ✓. "Any r dividing `Q₀P` is automatic" ✓.
* **Discrepancy**: the Fourier coefficient factorizes over the primes of m. At most `log j/log(w³⁰)≈17w = o(J₀)` primes of Q₀
  divide `j≤exp(500 w log w)`. For a uniform unit, `E|cos(2πu/ℓ)| ≤ (E cos²)^{1/2} = ((ℓ/2−1)/(ℓ−1))^{1/2} < 1/√2`; I checked
  this numerically at `ℓ=3…1009`. The mean is `≤2^{−(J₀−17w)/2}=exp(−1733 w log w+O(w))`. The equidistribution error over
  `φ(Q₀)=p^{o(1)}` classes is `p^{−.025+o(1)}`, which is negligible against it. Averaged Erdős–Turán gives mean discrepancy
  `≤exp(−500 w log w)+…`, and Markov then gives `≤exp(−300 w log w)` off `o(1)`. This beats the interval
  `1/(64DZ₁)≥exp(−211 w log w)`. ✓
* **First assertion of (6)**: the count per (P,q) is `≫2^{J₀+ω(P)}/(DZ₁)` and the count of q is `≫Z₁X/(Q₀PL)`. The product is
  `|Ω|L^{−1}2^{ω(P)}/P`. With the multiplicity `O(1)·W₀(b)` (`O(1)` q per b; one dyad of P per q), this gives the stated bound.
  Exponent: `η+(1−η)D(.6)=.0935055 <.094` ✓. Every produced b lies in Ω (`D|b`, `Q₀|m|F₀(b)`) ✓.
* **Weight conversion (biased ambient weight)**: COUNT (1) and FLIP §3.1 (F-only) use only CRT at 𝓜-primes `≥L²⁰`. All primes of
  `B=DQ₀` are `<2w³⁰`, so b is uniform at every 𝓜-prime within each class of Ω. `F₀=b²+4pg₀` changes only the GRH character, now
  of modulus `≤8p`. The bias of Ω (`Q₀|F₀(b)`, `D|b`) lives entirely at primes the weight never sees ✓. The essential point is
  that the per-class bounds are averaged over Ω **before** the small-set inequality is applied, since A may concentrate on some
  classes. The note states this correctly. Rounding is `O(B·modulus/X)=p^{−.05+o(1)}` ✓. The FLIP §3.1 text is identical at
  COUNT's pin `56f6ae5e3` and WIDE's pin `5adf09fca` (diffed) ✓. Arithmetic: `.421·.233=.098093`, less `.00002`, gives
  `.098073>.0980`. Since `.0980>.094`, we get `|A|≥|Ω|L^{−.233}` ✓.

### §6 the exit and distinct debts
* **§1 hypotheses at the point of use**: ℬ is a class of Ω mod `B≤U` (see above). `𝒮⊆[1,L^.45]⊆[1,U]`, with
  `#𝒮≥L^.45/D₀ − (Q₀ hits) ≫ L^.44`. μ is computed for "exactly `⌊.9w⌋−K` primes of `P₀∩𝓜`" with mass `(1−η+o(1))w`: the
  exponent `S−.9+.9log(.9/S)=.005175<.006`, so `μ≥L^{−.006}≥1/U` ✓. All tested primes exceed `4BU` (`P₀>U^50`; bands
  `>exp(w₁)≫U^{50}`; Q) ✓. The bands lie inside 𝓜 ✓. `X^{1/w²}>exp(L^{1−η})`, so `P₀∩𝓜=(U^50,exp(L^{1−η})]` minus the bands ✓.
  The exceptional set (1) is `L^{−.434+o(1)}≤L^{−.42}` relative ✓. `W>0` gives `≥⌊.9w⌋` distinct 𝓜-primes. Squares cost
  `L^{.45−20}` ✓.
* **Sign projection**: `(r/n)=1` for `r|D`, because `n≡−1 mod r`, `n≡3 mod 4` and reciprocity make both sides
  `(−1)^{(r−1)/2}`. All columns therefore lie in the parity hyperplane ✓. The target `((−p/q))_q` lies in it because
  `(−p/n)=−χ(n)=1` at a negative bit (`p≡1 mod 4`) ✓. Failure to span gives an annihilator `∉{0,π}`. Take f, f′ for a and `a+π`.
  Then `ff′=core(n)·gcd(f,f′)²≤n`, since the shared primes have even valuation `≥2`, so `min≤√n` ✓. f is coprime to `B` and `4s`;
  the relative mass is `≤1/f+B/X≤2/f` ✓. The total is `≤L^{.45}·2L^{−4}` ✓.
  *Replay:* 3000 random toy pairs (D a product of 1–5 primes ≤43, `n=4bs−1`, `D|b`). `(r/n)=1` held 3000/3000. "Not spanning ⇒
  some `1<f≤√n`, `f|n`, `(r/f)=1 ∀r|D`" held 3000/3000. The 14 disagreements are only the unneeded converse, e.g. small `core(n)`.
  Whenever the columns span and `(−p/n)=1`, a `g|D` with `−4pg` a square at every `q|n` existed 3513/3513.
* **COVER interface** (`34d59edc1`): COVER §2 is *stated* for g supported on the 𝓜-primes of b, not on the tiny primes of D. WIDE
  correctly re-runs the proof instead of citing the statement. The condition `b≡0 mod g` is automatic on Ω. F is coprime to B.
  The shifts `U_r` depend on g only through `z_r` at `r|F`. A union over `2^{⌈10w⌉}` values of g (`=L^{6.93}`), the lists
  (`Σ1/F≤L^{.9(1−log.9)}=L^{.995}`) and `L^.45` multipliers leaves `L^{−30+8.4}` ✓. `ρ log2=.6238>.60=γ`; `C>3.85` vs `L²⁰` ✓.
  COVER §3: `α=.45<γ`, `D₀≤L^K` coprime to n (`n≡−1 mod D₀`), interval `(Y,2Y)⊂(1,b)` of length `≥D₀nL^{−.6}` since
  `.01+.45−.60=−.14<−.10` ✓.
* **Distinct c (Cauchy)**: the fiber over c is `≤L^.45·Σ_{g|D}τ(c²+4pg)`. COSINE §4 (7) (`51ae2e9cb`) applies to `g|D`: its proof
  uses only `F_g(c)≤X²²`, the valuation-one root count at `r|pg` (g squarefree) and Hensel, so it is uniform ✓. Hence
  `|Ω|L^{−.24} ≤ L^{.45+6.93}|E|^{1/2}(XL^{C*})^{1/2}`, which gives `|E|≥X·exp(−340000 w(log w)²−O(w))≥X exp(−10⁶w(log w)²)` ✓.

## 2. Stress points examined and found harmless
1. *Tiny primes and GRH*: the only GRH use at tiny scale is in §4.1, for characters **mod f** evaluated at primes `≈w²⁰`, with
   `log f≤300 w log w`. That is valid. The splitting of `−p` at Q₀ is obtained combinatorially (`(2/r)=−1` and a majority
   choice of `g₀`), not from GRH.
2. *g depends on the observed signs*: covered by the union bound over all `2^{⌈10w⌉}` g, as the note says.
3. *Exceptional sets measured in Ω but charged to A*: always by cardinality. Each exception is `≤L^{−.42}|Ω|≪|A|`, and the margin
   `.233` vs `.24` absorbs it.
4. *D₀ sharing primes with Q₀ or D*: harmless, since `n≡−1 mod D₀`.
5. *Reciprocity obstruction to `m≡−1 mod 4g₀` with all primes split*: none (see §5 above).

## 3. Required fixes (by location)
* **F1 (§4, last sentence of the Theorem paragraph)**: "The price is the sparseness of the b classes, **not** a loss of one
  inverse-log power in (4)" can be read as saying that (4) is within an inverse-log power of X. It is not:
  `exp(−10⁶ w(log w)²)=L^{−10⁶(log w)²}` is superpolylogarithmic. Rewrite it as an explicit comparison. Charging g costs only
  `2^{⌈10w⌉}=L^{O(1)}`; the loss in (4) comes from `|Ω|/X=2^{J₀}/B=exp(−O(w(log w)²))`. This improves COSINE §4's
  `exp(−L^{.60})` but is still not an inverse-log density.
* **F2 (§0, second Result)**: add "for p in the six Mordell classes" and `c∈(Y,2Y)`, `Y=XL^{−.10}`, in any class mod `D₀≤L^.01`.
  State the superpolylog nature of the loss and the COSINE comparison in one clause.
* **F3 (§0, second Label)**: add DUAL §3 `08b2b42d6` / SIGN §3 for the annihilator step (used in §6), or say that §6 reproves it
  inline. Note that the CORREL, FLIP, DUAL and COSINE links do not resolve at `0c563b8d6`: they are sibling-lane pins
  (`48288297a`, `5adf09fca`, `08b2b42d6`, `51ae2e9cb` are not ancestors of this commit). Use COUNT's wording "links resolve upon
  integration". Mention that FLIP §3.1 is identical at `56f6ae5e3` (COUNT's pin) and `5adf09fca`.
* **F4 (§0 or §4.2)**: state the onset. `B=DQ₀≤U` needs roughly `log log p≳10^{36.5}`, so the result is numerically vacuous, as
  DENSE says of itself.
* **F5 (§0 screens table)**: extend it to §§4–6, e.g. F1: at an odd square p the twist is principal, so there is no negative bit
  and the `−4pg` roots fail as in COVER's F1; F2–F4: no new 4- or even-specific claim from `g₀=2`.

Optional: (O1) in §6 spell out `ff′=core(n)gcd²≤n`, and that only the direction "failure ⇒ small f" is used. (O2) In §5, say
explicitly that `m≡−1 mod 4g₀` together with all primes split forces `(m/p)=−1`, and that the p-ramified twist absorbs this.

## 4. Coverage and what was not checked
* **Checked:** §§4–6 line by line. The §1 hypotheses where §6 uses them. The interfaces to CHARGE §3 (`a0563abc2`), DENSE §2
  (`265005188`), COUNT §§1–3 (`1aff9c7d1`), FLIP §3.1 (text diff across both pins), COVER §§1–3 (`34d59edc1`), COSINE §4
  (`51ae2e9cb`) and DUAL §3 (`08b2b42d6`). All exponent arithmetic: D(.6), `.421·.233`, μ, `.9log2`, list mass, `2^{10w}`,
  `.51^{10w}`, the J₀/Q₀ constants, `D₀nL^{−.6}`, and the final `340000<10⁶`.
* **Replays** (Python via uv, one process, `ulimit -v 2e6`, timeout ≤90 s, scratch `/tmp/rvwide.*`): numerics; 111 toy lift
  chains and 18 brute-force unrestricted minima; 3000 annihilator/span tests; 3513 solvability tests; mean |cos| at six primes.
* **Not checked:** §§2–3 (Hughes adaptation; reviewed separately). The internal proofs of the inherited notes beyond their
  interfaces. GRH itself. Any numerical realization of the asymptotic ranges (impossible at these onsets). Priority. No Lean.
