# Hostile cross-lab review B: z136 NETWORK (`notes/z136/NETWORK.md` at `63db67798`)

Reviewer: Claude Opus (side agent z136-rnetworkb). Author: Astra. Scope: §§0–6 incl. the LENS interface, rarity vs.
postselection, quantitative exceptions, valuation guards. Read via `git show 63db67798:notes/z136/NETWORK.md`; the
diff `fe0055107..63db67798` contains **no scripts or data** for this lane, so everything below is a hand check plus one
small replay.

**Verdict: ACCEPT-WITH-FIXES** (form and scope fixes only; I found no mathematical error). **Triage: BARRIER-SCOPED
agreed.** STATUS delta none agreed. No CLAIMED proof; ES stays open.

## 1. What was checked, line by line

**§1 identities.** All checked by hand: the X and Y payments from (1), giving `(N,pcdu,pcdv)` / `(pN,cdu,cdv)`; the X p-letter
test `(N,pcdu,cdv)`; the valuation rule (2). On the same face `min(ν(N′),ν(N))=min(ν(N′),ν(N′−N))` is ultrametric, and R is a
unit on Y rows because `pR+1≡1 (R)`. On opposite faces `pN′_X−N_Y=(pp′−1)/4`, and the case `q=p` gives zero on both sides. `q=2`
is fine. "4uv divides the difference" is equivalent to `uv | (p′−p)/4`, since `8|p′−p`.

The ET forms check out: `f=4acd−p` gives `ef=4da²+1` in Type I, and `f=4acd−1` gives `ef=p+4a²d` in Type II. Every
"necessary data" entry in the six-row table holds. So do `bf=pc+a` (II), `bf=pa+c` (I) and `f(4bcd−p)=p²+4c²d`. All of this
matches the z78 WILD_ES §6 table.

The X p-letter maps to an I2 witness with `a=u, c=v, b=(pu+v)/R, f=R`. The missing check `R | 4du²+1` holds: `v(4du²+1)≡0 (R)` and
`(v,R)=1`, because R<p and `(u,v)=1`. Then `ce=a+b` and `4abd=pe+1` hold, so the denominators are `(duv, pdub, dvb)` as stated.

**§2 exposure / union bound.** Primitive forms have at most one root modulo `q^k`. The CRT gives `J^Ω` classes and the subset
costs a factor J. GRH supplies `≫P/(W_iL)` primes for `W_i≤P^{1/2−η}`. The chain rule over adaptive draws is valid because
each conditional bound is uniform in the choices, and allocations cost `J^Ω`. This gives `b(n)=J^{O(Ω)}=n^{o(1)}`, since
`Ω≤log n/log Y` and `log J=o(log Y)`.

Crucially, the set of hit periods is deterministic in p. So "all adaptive recombinations after sampling" is legitimately
covered by a single union bound. The large-allocation branch checks out against ET Prop. 1.7 (`f_I≪p^{3/5+o(1)}`,
`f_II≪p^{2/5+o(1)}`, verified in the audit text). It gives `P^{.6}·P^{2/5−η}/P`, `P^{.4}·P^{1/2−η}/P` and `P^{.5}·P^{1/2−η}/P`.
The cutoff `P^{1/2+η/2}<P/W_i` is consistent.

**§3, six rows.**
* II1/I4: `min(c,e)≤2√(HU)`. The four divisibilities, `u | p+e, pe+1, pc+b, pb+c`, follow from the arm-swapped relations
  `a(4bcd−1)=pc+b` (II) and `a(4bcd−p)=pb+c` (I). The bound `√H U^{−1/2+o(1)}` is correct.
* II2: the product of the two smallest of a,c,d is `≤(acd)^{2/3}<(HN)^{2/3}`. Each pair fixes a nonzero multiple of f. Correct.
* II3, I2, I3: the largest fresh part divides an integer fixed by the other two **whole** factors, which are known once
  h is allocated. Correct.
* The divisor observation (`U^{o(1)}` fresh divisors) is correct.

**§4, I1.**
* `ad≪p²`. With `a≤b`, the smaller p-free slot is `≤2p/3`, and `bcd·f=px+c²d` with `f≥1`.
* (7) holds: the small entry lies in a fixed class mod 4a, and `t | pe+1` or `t | p+f`.
* The `q^.95` case gives `A^{−.05}`, which is the weakest saving and gives the stated `O(Y^{−.04})`.
* The split of s is exhaustive: both split types are constructed correctly, and the `D≥V` reduction holds.
* (8): `ef≡1 (TB)`. Short coordinate: `z>4V²` leaves at most one v, because z is coprime to `4dB²`. Otherwise there are
  `2^{ω(z)}` square roots modulo odd z.
* (9): `e′f′−ef=T(ei+fj)+ijT²` gives `B | ei+fj`, hence `B | i+p²j`. `|i|≪V²<p²` gives non-vanishing.
* The Cauchy step gives `S≪U+√U V^{3/2+o(1)}`, i.e. `V^{−1/4}` at `U≥V^{3/2}`.
* Lattice step: `Δ≍dB/V²≥1/V`. The number of lines meeting a bounded box is `1+O(λ/Δ)=O(1+Δ^{−1/2})`.
* (10) is the identity `4αβ(f₀+αr)(e₀+βr)=W²−(αe₀−βf₀)²`. Its right side is positive for `αβ<0` because `e₀f₀>1`. The
  generalized-Pell count with `O(log V)` generators per ideal is standard, and all quantities are `V^{O(1)}`.

The case tree (t=1 or not; s=1, prime or composite) is complete.

**§4, extra conclusion.**
* Markov on ET Thm 1.1 (`Σf(p)≪N log²N log log N`, verified in the source) within a GRH-counted class gives `P^{−η+o(1)}`.
* (4) for `q>P^{1/2+η/2}` uses the large count. For smaller q: `p≡−f (q)` with `(f,q)=1`, and `Wq≤P^{1−η/2}` gives `≪L/q`.
  The mean is `≪H^{1+o(1)}J⁵L Y^{−1+o(1)}`.
* Uniformity over later schemes is by a p-deterministic upper bound, correctly not stated as an intersection over all W.

**§5.**
* Reciprocity link: `(−ℓ/R)=1` checked by hand on both faces (R≡3 (4), `(p/ℓ)=−1`).
* GRH gives ℓ≤2L² and R polylog.
* The construction of F, T, the copies and the binary expansion is checked. So are the reduced class mod `WFT≤P^{1/2−η/2+o(1)}`
  (new primes `>R`, odd, coprime to W) and the higher-exponent removal, which costs `O(L/q+LWFT/P)`.
* Note: for the `r≡−s` ratio, `−ℓ` being a square is not even needed. Only `s≡−r` is needed. The claim stands.

**LENS interface (§5 first paragraph).**
* The parameter substitution matches LENS §3 at `9718ff758`, which requires `x>max(τ,2a/log5)`, `d=a−1−D(x)>β′` and
  `β′<1−τ`. Labels in `(L²w⁸,2L²w⁸]` give a=2, so `x>4/log5`.
* The band `(Y,exp(L^.97)]` gives `λ=(.97−.02)w`, i.e. `D_.95`. The roles of τ are correctly separated: .97 for the CRT/upper
  endpoint, .95 for the Poisson parameter.
* Numerically, `1−D_.95(4/log5)=.1452` and `1−D_.95(2.5)=.1310`. Both exceed `.13>β′=.02`, and `τ+β′=.99<1`.
* The LENS exception (`≤exp(−L^{.02}/3)` of the pin) is far above the 1/J subset threshold, so conditioning is
  legitimate. **Not checked:** LENS's model-to-prime transfer and the exact `/3`. LENS is itself pending review, as the note
  says.

**§6.**
* Y: `a=v, b=Gu, d=A, e=R` is a Type I witness with I1 period `4Av`.
* X: `a=v, c=Gu, d=A, f=R`. The needed `R | 4Av²+1` follows from `p(4Av²+1)≡0` and `R<p`, after which `ce=a+b` and `4abd=pe+1` hold.
* The implications from 0, 1 and ≥2 new occurrences are correct.

**Replay** (`uv`, `ulimit -v 2e6`, one process, a few seconds, mktemp scratch; script not committed):
* All 1114 ET witnesses (both arm orders) of all solutions at the primes `p≡1 (8)`, `17≤p<700`, satisfy every table relation
  and `ad≤p²`.
* All 117 X p-letter payments with `p<400` reconstruct valid I2 witnesses with the stated denominators.
* All 345 §6 instances (Y with `R<60`, X with all `R<p`, `p<400`) give valid I1 witnesses.
* All 7441 links (`p<3000`, `ℓ<40`, `R<500`) have `(−ℓ/R)=1`.
* 0 failures.

## 2. Rarity vs postselection: the logic holds

The theorem charges *uniform* draws from any pre-specified subset of relative size `≥1/J`. §5's construction selects
donors at relative density `≈1/(FT)`, with `F≥Y≫J`. So the two statements do not collide: one bounds typical supply, the
other exhibits atypical supply. Within a sample, the theorem makes no claim about which donor is chosen deterministically, and
§0 Scope says so ("not for all suppliers").

Densities between `Y^{−c}` and `1/J` are covered by neither statement. Remark (optional): the proof plausibly tolerates
subsets of size `Y^{−c}` for small c, since the per-draw factor enters at most once per prime occurrence and every row saves
`≥Y^{−.05}` per prime. This would narrow the gap. The theorem is vacuous at an actual failure (no hit periods), as the note
states. Its content is as a barrier: even at soluble p, abundance-driven donor transfer rarely hits a solution.

## 3. Required fixes (form/scope)

1. **§0 Result and §2 Theorem: quantify "high probability".** The bound is `Y^{−.001}=exp(−(log P)^{.02}/1000)`, which is
   below 1/2 only for `log P≳10^{150}`. With `Y=exp(L^.02)`, "fresh" is vacuous at any computable P. Say "asymptotic,
   ineffective, no numerical content" next to "No ... effective onset". As written, a reader can mistake it for a practically
   meaningful probability.
2. **§0 Result / §2 bullet 2: make the lcm-within-a-draw convention explicit in the Result sentence.** It is load-bearing.
   The forms `t−p` and `t+R` share every prime of the target row `(p+R)/4`. With product pooling, the "one root modulo
   that power" step fails, because `q²` would cost only `1/q`. "Pool the valuations" should read: "max within a draw, product
   across draws".
3. **§5 "Prescribing the purchase first": use `8ℓ|W`** (or state that donors there need only `p′≡1 (4)`). §1 and (2) fix the
   donor convention `p′≡1 (8)`, but `4ℓ|W` only forces `p′≡1 (4)`.
4. **§6: sharpen "With one occurrence it requires (4)".** By (7) the single occurrence must lie in v (A old, `≤H/4`), and
   *both* `e,f>q^.95`. The current text is correct but understates the constraint.
5. **Review line:** update it once the reviews land. Add a one-line pointer to this replay, since the lane has no
   scripts/data.

Optional:
* State the deterministic core lemma explicitly: for every p, `Σ_{rows≠I1} Σ_{hit m} Σ_{n|m, n>1 fresh, m/n≤H} b(n)/n ≪ Y^{−.04}`.
  The probabilistic theorem is then a one-line union bound. That isolates where adaptivity enters (nowhere) and makes the result
  easier to audit.

## 4. Triage and placement
BARRIER-SCOPED is right. It is a scoped no-go for abundance/adaptive donor transfer at a fixed target, with the I1
single-prime loophole stated. It complements FRONTIER's WILD3 entry (adversarial finite trees), and its root cause matches
the z93/z107/z108 donor-pool §6 line: supply exposed at a donor is not chargeable at the destination.

Recommend one merged clause in FRONTIER §6 (that donor line, or a sentence in the WILD3 entry), not a new §3 barrier: it
excludes no proof class beyond "random/typical donors", which nobody proposed as sufficient. No STATUS change.

## 5. Not checked
* LENS §§3–4 beyond the parameter interface, and its exception rate `exp(−L^{.02}/3)`.
* MESHES §§5–6, VEER §6, ALLOY §§1–2, AMPLIFY/WILD2/BRIDGE cross-references.
* The proofs of ET Prop. 1.7 / Thm 1.1 (only statements verified).
* Constants in the GRH least-prime and least-nonresidue inputs.
* The textbook quadratic-ideal counting details.
* Priority.
* No asymptotic quantity is numerically testable at accessible P.
