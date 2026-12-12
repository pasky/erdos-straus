# Hostile cross-lab review (Opus) — z87 SIBLINGS R2a supplement

**Assigned range:** `91f4b84de..8d0ddf867`, a single commit `8d0ddf867` ("pay negative defects through duplicate pivots
and certify terminal CRT paths"). I read it with `git show`/`git diff` only; my worktree is unchanged except for this file.
The scripts ran from a scoped `git archive 8d0ddf867` export in `/tmp/rv2`. That export holds the z87 scripts, the z86/z85
engines they import, and `data/z84/egypt_descent`, `data/z58/screens`.
**Rules:** `campaign-z86/REVIEW.md`. The R1 report is `REVIEW_SIBLINGS_OPUS.md`.

**Changes reviewed:**
* SIBLINGS §§6–8 are new.
* `z87_siblings.py` was refactored: `check()` is split into `progression()` + `check()`, with no change to the asserted
  content.
* `z87_siblings_test.py` gains a "strict repair" block.
* `z87_siblings_repair.py` and `z87_siblings_symbolic.py` are new.
* §§0–5 are unchanged, so the R1 verdicts stand.

**Verdict:**
* §6 (negative payment, second joint contraction, automatic case, multiplier on §2): **ACCEPT, PROVED (elementary)**.
* §7 (borrowing convention, strict repair at both explicit primes, two CRT routes): **ACCEPT, CERTIFIED** at the explicit
  primes. On the §3 progression, **PROVED (elementary implication)** for all sufficiently large primes.
* §7 replant: **ACCEPT, CONDITIONAL on H** for the "only primitive residue is negative" statement.
* §8 (two routes beating the replant): **ACCEPT, PROVED (elementary implication)**.

I found no mathematical errors. There is one **required (non-mathematical) fix before export**: the §0 block (R1 below).
Everything else is optional.

## 1. §6 — paying a negative defect (checked by hand)
* **Legality.** At negative y, a positive pivot a with negative f gives χ(z)=−1 for z=af. For a negative λ|y, the pivot y/λ
  has character (−)(−)(−)=−1, so it is legal. The rank ⌊λ(at−1)/(af)⌋+1 ≤ ⌈λt/f⌉ is the ESCAPE §7 bound with r=λ.
  Positive f with r=1 gives ⌈t/f⌉.
* **Principal packet row.** V=1+qk negative forces k≥2: k=0 is a word, and for k=1, 1+q is even with all prime factors
  below q, hence positive. Then ⌈qt/(1+qk)⌉ ≤ ⌈t/2⌉. The note's phrase "gives at most a half step" means that the rank at
  least halves (O1).
* **Inactive r with λ=q.** q·t_r/f_r ≤ qrT/(hf_r) + q/f_r ≤ T/2 + q/f_r when hf_r ≥ 2qr. This is below T for large T,
  since f_r ≥ q+r.
* **Second joint contraction.** Write w=BF; then p+w=y(Bt_B−1), so the pivot c|y is legal at w.
  * *vF ≥ y.* g/F ≤ v/c, giving rank ≤ ⌈(v/c)t_B⌉.
  * *vF < y.* The b-defect equals vF exactly (it lies in [1,y) and is ≡ vF), is negative, and b·vF = BF. F ≥ q because F is
    negative, giving ≤ ⌈(g/(vq))t_b⌉.
  * *Positive F.* Pivot y gives ⌈t_B/F⌉.

  The contraction is relative to the rank of the row actually used, which is below the cap when that row is active. That
  is all the note claims. The hypothesis "e.g. By<p/2" only serves w ≤ By < p (O2).
* **Automatic case (p>8q⁶).**
  * c and g are odd and Y is odd, so 2Y | p+z. B=2h, b=2 and v=h satisfy v<c and vq=Y>g.
  * The main-term gap is p(2g−Y)/(2zY) ≥ p/(2q⁵) > 4, which beats the floor terms 1/c and 1/2.
  * Bz=2hcg < 2q⁴ gives ranks > 4q². Both ratios are ≤ 1−1/q², so the drop is strict, and By < p/2.
  * The Y-row is active because r<h, so no loans are needed. Correct.
* **Multiplier 6 on §2.** z=509·25693=13077737 ≡ 5 (6), p ≡ 1 (6) and Y | p+z give 438 | p+z. Also 6g > Y, v=73 < 509,
  73·1117 > g, and the ratios are 73/509 and 25693/81541 < 0.316. This applies to every large realization; no new
  primality is needed. Correct.

## 2. §7 — borrowing convention and strict repair at the explicit primes
* **The convention is a new rule**, not the ESCAPE §7 rule. Under it, each non-loan row must beat the running *record*,
  which is stricter than beating the parent row. Faces are unranked, as in ESCAPE. The erratum and §1B (both about the
  unamended rule) are unaffected.
* **Independent check at both explicit primes** (`/tmp/rv2/indep2.py`: true primes, Euler criterion, my own row
  arithmetic). At 1261 the row a=82 has t=1472089860820 < T and f=389, a negative prime. It is paid in full to 31898,
  which is negative.
  * **152217035788476481:** a=27 (t=176740485052 < cap) has defect 21719 and d=37 positive, reaching 999 ≡ 3 (4). The
    dual face gives an explicit completion, verified with `Fraction` (2 divisor hits).
  * **101704449252224641:** (2551,13) and then (86692,11) reach 953612, where a=1066518147 has f=1 and t=100 < cap.
    Then p = t·a·y − a − y.

  Both routes use K=0 and d>1, as stated. The lane `z87_siblings_test.py` replay is green (19 s), including the new
  "strict repair" asserts.

## 3. §7/§8 — CRT routes (independent bookkeeping)
**Method.** I reconstructed the representatives p from the lane's `progression()` and `variant()`, then independently
asserted the key residue properties:
* p ≡ 1 (24);
* (p/ℓ)=+1 for every odd prime ℓ<q, and (p/q)=−1;
* in the variant, all G and F primes are negative.

For signs I used **my own** χ(x)=∏(p mod ℓ/ℓ)^{v_ℓ(x)}, which is the value any prime p in the class takes by reciprocity
(p≡1 (8)), instead of the lane's list-based `negative()`. Ranks were compared by actual t at the ~1660-bit
representative, and loans counted against the running best rank. Every terminal face got an explicit completion,
verified by `Fraction`.

**Result.** All four routes check:

| route | end state | terminal | loans K | d=1 used? |
|---|---|---|---|---|
| §7a | y=2135 | window, d=3351 | 1 | yes |
| §7b | y=5615 | window, d=p | 2 | no (d>1) |
| §8a | y=34463 | dual, D=485506128 | 1 | no (d>1) |
| §8b | y=2135 | window, d=3351 | 1 | no (d>1) |

These match the note. The products a·y along each route are distinct, so for large p "record in a·y" means "record
rank", as the note says.

**Residue stability (why the representatives speak for the whole progression).** Every a·y divides the modulus that
the lane passes in, so each defect and each sign depends only on p mod a·y.
* **Window faces.** The lane asserts 4·y·d | M. The completion's third denominator needs gcd(d,A)=1. The script does not
  assert this, but it holds as a p-independent fact here (3351 vs 2135, and p vs 5615) (O3).
* **Dual face.** D ≡ −x (mod y) holds for *every* p, because 4D+1 = 56351·y and 4x = py+1. D | x² depends only on p mod
  the primes of D (2⁴, 3, 17, 31, 1129), all of which lie in the passed modulus.

**Dependency claims, checked by factoring every a·y and terminal modulus:**
* §7a uses p mod 5, 7, 61 at the terminal and not 1123. §7b uses 1123.
* §8a uses the residues mod 31177 (which encodes the plant F₀=1151 through p ≡ −hD₀F₀ mod 31177), 1151 and 1129. It does
  not use 61, 1123, 1787 or 8243.
* §8b uses 53617 (which encodes F₃=8243) and 8243 only, and not 1151, 1129, 1787 or 1123.

So the "at least two second-prime residues" statement in §8 holds, with dependence through both the plant relations at
G and the residues at F (O4). The lane `z87_siblings_symbolic.py` rediscovers exactly the two §8 paths in about 1 s. As
the note says, it is used for discovery only.

**Status of the implications.** The §§7–8 route statements need only p prime in the stated progression and p large.
Primes in those classes exist by Dirichlet, so the implications are non-vacuous without any conjecture. The note does
not state this; it is optional to add (O5). The note correctly limits the claim to "this progression" and makes no claim
for other CRT choices.

## 4. §7 replant (CONDITIONAL on H)
I checked the `variant()` asserts and my own independent residue checks.
* **Forms.** There are 14 forms in all, and the four new slopes (p+z)/(qB) are integral. Each divided form is a unit
  modulo every prime of M, all primes ≤ q are included, and the total degree is 15 < 1117. The modulus has 1723 bits.
* **Signs.** P_z is positive, because χ(p+z)=χ(z)=−1, χ(q)=−1 and χ(B)=+1. Hence the positive pivots at z are b|B and
  b·P_z.
* **Bounded active pivots** (b·z > max(qR, Yc)), with defect exactly (B/b)F and no wrap, as asserted:

  | z | bounded active b |
  |---|---|
  | 31177 | 73, 146, 511, 1022 |
  | 112718 | 73, 219 |
  | 13077737 | all b|1314 except 1, 2, 3 |
  | 54582106 | 73 |

* **Unbounded pivots.** There is no word at any of them, because qB/b ≢ −1 (mod z).
* **Third-row repair.** B=1314, b=6, v=219 gives 219·1787 < z and ratio 25693/244623 < 0.106. Correct, and this step
  does not need P_z prime.

The note correctly says that this is *not* an all-path trap: unbounded pivots, new divisor states and negative payments
remain.

## 5. Required and optional
* **R1 (required before export, non-mathematical).** §0 still describes R1 only. Add §§6–8:
  * the elementary negative-payment and joint-contraction lemmas;
  * that under negative full payment plus K-loans the §1B and §2 traps are escaped (explicitly at both primes; on the §3
    and variant progressions for all large primes, as elementary implications);
  * that the replant is CONDITIONAL on H.

  Also scope that §1B/§2 are traps *for the unamended ESCAPE rule* only.
* **O1.** §6: "gives at most a half step" should read "at least halves the rank".
* **O2.** §6 lemma: replace "e.g. By<p/2" with the hypothesis actually used (BF ≤ By < p and t ≥ 2).
* **O3.** `z87_siblings_repair.py`: assert gcd(face_divisor, y)=1 for window faces, or construct the completion
  explicitly. For the dual branch, assert 4D+1 ≡ 0 (mod y), or 4y | M, so that the residue independence is visible.
* **O4.** §8: say explicitly that the dependence on F₀ and F₃ runs through p mod 31177 and p mod 53617 (the plant
  relations), and that 1129 enters through the dual divisor D.
* **O5.** §§7–8: mention Dirichlet, which shows the progression statements apply to infinitely many primes
  unconditionally.

## 6. Not checked
* The construction details of the lane CRT (`progression`/`variant`). I used their output representatives but
  re-verified all the properties the routes need.
* Schinzel H itself.
* The R1 controls (unchanged).
* Any rule outside the stated borrowing convention, for example loans that exceed K.
* Priority outside the repository.
* Lean (none claimed).

**Independent coverage:** the §6 algebra by hand; strict repair at both explicit primes; all four CRT routes, with my
own sign, rank and loan logic and `Fraction` completions; route dependencies; the replant pivot structure. **Lane
replays:** `repair`, `symbolic`, `test`.
