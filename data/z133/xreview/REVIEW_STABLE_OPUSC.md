# Review C of z133 STABLE (Opus, hostile, cross-lab) — pin `85b81ec76`

Reviewed: `git show 85b81ec76:notes/z133/STABLE.md` (119 lines) and `git diff b6ba9dc87..85b81ec76`. The diff touches
only `notes/z133/STABLE.md` (15+/11−): there are no lane scripts or data. I did not read the pending Opus A/B reports.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording, citation and label hygiene only. §§1–4 survive a line-by-line hostile
re-audit at fixed R. The repair of the dropped B factor (per-stage banks `B_i` with `n_{i+1}=⌈100 w n_i⌉`) is correct
and sufficient. I found no gap in the main deduction.
**Triage:** NULL (pointwise partial transfer) agreed. **STATUS delta:** none agreed. This is not a proof of ES or of any
listed relaxation, and nothing here is CLAIMED.

## 1. The repair (the reason for this re-audit)

The edge count at a failed full-span parent was redone by hand.
* A failure has, for some choice (type, g, root class), at least `c·M` discarded children with
  `M=K_{i+1}/(B_{i+1}K_iL³)`. This follows from (5) with `q=k_i∈(K_i,2K_i]` and the threshold `M/L`.
* There are `U_{i+1}K_{i+1}/B_{i+1}` discarded children in total, and each has at most `L^{o(1)}` (parent state, α, g,
  root class) preimages.
* Hence `#failures ≤ U_{i+1}K_iL^{3+o(1)}`. Dividing by `K_i/B_i` gives `U_i ≪ L2^{−n_i}+B_iL^{3+o(1)}U_{i+1}`.

The `B_i` factor is genuine. With a common bank it would be `B≈L^{20n}`, which `2^{−n}` cannot beat, so the
b6ba9dc87 recursion was indeed wrong.

The new induction holds:
* The base case is `L2^{−n}≤e^{−.5n}` because `n≥100w`.
* The step uses `log B_i≤2w+O(1)+n_i(20w+log2)≤31wn_i` and `.5n_{i+1}≥50wn_i`, which give `≤−19wn_i`.
* The induction gives `U₀≤e^{−50(R+1)w}=L^{−50(R+1)}=o(L^{−16})`.

The new banks remain harmless downstream:
* `log B_{R−1}=O_R(w^{R+1})`, so `B_i=p^{o(1)}` (needed for `N=p^{e+O(η)+o(1)}`, for the dyad step `P≪F` in (7) and for
  the CRT counts).
* There are `≫L^{20}/w` primes in `(L^{20},2L^{20}]`, which is far more than `n_{R−1}`.
* `q=k_i` is rough through `p^{ρ_i}>L^{30}`, so it is coprime to `B_{i+1}`. The diff makes this explicit.
* The sieve moduli at stage i+1 are `≤p^{η_{i+1}}` with primes `≤p^{ρ_{i+1}}<p^{ρ_i}`, so `(q,A)=1`.
* The inverse multiplicity is `(n_i+2)^{O(1/ρ_i)}·2^{3/ρ_i}·2^{1/ρ_i}=L^{o(1)}` for fixed R.
* In the launch, `B=B₀` and Q is common to all banks, so `t≡1 mod Q` still gives `Q∤(t+1)/4`. The other primes of `B₀`
  exceed `(t+1)/4`.

The exponents in (1) were re-derived. All of the following hold:
* `X_{i+1}/K_i=p^{δ_i/2}=p^{e_{i+1}}`;
* `K_{i+1}>2K_i`, because `δ_i/2>δ_{i+1}`;
* `k_i<b_{i+1}`;
* `b_i/b_{i+1}>p^{δ_i/2}/2`;
* the threshold `p^{e_{i+1}−δ_{i+1}−o(1)}>p^{e_{i+1}/2}`.

The claim "factor two needs `log p>2^{80/a+1}log4`" is correct (`δ₀=2^{−80/a}`).

## 2. Line-by-line checks of §§1–4

**§1 (lift algebra).**
* `G=x_i/g`, `u=gc` give `T+4Gu²=T+4x_igc²≡T+pgc² (mod k_i)`, which is `1+αgc²` up to the unit p (for II). The gcd is
  `(gc,g)=g` exactly, the credit is `x_i` and the debt is c, so DILATE (1) holds with `e=1`.
* "Not minima": the least representative of ±c mod `k_i` is a valid cheaper lift with the same g.
* The level stays direct: `k_i≡−p≡3 mod 4` and `(x_i,k_i)|p`.

**§2 (5)/(6) (the core analytic step).**
* Phase: `f^{(D)}∝C(qA)^D/m^{D+1}≍FN^{−D}`, with the constant `2^{O(D)}` depending only on (a, R).
* `D−(1−a_i)/e∈(.5,1.5]`. The window `[p^{−1.55e},p^{−.4e}]` follows with `H^{D−2}≤p^{e/100}` and the `(D+21)η`
  slack.
* The second-derivative test saves `≥p^{.2e}` (since `1/√λ≤p^{.775e}`).
* The Weyl–vdC iteration is dominated by `1/H` and gives `p^{−e/(100D2^{D−2})}`. Erdős–Turán with `H_ET=p^{20η}`
  gives discrepancy `p^{−19η}`.
* Main term versus error: `p^{−δ}/(4J)` against `p^{−18η}`. This is fine because `δ=η²`. It is also the real reason
  for choosing `δ=η²`.
* Densities: `2/r−1/r²` for `r|2B` and `3/r−2/r²` otherwise. Machine-checked below.
* p is ≡1 mod 3, 5, 7, 8 in all the listed classes, so `Q≥11` and r=3 is never a bank prime. The local factors at 2 and 3
  are `1/4` and `2/9`, which is fine.
* Sieve remainder `≤p^{η+o(1)}·Xp^{−18η}/(Bq)`, which is within the claimed `Xp^{−15η}/(Bq)`. Dimension-3 lower
  fundamental lemma at `s` large: standard.
* Uniformity in z (any unit class mod q) holds because the main term is class-free and the error is uniform in `m₀`.

**§3 (7).**
* Jacobi reciprocity: `(r/k)=(−k/r)=(p/r)` because `k≡3 mod 4`. Machine-checked below. It gives `(Q/k)=−1`.
* Full span is equivalent to having no squarefree `h|rad k`, `h>1`, with `(r/h)=1` for all bank r. Then `h<k` (trivially
  if k is not squarefree, by Q if it is), and `f=min(h,k/h)∈[p^ρ,√(2K)]`.
* The f-profile is either all +1 or `(p/r)` (Jacobi multiplicativity in the denominator).
* Per dyad there are `≤2·2P2^{−n}(F/4P+1)` such f, and each gives `≤K/(4Bf)+1` values of k. Since `4B√(2K)=o(K)`,
  summing over `≤L` dyads gives (7).
* States per k: `≤2^{1/ρ}`. Inverse bound: `k|1+αgc²<p^{1.2+o(1)}`, and its rough part has `≤2^{3/ρ}` divisors.

**§4 launch.**
* The prime t is found by GRH applied to `ψ(x;χ)` with `χ=(−p/·)·χ_{4Q}`. This character is nonprincipal: its p-part is
  `(·/p)`, so t is necessarily a nonresidue mod p, which does not conflict with the other conditions. Main term
  `≫L^{10}` against error `O(L^8)`.
* With `t∤m` automatic, there are two forbidden V-classes mod t, which cost `K₀/(Bt²)`.
* Count: `K₀/(BtL³)≥K₀/(2BL^{15})`, and subtracting `o(K₀/(BL^{16}))` discards leaves enough.
* The identity `tx_*=p(t+1)/4+b₀²` gives `(x_*,b₀)=1`.
* CHARGE §3 applies with `R=b₀²`, `g=1`, `U=W=b₀`, `D=1`. Its (2) is `≤p^{8a+o(1)}=o(k_*)` because `a≤.1`. The unique
  minimizer is `T=p`, `G=1`, `u=b₀`.

## 3. Independent replays (scratch `mktemp -d`, uv + sympy/mpmath, `ulimit -v 2e6`, each run <90 s)

| check | result |
|---|---|
| §1 lift algebra: 40 hard p≈10⁶, random banked `b`, `x=bV`, every g⊂bank, both T, first root c | 4552/4552 lifts valid with `d=g`, credit x, debt c |
| §3 reciprocity `(r/k)=(−k/r)=(p/r)`, `k=4BmV−p`, `p≡1 mod 8` | 0 failures in 19,942 |
| §2 local failure pairs mod r (r<40, with and without `r\|B`) | exactly `2r−1` or `3r−2` in all cases |
| §4 launch: p≈10⁹ hard, t∈{7,…,43}, `b₀≤11`, `t\|p+4b₀²`, `(b₀,(t+1)/4)=1`, CHARGE (2) checked numerically; all lifts with debt ≤b₀ enumerated via DILATE (1) over `d,e\|x`, both α | 29/29 instances: unique minimizer `(h,T,G,d)=(b₀,p,1,1)` |
| parameter inequalities `e/(100D2^{D−2})>100η`, `(D+21)η<.001e`, `D−(1−a)/e∈[.5,1.5]`, at a∈{.1,.05,.01}, stages 0 and 1 (mpmath, 4000 bits) | all true |
| bank step `(log B_i−.5n_{i+1})/(wn_i)` for R≤4, w∈{3,10,30} | ≤−29.4 (claim ≤−19) |
| (6) main term `K log2/(4Bq)` at p≈10¹⁵, a toy scale only | 161 vs 171.6 (the other two rows are too small to be informative) |

## 4. Challenges considered and dismissed

* **"(5) needs too short a progression."** The progression length is `N≈p^{e_{i+1}}` with modulus `q≈X_{i+1}p^{−e}`.
  The D-th derivative test with `D≈1/e` works with a positive saving for fixed (a, R). The doubly-exponential
  `η=2^{−40/e}` is exactly what makes the sieve level fit under the saving `2^{−1/e}`. This forces the tower-type
  decay `e_{i+1}=δ_i/2` and the tower onset in p, which the note admits ("numerically vacuous").
* **Conditioning or selection bias.** The backward thinning counts discards over the entire unconditioned stage space
  and uses (5) only as a lower bound per root class. No independence after selection is used, as claimed.
* **Distinct debts.** These hold because `K<X` makes the V-interval shorter than 1.
* **Can R grow with p?** No. Both `B_R=exp(O(w^{R+1}))` and the η-tower limit R to roughly `log* p`, and nothing beyond
  fixed R is claimed.
* **Falsifiers.** At an odd square p there is no Q (all `(Q/p)=1`) and no t (`(−p/t)=(−1/t)=−1`). Without Q a squarefree k
  can itself be the missing direction, so (7) breaks. F1 is therefore correctly located. F2–F4 are consistent with the
  text.

## 5. Required fixes (all minor)

1. **§0 Label:** add PNT (bank supply, §3) to the inputs. Optionally name the GRH inputs as least nonresidue (Ankeny) and
   the explicit formula for `ψ(x;χ)`.
2. **§0 Review:** replace "none" with the review files once they are recorded.
3. **§3, inverse bound:** "For each k the state count is bounded as in (7)" should point to the divisor-count sentence
   (`≤2^{1/ρ_i}` states per k), not to (7).
4. **§4 launch, last sentence:** "both left sides of its (2)" collides with STABLE's own (2). Write "CHARGE (2)".
5. **§4, stage R−1:** "take `B_{R−1}|c`" is unexplained and unnecessary, since there is no stage R and no `B_R`. Either
   drop it (the count then becomes `≫X_R/K_{R−1}`) or say that it is only cosmetic. The claim stays true either way
   because `(B_{R−1},k_{R−1})=1`.
6. **§2:** "D−(1−a_i)/e∈[.5,1.5]" should read `(.5,1.5]`. This is harmless.
7. **Optional:** state in §1 that the implied constants and the onset depend on (a, R) through `2^{O(D)}` with
   `D≈2/δ_{i−1}`, which is a tower. The phrase "constants may depend on a,R" already covers this.

## 6. Coverage: what I did not check

* I did not re-prove the external analytic lemmas: the vdC/Weyl iteration constants, the fixed-dimensional lower
  fundamental lemma, Erdős–Turán, Ankeny's bound or the GRH explicit formula. Only their hypotheses and exponents were
  checked.
* CHARGE §3 was not re-proved. It is accepted by earlier reviews and was spot-checked here by brute force on 29 toy
  instances.
* There is no asymptotic-scale computation. It is impossible, because the onset is a tower.
* Priority and literature were not checked, and neither was the SEAM §4 comparison.
* The pending Opus A/B reports were not read, so this review is independent of them.
