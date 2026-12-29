# Hostile cross-lab review of z130 HEIR (Opus, independent)

Target: `notes/z130/HEIR.md` at `bdaa9c043` (Astra-authored). The diff `17a4f6ec8..bdaa9c043` touches only this note: there are no
scripts or data. Inputs I read at `17a4f6ec8`: SIGN §§1–4, BIT §§1–2, CHARGE §3.

**Verdict: ACCEPT-WITH-FIXES.** The main theorem (§§1–3: a heir in a prescribed next-stage class at every stage-i integer
after any successful test) and the launch (§4) hold at the level of rigour of SIGN and BIT. I found **one false
statement**: the stage-1 count in the §1 theorem, first bullet. It does not affect any deduction. There are some form fixes.
This is no CLAIMED proof and no major flaw. Triage NULL / STATUS delta none is appropriate.

## 1. Required fixes

1. **§1 theorem, first bullet: the count exponent is wrong.** "There are `p^{.05−o(1)}` distinct stage-1 b" is false. Every
   stage-1 b with a preceding pair lies in Ω, and `|Ω|∼X 2^{J₀}/(M₁P₀)`. Here `P₀` is a product of `J₀=⌊L/(4000w)⌋` primes
   of size about `L²⁰`, so `log P₀∼20wJ₀=L/200` and `P₀=p^{.005+o(1)}` (BIT §1 says the same). §4 delivers `≫|Ω|/w`. The
   bullet should read `≫X₁2^{J₀}/(M₁P₀ log L)=p^{.045+o(1)}` distinct stage-1 b. Nothing downstream uses `.05` here. "All
   debts are `p^{.05+o(1)}`" in the last paragraph of §1 is correct as written.

## 2. Recommended (form) fixes

2. §3, in the definition of `u_l`: "`(n/l)^{-1} mod l`" collides with the Jacobi-symbol notation used throughout the note.
   Write `ñ_l` for the inverse of `n/l` mod l, or similar.
3. §4, "Its squarefree part": "squarefree part" should be defined as the product of the primes of odd exponent in f, not
   rad f. The argument needs the former: `(r/f)` only depends on it, and property 1 is then applied to it. The same wording
   ("the squarefree part of n") earlier in §4 is fine under this definition.
4. §0 Result and §1, "equivalent to *any* direct II lift": say "to the **existence** of any direct II lift". Also note that
   the forward direction (lift ⇒ (1)) is the general SIGN §4 reciprocity test. The new content is the reverse direction
   *with* an exact-minimum heir in the next class, and the §0 sentence currently reads as if the sign equivalence itself
   were new.
5. §0 "Legendre signs": the symbols `(−p/f)` are Jacobi symbols, equal to `(−1/f)(f/p)`. Either is fine; just be
   consistent with §1 ("Symbols are Jacobi").
6. §0 Label: list the elementary probabilistic inputs that are actually used (second moment/Cauchy–Schwarz, Markov,
   Fourier inversion on `(Z/P)^×`), as BIT's label does.

## 3. Line-by-line checks (by hand)

**§1 set-up.** `T=p`, complementary label `n=(p+4Gu²)/k`. From SIGN §1, `Gd|x` gives `k≡−p mod 4Gd` and `4Gu²≡0 mod 4Gd`,
so `n≡−1 mod 4Gd` and hence `Gd|(n+1)/4=bs`. ✓

**Equivalence (1) ⇔ existence of a lift.**
* (⇒) From `kn=p+4Gu²` we get `−pG≡(2Gu)² mod n`. This is a unit, because G divides bs and a prime dividing both u and n
  would divide p, but `n<p`. So the squarefree part g of G divides bs, and `−pg` is a QR at every prime of n.
* (⇐) Over F₂, the target vector `((−p/l))_{l|n}` lies in the span of the columns `((r/l))_{l|n}`, r | bs prime (2
  included when bs is even), iff it is orthogonal to every annihilator. Annihilators are exactly the subsets of primes of n,
  i.e. the squarefree `f|rad n` with `(r/f)=1` for all such r. This is (1) verbatim. Odd prime powers lift by Hensel. ✓

**§2 banks.**
* Property 1: the Jacobi symbol `(·/f)` is a nonprincipal character mod f for odd squarefree `f>1`. The GRH prime-sum error
  at `Y=L⁴⁰` with modulus `≤exp(.02N)`, where `N=J w³=o(L)`, is `o(1)` relative to the main term. Each draw then has
  probability `≤.51`, and the union over `f≤exp(.01N)` gives `exp(.01N)·.51^N→0`. ✓
* Property 2: `E_a ξ(a)=∏(1+ξ(r))/2`. By the second moment, the mean absolute value per draw is
  `≤√(1/2+o(1))<.72`. Then TV `≤∑_{ξ≠1}|ξ̂|`, `φ(P)≤exp(O(Jw))=exp(o(N))`, and Markov at `exp(−.08N)` gives failure
  probability `exp(o(N)−.248N)`. ✓
* Collisions: about `(∑N_i)²/π(L⁴⁰)=o(1)`. ✓
* CRT (2): 4s is invertible mod `P_{i,s}²`, the banks are disjoint, and `4bs−1≡P mod P²` forces `v_l(n)=1` for every
  `l|P_{i,s}`. So `ω(n)≥J_i`. ✓
* Exponents:
  * `w^{6R}=exp(6R log w)≤L^{.24}`, so `J_R≥L^{.56}`.
  * `log M_i≈120 J_i w⁴+60 J_i w³+log M_{i+1}`, and `log M_{i+1}=O(J_i w^{−2})=o(J_i)`.
  * `X_{R+1}=p^{.05}exp(−O(L^{.8}))`. ✓
* Lower cutoff in (1): a nontrivial f in (1) is odd and squarefree. It is coprime to `D_i` because `D_i|b`, and `(r/f)=1`
  for every `r|D_i`. So `f>exp(.01N_i)`. ✓

**§3 mixing (the crux).**
* Both `(n,M_{i+1})=1` and `(n,r)=1` for `r|D_i` hold because n is `≡−1` modulo both moduli. ✓
* The root set of `c²≡−4pga²` is `a·{roots of −4pg}`, a bijection because a is a unit mod n. Then `z=(c−v)m^{−1} mod n`.
  By CRT, `z/n≡∑ (local residue)·(n/q^e)^{−1}/q^e`. Averaging over the independent sign at `l|P` gives
  `|cos(2πj a ρ_l (n/l)^{−1} m^{−1}/l)|`, the other prime powers are bounded by 1, and v contributes a phase. ✓
* Cosine second moment over the units mod l: `1/2−1/(2(l−1))`, so the mean is `≤1/√2`. At most `.02J/(30w)` primes of P
  divide `j≤exp(.02J)`. With the TV term, the mean is `≤exp(−.30J)`.
* Markov at `exp(−.1J)` and the union over `exp(.02J)·(N+1)` pairs `(j,m)` leave some a. Erdős–Turán with
  `K=exp(.02J)` gives discrepancy `O(exp(−.02J))`. ✓ The choice of a may depend on b, s and g; that is legitimate.
* Normalized length: `X_{i+1}/(M n)≥exp(−.001J−o(J))/(8S)≥exp(−.002J)`. The interval sits inside one period, since
  `Mr≪X_{i+1}` and `2X_{i+1}<mn`.
* Discarding `r|c` over all `r|D`: `∑1/r≤N/L⁴⁰=o(1)`, plus `N·exp(−.02J)`. That leaves
  `≥2^J exp(−.002J)/2>exp(.5J)` distinct c, because distinct roots mod n give distinct c in an interval shorter than mn. ✓
* `G=ga²|bs` because `D³|b`. `(a,n)=1` because `a|b`. ✓

**§3 exact lock.**
* `k=(p+4Fdc²)/n` and `x=F(p+dc²)/n`. `V` is integral because `dc²≡−4pF≡−p mod n`.
* `k≡3 mod 4` because `p≡1` and `n≡3 mod 4`. `0<k<p` because `4Gu²≤4F²c²=p^{.2+o(1)}`.
* `(c,V)=1` because `nV=p+dc²` and `c<p`. So `(u,x/G)=d(c,V)=d`, the debt is c and the credit is `Gd=F`.
* Canonical `(g,U=au)`: `(adc,a²dV)=ad`, so `W=c`.
* CHARGE §3 (2): `x/k≈n/4≤p^{.05+o(1)}`, `R≤p^{.2+o(1)}`, `W<p^{.05}` and `k≥p^{.95−o(1)}`. Both left sides are
  `≤p^{.7+o(1)}`. `g|x` and `W>1` hold. ✓
* Gain per round: `b/c>X_i/(2X_{i+1})=exp(.001J_i)/2`. ✓ `R=.04w/log w≍log₂p/log₃p`. ✓

**§4 launch.**
* BIT §2 with `b=v₁+M₁z`:
  * `(M₁,m)=1`, because the prime bands are disjoint and `q=p^{.045+o(1)}`.
  * The cosine factor is `ρ_l((P₀/l)q)^{−1}M₁^{−1}`. A fixed unit times an equidistributed q-inverse, so BIT's average is
    unchanged.
  * `X/(M₁m)≥exp(−.001J₀−o(J₀))/32≫exp(−.01J₀)`, using `log M₁=O(L^{.8}w⁴)=o(J₀)`. ✓
  * The k₀/k₁ locks and the `(b,I)=1` gcd do not use `B|b`. ✓
* Reciprocity: for odd `r|bs`, `(r/n)=(n/r)(−1)^{(r−1)/2}=(−1/r)(−1)^{(r−1)/2}=1`, and `(2/n)=1` since `n≡7 mod 8`. ✓
  `(−p/n)=−(n/p)`. ✓
* Second annihilator h: `n/h` is nonsquare unless `h=sqf(n)`, so `f=min(h,n/h)` is nonsquare and `≤√n`.
* Splitting f:
  * `f=et`: e divides P because `v_l(n)=1`.
  * t is coprime to `P_{1,u}` (`l|u−s` is impossible), to `P₀` (`l|1+64ps²` is excluded), and to `D₁³M₂`.
  * `t≥f*/e>exp(.009N₁)`.
* Reciprocity on the `⌊Jw⌋` tested primes fixes `t mod E` to a fraction of `2^{−⌊Jw⌋}`, with `log E=O(Jw²)≪log t`.
* Per class, `M₁P₀t≤p^{.03+o(1)}<X`. The total is `≪|Ω|SL2^{J−⌊Jw⌋}=o(|Ω|/w)`. ✓

**Scope and labels.** The §0 Scope, the Gap paragraph and NULL triage are honest:
* no favorable test is forced;
* tests at stage `≥2` may have several bits and get no deletion (the c's are adaptively selected);
* debts stay `p^{.05−o(1)}` and the total log gain is `O(L^{.8})`;
* the drops are between selected levels, not a minimum over levels (cf. CHARGE §3 "Other levels");
* there is no ES conclusion.

The F1–F4 screens are consistent. **Substantive critique:** the real advance over SIGN §4's "Missing step" is
inheritance of the prescription. Mixing via the square multiplier `a|D` at a *fixed* n works around the impossibility of
averaging over n. It does not touch the sign problem. At stage `≥2`, heuristically, a test with annihilator rank ρ succeeds
with probability about `2^{−ρ}`, and the note does not control ρ. A reader should not take the result as progress on
forcing a favorable bit.

## 4. Replays (scratch `mktemp -d`, uv, `ulimit -v 2 GB`, total about 40 s, one process; scripts not committed)

* **A, duality (1) ⇔ g exists.** 3,000 random (p≈10⁶, b<300, s≤5). Exact agreement: 1,634 fail, 1,366 pass.
* **B, brute-force "any direct II lift with label n" against test (1).** 25 Mordell-class primes in [2·10⁴,2·10⁵],
  every `n≡3 mod 4` with `n<60` (350 cases). For each case I enumerated all levels k and all `G|x` with `(kn−p)/(4G)` a
  square. Result: 0 mismatches (133 cases have lifts), and `G|bs` held for every lift found.
* **C, the HEIR construction.** 173 constructed lifts (`G=ga²`, `d=F/G`, `u=dc`) at Mordell primes in [10¹⁷,10¹⁹].
  * All identities were asserted: integrality, `k≡3 (4)`, `0<k<p`, `x=FV`, `nV=p+dc²`, `(u,x/G)=d`, credit F, and the
    canonical gcd `ad`.
  * The unrestricted minimum was brute-forced over both types, all `G|x`, all `d|x/G` and all `h<c`. It equals c in
    **all 173** cases, including all 19 cases where CHARGE (2) holds exactly in integers.
* **D, the CRT cosine bound in §3.** I compared the exact `|avg_roots e(jz/n)|` against `∏_{l|P}|cos(…)|`. Setup: P=11·13·17·19
  planted by (2), `a∈{1,2,3,5,7,23}`, `m∈{1,29,1147}`, random v, `j<30`. 12,876 checks. Maximum of (exact − bound) was
  −6·10⁻⁹, so the bound held everywhere (equality up to rounding at some j).

**Not checked:**
* GRH inputs and their uniformity;
* numerical existence of the banks;
* asymptotic mixing (toys cannot reach `exp(−.002J)` lengths);
* BIT §2's asymptotics beyond reading the modification by hand;
* onset, priority and Lean (deductions are not formalized).

The replays certify the algebra, the exact lock and the duality only, not the asymptotic claims.
