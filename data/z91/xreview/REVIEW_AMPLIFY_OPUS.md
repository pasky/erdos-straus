# Hostile cross-lab review (Opus) — z91 AMPLIFY R1a/R1b

Assigned range: `1292164b5..1344695da` exactly (`a5249b6fd` = R1a, §§0–4; `1344695da` = R1b, §§5–7 plus the §0 rewrite).
Files: `notes/z91/AMPLIFY.md`, `scripts/z91_amplify.py`. Reviewed through `git show` only; I did not review uncommitted work.
Dependencies consulted: `notes/z78/WILD_ES.md` §6 (Lemma E rows I1–I4), `AMPLIFY_EXCEPTION.md` §2 (Thm 2.2),
`notes/z89/OBSTRUCT.md` §9, and ET Prop. 1.7, which is quoted as elsewhere in the repo (I did not re-read the source).

**Bottom line.** I found no mathematical error. All identities, the prime-pair theorem (§3), the reciprocal implication (§5),
the mixed-split lemma (§6) and the packet theorem with its control (§7) check out as scoped. The note does not claim ES or
any propagation to a full smaller exception, and triage **NULL / STATUS delta none** is correct. There is one **required
attribution/framing fix** for §5 (R1 below). Nothing here should go into STATUS or FRONTIER beyond a WAVES line.
ES remains open.

## 1. Replays (all bounded, scratch in /tmp, each < 30 s, `ulimit -v` ≤ 2 GB)

| # | what | result |
|---|---|---|
| 1 | committed `scripts/z91_amplify.py` (6.8 s, 40 MB) | the forward line, the old-chart residues `4 10 432 2720` and the §4 table (rows 4,11,11,6,13,20,20,98,35,53; links all 0) are reproduced exactly |
| 2 | sympy symbolic check of the §1 and §3 identities, with free a,c,d,e, b=ce−a, q=(4dab−1)/e: `tu=q²+4D`, `te=4a²d+1`, `N=qH+tuJ`, both cofactor formulas for an **arbitrary** common divisor G, the product `tu(h²+2qhj+tuj²)`, `(4ACd−n)G=4dA²+1`, §3's `H=e·h`, `J=e·j`, `p=q+4dc(btK+uAL)`, `4dAB=pe+1`, both norm quotients, `4c²de=t+u+2q` | all hold identically |
| 3 | **positive control for the §4 reverse engine.** I lifted small donors forward (q<200, 1≤r,s<40) to primes p<60000, then ran `reverse(p)` | the link is recovered at 109, 157, 181, 197, 229, 269 (at 181 in swapped arm order). The zero rows in §4 are therefore not an engine artefact |
| 4 | `reverse(p)` for all primes p≡1 (4) below 4000 | links occur at 124/208 primes ≢1 (24) but at only 6/51 non-Mordell primes ≡1 (24) (1657, 1753, 2113, 2713, 3433, 3793), and at **0/10** Mordell-class primes. So the §4 nulls are typical in hard classes at this height, not a property of the chosen panel |
| 5 | §3: an independent check of q₀, p₀ and the gcd conditions, then a **second family member** (c=4+11M, q prime with 20 digits, K=5+Mu, L=84+117M, p prime with 144 digits by sympy BPSW) | `gcd(P,4dcuA)=1`, `p≡p₀ mod M`, p≡1 (840), the triple is exact, and every row I1a/I1b/I2a/I2b/I3a/I3b/I4 with the fixed old data fails. At p₀, I1 at level 4ad with **any** f dividing 4a²d+1, and I4 with any e′ dividing a+b, also fail |
| 6 | §2 screen "(d/p)=−1 for Type I at prime p": all 7356 rows at primes p≡1 (4) below 3000 | 0 violations |
| 7 | §5 implication by brute force: 12 primes p≡1 (8) ≤ 281, all q<3p, all slots x\|N with 4x>q (7696 slots), every split δ\|(qx)², δ≡−qx (k) | the asserts hold: v>0, `4xv=pk+1`, `qv≡1 (k)`, `gcd(k,qx)=1`, `UV\|qx`. **Every** nonmixed split (670) maps, through the stated U′,V′, to an exact solution of 4/p. 195 successful slots were mixed only. The §6 example at 193/105 is replayed |
| 8 | §6, sanity only: D=6, c=.3, q a product of two primes >2400, slots d\|6 (11158 slots); then q odd composite 101–599 without roughness | no mixed successes at all under the hypotheses, so the test is vacuous. Without roughness: 530 mixed-success slots, 0 tuple repeats across d, at most 3 per packet. The proof below is what carries §6 |

## 2. Per-result audit

**§1 forward step (correct).** H is integral because t≡u≡−q (c). `N=qH+tuJ` holds. For any common divisor G, `TG=4dA²+1>0`, so
the parenthetical quantities are positive. n>q when r+s>0, even when j is not integral, because `tuJ/G>0`. The "Gap" paragraph
states correctly that hitting a prescribed p is a divisor event on data of p (B2). The remark in §4 on the canonical G is
also sound. Since c\|C, e divides H; since e\|N, e also divides tuJ. So G is e or pe, and G=pe would need p\|C/c, but C<p.
The reverse engine therefore compares correctly with `(pp,rr)==(p,out)`.

**§3 prime pairs (PROVED rel. Dirichlet; correct as scoped).**
* Varying c≡4 (M) with a,d,e,t fixed preserves `4dab=qe+1`, because te=4a²d+1 is fixed. Moreover q≡q₀ (748M) and
  `gcd(q₀,748M)=1`.
* `gcd(P,4dcuA)=1`:
  * mod 4dc we have P≡q, with q prime above 4, d and c;
  * `Pe+1=4dbA` handles A;
  * `P=q(1+tK)+tuK`, `(q,u)=1` and `1+tK≡2356 (u)` with u≡u₀ (2356) handle u.
* Since p≡p₀ (M), the Dirichlet modulus `4dcuA·M` is reduced.
* Old charts: 13\|b and 13495\|u follow from b≡b₀, u≡u₀ (M). I1/I4 need 4ad, 4bd or 4ab to divide p−q, which is blocked
  mod 17 or mod 13. I2/I3 need t or u to divide p−q or p²−q², which is blocked by the residues 432 and 2720 (both roots).
* Small strengthening (optional): p≡q (44) and p≡p₀ (17), so p≡p₀ (748) on the whole family. Hence I1 at the old level 4ad
  fails for **every** f dividing 4a²d+1, not only f=t (replay 5).
* The theorem is weak in content, and the note says so. It is a Dirichlet existence statement for an affine sublattice
  (A≡a mod t, B≡b mod u, same d, c\|C) of p's own Type I parameter space. It does not deliver ES transport.

**§4 (EVIDENCE; correct, now with controls).**
* The restrictions are logically sound: t<A and u<B because r,s≥1, so `q²<tu<AB`; also c\|C and d is shared.
* The donor scope is only prime q≡1 (4), with min(r,s)≥1 and canonical G. Composite donors and q≡3 (4) are not tested,
  although the identity does not need either restriction. This is already implicit in the text.
* Suggested addition (optional): the positive controls and the class statistics of replays 3–4.

**§5 reciprocal implication (correct; attribution required).** I checked every step:
* v>0, `4xv=pk+1`, `qv≡1 (k)`;
* the residual is reduced, because (x,q)\|gcd(N,q)=1 and q is odd;
* the U,V criterion and its converse;
* in the f=q case the side without q absorbs v. U′,V′ need not be coprime, but that is harmless: any U′V′\|xv with
  k\|U′+V′ yields a split, and the construction does not need coprimality.

Replay 7 confirms the steps. **However**, the nonmixed cases are exactly the ET-normalised witnesses of q:
* (f,g)=(1,1) is Type II at q;
* f=q is Type I at q.

In both cases the implication is a special case of elementary witness transports with weaker hypotheses:
* **Type II at q**, x=abd: 4x\|pq−1 implies 4ab\|pq−1. This is the switched transport of `AMPLIFY_EXCEPTION.md` Thm 2.2.
* **Type I at q**, x=acd, f=4acd−q: 4x\|pq−1 implies 4ad\|pq−1. Since ef=4a²d+1≡1 (4ad), this forces p≡−e (4ad), so row
  I1 fires at p with data (a,d,e), and the e and f labels are exchanged. I verified this on 52051 (q,p) pairs with exact
  triples.

So "failure at p rules out every such slot" is the contrapositive of a known transport. Thm 2.2(a) ("exceptional primes
are isolated vertices") and 2.2(b) (such laws are tautologies E⊆E) already state the general principle. The genuinely new
content of R1b is §6 (mixed escapes cannot repeat on a rough packet) and the §7 supply/control count. Note that the I1
e↔f switch is Type I→Type I with modulus 4ad, which is not literally among Thm 2.2's H=4ab transports. As far as I can see
it is unrecorded but elementary.

**§6 mixed-split lemma (PROVED, elementary; correct).** I checked the proof line by line:
* The allocation A=gcd(U,t), α=U_x/A gives AB\|t and αβ\|d in general (W/gcd(W,t) divides d).
* L≤2DAf/(cp).
* For f=1 the positive quantity `4(t/A)dL−α=(Lq+Bβg)/A` is <8D²/c, which a prime of q cannot divide.
* Lβ′ and L′β are both <A·2D²f/(cp)<A/10, because f≤q/ℓ_min<cp/(20D²). Hence they are equal.
* The subtraction gives Af(αβ′−α′β)=4tΛ(d−d′). The primes of f exceed 4, β′ and \|d−d′\|, and (q,t)=1, so f\|L.
  Then f divides both U and V, a contradiction.

The bound τ₃(t)τ₃(q) on successful mixed slots is therefore unconditional; failure of p only removes the nonmixed ones. The
193/105 example is correct (the 1496 check uses the δ\|m² criterion, which is the right test).

**§7 packet theorem (PROVED rel. PNT, Weil/Estermann, twisted Weil, fundamental lemma, ET Prop 1.7; correct).**
* Exact interval checks:
  * x∈[.2p,.20301p) and q∈[.48p,.48321p], so x lies strictly inside (.4q,.45q);
  * 4x−q≥.3167p>.30p;
  * u=wD/d∈(.594p,.601p], so v=p−u is the actual reciprocal;
  * (x/p)=(t/p)(d/p)=−1.
* §6 applies: tD\|N=Dtw, t<p, gcd(t,d)=1 since t is p^ε-rough, and 20D²/c<p^ε. Also τ₃≤3^{Ω}≤3^{1/ε} for each of t and q.
* Supply:
  * g(l)=(2l−1)/l² =1−(1−1/l)² for l∤4D and 1/l otherwise;
  * the factorisation m=ab is unique;
  * the character factor is ½;
  * the completion error (twisted Kloosterman at p, Estermann at b, joint zero frequency killed by the twist) gives
    O((pb)^{1/2+o(1)}), and summed over m≤p^{.1} this is ≤p^{.65+o(1)};
  * the 2-dimensional fundamental lemma applies with s=.1/ε;
  * ≫p^{1−ε/4−o(1)} pairs survive, giving ≥p^{.98} distinct q after dividing by τ(N).

  I accept this as a standard argument. It is compressed, but I found no gap.
* Control:
  * Each nonmixed success yields an ET Type I triple of p. Its other denominators are not divisible by p, since otherwise
    4=sum of three unit fractions ≤3.
  * The triple determines k, and x\|Y_k gives ≤p^{o(1)} choices of q.
  * Hence all but p^{3/5+o(1)} packets satisfy the conclusion unconditionally.

  The note draws the right moral: this cannot contradict any almost-all result.

**Labels and earlier results.**
* §0 is labelled `PROVED (rel. …)` + EVIDENCE with Review "none"; triage NULL is right.
* The Scope line is accurate: slot failure is not failure at q, and no full smaller exception is claimed.
* The §2 screens hold. F1 was checked empirically via (d/p)=−1 (replay 6).
* It is consistent with `OBSTRUCT.md` §9, where W is a coupled input with "no presumption" of lift; §5 adds an actual lift
  only in the transport-covered nonmixed cases.
* No claimed ES proof or disproof; nothing to escalate.

## 3. Required vs optional changes

* **R1 (required, attribution/framing).** §5 and §0 must state that the nonmixed implication is the contrapositive of
  elementary witness transports:
  * `AMPLIFY_EXCEPTION.md` Thm 2.2 switched transport (4ab\|pq−1) for Type II at q;
  * the I1 e↔f switch (4ad\|pq−1) for Type I at q.

  The note should also cite Thm 2.2(a,b). The WAVES line should credit novelty to §6/§7, not to "propagation of failure".
* O1 (optional): add the §3 strengthening (I1 at the old level fails for every f; p≡p₀ mod 748 on the family).
* O2 (optional): in §4, add the positive-control and class statistics (replays 3–4) and state the donor scope explicitly
  (prime q≡1 (4) only, r,s≥1).
* O3 (optional): in §7, name the Kloosterman/Salié bounds used at b versus at p, and say explicitly that ε also fixes the
  constant 3^{2/ε}.

## 4. Verdict per result

| result | verdict | promotion |
|---|---|---|
| §1 identities | correct | none (NULL) |
| §3 prime pairs | PROVED rel. Dirichlet, as scoped (fixed old chart data; also every f at level 4ad) | none, WAVES line only |
| §4 reverse test | EVIDENCE, replayed and controlled | none |
| §5 reciprocal implication | correct; a special case of known/elementary transports (R1) | none |
| §6 mixed-split lemma | PROVED, elementary | none (METHOD-level, at most one FRONTIER §6 line if the orchestrator wants it) |
| §7 packet theorem + control | PROVED rel. stated standard inputs; self-neutralising by the ET control | none |

**Not checked:**
* I did not re-derive the fundamental-lemma constants or the Estermann/twisted-Weil normalisations in detail.
* I did not re-read ET Prop 1.7 in the source.
* I did not check `Z59_CONV2` §4, `Z74_ONE_SLOT`, `NONCONG_LIFTS`, `GEOM_LATTICE` §2 or `Z62_INVERSEF` Thm 3.2 / Lemma 3.3
  beyond their use as cited. F1 was checked only numerically.
* I ran no reverse search above 4000 except the note's own panel.
* §6 was not tested non-vacuously under its hypotheses.
