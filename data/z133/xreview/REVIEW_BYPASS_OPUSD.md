# REVIEW_BYPASS_OPUSD — hostile cross-lab review of `notes/z133/BYPASS.md` §§6–8 (at aab78687d)

Reviewer: Claude Opus 5.5, an independent hostile reviewer from the other lab than the Astra author. Object: `git show aab78687d:notes/z133/BYPASS.md`.
I checked the diff `6b0d72e65..aab78687d`. It touches only the note: 134 lines were added, and 2 lines of the old §0 Triage/STATUS
delta were removed. **No scripts or data were committed**, so the only replayable item was the prose finite illustration
of §7. As instructed, §§1–5 were not redone.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§6–8 at the level checked. The fixes concern form,
labels and scope. **Triage: RECORD (repository-internal joint prescription; neither exponent is improved)**. It should
be merged into the existing STATUS §1D search-height row, not added as a new row. Nothing here is a claimed proof or
disproof of ES, and no alert was warranted.

## 1. What I checked, line by line

### §6 Lemma (the new tool)
* **Local lemma.** The standard asymmetric LLL with neighbours that share a *free* prime goes through:
  `(1−x)^{-1}≤e^{4x/3}` for `x≤1/4`, and per-prime load `≤ρ=(3/4)log β` gives `∏(1−x)^{-1}≤β^{s_E}`. The deletion bound
  `exp(4S/3)` follows by multiplication. ✓
* **The relative energy bound (7).** This is the crux, and I re-derived it independently.
  * (i) By `POINTWISE_OMEGA10.md` Lemma 3.1 and Thm 3.4, energy `≤ 𝔼_z Q_μ(ℋ(z))`. Here `ℋ(z)` is the family of
    true earlier events.
  * (ii) `Q_μ(ℋ)≤∏_{E∈𝓜}(w_E−1)` holds for **every** matching `𝓜⊆ℋ(z)`. The bound is pointwise in z, so 𝓜 may be
    chosen after seeing z. The proof is the P-averaging `(1−1/w)+(w−1)²/w=w−1` over the independent events `{E∩P=∅}`.
    I checked it against OMEGA10 l.310–318 and the z79 §9.2 Θ-recursion.
  * (iii) The edge weights satisfy `w_E≤∏_qλ_q^{2v_q}=2^{l_E/l}≤2` for **earlier** events, since `l_E≤l` by the
    nondecreasing order. Also `1+λ^j(λ−1)≤λ²` for `λ≥1, λ^j≤√2`. By convexity, `w_E−1≤l_E/l`. ✓
  * (iv) Take a greedy maximal prime-disjoint matching 𝒟 among the true earlier events that avoid A's free primes. Then
    `{𝒟(z)=𝒟}` is contained in "𝒟 true, and all earlier events prime-disjoint from 𝒟∪A false". These two parts are
    independent, and both are independent of A.
  * (v) To bound the exterior avoidance by δ, delete three sets of events. Deleting the later events costs
    `≤exp(4W/(3l))`, because `l_E≥l` for them. **This is exactly where the ordering is used, correctly.** Deleting A's
    earlier neighbours costs `β^{s_A}`, and deleting 𝒟's neighbours costs `∏β^{s_E}`.
  * (vi) Summing over 𝒟 gives `≤∏(1+x_E l_E/l)≤e^{W/l}`.

  Together these give (7) with `C=7/3`. ✓ Two points are left implicit in the note: the norms are taken in the
  conditional measure on A, and the empty-matching case is handled.
* **Truncation.** The tail mass is `2^{−τ/(2l)}δβ^{s_A}e^{CW/l}`, and multiplying it by `Pr(A)` gives
  `≤δe^{(CW−τ ln2/2)/l}`. With `τ=C′(W+L log(2N+2))` and `l≤L`, the exponent is `≤−log(100(N+1)³)` for an absolute C′,
  uniformly even when l is as small as log 2. ✓
* **Ordered-square minorant.**
  * Checked pointwise: the first true event contributes exactly 1. For each later true event,
    `1−∑_{j<i}I_ju_j=∑_{j<i}I_j(G_j−u_j)`, because exactly one earlier true j has `G_j=1`.
  * Cauchy gives `N²∑_jPr(A_j)err_j²≤.01δ`.
  * The cell level is `≤3L+2τ`, and `𝔼|B|≤1.02𝔼B`. ✓
* **Comparison with the old bound.** The old z79 §9.2 truncation has `τ≍L·S`, whereas §6 has `τ≍W+L log N`. Since
  `W≤LS` always, §6 never loses. The genuine novelty is the **relative** (δ-normalised) energy, which removes the need to
  beat `e^{−S}` absolutely. Its correctness rests on the matching form of OMEGA10 Thm 3.4, which has been PROVED and
  reviewed internally.

### §7 endpoints and exclusion
* **The f endpoint (II2).** Here `a=2,c=3,d=(f+1)/24`, so `4acd−1=f`, and `−4a²d≡−16/24≡−2/3 (mod f)`. We have
  `B=(3p+2)/f` and `24Bd=B(f+1)=3p+2+B`. Then `1/(aBd)+1/(pacd)+1/(pBcd)=4/p`. ✓
* **The g endpoint (HJ).** Here `p=gv−2=tuv−u−v` and `v−1/(t−1/u)=p/g`. Since p≡1 (8), `(g/p)=(p/g)=(−2/g)=−1`
  for g≡7 (8). ✓ So `J≤A_min≤g`.
* **The D/P decoding.** I checked it against `notes/z110/FREE.md` §1 (records lemma, `UV<p`, reflection, and the sign by
  reciprocity at p≡1 (8)). The separate cutoffs are right: D uses `n<g`, and P uses `x,y<g`, giving periods `<g²`.
  Atoms whose period has odd part 1 are correctly vacuous. No tested period is divisible by g. ✓
* **f-divisible HJ atoms.** In D, `u≡2/3=(2f+2)/3` and `w≡3/2=(f+3)/2 (mod f)`. Neither u=1 nor w=1 is possible. In P
  one coordinate is a multiple of f and the other is ≡2/3, and coprimality excludes both coordinates being multiples of
  f. So the compatible mass is `≪(M/f)²`. ✓ After the `(f−1)` envelope and Hölder with `a=1/4`, this becomes
  `M^{O(1)}f^{−1/2}=o(ρ²)`. ✓
* **Necessity of the new f-pin.** The claim that STEER's `p≡−1 (f)` would give `J≤f` is correct. Then
  `p/f=[v,f]` has length 2, with `(f/p)=(−1/f)=−1`. So the change of f-pin is genuinely needed. ✓

### §8 transfer
* **Scale ordering.** `Y=M^K` lies between R and f in the stated range: `K>10`, `L<M≤L²`, and `log Y=K log M≤2K log L<L`.
  Also g and f both exceed R. ✓
* **Envelope.** `Z_E` dominates `x_E` on every projection, since the summand `i=min(depth,v)` is present. ✓
* **Charging.** Each fixing at `(q,k)` is charged to the k-th summand of `Z_E` at q. The total cost is
  `≤ρ^{−1}∑Z_E log n_Y`, even though fixing one prime raises loads elsewhere. ✓
* **(12) moments.** Two factors could worry a reader, and both are harmless:
  * `β^{ω(n)}` costs `t^{1+O(1/log M)}`, because `log t≤log(2M)`.
  * `∏_{q≤Y}(1+8v)` costs `(K log M)^{O(1)}`.

  Hölder then gives `t^{d+O(a)}`. ✓
* **(13).** I only checked this against the template in STEER §3 (5); the gcd-totient expansion is the same.
* **Termination and determinism.** Fully fixed f-free atoms are false on the safe path. An f-multiple cannot be
  deterministic true, because its total envelope is `<1`. ✓
* **Final budget.** The cost is `log Q≪R` (preload, pins, and digits at `ρ^{−1}(L^{3+σ}+M^{2+σ})`), and
  `W≪L·L^{3+σ}+2M·M^{2+σ}`. The atom count gives `log(2N+2)≪M`, so `L log N≪M²≪R`, and hence `log D≪R`. ✓
* **Prime transfer.** This is the same interface as STEER §4 and z79 §9.3. Some details:
  * Every event prime is `≤g²<e^R`, so every `p>X` is a unit modulo the lcm.
  * The imprimitive correction is `O(Z³)`, where it enters only through the primes `≤g²` that divide the lcm.
  * The real-character case split uses `8|Q′`. For a free odd conductor prime the relative coefficient is
    `≤(.01+ρ/(1−ρ))/.99`. For a conductor dividing Q′ it is ±1, and Page–Landau absorbs the imprimitive term. ✓

### Removing (G) along clean scales, and the order of choices
* **Order of choices.** The scale U is chosen first. It depends only on L-function zeros (STEER §4 / z79 §8 chaining)
  and is independent of the signs. Then f and g are chosen by fixed-AP PNT, with `L≈(c₀log U)^{1/(4+η)}` and
  `M≈(c₀log U)^{1/(3+η)}`. Then come the path, the fibre, B and `r₀`, and finally `Z=Q′D≤U` with `c₀=c₀(η)` small.
* **The sum over characters.** STEER (7) controls the sum over all primitive characters of conductor `≤U`, including
  the real ones, at `X=U^A` on clean scales. The coefficient supremum `1.03μ/φ(Q′)` then gives positivity.
* **No (G) needed, and the exponents.** There is no exceptional zero on a clean scale, so the coefficient-±1 real case
  needs no (G). This gives `M≍L^{(4+η)/(3+η)}` and `log p≍log U≍R`. Hence `H_ES=e^L>exp((log p)^κ)` and
  `J=e^M>exp((log p)^λ)` for any `κ<1/4`, `λ<1/3`, after choosing η small. ✓ The constant c in "signs through c log p"
  depends on `(κ,λ)` through `η,c₀,A`, as stated.
* **Comparison with records.** STATUS §1D (l.131–135) holds, separately:
  * seven-chart `κ<1/4` with arbitrary signs (STEER);
  * `J` with `κ<1/3` for each fixed least nonresidue `q≥11` (FREE);
  * `A_min` with `κ<1/3` (z79 §9).

  The joint `(κ,λ)` point is new in the repository. `git grep` finds no earlier simultaneous statement, and z79 §8
  explicitly posed this as its "Next target". The single-width comparison is right: `max log period×(mass₁+mass₂)`
  gives `M L³+M³`, which is `L^{13/3}` at `M=L^{4/3}`. A naive combination therefore reaches only, e.g.,
  `(κ,λ)=(2/9,1/3)` or `(1/4,1/4)`. Neither power is improved separately, as the note says.

### Independent replay (EVIDENCE only; the note ships no script)
I wrote my own enumerator in a mktemp scratch directory, under `ulimit -v 1000000` and `timeout 45`, as one process
running in under 2 s.
* `p=5806081` is prime, `≡1 (840)`, `23|3p+2` and `31|p+2`.
* **Direct** J from the definition: all coprime `U,V≤60`, Euler's criterion, and the ceiling HJ expansion of `p/a`.
  This gives `J=31`, attained at `(U,V)=(1,31)` (and at `(31,1)`).
* **Direct** `A_min`: the least nonresidue a with an HJ word of length 3 and all digits ≥2 is `a=31`, with word
  `[187293,16,2]`.
* **Seven charts** (my own reimplementation of the z78 §6 table, all periods `m≤40`): the first hit is at `m=23` (II2,
  `(a,c,d)=(2,3,1)`), and there are no hits below. So `H_ES=23`. ✓
* **A side finding:** there is also an II2 hit at `m=31=g`, with `(a,c,d)=(2,1,4)` and `(4,2,1)`. This is general: for
  `g≡7 (8)`, `a=2,c=1,d=(g+1)/8` gives `4acd−1=g` and `−4a²d≡−2 (g)`. **The g-pin always forces `H_ES≤g`**, so `f<g`
  is necessary for this endpoint pair, not merely convenient (fix F4).

Script (verbatim; run with `ulimit -v 1000000; timeout 45 uv run --offline --no-project python -B replay.py`):
```python
from math import gcd, isqrt
p=5806081
def isprime(n):
    if n<2: return False
    for q in range(2,isqrt(n)+1):
        if n%q==0: return False
    return True
print("prime",isprime(p),"mod840",p%840,"(3p+2)%23",(3*p+2)%23,"(p+2)%31",(p+2)%31, "p>2g^2",p>2*31**2)
leg=lambda a: pow(a%p,(p-1)//2,p)
def hj(num,den):
    # negative (ceiling) continued fraction digits of num/den
    d=[]
    while den>0:
        c=-(-num//den); d.append(c); num,den=den,c*den-num
    return d
# J and A_min by brute force from definitions
best=None; bestA=None
for U in range(1,61):
    for V in range(1,61):
        if gcd(U,V)!=1: continue
        a=U*pow(V,-1,p)%p
        if a==0 or leg(a)!=p-1: continue
        w=hj(p,a)
        if len(w)<=3:
            m=max(U,V)
            if best is None or m<best[0]: best=(m,U,V,a,w)
for a in range(2,200):
    if leg(a)==p-1:
        w=hj(p,a)
        if len(w)==3 and min(w)>=2: bestA=(a,w); break
print("J",best,"A_min",bestA)
# seven charts, all periods m<=40
hits=[]
M=40
def divs(n): return [d for d in range(1,n+1) if n%d==0]
for m in range(2,M+1):
    h=[]
    # I1 m=4ad
    for a in range(1,m+1):
        for d in range(1,m+1):
            if 4*a*d==m:
                for f in divs(4*a*a*d+1):
                    if (p+f)%m==0: h.append(("I1",a,d,f))
    # I2 m=4acf
    for a in range(1,m+1):
      for c in range(1,m+1):
        if m%(4*a*c)==0:
          f=m//(4*a*c)
          if gcd(4*a*c,f)==1 and (p+f)%(4*a*c)==0 and (a*p+c)%f==0: h.append(("I2",a,c,f))
    # I3 m=4cdf
    for c in range(1,m+1):
      for d in range(1,m+1):
        if m%(4*c*d)==0:
          f=m//(4*c*d)
          if gcd(4*c*d,f)==1 and (p+f)%(4*c*d)==0 and (p*p+4*c*c*d)%f==0: h.append(("I3",c,d,f))
    # I4, II1 m=4ab
    for a in range(1,m+1):
      for b in range(1,m+1):
        if 4*a*b==m:
          for e in divs(a+b):
            if (p*e+1)%m==0: h.append(("I4",a,b,e))
            if (p+e)%m==0: h.append(("II1",a,b,e))
    # II2 m=4acd-1
    for a in range(1,m+2):
      for c in range(1,m+2):
        for d in range(1,m+2):
          if 4*a*c*d-1==m and (p+4*a*a*d)%m==0: h.append(("II2",a,c,d))
    # II3 m=4ade
    for a in range(1,m+1):
      for d in range(1,m+1):
        if m%(4*a*d)==0:
          e=m//(4*a*d)
          if gcd(4*a*d,e)==1 and (p+4*a*a*d+e)%m==0: h.append(("II3",a,d,e))
    if h: hits.append((m,h))
print("first chart hits", hits[:3])
```

## 2. Required fixes (by location)
* **F1 §0.** §§6–8 have a "Result" and a "Label" but **no Scope line**. Add one: "lower bounds on two specified
  search heights at selected soluble primes `p≡1 (840)`; range `L<M≤L²`, `f<g`; not all grammars, not every p, no ES
  decision". Also replace the vague "internal finite energy and local lemma inputs" by the precise imports:
  `POINTWISE_OMEGA10.md` Lemma 3.1 + Thm 3.4 (matching form), `POINTWISE_OMEGA11.md` Lemma 1.1, z79 §9.2 / §9.2-style
  LLL, and `H4_NOT_POLYLOG.md` Lemma 5 (ordered square).
* **F2 §0 STATUS delta.**
  * "Add:" conflicts with the AGENTS §3 replace-not-add rule. The §1D row is already 5 lines, against a 6-line cap.
    Recast it as a compressed amendment of the existing row, e.g. "…and **jointly** (z133 BYPASS §§6–8): infinitely
    many `p≡1 (840)` have `H_ES>exp((log p)^κ)` and `J=A_min>exp((log p)^λ)` finite, `κ<1/4,λ<1/3`, arbitrary signs
    on `b<q≤c log p` (clean scales, no (G)); prescribed `(f,g)` pairs with `L<M≤L²` rel. (G)."
  * Replace "one can force" by "infinitely many … have", and name `A_min` as well.
* **F3 §7 Theorem.** The displayed statement ("for any sufficiently large primes f,g … there is a prime p") is
  unconditionally phrased, but it is proved only rel. (G). Write "(rel. (G))" into the statement, or split it into (a)
  every pair rel. (G) and (b) an unconditional subsequence in which f and g are *not* prescribed. Also label the
  every-pair part in §0 as "PROVED rel. classical (G) (H4 §5 formulation)", matching STEER.
* **F4 §7 Endpoints.** Record that `p≡−2 (g)` itself activates the ET II2 atom `(2,1,(g+1)/8)` of period g. So
  `H_ES≤g` is automatic, and the reverse order `A_min<H_ES` is not addressed by this endpoint. Qualify "answers the
  two-size question of z79 §8" accordingly: it does so only for one order and the range `L<M≤L²`.
* **F5 §6.**
  * Display the P-averaging step `𝔼_PΘ²≤∏_{E∈𝒟}(w_E−1)` (one line), or cite OMEGA10 Thm 3.4 by equation, instead of
    "filtration calculation … up to `G′_F≤𝔼Q`".
  * State that `‖·‖₂` in (7) is in the measure conditioned on A.
  * Rename §6's `L` (max log period), which clashes with §7's `L=log f`. §8 has to disambiguate it as "2M".
* **F6 §7 finite illustration.** Commit a replay script, e.g. `scripts/z133_bypass_replay.py`, with its output in
  `data/z133/`. The present prose-only replay is not replayable per AGENTS. My independent replay confirms the numbers.
* **F7 §8 (minor).**
  * "Applies also to the full D and P lists without the final cutoffs" is unnecessary and invites a moment worry: only
    atoms supported through Y matter. Either drop it or note that the smooth-tail Cauchy step of §3 is what makes the
    infinite lists harmless.
  * State that the constants in `log p≍_ηR` are uniform in the sign prescription, as STEER does.

## 3. Not checked (exact coverage)
* §§1–5, as instructed.
* The ET mass and moment inputs (10) from z78 §6.2: ET Prop. 1.4/1.6 and the twisted root mean.
* The internal details of BLIND §§2–3's safe law. I took the at-least-3/4 branch measure and the joint bound (11) from
  STEER §2.
* The derivation of (13); I only checked it against STEER (5).
* The analytic inputs: STEER (7) log-free density, the clean-scale chaining, the provenance of (G0)/(G1), and z120
  RECIPROCITY §3 (3).
* OMEGA11 Lemma 1.1's prefix-digit filtration. I relied on its consistency with z79 §9.2.
* No asymptotic statement was tested numerically; the replay is one finite example.
