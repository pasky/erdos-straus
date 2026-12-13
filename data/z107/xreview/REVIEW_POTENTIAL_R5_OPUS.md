# Cross-lab hostile review R5 (Claude Opus): z107 `notes/z107/POTENTIAL.md` §12 and fixes, cf4dcefd0..3ae85c546

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Range:**
- `009f39910`: the scope fixes requested in R4;
- `3ae85c546`: §12, the joint sign obstruction for bounded odd charge parts.

The range changes the note only.

**Limits:** STOP was absent at the start and the end. This was a time-boxed logic and range audit; there is nothing to replay.

## 0. Verdict

**ACCEPT, as PROVED relative to the §9 inputs with C-dependent constants. I found no mathematical error and no circularity. One
citation item is required; scope is otherwise strict.**

**R4 fixes (009f39910).** Both are applied accurately.
- O1: the §0 "Fourth attack" label now lists Page/Siegel, Mertens, the divisor bound and Bonferroni, with Vaughan used only for the
  solubility control.
- O2: the first property now reads `p≡1 mod lcm(L,840)`, and notes that 21841 (`ν₂(p−1)=4`) lies outside the thin set.

**Required (C1, citation hash).** The §0 Review line cites `dbe3bbd95:data/z107/xreview/REVIEW_POTENTIAL_R4_OPUS.md`. I amended that
commit to **`ec3d3d860`** (wording of O2 only) before it was handed over. Cite the hash actually integrated on the campaign branch, so
the reference does not point at a dangling local commit.

## 1. Joint obstruction for bounded odd parts: logic

**Reduction.**
- p-valuations of all generators are in {−1, 0, 1}, because `p²` never divides a 2/p denominator.
- Excluding (i) positive-sign charges of nonzero p-valuation and (ii) negative-sign charges of zero p-valuation when `h∤p−1` therefore
  suffices.
- The reason: (M) needs net p-valuation 0 (`p∤Y`), so there is an even number of p-valued factors, all negative. Together with the
  positive p-free factors and the negative primary `pQ`, the total sign is `+`, a contradiction.

The quantifiers are as stated:
- unbounded products, number of factors and primary sizes;
- the bound C applies to each **assisting generator's** odd numerator and denominator;
- the thin set depends on C.

✔

**Small levels (`h≤z`) at positive phase.**
- With `p≡1 mod M` and M containing `q^{30t}` for `q≤K_C t`, the q-parts of `pA−B` and `A−B` agree, since
  `ν_q(A−B)≤log₃(C2^t)<30t`. Similarly `Up+V` agrees with `U+V`.
- The forbidden classes at the sieve primes are O_C(t) per prime, so `V≥exp(−O_C(t log t))` once `K_C` is large.
- So `h|pA−B` forces `h|A−B`, hence `h|(p−1)A`. Since A is a unit at h (the charge is ±1 mod h), `h|p−1`. ✔

**Large levels at positive phase.**
- The §10 congruences become `h|BQ+A` and `h|Aa+B`.
- For `h>X^.7`: `Q+h | 2rA²+(k+B)²`. Re-derived from `2rh²≡−1` and `(k+B)h≡A` mod `Q+h`.
- The counts carry over with `S=max(A,B)≤C·2^t`. ✔

**High 2-valuation p-charges (`i>t`).**
- The residue table for the two factors of `pA+B` modulo E (E=A or E=B) is right.
- The use of `m=gcd(F,M)` avoids any lifting to depth T.
- The lower cutoffs (`n≫_C E` in the p-independent case, `n≫_C L²/E` otherwise) mirror §11.
- The tail uses the same short-factor and `E+j | kE²+c` argument. ✔

**p-free negative charges.**
- Odd-over-odd ratios, and `E≤4C`, can be negative only at bounded h. Bounded odd h has all its primes `≤K_C t`, so h divides M and
  `h|p−1`.
- For larger E, `j≡−c mod E` is impossible (a proper divisor of `E+c` is `≤(E+c)/3<E−c`).
- `p≡1 mod E` for `i≤t+1`, because `R≤C` has its primes in M. Beyond that, the `≫L²` argument with p fixed mod `2^i` applies.
- The formula `K=2Ecu−p(E+c)` holds for any u, including `p|u`. So pairs of two p-multiples (p-free ratio) are covered, with `e≤2`. ✔

**One-slot generators.** The `E/p` case (`E−p | b+2^{i−1}c`, polynomially many integers, `X^{o(1)}` choices) and the `p|z₀` case (bounded,
or `E−1|Up+V`, forced bounded for `i≤t` by the second sieve line, (9) for `t<i≤T`, crude beyond) are structurally sound. As in R4,
I checked dominant terms and ranges, not every constant.

## 2. Circularity and ranges

* **No circularity.** §12 reuses §§8–11 with modified constants and only the §8 sign argument. Nothing in §§9–11 depends on §12.
* **Delicate ranges, all consistent:**
  - `max(ν₂)≤t` in the sieve classes, matched by the absence arguments for `i>t`;
  - `C₀=10(C+1)²`, which covers the `Up+V` coefficients arising from bounded `b,c`;
  - X sufficiently large in terms of C;
  - `K_C` at least ten times the implied class-count constant.
* **Scope is strict:**
  - only §8(2) is extended (no §8(1) output claim);
  - no arbitrary exponents at a fixed odd prime within one generator;
  - the result is local to positive-phase primary levels;
  - no forcing of chains, words or ES.

**Triage.** METHOD-CX, STATUS delta none: agree.
