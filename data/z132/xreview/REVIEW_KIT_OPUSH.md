# REVIEW_KIT_OPUSH — hostile Opus re-audit of KIT §7.3 union fix (+ §7.2, §0) at `b5cf31d64`

Reviewer: Claude Opus (cross-lab to the Astra author). Target: `notes/z132/KIT.md` at `b5cf31d64`, diff `5f6d09278..b5cf31d64`.
Prior reviews: E `18ccf8fad` (F1), F `7f313d872` (R1), G `40ec121ad` (G1–G3).
Scope of this audit: §7.3 (union of exceptional lists), §7.2 (exceptional-list characterisation, embedding, explicit-formula
input), §7 preamble, §0. **Not** re-audited: §§1–6 (including the post-review edits there), §7.1, §7.4 beyond the tail paragraph.

**Verdict: ACCEPT-WITH-FIXES** (form only). The F1/R1/G1 gap is correctly closed and no bound changes. G2, G3, E-F2, E-F3 and E-F6 are
addressed. No CLAIMED proof of ES. No major flaw. Triage NULL and STATUS delta none are correct.

## 1. The §7.3 fix, line by line
* **Exceptional list for s (§7.2).** ξ mod P₀ with ξ∘Norm principal on ℚ(ζ_s) ⇔ ξ trivial on primes z≡1 (s), z∤P₀ ⇔
  (Dirichlet + CRT) the primitive conductor of ξ divides gcd(s,P₀). The count is φ(gcd(s,P₀)) ≤ φ(s). ✓ Replayed (§3, item 2).
  For a=0, S_s(0,ξ;U)=φ(s)·∑_{z≡1(s)}ξ(z). So (11) at a=0 is a Dirichlet-GRH statement, and it fails exactly on this list. ✓
* **Union.** The constant term is 2^−h∏_j S_{s_j}(0,ξ;U_j). Off ⋃_j(list for s_j), every factor obeys (11), so √D(CX^.2)^k holds. ✓
  For a≠0, every factor obeys (11) for every ξ: A_a has valuation ±1 at some q_t∤sP₀, which ramifies the Kummer character but
  not ξ∘Norm. ✓ The new sentence "testing only s₁ would miss…" is accurate. Replay: s=(2,3) with ξ the quadratic character mod 3
  gives |S₂(0,ξ)|=16 and |S₃(0,ξ)|=8408 on (10⁵,2·10⁵], against √U≈316.
* **Union size.** Prime-order case: all s_j=r, one list, ≤φ(gcd(r,P₀))≤X^.01. ✓ Product case: by the union bound,
  ≤∑_jφ(gcd(s_j,P₀))≤∑s_j≤∏s_j≤X^.01. Here u+v≤uv for u,v≥2 ⇔ (u−1)(v−1)≥1, and the induction is fine. ✓
  This is sharper than G's kX^.01, so the display's X^.01 stands as written. Replayed: 369 tuples with ∏≤60 at P₀=1155, no violation.
* **Trivial bound** |S_s|≤φ(s)(U/s+1)≤U+s≤2U, giving 2^−h2^kD on the union. ✓
* **Cost displays.**
  * D≤Y/P₀ (principal ξ only, which is exceptional): (3Y/(DP₀))(DX^−40+2^{k−h}D). ✓ This needs √D≥X^{50k} ≥ X^{40}(CX^.2)^k. ✓
  * D>Y/P₀: ∑_e≤2Y/D of [DY^−.45 + X^.01·2^{k−h}D/φ(P₀)]. This needs (CX^.2)^k≤√D·Y^−.45, i.e. exp(4·10⁵lw+O(w)) ≤
    Y^{.04−o(1)}=exp(4·10⁶lw). ✓
  * Tuple count: ≤X^.01+X^.02(ζ(2)−1)^k, with majorant 1_{∏≤N}≤N²/∏s². ✓ Since 2^−h=X^{−6.93} and 2^k, k, dyads are X^{o(1)},
    the total is O((D₀Y/P₀)X^−5), well inside §7.1's X^−.005 budget. ✓
* **Dropping the coupling Y<e∏z_j≤2Y before expansion.** This only enlarges a nonnegative count. ✓ (§7.1 has the same edit.)
* **(6)⇒ average F ≥ 1−2h log(4Y)/n>1/2.** Each factor is 1−d_q/2. A uniform h-sample without replacement has E∑d/2=(h/n)∑d/2.
  With log n≥w^1.2, this beats 20l·V for w^.2>2. ✓

## 2. §7.2, §7 preamble, §0
* **§7.2 embedding sentence.** ι((A_a/𝔷)_s) over the φ(s) primes 𝔷|z is exactly the multiset {θ(A_a): ord θ=s}. ✓ (G's request.)
* **Explicit-formula input.** It is now stated as an *assumed* uniform bound, with IK Thm 5.15 and Lagarias–Odlyzko cited and their
  details explicitly unverified. This is honest. From memory, IK 5.15 is the GRH form
  ψ(f,x)=rx+O(√x log x·log(x^d q(f))), and its square-of-log majorant matches. I did not open the source. The error size
  (X^.03l²+sV)²·s-free fits √U·X^.2 since s≤X^.01. ✓
  The ramified and imprimitive removal: degree-one primes over sP₀∏q_j have norm <64X<U, so they are outside the window. ✓
* **§7 preamble.** "assertions 1–2", with the §6-scale reason (Z₀<X, so the bank primes are no longer below B′'s factors and
  X^−40 is lost). ✓ The symbol declaration for D, h, r is an acceptable substitute for renaming.
* **§7.4 tail.** "(6) for the representative contradicts (4)": (6) gives |avg|≥1−4log(4Y)/n>1−w^−4. ✓ The list of what remains
  open (composite with ∏>X^.01, prime r>X^.01 off the representative) is accurate.
* **§0.** The Result (§7) statement matches assertions 1–2. Scope: "needs log w>760" is the correct threshold; the inequality
  fails at 760 and holds at 761. The Label CONDITIONAL on Dedekind ERH is *more* conservative than FRONTIER's usage
  ("rel. Lean-checked Dedekind ERH", e.g. FRONTIER l.485, 597). That is acceptable: the conservative label wins. "No Hughes
  input here" is correct because §7 is stated inside the banks outcome. The dichotomy's Hughes dependence is stated in the
  adjacent paragraph.

## 3. Independent replay
`mktemp -d` → `/tmp/tmp.4reQw2cwUz/toy.py` (sha256 `cc87cd48a0fbe74c057ad3c9afe7548f8c81df408ef0ad6d96753a2bf7ffc4aa`), pure Python,
`ulimit -v 2000000`, `timeout 90`, one process, under 5 s. The script is not committed, and the hash identifies it.
1. Onset inequality 4·10¹⁰(1.2x)²<e^{.05x}: false at x=759 and 760, true at 761 and 762.
2. P₀=3·5·7·11, s=2..39. Characters trivial on the first 400 primes z≡1 (s) (z<2·10⁵) are exactly those of conductor | gcd(s,P₀),
   and their number is φ(gcd(s,P₀)). All pass.
3. Union chain |⋃|≤∑φ(gcd)≤∑s≤∏s on all 369 tuples (k≤4, ∏≤60): no violation.
4. The counterexample to an s₁-only list, as in §1.
5. The F expansion: c₀=2^−h and ∑|c_a|=1, for h=6 and both signs.

## 4. Required fixes
* **H1 (§0 Review).** Add this review (H, `REVIEW_KIT_OPUSH.md`) as covering only the §7.3 union fix, §7.2 and §0 at `b5cf31d64`.
  Also say explicitly that the post-review edits to §§1, 5 and 6 remain unreviewed. These are the §1 interface sentence, the §5
  "four bank primes"/8r/n change, the §6 restructure and the new "List limit" paragraph. The existing "do not cover the post-review
  edits" sentence should name them.

Optional:
* **O1 (§7.2).** "(at most s(ω(s)+ω(P₀)+h) prime ideals)" is harmless but unused, because those primes are below U anyway.
  Consider dropping it.
* **O2 (§0 Label §7).** Optionally note that the CONDITIONAL label is deliberately more conservative than FRONTIER's "rel.
  Lean-checked Dedekind ERH".

## 5. Coverage and what was not checked
Checked: §7.3 in full, the §7.2 exceptional-list lemma and its proof sentences, the §7 preamble, the §7.4 tail paragraph and §0.
Not checked: §§1–6 (including this diff's edits there), §7.1, §7.4 body, the inherited lock and Hughes machinery, the exact
statements of IK 5.15 and Lagarias–Odlyzko, the GRH/ERH inputs, and numerical onset beyond the one inequality.

Triage: NULL. STATUS delta: none.
