# Hostile cross-lab review: z85 `notes/z85/CROSS.md` + `scripts/z85_cross.py` (Opus, at ac19ffd9f)

Reviewer: Claude Opus (author lab: Astra/GPT). Role: reviewer only. Nothing in the repository edited except this file.

## Verdict
**ACCEPT-WITH-FIXES (minor, text only).** Theorems A and B are correct as stated and their scopes are honest. I found
no mathematical gap in either general proof, in the periodic transfer, or in the checker. All corrections below are about
wording and documentation. None affects a claim. Label PROVED (A elementary rel. Lean-checked `Proth15.lean` class
triples; B computer-assisted rel. the named positive rules) is warranted. This is a **thin-family** result: it is not ES and
not ES for any infinite set of primes. Triage HEADLINE (thin families) is fine. The §0 STATUS delta is accurate.

## Rigor: what I checked by hand
**Theorem A.**
* Orders of 4 are 3, 5, 5, 3 and 10 mod 7, 31, 11, 9 and 41. So `4^m≡16` at those odd parts when `m≡2 mod 15`, and at
  41 only when t is even.
* Each residue in the table recomputed by hand: 3,5 mod 7; 0,30 mod 31; 24 mod 31 with 1 mod 8 (=241 mod 248); 0,8 mod 11;
  7 mod 9 with 2 mod 11 (=79 mod 99); 27 mod 41 with 1 mod 4 (=109 mod 164).
* Ladder exhaustiveness: if rows 1–4 fail, then `s≡0,18 mod 30`.
* Each class is a Lean `cls_*` (∀k) theorem or a scaling of ES(31) or ES(11). There is no `sorry` or `native_decide` in
  `Proth15.lean`.
* Moving case:
  * `v≥2` gives `r∈{2^v,5·2^v}`, `r≥4` and `r≡2 mod 3`.
  * `15·2^v | s` gives `3r|s` with odd quotient. `2^v|t` gives `3r | 15t = m−2`.
  * Hence `A=Φ₆(2^r)` divides `2^s+1` and `4^(m−2)−1`.
  * `A≡6 mod 7` and `A≡1 mod 8`. With `n≡1 mod 8`, this gives `V≡−n mod 56`.
  * Identity: `56AD = A(n+V) = (A+1)n+14`, which is exactly `4/n = 1/(ADn)+1/(14D)+1/(14AD)`.
* Omission set: v₂(s)=1 with t even goes to row six, and v≤v₂(t) goes to the moving case. This leaves exactly
  `30|s, v₂(s)>v₂(t)`. For `t=2^b` that is exactly the positive multiples of `30·2^b=2(m−2)`. For `m=2+15st′`,
  v₂(t)≥v₂(s), so there is no omission.
* `wedge()` is a complete finite check. Residues depend only on `t mod 2` and `s mod 60`. The dyadic conditions only
  get easier as s grows.

**Theorem B, X row.**
* Since `e` is odd and `e|m`, `2m/(re)` is the odd part of `m/e`.
* `∏_{d|e}Φ_{2d}(X) = X^e+1`, and `X^e+1 | 4^m+1`.
* `x₀ = 2^(s₀−2)(4^m+1)` is correct.
* D and E use disjoint subsets of divisors of e. A key outside divs(e) raises KeyError in the checker. So D and E divide
  `x₀`, and `|b|≤s₀−2` handles the power of 2.
* Transfer. Requiring both `2H|s−s₀` and `2^(v₂(m)+2)|s−s₀` gives `2re | s−s₀`. Hence `X^e+1 | 2^(s−s₀)−1`. Also
  `4(x−x₀) = (4^m−1)2^(s₀)(2^(s−s₀)−1)`, so D and E divide x.
* Triple: `x, Lnx/D, Lnx/E`, with `L=(D+E)/f`, from `4/n − 1/x = f/(nx)`.
* The orbit `{2^k mod h : k≥1}` is enumerated completely, and is purely periodic since 4∤h.
* `Φ_{2d}(2^r) mod f` depends only on `r mod h`. The Möbius-free division by earlier factors is exact, because the
  previous product is asserted invertible: `pow(…,-1,f)` raises otherwise.

**Theorem B, fixed rows.**
* `2^(s+2m)(4^P−1)≡0 mod M` gives constancy of `n mod M` on `m≡j mod P`, `m≥` the least representative ≥31.
* `v₂(M)≤s₀` together with `2^(2P)≡1` on `odd(M)` and `2P|2H|s−s₀` gives equal residues at s.
* II: `B=(n+c)/(4ad)` equals `(bn+a)/f`, and with it `aBd, abdn, Bbdn` is an identity under only
  `4ab|f+1, f|bn+a`. I verified this directly.
* K: `x mod M/4` determines `d|x`. When `b=1` it determines `x/d mod f`, since `d·f | M/4`.
* W: the residue mod 8A determines v mod 8 and all the 2-adic tests. The size bound is monotone in m and s. The W
  conditions force Jacobi `(A/n)=−1`, since `gcd(A,n)|u` and `gcd(A,u)=1`. So no square lies in a W class.
* M: a residue mod 840 outside the unit squares also covers non-units, by scaling ES(3), ES(5) and ES(7).

**Coverage (`z80_proth_check.coverage`).** The sieve on `gcd(55440,H)` plus the CRT split tree is sound:
* a node is closed only when some compatible row has `P|b`;
* splitting is by a prime factor of `P/gcd(P,b)`, asserted to divide H;
* every leaf must close, or the assertion fails.

m≤30 is cited to `PROTH_CORE` Thm 3/13 (all s≥0). That is a correct citation.

## Replay
* The command as documented, run from the repo root:
  `ulimit -v 1500000; timeout 60 uv run --offline --no-project python -B scripts/z85_cross.py`.
* It finished in ~0.2 s with assertions on. All nine rows passed, and the row counts and H match the note's table.

## Independent check (no shared code)
`/tmp/xrev/e2e.py` (gmpy2) builds the **actual** n and **actual** triples. For D it uses its own brute-force ES(q). For X it
computes `Φ_{2d}` by Möbius over ℤ, not mod f. Then it verifies `4xyz=n(xy+yz+zx)`.
* **Every** matching row was checked, not just the first, at:
  * the two smallest representatives ≥31 of every row, in all nine files, so every row was exercised;
  * all m in 31..599;
  * 300 random m below 2·10⁵.
* X rows: additionally at `m=e·{1,3,5}·2^k` with `2m≤3·10⁷`. This covers many orbit keys `r mod h`, not all for h=17 or 19.
* W rows: I computed Jacobi `(A,n)=−1` directly, and checked the explicit `ADn,uD,AuD` triple whenever `4|tv−1`.
* For H=27720 (s₀=6,9,12,16) I also used the genuinely shifted exponent `s=s₀+2Hk`: ~550 values of m, with large n of
  ~55k bits.
* Also the **actual perfect squares** `s=2m+2`, `m=(s₀−2)/2+Hk`, k=1..3, for s₀=6,12,16.
* Result: no failures. Row tallies are in `/tmp/xrev/out_*.txt`: e.g. s₀=14 checked 1089 (m,s), with K 1197, X 45 and
  W 568 row-hits.

`/tmp/xrev/parta.py` covers Theorem A for t<70 and s<500 using the Lean `cls_*` triples and the moving triple. Results:
* 34090 class hits, 98 moving hits and 70 s=0 cases, all exact;
* every uncovered pair lies in the stated omission set;
* the `t=2^b` omission claim holds exactly for b≤3 and s<2000.

## Actionable corrections (text only)
1. **F1, Theorem B is wrong as worded.** "B includes small m by the old proof" suggests squares occur only at small m. In
   fact, for every even s₀ the domain of B contains actual squares `N=(2^(2m+1)−1)²` at arbitrarily large m. These are
   `m≡(s₀−2)/2 mod H` with `s=2m+2`, e.g. s₀=6, m=27722, s=55446. Replace the text with the following:
   * these points fall in D rows or in M rows. M rows can contain a square only via 3, 5 or 7 dividing it, i.e. by scaling.
     Concretely: s₀=6→D(5,2), 12→D(11,5), 14→D(13,6), 8→D(7,3), 18→D(17,8), 4→M(6,1), 10→M(6,4), 16→M(6,1)/D;
   * W cannot meet a square (Jacobi);
   * X cannot meet one either, more simply because `e∤(s₀−2)/2` for every tabled row.

   Optionally add the trivial remark that a square in the family has ES anyway, since its root `≡3 mod 4`.
2. **Recommended remark: rows s=0,1,2 are trivial for all m**: n is even, `≡3 mod 4` or `≡5 mod 8` respectively. The
   honest remaining small rows are s=3,5,7,11,13,15,17. Say so, so that "nine rows" is not read as "nine of the first
   nineteen nontrivial rows".
3. §2 says "**PROVED**, computer-assisted" without naming the external rules in the heading. Name them in the B label as
   `PROTH_CORE` Thm 3 does: Mordell, `DEDEKIND_ES` Thm 4.5 / `Z64_SDEEPF` Thm 2.1, and z77 §2.
4. The replay must be run from the repo root, because of the `data/` relative path and the import from `scripts/`. The
   note says "From the root". Add this to the script docstring too.
5. Cosmetic: `check()` prints `T` (=2H), which is unused by the proof. The proof's transfer modulus is
   `lcm(2H, 2^(v₂(m)+2))`, not T. Label it or drop it.
6. "Review: none" should be updated at export with this review and the Astra-side one.

## Coverage of this review
Both general proofs, the transfer moduli, all rule kinds and the coverage tree were audited line by line, and the official
replay was run. The independent end-to-end evaluation was finite and sampled: every row at ≥2 representatives, but the
shifted exponent only for H=27720 and the X orbit only partially for h=17 and 19. F2–F4 (§3) statements were checked
for consistency and are correct as scoped. Not checked: the cited priors themselves (Mordell, DEDEKIND 4.5, z77 §2,
PROTH_CORE Thms 3/13, Lean `Proth15`), beyond confirming the Lean `cls_*` triples have no sorry. Priority was not searched.
