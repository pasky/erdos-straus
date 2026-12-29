# Hostile cross-model review F: z129 RELAY §5 at `adb193adb` (Opus 5.5 on Astra work)

Object: `git show adb193adb:notes/z129/RELAY.md`. The diff `f684a1d91..adb193adb` touches only this note: the new §0
"Result (§5)" paragraph and the new §5. No scripts or data changed. §§1–4 are read only as the interface §5 uses.
This review was written without reading any other review of §5.

**Verdict: ACCEPT-WITH-FIXES.** I found **no mathematical flaw** in §5. The local construction, the singular case
`n>1`, the integrality, residue and order checks, the intensity `L³/M²`, the period, the disjointness and the sharpness
count all check out by hand, and a brute-force replay confirms the algebra. All the required fixes are about form and
scope: §5 has no label, triage or STATUS delta; one heading and one sentence are garbled; one size remark is misworded;
and the index set is left implicit. **No CLAIMED proof of ES. No major flaw.**

**Supersession: §5 does not supersede §4, and §4 does not supersede §5.** They are independent companion theorems
(details in §3.1 below). **Triage:** fold §5 into the same proposed STATUS §1D row as §4, as one extra clause marked
"cross-review owed" until a second review is in. Do not give it a separate HEADLINE row.

## 1. Line-by-line check of §5

### 1.1 Admissibility and even M
For units, `1/X+1/Y+1/Z` is a sum of three odd numbers. Modulo 2 that is `1`, while `4/p≡0`. So no admissible triple
exists at even M, and an even M is vacuously never "missed". ✔

The condition is necessary for unit residues (reduce the ES identity mod M), so "locally admissible" is the right
name. ✔

### 1.2 The underlying identity
The construction is (5) with `D=1, d=a`: `m=sr=4Gaj−1`, `C=(pj+a)/m`, `x=GaC`, `y=pGaj`, `z=pGCj`.
* `1/x+1/y+1/z = (pj+C+a)/(pGaCj)`, and `pj+a=Cm` turns this into `4/p`. ✔
* `m | pj+a ⇔ m | p+4Ga²`, using `4Gaj≡1 (m)`. ✔
* `4x = (4Gaj·p+4Ga²)/m = p+k` with `k=(p+4Ga²)/m`. Also `k≡−p (4)` because `m≡−1 (4)`. So this works for every odd
  p, as §4 says. ✔
* `y=p(m+1)/4`. ✔

### 1.3 Residues, including the singular part `n>1`
`y≡Y₀ (M)` holds iff `m≡m₀=4Y₀/p−1`. When `n=(m₀,M)>1`, a congruence mod M alone does not force `(m/n,M)=1`. For
example `M=15, m₀=3, m=18`. The note correctly works mod `nM` with `(w,nM)=n`.

**Counting the classes w.** Write `w=m₀+Mt` with `t mod n`. At a prime `l^e‖M` with `l^v‖n`:
* if `v<e`, then `l|M/n`, so `w/n≡m₀/n` is an l-unit for every t;
* if `v=e`, then `w/n` is uniform mod l, and a fraction `1−1/l` of the lifts are units.

So the number of classes lies between `φ(n)` and `n`, as claimed. ✔

**Necessity and sufficiency of the first test.** Suppose `m≡w (nM)` and `k≡k₀ (M)`. Then
`km−k₀w=(k−k₀)m+k₀(m−w)≡0 (nM)`, because `n|m`. Conversely, `km≡wk₀ (nM)` gives `k(m/n)≡(w/n)k₀ (M)`, hence `k≡k₀`. So
`p+4Ga²≡wk₀ (nM)` is exactly the right test. ✔

**Choice of representatives.** `k₀=4X₀−p` is used mod nM, while X₀ is only defined mod M. Changing X₀ by M changes
`wk₀` by `4Mw≡0 (nM)`, since `n|w`. So the test is well defined. ✔ (The note says "representatives fixed" without this
remark.)

**Integrality.** `n|p+4Ga²` follows from `n|w`. Together with `s₀|·` and `r|·`, and since n, s₀ and r are pairwise
coprime (s₀ is prime to M and r>Z), we get `m|p+4Ga²`. ✔

**The G class.** I derived `m₀k₀=p+4X₀Y₀/Z₀` from admissibility, so `Ga²≡X₀Y₀/Z₀ (M)`. This is a unit, and a unit mod
nM too, since nM has the same primes as M. ✔

**z.** `z(4xy−p(x+y))=pxy`, and `4X₀Y₀−p(X₀+Y₀)=pX₀Y₀/Z₀` is a unit, so `z≡Z₀`. ✔

**No hidden local obstruction.** For any unit a and s₀, G is fixed mod nM, r is fixed mod M by `s₀r≡w/n`, and r is
fixed mod `4Ga` by `sr≡−1`. CRT applies because `(4Ga,M)=1`, and both classes are units. j and C come out units
automatically, because `y≡Y₀` and `x≡X₀` are units. Unlike §4, nothing special happens at 3. ✔

### 1.4 Order and type
Here `x<p≤y`, and `z/y=C/a>1` iff `p>4Ga²`, which holds because `p>Z^100`. p divides y and z and not x, so the solution
is Type II and sorted with x least. ✔

### 1.5 Intensity `L³/M²`
**Upper bound.** For fixed (a, s₀, w), G lies in one class mod `s₀nM ≤ Z^.002M² ≪ Z^.01`, giving harmonic mass
`≪L/(s₀nM)`. The r sum on `(Z,Z²]` in one class mod `4GaM` is `≪1/φ(4GaM)` by BT. Summing over w (at most n), s₀ (`≍L`)
and a (`≍L`) gives `n·L/(nM)·L·L/M` times `(log L)^{O(1)}`. ✔

**Uniformity.** The upper bound is uniform in the digits: `4a²G≡(wk₀−p)` and `≡−p (s₀)` each define at most one class,
because a is a unit modulo s₀ and M. ✔

**Lower bound** (at unit, admissible digits). The w count is at least `φ(n)`. The r class gives `log2/φ(4Ga)φ(M)`. The
squarefree G in a unit class mod `s₀nM` is handled by the §2 sieve. Its error `O(√V τ(N))` is far below
`V/(s₀M²)` at `V≥Z^.01`. The losses are only `(log L)^{O(1)}`. ✔

**Moment parameter.** `b≫L³/(M²(log L)^B) ≥ U^{(3−α)/4}/(log L)^B` when `M²≤U^α`. With
`J=U^{(3−α)/4−η}`, both `J/b→0` and `JΛ_max/b²→0`. So §3's Markov step applies verbatim, with the same exception
exponent as §0. ✔

### 1.6 BV interface
* q = `4GaM ≤ Z^.11`, within the BV level at `x≥Z`. ✔
* For fixed q there are at most `τ(q)` splittings `Ga=q/4M`.
* There are at most n values of w per `(G,a,s₀)`, each with a different r class mod q, so each error is at most the
  maximal error E(q).
* §2's Cauchy step with `V(G,a)` (counting `s₀|p+4Ga²`) and the four-s₀ moment go through unchanged.

The extra multiplicity n is at most `M ≤ U^{α/2} = L^{2α/(1+α)}`. That is a **power of L**, not a power of `log L`. It
is still absorbed by BV's `L^{−A}`, but the note's "(a log power)" is misworded. (§2 also uses "log power" loosely for
powers of `L=log Z`.) ✔ with a wording fix.

### 1.7 Disjointness, independence and period
* At fixed r, `4Ga²<r` is recovered from p mod r. The pair (G, a) is unique, because G is squarefree and `(G,a)=1`, so
  G is the squarefree kernel.
* s is recovered from `sr≡−1 (4Ga)` and `s≤MZ^.002<4Ga`.
* n is the M-part of s (s₀ is prime to M), which the note leaves implicit. w is `m mod nM`.

So the r-events of one request are disjoint, and N is a sum of independent Bernoulli variables across r in the CRT
model. ✔

The small tests (n, w, k₀, admissibility, a unit p mod M, and `s₀|p+4Ga²`) have period dividing `lcm(s₀,nM)|s₀M²`. ✔

There are at most `M^3·U^{α/2} = U^{O(1)}` requests. ✔

The failure bound needs no indicator for unit digits, because the moment bound is uniform. Markov is applied pointwise
at primes, where `Λ≥b`. ✔

### 1.8 Sharpness and existence
* Elsholtz–Tao Thm 1.1 (upper bound `Σ_{p≤N}f(p)≪N log²N log log N`, quoted from memory, not re-fetched) and Markov
  give `f(p)≤V^{3+ε/4}` off `o(π(X))` primes.
* I found exactly `l²−3l+3` admissible triples mod a prime `l∤p`, which is at least `(l−1)(l−2)` (replay R1). For
  `l≍V^{3/2+ε}` this exceeds the number of sorted solutions.
* The lower bound comes from intervals with `H≍X`, `U≍log p`, letting `α→3`.
* For the all-solutions version, the upper bound comes from counting, and the lower bound holds because Type II ⊂ all.
* Existence at fixed p follows from finiteness. ✔
* M=1 (existence of a Type II solution) does follow from §4's empty prescription. ✔

## 2. Independent replays (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, each <90 s, not committed)
* **R1:** No admissible unit triples at `M∈{2,4,6}`. Exactly `l²−3l+3` triples at `l∈{3,5,7,11,13}` for
  `p∈{101,103,1009}`.
* **R2:** Exhaustive small search over (7). Every parameter tuple passing the four congruences and the private
  divisibility was verified: integral `k, j, C`, the ES identity, the residues `(X₀,Y₀,Z₀)` and `4x=p+k`.
  * 20 primes near `2·10⁴` with random triples: 19/19 hits correct.
  * Primes near `3·10⁴` with **all** triples having `n>1`, at `M∈{9,15,25,27,45,63}`: 186 hits, and the residues were
    correct in **all 186**.
  * 5 hits failed only `x<y<z`. All five were at `p=30313<4Ga²=35828`, which is outside the note's `p>Z^100` range and
    exactly the predicted failure.
* **R3 (sanity data only):** The least missed modulus at `p∈{10009,10037,20011,20021}`, by full enumeration via
  divisors of b², is 3–7. This is consistent with the definitions; small p cannot test the asymptotics.
* **R4:** Divisor-family coverage at `p≈10⁹`. Solutions are too few (≤78) to test coverage, so it is not informative,
  and no obstruction was seen.

## 3. Challenges and debate

### 3.1 Supersession
* **§4 is not implied by §5.** §4 prescribes exact nonunit valuations, including several primes at once, with height
  up to `(log p)^3`. §5 never puts a prime of M into a denominator.
* **§5 is not implied by §4.** §4 controls only valuations, not unit residues.
* **No joint theorem is claimed.** Mixing unit residues mod M with valuations at S would need a combined construction.
  It is plausible from (5)+(6)+(7) but not written.
* **Exponents.** The exponents 3 and 3/2 measure different things. A prime l carries O(1) columns of height l, but
  about `l²` unit triples.
* §5 also supersedes nothing in the current STATUS or FRONTIER. I found no residue-triple row by grep.

### 3.2 Is the "sorted Type II" shape too special?
No. The theorem only needs some sorted solution with the right residues, so using the subfamily with p∤x is legitimate.

### 3.3 Hidden p-dependence of the index set
n and w are functions of p mod M. The moment method needs a p-independent index list. The parenthetical "list all n|M
and test equality" fixes this, but it should be part of the definition of the index (see fix 4).

### 3.4 Uniformity in M
Everything is uniform for `M≤U^{α/2}`. The only M-dependent costs are `M²` in the mean and `n≤M` in the BV
multiplicity, and both are handled.

## 4. Required fixes (by location)
1. **§0, after "Result (§5)":** add a label line:
   `Label (§5): PROVED rel. §§2–3 analytic inputs (BV, BT, Mertens, divisor bound; LIULIFT methods); Elsholtz–Tao Thm 1.1 and PNT for sharpness; no CHARGE dependence; ineffective; priority unchecked.`
   State `0<α<3` and the explicit exception bound.
2. **§0 Triage / STATUS delta:** cover §5 explicitly. Mark it as a companion to §4 that neither supersedes nor is
   superseded by it, and extend the proposed §1D row by one clause, e.g. "every admissible unit residue triple mod M is
   attained (sorted, Type II) for all M up to `(log p)^{3/2+o(1)}`, sharp". Mark it "cross-review owed" until a
   second review. Update `Review:` with this file.
3. **§5 heading:** "including a nonunit diagonal" is undefined. Say "including a nonunit auxiliary level m mod M
   (`n>1`)".
4. **§5 proof:** define the index as `(n|M, w mod nM, a, s₀, G, r)`, with the small tests `gcd(m₀(p),M)=n` and
   `w≡m₀(p) (M)`. Remark that `wk₀ mod nM` is independent of the representative of X₀. In the disjointness sentence,
   say that n is recovered as the M-part of s.
5. **§5, "(a log power)":** replace with "`n≤M=L^{O(1)}`, absorbed by BV's `L^{−A}`".
6. **§5, the z sentence:** replace with "`z(4xy−p(x+y))=pxy` and `4X₀Y₀−p(X₀+Y₀)=pX₀Y₀/Z₀` is a unit".
7. **§5 scope sentence:** state that §5 covers unit residues only, with no prime of M in a denominator, no joint
   statement with §4 valuations, no Type I-only version and nothing pointwise.

## 5. Coverage

**Checked by hand:** all of §5, every sentence. The §0 §5 paragraph. The parts of (5) and §2–§3 that §5 invokes:
* the identity and the G count;
* the BT/BV interface with `q=4GaM`;
* Cauchy and the four-moment step, at the level of the multiplicity changes;
* disjointness, the period, Markov and the transfer.

**Replayed:** R1–R4 above.

**Not checked:**
* §§2–3 were not re-derived beyond the §5 changes. They were relied on as reviewed at `a25cbebb2` in
  `REVIEW_RELAY_OPUS.md` and `REVIEW_RELAY_OPUSB.md`.
* §4 supply and CHARGE were not reviewed.
* The maximal-endpoint BV variant was not re-derived.
* The statement of Elsholtz–Tao Thm 1.1 was taken from memory.
* No literature or priority search was done.
* The asymptotic coverage claims are not numerically testable at the replayed sizes.
