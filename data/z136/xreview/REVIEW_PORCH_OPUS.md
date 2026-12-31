# REVIEW_PORCH_OPUS — hostile cross-lab review of z136 PORCH §§0–2 at `48ff1204b`

Reviewer: Opus (Claude), the other lab from the Astra author. Object: `git show 48ff1204b:notes/z136/PORCH.md`, §§0–2 only (71 lines; the commit `fe0055107..48ff1204b` adds only this note to the lane; there are no lane scripts or data). Context read: HSUPPLY §§0,7,8 and LADDER §§0–6 at the same pin, plus a grep for earlier "funded root" claims (z134 VEER, z135 TOLL/WEDGE/OFFSET, FRONTIER §§6–7).

**Verdict: ACCEPT-WITH-FIXES (minor; form and scoping, no mathematical error found).** No CLAIMED proof of ES; no major flaw. Triage NULL is acceptable (see §5).

## 1. Line-by-line hand checks (all pass)

**Exit identity.** `R/(N(1+w))+R/(N(1+1/w))=R/N`, and `1/(pN)+R/N=(1+pR)/(pN)=4/p`. For `w=a/b`, `ab|N`, `R|a+b`, the term `Rb/(N(a+b))` is a unit fraction. Using `rs/M` (r≡s) or `r/s` (r≡−s) is correct, with B dividing `B(r)B(s)B(M)`. One root gives `w=r²/M`, with `B(w)|B(r)²B(M)|N²`. Converse: for each prime write `e=2·trunc(e/2)+d`, `d∈{0,±1}`. The exponent in `B(r)B(M)` is then `ceil(|e|/2)≤v(N)`, so the converse is correct.

**Seed.** `J=(p²+q)/4` is an integer (both terms are odd squares or 3 mod 4). `C=(p^i+1)/q` is an integer and is ≡2 mod 4. `1+p²C+p^i=C(p²+q)=4CJ` ✓. Existence: `q≡3 (4)` with `(q/p)=−1` is a progression mod 4p (Dirichlet). `(p/q)=(q/p)=−1` since p≡1 (4). Euler gives `p^{(q−1)/2}≡−1`, and `(q−1)/2` is odd, so every odd multiple works ✓. `Cq≡1 mod p`, so `(C/p)=(q/p)=−1` ✓.

**Pivot step (k≥3).** Dividing the invariant by `As` (using `AB=C`) gives `mBJt−s=p²(Bt²+p^{k−2})/(As)`. Integrality holds because the two denominators `p²` and `As` are coprime. h is prime to p because `p∤Bt` (and `p∤C`). The gcd argument (`d|h, d|BtJ ⇒ d|s`) is correct. The new invariant `Bt²+p²Ah²+p^{k−2}=Ah(s+p²h)=mCJth` ✓, and the new gcds `(Bt,Ah)=1`, `(th,J)=1` ✓. I checked against HSUPPLY §7: this equals `u₁↦(u₂+u₃)²/u₁=p⁴Ah²`, then dividing by p² and swapping ✓.

**Last step (k=1).** `u=(pBt²+1)/(As)` ✓. `mCJut=Au(s+pu)=1+p(Au²+Bt²)` ✓. The final shares are `(1,pAu²,pBt²)`, i.e. `4/p=1/(pN)+Au²/N+Bt²/N`. This is a doubled word, not integral, consistent with §2. `R≡3 (4)` follows from `pR≡−1 (4)`. `gcd(N,R)=1` follows from `4N−pR=1`, so the root congruence `(u/t)²≡−B/A` uses genuine units. `B(r)B(M)=utC|CJut` ✓.

**Growth.** `h≥(mBJ−1)t/p²` when `s≤t`. Since `4BJ−1≥p²+q−1>p²`, we get h>t, and `s<t` propagates by induction. The ratio is `≥1+(q−1)/p²` ✓. `u>(p²+q−1)t/p>pt` ✓. The first pivot gives `t=C+p^{i−2}>1` ✓. Overrun: `B(w)=Cu²t²` against `N=CJut`, with excess ut since `(ut,J)=1` ✓.

**Fields.** The discriminant of `pAx²−4CJxy+pBy²` is `4C(4CJ²−p²)`. A prime ℓ|C dividing `4CJ²−p²` would divide p, so `v_ℓ(Δ)=v_ℓ(C)`; at 2, `4CJ²−p²` is odd ✓. Siegel: for i divisible by 3 in the progression (take `i=3·((q−1)/2)·odd`), a finite set of squarefree parts would give infinitely many integral points on `x³+1=qDy²`. That curve has genus 1 (x³+1 is separable) ✓. Infinitely many squarefree parts must involve infinitely many primes ✓. Finitely many fields would give finitely many odd-valuation primes ✓. Δ is never a square: C is a nonsquare mod p, so some prime has odd `v(C)=v(Δ)` ✓. The text is garbled here; see fix 2.

**§2 ceiling.** With `V>U`, `N=GUV`, `R|U+V`, we get `R|4GU²+1`. From `pR=4GUV−1<2pV`, `2GU<p+1/(2V)`, so `2GU≤p` and `4GU²≤p²/G`. Hence `R≤p²+1` ✓. `U=V` would force `R|2` ✓. In (1), `R>u²>p²t²≥4p²` ✓.

**HSUPPLY §7 interface.** The seed shares are `(1,p²C,p^i)/(4CJ)`, the denominators `pCJ, J/p, CJ/p^{i−1}` are in `ℤ[1/p]` and not integral, `h=0`, and the exponents are `(0,2,i)`. This is the "one zero exponent, r≥2" case: `K=1+p²C+p^i>p(C+2)` ✓, with `4|m` and `p∤m` ✓. The reading "no pivot word reaches any integral triple" is correct, and the scope caveat (a new splitting outside the orbit is not forbidden) is correct.

**Screens.** F1: at `p=n²` reciprocity with `R≡3 (4)` gives `(ℓ/R)=(−R/ℓ)=(n^{−2}/ℓ)=1`, and at 2 `R≡−1 (8)` ✓. A funded M needs `(M/R)=−1` ✓. F2: for m=8 and q=7, `131≡5`, `241≡3 mod 7`, cubes ≡−1 ✓, and `(p²+7)/8` is an integer.

## 2. Independent replay (one `uv` process, `ulimit -v 1e6`, `timeout 45`, scratch `mktemp -d`)

I wrote my own Python implementation of the recurrence. It asserts at every grade:
- the invariant, `{A,B}={1,C}`, all three gcd conditions and `p∤st`;
- both integrality forms of h and u;
- `h>t`, `u>pt`, `t>1`;
- `mN=pR+1`, `(A u²+B t²)≡0 mod R`, `gcd(N,R)=1`.

Cases, all passing:

| case | i | R |
|---|---|---|
| p=17, q=7 | 3 | 110021720383 (C=702, J=74, u=12519, t=719) |
| p=17, q=7 | 9 | 64 digits |
| p=17, **q=3** | 3 | 1323661249927 |
| p=17, **q=3** | 5 | — |
| p=2521, q=11 | 5 | 71 digits |
| m=8 at 131, q=7 | 3 | 569376010034345256469 (R≡5 mod 8) |
| m=8 at 241, q=7 | 3 | 464625237122270699029919 (R≡7 mod 8) |

Two further checks:
- **Payment search at p=17.** For (q,i)=(7,3) and (3,3) I enumerated every coprime pair U,V of unitary-split divisors of N (fully factored) and found **no** pair with `R|U+V`. This agrees with §2.
- **F2.** I brute-forced the smallest denominator in `(p/8,3p/8]` with an exact two-term test. 8/131 and 8/241 have **no** positive three-term representation. As a sanity check, 4/131 has 32 and 4/17 has 4.

## 3. Critique and challenges

1. **The q≥7 hypothesis is spurious.** "J>p²/4", "R≥p^{i−1}", the growth claim "for q≥7" and §2 "For q≥7 no payment works" all hold for every admissible q, including q=3 (p≡5 mod 12). I verified q=3 at p=17. As written, it suggests a hidden dependence that does not exist.
2. **Relation to earlier supply is under-stated.** LADDER §6 already lets one funded Y root climb (Pell, fixed M, S, d), but it **assumes** a seed. Its only example is at 2521 (R=71, r=4 integral, so not "both sides >1"). PORCH supplies such a seed at every p≡1 (4). Two points need saying:
   - The PORCH family itself fixes J but **not** M (`M∈{C,1/C}` changes with i). Feeding one PORCH seed into LADDER §6 gives fixed M as well.
   - TOLL §1 says "we can arrange many individually funded roots on the sign-forced shifts". The note should say in one sentence why that is not the same thing ("actual valuations" versus sign/residue-level funding), so a reader does not see a priority clash. "First" should not appear in any export line without this sentence. The note itself correctly says "No priority claim".
3. **Second-root sentence (§2).** "B(s)|J forces R≤(A+B)J²" is the LADDER §6 bound and should cite it. It is stated only as a necessary condition, but in this family it is **violated**:
   - `R≥C t²` with `t≥C+p^{i−2}`, so for every i≥5 we have `t>J√(1+1/C)`;
   - at i=3 it holds whenever C>p²/4 (q<4p);
   - replay: `(A+B)J²=3.8e6` against `R=1.1e11` at p=17.
   So a second root with the same M on the displayed budget is outright impossible. Say so, or say explicitly that no exclusion is claimed.
4. **Prime class.** The Exit is stated at p≡1 (4), while VEER/LADDER state the Y exit at p≡1 (8). p≡5 (8) is classically paid anyway. This is harmless, but should be one clause, so the "every p" headline is not read as covering a hard case it does not need to.
5. **Weak bound.** `R≥p^{i−1}` is much weaker than `R>p²t²` and `R≥Ct²`, which grow far faster. Optional.
6. **Doubled word.** This is correctly not called a payment. The overrun ut is exactly the second copy that is missing, and that is the real content of the scope line. Good.

## 4. Required fixes by location

- **§1 Theorem and growth paragraph, §2 first sentence.** Drop "We may require q≥7 / for q≥7", or state that it is cosmetic. (Required.)
- **§1 "Many fields".** Replace the garbled parenthetical with: "Each Δ is a nonsquare, since C is a nonsquare mod p and v_ℓ(Δ)=v_ℓ(C) for ℓ|C". (Required.)
- **§2 second-root sentence.** Cite LADDER §6, and either state the exclusion (i≥5, or i=3 with C>p²/4) or state that none is claimed. (Required.)
- **§0 Result or §1 proof opening.** Add the relation to LADDER §6 (seed assumed there, 2521 only, integral r; PORCH fixes J, not M; combining the two fixes M). Add the TOLL §1 distinction. (Required before any "first supply" wording reaches WAVES.)
- **Exit.** Note p≡5 (8) is classically paid; the substantive range is p≡1 (8). (Optional.)
- **§0 Review line.** Point to this report. (Required.)

## 5. Triage

NULL is acceptable: this is pointwise supply for a method, not a payment or record. The orchestrator might add one clause to FRONTIER §7 "Which root supply?" / VEER bullet: "one actually funded Y root (doubled word) is supplied at every p≡1 (4), PROVED rel. Dirichlet; the missing step is the second copy". FRONTIER currently asks "Can one force even one funded dependence?", and a reader could otherwise think even single roots are unsupplied. A dependence/pair is **not** supplied, so the scope must stay. No STATUS change.

## 6. Coverage and what was not checked

- **Checked:** every displayed identity, divisibility, gcd and inequality of §§0–2 by hand; the HSUPPLY §7 case match (interface and the r≥2 case only); the F1/F2 arithmetic; the numerical replays above.
- **Not checked:**
  - a re-audit of the full HSUPPLY §7 proof, or of the LADDER §§1,6 proofs beyond the quoted interfaces;
  - Siegel beyond the genus/separability check;
  - any literature priority search;
  - any payment search beyond p=17 at i=3;
  - F3–4 beyond confirming that 409, 2521 and 3361 are ≡1 (4);
  - any later supplement to PORCH (out of scope at this pin).
