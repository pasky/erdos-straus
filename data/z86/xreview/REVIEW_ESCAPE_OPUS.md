# Hostile cross-lab review (Opus) — z86 ESCAPE R1+R2

**Assigned commit:** `fd5832c1dbb558d9de1ee216d35526515c4abf33` ("z86 ESCAPE R2 …"), on top of R1 `4b4d5014f`.
Checked out in worktree 0016 at `2d9f8855f` (merge); `git diff fd5832c1d HEAD` is empty on `notes/z86/ESCAPE.md`,
`scripts/z86_escape*.py` and `data/z86/escape/`, so everything below refers to exactly the assigned content.
**Reviewer:** Claude Opus (Anthropic lab). The author is a GPT lane, so this is a cross-lab review.
**Scope of review:** all of `notes/z86/ESCAPE.md` (§§0–8), all three scripts and all three data files.

## Verdict summary

| Item | Claim / label in note | Verdict |
|---|---|---|
| §3 peak elimination (two-parent lemma, horizontal steps, peak bound, exit height and level bounds) | PROVED, elementary | **ACCEPT.** Checked line by line. Locally confirmed on 7 primes and checked with a cap of p¹¹ (below) |
| §§2,4,5 trap theorem (≫_S R/log^{3/2}R primes, rules 1–3, α<1/8) | PROVED rel. BV, semilinear sieve, Selberg, Mertens; the extra (★) clause rel. z79 D₂ | **ACCEPT, with one small required patch (F1 below).** The §4 reduction was confirmed independently on 220 prime×catalog instances with zero mismatches |
| §5 "Why competing parents matter" (rule 3 is necessary for some catalog) | PROVED rel. Selberg and Mertens | **ACCEPT** |
| §1 retained least-correction traps at 229849, 3354649, 4681609 (115/544/163 states) | CERTIFIED | **ACCEPT.** Replayed with an independent engine |
| §3 finite: dyadic fan closed at 322030801 (401 vertices), 12/14 barren escape | CERTIFIED (rel. §3 peak lemma) | **ACCEPT.** Independent engine: 46/46 statuses and counts identical |
| §7 forced sign-sensitive contraction and forced prefix (3 contractions, endpoint rank > p/q⁵ for p>q⁵) | PROVED elementary; eventual applicability rel. Burgess–Vinogradov | **ACCEPT.** Hand-checked and verified on 32 624 random primes with no assertion failure. It is a weak statement: see §4 |
| §7 rank-search tables and the 13784401 self-attack; §8 square lift and its stress test | PROVED (lift inequalities) / CERTIFIED | **ACCEPT.** Independent engine matches every queue count on 12 primes |
| Triage BARRIER-SCOPED; METHOD-CX (§1); NULL (§§7–8), STATUS delta none | — | **Agree.** At most one FRONTIER §6 line. Nothing for STATUS |

I found nothing that resembles a proof or disproof of ES. The note does not claim one, and its scope statements are accurate.

## 1. Peak elimination (§3): attack and result

I re-derived every displayed identity.
* **(2) and (3).** For y=pN we get d=4N−m with d | pN. The case split x=pn or x=n with p∤n is exhaustive: if p | d and p | N/h, the vertex falls into the first case. For p-free y we have h=4N−pm≡4N mod p, so h is prime to p and h | N. Also (4n−1)h=pm, E=(4n−1)/p≡3 (mod 4) since p≡1 (mod 4), and h≤m/3. So n(x) | n(y) always, and same-level neighbours are exactly the horizontal pairs {N,pN}.
* **Uniqueness at p-free y above p⁴.** This needs pm∈[3N,4N), and chain labels have a (1+U)/(1+V)≥5/3 ratio. Correct.
* **Two parents at pN.** The bound z<5p/8 follows from x/(4x−p)>1/4, valid for any parent. The identities F=p−(D−1)E=4z−DE, d=Fh+D−1 and Ed=p+FV are all correct. F≠0 because otherwise z=p/2. If F<0 then N<p². If F>0, gcd(d,h) | D−1 and d | pzh give N≤pz²(D−1)/F, and with D−1<p/E≤p/3 this is <(25/192)p⁴. Correct. The remark that rule 3 is "automatic for a chain" is correct, because the lower-label parent is forced p-free. A ratio of 4/3 suffices, as claimed.
* **Horizontal steps.** The only questionable step is "1<h". It is right because h=1 is exactly the horizontal edge pN→N, not a strict parent. Then U/V∈(p,p+1) is not an integer. Correct.
* **Peak bound.** After contraction, adjacent vertices have strictly different levels, so an interior maximum of a simple path has two distinct strictly lower neighbours. That contradicts the lemma above p⁴. The exit bounds (denominator ≤9p⁴/8, level ≤2p³) are correct.
* **Script fidelity** (`z86_escape_fan.py`). The label range t<bitlen(4p⁷) covers every m<4·level≤4p⁷. Both orientations are generated. The level cap is p⁷·gcd(y,p). The exit test d | B², d≤B, A | B+d is the correct complete criterion, since gcd(A,B)=1 makes the partner automatic. `exit_at` would misbehave for x<p/4 (negative A), but no vertex of (1) lies below p/4. Harmless.

**Independent numerical checks** (my own code, not importing the lane's modules):
* A new BFS uses a *different* exit criterion: Rav, "A/B=1/y+1/z iff some r,s | B have A | r+s", implemented by residue lookup over the divisors of B with SymPy `factorint`. Every reached vertex is exit-tested, and witnesses are verified by `Fraction`. Result: **all 46 primes of `fan.txt`, identical status and identical closed-component sizes** (401 at 322030801, 241 at 229849, 597/631 at the two large numerator-8 controls, and so on).
* **Local peak lemma.** On the full p⁷ components at 193, 409, 2521, 5569, 104161, 229849 and 322030801, I enumerated *all* dyadic parents of every reached contracted vertex: 658 vertices above p⁴, **0** with more than one lower neighbour, and **0** rule-3 violations at levels ≤p⁴.
* **Raising the cap to p¹¹** at 193, 409, 104161 and 229849 leaves them closed (the components grow, but no exit appears). The hit at 21841 is unchanged.

## 2. The trap theorem (§§2, 4, 5): attack on the pruning and the sieve

**Reduction (§4).**
* **W.** Its level XYZ satisfies p⁴<XYZ<p⁷, so its incident labels lie in S. By the peak lemma, any path from W must start downward or horizontally. Each such edge is a nonidentity degree-7 polynomial condition for fixed (m, divisor). Correct.
* **Y and Z.** The incoming condition 4A=pm+h with h | m and the outgoing condition 4A−p | m (using gcd(4A−p,pA)=1) are both correct.
* **X.** It has no parents, and its children are exactly pXL with L=m/3. The equation 4XL−1=pL+u is right. The only identical case for a second parent is h=L, m'=3L, which is X itself. For the leaf (4), multiplying by L (coprime to 4XL−1) gives 4N−1 | ua−Lb with both terms below the modulus. Equality is impossible because b would be even while N is odd (X≡1 mod 2 from p≡1 mod 8; L odd). Correct.
* **Y as an exit.** The formula Y=(p+k)(pC+1)/(4(kC−1)) is correct, as is the monotonicity in k and C. The bound (3p²+22p+7)/80 is smaller than Y=(p²+3p+8)/12. Correct.
* **(4) and the bound a,b≤p/3.** Both checked, including the convexity step (endpoints d=1 and d=p/4+2 give p/4+O(1)).
* **(5).** For ℓ | N we get (ℓ/(4N−1))=1. For even N, (2/Q)=1 because Q≡7 (mod 8). And (−1/Q)=−1. Correct.
* **𝓛.** Rule 3 forbids the first backward move of a simple path from p. So every vertex is the target of a forward S-edge, and 𝓛 has ≪T^{α+o(1)} elements. Correct.

**Independent consistency test of the reduction.** This is the decisive affordable test. For p≡1 (mod 840) with X fully split, I computed the *entire* p⁷ component (no early stop) and compared it with the §4 prediction:
* every reached vertex at level ≤p⁴ is a start, an X-leaf pXL, or pN with N in the forward closure 𝓛_p from 1;
* the set of exits at level ≤p⁴ equals exactly {pN : N∈𝓛_p satisfies (4)}.

Results:
* **Dyadic catalog, first 60 such primes (2521…246121):** 0 mismatches. Exits occur exactly at the predicted N∈{3, 11, 33, 129, 171, 513}. Each such Q=4N−1 is small, and the theorem's local class choice (p a square mod every ℓ≤L₀) removes them through (5). For example, 21841≡1 (mod 840) escapes at N=33, but (21841/131)=−1, so 21841 is not in the theorem's class set. This is not a counterexample.
* **Chain catalogs u=2·3ᵏ, 4·5ᵏ, 6·2ᵏ and 10·7ᵏ, 40 primes each:** 0 mismatches, and all 160 instances are trapped.

No reached p-free vertex other than the starts ever appeared.

**Sieve (§5).** I checked the structure and the uniformity bookkeeping. I did not recheck every textbook constant.
* **Lower bound.** Sieving X by r≡2 (mod 3) with r>L₀ has dimension ½. BV applies at moduli Md≤R^{1/2−δ/2} for fixed M. With s=(1−δ)/(1−2δ), f_{1/2}(s)=2√(e^γ/(πs))·asinh√(s−1)≍√δ. This is the standard semilinear lower function for 1<s≤3, and it agrees with `notes/z82/GAP11_JLL.md` §4. V(z) is bounded below absolutely by the product omitting only 2 and 3. The per-class lower bound c₀√δ·H/φ(M) therefore has an absolute c₀, with R large in terms of L₀. Correct.
* **Bad pairs.** Parity of the bad multiplicity follows from X≡1 (mod 3), and three bad primes exceed X since z³>X. The progression for s is one class mod M/4 because c+3≡4 (mod 8). Both forms are units at the primes of M, so the (M/φ(M))² normalization is right. Also ∑1/r=O(δ), and the w-sum is ≪√(δ log R). Total: ≪Jδ^{3/2}l²H/M against ≥Jl^{−2}H/M, which is absorbed. Correct.
* **Hits.** Each compatible class mod M costs ≤2/(ℓ−3) per prime ℓ>7 of G, which is G^{−1+o(1)}. The bound per N is (JH/M)·l²·N^{−1+o(1)} with absolute o(1) exponents. Summing gives L₀^{α−1+o(1)}·l², which beats l^{−2} as L₀→∞. The tail beyond R^{1/10} is R^{1−(1−α)/10+o(1)}+R^{4α+o(1)}=o(H). Correct.
* **Polynomial and prime-divisor exceptions.** These total R^{8α+o(1)}=o(H). Correct.
* **The (★) clause.** z79 Cor. D₂ has O(π(X)/log²X) exceptions, which is o(H). The reference exists and has been reviewed three times (`notes/z79/LOWER_TAIL.md` l.4, l.124).
* **Quantifiers.** The exceptional sets depend only on S, never on the graph, and the peak lemma is uniform over graphs obeying rule 2. "Simultaneous for every graph obeying rules 1–3" is therefore justified.

**Competing parents (§5 end).** The labels 3n¹¹ and (4n−1)n¹⁰ (both u even) have counting function O(T^{1/11}). The edges p→pnh←pn are checked. The exit at pn uses (a,b)=(1,n) in (4) with p≡−n (mod 4n−1), which is the word p=4nv−n−v. The omitted class −n differs from 0 and −3 exactly when n≠3. The resulting graph obeys rules 1–2 (the target level nh≤p⁴), so it isolates rule 3. Mertens over r≡3 (mod 8) diverges, so the trapped count is o(H). Correct.

## 3. Findings: required and optional fixes

**Required. All are small, and none changes a verdict.**
* **F1 (gap in written proof, one-line patch).** In §5 "Upper bound for (4)", for N∈𝓛 with **p | N**, a may contain p. The (4) condition is then not one class p≡−b/a (mod Q). The (5) sign argument still holds, but the class count does not apply. Such p only arise for N>R^{1/10} (since N≤R^{1/10}<p otherwise), and there are ≤ω(N) of them per N. Add "p | N for some N∈𝓛∩[1,(2R)⁴]" to the §4 list of prime-divisor exclusions (cost R^{4α+o(1)}). Alternatively, note that (4) is checked only at p∤N. In the same spirit, §4 should list explicitly the exclusion of coincidences pXL=pN₀ with N₀∈𝓛. It is implied by "another incoming edge to pXL", but it is not stated.
* **F2 (dangling citation).** §1 cites "the following test from `WILD.md` §1", but no `WILD.md` exists in the tree at fd5832c1d. It lives on the z86-wild branch (commits 0be072590/8eb547dec). The test is restated in full in the note, so nothing depends on the file. Before export, give the path as `notes/z86/WILD.md` §1 once it is merged.
* **F3 (§0 bookkeeping).** Replace "Review: none" with a pointer to this file. "Soluble hard primes" in the §0 Result is undefined in this note. Either say "primes p≡1 (840) with X fully split (all ES-soluble, with ≫log²p (★) solutions)" or define "hard".

**Optional.**
* **O1.** §7 "Forced prefix": "F<R" is true but unexplained. Add "F=R would force R | p". I first suspected an off-by-one there. Also say plainly that the lemma is a *lower* bound on the endpoint rank (>p/q⁵≥p^{0.24−ε}). The three contractions are therefore far from termination, which the self-attack already shows.
* **O2.** §7 "Gap and next attack": if the sentence "from q at least one path using just d>1 and full faces must win at every hard prime" is propagated anywhere, label it CONJECTURE (EVIDENCE: 50/50 controls). It is currently unlabeled prose.
* **O3.** §1/§7 framing. With full faces, the three §1 traps 229849 and 4681609 exit *at the seed q itself* (window face, queue count 1), and 3354649 exits after one step (d=3 and the dual face). The honest R2 escape evidence that does not rely on faces is the `words` column (13/53/6 queue removals). The note says this, but the §0 Result "escape three least-correction traps" could add "(also with word stops only)".
* **O4.** `exit_at` in `z86_escape_fan.py` could assert 4x>p for robustness (it is unreachable now).

## 4. The "3 forced rank contractions" versus actual termination and exit validity

* **Contraction lemma.**
  * Legality: p+af=y(at−1), and χ(af·y/r)=χ(ay)χ(r)χ(f)=−1 when χ(r)=χ(f). Correct.
  * The bound t′=⌊r(at−1)/(af)⌋+1≤⌈rt/f⌉ is correct.
  * The exact value ⌈t/f⌉ when r=1 is correct.
  * The note is right that the guard af<p is genuinely needed.
* **Forced prefix.** I checked all four rows by hand. R and F are below q and hence characters +1. b₃=qt₂−1 gives g≡1 (mod q). A negative g forces g≥2q+1 because q+1 is composite with every factor below q. The least negative divisor of qF is q, and f≥2r holds. All four rows have ay<q⁵, and t>p/(ay). Correct.
  * **Independent test:** 32 624 random primes p≡1 (mod 8) with p>q⁵, in [3·10², 10⁷] and [10¹⁰, 10¹⁴]. Every legality and guard assertion, every per-step bound t′≤⌈rt/f⌉ and t′≤⌈t/2⌉, and the endpoint t₄>p/q⁵ held. In 31 785 cases a word exit occurred within three rows. In 839 cases the path went through all three contractions, 227 of them through the negative-g repair r=q. F=R never occurred, consistent with O1.
* **Termination.** The rank strictly decreases along every path of the `run` search, and the dominance memo `best[z]` keeps the largest previously enqueued bound. Every search terminates with no depth or time cutoff, as stated. **No termination-to-success is claimed**, and the note's self-attacks are genuine:
  * at 13784401 all five primes of p+2015 have character +1, so no legal orientation exists at z=2015 (the script asserts this);
  * at 229849 the repair floors at rank 1 with defect 2250.
* **Exit validity.** Every reported exit is an explicit triple. My independent parse found **307 triples** across `retained.txt`, `fan.txt` and `rank.txt`, all satisfying Σ1/x=4/p exactly (0 failures). In my independent rank engine, the word slot was rebuilt from the three standard slot shapes and re-verified with Rav's criterion. No "missing slot" occurred.

## 5. Replay coverage

* **Lane replays (byte-identical diff)**, all under `ulimit -v 2500000`:
  * `z86_escape.py` → `retained.txt` (0.5 s);
  * `z86_escape_fan.py` → `fan.txt` (81 s, 466 MB);
  * `z86_escape_rank.py` → `rank.txt` (0.8 s).
* **Independent engines** (my own code, SymPy factorization, scripts kept in /tmp and not committed per the review brief):
  1. Fan BFS with Rav's exit criterion: 46/46 identical, plus the peak-lemma local census and the p¹¹ cap.
  2. §4 reduction consistency: 60 dyadic + 4×40 chain-catalog instances, 0 mismatches.
  3. §1 retained closure: 115/544/163 and an empty carry-stop list, identical. The hit seeds at 322030801 and 2521 also agree.
  4. §7 rank search in all four modes plus the §8 square-path follow-up on 12 primes (2521, 14281, 101641, 229849, 3354649, 4681609, 13784401, 27720001, 322030801, 21841, 40013²±840). Every status and every queue-removal count matches (e.g. 2521: whole closed/18, proper 24, all 5, words 5, square closed/9; 3354649: words 53, square closed/27).
  5. Forced-prefix census (§4 above).
* The CERTIFIED finite claims therefore now have **two independent engines**, upgrading the note's "one engine, no independent check".

## 6. Not checked

* The numerical constants inside the textbook semilinear and Selberg sieve statements, beyond the structural and uniformity checks above.
* BV itself and the Burgess–Vinogradov exponent (classical).
* z79 Cor. D₂ (relied on its three prior Opus reviews).
* The FOREST_DEEP_ASTRA §2 five-slot lemma (only through the 307 explicit verified triples).
* The asymptotic o(H) claim of the competing-parents construction (read, not tested numerically).
* Primality certificates from `z85_descent.prove` (SymPy `isprime` agreed on all panel primes).
* `WILD.md` §1's own derivation (absent from this tree).

## 7. Promotion recommendation

The note's triage stands: **BARRIER-SCOPED** (the fan trap theorem, a one-line FRONTIER §6 entry with the exact rule-1–3 scope and "rel. BV + semilinear/Selberg sieves"), **METHOD-CX** (§1 least-correction traps; §5 rule-3 necessity), and **NULL** (§§7–8, WAVES only). **STATUS delta: none.** This is warranted after F1–F3 are applied. This is one cross-lab review. Nothing here is a HEADLINE/RECORD that would need a second.
