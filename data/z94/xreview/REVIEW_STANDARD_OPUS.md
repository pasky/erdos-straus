# Cross-lab hostile review (Opus) — z94 STANDARD at `290d51193`

Reviewer: Claude Opus (cross-lab; author Astra). Assigned commit: `290d511939c1268f4840636a375e0f7fc7379fbe`
(`notes/z94/STANDARD.md`, 99 lines; parent `f0e13f92c`). Audited the note **as of that commit** (`git show 290d51193:notes/z94/STANDARD.md`).
Dependencies: elementary divisor bound; Dirichlet; for §3 only, Dirichlet GRH (repo: Lean-checked, unrefereed, `STATUS.md` l. 29,
`notes/z84/LIT_SCOUT.md` §2); `notes/z84/GEOM_LATTICE.md` Thm 1(I) (Type I dictionary) for the §5 attribution.

**Verdict: ACCEPT as NULL (Triage NULL, STATUS delta none is correct). No mathematical error found in §§1–5.**
Two small required wording fixes (R1, R2), no proof gap. No positive ES source is claimed, and none is hidden. Nothing CLAIMED.

## 1. §2 Theorem — `p^{2+o(1)}` exceptional primes at a pinned p (PROVED, verified)

Line-by-line check:
* **Prefix.** `x<p` since `1/x ≥ T/4 > 1/p`. `4x>p`: otherwise `1/x−4/p ≥ 1/(px) > 1/(mQ)` because `mQ ≥ Q > 100p² > px`. `R=(4x−p)/(px) ≥ 1/p²`,
  `y < 3/R ≤ 3p²`, so `x,y<Q` and `Q∤B` (`B | pxy`). Count `Σ_x 3px/(4x−p) ≪ p² log p` ✓.
* **`A≠0`** (new wording): `(4x−p)(4y−p)=p²` with both factors positive and `≡3 (4)`, while all divisors of `p²` are `≡1 (4)` for `p≡1 (4)` ✓.
  (Correctly needs `p≡1 (4)`, which §1 fixes.)
* **Q divides a last slot:** `T=(4mQ+p)/(pmQ)`, `Q∤4mQ+p` ✓.
* **Exactly one.** `1/z+1/(Qh)=A/B+1/(mQ)` ⇒ `D/(Bz)=(h−m)/(mQh)`, `D=B−Az`; `Q∤Bz` ⇒ `Q|h−m`; `Q>m`, `h≥1`, omission ⇒ `k≥1`, `D>0` ✓.
  `g|B²` from `ABz=B²−BD` ✓. `gcd(k,m(m+kQ))=gcd(k,m²)` ✓, hence `Bz/g=c+mQ·D/g`, `c=m²/gcd(k,m²)` ✓.
  `D | B²−Acg` follows from `A(mQD+cg)=B²−BD`, i.e. `B²−Acg=D(AmQ+B)` ✓. Non-vanishing: if zero then `A>0`, `A=1`, contradiction as written
  (equivalently `AmQ=−B` contradicts `A>0`) ✓. For **negative A** the right side `B²+|A|cg` is automatically positive; `z=(B−D)/A=(D−B)/|A|` and `Q`
  are still determined by `(g,c,D)` ✓. All quantities `≤p^{O(1)}` (`B≤3p⁴`, `c≤m²≤p²`, `g≤B²`), so `p^{o(1)}` choices, uniformly in `m≤p` and `H` ✓.
* **Both.** `AQ/B=1/j+1/l−1/m` ✓; `abd | (a+b)mB` ⇒ `ab|mB` (as `gcd(ab,a+b)=1`) and `d|(a+b)mB` ✓; `A≠0` fixes Q ✓.
* **Polynomial bound.** `Q<Bz/(mD)<B²/m` (A>0: `z≤B−D`; A<0: `z<D`) and `Q≤2B` in the both-case ✓. Hence **no** exceptions for `Q>9p⁸/m`.
* **Two-Q count** `≪p^{o(1)}(p+p⁴/H)`: `A/B∈(−1/(mQ),2/Q]`, interval argument with `R=u/(px)` ✓.

**Independent replay** (own brute force; does not use the paper's prefix bounds): enumerate all sorted positive 4-term expansions of `T`
(greedy ranges for x,y; complete two-term solve via all divisors of `M²`), flag those omitting `mQ`; for each flagged expansion check the
identities `Bz=mQD+cg`, `D|B²−Acg≠0`, `g|B²`, `Q<B²/m` or `Q≤2B`; and separately run the paper's `(g,c,D)` / `(a,b,d)` enumeration and test
brute-force exceptions ⊆ enumerated candidates. All under `ulimit -v 2·10⁶`, each run ≤ 90 s.

| p | m | Q range (primes; progression if m=p) | exceptions | of which A<0 prefix | ⊆ paper enumeration |
|---|---|---|---|---|---|
| 5 | 1 | (2500, 4·10⁴] | 0 | – | ✓ |
| 5 | 2 | (2500, 4·10⁴] | 0 | – | ✓ |
| 5 | 5 | (2500, 2·10⁵] | 0 | – | ✓ |
| 13 | 13 | (16900, 4·10⁵] | 0 | – | ✓ |
| 5 | 1 | (5, 3000] (below H, stress) | 14 | 7 | ✓ (identities hold whenever `Q>max(m,p,y)`) |
| 13 | 1 | (13, 1500] (below H) | 87 | 76 | ✓ |
| 17 | 3 | (17, 1500] (below H) | 110 | 93 | ✓ |
| 13 | 13 | (13, 5000] (below H) | 14 | 1 | ✓ |

For `m=p` every tested Q had an expansion containing `pQ` (converse direction) ✓. The negative-prefix branch is well exercised below H
and the derivation (3) held on every instance. Above `H` the small-p runs found no exceptions; a genuine above-H exception is in §4 below.

## 2. §3 Corollary — actual GRH scope

Correct as stated: in `[X,2X]`, `X=p^{3+η}`, GRH gives `π ≍ X/(p log X)` in the class `Q≡−4^{-1} (p)` against `p^{2+o(1)}` exceptions,
proportion `p^{−η+o(1)}` ✓ (the π-version error is `O(√X log X)`; the quoted ψ-type `√X log²X` is harmless). Equivalence
"good Q has an expansion ⇔ ES(p)" ✓ (`a/Q=4/p+1/(pQ)`).
**Scope:** GRH is used *only* for the density statement in the window `p^{3+η} ≤ X ≲ 9p⁷`. By the note's own polynomial bound there are
no exceptions at all for `Q>9p⁷` (m=p) or `Q>9p⁸` (m=1), so "all sufficiently large Q in the progression are good" and "infinitely many good
Q" are **unconditional** (Dirichlet only) — the note says so. Unconditional single-modulus prime counts at `X=p^{3+η}` are not available
(Linnik-range lower bounds lose `√q` and need larger exponents), so GRH is genuinely needed for the window statement, but it contributes
nothing toward ES. **R1 (required, wording):** §0 says "§3 uses a named prime-distribution input" without naming it; per AGENTS §3 it should
read e.g. "§3 density statement rel. Dirichlet GRH (Lean-checked, unrefereed); qualitative transfer unconditional (`Q>9p⁸/m`)".

## 3. §5 Proposition — binary+binary allocation (PROVED, verified incl. boundaries)

* Binary criterion `b/Q=1/u+1/v ⇔ b|Q+1` for prime Q, `b<Q`: factor pairs `(1,Q²)` give `b|Q+1`; `(Q,Q)` gives `b|2`, also `⊆ b|Q+1`;
  negative pairs impossible ✓. `a<Q` needs `p≥5` ✓. Brute-checked for **every** `b<a` at every progression prime Q ≤ 3000/6000/25000 for
  p = 13/17/29 (0 mismatches after fixing a bug in my own checker at b=1).
* `lcm(b,c)=grs | Q+1`, `4grst−3=pg(r+s)` ⇒ `g|3`, (4) ✓. `r=s` impossible (forces `r=s=1`, `4t−2p=k` odd) ✓.
  `Q≡2 (3)` ⇒ `k|rst` (g=1: `3|Q+1=rst`; g=3: k=1, and `Q≡2 (3)` is automatic) ✓; triple `(rt, st, prst/k)` sums to `4/p` ✓.
  On `Q≡1 (3)` only g=1 occurs and `3∤rst`, so the recipe **always** fails there (sharper than the note states; optional).
* Size/count: `0<4rt−p=(pr+k)/s≤p+k/r` ⇒ `rt≤(2p+3)/4`, `s≤pr+3`, `Q≪p³` ✓; `min(r,t)≪√p`; fixed r: `4rt−p | pr+k`; fixed t:
  `(4rt−p)(4st−p)=p²+4kt` ✓ ⇒ `≤p^{1/2+o(1)}` tuples, hence Q's ✓. Valid for composite Q "under the divisor tests" as scoped ✓.
* Replay: full tuple enumeration equals the brute-force set of allocatable progression primes for p=13 ({29,107}), 17 ({89}), 29 ({239}).
  Tuple counts 14 / 44 / 60 at p=1009 / 100049 / 1000033 (all ≪ √p); every `Q≡2 (3)` tuple gives a valid triple, every `Q≡1 (3)` tuple fails.

**Stress example** ✓: `4·133·2440·2−1009·2573=3`, `gcd(133,2440)=1`, `Q=649039` prime (author's replay command rerun: `True 2`),
`Q≡1 (3)`, `(4Q+1)/1009=2573`, `prst≡2 (3)`. Correctly described as not a failure of ES or §2 (here `Q<100p²`).

**Type I attribution** ✓ against `GEOM_LATTICE` Thm 1(I), triples `(ebd, edt, p·ebt)` with `d(4ebt−1)=p(b+t)`:
k=3 (g=1): `3|t` forced (if `3|r` then `3|p(r+s)` ⇒ `3|s`, contradicting coprimality), `t=3e`, map `(e,b,t,d)=(t/3,r,s,3)`;
k=1 (g=3): `(e,b,t,d)=(t,r,s,1)`. Machine-checked on all tuples at the three large p. The converse also holds (coprime Type I with
`d∈{1,3}` and `Q:=d'·bte−1` prime gives an allocation), so §5 is exactly a re-encoding of Type I `d∈{1,3}` — consistent with the note's
"cannot be treated as a general source". (Optional: note GEOM's `t` ≠ §5's `t`.)

**R2 (required, wording).** §5 is titled/introduced as "below the transfer scale", but its Q range up to `≍p³` exceeds `H=100p²` for
large p. Replayed counterexample to the phrasing: p=1000033, `(g,r,s,t)=(3,50006,574800577,5)` gives **prime**
`Q=431152164801929≈4.3·H`, `Q≡2 (3)`, with the four-unit expansion `Σ 1/((Q+1)/b), 1/(Q(Q+1)/b)` (b=3r, 3s) omitting `pQ` — a genuine
**two-Q exception of §2 above H** (`Q≤2B` ✓), paid instead by the §5 non-deletion triple. Not an error in any theorem (the both-Q bound
`p^{1+o(1)}` allows it), but the heading should say "at scales `Q≪p³`" and it is worth one sentence that §5 constructions populate
the §2 exceptional set (so the exceptional set above H is not empty in general).

## 4. Other items
* §1 citations exist (`CONDITIONAL_ES`, `LONGSHOT_FIBRED`, `Z53_HCHYP`, z90 `BRIDGE`, z91 `HEIGHT`). §4 F2: 8/131, 8/241 have no
  three-term solution (rechecked), so the numerator-blind transfer gives *no* four-term expansion of `8/p+1/(mQ)` for large Q there — consistent
  with FRONTIER l. 128–130. F1/F3/F4 rows read, deductive, no overclaim.
* **No positive source:** §3 "Limit" and §5 "Decision" state the missing forcing step; nothing implies ES even conditionally ✓.
* **Prior work (repo only):** no earlier repo note found on the `4/p+1/(mQ)` deletion rigidity (`git grep` for the construction/phrasing);
  closest is `ES_CONNECTIONS_TODO` Z2057 (merging 4 terms to 3 ⇔ ES, circular). The rigidity is in the spirit of classical denominator
  bounds for k-term Egyptian fractions; priority against the literature **not** checked (no survey per brief).

## 5. Not checked
External literature/priority (incl. Erdős #304 numbering and Vose's bound); precise GRH error-term constants; no Lean. Small-p replays
only (p ≤ 29 brute force; tuple-level checks at p ≤ 1000033); scratch scripts in `/tmp/opusrev/` (not committed, per brief).

## 6. Summary for promotion
Main theorem (§2) and secondary Proposition (§5): **PROVED, accept**. §3: correct, CONDITIONAL on Dirichlet GRH only for the window
density; qualitative part unconditional. Triage NULL / STATUS delta none: agree; at most a FRONTIER §6 one-liner ("prime-denominator
perturbation `4/p+1/(mQ)`: deletion rigid outside `p^{2+o(1)}` Q, exceptions `Q≪p⁸/m`; forcing step missing; binary+binary = Type I d∈{1,3}").
Required: R1, R2 (wording only).
