# Review I — z128 SCARCITY §4 (one-label exits from rich BANK starts), at 10ae2ecab

Reviewer: Claude Opus 5.5 (side agent z128-rscarcityi), independent hostile cross-lab review of Astra work.
Object: `git show 10ae2ecab:notes/z128/SCARCITY.md`, mainly the new §4 and its §0 line. `git diff 616bc4304..10ae2ecab` touches
**only** `notes/z128/SCARCITY.md` (+102/−1). It adds no scripts or data, so there is no lane computation to replay.
§§1–3 were not re-proved (as instructed). I used §2's statement (2) and §1's (1) as inputs, and checked only that they apply.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording, scope and bookkeeping only. I found no mathematical gap in §4.
**No CLAIMED proof of ES. No major flaw.** Triage: **BARRIER-SCOPED**, STATUS delta none (agree with the note).

## 1. What §4 claims, restated
Fix `0<c<1` and `η=min(c/40,2·10⁻⁵)`. For all but `O_c(X^{1−η})` primes `p≡1 (8)` in `(X,2X]`, take any Type II state
`4G(uv+ke)=p+k`, `k|u+v` with `k≤X^.16164`, squarefree `G≤X^.010`, `0≤e<u<k/2` and `ω(x)≥c log X/log log X`. Then none of
`k`, `m=(p+4Gu²)/k` and `W=(p+4Gv²)/k` equals any label of any mark (an e=0 state of either type, in any position).

## 2. Line-by-line audit of §4

**Mark dictionary and (10).** I checked these by hand:
* Labels `t′`, `(P+4ga²)/t′=4gja−c` and `(P+4gb²)/t′`. All of them are ≡3 (4) when p≡1 (4).
* The II denominators `(gab,pgja,pgjb)` and the I denominators `(pgab,gja,gjb)` sum to 4/p.
* The face assignment is: II primary and I secondary give (p+z)/4, II secondary gives p(z+1)/4, and I primary gives p(pz+1)/4.
* For z<p the residuals are `z/(p(p+z)/4)`, `z/(p(z+1)/4)` and `z/((pz+1)/4)`, and they are coprime.

The two-divisor criterion (coprime a,b | N with z|a+b) gives exactly the cases used. One case has p in neither divisor, so
ab divides the p-free part. The other has p in exactly one. SCARCITY's marks allow any positive g and do not require a<b.
This is a superset of the REMDESC §1 marks, so the theorem only gets stronger. ✔

**e>0 reduction and the first face at k.** If e=0 the start is itself a mark with denominator `Guv=x`. A II-primary or
I-secondary mark at k also has denominator x (`gab` resp. `gja` = (p+k)/4). Here `x≤p` and `p∤x`, so §2 (2) excludes
`X^{1−c+o(1)}` primes with the same c. ✔

**§4.1, the union over f.**
* The h smallest odd prime factors have product at most `(2CX)^{h/ω′}=X^{1/20+o(1)}≤X^.06`. ✔
* I recomputed `Σ_f 1/f ≤ (log log X+O(1))^h/h! = exp(−h log L(1+o(1))) = X^{−c/20+o(1)}`. ✔
* `p≡−k (f)` and `(k,f)=1`, since a common prime would be p, but f<p. ✔
* (11): CRT with `kf≤X^.222`, so the "+1" terms are negligible. ✔

**§4.1, the second face at k.** The p-free case has `a+b≤A+1=(k+5)/4<k`. The case with p gives the class `p≡−b/a (k)`,
with τ(A) classes depending only on k, and (a,k)|((k+1)/4,k)=1. ✔

**§4.1, the third face at k.**
* `w≫(Xk)^{1/3}`.
* There are τ-many k per (s,t): `k|a+b` if w=g, and `k|4a²g+1` otherwise (from b≡−a).
* w is confined to one class mod k and at most one class mod `f/(f,st)`, using `pk+1≡1−k²` mod f.
* The range length `≍Xk/(st)≫(Xk)^{1/3}≫kf` holds because `.054+.06<.333`.
* The divisor-expansion bound `Σ(f,st)/(st)≤(1+2log X)²3^{ω(f)}` follows by `(f,st)=Σ_{d|(f,st)}φ(d)` and splitting d
  between s and t. ✔

**§4.2, the label m.**
* `D=Gu²≤Gk²/4≤X^.33328`, `(m,D)=1` (a common divisor divides p>D) and `m≡3 (4)`. ✔
* Face 1, case m|a+b: `ag≤(k+1)/2`, so `|ga²−D|≪X^.334<m≍X^.838`, which forces `ga²=D`. I checked "a|u" via valuations
  (`2v_r(a)≤v_r(G)+2v_r(u)` with `v_r(G)≤1`). Then `Gu|ga` and `ga(a+b)=(k+1)m/4`, so `Gu|(k+1)/4`.
* The transpose mark at primary m, with arms `u,(p+m)/(4Gu)` and `j=(k+1)/(4Gu)`, has secondary `4Gju−1=k`. So these
  primes fall into §4.1's set. I verified this construction numerically in 6,347 instances (§3 below). ✔
* Face 1, case m|pa+b: `m|b−4Da` and `m|4a²g+1`. b≥m would force `ag≪k`, which is impossible. If b=4Da then a=1 and `D|(k+1)/4`,
  which is the same transpose. Otherwise `4Da>m`, so `bg≤(k+1)D/4`, `m|b²g+4D²≠0`, and the cost is `X^{.495}` per triple. ✔
* Face 2: `bg≪D` and `m|b²g−D`. The zero case gives `Gu|(m+1)/4`, hence `Gu|x=k(m+1)/4−D`. ✔
* Face 3: I checked (12) and its discriminant `16gk(gj²+4D²−k)` symbolically (sympy, §3).
  * The `fix a,j` divisibility: `j²(pm+1)−(ka²−4Dja+j²)=b(2ak+bk−4Dj)` (sympy).
  * The degenerate rational root T|k fixes D, and then the class `p≡−4D (k)` goes to (11). ✔
  * The `gj²=k` branch: `g(b−a)²=4Dm−1` (hand). `D/k≤Gk/4≤X^.172`, so `X^{.586}` per (g,j), with τ(k) pairs (g,j). ✔
  * The zero-discriminant branch has A<0, so at most one a. ✔
  * The norm-form count: the imaginary case has ≤6 units, the real case O(log X) units by two-sided polynomial bounds. ✔
  * Exponent: `.33328+2/3=.999947<.99995<1−η`. ✔ The margin is only about 3·10⁻⁶ below .99995 (see F2).

**§4.3, the label W.**
* (13) `RW=(p−lk)²+4Dp` checked symbolically. Size bounds: quadruples ≤`X^.49492` and `R≤X^.49492`. ✔
* II primary is impossible since `t′≤(p+4)/3`. ✔
* II secondary: `4Tt′W=(p+t′)²+4Tp` (hand). sympy solves the coefficient system to `t′=lk`, `T=kl/(l−1)`, `D=kl²/(l−1)`. That
  needs `(l−1)|k`, which is impossible since l−1 is even and k is odd. ✔
* I primary: sympy gives `s=(kl±√(k(kl²−8)))/2`, i.e. `s(lk−s)=2k`. With `(s,k)=1` (from s=2D−lk and (D,k)=1) and s odd,
  this forces s=1, contradicting s≡3 (4). It matches the note's `(lk−D)s=k`. ✔
* I secondary: `sW=p²+4gj²` with `L_aL_b=p²+4gj²` (hand). The error `O(X^{−.666})=o(1/R)` with `R≤X^.495` forces `s>R` and
  `H≍R/(s−R)`, giving an `R log R` count. sympy's identity solution is `H=4k(k+1)`, `D(2k+1)=lk(k+1)`, so k|D. That is
  impossible. ✔
* Total `X^{.992+o(1)}`. ✔

**Match to BANK §8.**
* The size exponents fit (9) for large X: `θ+ε<1/(4√e)+.01=.1616327<.16164` and `G≤p^ε<X^.010`.
* `0≤e<u<k/2<v` matches (9), and so do `k≡3 (4)` and `p≡1 (8)`.
* Richness: `2^{ω(x)}≥#G≥exp(c_ε log p/log log p)`, so (9) holds with `c<min(1,c_ε/log 2)`. This is stated in §2 but
  not in §4 (F1).
* BANK §8 states its starts at its own primorial F. §4 drops F|x, so it is uniformly more general. ✔

## 3. Independent computations (scratch `mktemp -d`, uv + sympy 1.14, `ulimit -v 4e6`, one process, each run <30 s)
* `sym.py` (sha256 be2e12151aa17d6c…) checked these identities symbolically: (13), (12), the discriminant, the `fix a,j`
  divisibility, and the three W-identity coefficient systems.
* `bf.py` (490ca9583375cef3…) does the following:
  * It enumerates every BANK-shaped start (canonical lift, `0≤e<u<k/2`, squarefree G|x) with given caps on k and G.
  * It tests k, m and W against **all** marks at that label, both types and all positions, by complete factorisation.
  * It checks every found mark as an exact ES identity.
  * It asserts (13), the integrality of m and W and `m,W≡3 (4)`, and the §4.2 transpose whenever `Gu|(k+1)/4`.
  * For W hits it keys the hit by start data together with the note's polynomial parameters, and checks that no key recurs.

| p range (≡1 mod 8) | k≤, G≤ | primes | starts | e=0 | k hit | m hit | W tested / hit | max p per W-key | transposes |
|---|---|---|---|---|---|---|---|---|---|
|1000–3000|40,40|64|755|406|266|95|349/49|1|211|
|200000–260000|60,60|1208|31277|10447|17592|1179|20830/38|1|4519|
|3000000–3030000|44,30|505|8172|3221|4406|316|4951/0|0|1617|

All assertions passed. W-hits disappear once `W≫p`. There was no repeated polynomial key, so no identity family slipped
through. These runs cover the algebra and the case split; they say **nothing** about the asymptotic exponents. At testable
scales the k label is a mark label for most starts. This is expected, since those x are not rich: §4.1 rests entirely on
the rarity of rich x, which no census at this size can show.

## 4. Challenges, scope and falsifiers
* **Richness is used only at the label k** (e=0, face 1 via §2, and the f-union of §4.1). §§4.2–4.3 count all
  `(k,u,G[,e])` with no ω condition. So the m- and W-exclusions hold for *every* compact start of these sizes. That is a
  stronger and cleaner statement, and the note should say it (F4). Conversely, the k-part is genuinely false without
  richness at accessible scales (the table above).
* The power saving is real but tiny (1−η ≥ .99998, with a binding term at `X^{.99995}`). It comes from rounding-sensitive
  margins: `.16164` vs `.1616327` and `.33328+2/3` vs `.99995`. This is correct as written. Any later widening of BANK's
  window or of the G cap breaks §4.2 face 3 first.
* The scope claims are honest. §4 is one step and concerns marks only. It covers neither intermediate states, nor paths
  of length ≥2, nor the exceptional set, nor a putative least counterexample. The "Limit" paragraph says this correctly.
* **The commit subject overclaims.** "exclude all one-label transfers" is wrong: §4 excludes one-label **exits to a mark**.
  The note's "Limit" paragraph says explicitly that transfers to unmarked states sharing a label are **not** rare. Any
  WAVES or FRONTIER text must use "exit to a mark", not "transfer".

## 5. Required fixes (by location)
* **F1 (§4 Theorem, last sentences).** Add that BANK starts satisfy the ω part of (9) only for `c<min(1,c_ε/log 2)`, and
  hence `η` depends on ε via c_ε. At present only the "size exponents" are said to be covered.
* **F2 (§4.2 face 3).** Keep the explicit warning that .33328 must not be rounded, and add that the margin is `5·10⁻⁵`
  below 1 and `3·10⁻⁶` below .99995. Optional.
* **F3 (§4.2 faces 1–2, "a paid root at k" and "again impossible").** Spell out the one-line step:
  `Gu|x ⇒ u|x/G ⇒ u|ke ⇒ u|e` (since (u,k)=1) `⇒ e=0`, which contradicts e>0, already reduced to §2.
* **F4 (§4 Theorem or Limit).** State that §§4.2–4.3 need no richness, i.e. the m and W exclusions hold for all starts
  with the size bounds of (9). Optional but recommended.
* **F5 (§0).**
  * The Triage line names only the §2 REFUTATION. Add "§3 almost-all result: WAVES only; §4 BARRIER-SCOPED (FRONTIER §6
    line)".
  * The §4 label "PROVED rel. REMDESC, …" should also cite §2 (Mertens/Stirling and the divisor bound). REMDESC is used for
    definitions only, since (10) is re-derived.
* **F6 (wave export).** Use "no one-label exit to a mark", not "one-label transfers" (commit subject), in WAVES and
  FRONTIER §6. Merge this with the REMDESC §§11–13 trap line where it shares the root cause: the labels are pinned by the
  polynomial comparison and norm-form counting.

## 6. Coverage
* Checked:
  * all of §4 line by line (statement, dictionary, §§4.1–4.3, Limit);
  * the §0 lines for §4;
  * the match to BANK §8 (statement and proof sketch);
  * REMDESC §1 for the state, label and mark definitions, and §§3 and 12 for method provenance.
* Not checked:
  * §§1–3 (by instruction), including the EXTREME second moment and the §3 sieve, beyond confirming that §4 uses only §2 (2);
  * BANK §8's own proof and the value of c_ε;
  * priority or novelty against the literature;
  * the earlier SCARCITY commits beyond their effect on §0.

No changes were made to the work or to the master files.
