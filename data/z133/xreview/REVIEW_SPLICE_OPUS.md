# REVIEW_SPLICE_OPUS — hostile cross-lab review of z133 SPLICE at `b953b0e10`

Reviewer: Claude Opus (side agent z133-rsplice), reviewing Astra-authored work. Object: `git show b953b0e10:notes/z133/SPLICE.md`
(commit b953b0e10 touches only that note; `git diff 64dabdfcc..b953b0e10` contains **no** SPLICE scripts or data).
Interfaces read: BACKBANK §§0, 9–11 at `d3012fea6`; CHARGE §§1–3 (z129); KIT §§1–2 (z132) at b953b0e10; DIRECT §§5–7 at
`daa9aac62`; TENSOR §§8–9 at `f0cc18dc8`; RESONANCE §4 at `49e340ed9`. I also looked at the verdict lines of the existing BACKBANK reviews
(D/E cover §§9–12: ACCEPT-WITH-FIXES, no mathematical gap).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. The §5 joined dichotomy is correct as a deduction from its cited
inputs, with the quantifiers stated correctly. The fixes concern §0 wording and scope, the label structure, one false intermediate
sentence in §4 (its conclusion still holds), and one coprimality that is used but not justified. **No CLAIMED proof of ES**, and no
claim of one. Triage NULL is confirmed. STATUS delta: none.

## 1. What I checked, and how

| item | method |
|---|---|
| §1 lift/minimum conventions, (3) bookkeeping (credits, debts, strictness, wholeness) | line by line |
| §2 (5): independence of −1, −p, Δ; root-product identity; t-count | by hand, plus a toy replay (300/300) |
| §2 algebra: D, G, k, x, `mk=py²+4Gv²`, x=GDv, credit GD, k≡3 mod 4, k₀ and k₁ integrality, k₁ credit H and (V,b)=1 | by hand; toy replay of the middle-level identities (all asserts passed in 64 instances) |
| §2 sizes: `G/D₀>y` (1900K > 3.55·10⁸+4011), y²=o(m), log m = o(L), ω(B) ≤ 2l/w^1.1 | by hand |
| CHARGE §3 applicability at k₀ (g=1, U=G) and k₁ (g∈{1,2}, U=(H/g)b) | against CHARGE §3 (2) |
| **Middle lock** (new; not a CHARGE §3 instance, since 4R ≫ k) | every congruence and size step by hand; **brute-force minimum** over all lifts of both types with debt < y at toy levels |
| §3 duality (8) ⇔ no veto (2), reciprocity, 2-adic part, Hensel, length bound | by hand; brute-force toy equivalence test (450 cases) |
| §4 bounded-length variant and its corollary dichotomy | by hand |
| §5 (11) tag choice: Gram bound, union bound, d₀ deletion, root-vector count for B/d | by hand at the exponent level |
| §5 Join: quantifiers and the reduction to DIRECT §7 / TENSOR §9 | against those statements |
| BACKBANK §9 interface (C=4100, modulus 4at ≤ L^C, y range, prime range of y, coprimality to bank, which GRH) | against §§9–11 at d3012fea6 |

**Not checked:** TENSOR §8's supply proof as adapted in (9) (r ≡ 3 mod 8, q′ ≡ 7 mod 8, even J); the one-divisor bound (10) beyond the sieve
range; DIRECT §7 / TENSOR §9 internals; BACKBANK §§10–11 internals (relied on reviews D/E); KIT §7.2 Kummer/ERH input; CUT launch
proofs; CHARGE §3 proof (relied on its reviews A–E); any onset or effectivity; priority beyond the RESONANCE comparison. No toy test
reaches the asymptotic regimes (K=10⁶, J≍10⁵w^1.1).

## 2. Replays (scratch `mktemp -d`, uv, `ulimit -v ≤1.5 GB`, `timeout 45`, one process; scripts not committed)

* **Middle lock, brute force.** Toy instances: p ≡ 1 mod 8 prime, g′∈{1,2}, h=4g′, v=B², m | ph+v, y odd, y² ≡ −m mod 4hv, (y,mv)=1,
  y²<m. Then G, D, k, x are as in (7). I enumerated **every** lift `x=FcV₁`, T∈{1,p}, debt z<y, (z,V₁)=1, and tested k | T+4Fc²z².
  * In the sufficient size regime of the proof (`p ≳ 10·max(m⁵v²y²/(4h²), m³y²)`) I took B∈{3,5,7}, 24 cases with p up to ≈10²¹.
    There were **0** competitors of debt < y. All identities held (`mk=py²+4Gv²`, x=GDv, k≡3 mod 4, k | p+4G(Dy)², credit GD).
  * Outside that regime 3 of 25 random cases had a smaller debt. All three had m ≳ p^{0.8}, which is expected: the lock is a
    size argument.
* **§3 equivalence.** Random B ≤ 250 (including prime squares), 2–4 tags ≡ 3 mod 8, 1–5 primes ≡ 7 mod 8, g′∈{1,2}. I compared
  brute-force existence of even E and odd S with −m a unit square mod 16g′B² (checked by enumerating squares, not by Hensel) against
  brute-force existence of a veto d (Jacobi symbols). The two agreed in **450/450** cases, 55 of which had a veto.
* **§2 launch.** I drew random p, m and a = 4g′B², took the first admissible t, and built y by CRT from the unique square among
  −m±2az. In 300/300 cases t | p+4G², k₀ ≡ 3 mod 4, `t x₀ = p(t+1)/4+G²` and D₀ ≤ (t+1)/4.
* **v=1 control** (§4 R1 below): the same brute force with B=1 gave 0 violations in 16 cases.

## 3. Substance, by section

**§1–2 chain.** All of it is correct. Specific confirmations:
* D=(4pg′+B²)/m is odd and (D,v)=1.
* `G/D₀ | G | GD` and `y | H` (since y is odd and M ≡ −1 mod y), so both transfers are whole.
* The strict inequalities `G/D₀ > y > b` hold with large margins (G/D₀ ≥ L^{1900K−4008}/128; y > L³⁰⁰⁰ > 2X).
* The first level is locked by CHARGE §3 with W=G/D₀, and all of its quantities are p^{o(1)}.
* For the last level, M | b²+4pg and 4H ≡ 1 mod M give integrality. g | H, V=(p+(H/g)b²)/M and (V,b)=1. The credit is
  g·(H/g)(b,V)=H and the debt is b. CHARGE §3 applies with squarefree g.
* (5) is sound. Δ is coprime to p, and Δ is not a square because both factors of 4a²p would be <p. Hence pΔ, −Δ and −pΔ are not
  squares either, and the three characters are independent with density 1/8. Since the two residues −m±2az have product Δ, a
  nonresidue, exactly one of them is a nonzero square.

**Middle lock (the new elementary content).** It is correct. Each step checks:
* The two multiplied congruences.
* The exclusion of exact zero in Type I, via `Dy² = 4vFc²z₁²` with (D,v)=(y,v)=1 and v>1.
* The two ranges `V₁ ≥ k/(2y²)` and `c ≥ k/(8J₁y²)`, with x/V₁ ≲ m/2 and x/c ≲ m²v/(2h).
* Forced equality in Type II, with `(J₁,y)=1` coming from 4aG=m+y² and (y,m)=1.

The conclusion `y | z₁` gives minimum exactly y, attained with credit GD. It is the same argument as RESONANCE §4's lock: there B is
the debt and the zero case is excluded because d ≡ 2 mod 4. Here it is excluded by (D,v)=1. RESONANCE was a parallel lane (49e340ed9 is
not an ancestor of b953b0e10), so "independently" is factually acceptable.

**BACKBANK interface.** It is correct:
* C=4100 gives the modulus 4at ≤ 256L⁴⁰⁰⁸ ≤ L^C and `y ≤ L^{50000·7100} = L^{3.55·10⁸}`.
* y is a divisor of R, so it is a product of pool primes in ((log L)^10000, 2(log L)^10000]. These lie above every r ≤ 2w⁴⁰ and below
  every q′ > L¹⁹⁰⁰, so (y,m)=1. This rightly avoids BACKBANK's "one integer ≤ L^C" clause, since m ≫ L^C.
* BACKBANK gives (y, 2gP∏q)=1, so M ≡ −1 mod y is meaningful.
* The modulus 4at is even, so BACKBANK uses its **unsifted** law. Dedekind ERH and the KIT §7.2 input are therefore genuinely needed,
  as the label says.
* n=⌈exp(w^1.2)⌉ ≥ exp(w^1.15), and the w notations agree up to an additive constant.

**§3.** It is correct. In V every element is an even tag sum. −m ≡ 1 mod 8 is an odd square mod 32. The duality functional (ψ,e)
corresponds to a squarefree d with `(q′/d) = −(−1/d)`, and reciprocity at q′ ≡ r ≡ 3 mod 4 turns this into (2). The converse holds
too. The length bound `K ≤ |S| ≤ K+dim W+1` uses I ≥ K+ω(B)+1; the stated (1) asks for one more, which is harmless.

**§4.** The conclusion is correct, but one intermediate sentence is false as written (Fix 3). The corollary "full veto or dim W ≥ f"
is correct: without a full veto, a column basis of size ≤ dim W+1 is a veto-free sublist. So is "≥ 2^f−1 nontrivial tag annihilators".

**§5.** At the exponent level:
* The Gram argument for at most one exceptional d at threshold .9 needs c > 1/2.62, and c ≥ 1/2 holds.
* The union bound gives 2e^{.01J}(.95)^J = o(1).
* The d₀ deletion costs l/Z = o(1) by (10).
* In the B/d count, (B/r) = ε(e/r) fixes the root at each tag, which leaves ≤ 2 classes mod P₀ and ≤ 4 values of B per (e,q′),
  because P₀q′ > 32Y. The mass is O(l²(e^{.5}/2)^J) = o(1).

These are all correct. The (11) bounds hold for **every** tag-constant d after tag choice and deletion, so they combine with the veto
of §3 for the same B, and the "single d" bullet is legitimate.

**Join quantifiers.** They are correct. The hypothesis is the global absence of a two-drop path to b with debts ≤ exp(C₀l²/w^1.1).
This covers both the DIRECT path (H′ ≤ 17Y, B ≤ 2Y) and every SPLICE path (log G ≤ 2.002(K+2+2l/w^1.1)l, so C₀ ≥ 5 suffices). Under
it, every B in the support is a DIRECT-exceptional B. TENSOR §9's count is absolute (≤ Yn^{−1+o(1)} distinct B, independent of the
source law), so the mass with I ≤ n^{1−δ} is ≤ n^{−δ+o(1)} after division by (9). With P₀ = n^{o(1)} and l² = n^{o(1)} the arithmetic
is right. Above the cutoff, I ≥ K+ω(B)+2 forces a veto, which is the full-Q veto. The direction of every implication is the
correct one: a path needs just **one** veto-free high-multiplicity B, and failure needs vetoes on 1−o(1) of μ. The "fixed polylog
bound" variant and its caveat ("cannot impose I ≥ L^η on μ") are also correct.

## 4. Fixes

**Required.**
1. **§0 Result (scope of "almost all", "large", "highly repeated").**
   * State the hypothesis: no veto, I ≥ K+ω(B)+2 with K=10⁶, and q′ in one dyad ≍ L²⁰⁰⁰ of class 7 mod 8 with tags.
   * "At almost all incidences" means outside μ-mass o(1), for the modified TENSOR §8 law of §5 after the tag choice, and only
     under the failure hypothesis of the Join.
   * "Large" means `d > exp(.01J) ≈ Z^{1000}` and `B/d > exp(.5J)`. Both are tiny next to B ≍ L²⁰⁰⁰. Without these numbers the
     sentence oversells.
2. **§0 Label: split it by section.**
   * §3 and the §2 locks and algebra (given (4), t and y): PROVED, elementary (CHARGE §3 at the ends).
   * The §§1–2 assembly: CONDITIONAL on one KIT §1 bank and the BACKBANK §9 theorem at `d3012fea6`. This includes Dedekind ERH and
     the KIT §7.2 input, because 4at is even and the unsifted law is needed. The choice of t uses the Dirichlet GRH prime estimate.
   * §4: elementary given §§2–3.
   * §5: CONDITIONAL on DIRECT §7 and TENSOR §9 as stated, and on **adapted re-derivations, at sketch level**, of TENSOR §8 (9) and
     KIT §2 / DIRECT §6.2 (10). Say explicitly that the mod-8 and even-J adaptations of (9) are not reproved.
3. **§4, "at least K/2 disjoint pairs … for large p".** This is false when f > 2^{ω(B)}, for example when B is prime; increasing p does
   not help. What is true and sufficient: there are at least `(I−|S′|−2^{ω(B)})/2 ≥ (K+1−|S′|)/2` disjoint equal pairs. Adjoining
   (K+1−|S′|)/2 of them gives |S| = K+1 ≤ K+f. Replace the sentence; the conclusion is unchanged.
4. **§2 Middle lock, (y,v)=1.** It is used for the credit GD and in the zero-exclusion step, but it is justified only for m.
   * It follows because y is a **unit** mod 4a and v | a. Say so.
   * Do not rely on prime ranges here: they would need (log L)^{10000} < Z = exp(w^1.1), which holds only for log log L ≳ 10⁴⁰.

**Recommended.**
* R1 (§6 framing). Nothing in the lock needs v to be B². With v=1, the Type I zero case is excluded by parity: `Dy² = 4Fc²z₁²` is impossible because D=(4pg′+1)/m and y
  are odd. In that case (4) reduces to m | 4pg′+1, m ≡ 7 mod 8, m in the window `(L^{1900K}, p^{o(1)})`. I replayed this: 16 toy cases, 0
  violations. So the true input is a large, structured divisor of a **small shift** at the prescribed p. The repeated arrival
  B²+4pg′ is just one way to supply that divisor, and the veto is the price of that particular supply. One sentence would locate the
  gap more honestly relative to the divisor-in-window (B2-type) barriers in FRONTIER.
* R2. On integration, re-check that the BACKBANK §9 statement used, including the C dependence and the "y are divisors of R" detail,
  is unchanged by the fixes from reviews D/E. The pins `d3012fea6`, `daa9aac62`, `f0cc18dc8` and `49e340ed9` are siblings, not
  ancestors, of b953b0e10.
* R3 (§2). Cite RESONANCE §4 as **the same lock argument** and name the one difference (the zero case is excluded by (D,v)=1
  instead of d ≡ 2 mod 4), so that readers do not count two locks.
* R4. Add "no effective onset": K=10⁶ primes of size L²⁰⁰⁰ dividing one shift already needs log p ≳ 5·10¹⁰.

## 5. Falsifiers and screens

* F1–F4 are appropriate. The t in (5) needs (−1/t)=−1 and (−p/t)=1, which is unavailable at odd squares. The coefficient 4 and
  4H−1 enter the locks. Primality enters D₀, (D,v) and the Type II/I separation. Nothing is predicted at 409, 2521 or 3361.
* No pooled product across shifts: m and M are used separately. Confirmed.
* No assertion is made that any veto-free B exists. Confirmed. The note does not overclaim the gap (§6).

## 6. Triage and STATUS

Triage **NULL**: a conditional splice plus an exactly identified remaining sign obstruction. STATUS delta: none. A one-line FRONTIER §7
open sub-problem entry is worth considering at export: "exclude μ-a.e. joint vetoes (2) with (11) on the modified TENSOR §8 law". It is
not a STATUS item.
