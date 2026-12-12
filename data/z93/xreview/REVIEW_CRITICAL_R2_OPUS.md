# REVIEW_CRITICAL_R2_OPUS: hostile audit of `notes/z93/CRITICAL.md`, `e0d6f1e88..74c586aa4` (R1 correction and §§11–12)

**Range:** exactly two commits.
* `6894f5fe6`: the R1 correction and the R1c optional items.
* `74c586aa4`: §§11–12 and the §0 updates.

I read the range only through `git diff`.

**Reviewer:** Claude Opus. The author is GPT (Astra), so this is a cross-lab review. I used no other review as input.

## Verdict

* **Correct as scoped. No required fixes.**
* The R1 correction is right.
* §11's empty-region argument and its moving ES triple are correct.
* §12's separation theorem is PROVED relative to Dirichlet and Siegel–Walfisz, with the stated quantifiers. I checked
  every constant and hypothesis.
* The examples replay exactly, and the theorem family itself produced actual primes with both tests missing.
* There is no overclaim. The scope says "ES only for the indicated subfamilies".
* Triage METHOD-CX, STATUS delta none: agreed. There is no CLAIMED item and no ALERT.

## 1. The R1 correction and the R1c optional items

* **Display.** The display now reads `k′=t+jd′=t(1+jd)−jw`, with a properly marked `> **Correction (R1c Opus R1):**`
  and my counterexample (`k′=5`, not 3).
* **The w≥1 step** is now proved: if `w≤0` then `k′≥1+jd≥k` ✔ (`t≥1`, `−jw≥0`, `k=1+jd+bw`).
* **Optional items.**
  * O1: EXTRACT is "there stated at p≡1 mod24". ✔
  * O2: `z=5989=53·113`. ✔
  * O3: the §0 Label now says "CERTIFIED (§10 example, exact integer checks by two engines)". ✔
  * O4: χ(t)=+1 is automatic in transfer 1. ✔

## 2. §11: the empty region and the moving triple

**Setup.** `p=(dH−1)V−2H` is the same as `p+4h=FV` with `H=2h`. ✔

**Both §10 rows are empty for `V=H+r`, `1<r<H−1`.** I checked this by hand.
* **F row.**
  * `D≥(3+F)/2≥(3H+2)/2`, and `t≤V+l` gives `l(D−1)≤r−1<H`, so `l=0`.
  * Then `1+(2j+1)H≤H+r<2H` forces `j=0` and `t=H+1`. But `H+1<V<2(H+1)`, so `t∤V`.
* **M row.**
  * `D≥(3V+1)/2` with `D−1>H`, so `l=0` and `j=0`.
  * Then `t=(V+1)/2∈(H/2,H)`, so `t∤H`. ✔

**The moving triple.**
* `p+r = dHV−3H = H(M−1)`.
* V is odd (FV is odd), so r is odd and `M−1=dV−3` is even.
* `X=h(M−1)/2` and `4X−p=r`.
* If `h=ar−1`, then `1/(apX/h)+1/(apX) = (h+1)/(apX) = r/(pX)`, and both denominators are integral. ✔
* The word: `p=[r,a,2(M−1)]` (continuant `2ar(M−1)−r−2(M−1)`). Here `4|a`, since `h≡3 (4)` and r is odd. ✔
* "Works without primality or the mod-8 condition" is a correct statement about the integer identity.
* **Replay:** 2000 random `(a≡0 (4), r odd, d odd)` instances. `n+r=H(M−1)`, `dn+2=FM`, `4X−n=r` and the exact ES sum
  all held, with 0 failures.

**The p=96769 claim.**
* p, `V=5693` and `M=17077` are prime (trial division), `χ(17)=−1` and `k(17,3)=2`.
* An exhaustive search of both rows finds exactly one division: F row, `j=1`, `l=5`, `t=154`, with `χ(154)=−1`, as
  stated.
* The M row is impossible since `t≥2847>6+l`.
* Optional: the phrase "the following direct positive range" is unclear. It should say "the region V=H+r below".

## 3. §12: the theorem, its constants and hypotheses

**Parameters** (J=840B, a a multiple of J, `r≡7 (8)`, `r≡3` modulo the odd part of J, `V=(2a+1)r−2` prime).
* V is odd. `V≡1` at the odd primes of J, and `V≡−2 (mod 2a+1)`. So the class is reduced, and Dirichlet gives prime V
  with r arbitrarily large. ✔
* `h=ar−1≡3 (4)` and `V=H+r`.
* `gcd(H,V)=gcd(r,2)=1`.
* `H≡6 (mod 8)`, since `a≡0 (8)` gives `2ar≡0 (16)`.
* `V≡r−2≡5 (8)`. ✔

**The progression.**
* `gcd(S,HV)=1`, since `gcd(2H+V,H)=gcd(V,H)` and `gcd(2H+V,V)=gcd(2H,V)`.
* `gcd(HV,J)=2`: `H≡−2` and `V≡1` at the odd primes of J.
* `1+S` is even, so `p≡−S (mod HV)` and `p≡1 (mod J)` are compatible. Together they give a single reduced class modulo
  `lcm(HV,J)=HVJ/2`. ✔
* p≡1 (8) forces `30d≡18 (8)`, i.e. `d≡3 (4)`. ✔
* `F=dH−1≡1 (4)`, `pd+2=FM` (charge 2) and `χ(F)=(−1/h)=−1`, by the k=2 analysis. ✔
* `q≥3`, since `χ(2)=+1`.

**Siegel–Walfisz.**
* With `x=exp(H^{1/4})` the modulus is `≤JH²≍(log x)^8`, so the uniform range applies, giving `≫_J x/(HV log x)` primes
  in `[x,2x]`.
* Each prime gives a distinct `d≍D=x/(HV)`, which grows faster than any power of H. ✔
* Plain fixed-modulus Dirichlet would not suffice. The exception density below is about `(log x)/H`, so H must grow
  like a power of `log x`. Siegel–Walfisz is the right input. Its ineffectivity is harmless for an infinitude statement.

**Second test** (`f|dp+2`, `f≡−1 (mod 8d)`).
* `f=Ad−1` with `8|A`, and the complement is `Cd−2` with `C≥1`.
* Using `Ad−1≥Ad/2` and `Cd−2≥Cd/3`, we get `AC≤6(p+1)/d≪HV`. So `|2A+C−S|≪HV`, which is `<d`.
* Hence `AC=HV` and `2A+C=S`. That makes `{2A,C}` the roots of `z²−Sz+2HV`, namely `{2H,V}`. So `A∈{H,V/2}`, which
  is impossible since `H≡6 (8)` and V is odd. ✔

**First test** (`f|FV`, `f≡−1 (mod 4h)`).
* V is prime, so `f=tu` with `t∈{1,V}` and `u|F`. This also covers `V|F`.
* Modulo H: `u≡−1/t` and `w=F/u≡t`.
* The small factor is in each case `≫_a H`:
  * `u≡−1 (H)` gives `u≥H−1`;
  * at `t=V`, `u≡−a (mod h)`, since `aV≡ar=h+1`. So `u≥h−a`, a progression with spacing h rather than H. This is
    harmless; optional: say so;
  * `w≡V≡r (H)` gives `w≥r=(H+2)/(2a)≫_a H`. **This is where a fixed before r matters.**
  * `w≡1 (H)` gives `w≥H+1`. The case `w=1` (`f=F`) is excluded because `F≡H−1 (mod 2H)` for odd d. ✔
* A small factor `b≤√F≍√(DH)` that divides `dH−1` fixes `d mod b`.
* The total over the four progressions is `O_a(D log x/H+√(D/H)+1)`. With `log x=H^{1/4}`, this is `o(D/log x)`
  because `(log x)²=√H=o(H)`. ✔ So most of the prime supply survives.
* I also checked the converse direction: when `r|F`, the first test **does** hit. Then `f=VF/r` is `≡−1 (mod 4h)`:
  * modulo h it is `r·(−1)/r`;
  * modulo 4 it is `1·1·3^{−1}`.

  So that case must indeed be excluded, and it is excluded because `r≫_a H`, which makes its density `1/r=o(1/log x)`.

**Quantifiers.** a is fixed first, then r (with V prime), then x and d. The letters `r`, `a` and `2(M−1)` are all large,
and both §10 rows are empty by §11. ✔

**Screen.** `p≡1 (mod J)` is a square class modulo every divisor of J. So no preassigned ET progression with modulus
dividing J contains these p. The note states correctly that this does not cover progressions chosen afterwards.

## 4. Independent exact cases

**`p=9047761`** (`a=12`, `r=71`, `d=3`).
* p is prime and `≡121 (mod 840)`.
* `p=FV−2H` with `F=5105`, `V=1773` and `M=5317`.
* `χ(F)=−1`, charge 2, and `h=851≡3 (4)`.
* Neither divisor test has any hit (full divisor lists).
* `X=2261958` with `4X−p=71`. The exact ES sum and the word identity both hold.
* Note that `V=1773=3²·197` is **not** prime, and `a=12` is not a multiple of 840. So this example is outside the
  theorem's family. It is a valid stand-alone instance, and the note does not claim it is in the family. Optional:
  say so.

**Theorem-family primes** (my construction).
* `J=a=840`. The first r in the right classes with V prime is `r=2103`, giving `V=3535141` and `H=3533038`.
* Checked: `gcd(H,V)=1`, `V≡5`, `H≡6 (8)`, `gcd(HV,J)=2` and `gcd(S,HV)=1`.
* Over `d<4000` the progression contains 5 primes `p≡1 (840)`. At all five:
  * `d≡3 (4)`, `F≡1 (4)`, `χ(F)=−1` and charge 2;
  * the exact ES triple holds;
  * **both** unrestricted divisor tests miss (full factorisations).
* This happens even though d is far below the theorem's asymptotic regime.

## 5. Items

**Required:** none.

**Optional:**
* Clarify "the following direct positive range" in §11.
* State that the `u≡−a (mod h)` progression has spacing h.
* Say that the 9047761 example lies outside the §12 family, since V is composite and a=12.
* Name Siegel–Walfisz's ineffectivity in the Label. This is harmless for infinitude.

## 6. Not checked

* Effective constants.
* Larger d ranges for the family.
* Whether the §11 subfamily can be reached from a general charge-two input; the note does not claim it can.

Replays were bounded scratch scripts, each under 90 s.
