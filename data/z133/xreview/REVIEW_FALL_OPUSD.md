# Cross-lab hostile review: `notes/z133/FALL.md` at `a1acb1396`

Reviewer: Opus 5.5 (Claude), side agent `z133-rfalld`. Author lane: Astra (GPT). Date: 2026-12-30.
Object: `git show a1acb1396:notes/z133/FALL.md` (259 lines). `git diff 6ed2c7229..a1acb1396` touches only this note. It adds
the second Result/Label pair to §0, changes the Triage line, and appends §§5–7 (one-label link at the least nonresidue,
its construction, and the standalone/linked separation). §§1–4 are byte-identical to `6ed2c7229`, which already had two
Opus reviews (`REVIEW_FALL_OPUS.md`, `REVIEW_FALL_OPUSB.md`, on main). **No scripts or data are in the range.** The cited
sources CHARGE, CUT, RANK, SWAP and SMALL are identical at `a1acb1396` and in this checkout (`git diff --quiet`).

**Verdict: ACCEPT-WITH-FIXES.** I found no FATAL or MAJOR defect and no claimed proof of ES. All fixes are wording, scope
or exposition (§4 below). **Triage agreed:** BARRIER-SCOPED for §7 (and §§1–4 as before) and NULL for STATUS for the
pointwise link of §§5–6. STATUS delta none, agreed. At most a FRONTIER §6 line, merged by root cause.

## 1. Coverage

| item | method | result |
|---|---|---|
| §5 receiver at `k₁`: integrality, `k₁≡3 (4)`, `x₁=HV₁`, `(b,V₁)=1`, credit H, debt b | by hand; toy replay | SOUND |
| §5 lock at `k₁`: CHARGE §3 with `t=m`, `R=H²b²/g=g(Hb/g)²`, `D_lock=H/g`, `W=b` | by hand against CHARGE §3 (2) | SOUND (all quantities polylog by Ankeny) |
| §6 opening level `k₀`: `n=ℓM=4Gd−1`, `H²≡−4pG (n)`, `x₀=GdV₀`, lock with `G₀`, `U=adH`, `D_lock=ad`, `W=H` | by hand; toy replay | SOUND |
| shared coordinate at ℓ: `H≡1/4 (ℓ)` and (6) give `H²≡−4pG (ℓ)`; `ψ_G(ℓ)=(p/ℓ)=−1` | by hand | SOUND |
| §5 standard step `k₂`: `x₂=16gDV`, `mV=pJ+Dw²`, `(w,V)=(w,J)`, credit `16gDc`, debt `w/c`; same debt with `(g,4Dw)` | by hand; toy replay | SOUND |
| `w|J` iff payment; count `<E^{204}` with `w/c≤E^{100}` | by hand | SOUND (in fact `<E^{202}`) |
| signed branch: `m|x_*=(p+gz²)/4`, `x_*` integral, sign of `x_*` | by hand | SOUND |
| (5) character mixing; (8) inclusion–exclusion; the error budgets for g, M, P and Q | by hand, exponent bookkeeping | SOUND |
| CRT cosine/Erdős–Turán step; the constants `J₀`, `E^{20}`, `E^{−100}`, `E^{−4}`, `E^{600}` | by hand | SOUND |
| deletion of `ℓ²|b²+4pg` per subcube | by hand | SOUND |
| §7 credit `|(m+1)/4`, sign of both labels, II2 atom count, `T^{1+o(1)}/ℓ²`, the solubility identity | by hand; identity checked symbolically | SOUND |
| §7 "need to vary g" | by hand | SOUND |
| consistency of §5 with §2 and with §7 at the same p | by hand (below) | consistent |
| §2 "Small controls" rows (unchanged text, replayed anyway) | script | all identities hold |
| §§1–4 analysis | **not re-audited** (two prior Opus reviews) | — |
| CUT §2 / PRIMITIVE §4 cosine lemma, SMALL §1 identity, z84 GRH provenance | quoted only, **not re-audited** | — |

## 2. Detailed checks and stress points

**Receiver and lock (§5).** Since `m+1=4H` and `(m,4g)=1`, both `m|gp+4H²b²` and `m|p+Hb²/g` reduce to `m|4gp+b²`.
Then `4mx₁=p(m+1)+4H²b²/g` gives `mx₁=H(p+Hb²/g)`. A common prime of b and `V₁` would divide p. So `a=(Hb/g,HV₁/g)=H/g`,
credit `ga=H`, debt b. In CHARGE §3 notation: `p=k₁m−4R`, `R=g(Hb/g)²`, `g|x₁`, `D=(U,x₁/g)=H/g`, `W=b>1`. Under GRH
(Ankeny) `ℓ≪L²`, so `m,H,b,x₁/k₁≤L^{O(1)}`. Inequality (2) of CHARGE therefore holds for large p, and b is the exact unrestricted
minimum. `k₁≡p·m^{−1}≡3 (4)` because `4H²b²/g≡0 (4)` in both shapes. Both conclusions are as claimed.

**Opening level (§6).** From `n=4Gd−1`, `4nx₀=4Gd(p+dH²)`, and `(n,Gd)=1`. Integrality of `k₀` and of `V₀` are both
equivalent to `H²≡−4pG (n)`. At ℓ, `4Gd≡1` and `H≡1/4`, so `dH²≡1/(64G)≡−p` by (6). At M the congruence holds by
`H≡H₀ (M)`. The lock: `R=Gd²H²=G₀(adH)²` and `x₀/G₀=a²dV₀`. Now `(a,H)=1` by `(m+1,a)=1`, and `(V₀,H)=1` since a common prime
would divide p. So `D_lock=ad` and `W=H`. Also `ψ_G(ℓ)=(−G/ℓ)=(p/ℓ)=(ℓ/p)=−1`, since `−G≡1/(64p)` and p≡1 (4). Hence the
class `−1/ℓ mod 4G` has `ψ_G=+1`, as needed for M. The coprimality web (G odd and prime to 2gD; M, P and Q excluding the
earlier primes; ℓ larger than all of g, D, G's primes, M, P and Q) checks out. Hence `(n,m)=ℓ`.

**Error budgets.** (5) is standard orthogonality. Only the principal character and `ψ_d` have mean one on a `ψ_d`-split
sample, and every other χ has χ and `χψ_d` nonprincipal. The budgets:
* M: three primes at `Y=(ℓ²R)^{1/3}`. The error `l⁹/(ℓR^{1/2})` against a main term `≥1/(2G)≥1/(4gDℓ)` needs `gDl⁹=o(√R)`.
  This holds since `D≤E=exp(√l)` and `√R=exp(l/(2√log l))`.
* Q, linked: five primes at `Y=ℓ^{4/5}R²`. The error is `ℓ^{−2}R^{−5+o(1)}` against `≫1/(ℓ²R^{1+o(1)})`.
* Q, standalone: the error is `R^{−1/2+o(1)}` against `R^{−o(1)}`.
* `2^{ω(a)}≤exp(O(l/log l))=R^{o(1)}`. This is exactly why `R=exp(l/√log l)` and not a fixed power of ℓ. Good design.

**Roots.** The CRT factorization of `e(iz′/m)` and the averaged sign at each prime of P give `|cos(2π i t_r(B·m/r)^{−1}/r)|`.
Uniformity of Q mod P makes the local inverses independent and uniform on units. The second moment over the nonzero
residues is `1/2−1/(2(r−1))≤1/2`, and at most `O(√l/log l)` primes `r>l³⁰` divide `i≤E^{20}`. The mean is at most
`E^{−346(1+o(1))}`. Markov at `E^{−100}` and a union over `2E^{20}` events leave `E^{−226}`. Erdős–Turán then gives
discrepancy `O(E^{−20})`. The window has normalized length `≈1/(4E²B)≥E^{−4}` with `B≤32·2l¹⁰E`. The count is therefore
`≥2^{ω(m)}E^{−4}/2`, and deletion costs at most `2^{ω(m)−J₀}`. With `2^{J₀}=E^{693}`, `E^{600}` survive. The deletion
argument is right: two bad b in one subcube are congruent modulo `ℓm/P>m>H/E²`. Here `P<ℓ` because
`P=exp(O(√l log l))`.

**Stress test: consistency with §2 and §7 at the same primes.** §2's primes have every prime `≤R=L^α` positive, so `ℓ>L^α`
there. If §5 (rel. GRH) could produce a Type II lift with label `≤T` and debt `≤L^α` at such a prime, the two would contradict
each other. They do not: `b>H/E²=ℓPQ/(4E²)>ℓ`, because `P≥(l³⁰)^{J₀}≫E²`. So every §5 debt exceeds ℓ, and hence exceeds R
on §2's primes. §2 also forces `w/c>R` for every standard b there; this is consistent with the `E^{204}` count. On §7's
primes, §5's standalone pair (label m, the `k₁` and `k₂` lifts) is a same-label Type II pair with labels `≤T`. §7 then forces
`w∤J`, so the payment is never realized there. This is consistent, because §5 never asserts payment. It is worth one
sentence in the note (fix 9).

**§7.** Each step holds:
* *Credit divides `(m+1)/4`.* `4Ga|p+k` and `4Ga|4Gu²` give `4Ga|(m+1)k`, and `(k,Ga)=1`.
* *Sign of both labels.* `(u,m)=1` follows from `m<p`. Then `χ(m)=(−G/m)=−1`, using `m≡−1 (4G)`: `(G′/m)=1` for the odd part
  `G′`, and `m≡7 (8)` when G is even. So `ℓ|n,m` under the square-coordinate model.
* *The atoms.* §1's derivation `n=4Gaλ−1` makes II2 a complete parametrization of the Type II lifts at label n. So the atoms
  are the single unit classes `−4Ga²h² mod n`, with `(G,a,λ)` ranging over the `τ₃((n+1)/4)` ordered factorizations and
  `h|(m+1)/4`.
* *Probabilities.* A class has probability `≤O(2^{ω(n)}/φ(n))`. The O(1) covers the fixed `1 (840)` digits at 5 and 7 (factors
  2 and 3).
* *The sum.* `∑_{ℓ|n≤T}1/n·#{ℓ|m≤T}=T^{1+o(1)}/ℓ²=ℓ^{−ε+o(1)}`.
* *Solubility.* `1/(BC)+1/(pBC)+1/(pC)=(r/C+1)/p=4/p` with `p+1=rB` and `r=4C−1`. This is correct, and since r is a
  nonresidue above T it does not disturb ℓ.

The heuristic count `T^{1+o(1)}/ℓ²` makes `ℓ²` the natural threshold, so §7 is essentially sharp for this random model.

**"Need to vary g."** This is correct even for coefficients `G=gs²`: if `ℓ|s` then `ℓ|p`.

**Where the exponent 5 comes from.** This is an observation, not a defect. With the square-root GRH error, j primes at scale
Y beat a class of modulus `≈ℓ²R` only if `Y^{j/2}≫ℓ²R`, i.e. `Q≫ℓ⁴`, for every j. Similarly `M≫ℓ²`. So `m≈ℓ·Q≈ℓ⁵` and
`n≈ℓ³` are limits of the method, not of the problem. Between §7's `ℓ^{2−ε}` and §5's `ℓ^{5+o(1)}` the true threshold is open.
The note does not claim otherwise, but its §0 phrasing invites a misreading (fix 1).

## 3. Replays (EVIDENCE, not certification)

Scratch directory from `mktemp -d` (`/tmp/fallD.KFi1M0`). Ran under `ulimit -v 2000000` and `timeout 45`, with
`uv run --offline --no-project --with sympy`, one process. Script `toy.py`, 121 lines, sha256 prefix `2ec0aebb9254a6c0`,
not committed. It did two things:
1. **§2 rows.** All four rows `(106874881,1,4,127)`, `(1077079921,2,8,1279)`, `(967942081,3,12,1151)`, `(1899188761,7,4,2239)`
   satisfy every displayed identity, including the exact Fraction identity `4/p=1/(gzV)+1/(pH)+1/(pgVj)`.
2. **Toy §§5–6 instances.** It built two instances: `p=8400000000035925961` (`ℓ=31`, `g=7`, `G=225`, `M=29`, `n=899`,
   `m=8675071`) and `p=8400000000122566081` (`ℓ=53`, `g=3`, `G=73`, `M=11`, `n=583`, `m=299152511`). These follow (6) and (7)
   literally, but with one or two M primes and small Q in place of the asymptotic sizes. All the algebraic assertions passed:
   * integrality and `≡3 (4)` of `k₀`, `k₁`, `k₂`;
   * `x₀=GdV₀`, `x₁=HV₁`, `x₂=16gDV` with `mV=pJ+Dw²`;
   * credits and debts computed **from the definition** `a=(u,x/G)`: `(Gd,H)`, `(H,b)`, `(16gDc,w/c)`, and the same debt with
     `(g,4Dw)`.

   A bounded brute force (all `G|x`, `a|x/G`, `h<150`, both types) found no lift of smaller debt at `k₀`, `k₁` or `k₂`. One
   signed b had `ℓ²|b²+4pg`, which shows that §6's deletion step is needed.

   At toy size `k₁>p` and CHARGE (2) fails. These rows are therefore tests of the algebra only, not of the asymptotic lock.

**Not checked:**
* the analytic content of §§3–4 (left to the prior reviews);
* the imported cosine lemma's source (PRIMITIVE §4);
* the GRH provenance;
* SMALL §1's "second denominator pH";
* the CUT comparison sentence in the §5 preamble.

## 4. Required fixes by location (all minor)

1. **§0, Result (§§5–7), "can use only labels `≤ℓ^{5+o(1)}`".** This reads as a restriction or barrier. Say "can be
   realized with labels `n=ℓ^{3+o(1)}`, `m=ℓ^{5+o(1)}` (method limit; nothing is shown between `ℓ^{2−ε}` and `ℓ^{5}`)".
2. **§0, "the recipient alone costs `ℓ^{1+o(1)}`".** Say "is realized at `m=ℓ^{1+o(1)}`". Add that this exponent is sharp,
   because every Type II label `<p` has `χ=−1` (§7's sign argument) and is therefore `≥ℓ`.
3. **§0, "with actual divisors and partial payment".** The partial payment (`k₂`) exists only on the standard branch. Say so.
4. **§0 and §7 statement.** Say "Type II" explicitly in §0 ("no such Type II link"). Also state the quantifier "for every
   large ℓ, some (infinitely many) soluble p", so that §7 is not read as holding at every p.
5. **§5 Theorem.** The selected g must also satisfy `(−g/ℓ)=−1`, i.e. `ψ_g(ℓ)=−1`. This is essential and is currently
   stated only in §6 and in the "prescribe g" sentence. Put it in the Theorem.
6. **§5 standard bullet, "minimizing lift (automatic at one)".** State that for `w/c>1` minimality is CHARGE §3 at `k₂`
   with `R=gz²`, `D_lock=4Dc`, `W=w/c`. The later "i=0,1,2" sentence covers it, but not visibly.
7. **§6.** State the order of choices `g→G→M→H₀→P→Q→roots`. Each exclusion list (`r∤2GgDM`, `q∤2GgDMP`) depends on the
   previous choices.
8. **§7, justification of credit `|(m+1)/4`.** The needed coprimality is `(k,x)|p` with `0<k<p`, so `(k,Ga)=1`; "p∤x" is
   not the operative reason.
9. **§7 (or §5), consistency note.** Add one sentence: on §7's primes, §5's standalone `k₁→k₂` same-label pair is a
   Type II pair below T, so `w∤J` there. Payment is never realized on those primes, which is consistent with §5 asserting
   none.
10. **Notation.** The note uses one symbol for different things in different sections:
    * `l`: `log T` in §§3–4, `log ℓ` in §§5–6;
    * `R`: `L^α` in §2, `exp(l/√log l)` in §5, CHARGE's R in the lock;
    * `D`: §5's free integer, and CHARGE's `D`;
    * `z`: a prime in the first line of §6.

    Add one sentence that localizes these, as was done for `b`.
11. **§0 Label (§§5–6).** Use the repository's standard phrase "rel. Lean-checked Dirichlet GRH (unrefereed; deduction not
    formalized)".
12. **Controls (optional).** §§5–7 have no small-control line. A replay of the §6 algebra like the one in §3 (EVIDENCE,
    algebra only) would match §2's "Small controls".

The fixes owed from `REVIEW_FALL_OPUS` and `REVIEW_FALL_OPUSB` to §§0–4 are not applied at `a1acb1396`, because the range only
appends. They remain owed. Update `Review:` in §0 when the reviews are applied.
