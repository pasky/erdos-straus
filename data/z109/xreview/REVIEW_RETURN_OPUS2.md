# REVIEW_RETURN_OPUS2: independent hostile review of RETURN R2

Reviewer: Claude Opus, z109, independent of `REVIEW_RETURN_OPUS.md` (ba322727f, R1). Exact range:
`main(022a2180d)..74cf600dc4bc7216661d00e319cd427f9bcfe980`. This is two commits, each touching only
`notes/z109/RETURN.md`, with no scripts or data. I focused on R2 = `02301bb80..74cf600dc`, which changes §0 and adds
§§8–10. The note was read with `git show`. Nothing was checked out or merged, and author files were not edited.
Dependencies were read on main: `notes/z108/GEOM.md` §§1–4 and 8 (Opus-accepted in z108, 68bc78d6e) and RETURN §2
(R1, accepted in ba322727f). R1 was not re-derived.

## Verdict by named claim (at 74cf600dc)

| claim | verdict |
|---|---|
| **§8 height-free contact theorem.** Two-pole rows with `j→1` profinitely, no ceiling, `t₁,t₂≥P^{-o(1)}`, and a moving bounded-degree small-height F with `|F(v)|≤P^{-δ}` force `ht(v)=o(H)`, `k₁=P^{o(1)}` and `F(v)=0` eventually | **ACCEPT, CONDITIONAL on (V) = GEOM (4)** |
| §8 corollary: GEOM §1 A and B ⇔ E(h,p) without the ceiling | **ACCEPT, CONDITIONAL on (V)**. The one-pole branch of GEOM §2 indeed uses no ceiling (checked: `Db_P=a'X_P`, `D∣a'²P`, `p∤D` from the sector). Specialization still uses A's phase versus L. |
| **§9 Gauss-norm Laurent lemma** (forces `r=d`, then constant ratio) | **ACCEPT.** It is elementary given the Laurent form (7), and (7) itself rests on (V). Every step was re-derived (below) and the identities were replayed. |
| **§10 elementary square gap** (10): small rational target, `δ>1/2`, no phase, no ceiling, no (V) | **ACCEPT** (elementary). Identity (10) holds symbolically and exactly on all enumerated rows. There is one compressed step (SHOULD 1). |
| **§10 natural precision.** `‖t(j)−t(s)‖≤P^{-1+o(1)}`, `s/j→1`, first phase only ⇒ `k₁,k₂=P^{o(1)}`, `v=w`, `A+B≪_η p^{s−j}` | **ACCEPT, CONDITIONAL on (V)** (through §8). |
| §10 near doubling (equal ratio, `s=2j+o(j)` ⇒ `ht(v)=o(j)`, both k subpower) | **ACCEPT, CONDITIONAL on (V)**. Both signs of `s−2j` were checked. The note correctly disclaims equality from contact alone. |
| §0 label, scope and triage | Correct in substance: CONDITIONAL on (V), no existence at a prescribed prime, BARRIER-SCOPED, STATUS delta none. See SHOULD 3. |
| §10 screen paragraph | **ACCEPT.** "No counter-escape at 8/131, 8/241" is a logical consequence of the theorem under (V), not a computation, and is worded as such. No ES or all-large-p claim is made. |

**No MUST fixes.**

## Proof audit (focus areas)

**§8 setup without the ceiling.** The integer coordinate satisfies `P∣hu−1`, so `t≤h/(P−1)`, and it is third. From
`v^{±1}≤P^{o(1)}` we get `(A+B)/√(AB)≤P^{o(1)}`. With `AB≤(1+k₁P)/h` this gives `k₁≤P^{1+o(1)}`, `u₃≤P^{2+o(1)}`
and `u₁,u₂≤P^{o(1)}` with denominator P. Heights on X are therefore `≍H`. The count is O(1) because the u's are
integral off p. Correct.

**Moving blowup.** The minimal locus has relative dimension 2 over its coefficient image B, so it equals `B×X`. Take
the retained irreducible factor f over `ℚ(B)`. It is separable, and discarding the root 0 and using the true
homogenization keeps it off the two third-edge vertices. On the generic fibre the centre is reduced in the smooth part
of D₃, so the log discrepancy is `2−1=1` and `K'+D'_{red}∼π^*(K+D)+E=E+pr^*K_B`. Discriminant-locus failures of
reducedness are vertical and are absorbed by the §2 rule. Archimedean generators `t₃≤h/P` and `|f_h|≤P^{-δ'+o(1)}`
give `h_E≥min(1,δ')H−o(H)`, so (V) gives a contradiction. Relative dimension 0 gives heights `o(H)`.

**Relative curve and boundary points.** The p-adic test for the vertex is the GEOM §4 test. The Nullstellensatz step
for an open third-edge point also covers the case where the chart meets `t₃=0` emptily (then `1∈I+(t₃)`). This gives
r≥2 and hence `g=0`, `r=2`, with both points K-rational. In (7), u₁ and u₂ are polynomial, u₃ is a polynomial in 1/T,
and `l=d` follows from the p-adic orders. Correct.

**§9, re-derived line by line.**
* `τ=T_iY_i` has height o(H) by the three place estimates. The phase `d∣j−1` makes `Y_i` rational.
* The higher terms at `Y_i` have p-order `≥(j−1)/d−o(j)→∞`. So `X_m(0)` and `X₁(0)+X₂(0)` are p-units, `K(Y_i)≡1`
  and `ord_p c=1`.
* The leading coefficients are positive by real dominance. This uses `f_m(0)≠0`, which holds because the open-edge
  point has finite nonzero `u_m`.
* The reciprocal identity holds (replayed). Then `K∣λA+μB` follows from `(K,1+cY^dK)=1`, and `D` is prime to `AB`
  because `(A,B)=1` and `μ,λ≠0`. Hence `M=DE` and (8) holds, with all constant terms 1.
* The degrees are `deg D=a−b` and `deg E=d+b−2a`.
* Gauss norms: `‖D‖‖K‖≤max(‖A‖,‖B‖)≤‖ABE‖=max(1,p^{-1}‖K‖)`, so everything is p-integral. Reduction mod p gives
  `≡1`, since the units of `F_p[Y]` are constants.
* The `Y^d` coefficient `c` has p-order exactly 1, so one of A, B, E has degree ≥d.
* Case b>0. Then `a≥b>0` forces `a=b=d` and `D=E=1`, and identity (9) follows (replayed).
* Sign. `lead(U)lead(V)=lead(hZ)>0` and `lead(X_m)>0` give `X₁(0)X₂(0)>0`, hence `C=c²λμ>0` with `ord_p C=2`. By
  Capelli `Y^{2d}+C` is irreducible: an odd prime q would need `ord_p C≡0 mod q`, `−C` is not a square since `C>0`,
  and `C=4b⁴` is impossible since `ord_p C=2`. The note's own argument is also correct. This gives a contradiction.
* Case b=0. Then `1+cY^d` is p-Eisenstein, so `A=B=1` and `v=X₂(0)/X₁(0)` has small height.

**The sign step is load-bearing.** Replay 4 exhibits a formal family at p=5, d=1, r=2d=2: `λ=4/3`, `μ=−1/3`,
`c=5`, `A=1−5Y`, `B=1+10Y`. It satisfies (8), every p-adic normalization and `K(0)=1`, but `hZ=1+5Y−50Y²` has a
negative leading coefficient. So positivity of u₃ at the real place, not p-adic integrality alone, is what kills
`r>d`. The note uses this correctly.

**§10 square gap.** The identities `LAB=PQ+d` and `(LA−P)(LB−P)=P²+Ld` hold, and (10) holds symbolically. Both
brackets are integers, and the second has size `≥P/2` because `|(b−a)LΔ|≤P^{1−δ+o(1)}`, so `X²−Y²>0` forces
`X²−Y²≥P`. For the right side to be `≤P^{2−2δ+o(1)}`, the term `Ld` needs **`Q≥P^{δ−o(1)}`** (from `1≤|Δ|≤QP^{-δ+o(1)}`).
That gives `k≥P^{2δ−1−o(1)}` and so `Ld≤P^{2−2δ+o(1)}`. The bound `Ld≤P^{1+o(1)}/k` alone gives only `P^{1+o(1)}`
(SHOULD 1). The result is valid.

**§10 natural precision.**
* The shifts `a,b` are p-units only because `s>j` strictly; the note assumes `j<s`. Their size is `P^{o(1)}`.
* The identity `a t₁t₁'+b t₂t₂'=QP(t₃'−t₃)` was replayed exactly. Expanding gives `h/k₂−Qh/k₁+O(Q/P)`.
* The `k_i≤P^{1+o(1)}` bounds come from the first paragraph of §8, applied row by row. After the subsequence
  extraction F is nonzero, and §8 applies at the first order with the first phase only.
* (10) at order s with δ=1−o(1) then gives `w=v`. Next, `AB∣Qk₂−k₁`, which is nonzero because `p∣Qk₂` and `p∤k₁`.
  Hence `A+B≪_η Q`.
* One-pole branches. GEOM §8's fixed rational target from a one-pole second row uses (2) with `D∣a²`, and no ceiling
  is needed. Correct.

**Near doubling.**
* For `s≤2j` multiply by `p^s`; for `s>2j` multiply by `P²`. In both cases
  `k₁²P²+k₂p^s≡1−1≡0 mod AB` and `p∤AB`, so L is an integer (replayed on 657 actual pairs).
* `L≤P^{o(1)}` follows from `k_i≤Q`, `AB≍_η Q²` and `c_i=P^{o(1)}`.
* The error term `c₂k₂/(LQ²)≤P^{o(1)}/Q`. The lower bound `AB/Q²≫_η 1` gives `d₀=P^{o(1)}`.
* Then `F(v)=v−z(v+1)²` with `z=c₁/(Ld₀²)` is an instance of §8, which contradicts `Q≥P^ε`. Correct.

**Torsion and gaps.**
* The phase is used only for `d∣j−1` in §9 and for the order of p mod `hAB` at specialization. Both are first-order
  only.
* No R2 statement extends to bounded multiplicative gaps without the ceiling. §0 Scope says exactly this ("not for
  general positive rates"), and R1's bounded-gap theorem keeps its ceiling.
* R2 does not change any R1 statement. The equation labels (7a), (7) and (8)–(10) do not clash with R1's (1)–(6).

## Independent replay

`data/z109/xreview/rev_return2_replay.py` (sympy and exact integers, about 9 s, under 300 MB):
`ulimit -v 3000000; timeout 600 uv run --offline --no-project --with sympy python rev_return2_replay.py`. It reports
**ALL OK** on the following checks:
1. the §9 reciprocal identity;
2. identity (9);
3. irreducibility of `1+CY^{2d}` on a grid (`p=5,7,11`, `d≤6`, C including squares and 4×squares, with a negative-C
   control that does factor);
4. the sign-step counter-family;
5. identity (10) symbolically, and exactly on **all 386** two-pole rows with `h=4,8`, `p=5,7`, `P≤2·10⁴` and
   **`k≤3P` (beyond the ceiling)**, against every target of height ≤12;
6. the shift identity (200 random cases);
7. near-doubling integrality (657 equal-ratio pairs, `|s−2j|≤3`).

Item 5 also shows that the "eventually" is not effective at small P. At `P=3125`, `k=491`, `A/B=269/713` lies within
`P^{-0.756}` of 3/8 with `Δ≠0`. This is consistent with the theorem, since the constants `4ab(a+b)²` dominate. Nothing
here tests (V) or any limit statement.

## Non-covered dependencies

* (V) itself (GEOM §3 (4); no Lean audit).
* GEOM §§2–4 and 8 (z108-accepted, not rederived beyond the ceiling-free checks above).
* RETURN §2 framework (R1 review).
* `notes/z109/INVERT.md` is cited but exists neither in the range nor on main.

## Prioritized fixes (author follow-up; none blocking)

* **SHOULD 1 (§10, square gap):** add the line "`|Δ|≥1` forces `Q≥P^{δ−o(1)}`, hence `k≥P^{2δ−1−o(1)}` and
  `Ld≤P^{2−2δ+o(1)}`" before "The right side is positive and `≤P^{2−2δ+o(1)}`". As written, the displayed
  `Ld≤P^{1+o(1)}/k` only gives `P^{1+o(1)}`.
* **SHOULD 2:** the reference to `notes/z109/INVERT.md` dangles (as PAIR.md did in R1). Pin a commit or drop the
  pointer.
* **SHOULD 3 (§0):** say that §9 is elementary *given* (7), which needs (V), and that §10's square gap is
  unconditional (no (V), phase or ceiling). Mention fixed delay alongside nonlacunary at natural precision. Optionally
  list near doubling.
* **NIT:** in §9 cite Capelli for `1+CY^{2d}`. Note that the positivity step is essential (replay 4 counter-family).
  In §8 say explicitly that the non-reducedness of the centre over the discriminant locus is vertical.
