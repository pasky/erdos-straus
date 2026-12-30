# Hostile cross-lab review of MATCH delta (Opus, review E)

Target: `notes/z133/MATCH.md` at `35aaec2e3`, delta `0c47f3c7f..35aaec2e3` (commits `69e836180`, `35aaec2e3`).
Author: Astra. Reviewer: Claude Opus (other lab). Read-only review. No changes were made to the work.

## Verdict

**ACCEPT-WITH-FIXES** (all fixes minor: wording, label and scope). I found no mathematical error in §7 or in the edited
lines elsewhere. Triage BARRIER-SCOPED is fine. §7 is a scoped rigidity lemma. It belongs at most in a merged FRONTIER §6
line, with no STATUS delta. No CLAIMED proof, no major flaw.

## Coverage

The diff touches only `notes/z133/MATCH.md`. It has no scripts or data. I checked every hunk:

1. §0 label wording ("Pre-z133 repository inputs"): cosmetic. OK.
2. §0 "Numerically vacuous" sentence. Checked against §4.1: the Sperner gain `(C2^K/√q)^m` needs `q≫C²·2^{2K}`, and
   `(Hλ)^{−K}` with `Hλ≥L^{ρlog2−γ−2δ}` makes K about saving/slack, which forces B large. Accurate.
3. §0 §7 result line, and all of new §7, line by line (below).
4. §2 moment normalisation ("mean of W^q times the profile indicator"). This is a correct restatement of what the pivot
   count bounds. Markov then gives `P(W>L^{Δ+ε}, profile) ≤ L^{100−q(ε−h)}`, which is enough with `h<ε/2` and q large.
5. §6.1 "Counting all integers in place of primes" (was "even integers"). The new wording is correct: counting q over
   all integers in one class mod D is an upper bound, and Mertens over primes `≤H^{O(1/w)}` gives `(w+O(1))^k/k!`.

**Not checked:** the bodies of §§1–6 apart from the edited lines (earlier reviews cover them), the analytic inputs (GRH,
HUB, CORREL, DUAL, MESH), and the EIGHTH §5/ISLAND §2 text. I re-derived the two-unit-fraction criterion myself instead
(below). I checked that the CHARGE §3 lock statement covers both types, all lifts and all credits, and that it gives "no
ES completion of x". It does both.

## §7 line by line

**Setup.** I verified from §1 and §5: upper triple `(CV, pC, peV/c²)` with `F=e, d=d, h=1, z=c`; lower (companion)
triple `(d(eV−y²), pC, pC(eV−y²)/y²)` with `F=d, d′=(y,e)=1, h=e, v=eV−y², z=y`. Both satisfy `C=Fd′h` and
`nk=p+4Fd′²z²`, and `V≡3 mod 4`. The fact `(y,2C)=1` follows from §6: y is coprime to `Has`, and `2|s|C`. So y is odd,
`a₀=b₀=1`, and the companion minimum debt is exactly y.

**Only the second slot.**
* *ES containing pC.* If `n/(pC)=1/X₁+1/X₂`, there are coprime `u′v′|pC` with `n|u′+v′`. Without p, `u′+v′≤C+1<n`, so p
  divides one factor. Then `C=F·r·t`, `n|pt+r`, and `n|4pFt²+1` follows by multiplying by `4Ft`. These are the
  divisibilities of (2) at z=1, so at most `X^{2/3+o(1)}` values of C, and τ(C) values of a per C. Correct.
* *Old x shared.* It cannot be a new third slot, since that slot would be integral, giving an ES completion of x, which
  the CHARGE lock forbids. The CHARGE (2) sizes are checked in §5. It cannot be a new second slot, since `p∤x`. If it is
  the new x′, the level is the same and z is at least the unrestricted minimum (c above, y below). All correct.
* *Old pC shared.* It cannot be the new x′ (`x′<p/2`). It cannot be a new third slot, since that would be integral and
  is deleted.
* *Old rational third slot shared.* The reduced denominator is exactly c² (y² for the companion), using
  `(c,peV)=1` (respectively `(y,pC(eV−y²))=1`). It can only match the new rational third slot, whose reduced denominator
  divides z², so `c|z`. That contradicts strictness. Correct for both types.

**Type I.** `x=Fdv`, `kh=v+pdz²` give `k(4Fdh−1)=p(1+4Fd²z²)`, so `p|nk` with `n,k<p`, which is impossible. Correct.

**Type II, (13).** `4Fd′h=4C≡1` gives `B≡DFh²` for both pairs, with D a unit since `d′|C`. Then
`Q²(Dz²+4pB) = D(Tc+U)²+4pBQ²`. Substituting `c²≡−4pe` and squaring `2DTUc≡−K` gives exactly (13). **No inversion of Q
is needed**, which matters because Q may share factors with n. I replayed this numerically: 48,926/48,926 instances on
toy terminals (below).

**Count.** The smaller of F and d′ is at most `√(C/h)`, and `∑_{h≤X^θ}X^{1/2}/√h≍X^{(1+θ)/2}`. Q, T and U give
`X^{3β}` (`X^{2β}` at U=0). e, the divisors of a nonzero integer of size `p^{O(1)}`, and `a|C` each cost `X^{o(1)}`. So
the loss is `X^{(1+θ)/2+3β+o(1)}`, which is `<X^{1−η}` iff `θ+6β<1`, or `θ+4β<1` at zero intercept. Uniform over s, e,
y and adversarial coefficients, because c is eliminated and every parameter is enumerated. Correct. The move from the
companion (doubling Q and U) is also correct.

**Vanishing.** At T=0 the integer is at least `(DU²+4pQ²B)²>0`. At T≠0, vanishing forces `U=0` and `Q²B=DT²e`.
Reducing `T/Q=z/c` is legitimate because the relation is homogeneous of degree 2. Then `Q>T≥1` and `Q|c`.
* Pair 1: `Q²|e`, e squarefree, so Q=1, a contradiction.
* Pair 2: `Q²|4d′e`. Every odd prime of Q divides both C and y, which is impossible, so `Q|2`, Q=2, T=1, `h=d′e`,
  `Fd′²=d` and `k=V`. That is the companion.

Every lift at k₋ with second slot pC has credit `d/d′`, and `a∤as/e` because `e>s`. So "cannot cover a" holds for every
such lift, not just the minimiser. Correct.

**Inclusion claim.** F=d, d′=1, h=e: e is `X^{o(1)}` and Q=2, so the move is admissible for θ, β>0 and large p. Correct.

## Independent replay (toy scale, not the asymptotic range)

Script in `mktemp -d` scratch, using `uv`, `ulimit -v 2e6`, and finishing in under 45 s. Parameters: p prime ≡1 mod 4
near 10⁶, C<400, e|C squarefree, and y with `n|pe+y²`, `(y,2C)=1`. That gave 1,078 terminals. I enumerated **all**
Type II lifts with second slot pC and `z<c` at every direct level, with full gcd checks: 24,463 lifts.
* (13) held in 48,926/48,926 instances (both pairs, random Q, T).
* All 1,432 moves with `z=c/2` were at k₋.
* `Q²B=DT²e` held exactly for those 1,432 moves, always with pair 2 and never with pair 1, as §7 predicts.

**Caveat (scope, see Fix 4):** at toy scale many strict pC-sharing moves have `z/c=T/Q` with Q≤20, for example
`p=1001017, C=342, e=19, y=949, (F,d′,h)=(1,38,9), z=146, z/c=1/13`. They are non-vanishing cases of (13), removed
asymptotically only by the counting deletion. This does not contradict §7, but it shows the classification is purely
asymptotic and post-deletion.

## Required fixes

1. **§7, paragraph "The integer cannot vanish at T=0. Otherwise…".** The wording is garbled. Replace it with: "At T=0 the
   integer is `≥(DU²+4pQ²B)²>0`. If T≠0, vanishing forces U=0 and `Q²B=DT²e`; reduce (Q,T), which is allowed by
   homogeneity."
2. **§0 §7 label.** Add the CHARGE §3 lock (through §5's check of CHARGE (2)), the classical two-unit-fraction criterion
   and (2) at z=1 as inputs. State that the deletion `O(X^{1−η})` depends on the fixed (θ,β) and is uniform over s, e, y
   and the coefficients.
3. **§7 hypothesis bullet 1.** Name the old triples explicitly: upper `(CV, pC, peV/c²)` and companion
   `(d(eV−y²), pC, pC(eV−y²)/y²)`. Say that "denominator" includes the rational third slot.
4. **§7 scope (last paragraph).** Add one sentence: strict pC-sharing moves with unconstrained z are not excluded and are
   heuristically plentiful (roots of `z²≡−4pFh² mod n` below c). The result only excludes small-height affine
   correlation with c, after a power-saving deletion. Toy checks show such correlations are common at small sizes.

None of these needs re-review beyond an eyeball check.
