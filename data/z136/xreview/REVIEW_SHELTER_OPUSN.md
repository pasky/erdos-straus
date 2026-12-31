# REVIEW_SHELTER_OPUSN — hostile Opus review of SHELTER §10 (at `c9cee4655`, plus the additions at `a66874307`)

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern labels and wording; I found no mathematical error. Triage: **BARRIER-SCOPED** (agreed), i.e. a FRONTIER §6 line or an extension of B2, with no STATUS delta. **No CLAIMED proof.** Nothing here pays a label, and nothing says anything about ES at a prescribed prime.

## Coverage (exact)
Checked by hand, line by line:
* §10 at `c9cee4655`: the Theorem, Setup, Size race, Exposing the largest prime (the replacement, Bonferroni truncation and GRH error budget), and Ranks.
* The three paragraphs added at `a66874307` ("A sharp generation statement", the lower/upper argument, "Generation versus payment") and the reworded opening.
* The proposed FRONTIER B2 sentence and the final export sentence.

For §3's application I also read §1's definition (1) and §3's setup, plus the face definitions in ODD.md and BRANCH.md, to confirm the first slots and heights.

Assumed without re-audit, as instructed: §§1–9, including (4), (S), the §3 count `≪_ε H^ε`, and BP itself.

Not checked: the implied constants in the GRH estimates, the FRONTIER/STATUS/WAVES edits in `fe0055107..c9cee4655` other than the B2 sentence, and all other notes in that range.

Replay (uv, `ulimit -v 2e6`, timeout 45 s, mktemp scratch, about 1 s): I tested the parity rule for **composite** R, i.e. the Jacobi symbol `(q/R)=(p/q)` for odd primes `q|Z` with `q≠p` on X and Y, and `(q/R)=1` (including q=2) on S. I ran every `R≡3 (4)`, `R<p`, at p ∈ {101,197,1009,4001}: 7551 checks, 0 failures.

## Line-by-line

**Interface with (4).** In all three faces `(R,Z)=1`: on X `(R,p+R)=(R,p)=1` since `R≤2T≤p` and `R≠p` (by its residue mod 4); S and Y are clear. The vector target is `v(−1)`, whose parity is the Jacobi symbol `(−1/R)=−1`. The note matches `−g` at **every** prime of R, which is stronger than needed for M. This is sufficient, and it is the right target for the later generation statement. On S, `v(−1)+v(p)` has parity 0 exactly when `(p/R)=−1`, and p is an R-unit dividing `Z_S`. `g` is squarefree and divides Z because the marks are odd, distinct and differ from p. ✔

**Size race.** The four roots `0, −p, −p^{−1}, −1` mod q are distinct exactly because `q∤p(p²−1)`. Each count has mean `∑_{W<q≤Q}1/q = L−4log L+O_δ(1)`, the same for all four, so there is no drift between r₀ and the others. The cross-covariances are `−1/q²`, so their sum is bounded. The CRT moment error is `Q^j/T→0`, since `Q=T^{1/L³}`.

`ω(R)−r₀` comes from three ranges:
* primes ≤ W, contributing `log(10L)`;
* primes in `(Q,2T]`, contributing `3log L`;
* discarded primes, which are negligible.

This is `O(log L)=o(√L)`, so Markov applies.

The four limiting normals are iid, so `P(N₀ is the strict minimum)=1/4` with no ties. ✔ The uniformity of `o_δ(1)` in `T∈[p^δ,p/2]` holds by a subsequence argument. It is not stated explicitly (see F4).

**Exposure.**
* The D-smooth count is `≪T log D/log T=T/L`.
* `b²|R` costs `≪T/D`.
* `b≡3a (4)` gives exactly `R≡3 (4)`.
* The interval `b>P⁺(a)` makes b the largest prime and coprime to a.
* Primes `q|a` cannot divide any of the other three budgets.

At an eligible `q∤a` the three mark residues of b are distinct and reduced. Since `b>q`, residue 0 never occurs, so "no mark" has probability `(q−4)/(q−1)=1−3/(q−1)`. This is consistent. ✔

**GRH progression step and sign.** A j-fold prescription is one class mod `4∏q_i`, with `φ=2∏(q_i−1)`. This gives "half the log integral" times `∏1/(q_i−1)`. Twisting by `(·/p)` turns the class indicator into characters mod `4p∏q_i`, all nonprincipal. The modulus is `≤4pQ^J≤p³`, and `log²(mx)≪log²(pT)`. Since `(p/R)=(p/a)(b/p)`, a fair `(b/p)` makes `(p/R)` fair conditional on a and the marks. This is the claimed sign independence, and it is correct. ✔ (Excluding `b=p` is correct but unnecessary for the bound.)

**Error budget.**
* There are at most `2(1+6Q)^J` prescriptions with weight `2^j`, including the sign.
* `∑_{a≤2T/D}√(2T/a)≪T D^{−1/2}`.
* `Q^{J+1}=T^{O(1/L²)}` and `6^{J}=(log p)^{O(1)}`, while `D^{−1/2}=exp(−log T/(2L))` beats every power of log p, because `log T≥δ log p`.

So the total is `o(T)`. ✔

**Bonferroni.** For an exact mark set E (`|E|=i<J`), the consecutive truncations at depths `J−i−1` and `J−i` bracket the truth. Their difference is `∑_{F⊇E,|F|=J}N_incl(F)`. Summed over E this is at most `2^J∑_{|F|=J}N_incl(F)`. The same bracketing holds on the product side, and the truncated sums differ by the GRH errors, already weighted by `2^j`.

On the product side the mass is `2^J e_J(λ)≤(6L+O(log L))^J/J!≤(6e/100+o(1))^J→0`. Mass with ≥J marks is bounded by the same quantity. Hence any event in `(a, marks, sign)` transfers with total error `o(T)`, in both directions. ✔ Compatibility is handled correctly: at most one face per q.

**Ranks.** Because `e_b=1`, `(bits at a, bit at b)↔(bits at a, parity)` is a linear bijection. The parity of a mark is fixed by the face rule, so the vector is b-free.

Under the product law, the X-marks at different q are independent with probability `λ_q`. Conditioning on `|set|=r` gives distinct-conditioned iid draws with weights `∝λ/(1−λ)=1/(q−2)`. ✔

The functionals are as stated:
* On X and Y they are `(q/d)(q/p)^e`, where `(·/d)` for squarefree `d>1` is a primitive real character mod d.
* On S they are `(q/d)` with `d>1`, since the kernel's coordinates are the bits at a.

The conductor is `≤ap≤p²`. The mean is `≪(log p)²/√W/L=(log p)^{−3}/L`, which is far below `o(1/L)`. So `(1/2+o(1/L))^r` with `r≤100L` is `(1+o(1))2^{−r}`. Distinctness costs at most `r²·max π_q≪L/W`. The union over `2^{ω(R)}` functionals gives `≤2^{−L^{1/4}}(1+o(1))`. ✔

**Theorem as stated.** Assertion 1 and assertion 2 give finiteness on at least `1/8−o(1)`. The "at least" is correct, since finiteness needs only the class of −1 modulo M, not the full span. ✔

## Corollaries at `a66874307` (parent request): confirmed

1. **Sylow-2 equivalence.** Let `G=(ℤ/R)^×` with R odd. Each `(ℤ/l^e)^×` is cyclic of even order, so `G/G²≅F₂^{ω(R)}` via the Legendre symbols at the distinct primes of R. For a subgroup H, `HG²=G` ⇔ `G/H=(G/H)²` ⇔ `|G/H|` is odd ⇔ `H⊇Syl₂(G)`. Since −1 has order 2, it then lies in H. Hence some positive rational `w≡−1 (R)` is supported on the primes of Z. ✔ Full generation implies finiteness: a subset product g with `v(g)=v(−1)` is squarefree and divides Z. So the generation statement **subsumes** the earlier "finite at ≥1/8−o(1)" sentence.

2. **Exactness 1/8 (upper bound).** Full span needs at least `ω(R)` generators, so `ω(Z_i)≥ω(R)`. On S it also needs a generator with odd parity, which can only be p (the odd `q|(R+1)/4` and also 2 when `R≡7 (8)` have parity 0, confirmed by the replay), so `(p/R)=−1`.

   `ω(Z_i)−r_i` has these contributions:
   * p and 2;
   * at most `2/δ` primes `>T`, since every `Z_i≤p²`, and none beyond p on S;
   * expected `O(log L)` from primes ≤ T outside the window (one residue each for `q≠p`, so `1/q+O(1/T)`), plus negligible discarded `q|p²−1`.

   By Markov, `r_i≥ω(R)−L^{1/4}≥r₀−L^{1/4}` for all i up to `o(1)`. The limit is `1/4`, and the fair sign gives `1/8`. The non-mark part is handled in the uniform-R world, so it needs no replacement. ✔ Combined with the lower bound (assertion 2, with p adjoined on S, which gives the full space), the limit is **exactly `1/8+o_δ(1)`**. ✔

3. **Deletion robustness (≤`L^{1/5}` primes other than p per face).** Deleting non-marks is harmless. The union over deleted positions among the r draws is at most `(1+J)^{L^{1/5}}`, each deletion loses a factor 2, and the total `2^{O(L^{1/5}log L)}=2^{o(L^{1/4})}` is absorbed by the margin. Because of the union bound, adversarial and label-dependent deletion is covered. ✔ The upper bound is monotone under deletion. ✔

4. **Generation versus payment (CONDITIONAL on BP Cor 1.4 via §3).** These are the first slots:

   | face | first slot | m·X | b |
   |---|---|---|---|
   | X | `X=(p+R)/4` | `≤p` | p |
   | S | `X=p(R+1)/4` | `≤p²` | 1 |
   | Y | `X=p(pR+1)/4` | `≤p³` | 1 |

   In every case `b≡1 (4)` (b=p with p≡1 (4), or b=1), so §3's root condition holds. The dyadic clause (1) is automatic: if X is odd then `4∥a` and Z is odd, so `v₂(w)=0`; if X is even then `8|a`.

   With `H=max(4p³,p^A)`, §3 gives `≪_{A,ε}p^ε` tuples. Each label is a distinct first slot per face, so at most `p^{o(1)}` labels carry any supported `w≡−1 (R)` with `B(w)≤p^A` on any face. That count is `o(T)`, since `T≥p^δ`. ✔ On the "A=3, no face pays" remark: a two-unit split has `B(w)|Z≤p²` (cf. §5, P=1). It is correct, but it already follows from §3/§5 alone and is not a new consequence of generation. What is new is the contrast: complete group-theoretic availability of −1 on a positive proportion, together with super-polynomial minimal supported cost there. The obstruction is height, not local or group-theoretic. That is the intended §6 implication, and it is correctly scoped ("nothing against a rare paying label elsewhere"). The order of quantifiers (A fixed, then p→∞, with BP ineffective) is stated. ✔

## Required fixes
* **F1 (§0, "Supplement §10" line):** it still describes only finiteness at `≥1/8−o(1)`, labelled "PROVED rel. Dirichlet GRH". Add two things:
  * the exact `1/8+o_δ(1)` full 2-primary generation statement, with deletion robustness (PROVED rel. Dirichlet GRH);
  * the generation-versus-payment corollary, labelled **CONDITIONAL on BP Cor 1.4 (via §3), ineffective in p, A fixed first**.

  "Review owed" should cite this review. The "Generation versus payment" paragraph itself should also name the BP input as Cor 1.4, not just "BP input of §3".
* **F2 (export sentence wording):** "labels … generate" is sloppy. Suggested text: "Under Dirichlet GRH, at each large prescribed prime `p≡1 (4)` and dyad `p^δ≤T≤p/2`, `T<R≤2T`, `R≡3 (4)`, a proportion `1/8+o_δ(1)` of **all** labels R have the following property on all three faces X,S,Y simultaneously (p included in the S budget): the primes of the budget Z generate a subgroup of `(ℤ/R)^×` containing its Sylow 2-subgroup. In particular all three square-split minima are finite. Under BP Cor. 1.4 as well (ineffective), for each fixed A all but `p^{o(1)}` of these labels have no supported `w≡−1 mod R` with `B(w)≤p^A` on any face. Generation is not payment: the obstruction is height, not local. SHELTER §10." This supersedes the earlier proposed B2 "finite at ≥1/8−o(1)" sentence. Use one sentence, not both. Under FRONTIER §4 rules, rewrite B2's existing "prime labels" finiteness text rather than stacking.
* **F3 (optional, §10 generation paragraph):** say explicitly that full generation implies (4)-finiteness. That makes the old "at least 1/8" a corollary.
* **F4 (optional):** state that `o_δ(1)` is uniform in `T∈[p^δ,p/2]`. Note the symbol reuse (S face vs §1's prime set S, Y face vs the loss Y, Q here vs Q in §§7–9).

## Falsifiers considered
Each was considered and found harmless:
* square factors in R (handled by the parity weights and the generation target at all primes);
* the prime 2 in Z (parity 0 on S, irrelevant elsewhere);
* coincident mark residues (excluded by `q∤p(p²−1)`);
* `b=p` and the sign character at p;
* ties in the normal race;
* labels with `ω(a)>J` (negligible mass);
* adversarial deletion (union bound);
* the root condition and dyadic clause in §3's application.

None fails.
