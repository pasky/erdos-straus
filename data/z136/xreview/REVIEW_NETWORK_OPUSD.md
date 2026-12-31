# Hostile cross-lab review — z136 NETWORK, delta dfe5078c2..71ac5da2c (Opus, "D")

Reviewer: Claude Opus (side agent z136-rnetworkd). Author lane: Astra (GPT). Object: `notes/z136/NETWORK.md` at `71ac5da2c`;
only the delta dfe5078c2..71ac5da2c (§0 Result/Scope rewrite, §2 "Larger supplement" + `f(p)≤Y^.9` clause, §3 exposure
"once per n" and the new "Five square-root counts", §4 relocation of the h-allocation step, §4 closing "Conversely"
paragraph). The lane commit range fe0055107..71ac5da2c contains **no scripts or data** for NETWORK; no master file quotes
NETWORK (`git grep NETWORK 71ac5da2c -- '*.md'`: none outside the note).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. All new mathematical deductions check by hand and by
replay. The fixes are scope/framing: the delta's headline strengthening is vacuous-by-union-bound at typical p, and the
new Scope sentence on "matching" sampling costs omits a LENS dependency. Triage BARRIER-SCOPED and STATUS delta none: agree.

## 1. Line-by-line check of the new deductions

**(a) Exposure "just once per n" (§3).** Correct. For fixed p the set S = {fresh n>1 : ∃h within the cap, hn a hit
period} is deterministic; the purchase event "n = ∏n_i, n_i|Z_i" depends only on n and the allocation. So
P(any hit) ≤ Σ_{n∈S} P(n purchased) ≤ Σ_{n∈S} b(n)/n, independent of how many h work. This is what makes a large h
affordable. (Counting factor check: allocations J^Ω, classes J^Ω, per-draw O(LJ) ≤ J² since L = (log J)^100; total
≤ J^{4Ω} ≤ b(n). OK.)

**(b) Five square-root counts.** Verified each branch by hand (ET Type II: x=abd, y=acdp, z=bcdp, 4abd=p+e, ce=a+b,
f=4acd−1; Type I: x=abdp, y=acd, z=bcd, 4abd=pe+1, f=4acd−p):
* II1: e≤√M ⇒ 4ab | p+e. Else (a≥b by arm symmetry of both row conditions) bc = b(a+b)/e ≤ 2ab/e < √M/2; c·4abd = pc+ce
  = pc+a+b ⇒ a | pc+b ⇒ 4ab | 4b(pc+b) > 0. OK.
* I4: same with 4abcd = c(pe+1) = p(a+b)+c ⇒ a | pb+c. OK.
* II3: 4ad | p+e (not just ad), so 4ade | e(p+e); else ad < √M/4 and e | p+4a²d (= ef). OK.
* I2/I3: p+f = 4acd, so 4acf | f(p+f), 4cdf | f(p+f); else ac or cd < √M/4 and f | ap+c (= bf), f | p²+4c²d
  (= f(4bcd−p)). OK.
* II2: two smallest of a,c,d have product ≤ (acd)^{2/3} ≤ M^{2/3}; pc+a = bf, p+4a²d = ef, 4c²dp+1 = f(4bcd−1). OK.
* Sizes: all multiples are nonzero and P^{O(1)} (M ≤ P^{40}), so the fresh-divisor observation (count N^{o(1)}, N ≥ Y/2)
  applies; pairs with product ≤ X number O(X log X). Exponents: (1.99)/2 = .995 ⇒ N^{−.005+o(1)}; (1.49)(2/3) = .9933 ⇒
  N^{−.0067+o(1)}; O(L) dyads ⇒ Y^{−.005+o(1)} < Y^{−.001}. "Any power <1 (resp. <1/2)": (1+θ)/2<1, (1+θ)(2/3)<1. OK.
* Large allocations (n_i > P/W_i) are bounded by the hit-period count (ET Prop 1.7), which does not involve h, so the
  larger cap does not disturb §3's large-allocation paragraph. The I1 row correctly stays at h ≤ H (§4 now fixes h and
  its split 4a₀d₀=h at cost H^{1+o(1)}; "n odd ⇒ 4|h" is right since n is fresh).
* The p-free (1) corollary: (1) is II1/I4 with a=u, b=v, e=R, c=(u+v)/R, d=N/(uv), period 4uv; both rows are in the
  enlarged five, so "no I1 exception" stands. X p-letter → I2 with 4uvR, also in the five. OK.

**(c) `f(p)≤Y^.9` removes (4).** Correct: in (4) q | a, and a divides a denominator (x or y above), so the candidate q
number O(L f(p)); Σ b(q)/q ≤ O(L f(p)) J⁵/Y = Y^{−.1+o(1)}; large q handled by §3. (This is the trivial union bound —
see Fix F1.)

**(d) "Conversely …" (§4 end).** Correct: non-(4) hits have probability ≤ Y^{−.001}; (4) costs ≤ Σ_dyads #q_Q·J⁵/Q, so
probability ≥ c > 0 forces #q_Q ≥ Q·Y^{−o(1)} on some dyad Q ≥ Y/2. With O(L f(p)) candidates this also forces
f(p) ≥ Y^{1−o(1)} — worth one clause (Fix F3).

**(e) §0 Result/Scope rewrite.** Faithful to the body except as noted in F1/F2. "rarely" means probability ≤ Y^{−.001}
= exp(−.001(log P)^{.02}), an extremely slow decay; acceptable since the bound is in §2.

## 2. Independent replay

Scratch `mktemp -d` (/tmp/tmp.KPLOFCoR1W, `chk.py`, sha256 prefix d6505cf1768ac5c8, 63 lines; `uv run --offline
--no-project`, `ulimit -v 1000000`, <45 s, one process). Enumerated all ET Type I and II tuples (both arm orders) with
the finite bounds a²d≤p, c ≤ (p+4a²d+1)/(4ad)+1 (II) and ad≤p, c ≤ p(a+1)/(4ad−1)+1 (I) at the 32 primes
p≡1 (8) from 73 to 1153: 616 Type II and 1086 Type I tuples. For every tuple: the ES identity 4xyz = p(xy+yz+zx); all
divisibilities used in (b) (4ab | 4b(pc+b) resp. 4b(pb+c) at the smaller arm, 4ade | e(p+e) and 4ad(p+4a²d), the three
II2 multiples of f, 4acf | f(p+f) and 4ac(ap+c), 4cdf | f(p+f) and 4cd(p²+4c²d)); the I1 relations ef=4da²+1,
f≡−p, pe≡−1 (mod 4ad), bf=pa+c; and (7 primes) the branch inequalities "e≤⌊√m⌋ or (min arm)·c≤⌊√m⌋", "e≤√m or ad≤√m",
"f≤√m or ac/cd≤√m", "two smallest of a,c,d ≤ f^{2/3}". **0 failures.** Enumeration completeness was not cross-checked
against brute-force ES (not needed for identity checks).

## 3. Challenges / failure points stressed

* **Sharpness of the cap.** The delta (commit title "nearly equal supplementary costs") claims no sharpness and none is
  shown: θ<1 (θ<1/2 on II2) is where the √M (M^{2/3}) data count stops beating N, a **method** limit. No example of a
  hit family with h ≈ n of positive probability is given. Fine as is, but the note should not be quoted as "h ≈ n is the
  threshold".
* **Typical-p vacuity (main critique).** For II1, I4 and I1, every period's fresh part divides a denominator (a,b | x;
  a,d | y). Hence Σ over all hits of b(n)/n ≤ f(p)·O(L J⁵/Y) with **no cap on h at all**. By ET Thm 1.1 and Markov,
  f(p) ≤ Y^{.9} for all but a proportion ≪ L³Y^{−.9} of primes. So the delta's headline strengthening ("every p-free
  X/Y ratio payment within budget, even with h≤n^.99") is new content only at the rare high-multiplicity primes
  f(p) > Y^{.9}; at typical p the budget is unnecessary. The note does contain the ingredients ((12), the new f(p)
  clause), but the Result's "within budget" invites the misreading that the budget is a genuine limitation everywhere.
  The rows genuinely needing §3 at typical p are II2, II3, I2, I3 (period contains e or f, not a denominator divisor) —
  and of these only I2 carries a listed transfer (X p-letter).
* **Calibration "matching" (Scope).** Pre-delta §5 text, but newly advertised in Scope. Necessity is (12) with
  f(p) ≤ L⁸ (elementary + GRH); sufficiency is cited via "the preceding sample", which runs through LENS §§2–4
  (pending review). For a bare purchase (n_i | Z_i with the form p_i−p, n=q) an elementary ≍Q·L-draw count suffices, so
  the matching itself need not depend on LENS, but the note does not say so. Also Y < Q_* is automatic (n fresh), so the
  calibration is a statement about the single scale Y; honest but modest.
* Notation: "a number M≥m suffices" is clumsy (means: if every period considered is ≤ M). "(Y as a number is distinct
  from the face Y)" — fine.

## 4. Required fixes (by location)

* **F1 (§0 Result and §2 "Larger supplement").** Add one sentence: for II1, I4 and I1 every fresh period part divides
  a denominator, so whenever f(p) ≤ Y^{.9} (all but ≪L³Y^{−.9} of primes) these rows, including every p-free (1), are
  excluded with **no** cap on h by the union bound; the h≤n^{.99} cap is the uniform statement needed only at
  f(p) > Y^{.9}. Replace "within budget" in Result by "with old part ≤ n^.99 (uniformly in p)".
* **F2 (§0 Scope, new sentence).** Mark the dependency: "§5's sufficiency side as written uses LENS §§2–4 (pending
  review)", or add the elementary bare-purchase count and say matching is LENS-free on the calibration family.
* **F3 (§4 "Conversely")** (minor). Add "in particular f(p) ≥ Y^{1−o(1)}" from the O(L f(p)) candidate count.
* **F4 (§3 "Five square-root counts")** (minor). Rephrase "a number M≥m suffices" as "if every period considered is
  ≤ M"; state that the cap is a method limit, no sharpness claimed.

## 5. Coverage

Checked: every line of the delta dfe5078c2..71ac5da2c; §1 table identities used by the new counts; §3 exposure and
large-allocation interplay with the new cap; §4 h-relocation; the new f(p) clause and converse; Scope/Result vs body;
master-file quotes (none). **Not checked:** pre-delta §4 I1 geometry (lattice/line/quadratic-order counts), §5 LENS
paragraphs and the LENS parameter change, GRH constants, the ET Prop 1.7 citation lines, §6, and the §2 extra
conclusion (only re-read for consistency with the cap).
