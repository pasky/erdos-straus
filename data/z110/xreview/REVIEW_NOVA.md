# z110 NOVA — independent hostile review (Astra)

**ACCEPT at `59c8d5f70` for the scoped elementary results and finite OPC census (NULL/DATA).** Initial objections below are historical and repaired. This is not a new pointwise ES theorem, a claim of priority, or a proof that the screened approaches cannot work.

## Pins and scope

All listed pins descend from `8167c131bedec33dc57edb4fbf51cd66a8fa12a5`; reviewed cumulative diff, ancestry, scope and `diff --check`.

* `84b0eeef5a6025721226cec7d63d7cbc2bf7d8ec` — REVISE. `notes/z110/NOVA.md`, `scripts/z110_nova_{check,opc}.py`, `data/z110/nova/opc_{M_1e6,M_1e7,all_1e7}.txt` only.
* `044c705acaadd2cdde955835abc8bb0428cd71eb` — REVISE. Note-only delta. Corrects Type I notation and removes the implication `m ≍ L` from a congruence. A single prescribed class `m ≡ −p mod 4L` need not have large least representative. Distinguishes observation from implication about PC misses. Remaining objections were sent during research.
* `6815931de49620a45e81bbf033273d80c94c180f` — REVISE. Updated note and check script only. Replayed `check.py` (i.e. `scripts/z110_nova_check.py`) at 300. Correct replacement of the failed condition in Prop. 2 by positive pairs with `u | s+1, s | p+u`. For `4|u` the `a=1` inverse is `u=4d,w=c,v=(b+1)/c`; for `4|w` use `c=1,d=w/4`. Lemma A repaired including dyadic symbol.
* `dbd536336c12fd38e2ec9062e092bb7faa4511a9` — REVISE. Note and check-script delta; replayed at 300 including 1,214 case instances. Matrix positivity, RD parameters, negative-prime premise, sign vs coverage, narrowed classical cases, reciprocity sign, `R(L)` vs `R(k)`, census cutoff and F2/F4 corrections check. Census script and files unchanged. Two remaining statements require restriction, below.
* `1ef2dfc29688437fb3ae8b03deb73d185271ddf9` — ACCEPT. Note-only remedies checked against the exact preceding pin. Type II now explicit; the one-letter game requires using the letter exactly once; unrestricted norm claim removed; comparison references and cutoff clarified. No change in checked scripts/data.
* `d4dc2af83ccb81ee5d6f23d173b73139c2909981` — ACCEPT. Note-only clarifications cover all three reading conventions below (`Y>0`, Jacobi at odd `n` in F1, `m<p` attribution). The scripts and outputs are still exactly those reviewed. No live-only ideas are included in this verdict.
* `59c8d5f70b9d94c5e426d4bb0d7262d4c9890d5c` — ACCEPT. Only the §0 review line changed. The note, both scripts and three data files are otherwise identical to the accepted previous pin; cumulative changed paths and all seven author commits checked.

## Verification

**Same engine.** Extracted the first pinned scripts and outputs using `git archive`. Ran `uv run --offline --no-project python` on `scripts/z110_nova_check.py 300` (passes, 1,559 solutions, 571 strict C hits), and `scripts/z110_nova_opc.py N 999 mode` for M at `10⁵,10⁶,10⁷` and all at `10⁷`. All three checked-in files reproduce byte for byte. The check script only verifies what it asserts: in particular the five pentagon products, not all claimed equivalences. The OPC engine tests the full ratio set for `−1` as an exact existence check, not an independent engine. Truncation at `(p+4)/3` loses no Type II hit: after cancellation `m ≤ a+b ≤ ab+1 ≤ k+1`, `4k=p+m`.

**Independent census.** A separate bounded C++ enumeration, no lane code or inputs other than the stated definitions, trial-tested primality with primes through 3200. For every odd `m ≡ 3 mod 4` through 999 I formed the Jacobi table from explicit prime square sets and prime multiplicities of `m`. With `D(t)` the residues of ordinary divisors (enumerated by trial divisor pairs), I tested `r ∈ R(t)` by `D(t) ∩ rD(t) ≠ ∅`: canceling a gcd gives coprime divisors whose product divides `t`. I tested the kernel one residue at a time for `t=k/ℓ^v`; strictness via the sign of `k` modulo `m`. Searched `m<3p` up to 999 until a strict hit or exhaustion; also directly found the first `−1 ∈ R(k)` for every printed prime. This agrees on all totals and **every output record**, including the `None` entries and least windows. It checks the existential decisions, not every unprinted later hit.

| range | primes | OPC | strict OPC |
|---|---:|---:|---:|
| 𝔐 ≤ 10⁵ | 273 | 267 | 259 |
| 𝔐 ≤ 10⁶ | 2,370 | 2,353 | 2,282 |
| 𝔐 ≤ 10⁷ | 20,513 | 20,471 | 20,161 |
| all 1 mod 4 ≤ 10⁷ | 332,180 | 332,138 | 327,418 |

The 42 misses are the same in the last two rows. Their least Type II windows run from 11 to 63. No inference about untested larger `m` or `p`.

**Small counts.** Separately counted sorted solutions at every prime `5 ≤ p < 300` by factoring `(my−pk)(mz−pk)=(pk)²`, `m=4k−p`, requiring `k≤y≤z`. Found 1,109 Type I and 450 Type II, of which 219 Type II have square gcd. Independently counted 1,109 unordered-in-`u,v` pentagons using divisor pairs of `pw+1` in class `−1 mod w` for `1≤w≤p+2`. These checks do not prove any untested transfer.

## Mathematical audit of initial pins

* **Prop. 1.** The positive equations and types agree with `notes/z84/GEOM_LATTICE.md` Thm 1. The Type I inequality is essential: otherwise `a=d=1,c=(p−1)/4` gives the divisor `−1`. For Type II the next multiple really is next, since `0<(a+b)/c≤a+b<4ab`. Type I's `m` divides `4a²d+1`; conversely `m=4acd−p` and that divisibility give `m | c+pa` via `c(4a²d+1)−am`. At `p ≡ 1 mod 4` the Type I **scale** `d` (GEOM_LATTICE's `e`) has negative symbol by Thm 3(b), including even `d`. Neither `m` nor `(a+b)/c` must: at `p=1009`, `(a,b,c,d)=(1,344,23,11)` gives residues `3,15`. Type II constrains `4acd−1`, not `d` (`p=1009`, `a=3,c=d=1,b=92`).
* **Prop. 2 fails as written.** For `p=5,u=1,v=2,w=4`, `uvw=p+u+v` but `−5 mod 4 = 3` does not divide `5`. Also `w=1` occurs at `u=2,v=p+2`. The positive SL₂ matrix and five product relations themselves work: `t=vw−1`, `s=uw−1`, `ts=pw+1`; invert using `u=(s+1)/w`, `v=(t+1)/w`. Explain or remove the link to `c=d=1` of **either** type: Type I gives `4ab=p(a+b)+1`.
* **Prop. 3.** Correct for positive `n,c,f,b,d`, `b≤d`, `g≥0`, with the displayed parity. Invert by `b=(n−g)/2`, `d=(n+g)/2`, `f=n/c`; `c≤n<2n−1` for `n≥2` keeps `p+g²` nonsquare. Require `Y>0` and parity in the Pell converse. This is a parametrization, not generation from a prescribed prime.
* **Lemmas A–C.** Require `p∤m` in A for the coprimality (`p=5,m=15,k=5`). If `2|k`, `m ≡ −p mod 8` gives equal symbols also for `p ≡ 5 mod 8`. See `LONGSHOT_PIGEONHOLE.md` Lemmas 1.1–1.2; `DETERMINISTIC_EXISTENCE.md` Prop 3.4 has narrower hypotheses. B is cyclic group theory, not itself the capped relaxation nor a fixed-window criterion for full ES. C is valid: after reserving a negative prime, `−ℓ⁻¹` is positive, and lifting the ratio gives `ab|k`, `m|a+b` and the displayed positive identity. The other denominators are ≥`p>k`. Negative sign of `m` guarantees a negative factor, not kernel coverage. State both hypotheses even in §0. Kernel coverage is necessary for the **universal one-letter game with a symmetric non-hitting seed**, not all bit-restricted schemes; cf. `notes/z84/BUDGET_MULTI.md` Thm B(2). `L^{o(1)}` bounds the ratio count above; `3^{ω(L)}` is not a lower bound for distinct residues.
* **Covering examples fail.** At `p=457` the prescribed `m=15` has `k=118=2·59` with `4∤k`; the only negative prime is 59 and `R(2)={1,2,8}` misses `4∈ker J₁₅`. This prime passes `m=3`: the script's disjunction does not test the proposed allocation. At `m=11,p=373`, `k=96=2⁵·3` has `16|k` and `(11/p)=−1` but only 2 negative, and `|R(3)|=3<5`. Non-strict OPC need not have negative `(m/p)` (`p=13,m=3`).
* **§3.** The second-bit row drops a reciprocity sign: `p=29,m=15,k=11,m₁=3,m₂=5,c=5,t=2` has `m₁ ≡ c² mod k`, yet `(11/3)=−1`. At `p=53,m=35,k=22,m₁=5,m₂=7,c=7,t=2`, `(2/5)=−1` as well. Limit method assessments to the tested constructions. `Z62_PARITY.md` Lemma P0 is not a general impossibility result. `MARKOFF_ES.md` discusses a different RD condition (`n|λ`); a Pell menu result is not an all-orbit theorem. A composite star zero is not an ES failure. No priority claim warranted.
* **§§4–5.** Specify the stripped set `R(L)` rather than `R(k)` in the explanation of misses: `p=65521,m=11,k=16383=3·43·127` gives `R(k)` all units. F1 uses coprimality; F2 at 11 and 131 is vacuous (`m=8k−p ≡ 1 mod 4`); distinguish the numerator-uniform decoder from sign forcing. F3 makes no composite claim. F4: `1724209` has **both** windows 7 and 15, not only 7. The file prints the least. Triage NULL/DATA and no STATUS change are appropriate pending corrections.

## Follow-up objections at dbd536336

* The sentence after B still says ES at the fixed window needs `−1 ∈ R(k)`. Only **Type II** needs this. At `p=37,m=11,k=12`, `4/37=1/12+1/42+1/1036`, but the divisor residues `{1,2,3,4,6}` of 12 have no opposite pair mod 11.
* For the budget iff, exclude seeds already hitting or require exactly one use of the arbitrary negative letter. With `m=7,L=13`, `R(L)={±1}` already hits but misses `2,4`; `p=149,k=39,ℓ=3` realizes these parameters.
* Scope primitive norm claims: for `α=ζ₁₆+ζ₁₆⁻¹` with polynomial `X⁴−4X²+2`, the primitive element in the sense of coprime coefficients `1+α²` has norm `49`, with `7` not `±1 mod 16`. Do not infer the splitting law for unrestricted primitive full-form values. The P5 reference is z69, not z62. Limit OPC non-universality to the tested cutoff.

## Disposition at 1ef2dfc29

The repaired statements survive these objections. In the formal game the marked prime is a separate occurrence: as its allowed class varies, `−ℓ⁻¹` ranges over the entire kernel. This is the exact universal requirement for the specified decoder. It says nothing about necessity on one actual factorization. The `m=15` guarantee now requires `p≡1 (16)`, `p≡1 (3)`, `(p/5)=−1`; hence `4|k` and `2` is positive, leaving powers with exponents `−2,…,2` to cover the four-element kernel. The `m=7` version needs just `2|k`; `m=3` has trivial kernel. The remaining outside-𝔐 result is stated only as a finite census. I read the Pell converse for positive `Y`, the symbol at denominator 2 in F1 as Kronecker, and `DETERMINISTIC_EXISTENCE.md` Prop. 3.4 in its own range `m<p`; the elementary character argument itself does not need that last restriction. F1–F4 and §0 now have appropriate substantive scope.
