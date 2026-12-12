# Hostile cross-review (Opus): z86 PAYMENT

**Assigned commit:** `ee124fa96` (with parent `95fe1db2d`, which added §§1–6 and `scripts/z86_payment.py`). The audited files are `notes/z86/PAYMENT.md`, `scripts/z86_payment.py` and `scripts/z86_payment_quintic.py`. These files are identical at `ee124fa96` and at the checkout HEAD `70313e301`.
**Reviewer:** Claude Opus, independent, cross-lab to the author. No spawning, merges or edits to the note.
**Dependencies checked:** `notes/z84/CAP_TO_ZERO.md` §4 (the cap/box conventions and the three-face table), `Z68_PC2.md` §3.1 Lemma Q (statement, and that the shape matches (3)), `notes/z81/CAP_ZERO.md` §6 (the HC boxes and the cubic height cutoff), and `notes/z85/CAP.md` §0 (the cap definition and B's window). I did not re-prove Lemma Q itself.

## Verdicts

| item | verdict | promotion |
|---|---|---|
| Theorem A (exp(q^δ) prefix: unconditional common-tail version, Dickson full version) | **ACCEPT** (minor optional fixes) | BARRIER-SCOPED as triaged; FRONTIER §6 line ok |
| Theorem B (small root θ<1/9 at every q; θ<1/3 for almost all q) | **ACCEPT** (relative to Lemma Q, which is internal and unrefereed) | same |
| §5 complementary-window lemma and HC-box emptiness | **ACCEPT WITH ONE MINOR PROOF FIX** (F1) | METHOD-CX/BARRIER-SCOPED |
| Theorem C (fixed-p quintic carriers, CONDITIONAL on Schinzel H) | **ACCEPT** | scoped as stated; no STATUS row needed |
| §9 unconditional instances at 1009, 2521, 3361 | **ACCEPT** (prime pattern replayed; Pell orientation follows from the proof, not computed) | |
| Scripts | run green; one control is tautological (F3) | |

No claimed proof or disproof of ES. Nothing here is close to one: C gives cap `2·max v_l(s)`, which is unbounded unless squarefree terms exist, and the note says so.

## What I verified (line by line)

**§2 exactness of the digit box.** The map T=my−B ↔ (y,z) works as follows. Linkage excludes primes of T outside B. At v_l(T)>v one has v_l(y)=v, so the debt v_l(T)−2v must be even and at most 2E. This gives the digits [−v,v] together with v+2,…,v+2E, excluding l|2p. The reverse construction also checks out. The three-face table (moving, static, inverse) is complete for m≤Y<p: p²|x or p²|4A−1 forces m≥p. Every face has m≡3 (4).
*Independent replay:* `/tmp/z86rev/box.py` (not committed) compares the digit box with a brute-force enumeration of y, testing z's reduced denominator directly. It covered 13 primes p≤113, all x with reduced numerator m≤60 and E=0,1,2, for **278 cases and 0 mismatches**.

**Jacobi screen (§2).** For odd l|D, (l/m)=(−m/l)=(p/l) on both moving faces, and 2|D ⇒ m≡7 (8). On the static face A₀'s letters are positive. From these, "q|D, or q|m with i≠0" is necessary. Under q|m the true condition is actually *i odd*, which is stronger; the weaker statement is used and is correct.

**(2) and the divisor average.** I checked the following:
* the grouping bound τ(n)² ≤ 2^{8J} Σ_{d'|n, d'≤X} τ(d')^{8J+2};
* the root count (2d)^{ω(d')} on units, including the exclusion of primes dividing ab;
* (1+v)^s ≤ binom(v+2^s−1, v), by convolution, since (1+i)(1+v−i) ≥ 1+v;
* the core/group decomposition, with |s| ≤ 2h;
* the V≤2R branch, using τ(N) ≤ N^σ C(σ) with σ ≍ h^{−2};
* the V>2R branch: N = a·x_s^{|s|} + b with (a,b)=1 and (x_s,ab)=1. The size bound (2X)^{O(h²)} uses the constraint that the other groups are below 2X, and that constraint is dropped only after the inner sum.

The core sum actually gives **q^{−7/8}**. The stated q^{−1/2} is weaker and correct.

**§3.**
* Rankin step: T₀^{−1/U} = H^{−4}, and the local factors (including those at 2, 3, 5, 7) are at most 2/φ.
* For i≠0: the h^{ω(m)} root count and CRT independence via (m,4D)=1 hold, and the harmonic product with forced q gives q^{−1}U^{O(h)}.
* The Cauchy step on the static face is correct.
* Parameter bookkeeping: with δ = e^{−A(E+1)²}, Y = exp(q^δ) and h = 2E+5, the condition exp(Ch²)·log(2U) ≤ ¼ log q holds for A ≳ 25C, then c small.
* Passing to actual primes: finite precision fixes D (because D≤T₀) and every test. The least nonresidue is exactly q by reciprocity. Squarefree tails come from Brun–Titchmarsh/PNT for l ≤ P^{1/4} and a trivial count up to √(PY), giving relative loss O(Y/H)+o(1).
* Dickson admissibility: slopes are invertible above H, there are fewer than ℓ forms, and the roots 0, −m, −1/m are distinct.
* The "each coordinate at cap zero" remark is valid.

**§4 (Theorem B).**
* Valuations equal A₀'s off q. Case 1: D=A₀, with tail ≡ p or 1 mod m.
* Equation (3) holds, with α=Cr² and β=C. This is exactly Lemma Q's shape 4XYZW = αX+βY+Z.
* Case 2: q∤A₀ (otherwise p≡1 mod q), the tail is q^{−a}, and j is odd by (q/m)=−1. Hence a − (2/5)|j| ≥ 3/5.
* Exponent sums: q^{−1/5+9θ/5} and q^{−3/5+9θ/5}.
* Divisor switch: both bounds Y₁ZW₁ ≤ 2Cr²/3 and XZW₁ < 2C/3 come from 4t−1 ≥ 3t. Both divisibilities r²X+Y₁ | Z(r²+4Y₁²W₁) and r²X+Y₁ | Z(1+4r²X²W₁) were re-derived. The count V r²(Vr)^{o(1)} holds over all integers C, so the dyadic mean is Q^{−1+3θ+o(1)}.
* Pointwise parts: for θ<1/3, case 2 and the case-1 terms with a≥4 have negative exponent.
* Quantifier order: the q-adic digit is chosen against all m, independently of Y; Y-dependent finite precision comes afterwards. This is correct.

**§5.**
* The congruences h ≡ −j (t), h ≡ −tp (j), h ≡ 5b+t (8), so h+j ≡ 3t (8), k' ≡ 3 (4) and 4|u.
* h | (tu)²−3tu+3, which gives gcd(h, u/4) = gcd(h, 3). Here 3|t is excluded when 3|h, and 9∤h since the expression is ≡3 mod 9.
* The identity bk' = tp²−jp+jk.
* The criterion jh|K' ⇔ h∈{1,3}, and integrality of the packet.
* The Type II example: 19⁻¹ ≡ 19 (24) and 2p+3 ≡ 5 (24).
* The HC parameters: j ≤ d < t, k ≤ p^{.04}, k∈4ℕ, j odd, and (j,tp)=1 because b is a prime >t.
* The emptiness chain: k' > p, the neutral ratio fails because U+V ≤ K'+1 < k', l ≤ p, e ≡ 3 (4), k−1 < e ≤ 6k, l | p+e, and l | te(e−k)+j(2e+k) = O(tk²) ≪ p/√k.

**§7–8 (Theorem C).**
* The identity s²(T²−T−1) ≡ Φ₁₀(s) mod F. The seed lies on (4).
* F ≡ 1 (4), s ≡ 1 (8), m ≡ 3 (4), and dF(p+m) = s(k+s⁴), which gives s|K and (K/s, s)=1.
* (s/p) = (s/m) = −1, so p∤s⁵+1.
* y = pK·dF, and the root is s².
* The Frobenius argument for (R/v) = −1 at v ≡ −1 (5): (ζ³−ζ^{−3})² = R.
* The full Legendre table and elimination to A=Hg, C=L. All five other proper supports fail as stated, and C=1 fails mod H.
* a even, 4|a and x ≡ −1 (16), so M_1 ≡ −I mod 8.
* The mod D argument: (g/D)=1, (5/D)=−1, (w−1)² = 4wLb², so w is a nonresidue whose order has 2-part 2.
* Row sums x_n ∓ Hy_n, which gives integrality mod H.
* Mod 5: Δ ≡ 2, so the group has order 6 and both residual s values are units.
* The coprimality sign choice: Δ ≡ −3R² mod v, and the seed coordinate is R(3R+4) ≢ 0, ±R.
* §8: the Hensel lift L ≡ 1 (g), and N/5 ≡ 2 (5) from R ≡ 1 (25). At 3 the residue (1,0) is excluded for odd n. The obstruction at 7 holds (disc 13 is a nonsquare mod 7). For l ≥ 11 the norm-one group has 2-part 2. For large l the Weil count (l−4−3√l)/2 > 7 holds for l ≥ 41 (the table covers 11–37). Schinzel admissibility holds: there are units at every modulus prime, including p and 2, 3, 5, 7, g, and the product has degree 7.

*Independent replays:*
1. The `local()` table and the prime patterns re-run green. Separately, sympy `isprime` and Jacobi symbols confirm all six primes and the Legendre conditions for the three §9 rows.
2. `/tmp/z86rev/quintic.py` (not committed) is an end-to-end toy pipeline. It computes an exact Pell unit by continued fraction and then checks the following directly at p=17, D=7 with n=±3:
   * the conic identity in §7.3;
   * integrality of s, k, and s, k > 0;
   * F ≡ 1 (4) and F | Φ₁₀(s);
   * m | s⁵+1 and m ≡ 3 (4);
   * s | K and (K/s, s) = 1;
   * (s/p) = −1;
   * 4/p = 1/x+1/y+1/z, with z's denominator exactly s⁴.

   Here s has 20,123 digits. This toy does **not** satisfy the §7.2 pattern (17 is not a Mordell class), so it tests the algebra, not the orientation lemma. Among toy inputs with computable units, 8 had the *wrong* orientation (x ≢ −1 mod H), all outside the pattern. This illustrates the note's point that orientation is essential. No pattern instance had a computable unit; per your instruction I did not pursue large Pell computations.

## Required / optional fixes

* **F1 (minor proof fix, §5).** "In particular `e≥k+3`, so `4l²≥4lV>3k'`" does not follow from the displayed lower bound k' ≥ (p²−p)/k, which yields only 4lV ≥ 3k'−p. Add the line kk'−p² = j(p²−kp+k²)/b > 0. Alternatively state 4l² ≥ 3k'−p, which still gives l ≫ p/√k. The conclusion is unaffected.
* **F2 (optional, §2).** The sum (2) actually yields q^{−7/8}. Also, under q|m the necessary condition is i *odd*. Both statements are correct as written but understated.
* **F3 (optional, script honesty).** The "moving identities" loop in `z86_payment.py` only verifies the algebraic identity K/D ≡ p^{power}/(4D) mod m. It is tautological, not a test of hits or of the Jacobi screen. The note's F4 wording ("the moving reduction (1) is tested") should say "the algebraic reduction (1) is checked", which is the honest description.
* **F4 (optional, §9 scope).** `z86_payment_quintic.py` certifies the prime pattern and the Legendre-symbol elimination. It does not certify the Pell orientation numerically; that follows from the proof. The note says it does not evaluate Pell terms, which is accurate.

## Not checked

* Lemma Q's proof (I checked only the statement and that it is applied correctly).
* Brun–Titchmarsh, PNT and Weil constants beyond the usage shown.
* External priority or literature.
* Any §7.2-pattern instance end-to-end; such units are astronomically large.
* The z85/z84 comparisons, except for the window and cap definitions.
* Whether H (Schinzel) for these four specific quadratics is "ordinary". It is the standard fixed-polynomial form, as the note says.

Scoped promotion as BARRIER-SCOPED / FRONTIER §6, with the triage in the note, is warranted after F1.
