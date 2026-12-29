# REVIEW_ONE_OPUSC — hostile cross-lab review of z131 ONE at `074bf4032`

Reviewer: Claude Opus (side agent z131-ronec). Author lab: Astra (GPT). Reviewed: `git show 074bf4032:notes/z131/ONE.md`,
diff `75a7820b3..074bf4032` (only `notes/z131/ONE.md` changed: new §0 lines, screens, §§5–6). Inputs read: z129 BIT §§1–3,
SIGN §§1–4, CHARGE §3, z128 SWAP §1 at `074bf4032`.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (partial transfer) agreed; STATUS delta none agreed. No CLAIMED proof, no major
flaw. I found no mathematical error in §§1, 5, 6, nor in the parts of §§3–4 that §§5–6 rely on. The fixes are about framing
and vacuity. §6's integral endpoint is the classical family "k | p+1, k≡3 mod 4", which is already generic for this
population, so §6 has no ES-coverage content and must say so.

## 1. Coverage

| part | depth | outcome |
|---|---|---|
| §1 lock (Type I, `q=dH²`, residue `y/q`) | line by line by hand, all four branches, the parity exclusions, the size check | correct |
| §2 example | numerical replay (below) | correct |
| §3.1 (5) GRH transfer | exponents and nonprincipality checked; GRH input not audited | correct as stated |
| §3.2 trials and lock | integrality, mod 4, `v|x`, sieve densities `w^−3`, `1/(vw)` | correct |
| §3.3 second moment | all three `g>1` regimes recomputed; `Var≪μ+μ²w^11/L`, `1/μ=w⁴/√L` | correct |
| §4 hypothesis transfer to `v=H` | modulus, band, `8H|M'`, `(H,x)=1` mod H, R coprimality | transfers |
| §5 realization | every displayed congruence, coprimality, size and BIT-statement condition | correct (one framing point, F2 below) |
| §6 theorem | line by line: (8), (9), (10), the no-shortcut count, lower and upper path counts, multiplicity | correct; framing fix F1 |
| optional rank check in §5 | plausibility only (the BIT §2 argument with b chosen before P) | not needed by any proof; not certified |
| external | Dirichlet GRH, the classical GRH ψ(x,χ) bound, CHARGE §3 (prior reviews) | not audited |

## 2. Replays

All replays ran in `mktemp -d` scratch (`/tmp/opusc_one.myOKG0`) under `uv run --offline --no-project`, `ulimit -v 2000000`,
`timeout 90`, one process, each script under 1 s. The scripts were not committed, as instructed. None of them reach the
asymptotic range: they check only identities and the finite lock.

* **§2.** `840·2^140 | p−1` (in fact v₂(p−1)=144) and `11^((p−1)/2)≡−1`, with `p<2^280`. A Miller–Rabin check also passes.
  The three levels are integral, `≡3 mod 4` and in `(0,p)`. `x₂` matches the displayed value, `22|x₂` and `(13,x₂)=1`. At
  k₀ the gcd is 1. At k₁, `(26·22,x₁)=26`, so W=22. CHARGE (2) holds at k₀ and k₁, with larger left sides `p^.31` and
  `p^.40`. ONE (1) holds at k₂, and `k₂|169p+1`. Each displayed lift divides as claimed.
* **§1 lock, brute force.** 60 toy levels with `k|pq+y`, `p∈(10⁷,4·10⁸)`, `H∈{3,…,15}`, `d∈{1,2,3}`, `y∈{1,3,5}`. I
  enumerated every G|x, every D|x/G and every h≤H, of both types. Of the 17 cases satisfying (1), all 17 have minimum H,
  every minimizer is of Type I, and the exhibited lift is among them. In the 43 cases violating (1), the lock also held
  (so these toys do not show that (1) is sharp).
* **SIGN §4 3⇒1, used in §§4–5.** This check is independent of SIGN's reduction: for every k≡3 mod 4 below p and every G|x,
  it tests whether `nk−p=4Gu²`. It covered 25 primes `p∈(5000,9000)`, `p≡1 (4)`, and all labels `n≡3 mod 4`, `n<60`: 375
  pairs, with no Type II lift at any label with `(n/p)=+1`.
* **§5 toy realization.** I took five parameter sets (b even, S≤3, P,Q,t small with every §5 exclusion) and built `a` by
  CRT from (7). In every case `(a+1,M)=2`. For 20 primes in the class with all `(p/n_s)=+1` I checked: k₀ and k₁ are
  integral, `≡3 mod 4` and in `(0,p)`; `(H₀,x₀)=1`; `x₁=H₀V`, `mV=p+H₀b²` and `(b,V)=1`. Exhaustively over the divisors of
  `p+1`, the unit exits with `b|x` coincide with (8), and each forces `k≡−1 mod 4b`, `j₀≡−2 mod 8b`. The ES identity holds.
* **§6 toy paths** (v=6, H∈{5,7,11,13}, r<600). There were 12 constructed paths. In each, `v|x`, `H|x₂`, `k₂≡3 mod 4`,
  `k₂|1+4x₂` and the identity `4/p=1/x₂+1/(2r x₂)+1/(2rp x₂)` holds. A brute-force minimum at k equals H, with only Type I
  minimizers, in all 12 cases, including the 7 cases where (1) fails.

## 3. Line-by-line findings

**§1.** Multiplying `1+4Gu²` by y gives `y+4xq≡y+pq` (mod k), and `(x,k)=1` because x<p. I checked `D=d(H,y)=d`. Competitor
congruences (2): in I, multiply by V and then by q. In II, multiply by V and cancel p. If `qV=yDh²`, then `(H,yD)=1` because
`D|x`, so h=H. The dichotomy holds for both types (in II, `V+Dh²≥k`). Case 1 uses `D≤x/V`. The II exclusion needs q³ in (1),
and that is why (1) carries q³. Case 2 uses `GV²≤x²/D²`. In II, equality gives `4dGV²=y`, which is odd. The size check at
`p^.05` gives `p^.6, p^.7 < p^.95/4`. The argument is sound.

**§3 (only what §§5–6 use).** `2J(p+k)=p(2J+H²)+1`, so `8vJ|…` is equivalent to `v|x`. If `a≡1 (8)` and H is odd, then
J≡3 (4). The bound `x/k≈J/(2H²)≤v^.08L` is fine. The modulus budget is `MJJ'≤Y^(.27+.208)`. The GRH relative error is
`Y^(−.02+o(1))`, using `log D=O(L²/w)` for the product of up to `L/w` Jacobi moduli (each `≤Y^.2`) and `2^s=Y^o(1)`. I
recomputed every `g>1` regime of the second moment:
* `g>v`: `v^(−2.04+o(1))` per pair.
* `L<g≤v`: `(wL/v)²U(L²+Uw/L)`, whose dominant term is `w³=μ²w^11/L`.
* `H=H'`: `μv^(−1+o(1))`.

The `(H,x)>1` discard contributes `w/√L=μw⁵/L`. All of these are correct.

**§4 transfer to v=H.** The refined modulus is `MJH≤Y^.264≤Y^.27`, divisible by `8H` and coprime to R; also `H>Z/(2√L)>Z/L²`,
`a≡1 (24)` is inherited, and the second-level budget is `Y^(.264+.208)<Y^.48`. The condition `(H,x)=1` is equivalent to
`(H,2Jp+1)=1` and is decided mod H. The proof sums the per-refinement exceptional proportion over trials, then applies
Markov at μ/8. This is correct. The hypotheses transfer to §5's data: `M=Y^(.1+o(1))≤Y^.11`, and `b∈(1.2Z,1.8Z)` lies in
`(Z,2Z]`.

**§5.** Each BIT §1 statement condition, checked against `L=log Y` versus `log p`:
* `X=p^.05∈(Z,1.036Z]`, so `X<b<2X`.
* The interval `(1.3L²⁰,1.6L²⁰]` lies inside `((log p)²⁰,2(log p)²⁰]`.
* `t∈(2L⁸,3L⁸]` lies in `((log p)⁸,(log p)^16]`.
* `40Z>32X`.

Splitting is supplied by the residue of p: `−4p≡b² mod m` and `−p≡4H₀² mod t`. I also checked `1+64ps²≡1−16b²s² mod ℓ|P`,
which is why P avoids `16b²s²−1`. The labels `n_s` are pairwise coprime, coprime to M (via 840, b, P, Q, t) and `≡3 mod 4`,
so the distinguished `r_s` exist. `S≤L/w` and `n_s≤Y^.2`. At t, the classes excluded for Q (`m≡−1,1,−3`) give `t∤H₀`,
`t∤4H₀²−1` and `(a+1,t)=1`; at m, `b²≢4` gives `(a+1,m)=1`. I checked integrality, mod 8 (k₀≡7, k₁≡3), the gcds and the
CHARGE size bounds (larger left side `≍m²H₀⁴b⁸=Y^(.7+o(1))`). `p≡1 mod 840` is a Mordell class, so these are hard primes.
SIGN 3⇒1 needs only `p≡1 (4)` and `p∤n`, which holds since `n_s<p`; it needs no rank.

**§6.**
* **Exit (8) and the solution.** (8) is equivalent to the unit Type I lift with `v|x`, and the ES identity holds.
* **Classes.** The condition `(a₁+1,M₁)=2` follows from (7), `(J,H²−1)=1` and `(c+1,H)=1`. Under (9), r≡3 (4), r is a unit
  mod H, and `8Hr|p(2r+1)+1`.
* **GRH count.** `√V=b^1.03≫HL³`.
* **Exclusion (10).** It removes `O(b^.9(1+V/(bH)))=o(V/(HL))` primes. This needs `V≫b^1.9`, and `V=b^2.06` passes.
* **No shortcut.**
  * Either `k₀'` or `j₀` is at most `√(p+1)`, and the class of each is right: `k₀'≡−1 (4b)`, `j₀≡−2 (8b)`.
  * `(z,M₂)|(a₂+1,M₂)=2r`.
  * The integer counts need `M₂z≤Y^.867`.
  * The case r|z uses `z'>b^.9`. The z' endpoint is the dangerous one: `z'=1` and `z'=2` (that is, k₂ itself with
    r≡−1 mod 4b) are exactly what (10) excludes.
  * The final ratio is `2^S L²/b^.9=Y^(−.045+o(1))`. It holds because the integer bound ignores the sign conditions, which is
    legitimate for an upper bound.
* **Lower bound.** `μ/(UL)=1/(bw⁴)`. The multiplicity is `Y^o(1)` through the chain r→k₂→x₂→H→J→c.
* **Upper bound.**
  * By size r∤MR: M's largest prime factor is Q≈Y^.045, below V≈Y^.103, and `r_s≤n_s<V`.
  * r|J would force r|H²−1, which is excluded.
  * This gives `≪wL/b`.

The two-sided `b^(−1+o(1))` is right.

## 4. Required fixes

**F1 (§0 Result §§5–6, §6 statement and Limit; framing, required).** The terminal object is the classical elementary family:
any divisor `k≡3 mod 4` of `p+1` gives an ES solution (`G=x, u=1` at any direct level, with no v|x). In this population
`p+1≡2 mod lcm(840,8b)`, and `(p+1)/2≡1 mod 4` fails to have a prime factor ≡3 mod 4 only on a set of relative size
`≍L^(−1/2)`. That figure is the Landau-type heuristic; for shifted primes in these progressions it should follow from a
standard dimension-½ upper-bound sieve. I did not write that proof, and the note need not prove it.

So ES is already generically solved for this population by the same family, and §6's `b^(−1+o(1))` subfamily is far
thinner. "Despite absence of the corresponding direct shortcut" excludes only exits with `b|x`. Required:
* state this comparison in §6 (Limit) and in the §0 Result line;
* say that §6's content concerns credit tracking (b paid into H, H paid into an integral exit) and adds nothing to ES
  coverage;
* add a falsifier sentence: §6 says nothing about primes for which `p+1` has no divisor `≡3 mod 4`, which is exactly where
  the unit family is unavailable.

**F2 (§0 Label/Scope and §5; vacuity, required).** S≥1 needs `A≥10`, that is `J₀≥10⁵`, `log p≳10^10`. For smaller Y the set
of tested bits is empty and "every bit blocked" is vacuous. Add BIT's sentence "numerically vacuous at accessible sizes"
together with this onset. "No effective onset" alone undersells the vacuity.

**F3 (§0 Review).** Record this review, and that there are no other reviews of §§1–4 (Review is currently "none" for the
whole note). The toy replays certify identities and finite locks only, not the asymptotics.

## 5. Optional fixes

**O1 (§5 optional rank check).** Say that it exists only so that the b satisfies BIT's full "iff" statement, and that it
was not separately reviewed. Alternatively, drop it: only 3⇒1 is used.

**O2 (§6).** With §5's `M=Y^(.1+o(1))`, `M₁≤Y^(.254+o(1))`. The figure `.264` comes from §4's general `M≤Y^.11`. It is
harmless, but cite the source.

**O3 (§6 Theorem).** State that "no unit exit directly from b" quantifies over **all** direct levels, as (8) does. Note also
that b∤x₂ is then automatic at the terminal level, so b is not among the final credits.

**O4 (§0 F-screen F4).** "Thin family only" would be better as "classical p+1-divisor family, which is generic; the thinness
comes from the credit conditions".

## 6. Not checked

* Dirichlet GRH and the classical ψ(x,χ) bound with imprimitive moduli. Assumed as in BIT and SIGN.
* CHARGE §3, which rests on prior reviews. It was replayed only at the §2 levels.
* The constants in the sieves of §3.2.
* The rank-check deletion in §5, beyond plausibility.
* BIT's internal proof. It is not needed, because §5 uses only BIT's statement-level conditions.
* Any asymptotic regime numerically: none is reachable.
* Priority.
