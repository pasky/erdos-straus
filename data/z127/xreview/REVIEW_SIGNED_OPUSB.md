# Hostile cross-lab review: `notes/z127/SIGNED.md` at c62b19046 (Opus, reviewer B)

Object: `git show c62b19046:notes/z127/SIGNED.md`, with the main focus on the §4 extension (`git diff ae0af1a75..c62b19046`,
which touches the note only: no scripts or data were added) and on the §0 density and height claims. §§1–3 were
spot-checked numerically, not re-proved line by line.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §4.1, §4.2, the transfer lemma (10) or the §0 claims.
The fixes below are about quantifier wording, two proof steps that should be spelled out, and replayability. **No CLAIMED
proof of ES** is involved: everything is density-scoped, and the note says so. Triage **BARRIER-SCOPED** is agreed;
`STATUS delta: none` is agreed.

## 1. What was checked, and how

### 1.1 Hand checks, line by line
* **§4 set-up.** Cost one means W∈{N,T}. With W in place of U, (1) is a genuine Type I/II test for every `W | n²`: the
  other factor `n²/W` integrates the triple because `16·W·(n²/W) ≡ p² (mod f)`. "I on U", "I on T" and "II on either"
  are recovered. ✓
* **(8).** Write `W=uN/v` or `W=uT/v` in lowest terms. u and v are composed of primes of n, so they are coprime to f.
  I on `uN/v` gives `f | 4ug²L+v`. I on `uT/v` uses `4T=AB` and gives (b). II on `uN/v` reduces to
  `4gL(ug+vR)`; II on `uT/v` reduces to `4LR(uR+vg)`, which is (c) with u and v swapped. ✓
* **Pinning ⇒ f>H.** I re-derived `χ(L)=−1` from (6) using the facts below. ✓
  * `(A,B)=1` makes C, D, r and x units mod f.
  * `−CD` is a square mod f, and `f≡3 (4)`, so `(CD/f)=−1`.
  * `(l/p)=(−f/l)=(l/f)` for odd l, using `f≡3 (4)`. For `2|L` one has `p≡−f (8)`.

  With p a square mod every odd prime ≤H and `p≡1 (8)`, the kernel L needs a prime factor >H, so `f≥D,4C>H`.
* **Large F (`F>X^{1/8}`).** Each step holds:
  * `Dr²≥F/2` or `4Cx²≥F/2` forces one of the four variables to be `≫F^{1/3}`.
  * The other three variables together with g have product `≤n/(big)≪X/F^{1/3}`, giving `≪X^{1+o(1)}F^{−1/3}` tuples.
  * Each of the six eliminations was re-derived, for example `x²·(a) ⇒ f | ug²D²r²−vx²` and
    `D·(ug)²≡D(vrx)² ⇒ f | Du²g²+4Cv²x⁴`.
  * All four vanishing cases give `W=B/(4A)` or `A/(4B)`. These are non-integral because `(A,B)=1` and `A≥3`, `B≥4`.
  * Total `X^{1+o(1)}F^{2θ−1/3}=X^{1+o(1)}F^{−2δ}≤X^{1−δ/4+o(1)}`. ✓
* **Small F.** Each step holds:
  * `M=4CDrx=2√(LAB)≤f²`, and `[Q,m]≤Q(2F)³≤X^{1/2}`.
  * g lies in at most `2^{ω(f)}` classes for (a) and in one class for (c). Because `(M,f)=1`, this gives classes of p mod `Mf`.
  * Local-fraction bookkeeping: Q has odd primes >7 only to the first power, and the retained fraction is `2/(ℓ−1)` there.
    The identity `φ([Q,m])φ((Q,m))=φ(Q)φ(m)` holds.
  * Brun–Titchmarsh (Montgomery–Vaughan form) is used at `q≤X^{1/2}`, so `log(X/q)≥½log X`.
  * The constant in (9) is independent of H. ✓
* **Case (b).** Each step holds:
  * `S=min(A,B)`, and the other entry is `≥F/2`.
  * f divides the nonzero `uS²−v`, giving `F^{o(1)}` choices of f and hence of (C,D,r,x), since the squarefree
    decompositions of A and B are unique.
  * `M≥2dz√(F/2)` because `L≥d`.
  * `∑_{dz²≤2F}1/(dz)≪log²F`.

  The band cost is `F^{2θ−1/2+2ε}=F^{−1/6−2δ+2ε}`, and the dyadic sum from H/2 gives (7) once `2ε<δ`. ✓
* **The theorem's density.** The pinned population has relative density `2^{−(π(H)−4)}` in the class. The H chosen
  through (7) depends only on δ (and the implied constant). Item 2 holds on density one, so it survives intersection
  with item 1. So the lower density bound is independent of J, as claimed. ✓
* **§4.2 construction.** Every hard class is `1 (24)` ✓. For C=2, `9·7≡15≡−9 (24)` ✓. For C=5 the congruence holds
  mod 4, mod 5 (using `D≡p`) and mod 3 ✓. `3∥p+4C` implies `3∤g` (`8g=t+3` or `20g=t+3` with `3∤t`) ✓. The (6)
  identity `p=12gCD−9D−4C` holds, and reduction holds (`3≤2gC`) ✓. `f≡7 (8)` and n even ✓. II with `W=n/l` for
  `l≡−1 (f)` ✓.
* **Transfer lemma (10).** The basic facts:
  * All five displayed identities hold.
  * `k=mz−1`, `q/2<k<q`, `k=[−p]_{4q}`, and `k>f ⇒ V<0`.
  * The discriminant is `f²−16lz²<0`.
  * `χ(q)=−1`, re-derived for composite and even q via `(p/q′)=(q′/e)`, `(2/p)=(2/e)=1` and `q≡−2 (e)`.
  * `s∤q` uses `p≢1 (s)`.

  The miss proof is right, and I checked all three sign patterns of `k | −αB₀+βmwj`:
  * `(1,1)`: `|·|<B₀+16B₀²m³`.
  * `(−4B₀,m)`: `|·|<4B₀²+16B₀²m⁴`.
  * The **swapped** case `(m,−4B₀)`: `|·|<mB₀+64B₀³m³`. This is `<mB₀+16B₀²m⁴` **only because `m>4B₀`**.

  All three bounds are `<k` under `k>17B₀²m⁴`. The step "one of i,j is ≥k/(2m)" in the second case also needs
  `m>4B₀`, through `i≥k/(4B₀)` or `j≥k/m`. The window criterion (all positive `ij | X` with `k | i+j` or
  `k | pi+j`) is exact for prime p with `p∤X`. ✓
* **Reverse decoding.** `z | k+1` implies `z | q+2`, `2(p+f)=(ef−1)z` and `16 | ef−1` (z odd). I also checked
  `4 | k+1` from `p≡1 (8)`, which confirms the OBSTRUCT form `z | (k+1)/4`. ✓
* **Density supply (§4.2, last paragraph).** The argument is a finite fixed list with CRT plus fixed-AP PNT, giving
  independent Bernoulli variables with probabilities `1/(D−1)` and `1/(l−1)`, then Chebyshev. The exclusion
  `p≢1 (s_D)` costs `∑1/(s_D−1)`. The k bound becomes automatic as p grows for a fixed list. Since the good property is
  intrinsic to p, "lower density ≥1−η for every η" gives density one. ✓ One caveat on this paragraph: the `s_D` must
  avoid every D of the list as well as `B₀f` (see F5).

### 1.2 Independent replays
All replays ran under `ulimit -v 1000000`, one process each, in `mktemp -d` scratch (`/tmp/signed_opusb.dhZoyE/`, not
committed). Each finished in under 35 s.

| # | what | result |
|---|---|---|
| R1 | The §4.2 prime-marker example `p=18663409, f=7, l=17, s=5` | Values reproduced: z, e=39, m=20, `q=5352007` prime, `k=2744619>2720000`, `V=−411692`. The I triple at `n=4665854` is valid, and `q` divides both other denominators. **The window `X=q` fails**, checked independently by enumerating every `d | (pX)²`, `d≤pX`, with `k | pX+d`. `1259 | n` gives a valid II triple. |
| R2 | Random instances of lemma (10) at f=7, 15, 23, with p prime and `≡1 (8)`, in `[10⁶,4·10⁸]` | Instances satisfying the conditions: 33 in one run and 40 in another (the random stream differs). In every one the whole old window failed (0 counterexamples), and all identities, signs, `χ(q)=−1` and the triple validity held. **Control:** instances violating the size or s conditions had the old window pay in 86–93 of about 280 cases. So the conditions are not vacuous. |
| R3 | Reverse decoding ("using the rule from a failed source") for random primes `1 (8)` below 10⁷ and `B₀≤5` | 241–253 decodings with odd q, each giving a valid I triple at `n=2lz` with `q` dividing both other denominators. |
| R4 | (8) and its eliminations against the direct test (1), on 20 000 random (6) tuples with `(n,f)=1` and `u,v≤5` | About 102 000 W checked. All equivalences, implications and non-vanishings held. `χ(L)=−1` held on all 2072 tuples with p prime and `≡1 (4)`. (A first run without `(n,f)=1` failed, correctly: (8) needs u and v to be units mod f. This holds automatically for genuine slots.) |
| R5 | **End to end, §4.2 with C=5, D=19 (f=191, B₀=24)** | Built by CRT: `p=196250579462381462209≡289 (840)`, `≡1 (9)`, `19 \| p+20`, `g=172149631107352160` (`3∤g`). I primes `l=5527` (m=232, s=29) and `10111` (m=424, s=53); II primes `4201` and `4583`. Results: both I completions are valid with negative carries; both old windows `X=24q` **fail entirely** (exact divisor enumeration); both II triples are valid. At this p no W of cost ≤2 pays, and incidentally the direct window `(p+A)/4` fails too. |
| R6 | §2 theorem by brute force, all primes `29≤p<2600`, all n, all representations (L,a,c) in both orders, all markers `q \| b` | 5538 II triples and 13 308 carries: **all negative**. In all 71 short-range cases, `k=f+4T<q` and `\|V\|q=4L²c³f·b`. The global minimizer has squarefree L, `c<a` and `q=b`. List (4) gives exactly the short-range minimum. The list minimum is `≥4ℓ`. |
| R7 | §2 and §3 numerics | 3361: `b=10, k=39, V=−9782`. The tables 35569, 70009 and 76441 each pass exactly the stated test, with `3∤g`. 49037: `n=839160, f=3307603`, the complement test passes, and the denominators are `12441, 170648589351240`. |

### 1.3 Not checked
* The proofs in MINWIND §§6–7 are cited for "reduced with `r∤g` ⇒ the supplied trace cannot pay directly". I did not
  re-prove them. R5 is one instance, consistent with the citation.
* I did not re-prove MIX §1 or the OBSTRUCT identification. I re-derived the window criterion myself.
* §3's "neighbouring slots" gcd argument and the "where the first and third tests can occur" reduction inequalities were
  only read, not re-derived.
* There is no empirical test of item 1. It is an ineffective density statement, so no finite census can confirm or
  refute it.
* Priority and novelty were not checked.

## 2. Critique and challenges

1. **§0 quantifier (form, but it matters).** "On relative density one … arbitrarily many slots … arbitrarily many
   completions" can be read as one density-one set on which the counts are unbounded at each p. That is impossible for
   a fixed p. What is proved is: **for each J**, a density-one set (depending on J). A diagonal argument does give a
   single density-one set along which the counts tend to ∞, but the note does not say this.
2. **The scope of item 1's "cost".** Height is measured only relative to the two owners N and T of the **same** (6). Item
   1 therefore excludes cheap perturbations of square-launch owners. It does **not** exclude a cheap W relative to some
   other natural owner at the same n, for example the `W=4l` and `W=n/l` of §4.2 measured against themselves. The
   phrase "controls the minimum over both types and all splits at these n" is correct only in this cost metric. It
   should not be read as "no small payment exists at n".
3. **Size regime of (10).** `m>4B₀` and `k>17B₀²m⁴` force roughly `p≳f⁷/60`. So the failed-window → negative-marker
   transfer is only established for very short slots, `f≲p^{1/7}`. This is not an error, since §4.2 uses fixed f, but
   it should be stated in the lemma's scope. Item 1, by contrast, is about `f>H`. The two items live at different
   scales of f; they are joined only by density.
4. **Value of item 2.** ES is already known for almost all p, so a density-one existence of completions adds structure
   (genuine negative carries out of entirely failed windows) and no supply at a prescribed prime. The note already
   disclaims this ("No application of 2 to its exceptional primes is justified"). Fine.
5. **Triage.** Item 1 is a genuine scoped no-go: no proof of ES of the form "at each hard p, some square launch admits an
   owner change of height ≤ f^{1/6−δ} that pays" can exist. It is of the same genre as z86 `CARRY` ("requires large
   slope height") but has a different root cause. One FRONTIER §6 line, merged with the z126 WILD4/MINWIND
   direct-packet line if the orchestrator prefers. This is BARRIER-SCOPED, not BROAD: the cost metric is
   launch-relative.

## 3. Required fixes (by location)

* **F1 (§0 Result 2, Theorem item 2 wording).** Replace "arbitrarily many … on relative density one" with "for each J≥1,
  on a set of relative density one (depending on J), at least J slots … each with at least J completions of each type".
  Optionally add the diagonal "→∞ on one density-one set".
* **F2 (§4.2 miss proof).** Spell out that `m>4B₀` is used twice:
  * in "one of i,j is ≥k/(2m)" (second case: `i≥k/(4B₀)` or `j≥k/m`);
  * in bounding the swapped case `(α,β)=(m,−4B₀)` by `mB₀+64B₀³m³<mB₀+16B₀²m⁴`.

  Also replace "nonzero by opposite signs in the second case" with "the two terms have the same sign (α and β have
  opposite signs)".
* **F3 (lemma (10) statement).** The proof never uses primality of l, and "Using the rule from a failed source" relies on
  that. State the lemma for odd l (odd needed for `2l | n` and for W), and keep primes only in the supply. Add the size
  scope `p≳f⁷/60` (§2 item 3).
* **F4 (§4 "This controls the minimum…").** Add "in this cost metric (relative to N,T of the same (6))" (§2 item 2).
* **F5 (§4.2 density).** "Choose an odd prime s outside the progression modulus and `B₀f`": make explicit that the
  modulus includes **every D of the finite list** and all l's already chosen. The natural first choice can collide; for
  D=19, l=3617 gives m=152=8·19, s=19=D (found in R5). That collision happens to be harmless, because `p≡−4C (D)`
  already gives `p≢1 (D)`. Still, the independence bookkeeping should say this. Clarification only.
* **F6 (replayability, minor).** §§3–4 rest on "substitution and trial division". Ship a short inline `uv` snippet in
  WILD4 style for the four §3 checks and the 18663409 example. My R1/R7 code can serve.
* **F7 (§0 form, optional).** There are two "Result:" lines. AGENTS §2 asks for one sentence; merge them or label them
  Result A and Result B.

Final triage: **BARRIER-SCOPED** (FRONTIER §6, one line). STATUS delta: none. The label stays PROVED (rel. as listed in
§0), with the fixes above.
