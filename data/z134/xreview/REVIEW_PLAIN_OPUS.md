# Hostile cross-lab review: z134 PLAIN (`notes/z134/PLAIN.md` at 632e994d8)

Reviewer: Claude Opus (side agent z134-rplain). Author: Astra. Range: 2585d112f..632e994d8 (three commits; only `notes/z134/PLAIN.md` changes, no scripts or data).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. All the fixes below are about form, scope or framing. No CLAIMED proof. The note does not claim ES; every constructed prime is soluble by design, through the ★ plant at `f`.

**Triage: BARRIER-SCOPED. I agree with the author's class.** It should become one FRONTIER §6 line, **merged** with the z133 LOOP §6 empty-slot/lift line, which has the same root cause (see S1). The §5 Proposition is NULL/DATA and goes to the WAVES line only. STATUS delta: none (agreed).

## 1. Coverage

**Hand-checked line by line:**
* **§1:**
  * the derivation of (1) to (3) and the converse;
  * the sign argument, including composite F;
  * the Type I exclusion;
  * the small-slot bound `min ≤ (p+3)/6`, which needs `4x−p≥3` from `p≡1 mod 4`;
  * the Lemma, all three cases: `d+jF | (d−j)²`, `j>d` impossible, `0<j<d` ⇒ (4), and `j=d` ⇔ `4d|A`;
  * the sharpness example: `(F,840d)=1` for `d≡2 mod 420`, `d+F=(d−1)²`, `(d/F)=1`, and `(d,A)|2`.
* **§3:**
  * the divisor-class lemma for `a|m`;
  * the character coset count `≥φ(M)/4`;
  * that the bit-one r is `≡−1 mod M` and is a unit;
  * the bound `J^{ω(M)+2}(2τ+1)=T^{.1+o(1)}` on the `h^i=c` solution count, and `T^{2/3+o(1)}` at prime d (kernel `≤2i` on `Z/2×Z/(d−1)`);
  * the CRT plant: valuations at `q≤B₀`, `ℓ∥N_d`, no cross-carry ℓ, and `f∤1−4d`;
  * the sign bookkeeping: exactly one negative planted prime, so `(Q_d/p)=−1`;
  * the enumeration of `L≡−1 mod M` (exactly `2^b`);
  * the gcd claim `(A,B)=(A,d)`;
  * the `s`, `s′` parameter computation showing `4d∤A,B` when `G=d`.
* **§4:**
  * Bin and Bonferroni bookkeeping:
    * support exponent `100·(2K+6)/(100000K) ≤ .008`;
    * the error `(2e(K+1)/n_i)^{n_i}` against `P_i≥e^{−4(K+1)}`;
    * the telescoping lower bound, which is pointwise valid since `U_i ≥ I_i ≥ 0` and `U_i−I_i ≤ U_i−L_i`.
  * The main-term identity in bound 2: `(1−K/(q−1))(1−1/q) = 1−(K+1)/q` exactly, so the bound `≪ K N/u` follows with an absolute constant.
  * The dyadic proof of (7) (`log X/log z = 100000K`).
  * The orientation step `u ≤ √Q_d ≤ X^{.51}`.
  * Class count `2(J+1)τ(m)`.
  * Loss `≪ K³T^{−1/2+o(1)} → 0` for `K≤T^{1/7}` (`θ<1/6`; `θ<1/3` squarefree, `K³T^{−1}`).
  * Item 1: a negative label needs a prime above B₀.
  * Item 3: positive classes ⇒ lifts, by the mod 4 argument; negated classes need `i≡2 mod 4` ⇒ both slots `>3p/8`, which contradicts the slot bound.
  * Distinct p-slots and p-free slots via slopes `(1+1/F)/4`.
  * Item 4.
* **§5:**
  * Proposition: `(d/F)=1`; d=1,2,3 pay when active; at d=4 with `p≡−1 mod 5`, `3·5^{-1}≡7 mod 8`; at d=6, the classes `{19,23} mod 24` and `19·5^{-1}≡23`.
  * The inequality chain `M^.9/3≤φ(M)`: the product over 2, 3, 5 is about .374.
  * `τ(m)≤4m^.25`: the maxima are 1.755, 1.342, 1.229, 1.098 and 1.053, with product about 3.35 < 4.
  * `s^{3.25}b²≤c^5`, with c about 20.6 and `c^5` about `3.72·10^6 < 2^22`.
  * Dickson admissibility: units at W through the exact valuations and the determinant bound, and at `f` through `|b−aR_*|<f`. All forms are nonproportional because `k≡3 mod 4`.
  * The ★ plant at `R_*` (identity checked).
  * The face exclusion (8): the three remainders `k/N`, positive Jacobi symbols of all divisors mod k, and the two-term criterion `k|a+b`, `ab|N` ⇒ `(ab/k)=(−1/k)=−1`.

**Replayed** (all in `mktemp -d` scratch, `ulimit -v ≤800000`, timeout ≤45 s, one process each):
1. **The author's §5 script.** Output `4211 [1, 2, 3, 6]`, in 1 s. This is the same engine as the author's.
2. **Independent exact engine for the bit-zero choice.** For every `d≤2·10^5` I enumerated `r mod M=4R_d` directly, with `r≡3 mod 4`, Jacobi `(d/r)=1` and `ar≢−1` for all `a|4d+1`. It does not use the `|A|` or `φ` reduction. The only failures are `[1, 2, 3, 6]`. Together with the note's analytic reduction (`s³b²<2^22`), this covers the claim through two routes. My engine covers `d≤2·10^5` exactly; the residual range up to about `4.2·10^6` (s=1) is covered only by the author's script.
3. **§1 sharpness instance.** With `d=422`, `p=1930642561` (≡1 mod 840, `4pd≡−1 mod F`): A,B<p, sign −1, a miss at d, and the `j=1` lift pays. The actual triple `4/p=1/x+1/(pA)+1/(p(B+p))` was verified in exact rationals. Among `j<5000`, only `j=1` pays.
4. **§5 Proposition on actual primes.** I took all 765 primes `<3·10^5` in the six Mordell classes and every `d≤6`. The implications "1,2,3 active ⇒ pay", "4 active ⇒ pay at p≡4 mod 5" and "6 active ⇒ pay at p≡1 mod 5" had 0 failures. No hit had sign +1 (§1 sign claim). 44 primes have no payment at any d≤6, so the hypothesis is not vacuous.
5. **§3 toy at the Dickson level.** Parameters: `d=12` (`M=24`), `b=2`, `J=1`, `h=13` (chosen by hand from (6)), with planted primes above 1000 and p of 27 digits. I searched the progression for p and `Q_12=N/C` both prime, then brute-forced every divisor pair of `N_12`. I ran it twice:
   * `G=6`, `r=23`;
   * `G=12`, `r=95`.

   Both runs gave:
   * exactly 8 = `2^{b+J}` negative pairs;
   * exactly 4 = `2^b` hits, all with sign −1 and exact gcd G (6, respectively 12), none with `4d|A` or `4d|B`;
   * negative residues `{23, 11} = {r, rh}` mod 24 (J+1 classes);
   * min A over negative pairs 342 (resp. 360), above `d²=144`;
   * no paying lift `j≤2000` in either orientation;
   * `(Q/p)=−1`.

**Not checked:**
* The sieve was never exercised numerically: toy 5 replaces it with a prime Q, so only the algebra of §§3–4 was tested.
* I did not re-derive the Bombieri–Vinogradov or Cauchy step beyond checking that it matches z132 FORCE §4.2, which was reviewed earlier.
* The precedent and "Distinctions" claims in §2 and §5: I only checked that the cited files and sections exist (CRUX §1, LOOP §6, FORCE §4.2, REMDESC §22.1–4, SEVENTEEN §19, MIRROR §18, WILD §§1,6–9, CONTRARY §§5–7, Z62_INVERSE Lemma 2 / Cor. 3, Z59_MSPF §3.6). I read LOOP §6 and FORCE §4.2 in full; the others were not read for content.
* The §6 screen table (semantic only).
* No Lean.

## 2. Substance: challenges and verdicts

* **S1 (where the barrier actually lives; overlap).** The "no positive lift" statement (item 3) is just the §1 Lemma combined with `A,B>(d−1)(d−2)/4`. The Lemma holds **at every prime `p≡1 mod 4`**, for every negative miss with `(d−1)(d−2)/4 < A,B < p`, with no construction: `4d|A` would already be a hit.
  * **What §§2–4 add:** exact count, gcd and switch programming that coexist with an unbounded supply of signs. They do not add a stronger lift barrier.
  * **Overlap:** z133 LOOP §6 already shows slots with no payment "even allowing the other endpoint to move arbitrarily", from the same fact that the slot test fixes the partner mod p.
  * **Recommendation:** merge into one FRONTIER §6 line ("lifts/representatives of signed pairs: the slot class forces the partner mod p and size kills every lift except `j=d`; z133 LOOP §6, z134 PLAIN §1").
* **S2 (fixed T before p).** The note correctly says, in §6 and Scope, that T and the data precede p, so `T=p^δ` is not covered. This is the decisive limitation of §§2–4 as an obstruction and is properly stated. The constructed primes all carry a planted ★ at carry `(f+1)/4>2T`, outside S, so this does not conflict with "exactly `ε2^b`" on S. Correct.
* **S3 (exactness of item 2).** "Exactly `2^b`" requires that every Type II triple of carry d corresponds to an F with `F|N_d` and `F≡−1 mod M`, including triples with `p|A`, and that `A≠B`. The first holds by §1. The second holds because `(Q_d/p)=−1` rules out `N_d` being a square. Both are fine, but the second is implicit; see fix 5.
* **S4 (§4 sieve).** The parameters are consistent and the argument closes. Bound 2 is an integer upper-bound sieve modulo `Wu` with `u≤X^{.51}`, moduli up to `X^{.52+}`, error `X^{.01+o(1)}` against a main term `≥X^{.49−o(1)}`. That is fine. The union bound over u, followed by (7), gives the loss with absolute constants, as claimed.
* **S5 (§5 Proposition).**
  * Correct, elementary, and essentially a repackaging of the C∈{1,2,3,6} genus facts (Z59_MSPF §3.6, Z62_INVERSE) plus the forced factor 5 at d=4/6. The note claims no priority, which is appropriate.
  * Its hypothesis is stronger than needed: only `p≡1 mod 4` and `p≡±1 mod 5` are used. Optional fix: state this, or list the six classes explicitly.
  * Sharpness is correctly labelled CONDITIONAL (Dickson for affine forms). The small-d input is now replayed through two routes (§1, items 1 and 2).
* **S6 (falsifiers).** F1–F4 are handled appropriately. Nothing is claimed at composite zeros, at 409, 2521 or 3361, or for the numerator-8 cases.

## 3. Required fixes (form and scope; none changes a theorem)

1. **§0 Result, first sentence.** "switch all positive Type II solutions on or off" is ambiguous ("positive" could be read as the sign). Say instead: "make the set of Type II solutions of carry d either empty or of size exactly `2^{b_d}`, independently for each `d∈S`". Also say that carries outside S, and the planted ★, are not controlled.
2. **§0, and §2 item 3: which labels are negated or inverted.** The sign and inversion are taken on the **F-classes** (`F=4A−1`) mod p. Negating the A-class (`A*≡−A mod p`) is a different family and is **not** covered. State this explicitly. Optionally add that Type I is excluded trivially, since `p∤F*`.
3. **§0 framing.** State the generic form of the §1 Lemma (any prime, any negative miss with `(d−1)(d−2)/4<A,B<p`) as the barrier itself, and present §§2–4 as coexistence and exact programming. Otherwise the result reads as if the sieve were needed for the lift barrier (S1).
4. **Notation overloading.** The following symbols are reused and should be renamed:
   * `A`: a label, and the residue set in the §5 check;
   * `b`: `b_d`, and the "temporary" b in `d=sb²`;
   * `C`: the planted product, the ★ C, and `C_star`;
   * `r`: the residue class, and the squarefree sieve modulus in §4;
   * `u`: the rough divisor, and the ★ u in §§3 and 5;
   * `B`: a label, and `B₀`.
5. **§3 and §4, item 2 (exactly).** Add one line: `A≠B`, since `N_d` is not a square (`(Q_d/p)=−1`), so unordered pairs biject with triples.
6. **§5 Sharpness.** Clarify that "program as in §2" means bit **zero** is impossible exactly at 1, 2, 3 and 6. Bit one is available at every d, including these, and needs no check. The sharpness uses bit zero everywhere else.
7. **§0 Review line.** Update it to point to this file. Record replay coverage: the author's script was replayed, and an independent exact engine covers `d≤2·10^5`.

## 4. Proposed placement

* **FRONTIER §6:** one line, merged with z133 LOOP §6 (lifts of signed pairs and empty slots), scope "fixed carries chosen before p; positive and sign or inverse F-class lifts".
* **WAVES:** one line, mentioning the U−4 prefix proposition (PROVED, elementary) and its Dickson sharpness (CONDITIONAL).
* **STATUS:** none.
