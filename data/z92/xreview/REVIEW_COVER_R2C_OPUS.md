# REVIEW_COVER_R2C_OPUS — cross-lab hostile review of z92 COVER R2c (Astra, final round)

Reviewer: Claude Opus (cross-lab).

**Assigned diff:** exactly `fd0b43b7c..9459daaae`, a single commit `9459daaae`:
- `notes/z92/COVER.md`: §0 and new §§10–11;
- `scripts/z92_cover_strata.py`: new.

**Process:** I did not review uncommitted changes. I made no merges and spawned no descendants, and I edited nothing besides this report.

**Earlier reports:** `REVIEW_COVER_OPUS.md`, `_R1B_`, `_R1C_`, `_R2_` and `_R2B_OPUS.md`.

**Overall verdict: ACCEPT.** There are no required fixes.
- §10 is correct: the triple invariant and its identities, the dyadic depth, the cross-depth transfer and its costs, and the no-payment inequality.
- §11 is correct: the sign-conservation theorem and the exact formula R₄ = W⁻ − 3ΣL₂. The note labels the formula honestly as a re-expression, not a forcing lower bound, which is what it is.
- Both engines reproduce every number. An independent engine also checks the sign rule and the identity on 17 primes, four of them ≡ 5 (mod 8).
- Earlier fixes remain in place.
- Nothing is CLAIMED.

## 1. §10 invariant and dyadic depth (PROVED; re-derived)

**Ratios.** For a one-odd triple (u; v, w), u odd:
- 1/u + 1/w = k/N gives d/N = ku/N − 1 = u/w.
- Dividing by ρ = 2v/p gives C = pu/(2vw). This is symmetric in v and w.
- C ≡ −1 modulo both reduced levels, because d ≡ −N and ρ ≡ 1 (§9).

**T and the identities.** Write puvw = DT² with D squarefree.
- puv/w = 2uv − p(u+v) and its analogues are integers.
- So u² | DT², and since D is squarefree, u | T. The same holds for v and w.
- With A = T/u, B = T/v and E = T/w:
  - 2DABE = 2pT = p²(A+B+E);
  - DAE = pv, DAB = pw and DBE = pu;
  - C = p²/(2DA²);
  - p² + 2DA² = (2v−p)(2w−p), using 2vw = p(vw/u + v + w).

  All of these verify.

**Depth.** The 2-adic valuations of v and w are equal. If they differed, the two sides of 2uvw = p(vw + u(v+w)) would have different 2-adic valuations. Call the common valuation a. Then:
- puvw has 2-adic valuation 2a, so D is odd and v₂(A) = a, while B and E are odd.
- From 2DABE = p²(A+B+E) the left side has valuation a+1. This forces v₂(B+E) = a exactly; any other value gives valuation a or less on the right.

**Raw versus reduced levels.** gcd(2v−p, pv) is a power of p, because gcd(2v−p, v) = gcd(p, v). So the raw and reduced levels differ only by powers of p. ✓

**Extracting D.** gcd(puv/w, pvw/u, puw/v) = gcd(DE², DA², DB²) = D·gcd(A,B,E)², whose squarefree part is D. The script's removal of square factors is correct, and `assert T*T*D == p*u*v*w` checks the result.

## 2. Cross-depth transfer: midpoint exit, costs and normalization (PROVED)

**Coprimality.** If k = k_v is prime to p, then gcd(k, pv) = 1: the reduction strips only p-powers, and gcd(k, N_v) = 1. Since DAE = pv, the level k is prime to 2DA.

**Square identity.**
- k divides 2v − p, hence p² + 2DA².
- If k also divides p² + 2DH², then H² ≡ A² (mod k). ✓

**Exit.** Put L = A/gcd(A,H) and R = H/gcd(A,H). If 2LR | N_v and k | L+R, the general §9 identity gives ES. That identity holds for *any* positive pair with these two divisibilities (`REVIEW_COVER_R2B_OPUS.md` §1).

**Costs.**
- *Dyadic, automatic:* v₂(L) = a−h, v₂(R) = 0 and v₂(N_v) = a. So 2LR has valuation a−h+1 ≤ a whenever h ≥ 1.
- *Odd, not automatic:* the odd part of R must be checked, and the script checks it.

**Prime-power dichotomy.**
- With A and H units mod k, k | L+R is equivalent to k | A+H.
- At an odd prime power, the alternative is k | A−H.

**No-payment inequality.** Since v₂(A−H) = h and J is odd, no payment anywhere gives 2^h·J(A,H) | A−H, which yields the product inequality.
- The lcm-based charging is correct.
- The definitions of the collected sets do not presuppose the sign.

**Honest limitation.** The note states this correctly: no reverse inequality is known, J can be 1, and the 111-exit at 2521 involves a composite level that the inequality does not use.

## 3. §11 sign conservation (PROVED; re-derived line by line)

**Case split.**
- *p-free pair:* pz(b+c) = (2z−1)Gbc, so p | 2z−1 and m = (2z−1)/p.
- *p-divisible pair:* G = pG′ and m = 2z−p.

**Common structure.**
- In both cases z(b+c) = mG′bc with (z, m) = 1.
- Since (b+c, bc) = 1, we get bc | z. Writing z = dbc gives m | b+c and G′ = d(b+c)/m.
- m is odd and positive, and p ∤ bc.

**Reciprocity steps.**
- For odd f | bc, either pm ≡ −1 or p ≡ −m (mod f). Hence (f/p) = (−m/f), using p ≡ 1 (mod 4).
- The m mod 4 split gives (f/m) when m ≡ 3, and (−1/f)(f/m) when m ≡ 1.
- (bc/m) = (−1/m) because c ≡ −b (mod m) and (b, m) = 1.

**Parity.**
- d even: all three denominators are even.
- d odd and bc even: G is odd, and exactly r = Gb and t are even, with depth v₂(b).
- d odd and bc odd: G is even with depth v₂(b+c).

**Residues of m mod 8**, with p ≡ 1 (mod 8):
- d even: m ≡ 3 (mod 4), and m ≡ 7 (mod 8) if bc is even. This gives ε = −1, which is the T1 orientation.
- d odd, bc even: m ≡ 3 (mod 8) at a = 1 and 7 (mod 8) at a ≥ 2, so ε = −(2/m)^a.
- d odd, bc odd: m ≡ 1 (mod 4) and ε = (−1/bc), which is +1 exactly when b+c ≡ 2 (mod 4), i.e. at depth 1.

**All-p case.** The all-p case is (p, 2p, 2p), the unique one: 2 = 1/x+1/y+1/z forces (1,2,2).

**Conservation formula.**
- For odd u > p/2: K/B = 2/p − 1/u with B odd.
- e | B² and e ≡ −B (mod K) give v = (e+B)/K and w = (B²/e+B)/K.
- Both have 2-adic valuation ≥ j iff e ≡ −B (mod 2^j); for w this uses B/e ≡ −1 (mod 2^j). Combined with the mod-K condition, this is e ≡ −B (mod 2^j·K).
- The factor 3 counts the choice of odd slot, and ties v = w are counted once.
- All-even triples halve bijectively to ES triples.
- Hence W⁻ = R₄ + 3ΣL₂, and the support is finite.

**Equivalence, not forcing.** R₄ ≥ 1 ⟺ W⁻ > 3ΣL₂ is an *equivalent* reformulation, because W⁻ contains R₄. The note says exactly this ("without an independent lower bound … conservation does not force any").

**Priority.**
- The all-even (ε = −1) part is the T1 orientation of `notes/z84/EGYPT_DESCENT.md` §2.3 Lemma 2 in 2/p form. The note cites this.
- The one-odd depth rule and the exact depth-corrected identity appear new in the repository (grep and the cited files only).
- The cited files `Z62_PARITYF.md`, `notes/z75/PROOF_WILD.md`, `notes/z85/DESCENT.md`, `notes/z79/LOWER_TAIL.md` and `notes/z86/ESCAPE.md` all exist.

## 4. Replays

**Note engine** (`z92_cover_strata.py`, 0.63 s, unchanged `z92_cover_halves.py` from R2b):
- The transfer wins at 73, 337 and 2521 only.
- At 2521 the depth split is 83/6/4.
- The 2521 example matches: D = 2521, A = 4, H = 35294, a = 2, h = 1, v = 1316, k = 111, source (388234, 4058810), and the solution (658, 14946, 131876031).
- In-script assertions cover the sign rule on the one-odd source, every §10 identity, and v₂(B+E) = a.

**Independent engine** (`/tmp/r2c_ind.py`, SymPy, < 7 s for all primes). How it was built:
- It enumerates all ordered 2/p and 4/p triples by the r-loop and divisors of (pr)².
- It computes ε directly from its definition with `legendre_symbol`, including the all-p case.
- It computes L₂ by definition over the divisors of B².
- It finds D by factorization rather than the gcd trick.
- It re-implements the transfer, and asserts k | A−H in every non-paying prime-power case.

Results:
- **Conservation identity R₄ = W⁻ − 3ΣL₂ holds exactly** at 73, 97, 193, 241, 337, 409, 577, 1009, 2521, 3361, 5569, 9601 and 21841. At 2521, for example, R₄ = 54, W⁻ = 114 and 3ΣL₂ = 60.
- **Zero sign-rule violations** at all of these primes. This covers every all-even triple and every one-odd depth.
- Halving matches all-even 2/p triples exactly with the 4/p triples.
- All §10 identities hold on every one-odd record (93 at 2521).
- The transfer wins are the same three solutions. The k | A−H dichotomy check holds in every non-paying prime-power case: 2 instances, at 97 and 241.
- **Extra check:** the sign rule and the identity also hold at the p ≡ 5 (mod 8) primes 13, 29, 37 and 53. The p ≡ 1 (mod 8) pin of §10, used for (2/p) = 1, therefore appears conservative for §11. With (2/p) = −1 the mod-8 residues of m shift compensatingly; I checked this only in the a = 1 case. Optional remark only.

## 5. Labels, scope and earlier fixes

**Labels.**
- "PROVED (§§6–11, elementary including quadratic reciprocity)": correct.
- EVIDENCE (§§9–11 pressure tests): conservative. The §10–11 tables and identity checks now have a second exact engine and may be marked CERTIFIED for the listed primes.

**Scope.**
- The §0 Result accurately says "a cross-depth exit at 2521" rather than anything universal.
- §11 is explicitly an equivalent reformulation.
- No standard conjecture is invoked.

**Earlier fixes.**
- **R2b:** the Review field now cites R2B (ACCEPT) for §9 and "§§10–11 none". ✓
- **Not applied (optional, harmless):**
  - the general-pair T remark;
  - k ≠ 1;
  - the CERTIFIED upgrades from R2/R2b;
  - a positive control in the inverse script.

**Optional.**
- State the p ≡ 1 (mod 8) hypothesis explicitly in the §11 Theorem. It is currently inherited from §10. Alternatively, note that the rule also holds, verified numerically, at p ≡ 5 (mod 8).
- Mark the §10–11 replays CERTIFIED, citing this report.

**Promotion.**
- Unchanged: one FRONTIER §6 METHOD-CX line. §§10–11 may add a half-clause: "exact depth/sign conservation R₄ = W⁻ − 3ΣL₂ at 2/p (equivalent, not forcing); a cross-depth square-class transfer recovers 2521 from one-odd sources only".
- No STATUS change.
- At wave export, I suggest the export consistency pass treat §§1–11 as reviewed:
  - R1a and R1b with fixes applied;
  - R1c, R2, R2b and R2c ACCEPT.

**Not checked:**
- the general-p proof of the p ≡ 5 (mod 8) extension;
- primes beyond the 17 listed;
- external literature priority.
