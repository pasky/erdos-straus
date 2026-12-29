# REVIEW_RELAY_OPUSK — hostile cross-lab review of z129 RELAY §§4–7 (`397dfcfb6`)

Reviewer: Claude Opus (independent; author lab: Astra/GPT). Object: `notes/z129/RELAY.md` at `397dfcfb6` (272 lines; the
only file in `adb193adb..397dfcfb6`, which adds §§6–7 and the §0 lines for them; no scripts or data). I read **§§4–7 in
full, line by line**, together with the §2 engine they reuse, and I spot-read §§1–3. For §§1–3 I rely on
[REVIEW_RELAY_OPUSB](REVIEW_RELAY_OPUSB.md) (`451326651`, at `a25cbebb2`). Inputs that I consulted only for their
statements: [z128 SCARCITY §2](../../../notes/z128/SCARCITY.md) and Elsholtz–Tao Thm 1.1.

**Verdict: ACCEPT-WITH-FIXES.** I found **no mathematical error** in §§4–7:
* The local constructions (regular and singular lifts, including `b>0` and `i=t`) are correct and lose nothing in the
  singular case.
* The local liftability criteria of §§6–7 are exactly necessary and sufficient. I proved this by hand and confirmed it
  by exhaustive brute force on small prime powers.
* The analytic transfer is the reviewed §§2–3 engine with polynomial-in-U bookkeeping.
* The sharp thresholds `3` (heights) and `3/2` (moduli) are justified.

The fixes are form, scope and gate fixes. Review B's seven fixes are still **unapplied** at `397dfcfb6` (fix 1 is a
false sentence in §0). **No CLAIMED proof of ES**: these results describe the solution sets at almost all primes.
**Triage:** RECORD-tier §1D row (not HEADLINE), merged into an existing row because of the cap. See §4.

## 1. Coverage: what I checked, and how

| item | method | outcome |
|---|---|---|
| (5): identity, `x=(p+k)/4`, `x<y<z`, Type II, `k≡−p (4)` | by hand | correct |
| §4 encoding A,D,B,J ↔ admissible columns; necessity of the max rule (exactly twice at 2) | by hand | correct; the four column shapes biject onto (γ,δ,slot pair) |
| §4 local tests: `l∣J`, `l∣B` (the nonvanishing makes `b₀j−1` a unit), the "otherwise" bullet incl. the 3-coincidence `−d/p≡1/b₀`, `2∣D` at 2 | by hand | correct; fractions `(1−1/l)/l^e … 1/l^e` verified, including `l=2` |
| §4 mean `L³/(ADBJ)`, disjointness after dividing by `4AD²`, union count | by hand | correct |
| §4 sharpness via ET + SCARCITY §2 (`τ(x)≤log^{B′}X` for every slot `x≤Cp`, `p∤x`) + PNT on `(1,1,0)` columns | by hand, against SCARCITY §2's statement | correct |
| §5 `w`-lifts, `(w,nM)=n` count in `[φ(n),n]`, `k≡k₀` via the unit `w/n`, `m₀k₀=p+4X₀Y₀/Z₀`, z by unit coefficient, mean `L³/M²` without double charge of n | by hand; `sim5.py` (below) | correct; 1147/1147 random instances, 443 with nonunit `m₀`, all hit `(X₀,Y₀,Z₀)` |
| §6 normalization (8); `g_*,c_*,v_*`; (10) from (8) | by hand (the difference in (10) is `aZ₁·[(8)]`) | correct |
| §6.1 regular `b=0` and `b>0` (formula for j, agreement with `Jv_*` mod `l^t`) | by hand; `sim6.py` | correct |
| §6.1 singular (11): `g`-class is a unit class, agrees with `g_*`, `p+4Gd²≡m(4GdBc_*−p)`, loss of exactly i digits, `C≡Bc_*` mod `l^{b+t}` | by hand; `sim6.py` | correct |
| §6.2 accounting `L³/(ADBJT²)`: per prime `l^{−(e+2t)}` in all three cases (singular: `l^{b+i}·l^{−(b+t+i)}·l^{−(b+t)}`) | by hand | correct; **no singular loss** |
| §6.2 disjointness across the K alternatives at fixed r; period `s₀PBJT²` | by hand | correct (see fix 4 for exposition) |
| (8) + valuation rule ⇔ local liftability of (columns, unit parts mod `l^t`) | `crit6.py`, exhaustive | equal sets in all 114 cases |
| §7 zero/nonzero case split, choice of `t,t′`, unit coefficient at the max slots, `K` and `ADBJT²/K≤l^{2u−γ}(1−1/l)^{−1}`, α′/η′ bookkeeping | by hand | correct; `η′=η−(α′−α)/4` keeps exactly the exponent |
| §7 criterion ⇔ local liftability of residue triples mod `l^u` | `local7.py`, exhaustive | equal sets in all 18 cases |
| necessity on real solutions; finite-size behaviour | `glob.py`: all sorted solutions at p = 10009, 40009, 100003, 1000003 (+14 primes near 10⁵, 3 near 10⁶), M ≤ 16 | no attained triple outside the liftable set; misses shrink with p; no systematic Type II gap mod 4 (see below) |

**Scripts.** All ran in the scratch directory `/tmp/relayk.xKzqGA/` (`mktemp -d`; not committed, per the task) with
`uv run --offline --no-project`, `ulimit -v 2000000`, `timeout ≤90`, one process, each under 11 s. Exact integer and
`Fraction` arithmetic throughout. To replay them:

* **`local7.py`.** For `(l,u)∈{(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(5,2),(7,1)}` and 1–3 primes p:
  * The brute-force set: all integers `1≤x≤y≤l^N` with N = 3–8; put `z=pxy/(4xy−p(x+y))`; keep it if `v_l(z)≥0`; record
    the residues mod `l^u` with all permutations. These are genuine l-adic solutions, so the set is a subset of the
    liftable set.
  * The criterion: the case split of §7, plus `l^e·4/p−Σl^{e−v_i}/U_i≡0 mod l^{u−e}`. This is (8) at precision `t′`.
  * Result: the brute-force set and the criterion agree exactly. Example sizes: 650 triples mod 25, 64 mod 8, 90 mod 9.
* **`crit6.py`.**
  * Primes and depths: `l∈{2,3,5}`, `t≤3`.
  * Columns: (1,1,0), (2,2,0), (1,0,1), (0,2,2), (1,1,1), (0,0,0), (3,3,1); at 2, the all-equal columns are omitted.
  * Primes p: 7, 11, 13.
  * Comparison: the unit triples mod `l^t` attained by exact local solutions (enumerate X and Y₁, solve Z₁) against the
    solutions of (8) mod `l^t`. They are equal in every case. Example: `φ(l^t)²` for (e,e,γ) with `e>γ`.
* **`sim6.py`.** 6422 random local instances. The l-digits of p (`l∈{2,3,5,7,11}`), the column and the depth are random.
  Each target comes from a genuine local solution. The prescriptions are those of §6.1:
  * regular: 4539 with `b=0` and 1606 with `b>0`;
  * singular: 277, of which 96 have `b>0` and 134 have `i=t`.

  Then p is chosen by CRT with `p≡−4Gd²` mod the l-free part of m. In every instance m divides `p+4Gd²` and `pj+d`, the
  ES identity holds, the column is exact and the three unit parts mod `l^t` match. There were **0 failures**.
* **`sim5.py`.** 1147 random instances. The moduli were `M∈{9,…,135}` (odd composites); 443 instances had `n>1`. There
  were **0 failures**.
* **`glob.py` and `miss*.py`.** These enumerate all sorted ES solutions through `(ky−px)(kz−px)=(px)²`, over the divisors
  of `(px)²`. They record the residue triples mod M, for all solutions and for Type II only.
  * At p = 1000003, all solutions miss nothing mod 2, 3, 4, 5.
  * Type II misses decrease with p. For example (0,0,1) mod 4, the costliest shape (`l^{2u−γ}=16`), is missed by
    Type II at 6/7 of the primes `≡1 (4)` near 10⁵. Near 10⁶ it is attained at 1000033, 1000037 and 999961, and the
    latter two miss nothing mod 4.

  EVIDENCE only: the theorem is asymptotic and ineffective.

**Not checked:**
* The absolute constants and log powers in (4) and (12).
* The §2 BV/BT error chain (the Cauchy step with `T(q)`, the four-s moment), beyond verifying that the moduli
  (`q≤Z^{.04+o(1)}≤Z^{.11}`), the multiplicities (`U^{O(C)}=L^{O(C)}`) and the lcm bound stay inside the ranges that §2
  uses. Review B also rated this chain "plausible; constants not audited".
* The moment inequality (taken as standard).
* §§1–3 beyond a spot-read, and the CHARGE §3 lock (§§4–7 do not use it).
* The proofs of ET Thm 1.1 and SCARCITY §2, as opposed to their statements.
* The `paper/es-mn-short-note.tex` comparison in §4, and the Bright–Loughran comparison.
* External priority.

## 2. Substance

**§4 (valuation columns).** Every admissible column is one of `(e,e,γ)`, `(e,γ,e)`, `(γ,e,e)` with `e>γ`, or `(e,e,e)`
at an odd l. The rule "maximum at least twice, exactly twice at 2" is necessary: multiply by `l^e` and reduce. It is
also sufficient, because the construction realises every such column.

Encoding A = l^γ and the pair factor `l^{e−γ}` into D, B or J gives the column exactly. This uses `v(C)=v(B)`, which
holds because m is automatically a unit at P (`m=sr`, with s prime to P and `r>Z`). The 3-adic patch for the all-zero
column at 3 is needed and correct: when `3∤b₀`, the two forbidden j-classes 0 and `−d/p` would otherwise exhaust the
two available classes.

The sharpness argument is clean:
1. Off `o(π(X))` primes there are `≤V^{3+ε/4}` solutions.
2. Each least denominator has `O(log V)` prime factors (SCARCITY §2 gives `τ(x)≤log^{B′}X` for every slot `x≤Cp`
   prime to p).
3. So fewer than `≍V^{3+ε/2}/log V` primes l can divide any least denominator, and some column `(1,1,0)` of height `l`
   is missed.

**§5 (unit triples).** The nonunit `m₀` case is the only delicate point. Forcing `m≡w mod nM` with `(w,nM)=n` and
dividing by the unit `w/n` gives `k≡k₀ mod M` even when `n>1`. There is no double charge: n w-lifts times the g-density
`1/(nMs₀)` times the r-density `1/M` gives `L³/M²`.

**§6 (mixed lifts): the main new content.**

*Necessity and sufficiency.* (8) is exactly the ES equation multiplied by `pADBJ`, so it is necessary. Sufficiency
holds as a pure local fact, because the higher digits of X shift `pJ/X` freely at precision `l^{t}`. I confirmed both
directions exhaustively (`crit6.py`).

*Regular lifts.* When `i=0` the class `Jv_*` is available: `b₀Jv_*−1≡m_*` is a unit. For `b>0` the stated j-class
agrees with `Jv_*` mod `l^t`. This follows from (10), and I re-derived it.

*Singular lifts.* When `i>0`:
* `l∤2ADJ` follows from `m_*≡0`; with `l∤ga`, this gives `(n,b₀)=1`.
* (11)'s g-class is the unique solution of `p(1+w)+4Gd²−4GdwBc_*≡0`. It is a unit class because `d−wBc_*≡d` and
  `−(1+w)p≡−p` mod l.
* Reduced mod `l^t`, (11) and (10) give `g≡Y₁/(av_*)=g_*`.
* Dividing `p+4Gd²≡m(4GdBc_*−p)` by `m` of exact valuation i gives `C≡Bc_*` mod `l^{b+t}`.

*No singular loss.* In all three cases the per-prime cost is `l^{−(e+2t)}`:
* regular, `b=0`: `l^{−t}·l^{−(f+t)}`;
* regular, `b>0`: `l^{−t}·l^{−(b+t)}`;
* singular: `l^{b+i}·l^{−(b+t+i)}·l^{−(b+t)}`, with an extra factor `(1−1/l)` when `i=t`.

Forcing `v(m)=t` exactly when `i=t` is a restriction, which is harmless for a lower bound.

*Disjointness at r.* The index is recovered from r and the small digits: `(a,g)` from the magnitude, `s` from
`s<4Gd`, `m=sr`, then the l-adic quotient `(pj+d)/m` from p mod `l^{b+2t}`, which gives the alternative κ, then w. So at
most one index per r passes, and the private events of different `(a,g)` are disjoint.

**§7 (all liftable triples).**
* Case split. A single zero is impossible. Exactly two zeros get valuation u: any `γ<u` with arbitrary units lifts,
  since `1/u₁+1/u₂≡0` mod l is solvable. Three zeros get `(u,u,u)`, or `(u+1,u+1,u)` at 2.
* Depths. The common depth `t=u−γ` and the extension count `l^{t−t′}` (or `φ(l^t)` when `t′=0`) are right. So is the
  unit-coefficient remark: the pair factor multiplies only the opposite slot.
* Cost. The bound `ADBJT²/K≤l^{2u−γ}(1−1/l)^{−1}≤M²·M/φ(M)` holds case by case.
* The example `(0,3,3)` mod 9 is correct: it satisfies the cleared equation but is not liftable.

**Sharp thresholds.** The lower bounds are simultaneous over all requests off one exceptional set. The upper bounds
come from counting against ET: `(l−1)(l−2)` unit triples, against `V^{3+ε/4}` sorted solutions, at a prime
`l≍V^{3/2+ε}`. Both are correct. So `log M_min/log log p→3/2` and `log F/log log p→3` in prime probability, and the
same holds for Type II alone.

**Hostile probes that did not break anything.**
* l = 2 at positive depth: m is odd, so 2 is never singular, and j is uniform since `2∣b₀`.
* l = 3 at positive depth: the depth-zero patch must not be imposed, as the note says.
* `l∣A` with `b>0`: d is a unit and the denominator `p−4GdBc_*` is a unit.
* Requests whose K-list depends on p mod T: these are allowed by (9).
* Whether §§4–7 need `p≡1 (4)`: they do not. The construction gives `k≡−p (4)` and never uses CHARGE.
* A hidden Type II congruence obstruction mod 4: none (`miss4.py`).

## 3. Required fixes (by location)

1. **Carry over review B (all seven fixes are unapplied at `397dfcfb6`).** In particular, §0 Scope line 9 ("does not …
   give compact REMDESC states") is **false as written** (B fix 1). B fix 5 also applies: the "common divisor `D a G`"
   sentence in §1 needs its two slots named (§1 line 58, B fix 5). The others are B fixes 2–4, 6 and 7: the CHARGE
   substitution, the arrow/graph definitions, the comparison with the known `3/4` exceptional bound, the notation
   clashes, and the dependence on α, η with ineffectivity.
2. **§0 labels.** Give §§5, 6 and 7 their own `Label:` lines, as the §0 format requires.
   * Supply: PROVED rel. BV, BT, Mertens and the divisor bound (§§2–3 engine). Ineffective (Siegel via BV).
   * Sharpness: Elsholtz–Tao Thm 1.1 and PNT for §§5 and 7; additionally SCARCITY §2 for §4.

   State in §0 that §§4–7 hold for **all odd primes** with the same count. The §0 headline exceptions are stated for
   `p≡1 (4)`. Update `Review:` with this file and B.
3. **§6 Theorem statement.** Replace "all such prescriptions" with the explicit set: "every prescription satisfying the
   §4 valuation rule at each `l∈S` and (8) mod T at the given p". Also add the sentence that (8) together with the rule
   is necessary and sufficient for local liftability. Its proof is two lines: the higher digits of X move `pJ/X`
   freely. Without that sentence the §0 phrase "only the normalized local equation is needed" is not yet a stated
   lemma.
4. **§6.2 disjointness.** "This conclusion applies before enforcing the private digit…" is too compressed for the one
   step where K alternatives could collide. Spell out the recovery order
   `r → (a,g) → s → m,j → (pj+d)/m` l-adically from p mod `l^{b+2t}` `→ κ → n, s₀=s/n, w`. Then state that at most one
   index per r passes the small tests.
5. **§7, "retaining the already unit solved value modulo l".** This is unclear. What the argument needs is the
   following: by (8) mod `l^{t′}` on the known digits, the solved slot automatically reduces to its prescribed digits
   mod `l^{t′}`. When `t=t′` no slot is solved. Say this, and define "least missed modulus" for liftable triples
   explicitly in §7. At present only §5 defines it, and only for unit triples. Give its existence by the prime-l
   argument.
6. **§6.1, "Note `(n,b₀)=1` by (10)".** This follows from `m_*=4ADJY₁−1≡0` (so `l∤2ADJ`) and `l∤ga`; (10) is not the
   reason. Also state once that m is automatically a unit at every depth-zero `l∈S`, because `s` is prime to P and
   `r>Z`. §4 uses this silently ("m is a unit at P").
7. **STATUS delta.**
   * Add "in prime probability, ineffective, sorted slots, not pointwise".
   * Restore the column rule, or point to it, in the height clause ("admissible" is undefined for a STATUS-only reader).
   * Mark the row "cross-review owed" until a second review, or the export review, signs.
   * Given the 250-line cap, **merge** it into the existing §1D z120 "Repeated factors" row (same theme: local
     statistics of solutions at almost all primes) rather than adding a row.
8. **Priority.** Keep "no priority claim", but write "external priority unchecked": residue and valuation statistics
   of ES solution sets may have antecedents beyond ET.

Optional: add a 5-line proof map at the head of §6 (local lemma → (12) → disjointness → §3 transfer). Also add a
one-line remark that the sharpness halves are pure counting and are effective; only the supply halves use BV.

## 4. Labels, scope, triage, falsifiers

* **Labels.** "PROVED rel. …" is appropriate for §§4–7 once fix 2 is applied. The analytic error chain is still at sketch
  level, as in §2. This review and B both confirm its ranges, not its constants.
* **Scope.** The note is careful: it varies p, prescribes places away from p, is almost-all, makes no strong-approximation
  claim at a fixed input and gives no pointwise ES. I agree with all of this. The ES consequence (terminal arrow) is
  weaker than the known exceptional-set bound (B fix 4).
* **Triage.** I disagree with **HEADLINE candidate**. These are sharp, clean almost-all theorems about the *structure
  of solution sets*: a log-scale local–global statement with exponents 3 and 3/2. They bear on no existence question.
  The barrier-relevant half, "steering into classes mod `M≫(log p)^{3/2+ε}` must fail at typical p", is a short counting
  consequence of ET. **RECORD-tier §1D**, one merged row of at most 3 lines, is the right placement. This review
  supplies the one cross-lab review the gate requires; a second (or the export review) is advisable because the
  analytic part is a sketch. The graph (§§1–3) stays NULL.
* **Falsifiers.** F1–F4 are accurate for §§4–7: no claim at squares, numerator 8, composites or restricted families.
  The supply is Type II with free G, a, s and j. The "no Type II mod-4 gap" probe above is the relevant numerical
  falsifier, and it passes.
