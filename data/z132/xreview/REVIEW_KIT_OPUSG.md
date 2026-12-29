# Hostile cross-lab review of z132 KIT at `5f6d09278` (focus: §7)

Reviewer: Claude Opus (Pi side agent z132-rkitg). Author: Astra lane. Object: `git show 5f6d09278:notes/z132/KIT.md`,
diff `d08def5d9..5f6d09278` (only `notes/z132/KIT.md` changed: new §7, §0 Result/Label/Scope/Triage lines). No scripts or
data were added in that range.

**Verdict: ACCEPT-WITH-FIXES** for §7 under its stated CONDITIONAL label (Dirichlet GRH + Dedekind ERH + the §0 inputs).
I found no CLAIMED proof and no major flaw. One step is false as written: the constant-term exception list in §7.3. It
affects only the product-of-orders extension in assertion 2, and a one-line repair keeps the conclusion. Assertion 1
(generation) and the prime-order part of assertion 2 are unaffected. **Triage NULL is the right class and STATUS delta:
none is right.**

## 1. Coverage

Checked line by line, with each inequality re-derived by hand:
* §7.1: the μ-mass budget from the §2 multiplicity `O(L/V)` and the §2 pair count `≫N′D′/l`; the squarefree reduction; and
  the exclusion of a common prime `r>X^.01` of `z₁−1,z₂−1` in all three regimes: `r>Y^.05`, then `D≤Y/P₀`, then
  `D>Y/P₀` with ξ-averaging and Dirichlet GRH at modulus `rP₀`.
* §7.2: the identification of exact-order-s characters mod z with s-th power symbols at the degree-one primes of
  `ℚ(ζ_s)`; Kummer degree s from total ramification at a `q_j` with `a_j≠0`; nonprincipality of `χ_A·ξ∘N`; the conductor
  and discriminant logs `O(s l²)`, `O(s³l²)`, `s log s` and `φ(s)·.02V`; the GRH explicit-formula size; the costs of
  degree ≥2 primes and prime powers; and the count of exceptional ξ, `φ(gcd(s,P₀))`.
* §7.3: the expansion of F; the factorisation into `∏_j S_{s_j}`, including that repeated primes may be admitted before the
  expansion; both cost displays; the final budget sum; and the averaged weight `≥1−2h log(4Y)/n` from (6).
* §7.4: the reduction to a prime-order character; the ±1-constant argument from three primes; uniqueness of the kernel
  off the §7.1 exceptions; and the appeal to §4's arbitrary-list clause, including the n^.1 list size and the atom bound
  `≪l/Z₀` from (2).
* The link to §4: the derivation of (6) from the odd-subset Fourier coefficient, re-derived.

Not checked:
* CUT §§1–4 internals. `notes/z132/CUT.md` is not in the tree at `5f6d09278`; the pinned `31da71e96` is on main, not an
  ancestor of the KIT commit.
* KIT §1 (bank construction) and §§5–6.
* The Erdős–Turán, discrepancy and sieve proof in §2, beyond the two facts §7 uses: the pair-count lower bound and (2).
  These I took as stated.
* The external Lean ERH/GRH reports.
* Any effective onset.

## 2. Replays

All replays used `mktemp -d`, `ulimit -v 1e6`, `timeout ≤90 s`, one process and uv.

1. **Power-residue identification (§7.2).** For s ∈ {2,3,4,5,6,8,9,12} and six primes `z≡1 (s)` each (48 pairs), the
   set of maps `A ↦ e(j/s)` with `A^{(z−1)/s}≡a^j`, over all roots a of Φ_s mod z, equals the set of characters of exact
   order s mod z, and has size φ(s). **OK.**
2. **Odd-subset coefficient (§4, used by (6)).** The identity
   `2^{1−n}∑_{|S| odd}∏_{S}z = ∏(1+z)/2 − ∏(1−z)/2` and `|(1±z)/2|²=(1±Re z)/2` hold on 200 random unit vectors with
   n ≤ 9. **OK.**
3. **F expansion (§7.3).** `∏(1+εRe χ(q_t))/2 = ∑_a c_a χ(A_a)` with `c₀=2^{−h}` and `∑|c_a|=1`, checked exactly for h=4
   and both signs. **OK.**
4. **Counterexample to "just the exceptional list for s₁".** Take s₁=2, s₂=r₀=7 and ξ the quadratic character mod 7. ξ is
   nonprincipal, so it is not exceptional for s₁ (K=ℚ), but it is trivial on every `z≡1 (7)`. On the dyad (20000, 40000]
   this gives `S_2(0,ξ;U)=−11`, which cancels, but `S_7(0,ξ;U)=6·#{z≡1 (7)}=1926`, with no cancellation at all. This
   confirms Gap G1 below. In the real regime the r₀ dividing P₀ lie in `(l²,2l²]`, so `s_j=r₀≤X^.01` is admissible in
   the product-of-orders case.
5. **Exponent bookkeeping (log scale, `l=e^w`, `X=e^l`, `V=10⁸lw`, `k_max=V/(100l)+1`, `n=e^{w^1.2}`, `h=10l`).** I
   checked each inequality and record the last integer w at which it fails:

   | inequality | last failure |
   |---|---|
   | nonconstant terms `≤DX^−40` | none |
   | `D>Y/P₀` ⇒ `≤DY^−.45` | none |
   | §7.1, `r>Y^.05` | none |
   | §7.1, `D>Y/P₀` error | none |
   | (11): `(log disc·N𝔣 + n_K log U)² ≤ X^.2` at `s=X^.01` | 5 |
   | final budget `X^.02·2^k·V^k·2^{−h}≤X^−5` | 19 |
   | `2h log(4Y)/n<1/2` | 73 |
   | count of r-representatives `<n^.1` | 108 |

   All hold eventually. The onsets lie far beyond any physical p. This is consistent with the §0 statement "numerically
   vacuous".

## 3. Gaps and required fixes

**G1 (required; §7.3, "Its nonconstant (`a≠0`) terms cost ≤√D(CX^.2)^k, also valid for the constant term except for
≤X^.01 characters ξ, using just the exceptional list for s₁").**
* *What fails.* The constant term is `2^{−h}∏_j S_{s_j}(0,ξ;U_j)`. The bound `√D(CX^.2)^k` needs ξ to be non-exceptional
  for **every** s_j. If ξ is non-exceptional for s₁ but exceptional for some s_j, then only the factor `X^.2/√U₁ ≤ X^{−49.8}`
  is saved. The averaging over ξ needs a saving of order `1/φ(P₀)=Y^{−.02+o(1)}`, and `X^{−49.8}` falls short of it by
  `exp(Θ(lw))`. Replay 4 exhibits the mechanism.
* *Fix.* Exclude the **union** of the exceptional lists over j, which has at most `∑_jφ(gcd(s_j,P₀)) ≤ kX^.01 = X^{.01+o(1)}`
  members. Outside the union every factor obeys (11). Inside it, use the trivial bound `2^{−h}2^kD`. In the second cost
  display, replace `X^.01` by `kX^.01`. The final bound `O((D₀Y/P₀)X^{−5})` is unchanged.
* *Scope.* In the prime-order case all s_j equal r, so "the list for s₁" already is the union. Assertion 1 and the first
  sentence of assertion 2 are therefore **not** affected. Only the second sentence of assertion 2 (product of local orders
  `≤X^.01`) needs the fix.

**G2 (required, citation; §7.2, "Use the classical GRH prime-ideal explicit formula as in z126 UNROLL §11").** UNROLL §11
only applies a GRH split-prime count in the specific fields `ℚ(√2,ζ_r,λ^{1/r})`. It does not state the uniform Hecke
explicit formula with explicit dependence on `d_K`, `N𝔣` and `n_K`. Cite a uniform statement instead. Two candidates are
Iwaniec–Kowalski Thm 5.15, `ψ(x,χ)=δx+O(√x log x·log(x^{n_K}d_K N𝔣))` for finite-order Hecke χ under GRH, and
Lagarias–Odlyzko 1977. The note's squared form is weaker than these, so (11) survives.

Also state explicitly the fixed embedding `ι:ℚ(ζ_s)→ℂ` under which `ι((A/𝔷)_s)`, as 𝔷 runs over the primes above z, are
exactly the θ(A). That this holds is replay 1.

**G3 (minor; §7.3, "weight each tuple by X^.02/(∏s_j)² and sum").** This sentence is unclear and unnecessary. The plain
count of order tuples is at most `X^.01 + X^.02(π²/6−1)^k`, which is all the later sum uses. Delete the sentence or replace
it with that count. Also, "O(X^.02 2^k)" is an overcount; it is harmless.

**G4 (minor; §7.4).** "O(V) choices" can be sharpened to `≤V/(.01l)=10^{10}w` primes `r>X^.01`. Either way the
comparison with n^.1 holds only eventually (w ≳ 108). That is fine under the stated scope.

**G5 (form; §0).**
* The link `[CUT](CUT.md)` does not resolve on the KIT branch at `5f6d09278`. CUT exists at the pinned `31da71e96` on main.
  The link resolves on merge; check that it does.
* The Review line should point to this file once the fixes are applied.
* Label: §7 also uses Dirichlet GRH, in §7.1. That is covered by "additionally", so no change is needed.

## 4. Points I tried to break and that held

* **§7.1, `D≤Y/P₀`.** "+1" errors are absorbed because `Y/(z₁z₂P₀)≥1`. "Nonempty dyad ⇒ r<2U_j" holds because
  `z≡1 (r)`, `z>1` forces `z>r`.
* **§7.1, `D>Y/P₀`.** The GRH error is `Y^{.05}·(2Y/D)·√D V⁶ ≤ Y^{.56+o(1)}`, far below the budget `D₀Y^{.98−o(1)}X^{−.005}`.
* **Twists.** The twists `ξψ` at modulus `rP₀` are nonprincipal because `r>X^.01>2l²`, so r does not divide P₀.
* **Kummer degree s.** It holds because `v_𝔮(A′)∈{1,s−1}` is prime to s and `q∤s`. Nonprincipality of `χ_Aξ∘N` holds
  because 𝔮 is ramified and `q∤P₀`. The exceptional ξ for `a=0` number `φ(gcd(s,P₀))`. Primes z in the sums never equal
  a `q_j` and never divide `sP₀`, because `z>X^{100}`.
* **Repeated primes.** Admitting them before the expansion is valid. The class restriction is imposed by
  `(1/φ(P₀))∑_ξ ξ̄(c)`, so the enlarged count is of nonnegative terms.
* **(6) ⇒ averaged F ≥ 1/2.** This follows from F≥1−∑δ_t and linearity under sampling without replacement.
* **Per-bank uniformity.** The budget holds for each fixed bank, so the product-law statement follows.
* **§7.4.** Three primes force ψ to be constant ±1 on the bank; for odd r, ψ≡1. Off the §7.1 exceptions the r-torsion of Ĝ
  is cyclic, so the representative chosen before the bank kills the pair products too. §4's list clause then excludes this
  with o(1) failure. The case r=2 is covered by assertion 2.
* **Overclaim check.** §0, §7's header and the closing paragraph correctly say the following:
  * generation allows repetitions and is **not** a 0/1 choice of exponents;
  * unrestricted-order obstructions (6) remain;
  * nothing is obtained at the §6 scale;
  * there is no ES and no payment.

## 5. Triage

Agree with **NULL** (pointwise partial transfer) and **STATUS delta: none**. §7 enlarges §4's excluded obstruction from
order `exp(w^.1)` to prime order `X^.01` and yields exact generation by pair products. Both hold only at the longer scale
`Y=X^{10⁸w}`, under Dedekind ERH. The odd-subset hit needed by the bridge is still open.
