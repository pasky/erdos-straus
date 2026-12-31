# Cross-lab hostile review: z135 ALLOY (Opus, reviewing Astra work)

Object: `notes/z135/ALLOY.md` at `12eacb0d3` (via `git show`), diff `f5a0ead89..12eacb0d3` = the note only (no scripts or data
in the range). Interfaces read: VEER §§1,6 (`notes/z134/VEER.md`), OFFSET §1 (at `332125421`), DEDEKIND_ES §§4.2,4.5–4.6,
B1_LINE §0 (López Type A). OFFSET is out of scope here (separately reviewed in `d0cbf452d`).

**Verdict: ACCEPT-WITH-FIXES** (wording and scope fixes only). I found no mathematical error, no CLAIMED proof of ES and
no overclaim. Every theorem is about one method, VEER §6 terminal payment, and the note says so. Triage BARRIER-SCOPED
agreed; STATUS delta none agreed.

## 1. What I checked by hand (line by line)

**§1 Compression.** Correct. With `r_i=t₀σ_i`, a signed product with exponent sum 0 equals `∏σ_i`, so which half is
inverted does not matter. In the pair extraction, `s=∏_P/∏_Q` with `|P|=m`, `|Q|=m−1` gives `s²≡−M` and `B(s)|∏B`. For
s≠1: swapping a∈P and b∈Q multiplies s by `(b/a)²`, so if every choice gave s=1, all the others would be equal to some
c≠1, and then s=c. The outputs (2) and their B-divisibility hold. The pair form is equivalent to affine dependence modulo
sign, so VEER §6's rank and dimension test reduces to a single pair. This is a real simplification of VEER §6.

**§1 S is diagonal.** Correct. For an odd prime l dividing R+1, reciprocity together with `R≡3 (4)` gives `(l/R)=+1`. If
T is even then `R≡7 (8)`. So M must spend p, and the roots live in T. The minus case fails because `num+den≤T+1<R`. In the
plus case, `|a−b|<R` forces r=s. Three distinct roots are impossible: the products `num(r)den(s)` and `num(s)den(u)` each
exceed √R, which is too large for T.

**§1 Independent pair (the "Pell"/Vieta descent).** Correct, including the details the note leaves terse:
* `a²−b²=k(4hab+ε) ≥ 3kab`, so `k<a/3`.
* `ac=b²+εk` gives `0≤c<b`. If c<0, then `a≤k−b²<a/3`. The upper bound uses `b²/a≤b−½`, which holds since
  `(2b−1)(2(a−b)−1)≥1`.
* The descended pair satisfies `b²−c²=k(4hbc−ε)`, and `gcd(b,c)=gcd(a,b)=1`.
* The descent can only stop at ε=−1, `k=b²=1`. So k=1 throughout, `a²−b²=R`, and an even number of steps give
  `(F_{2j+2},F_{2j+1})`.

The example p=41, R=15, M=41, (2, ½) checks: the budget is exactly 164, `4≡−41`, and `2≢±8 (15)`.

**§2 coordinates (3).**
* Both identities sum to 4/p. The completeness argument (p-free slot range, `L=4x−p` or `(4z−1)/p`, UV dividing x or z,
  `(L,x)=1` so `d=At`) is correct, and so is pairwise coprimality.
* I independently re-derived the presentation dictionary from VEER §6's output rule:
  * Type II: X-II at R=L with w=U/V, and S-II at `4AWt−1` with w=W/(pt), W∈{U,V}.
  * Type I: Y-I at R=L with w=U/V, and X-I at `4AWt−p` with w=pW/t.
* Given the triple, these are the only presentations. For S, pairwise coprimality forces `(U_v,V_v,t_v)=(U,t,V)`.
* The range identities `(4AU²+1)/L<p` and `(p+4AU²)/L<p` are correct.
* **Repeat criterion.** The minimum cost at q is `max(l,4j−l)`, so a repeat is possible iff `z+l≥4`, with `z+l=α+2ν_q`
  of the exposed pair. U, V and t are pairwise coprime, so the maximum over presentations is `α+2β`. Correct.

**§3.**
* The table rows are verified: `r≡−s`, `−M≡4` from `p≡4AV`, and the budget is exactly px.
* V=2 in II forces R=3 and `p≡5 (8)`. Also `R≡7 (8)`, and neither of the two points in the note
  (root ≡ ±1, `M≡−1`) is a trick.
* The Y join (r=V/2, s=½, M=A) is correct. When U=1, V is even iff t is odd.
* The examples at 409, 2521 and 3361 are arithmetically correct.
* The DEDEKIND correspondence holds in both directions. Words with i≡j≡3 correspond to Type I with U=1, and words with 4|k
  correspond to Type II with U=1 and V even. `4|ij−1` together with `p≡−i (4)` forces i≡3. Reversal covers 4|i and
  4|jk−1, and j odd removes the 4|j cell. "Odd middle letter portion" is therefore exact.
* (4) II is López A (shape `(du,dv,duv)` with d=A, u=V, v=pt) restricted to even V. F4's "absent at 2521" matches B1_LINE
  (López: 193 and 2521 lack Type A) and my replay.

**§4 (the X exceptional case and its scope).** I verified all three cases' congruences and eliminations:
* p unused: `c²f+d²e` (or `a²f+b²e`).
* p in M: `4b²d²e²h≡−σ`, and with b eliminated `4a²d⁴e²h+σc²`.
* p in r: `4a²d²efh≡σ`, `c²f+d²e≡0`, `4a²c²f²h+σ`, and `4a²d⁴e²h+σc²`.

D vanishes only when σ=−1, `h=v²`, d=1 and c=2aev. That gives `x=(a²efv²)(2bev)`, with `R|1+2bev` (II) or `R|p+2bev` (I),
which is exactly (4). The lower bounds on z (from `|ad−σbc|≥R`, `c²f+d²e≥R`) are correct, and z lies in 1 or `2^ω(R)`
classes. The `+1` per class is absorbed because `Z₀≫T^{1/3}`. The divisor-weight averaging is the standard
greedy-grouping argument and is correct in outline: the weight is at most `τ(n)²`, there are at most `4^ω(m)` roots of
`A₀y^j±B₀` for odd m, and Mertens finishes it. I did not track C or the log powers explicitly. The scope is correct: an
upper count over p, X only, with (4) excluded only at that R.

**§5.**
* Pair-suffices for a specified w is correct in both signs. Minus: all-s=1 forces `w=w^{2m}`. Plus: all-s=1 forces m≥2 and
  `(2m+1)|ν_q(E)|≥5` slots at a prime of E, which with §2 gives a repeat.
* Letter test: the valuation analysis (`|i|+|j|+|i+j−n|≤z`, the parity argument for n=±1, `≤2` for n=0) gives exactly the
  directed rule and the q² rule.
* The opposite-sign case (c common off w, the `M/c²` shift, the endpoint, the ratio-of-divisors ⇔ `B(M)|C`) is correct.

**§6 (the short-witness iff).** Fully re-derived; correct.
* The plus case: `(H−hjD)R=AU²+hD²` gives `R<2H²`.
* Equal terms in the e/f case force `UV|ef`, hence `R≤A+1`.
* In (6), l=0 forces `2U²|C₀|UV` (squarefree), hence U=1 and V even.
* The product identity `(4DU²t²−kl)R=8DU³t+4DU⁴k+l` holds, and the bound `≤(8+16+4)A⁴U⁶t²` uses D≤A².
* `p≥(m+1)^7` does imply (5).
* The exclusion of S rests on §1 (S outputs are repeats), and Y on type.

**§7.**
* The classes hold: `p≡1 (840)`, `p≡−1 (11)`, `p≡−5 (19)`, and `11∥p+1` (from `19·6−4=110`).
* V and W are squarefree at 2, 3, 5, 7, 11 and 19: `V≡354 (2520)` gives `2∥V`, `3∥V`, `5,7∤V`; `W≡6 (8)` and `W≡4 (9)`.
* Both coordinate sets check, with L=V+5 and L=W+1 and static labels 19 and 11. The no-repeat condition holds (`5∤V`; the
  α=1 at 3 needs `9∤W`, which holds).
* The sieve (PNT to a cutoff J, Brun–Titchmarsh for `q≤P^{1/4}`, trivial count beyond) is correct.

## 2. Independent replay (scratch `mktemp -d`, uv, one process, `ulimit -v 2000000`, each run under 45 s, about 13 s in total)

I enumerated every ES triple exhaustively over a≤b≤c (cross-checked against a naive enumeration at p=41) and converted it
to (3) coordinates with asserts. Each presentation is mapped back through an **independent implementation of VEER §6's
output rule**, and it must reproduce the triple. For the generic brute force, at each presentation I enumerate all
`(r,s,M)` with `B(r)B(s)B(M)|Z`, r,s≠1, `r≡σs` and `r²≡−M`, whose output is ±w. The only pruning is by the exact output
exponents, not by §5's structure.

* **R1**, all 86 primes p≡1 (8) with 17≤p≤2593 (2572 triples):
  * the §2 repeat criterion matches the brute-force repeat on 2572/2572 triples;
  * the §5 letter test (implemented separately: assignments, q²-extras, splits with divisor ratios, endpoint) matches
    the brute-force distinct pair on all 1015 non-repeat triples;
  * S presentations produced 0 distinct-pair outputs;
  * all 507 Type I triples with U=1, and all 281 Type II triples with U=1 and V even, are obtainable;
  * §6 in-range non-repeat Type II triples (p≤1300): all 23 are consistent, but all have U=1 (none with U>1 is in range
    at this size).
* **R1′ (sharpness).** Outside (5), 57 non-repeat Type II triples with p≤1300 are obtainable without U=1 and V even. The
  largest `L/(28A⁴U⁶t²)` among them is 0.3125, at p=241, `(A,U,V,t)=(1,1,69,2)`, L=35. So (5) cannot be dropped, and on
  this sample the constant is within a factor of about 3.2 of tight.
* **R2, §6 targeted:**
  * 6 primes with `(A,U,t)=(1,2,1)`: p=7L−16, L≡7 (8), L>1792, V=L−2 squarefree, the last at p=14537.
  * 6 primes with `(A,U,t)=(1,1,2)`, V odd: p=7L−4, L≡3 (8), L>112, the last at p=2089.
  * In all 12 cases there is no output (neither repeat nor distinct) at any presentation, as §6 predicts.
* **R3, §7.** The first three family primes with L>437500 are p=161362321 (V=8492754, W=14669302), 821819041 and
  1482275761. In each, triple 1 has no output at X(L), S(19) or S(4V−1), and triple 2 has a distinct pair at X(W+1) and
  nothing at S(11). The identities and the p≡1 (840) class were asserted.
* **R4.** The §1 example holds. The §3 examples at 409, 2521 and 3361 have distinct pairs; 409's witness also has a
  repeat, at X with R=7, which is harmless. 2521 has no Type II triple with U=1.
* **R5, S packing and Pell.** For p≡1 (8) prime below 1500, every R<p with R≡3 (4), every distinct pair with `B(r)B(s)|T`
  and `r²≡s²` was checked: 1229 pairs, all with `a²−b²=R` and `(a,b)=(F_{2j+2},F_{2j+1})`, and no third distinct root
  fits. This is a stronger check than the note's, since M is not required.
* **Side DATA, not a claim.** Each of the 86 primes up to 2593 has at least one obtainable triple.

**Not checked:**
* the CRUX §3 comparison;
* DEDEKIND Thm 4.5 itself (taken as given);
* VEER §6 and OFFSET (taken as reviewed);
* the explicit constants and log powers in §4;
* the PNT and Brun–Titchmarsh inputs (standard);
* priority (the note claims none).

No replay files were committed. The scripts lived in a scratch directory, and the specification above is enough to
rebuild them.

## 3. Challenges (debate)

1. **The positive branch is not new.** The non-repeat payment that survives on short Type II labels is López A with V even.
   Together with the Y join, it is exactly DEDEKIND's odd-middle five-slice cell. So beyond repeats, VEER terminal payment
   adds no new mechanism on short labels. The note says this in §3; the FRONTIER line should say it too.
2. **§7 rules out witnesses, not primes.** R1 finds an obtainable triple at every p≤2593. The live question is whether some
   prime has **no** obtainable triple. The §5 test makes that an exact finite check per prime, which would make a cheap
   DATA follow-up. Nothing in the note implies such a prime exists.
3. **§4 versus §7.** The §4 tail bound is real, but the (4) exception it excludes occurs at linear R≈p/11 on a positive
   density (§7). So counting cannot be pushed through (4). The note says this correctly.
4. The pair counts for distinct pairs now cover all three faces: X (§4), Y (OFFSET) and S (trivial, §1). §0 could say so
   in one clause, with labels.

## 4. Required fixes (by location)

* **F1, §0 Review:** "none" → cite this review (`data/z135/xreview/REVIEW_ALLOY_OPUS.md`) with its coverage.
* **F2, §0 Result and §6:** define "even one-leg" (U=1, V even), "static label" (`m=4AUt−1`, the S-presentation shift), and
  "power tail" (`≪P log^C P/T^{1/3}` on X). In §6 and §7 say "list output in the sense of §5 (VEER §6 dependence output;
  witnesses obtained by spending leftover letters are excluded)". "Not every ET witness can serve as the terminal payment"
  is true only under that definition.
* **F3, §4:** state that the bound is non-trivial only once `T^{1/3}≫(log P)^{C+1}` (C not computed), and that "distinct"
  means r≠s as rationals with `B(r)B(s)B(M)|px`.
* **F4, §2, "equality is available":** say explicitly which presentation exposes which prime: X-II or Y-I expose primes of
  U and V; S-II or X-I with the smaller U expose primes of t.
* **F5 (optional), §5 item 1:** add "q∤w" to the q² rule. This is automatic under the failed repeat test, since then
  `ν_q(C)≤1` at primes of w.
* **F6 (optional):** add a replay script (presentation brute force against the letter test). The note currently has no
  scripts or data.

**Triage:** BARRIER-SCOPED. Proposed FRONTIER §6 line, merged with the VEER line: "VEER §6 lists compress to one pair; S
pays only repeats; on Type II witnesses with `p≥(m+1)^7` a terminal VEER payment exists iff `A(UVt)²` is not
fourth-power-free or (U=1, V even) (López A even branch), and a positive density of primes `≡1 (840)` carry an unpayable
short witness (ALLOY §§1,6,7)." **STATUS delta:** none.
