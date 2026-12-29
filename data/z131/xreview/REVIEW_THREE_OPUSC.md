# Hostile cross-lab review C of z131 THREE at `4691c6d4f`

Reviewer: Claude Opus (side agent z131-rthreec). Author: Astra. Internal only, not refereed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are to form and dependency bookkeeping. I found no break in the composition.
**Triage: NULL**, as the note proposes. STATUS delta: none. No CLAIMED proof, and no major flaw.

Scope of the verdict: THREE is an assembly note. I accept that, on paper and under the inputs it cites, a third strict
whole-debt transfer `(bs,c)→(cj,z)` follows at each sufficiently large hard p. This rests on two conditions. The first is
the three determinant estimates INTERSECT (1), INTERSECT (9) and SIDESTEP (4). The second is the stack they rest on:
Hughes's proof internals, Dirichlet GRH, COVER, CHARGE and the MESH/MANY/REACH moment machinery. I did **not** audit
the proofs of (1), (4) or (9).

## 1. What I read and checked

| item | pin | depth |
|---|---|---|
| THREE | `4691c6d4f` | whole note, line by line |
| REACH | `8db1013c0` | whole note. (A), (B), (2)–(7), §3 locks, and the distinct-b and distinct-c bookkeeping were re-derived |
| SIDESTEP | `c8f7eced4` | §§0–4, 6 and 7 line by line; §5 read for its interface only (the lengths, the β-classes and the dependencies) |
| INTERSECT | `22980de09` | §§0–2 and §6 (the star lemma and its **corollary**) line by line; §§3–5 and 7–10 read for structure only |
| MANY | `889501821` | §§1–2 (the (H) interface) and §6 line by line; §§3–5 skimmed |
| MESH | `dd56f954c` | §§0–1, including the (4) deletion interface; §§2–5 not read |
| REGISTER | `bb6b9af85` | §§1–3 (the arbitrary ξ and the synthetic law); §4 skimmed |
| WIDE | `eab23f878` | only the diff from `643c46606`, restricted to §§0–3 and 7 |

I also diffed INTERSECT `23d29bcd8`→`22980de09` (§1 is unchanged) and REACH `454061169`→`8db1013c0` (only §4 was added;
(B) is unchanged).

**Not checked:** Hughes itself, COVER, CHARGE, CORREL, COSINE, MESH §§2–5, MANY §§3–5 in detail, and the analytic
proofs of INTERSECT (1)/(9) and SIDESTEP (4). The diff of THREE's lane over `a0563abc2..4691c6d4f` contains only
`notes/z131/THREE.md`; there are no scripts or data.

**Replay.** I ran one bounded `uv` script (under 1 s, `ulimit -v 1e6`, scratch directory from `mktemp -d`) on the constants:
* `.5−(ℓ−.68)−.07 = .41685 > .405`;
* `min_v 𝒟(v)+min(v,.9)ℓ = .5`;
* `.9ℓ = .6238`;
* `.995ℓ = .68968 > .686`;
* `𝒟(.2) = .47811 > .47`;
* `𝒟(2)+.004 = .390294`;
* `.390294+1.40 = 1.7903 < 1.80`;
* `tℓ−1 ≤ 𝒟(t)` and `2(tℓ−1) ≤ 𝒟(t)+1` hold with equality at t=2 and t=4 respectively.

I also checked the remaining inequalities by hand:
* `.399 > .3903` gives the tuple-loss margin, about `L^−.009`;
* `I>1.80` implies `I−Δ ≥ (I−1)/2 > .40`;
* `N′L^−.686 ≤ 2XL^−.006 < XL^−.005`;
* `z < 2XL^−.005 < X/4 < c < X/2 < X < b < H/4`, so every arrow is a strict decrease.

## 2. The chain, interface by interface

**(a) First two moves: MESH plus MANY gives REACH (A).**
* `B=D≤L^{.004+o(1)}≤L^.01` and `b≡0 mod D`, with D built from primes in `(w²,2w²]`. These match MESH §1's explicit remark, and MANY's `[w²,2w³]` range is a superset.
* `g₀=1` satisfies `log g₀=o(d_*)`.
* MANY's (H) is a special case of INTERSECT (1), checked parameter by parameter:
  * `4suB ≤ 4L^{1.39+.01} ≤ L^10`, since `z=2^{w−d/3}≤L^ℓ`;
  * `g|D ≤ L^10`;
  * `0<|ν|≤z≤L`;
  * `x≍Xsu∈[p^.049,p^.051]`;
  * the m- and k-lengths `≥X^.18/2` and `≥Z₀/2` both exceed `x^{1/(2w²)}`;
  * `𝓜*` sits inside INTERSECT's 𝓛, since `L^{1−η}=L/exp(w^.98)`;
  * the marks from `b=0` and `b²=−4pg₀` lie at `t=−u` and at the roots, avoiding `0` and `−ν` exactly because the factors of `1+64pg₀s²` and `1+64pg₀u²` are excluded;
  * Φ is a Boolean function of the marks, and ξ is multiplicative.
* MANY's failure weight `2^{−2d/3+o(d)}+O(L^{−2+o(1)})` is `≤exp(−κd)`. This is what REACH (A) and MESH (4) need.
* The deletion allowance `exp(−cd_*)` is smaller than `ν(A)≥exp(−w^.98−…)`, but only asymptotically: it needs roughly `w^.02>log w/(.002c)`. The note already says this is numerically vacuous.

THREE's claim (a) holds.

**(b) (FR) ⇐ INTERSECT (9) via the §6 corollary.**
* *Lengths.* On the s side `m=uP` lies in `[exp(L/exp(2w^.98)), L·exp(O(wL/exp(w^.98)))]`. This range is inside `[exp(L/exp(3w^.98)), exp(L/exp(.5w^.98))]`, because `w·exp(−w^.98)=o(exp(−.5w^.98))`. The upper-subinterval test is exactly what keeps `M` above the floor, so it is essential, and THREE correctly insists on it. Also `N′=x^{1−o(1)}`.
* *Roughness of β.* `P₁−Λ_Z` and `χP₁` are supported on Z-rough k, and `log Z=.05L/w²>(log x)^.95`. After dividing by L both are 1-bounded, since `c_Z/L≍w^{−2}`.
* *Marks.* C consists of `t≡−u`, from `c≡0`, together with the two roots of `c²+4pg`, where `c=(t+u)/(4su)`. The case `t=0` corresponds to `c=1/(4s)` and `t=−ν` to `c=1/(4u)`. The exclusion of factors of `1+64pgs²` for `s≤L` removes both. Also `r∤4su`, `r∤pg` and `r∤ab` (bands are excluded), so W is literally shared: `r|ah′ ⟺ r|h′`.
* *Coefficient.* `F=α_m(C)ξ_a(C,W)·conj(α_{m′}(C′)ξ_b(C′,W))` has exactly the dependence `F_{m,m′,a,b}(C,C′,W)` that (9) allows. It is bounded by 1, and the Perron powers `m^{it}`, `k^{iτ}` are absorbed into α and β.
* *Mean law.* SIDESTEP §6 takes W to be Bernoulli(1/r) and draws C and C′ independently given W, with t uniform off `−ν` and no C-hit at a W-hit. (9) uses three independent records instead. The per-prime total variation is `P(W)·O(1/r)+|1/(r−1)−1/r|·O(1)=O(1/r²)`. Summed, this is `O(L^{−10⁹})` per edge, against an absolute raw mass `≪xYL^4`. Expanding `Q^mean` gives exactly `E_W E_{C|W}E_{C′|W}F` per raw pair.
* *Jensen step.* `Q^mean ≤ E_{C,W} Q_Y(α(C),ξ(C,W))`, which is `≪xYL^{−5000}` by (4), since (4) holds uniformly for arbitrary 1-bounded α and ξ.

THREE's claim (b) holds as stated.

**(c) Getting (H) from (FR) and (4): SIDESTEP §7, Single convention.**
* *s side.* The factorization is unique: `m/u` is the prescribed list, and a Z-rough k forces avoidance everywhere else. Integrality comes from the unit class of k mod `4su` (`≤L^10`). Everything that depends on e (the first `d=min(vw,⌊.9w⌋)` primes of M dividing c) is a function of C. Here `r∤c` for `r|n_s`.
* *u side.*
  * `n_u=a·(h′/s)`. Band-freeness of `h′/s`, exponent one, "no other primes ≤Z", the prime or rough weight on the giant cofactor, and `χ(h′/s)` all go into γ, which Cauchy removes.
  * The split symbols at `r∈W∩M` and at the band primes of a go into ξ, and so does `χ(a)`.
  * Using W in ξ is allowed: W is a residue observation, not arbitrary access to h. This disposes of the SIDESTEP §4 bullet-3 worry.
* *Bound.* Cauchy gives `≪(x/Y)^{1/2}(xYL^{−1000})^{1/2}=xL^{−500+o(1)}`. The external losses are:
  * `(L/c_Z)²=O(w⁴)`;
  * at most `L²` pairs of subset indices;
  * `O(L)` dyads;
  * `x/|V|≤L^{1.36}`.

  This gives `≪L^{−100}` per pair, and summing over at most `L^{1.36}` pairs fits the `O(L^{−10})` slack in (H).

**(d) Getting (B) from (H): SIDESTEP §§1–3.**
* `A_s+E_s=I_s∑_e M_{se}P₁(k)(1−χ(n_s))/c_Z ≥ 0`. A positive value forces k prime and `χ(n_s)=−1`.
* Since `n_s≡3 (4)` and `n_s≡−1` modulo each `r|e|c`, reciprocity gives `(e/n_s)=1`.
* With `p≡1 (4)` we get `(−p/n_s)=1`, so k splits as well.
* `n_s` is squarefree, so Hensel is not even needed. There are `⌊w⌋≥⌊.995w⌋` exact M-primes, and `j=s≤L^.68`.
* *Chebyshev.* The exception count is `π L^{.07}/(Sa)+L^{−10}/(Sa)²`. Here `Sa≥L^{.68−ℓ+.2ℓ}>1` for `v≥.2`, which reproduces SIDESTEP (1). The additive term `XL^{−7}` fits (2) whenever `I≤6.59`.
* *Tiny π.* For extreme v, π can be as small as `L^{−300}`; the absolute errors then dominate and are absorbed by the additive term. This case is handled correctly.
* *Margin.* The saving is `.4169>.405`.

**(e) REACH §§2–3: no independent-selection assumption, COVER, and the locks.**
* `T_g(E)` counts **all** tuples, so an adversarial choice of one tuple per b is covered.
* *Exception budget.*
  * profiles with `I≤1.80` cost `L^{Δ−I−.405}≤L^{−.405}`;
  * profiles with `I>1.80` cost `L^{−(I−1)/2}`;
  * cells with `v<.2` are handled by (7) and `𝒟(.2)>.47`;
  * cells with `v>100` are handled by the tail bounds.

  In total this is `O(XL^{−.399})`, which is less than `XL^{−.3903}` available b.
* *Multiplicity.* Each good c receives at most `L^{1.40+o(1)}` tuples, so there are at least `XL^{−1.7903}` distinct good c.
* *Lift.* `(F,a,y)=(cj,e,z)`, with e squarefree and dividing c. Then `(V′,z)=1` because `z<p`, so the debt is z and the credit is cj.
* *Lock.* The CHARGE §3 lock applies with `Gu²≤(cjz)²≤p^{.2+o(1)}`.

The claims hold.

**Missing lemma?** None found at the interface level. Every hypothesis consumed downstream is supplied upstream with
matching parameters. The prime ranges, bands, marks, ν, the classes mod `4su`, x and M all match, and so do the β support
and normalization, the mean law and the cell Φ.

## 3. Required fixes, by location

1. **§0 Result** says "the two marked determinant estimates". The conclusion actually needs **three** analytic estimates:
   INTERSECT (1), INTERSECT (9), and the unmasked SIDESTEP (4). The last is the newest, with a short M and a
   prime-minus-rough β. The Label names (4), but the Result understates the dependency. Reword it.
2. **§0 Label and §2 pins.**
   * Of the notes THREE links in the tree of `4691c6d4f`, MESH, MANY, INTERSECT, REACH and SIDESTEP do not exist; COVER
     and CHARGE do. THREE does not link WIDE, REGISTER or CORREL at all, although SIDESTEP §5, on which (4) depends, uses
     them.
   * The phrase "pins … before final edits" is ambiguous.
   * Fix: give explicit pins for every dependency, including COVER, CHARGE, REGISTER `bb6b9af85`, WIDE and CORREL
     `48288297a`. State that the links resolve only after integration.
3. **WIDE pin drift.**
   * SIDESTEP §5 and INTERSECT §2 were checked against WIDE `643c46606`; REGISTER pins WIDE `a772426e7`.
   * The director's pin is WIDE `eab23f878`. That version revised §2.1 (a "growing-K replacement for (4.5)" with an ε
     term) and §2.3 (arc width `T/(|ν|Y)`).
   * I spot-checked that the new ε and `B_*^{K/2}T³f^{−1/2}` terms are still `o(U^{−950})` at INTERSECT's parameters
     (`U=L^300`, `K=⌈w^.3⌉`, `J=⌊e^{w^.8}⌋`, `R=⌈e^{w^.86}⌉`, `f=e^{e^{w^.7}}`), but only asymptotically: `w^{1.1}/2>285000w`
     needs `w≳10^57`.
   * Fix: THREE should record which WIDE version (4) and (9) are checked against, or note that the newer version
     strengthens rather than changes them.
4. **§2, "Final sign test"** (clarity, not substance). State explicitly the following:
   * 𝓛 is taken to be `M_g` with the band and `1+64pgs²` deletions;
   * exponent one, "no other primes ≤Z", band-freeness of `h′/s` and the giant-cofactor weight all sit in γ, never in F;
   * W enters F only as the shared residue record.

   These are the points that make (9) applicable and that defuse SIDESTEP §4 bullet 3.
5. **§0 Review** should cite the review files once they exist.

There are no fixes to labels or scope beyond item 1. CONDITIONAL, NULL, "numerically vacuous" and "no debt one / ES" are
all accurate. The F1–F4 screens are adequate, because the negative product bit `χ(n_s)=−1` is impossible at an odd
unit square.

## 4. Residual risks (not defects of THREE)

* **(9) is new and unreviewed.** INTERSECT §§6–10 has "Review: none" at `22980de09`. The shear/star argument (§§7–10)
  carries the whole short-M centering, and with it the third drop. It needs its own cross-lab audit before any promotion.
* **(4) is also unreviewed.** SIDESTEP §5 compares primes with rough numbers at a very short M using Hughes's internals.
  Its labels pin older notes.
* **Distinct-c margins are thin.** The distinct-c count has margin about `L^−.0097`, and the tuple loss about `L^−.009`.
  Both are fixed exponents, so this is fine asymptotically, but any upstream loss of `L^{.01}` would break them.
