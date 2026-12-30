# Hostile review (Opus) — z133 HECKE §8 multiscale extension at ba763cc22

Reviewer: Claude Opus (cross-lab, for Astra-authored work). Object: `git show ba763cc22:notes/z133/HECKE.md`,
diff `d05dccd82..ba763cc22` (note only; that commit has no scripts or data). Focus: §8 and the changed §0. §§1–7 are
read only where §8 reuses them.

## Verdict: ACCEPT-WITH-FIXES (form and scope fixes only; no mathematical error found in §8)

Triage: BARRIER-SCOPED. Merge it into the §§5–7 FRONTIER §6 line, since the root cause is the same: §7's sparse
bad-level count, now combined with a pair-correlation count. STATUS delta: none (agree). No CLAIMED proof, and ES is not
affected.

## 1. Line-by-line check of §8 (all items verified)

* **Scales.** `s_i=4^−i`, `J=⌊.03 log p/log4⌋`, so `s_J≥p^−.03`. The intervals `(s_i√(pF)/4, s_i√(pF)/3)` are pairwise
  disjoint. Consecutive diagonal ratio `>(s_i/4)/(s_{i+1}/3)=3`, total drop `>3/(4s_J)≫p^.03`. There are `J+1≍log p`
  scales. ✓
* **Supply `|𝒜_i(q)|≥W_i p^−o(1)` uniformly in q.** Places in the class mod HF: `≍s_i√(p/F)/H≍s_i p^.1/H`. The
  coprimality `(h,C/H)=1` is with C depending on q, but `(C,F)=1`. Inclusion–exclusion gives
  `W_i φ(r)/r+O(2^ω)` with `W_i≥p^.019`, so the bound holds uniformly. ✓
* **Mixed pairs are states.** The common class mod HF (one orientation of the q-root, `T≡U mod m`) gives
  `4TT′≡4T²≡−p mod F`. Then `k≡−p≡3 mod 4` because `F≡3 mod 4`. `k≤p/F+4p/9<p`. `X=kC−TT′` is divisible by H. (2)
  holds. ✓
* **Genuine diagonal lifts.** `(T,k_T)|p` and `T<p`, so `(T,X_T)=(T,C)=H·(h,C/H)=H`. Credit is H and debt is `h=T/H`. ✓
* **Equal-pair root argument.** At the diagonal, `d>4T²/F>s_i²p/4≥p^.94/4>T` for large p. So T is one of at most
  `2^ω(d)` roots, and T fixes F and hence q. The cost is `≤B₀p^o(1)`. ✓
* **Bad-level count `B₀=p^(.052+o(1))(p/H)^(2/3)`.** Re-derived from §7 "Direct", which is linear in the debt cap Z
  (Z values of h, two α, divisor-many d per fixed pair). The reduction of an ES solution at X to `h=1` was re-derived
  independently: `d/(pX)=1/a+1/b` with `(d,pX)=1` forces `d|a′+b′`, `a′b′|pX` coprime. ✓
* **Difference identity.** `(2b²F+d)²−(2bS)²=d²+4b²p` with `S=T+T′`, `T−T′=±bF`, `b=nH`. By hand it reduces to
  `b²F²+Fd−S²=p`, i.e. `Fd=p+4TT′`. Both factors are positive. A divisor pair of the RHS fixes `2b²F+d` and `2bS`,
  hence F (so q) and S, hence `{T,T′}`. `n≤max(T,T′)/(HF)≤s_i√(p/F)/(3H)=O(W_i)`, using `i≤j`. Total cost
  `≤B₀W_ip^o(1)`, with orders accounted for. ✓
* **Probability bound.** `E_q[#bad(q)/(|𝒜_i||𝒜_j|)] ≤ B₀W_ip^o(1)/(#q·W_iW_jp^−o(1))`. Exponent:
  `.052+.6667−.72−.07+.068=−.00333`, so `≤p^−.003`. The H-power is `H^(−2/3)·H·H=H^(4/3)≤p^.068` ✓.
  `#q≫p^.72/(H log p)` re-derived: q-range `≍p^.78`, modulus `4Hℓ≍Hp^.06`, sign 1/2.
* **Union bound.** `p^(.002+o(1))` position pairs `×p^−.003→0`. The diagonal term is the same order or smaller.
  Same-scale collisions cost `≤p^(−.017)`. Markov over q leaves all but `o(#q)` q with a good selection. Intersecting
  with §7's static retention is legitimate. ✓
* **Path.** `(T_i,T_i)→(T_{i+1},T_i)→(T_{i+1},T_{i+1})` uses shears by multiples of HF. Every vertex lies in the
  array, so both §5 edge endpoints are states. "No ES completion of either slot" follows from §7 static
  (`pC`, common to the array) plus the bad-level exclusion at h=1. ✓
* **Label.** §8 uses only the GRH-based q-supply of §5 and elementary divisor counts, not Weil. That matches §0 "§§5–8
  … Weil (§6)". It also follows the campaign convention "rel. Lean-checked Dirichlet GRH (unrefereed)" via "as above". ✓

## 2. Challenges and debate (substance)

1. **Strength and meaning.** By §7 a random direct level is bad with probability about `B₀/p≈p^−.28`. The array has
   only `p^(.002+o(1))` states. So the content of §8 is that the correlated array behaves no worse than random, and the
   difference identity is exactly what makes that rigorous. The result is correct but modest. It is a no-go for one path
   class (common-class diagonal shear paths that keep `pC`). It is not a barrier against descent in general.
2. **Possible misreading of "decreasing debts" (scope).** The displayed debts are `h=T/H≍s_i p^.9/H`, i.e. between
   about `p^.87/H` and `p^.9/H`. They stay far above every threshold in the note (`p^.052`, `p^.08`, `p^.225`). The §0
   phrase "many strict decreases of exhibited debt" is literally true and is hedged "not of minima". But without the
   sizes, a STATUS/FRONTIER reader could take it for a near-descent mechanism. The sizes must be stated (fix F1).
3. **The threshold `p^.052` is only just above `H≤p^.051`.** The margin in the probability exponent is `p^−.003` against
   `p^.002` pairs. This is fine asymptotically, but it gives no numerical onset (the note already disclaims onset in §0).
   Note also that the multiscale threshold (.052) is weaker than the single-scale §5 item 4 threshold (.08). The prose
   is consistent with this.
4. **No independence assumption on levels.** Confirmed: the argument is a deterministic upper count of bad pairs
   divided by a uniform lower bound on supply. The claim in the note is accurate.

## 3. Required fixes (form and scope; all in `notes/z133/HECKE.md`)

* **F1 (§0 "Extension (§8)" and §8 statement).** State the debt sizes `h≍s_i p^.9/H∈[p^(.87),p^.9]/H`. Say explicitly
  that the path never approaches the exclusion thresholds and that it is no descent toward payment.
* **F2 (§0 Triage line).** Add §8. Suggested: "§§5–8 BARRIER-SCOPED (one FRONTIER §6 line, same root cause)".
* **F3 (§8, notation).** `J` (scale count) clashes with §6's `J=p^.66/(Hm)`, and `b=nH` clashes with §1's
  `b=(B−U)/(Hm)`. Rename them (e.g. `I`, `β`).
* **F4 (§8 statement).** "the next credit H is smaller than the preceding displayed debt" is opaque. The credit is
  constant H throughout and the debts are `≫p^.87/H`. Rewrite it, or delete it.
* **F5 (§8 proof).** "This is why a bound on just the diagonal suffices **only after** the new difference count" is
  unclear. Suggested: "B₀ bounds levels, not pairs; the identity converts a level bound into a pair bound with loss
  `O(W_i)`."
* **F6 (optional, §0 Label).** Repeat "Lean-checked, unrefereed" next to "Dirichlet GRH" in the §§5–8 label, so that
  it stands alone when quoted.

Pre-existing, outside the diff, not required: §5 says "Items 1–3 hold at the **same** F for every q", but F=mq varies.
It presumably means "at the F of each q". Consider rewording.

## 4. Replays (scratch via `mktemp -d`, `ulimit -v 1e6`, `timeout 45`, one uv process, about 1 s)

The toy used §6's example (`p=1008114241, H=2, m=11, ℓ=2, q=29, F=319, C=80, U=40`, class of `T=141874 mod 638`). It is
EVIDENCE only and outside the asymptotic sizes.
* I generated 8 roots T in the common class with `(h,C/H)=1` at 3 toy scales. On all 64 ordered pairs I checked:
  `F|p+4TT′`, `k≡3 (4)`, `0<k<p`, `X=kC−TT′`, `H|X`.
* The difference identity held on all 56 unequal pairs. The divisor-pair inversion recovered `(F,T+T′)` in every case.
* An exhaustive lift search at every array k (`X=GyV`, `k|V+αyh²`, `(V,h)=1`, `h≤6`, `α∈{1,p}`) found nothing.
  The static `h=1` test at `pC` (`319|pz+y`, `yz|80`) was also empty.
* The exponent arithmetic of §8 was checked by hand (§1 above).

## 5. Coverage: what was not checked

* §§1–4 (the spectral framed operator, (R), GLN pointers) and the §6 Weil/Kloosterman support were not re-audited.
  §8 does not use them.
* §7 was re-derived only at the level of the counting skeleton (the static and direct divisor tests, linearity in Z,
  the ES reduction to h=1). I did not check the ISLAND §1 lift conventions against their source.
* The GRH prime-character supply of (8) and of m was not re-derived beyond the main-term size. The external GRH
  verification status was not checked.
* No asymptotic-size numerics. The thresholds are not numerically testable at feasible p.
