# REVIEW_PRUNE_OPUS — independent hostile cross-lab review of z135 PRUNE

Reviewer: Claude (Opus, side agent z135-rprune). Author lab: Astra (GPT). Object: `39fd9aa6b:notes/z135/PRUNE.md`
(diff `f5a0ead89..39fd9aa6b` = that note only, 234 lines; **no scripts or data were committed**). Internal review only.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in the main deductions; one proof-completeness gap in §6
(a converse step quoted as covering "all even V" whose stated mechanism only works for `4|V`), one attribution/label
fix for the Vojta input, and wording fixes. No CLAIMED proof of ES; nothing claims ES. Triage BARRIER-SCOPED and
"STATUS delta: none" agreed.

## 1. Coverage

Hand-checked line by line (pen-and-paper, all algebra re-derived):
* §1: the two tests (1) as the debt-one specialization of OPPOSITE §1 (read OPPOSITE §1 (3)–(5′) and its proof); the
  reduction of row (5b) to n=1 via `4nGvh=(m+n)y²`; the triple identities for I and II; `Q=1` from `(d,v)=1` of the
  canonical coprime legs; lcm `| pxh` with `h=m` (I), `h=e≤m` (II); bound (2) via `4x≡c−V mod D`, D odd, `(p,D)=1`;
  guard (5′) at `m≤P^.19`, `|A|≪mP^.001` (`m⁵P^.002≤P^.952`).
* §2.1: both reciprocity kills (I: `b≡3 (4)`, `(r/b)=(−b/r)=1`, `(mn/b)=(−1/b)=−1`; II: `(F/m)=1` from `m≡−1 mod 4F`,
  `(−F/m)=1` from square conditioning); the T-then-truncation transfer to actual primes.
* §2.2: `s>0` (from `b≥3`), (3), `(A,n)=(s,n)=1`, `m≍nH/S`, per-label cost; the three counts (trivial `H^{1/2}S`,
  `b≤B`, `b>B` with `nV≡A−ns mod As` exactly, `(A−ns,As)≤(A,s)²`, `≪(A,s)` roots); total `S^{3/2}/√H` ⇒ α<1/3.
  Identity (4) and its no-vanishing-subsum check (`A=nV` impossible; `A=ns` ⇒ n=1, `V=bs²` impossible by 2-adic
  valuation for g=2 and squareness for g=1).
* §2.3: (5), (6) identity, nonvanishing (`Cs=−1` ⇒ V odd square), `A≍H` at small M, Pell/ideal count, `min(...)≤SH^{−1/4}`
  ⇒ α<1/4; identity (7) and its cancellation analysis; conditional costs ⇒ α<1/2.
* §2.4: both ranges of (B); the ANCHOR/FUSE size dichotomy of subproducts (≤1 neighbour ⇒ `m≤64X≤V^{.5+o(1)}`; ≥2 ⇒
  `m≥V^{1−o(1)}`, using `log P_tag≪(log log X)^{1.2+o(1)}` from ANCHOR's definitions); the prescribed-p edge count
  (in fact `C=O(1)` there, stronger than stated).
* §3: the construction and the sign capability (`−q≡4 mod t`, `−q≡65 mod 256`); the a.s. argument for r>2/η.
* §4: reduction to COMPANION §6 (9) (read COMPANION §§1, 6, 7); §4.1 small-k mass (`C(4Vj)=2C(V)C(j)` exactly since
  `(V,j)=1`, j odd), its sign kill (`Fw|x` from `Fw²|x²`); §4.2 weight w, Shiu application (checked the form against
  JUGULAR_COVER Thm J proof), (8), the dyadic comparison with `Σ L(t)/t²`, the fixed-event kill (`(−g/d)=−1` for
  `d≡−1 mod 8`).
* §5: COMPANION's first construction at `d≡−1 mod 16t²` (`F=(d+1)/16t², d′=4t², e=1`, `D|x`); condensation and the
  `R_U≥√U` pruning; first moment; same-t second moment (all three contributions and the `R≤U` absorption); distinct
  t,u (compatibility `h|u²−t²`, Shiu with Q-rough weight, `h^{−1/2+o(1)}` mean and Cauchy, tail
  `h>exp(R_U/4)`); Paley–Zygmund and the Lévy 0–1 upgrade (tests independent of coordinates ≤Q).
* §6: both constant-pruning constructions, the converse congruences, and the unit-drift construction.
* §7: F1 (n²+64 has no 3 mod 4 prime factor for odd n).

Replayed (python, one process, `ulimit -v 2000000`, `timeout 45`, scratch `mktemp -d`, script not committed per the
brief; ~170 lines, reproducible from this list), all PASS:
* §3 (r=1): 5 primes `q≡191 (256)` with a prime `p≡1 (840)` of size ~10³⁰ chosen so `q|p+64`; checked `V=64+ms`,
  `k=D−s`, `b≡3 (4)`, `4m|bp+1`, `G=x/64` integral, exact `4/p` triple. Sign capability brute-forced at q=191, 1471.
* §5: 53 instances (t≤5, `d≡−1 mod 16t²`): exact II triple and `D|x`.
* §6 constant pruning: 16 random primes ~10²³ (h=2: m=7; h=4: m=7/15 by p mod 16): `m|p+V`, `4V|p+m`, exact I triple
  with `D=h|lcm`.
* §6 unit drift: 6 random primes: `A=25`, `b≡n−1 mod 4n`, `4mn|bp+1`, exact triple.
* §2.1 kills, exhaustively on small fixed rows: Type I all coprime `(m,n,A,b)` with `m<120`, `n≤3m`, `A|m+n`, `b≥3`:
  29851 rows, **0** compatible with `p≡1 (8)` and p square mod every odd prime of mn. Type II `F,d,e<30`, `m≤5000`:
  9454 rows, **0** survivors.
* §4.1 kill: all `4|V≤20`, `V<k<V+40` with `k≡3 (4)`, `(k,V)=1`: **0** residue classes satisfying the dropped-condition
  companion row under square conditioning. Control at `V≡2 (4)`: survivors exist, e.g. `(V,k)=(2,3),(2,11),(6,11),(10,11)`
  — see Fix 1.

Not checked: OPPOSITE §1's general-y inverse and COMPANION §§6–7 internals beyond reading (both have their own
cross-lab reviews; COMPANION §7 large-k count taken as given); HU Extension S and Hu Thm 2.1/OAI26 (taken as stated
in HU §4); the analytic inputs (BT, PNT in APs, Shiu, Mertens) as theorems; any constant or onset (all ineffective);
priority. No large computation was attempted.

## 2. Required fixes

1. **§6 "Constant pruning", converse sentence** ("The companion exclusion of §4.1 already covered **all** even V").
   §4.1's sign kill writes `Vj/4=Fw²`, which needs `4|V`; for `V≡2 (4)` and `k≡3 mod 8` the Jacobi contradiction
   disappears, and the replay finds square-conditioned survivors of the dropped-condition row (e.g. V=2, k=3 holds for
   every p≡1 (840)). The conclusion survives only because COMPANION §6 *defines* the companion branch with `4|V`
   (it is stated after (9): "the companion branch is understood to include 4|V"), so for `V≡2 (4)` only the local
   tests exist. State this explicitly: "for `V≡2 mod 4` (9) has no companion branch (COMPANION §6); for `4|V` §4.1's
   CRT sum and sign kill apply verbatim (they used only `4|V`), and also with `p≡1 (16)` imposed." Also in §4.1's
   quotation of (9), add the `4|V` clause to the second bullet (harmless there since V=4gt², but it is the clause
   that §6 depends on).
2. **§0 Label and §§2.2–2.3 "Conditional improvement": attribution of the Vojta step.** "Hu's deduction as in HU §4 S"
   is inaccurate: HU §4 **Extension S** (signed, all numerators, no vanishing subsum) is the campaign's own
   elementary extension of Hu's Thm 2.2, priority not cleared, CONDITIONAL on Hu Thm 2.1 = OAI26 Thm A (K=Q, r=1,
   rational points; Lean statement replayed, proof unaudited). Write it so. Also state in §2.2/§2.3 that S is applied
   with the fixed (unreduced) denominators `nV` resp. `V` and arbitrary numerators b resp. 4F, which is what S counts.
3. **§0 Result 2 and §2.4: "FUSE subproducts".** §2.4 cites only ANCHOR §1. Say "subproducts of ANCHOR §1's tag primes
   and FUSE neighbours ([FUSE](../z133/FUSE.md) incidence at ANCHOR's scales X=(log p)^1000)", and that only the sizes
   (`P_tag=X^{o(1)}` by definition of J and the tag interval, `q≍X^{1−o(1)}`) are used, not FUSE/ANCHOR's GRH/ERH or
   tag hypotheses.
4. **§0 Result 1, "sharp series test".** Spell out the dichotomy: Σ<∞ ⇒ a positive *lower* proportion with no retention
   (retention may still occur on most primes, e.g. via small t); Σ=∞ ⇒ retention at almost every prime (CRT measure,
   transferred by finite truncation). "Sharp" is only in this a.e.-vs-not-a.e. sense.

## 3. Optional / minor

* §2.2 after (4) and §2.3 after (7): "No cancellation" covers vanishing subsums, which is what S needs. Coincident
  positive denominators (`As=AV` ⇔ s=V; `d(d+es)=deV` ⇒ `s=mV`) are excluded anyway by `|s|≤V^α`; one clause would
  pre-empt the question.
* §0 "positive proportion of hard primes": the proofs use `p≡1 (840)` only (one of the six classes). Fine, but say
  "of primes p≡1 (840)".
* §2.4 prescribed-p count: in fact `C≪M²/H=O(1)` there (M≤64X, H≍X²), not just `X^{o(1)}`.
* No replay script/data was committed. The constructions in §§3, 5, 6 are cheap to illustrate; a small
  `scripts/z135_prune_replay.py` with the checks of §1 above would make the note self-certifying.
* Review line: update to cite this file.

## 4. Debate points considered and rejected as flaws

* *Is (1) exhaustive at fixed x?* Yes at debt one: OPPOSITE §1's general inverse (with guard (5′)) gives exactly (4)
  and (5a)/(5b); (5b) at y=1 forces n=1 and becomes (5a) with legs swapped. (2) then bounds every triple with that x,
  because the canonical coprime legs force Q=1 in I.
* *Does the Type I cost sum secretly need `m≍nH/S` from below?* `A≤(m+n)/3` gives `m≥n(V−1/3)/(s+1/3)`; correct.
* *Shiu uniformity in §4.2/§5:* l<X^{1/2} on every dyad used, weights bounded at prime powers and `≪n^ε`, the sums
  `Σχ(q)/q` for `χ=(−1/·),(−2/·)` bounded uniformly in T; correct. In §5 the u-side always satisfies
  `h≤4W²<exp(R_W/4)` because `R_W≥√W`.
* *Second-moment absorption in §5:* the `h>exp(R_U/4)` tail costs `≪exp(−R_U/24)` against main `κR_U/U²`; ratio
  `≪U²exp(−√U/24)/κ→0` for U large given Q, as claimed.
* *Lévy step:* tests use only coordinates at primes >Q≥7 and the CRT coordinates are independent after the 840
  conditioning, so `P(E|𝔽_Q)≥c` a.s. with c absolute; martingale convergence gives `1_E≥c`, hence P(E)=1. Correct.
* *§3 at the critical scale:* `s/√V=2(q+8)/(q+4)∈(2,3]` for q≥4; it is a density-one supply, explicitly not
  prescribed-p, and F1 shows it vanishes at odd squares. Scope is stated correctly.

## 5. Falsifiers and scope

F1 passes (§3's family needs a 3 mod 4 factor of p+64; fixed rows of §§2, 4 die under square conditioning — replayed).
F2–F4 are stated, not tested; nothing in the note predicts a supply at 131/241 (numerator 8), composite zeros, or
409/2521/3361. All results are prime-probability statements (positive proportion / almost all) or fixed-p
upper bounds; none forces a payment at a prescribed p. Correctly scoped as BARRIER-SCOPED (affine drift and lcm
retention); suggest merging into the FRONTIER §6 line with OPPOSITE/COMPANION (same root cause: shift-retention
tests at subpower cofactors).
