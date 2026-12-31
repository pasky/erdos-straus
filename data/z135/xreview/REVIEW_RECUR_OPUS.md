# Hostile cross-lab review: z135 RECUR (Opus, reviewing Astra work)

Target: `notes/z135/RECUR.md` at commit 8a02db753 (115 lines, the full pinned text; RECUR has no supplements). Diff
f5a0ead89..8a02db753 touches only `notes/z135/OFFSET.md` and `notes/z135/RECUR.md`. **No scripts or data accompany
RECUR**, so this review checks the argument and independently replays the elementary algebra. OFFSET.md is **not**
reviewed here.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and concern form and labels. No mathematical error was found. No ES
claim is made, and none is warranted. Triage NULL (prescribed-p partial) agreed; no STATUS delta.

## 1. What was checked by hand, line by line

**Exit (1) (VEER §6, face S, budget pC).**
* If `w=pC/T'` with `T'|C²` and `4T'≡−p (s)`, then `w≡−1 (s)`, since `C≡4⁻¹`.
* `B(w)|pC` follows primewise. If `v_r(T')≤v_r(C)`, then `v_r(gcd)=v_r(T')`; otherwise `v_r(gcd)=v_r(C)` and
  `2v_r(C)≥v_r(T')`. So `T'|gcd(pC,T')²`.
* The triple `pC, pC(1+w)/s, pC(1+1/w)/s` is integral. Here s is coprime to both u and v because `s|u+v` and
  `(u,v)=1`.
* J-claim: `v_q(q²B(J))=2+|2−l|`. This is ≤4 for `l≤2`, and equals `l≤v_q(C)` for `l>2`. ✓
* Converse:
  * `(s,pC)=1`, so `s|y'+z'` and `y'z'|pC`;
  * p must occur, because `u+v≤uv+1≤C+1<s`;
  * `T'=Cv/u₁` divides C². ✓

**§1 identities.**
* `p+R=m(s+E)`.
* `m≡3 (4)` uses only `p≡1 (4)`.
* `16q^b | s+E`, which gives `q^b|x` and `4q²m | x`, i.e. `q²B(m/4)|x`.
* `4q²/m≡−1 (R)` holds iff `E=1`.
* `a<s`, because `a≤6T^{1−α}<6T^{1−α/8}≤s`.
* `D≥p/(24T)`.
* `R≤pPT^{−α}(1+o(1))/q²+24T^{1−α}<p`.
* Reciprocity on s gives `(s/p)=−1` and `(−p/r)=+1` at every prime `r|s`; s is squarefree. ✓

**(4).**
* `e` is coprime to qh. Indeed E is odd; `q∤E`; and `E≡h² (h³)` gives `e≡1 (h)`.
* So `a|C²` ⇔ `e|C²` ⇔ `B₀|C` ⇔ `B₀|t+d`, using `(4d,B₀)=1` because the primes of e exceed those of P.
* "At most one d" and "each prime of e meets C (resp. D) for at most one d" follow from `|d−d'|<P<T^{α/4}`. For D this
  also needs `(M,e)=1`, which holds because `r|M,E` would give `r|p`. ✓

**§3 classification (8).**
* Since `T'=Gu²|C²` with G squarefree, `Gu|C` (if `v_r(G)=1`, then `2v_r(u)+1≤2v_r(C)`).
* `a−j=Gu(u−4jv)`.
* The case `j>a` is impossible: `T'≤(a−j)²<j²<js<T'`.
* `j=a` gives `u=4av`, hence `4a|C`.
* The bound: `(a−j)²=T'Gh₁²>jsGh₁²` and `(a−j)²<a²`.
* The converse identity `Gu²−a=js` checks.
* `a≤√s` forces `j=0`.
* The count `≪A log³A` holds, since a determines nothing more than `(G,h₁,j,v)` with `Gh₁jv≤A/4`. ✓

**§2 analytic supply.**
* GRH input. Each condition (a class mod U, a sign at p) is a combination of characters `χ·(·/p)` mod Up, which are
  non-principal for `(U,p)=1`. The `√X log²` error is far below `X/φ(U)` for polylogarithmic U.
* P-building. With U ≤ L^{5K}, a choice of B > 10K+4 suffices. The number of primes used is ≍ αδL/(B log L), so
  `τ(P)=exp(c L/log L)`. The last prime cannot overshoot `T^{α/8}`.
* N count. `X³/(8U³log³X)=T/(8PU³log³X)`, and `t∈(6T,24T]`.
* (5) → `E≡c (Wh³)`, `4q²|tM−p`. ✓
* (7). F ≍ `lp|z−z'|/(UnTX)`, with `F≥p/(UnTX)≥X` comfortably (δ<1/4 is more than needed; about δ<0.4 would do).
  * Second-derivative test: `√F+X/√F`.
  * A-process with `H=√X`: trivially bounded shifts below `X^{1/4}` cost `X^{1.75}`.
  * Each differencing multiplies F by `j/X∈[X^{−3/4},X^{−1/2}]`, so stopping at ≤X^{1.5} leaves >X^{0.75}.
  * `f^{(k)}=(−1)^k k!A/y^{k+1}` has constant sign, and the number of steps is O_δ(1).
  * The stopping rule must be applied **per shift tuple**, which is standard; the text reads as if it were global (see fix
    F5).
* Erdős–Turán. Per class pair (y,z mod n; t mod U fixed), the target is an interval of length `Δ/(Un)` for
  `{(p/t−μ)/(Un)}`, with `μ` constant per class. The 1/H term gives `NT^{−4α}`. The frequency terms give
  `n²·X·X²T^{−γ}·log T`. Both are `≤T^{1−3α}` for `α<γ/20`, `n≤T^α`.
* Sieve. β=2 linear sieve, `s=4`, `f(4)≈0.98>0`. Local density `1/r` from (6). Primes of P cannot divide E, and primes
  of U cannot divide e. The remainder `T^α·T^{1−3α}=T^{1−2α}`. The main term is `≫T^{1−α−α/8}/polylog`. The
  final count is ≥`T^{1−3α/2}`. ✓

**§4.**
* `U=64q^{b+2}h³≤64(q^bh)³` uses b≥4.
* Pigeonhole over ≤φ(U) unit classes.
* `w≡−d₀/P (U)` is `3 (4)`, since d₀,P≡1 (4). Hence `t≡−d₀` and `s≡−1 (U)` on the class.
* `M≡−(p+4q²c)/d₀` gives `tM≡p+4q²c`.
* `U⁴≤T^{.016α}`, so `1+1/8+.016<3/2`.
* F≥X still holds.
* The exponential claim needs `c_δ` small against the P-exponent constant (≍αδ/10), as stated. ✓

## 2. Independent replay (scratch `mktemp -d`, uv + sympy, ulimit -v 1 GB, one process, each run under 60 s)

* **(A) §3 classification, exhaustive for C≤600 (s=4C−1).**
  * Forward: every one of the 11958 pairs `T'|C²` with `a=T' mod s≠0` is either `T'=a`, or `T'=a(s+1)` (always with
    `4a|C`), or has (8) data with the strict bound. 3318 pairs fall in the (8) case; 0 failures.
  * Converse: every (8) tuple with `a<s` gives `T'≡a`, `T'|C²`.
* **(B) Exit (1).** 10 random hits for primes `p≡1 (8)` in [10⁵,10⁷] gave valid ES triples with `B(w)|pC`. The J-check
  ran wherever `q⁴|C`.
* **(C) Static converse, exhaustive.** For every prime `p≡1 (8)`, p<400, every `s≡3 (4)` below p, and every solution
  `s/(pC)=1/y+1/z`, p lies on the u-side and `T'=Cv/u₁` is in the (1) list. 97 solutions; 0 failures.
* **(D) §1 identities.** 757 random instances (q∈{2,3,5}, b∈{4,5}, h∈{1,3,5,7}, p~10¹⁶, E by CRT, sizes not enforced)
  satisfied every bullet identity of §1. The (4) equivalence `a|C² ⇔ B₀|C ⇔ d≡−t (B₀)` held in 683 cases, all
  negative.
* **(E) Forced positives for (4).** In 236 constructed cases (91 positive, 145 negative) the equivalence held. All 91
  positives gave valid ES triples.

**Not checked:**
* the asymptotic §2/§4 estimates numerically (they are asymptotic; checked by hand only, at the level of exponents);
* the GRH → ψ(x,χ) transfer (stated as unformalized in the note);
* the VEER §6 framework beyond face S and the output rule;
* OFFSET.md;
* priority.

## 3. Critique and challenges

1. **Substance is modest, and this is honestly stated.**
   * The "projected hit on X" modulo D is tautological from the parametrization: `D=m+4q²` makes `4q²/m≡−1 (D)` by
     definition.
   * All real content is (i) the GRH-conditional supply of many t with E small, rough and ≡1 (W), and (ii) the reduction
     of the static test to (4)/(8).
   * The decisive covering question is explicitly left open (§3 "Gap"). Under ES failure the note derives only: each t
     has e>1, and at most one candidate d.
   * The note correctly says this is not a covering. NULL is right; it should not be promoted.
2. **Exponentially many labels buy nothing at the static slot.** By (4), at most one d per t can pass. So the
   "exp(cL/log L) labels" is a statement about the X projections only. The §0 Result sentence couples the two in a way a
   skim-reader could misread as many static chances (fix F2).
3. **The labels are fine in substance.**
   * The PROVED-rel.-GRH scope is correct; the Lean status of Dirichlet GRH follows repo convention (z84 LIT_SCOUT §2).
   * "The classical GRH prime-character estimate" listed next to GRH is a derived consequence, i.e. the unformalized
     transfer; say so once.
   * §3 is unconditional and elementary and could be labelled so separately.

## 4. Required fixes (by location)

* **F1 (§0 Review line).** "Review: none." → cite this file (`data/z135/xreview/REVIEW_RECUR_OPUS.md`, cross-model).
* **F2 (§0 Result).** Add the clause "(at the static slot at most one d per t can pass (4))". This prevents reading the
  exponential label count as exponentially many static chances.
* **F3 (§1, "Except for O_δ(1) divisors d").** State the bound explicitly: `ω(e)≤4/α`. Each prime of e meets at most one
  D.
* **F4 (§2, Erdős–Turán).** "zero-frequency error" is a misnomer. It is the `1/H` (cutoff) term.
* **F5 (§2, van der Corput).** Say that the stopping rule is applied separately for each shift tuple `(j₁,…,j_i)`.
* **F6 (§0 Label).** Mark §3 as unconditional and elementary. Merge "classical GRH prime-character estimate" into the
  GRH clause as the (unformalized) explicit-formula consequence.
* **Optional.**
  * `p≡1 (8)` is used in RECUR only as `p≡1 (4)` (harmless, since the other classes are classically solvable); say so,
    or point to where 8 is needed.
  * `δ<1/4` is stronger than needed.
  * Undefined framework words ("funded", "paid", "reserve", "budget", "projection", "label") deserve a one-line pointer to
    VEER §6 at first use.

## 5. Triage

NULL (prescribed-p, GRH-conditional partial; no record, no barrier). WAVES line only; STATUS delta: none. FRONTIER: at
most a §6/§7 pointer if the orchestrator wants the "(4) has ≤1 candidate d" obstruction recorded as a scoped dead end
(BARRIER-SCOPED). No CLAIMED proof, no major flaw.
