# Cross-lab hostile review (Opus), R1b supplement: z94 SIMULTANEOUS §§5–6 at 8e1dcb128..e1e41c3f3

Audited: `git diff 8e1dcb128 e1e41c3f3 -- notes/z94/SIMULTANEOUS.md` and
`git show e1e41c3f3:scripts/z94_simultaneous_overlap.py`. Single commit e1e41c3f3. The previous report is
`01d5322a9:data/z94/xreview/REVIEW_SIMULTANEOUS_OPUS.md` (R1 at 8e1dcb128).

**Verdict.** ACCEPT. §§5–6 contain no mathematical errors. The R1–R3 fixes are complete. Triage NULL and STATUS delta
none remain correct. There are only optional wording and label suggestions (O1–O4). Nothing here is a proof of ES;
no CLAIMED.

## 1. Previous findings

| item | status at e1e41c3f3 |
|---|---|
| R1 label dependency | **fixed**. §0 reads "rel. GEOM_LATTICE Thm 1; §3 also rel. HEIGHT §10, hence its negative-word decoder". §3 cites ES_JUGULAR §5 and DEDEKIND_ES Thm 4.5 |
| R2 scope of §3 | **fixed**. The new Scope paragraph says these are single-slice tests valid independently of p mod 11; the 55 is the only shared input; the link is elimination of p; 252/1344 primes survive. The §0 result no longer says "near-total" (checked by grep) |
| R3 wording | **fixed**. "a decomposition of 4/r (Type I when r is prime)". "The converse derivation nowhere uses r<p" |
| O1 | adopted ("partial match for Type II at p") |
| O2 | adopted (CERTIFIED for §§2–3 lists, both engines) |
| O3 | the parity remark was added. The reciprocity sign in §2 is still elided (optional) |
| O4 | addressed in the Scope paragraph |

## 2. §5, verified by hand and by sympy

**Mixed point ⇔ split.** With b+c=fz, pc+b=rt and rz=4ebc−1, we get `(b+c)(b+pc) = h(4ebc−1)` with h=tf. Conversely,
take each prime power ℓ^α ‖ 4ebc−1 and put min(α, v_ℓ(b+c)) into z and the rest into r. Correct.

**Exact Type II.** `b+c | h ⇔ 4ebc−1 | b+pc`, and `4ebcv = pc+b+v` is Type II at (e, f=c, b, d=v).
I verified the triple (ebv, pebc, pecv) as an exact sum 4/p for every paying instance in the replay.

**Conic and translated basis.** `b²−Lbc+pc² = −h` holds with L=4eh−p−1. Substituting b=ac+s, L=a+d, p=ad+k gives
`h = Dcs−s²−kc²` and `4eh = (a+1)(d+1)+k = p+1+a+d`. Checked symbolically.

**g.** g=gcd(k,s) satisfies k|eg² whenever k|es² (prime by prime: if v(s)≤v(k) use e·s², otherwise v(g)=v(k)).
g|h, so g² | kh.

**Second point.** (c,s)→(s/g, kc/g) multiplies the form by k/g². Then e′h′ = (eg²/k)(kh/g²) = eh, so L is unchanged,
b′ = (as+kc)/g is integral, and all entries are positive. Correct.

**Identities.** The following were all verified by sympy, using only the constraint 4eh = p+1+a+d:
* `XY = hJ`;
* `J(d+1+4ecs) = kFG`;
* `Y = kcG−Js` and `X = sF−Jc`;
* `k(F−G) = 4e(kc²−s²)`.

**Overlap lemma, both orientations.**
* **First point pays** ⇔ X|h ⇔ J|Y ⇔ J | kcG.
* **Second point pays** ⇔ Y/g | kh/g² ⇔ J | (k/g)X ⇔ J | k(s/g)F.
* **Reduction to j.** Write J=γj and k=γk′ with γ=gcd(J,k). Prime by prime, gcd(j,k′)=1. So the two tests become
  j | cG and j | (s/g)F.
* **Dropping c and s/g.** j|FG, and every prime of c is prime to F=4ec²+1, so j|cG ⇔ j|G. Likewise
  G = 4e′(s/g)²+1 is prime to s/g, so j|(s/g)F ⇔ j|F.

Thus "first ⇔ j|G, second ⇔ j|F" is correct. So are "j prime or 1 forces an exit" and the prime-power corollary
(ℓ^α ∤ F, ℓ^α ∤ G, ℓ^α | FG ⇒ ℓ divides both).

**Search region.**
* **Reduced pairs.** `2s≤Dc` and `2kc≤Ds` together are equivalent to `|s²−kc²| ≤ h`.
* **Bound on c.** h is increasing in s on [2kc/D, Dc/2], so h ≥ kc²Δ/D², giving `c² ≤ D²h/(kΔ)`. Correct.
* **k | H².** eh ≡ e·s(Dc−s) (mod k), so e²h² ≡ (es²)·e(Dc−s)² ≡ 0. The note's one-line reason ("gcd(k,s) divides
  h") is terse but the claim is true.
* **Root choice.** Taking the smaller root is right: disc ≡ D²c² (mod 4) fixes the parity, and both roots are
  positive.

## 3. §6, verified

* **Proximity.** `k|F−G| = 4e|s²−kc²| ≤ 4eh = 4H`. If k>H, then |F−G|<4 and F≡G (mod 4), so F=G. That forces
  s²=kc², and with (c,s)=1 this gives c=1, k=s². With g=s both points are (a+s, 1, e, h). Correct.
* **a<0.** k = p+|a|(N+|a|) ≥ p+N+1 = 4H, so these points coincide. Positivity of b and b′ follows from the conic,
  and J>0 still holds since d≥N>0. Correct.
* **a=0.**
  * Since k=p, k | H² forces p | H, so H ≥ p and N ≥ 3p−1.
  * Write x = s/c ∈ [2p/N, N/2]. Then h/(cs) = N − (x+p/x). The function x+p/x is convex, so it is maximised at an
    endpoint, and both endpoints give N/2+2p/N. Hence h/(cs) ≥ (N²−4p)/(2N).
  * Then p+1+N = 4H ≥ 4h ≥ 2(N²−4p)/N. With N ≥ 3p−1, 8p/N < 3 for p>3, so p+1+8p/N < p+4 ≤ N. Contradiction.
  * Correct (p>3 suffices; the note says p≥13).
* **Descent for k|D.** Both reflections are the other root of the same quadratic, so they are positive and integral
  (k|D for the c-move). They preserve gcd(c,s), and they preserve k | es² because s′²−s² = (Dc−2s)Dc ≡ 0 (mod k).
  Each strictly decreases c+s. Correct.
* **gcd normalisation.** (c,s)/γ with e·γ² keeps H, keeps k|es², and γ²|h. Correct.

## 4. Independent replay (my own engine; each run ≤ 85 s, ulimit −v 4·10⁶)

My engine does not solve the quadratic, and its only k|H² use is cross-checked by a filter-free run. It loops over
s ∈ [⌈2kc/D⌉, ⌊Dc/2⌋] directly, takes h from the formula, and requires h | H. It then rebuilds both mixed points and
checks the conic. It builds a Type II triple whenever b+c|h and checks it as a Fraction. It asserts the j|G and j|F
equivalences, the "prime or 1 ⇒ exit" rule, |s²−kc²| ≤ h, and k|F−G| ≤ 4H.

| check | result |
|---|---|
| k\|H² filter and c-bound | the filter-free enumeration equals the filtered one for every p≡1 (4), 13≤p<400, and all lemma asserts pass |
| a ≤ 0 (a ≥ −6), p<260 | no reduced pairs at all (consistent with the proofs: a=0 is impossible, and a<0 can only give coincident points) |
| k\|D descent | 329 starting points (p<1300, a<40, c<40, s<200). 235 needed a nontrivial descent. All land in the reduced list with the same (a,d,k,e), and the invariants hold at every step |
| 409, 577, 1621, **3361**, **76441** | **0 reduced pairs** each (as the note says; 3361 ≡ 76441 ≡ 1 mod 840) |
| **9601** | 2 pairs: (84,114,25,14,1,10) and its swap (…,2,5). Values g=5, F=57, G=225, j=19. **Second** pays for the first tuple, first pays for the swap; both give the same Type II (b,c,e,h)=(173,2,14,175), v=1, verified as a Fraction |
| 1201 | 7 pairs, 6 paying. (19,59,80,5,1,4): g=4, j=3 \| F=21, second pays at level 1. (21,57,4,5,1,2): F=G=21, j=9, neither pays |
| 2521 | 4 pairs, 1 paying. (42,60,1,1,3,19): j=185, F=37, G=1445, neither pays. Also (42,60,1,41,1,1): F=G=165, j=121=11², neither pays |
| 21841 | 8 pairs, 6 paying. (130,168,1,1,4,61) has j=845=5·13², neither pays |

All counts equal the author's script, which I also ran at e1e41c3f3 (0.4 s). Its p-list includes 908041, which I did
not replay independently.

## 5. Optional
* **O1.** Pressure paragraph: the zero/nonzero pair counts at the listed primes are now exact finite results from two
  engines. They can be labelled CERTIFIED for the stated primes rather than EVIDENCE.
* **O2.** §5 says "p≡1 mod 4, p≥13". The identities need neither; the a=0 argument needs only p>3. Harmless.
* **O3.** In the a=0 argument, say explicitly that the convex function is x+p/x (h/(cs) is its negation plus N). Also
  give the one-line reason for k|H²: e²h² ≡ (es²)·e(Dc−s)² (mod k).
* **O4.** The 9601 example gives one solution from two tuples (the two orientations of the same pair). Saying so
  would stop a reader counting it twice.

## 6. Scope and promotion
§§5–6 are an elementary identity and lemma plus a failed supply test: the reduced region is empty at 3361 and 76441.
**NULL** is right, with no STATUS delta. At most, a FRONTIER §6 one-liner would merge this "paired conic overlap,
reduced region empty at 3361/76441; k∤D unresolved" with the existing Vieta/CAP_TO_ZERO dead ends. Novelty is internal
only: I found no prior repository statement of `XY=hJ`, `J(d+1+4ecs)=kFG`, and did no literature search.

**Not checked.**
* 908041 and other primes beyond 76441.
* Any region outside the reduced cone when k∤D (the note claims nothing there).
* §§1–4 beyond the diff: they were reviewed in R1 and are unchanged apart from the R1–R3 edits.
