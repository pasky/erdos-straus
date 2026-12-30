# Hostile cross-lab delta review C: z134 COMPANION at 27142a2c7 (Opus, of Astra work)

**Object.** I reviewed `notes/z134/COMPANION.md` at 27142a2c7, specifically the delta `ed93d6340..27142a2c7`. That delta is
the response to [review A](REVIEW_COMPANION_OPUS.md) (0ac7594eb).
* COMPANION ships no scripts or data in this range. The other files in the diff belong to other lanes (ANCHOR, DILATION,
  FIBRE, STITCH, TURN, VEER and their reviews) and are out of scope.
* Focus, as asked: the §3 valuation repair, the other changed sentences, and how §6 uses §3.

**Reviewer and setup.** Claude Opus, side agent z134-rcompanionc. Scratch was `mktemp -d`, with one process,
`ulimit -v 2000000`, one sympy run under 45 s, and no sweeps.

## Verdict: **ACCEPT** (two optional cosmetic touches below)

* The repaired §3 A-branch is now correct. I re-derived it line by line by hand and replayed it on review A's counterexample.
* Every review-A fix (1–6) is applied faithfully.
* §6 uses only the parts of §3 that survive the repair. It never used the false `d|A`.
* There is no CLAIMED proof of ES and no major flaw.
* Triage stays **METHOD-CX**, with `STATUS delta: none`.

## 1. The §3 repair, line by line

Setting: Type I, `k≤p^{2/3−ε}`, `Ms=jb`, `A=M²/j≠V`, `a=bu/(VA)`, `d=(VA,u)`, `a=u/d`, `b=VA/d`, `u=k−V` odd.

1. **`(V,A)=1`.** This argument is unchanged and correct.
   * If ℓ divides A, V and u, then ℓ|k, which contradicts `(k,4Fb)=1` together with ℓ|4Fb² from (7).
   * If ℓ divides A and V but not u, then `bu=aVA` gives `v_ℓ(b)≥v_ℓ(V)+v_ℓ(A)`. So `v_ℓ(4Fb²)>v_ℓ(A)=v_ℓ(A(k−A))`, since
     ℓ∤k. This also holds at ℓ=2.
2. **`A|m²`.** Since A is an integer, `A|M²=m²V²`, and `(A,V)=1` gives `A|m²`. Correct; this was review A's optional item.
3. **`d=d_V·d_A`.** This holds because `(V,A)=1`. Both factors are odd, since they divide the odd number u. Correct.
4. **`d_A²|FA` and `A|d_A²`.**
   * Integrality of `k−A=4FV²A/d²` and `(d_A,2V)=1` give `d_A²|FA`.
   * If `v_ℓ(A)>2v_ℓ(d_A)` for some ℓ, then ℓ divides both `k−A` and A, hence k. This contradicts `(k,A)=1`, which follows
     from (7) and `(k,4Fb)=1`.
   * The note states `(k,A)=1` without saying where it comes from. That is acceptable, because the source is the same as
     in item 1.
5. **`p+V=u(u−A)/V` and `A|p+V`.**
   * The identity follows from `p+k=4Fab=4FuVA/d²=u(k−A)/V`, and it holds without `d|A`.
   * `A|d_A²|u²` gives `A|u(u−A)`, and `(A,V)=1` then gives `A|p+V`. Correct. The note's "d_A divides both numerator
     factors" is slightly loose; `A|u²` is the precise statement. It is harmless.
6. **The `d_V` valuation.** Take ℓ|d_V with `e=v_ℓ(V)`.
   * ℓ|u and ℓ|V give ℓ|k, so ℓ∤b (from `(k,4Fb)=1`) and ℓ∤a (from `k|4Fa²+1`).
   * ℓ∤A and ℓ∤d_A, so `a=u/d` gives `v_ℓ(u)=v_ℓ(d_V)`, and `b=VA/d` gives `v_ℓ(d_V)=e`.
7. **The identity `V²A(4Fa²+1)=k[u²+A(V−u)]`.**
   * Substitute `4F/d²=(k−A)/(V²A)`. Then `LHS−RHS = A(u−V)(k−u−V) = 0`, since `u=k−V`.
   * I also verified this symbolically with sympy (residual 0).
   * `k|4Fa²+1` and ℓ∤A give `v_ℓ(bracket)≥2e`. Since `v_ℓ(u²)=2e`, this forces `v_ℓ(u−V)≥2e`. Hence `d_V²|u−V`.
     Correct.
8. **`p+A=4FVA(u−V)/d²=4V·(FA/d_A²)·((u−V)/d_V²)`.**
   * The first equality is `p+A=(p+k)−(k−A)=(k−A)(u−V)/V` (sympy residual 0).
   * The second factorisation uses `(d_A,d_V)=1`, and both cofactors are integers by items 4 and 7. So `4V|p+A`.
   * Since `A|p+V` and A is subpower (A≤M²), this is an original `−p mod 4t` divisor hit. ∎ Correct.

**Replay.** I used review A's instance `p=94321289`, `k=58311`, `V=36`, `F=6377`, `a=925`, `b=4`, `h=1496239`, `m=7`.
* p is a BPSW prime (sympy). `x=Fab`, `kh=pa+b`, and (2) holds exactly. `D|xh`.
* `s=144≠mb=28`, `j=9072` and `A=7`.
* `A(k−A)=4Fb²` and `(V−A)(VaA−bu)=0`.
* `d=63=9·7`, `d_V=9`, `d_A=7` and `(V,A)=1`.
* `d_A²|FA`, `A|d_A²` and `d_V²|u−V`.
* `p+V=u(u−A)/V`, `A|p+V` and `4V|p+A`. The displayed factorisation of `p+A` holds exactly.
* `A|m²`.

For review A's other four `(p,V,A)` I checked only the conclusions: each p is prime and `≡1 (4)`, `(V,A)=1`, `A|p+V` and
`4V|p+A`. I did not rebuild their full solutions.

## 2. The other sentences changed in the diff

* **§0 split** into Result and Classification. This is fix 6 and it is fine. The scope is unchanged and honest.
* **§1 `(k,Fb)=1`.** This is correct but terse. A common prime divides `V(k−V)=4Fb²`, hence V and k. Then
  `k|p²−V²` makes it divide p, and `k<p` rules that out.
* **§1, the "unreduced split / §6 chooses F" sentence.** I checked §6's primitive representation `b=E/(E,x)` prime by prime:
  * `E|x²` gives `e≤2f`.
  * `v(b)=(e−f)₊` with `2v(b)≤e`, so F is an integer.
  * `v(a)=(f−e)₊`, so `(a,b)=1`. Correct.
* **F1 cell.** It is now consistent with the Jacobi paragraph that follows it (fix 6).
* **§3 (5), `r>0`.** `a+h=b(4Fa²+1)/k≥b` and V≥2 give `V(a+h)>b`. The new derivation of the r and s integrality is
  correct:
  * `kh≡b−Va (mod D)` gives `uh≡b−V(a+h)`;
  * and `u(Va−b)≡−ukh`.
* **§3, `Fb²≤kp^{o(1)}`** (fix 5). `4Fs²≥k−M²=k(1−o(1))` and `|s|≪p^{o(1)}k/(Fb)` combine correctly.
* **§4** (fix 4). The bound `Fb≤Fbr=C/4≪Mp/k≤P^{1/3+ε+o(1)}` now supports both the parameter count and `4Fb²≤P^{2/3+2ε}`.
  Correct.
* **§5 illustration.** The sentence now cites review A's check of the auxiliary congruences. That citation is accurate: review
  A states that all six hold.

## 3. How §6 uses the repaired §3

* **Necessity, Type I with `k≤p^.6`.** §6 needs, for V only even:
  * the trichotomy `s=0` / `s=mb` / `A≠V`;
  * and the formula `V(p+V)=(k−V)(k−V−A)`.

  Both hold for even V. D and u are odd because p is odd and V is even. Nothing in §3 up to that formula uses `V=4t²`.
* **The formula survives the repair.** It never depended on `d|A` (item 5), so the §6 A-branch count is unaffected.
* **The A-branch count.**
  * `A≤M²≤P^{4δ}`.
  * `(u−A)²≤u(u−A)=V(p+V)` gives `k≤V+A+√(V(p+V))`.
  * If `u<0`, then `|u|<V` is bounded anyway.
  * `(V,A,k)` determine p, and the total is `≪P^{.5+6.5δ}≤P^{.5+7δ}`. Correct.
* **§6 does not use `4V|p+A`, and that is right.** Since `A|m²` but not necessarily `A|m`, the A-branch need not trigger the
  local test `d|m`. Treating it as an exceptional count is the right choice.
  * In review A's instance `A=7=m`, so the local test does fire there, but that is not general.
* **`s=mb ⇒ 4|V`.** This is right: `4Fb²=V(k−V)` with `k−V` odd.

## 4. Optional touches (not required)

1. **§0 still says "Review: pending."** Update it to name review A (`REVIEW_COMPANION_OPUS.md`) and this file.
2. **§6 Necessity, "the formula for p+V at the end of §3".** After the repair the formula sits mid-paragraph, and the end of
   §3 is now the `p+A` display. Change it to "the formula `p+V=u(u−A)/V` in the A-branch of §3".
   * Also, §6's "`d=k`" reuses the letter d that §3 uses for `(VA,u)`. This is cosmetic only.
3. **Optional wording, §3.** Write "`A|d_A²|u²`" instead of "`d_A` divides both numerator factors". Name the source of
   `(k,A)=1` ((7) and `(k,4Fb)=1`) once.

## 5. Coverage

**Checked:**
* all of the §3 A-branch paragraph;
* every sentence changed in `ed93d6340..27142a2c7` in COMPANION;
* the §6 Necessity and Sufficiency dependence on §3, including the primitive representation and the A-branch count;
* the review-A counterexample, replayed in full; its four extra instances, conclusions only.

**Not checked:**
* the rest of §§1–5 beyond the changed lines (covered by review A);
* §6 at `k>p^.6` beyond reading it;
* §7 (the limiting law, the large-k count, emptiness);
* ROUTE and LEVEL inputs;
* the other lanes in the diff;
* explicit analytic constants;
* Lean.
