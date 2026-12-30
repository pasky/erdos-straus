# REVIEW_RESTART_OPUSB: hostile cross-lab review of `notes/z133/RESTART.md` at `5928746c6`

Reviewer: Claude Opus (independent; author lab: Astra/GPT). Object: `git show 5928746c6:notes/z133/RESTART.md`.
The commit adds only this note (186 lines; no scripts or data). Interfaces read at their pinned commits:
`05aa09888:notes/z133/HOP.md` §§1–2 and §6 header, `dab8415db:notes/z133/STABLE.md` §§0–4 and 8–12,
`5928746c6:notes/z129/CHARGE.md` §3, `5928746c6:notes/z84/LIT_SCOUT.md` §2 (only to check the label convention).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor: form, clarity and interface statements. I found no
mathematical error in the main deductions. **No CLAIMED proof of ES**; the note does not claim one. Triage NULL
(prescribed-prime partial transfer) is appropriate, and the STATUS delta "none" is correct.

## 1. What I checked line by line (hand derivations)

**Interface identity (§1).** With `x=Gdv`, `kh=v+αdy²`, the sum `1/(phGd)+αy²/(pGvh)` equals `k/(px)`. In
full-credit II with `v=1`, `G=x/d`, the congruence `k|p+4xdy²≡p(1+dy²)` holds and the gcd is `(dy,d)=d`. ✔

**Local arithmetic of (3)–(5).**
- `p` in the six classes mod 840 gives `p≡1 mod 24`, and 2, 3, 5 and 7 are residues mod p, so `ℓ₀≥11`. ✔
- `4pl≡Q−1 mod Q²` gives `Q|jp+1` and `m≡1 mod Q`. With `Q≡2 mod 3` and `j≡1 mod 3` we get `m≡1 mod 3`. m is
  odd, and `Qm≡1 mod p` gives `(m/p)=(Q/p)=−1`, so m is not a square. ✔
- `(−Q/l)=(l/Q)` holds for either class of l mod 4, since `Q≡3 mod 4`. Also `(l/Q)=(−1/Q)(p/Q)=1`. ✔
- With `c≡1 mod 32` we have `c²≡1 mod 64`, so `(1+Qc²)/4≡(1+Q)/4 mod 16`. With the mod-8 class of l this gives
  `k≡−p+4Q mod 8`; hence `k≡3 mod 4` and `x=(p+k)/4` is odd. Also `k≡1/j≡−p mod Q`. ✔
- `4jx=Q(m+c²)` identically, so W is automatically integral. Only `l∤W` needs the mod-`l²` digit; there is
  exactly one bad lift because `2c` is a unit. ✔
- With `Q|c` and `Q∤pWj`, the third term `c²/(pWj)` is not a unit fraction. ✔

**Guard (§2).**
- W is rough with `Q∤W`, so `dv|Q`.
- Type I: at f, `dv≡−p(dy)²` with `dv` a square mod f (`(Q/f)=1`) and `−p` a nonsquare mod f (`f≡1 mod 8`,
  `(p/f)=−1`), so Type I is impossible. ✔
- Type II: `a′<2j` holds because `(Q+Qc²)/(1+Qc²)<2`. The case `a′=vj` gives `z∈{c,Qc}`, or `z²=Qc²`, which is
  impossible. ✔
- Otherwise `(z/c)²=α+ε/c²` with `|ε|≤Q+2` and `√α≥j^{−1/2}`, so all slopes lie within `(Q+2)√j/X²` of `√α`.
  Different c give different slopes because `ε≠0`, and the fractions are spaced by at least `1/(4X²)`. Hence each
  triple `(v,d,a′)` has `O((Q+2)√j+1)` exceptional c, and there are `O(j)` triples. This is history-free and
  totals `L^{≈3020}`. ✔

**High chain (§3).**
- (6) gives `b_i≡s mod q_{i−1}` and `q_i≡3 mod 4`, and `(−Q/q_i)=(q_i/Q)=(−p/Q)=1`. ✔
- The modulus is about `L^{20}T_i^{.30}`, at most `T_i^{.32}` since `T_i≥L^{10^7}`. At `i=1` this uses
  `q₀=L^{O(1)}`, fine. ✔
- HOP's level `k=ab` (the note's `q₀`) has all prime factors above `L^{100}` by HOP §6's `Cγ>100`. So `Q∤q₀`, and
  the reducedness deletions are as stated. ✔
- The inverse multiplicity `O(L²)` is correct: `z_i|p+q_i`, then `q_{i−1}|1+Qb_i²`. (8) follows with
  `r=O(w)`. ✔
- The debts decrease strictly: `H∼p/4P`, then `b_i≍p/(QZ_i)`, then `b_*≍p/(QU)` with `U>Z_r`, then `c≤2X`. ✔

**Reset (§4).**
- `E≡(m+v₀²)/(4js) mod q` together with `c≡v₀ mod q` gives `W/E≡s mod q`, so `q_r|1+Qb_*²`, and `b_*|QW=x(c)`. ✔
- The twist `(−m/·)` can never be a character mod q, because its conductor is not 1 and does not divide q. The
  "m nonsquare" clause is unnecessary but harmless. ✔
- `U/q=X^{.009}≫√U L²`. ✔
- The inverse map `c→E→q` costs `O(L²)`. ✔

**Power join (§5), at interface level.** RESTART's states `(k′,c,V)` are a subset of STABLE's stage-0 state space,
with the same `X₀=p^{.05}`, `K₀=Xp^{−η²}`, `η=a⁶/10⁶` and a bank `B₀=ℓ₀·(n₀ primes in (L²⁰,2L²⁰])`. Two caveats:
- Including RESTART's Q in the bank is allowed: STABLE §3's rank count works for any distinct primes.
- `(m,B₀)=1` holds: `ℓ₀∤m` by (3) and `m≡1 mod Q`.

Consequences:
- STABLE's §4/§9 backward viability is an **absolute** deletion bound, `≤(K₀/B₀)exp(−.5L^{.1})`. It therefore
  applies to any subpopulation, here (13), which is `(K₀/B₀)exp(−O(w²))`. No typicality of the subpopulation is
  needed. ✔
- The full-span (rank) deletion is also absolute. ✔
- Reusing STABLE (6) with the progression modulus `H′=Nq E`: STABLE §8.2 uses only the progression length. I checked
  that `e=.989a` gives `λ≈19.2≥9` and `d≤3/e`, that `A′,D′≤p^{.5η}≤p^{.57η′}` satisfy §8.2's N and F windows, and
  that `η′≥.886η`. The main-term ratio `p^{−η²}/D′` beats the error `p^{−18η′}`, and the `p^{.75η}` sieve
  expansions are negligible. ✔
- Local densities:
  - at 2, f and l only V is constrained;
  - at 3, `W≢0` because `m≡1 mod 3`;
  - elsewhere at most `3/t` for n plus `2/t` for V; this is dimension five, and every density is below 1. ✔
- At most one V per c, and at most `2^{1/ξ₀}` states per `k′`. The guard exceptions are negligible. This gives the
  distinct-level bound `(K₀/B₀)exp(−L^{.05})` and `k′<k(c)^{.51}`. ✔

**Polylog endpoint (§6).**
- `M≤X^{.014}` for large A. `4c−1` is a unit mod M: it avoids `1/4` at f, l, E and q (`4v₀≠1`), at Q and g
  (because `c≡0` there) and at 2.
- At the primes of S, `W` is a unit by `c≡1/4` and `(16m+1,S)=1`. The sieve is over prime `a′` with at most two
  classes; under GRH the level `X^{.05}` is far below `X^{1/2}`. ✔
- The Fourier factorisation by CRT is correct. The mean squared cosine over nonzero residues is
  `(t−2)/(2(t−1))<1/2`. Only `o(J)` primes of S can divide a frequency `≤e^{.03J}`, since they exceed `w^{20}`.
- Markov plus the union bound over i and D gives `e^{−.199J}`, and this beats the sieve density loss
  `(Aw)^{−2}` because `J≍w/log w`.
- Erdős–Turán with `H=e^{.03J}` gives the arc count, since the arc length `≥e^{−.002J}/8` exceeds the discrepancy.
  ✔
- Endpoint identities:
  - `nK=p+4c²y²/g`;
  - `n x_K=c(p+(c/g)y²)`, so `x_K=cV`;
  - `K≡3 mod 4`;
  - `d=(u,x_K/G)=((c/g)y,(c/g)V)=c/g` because `(y,V)=1` (a common prime would divide p).

  So the credit is exactly c and the debt is exactly y, **whether or not g|y**. I first suspected a gap there; it
  is not one. ✔
- CHARGE §3 (2): both left sides are `X^{O(1)}=p^{o(1)}`, against `K≍p/X`, and `W=y>1`. ✔

**Labels and scope.**
- "PROVED rel. … Dirichlet GRH (Lean-checked, unrefereed)" matches the repository convention (STATUS lines 29, 69,
  87).
- All characters used are Dirichlet or Kronecker characters, so no Hecke GRH is needed. ✔
- The scope sentences ("no rule from an arbitrary input", "no iteration below the tall range", "does not beat B2",
  "polylog branch has no fixed power ratios before the endpoint") are accurate. I found no overclaim in §0 or the
  Theorem.

## 2. Replay (toy-size identity check, not asymptotic)

`chk_restart_toy.py` (pure Python, one process, `ulimit -v 2000000`, under 45 s, run in a `mktemp -d` scratch
directory, not committed). It used `p=1000000003801`, `Q=1187`, `f=257`, `l=398280931`, with l built from the
congruences (3), and verified:
- m's congruences and sign;
- `(−Q/l)=1`;
- the c progression (4) with `Q|c` and the mod-`l²` digit;
- `k≡−p+4Q≡3 mod 8` and `k≡−p mod Q`;
- `x=QW` with W odd and a unit at l, f and Q;
- the full-credit lift congruence and gcd;
- the exact 4/p identity;
- the transfer step (6): `b≡s mod q_prev`, `q_i≡3 mod 4` and `(−Q/q_i)=1`;
- the §6 endpoint, `x_K=cV`, credit c and debt y, including a constructed `g|y` root.

All asserts passed. The toy k exceeds p; only the identities are tested, not the sizes or counts.

## 3. Required fixes (by location)

1. **§5, ξ₀ and ρ₀:** write explicitly `s₀′=s` (STABLE's s, enlarged once for dimension five), so `ξ₀=ρ₀` and the
   states (11) lie in STABLE's stage-0 state space. If `s₀′>s`, then roughness through `p^{ξ₀}` is weaker than
   STABLE's and the inclusion fails as written.
2. **§0 Label:** cite HOP §6 for the parameter choice `Cγ>100` (one bank, roughness above `L^{100}`); §1 uses it
   for `Q∤q₀` and the bounded prime count.
3. **Form, interfaces:** HOP.md and STABLE.md are not in the tree at `5928746c6`; they sit on non-ancestor commits
   `05aa09888` and `dab8415db`, so the relative links dangle there. Make sure both notes are merged at those pins
   before export.
4. **§2:** place `Q|c` with (4) as a standing c-condition. Note that N omits Q only because `Q|B₀` in §5 and `Qg|c`
   is imposed in §6.
5. **§0:** "Partner pins provisional" is undefined. Define it or delete it.
6. **§6 (one sentence, optional):** in CHARGE §3, `D=c/g>1`, so the minimiser need not be unique. Every minimiser
   has credit `b·c`, hence the move stays whole; only the exhibited one has credit exactly c.
7. **§5 (clarity, optional):** say that the width `e=.989a` enters only RESTART's own count (12), and that STABLE's
   later stages run on their own schedule (15) unchanged.

## 4. Not checked (exact coverage)

- STABLE §8.1, the Vinogradov mean-value congruencing; I took it as given.
- The internals of STABLE §4's backward induction and of HOP §2's supply and rank deletion; I used them at
  statement level only.
- The §§10–12 last-step variant: I checked only that its §12 loss is absolute, hence compatible.
- CHARGE §3: I read the proof, but did not re-derive all of it.
- I did not verify any explicit constants (A, C, ξ, the `L^{O(1)}` exponents) beyond order-of-magnitude
  consistency.
- No numerical onset is claimed, and I did not test one.
