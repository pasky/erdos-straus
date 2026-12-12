# Hostile cross-lab review: z91 HEIGHT R1a (Opus)

**Assigned:** `9ffec5aa2..78578bcd6` (one commit `78578bcd6`, branch `side-agent/z91-height`): `notes/z91/HEIGHT.md`,
`scripts/z91_height.py`, `data/z91/height/screen.txt`. Reviewed via `git show` of that exact commit; no uncommitted work.
**Author lab:** GPT (Astra). **Reviewer:** Claude Opus.

**Overall verdict.** All three mathematical items are **correct as scoped**: the abc→marked-point lemma (Lemma), the
CONDITIONAL-on-abc joint squarefree law on a moving quadratic ray (Theorem), and the PROVED ray-miss
Proposition (§4). The finite screen replays bit-identically, and an independent second engine reproduces every total.
No ES claim is made, and none is implied. Triage NULL / STATUS delta none is appropriate. An optional one-line FRONTIER §6
METHOD-CX entry for §4 is justified (see §6 below). One minor **required** fix (the Theorem's hypotheses, R1) and some optional
wording and citation fixes are listed.

## 1. Setup (§1): checked

* p+t and pt+1 are ≡0 mod 4 for p≡1 (4) and t≡3 (4). The witness triples `(K,phcu,phcv)` (II) and `(uhc,vhc,pK)` (I) satisfy
  4/p = Σ1/x. I checked this by hand, and the script asserts it on every hit.
* e≡3 (8) and r odd give t≡3 (8). With p≡1 (8), A and B are odd. 4A≡t and 4B≡1 mod p give (A/p)=(e/p)=−1 and (B/p)=1. The
  condition p∤r is automatic because r<√p.
* e≤p^.16: by Burgess, the least nonresidue n₀≪p^{0.1517+ε}. In the Mordell classes (squares mod 840, p≡1 (8)) we have
  (2/p)=(3/p)=(5/p)=(7/p)=1, so n₀≥11 is prime. Multiplying n₀ by 1, 3, 7 or 5 for n₀≡3, 1, 5, 7 mod 8 gives e≡3 (8),
  e squarefree and (e/p)=−1. Correct.
* gcd removal: if a,b|K, then (a/g)(b/g)|lcm(a,b)|K. Also (g,t)=1 because (K,t)=1, so the opposite residues survive.
  Correct.

## 2. Lemma (abc ⇒ Σ log(|Fᵢ|/rad Fᵢ) ≤ (2+ε)log M + O_{z,ε}(1)): correct, fixed-object only

* This is the standard Elkies/Langevin consequence of abc: rad of a squarefree binary form of degree d at coprime (X,Y) is
  ≫ M^{d−2−ε}. Here it is applied to XY∏Fᵢ with d=k+2. All marked points are rational, so the Belyi map is defined over ℚ
  and **ordinary ℚ-abc suffices**.
* I re-derived the sketch:
  * D+2 preimages, by Riemann–Hurwitz.
  * The fixed resultant bounds gcd(P,Q).
  * max(|P|,|Q|)≫M^D.
  * The unmarked preimages, possibly irrational, are grouped into ℚ-irreducible factors of total degree D−k. This gives
    rad(PQ(P−Q)) ≤ C·rad(XY∏Fᵢ)·M^{D−k}.
  * Bounded-height exceptional (X,Y) go into O(1).
* The deduction is valid: Σ log rad Fᵢ ≥ log rad ∏Fᵢ ≥ log rad(XY∏Fᵢ) − 2 log M, and Σ log|Fᵢ| ≤ k log M + O(1).
* **Fixed vs uniform:** the note explicitly assumes no uniformity in k or z, and the Theorem never needs it. The marked
  sets are {−j²} (A) and {−1/j²} (B) for odd j≤J, with J fixed. All dependence on p, e and m is in the point (X,Y), which
  is exactly where abc is uniform. The constants depend on J (the degree D(J) is huge), and the proof correctly requires
  "p large depending on J,δ". I found no hidden uniformity.

## 3. Theorem (CONDITIONAL on abc): correct

* **Forms.** At r=jm: 4A = p+ej²m² = X+j²Y with (X,Y)=(p,em²), coprime, and M=p because em²≤eH²<p. Also 4B = j²X+Y with
  (X,Y)=(pem²,1) and M<p². Both identities checked.
* **Per-m count.** The Lemma with ε=1 gives, for each m, at most (3·2 log p+O_J(1))/(δ log p) indices j per form that carry
  ℓ²|· for a prime ℓ>p^δ. Each such j costs at least log ℓ ≥ δ log p. The note's 12/δ is conservative: A alone gives 3/δ,
  B gives 6/δ.
* **Double count.** Σ_{r∈E}#{j|r} ≤ (#odd m≤H)·12/δ.
* **Divisor tail.** For fixed J, the indicators 1_{ℓ|r} (odd ℓ≤J) are asymptotically independent as H→∞. ω_J has mean
  ~log log J and variance ≤ mean. Chebyshev then makes the proportion with fewer than L divisors tend to 0 in the iterated
  limit. The ordering (p→∞ with J and L fixed, then J→∞, then L→∞) is valid, and H≥p^η→∞ automatically.
* **Middle primes.** For Z<ℓ≤p^δ the union bound is 4(H/ℓ²+1) per ℓ, so O(H/Z+p^δ), and p^δ=p^{η/2}≤H^{1/2}=o(H).
* **Small primes.** For ℓ≤Z, CRT gives an error O(∏ℓ²), independent of p and e. The tail of the product is O(1/Z), uniform.
* **ρ(ℓ)≤4.** There are two congruences s²≡c mod ℓ² with c a unit, each with ≤2 roots. If ℓ|pe there are no roots. Since
  1−4/9>0, the product is bounded below absolutely.
* **Uniformity.** The proof uses nothing about e beyond (e,p)=1 and eH²<p. So "uniformly in e≤p^.16, p^η≤H, eH²<p" holds.
  Because the abc constants are ineffective, the statement is asymptotic in p: it says nothing at any finite p. The scope
  line "not a lower bound for solutions" is honest.
* **Corollary.** A squarefree A with (A/p)=−1 has a valuation-one negative prime. This is trivial and correct. The
  contrapositive ("a fixed discrepancy along any such sequence would violate abc") is correctly stated.
* **Priority/context (optional):** cite Granville, *ABC allows us to count squarefrees* (IMRN 1998), for fixed f, and
  Langevin for the Lemma. The new ingredient is the fixed-j / moving-m device, which makes the forms independent of the
  large coefficient p. Granville's argument does not directly handle a quadratic whose constant term p is a large power
  of the range H. I found no in-repo priority conflict (`git grep abc` only hits the unrelated `R17_ENDPOINT` usage).

**R1 (required, minor).** The Theorem is stated "uniformly for the p,e above", i.e. for a *hypothetical exceptional*
prime. §4 applies it at primes p≡1 (840) that are not exceptional. The proof holds verbatim for every prime p≡1 (8) and
every e≡3 (8) with (e,p)=1 and eH²<p. It needs neither the sign (e/p)=−1 nor exceptionality: drop "the p,e above" and
state these hypotheses. Otherwise §4's sentence "on abc the law in §2 holds at this same p" is not literally covered.

## 4. Proposition (§4, PROVED unconditional ray misses): correct

* **Sign bookkeeping.** For p≡1 (840) we have (3/p)=1, so (33ℓ/p)=(11/p)(ℓ/p)=−(ℓ/p): exactly one e of each pair is
  signed. 33ℓ≡ℓ≡3 (8). Both are squarefree because ℓ≥X^.15>11. Also 66X^.15≤p^.16 eventually. The progression set is a
  union of classes mod 9240, so it contains ≫X/log X primes by PNT in fixed progressions.
* **A side.** v≥ct/2 and uvh≤X give uch≤2X/t. The tuple (u,c,h,t) determines n. Σ_r X log²X/(er²) ≪ X log²X/e, and the sum
  over the list is X^{.89+o(1)}.
* **B side.** uvh≤Xt and v≥ct/2 give uch≤2X. From 4uvh≡1 and v≡−u mod t we get t|4u²h+1. Box count of e|4u²h+1:
  * Fixing h gives ≤8 roots u mod e (e squarefree with ≤3 prime factors; no roots unless (h,e)=1).
  * Fixing u gives one class of h.
  * Together: ≪UW/e+min(U,W).
* **B side, completion.** There are X^{o(1)} choices of t | 4u²h+1 ≤ X^{O(1)}, and c≪X/(UW). The bound U²W≥(e−1)/4 gives
  max(U,W)≫e^{1/3}, so each box contributes X^{1+o(1)}e^{−1/3}. Over O(log²X) boxes and X^{.04} values of e this gives
  X^{.99+o(1)} = o(X/log X). Every step checked, and r is summed over implicitly through t.
* **Application of the Theorem.** e≤p^.16 and H=p^.4 give eH²≤p^.96<p, so (given R1) the abc law applies simultaneously
  on these silent rays.
* **Logic of the kill.** It is unconditional as a *method* kill. If abc holds, "silent ray(s) ⇒ radical/squarefree
  deficit" is false at these p. If abc fails, the planned abc contradiction is unavailable anyway. The note's "Limit"
  paragraph (no control of the least signed seed, no inverse implication) is accurate.
* **Novelty (Assessment).** This is an elementary ET-style divisor count, and it is not claimed as deep. It is consistent
  with the z81 `GEOM_COMB` "simultaneous multi-window QNR budget failures" and the z81 least-nonresidue density-1 hit,
  because those concern different e ranges (§4 uses e≥X^.15, not the least seed).
* **Scaled sanity scratch** (not the asymptotic statement): I sampled 150 primes p≡1 (840) with (11/p)=−1 in
  [10⁷,2·10⁷]. Both rays e=ℓ and 33ℓ were fully silent (both types, all odd r) for 147/150 primes at ℓ=1019 and
  148/150 at ℓ=4003.

## 5. Script, data and tests: replayed

* **Exact replay.** I ran the committed script, extracted via `git show 78578bcd6:scripts/z91_height.py`, under
  `ulimit -v 1200000`, `timeout 85`, with SymPy. It took 1.1 s, and the output is **byte-identical** to
  `data/z91/height/screen.txt`.
* **Independent engine.** I wrote a scratch replay with a different factorizer (GNU coreutils `factor`), my own Jacobi
  symbol, and a different hit test: any two divisor residues s, −s mod t, with no gcd reduction. It reproduced every panel
  total, (inputs, seeds, levels, sf, hits, sf_hits):

  | panel | totals |
  |---|---|
  | F1 | 50/0/0/0/0/0 |
  | F2 | 12/12/120/87/29/14 |
  | F3 | 285/285/1718/1450/121/85 |
  | F4 | 14/14/1114/711/7/2 |
  | G* | 38/38/331/199/27/4 |
  | controls | 3/3/21/13/2/0 |

  It also matched the spot rows: 1726201 (e=19, 151 levels, 122 sf, no hits); 10868474401 (10/10 sf, no hits); 8813281 and
  1134241 (hit at r=1).
* **Cap claim.** "Cap never binds" for F4 holds: the maximum is √(8813281/51)≈416<2001.
* **Hit criterion.** "Hit ⇔ ∃ divisors with opposite residues" is the exact Type I/II criterion at level t, and every hit
  is certified by an explicit ES triple (assert).
* **Local product, scratch (not in the note).** ∏(1−ρ/ℓ²) against the observed sf fraction: 0.796/0.808 (1726201),
  0.761/0.774 (8813281), 0.452/0.453 (5212561), 0.736/0.713 (329617). This is consistent, though at this size it is no
  test of abc.
* **Labels.** The screens are labelled EVIDENCE, with "no independent replay" stated. This review now supplies one. The
  falsifier conclusion ("kills an unconditional finite implication sf-along-ray ⇒ payment, not a large-p one", e.g.
  10868474401) is correct.

## 6. Labels, triage, ES scope

* **Labels.** "CONDITIONAL on abc (law); PROVED (ray misses, rel. PNT in fixed progressions)" is correct. The divisor
  bound is also used, but it is elementary. Burgess is used only in the §1 motivation, which neither the Theorem nor the
  Proposition needs.
* **No ES overclaim.** §0 Scope and §2 both say there is no implication from ES failure to a discrepancy.
* **Triage.** NULL with STATUS delta none is acceptable. Optional: one FRONTIER §6 METHOD-CX line, for example "ray-only
  abc route: under abc the squarefree law holds on X^{.04} fully silent signed square rays at density-1 p≡1 (840), so
  'silent ray ⇒ radical deficit' is false (`notes/z91/HEIGHT.md` §§2,4)". Merge it with any existing abc/radical-deficit
  dead end.

## 7. Required / optional fixes

* **R1 (required, minor):** restate the Theorem's hypotheses for general primes p≡1 (8) and e≡3 (8) with (e,p)=1 and
  eH²<p (§3 above), so that §4's application is covered.
* **O1:** cite Langevin/Elkies for the Lemma and Granville 1998 for abc ⇒ squarefree values.
* **O2:** the constant 12/δ can be 9/δ, and |E|/H is normalized by H rather than by the number of odd r (H/2). Both are
  harmless.
* **O3:** unclear wording:
  * "14 sf hits for 4" in the F2 row. The 14 sf hits are spread over 7 inputs.
  * "no payment relaxed to a generated group" (§1).
  * "at each prescribed prime" in §0. Suggest "uniformly in p (no averaging), asymptotic and ineffective".
* **O4:** optionally add the local-product comparison of §5 to the screen.

## 8. Not checked

* The cross-referenced files `Z62_INVERSE` Prop 4, `notes/z86/PAYMENT.md` A, `CONDITIONAL_ES.md` and `R17_ENDPOINT.md` were
  read only for scope, not re-audited. The triple formulas from `Z62_INVERSEF` §3 were checked directly.
* The Belyi/Langevin lemma was checked at sketch level against the standard proof, not line by line against a published
  source.
* I did no literature search beyond naming Granville and Langevin. There is no Lean formalization.
* The asymptotic statements are not numerically testable. The scratch checks are sanity checks only.
