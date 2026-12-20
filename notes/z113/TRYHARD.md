# z113 TRYHARD — first-principles attempts on ES at a prescribed prime

## 0. Result block

```
Result: No proof, no new mechanism, and (after the cross-lab review) no new lemma.  Eleven first-principles routes to
        "4/p at a prescribed hard prime" were tried and killed; each kill is a named step (§3).  The normal forms
        NF1–NF3 and the Jacobi criterion on the word set xyz − x − y = n (Lemma W⁺ / J⁺, §3 K11) are REDISCOVERIES:
        `DEDEKIND_ES.md` Thm 4.5 and `FRIEZE_ES.md` Thm 1.2, Cor 1.3–1.4 (all formal words, composite n), `Z60_LOPEZ.md`
        Lemma L; NF1/NF3 `DISPROOF_AVENUES.md` (table), NF2 `DIFF_DEEP.md` Thm 2.1, `Z60_LOPEZT.md` Lemma 2.1.
        Possibly not recorded before (reviewer did not find it; minor): the exact EGZ threshold of §3 K8 — r − 2
        nonresidue prime factors of n + r (r ≡ 3 mod 4 prime) force a divisor ≡ −1 (mod r), sharp at r = 7, 11.
        Nothing forces a point at a prescribed n (B2).
Label:  Assessment (the kills); PROVED elementary (+ CERTIFIED finite checks) for NF1–NF3, Lemma W⁺/J⁺ (rediscovered) and
        the EGZ statement (rel. Erdős–Ginzburg–Ziv); CERTIFIED census (this engine + an independent reviewer replay to
        10⁹); EVIDENCE (statistics, K1, K11).
Scope:  Nothing here bounds R(p) or proves ES for any new prime or class.  The kills are of the displayed mechanisms only;
        they are not no-go theorems.  Several are rediscoveries of existing campaign entries and are credited as such.
Review: cross-lab public-math review RTRYHARD (D/TRYHARD.review, 17:30–17:52 UTC): REVISE at pins 1–8, then "substantive
        fixes pass … no remaining objections to the main statements" at fd5517e8c; all listed corrections
        and prior-art credits applied in this version (§6); its later audit items, if any, are not yet seen.
Triage: NULL  (fresh-eyes control lane: a lightly primed investigator re-derives B2 from every side tried).
STATUS delta: none.
```

Proposed WAVES line (orchestrator's call; within the 12-line cap): *TRYHARD (NULL, lightly primed control lane):
eleven first-principles mechanisms killed, all at B2 (`notes/z113/TRYHARD.md` §3); its normal forms and its Jacobi
criterion on length-three words are rediscoveries (DEDEKIND_ES Thm 4.5, FRIEZE_ES Thm 1.2); the U-line census
{105, 4545} is replicated to 10⁹ by two further engines; an exact EGZ threshold (for a prime r ≡ 3 (mod 4), r − 2 nonresidue
prime factors of n + r force a divisor ≡ −1 mod r) is recorded.  Nothing forces a point at a prescribed prime.*
Proposed FRONTIER edits: none required (every kill is an instance of an existing §6 line or §4 item 9).

**ES is open.  Nothing below changes that.**  This was a deliberately lightly primed lane (AGENTS.md, STATUS §0,
FRONTIER §4 and the §6 one-liners only; campaign notes were consulted *after* an idea was formed, by `git grep`, to credit
rediscoveries).  The brief: find a structural reason why 4/p should always decompose at a prescribed prime, try concrete
mechanisms, test on the trap primes, kill fast.

Notation: p is a prime in 𝔐 = {1,121,169,289,361,529} mod 840 unless said otherwise; q = least quadratic nonresidue of p
(a prime ≥ 11); (·/·) is the Jacobi symbol.

## 1. Screening table (FRONTIER §4: F1 odd squares, F2 numerator 8, F3 composite zeros, F4 restricted zeros)

| # | mechanism | F1 (must fail at m²) | F2 (must not prove 8/131, 8/241) | F3/F4 (zeros) | verdict |
|---|---|---|---|---|---|
| K1 | Jacobi-forced QNR factor of pc+a ⟹ divisor in class −1 mod 4ac | passes (no forced factor at squares) | numerator-blind: same step with 8ac | **fails**: (q,1),(1,q) lines miss 2521, 3361, 5569, 83449, 87481, 102001; 1186/4519 hard primes ≤ 2·10⁶ | dead (coset ≠ class) |
| K2 | Lucas/Lehmer rank forcing ℓ ≡ (p/ℓ) mod n | passes | numerator-blind | n/a: produces no ES divisor for φ(n) > 2 | dead (degree) — rediscovery |
| K3 | norm of a 2-term expansion in an imaginary quadratic field | — | blind | — | restatement |
| K4 | forced factorisations from p = x² + 840y² (idoneal) | n/a (the form also represents squares, e.g. 29²; the forced factors fail for every (x,y)) | blind | — | dead (tied modulus ≈ p; B1: polynomial in (x,y)) |
| K5 | cover the profinite avoider set (full Type I/II menu) | — | — | finite data only: 46/121 of the nonresidue units at 11 uncovered through level 11⁴ | not decided here; no positive information (restricted menus: `Z55_HCF`, `Z60_MS105T`) |
| K6 | Smith/Zagier parity on HJ words [x,z,y] | passes | blind (count is odd for every numerator) | — | dead (no parity on 4 ∣ z) |
| K7 | real-quadratic norm equations pc + x² = n y² (right sign of shift) | passes | blind | — | dead (forced factors ≤ √N, class free) |
| K8 | pigeonhole / zero-sum on divisor classes (smooth pivots; Davenport; EGZ) | passes (ratios stay in the Jacobi kernel at squares) | blind | — | dead at a prescribed n (τ(B²) = B^{o(1)} ≪ φ(m); EGZ needs r − 2 nonresidue factors of n + r); EGZ statement kept |
| K9 | induction from smaller solved n | — | blind | — | restatement of B1 (same class mod 4ab) |
| K10 | Type I at d = q as norm identities in ℚ(√−q) / a CM orbit meeting a hypercycle | passes | blind | — | restatement (Heegner-point lottery, B3) |
| K11 | S(n) = {xyz − x − y = n}: fibre class mod x + one Jacobi sign (Lemma W⁺ = `DEDEKIND_ES` Thm 4.5 / `FRIEZE_ES` Thm 1.2, rediscovered); parity law on its 2-adic types | passes (sign is +1 at squares) | **names where 4 enters**: numerator 4 = the sign (n/f) = −1 | zeros 105, 4545 of U reproduced; three-line union: 105 only | no forcing (B2 with modulus x); no parity law; rediscovery |

Only K11 names where 4 enters (as a quadratic sign on a numerator-free point set; a known theorem), and it forces nothing.  All routes
end at "one divisor of one integer in a class whose modulus is part of the solution" (B2), as STATUS §0 says.

## 2. Normal forms used (PROVED, elementary; CERTIFIED finite check)

Throughout p ≡ 1 (mod 4) is prime, and Type I/II are the Elsholtz–Tao types (p divides one / two denominators).
Parametrisations (ET): Type II  pc + a + b = 4abcd, solution (abd, acdp, bcdp); Type I  p(a+b) + c = 4abcd, solution
(acd, bcd, abdp); a, b, c pairwise coprime.

**NF1 (symmetric shift form).**  ES(p) ⟺ there are coprime a, c ≥ 1 such that N = pc + a has a positive divisor Q with
Q ≡ −1 (mod 4ac) [Type II]  or  Q ≡ −p (mod 4ac) [Type I].

*Proof.*  Type II: pc + a = b(4acd − 1), so Q = 4acd − 1; conversely b := N/Q and d := (Q+1)/(4ac) give
pc + a + b = 4abcd, and gcd(a,c) = 1 forces pairwise coprimality (gcd(a,b) ∣ pc, gcd(b,c) ∣ a).  Type I: from
p(a+b) + c = 4abcd, b(4acd − p) = pa + c; rename a ↔ c.  ∎  Each solution gives exactly two triples (a,c,Q) (swap a ↔ b);
for Type I the mirrored triple can have c ≈ p²/4.

Prior campaign forms: `DISPROOF_AVENUES.md` (table of both shifts; Type I with a ↔ c), `Z60_LOPEZT.md` Lemma 2.1 (Type II).
Consequences (all classical in substance): (i) for p ≡ 1 (mod 4ac) the two classes coincide; (ii) every Type II
divisor Q in NF1 has (p/Q) = −1 (cf. Lemma CT), because (p/Q) = (−ac/Q) = −1 for Q ≡ −1 (4ac); (iii) (★) (c = 1) reads:
*for some Q ≡ 3 (mod 4), the least positive residue of −p mod Q divides (Q+1)/4*.

**NF2 (inverse-pair form; prior: `DIFF_DEEP.md` Thm 2.1 in the equivalent form 4k ∣ gcd(k,g)²).**  ES-II(p) ⟺ there are
integers r, r′ > 0 with r r′ = 1 + kp, k ≥ 1, such that, with g = gcd(r+1, r′+1), one has 4k ∣ g².  ((★) is the case
k = g, 4 ∣ g.)

*Proof.*  (4acd − 1)(4bcd − 1) = 4c²d·p + 1; put r = 4acd − 1, r′ = 4bcd − 1: g = 4cd, k = 4c²d = g²/(4d).  Conversely
write r + 1 = ga′, r′ + 1 = gb′ (gcd(a′,b′) = 1); then g(ga′b′ − a′ − b′) = kp.  If p ∣ g then 4k ∣ g² fails by size
(it reads 4(ga′b′ − a′ − b′) ∣ pg: if p ∤ a′ + b′ the left side is prime to p and would divide g, impossible by size; if
p ∣ a′ + b′ then a′b′ ≥ p − 1 and the left side exceeds pg), so p ∤ g, g ∣ k, c := k/g ≥ 1, and 4k ∣ g² is
4c ∣ g; with d := g/4c, pc + a′ + b′ = 4a′b′cd.  ∎  Equivalently: for coprime a, b ≥ 1 prime to p let g be the least
positive residue of
a⁻¹ + b⁻¹ mod p and
c = (gab − a − b)/p; ES-II(p) ⟺ c ≥ 1 and 4c ∣ g for some (a, b) (allowing the lifts g + jp).  The units r thus index a
"numerator-free universe" pc + a + b = g·ab, in which g/c, when integral, is the numerator
solved.  (The involution r ↔ r′ has the fixed points r = r′ ≡ ±1, e.g. r = r′ = p + 1, g = p + 2, c = a = b = 1; an
earlier draft wrongly said it has none.)

**NF3 (four-term family; prior: `DISPROOF_AVENUES.md`, same table).**  For coprime a, b and integers d, e, m ≥ 1 with
4abd = pe + m, e ∣ a + b, m ∣ a + b: 4/p = e/(abd) + m/(p·abd), and each of the two terms is a sum of two unit fractions
(e/(ab) = 1/(ka) + 1/(kb) for a + b = ek).  If e = 1 this is a Type II triple (p + m = 4abd), if m = 1 a Type I triple
(pe + 1 = 4abd), and every ES triple of p arises in one of these two ways.  (Without cancellation only: e.g. p = 17,
a = 1, b = 5, d = 2, e = 2, m = 6 gives 2/10 + 6/170 = 1/5 + 1/34 + 1/170, a triple with min(e,m) = 2 after simplifying;
reviewer's example.)  So for fixed coprime (a,b) the solved integers are those with 4ab ∣ pe + m, e, m ∣ a + b, and ES
asks for e = 1 or m = 1.  The family has no obstruction at squares: a = b = 1, e = m = 2, d = (n+1)/2 works for every
odd n.  So T1 lives on the boundary e = 1 or m = 1 of this family.

**SL₂ / HJ reading (recorded only; known, cf. `Z60_TRACE.md`, `BRAINSTORM/z30_sl2_double_coset.md`).**  (★) ⟺
U^a L^{−C} U^b has upper-right entry −p for some a, b ≥ 1 and 4 ∣ C, i.e. p = K⁻(a, C, b) = Cab − a − b.  For C ∈ {1,2,3}
a representation always exists (C = 3: 3p + 1 is even and ≡ 1 mod 3); 4 ∣ C is ES.

NF3 is an identity check by hand (4/p − e/(abd) = m/(p·abd); e/(ab) = 1/(ka) + 1/(kb) for a + b = ek) and is not
machine-checked.

**Machine check.**  `scripts/z113_tryhard_nf.py 700`: for all 59 primes p ≡ 1 (4), p < 700, the solution set rebuilt
from NF1 equals the brute-force set (pivot enumeration over all x ∈ (p/4, 3p/4]), the Type II triple count is exactly
twice the Type II solution count, and NF2 is sound on the box r < p, r′ < 6p and complete on every NF1 Type II triple.
Output `data/z113/tryhard/nf_check_700.txt` (0 mismatches).  CERTIFIED for that range, one engine (pure Python).

## 3. Attempts and their killers

### K1. "Parity ⟹ class" from a Jacobi-forced factor.  DEAD.
*Idea.*  If (a/p) = −1 (e.g. a = q) then (pc + a / p) = (a/p) = −1, so N = pc + a has a prime factor ℓ of odd
multiplicity with (ℓ/p) = −1, and such ℓ (odd, prime to ac) satisfy χ_{−ac}(ℓ) = −1 — the coset of (ℤ/4ac)^× that
contains −1.  Does the forced factor reach the class?  Same question at a pivot x = (p+m)/4 with (m/p) = −1, modulus m.
(Only the lines with (a/p) = −1 are forced: (q,1) is, its mirror (1,q) is not — e.g. p = 1009, q = 11:
pq + 1 = 2²·3·5²·37 has only residues of p.  An earlier draft and the script header wrongly called both "forced".)

*Kill.*  The coset has φ(4ac)/2 classes.  Coset = class only when φ(modulus) = 2 (modulus 4 in NF1, pivot modulus 3),
and there the statement is a congruence on N itself (e.g. p ≡ 5 (8): (p+1)/2 ≡ 3 (4); p ≡ 2 (3) at the pivot 3), not a
Jacobi forcing; no claim is made that this is how all classes mod 24 are classically obtained.  For any larger modulus
the test "N is ℓ times a square-free product of primes in ker χ that do not generate −ℓ^{−1}" (in particular N = ℓ prime)
defeats every argument that sees only residues of prime factors up to the character.  *The forced statement can only be
"the forced factor is itself ≡ −1", which is an exhibition of the divisor (B2).*  Numerics
(`scripts/z113_tryhard_qlines.py 2000000`, `z113_tryhard_k1split.py 2000000`, `data/z113/tryhard/qlines_2e6.txt`,
`k1_split_2e6.txt`; EVIDENCE; counts replayed by the reviewer):

* the two lines (a,c) = (q,1), (1,q), both types: no hit at 2521, 3361, 5569, 83449, 87481, 102001, and at 1186 of the
  4519 hard primes in (10³, 2·10⁶).  Separately: (q,1) hits at 2453 primes (Type II 1654, Type I 1517), (1,q) at 2496
  (Type II 756, Type I 2200).
* all lines (qs, t), (s, qt) with st ≤ W: 400 misses (W = 2), 78 (W = 6), 30 (W = 12), 10 (W = 30; the last is 1 683 049).
  Misses do not thin out at small height only: this is a lottery with favourable odds, not a forcing.
* Control (`scripts/z113_tryhard_control.py 2000000`, `data/z113/tryhard/control_2e6.txt`): on the same 4519 primes the
  two q-lines hit at 3333 (73.8 %), the two lines (s,1), (1,s) with s the least residue prime > q at 1218 (27.0 %);
  542 primes (12.0 % of the 4519) have a single nonresidue prime factor of N already in the class.  This contrast is
  **not** a measurement of Jacobi forcing (an earlier draft said so): the unforced line (1,q) hits as often as the
  forced line (q,1).  A heuristic reason why the q-lines do well: for ac = q the Type I target −p lies in the *kernel* of
  χ_{−q} (because (q/p) = −1), so a Type I hit does not *require* a nonresidue factor (this does not say such factors are absent); the
  Type II counts are 1654 on the forced line against 756 on its mirror.
* Typical failures of a forced line: N has few prime factors, or all odd prime factors of N lie in a second index-two
  subgroup (e.g. are ≡ 1 mod 4).  Stacking further real characters does not help: reciprocity sees only (ℤ/4ac)^× modulo
  squares, and only through the residue of N itself.
* One more "coset = class" case (elementary; prior: `notes/z81/GAP_ES.md` §3 has the full classification at this pivot).
  At a pivot x = (n + m)/4 the ratios −1 (Type II), −n and −1/n (Type I) of coprime divisors of x are sufficient
  targets.  For m = 7 and n ≡ 2, 4 (mod 7) they exhaust the nonresidues {3, 5, 6}: any prime factor of (n + 7)/4 that is
  a nonresidue mod 7 gives ES(n).  (Inline check: of the 28 571 integers n ≡ 1 (4), n ≡ 2, 4 (7), n < 4·10⁵, the 18 215
  with such a factor all have a pivot-7 solution; replayed by the reviewer.)  It is not forced: (n + 7)/4 ≡ 2n is a
  residue mod 7; and at a pivot where a nonresidue factor *is* forced ((m/n) = −1, m prime) the targets −n, −1/n are
  residues mod m, leaving the single target −1.
* F2: the argument never uses the numerator; with 8 in place of 4 it "proves" 8/131 and 8/241.

Prior campaign form: FRONTIER §4 item 9 ("class, not parity"), `CLASS_FORCING`, (J)106 (least-nonresidue roots).

### K2. Lucas–Lehmer rank of apparition.  DEAD (degree).  Rediscovery of `BRAINSTORM/y3_lucas_dickson_trace.md`.
*Idea.*  This is the one classical device that forces the *class* −1 and not merely a character: for coprime integers
u, v ≥ 1 and n ≥ 3, every prime ℓ ∤ 2nuv dividing

  Λ_n(u, v) = ∏_{0<k<n/2, (k,n)=1} 4(u sin²(πk/n) + v cos²(πk/n)) ∈ ℤ

has ℓ ≡ (uv/ℓ) (mod n) (rank of apparition of the Lehmer pair √u ± √v; classical, Carmichael/Lehmer; finite check on
1469 prime factors, n ≤ 20, u, v ≤ 13, in `scripts/z113_tryhard_checks.py`).  With (u,v) = (A², pB²) the primes
ℓ ∣ Λ_n with (ℓ/p) = −1 are ≡ −1 (mod n): exactly the kind of prime ES needs, with the modulus n at our disposal.
Moreover Λ_r(A², pB²) ≡ (p/r) (mod r) for an odd prime r ∤ B, so for r = q there *is* a forced prime ℓ ≡ −1 (mod q),
(ℓ/p) = −1 (the 2-part of Λ_q(1,p) is 2^{q−1} ≡ 1 mod q; e.g. ℓ = 4987 for p = 87481, q = 29, A = B = 1; Λ_q(1,p) ≡ −1
(mod q) checked at 2521, 3361, 66529, 87481).

*Kill.*  (i) Degree: Λ_n has degree φ(n)/2 in (u,v); the ES numbers are Λ₄(a, pc)/2 = pc + a (degree 1) and, for
Type I, p² + 4c²d (degree 2).  Degree 1 occurs only for n ∈ {3,4,6} (3u+v, u+v, u+3v), where the statement is the
trivial one.  (ii) For a prime ℓ ∤ 2nuv dividing Λ_n(A², pB²) the residue of p is −(A/B)² tan²(πk/n) mod a degree-one prime
of ℚ(ζ_n)⁺; ES needs p ≡ −a/c with 4ac ∣ ℓ + 1, so ℓ must divide the numerator of the *p-free* rational norm
N(cA²τ_k − aB²), τ_k = tan²(πk/n): a p-independent finite set of primes (for fixed parameters with that norm ≠ 0) — the
lottery again.  (iii) When all prime factors of N are ≡
±1 (mod M) and N ≡ +1, the number of
(−1)-factors is even and may be 0; when N ≡ −1 the divisor is N itself (b = 1).  So the device never forces a new divisor.

By-product (Assessment): this is a clean reason why Mordell's exponent-two argument stops — forcing by reciprocity in
ℚ(ζ_n)⁺ needs [ℚ(ζ_n)⁺ : ℚ] = 1.

### K3. Norm of a two-term expansion.  RESTATEMENT.
Let p = ππ̄ with π an algebraic integer of an imaginary quadratic field, and let α, β be algebraic integers with
2/π = 1/α + 1/β.  Then 4/p = 1/Nα + 1/Nβ + Tr(αβ̄)/(NαNβ), an ES triple when the last term is a positive unit fraction.
Solving (2α − π)(2β − π) = π² gives α = (π + δ)/2, β = πα/δ with δ = 2α − π integral, and the identity becomes
4x − p = Nδ + Tr(πδ̄) with x = Nα: the pivot identity m = d₁ + d₂ (d₁ = Nδ = px/Nβ, d₂ = px/z).  Without the integrality
assumptions Nδ is only rational (reviewer's examples, e.g. p = 5, π = (11 + √−199)/8).  No constraint is gained from the
field.

### K4. Forced factorisations from the idoneal form.  DEAD (tied modulus too large).
840 is idoneal, so the primes of 𝔐 are exactly the primes of the form x² + 840y² (the form also represents squares,
e.g. 29² = 1 + 840, so this is not a T1 filter).  Then p² + 420x²y² = (x² + 1680y²)(x² + 420y²) is a *forced*
factorisation of a Type I number p² + 4c²d (c = xy, d = 105); more generally
p² + 840(r−1)²r^{−1}x²y² = (x² + 840ry²)(x² + 840r^{−1}y²).  Type I needs a factor ≡ −p (mod 4cd = 420xy), i.e.
420xy ∣ 2x² + 1260y² for the factor x² + 420y², which forces y ∣ 2, x ∣ 1260 (similarly 420xy ∣ 2x² + 2520y² for
x² + 1680y²).  Only the two
*forced* factors are excluded; other divisors of the product are the usual lottery, and no statement about all
polynomial identities is made (`Z58_MORDELL.md` Prop C1 treats (★) only; cf. (J)84).  The forced facts from positive
definite forms in which p splits are *negative* shifts (p − ny² = x²) and give signed solutions only; for indefinite
forms see K7.

### K5. Profinite avoiders for the full Type I/II class menu.  NOT DECIDED HERE; finite data only.
For odd primes p, ES(p) ⟺ p lies in some class −m or −1/m (mod 4ab) with gcd(a,b) = 1, m ∣ a + b, 4ab prime to p (NF3
with e = 1 or m = 1).  A prime is not a unit of Ẑ, so one works off its own component: let 𝒞 be the set of units of ∏_{ℓ ≠
p} ℤ_ℓ in no such
class with 4ab prime to p; if 𝒞 contained only squares, ES(p) would follow.  The
campaign proves non-square points of 𝒞-type sets for *restricted* menus (`Z55_HCF.md` Thm 3.1; `Z60_MS105T.md` Thm 3.2,
Cor 3.3 for the (★) classes); for the full menu above nothing is proved here.  Finite data for the point
u = (r at 11, 1 at every other prime): a class contains u iff 11^f ∥ ab (f ≥ 1), 4ab/11^f ∣ m + 1 and r ≡ −m or −1/m
(mod 11^f); writing a = 11^f a′, m = 4a′bj − 1, mt = 11^f a′ + b this is the finite problem a′(4bjt − 11^f) = b + t.
Exhaustive enumeration (`scripts/z113_tryhard_profinite.py 11 4`, `data/z113/tryhard/profinite_levels.txt`; CERTIFIED,
one engine, levels f ≤ 4 only):

* level 11: exactly the residues 7, 8, 10 (from (a,b,m) = (11,1,3), (11,4,15), (22,1,23), (44,1,15), (44,3,47) and
  their Type I mirrors); the nonresidues 2 and 6 are not covered at this level;
* level 11²: no class; level 11³: 12 new classes mod 1331; level 11⁴: no class;
* after level 11⁴ the uncovered share of the nonresidue units of ℤ₁₁ is 46/121 ≈ 0.38.  (At 13, 17, 19, 23 the shares
  after level 3 are 0.64, 0.49, 0.44, 0.18 *for this "1 elsewhere" point and this menu*; other menus differ, e.g.
  `notes/z79/R17_ALLDEPTH.md` reports r = 13 fully covered at level one for the seven ET classes.)

Whether deeper levels exhaust the residues 2, 6 is not decided: a heuristic count (polynomially many classes of measure
11^{−f}) says no, and the reviewer sketches an argument that the exact point r = 2 is never covered (unverified here).
Finite coverage data of this kind does not show that residues can never suffice.  Remark: 2521 ≡ 2 and 3361 ≡ 6
(mod 11).  Killed as a route only in the sense that it gives no positive information; B1 (FRONTIER §3) is the campaign's
proved statement about congruence-only procedures.

### K6. Smith/Zagier parity on length-three HJ words.  DEAD.
For a prime p ≥ 5, S(p) = {(x,y,z) ∈ ℕ³ : xyz − x − y = p} has odd cardinality: x ↔ y is an involution whose only fixed
point is (1, 1, p+2) (x²z − 2x = p forces x ∣ p, and x = p needs pz = 3; so p = 3 has the extra word (3,3,1), and composite
n can have more, e.g.
(3,3,3) at n = 21).  (★) is the
existence of a point with 4 ∣ z.  But x ↔ y preserves z, so parity is decided level by level:
t_z = #{d ∣ zp + 1 : d ≡ −1 (z)} is even for z ≠ p + 2, and no involution moving z is available — the equation is
linear in each variable, so there is no Vieta move (cf. `Z55_CROSSU.md` §4.1), and reversal/duality of HJ words fixes the
length-3 stratum only through x ↔ y.  Smith's proof works because reversal has a fixed point for a parity reason *and*
every fixed point is a solution; here the only fixed point is the trivial word.  Prior campaign form: (J)2,
`notes/z84/EGYPT_DESCENT.md`.

### K7. Positive shifts from real quadratic norm equations.  DEAD.
For n ∈ {2, 5} (class number one, a unit of norm −1, and n is a residue of every p ∈ 𝔐) and c a norm from ℤ[√n] prime
to p, x² − ny² = −pc is soluble: pc + x² = n y².  For solutions with gcd(x, c) = 1 (not automatic: n = 2, c = 9 forces
3 ∣ x) this is a forced factorisation of an NF1 number with the *right sign* (a = x² > 0), and for the "vertex" solutions
|x| < √(p/4n) the size condition Q ≥ 4ac − 1 is compatible
with Q ∣ ny² (heuristically ≫ √C such triples with c ≤ C).  But Q ∣ n y² with Q ≡ −1 (mod 4x²c) is again a divisor of
one integer in a tied class: since gcd(Q, 4c) = 1 and 4c·ny² = 4c²p + 4cx² ≡ 4c²p + 1 (mod 4x²c − 1), for d = 1 it is
exactly "4x²c − 1 divides 4c²p + 1", the Type II equation with a = x² (not machine-checked; two-line algebra).  The
square structure of N contributes nothing: the forced factor y has size ≤ √N and its residue modulo 4x²c is free.

### K8. Pigeonhole on divisor ratios at a smooth pivot.  DEAD.
Choose the pivot x = B·⌈p/4B⌉ with B smooth; then m = 4x − p < 4B and the ratio set of divisors of B has at most
τ(B²) = B^{o(1)} elements in (ℤ/m)^×, against φ(m) ≈ B.  A *guaranteed* hit by counting needs m ≪ τ(B²), i.e.
p ≡ −m (mod 4B) for a small m: a congruence family (B1).  Also every prime ℓ < q of B is a residue of p, hence of m, so the
ratios stay in the kernel of the
Jacobi symbol and cannot reach −1 without a nonresidue factor (T1).

*Zero-sum variant.*  With exponents in {−1, 0, 1} a pivot with k known prime factors has at most 3^k ratios, so a
guaranteed hit needs k ≥ log₃ φ(m); for small pivots m ≤ (log p)^c the smooth parts of the consecutive integers
(p+m)/4 are known from p modulo 4ℓ for the primes ℓ ≤ m (higher powers for multiplicities), and one can force about
log m / log log m of them — short by the factor
log log m, and in any case a statement about p modulo lcm(1..m), i.e. a covering system (B1, `Z55_HCF.md`).  Davenport-
constant forcing for moduli M = 4ac with small Carmichael exponent λ(M) fails for the same reason: λ(M) ∣ E forces
r − 1 ∣ E for every prime r ∣ M and r^{j−1} ∣ E for r^j ∥ M, so M ≤ E·(E+1)^{τ(E)}; hence M ≥ p^θ needs
τ(E)·log(E+1) ≫ log p, i.e. E ≥ (log p)^{c log log log p}, far above the maximal number log₂ N of prime factors of
N = pc + a, while a forced zero-sum needs a sequence at least as long as the exponent (elementary; Assessment for the
route).

*What zero-sum theory does force (PROVED, elementary; rel. Erdős–Ginzburg–Ziv).*  Let r ≡ 3 (mod 4) be prime and
s = (r − 1)/2 (odd).  If an integer N has at least r − 2 prime factors, counted with multiplicity, that are quadratic
nonresidues mod r, then N has a divisor ≡ −1 (mod r): by EGZ, among 2s − 1 elements of the odd-order group of squares
(ℤ/r)^{×2} ≅ ℤ/s some s have product 1, and the product of the corresponding s nonresidues is (−1)^s = −1.  The bound
r − 2 is sharp for r = 7, 11 (checked at these two moduli only; this is a remark, not a claimed new theorem) (exhaustive
check in `scripts/z113_tryhard_checks.py`: (3,3,5,5) mod 7 and (2,2,2,2,6,6,6,6)
mod 11 have no sub-product −1).
Combined with the shift form of the Jacobi criterion in K11 (for r ≡ 3 (4) no condition modulo 4 is needed): *if
n ≡ 1 (mod 4) and for some prime r ≡ 3 (4) the odd part of n + r has at least r − 2 prime factors that are nonresidues
mod r, then ES(n).*  This is a genuine "coset ⟹ class" upgrade, but it does not reach a prescribed n: a typical n + r
has about ½ log log n such factors (an average statement, not a pointwise one), and the number of prime factors of
the single even integer n + r is not forced (its odd part may be prime); forcing them by congruences (e.g. 27 ∣ n + 7,
since 3³ ≡ −1 mod 7) returns to covering classes (B1).  Prior art per the review: the linear
obstruction (including the x, x⁻¹ lower-bound method) is in `CLASS_FORCING.md` §4; the exact EGZ threshold r − 2 was not
seen there by the reviewer.  Related by title, not read: `BRAINSTORM/z33_target_davenport.md`, `z31_zero_sum.md`.
In the pivot form (ratios a/b, exponents in {−1, 0, 1}) the forcing threshold cannot drop below (r − 1)/2 either: s − 1
copies of one nonresidue of order 2s give no ratio ≡ −1.  So any zero-sum forcing needs a number of nonresidue prime
factors linear in the modulus, against ½ log log n available.

### K9. Induction on size.  RESTATEMENT of B1.
The only map found from solutions at n < p to solutions at p is the classical one: a Type II solution (a,b,c,d) of n
gives one of p with the same (a,b,c) iff p ≡ n (mod 4ab).  Scaled solutions of composite n do not transport (the coefficient
of c changes).
So "least counterexample" has no leverage: it restates membership in the class −m (mod 4ab).

### K10. Type I at d = q as norm identities / a CM-orbit problem.  RESTATEMENT (B3).
Type I with d = q (ET form pe + 1 = 4abq, a + b = ec) is equivalent to the three exact identities
Q·e = 1 + q(2a)², Q′·e = 1 + q(2b)², T·e = 1 + q(a − b)² with Q = 4acq − p, Q′ = 4bcq − p, T = qec² − p (PROVED by
expanding, for every d in place of q; e.g. eT = q(a+b)² − (4abq − 1); checked on all 439 Type I solutions of the primes
p ≡ 1 (4), p < 400).  So **p = q·e·c² − T** with e, T the norms of complementary *ideal* factors of
(1 + (a−b)√−q).  They need not be norms of elements, even in the maximal order (reviewer's example: p = 3529, d = 13,
a = 4, b = 2019, c = 17, e = 119 ≠ x² + 13y²).  When the factors are principal, generated by λ, τ ∈ ℤ[√−q] (N λ = e,
N τ = T, τλ = 1 + (a−b)√−q), this reads: there is
γ = [[t₁, qt₂],[l₂, l₁]] ∈ Γ⁰(q) with q c²(l₁² + q l₂²) − (t₁² + q t₂²) = p, i.e. the orbit point w = γ(i√q) lies on the
hypercycle |w|² + p√q·Im w = q²c² (only in the principal case; not pursued).
One orbit against countably many curves of measure zero with polylogarithmically many expected incidences: a
Heegner-point lottery at scale 1/p (FRONTIER §6 "Heegner/CM small-scale equidistribution").  Reading only, Assessment.

### K11. The word set S(n): the numerator 4 is one Jacobi symbol (Lemma W⁺); parity-law search.  NO FORCING; a full REDISCOVERY.
**Prior art (cross-lab review; verified by reading the cited statements).**  Everything in Lemma W⁺ below is already in
the campaign: `DEDEKIND_ES.md` Thm 4.5 (for n ≡ 1 (4) and a length-three word n/A = [[v,t,u]]: (A/n) = −1 ⟺ 4 ∣ tu − 1 or
4 ∣ tv − 1 or 4 ∣ t or 4 ∣ u or 4 ∣ v, each giving an ES solution — exactly the three lines here with their orientations,
including the Type I one; checked there on 21 430 357 words, n ≤ 10⁶), `FRIEZE_ES.md` Thm 1.2, Cor 1.3–1.4 (all formal
words, boundary letters and composite n included; T1 at squares), `HJ_DEEP.md` §3, `Z63_EUCLID.md`, `Z64_SDEEP.md`, and
`Z60_LOPEZ.md` Lemma L for the Type II half.  With h = xz − 1, h′ = yz − 1 one has hh′ ≡ 1 (mod n), so my symbol (n/f)
is their (h′/n).  "J⁺" is that theorem rephrased in odd-divisor coordinates.  The text is kept as a record of an
independent derivation and check; no novelty is claimed for any part of it.

Let n ≡ 1 (mod 4) and S(n) = {(x,y,z) ∈ ℕ³ : xyz − x − y = n} (HJ words [x, z, y] of continuant n; equivalently
factorisations zn + 1 = (xz − 1)(yz − 1); the x-fibre is {w ∣ n + x : w ≡ −1 (mod x)}, w = xz − 1).  S(n) is a
"numerator-free" object: it is non-empty for trivial reasons (x = 1, 2) and typically has on the order of log²n points.

**Lemma W⁺ (PROVED, elementary; prior: see above; exact check on all 7 380 845 unordered points (x ≤ y) of S(n) and all
8 497 436 oriented (point, letter) pairs with odd f, for every n ≡ 1 (4), 5 ≤ n ≤ 500 000; counts replayed independently
by the reviewer; `scripts/z113_tryhard_wplus.py`, `data/z113/tryhard/wplus_5e5.txt`).**

(a) *Three lines.*  A point (x,y,z) ∈ S(n) gives an explicit solution of 4/n = 1/X + 1/Y + 1/Z when
  * (i) 4 ∣ z: (X,Y,Z) = (xyd, xdn, ydn), d = z/4  [Type II parametrisation, c = 1: (★)];
  * (ii) 4 ∣ x: (bd, zdn, bzdn), d = x/4, b = yz − 1  [Type II parametrisation, a = 1]; symmetrically for 4 ∣ y;
  * (iii) 4 ∣ yz − 1: (xad, xd, nad), a = xz − 1, d = (yz − 1)/4  [Type I parametrisation, b = 1, e = z]; symmetrically
    for 4 ∣ xz − 1.  (At composite n these are parametrisation types, not divisibility types.)

  (Proofs: (n+x+y)/(xydn) = z/(dn); (zn+b+1)/(bzdn) = (n+y)/(bdn) = x/(dn); (n(1+a)+x)/(nxad) = (nz+1)/(nad) = 4/n.)

(b) *Jacobi criterion.*  Let (x,y,z) ∈ S(n) with f := xz − 1 odd (x even or z even; f is a divisor of n + x and of
zn + 1, f ≡ −1 mod x and mod z).  Then **the point lies on one of the three lines ⟺ (n/f) = −1**, namely

| case | condition | (n/f) | lines |
|---|---|---|---|
| f ≡ 3 (4), types A, B | 4 ∣ x or 4 ∣ z | −1 | (ii) resp. (i) |
| f ≡ 3 (4), type C | x ≡ z ≡ 2 (4) (then y ≡ 1) | +1 | none; 4/n = 1/(x′yz′) + 2/(nyz′) + 1/(nx′z′), x = 2x′, z = 2z′ |
| f ≡ 1 (4), type D | x ≡ 2 (4), z odd (then y ≡ 3) | χ₋₄(z) | (iii) iff z ≡ 3 (4); for z ≡ 1: 2/n = 1/(x′yz) + 2/(nyz) + 1/(nx′z) |
| f ≡ 1 (4), x odd | z ≡ 2 (4) (then y ≡ 3 − x mod 4) | χ₋₄(x) | (ii) via 4 ∣ y iff x ≡ 3 (4); for x ≡ 1 it is type C seen from y |

(c) At an odd square no point of S(n) lies on (i)–(iii).  (This concerns these three slots only.)

*Proof of (b).*  n ≡ −x (mod f), so (n/f) = (−x/f) = (−1/f)(2/f)^{v₂(x)}(x′/f) with x′ the odd part of x, and
f ≡ −1 (mod x′) gives (x′/f) = (−1/x′)(−1)^{(x′−1)(f−1)/4}.  If 4 ∣ x or 4 ∣ z then f ≡ 3 (4), (x′/f) = +1, and f ≡ 7 (8)
whenever v₂(x) is odd (v₂(x) = 1 forces 4 ∣ z here): the symbol is −1 (for x odd this is the case 4 ∣ z).  If x ≡ z ≡ 2 (4)
then f ≡ 3 (8): (−1)(−1)(+1) = +1.
If x ≡ 2 (4) and z is odd then f ≡ 1 (4), (2/f) = (−1/x′z), (x′/f) = (−1/x′): the symbol is (−1/z); the congruence
xyz − x − y ≡ 1 (4) forces y ≡ 3 (4), so 4 ∣ yz − 1 exactly when z ≡ 3 (4).  If x is odd and z ≡ 2 (4) then f ≡ 1 (4) and
the symbol is (x/f) = (−1/x); the congruence gives y(2x − 1) ≡ x + 1 (4), i.e. 4 ∣ y exactly when x ≡ 3 (4), and for
x ≡ 1 (4) one has y ≡ z ≡ 2 (4), on no line.  ∎

*Proof of (c).*  Let n = m².  For a point with xz even, f = xz − 1 is prime to m (a common prime would divide x, but
f ≡ −1 mod x), so (n/f) = +1 and (b) applies; likewise with y in place of x.  For an all-odd point, zn + 1 = (xz − 1)(yz −
1) ≡ 0 (4) forces z ≡ 3 (4).
Suppose 4 ∣ yz − 1 and write xz − 1 = 2^s a′, yz − 1 = 2^{s′} d′ with a′, d′ odd, s ≥ 1, s′ ≥ 2.  Every odd prime ℓ of
a′d′ has zm² ≡ −1 (mod ℓ), so (−z/a′) = (−z/d′) = 1.  For odd u with 2^t u ≡ −1 (mod z) and z ≡ 3 (4) reciprocity gives
(−z/u) = (u/z) = −(2/z)^t.  If a′ > 1 or d′ > 1 this forces z ≡ 3 (8) and the corresponding exponent odd, hence
s + s′ ≥ 3, while v₂(zm² + 1) = 2 for z ≡ 3 (8): contradiction.  If a′ = d′ = 1 then −1 is a power of 2 modulo z, which
is impossible for z ≡ 7 (8) (Jacobi symbols −1 and +1), and for z ≡ 3 (8) again v₂(zm² + 1) = 2 < s + s′.  ∎

**Corollary (Jacobi form J⁺; the 4 removed).**  *Let n ≡ 1 (mod 4).  If some odd f ≥ 3 has (n/f) = −1 and r ∣ f + 1, where
r ≡ −n (mod f), 1 ≤ r ≤ f + 1 (so r is the least positive residue, or r = f + 1 when f ∣ n + 1, in which case r = 1
also qualifies), then ES(n), explicitly* (take x = r, z = (f+1)/r, y = (n + r)/f).  Equivalently: if for some x the integer
n + x has an odd divisor f ≡ −1 (mod x) with (n/f) = −1.  For x ≡ 2 (4) the four lifts of the fibre class −1 (mod x) to
modulus 4x form a coset of a Klein four-group, separated by χ₋₄ and by f ↦ (−x/f) (which equals (n/f) on the admissible
f, i.e. the divisors of n + x; (n/·) is not itself a character modulo 4x); two of the four are ES.  So on S(n) the
class condition modulo 4x of the (★) line (4 ∣ z), enlarged to the three-line union, is: *the numerator-free class −1
modulo x, plus one quadratic sign*.  This is the precise place where 4 enters (F2): the points of S(n) are common to all numerators,
and numerator 4 is the sign (n/f) = −1; for numerator 8 the lift is from modulus x to 8x, whose kernel is ℤ/4 × ℤ/2
for x ≡ 2 (4) (already (ℤ/16)^× for x = 2), not of exponent two, so the line 8 ∣ z is not cut out by quadratic symbols.
It is also where T1 lives: at a square the sign is always +1.

*Shift form of J⁺* (asserted on the same 8 497 436 pairs by `scripts/z113_tryhard_wplus.py`): ES(n) holds if for some
r ≥ 1 the integer n + r has an odd
divisor f ≡ −1 (mod r) such that: nothing more if r ≡ 0 or 3 (mod 4); f ≡ 3 (mod 4) if r ≡ 1 (mod 4); f ≡ −1 or 3r − 1
(mod 4r) if r ≡ 2 (mod 4).  Compared with the profile L_r of `Z59_CONV2.md` Lemma 1(iv) (modulus r if 4 ∣ r, else 4r)
this doubles the admissible classes for r ≡ 2, 3 (mod 4); the new class for r ≡ 2 (4) is the Type I one.  Examples:
n + 3 has an odd divisor ≡ 2 (mod 3); n + 7 has an odd divisor ≡ 6 (mod 7); n + 2 has a divisor ≡ 5 or 7 (mod 8).

**Corollary 2 (the same criterion without symbols).**  Put ρ = x and t = z, so w = ρt − 1.  Then: *if there are an
even ρ ≥ 2 and t ≥ 1 with (ρt − 1) ∣ (n + ρ), and not (ρ ≡ 2 (mod 4) and t ≡ 1 or 2 (mod 4)), then ES(n).*  Of the eight
classes of (ρ mod 4 ∈ {0, 2}, t mod 4) six are good; the trivial pairs (ρ,t) = (2,1) (w = 1) and (u+1, 1), u ≡ 1 (4)
an odd divisor of n + 1, sit in the two bad ones, and at a square *every* pair does (Lemma W⁺(c)).  Equivalently, in
terms of one odd modulus w: ρ is the least positive residue of −n modulo w (or ρ = w + 1 when w ∣ n + 1, the case
t = 1), and the hypothesis is "ρ is even, ρ ∣ w + 1 and (−ρ/w) = −1" — compare NF1(iii), where the 4 sits in "ρ ∣ (w+1)/4".
By J⁺ the three-line statement "(i) ∪ (ii) ∪ (iii) is non-empty" follows from: *the character χ_n is not identically
+1 on the sparse set W(n) = {odd f ≥ 3 : r_f(n) ∣ f + 1}*, r_f(n) the residue of −n in [1, f + 1] (and it is equivalent
to it up to the all-odd points on (iii)).  W(n) typically has on the order of log²n elements and no multiplicative structure: a
least-nonresidue problem on a set far too thin for Burgess-type tools (Assessment).

*What it does not give.*  Reciprocity decides the sign of a *given* point but produces no point.  Let n ∈ 𝔐 and x be
even: when (x/n) = −1 the odd integer n + x has a prime factor ℓ with (n/ℓ) = −1, but ℓ (or a divisor containing it)
must still lie in the class −1 modulo x, and (x/n) = −1 forces a nonresidue prime q ≥ 11 into x, so the group
(ℤ/x)^× is not of exponent two.
B2 survives with modulus x in place of 4x.

*History of this section.*  I first found only `Z60_LOPEZ.md` Lemma L (f ≡ 3 mod 4, Type II lines) by `git grep` and
presented the f ≡ 1 (mod 4) half (value −1 realised by the Type I line (iii) when x is even, by 4 ∣ y when x is odd) as an
extension; the review showed that half is prior too (DK Thm 4.5 lists 4 ∣ tu − 1, 4 ∣ tv − 1).  The sign-free part of J⁺
(r ≡ 0, 3 mod 4) is, as an existence statement, exactly the a = 1 line.

*Census (CERTIFIED, one C engine, exhaustive, and independently replayed in full by the reviewer with a segmented
engine: same zero sets, same 62 950 slow cases; a replication of the campaign's U census on this range, not a new record).*
`scripts/z113_tryhard_wplus_census.c`, n ≡ 1 (4) non-square, n ≤ 10⁹ (249 984 189 integers; quick search
over xz ≤ 4000, complete enumeration of S(n) for the 62 950 integers it does not settle; ≈ 13 min;
`data/z113/tryhard/wplus_census_1e9.txt`): no point on (i) ∪ (ii) exactly at 105 and 4545, in agreement with
`Z59_CONV2.md` (which reports one engine above 10⁸); no point on (i) ∪ (ii) ∪ (iii) exactly at 105.  Since (i) ∪ (ii) is
certified by the campaign to 10¹⁰, the three-line union has no zero other than 105 among odd non-squares n ≡ 1 (4) up to
10¹⁰, relative to that census.  The Python check of Lemma W⁺ (n ≤ 5·10⁵) and this engine agree on their common range.
J⁺ alone (odd f only, without the all-odd points on (iii)) also has the single zero 105 among the non-squares n ≡ 1 (4),
n ≤ 3·10⁵ (`scripts/z113_tryhard_fstar.py --all 300000`, exhaustive in f ≤ 2n + 3, which suffices since f ∣ n + x and
x ≤ n + 2).

*Trap primes (CERTIFIED, exact; `scripts/z113_tryhard_jplus_table.py`, `data/z113/tryhard/jplus_table.txt`).*  Least J⁺
certificate f, with r and the line it lands on:

| n | least nonresidue | # J⁺ certificates | least f | r | word (x,y,z) | line | triple |
|---|---|---|---|---|---|---|---|
| 193 | 5 | 7 | 5 | 2 | (2, 39, 3) | (iii) | 1/58 + 1/290 + 1/27985 |
| 2521 | 11 | 3 | 29 | 2 | (2, 87, 15) | (iii) | 1/652 + 1/18908 + 1/23833534 |
| 3361 | 11 | 4 | 29 | 3 | (3, 116, 10) | (ii) | 1/841 + 1/974690 + 1/28266010 |
| 66529 | 13 | 11 | 39 | 5 | (5, 1706, 8) | (i) | 1/17060 + 1/665290 + 1/226996948 |
| 87481 | 29 | 20 | 31 | 1 | (1, 2822, 32) | (i) | 1/22576 + 1/699848 + 1/1974971056 |

Each of the fourteen (★)-zero primes ≤ 10¹⁰ has a J⁺ certificate; the least f is ≤ 111 except at 1 726 201 (f = 593,
line (iii)).  The counts are of (f, r) pairs (r = 1 and r = f + 1 both count when f ∣ n + 1; e.g. 87481 has 20 pairs but
16 distinct f).  They are small at the classical traps (3 at 2521, 4 at 3361): nothing is forced.  The three lines carry
only part of the solution set: 5 of the 6 solutions of 4/193, 2 of the 9 of 4/2521, 4 of the 15 of 4/3361 (inline check
against the brute-force list; at primes the triples from (i), (ii) are Type II and those from (iii) Type I).

*Least certificate (CERTIFIED finite scan; `scripts/z113_tryhard_fstar.py 30000000`, `data/z113/tryhard/fstar_3e7.txt`).*
Let f*(p) be the least odd f in J⁺.  Over the 57 739 primes of 𝔐 in (10³, 3·10⁷): f* < 256 for 99.5 % of them, ten primes
have f* ≥ 1000, and the maximum is f* = 10 487 at p = 9 658 489 (records: 2521 → 29, 3049 → 43, …, 351 289 → 543,
1 423 321 → 1329, 5 516 281 → 2443, 9 658 489 → 10 487).  The witness modulus is unbounded along primes (PROVED in the
campaign for U_II, `Z60_LOPEZ.md` Prop D; the same Dirichlet argument applies), and this scan shows no sign of a
polylogarithmic ceiling being easy to read off.

*Sign statistics (EVIDENCE).*  For the 1272 primes n ≡ 1 (4) in [10⁵, 1.3·10⁵] the even-letter points of S(n) carry the
sign −1 at 41 843 points and +1 at 23 539; restricted to the 305 primes n ≡ 1 (24): 7935 against 6307 (about 26 ES
points per prime); no prime in the range has no (−) point (`scripts/z113_tryhard_signs.py 100000 130000`,
`data/z113/tryhard/signs_1e5.txt`).  At a non-square the sign is unobstructed and −1 is the majority value; at a square
it is identically +1.  These are averages; they say nothing pointwise (105 is a non-square with no (−) point).

*Parity search.*  |S(p)| is odd for primes p ≥ 5 (K6).  With unordered type counts (O = all letters odd, A, B, C, D) over
the 765 primes
of 𝔐 in (100, 3·10⁵) there is no universal congruence Σ e_k·count_k ≡ r (mod M), M ∈ {2,3,4}, with coefficients
0 ≤ e_k < M not all zero (`scripts/z113_tryhard_words.py 300000`, `data/z113/tryhard/words_3e5.txt`; EVIDENCE for that
menu only).  Totals: O 8732, A 8925, B 3585, C 8660, D 10572 of which D₃ 2371.  On this range (★) fails at 5569, 9601,
83449, 102001 and the a = 1 line at 2521, 66529, as certified earlier by the campaign.
Prior campaign form of the parity question: (J)2, `notes/z84/EGYPT_DESCENT.md`.

## 4. What the attempts say, read together (Assessment)

A fresh derivation reaches the campaign's B2 from every side, and the reason can be put in three lines.  A solution is a
triple (a, c, Q) with Q ∣ pc + a and Q ≡ −1 or −p (mod 4ac).  The classical sources of *forced* divisors of an integer
attached to a prescribed prime that were found here are four:

1. **reciprocity** — forces a prime factor in a coset of index two; the class only when φ(modulus) = 2 (K1);
2. **cyclotomy** (Lucas/Lehmer/Zsigmondy) — forces the class ±1 (mod n), but of a number of degree φ(n)/2 in p (K2);
3. **norm forms** (p = x² + 840y², p c + x² = ny², …) — force factors of size ≤ √N whose residue modulo the tied modulus
   4ac is free; for the fields in which a prime of 𝔐 splits they are moreover of residue type or of the wrong sign
   (K4, K7);
4. **zero-sum combinatorics** (Erdős–Ginzburg–Ziv) — upgrades the coset of (1) to the class once the integer has r − 2
   prime factors in the coset modulo r, sharp; the number of prime factors of the one integer n + r is not forced (K8).

(1) and (2) meet only at n ∈ {3,4,6} (congruence-level statements); (2) and (3) meet only in thin polynomial families;
(1) and (4) meet only for r ≲ ½ log log n and then only for typical n.
What ES needs is a forced factorisation of a *degree-one* number pc + a in which one factor is ≡ −1 or −p modulo 4ac
(so it is at least 4ac − 1, resp. 4acd − p); no source above supplies this; for congruence-only
procedures see the campaign's B1 (FRONTIER §3, with its stated hypotheses).  Nothing in this paragraph is a theorem about all proofs.

A convenient way to state the gap (K11; known to the campaign as DK Thm 4.5 / FRIEZE Thm 1.2): on the numerator-free
word set S(n) = {xyz − x − y = n} the numerator 4 costs exactly one Jacobi symbol — an odd divisor f of n + x in the
class −1 modulo x lies on one of three explicit ES lines iff (n/f) = −1.  So an event that would suffice is "a divisor
of n + x in the class −1 modulo x with odd character against n": reciprocity can supply the character (when (x/n) = −1)
or the class (when φ(x) ≤ 2), but not both for a prime of 𝔐, where (x/n) = −1 puts a prime ≥ 11 into x.

## 5. Replay

```
uv run --offline --no-project python -B scripts/z113_tryhard_lib.py 2521        # all solutions of 4/2521 (9)
uv run --offline --no-project python -B scripts/z113_tryhard_lib.py 131 8       # 8/131: none
uv run --offline --no-project python -B scripts/z113_tryhard_nf.py 700          # NF1/NF2 check (≈ 5 min)
uv run --offline --no-project python -B scripts/z113_tryhard_qlines.py 2000000  # K1 lines (≈ 3 min)
uv run --offline --no-project python -B scripts/z113_tryhard_profinite.py 11 4  # K5 level enumeration (seconds)
uv run --offline --no-project python -B scripts/z113_tryhard_checks.py 400      # K2 congruence, K10 identities (seconds)
uv run --offline --no-project python -B scripts/z113_tryhard_control.py 2000000 # K1 control lines (≈ 1 min)
uv run --offline --no-project python -B scripts/z113_tryhard_words.py 300000    # K11 types, parity search (≈ 1 min)
uv run --offline --no-project python -B scripts/z113_tryhard_wplus.py 500000    # Lemma W⁺ exact check (≈ 7 min; 150000: 40 s)
uv run --offline --no-project python -B scripts/z113_tryhard_signs.py 100000 130000  # sign statistics (≈ 1 min)
uv run --offline --no-project python -B scripts/z113_tryhard_jplus_table.py     # least J⁺ certificates at trap primes
uv run --offline --no-project python -B scripts/z113_tryhard_fstar.py 30000000  # least certificate f*(p), hard primes (≈ 1 min)
uv run --offline --no-project python -B scripts/z113_tryhard_fstar.py --all 300000  # J⁺ zeros among all non-squares (seconds)
cc -O2 -o /tmp/wplus_census scripts/z113_tryhard_wplus_census.c -lm && /tmp/wplus_census 1000000000 4000  # census (≈ 13 min; 1e8: 75 s)
```

## 6. Response to the cross-lab review (RTRYHARD, D/TRYHARD.review 17:30–17:42 UTC; verdict REVISE at pins 1–8)

Applied in this version, item by item:

* **Priority.**  Lemma W⁺/J⁺ fully credited to `DEDEKIND_ES.md` Thm 4.5 and `FRIEZE_ES.md` Thm 1.2, Cor 1.3–1.4 (read and
  confirmed), with `HJ_DEEP.md` §3, `Z63_EUCLID.md`, `Z64_SDEEP.md`, `Z60_LOPEZ.md` Lemma L; NF1, NF3 to
  `DISPROOF_AVENUES.md`; NF2 to `DIFF_DEEP.md` Thm 2.1; NF1 (Type II) to `Z60_LOPEZT.md` Lemma 2.1; pivot 7 to
  `notes/z81/GAP_ES.md` §3; the linear zero-sum obstruction to `CLASS_FORCING.md` §4.  §0, K11, §4 and the leads file say
  "rediscovery"; the claim of an "extension to f ≡ 1 (mod 4)" is withdrawn.
* **NF3.**  The false "iff min(e,m) = 1" is replaced by the correct statement (formal split, no cancellation; reviewer's
  example p = 17 recorded); the class statement is written as 4ab ∣ pe + m; the square example is a = b = 1, e = m = 2,
  d = (n+1)/2.
* **NF2.**  k ≥ 1 stated; the case p ∣ g argued in both sub-cases; the false "no fixed point" claim removed.
* **NF1.**  Consequence (ii) restricted to Type II (already at pin 5).
* **K1.**  (N/p) = (a/p): only (q,1) is forced, (1,q) is not; per-line counts 2453 / 2496 added (replayed); the control
  contrast is no longer read as a measure of forcing (a heuristic reason is given, not a causal claim); 12.0 % is of the
  4519 primes; the
  pivot-7 count is stated conditionally (18 215 of 28 571); the φ = 2 sentence no longer equates with all mod-24 results;
  the pivot targets are called sufficient.
* **K2–K4.**  ℓ ∤ 2nuv kept; "fixed parameters, norm ≠ 0" added; K3 states hypotheses and drops the converse; K4 notes that
  x² + 840y² represents squares (29²) and that `Z58_MORDELL.md` Prop C1 is about (★) only.
* **K5.**  Rewritten: nothing is claimed for the full menu beyond the finite enumeration; `Z60_MS105T.md` is cited only for
  its (★) classes, `Z55_HCF.md` for the restricted claim; the r = 13 remark of `notes/z79/R17_ALLDEPTH.md` is noted; the
  ES ⟺ sentence is restricted to odd p and moduli prime to p.  The verdict in §1 is changed to "not decided".
* **K6.**  Odd cardinality stated for primes only (n = 21 has the extra fixed word (3,3,3)).
* **K7.**  gcd(x, c) = 1 is assumed, not asserted (c = 9, n = 2).
* **K8.**  "guaranteed hit" wording; p modulo 4ℓ; the ½ log log n is called an average; EGZ + J⁺ requires n ≡ 1 (4).
* **K9.**  "with the same (a,b,c)".
* **K10.**  e, T are norms of complementary ideals; the reviewer's counterexample to element norms (p = 3529, d = 13,
  e = 119) is recorded; the orbit reading is conditional on principal factors.
* **K11.**  Proof case "4 ∣ x or 4 ∣ z" restored (the draft's "4 ∣ xz" wrongly included x ≡ z ≡ 2); counts are of unordered
  points and oriented pairs; r is the least positive residue (or f + 1); (f, r) pairs vs distinct f; the ≥ 11 argument is
  for n ∈ 𝔐; statistics are not pointwise; parametrisation types at composite n; (−x/f) rather than "χ_n" on the lifts.
* **§4.**  "exceeds 4ac" corrected.

Not done: the reviewer's sketch that the exact point r = 2 at 11 is never covered (K5) was not verified; the 32 892
random f-form spot checks mentioned in D/TRYHARD.live are not in the repository and should be disregarded.  Independent
replays by the reviewer agree with every tabulated count (W⁺ to 5·10⁵; census to 10⁹; K1; pivot 7).
* **Second round (17:48 UTC, pin 5d7e4e12e: "main fixes accepted", last items).**  Removed the blanket remark about ES at
  squares; "|S(p)| odd" restricted to primes p ≥ 5 (p = 3 has the word (3,3,1)); K3 now assumes π, α, β integral; the K1
  script header says (qs,t) is forced only if (s/p) = +1, and the explanation of the control is called heuristic; K10
  "principal case only"; NF2 alternate formula with c ≥ 1 and a, b prime to p; K5 off-component formulation; K4 factor
  labels; the WAVES line names r ≡ 3 (mod 4) prime.
* **Third round (17:52 UTC, pin fd5517e8c: "substantive fixes pass … no remaining objections to the main statements").**
  Wording caveats applied: "composite n can have more"; the K11 forcing sentence restricted to n ∈ 𝔐 and even x; K2 keeps
  ℓ ∤ 2nuv and speaks of the numerator of a rational norm; the EGZ sharpness is labelled as checked at r = 7, 11 only.
