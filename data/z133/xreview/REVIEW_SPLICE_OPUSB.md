# REVIEW_SPLICE_OPUSB — hostile cross-lab review of SPLICE §7 (Opus, Claude lab)

Target: `notes/z133/SPLICE.md` at `c796700b4` (diff `b953b0e10..c796700b4`: +49 lines, the §0 "Extension" sentence and the new §7; no scripts or data in the diff).
Context read: SOLID at `9be5d09a5`, SEED §1 at `495db1976`, BACKBANK §§9–11 at `d3012fea6`, CHARGE §3 (z129).
Reviewer: Claude Opus (author lab: GPT/Astra). Internal review only, not refereed.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL is correct; "STATUS delta: none" is correct. I found no mathematical error in §7.1 or §7.2. The fixes are about form, labels and scope. Nothing here is a CLAIMED proof of ES, and the note does not claim one: §7.2 ends with "I do not have a contradiction to SOLID's concentration".

## 1. What §7 claims (my restatement)

* **§7.1, deterministic.** Fix a destination bank, a Z-rough B, and Q, a set of at least K+r_B primes in `(L^900,L^2001)` of class 7 mod 8 dividing `F=B²+4pg′`. Here `r_B=ω(B)+2`. Suppose no SPLICE chain (3) exists with opening G at most the table bound (row 1: `L^{2001K+C r_B}`; row 2: `p^.12`). Then a single odd character `χ=(−2^i d/·)`, with `d|B` squarefree, is trivial on **every** prime `z≤T` dividing F. Conversely, (12) kills every product of those primes.
* **§7.2, probabilistic.** Take SOLID's triple law, modified (`D_SOL=8J`, low class 7 mod 8, tags chosen as in §5). Suppose no two-drop chain ends at b with opening below the cutoff. Then outside probability O(ε) there is such a d, with `d>exp(.01J₀)` and `B/d>exp(.5J₀)`. It satisfies `(d/s)=−1` at every incident low prime and `(d/r)=+1` at every incident high prime. There is also a nearly-full-progression version.

## 2. Line-by-line checks (hand unless marked)

| item | check | result |
|---|---|---|
| §7 widened range | Needs `G/D₀>y`, i.e. `900K>355·10⁶+4009`, and `y²=o(m)`, i.e. `900K>710·10⁶`. Both hold (replayed numerically). The SOLID low primes `s≈L^{1000−o(1)}` lie in the range. | OK |
| SEED destination (use 2) | Its P primes come from the dyad at `w^120`; `log P=O(w⁴(log w)²)=o(l)`; `n_*=exp(w⁴)≥n=exp(w^1.2)`; `q∈(32X/P,64X/P]`; `R₀∣b` gives `4g∣b`. These match the needs of KIT, BACKBANK and SOLID. | OK (as a hypothesis only) |
| §7.1 group | −m is a unit square mod `16g′B²` iff `m≡7 mod 8` and `(−m/z)=1` for all `z∣B` (Hensel). So (ℤ/8)^× × ∏{±1} is the right group. Its dimension is r_B, so the basis has ≤r_B elements, and K primes of Q remain outside it. Hence m has ≤K+r_B distinct primes and `m∣F`. | OK |
| table bounds | Row 1: `m≤L^{2001K}·L^{C r_B}`, and `log G≪_C l²/w^1.1` since `r_B≤2l/w^1.1+2`. Row 2: `m≤L^{2001K}p^.11≤p^.12`. `Q⊂[≤T]` in row 2 because `.11L/r_B≫2001 log L`. | OK |
| character form | χ odd forces `j≡1+(d−1)/2`, which gives `χ(u)=(−2^i d/u)`. d>1 because Q≠∅ and `(−2^i/q′)=−1` at q′≡7 (8). The tag sign `(d/r)=(−1)^{1+i}` holds at r≡3 (8). | OK; identity **replayed** on 108k (d,i,u) |
| duality | target ∈ span ⇔ no (12) | **replayed** on 330 toy (p,g′,B,T) cases with brute force over all d∣B and i: 0 violations. In all 70 span cases an explicit m∣F with −m a unit square mod 16g′B² was found and checked. |
| §2 with general m | `√Δ+m<p` holds, and `Δ≠□,p□` makes −1, −p, Δ independent. The GRH t-count error is `L⁶≪L⁸/log L`. The identities `hk=v+Dy²`, `mk=py²+4Gv²`, `k≡3 (4)`, `k∣p+4G(Dy)²`, `(Dy,x/G)=D`, `t∣p+4G²`, `D₀=(G,(t+1)/4)`, `(y,J₁)=1` and `xy²≡−J₁ (k)` all hold. | **replayed** on 200 random toy instances (p~10¹¹–10¹², arbitrary sizes, identities only) |
| avoiding m at y | §7.1 deletes from BACKBANK's pool the O(l) primes of m that lie in it: ≤2t⁷ draws, each of probability ≍(log U)(log t)/U, U=t^10000. That is o(1). It is a deletion before R is fixed, not a misuse of the "≤L^C avoidance" clause. | OK |
| row-2 middle lock | `k≥py²/m≥p^.88`, `x/k≤m/y²≤p^.12`, `J₁=Gv²≤p^{.12+o(1)}`. Large-V₁ branch: `Fc²≤(2xy²/k)²≤p^{.24+o(1)}`. Large-c branch: `FV₁²≤(8xJ₁y²/k)²≤p^{.48+o(1)}`. Every dividend is <k, and the zero exclusions are unchanged. I re-derived both congruences `k∣FV₁²y²−J₁z₁²` and `k∣FV₁²y⁴+4J₁²z₁²`. | OK |
| row-2 opening lock | CHARGE (2) with `R=G²`, `W=G/D₀`. The larger side is `64(x₀/k₀)²G⁴W⁴≤p^{.96+o(1)}<k₀=p^{1−o(1)}`. The margin is only .04, but it suffices. | OK |
| §7.2 SOLID changes | `8J` is a multiple of `4g₀J` and is prime to the tags. `a≡7⇒a′=−(P₀a)⁻¹≡1 (8)` since `P₀≡1 (8)`. `M≡−1 (8)` gives `g₀∣H`. The pool masses change by a constant factor. Low split class 7 (8) needs `(p/s)=−1`, which is nonempty. | plausible; the SOLID proofs were not re-proved |
| SOLID bridge excluded | SOLID's opening is `A≤H≈YU=L^{2000+o(1)}`, below both cutoffs. | OK |
| Gram/union | At most one d has \|avg\|>.9, because `2(.9c)²=.405>c(1−c)=.25` at c=½ (the threshold is c>.38). The union bound is `exp(.01J₀)·2(.95)^{J₀}=o(1)`. The GRH error for log conductor `O(w^1.18)` over primes ~w^40 is negligible. | OK |
| deletions | Exceptional z>Z: `O(log Z(1/z+1/U²))=o(ε)`. e-count: (B/r)=(e/r)·const gives 2 tag vectors, so 8 classes mod M. Cost `O(log Z·e^{.5J₀}/2^{J₀})=o(ε)`. | OK |
| "remaining issue" | `Y/M<U²<exp(.01J₀)`, so d (prime to M) divides at most one member of each progression. The same holds for B/d. | OK, honest |

## 3. Challenges and debate

1. **Is (12) self-contradictory via χ(F)?** If F were T-smooth, χ(F)=1 would force `(−1)^i(p/d)=1` (when g′=1) or `(2p/d)=1` (when g′=2). That is a constraint, not a contradiction. It is also moot: `F≈4pg′>T` in both rows. **No contradiction available here.**
2. **Does the per-B d contradict SOLID's balance?** No. SOLID's balance covers only moduli `h≤exp(w^.02)`. d has conductor above `exp(.01w^1.18)`. The note says this correctly.
3. **Possible next step (not a required fix).** Bound the total over d of the B with d∣B whose incident low primes all have `(d/s)=−1`. A balance statement for the sublaw d∣B, uniform for `d≤√(2Y)`, would pay the union cost `∑1/d=O(l)`. However, (12) is **not** symmetric under d↔B/d, because (B/z) is free at z∣F. So one cannot reduce to `min(d,B/d)≤√(2Y)` without a new idea. Even the small side lies outside SOLID's progression scale `Y/M≍U²`. This sharpens the note's "Remaining issue". It is not a flaw.
4. **Onsets.** "Eventually" in §7.2 hides astronomically late onsets:
   * `exp(.01J₀)>4U²` needs `w^.04>200`, i.e. `w≳3·10⁵⁷`;
   * `Z^.05>K+r_B` needs `w^.1>20`.

   This is consistent with "No effective onset". Readers should still not mistake "sufficiently large" for anything computable.

## 4. Required fixes (by location)

* **§0 Label.** List §7.2's inputs explicitly in the Label line. These are SOLID §§1–5 (`9be5d09a5`) with its §0 inputs (TENSOR §§3,7–8 including Kummer theory and the primitive Hecke explicit formula, Mertens, PNT, Bonferroni), plus Markov. Also state that the SEED destination enters only as a hypothesis ("if given"). At present these appear only in the Extension sentence.
* **§0 Scope / Extension.** Say that §7.2 uses a **modified** SOLID law: `D_SOL=8J`, low class 7 mod 8, high class 1 mod 8, tags chosen via §5 with J₀. The Extension sentence currently says it "reaches the subcritical progression law of SOLID" as if unmodified. Also say that row 2's opening debt is up to `p^.12`, so that chain is not polylogarithmic.
* **§7 opening.** State both inequalities that the widening needs, `900K>355·10⁶+4011` and `900K>2·355·10⁶`. "twice … with room" names only the second.
* **§7.2, first paragraph.** "The moduli … increase by at most two" should read "by a factor at most two".
* **Notation (minor).** Q, R, T, F and J each mean different things in SPLICE, SOLID and BACKBANK. §2's lock still uses F for the competitor coefficient. A one-line disambiguation, or using `F_comp` in §2 as well, would help.

## 5. Coverage and what I did not check

* **Checked:** everything in the §2 table above, by hand plus the three toy replays (scratch `mktemp -d`, uv + sympy, `ulimit -v 2 GB`, each <45 s). The replays check algebraic identities and the duality only. They do **not** check asymptotic size conditions or minimality at toy sizes.
* **Not checked:**
  * the internals of BACKBANK §§9–11 (beyond the pool-count arithmetic), SOLID §§2–5, TENSOR, KIT, DIRECT §7, CUT and SEED §§2–5 (Hughes adaptations);
  * all GRH, ERH and Hecke inputs;
  * whether SOLID's §§3–5 proofs truly survive the `8J`/class changes, beyond a plausibility read;
  * the special-bank variants.

Replay scripts: transient (scratch dir), not committed. Their logic is described above.
