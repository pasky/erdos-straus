# Hostile cross-lab review: z132 SMOOTH §8 positive-moment weakening (delta e93a0524a..cc2067698)

Reviewer: Claude Opus (side agent z132-rsmoothf). Author: Astra. Object: `notes/z132/SMOOTH.md` at `cc2067698`.
Scope: **delta only**. That is the new §8 paragraph "A weaker positive moment test", the §3 index rename (`d_j`→`d_v`, "j ones in block v"), and the Scale-barrier additions (power-saving remark and literature pointers). I read the interfaces it uses ((2)–(4), §5 (12)–(13) and its proof, (15)–(19), §7 (20), the induction), but I did not re-review them.

**Verdict: ACCEPT-WITH-FIXES** (form only). No CLAIMED proof. No major flaw. Triage NULL / METHOD (Assessment-level weakening of a hypothesis). STATUS delta: none (agree).

## 1. Line-by-line check of the main deductions

Notation: an atom is (tag, dyad, incoming profile(s), output profile, with tail symbols). μ = pref·(model prob + L^−200), where pref = XΛ(R)/(ELφ(k₀)). ν = actual count. The test is (MT) `∑μ(ν/μ)^k ≤ X e^{O(kw^.97)}` with `k=⌈w^.03⌉`.

1. **Hölder converse.** For a union U, `ν(U)=∑μ(ν/μ) ≤ μ(U)^{1−1/k}(∑μ(ν/μ)^k)^{1/k}`. With `μ(U)≤B` and `B≥XL^−5`, this gives `ν(U) ≤ B·(XL^5e^{Ckw^.97}/B)^{1/k}…`, so the loss is `≤ exp(5w/k + Cw^.97) ≤ exp((5+C)w^.97)` because `k≥w^.03`. **Correct.** Only an *upper* bound B on μ(U) is needed, not μ(U) itself, and the note states it that way. The inequality is deterministic, so applying it to all `exp(O(w^.1 log w))` output profiles u simultaneously (before the induction pigeonholes u) costs nothing extra. Note that `e^{O(kw^.97)} = e^{O(w)} = L^{O(1)}`: (MT) is exactly "the k-th moment is within L^{O(1)} of the total mass".
2. **The floors.** (18): `X/(DE)·e^{−wI−B_i−.0008w^{α_i}} = XL^{−I−o(1)} ≥ XL^{−1}`, since `I<1` and `D,E,e^{B_i}=L^{o(1)}`. The one-label total count (the diagonal of (19)) is the same, without the .0008 term. The distinct-label part of (19) at a good u: `X/(ED²)e^{w(I′−2I)+O(w^.98)} ≈ XL^{−I₀−o(1)}` by (15). **All are ≥ XL^−5.**
3. **Margins.** The Hölder loss `e^{O(w^.97)}` must fit three places. Against (18) the margin is `.0008w^{α_i}` with `α_i≥.985` (i≥2). Against (19) the slack is `O(w^.98)`. Against the induction error `O(σ_i+w^.98)` it is `σ_i ≥ w^.9825`. Replayed for i=2..6: all exponents exceed .97. **Fits.**
4. **The cushion sum.** One-label tags have `∑pref ≤ X` by (17). Two-label tags have `≤ XL^{5+o(1)}` by the §7 bounds `∑Λ([P,P′])≤L^{6+o(1)}` and `∑1/[s,s′]≪(log S)^3`. The atoms per tag number `e^{O(w^.1 log w)}`, so the cushions total `≤XL^{−194}`. This is consistent with "≪XL^−100". It also gives `∑μ ≤ XL^{O(1)}`. That bound is via (17) and §7, not "§7" alone.
5. **(Q) ⇒ (MT).** Per atom, §5's exact-list Bonferroni at order ≈10⁴w with (Q) gives `ν ≤ O(1)·pref·prob + pref·O(L^−500) ≤ O(1)μ`. Two points support this:
   * the error per term is `XL^−1000/(Mφ(K))`, with `1/M ≤ Λ(R)/E` times the marked factors, and the absolute term sums are `≤e^{30w}`;
   * tail symbols on either polynomial are handled by complement.

   Hence `∑μ(ν/μ)^k ≤ e^{O(k)}∑μ ≤ X·L^{O(1)} = Xe^{O(kw^.97)}`. **Correct.** This is the reason for k=w^.03. Moreover (MT) is not trivially true: the crude per-atom ratio bound `ν/μ ≤ L^{C₀}` (c-count with the q-test dropped, cushion floor) only yields `Xe^{O(w^{1.03})}`.
6. **Where (13) enters.** (Q) is used only through (13), and (13) only as an upper bound in (18), in (19) (diagonal and distinct-label) and in Cauchy's same-q reduction. §4, §3 and the launch do not use (Q). Every set used is a union of atoms. For the conditions (11) not recorded in atoms (`b∈V_{i−1}`, `c∈V_i`, q prime >Z₀), the atoms count a superset, which is harmless for upper bounds. `D|b` is in (12). So **(MT) can replace (Q) in the conditional theorem.**
7. **"Freely translated progression … loses q^{1/k}."** `max_z f(z) ≤ (∑_z f^k)^{1/k}` loses `q^{1/k}` against the average, and `log q^{1/k} ≈ .05L/w^.03 ≫ w^.97`. **Correct.** It is a fair caveat that large-sieve/translation-averaged inputs do not give (MT).

## 2. Before vs after profile normalization (the requested applicability point)
* **μ before or after the independent-copy replacement.** This choice is immaterial. §5's final paragraph bounds the total variation by `O(L^{1−10⁹})` (crude `O(1/v)` at primes of PP′ and at resultant primes, `v≥L^{10⁹}`). Per atom this is `≪ L^−200`, so `μ_pre ≤ 2μ_post` and `μ_post ≤ 2μ_pre`. But the paragraph's "model upper bounds B from §§6–7" are **post-replacement** quantities, while μ is defined pre-replacement. The transfer through §5's total-variation step is used but not stated (fix F2).
* **Profile-level or exact-list atoms.** Profile-level atoms are what (18)/(19) need. (Q) ⇒ (MT) at profile level goes through the exact-list expansion internally. Merging counts above 100w into a tail symbol is consistent with the "retained" convention of §2.
* **Incoming profile normalization (2).** The atoms include all incoming t. (18) and (19) take the sub-union at the induction's fixed t. Incoming profiles on 𝓜 agree for `F_f(b)` and `(Pq+1)²+64pfs²`, since 𝓜 primes are `>16s²`.

## 3. Required fixes
* **F1 (§8 new paragraph, first sentence).** State the quantifiers: "for each step i, each key f, and each g|D (with the fixed banks D, E)". The test as written does not fix f or g, but the incoming polynomial depends on f. The previous paragraph's averaged version says "uniformly at each allowed t,f,g". The new one should say the same, without the t, which the atoms record.
* **F2 (same paragraph, "Their model upper bounds B from §§6–7").** Add "after transfer to pre-replacement mass via §5's total-variation bound `O(L^{1−10⁹})` ≪ the L^−200 cushion". Also replace "`∑μ≤XL^{O(1)}` by §7" with "by (17) and §7".
* **F3 (optional, §0).** The Label could note "(Q) may be replaced by the weaker positive-moment test (MT) of §8". This is an upgrade of hypothesis scope, so it is not urgent and should not be done before review.

## 4. Other delta items
* **§3 rename.** `d_v`, and "each row in block v has j ones". This is consistent with `H_a(u_v)`, `a=j/(hw)`, since `log C(hwu, hwa) ≈ hwH_a(u)`. **OK.**
* **Scale barrier.** "A fixed positive power saving over Q absorbs Z^{O(1)}" is correct, because `Z=p^{o(1)}` and `Q=p^{.05+o(1)}`. The literature pointers (Pouly 2612.08697; Grimmelt–Merikoski 2505.00493v2) are correctly marked as an unaudited director screen. **I did not verify them.**

## 5. Coverage
* **Checked by hand:** items 1–7 and §2 above.
* **Replayed** with `uv` in a mktemp scratch, <1 s, one process: the exponent margins for i=2..6, a random check of the Hölder inequality form (2000 cases), the floor-loss ratio `5w/k ÷ w^.97 ≤ 5`, and the size of the q^{1/k} loss.
* **Not checked:** the correctness of §§3–7 themselves (the interfaces were taken as given), the (Q) Bonferroni bookkeeping constants beyond the order of magnitude, whether (MT) is provable, and the literature claims.
