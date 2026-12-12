# REVIEW_GLUE_21_OPUS2: independent hostile audit of `notes/z93/GLUE.md` §11, the uniform arbitrary-q constant 165/(4π²) in (21)

**Exact commit:** `341ff503f`. The change audited is `50c1e8a90..341ff503f`, four commits:

| commit | change |
|---|---|
| `c03fb4e38` | §0, §9 and §10 bookkeeping; the P-wording edits |
| `91cfa2e80` | adds §11 |
| `9e3b301f0` | adds §12 (not reviewed, per the brief) |
| `341ff503f` | adds the "limits" paragraph of §11 |

I read the range only through `git diff` and `git show 341ff503f:notes/z93/GLUE.md`.

**Reviewer:** Claude Opus. The author is GPT-6.3 Astra, so this is a **cross-lab** review. I used no parallel or other
review of §11.

**Dependencies:**
* `GLUE` §§9.1, 9.3 and 10 at `341ff503f`. I audited §9 and §10 earlier at `eaa7f0896` and `50c1e8a90`; their
  mathematics is unchanged here. The §0, §9 and §10 edits in `c03fb4e38` are wording and input lists only, which I checked
  against the diff.
* The cited product estimate (FKM, *A study in sums of products*) is **not** in `sources/`. The only FKM file is
  arXiv:1304.3199, which is a different paper. I therefore audited the note's self-contained sheaf derivation of (22)
  instead of a theorem number.

## Verdict

* **(21):** `λ(p) ≤ (165/(4π²)+o(1)) log q log₂ q` at primes `p≡1 (4)`, uniformly as q→∞ through odd prime nonresidues.
  Verdict: **SOUND**.
  * It is PROVED relative to the inputs of §10 (ABH, Weil–Estermann, Mertens, quadratic reciprocity, the lower linear
    sieve, and the internal `WILD` §2 and `Z68_SIGN` results), plus Pólya–Vinogradov and the shifted-Kloosterman product
    bound (22).
  * (22) follows from Katz's Kl₂ sheaf, Grothendieck–Ogg–Shafarevich and Deligne's Weil II.
* **Arithmetic:**
  * `6(1+2b)/π²` at `b=47/16` equals `165/(4π²) ≈ 4.180`;
  * the ratio to (18) is `55/56`;
  * `α=47/63`.
* I found **no FATAL, MAJOR or required mathematical fix.**
* **STATUS.** Same order as z86 and §10, so this is a constant refinement only. It should *replace* the §10 coefficient in
  the parenthetical on the existing z86 q line, not add a row. This review counts toward the RECORD gate as one
  cross-lab review.
* No candidate ES proof or disproof, so no ALERT.

## 1. (22): the product bound for distinct shifts

The note's argument:
* Take `V₁=[z↦A(z+t₁)]*Kl₂` and W the tensor of the other pullbacks and of `L_ψ(hz)`.
* W is lisse at `−t₁`, because `t_i≢t₁` and the Artin–Schreier sheaf is lisse on A¹. So inertia at `−t₁` acts as
  `(nontrivial unipotent)⊗1`.
* The normal closure N of that inertia acts trivially on W, since the kernel of the W-representation is normal.
* V₁ is geometrically irreducible on the open set, and `V₁^N` is stable under the geometric group. So `V₁^N=0`, and
  hence `(V₁⊗W)^N = V₁^N⊗W = 0`. The same holds for the duals.
* Therefore `H_c²=0`, `H_c⁰=0`, and `dim H_c¹ ≤ r·2^r` by GOS (Swan conductor at ∞ at most `2^r`, tame at the `−t_i`).
* Deligne gives `≪_r √q`.

Every step is correct. The trace function at `z≠−t_i` is `(−1)^r∏K(A(z+t_i))ψ(hz)`, since `Kl₂(x)=−K(x)`. The r
omitted points cost `O_r(1)`. q must be prime; it is here.

**Replay (numerical sanity only).** At `q=101` and `211`, four random distinct shifts, all h and six choices of A, the
maximum of `|Σ|/√q` was 2.57 and 3.05. A repeated shift (`K⁴`) instead gives 19.8 and 28.8. This illustrates why the
shifts must be distinct.

## 2. (23): the four-step shifted Cauchy

**One Cauchy step.** Fix a step with modulus R and shift length H, where F has period R, the interval has length `≤q`,
and `HR≤q`.
* By periodicity, `S=Σ_j F(j)·H⁻¹Σ_d G(j+Rd)`.
* The support has length `≤2q`. Cauchy gives `|S/q|² ≪ 1/H + avg_{0<|e|<H}|C(e)|/q`, with
  `C(e)=Σ_{I∩(I−Re)}G(j+Re)Ḡ(j)`.
* No unimodularity of F is used. The new F_i are again bounded and R_i-periodic, the new interval has length `≤q`, and
  K is real.

**Shift sets.**
* The sets have size `2^i`. A collision `s+R_ie≡s′ (q)` fixes e mod q, and `2H_i<q` leaves at most one e per pair.
* So there are `O_r(1)` bad e, costing `O(1/H_i)`.
* After four steps the 16 shifts are distinct, and interval completion with (22) gives `q^{−1/2+o(1)}`.

**Unwinding.** The recursion is `E_{i−1} ≪ H_i^{−1/2}+E_i^{1/2}`. This gives the saving exponents
`(1−γ₁)/2, (1−γ₂)/4, (1−γ₃)/8, (1−γ₄)/16, 1/32`, which equal `.035, .0325, .0325, .031875, .03125`. The minimum is
`1/32`. ✓

## 3. §11.2: the sharp moment at `47/16<b<2.95`

**Small k ≤ k₀ = Uq^{−τ}.**
* `τ(X)k₀ = Uq^{−τ+o(1)}`.
* `J_k≤q^{τ/3}` contributes `k₀q^{τ/3}=Uq^{−2τ/3}`.
* The axis term is `≪U²q^{−τ}τ(X)/X`, which is tiny.
* The long lines give `U/J ≤ Uq^{−τ/3}`, and separation at `q^{1.01}` gives `J_max ≪ √(UX/q^{1.01}) = Uq^{−.005}`.
* The dyadic box area `8UX/(Td²)` is independent of K. ✓

**Large k.**
* `l≤L=X/(Td²k₀)≍q^{1+τ}`.
* Completion gives `Σ C_l(h)B(j)S(hpl,j;X)`.
* By twisted multiplicativity, the q-part is `S(α,βj;q) = √q·K(Aj)` with `A=αβ≠0` when `q∤hl`. At `j≡0` this is
  consistent with `K(0)`.
* By CRT the u-part is `∏_i` (functions of j mod R_i), each bounded by Weil–Estermann
  `τ(R_i)√(R_i(hl,R_i))`. Normalising gives F_i with `|F_i|≤1`. **Replay:**
  `S(m,n;qu)=S(mū,nū;q)S(m q̄,n q̄;u)` held in 30 random cases, with 0 mismatches.
* B satisfies:
  * `|B|≪min(U/X,1/|j|)`;
  * the derivative is `≪U²/X²` on `|j|≤q`, and `≪(U/X)/|j|+1/j²` beyond.

  So the sum of suprema plus total variations over length-q blocks is `O(log X/q)`. Abel summation with (23), which is
  uniform over sub-intervals, gives `X^{1/2+o(1)}(hl,u)^{1/2}q^{−1/32}`.
* The case `q|hl` uses the trivial `q^{1/2}` together with a `1/q` density gain. The `h=0` Ramanujan term contributes
  `X^{o(1)}` per l, so `q^{1+τ+o(1)}≪U` in total. `Σ_h√(h,u)/|h|` and `Σ_{l≤L}√(l,u)` contribute `X^{o(1)}` and
  `Lτ(u)` respectively.
* Total: `q^{(1+b)/2+1+τ−1/32+o(1)}`, which is `o(U)` exactly when `τ < 1/32−(3−b)/2`. That interval is nonempty iff
  `b>47/16`. ✓
* The zero modes and floor errors are as in §9.1, so (16) and therefore (14) hold.

## 4. §11.3: cuts, sieve and supply

**Gluing and contradiction.**
* For `p≤2NU`, ABH at p gives `(6/π²)(1+2b)`. This also covers `q>p`.
* For `p>2NU` the glue needs only `p>2XY`. The mixed-prefix coefficient `12b/π²` is below `6(1+2b)/π²`, so the prefix
  property and (19) follow as in §10. (19) is needed only up to `q^{.66}`.

**Single slope.** With `z=z₁z₂`, `log_q z₁∈[.40,.41]` and `log_q z₂∈[.67,.68]`, `q z₁z₂ ≥ q^{2.07} > 2q^{2.02}` for large q.
`t=ab` and `(t/q)=(q/p)=−1` as in §10. ✓

**The sieve for D** (n odd in `[q^{.62},q^{.66}]`, `(t/n)=−1`, roughness `q^{.012}`, level `q^{.06}`).
* The sieve parameter is `s=5`, and `f(5)>0`.
* For `(d,2t)=1`, the count is `½Σ_{m∈(V/d,2V/d]}[1_{(m,2t)=1} − (t/d)(t/m)]`.
* The character part is `≪q^{.505+ε}` by Pólya–Vinogradov, inducing from the primitive character if needed. The
  principal part is `(V/d)φ(2t)/(2t)+O(τ(2t))`.
* The density `½∏_{ℓ|2t}(1−1/ℓ)` equals `φ(4|t|)/(8|t|)`, as in the note.
* Remainder: `q^{.565+ε}` against a main term `≫q^{.62}/log q`.
* At most `1.01/.012 ≈ 84` primes of 2t exceed the roughness level, so their density product is `1−o(1)`. ✓
* Prime extraction uses a cofactor Euler product on `(q^{.012},q^{.66}]`, which is `O(1)`. (19) deletes the χ-negative
  primes, and q, z₁, z₂ are also deleted.
* Distinct draws: the collision probability is `≤52²·q^{−.012}/M = o(1)`. So D is squarefree with `D>q^{.51}>|m|`, and
  the reciprocity kill `D|m` gives a contradiction as in §10.
* The split into D₁ and D₂ is valid: either a single prime `D₁∈(q^{.51},q^{.66}]`, or the last prime and the product
  of the preceding ones, both `≤q^{.51}`. See O3.

**Block arithmetic.**
* Base-q logarithms:
  * `R₁=z₂·ℓ₁` in `[.90,.903]`, with the added exponent in `[.22,.233]`;
  * `R₂=D₁·ℓ₂` in `[.84,.843]`, with the added exponent in `⊂[.18,.843]`;
  * `R₃=D₂·ℓ₃` in `[.73,.733]`, with the added exponent in `⊂[.22,.733]`.
* Each added exponent lies in an interval of fixed length .003 inside `[.05,1]`, so its reciprocal mass is `≫1` by
  Mertens, uniformly.
* `R₄=z₁w`, with `log_q R₄ ∈ [b−2.479−o(1), b−2.47] ⊂ [.458,.48]`.
* Hence `R_i ≤ q^{γ_i}` with `γ=(.93,.87,.74,.49)`. The w scale is `≥q^{.048}→∞`.
* The R_i are pairwise coprime and coprime to q: all prescribed primes are distinct, and w avoids q and the boundedly
  many primes of R₁–R₃, each `≥q^{.012}`, at cost `o(1)`.
* Multiplicity is bounded: u has `O(1)` prime factors `≥q^{.012}`.
* The total is `≫U` distinct u. Discard the negative u and those with small `φ/id`, then finish as in §10. ✓

**Uniformity.** All bounds depend only on q (or on b, τ, ε). The dependence on p is only through `p>2NU`, `p≡1 (4)` and
`(q/p)=−1`. ✓

**The "limits" paragraph.** I checked only its internal arithmetic:
* `c≤2^{−r−1}`, `b≤r−(2^{r+1}−2)c` and `b>3−2c` give no gain for r≤3, and `c≤1/32` for r=4;
* the chosen γ meet `H_i≥q^{2^i c}`.

It is an Assessment of these error bounds and is labelled as such in the text. Nothing in (21) depends on it.

## 5. Items

**Required:** none on the mathematics. Bookkeeping: §0 reads "§§11–12 none". It should cite this review for §11 only;
§12 was not reviewed.

**Optional:**
* **O1.** Give the exact FKM statement number, or state that the note's derivation is the input, since the source is not
  in `sources/`. Add the trace sign `(−1)^r`, and say that the r excluded points take the value `K(0)`.
* **O2.** Write out the twisted-multiplicativity formula used for the q-part and the R_i-parts.
* **O3.** In §11.3, the sentence "D₁≤q^.66 and D₂≤q^.51 … split off the last prime, the preceding product being ≤q^.51"
  leaves implicit which factor is which. Say explicitly that D₂ is the preceding product, D₁ the last prime, and in the
  single-prime case D₁=D, D₂=1.
* **O4.** In (23), state the hypotheses `2H_i<q` and `H_iR_i≤q`. They are used, implied by `γ_i>0` and the choice of
  H_i, but not stated.

## 6. Replays (bounded, each under 90 s)

* CRT factorisation of Kloosterman sums: 30 random cases, 0 mismatches.
* (22) numerics: see §1.
* Exact rational arithmetic: `6(1+2·47/16)=165/4`, ratio `55/56`, `α=47/63`, the minimum saving exponent `1/32`, the
  τ window at `b=2.95` (`.00625`), the block-4 maximum `.48`, the w scale `.0485`, `1+.40+.67=2.07`, the sieve
  `s=5`, and the Pólya–Vinogradov remainder exponent `.565<.62`.

## 7. Not checked

* The FKM paper itself, and Katz's local monodromy facts for Kl₂ beyond the standard ones: the tame unipotent block at
  0 and Swan conductor 1 at ∞.
* The value of the linear-sieve function `f(5)`, beyond its positivity.
* §12; external priority; and the "limits" paragraph as a claim about the method as a whole.
