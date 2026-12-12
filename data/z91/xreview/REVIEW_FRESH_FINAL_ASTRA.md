# z91 FRESH final — Astra

**REJECT as written; NULL after correction.** Reviewed only `96f061cb2..368423daf` via `git diff`/`git show`. Line numbers in `notes/z91/FRESH.md` at tip.

- **71–76:** The displayed quotient using the original `x,y,z` equals **N**, not `N·gcd`. Write `g=gcd(x,y,z)`, `T=(a,b,c)=(x,y,z)/g`, `N(T)=p(1/a+1/b+1/c)=gN`. Lemma S(i)–(ii) hold by scaling; (iii) holds with this correction and `N(T)∈4ℕ`, inverse `T ↦ (N(T)/4)T`.
- **78–80:** Numerators are not solutions. At `p=13`, `(4,18,468)` and `(4,26,52)` both solve `4/13`, both have `g=2`, hence give distinct primitive triples at the **same** numerator 8. Replace the first two sentences by “ES(p) iff Spec(p) contains a multiple of 4.” Delete the blanket transport refutation: FRONTIER §4.2–3 screens particular uniform arguments, not all such laws. Divisor-closure observation OK.
- **§1 passes** with `v=(e+1)/4` (move into line 20 so the triple criterion explicitly constrains v) and line 54 read as **first clause only** (second uses `4C=d+1`). R1c sign, explicit positivity, nonuniqueness and unordered cutoff repaired; 31 omitted orientations agree with prior review `da98cc380`. R1b/R3 and scoped cone/4-specific nulls OK. Prior genus and mean overclaims removed.

Replayed all four exact script blobs in memory at the stated limits: R1a 36 primes/207 unordered solutions, R1c/R1d 28 primes each, R2 115 primes/zeros 409,577; all assertions pass. Spectrum JSON reproduced byte-for-byte (38 primes; minimum 8 at **both 17 and 241**, maximum 29 at 373). Same-engine replay only, not an independent spectrum census; retain EVIDENCE. No master promotion.
