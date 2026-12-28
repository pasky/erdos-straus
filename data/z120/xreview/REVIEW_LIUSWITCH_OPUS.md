> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Cross-lab review (Opus) of z120 `LIULIFT.md`, §§5 and 8–9: Theorems C, E, F, the §5.2 corollary and §8.5

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, file `notes/z120/LIULIFT.md`, plus `scripts/z120_liulift.py` where it touches my scope.

**Scope:**
- §5: the three faces, Theorem C, the §5.2 corollary and its affine check.
- §8: Theorem E (§§8.1–8.4) and the §8.5 two-prime corollary.
- §9: Theorem F (§§9.1–9.4).
- Level switches, constants and uniformity, simultaneous sampling.
- How these sections actually depend on §§1–4.
- The §11 finite example, because it illustrates §8.5.

**Not reviewed:** §§1–4 (assigned to another reviewer) except as interfaces, and §§6, 10, 12 (D, G, H, I).

## Verdict

| Item | Verdict | Severity of issues |
|---|---|---|
| §5 face table and completion criterion | ACCEPT | cosmetic (the "m<p" scope) |
| **Theorem C** (§5.1) | **ACCEPT-WITH-FIXES** | one statement over-read ("static faces all empty"), dependency labelling |
| §5.2 corollary, including the affine check | ACCEPT | cosmetic (one step left implicit) |
| **Theorem E** (§§8.1–8.4) | **ACCEPT-WITH-FIXES**. E.2–E.3 independent of §§1–4; E.1 conditional on §3.1 and the first half of §3.2 | local (input list) |
| §8.5 two-prime corollary | ACCEPT | — |
| **Theorem F** (§9) | **ACCEPT-WITH-FIXES** | cosmetic and local |
| §11 finite example (`second_pass`) | ACCEPT-WITH-FIXES | **local**: the claim is too broad; it holds only at gcd q |

**No fatal gap found.** Every quantifier order I checked is pointwise in p. The averages are only over auxiliary objects: the q-adic digit, the prime q, the auxiliary primes ℓ, or the CRT model at fixed digits. In each case a good choice is then fixed and the conclusion is proved for actual primes p in a progression. I found no place where an average over p is used for a statement about a given p.

## 1. Dependencies on §§1–4

- **§1:** representation (1) and eligibility ((−g/p)=−1 is necessary for a Type I solution of full gcd g).
  - Used in C's prepared clause, in §5.2, in E's list of eligible g, and in F's list-3 step.
  - I checked eligibility independently on small primes (§5 below).
- **§2:** the CRT/Linnik lift to ps². Used only in §5.2, at the end of §8.4 (the single s), and in §9.4 (nonvacuity).
- **§3:** used only by **E.1** (§8.4): the first-moment formula (6), its inclusion–exclusion, and the first half of §3.2 (the BV comparison from primes ℓ to the unit model, with the V_t/B_Q counts).
  - The note reuses these with g ≍ (log Z)² instead of g ≤ L^{2−ε}. The BV moduli 4gac′ ≤ Z^{3b} are unaffected, so the change is legitimate.
  - E.1 therefore inherits whatever the §3 reviewer finds.
  - **E.2, E.3, §8.5 and F's bullets 1, 2 and 4 do not depend on §§2–4 at all.** They need only §1, C's initial digits (§5.1 with Lemma Q) and §§8.1–8.3.
- **Theorem A:** §5.2 uses it only to define the index set and for nonvacuity. A's lower-bound counts are never used for the exclusions.
- **B and D:** not used anywhere in §§5, 8 or 9.
- **Lemma Q (`Z68_PC2.md` §3.1):** an internal campaign lemma, not a published theorem. C, E (via "C's small-digit inputs") and F all rest on it.
  - I checked it as an interface: the statement matches the equation 4XYZ₁W₁=αX+α′Y+Z₁ as used, and the A1/A2/B case logic reads correctly. I did not re-verify it fully.

## 2. Theorem C (§5.1)

**What I verified by hand:**
- **Face table.** Static levels have U=(m+1)/4; inverse levels have U=(pm+1)/4. Completion holds iff δ/B ≡ −1 (mod m) with δ | B², and δ>0 is forced.
- **Tail residues.**
  - q^a ∥ m: the direct tail is ≡ p and the inverse tail ≡ 1 (mod m).
  - q∤m and q∤side: the tail is the q-part of A₀.
  - q^a ∥ side: the tail is ≡ q^{−a}.
- **Jacobi obstruction.** Every prime w | A₀ has (w/m)=1, because m≡−1 (mod w) and m≡3 (mod 4); the same holds at 2 and at q when q|A₀. This kills the static face and all i=0 words.
- **Reduction to Lemma Q.**
  - Case 1: Z₁=(X+Y)q^a/m, and at most 2 classes per i, |i|≤2.
  - Case 2: |j|≤2a, one class mod q^a per face.
  - Cost per a: (a+1)·q^{(4/5+2η)a−a} = (a+1)·q^{−3a/20} at η=1/40. Correct.
- **Sieve claim 2.** The main term is (P/(W₀u₁))·V·∏_{w≤z, w∤W₀}(1−1/w), which equals N·(log P/log z)/u₁ = J^{1+λ}N/u₁. It needs every prime of W₀ to lie below z, which holds as P→∞.
- **Truncation level.** Moduli are at most z^{O(d+1)} = P^{O(J^{−λ})}, which beats P^{b₁/2}.
- **Tails with no factor above P^{b₁}.** The loss is J^{2+λ}·b₁^k·N, so kλ/2 > 2+λ suffices.
- **Marked prime.** 2^{ω(m)} classes (odd m), BT for z ≥ m², and the unmarked factor J^{3(1+λ)}. Total loss ≪ N·J^{5+4λ}·T^{−1+o(1)}, so β(5+4λ)<1 is exactly what is needed. Correct.
- **Constants.** They are absolute against N; the onset in P depends on the data, as the note says.

**Fixes:**
- **C-1 (local, statement).** "with the static faces all empty" (§5.1, statement) is false if read without restriction. Every Type II solution at p has a static denominator, and §5.2 itself uses static levels M∈(p,2p²). The proof gives static emptiness only for 3≤m≤T^F. Write "the static faces at all levels m≤T^F are empty."
- **C-2 (cosmetic).** "infinitely many … primes p in the progression": they lie in a CRT sub-progression, because of the planted primes. The §5 table's "m<p" should note that §5.2 also uses static levels above p.
- **C-3 (local, label).** List Lemma Q as an internal dependency (`Z68_PC2` §3.1, internal review only) in C's header and, transitively, in E's and F's headers.

## 3. §5.2 corollary and the affine check

**Verified:**
- The Type II triple at n=ps² (via x²=g²A²C²). The congruence C≡−A (mod t) from 4gAC≡1 and 4gA²≡−1.
- The levels t, h, (n²+4gC²)/t and t, M, M′. After dividing by s², pgAB sits on the inverse face at level s²h, and p(M+1)/4 and p(M′+1)/4 sit on static faces.
- M′ > 2p² ⇔ s⁴ > 2bt.
- The list sizes fit: at most Z⁴ indices against T^{1/10}=Z^{10}, and at most 3 levels per member against Z^{u/10}. All levels are ≡3 (mod 4) and at least T.

**Affine check.** I re-derived all four identities:
- II secondary: M(tj−a₀v)=bj−a₀u, with M dividing 4a₀Gu²−b and a₀−4Gbj².
- I secondary: M[RV−(a₀+t)²]=Rb²+V−2b(a₀+t). Equality in AM–GM forces Rb=a₀+t, and b∤a₀+t because ℓ∥ps²+t and p≡1 (mod ℓ²).
- I primary: M(a₀kj−tu)=(a₀k−b)u+a₀j, and the Pell identity (2D₀M+b)²−4D₀a₀G(v−u)²=b²+4a₀D₀.
- The unit count O(log P) is fine.
- **Cosmetic:** the claim "j≪√P" is asserted without proof. It follows from k≥1: Mk=1+4Gu² gives u≫√(P/G), and u≪P/(Gj) then gives j≪√(P/G). Add this line.

**Size claim.** "No ES level at p exceeds 2p²" holds in my brute force (max level/p² = 0.44, see §5).

## 4. Theorem E and §8.5

**Sieve lemma (§§8.1–8.2).**
- (10) holds with an absolute constant: BT applies with w>H>t².
- Distinct bad classes −t, with d(w)/(w−1) < Z/(4Z²).
- In (11) the side-t root coincides with R=0, giving 2+d−I classes. The Euler comparison to D(y)²V(y)/V_t(y) has ratio 1+O(d/w²). The cost at primes of b is at most 1+CZ/w.
- (12):
  - The principal factor is ≍ V_t(y)/D(y), with an absolute factor log(1/γ) for the range above y.
  - Each nonprincipal character costs exp(−(1−2κ_t)·log log y + O_data(1)), which is o(1) as P→∞ at fixed data.
  - Hence the total cost is O(κ_t N/γ) with absolute constants. Correct.
- The squarefree discard is ≪ NZ/(δH) ≈ N/Z.

**κ estimate (§8.3).**
- (13): PV plus the second moment over q gives ≪ (log Q)·(log Y/Y + Q^{−1/3+o(1)}). The finite Euler product to B is handled with Siegel–Walfisz. Fine.
- (14): Rankin at 1+1/log X; truncating the L-series at q² costs (log q)²/log X → 0. Fine.
- (15): Shiu is applied with A=3, uniformly in g, in progressions 4a ≤ X^{2/3}, using (14) only above exp((log q)³). The result E κ ≪_J c²+o(1) is correct. Both bounds L(1,ψ)≍1 are genuinely needed: the upper one for κ, the lower one for (16).
- The q-digit selection (κ≤c_* by Markov, common-digit avoidance, q∤p+3) is a choice of one digit, not an average over p.

**E.1 (§8.4).**
- (16) scales as M_g ≍ c²/(log W)², uniformly in W.
- One event per r across all g: ga² < r, and ga² recovers j through the J-smooth part together with q.
- First moment: the loss from a shared d-prime is O(1/W), against a main term ≫(log W)^{−4Jk}.
- Second moment: the reverse-order a-sum gives O(A/U_i). Subsets of size at least 2 at a prime w cost O(w^{−2}). The total is (C·c²)^l.
- Paley–Zygmund then applies. The variant with growing W also checks out, since every term has l ≥ 2Jk.

**E.2 and E.3.**
- The "A entirely small" branch: pA/(x_t/(gA)) is a legal ratio (I checked the exponent box), and it carries common tail digit −1.
- The root interchange C≡−A, and 4Gu²≡−1 in Type II.

**§8.5.** Avoiding Ω_t ∪ ℓΩ_t^{−1} works. Absorbing R and S only for sieving (with precision R²) leaves Ω_t and the tail residue mod t unchanged. Correct.

**E-1 (local).** E's header lists only analytic inputs. Add "§3.1 (6) and the first half of §3.2 (for E.1 only), and Lemma Q (via C's digits)".

## 5. Theorem F

**Verified:**
- The list exponents give d_i·q^{−e_i} = q^{−ξ/2}, and the extra log-level is O(q^{−ξ/2}).
- (19) carries the factor 1/δ, because the primality sieve runs to z (the note correctly stresses this). The cost at primes of u₁ is 1+o(1).
- Group removal leaves u₁ ≤ tail^{1−1/b_i} ≤ P^{3/4}.
- Loss exponents: list 1 gives −1+ξ/8+2(1/2−ξ/2) = −7ξ/8; list 2 gives −1+ξ/8+(1−ξ/2) = −3ξ/8. Both are negative.
- (18) counts three progressions mod q.
- **List 3:** an H-smooth G forces q|G (eligibility), hence m∈ℛ, contradicting m∉ℛ. The II-direct to I conversion uses p≡1 (mod m). Both confirmed numerically below.
- **§9.3:** the forced w gives Σ1/w = (ξ/2)log q/φ(m), so the absence cost is at most (log q)^{−4} per level; the new root is distinct from the others.
- **§9.4:** the large-sieve exceptional fraction is ≪ Q^{−1/2+2ξ}(log)². Note that ξ<1/4 suffices here; the stated ξ<1/8 is never visibly used.

**F-1 (cosmetic).** In the fourth bullet, "every completion requires a prime >p^{q^{−2+ξ/3}}" should say "every solution with level 3 (indeed with any level ≤Y)". Many solutions at p have no level ≤Y.

## 6. Replays and independent controls

All runs used `ulimit -v 1800000`, timeout ≤ 500 s, and scratch files only in `/tmp/lr`.

1. **`scripts/z120_liulift.py`** replays all assertions in 0.4 s. Output matches §7, §11 and §12.2. I read the code first: trial-division primality, a Pocklington-style certificate for p, and enumeration of the least denominator only.
2. **Independent brute force** (my own enumerator; all p≡1 (mod 4) below 1200; 2,647 solutions), **0 violations** of:
   - the type ↔ face map (unit = direct, Type I multiple = inverse, Type II multiple = static);
   - levels ≡3 (mod 4);
   - (−G/p)=−1 for every Type I full gcd;
   - no static solution at any level m<p with p≡1 (mod m);
   - the II-direct to I conversion with the same gcd when p≡1 (mod m), including eligibility;
   - max level/p² = 0.44 < 2.
3. **Digit rule behind §9.2** (p<1500; 17,720 pairs of a prime R ∥ moving side with a direct or inverse face): the digit is 0 iff R | G, with **0 exceptions**.
4. **§11 example, scanned over all eligible g** (finding **E-2, local**).
   - At p=12907316211316801, t=23, the note says "No one-prime replacement is possible even with the whole 4t²-smooth part". The script checks only g=q=11.
   - Over all g | x with 11 | g, the scan finds labels with ≤1 large prime at g=22 (A=3·3331), at g=66 (A=2203), and **zero** large primes at g=33, A=2 (4·33·4+1 = 23²). The last is a genuine Type I solution of full gcd 33 at level 23.
   - This does not contradict E: the example is not in E's asymptotic regime, and with J=1 only g=q counts.
   - Fix: write "at gcd q=11 no one-prime replacement exists; at the eligible gcds 2q, 3q, 6q they exist (e.g. g=33, A=2)."

## 7. Required fixes (all non-fatal)

1. **C-1:** restrict "static faces all empty" to levels ≤T^F (§5.1 statement and the §0 scope sentence).
2. **C-3 / E-1:** name Lemma Q as an internal dependency in the C, E and F headers. In E's header add "§3.1 (6) and the first half of §3.2" for E.1. Optionally mark E.1 as "conditional on the §3 review".
3. **E-2:** qualify the §11 one-prime claim to g=q and record the g=33, A=2 solution.
4. **Cosmetic:**
   - the "m<p" scope of the §5 table;
   - "sub-progression" in C;
   - the one-line proof of j≪√P in §5.2;
   - the F fourth-bullet wording;
   - say where ξ<1/8 is used, or relax it.

## 8. Residual uncertainty

- I checked Lemma Q only as an interface.
- E.1 is only as sound as §3.1 and the first half of §3.2, which are another reviewer's assignment.
- I re-derived the block-Bonferroni fundamental-lemma steps and the BV transfers in outline, not line by line with explicit constants. The 1% truncation claim is plausible from μ^{2h+1}/(2h+1)!·e^{2μ}.
- I did not consult Liu II, `z86 PAYMENT` or `z116 REMDESC`: the material in my scope is self-contained in the note. Nothing in §§5 and 8–9 was formalised or tested asymptotically; the numerics test only the algebra.
- None of C, E or F claims ES; their scopes are stated accurately.
