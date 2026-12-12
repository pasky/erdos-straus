# Hostile cross-lab review: z88 OVERLAP (Claude Opus)

**Assigned:** `notes/z88/OVERLAP.md` and `scripts/z88_overlap.py` at **90804195a**; the CARRY F1 erratum **ddd9d348d** (`notes/z86/CARRY.md`).
**Dependencies read:** `notes/z86/WILD.md` §§6–8 (at 90804195a), `scripts/z86_wild.py` (imported helpers `jac, hj, frac, screen`), `notes/z86/CARRY.md` §§1, 5–7 and F-table, `notes/z85/FACTORS.md` §2/F1 for the square-window reciprocity, `data/z58/screens/*`, master-file grep (STATUS/FRONTIER/WAVES).
**Reviewer:** Claude Opus, R1. No descendants, no edits to notes or masters.

## Verdict summary

| item | verdict |
|---|---|
| §1 rectangle lemma (signed congruence AB≡c mod M with prescribed χ(B)) | **Correct as stated.** All exponents re-derived; uniform in M, c, σ and interval positions. |
| §2 "every X in I₀" transfer to WILD §7.1 matched words | **Correct.** Upgrades WILD §7.1 pooling from `p^{.4877+o(1)}` exceptions to none, in the balanced box. |
| §2 h=2 tail prescription e∈[6.9,7.1]ΔP | **Correct** (algebra and error ranges checked). One wording/scope fix (W1). |
| §2 six positions with interior margin | **Correct** (unimodular change of variables checked symbolically). |
| §2 "Arithmetic gap" reduction | **Correct as a logical equivalence**; recommend adding the heuristic size of the reduced question (W3). |
| §3 finite table, overfull pool, F1–F4 screens | **All replayed independently** (different formulation, C engine): every number matches. |
| CARRY erratum ddd9d348d | **Correct**; counterexample verified as an actual ES triple; prime-input results unaffected. |

**Overall: ACCEPT with minor wording fixes (W1, W2 required-wording; W3–W5 optional).** No mathematical error found. Triage NULL is acceptable (nothing in STATUS/FRONTIER quotes WILD §7 pooling; masters only quote WILD §§2–3), so no master-file consequence. Not an ES result, and none is claimed.

## 1. Rectangle lemma (§1): checks

*Auxiliary nonresidue q≤p^{.16}, q∤M.* Re-derived. With L=p^{.251}, Burgess on lengths `L/d≥p^{.2505}` (needs Burgess parameter r>500; saving is a tiny power, sufficient) plus Möbius over d|M, d≤p^{.0005}, tail `≤τ(M)Lp^{−.0005}=o(ρL)` since ρ≫1/log log p: negatives coprime to M number `(1/2+o(1))ρL`. If no such q, each such n has exactly one prime factor ℓ>p^{.16} (two would exceed p^{.32}>L), so the map n→(ℓ,n/ℓ) is injective. Costs: `log(.249/.16)=0.4423` (Mertens, coprime-cofactor error `π(p^{.249})τ(M)=p^{.249+o(1)}=o(ρL)`), and for ℓ>p^{.249}: `(e^γ·.002/.249)ρL≈0.0143ρL` (PNT with log(L/m)≥.249 log p; Mertens product with M's primes >p^{.002} — at most 250 of them — changing it by 1+o(1)). Sum 0.4566<0.5. ✓

*Dilations.* r=qm², m≍(p^{.186}/q)^{1/2}≥p^{.013}≫τ(M), so coprime m exists. s=n² with s/r=1+O(ΔM/√p); n-interval length `N≍p^{.093}ΔM/√p∈[p^{.073},p^{.083}]`. χ(r)=−1, χ(s)=+1, so χ(rZ)=−χ(sZ). ✓
Condition (1): for d|M, d>p^{.05}, |a|,|b|≤p^{.011}: if ab=0 then d|ar or d|bs is impossible (r,s units mod d, d>|a|). Otherwise g=(b,d)=(a,d) because r, n are units, and `n²≡−(a/g)r(b/g)^{−1}` mod d/g≥p^{.039} has p^{o(1)} roots. Exclusions `p^{.022+o(1)}(Np^{−.039}+1)=o(ρN)` since N≫p^{.073}>p^{.022}. Note (1) also excludes the degenerate `ar+bs=0` (gcd=M), which is otherwise conceivable since |s/r−1| can be ≈p^{−.011}. ✓

*Completion.* Candidates (A,B)=(lift of sz, rZ) and (lift of rz, sZ) both satisfy AB≡c since z=c·(rsZ)^{−1}. Phase at frequency (a,b): `e(c·\overline{rs}(ar+bs)\bar Z/M)`, c=±p a unit (M<p), r,s units, so the gcd is gcd(ar+bs,M). Incomplete Kloosterman over Z prime to M in an interval of length H<M: `≪τ(M)log M·max|K|≪p^{o(1)}√(M·gcd)`. Bump ℓ¹ norms O(1); truncation at F=p^{.011} costs O(H/p) (ΔF=p^{.001}, j large). Main `≍Δ²ρH` with `H≍ΔM/p^{.186}` gives `Mp^{−.216−o(1)}`; error `√Mp^{.025+o(1)}`; ratio `≥p^{.245−.241}=p^{.004}` at M=p^{.49}. ✓
Count of distinct B: each successful Z yields one B of the prescribed sign; B∈{rZ,sZ} has at most two preimages; ≫p^{.274−o(1)}. ✓

*Uniformity.* Every constant above is uniform in M∈[p^{.49}/C,C p^{.5}], c∈{±p}, σ, the position of I (arbitrary height, even negative — used in §2 with A=−X etc.) and of J at height ≍√p. Only the lengths `|I|,|J|≫ΔM` enter, with implied constants (e.g. c₀) absolute. The lemma does **not** need p hard; "hard" in §0 is harmless.

## 2. HJ transfer (§2): checks

*Every X in I₀.* Lemma with M=X, A=s∈X(a/h+[3Δ,4Δ]) (length ΔX), B=Y∈I₀ (length .005Δ√p≍ΔM), c=−p, σ=−χ(X). Then T=(p+sY)/X is integral, gcd(X,Y)|p ⇒ coprime, t=5Y−T≡−p\bar X mod Y, and `t/Y=1−s/X+(4−p/XY)` with `4−p/XY∈(7.9Δ,8.2Δ)` (re-derived: `4[1−(1+Δ)^{−2}, 1−(1+1.01Δ)^{−2}]`), giving `t/Y∈1−a/h+(3.9,5.2)Δ`, b=5, and the WILD §7.1 prefix/large-letter calculation (next letter ≫1/(h²Δ)≥p^{.005}). χ(A)=χ(XY)=−1. ✓ This is a genuine improvement over WILD §7.1's "≤p^{.4877+o(1)} exceptions" in the balanced box and needs neither Bettin–Chandee nor ET.

*e-prescription at h=2.* Symbolically verified: with T=(sR−p)/e, Y=2T−R, X=2s−e one has `XT−sY=p`, `Y=(XR−2p)/e`, `XR−eY=2p`. Errors: δX≤2c₀Δ²P; δY≈(RδX+XδR)/e≈(17/7)c₀ΔP, so c₀≲.002 keeps Y in I₀ (radius .005ΔP). Slope `s/X=1/2+e/(2X)∈1/2+[3.45,3.55]Δ(1+O(Δ))⊂1/2+[3Δ,4Δ]`. Lemma hypotheses: M=e≍3.5p^{.49}, |I|,|J|≍(c₀/7)ΔM, R≍4√p. χ(XY)=χ(eR)=−1. ✓

*Six positions.* For M=αX+βs, B=αY+βT, A=γX+δs, D=γY+δT: `MD−AB=(αδ−βγ)(XT−sY)` and `XB−YM=β(XT−sY)` (sympy). Duals: X→Y, s→T, 5X−s→t, 2s−X→2T−Y, all ≍√p; all M ≫Δ√p and ≪√p. Perturbations O(c₀Δ√p) against box widths ≍Δ√p. Reversed tuple `(Y,t,X,5X−s)` satisfies the same identity. ✓

**W1 (required wording, scope).** "any previously represented integer in this tail interval can be made the opposite exterior defect by reversing this new word": the reversed word is **not** in the §2 box. In the box, `e/X=2(s/X)−1∈[6Δ,8Δ]` but `f/Y=2(t/Y)−1∈(7.8Δ,10.4Δ)`; the prescribed e∈[6.9,7.1]ΔP is never the f of a box word (the ranges overlap only in a thin edge strip near 7.8–8ΔP, where the interior-margin six-position statement does not apply either). Reversal lands in the mirror box `s′/X′∈1/2+(3.9,5.2)Δ`. The sentence is true for the reversal-symmetric family of matched words (WILD's conclusion property), but should say "in the mirror-orientated box". Same remark for "For every Y one can instead prescribe the orientation after reversal and replacing a by h−a": reversal of a box((h−a)/h) word gives slope window a/h+(3.9,5.2)Δ, not a/h+[3Δ,4Δ]. The **claim itself is still true inside the box**: apply §1 directly with M=Y, A=t, B=X, c=−p, `t∈Y(1−a/h+[4.25Δ,4.85Δ])`, which forces `s/X∈a/h+(3.05Δ,3.95Δ)`. Suggest replacing the reversal sentence by this direct application. Consequently the "Arithmetic gap" equivalence (pool of central labels, left or right, = I₀∩ℤ for each a/h) is unaffected.

**W2 (required wording).** "two different matched words supplying X and Y as the two left labels" — with the reversal route Y is a *right* label of the a/h word (or a left label of the (h−a)/h word); say which. Either reading is true.

## 3. Obstruction statement (§2 "Arithmetic gap", Assessment)

The logical reduction is right: for fixed a/h the set of central left (and, by the W1 direct application, right) labels is exactly `I₀∩ℤ`, so the central pooled-product question is the unsigned question of an ES denominator equal to XY with X,Y∈I₀. The relation `(8X−e)(8Y−f)=16p+ef` (WILD §7.3 at h=2) re-verified. The p^{.9} ceiling of WILD §7.2 indeed does not apply to cross-word products.

**W3 (optional, recommended).** "denominator ... have a factorization XY" should state whether *equal to* XY (as in §3 and WILD §8) or *divisible by* XY (as in WILD §7.2); the reduction holds for both. More importantly, add the size of the reduced question: n=XY ranges over ≲|I₀|²≍Δ²p values with `k=4n−p≍2Δp`, and an opposite-divisor pair mod k among the `2τ(n)` divisors of pn has heuristic probability ≲τ(n)²/k. The expected number of hits is therefore `≍Δ(log p)^{O(1)}=p^{−.01+o(1)}`. Thus the exact-box question is heuristically **false** for all sufficiently large p, although the decay is so slow (p^{.01} against a polylog) that finite boxes, and the much wider w=80 boxes of §3, can still hit. The obstruction is therefore a dead end for the central pooled route at this geometry, not a gap that might close. The note's "neither a contradiction nor a direct existence argument" is correct but undersells this.

The Assessment's barrier tags (B1–B4, B6) and "no factorization of 16p+ef / no opposite divisors at 4XY−p (B2)" are accurate. No ES proof or disproof is claimed or implied.

## 4. Finite checks: independent replay

1. **Lane script replayed at the exact commit** (`git show 90804195a:` of both scripts into /tmp, `ulimit -v 2000000`, 48 s). Output identical to the note: three hits, the full-envelope misses 167/239/22, and the panels `odd squares 51 12 6`, `8 misses 4 0 0`, `r8 12 12 11`, `composite 285 257 161`, `star 14 11 0`, `gstar 38 31 7`, `extra 7 7 3`.
2. **Independent engine** (C, different formulation and code path, sources in the appendix). For N=pn, a solution `4/p=1/n+1/a+1/b` exists iff some `d|N²` has `d≡−N` and `N²/d≡−N (mod k)` (from `(ka−N)(kb−N)=N²`). All divisors of N² are enumerated as residues. The box is recomputed from the exact inequalities `4X²>p`, `4w²X²≤(w+1)²p`. Results:
   * 11119687681, w=80: pool 660, 218130 pairs, **exactly one** hit (52734,52750); 322030801, w=10: pool 897, 402753 pairs, **exactly** (8976,9009) and (8980,9010). So the table indeed lists all hits.
   * The three triples are rebuilt and checked with exact `Fraction`: `(2781718500, 4304267731500, 3060274489546613076505)`, `(80864784, 18231683184, 13040757476762734026)`, `(80909800, 16199616950, 31855718660022960127480)`. In each, p divides exactly one denominator (Type I ✓). The note's (u,v,l) values (`211p`, `231p`, `30532p`; l=326489, 52081, 6113063) match the lane output.
   * Words: `5XY−sY−tX=p` for (52734,53239,27701,27365) and (52750,53259,27591,27638); HJ wings `[2,11,…]/[2,19,…]` and `[2,12,…]/[2,14,…]`. The best L is 11 and 12 respectively, so L=16 loses the hit ✓.
   * Overfull envelope (w,L)=(10,6), pool rebuilt from the definition: 229849 (167, 13053 tested pairs), 471241 (239, 26719), 8089 (22, 213), **0 hits** each ✓ (an independent replay of the nulls, which the note says it lacked).
   * Panels at w=80: odd squares 12 nonempty / 6 unrestricted hits / **0** with the input indivisible; numerator-8 misses 0 nonempty; r8 12/11; composites (unrestricted, n prime to input) 257/161; star 11/0; gstar 31/7; extra 7/3 — all match.
   * Primality (sympy) of every input treated as prime (star, gstar, r8 panels, the 7 extras, the two large p): all prime, so the `(1,p)` divisor set is exhaustive there.
3. The exhaustiveness argument of §3 (opposite pair → gcd-reduced u,v with uv|pn, k|u+v; converse via gcd(uv,u+v)=1 and gcd(k,pn)=1) is correct for odd prime p with p∤n. For composite inputs it needs gcd(n,p)=1, which the script imposes.

## 5. CARRY erratum ddd9d348d

Verified: p=83²=6889, x=42²=1764 (in the window p/4<x≤3p/4), k=167, 1+166=167, and `4/6889=1/1764+1/12151796+1/73206` exactly. So splitting the square input does produce opposites, and the original F1 phrase was false as written. The restricted claim is proved by reciprocity: k≡3 (4); for odd ℓ|n, `(ℓ/k)=(k/ℓ)(−1/ℓ)=(−1/ℓ)²=1`; for 2|n, k≡7 (8); `(m²/k)=1`; `(−1/k)=−1`. It agrees with the replay (0 indivisible hits on the odd-square panel). The erratum has the AGENTS format, and the quoted master item (WAVES z86 CARRY §§2–3) is unaffected. `notes/z85/FACTORS.md` F1 already uses the restricted `{1,n}D(x)` form, so it needs no erratum. **Accept.**

## 6. Required vs optional

* **Required (wording only):** W1 (mirror box for reversed words; replace the "for every Y via reversal" route by the direct application) and W2 (left/right label).
* **Optional:** W3 (equal vs divides; add the heuristic `p^{−.01+o(1)}` expected count so the "arithmetic gap" reads as a dead end). W4: §0 Label could add "and the elementary WILD §7.1 HJ continuation" as an input. W5: §0 Result "prescribes individual exterior defects" should say "e in [6.9,7.1]ΔP at h=2, or any of eight coordinates at interior real points".
* **Promotion:** none warranted beyond NULL/FRONTIER §6 at most. The every-label lemma is a correct, clean single-prime flexibility statement (B6 scope). Once W1–W2 are applied it may be cited as PROVED (rel. Burgess, Mertens, PNT, Weil–Estermann) in its exact scope.

## 7. Not checked

The WILD §7.1 HJ prefix/continuation lemma was used as previously reviewed; I re-derived only the slope algebra. I did not check the second F1 sentence of CARRY (`D|X²` ⇒ `(D/a)=+1`) or the other CARRY rows. I did not check the exact FRONTIER §4 meanings of the barrier tags, did not survey priority or literature for the two-dilate sign trick, and checked Burgess/Weil–Estermann only in their standard forms (not against the sources in `sources/`). The asymptotic heuristic in W3 is a heuristic, not a theorem.

## Appendix: independent replay engine (reconstructable)

`pools.py`: `box(p,w)` = all X with `4X²>p` and `4w²X²≤(w+1)²p`. The envelope is box(p,10) ∪ {s, 5X−s : X in the box, `0<9(2s−X)<X`}.
`es_pairs.c` (mode 0 factors p, mode 1 treats p as a prime atom): for every unordered pool pair with `4xy>p` and `gcd(xy,p)=1`, set `K=4xy−p` and target `−pn mod K`. It factors `N²=p²x²y²` by trial division and recursively enumerates every exponent vector, carrying the residues of `d` and `N²/d` mod K, and reports a hit iff both equal the target. Running time is about 16 s per large box. Exact triples are then rebuilt in Python, as `a=(N+d)/k, b=(N+N²/d)/k`, and checked with `Fraction`. (A macro-shadowing bug in the first draft, which merged prime factors wrongly, was fixed before the reported run. The hit lists were identical before and after the fix.)
