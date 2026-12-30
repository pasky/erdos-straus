# Hostile cross-lab review: z133 ROUTE at `cd5d25f0f` (Opus)

Reviewed: `git show cd5d25f0f:notes/z133/ROUTE.md` (the only file in `64dabdfcc..cd5d25f0f`; no scripts or data in the diff).
Interfaces read: [CHARGE](../../../notes/z129/CHARGE.md) §§1,3,4; [MICRO](../../../notes/z131/MICRO.md) §5;
[CUT](../../../notes/z132/CUT.md) §1; [SCARCITY](../../../notes/z128/SCARCITY.md) §§1–2,4.1; FREESLOT (`aa71c0fd3:notes/z133/FREESLOT.md`, sibling
branch, §§0–1 only).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. Every deduction I checked holds. The fixes concern scope
statements (Type I, the "last arrow only" reading, direct x), one dangling reference and the completeness of the labels.
**Triage agreed:** BARRIER-SCOPED for §3. Merge by root cause with the SCARCITY reverse-count/planted-divisibility line,
not as a new FRONTIER §6 root cause. §§1–2 are NULL. STATUS delta: none.

## 1. Section 1 (receiver tests): correct, mostly classical

* The equivalences `k|d+v` (II) and `k|pd+v` (I) at `x=Gdv,u=d`, the denominators `x,pGdj,pGvj` and `x,pGdj,Gvj`: checked by hand.
* FREESLOT receiver with `G′=16g,u′=b/(16g)`: `N=p+4G′u′²`, `b|x′`, `N≡p mod 4b` (needs `16g|b`), `N/r≡−1 mod 4b`, hence `r≤N/3<p`
  and `r≡3 mod 4`. Since `d′=u′`, the credit is exactly b and the **debt is one**, so this lift is an ES solution. That is
  the intended reading of "pays".
* Changed launch: `x=k(m+1)/4−gz²`, `(z,k)=1`, `d=(z,(m+1)/(4g))`. CHARGE §3 (2) with `t=m`, `R=gz²`: the left sides are
  `≤p^.60` and `≤p^.36` against `k≥p^.94`. Correct.
* "Any n|N in class −1 or −p mod b" is the Elsholtz–Tao criterion, as MICRO §5 already says. `n=N` is impossible
  because `N≡1`, `n≡3 mod 4`. Correct; nothing new is claimed.
* **Replay** (`t1.py`, scratch): 60 Mordell-class primes in `[10⁶,1.4·10⁶]`, `g∈{1,2}`, `b≤48g` with `4g|b`. I checked
  1,867 changed-launch levels (integrality, 3 mod 4, the x identity, the gcd identity) and 695 classical receivers plus
  13 FREESLOT receivers. Each one gives the exact identity `Σ1/den=4/p` (Fractions).

## 2. Section 2 (prescribed launch class): correct

* **Launch prime.** `t≡3 mod 8` makes `f=(t+1)/4` odd. `t≢−1 mod r` for odd `r|M` gives `(f,M)=1`. At most 10 primes
  `>p^.001` divide M. The main term `(p^.001/8)∏(1−1/(r−1))` is right: the 8-class gives 1/4 and the sign gives 1/2. Every
  factor is ≥1/2, and `2^ω(M)=p^{o(1)}` against an error of `p^.0005L²` per term. The twist is ramified at p. Correct.
* **Classes.** `m≡1 mod f` gives `2H≡1 mod f`, so `(H,f)=1`, and `t x₀=pf+H²` then gives `(H,x₀)=1`. The t-class is
  `m≡−1±2√−p`, and at most one root is 0 mod t. The moduli `4M,f,t` are pairwise coprime. `Q≤p^{.012+o(1)}`.
* **Exponents.** `(L^−9)^{J−2}=p^{−.0225}` against `φ(Q)≤p^.012`. In the Fourier step, `(L^−9)^{7J/8}=p^{−.0196875}`
  against `BQ≤p^{.00625+.012}=p^{.01825}`. The margin of `.0014` is positive. So M could go up to about `p^.0134` and no
  further: the stated `p^.01` is safe but not loose. `h≤exp(.005J)` has `o(J)` prime factors `≥L^20`.
  `(1/√2)^{J/8−o(J)}=exp(−.0433J)≤exp(−.04J)`. Markov, the union over h and Erdős–Turán give `O(exp(−.005J))` against a
  normalized interval of `≥exp(−.002J)`. All verified.
* **The conditioning argument.** The Q-class of `m=Bm′` is a class of `m′` mod Q, and B is coprime to Q. Dropping
  distinctness after restricting to units gives an upper bound, so "1+o(1) times the uniform-unit mean" is legitimate.
* **Replay** (`t3.py`). Over all sign vectors, `|E e(hj/m)|=∏|cos(2πh D⁻¹ s_q (m/q)⁻¹/q)|` for `c=a+Dj`. Checked for
  11,310 cases (`m` a product of 2–5 split primes, D∈{1,5,7·16,16,48}, h<40); the maximum deviation is `1.4·10⁻¹⁴`. The
  unit-averaged `cos²` is at most `.4983` for every odd prime `q<300` and unit a.
* **Transfer.** `m x₁=H(p+Hc²)`, `(m,H)=1`, `x₁=HV`, `(c,V)=1`, `d=H`. CHARGE §3 (2) at both levels: at k₁ the left sides
  are about `p^.7` and `p^.5` against `p^.95`; at k₀, `x₀/k₀≈t/4=p^.001`. `W>1` holds at both. Correct.
* **Replay** (`t2.py`). I built 4 toy launches at `p≈10²⁶` with `M∈{35,13}`, `D∈{5,16,48}` and `16|a` where required.
  t was prime, `≡3 mod 8` and split; m was a product of 2–3 split primes in the Q-class. In each, `H≡v mod M`, `c≡a mod D`,
  `t|p+4H²`, `(H,x₀)=1`, `x₁=HV`, `(c,V)=1` and `(Hc,x₁)=H`. A brute-force search found no lift of either type with debt
  `<min(H,2000)` at k₀ or `<min(c,2000)` at k₁. That is **capped**, and it is not a test of the lock, since (2) fails at
  toy scale. The toy c is the least root in the class, not from the (1) interval.

## 3. Section 3 (negative theorem): correct as stated; scope must be sharpened in §0

* **Rankin with σ=1/22.** `log∏(1−r^{−21/22})^{−1}≍(logP)^{21/22}/log logP=o(logP)`. Correct. The exponent is
  conservative: σ=1/21 still gives `o(logP)` (about `logP/log logP`), so `.049/21` would also do. This is optional.
* **`(c,m)=1`.** It follows from `m<p`, m odd and `m|4p+c²`. Correct.
* **Case 1.** Here `x=Aw` and `p=4Aw−k`. Take `c₀=(c,16A)`; then `c₁=c/c₀` divides w. The congruence mod m is linear in
  w, and `(c₁,m)=1` makes the CRT work. Rounding is absorbed because `W≥P^.15>mc₁≤P^.111`. In the gcd sum, `d|A`
  forces `d≤A≍P/W`, so the `+1` terms are harmless. Correct for II (G large) and for I (v large).
* **Case 2.** I verified `p=(4Gut−ε)w−4Gu²−(1−ε)t`, `(v,t)=1` from `(u,v)=1`, the gcd sum over `4a−ε` with `a≍P/W`,
  and `W≫P^.2125`. The reduction to `(u,v)=1` before the G split is consistent. Correct.
* **The H clause.** There are `O(P/H)` multiples, each with `P^{o(1)}` primes by the SCARCITY §1 reverse count, covering
  both types. Correct.
* **Replay** (`t4.py`). At `P=2·10⁴` I enumerated all 86,725 coprime Type II payments with `x∈(P/4,P)` and p prime. The
  case-2 identity holds in both orientations for each, with `(v,h)=(v,k)=1`. A toy count of exceptional p per smooth m
  (for example m=55: 482 of 1,941 primes, with `C=60`) is **not informative**: small `c|16` dominates and the `P^{o(1)}`
  factors swamp the scale. It is neither evidence for nor against the theorem.
* **Sanity heuristic.** The expected number of `(m,c,n)` triples per p, with n a classical receiver, is about
  `P^{−.0024}·Σ_c 1/c`. This is consistent with the theorem; I see no hidden contradiction.

**Challenges and scope issues (substance).**

* **(S1) Type I is only partly excluded for c.** Type I exits with `c|16x` in which every representation has `v<P^.15`
  (so `Gu≳P^.85`) remain open. I tried the alternative linearizations. In `jp+1=4Gu(vj−u)` with G free, rounding fails
  when j is large. With `(G,v,k)` fixed, the congruence in u is quadratic. With `(G,v′,j)` fixed and u free, rounding
  needs `U≫jmc`. None closes the gap in general. The Theorem states this, but §0 and the heading do not, and §0's
  "neither H nor c can go directly into a Type II payment" is easy to misread as covering all exits.
* **(S2) Only the final arrow is barred.** §3 excludes a smooth-label debt going **directly** into a payment (debt one)
  at a direct x. It does not exclude a further strict-drop arrow out of c from a non-smooth construction, such as HUB or
  CUT, followed later by a payment. For FRONTIER's "sustain whole-debt decreases" item, the correct reading is: *the
  arrow into payment cannot have a CHARGE-§4-type smooth label in `[P^.049,P^.051]` at its tail*.
* **(S3) Only direct x is barred.** The barrier is limited to `x=(p+k)/4` with `0<k<p`, as the Theorem says. Solutions
  whose c-carrying slot is not a direct level (k≥p, or p|slot) are outside it. This is consistent with the framework's
  notion of credit, but §0 should say "direct".
* **(S4) The root cause is sparsity of labels, not smoothness as such.** The proof uses only `Σ_{m∈S}1/m≤P^{−δ}` and
  `m·c≤P^{.15−ε}`. Non-smooth m with `Σ1/m≍logP` gives nothing. Stating it for any sparse S with `m≤P^{.09−ε}` would
  make clear that this is the SCARCITY reverse-count root cause with a moving congruence. That helps the FRONTIER §6
  merge. Optional.
* **(S5) Novelty is modest.** The new ingredient, a congruence `m|4p+c²` priced jointly with `c|16x` through a linear free
  variable, is genuine. It is still a power-sparse-label counting barrier of a known type. I saw nothing that would need a
  priority claim, and none is made.

## 4. Required fixes (by location)

1. **§0 Scope, after "In §3 the excluded payments…".** Add: "For c, Type I is excluded only for representations with
   `v≥P^.15`. Type I exits with `Gu≳P^.85` are not excluded. H is excluded for both types." (S1)
2. **§0 Result / Scope.** State that only the **last arrow** (a smooth-label debt directly into debt one) at a **direct**
   x is excluded. Intermediate smooth arrows followed by non-smooth arrows, and non-direct slots, are not excluded. (S2, S3)
3. **§1 first paragraph and §2 "16|c".** "FREESLOT" has no link, and the note is not in ROUTE's tree; it lives on a
   sibling branch at `aa71c0fd3`. Link `[FREESLOT](FREESLOT.md)` §1 (3) and give its commit, or say it is a parallel z133
   note. §1 re-derives the test, so this is a pointer fix only.
4. **§0 Label, §2.** List the inputs actually used, as CHARGE §0 does: the smoothed GRH explicit formula, PNT for the split
   mass and the DEFECT §3 projection (CHARGE §4 adaptation). Note that t is now of size `p^.001`, not `≤L^8`.

**Optional.** (a) Give the Rankin exponent as `.049/21` or better. (b) Generalize §3 to sparse label sets (S4).
(c) Record the margin of the M range: `M≤p^.0134` is the limit of this argument.

## 5. Coverage and what was not checked

* **Checked line by line:** §0, §1, §2 (exponent level), §3 (full).
* **Independent replays** (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, each run ≤90 s; scripts not committed
  per the task, md5 `t1 d3ce248b…`, `t2 a2a75914…`, `t3 ef81623a…`, `t4 b844d5f4…`): as quoted above.
* **Not checked:**
  * the GRH inputs or the DEFECT §3 projection, re-derived (taken from the CHARGE reviews);
  * the CHARGE §3 lock proof itself (prior Opus reviews A–E);
  * any asymptotic-scale toy of §2 or §3;
  * FREESLOT beyond §§0–1;
  * whether a Type I small-v closure exists;
  * priority.
