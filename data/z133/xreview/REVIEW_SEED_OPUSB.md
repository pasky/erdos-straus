# Hostile review B of z133 SEED (`notes/z133/SEED.md` at `495db1976`)

Reviewer: Opus 5.5 (Claude). The author is Astra (GPT), so this is a cross-lab review. I read the note with `git show 495db1976:notes/z133/SEED.md`. Its inputs are at `64dabdfcc`: WIDE §§0–3, PRIMITIVE §§0–6, CUT §§0–4 and KIT §§0–1. I also read Hughes `h.txt` lines 1380–1790 and 2040–2370, which cover §4 (4.1)–(4.4), Lemma 27 with the proof of Thm 24, the (8.5) good-state count and the major arcs (8.13)–(8.15). The PDF SHA-256 is `a30be129…c5bda`, matching WIDE §0. The SEED commit adds no scripts or data. The lane diff `64dabdfcc..495db1976` touches only `notes/z133/SEED.md` for this lane.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL is agreed, with STATUS delta none. I found no mathematical error. The new step in §2 is correct as far as I can verify by hand and by a toy replay. The fixes are about scope and form: the X-scale dichotomy needs to be compared with KIT, the numeric vacuity should be stated, an undefined term needs defining, and there is a name collision and a dangling pin.

No CLAIMED proof of ES is made or implied. The note says "No new ES coverage is asserted", which is correct.

## 1. What is new, and whether it is right

### 1.1 The code bound (§2): checked line by line

Hughes's Lemma 27 for `I≠∅` (h.txt ≈1740–1758) fixes the largest excited prime `p*`. It then uses (4.3) to make `DZ` unique. This needs the spacing condition (U5) `w_{i+1}≥8c w_i`, so that `#{DZ}≤exp(w_{i*}/6)`. Hughes states at (U5) that the spacing is "used only for good states". I confirmed that the only use is in the (8.5) count (h.txt 2052–2065).

SEED replaces this with the following. Suppose two successful (omission, excited tuple) pairs agree on a band set C with `|I∖C|≤⌊k/10⌋`. Then:

* Every excited `b_i`, i∈C, fixes `h mod b_i`. It uses only `z′`, `P=∏G′`, `b_i` and `λ′_{b_i}`, because `j=P−Db≡P≢0 (mod b_i)` holds for both tuples: `b_i | b` in both, and `E′∩G′=∅`. By CRT, `h≡h_C (mod H)` with `H=∏_{i∈C} b_i`.
* Write `h=h_C+Hk` and `j=P−D Z₁ H T_f`. The window `h+jr∈[1/16,16]` divided by H gives `k+(h_C+Pr)/H−DZ₁T_f r ∈[1/(16H),16/H]`. Subtracting the two copies gives `‖(DZ₁−D′Z₂)T_f r‖≤16/H<100 e^{−|C|W}`. **Checked.**
* Test (3) then forces `DZ₁=D′Z₂`. Unique factorization (G′ is disjoint from E′) fixes the omission and the tuple. So projection onto any fixed `k−⌊k/10⌋` positions is injective. The count is `≤B_*^{k−⌊k/10⌋}≤B_*^{.9k+1}`, which holds for all k. For k<10 it is just the C=I case, which bounds the omission count per tuple.
* **Bad measure.** For m=|I∖C| the exponent is `4mW−(k−m)W=(5m−k)W≤−kW/2` (checked: the max of `(5⌊k/10⌋−k)/k` is exactly −1/2). For k=1 the only case is C=I, giving `e^{−W}`. The factors `(J+1)^{2K}`, `2^k` and 200 are `e^{o(W)}`, since `K log λ=λ^{o(1)}` and `W=l^{.01}/2`. The free tuples have total mass 1. Markov at `f^{−.25}` then gives `f^{−.75+o(1)}`. Summing over `2^K` sets I gives `≪f^{−1/3}`. **Checked.**
* **(5).** Per band, the log of `(3K)·B_*^{.9}/(J+1)` is `−.01 log λ+1.9 log K+O(1)`. The extra `B_*·16` costs `.4 log λ+o(log λ)`. So (5) holds once K is at least about 200 and `log K=o(log λ)`. The k<K cases are dominated by k=K. **Checked.** The window is tight: dirty needs `.9·.40<.37`, and the trace needs `.37+o(1)<.40`. Both hold.
* The rest of Lemma 27 still holds. The comparison term uses only (6.1) with *some* excited prime above f, and SEED is right that it need not be the largest. Lemma 26 uses only the first test. The normalizations `V_i≥1/(3K)` cost `(3K)^K=U^{o(1)}` because `K log K=o(log U)`. Mertens gives `1/(3K)≤V_i≤2/K` with error `O(1/W)=o(1/K)`.

The new idea removes WIDE/PRIMITIVE's ceiling `K=O(w)` on the number of bands. Before, the dirty saving was `≈K log J≈w²`, which had to beat `log U≈Z(log Z)²`. That forced `w≫√t log t` in PRIMITIVE. Now the saving is `≈.01 K log λ` with `K≍Z/log Z`, which only needs `w≳(log Z)³`. **This diagnosis is correct.**

### 1.2 Transfer and major arcs (§3): ledger level only

I checked these exponents:

* `log d₀≤2WKJ=λ^{.38+o(1)}`;
* `log Y′≤2KW≤λ^{.02}`;
* path log `RK(J+1)λ^{.02}=λ^{.79+o(1)}=o(λ)`;
* `(d₀Y′)^{1/(2R)}=O(1)` and `KJ log λ=o(R)` in (8.11);
* `R log U=o(λ)`.

The major-arc replacement swaps Hughes's first-band-prime extraction (`V₁^{−1}≪_c1`, h.txt 2340–2347, which is false here) for the high-moment device of WIDE §7 / CUT §3. I recomputed the mean-value bound `x²U^{2Aj}(j!)^K(e^{O(K log 3K)}/Y′)^j`. The coefficient count `(j!)^K` holds for disjoint bands. The log size is `o(λ)` because `log Y′≥W≫λ^{.01}`, so `j≤λ^{.99}`, and `x²/Y′^j≤4^{j+1}Y′`.

* The GRH saving on N_β needs `L≤x^{.0011}`. This holds at both scales, since `Y≥X=L^{1000}`.
* The modulus off p is `4U⁴T_arc<p`.

I did **not** re-derive Lemma 26's lattice step, Lemma 31's coordinates, the (8.8)–(8.9) cube and boundary argument with the new test family, Lemma 35, or CORREL §6. The claim that the test-family boundaries are `exp(o(λ))` in number and size is plausible. It has the same form as in WIDE (integer multipliers `≤exp(O(KW))`). I did not reprove it.

### 1.3 Progression moments (§4)

* `m₀≥exp(−K log K−O(K))≥T^{−.01−o(1)}`. Checked, since `K log K≤.01Z`.
* The classes mod `4suB` are `≤4U³`: `log 4U³=3·10¹²Z(log Z)²` exceeds `4Z+4·10¹⁰Z(log Z)²`.
* The identity `u n_s+u−s=s n_u` holds. ν≠0, and `|ν|≤S≤U`.
* Both lengths are `≥x^{1/6}`, since `k∈(Y^{.18},Y^{.19}]` and `x=Y^{1+o(1)}`.
* Truncation `r=⌈100 log U⌉`: the tail is `exp(−r log r+O(r))≪U^{−20}`, and the term count is `exp(2rW)=Y^{o(1)}`.
* Chebyshev gives `O(1/(Sm₀))≤T^{−1.98}`. The negative mass is `≥|𝒮|m₀/4`, which gives `≥T^{1.9}` distinct s after `W₀≤6`.

All checked.

### 1.4 Supply and interfaces (§§1, 5)

**Lift algebra in (2), by hand:**

* Integrality at all three levels, using `4H≡1 (m)` and `4bs≡1 (n)`. At level 1, `g₀p+4H²b²≡g₀p(1−16H²)≡0`.
* `k_i≡3 mod 4` at each level. This uses p≡1 mod 8 (all six Mordell classes) and `r≡3 mod 8`, in both parities of H.
* `r x₀=p(r+1)/4+H²` and `x₁=HV₁`; also `x₂=bsV₂`.
* The gcds `(H,x₀)=(b,V₁)=(c,V₂)=1`, using `(H,(r+1)/4)=1`, `r∤H` and `(a,c)=1`.
* After squarefree reduction to `(e,au₂)`, the debt stays c.

**Toy replay** (script below): 142 instances at p=2521, 3361, 7561, 9241. It checked the identities, credits and debts by gcd at all three levels, with 0 failures. This does **not** check minimality. The size claims (`k_i<p` etc.) are asymptotic and fail at toy sizes, so they were skipped.

**Interfaces:**

* The launch counts in (1) match CUT §2 and PRIMITIVE §4 exactly. Relative error `Y^{−.466+o(1)}=−.5+.034` uses `L≤Y^{.001}`.
* Discrepancy: `log R₀≈4.04·10⁵ Z log Z<10⁷Z log Z`. Primes of P dividing a frequency `≤e^{2·10⁷Z log Z}` number `≤6.7·10⁵Z=o(J₀)`.
* E-test: `.51^{100Z}=T^{−67.3}`; `τ(E)=T^{69.3}`.
* Union over `s,e,M,` residue: `T^{73.3}` (about `T^{74.3}` with a length-`Y/(2T²)` interval grid). This is `≤T^{75}`, against `T^{−300}`. OK, but the margin is only `T^{1.7}` beyond the stated 75 if interval positions are counted separately. Harmless.
* PRIMITIVE §1 hypotheses: `K≥10⁵ log Z` and `r_i≥e^W≥exp(Z(log Z)³)`.
* §6-type thinning: `V₆,t₆` dominate `log B≤4·10¹⁰ t(log t)²` (10¹⁴ vs 4·10¹⁰ coefficients). The count `exp(O(t log t[log t+log(L/l)]))` is consistent with Cauchy.

**Use 1 (Z=t):** `w²≤Z` can be dropped. What is actually needed:

* `log U/w→∞`: true, since `w≤t` and `log U=10¹²t(log t)²`;
* `K,log U=λ^{o(1)}`;
* `l+Z=O(T)`, since `T=L`;
* deletion `T^{−1.95}=o(1/L)`.

**Use 2 (Y=X, Z=w⁴):**

* All §1 constraints hold asymptotically: `w≥10²⁴·64(log w)³` and `w⁴≤t`.
* The deletions `T^{−1.95}=o(1/(l n_*))`.
* The bank counts `D₀=C2^{J₀}/R₀` and `∑|A_i|≫ND₀` match KIT §1's proof verbatim.

**Main scale claim.** The new floor is `log Y=exp(10²⁴(log t)³)`, against PRIMITIVE's `exp(10²⁰√t log t)`. It is an asymptotic improvement. It exceeds every power of t, is below `exp(t^δ)`, is not polylogarithmic, and is far above X. **Checked.**

## 2. Challenges and failure points probed (none fatal)

1. **Could (3) be vacuous or self-defeating?** No. The pair count `exp(4mW)` against `exp(−|C|W)` precision gives a net `exp(−kW/2)`. This holds because only `≤k/10` positions are free. With a fraction 1/4 or more the bound would fail: at `m=k/4`, `5m−k>0`. So the 1/10 choice is essential and sufficient.
2. **Does the line condition at a common prime depend on the differing coordinates?** No. `j≡P` modulo every excited prime of either tuple. I verified numerically: in a toy model with `z′=e₁`, `w_{z′}=(0,1)` and a window enlarged to `[1/16,3000]`, 300 random instances gave 5,999 successful tuples and 66,117 pairs agreeing on some C. All satisfied `‖(DZ₁−D′Z₂)T_f r‖≤3000/H` (0 violations). This checks the algebra only.
3. **Does Hughes use the spacing elsewhere?** By (U5) only in good states. The other implicit use is `V_i≍1`: in Δ, `Ym(a)`, `V₁^{−1}` in the major arcs and `∏V_i^{−2}`. SEED charges all of these as `(3K)^{O(K)}=U^{o(1)}` or replaces them, as with the major-arc first band.
4. **Is `K log λ≥10⁸ log U` right?** It needs `w≥10²²(log Z)³`. The assumption is `10²⁴`, a 100× margin.
5. **Is the use-1 floor consistent with `w≤t` at the top end?** Yes: `l≤.05L` gives `w≤t−3`.
6. **Prime-modulus aspects:**
   * Nonprincipality: all auxiliary moduli are `<p`.
   * `(H,p)=(c,p)=1` by size.
   * `(n/p)` against `(−p/n)` uses p≡1 mod 4.
   * `(r/n_s)=1` for `r|b`: with n≡3 mod 4, `(n/r)=(−1/r)`, so the two reciprocity signs cancel.
   * F1: at a square, there are no split launch primes ≡3 mod 4.

## 3. Required fixes (by location)

1. **§0 Result and §1 "Two uses", item 2 (scope relative to KIT).** KIT §1 already proves the same X-scale dichotomy with bank threshold `⌈exp(w^{1.2})⌉` and the same `D₀`, using spaced bands. SEED's version is a *variant*. It gives larger banks (`exp(w⁴)`) at the price of a weaker diffuse count `|Ω|/(l n_*)`. It becomes possible only because comparable bands allow `Z` beyond `w^{2−ε}`. Say this explicitly. Also say that any `Z` with `w²≤Z≤t` and `w≥10²⁴(log Z)³` works, so w⁴ is a choice. State that no KIT §§2–7 consequence of the larger banks is derived. As written, "either two strict decreases or KIT §1-type banks…" reads as if the dichotomy were new.
2. **§0 "a changed tag count".** This term is undefined; it does not occur in KIT. Presumably it means that J₀ (hence D₀) changes with Z. Define it or delete it.
3. **§0 Scope: numeric vacuity.** Add a sentence like WIDE/CUT/KIT's "Numerically vacuous". The improvement over PRIMITIVE starts only at `t=log log p≳1.1·10¹⁴`, since `10²⁴(log t)³<10²⁰√t log t` there (my computation). `K≥10⁵ log Z` with `K=⌊.01Z/log Z⌋` needs `Z≳5·10⁹`, and (5) needs K≳200. "No adoption of an effective onset" is not the same statement.
4. **§1 parameter box against Use 1.** The box imposes `w²≤Z≤t`, but the headline use violates `w²≤Z` and §5 then removes it. List in §1 the conditions actually used (`Z≤t`, `w≤t`, `log U/w→∞`, `w≥10²⁴(log Z)³`) rather than a box that does not cover the main result.
5. **Links and names.**
   * [RESONANCE] points to `notes/z133/RESONANCE.md` at `49e340ed9`. That commit is not an ancestor of `495db1976`, and the file is absent there. Mark the link "resolves on integration".
   * `notes/z126/SEED.md` already exists and is quoted in FRONTIER and WAVES. `git grep SEED` (the AGENTS §5 consistency duty) will conflate the two. At export, always cite this note as `z133/SEED` (or rename it).

## 4. Recommended (non-blocking)

* **§2, after (5):** add one sentence. For k<10 the bound is the C=I case, which makes the omission unique. The per-sector bound is monotone in k up to k=K.
* **Notation.** P, D, B, T, Z and W are each reused between §1 and §§2–3: launch product vs `∏G′`; square bank vs omission product; `R₀P` vs `B_*`; `e^Z` vs `T_f`; spacing vs `Z₁,Z₂`; band scale vs `W₀`. §2 says the notation is local, but §4 uses §1's P again. A one-line reset at the start of §4 would help.
* **Label.** "CONDITIONAL on GRH and correctness of the internal Hughes adaptations" is accurate. Like KIT, also say that the bank branch of use 2 needs no Hughes. "No Hughes input for the launch alone" nearly says this.

## 5. Triage

NULL is agreed. PRIMITIVE's scale appears only in WAVES, not in STATUS §1, so improving its scale stays WAVES-only by precedent. The code-type dirty bound for comparable bands is a reusable method input. A WAVES line should name it, so that later lanes do not rederive WIDE's `K=O(w)` ceiling as a barrier.

STATUS delta: none. FRONTIER: optionally, a scoped line noting that the WIDE/PRIMITIVE band-count ceiling is removed (CONDITIONAL, z133/SEED §2), after a second review.

## 6. Coverage

**Checked:**

* §0 labels, scope and screens;
* §1 in full: lift algebra by hand plus the toy replay;
* §2 line by line, plus the toy replay of the subtraction step;
* §3 at ledger and exponent level against Hughes pp. 23–28 and 32–37;
* §4 in full at parameter level;
* §5 interfaces against PRIMITIVE §§1,4–6, CUT §§2–4 and KIT §1;
* §6 diagnosis;
* the numeric ledger.

**Not checked:**

* CHARGE §3 locks (taken as input);
* the DENSE §2 launch-prime supply;
* the CORREL §6 GRH estimate;
* WIDE §7 internals;
* the PRIMITIVE §1 lemma proof;
* Hughes Lemmas 25, 26, 31, 34 and 35 and the (8.8)–(8.12) boundary and cube arguments with the new tests (only their parameter ledger);
* the Erdős–Turán and cosine-product details (only the exponents);
* external GRH/Lean claims, priority and effective onset.

**Replay scripts** were run in a `mktemp -d` scratch dir `/tmp/seedrev.KoA1S4`, under `ulimit -v 2000000` with a timeout of 60–100 s, in one process each:

* `toy.py` (sympy): the lift identities, 142 cases, 0 failures;
* `code.py`: the code-step algebra, 66,117 pairs, 0 violations;
* `ledger.py`: exponents, union count and crossovers.

They are not committed, since they check identities only.
