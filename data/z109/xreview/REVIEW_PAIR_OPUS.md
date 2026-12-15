# REVIEW_PAIR_OPUS — independent hostile review (Opus, cross-lab) of z109 PAIR

Author note `notes/z109/PAIR.md`, script `scripts/z109_pair.py`. Read via `git show`; no checkout or merge. Base for
dependencies: `notes/z108/GEOM.md` at `022a2180d` (Opus-accepted, `68bc78d6e:data/z108/xreview/REVIEW_GEOM_OPUS.md`).
Replays: `data/z109/xreview/rev_pair_replay.py` (independent engine: exact `Fraction`/int rows built from GEOM (3),
SymPy only for `factor_list`/cyclotomics). ES remains open; nothing here is or claims a proof of ES.

## R1 — commit `63c57536df2f0b32558b6c89781c4cc582a14f7b` (range `main..63c57536d`, whole note + script)

**Verdict: ACCEPT at the stated label (CONDITIONAL on GEOM (4)); no MUST fixes.** Examples PROVED unconditionally: confirmed.

| claim | verdict | how checked |
|---|---|---|
| §1 even order impossible (Jacobi), hence m even | correct | reread: k≡−1 (4), (q/k)=1 for odd q∣AB by reciprocity, (2/k)=1 via k≡7 (8), vs (AB/k)=(−1/k)=−1 using gcd(B,k)=1. Brute force C: h∈{4,8}, p≤23, n∈{2,4,6}, k<60, A,B<80: 76,704 candidates, 0 rows. Classical (Mordell/Yamamoto-type square obstruction). |
| §1 (4): v=w ⇒ A,B,k bounded ⇒ E(h,p) | correct, elementary | hAB∣k₂p^m−k₁≠0; specialization by order of p mod hAB. |
| §2 reduction to w/v=F(1)/G(1), deg F=deg G, F,G squarefree coprime | correct relative to GEOM (4) and the moving-Stein-base form of GEOM (12) | checked: a=0 by p-adic valuation; h(vN₁^b)=o(log P) via gcd(N₁,N₂)∣k₂p^m−k₁; |exponents|≤1 by private positive mass (|ord_ℓ w|≤ord_ℓ N₂); leading coefficients positive and equal modulus ⇒ leading ratio 1 ⇒ γ=1 by spacing; Gauss integrality. Note correctly says the γ-normalization fixes **w/v**, not v. |
| §3 factor classification of 1+(aZ^D)^e (Capelli; −4K⁴ excluded 2-adically; split iff 2∣D and d₀∣u, halves irreducible) | correct | reread Capelli/conductor steps; SymPy `factor_list` on 13 cases (a∈{3,7,11,15,147,171,343}, e up to 21, D∈{1,2,4,6}) all match the predicted degree pattern (replay D). This is the Aurifeuillian splitting (Schinzel's criterion) — SHOULD cite. |
| §3 split case: f(ρ^b)=χ(b)f(ρ), S_g≠0 for odd g≤e/d₀ ⇒ β≤1/(2d₀) | correct | Galois action τ_b(ρ/√(−a))=χ(b)ρ^b/√(−a) gives the twist; S_{nb}=χ(b)S_n, orbit of n contains gcd(n,e), stabilizer forces d₀∣e/g. Y-root grouping of Z-factors is by full fibres, so the Y-expansion is legitimate. |
| §4 signed totient gap R≥35 | correct; independently confirmed | Möbius identities E_t=ε_{e/t}, Σb_r/r=0 and leading term a^{−e/R} (no collision since r odd) rederived; the case analysis (prime powers 3,9,5,7,11; 3b_q+b_{3q}≡0 mod q with |·|≤6) verified line by line. Brute force B (meet-in-middle over all ε∈{0,±1}^{div e}): all odd e≤3000 (≤20 divisors, none skipped; 934,314 balanced patterns) and odd e≤15015 with ≤16 divisors (620,520 patterns): min R=35 exactly (e=105, 945, 1575 witnesses). |
| (2): thresholds, 1/14 always, 1/35 at p≥19 | correct | d₀≡3 (4), p∣d₀ ⇒ d₀≥p or 3p. max over p is 1/14 (p=7). |
| §5 sharpness 1/14 (p=7,m=6) and 1/35 (p=23,m=104), each h=4,8 | **independently attained** | Replay A builds actual GEOM (3) rows at both orders (Σ1/u=h exactly, v_p pattern {0,i,i}, v_p(t₁+t₂)=i, u∈ℤ[1/p]_{>0}, gcd(A',B')=1, hA'B'∣N₂, max u≤p^s) at j=15,29,43,141,701,1401 (p=7) and s=315,525,2205,10605 (p=23). |w/v−1|·P^{1/14}→2.2982 (=2·7^{1/14}) and |w/v−1|·P^{1/35}→const (=23^{−312/105}) — stable, so the exact rates are 1/14 and 1/35. Author script also passes. Both examples have k₁=k₂=1, i.e. GEOM's stronger O(P) height: consistent with GEOM §10 fixed delay, which only claims finitely many v, never v=w. |
| "arbitrarily small δ" when m+1<7 or odd prime power ≠p | correct | e∈{1,3,5}: no balance (1,2 / 1,4), no split (d₀≥5, ≡3 mod 4, p∣d₀); superincreasing totients for q-powers. |

**SHOULD (non-blocking):**
1. §5 p=23: "with `1+X` left over" is inaccurate — the cofactor of A'B' in 1+X¹⁰⁵ is (1+X)Φ₁₀Φ₇₀Φ₂₁₀; only 8∣1+X is needed (script tests divisibility only, so math is fine). Reword "a cofactor divisible by 1+X".
2. (2) actually gives δ>1/35 for all **p≥13** (p=13: 1/78; p=17: 1/102); p=5,7,11 are the only exceptions (1/30,1/14,1/22). "p≥19" is true but not the content of (2); state p≥13 or "p∉{5,7,11}".
3. Priority: name the split as Aurifeuillian factorization (Schinzel 1962 criterion) and the §1 parity as the classical square obstruction; no novelty is claimed, but pointers avoid a reader thinking these are new.
4. §0 Triage METHOD-CX is right; the R1 STATUS delta "none" is appropriate (no ES theorem; GEOM equivalence family).

**Not covered by this review:** GEOM (4) itself and any Lean/Vojta audit; the moving-Stein-base version of GEOM (12) was checked structurally (same machinery as GEOM §10 nonlacunary, Opus-accepted), not rederived from scratch. Brute force B does not cover the 105 odd e≤15015 with >16 divisors (orchestrator clarification: two attempts at this optional enumeration were stopped manually, the second launched before the stop instruction was received; neither is counted) nor any e>15015 — the written §4 proof is general and is what I accept.

## R2 addendum — range `63c57536d..8996196550f5c4e3a37b388d63ff6e4952208b2c` (§0 and new §7)

**Verdict: ACCEPT at the stated label (CONDITIONAL on GEOM (4)); no MUST fixes.** No new computation (none claimed; none rerun).

* **Height multiplier convention.** H_i=max(2,max u_l/p^i) normalized at each row's *own* order. On two-pole rows u₁,u₂≍(A+B)/(hA)=O(1) (v≍1) and u₃=N/h, so H_j≍2+k₁, H_s≍2+k₂ — correct; normalizing the second row by P instead would only change constants by p^m. "Comparability" and "log H_j∼log H_s" both imply (7) (bounded H_s gives bounded H_j). ✓
* **(8) hAB∣(D₀/g)².** AB∣A'B'F(1)G(1)∣N₂² (2-part: ord₂(hAB)≤ord₂ N₂+ord₂ N₂ using hA'B'∣N₂), hAB∣N₁, N₁−N₂=D₀P, gcd(gP,hAB)=1. ✓ The author is right that the square is a real loss.
* **(9) exponents/coefficients.** k₂=l^e; equal-weight: U=a=l p^{s/e}, b=e, L=l^{r₀}=k₂^β exactly. Split: d₀=sqf(lp) (p^{s/e−1} is a square), so l₀=√(lp/d₀)∈ℤ, U=√(a/d₀)=l₀p^{(s/e−1)/2}, b=2e, L=l₀^{r₀}≍k₂^{r₀/2e} (factor (d₀/p)^{r₀/2}, bounded). I verified F(1)=f(U) with f(X)=∏_τ(1−Xτ(θ)), θ=√(−d₀)ζ_u^{−1/2} fixed on the pattern ⇒ f∈ℤ[X], f(0)=1. Palindromy: roots on the unit circle (in Y=√d₀U), real coefficients, f>0 on ℝ_{>0}, so leading coefficient +1 and Yⁿf(1/Y)=f(Y); hence deg-drop r₀ = order at 0, β=r₀/b, consistent with §3 (r₀≤g in the split case, r₀=e/R in the balance case, so L∣k₂). L∣U^{r₀}∣f(U)−g₀(U); k₂∣A'+B' ⇒ k₂∣Af+Bg₀ (lowest-terms cancellation only helps); g₀(U)≡1 mod l₀ ⇒ L∣A+B. ✓
* **Growing k₂.** lcm(L,k₁)∣S and gcd(L,k₁)∣g give Lk₁/g≤S≪(k₁+p^mk₂)/g, hence k₁≪k₂^{1−β}≤k₂^{1−δ}, contradicting H_j≫H_s^{1−δ+ε}; bounded k₂ plus log H_j=O(log H_s) bounds k₁, then S, then v finite ⇒ specialization. ✓ (Equal-ratio subsequences are bounded by (4).)
* **Dirichlet choice of m.** With m+1=q prime ≠p: divisors {1,q}, φ=1,q−1 ⇒ no balance; split needs p∣d₀∣q ⇒ none; so §1 gives v=w at every δ>0. Converse: lifts need only T∣m (T = lcm of lift periods); Dirichlet gives q≡1 mod T, q≠p, and m=q−1 is even as required by §1. ✓ Correctly scoped: m fixed, not varying between pairs.
* **Growing k₁ only, (10).** d=S/k₁, q=D₀²/(AB) bounded integers, h∣q; (1+v₀)²=qd²v₀ since k₁/D₀→1; (−q/p)=−1 via (AB/k₁p)=1 (reciprocity, k₁p≡−1 mod 4, ≡7 mod 8 if 2∣AB), (AB/k₁)=(−1/k₁)=−(−1/p). h²∣q: ε₁=0 by parity in the balance case, Φ_{2u}(a) odd for odd u>1 ⇒ ord₂AB=ord₂A'B'≤ord₂D₀−ord₂h. Finite list via qd²≤h²/(η(h−η)); only rational root v₀=1 ⇒ qd²=4, h=4, p≡3 (4), already soluble. Pell constraint a x²+b y²−d ab z x y=d p^m k₂ follows from D₀=abzxy. ✓ "What remains" is honestly scoped (no implication at arbitrary asymmetric growth).

**SHOULD (R2):**
1. §0 Result: "specialize at any positive rate for matched multiplier growth" — state that the matching is δ-dependent, i.e. cite (7) `H_j≫H_s^{1−δ+ε}, log H_j=O(log H_s)` (or the simpler sufficient `log H_j∼log H_s`) in §0; also add the m+1-prime alternative there. Scope line still describes R1 only.
2. Notation: §7 reuses `a,b` (cyclotomic base a, exponent b, then squarefree a,b in the Pell line) and `d` (GEOM degree vs S/k₁). Rename (e.g. `b→β-denominator κ`, Pell `a₀,b₀`, `d→d_S`).
3. Add the one-line justification that l₀ is integral (d₀=sqf(lp)) and that f(U)∈ℤ[U] (the θ-orbit formula above); both are currently asserted.

**Not covered (R2):** as R1 (GEOM (4), moving-Stein-base (12) structurally only). No computation added or replayed for §7.

## Coverage summary
Commits reviewed: `63c57536d` (full note, script, all proofs §§1–5) and `8996196` (§0, §7). Replays: author script (pass);
`rev_pair_replay.py` parts A (attainments, both h), B (gap, coverage above), C (even order), D (factor patterns).
Replay: `ulimit -v 3000000; timeout 1500 uv run --offline --no-project python data/z109/xreview/rev_pair_replay.py 3000`
and `… rev_pair_replay.py gap 3000 20 17`, `… gap 15015 16 1`. No MUSTs; author follow-up = SHOULDs above, to be applied
by the author in their own branch.
