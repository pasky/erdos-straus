# Hostile cross-lab review E: z131 PRIMITIVE at `02f332b17` (Opus)

Object: `notes/z131/PRIMITIVE.md` at `02f332b17`. `git diff a6531d9fb..02f332b17` touches only this note (+98/−4): new
§0, F1 screen and §§2–6; §1 is unchanged from `a6531d9fb`. There are no scripts or data in the commit.
Dependencies read: CHARGE §§1,3 (`a0563abc2`); WIDE §§1–6 (`643c46606`); MICRO §§0,2 (`3a11f0c74`); the earlier
§1 review `REVIEW_PRIMITIVE_OPUS.md` (`7d09e082b`, campaign branch). I did not re-read DENSE §2, BIT §2, HARMONIC §3,
CORREL or Hughes; I used them as the note quotes them.
Reviewer: Claude Opus (author lab GPT/Astra). Replays: one scratch `mktemp -d` dir, `ulimit -v 2 GB`, one process, each
run under 85 s, `uv run --offline --no-project --with sympy`. Not committed (by instruction).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deduction. The counts in (3) and (4) follow
from the inputs as pinned, with large slack in every exponent I checked. The weakest link is §3. It carries WIDE §§1–3
(Hughes as adapted) outside WIDE's own stated regime `X∈[p^.049,p^.051]`, `K=⌊√w⌋`, `log U=w^{5/4}`. The note gives
that transfer as a parameter ledger and asserts that the only place `log p` replaces `log X` is the GRH log factor. I
checked the ledger and found it consistent, but the assertion is load-bearing and is not proved in the note. The required
fixes concern wording, notation and scope, plus integration of the earlier §1 review, none of whose fixes were applied.
**No CLAIMED proof and no major flaw. Triage NULL agreed; STATUS delta none agreed.**

## 1. §1 (Lemma and Use): independent re-derivation

I re-derived everything by hand before reading the earlier review, and agree with it (`REVIEW_PRIMITIVE_OPUS.md` §§1–2).
* **Code.** `4000(log2−log(4/3)−log3/4)=523.25>500` (replayed). After removing at most `Z/(20logZ)` primes of M, at least
  `8000Z` primes remain. ✓
* **`|E_a|=λφ(a)/a`.** Note `λa≫1` here (`log a≈8·10⁴Z log Z`, `λ=e^{−10Z}`), so `E_a` is φ(a) arcs of length λ/a. The
  condition depends only on j mod a, so `E_a` is well defined on 𝕋. ✓
* **Covariance.** At a Möbius pair `(d,f)` the overlap error is a Riemann-sum error over a grid of `B/(A,B)` points. The
  function sampled has variation `≤2|I₁|`, so the error is `≤2(λ/f)(A,B)/B=2λ(A,B)/b≤2λ(a,b)/b`. With `4^m` pairs and
  `(a,b)/b≤Z^{−5m}` this gives the stated bound. ✓
* **Second moment.** `P(N=0)≤4/(|𝒜|λ)+8λ^{−1}4^mZ^{−5m}≤T^{−400}`. The first term needs only `|𝒜|≥T^{411}`. ✓
* **Grid miss, mesh, union bound.** Miss probability `≤2T^{−400}+2D²/r_i`, and `D²/r_i` is negligible because
  `(logZ)³≫4.4·10⁵ logZ`. The total is `O(Dλ^{−2})T^{−200K}` with `200K logT≥2·10⁷Z logZ`. ✓
* **Use.** I re-derived the switch formula (2), `c≡az^{(i)} (n)`, `c≡v (M)`, `(c,a)=1`, integrality of k, `x_k=FV`,
  `(c,V)=1`, the reduced gcd `ad(c,aV)=ad`, and CHARGE (2). All ✓.

**§1: PROVED (elementary, rel. CHARGE §3), agreed.** The earlier review's R1–R3 and R5 still apply verbatim, because §1
was not edited (see fix P1).

## 2. §§2–6: the theorem

### 2.1 Levels and locks (§§1, 4): all three, line by line
* **Level 0**, `k₀=(p+4H²)/t`, `G=1`, `u=H`. `tk₀=p+4H²≡1 (4)` and `t≡3 (8)` give `k₀≡3 (4)`. `tx₀=p(t+1)/4+H²`, so
  `(H,x₀)=1` iff `(H,(t+1)/4)=1`. Since `t≡3 (8)`, `(t+1)/4` is odd, and `r|H ⇔ m≡−1 (r)`. So the exclusion is right,
  and automatic at `r|Q₀` because there `m≡0`. CHARGE (2) holds with `x/k≈t/4≤T^{16}`; the larger left side is
  `≈t²H⁸≤p^{.4+o(1)}`. Exhibited credit 1, minimum debt H. ✓
* **Level 1**, `G=g₀|H` (from `m≡−1 mod 4g₀`), `u=(H/g₀)b`. Integrality: `4H≡1 (m)` and `b²≡−4pg₀ (m)` give
  `(H/g₀)b²≡−p`. `x₁=HV`, `mV=p+(H/g₀)b²`, `(b,V)=1`, `d=H/g₀`, so the credit is exactly H and the debt b. The lock
  uses `g=g₀` squarefree, `U=Hb/g₀`, `D=H/g₀`, `W=b`. ✓
* **Level 2:** as in §1. `gD²|F` holds because `R₀=D²E` divides b, `g|E`, `a|D` and `(D,E)=1`. ✓
* **Strictness.** `m∈(32X,64X]` gives `H∈(8X,16X]>4b`, and `c<2X/T<2b/T`. The two drops are by factors >4 and
  `≫log p`. The payments are whole: the level-1 credit is H, the level-2 credit is `bs`. ✓

### 2.2 §4 supply of b
* **Q₀ and g₀.** Among primes `r∈(Z³⁰,2Z³⁰]` with `(2/r)=−1`, the two values of `(−pg₀/r)` are opposite. So one g₀
  serves at least half of them, using only fixed-AP PNT. ✓
* **E and (6).** For `f≤exp(5000Z logZ)`, `r↦(r/f)` is a nonprincipal character mod f (f a nonsquare). The GRH relative
  error is `≈(log f)²/Z²⁰`, so each draw costs ≤.51 and the mass is `O(Z logZ)·.51^{100Z}=T^{−67+o(1)}`. Above that
  threshold, at fixed f mod 4 the conditions fix f mod 4E in a set of density `2^{−100Z}`, and `Y/E≥exp(800Z logZ)`
  makes the dyad count deterministic. The total is `O(T·2^{−100Z})`. ✓ The size bounds `log E≤4200Z logZ` and
  `log R₀≤450000Z logZ` hold. ✓
* **t-pool.** The marginal modulus `8t·rad((t+1)/4)≤8T³²` and the pair modulus `8tt′≤8T³²` are correct. Paley–Zygmund
  gives a positive proportion of q. ✓
* **Root discrepancy.** CRT gives `∏_r cos(2πh ζ_r[(m/r)^{−1}]_r/r)`. For q uniform on units mod Q₀ the inverses are
  independent uniform units, and `E|cos|≤√((r/2−1)/(r−1))<1/√2`. At frequency `≤exp(2·10⁷Z logZ)` at most
  `≈6.7·10⁵Z=o(J₀)` primes of Q₀ divide h. Markov at `exp(−10⁷Z logZ)`, against the mean
  `≈exp(−3.46·10⁸Z logZ)`, wins by a wide margin. The discrepancy target `≪1/(64R₀)` holds. ✓ Transfer to actual primes:
  the relative class error is `Q₀^{3/2}T^{O(1)}X^{−1/2}=X^{−1/2+o(1)}` because `T,Q₀=X^{o(1)}`. ✓
* **Incidences and multiplicity.** Roughly `(X/(Q₀l))·2^{J₀}/R₀≍|Ω|/l` incidences, at most `≈1.1T/l` q per b, so
  `≫|Ω|/T` distinct b. This needs `log q∼l`, i.e. `log Q₀=O(Z(logZ)²)=o(l)`. ✓ The retained q are the positive
  t-proportion minus the `o(1)` discrepancy failures; no joint equidistribution is needed. The note should say so (P6).

### 2.3 §3 (WIDE at these scales): ledger check
I checked each bullet against the WIDE §§1–3 text at `643c46606`.
* `16^K=l^{.00277}`, hence `log Y′≤l^{.0528}`. `exp(O(K))=U^{o(1)}`. `B_*^K=exp(≈.0003w²)=f^{o(1)}`, since
  `log f=e^{.05w}/2`. ✓
* **Dirty Schur.** `K log(J+1)=.00005w²`. Against `log U=10^{−10}w²`, even with the square root and the `T³=U^{3000}`
  comparison factor, the exponent is `−.000025w²+O(10^{−7}w²)`. The stated "`>4000 log U`" is not the precise threshold,
  but the margin is about 125×, so the claim holds. ✓ (P3)
* **§2.2 counts.** `(J+1)^K=f^{o(1)}`, `#DZ≤e^{w_{i*}/6}`, the path log `≈l^{.42}=o(l)`, `R log U=o(l)`,
  `(log x)^{K(J+1)/R}→1`. ✓
* **Truncation order `w³`.** This change is **needed**, not cosmetic. At `r=w^{3/2}` the tail is
  `exp(−½w^{3/2}log w)`, which does not beat `U^{−20}=exp(−2·10^{−9}w²)`. At `r=w³` it is `exp(−w³(2log w−log 9e))`. ✓
  The term count stays `X^{.38+o(1)}` only because F=1 removes the P₀ tests, leaving the band primes, of log at most
  `w³l^{.0528}=o(l)`. The note says this correctly ("only the bands").
* **Diagonal.** `m₀≥c·e^{−1.06K}`, since each band factor tends to `(log2)/2=.3466>e^{−2}`, and `w≤Z`. The second
  moments are `6|𝒮|(m₀+U^{−20})+|𝒮|²U^{−20}=O(|𝒮|m₀)` with an absolute constant, so the exception is
  `O(1/(|𝒮|m₀))=O(T^{−2+.0011})`. The count of good s is `≥|𝒮|m₀/24≥T^{1.9}`. ✓ This is the crux of the whole note.
  `S=T²` makes the (5) exception `o(1/T)`, so the `1/T` launch loss of §4 survives. I endorse the mechanism.
* **Not verified:** that Hughes/CORREL/WIDE use `l≍log p` **only** through GRH log factors. The note asserts this
  ("All other major-arc losses are fixed powers of U"). I found no counter-instance in the WIDE text: the prime sums have
  conductor `≤pUT`, height `≤x²`, saving `f^{−1/4}T^{O(1)}`, and `log f≫Z`. I did not read Hughes or CORREL §§2–4.
  This is the residual risk of the note (P2).

### 2.4 §5: signs and shifts
* **Columns.** For `e|E|b`, `n≡−1 (e)` and `n≡3 (4)` give `(e/n)=(n/e)(−1)^{(e−1)/2}=1`, so each column lies in the
  parity hyperplane. The target satisfies `(−p/n)=−(n|p)=1`. Spanning fails ⇒ annihilator `t∉{1,sqf}` ⇒ `f=min(t,n/t)`,
  both nonsquare, `≤√n`, `(e/f)=1`. The class costs `≤2/f` since `(f,4sB)=1` and `fB≤X`. Then (6) summed over `s≤T²`
  gives `O(T^{−8})`. ✓ Note that `ω(n)>100Z+1` forces failure, consistent with (6) because such n are rare. ✓
* **Shift law.** For a fixed list `(r_i)`, b in a class mod B and the condition `r_i∥n` make the digit `n/r_i mod r_i`
  uniform on units, independently over i (since `(r_i,4sB)=1`). `z_i` is fixed by g and the orientation, so `U_i` has
  exactly the Lemma's law. Bad mass `≤T^{−300}·∏(1/r_i)(1−1/r_i)`. The rounding is O(1) per class mod `BP²`, total
  relative `≤(Σ_lists P²)B/X=X^{−1+o(1)}`. `Σ_lists 1/P=∏(log2+o(1))≤1`. The union over `s,g,M,e` costs
  `T^{2+70+2}`. ✓ The note's rounding sentence is garbled but right in substance (P5). Each b has exactly one list,
  so the union over lists is a partition. ✓
* **Final interval.** `MnT^{−8}≤8XT^{−5}<Y/T`. ✓ **All deletions are charged in absolute mass to Ω, against `|A|≫|Ω|/T`.**
  No independence between A and the deletions is used. ✓

### 2.5 §6: distinct c
* **Smooth part.** `E[A^{1/log H₀}]≪1` (nonnegative multiplicative weights, Mertens), so `P(A>X^{.1})≤e^{−V/10}`.
* **Rough part.** `P(ω(Q)>t)≤(C log V)^t/t!≈exp(−10¹⁴Z(logZ)²)`. Charging `T²` choices of s per n and comparing with
  `|Ω|≥X/B`, `log B≤4·10¹⁰Z(logZ)²`, the deletion is `o(|Ω|/T)`. ✓
* **Number of Q.** `≤(t+1)(2V·O(VT/l))^t=exp(O(Z logZ[logZ+log(T/l)]))`, and the choices of G and s cost `e^{O(Z)}T²`. ✓
* **Second moment.** `Σ_{c≤X}N_G(c)²≪X l^{O(1)}`: lcm `d≤X^{.2}`, at most `2^{ω(d)}` roots, `2j+1` pairs per exact
  prime power, local factor `1+6/r+…`. ✓
* **Cauchy.** `|C|≥|B|²/(X l^{O(1)}·mult²)`, giving (4) after absorbing `Z(logZ)²` into `Z logZ·logZ`. ✓ There is no
  conflict with the trivial bound `|C|≤Y/T=X/T²`, since `exp(O(Z(logZ)²))≫T²`.

### 2.6 Scale and scope claims
* **Threshold.** The only binding constraint is `log B<log U`, i.e. `10^{−10}w²>4·10^{10}Z(logZ)²`. This is the source
  of the `√Z log Z`. Slack: `10²⁰` vs a needed `2·10¹⁰`.
* **Comparison.** Since `exp((log p)^ε)=exp(e^{εZ})`, the range beats every fixed stretched exponential and is not
  polylogarithmic. ✓
* **"Limit" paragraph.** At `X=T^{1000}` both B and S exceed U. ✓
* **Relation to MICRO.** This extends MICRO's **unconditional** two-drop range from `X≥exp((log p)^{.95})` to the new
  threshold without (M). It does not touch (M) at `(log p)^{1000}`, and the note says so accurately.
* **Screens F1–F4.** At a square p: `(n|p)=1` always, and `(−p/t)=(−1/t)=−1` for `t≡3 (4)`. Both are correct.

## 3. Toy replay (the algebra of the full chain)

`chain.py` (scratch, sha256 `3a4f8abe…acde0`) builds the whole §4→§5→§1 construction at toy sizes and brute-forces the
**exact** minimum debt at every level:
* p prime in the six classes, `p∈(10²⁰,10²¹)`;
* DENSE-type `t≡3 (8)` split for −p with `(H,(t+1)/4)=1`;
* `g₀∈{1,2}`, `Q₀` two split primes, `m=Q₀q≡−1 (4g₀)`, `D=3`, `E=5·7·11`, `R₀=D²E`, `b=R₀z` a root `<m`;
* s with `(n|p)=−1`, `(n,R₀Q₀)=1`, g|E making `−4pg` a square at every prime of n, `a∈{3,1}`, `c<b` primitive.

The minimum is taken over both types, all `G|x`, all `d|x/G` and all debts below the target; the check uses `y=Gd²`
residues, so it is exhaustive.

**Result.** In **13/13** chains (seeds 1–4) the exact minima are H, b, c at levels 0, 1, 2, with exhibited credits 1, H
and bs, so both payments are whole. The toys cover `g₀=1,2`, `g∈{1,5,7,55,77}`, `a=3` (5 cases) and `a=1` (7 cases)
(the per-a counts cover the 12 chains of seeds 2–4). The column sign `(e/n)=1` held at every tested s. Toy ranges ignore
`m∈(32X,64X]` and the CHARGE (2) sizes, so they test the identities and minimality, not the asymptotic regime.
Constants replayed: 523.25, `.001 ln16=.00277`, the margin 125, and `(log2)/2=.3466>e^{−2}`.

## 4. Required fixes (by location)

* **P1 (§0 Review; §1 Use).** "Review: none" is wrong: cite `REVIEW_PRIMITIVE_OPUS.md` (`7d09e082b`, §1 at
  `a6531d9fb`). Apply its R1–R3 and R5, none of which reached the text:
  * R1: in "Use", point forward to §5 for the actual digit counting; the CRT model is now realised there.
  * R2: restate the Lemma's hypotheses in Use: `K≥10⁵logZ`, `r_i≥exp(Z(logZ)³)`, `M≤T`, D the Lemma's D, `T=e^Z`.
  * R3: quantify "short".
* **P2 (§0 Label, §3).** State that WIDE §1 assumes `X≍p^{.05}`, so `l≍log p`, and that §3 asserts the GRH log
  factors (conductor ≤`pUT`, height ≤`x²`) are the **only** entry of `log p`. Label §3 a parameter ledger over WIDE §§1–3,
  CORREL §§2–4 and Hughes §§4–9, not a rewritten proof, as WIDE's own reviewers asked of WIDE.
* **P3 (§3 bullet 1).** Replace "`>4000 log U`" by the inequality actually needed, with the square root and the `T³`
  comparison factor, or state the margin (about 125×).
* **P4 (§2 Theorem).**
  * Write "(exhibited credit, minimum debt)". The reduced minimizer at level 2 has credit `F/a`, which need not
    contain b.
  * Say "uniformly for all X in the range".
  * In §0 Result, write "for every X with exp(exp(10²⁰√Z log Z)) ≤ X ≤ p^.05" instead of "down to X=…".
* **P5 (§5 rounding sentence).** Rewrite it as: "O(1) error per class mod `BP²`; total relative rounding
  `≤(Σ_lists P²)B/X=X^{−1+o(1)}`".
* **P6 (§4).** Say explicitly that the retained q are (t-proportion) minus (o(1) discrepancy failures), and that no joint
  equidistribution is used.
* **P7 (notation, §§3–6).** Rename the clashes:
  * V: the §1/§4 cofactor vs `V=⌈10¹⁴Z(logZ)²⌉` in §6;
  * t: the split prime (§4) vs the annihilator divisor (§5) vs the ω cutoff (§6);
  * U: the §3 cutoff vs the shifts `U_i` vs CHARGE's U;
  * Z: `log T` vs WIDE's roughness `Z=exp(l^{.95})`, which §3 imports ("same … roughness");
  * A: `A∈{1,p}` vs the smooth part;
  * D: this D vs CHARGE's D;
  * also `(n|p)` vs `(·/p)`.
* **P8 (§3 last bullet, minor).** Display the outcome of the Chebyshev step: exception `O(1/(|𝒮|m₀))=O(T^{−1.998})`
  and count `≥|𝒮|m₀/24`.

## 5. Coverage

**Checked:**
* §0 and the screens;
* §1 line by line, independently re-derived;
* §2 statement;
* §§4–6 line by line, including all three locks, every listed constant, the column and parity argument, the shift-law
  conditioning, the deletion ledger against `|Ω|/T`, the thinning and the Cauchy step;
* §3 at parameter-ledger level against the WIDE text;
* the toy chain replay (13 chains, exact minima at all three levels).

**Not checked:**
* the Hughes, CORREL §§2–4 and WIDE §2 internals beyond their stated parameters, and in particular the "only GRH log
  factors" assertion (P2);
* DENSE §2's t-pool reciprocal sum and BIT §2, as quoted;
* HARMONIC §3 beyond the Euler-product step re-derived here;
* the GRH equidistribution claims as computations;
* the Lemma's probabilistic covering at any size (no toy is possible);
* any asymptotic-range instance;
* priority and novelty, including the HEIR comparison.

**Triage: NULL (partial descent input). STATUS delta: none.** A FRONTIER §7 or MICRO-line update at export may record
the extended unconditional two-drop range.
