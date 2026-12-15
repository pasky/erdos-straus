# REVIEW_BRAUER — cross-lab hostile review of `notes/z110/BRAUER.md`

Reviewer: RBRAUER (Claude; the note is the Astra director's own mathematics). Independent of the author; no access to the
author's reasoning, only to pinned commits and the shared `.ready` file. ES is OPEN; nothing here changes that.

## 0. Coverage table

| round | reviewed author SHA | scope | verdict |
|---|---|---|---|
| R1 (20:16–20:26 UTC, 15 Dec) | `0ca00ac3554f909f85a2ffd3b5ecb52e867fcb78` (superseded by the R2 pin; nothing retracted) | `notes/z110/BRAUER.md` §§0–5, whole file (111 lines; the only path in `8167c131b..0ca00ac35`) | **ACCEPT** (mathematics correct rel. stated inputs; no MUST; S1–S6 wording/scope) |
| R2 (20:33–20:42 UTC) | `03abc1e43df295e0784077a54b35f2c8a7876013` | whole file (207 lines): §0 and §5 edits, new §§6–10; §§1–4 byte-identical to R1 | **ACCEPT** (no MUST; R1 S1–S4 applied; T1–T5 wording/scope) |

Ancestry: `8167c131b` → `0ca00ac35` → `03abc1e43`, linear; at each pin the scoped diff from `8167c131b` is that single note;
`git diff --check` clean; no scripts or data in either pin (the note is proof-only plus four hand-checkable table rows, and says so).

**What "ACCEPT" covers.** A line-by-line re-derivation of every step of §§1–4 (below), and a reading of §§0,5 against
`notes/z108/COMPLEX.md` §§1–2.1 and `notes/z109/MODEL.md` §§0–2. **Inherited, not re-proved by me:** (i) `notes/z84/IE1_ALGO.md`
§4.1, that `U` proves fixed-rank Gram LLL for a supplied positive definite integral matrix; (ii) `notes/z79/IE1_BASE.md` §§4,8
(Bézout and (Sep) in `IE₁⁻`) — I only checked that both are `∀E₁` in form, so that `notes/z83/IE1_DECIDER.md` §10 conservation
moves them to `U` (yes: the coprimality hypothesis of (Sep) is a universally quantified Bézout row, the conclusion has
polynomially bounded witnesses); (iii) Shepherdson's criterion; (iv) classical algebra: Artin–Wedderburn, `Br` of a real closed
field, standard Azumaya facts (perfect reduced-trace form, Morita invariance of corners, Zariski-locality), `Br(ℤ)=0`.
**Independent vs same-engine:** the note has no engine. My numerical replay (§3) is my own code and tests only ℤ.

## 1. Verification of the mathematics (pin `0ca00ac35`)

**§1 preliminaries.** Density of F in K from the integer part: for `ε>0` take `N=⌊1/ε⌋+1∈R`, then `⌊Nx⌋/N` is within `ε`. Bounded
elements are ordinary by discreteness. Units of R are `±1`. OK.

**§1 division corner.** f.g. torsion-free ⇒ free over a Bézout domain (and over each localisation, which is Bézout). `I=J∩A`
with `A/I ↪ A_F/J` torsion-free, so `I` is an R-summand. I checked the averaging formula: with a separability element
`Σx_i⊗y_i`, `P'(a)=ΣP(ax_i)y_i` is right-A-linear (apply `x⊗y↦P(ax)y` to `Σbx_i⊗y_i=Σx_i⊗y_ib`), is the identity on `I`
and lands in `I`. Hence `I=eA`, `e=P'(1)` idempotent. `eA` is a nonzero free R-summand, so `e≠0` in every residue fibre; fibres are
central simple, so `(A/AeA)⊗k(𝔪)=0` and Nakayama gives `AeA=A`. `eAe=End_A(eA)` is Azumaya, Brauer-equivalent to `A`, with
generic fibre `End(J)≅D`. For `D=F` it has rank one, so equals R. Correct; this also gives injectivity `Br(R)→Br(F)` and the same
over every `R_M`.

**§1 rigidity lemma.** Checked each inequality.
* `det(Trd-form)=±1` on an R-basis of L (perfect pairing, unit of R). `G(x,y)=Trd(xy*)` is symmetric positive definite on `D⊗K`,
  and `Gram(G)=Gram(T)·[*]` with `det[*]=±1`, so `det G=1`.
* Real case: Frobenius norm. Quaternionic case (`d=2m`): `Trd(xx*)=2ΣN(x_ij)`, so `‖·‖=√2‖·‖_Frob`, submultiplicative with room to
  spare, and `‖1‖²=Trd(1)=d` in both cases.
* `‖x‖≥1` for `0≠x∈L`: `det λ_x∈R∖{0}` because D is division; the determinant is basis-independent, and in a G-orthonormal
  K-basis Hadamard gives `|det λ_x|≤∏‖xe_i‖≤‖x‖^r`. Correct, and it is the only place where "division" is used.
* `G/2<H<2G` with H over F: two open conditions, satisfied at `H=G`; density. `2^{-r}<det H<2^r` by simultaneous
  diagonalisation. LLL at `δ=3/4` is scale-invariant, so clearing denominators is harmless.
* In the LLL basis: `b_1=H[v_1]>G[v_1]/2≥1/2`; `b_{i+1}≥(3/4−1/4)b_i`; `∏b_i=det H`. So all `b_i` lie between ordinary positive
  rationals; `H[v_i]=b_i+Σμ²b_j` bounded; `G<2H`. Back substitution in `H[x]=Σ_i(c_i+Σ_{j>i}c_jμ_{ji})²b_i≤2G[x]` bounds the
  R-coordinates of any vector of bounded G-norm, hence they are ordinary integers. Applied to `1` and `v_iv_j`
  (`‖v_iv_j‖≤‖v_i‖‖v_j‖`). Correct.
* `L₀=⊕ℤv_i` is an associative unital ℤ-algebra with `L₀⊗R=L`; the determinant of `L₀⊗L₀^op→End(L₀)` is an ordinary integer and a
  unit of R, so `±1`; `L₀` is Azumaya over ℤ. Correct.
* `Br(R)=0`: corner + lemma + `Br(ℤ)=0` give `L≅M_d(R)`, and D division forces `d=1`. Correct.

**§2, (A): `⋂_M E_M=0`. The gluing (specifically requested).** I tried to break each step.
1. `c∈E_M` ⇒ an Azumaya `R_M`-order `L_M⊂D` (corner over the valuation ring `R_M`). Its finitely many structure constants, unit
   coordinates and the inverse Azumaya determinant lie in `R_s`, some `s∉M`. Hence an Azumaya `R_s`-order in D. OK.
2. Finitely many `D(s_i)` cover `Max R`, hence `Spec R` (opens are stable under generalisation). One `g≠0`, divisible by all `s_i`
   and by the denominators of all transition matrices (which include their inverses), makes all `L_i⊗R_g` equal inside D. OK.
3. `Max(R/g)`: quasi-compact; z79 §8 gives, for distinct maximals `M,N∋g`, an idempotent of `R/g` in one and not the other (needs
   `g≠0`; I rechecked the (Sep) argument: `t∈M`, `b∈N` are forced by primality and the coprimalities). A continuous injection of a
   quasi-compact space into `{0,1}^I` makes it compact Hausdorff and a homeomorphism onto its image, so idempotent-clopens are a
   basis. A finite idempotent partition `{e_j}` subordinate to `{D(s_i)}` exists (orthogonal, sum 1: an idempotent in the Jacobson
   radical is 0). A prime `𝔭∋g` and any maximal above it see the same idempotents, and `s_{i(j)}∉M⊇𝔭` gives `s_{i(j)}∉𝔭`. OK.
4. `U_j=D(ẽ_js_{i(j)})`. `U_j∩U_k∩V(g)=∅` for `j≠k`, so `ẽ_js_{i(j)}ẽ_ks_{i(k)}∈rad(g)` and `R_g` maps to the ring of the overlap;
   there both orders are `L_g⊗(…)`. The `U_j` and `D(g)` cover. As subsheaves of the constant sheaf D the local orders agree on
   overlaps, so they glue; global sections are f.g. projective and Azumaya (both Zariski-local on an affine scheme) with generic
   fibre D. Then §1. OK.

No PID, no finiteness of `V(g)`, no principal maximal ideals, no DVR assumption is hidden; this is where a careless version would
fail, and it does not.

**§3.** L is well defined on the diagonal exactly by (A) (in fact only "Azumaya over R ⇒ split over K" is needed) and extended by a
Hamel basis. Local observations:
* `(u,v)∈E_M` for `u=1+4s`, v units of `R_M`: cyclic algebra `(S,σ,v)`, `S=R_M[X]/(X²−X−s)`, discriminant u; generic fibre
  `(u,v)`. For odd M every unit u is of this form. OK.
* `(w,t)∈E_M`, `w=1+4tc` a unit, `c∈R_M`: for c a unit, `(w,1−w)=0` gives `(w,t)=(w,−c)`, covered by the first bullet with
  `s=tc`. For c a nonunit and `2t∈M`, `(1+4t)(1+4t·(c−1)/(1+4t))=1+4tc` with both cofactors units. OK. The "replace u mod t"
  corollary at odd `M∋t` uses `c=k/(4u)`. OK.
* `R/2R=𝔽₂` so `2R` is the only maximal over 2. Dyadic table: `(u,v)=ε(u)ε(v)H`; `(u,2)=0` for `u≡1 (8)` (`t=2`), `(−1,2)=0`,
  `(3,2)=(3,−1)+(3,−2)=H`; so `(u,2)=H` exactly for `u≡3,5 (8)`. `[H]` vanishes at odd M, so `[H]=[H]_{2R}` and `L[H]=1`. OK.

**§4.** I checked every law required by `COMPLEX` §1: values and zero set (definition); dependence on `a mod n` (all `M∈V(n)` are
odd and a is a unit there); multiplicativity in the first slot (bilinearity) and in the second, including **non-coprime** `n,m`
(`V(nm)=V(n)∪V(m)`; on `V(n)∖V(m)` the class `(a,m)` is unit–unit at odd M); `J(1,n)=1`; reciprocity (support
`V(a)⊔V(n)⊔{2R}`, total L-value 0 since both entries are positive, dyadic part `ε(a)ε(n)`); both supplements; and the modulus law
(1) for arbitrary `t>0` including even and composite t, where `w=σd/n=1+4t(σk/n)` is a unit with `c∈R_M` at each `M∈V(2t)` and
`L[(t,σ)]=0`. The conventions at `n=1` or `d=1` are consistent with formula (C) (`V(1)=∅`). All correct. The laws are derived only
from linear relations among restricted tuples, so they hold for **every** linear extension L.

**Sanity against prior work.** The theorem re-derives z109's exclusion K inside `U` by a different route (`J(−t,d)=1`,
`d≡3 (4)` ⇒ `J(t,d)=−1` ⇒ `J(t,n)=−1` by (1), contradicting `s²≡t (n)`), with `Br(ℤ)=0` replacing van der Blij. Two independent
proofs agreeing is mild corroboration; it also means K is not new here. I found no conflict with `STATUS.md` §1E/§2.4 or
`FRONTIER.md` §3 (z109 entry) and §4.18: the known `B`-models with an all-squares prime are not `U`-models, and the note does not
claim otherwise.

## 2. Findings

No MUST. SHOULD (wording, scope, export):

* **S1 (STATUS delta).** "a U-countermodel must even admit a coherent Jacobi calculus" is true of *every* U-model and so reads as a
  constraint it is not. The exact logical content is conservativity: **every ring-language sentence provable from the `B₀` sign
  laws of `COMPLEX` §1 is a theorem of `U`** (hence of `IE₁⁻`, `IE₁`). Propose that wording, as a *replacement* of the z109
  sentence in STATUS §2 item 4 and of the z109 entry in FRONTIER §3, not as an additional row (AGENTS §3).
* **S2.** Say that K (z109) is recovered as a special case, with the different classical input, so that readers do not count two
  results.
* **S3.** Name the external set theory: Hamel-basis extension of L and maximal ideals (AC). Harmless for ring-language corollaries
  (completeness; countable models suffice), but "external expansion" should say it.
* **S4.** §5, "two positive primes both `3 mod 4`": primality is not used; coprime odd positive moduli suffice.
* **S5.** Keep the label "PROVED rel. inputs"; the Gram-LLL input (z84 §4.1) carries the whole rigidity lemma and was not
  re-audited in this round.
* **S6 (triage).** This is a positive structure theorem. Its barrier content is "failure of formal sign coherence cannot produce a
  U-countermodel" and "sign coherence alone cannot refute an all-squares prime" (the latter already known from the `B`-models).
  That is one merged FRONTIER line, not a STATUS row. Director's call.

Relevance (Assessment, mine). The result does not move the ES decision in `U`: it gives no nonsquare at a nonstandard prime, no
implication `J=+1 ⇒ square`, and J is not unique. What it buys is that the *entire* `B₀` sign calculus is now available in `U`
without further lattice arguments, and that one family of countermodel ideas is closed. §5 of the note says this accurately. No
overclaim found in §0.

Early warnings for the next step the note announces (classes supported at one nonstandard prime):
* **W1.** `R_(P)` is a valuation ring whose rank may exceed one (z79 §8 only puts each nonzero prime ideal under a unique
  maximal). Residue or tame-symbol arguments must not assume a DVR, nor that `Br(F)[2]/E_(P)` is generated by symbols `(unit,P)`.
* **W2.** For nonstandard n the set `V(n)` generally contains non-principal maximal ideals.
* **W3.** Any later step of the form "hence a nonresidue exists at P" needs an input beyond this note; it will be attacked first.

## 3. Independent replay (EVIDENCE, standard model only)

Own code, not derived from the author's (the pin has none). Local Hilbert symbols over ℚ implemented from Serre's formulas and first
validated by the product formula on 4000 random pairs. Then: (a) definition (C) with L = sum of local invariants equals the
Jacobi symbol, 4872 coprime pairs with `n<6002`, signed a; (b) the second observation of §3, `(1+4tc,t)_p=+1` at every `p|2t`
where w is a unit, c rational and p-integral, 14892 local cases with `|t|≤400`; (c) the dyadic table on all odd `|u|,|v|<64`;
(d) unit–unit triviality at `p=3..13`; (e) the modulus law for the ordinary Jacobi symbol with arbitrary `1≤t≤300`, 9955 cases.
All pass. Runtime under a second, `ulimit -v 2000000`. This confirms the bookkeeping of §§3–4 in ℤ; it cannot test the
nonstandard assertions, which rest on the proofs checked in §1.

```python
import random, math
from fractions import Fraction
def vp(n,p):
    k=0
    while n%p==0: n//=p; k+=1
    return k,n
def leg(a,p):
    a%=p
    return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
def hilbert(a,b,p):
    al,u=vp(a,p); be,v=vp(b,p)
    if p==2:
        e=lambda x:((x-1)//2)%2
        w=lambda x:((x*x-1)//8)%2
        return (-1)**((e(u)*e(v)+al*w(v)+be*w(u))%2)
    s=(-1)**((al*be*((p-1)//2))%2)
    return s*leg(u,p)**be*leg(v,p)**al
def hilb_inf(a,b): return -1 if a<0 and b<0 else 1
def primes_of(n):
    n=abs(n); ps=[]; d=2
    while d*d<=n:
        if n%d==0:
            ps.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: ps.append(n)
    return ps
def jacobi(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
random.seed(110)
for _ in range(4000):
    a=random.choice([-1,1])*random.randint(1,5000); b=random.choice([-1,1])*random.randint(1,5000)
    pr=hilb_inf(a,b)
    for p in set(primes_of(a)+primes_of(b)+[2]): pr*=hilbert(a,b,p)
    assert pr==1
c1=0
for _ in range(6000):
    n=2*random.randint(1,3000)+1; a=random.randint(-9000,9000)
    if a==0 or math.gcd(a,n)!=1: continue
    pr=1
    for p in primes_of(n): pr*=hilbert(a,n,p)
    assert pr==jacobi(a,n); c1+=1
c2=0
for _ in range(6000):
    t=random.choice([-1,1])*random.randint(1,400)
    den=random.randint(1,60)
    while math.gcd(den,2*t)!=1: den=random.randint(1,60)
    c=Fraction(random.randint(-300,300),den)
    w=1+4*t*c
    if w==0: continue
    W=w.numerator*w.denominator
    for p in set(primes_of(2*t)):
        if vp(w.numerator,p)[0]==0:
            assert hilbert(W,t,p)==1; c2+=1
for u in range(-63,64,2):
    for v in range(-63,64,2):
        e=lambda x:0 if x%4==1 else 1
        assert hilbert(u,v,2)==(-1)**(e(u)*e(v))
    assert hilbert(u,2,2)==(-1 if u%8 in(3,5) else 1)
for p in [3,5,7,11,13]:
    for u in range(1,60):
        for v in range(-30,30):
            if u%p and v%p and v: assert hilbert(u,v,p)==1
c5=0
for _ in range(20000):
    t=random.randint(1,300); n=2*random.randint(0,2000)+1; s=random.choice([1,-1]); k=random.randint(-20,20)
    d=s*n+4*t*k
    if d<=0: continue
    assert jacobi(t,d)==jacobi(t,n); c5+=1
print(c1,c2,c5)   # 4872 14892 9955
```

## 4. Verdict

R1, pin `0ca00ac3554f909f85a2ffd3b5ecb52e867fcb78`: **ACCEPT.** `Br(R)=0`, statement (A) and the simultaneous sign expansion are
correct relative to the inputs listed in the note's §0, with the scope stated there. Label "PROVED rel. inputs" is appropriate
after this review (one cross-lab review; the z84 Gram-LLL input is inherited). Apply S1–S6 at the author's discretion; none
affects correctness. Later pins are covered only if listed in the table in §0. (R2 verdict: §5 below.)

## 5. Round 2 — pin `03abc1e43df295e0784077a54b35f2c8a7876013` (new §§6–10)

Changes to §0 and §5 implement R1's S1–S4 correctly: conservativity is now stated ("every ring-language consequence of U together
with these sign laws … is already a consequence of U"), K is presented as re-derived, external choice is named, "primes" became
"coprime positive moduli". S5 stands. S6 (triage) was left as BARRIER-BROAD; that remains the director's decision.

Inherited in R2 in addition to §0's list: the classical theorem that the integral closure of a Prüfer domain in an algebraic
extension of its fraction field is Prüfer; local invariants and the reciprocity law for number fields; `Br(O_v)=0`; ordinary
quartic reciprocity for primary (not necessarily prime) Gaussian integers.

### 5.1 Verification

**§6 (the use of U).** Algebra: `I'=xI²+hB⊆I`; modulo y, `x≡1` and `I²+yB=B`, so `I'+yB=B`; `hB⊆I` gives `det|h^d`; a strict
inclusion multiplies `|det|` by a nonunit; at `I'=I` the image J in `C=B/hB` has `J=xJ²⊆J²⊆J`, the determinant trick gives an
idempotent generator `e∈xJ`, and from `1=j+yc`, `j∈J=eC`, `1−e=(1−e)yc∈yC`. With `x∈M₁`, `y∈M₂`, `x+y=1`, this separates.
Logic: I checked that the level-j state is bounded existential with an open matrix: triangular basis with entries `≤h`; `hB⊆I`,
ideal closure and coordinates of members by Cramer with polynomial bounds; in `1=n+yb` the element b can be reduced modulo h
because `hB⊆I`; finished data live in `[0,h)^d`. Guards (table identities, `h>0`, `x+y=1`) are open. Base and step are theorems
of IOpen + Bézout (fixed finite Bézout triangularisation; equality detected by equal determinants). The cap `j=h^d+1` is a term.
This is one application of the rule of `IE1_DECIDER` §10 on theorems; the resulting sentence is `∀E₁`, so it also holds in `IE₁⁻`
and `IE₁`. For `d=1` it reproves the z79 §8 idempotent separation without (Sep), which is a small independent cross-check of §2.
Correct.

**§7 (order projectivity).**
* ℚ is algebraically closed in F (normality of R, root bound, discreteness), so `E=F⊗L` is a field. Integral elements have
  coordinates in `δ⁻¹R`. The note's congruence argument is right (`j≤[L:ℚ]`); more simply `b/δ−b⁰/δ=δ^{n−1}c∈B`, so `b⁰/δ∈L` is
  integral over R, its minimal polynomial over F is the one over ℚ, and its coefficients lie in `R∩ℚ=ℤ`. Hence B is the integral
  closure and is Prüfer; localisations at maximals are valuation rings; f.g. torsion-free modules are projective.
* Corner over `B[1/h]`: `A/I` is f.g. torsion-free, so I is a summand; averaging as in §1; `eA` has constant positive rank on the
  domain, so it is nonzero on every fibre; fullness by Nakayama. Correct.
* Patching: `N(g)∈gB∩R` (Cayley–Hamilton; cofactor integral). Distinct maximals of `B[1/h]` contract to incomparable primes, which
  cannot lie under one maximal M since primes of the valuation ring `B_M` form a chain. For the idempotent e modulo `|N(g)|` with
  `e∈M₁∖M₂`: `e(1−e)∈𝔭_i`, and `1−e∉M₁⊇𝔭₁` forces `e∈𝔭₁`, likewise `1−e∈𝔭₂`. So it separates the two maximals of
  `B[1/h]/g`, and §2's partition and gluing go through verbatim (local orders are free over valuation rings). Correct.
* Descent: A is f.g. projective over `B[1/h]`, hence over the Bézout domain `R[1/h]`, hence free there. Locally on `R[1/h]` the
  algebra `B⊗R_𝔭` is semilocal, A is free over it, and the Gram determinant of `Tr∘Trd` is `N(det(Trd-Gram))·disc^r=unit·δ^r`.
  Units of `R[1/h]` are ordinary (numerator divides a power of h). Scaling the basis by a power of h gives an R-lattice Λ closed
  under multiplication with ordinary rational determinant. Over K: factors `M_d(K)`, `M_{d/2}(ℍ_K)`, `M_d(K(i))`; the adjoint is a
  K-linear involution on each, so `det G=|det T|`; each factor norm is submultiplicative and so is the product metric;
  `‖x‖≥1` on `Λ∖0` from `det λ_x∈R∖0` and Hadamard. So the reduced basis has ordinary structure constants; ordinary multiples of 1
  and of the `ω_i` have bounded norm, hence ordinary coordinates; the ℚ-span `D₀` is a unital algebra with central L and
  `D₀⊗_L E=D`, so `D₀` is central simple (division) over L. Correct.

**§8 (local/global).** `B/ℓB=O/ℓO`, so the maximals over ℓ are the `vB`. `R→ℤ_ℓ` by remainders gives `B_M→O_v` local and
`B_M[1/ℓ]→L_v` (its kernel may be a nonzero prime; no discreteness assumed). `ι_v` is well defined on the image of
`Br(B_M[1/ℓ])` modulo `Br(B_M)`: the source injects into `Br(E)` (valuation ring, corner), and `Br(O_v)=0`. For a diagonal class
C in the direct sum S of finite-pole parts, the note's two cases show C extends at every prime of `B[1/h]`, so `C=C₀⊗_L E` by
§7. **The point I tested hardest:** `C₀` is not known to be unique (I see no proof here that `Br(L)→Br(E)` is injective), and
it need not be. Because `L⊆B_M[1/ℓ]` for *every* ordinary v, `C₀⊗_L B_M[1/ℓ]` is an Azumaya extension of C there and is therefore
*the* preimage; its specialisation is `C₀⊗L_v`. So `ι_v(C)=inv_v(C₀)` at every ordinary v, zero off the support, and the sum over
the support equals the full sum of invariants of `C₀`, which is zero since L has no real places. Hence I is well defined on
`S+Diag` and extends by injectivity of ℚ/ℤ. Correct.

**§9.** m-torsion makes `m·I` an exponent mod m. Unit–unit symbols away from m are Azumaya; Steinberg gives `{w,n}=−{w,−c}` for
c a unit, and the factorisation handles nonunit c (`n∈M`). Second-slot multiplicativity as in §4. For ordinary n,
`B/nB=O/nO`, `V(n)` is ordinary, and all coordinates are finite-pole, so the symbol is `∏_v(a/v)_m^{±v(n)}`: the local
invariant `(χ_a,π)` equals `±v(π)χ_a(Frob)`, linear in the Frobenius exponent, so the result is the ordinary symbol or its
inverse uniformly. (D) follows from `I(Diag)=0` and the support `V(a)⊔V(n)⊔V(m)`; at `v|m` both entries are units of `B_M` and the
algebra is Azumaya over `B_M[1/ℓ]`. The variant for ordinary a supported over m uses `a∈L^×⊆B_M[1/ℓ]^×`. The quartic example:
the dyadic correction depends only on the images modulo 32 and equals `−1` by the ordinary law for primary elements of norms
`5 mod 8`. Correct.

**§10 (precision).** In `ℤ₂[i]` with `π=1+i`, Hensel for `X⁴−u` at 1 needs `v_π(u−1)>2v_π(4)=8`; `v_π(32)=10`. So modulo 32
suffices and modulo 16 would not; the note uses 32 throughout. `inv{2,a}=0` for `a∈ℤ₂^×` (ordinary odd `a₀`: conjugate split
primes cancel; inert `q≡3 (4)` has `(q−1)|(q²−1)/4`; the symbol ignores units of the modulus since `{2,unit}` is unit–unit away
from 2). `t=b/a≡4 (8)` and `(1+it)/(1+it₀)≡1 (32)`. The table reduces to four ordinary symbols, each `i²=−1`. A fourth root of 2
modulo `a²+b²` gives one modulo `a+bi`, contradiction. The all-squares consequence (`8|b`) follows since squares of squares are
fourth powers and `P≡1 (8)`. Correct. The statement is a universal ring sentence, so it is a theorem of U.

### 5.2 Independent replay for R2 (EVIDENCE, ℤ and ℤ[i] only; own code, kept in the reviewer scratch `sanity2.py`, not tracked)

* The four table rows recomputed (`q` prime, product `1+t₀²`, `i≡−1/t₀`, `2^{(q−1)/4}`, discrete log): all eight tuples agree
  with the note; exponent sums are 2, 2, 2, 6.
* Corollary by brute force over all residues: every odd `a<120`, `b≡4 (8)`, `b<200` (1500 moduli, composite and non-primitive
  included): no fourth root of 2. Control: among odd `a<60`, `b≡0 (8)`, `b<120`, 144 moduli do have one.
* §9 example: 138 coprime pairs of primary Gaussian integers with norms `≡5 (8)`, norm `<90`, composites included: never both
  fourth powers modulo each other (brute force).
* §6 loop: 400 random rank-two tables `w²=p+qw` over ℤ, `h≤14`, random x: the chain `I↦xI²+hB` always stabilises (at most three
  strict steps) at an ideal generated by an idempotent e with `e∈xC`, `1−e∈yC`, and the invariant `I+yB=B` holds at every step.
Total runtime about one minute, `ulimit -v 2000000`. None of this tests nonstandard models.

### 5.3 Findings for R2

No MUST. SHOULD:

* **T1.** §0 "Scope" still describes §§1–5 only. Add that §§6–10 are external expansions as well, require `ζ_m∈L` with L totally
  imaginary, and yield exclusions only.
* **T2.** Credit: the ordinary case of the §10 corollary is the classical criterion that 2 is a biquadratic residue of p exactly
  when `p=x²+64y²` (Gauss); §9 uses classical quartic reciprocity. What is new is the exclusion half as a theorem of U for
  arbitrary `a²+b²`. The blanket "no priority claim" covers this, but a reader of §10 alone could think otherwise.
* **T3.** §9, normalisation: say "the ordinary symbol or its inverse, uniformly; nothing below depends on which".
* **T4.** The STATUS delta is a description, not replacement text. §§6–10 propose no delta; say so explicitly (WAVES line only).
  The §6 lemma and the §10 corollary are `∀E₁`/universal, hence theorems of `IE₁⁻` and `IE₁` too.
* **T5.** §7: on Λ the form has entries in `R[1/h]` and an ordinary rational determinant different from 1; "§1 applies unchanged"
  holds because H is an F-approximation in any case. One clause.

Assessment (mine, not proved). §§8–10 give information only at ordinary places. At a nonstandard prime the functional is still
an arbitrary extension. An all-squares prime whose representation data are trivial in `Ẑ` passes every finite-pole test for every
fixed `(L,m)`, so iterating this construction over fields does not by itself exclude such a prime; the note's last sentence says
the same. Extending §7 to a nonstandard h loses the ordinary unit group of `R[1/h]`, hence the determinant bound behind rigidity.

**R2 verdict: ACCEPT** for `03abc1e43df295e0784077a54b35f2c8a7876013`, whole file. §§6–10 are correct relative to the inputs listed
in the note's §0; label "PROVED rel. inputs" is appropriate with this one cross-lab review. ES remains open; nothing here is a
step towards a decision in U beyond the exclusions stated.
