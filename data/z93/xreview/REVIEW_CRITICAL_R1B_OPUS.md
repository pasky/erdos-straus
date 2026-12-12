# REVIEW_CRITICAL_R1B_OPUS: hostile audit of `notes/z93/CRITICAL.md` §§6–7 (R1b) and the W1–W2 updates

**Range:** exactly `36d838f62..25312ec5a`, two commits:
* `59adba199`: the §0 and §1 wording, applying my earlier W1–W2;
* `25312ec5a`: new §§6–7.

I read the range only through `git diff`.

**Reviewer:** Claude Opus. The author is GPT (Astra), so this is a cross-lab review. I used no other review as input.

**Dependencies re-read at `25312ec5a`:**
* `DEDEKIND_ES.md` Cor. 4.6: λ=2 ⟺ a QNR divisor of p+1; λ≤3 ⟺ five slices; p≡1 (8);
* `notes/z86/WILD.md` §1, for the example prime.

## Verdict

* **§§6–7: correct as scoped.** They are PROVED elementary necessary conditions at a hypothetical global minimum
  `K>1`, plus a constructive one-step descent from any trial bound. They are not a proof of payment.
* I checked these parts by hand, and replayed each one except the edge cases:
  * the factorial carry criterion;
  * the coupled descent;
  * the signs;
  * the edge cases K=1, H=1, V=1 and d=1;
  * the Type II exit;
  * items 1–3 and the lcm consequence;
  * the trial-bound reading and its worked example;
  * the k=2 reciprocity analysis.

  I found no mathematical error.
* **One wording item is recommended** (W3): the heading "A genuine exit at the first two charges" overstates what is shown
  at charge 2.
* **W1–W2** from `REVIEW_CRITICAL_OPUS.md` are applied correctly.
* Triage METHOD-CX and STATUS delta none: agreed. There is no CLAIMED item and no ALERT.

## 1. W1–W2 updates

* **Label.** Now "PROVED elementary (§1 minors, §4 split and converse); PROVED rel. `GLUE.md` (1) (§§2–3); Assessment
  (applicability to Shk/Zh)". ✔
* **Scope.** Now names the free digit `≍N^{.1−ρ}` with other cost `O_M(log p+N^ρ)`, says "not a length bound or record",
  and adds the exact sentence on the C-vector quantifier step, with no claim that any stated lemma or theorem is false. ✔
* **§1.** The overloaded-M̃ remark was added. ✔
* **Review line.** Cites `REVIEW_CRITICAL_OPUS.md`, and marks §§6–7 as "none"; R1b is labelled "PROVED elementary
  necessary conditions … not a proof of payment". ✔

## 2. §6: definitions, the witness and the descent

**Definitions.**
* `k(F,d)=[−pd]_F` for χ-negative F≥2 and `d|F+1`, with F≥2 and possibly larger than p.
* Since `gcd(d,F)=1`, and F=p has χ=0, `F∤pd`, so `k∈[1,F−1]`.
* `K≤q−1` follows from `(F,d)=(q,1)`. ✔

**Witness identities.**
* `F=dH−1` and `pd+k=FM`.
* `M≡−k (mod d)`, because `(dH−1)M≡−M`.
* `V=(M+k)/d` and `VF=(FM+kF)/d=p+kH`.
* Also `HM=p+V`, from `dHM=pd+k+M=pd+dV`. ✔
* **Signs.** `χ(F)χ(M)=χ(k)=+` because `k≤K<q`, so `χ(M)=−`. ✔

**K=1.**
* `p=dHV−H−V`. From `H≡VF (mod p)` we get `χ(HV)=−1`.
* With `H,d,V≥2`, the HJ word `[H,d,V]` has continuant p and denominator `dV−1`, and `χ(dV−1)=χ(HV)=−1`. That is a
  length-3 negative word, so Cor. 4.6 applies.
* Edge cases:
  * H=1 or V=1: the other letter divides p+1 and is negative, which is λ=2, the boundary case of Cor. 4.6;
  * d=1: `p+1=(H−1)(V−1)` with `F=H−1` a negative divisor of p+1.
* **Replay:** 2114 charge-1 witnesses (`p<10⁶`, `F<400`). In every case I checked `p=dHV−H−V`, `χ(HV)=−1`, the
  continuant and sign of `[H,d,V]`, and the d=1 and H/V=1 boundary forms. 0 failures.

**Factorial carry.**
* `C_d(T)=binom(pd+T,T)`.
* For a negative prime `ℓ>T` (which holds since `T<q`), `v_ℓ(T!)=0`, and ℓ divides some `pd+i` with `i≤T` ⟺ `k(ℓ,d)≤T`. ✔
* The caveat for composite F is correct.

**Coupled descent.** Take a negative divisor M of p+V with `1<V<p`.
* `gcd(M,V)` divides p, and M≠p, so `[−M]_V∈[1,V−1]`.
* With `k=[−M]_V<q`, set `H=(p+V)/M`, `d=(M+k)/V` and `F=dH−1=(p+kH)/V`. Then:
  * `χ(F)=χ(k)χ(H)χ(V)=χ(M)=−1`;
  * `FM=d(p+V)−M=pd+k`, so `k(F,d)≤k`. ✔
* The consequences for `K>T` (no negative factor of the d=1 binomial, and the avoided last `K−1` classes mod V) follow.
  Implicitly V<p, which is stated one sentence earlier (optional O1).

**Type II exit.** If `4k|H` and `e=H/(4k)`:
* `X=keM` satisfies `4X=HM=p+V`;
* `k+M=dV`;
* `4/p = 1/X + 1/(dpX/k) + 1/(dpX/M)`, with integral denominators `dpeM` and `dpke`. ✔

**Replay** of the descent, the Type II exit and the gcd-descent:
* 2948 descent instances (random `p≡1 (8)` up to 10⁷, `V≤4q`, all negative divisors with `[−M]_V<q`). I checked all
  identities, `χ(F)=−1`, `d|F+1` and the charge bound, and also the ES triple whenever `4k|H`. 0 failures.
* 5541 gcd-descent instances, for the bound `[−pd]_F ≤ V/g` used in item 1. 0 failures.

## 3. §7: the small-shift theorem

**Item 1.**
* `V<K` (with `V≥2`): a negative prime M gives `[−M]_V<K<q`, so descent gives `K<K`. For V=1, `(ℓ,1)` with `ℓ|p+1` has
  `k=1` directly (optional O2: say so).
* Even `V<2K`:
  * `−pd ≡ V·(F+1)/g ≡ V/g (mod F)` with `g=gcd(V,F+1)`;
  * since p+V is odd, F is odd and `g≥2`;
  * so `K≤V/2`. ✔
* `3|V<3K`: every negative divisor is `≢2` mod 3 (else `3|g`) and `≢0` (since `3∤p`), so it is `≡1`. Multiplying by a
  positive prime keeps it negative, so every positive prime is also `≡1`. ✔
* `V<p`: `q≤√p+1` at p≡1 (8). The division argument (`a,b<q` positive, `aq≡−b`, `χ(−1)=1`) is correct.
  **Replay:** no counterexample among primes ≡1 (8) below `2·10⁵`.

**Item 2** (`V=K+s<q`, `R²<K`, `Z=⌊K/R⌋`).
* Descent gives `[M]_V≤s` for every negative divisor M, which kills `s=0`.
* Primes up to Z are positive (`Z≤K<q`).
* Multiplying a negative divisor by the primes of S one at a time keeps it a negative divisor, so its residue stays
  `≤s`. Each step is exact (no wrap) because `s·Z≤K<V`. Hence `S·[A]_V≤s`.
* Existence of A and B: `χ(p+V)=χ(V)=+`, so the number of negative primes with multiplicity is even and at least 2.
  Take A to be one negative prime of the cofactor and `B=C/A`. ✔
* `Suv≤s²/S<V`, so the equation over the integers is exact. ✔
* **Replay:** 169 rows from all primes ≡1 (8) in `[10⁴,3·10⁵]` with `V<q` that meet the hypothesis that every negative
  divisor has residue ≤s, with `R=s` and `R²<V−s`. Every row satisfies `S≤s`, B negative and `[p]_V=S·u·v`; 0 failures.

  An earlier run *without* the `V<q` restriction failed often, as it should: the hypothesis "primes ≤Z positive" is
  then false. So the stated hypotheses are needed.

**Item 3.**
* `j≤R≤Z` because `R²<K`. Here j divides the Z-smooth part at row `s_j`, and `s_j<j`, so a marked row would give
  `j≤S≤s_j<j`. ✔
* For runs `[l,r]`, the claims "divides `∏[p]_V`" and "`≤r!/(l−1)!`" follow from item 2.
* A run starting at 1 forces every `s_j=0`, so `lcm(1..r)|P`.
* **Replay:** every binomial coefficient in row r divides `lcm(1..r)` for `r<60`, and the largest entry is
  `≥2^r/(r+1)` for `r<80`. So `r≪log P`. ✔
* Optional O3: in "More generally …", restate `K+r<q`. It is needed and covered by item 2's standing hypothesis.

**Trial-bound reading.**
* The violation-to-charge construction is exactly the descent applied to a residue-`>s` divisor, which exists by the
  contrapositive of the no-wrap chain.
* "At V=T a single marked row gives a strict decrease" is true.
* The remark that one step cannot reach `k=1`, because `js≤R²<T`, is correct.

**Worked example.** I replayed it exactly. `p=229849` is a prime ≡1 (8) with `q=23`, and `127|p+21`, `χ(127)=−1`. This
gives `M=254`, `k=19`, `H=905`, `d=13` and `F=11764`, with:
* `13p+19=254F`;
* `χ(F)=−1` and `d|F+1`;
* charge `[−13p]_F = 19 < 20`. ✔

## 4. The k=2 analysis

* d even forces F odd, so `k(F,d/2)=1`. ✔
* `F≡7 (8)` gives `8|H`, so the Type II exit applies. ✔
* `F≡3 (4)`: Jacobi reciprocity gives `(d/F)=(F/d)(−1)^{(d−1)/2}=(−1/d)(−1)^{(d−1)/2}=1`, so `χ(F)=(−2/F)`. A negative F
  is therefore `≡7 (8)`. ✔
* `F≡1 (4)`: `H=2h` with h odd. `(2/F)=(−1/dh)` because `F=2dh−1`. So `χ(F)=(−1/h)`, and `h≡3 (4)` is necessary. ✔
* d=1: both F and M are negative, `p+2≡3 (8)`, and the eligible classes are {5,7} (8). They cannot both be 5, so one
  factor is 7 and pays. ✔
* The open branch at d=3 is `F≡17` and `M≡13 (mod 24)`. ✔
* **Replay:** 2165 pairs `(F,d)` with `F|pd+2`, d odd and `<40`, `d|F+1`, p≡1 (8). The predicted χ(F), the
  `F≡7 ⇒ 8|H` rule, and the `H≡2 (4)` / `(−1/h)` rule were confirmed in every case.

**W3 (recommended).** The heading "A genuine exit at the first two charges, but not a general descent" reads as "K≤2
pays". The text proves less:
* charge 1 is a full exit;
* charge 2 exits for even d, for F≡3 (4), and for d=1;
* the odd `d≥3` branch with `F≡1 (4)` and `h≡3 (4)` remains open.

Suggested heading: "Exit at charge 1 and in most charge-2 branches; one odd-d branch open".

## 5. Screens and scope

* F1: no negative F at squares. F2: 4 versus 8. F3–F4: no composite or fixed-line claims. No pooling of private
  factors, which is consistent with `SYNTHESIS_SPARKS8` §2.
* "Gap and screens" honestly states the one-sidedness: an unmarked row does not pay, and no run about K is forced.
* §0 Result still describes only §§1–4. Optional O4: add a clause for R1b, and move "PROVED elementary (§§6–7)" from
  the Review line into the Label.

## 6. Items

* **Required:** none.
* **Recommended:** W3, the heading above.
* **Optional:**
  * **O1.** Add "V<p" to "for every V≥K" in §6.
  * **O2.** Treat V=1 explicitly in item 1.
  * **O3.** Restate `K+r<q` in item 3's run statement.
  * **O4.** Update the §0 Result and Label for R1b.

## 7. Not checked

* Whether `K>1` ever occurs. Every evidence row in DEDEKIND_ES has λ≤3, so the theorem may be vacuous; the trial-bound
  reading is not.
* The `COVER`, `JOINT` and `BUDGET_MULTI` screens, beyond the note's citations.
* External priority.

The replays were bounded scratch scripts, each under 90 s.
