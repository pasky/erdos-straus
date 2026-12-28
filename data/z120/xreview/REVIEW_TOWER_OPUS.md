> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of z120 `notes/z120/TOWER.md`: exact gcds and interpolation in a single prime tower

**Reviewer:** Opus, the independent cross-lab reviewer of Astra work, reading only.
**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`. I worked in a fresh worktree and confirmed the HEAD.
**Scope:** I read all of `TOWER.md` (§§0–15) and `scripts/z120_tower.py`. The assignment's focus areas were the unconditional supply (§§1–3), the Dedekind-GRH assertions (§4, §11), the non-profinite lift (§9) and the three-power phase rule (§§14–15). I also checked noncircularity and limits.
**Interfaces read:**
- Murty–Petersen Thm 0.2, in `sources/uo/…BV-all-number-fields-eprint.pdf`, p. 2.
- Liu II §§4.2–4.5 ((4.5)–(4.7)), in the cached `25677214.md`.
- The statement of Theorem A and §1.1 of `notes/z84/BUDGET_MULTI.md`.

## Verdict summary

| Part | Claim | Verdict |
|---|---|---|
| §§1–3, Thm A: unconditional exact-gcd supply at p^e | PROVED rel. Murty–Petersen, linear sieve, Kummer, Gupta–Murty count, AP-PNT | **ACCEPT** (cosmetic label fix) |
| §3 "all b without GRH", with gcd changed to gU² | PROVED, same inputs | **ACCEPT** |
| §4, Thm B: every b at once | rel. Dedekind GRH for ℚ(ζ_r, p^{1/r}) | **ACCEPT**; the GRH scope is stated correctly |
| §5: charge extrapolation (6) and the strict-phase falsifier at 97, 193 | elementary, plus a finite check | **ACCEPT**; finite part independently replayed |
| §§6–7: no two-row line; denominator bound for many rows | elementary, rel. Liu II parameter sizes | **ACCEPT** (label fix: add the Liu interface) |
| §9: exact lift test (7) | elementary, plus a census | **ACCEPT**; census replayed independently for all 7 primes |
| §10: three-power division (9)–(10) | elementary | **ACCEPT**; table replayed independently |
| §11: exact phase set (11) | rel. Dedekind GRH; offset count rel. Dirichlet GRH | **ACCEPT** (label fix: name Dirichlet GRH in §0) |
| §12: adverse controls | CERTIFIED | **ACCEPT**; E-sets replayed |
| §13: four-only exit; Kneser classification | elementary plus Kneser | **ACCEPT**; independent brute-force check (below) |
| §14: changed offsets, exact set (15), no GRH | PROVED rel. §3 inputs | **ACCEPT**; framing fix needed (below) |
| §15: frozen pair, residue law (20), family count | PROVED rel. §3 inputs; adverse test rel. z84 Thm A | **ACCEPT**; framing fix needed |

**I found no fatal errors and no local mathematical errors.** All required fixes concern scope wording and labels.

## 1. Unconditional supply (§§2–3)

**§2, the parametrization and test (1).** I re-derived the following from the hypotheses:
- The identity KABC = PA + sB + C.
- The pairwise-coprimality and gcd argument.
- The reduction qA = sB + C to KC² ≡ −Ps (mod q), obtained by multiplying by KC.
- The p-unit check on A when b = 0. Here p | A would force q ≡ −KC² (mod p), so χ(q) = χ(g); the hypothesis σ = −χ(g) excludes this.
- The uniqueness of the smallest denominator. The residual is q/(Px) because x = (P+q)/h, not (P+q)/K.

I also re-derived the character identity (2), (−K/q) = −χ(g)^e = σ^{e+b}, including its Jacobi version for composite q at b = e, and the identity (KCA − s)q = Ps + KC². The parity table follows correctly. So do the local contents on the two clean edges, −q²/(KC²) and −q/(KC²), and the claim that every nonsquare class occurs with σ = +1.

**§3, the prime selection lemma.** I checked each step.
- **Kummer independence.** A product with exponents 0 < a < r is Eisenstein at l, and its real r-th root is non-normal for odd r, so it cannot be an r-th power in ℚ(ζ_F).
- **Conjugacy.** A lift acting nontrivially on each radical keeps that property under conjugation, because it fixes ζ_r (q ≡ 1 mod r for r | R).
- **The abelian subgroup.** Gal(L/ℚ(ζ_R)) is abelian, meets the class, and has index φ(R).
- **Murty–Petersen level.** The note's level matches Thm 0.2: η = max([E:ℚ] − 2, 2) for the largest abelian H meeting C. Hence a = max(2, φ(R) − 2), and the sieve level X^{3/(4a)} lies below X^{1/a}.
- **Disjointness.** L ∩ ℚ(ζ_d) = ℚ for squarefree d prime to F, by ramification.
- **The sieve.** The lower linear sieve at s = 3 gives ≫ X/log²X.
- **Gupta–Murty count.** Its exponent is (1 − 1/(4a))(1 + 1/m) < 1 when m > 4a.
- **Conclusion.** The index is at most 2, and q ≡ 3 (mod 4) gives all squares.

**§3, the lift.**
- v_ℓ(p^M − 1) = w_ℓ follows by LTE, because ℓ ∤ M/(ℓ−1). Here ℓ > Mp^E + M + 1, and ℓ does not divide any q − 1 or any ℓ′ − 1, the latter because all the ℓ lie in one dyadic interval.
- Powers of p^M fill 1 + ℓ^{w}ℤ, so exact valuations u ≥ w can be forced by CRT in t.
- The test mod q persists along e ≡ E (mod M) for b affine in e, since q − 1 | M.

The GRH-free "all b" variant, which takes C = 1 and K′ = hgU² with spare valuations ≥ 2(q−1), is also correct. The sign stays χ(gU²) = χ(g), and the residue is unchanged mod p^D.

**Finding (cosmetic).** The §0 label for Result 1 should also name Kummer theory and the Gupta–Murty collision count. Both are used.

## 2. The Dedekind-GRH assertion (§4, §11)

**§4.1.** GRH enters only through Lagarias–Odlyzko for ζ of ℚ(ζ_r, p^{1/r}), for r between Y^α and √Y/log⁶Y. Bounding log d_L/n_L by O(log pr) is correct. The middle range √Y/log⁶Y < r ≤ √Y log²Y is handled by a dimension-two upper sieve on m and 2rm + 1, which saves the needed log factor: Σ1/r = O(log log Y/log Y). The tail uses the bound log ∏_{i≤I}(p^i − 1) = O(Y/log⁴Y). The first three conditions in (3) use the ordinary Bombieri–Vinogradov theorem with s = θ/α > 2. So the statement "rel. Dedekind GRH for ℚ(ζ_r, p^{1/r}) at odd r" is exact.

**§4.2–4.4.**
- **Large sieve.** It leaves O((Y + X²)/L) = O(log²Y) exceptional q, using Y = X³.
- **Wieferich-type count.** Five-fold products of q are below ℓ² since 32X⁵ < X⁶. They are distinct (ℓ−1)-th roots of unity mod ℓ², so the bad q per ℓ are O(ℓ^{1/5}). Markov's inequality gives O(X^{3/5}) bad q overall.
- **Subpool mean.** The bound 0.02/0.48 < 1/10 holds, because ρ(ℓ²) has odd order greater than 1, so neither it nor its twist by the Legendre symbol is principal.
- **Collisions.** The expected number is O(N² log⁴Y/Y^α) = o(N), since β < α.
- **Fourier bound.** The coefficient bound (2/3)^n holds, using AM–GM on (1 + Re z)/2.
- **Payment.** A non-Wieferich ℓ avoids one lift. A Wieferich ℓ works for every lift, because q^{ℓ−1} ≢ 1 (mod ℓ²).
- **CRT.** The moduli ℓ(ℓ−1) have pairwise gcd 2 by the roughness condition.
- **Key point.** The exponent e is not fixed before the box is built. u = −p^{e+b}/K varies with e, but the box covers every square class.

**§11, the letter lemma (12).**
- The correction σ(cσc)^{x}, with x = (T−1)/2, kills both radical exponents because T is odd.
- Disjointness from ℚ(ζ_l, p^{1/l}) follows from solvability, a cyclotomic abelianization, and L being unramified at l.
- The tail density is O(1/R) by GRH plus Brun–Titchmarsh. Only density relative to all primes is needed.
- The index of ⟨p⟩ equals T exactly, and −q/p lies in ⟨p²⟩.
- The grid CRT (n ≡ −1 and n ≡ 0 mod the m's, with p^H fixed in ⟨p²⟩) gives exactly the divisibilities claimed.

**Finding (cosmetic).** The offset count in §11, "≫ Y/log Y offsets with q ≡ 3 (8) and χ(q) = −1 at Y = C log²p", is relative to **Dirichlet** GRH, as the body says. The §0 line for Result 4 says only "Dedekind GRH … §11 as stated there"; it should name both. Theorem B in §0 says "rel. also" Dedekind GRH, but B does not use Murty–Petersen.

## 3. The non-profinite lift (§9)

The proof of (7) is correct.
- L | p+q, so o | M is necessary.
- On the common support of L and V, the element p^{2o} has depth s_ℓ ≥ 1 (≥ 4 at 2). Its powers fill 1 + ℓ^{s}ℤ, with ℓ-power periods, so the conditions on m are independent. That gives the test gcd(V, p^{2o} − 1) | p + q.
- The choice of b_i ≤ ord_q(p) ≤ M makes both rows strictly mixed.
- The valid M are periodic with a period dividing ord_V(p), which gives the bound M < q + V.
- The local corollaries hold: s_ℓ = w_ℓ + v_ℓ(o) for odd ℓ (by LTE), and v₂ = v₂(p−1) + 1 + v₂(o) at 2.
- The 409 trap is right: the joint o = 12 gives 2⁶·13 = 832 ∤ 416.

## 4. The exact three-power phase rule (§§14–15)

**§14, division.** I checked that (p^a + qR)(p^b + qS) ≡ p(p^c + qRS) forces every common prime power into qRS(p+q), and hence into p+q. Combined with UV/W = L^d·D and L ≡ 2 (mod q), this gives (14).

**§14.1–14.2, signs.** I checked every sign used.
- (16) gives qR ≡ 3 (mod 8).
- For left letters, (ℓ/R) = (R/ℓ) = (−q/ℓ) = (ℓ/q) and (ℓ/S) = (p/ℓ). This gives group (18), with R and S swapped on the right.
- The sign of −2 matches by (2/R) = −(2/q).
- (D/R) = (p/D) = (D/q) holds for D supported on Z ⊂ p+q, via (p/z) = (−q/z) = (z/q).
- (L/R) = (L/q) holds because R ≡ −p²/q (mod L).

**§14.1–14.2, generating the square groups.**
- Odd r | J are handled by the paired r-th-power marks. Primes of only one of R − 1 and S − 1 are handled by a single projection. S is chosen ≢ 1 modulo the other odd primes of R − 1.
- The 2-part uses "square but not fourth power" marks, which suffices for any v₂(R−1).
- These fourth-root conditions are conjugacy-invariant because the lift fixes i.
- Murty–Petersen is applied over ℚ(ζ_{4J}), with block size 4·max(2, φ(4J) − 2).
- No GRH enters. The §0 claim "no GRH" is correct.

**§14.3, the lift.**
- Starting depths come from a ≡ b ≡ 2 (mod M).
- Left letters pay the left window and the centre through p^a ≡ −qR and p^{b−1} ≡ S; right letters do the same symmetrically.
- L^v divides only the left window, since L > p² + q.
- The free S-class of A and the free R-class of B settle the centre congruence modulo R and S. Only the q-part, which is equivalent to (14), remains.
- The upper inclusion of (15) is unconditional for any marks satisfying (13).

**§14, structural note.** The 4,4,2 impossibility is correct. Every prime of an odd mark at offset qR has (ℓ/qR) = 1, while (−4/qR) = −1.

**§15.**
- **Common prime powers.** They divide QRS(p+q), and so p+q.
- **Classes.** R ≡ −p²/Q and S ≡ p (mod Z*) make Z* divide the left and centre windows, and Z_q the right window.
- **Right-letter sign.** (ℓ/R) = (p/ℓ)(ℓ/(Q/q)) holds, with Q/q ≡ 1 (mod 8).
- **The frozen W.** I recomputed −UB ≡ (p^{a+i}/2)·2p^{c+k−a−i} = p^{c+k}.
- **The test.** gcd(U, V′) = D, and B′ ≡ g (mod q) ⟺ (14).
- **Residue law (20).** B′ ≡ g/n (mod Q) is consistent mod q, because c − a + 1 = b.
- **Family count.** The coloring bound is exp(O(log p/log log p)). For prime q, a 2Δ-degenerate graph gives O(log p/log log p) families. The lower bound uses the conflict "ℓ | Q versus ℓ | Z_{q′} must divide U", which is valid within (19).
- **Adverse test.** Its interface matches z84 Thm A: q_i ≡ 7 (16), forced windows, p ≢ −q_i (mod q_j). The equivalence "signed px-box misses −1 ⟺ F(q) ∩ {0,1,2} = ∅" is correct, because F(q) is symmetric under w ↦ 2 − w via y ↦ x²/y.

**Noncircularity: OK.** No base solution, successful y, or element of F(q) is used to build the levels, multipliers, blocks or frozen triples. The construction needs Z_q and the primes z | Z_q with p ≡ 1 (mod z), but that is window data, not a solution.

**Limits: this needs a framing fix (local).** By (15) and §7, the three-row join succeeds at q **iff** 4/p has a solution with least denominator (p+q)/4. §15 says so itself ("loses no ordinary solution"; "(20) is exact"). So §§11 and 14–15 are an exact, lossless re-encoding of ES(p) window by window. They neither reduce ES nor gain any information about it. §0 Result 3, "attain the exact joint phase set … for all eligible q<p simultaneously", does not state this equivalence. A STATUS-only reader could take it for progress.

## 5. §§5–7, 10, 13

**§6.** These steps all hold:
- **Grouping.** A nonzero group is bounded between exp(±o(H)) by its common denominator.
- **Slopes.** Integer slopes come from projecting π/H onto the kernel, with an o(1) residual even when some entries tend to ∞.
- **Primitivity.** L and L′ are handled at a large prime of d. G is handled at q, where the orders +1 and ≤ −1 conflict.
- **The two λ cases.** For positive λ, every coefficient has a zero entry, so the combination vanishes. For negative λ: the top coefficient of G is a singleton; mixed coefficients of L and L′ have a d-adic ratio; only L′ with a = 0 survives; its top vector is (1, u, 0) with u ≤ 1/d → 0.

**Liu II forms.** I confirmed against `25677214.md` that (4.7) normalizes to (1, 2d/p^j, p^{−e}) and (4.6) to L′. The sizes log d ≤ Y^{k+1} and h ≥ u ≫ e^Y/Y^k give log d = o(h).

**§7.** The bound x < p/2 is right (k ≥ (3p+1)/4). The argument that a ≤ z would force z ≤ 1/2 is right.

**§10.** The divisor bounds |p^{n+1} − (−q)^{n+1}| and |p^n − (−q)^n| are right.

**§13.** The Kneser step is right: the stabilizer is trivial because S contains 0 and 1 but not m, giving |S| ≥ 2n + 1. So is the "six residues 0, ±1, ±b, b+1" step.

**Finding (cosmetic).** In §13's "Sufficient condition" paragraph, the hit direction silently needs 2v + 1 ≥ r from the preceding paragraph. It should be restated there.

## 6. Replays

I ran the author's script with ulimit 1.8 GB and a timeout; it passes all checks in 0.9 s. I then wrote my own independent checks (sympy-based, scratch only), different code from the author's engine:

- **§5 joins.** I rebuilt all three from (p, q, M, b, d) and reproduced the outputs and gcds (2, 4 → 1; 161, 49 → 1; 990, 495 → 55).
- **§5 strict-phase falsifier.** Enumerating all (q, d, r) gives exactly the listed survivors at 97 and 193, and none satisfies dr² | x².
- **§9 census.** I get 0, 0, 1, 1, 33, 15 and 24 for p = 17, 89, 97, 193, 409, 2521, 3361, matching the note.
- **§10 table.** All five rows are valid marks with odd charges, W = lcm(U,V), none dividing x², and the descents are valid. At 97 and 3361, ord₃(p) = 1, and my complementary output differs from the note's but is equally valid.
- **§12.** The E-sets are {3,4,5}, {1,2,3}, {3..9} and {3..9}, and every proper quotient is fully covered.
- **§13, new control.** I brute-forced every prime p ≡ 1 (mod 16) below 3·10⁶ at q = 31 (27,055 primes). The prediction "S meets the target" matches the direct window test in every case, as does the full a-class classification of §13. At q = 151 (f = 10, m = 5, 512 | p+151, p < 6·10⁷) there were 3,721 primitive cases. "n ≥ m−1 ⇒ hit" and "n = m−2: miss ⟺ all ±a" hold with no violations, and both branches occur (87 misses, 955 hits at n = 3).
- **§14 example.** All three marks at offsets 91, 371 and 4823 are valid, D = 5, y = 20, giving (50, 1930, 4825).
- **§15 example.** The counts 4, 4, 0, 1 are right, as are the primality and class of R and S, gcd(R−1, S−1) = 16, and every block-letter condition except the period coprimality, which I took from the script.
- **§8.** I confirmed the gcd-6 Type I solution at 17⁵.

## 7. Required fixes (all non-fatal)

1. **Local (framing).** Add to §0 Result 3 (and Result 4 for §11): "success at q ⟺ 4/p has a solution with least denominator (p+q)/4 (§7, §15). Hence §§11, 14–15 are an exact re-encoding of ES(p) through the windows q<p, not a reduction." The WAVES z120 `−` line (L23) is consistent with this and could cite it.
2. **Cosmetic.** Expand the §0 Result 1 label with Kummer theory and Gupta–Murty. For Theorem B, write "rel. BV, the large sieve and Dedekind GRH for ℚ(ζ_r, p^{1/r})", without Murty–Petersen.
3. **Cosmetic.** Change the Result 2 label to "PROVED (elementary) rel. the Liu II §§4.2–4.5 parameter sizes as quoted in §6".
4. **Cosmetic.** In Result 4, name Dirichlet GRH for the §11 offset count.
5. **Cosmetic.** Restate 2v + 1 ≥ r in §13's "Sufficient condition" paragraph.
6. **Cosmetic.** §9's first sentence, "First pin 6a43cb…", reads as a leftover. Reword or delete it.

## 8. Residual uncertainty and skipped parts

- **External theorems used as interfaces, not re-proved:** Murty–Petersen (statement checked), the Friedlander–Iwaniec linear sieve, Lagarias–Odlyzko effective Chebotarev, Kneser's theorem, the multiplicative large sieve, the smooth explicit formula, and z84 Thm A (statement only).
- **Liu II.** Only (4.5)–(4.7) and the §4.3 sizes were checked. The "Application" paragraph is therefore only as good as that reading.
- **Partially checked.** §5's "how close the supply gets" and chunking argument, and the "markers" remark, were checked for logic only. The §15 example's claim of group generation was checked by a hand argument (Burnside basis on the 2-parts plus coprime odd parts), not numerically.
- **Not run.** No Lean was involved. I did no bulk searches beyond the bounded §13 brute-force check above, and did not attempt to build the CRT-sized high powers.
