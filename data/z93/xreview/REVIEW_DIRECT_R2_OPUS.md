# Hostile cross-lab review of `notes/z93/DIRECT.md` R2 (§§8–9)

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `d7337845a..754b53b9d`, two commits:

| commit | content |
|---|---|
| `2194cf296` | §8 and the `any_type`/`stress` code |
| `754b53b9d` | §9, `scripts/z93_direct_trace.py`, and the R1c fixes |

All files were read with `git show`; I reviewed no uncommitted state. My R1c report
(`a2de543bb:data/z93/xreview/REVIEW_DIRECT_R1C_OPUS.md`) was the baseline.

## Verdict

**ACCEPT as scoped (METHOD-CX, STATUS delta none).** I found no mathematical or computational error.
* Every finite claim in §§8–9 was reproduced, both with the author's engines and with **independent engines** of my own.
* That supports upgrading the §8 zero-collision results and the §9 level lists at 3361 from EVIDENCE to **CERTIFIED**
  (R1, below).
* There are two wording items (W1, W2).
* Nothing here is ES, eventual ES, or a candidate proof or disproof, so there is no CLAIMED item and no ALERT.

## 1. The R1c fixes

* **Label:** §7 is now "CERTIFIED, exact integer and Fraction checks, independent Opus enumeration and incidence test",
  and the §0 Review line cites `a2de543bb`. ✔
* **Parity precision:** the family sentence now reads "p=1+4am with m positive and am even". ✔
* **Optional item:** the canonical-orientation invariance sentence was not added explicitly. The §7 text does describe
  the convention ("one per exchange of a,b, with a≤b … both orientations of each … donor"). Not required.

## 2. §8: strict chords miss (chord miss controls)

**What is claimed.** The R1c aligned pressure test finds ≥1 transverse chord at:
* all 14 primes of `data/z58/screens/star_prime_zeros.txt`, with exactly one at 1726201 and at 8813281;
* 7909441, 8604961, 944329 and 1915201.

It finds **none** at 5410441 or 1378441. At those two primes, even the unaligned "any type" test has zero collisions:
* every one-odd 2/p source, in every permutation, including the all-p-divisible source;
* every all-even target;
* the fixed-slot and fixed-ratio degeneracies excluded.

**Logic check.**
* *Parity.* 2/p triples have 0 or 1 odd denominators. All three odd would make the right side p·(odd) odd. Two odd
  would make xy odd and the other two products even, so p(xy+yz+zx) is again odd. Either contradicts 2xyz being even.
  So "odd sum" means one-odd and "even sum" means all-even; the code's `sum%2` split is exact. ✔
* *Slopes.* In reciprocal coordinates all points lie on the plane Σ = 2/p. A line through the target T is fixed by the
  ratio of its first two direction components. The formula (1/a−1/x)/(1/b−1/y) = (x−a)by/((y−b)ax) is correct. With
  x≠a and y≠b excluded, numerator and denominator are both nonzero, and the sign-normalised reduced key is canonical. ✔
* *Degeneracies.* Excluding x=a, y=b, z=c and the three pair-ratio equalities is exactly §6's fixed-slot (Cᵢ=0) and
  fixed-ratio (nᵢ=0) exclusions in the aligned case. So "any type = 0" implies "aligned pressure = 0". ✔

**Replays (author engine).** Compiled `z93_direct_donors.cpp` at `754b53b9d`; each run took ≤ 12 s.
* any_type, (sources, targets, collisions):
  * 5410441: (2853, 104, 0);
  * 1378441: (1899, 132, 0).
* Pressure on the 14 (★)-zero primes: every incidence count is ≥ 1. 1726201 and 8813281 have exactly 1 incidence, with
  min heights 722 and 49.
* Pressure on the four extra primes: 7909441 has 5 incidences, 8604961 has 4, 944329 has 3, and 1915201 has 2.
* Pressure at 5410441 and 1378441: 0 incidences.

**Replays (independent engine, my code).**
* *Triple enumeration.* A new C++ enumerator for 2/p = 1/x+1/y+1/z with x ≤ y ≤ z. It factors px with its own
  smallest-prime-factor sieve and keeps divisors d of (px)² with d ≡ −px (mod 2x−p) and y ≥ x. It asserts
  2xyz = p(xy+yz+zx) in 128-bit arithmetic.
* *Collinearity.* Tested projectively, not by slope hashing. The reciprocal point is (yz, xz, xy). For each target the
  line is the primitive sign-normalised cross product, and collisions are Σ C(n, 2) per line.
* *Results:*
  * 1378441: 450 triples, 1899 sources, 132 targets, **0** strict collisions (1156 if the degenerate lines are kept);
  * 5410441: 581 triples, 2853 sources, 104 targets, **0** strict collisions (338 if degenerate lines are kept).

Both match the author exactly. The degenerate counts show that the strict exclusion is what does the work. This matches
the note's scope: "Only the strict test is refuted; no claim about lines retaining a slot or pair ratio". ✔

**Scope.** "This falsifies the hoped-for chord theorem, not ES" is accurate, and so is the retirement of the donor
approach. The 128-bit bounds for p < 10⁷ hold: x ≤ 1.5·10⁷, N ≤ 1.5·10¹⁴, N² < 2.3·10²⁸ < 2¹²⁷.

## 3. §9: critical-trace interpolation inside the Type I budget

**Type I reduction.**
* The Type I problem (exactly one denominator divisible by p, here pN) is: for h ≡ 3 (mod 4) and N = (ph+1)/4, find
  divisors A, B of N with h | A+B.
* The resulting denominators are pN, N(A+B)/(Ah) and N(A+B)/(Bh).
* N is coprime to h, since 4N ≡ 1 (mod h). So reducing an opposite pair a, a′ by g = gcd(a, a′) keeps h | A+B.
* p ≡ 1 (mod 4) makes N integral. The note works at p ≡ 1 (8) throughout, and the script asserts this.

I checked 4/433 = 1/2953060 + 1/6820 + 1/110 from the h=63 example. ✔

**Critical values.** For a | N with b = N/a, (2a−σ)² ≡ 4a(a+b−σ) (mod h), using 1 ≡ 4N. Since gcd(4a, h) = 1, this
gives h | (2a−σ)² ⟺ T(a) ≡ σ (mod h). ✔

**Parametrisation (3).** Write h = du² with d squarefree.
* For each prime, v(m²) ≥ v(h) ⟺ v(m) ≥ v(du). So 2a−σ = duv and 2b−σ = duw, with v, w odd and positive.
* Expanding (2a−σ)(2b−σ) = ph + 2 − 2σ(a+b) and dividing by du gives u·p = duvw + σ(v+w). So u | v+w,
  e = (v+w)/u is even, and p = dvw + σe.
* Conversely, 4ab = d²u²vw + σdu(v+w) + 1 = ph + 1. ✔

**Payment criterion.**
* With w ≡ −v and s ≡ −r (mod u), the four cross sums a+a′, a+b′, b+a′ and b+b′ are du·(v+r)/2, du·(v+s)/2,
  du·(w+r)/2 and du·(w+s)/2.
* So du² divides one of them ⟺ u | v+r or u | v+s. Same-sign sums are ≡ ±1. ✔

**e = 2 supply.**
* p ≡ 1 (4) makes p−2σ ≡ 3 (mod 4). So a squarefree d ≡ 3 (mod 4) dividing it exists (for instance a prime factor
  ≡ 3 (mod 4)), and the cofactor vw ≡ 1 (mod 4).
* Then v ≡ w (mod 4), so u = (v+w)/2 is odd, and h = du² ≡ 3 (mod 4). ✔

**Separation.**
* e + f = d(rs − vw) > 0 is even and d is odd, so rs − vw ≥ 2 and e + f ≥ 2d.
* e = f = 2 would then force d ≤ 2, but d ≥ 3. So the two e=2 populations are disjoint in h under every allocation. ✔

**Examples, checked by hand.**
* p = 193, h = 63 = 7·3²:
  * 32·95 has v = 3, w = 9, e = 4;
  * 10·304 has r = 1, s = 29, f = 10;
  * e + f = 14 = 7(29−27);
  * v+r and v+s are ≢ 0 (mod 3);
  * there is no opposite pair among all divisors (author's assertion, and my independent check).
* p = 433, h = 63:
  * 11·620 has v = 1, w = 59, e = 20;
  * 682·10 has r = 1, s = 65, f = 22;
  * v + s = 66 ≡ 0, and 11 + 682 = 11·63. ✔

**The bound a ≤ (3p+1)/4.** A critical pair has a+b ≡ ±1 (mod h), hence a+b ≥ h−1. With a ≤ b this gives
b ≥ (h−1)/2 and a ≤ (ph+1)/(2(h−1)) ≤ (3p+1)/4. So the script's search for the smaller divisor is complete. The script
also enumerates every h ≡ 3 (mod 4) dividing (2a−σ)². ✔

**Replays.**
* *Author script.* `z93_direct_trace.py` ran in 0.5 s. All of its assertions pass. At 3361 it gives 15 levels for each
  sign and no common level, with the lists exactly as printed in the note.
* *Independent engine (my code, different method).* I enumerated the parametrisation (3) directly:
  * all even e ≤ p (e ≤ p is forced: σ = +1 is trivial, and for σ = −1 one gets vw ≤ (p+1)/2);
  * all squarefree d ≡ 3 (mod 4) dividing p − σe;
  * all splits vw with u = (v+w)/e odd;
  * an assertion ab = N and the criticality of each produced pair.

  At 193, 433, 1321, 2521, 3361 and 14281 the level counts and common levels agree with the author's script. At 3361
  the full ±1 level lists agree element by element.
* *A finding that supports the note's reading.* At 3361 three of these critical levels, h ∈ {7, 11, 39}, **do** carry
  opposite pairs among all divisors of N, i.e. actual Type I solutions. So, as the note says, the obstruction comes from
  the restrictiveness of critical values, not from a sign or norm test on N.

**Screens.**
* The odd-square claim is correct. If m²h ≡ −1 (mod ℓ), then (−h/ℓ) = 1. Jacobi reciprocity (−h ≡ 1 mod 4) gives
  (ℓ/h) = 1, and when 2 | N we get h ≡ 7 (mod 8), so (2/h) = 1. Every divisor is then a square class mod h, while
  (−1/h) = −1. No opposite pair exists. ✔
* F2–F4 are stated as limitations, with no overclaim.

## 4. Changes

* **R1 (recommended, labels).**
  * §0 R2a line and §8: "EVIDENCE (… one triple engine)" can become **CERTIFIED**, since my independent enumerator and
    projective collision test agree exactly. This covers the zero-collision results at 5410441 and 1378441.
  * §9: the 3361 level lists and the absence of a common level can likewise be CERTIFIED (two independent methods).
  * The panel incidence counts (≥1) stay single-engine apart from R1c's five primes. They are positive and checkable
    claims, so EVIDENCE is fine there.
* **W1 (wording, §9 first paragraph).** "For squarefree h the two signs suffice" is ambiguous. For composite squarefree
  h, the discriminant-zero values τ with τ² ≡ 1 (mod h) number 2^ω(h), not two. Presumably the intended meaning is that
  for squarefree h, h | (2a−σ)² ⟺ h | 2a−σ, so no lifting is needed. Say that, consistent with the preceding "not all
  CRT roots".
* **W2 (wording, §0).** The Result line still summarises only R1a–R1b. Add a clause for R2: "strict chord supply fails
  at two primes; critical-trace pairs at a common level are separated (e+f≥2d) and absent at 3361".
* **Optional.** State p ≡ 1 (mod 4) (as used) at the start of §9; it is currently only implicit through p ≡ 1 (8).

## 5. Not checked

* Primes beyond those listed.
* Any lower bound or prevalence for critical-level overlaps.
* Novelty of the parametrisation (3); no claim is made.
* External priority.
* Whether the "remaining large PC miss" description of 5410441 matches its source; I only confirmed the
  zero-collision result.

## 6. Triage

METHOD-CX / BARRIER-SCOPED (one FRONTIER §6 line at most): "strict transverse donor chords and same-level ±1 critical
trace pairs both fail at explicit primes; DIRECT §§8–9". No STATUS change.
