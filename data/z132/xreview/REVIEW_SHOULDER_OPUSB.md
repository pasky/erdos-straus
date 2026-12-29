# Hostile cross-lab review B of z132 SHOULDER at `6ae1bf278` (Opus)

Reviewed: `git show 6ae1bf278:notes/z132/SHOULDER.md` (97 lines). This is the whole of `git diff 471e59584..6ae1bf278`: the
commit has no scripts or data. Interfaces checked: [PUSH](../../../notes/z132/PUSH.md) at `f4b35986b`, which is a sibling
commit of SHOULDER on parent `471e59584`, CHARGE §3, MESH §2 (P size and GRH error) and LIT_SCOUT §2, all at `471e59584`.
Reviewer: Claude Opus. Author: Astra. So this is a cross-lab review.

**Verdict: ACCEPT-WITH-FIXES (minor).** There is no CLAIMED proof and no major flaw. I agree with the triage NULL (partial
descent on a family) and with STATUS delta none. §1 is correct as stated. The proof has one gap in exposition (positivity of
r), which can be filled in one line. The §§2–3 supply and the deletion are correct relative to the stated inputs. The
margins are purely asymptotic (`p^{−.00005}` and `p^{−.0012}`) and should be stated as such. The label wording leans on
PUSH, which has not been reviewed.

## 1. §1 lemma: checked line by line

* **Reduction.** From `tk=p+4W²` and `4x=p+k` we get `x≡−W² (k)`. Multiplying the basic congruence by v and cancelling p
  (allowed since `k<p`) gives `II: k|v+ah²` and `I: k|v−4W²ah²`. ✓
* **Case `v≥k/2`.** Here `Fa=x/v≤2x/k≤(t+1)/2+o(1)`, so `Fa²≤(Fa)²=p^{o(1)}`.
  * I has `0<1+4Fa²h²<k`, so I is impossible. ✓
  * In II, `k|4(Fu²−W²)` with `|Fu²−W²|≤p^{o(1)}W²<k`. Hence `Fu²=W²`. Then `F|(x,W²)=1`, so `u=W` and `a=1`. ✓
* **Case `v<k/2`, II.** We get `ah²>k/2` and `Fv²=(x/a)²/F≤W⁴p^{o(1)}`. Multiplying by `Fv` gives
  `k|Fv²−W²h²`, so the two are equal. Since `Fv|x`, `(Fv,W)=1`, which contradicts `W²|Fv²` for `W>1`. ✓
* **Case `v<k/2`, I.**
  * r and s are integers: s follows by multiplying by `Fv` and using `x≡−W²`. ✓
  * Identity: `rFv+s=4W²h²(x+W²)/k=(t+1)W²h²`, because `x+W²=k(t+1)/4`. ✓
  * `Fv²≥k/2` holds since `s≥1` and `4W⁴h²≤4p^{.9}<k/2`. ✓
  * `Fr²s≤Fr²·2Fv²/k=2(rFv)²/k`. This uses `4W⁴h²≤Fv²` (not stated, but true), and `rFv<(t+1)W²h²` from `s>0`.
    Together they give `Fr²s≤2(t+1)²Y⁸/p`. ✓
  * Congruence (1): mod `W²` we have `rFv≡−s` and `tFv²≡tsk≡ps`. Hence `ts²≡tF·r²Fv²≡pFr²s`. ✓
  * Nonzero: `ts≤p^{o(1)}·Y⁸/p≤p^{.2+o(1)}<p≤pFr²`. ✓
  * Counting: the tuples `(F,r,s)` with `Fr²s≤N₀` number `≪N₀ log N₀`, or zero if `N₀<1`. Times t, and times
    `d(N)=p^{o(1)}` values of W per tuple, this gives `(1+Y⁸/p)p^{o(1)}`. ✓
  * The bound is uniform in Y and over all `t≤` the fixed cutoff. For `Y<p^{1/8−ε}` there are no tuples at all, which
    matches CHARGE (2) with `R=W²`, `D=1`. ✓
* **Gap (fix F1).** The text says "Both are positive: r=0 would give W|v". That rules out only `r=0`. The missing step is
  that the numerator `4W²ah²−v` exceeds `−k/2` because `v<k/2`, and it is a multiple of k, so it is `≥0`. Only then does
  `W|v|x` exclude 0. True and easy, but needed.
* **Uniqueness.** "Uniquely at `F=1,u=W`" holds: the only lift with `h≤W` is that one. ✓

**Replay A** (`lemma.py`, about 70 lines, Python, one process, `ulimit -v 1e6`, under 90 s). This is a brute-force
enumeration of all lifts `F|x`, `u≤W`, `T∈{1,p}` with `h≤W` at the levels `k=(p+4W²)/t`.
* Ranges: t prime, `t≡3 (4)`, `t<60`; `(x,W)=1`; random primes `p≡1 (4)`.
* Large p (6 primes in `[10⁷,10⁹]`, `W<400`): 1430 levels.
  * In every case the only lift was `(II,F=1,u=W)`.
  * 24 levels met a crude proxy of the size hypotheses. All 24 had a unique minimizer W.
* Stress run (40 primes in `[2·10³,6·10⁴]`, W up to `√(2p)`, so the size hypotheses deliberately fail): 3748 levels and
  4528 lifts.
  * These included 555 Type I lifts with `v<k/2` and 124 Type II lifts with `v<k/2`.
  * All 555 Type I cases satisfy `r≥1`, `s≥1`, the identity and the divisibility (1). There were no violations.
* This checks the algebra and the sign argument in general. It does not check the size inequalities asymptotically.

## 2. §2 supply

**Sizes.**
* `H∈(8X,16X]` and `G≍m`.
* `W=G/l` lies in `[51p^{.075}, p^{.156−.0249}=p^{.1311}]`. ✓
* `G` is an integer because `H≡3 (10)` gives `H²≡9 (20)` and `m≡11 (20)`. ✓

**l band.**
* `−m<0` is not a square, and the conductor is `≤4m`. ✓
* GRH relative error `≪p^{−.012}` at `l≈p^{.025}`. ✓
* The reciprocal mass is `≈½log(.02495/.0249)≈10^{−3}`: positive, but tiny (constant only).
* The O(1) prime factors of m in the band have negligible mass. ✓
* The remark that a single dyad would cost `1/L` is correct, and fatal against the polynomial-in-w budget. ✓

**q class mod 40l.**
* `Pq≡11 (40)` is equivalent to `H≡3 (10)`. ✓
* `l∤P`, because P's prime factors are `≤exp(L^S)=p^{o(1)}` (MESH line 37). `l≠q`, because `q>Q≫l`. ✓
* GRH relative error `≈lM L³/√Q=p^{.02495−.025+o(1)}`, where M is the extra modulus and `M,P=p^{o(1)}`. ✓
* This is a margin of `p^{−.00005}`: valid, but only as an asymptotic statement. See fix F3.

**t construction.**
* `m²+100l²p≡1+4≡5 (8)`. It is prime to `5p` (since `m≡1 (5)` and `m|5p+1`) and to l (since `l∤m`).
* So its squarefree part is `≡5 (8)`, which is neither 1 nor 3 and contains a prime outside `{2,3,5,p}`. ✓
* All three twists are then nonprincipal on top of the classes mod 120. ✓
* The product of `−m±10lZ` is `m²+100l²p`, so exactly one of the two is a square. Then
  `20lW≡±10lZ ⇒ 4W²≡−p (t)`. ✓
* `t≡3 (8)`, `t≡1 (15)` give `(t+1)/4` odd and prime to 15, so `r≥7`. ✓
* `(W,(t+1)/4)=1 ⇒ (W,x₀)=1`, via `tx₀−W²=p(t+1)/4`. ✓

**Bonferroni and second moment.**
* Order `j≈100w`, with event mass `O(log w)`. ✓
* Terms and moduli: `L^j=exp(O(w²))=p^{o(1)}`. ✓
* `E[X]≫w^{−2}` and `E[X²]=O(1)`. Paley–Zygmund then gives `≫w^{−4}`. ✓

**`r|m`, `r>L²`.** The cost is `O(L^{−1})`. The trivial count's term `lL/Q` is `p^{−.025}`. ✓

**Multiplicity.** Each `(P,q)` determines G, which has at most 6 divisors l in the band. ✓

**Replay B** (`constr.py`, same limits). It builds 396 toy instances of (3) with `m` prime `≡11 (20)`, `m|5p+1`, and p in
the six classes mod 840 (random l, t, H by CRT).
* In every instance:
  * exactly one of `−m±10lZ` is a square mod t;
  * `t|p+4W²`;
  * `(W,x₀)=1`;
  * the identities of PUSH (3): `x₁=Gd`, `5k₁=1+dH²`, `k₁≡3 (4)`, `d≡2 (4)`, `(G,H)=1`, and the Type II validity of
    `F=G,u=dH`.
* At toy sizes `k₀<p` held only 38 times and `k₁<p` never held (H is too large against m). So no minimum checks were
  meaningful there.

## 3. §3 deletion and the PUSH/THREE interfaces

* **Deletion.** At `Y=p^{.1311}`, `8·.1311−1=.0488<.05`. ✓
  * For fixed W: `H²≡−m (W)` and `(W,m)=1`. The latter holds because a common prime would divide `H²`, and 2 and 5 do
    not divide m. ✓
  * This gives `2^{ω(W)+1}=p^{o(1)}` classes. Since `W>16X`, each class holds at most one H, and so at most one q (and
    l) at fixed P. ✓
  * The deletion bound is uniform in P, so "even at each fixed P" holds. ✓
  * The margin is `p^{.05−.0488}=p^{.0012}` against `P^{−1}p^{o(1)}`. Asymptotic only (F3).
* **k₁ lock (PUSH §1, (2)).**
  * With `W₂=H` and `W₁=∞` (since `4∤d`):
    * `16C²G²H⁸≤4m²G²H⁴≍m⁴H⁴`, against `k₁≥pH²/m`. This requires `5α+2β<1`, which holds: `.88`. ✓
    * `4G²H²≪m²H²<pH²/m`. ✓
  * `m>H²` (from `m≥1024X²>256X²`) and `4G<p` give `k₁<p`. ✓
  * `(H,G)|(H,m)=1`. ✓
* **The chain is strict.** `W≥p^{.075}≫16X≥H`. The later steps are inherited from THREE. ✓
  * If `k₀=k₁` held, both minima would coincide, which the two lemmas exclude. So no separate distinctness claim is
    needed.
* **PUSH §3 / MESH interface.**
  * The new supply is a `≫w^{−4}` fraction of the split q with `Pq≡−1 (4)`. That is the same order as PUSH (5), and the
    same as MESH (5)'s `w⁴`.
  * The discrepancy is applied before (3), with one `(t,l)` kept per `(q,P)`.
  * Later credits do not use l. ✓
  * I did **not** re-verify MESH's discrepancy, THREE §§1–2, MANY, REACH, SIDESTEP or INTERSECT. Their interface is
    inherited verbatim from PUSH.

## 4. Labels, scope, screens

* The Scope and NULL triage are honest.
  * "We make no claim that primes satisfying (2) escape previously known solutions; PUSH §4 and WILD §2 apply" is
    adequate.
  * Recall that for the three classes `≡4 (5)` (169, 289, 529 mod 840) PUSH §4 reports an immediate Type I payment.
* F1 is a genuine obstruction: for `p=n²`, `t≡3 (4)` has no `−p` square. F2–F4 make no predictions. ✓
* The Dirichlet GRH Lean wording matches LIT_SCOUT §2 (headline theorems 3–5) and MESH's label. ✓

## 5. Required fixes (all minor)

* **F1 (§1 proof, "Both are positive").** Add the sign step: `0<v<k/2` and `k|4W²ah²−v` force `4W²ah²−v≥0`. Only then
  does r=0 give `W|v`.
* **F2 (§1 proof, `Fr²s≤2(rFv)²/k`).** State that this uses `sk≤2Fv²`, i.e. `4W⁴h²≤Fv²`, and `rFv<(t+1)W²h²` from
  `s>0`.
* **F3 (§2 GRH paragraph and §3 deletion).** Say explicitly that the margins are `p^{−5·10^{−5}+o(1)}` and
  `p^{−.0012+o(1)}` (with `P=p^{o(1)}`). Say that the constants .02495 and .156 are tuned to them. Note that the l-band
  mass is `≈10^{−3}`. All of this is purely asymptotic.
* **F4 (§0 Label).** "PROVED relative to PUSH §§1–3 at `f4b35986b` (before review)" rests on a note that has not been
  reviewed. Either write "conditional on review of PUSH §§1–2", or make the inherited items explicit: PUSH §1 lemma, §2
  Bonferroni and the MESH-discrepancy interface.
* **F5 (optional, Result).** "Extends the opening range … to below 1/7" refers to §1 alone. The application stops at
  `W≤p^{.1311}` because of the deletion budget `8α_W−1<.05`, not because of 1/7. Say so in one clause.

## 6. Coverage and what was not checked

* **Checked by hand:** all of §1; the sizes, characters, CRT classes, Bonferroni, second moment and multiplicity in §2;
  the deletion and k₁ inequality in §3; and the PUSH §1 lemma (2) and identities (3).
* **Replayed:** A (1430+3748 levels, 555 Type I stress cases) and B (396 toy constructions).
* **Not checked:**
  * the GRH prime-character bounds themselves;
  * MESH §§1–5 beyond lines 37/87;
  * THREE, INTERSECT, SIDESTEP and the Hughes adaptations;
  * the PUSH §2 supply beyond its reuse here, and PUSH §§3–4;
  * any numerical onset;
  * priority.

The scripts were run in a `mktemp -d` scratch directory (`/tmp/shoulder_opusb.*`) and are not committed, as the task
requires. They are a direct transcription of the identities above.
