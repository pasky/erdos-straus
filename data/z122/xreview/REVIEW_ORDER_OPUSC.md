# REVIEW_ORDER_OPUSC — hostile cross-model review of ORDER round two (§§7–9)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Object: `notes/z122/ORDER.md` at `849d361f4`; scope is the
second-round diff `defee4679..849d361f4` (the §0 edits and new §§7–9). §§1–6 are taken as stated (reports
`REVIEW_ORDER_OPUS.md`, F1–7 and G1–4); here they are checked only at the interfaces §§7–9 call on (§5's two-term
criterion and §6's `F|uS²` exit). Compatibility with [MINIMUM](../../../notes/z122/MINIMUM.md) is checked against
`3c564d073`. That commit contains no scripts or data, so every computation below is my own replay (scripts in §R).

**Verdict: ACCEPT-WITH-FIXES** (form and scope only; no mathematical error found). **No CLAIMED proof, no major flaw.**
Proposed triage for round two: **NULL** (a WAVES line only). This does not change §0's METHOD-CX for §5. STATUS delta: none.

## 1. What was checked by hand, line by line

**§7 setup.** `F=KS−R`, `0<F<min(E,K)` (from `EK=4uF+1≥9` and `F<EK/4u`), reduction, and `A=EG−XW`, `B=KG−UH`. The
`A=0` / `B=0` exits: `E=W`, `u+w≡0 (E)`, and both `u,w` divide `(p+E)/4`, which gives opposite divisors (likewise on `pY*_K`).
Consistent with MINIMUM §7.

**Forced input.** `E=p+2d`, `S=Z=1`, `K=2R+k∈(0,4u)`, `H=2V−l∈(0,4w)` (`2V>l` ⇔ `l(p−d)>1`), `V=p−R`, `F=R+k`, `G=V−l`,
`Rl−Vk=1`, `A=−2`, `B=−1−kl`. Both labels are negative (`p≡1 (8)`). `q<√p` by the quotient/remainder argument. The test
`u=q,w=1` gives `W=H=3`, `G=2`, `A=3F−E`, `B=3F−K`, hence `|·|<8q`. All of this matches MINIMUM §§9–10.

**(16).** All five expressions for L agree, which I checked by direct expansion using `WH=4wG+1`. They are integral
because `n,m` are.

**(17).** `G·|L|=|XU−AB|≤XU+Γ²`. For `XU>1`, `t≥1` gives `XU≥F+1`, hence `EK≤4uXU`. Dividing the last line of (16) by XU
gives `4w≤(4u−1)²+4uΓ²+1+Γ²+(8u−2)Γ≤16u(u+Γ²)` (using `Γ≥1`). The "always" scale is
`(1+Γ²)(16u²−4u+1)≤16u²(1+Γ²)`. At `XU=1`: `E=K=4u−1`, `p≡1 (4u)`, `χ(u)=+1`. Correct.

**§8 theorem (18).** With `L=0` the chain holds as written:
* `(U,K)=(X,E)=1` gives `U|A` and `X|B`; then `AB=XU` gives `A=αU`, `B=αX`, `α=±1`.
* `n,m≡1 (4)` and `K,E≡3 (4)` force `α=−1`.
* The three factor identities follow. `g=(E,K)` is odd and prime to F, so `(g,U)=1`, `g|w`, `W≡1 (g)` and `p≡−1 (g)`.
* With `a,b,h`: `pb≡a (4h)`, `ab≡1 (4)`, and `ab≡1 (8)` when h is even. Then `(h|b)=(a|b)(U|b)` and `(h|a)=(b|a)(X|a)`.
* `(b|a)(a|b)=(−1|a)` because `a≡b (4)`. Also `(X|E)=(U|K)=χ(u)`, with the supplement at 2 when u is even, and removing
  g is harmless since `X≡U (g)`.
* So `χ(w)=(−1|g)(−1|a)=(−1|E)=−1`. Correct.

The transfer step: `pF=ER−S`, `4wC₀=pK−E`, `EV=pX−C₀` and `S−C₀=E(R+V−p)` give `E|p+1−4uK(Z−1)`. The exit word
`4/p=1/(Cz)+1/(pC)+1/(pCz)` checks. It is the **`p+1` boundary** of ★ (the triple `(u,B,C)=(z,1,C)` in FRONTIER §2.1's
`4uBC−u−B=p`), so "pays ★" is correct. Absence of this word (`p+1` with no prime `3 mod 4`) does **not** make p a
★ zero; see the erratum below §2. `4u=F+t+X+U≤XU+X+U` holds because `F+t≤Ft+1`.

**(19).** `W|E+AD` follows from `n` integral and `4w≡D (W)`. The nonvanishing argument is correct: `a|4w`, `a|W`, then
`a|p`, so `a=1` and `E=D≡1 (4)`, a contradiction. The bounds `D≥W/(2Γ)` and `D₁/H>1/(2Γ+1)` follow, and so does the K/F
bound in both sub-cases. The layout swap `(E,W,A,X)↔(K,H,B,U)` is a genuine symmetry, because A↔B and F,G are fixed.

**§9.**
* `W,T≠1`. Integrality of `S,U,λ`; `λ≥1` since `WT≥9`.
* `0<c,e<d` (d prime). `a≤(2d−1)/T` in both regimes, so `ab≤(2d−1)²/(4d−1)<d`, hence `0≤h<d`.
* (20); the formula for h; `χ(M)=−χ(a)`, `χ(Q)=−χ(e)`. The h=0 structure: `(a,c)=(b,e)=1` give `c=b`, `e=a`, `στ=+1`.
* The product `(4aλ−W)(4bλ−T)=4λh+στ` and the obstruction `λ|dS` (the other sign is impossible mod 4).
* Reciprocity: `(d|W)=(d|T)=−1` in all four sign branches. `(λ|W)=−(−στ|W)` is −1 exactly outside `σ=τ=+1`.
* `(e|W)=1` and `e≤3⇒e|S` at `σ=+1`. For τ=−1 the charge at U is `M−c`, with `4U>T` ⇔ `(p−d)T>1`.
* The three payments, by explicit δ:
  * `δ=eS | (pbS)²`, Type II: two denominators are divisible by p;
  * `δ=p²Uc | (pUa)²`, Type I;
  * `δ=p²dλ | (pdS)²`, Type I.

## 2. Independent replays (all green)

All runs used `uv`, `ulimit -v 4000000`, one process, <1 GB, Python + numpy/sympy.
1. **§§7–8 exhaustive.** Every prime `p≡1 (24)` with `73≤p≤5953` (89 primes) and every ordered pair `1≤u,w<p`,
   **1.016·10⁹ pairs**. Checked: integrality of n,m; all five forms of L in (16); (17) whenever `L≠0`, `AB≠0` (exact
   integer re-check of float-flagged cases, since the int64 bound overflows); every `L=0` case (139) for
   `A=−U`, `B=−X`, `χ(w)=−1`, both divisibilities in (18), `4u<(Γ+1)²` at `XU>1`, and `E|p+1` at `Z=1`; (19) in both
   orientations on 8.1·10⁸ tested pairs. 0 failures.
2. **`A=0`/`B=0` exits.** For all primes `p≡1 (24)`, `73≤p≤1249`, all 132 + 286 unordered vanishing cases have `E=W` (resp. `K=H`),
   `E|u+w`, and an actual two-unit completion found by divisor search.
3. **§9.** Every prime `p≡1 (24)` in (70, 60000) with every negative prime `d<p/2` (**615,490 (p,d) cases**), plus every
   40th such prime in [10⁶, 3·10⁶) with `d<3000` (92,404 cases). Checked: every displayed identity and inequality of
   (20)–(21); the sign laws; the h=0 structure; the identification of T in the complementary pair at the least
   nonresidue (1,163 cases); and the claim that `c≤3` and `e≤3` imply the divisibility tests. The three bullet payments
   were built and verified as exact rational identities `4/p=…`: 6,302 Type II, 7,187 Type I at U, 8,213 Type I at d.
   h=1 occurs 9,310 times and h=0 7,877 times, so neither is vacuous. 0 failures.
4. **Worked examples.**
   * `p=358681`: prime, `≡1 (840)`. The rows, `A=−31`, `B=−7`, `L=0`, the two size claims, both "neither divides"
     claims, `p+1=19·18878`, `χ(w)=−1` and `χ(u)=+1` all reproduce.
   * `p=3361, d=11`: `σ=τ=−1, W=17, T=13, λ=5, a=b=1, c=2, e=6, h=1, M=611, Q=305` all reproduce.
5. **Forced input and the `u=q,w=1` test.** 60 random primes `p≡1 (24)` in [10⁶, 2·10⁶], each at the least nonresidue
   and up to 5 further negative d (360 cases).

**New falsifier datum (add to note).** The `L=0`, `Z>1` branch of (18) is non-empty and can survive every listed exit.
Of 11 such ordered cases for `p≤1249`, 10 pay by a common `3 mod 4` prime. The survivor is `p=1249, u=158, w=305`:
`E=15, K=295, Z=2, A=−288, B=−8, (E,K)=5`. Here `p+1=2·5⁴` has no prime `3 mod 4`, so the `p+1` boundary word is
absent at 1249. This shows (18) at `Z>1` is a necessary condition, not an exit. It says **nothing** about ★ at 1249,
which is ★-soluble: `1249=4·5·66−5−66`, `(u,B,C)=(5,66,1)`, by my exhaustive R(p) enumeration (see the erratum).

> **Erratum (follow-up commit).** The first version of this file called 1249 a "★ zero" and said it "confirms the F4
> line concretely". That was wrong: it confused ★ (R(p)=0, FRONTIER §2.1, B1_LINE §3.6) with the absence of the `p+1`
> boundary word. Corrected checks, by exhaustive enumeration of `4uBC−u−B=p`:
> * The ★ zeros `≡1 (24)` below 6000 are exactly **409, 577, 5569**. This agrees with the census, which starts at 409.
> * 1249 and 3361 are ★-soluble, via `(5,66,1)` and `(34,5,5)`.
> * At 409, 577 and 5569 there are **no** pairs with `L=0` and `AB≠0` at all. The F4 line is therefore consistent but
>   only vacuously tested in this range.
>
> No other conclusion of this review depended on the slip. Every claimed payment was checked as an explicit identity for
> `4/p`, and the Type I/II labels were re-checked by which denominators carry p.

## 3. Challenges and debate

* **What §8 buys.** (17) and (18) together give the following for a failure prime (no ES solution). Every pair with
  `AB≠0` and `w>p/4` has `L≠0`, hence `p<16u²(1+Γ²)`. So **small u with a far companion needs `Γ≳√p/(4u)`**. This is the
  sharpest usable consequence, and the note only says "(17) binds". It is a lower bound on prices in one corner. It does
  not contradict MINIMUM's `Γ_min<8q₀`, which is attained at `w=1` or at `u≈p/2`. It supplies nothing. I agree with
  "no global bound forcing (18)'s exit".
* **§9's "simultaneous drop".** `h<d` is a drop in an arithmetic numerator, not at p. The note says this itself (the
  `p=3361` example, and the recurrence failing to preserve `σp mod 4λ`). The three bullet payments are the
  single-label `F|uS²` tests of §6 and MINIMUM §7, re-indexed at U, d and the static level `pbS`. They are not new exit
  types. Hence NULL.
* **Sign discipline.** §9 correctly separates the charge c (τ=+1) from `M−c` (τ=−1), and separates the static label `Q`
  (σ=+1, `Q≡3 (4)`) from σ=−1. I tried to break the sign laws with all four (σ,τ) branches across 7·10⁵ cases and
  found nothing.
* **MINIMUM interface.**
  * Definitions agree: `E=aS−p=[−p]_a`, the same K, R, F, A, B.
  * The forced seed and the `w=1` test are exactly MINIMUM §§9–10.
  * ORDER's `XU=1⇒E=K⇒E|p+1` is proved under `L=0` (via `g|W−1`), which is consistent with MINIMUM §8's `Q=1` case.
    MINIMUM instead uses a negative label, since in general `E=K` only gives `a|p²−1`. ORDER should not be cited for
    `E=K⇒E|p+1` outside `L=0`.
  * There is no conflict with MINIMUM (8)/§9: a distant w does not make W large.

## 4. Required fixes (by location)

* **H1 (§0 Scope).** "Round two uses positive representatives" is false for §9, which uses **signed** representatives
  modulo 4d. Write "§§7–8 use least positive residues and `1≤u,w<p`; §9 uses signed residues modulo `4d`".
* **H2 (§7, notation).** In one paragraph, `X` (=E−F) and `X_E` (=(p+E)/4 from §5) collide, and K, L, M, Q, U, C, D are
  silently re-bound from §§1–4. §9 then re-binds W, S, U, T, M, Q, a, b, h against §§7–8. Add a two-line notation table at
  the head of §7 and of §9, or write `(p+E)/4` for `X_E` in §7. At minimum, state in §9 that `U,W,S` there are **not**
  §7's.
* **H3 (§8 theorem).** Rewrite "Otherwise `4u<(Γ+1)²`" as "If `XU>1` (in particular when no exit above applies),
  `4u<(Γ+1)²`".
* **H4 (§8 theorem).** Replace "This changes the search position: no payment at either displayed index is required"
  with the explicit consequence: in a failure, every `AB≠0` pair with `w>p/4` has `p<16u²(1+Γ²)`; and the L=0 branch at
  `Z>1` needs no payment at u or w.
* **H5 (§8 / §0 F4).** Add the survivor `p=1249, (u,w)=(158,305)`, `(E,K)=5`, `Z=2`, as the witness that (18) is not an exit at
  `Z>1`. At 1249 the `p+1` boundary word is absent, but ★ holds via `(5,66,1)`. When citing it, keep "★ zero" and "no
  `p+1` boundary" apart, as in FRONTIER §2.1.
* **H6 (§0 Review).** Replace "Round two §§7–9: none" with a pointer to this file and its coverage.
* **H7 (§0 Triage).** State "round two: NULL (WAVES only)" explicitly.

## 5. Coverage and what was not checked

* **Checked:** every new line of §§7–9 and the §0 edits, by hand; the replays above.
* **Interfaces:** §5's two-term criterion and §6's `F|uS²` exit, re-verified by explicit construction only in the
  instances that §9 invokes.
* **Not checked:**
  * §§1–6, beyond those interfaces;
  * WILD §9, SHORTCORE §1 (only the "K4" remark relies on it, and no conclusion does) and MIRROR §18;
  * priority or novelty;
  * whether the paired-center objective is a useful search target.

The exhaustive §§7–8 replay covers `p<6000` only; for larger p it rests on the hand proof, which I consider complete.

## R. Scripts

The scripts lived in `/tmp/order_r2/` and are not committed, per the instructions (only this file is). They are
`replay7_8.py` (numpy, exhaustive over pairs), `replay9.py` (sympy, §9 identities, signs and explicit payments) and
`misc.py` (examples, `A=0`/`B=0` exits, the L=0 census, the forced seed). Each ran in under 4 minutes.
