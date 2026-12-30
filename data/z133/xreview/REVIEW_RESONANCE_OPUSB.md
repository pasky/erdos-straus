# REVIEW — z133 RESONANCE §§4–5 (+ §0 edits) at `49e340ed9` — hostile cross-lab (Opus), reviewer B

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL agreed. STATUS delta none agreed. There is no CLAIMED proof and I found no
major flaw. The §4 algebra, the new unrestricted lock, the supply sieves and the §5 price count are correct as stated,
given the named inputs. The required fixes concern scope, labels and wording: (F1) one sub-case of input (4) is already
ES-paid outright, and (F2) the analytic dependency on Dedekind ERH via TENSOR §9 is not named.

## Coverage
* **Checked line by line, by hand:** the input (4) and the identities `k=4Gdv−p=(v+dB²)/h=(pB²+4Gv²)/m`. Also
  directness, `k≡3 (4)`, `k≥p^.88`, `x/k≤p^.12`, `d≡2 (4)`, `(B,Gv)=1`, the exhibited Type II lift (credit Gd, debt B),
  the full competing-lift case analysis (both types, both cases), the CHARGE §3 (2) check at `k₀` (the larger side is
  `64(x₀/k₀)²G⁸ ≤ p^{.96+o(1)}`), the t-supply (D≡5 (8), r₀, character non-principality, the r₀ upper-sieve
  subtraction, parameters), the B-sieve (level `L^100`, length `≫L^1792`, ratio 50, the m- and `(t+1)/4`-deletions,
  including the `s|a` linear case), the Cauchy step with C=6, and in §5 the CRT second moment, the gcd sum `≤2Uτ(a)`,
  the `τ^j≤τ_{2^j}` deletion and the single-price corollary.
* **Interfaces read, not re-proved:** TENSOR §9 at `4fa180a40` (statement and scales: `Z=exp(w^1.1)<n^6`; `d_*=1`
  for squarefree B with all primes `>n^6`), KIT §1 (bank definition), CUT §2 (primes of P lie in `(Z³⁰,2Z³⁰]`,
  `Z=w^1.2`, hence `<n^6`, so "(B,P)=1 automatic" is correct), and CHARGE §3 (lock lemma).
* **Not checked:** §§1–3 (pre-diff), the proof of TENSOR §9 and its Hecke/Kneser steps, the KIT/CUT analytic stack,
  the comparison "TENSOR §§1–5 stronger than §§2–3", and priority.

## Replays (uv + sympy, `ulimit -v 2e6`, mktemp scratch, each <60 s; scripts not committed)
1. **Lock.** I took 30 instances with `(h,v)∈{(3,7),(1,5),(5,1),(7,3),(1,9)}`, `m≈10^5` satisfying (4), and p prime
   ≡1 (8) of 108–111 bits. I chose d=2·prime so that x factors, and took several B per instance. In each I asserted
   all identities and congruences above, and brute-forced the **unrestricted minimum debt** over every `F|x`,
   `c|x/F`, `z≤B` with `(z,x/(Fc))=1`, both types. The minimum was B in **30/30**. The lock's size inequalities held
   in all 30 instances, so the proof applies there.
   *Side finding:* the first minimizer found was often **not** the exhibited lift. For example, at `G=1192=4·298` the
   coefficient 298 with gcd 2d has debt B and credit `Gd/2`. See F3.
2. **Supply.** I took 95 random instances (7 (h,v) pairs, `m∈[10⁴,10⁶]`, `p~10^20`) with a t satisfying all §4
   conditions. Both values `−m±2az₀` have Legendre symbols `{+1,−1}`, and `t|p+4G²` held for all 1900 B in the CRT
   class. The Jacobi identity `(m/p)=−1` (F4) held in 95/95.
3. **r²≡1 sub-case.** For 63 instances with `m≡−1 (4a)` I took B=1: `k=(v+d)/h`, `x=Gdv`, `G=(m+1)/4a`. In 63/63 an
   explicit decomposition `4/p=1/x+1/y+1/z` was found and verified with exact fractions (F1).

## Substance: the main deductions
* **Identities.** `4Gdv=(m+B²)d/h`, so `k=(md+dB²−ph)/h=(v+dB²)/h`. The third form follows from `dm=ph+v`. Since
  `a≡1 (4)` we have `h≡v (4)`, so `ph+v≡2 (4)`. Since `m≡−r²≡3 (4)`, `d≡2 (4)`. All correct.
* **Lock at k.** Correct. I and II are the Type I and Type II congruences after multiplying by `V₁` and using
  `4FcV₁≡p` and `pB²≡−4J`.
  * When I is zero, `dB²=4vFc²z²` contradicts `d≡2 (4)` with B odd.
  * The note states the dichotomy `V₁≥k/(2B²)` or `c≥k/(8JB²)` only after I. It also holds for II, a fortiori,
    since `V₁+cz²≥k`. This should be said.
  * Case 1: II forces `Fc²z²B²=J`, which `(B,J)=1` contradicts.
  * Case 2: the products give `|·|≤p^{.48+o(1)}<k`, which forces `FV₁²B²=Jz²` and hence `B|z`.
  * I re-derived every size bound with `x/k≤m/(4B²)+1/4`.
* **Lock at k₀.** CHARGE §3 applies with `R=G²`, `W=G`, `D=1` (since `(G,x₀)` divides `(G,p(t+1)/4)=1`). The binding
  term is `G⁸≤p^.96`, which is tight but fine, because `G<p^.12/2` and `x₀/k₀=O(L⁸)`.
* **Supply of t.**
  * D's squarefree part is ≡5 (8), so it is neither 1 nor 3 and contains a prime `r₀≥5`, with `r₀≠p`.
  * The character `χ_{−4p}` is ramified at p and `χ_D` at r₀, neither of which divides `24j`. So every
    sign/character product is non-principal, and the GRH error is `O(L⁶)` per j, `O(L⁷)` in total.
  * The subtraction for `t≡−1 (r₀)` has relative factor `2F(s)/((r₀−1)f(s))→2/(r₀−1)≤1/2`. This is valid.
  * GRH is genuinely needed here, since t is polylogarithmic in a conductor of size about p.
* **Supply of B and multiplicities.** Parameters checked. The pair count `L^16(Y/(aL^16)+1)=O(Y/a)` is correct.
* **§5.** The argument is deterministic in the chosen classes, so selecting one tuple per price after seeing A is
  legitimate (a good design). `∑_E f ≥ N·Y/(2Ul⁶)`. `∑f² ≪ (Y/U)Nn^ε + N²`, and `N²≤2UN≪(Y/U)N` because `U²≪Y`.
  Also `l^{12}=n^{o(1)}`. The result `N≪Un^{−1+ε+o(1)}` is correct. The single price `a≤n^{1−η}` follows from
  `Y/(al⁶)>|E|`.
* **Bridge.** `G≥m/(4a)≫Y≥B/2>b`, and `B|H` at the bank level as in §1. The augmented exceptional set (non-squarefree,
  sharing A, sharing P: the last is empty) stays `Yn^{−1+o(1)}`.

## Required fixes (by location)
* **F1 (§0 Result §§4–5, §4 after (4); substantive scope).** If `r²≡1 (4a)`, i.e. `m≡−1 (4a)`, then B=1 is admissible:
  `G=(m+1)/(4a)`, `k=(v+d)/h` is direct, ≡3 (4), and has lift `(G,u=d)` of **debt 1**. That is an ES completion at p
  (replay 3: 63/63). So "every input (4) gives a genuine strict bridge" is vacuous on that sub-case, which is already
  paid classically. State this. Also screen the residual `r²≢1` inputs against the classical/WILD exits, as PUSH §0/§4
  did for `h=5, v=1`. Note that PUSH's `m≡11 (20)` branch is exactly the `r²≡9 (20)` residual here.
* **F2 (§0 §§4–5 Label).** "TENSOR §9 and its inputs" hides that §§4–5 are conditional on **Dedekind ERH**, the
  primitive Hecke explicit formula, Kummer/class field theory and Kneser (TENSOR §9's small-index and
  conductor tests). It is not Dirichlet GRH alone. Name them. Also record that TENSOR §9 at `4fa180a40` itself has
  `Review: none`. Add KIT §1 (the banks outcome, with the CUT inputs) explicitly, since "for each bank" presupposes it.
* **F3 (§4 Locks; wording and convention).**
  * (a) After "Otherwise V₁≥k/(2B²) or c≥k/(8JB²)", add "(for II a fortiori, since V₁+cz²≥k)".
  * (b) Replace "the original lift excludes I by size" with "I is excluded by size".
  * (c) The credit justification "multiply v+dB²≡0 by p and use 4x≡p" requires `(v,k)=1` afterwards. Simpler:
    multiply by 4Gd.
  * (d) State that the arrow is in KIT §1's **exhibited-credit** sense. When `s²|G` (common: G can be even, `4|G`),
    other minimizers of debt B exist, with coefficient `G/s²`, gcd `ds` and credit `Gd/s` not divisible by G
    (replay 1). This is unlike CHARGE §3's "every minimizer has credit divisible by gD". Either say this, or restrict
    to squarefree G if the stronger property is wanted downstream.
* **F4 (§4, optional but recommended; F1 screen).** By reciprocity, (4) forces `(m/p)=−1`:
  `(−m/a)=(m/a)=(a/m)=(h/m)(v/m)` and `v≡−ph (m)`. So (4) is unsatisfiable when p is an odd square, a second F1 screen
  alongside the launch t. At Mordell-class p it requires a non-residue divisor, which is the honest form of the open
  supply question. Worth one sentence.
* **F5 (§0 Scope).** The edit dropped "No ES conclusion" and "no full-group hit at a good pair" from the general Scope.
  Restore a global "No ES conclusion; no full-group hit on KIT's actual earlier law". Also merge the second Label into
  the §0 Label line (AGENTS §2 format). Optional: cite CUT §2 for "(B,P)=1 automatic".

## Falsifier status
F1 odd squares: the launch fails, and (4) fails by F4. F2–F4: no new predictions in §§4–5. The F-table was not updated
for §§4–5, which is acceptable once F4 is added.
