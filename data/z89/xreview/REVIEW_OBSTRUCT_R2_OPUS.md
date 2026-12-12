# z89 OBSTRUCT R2a — Opus hostile cross-lab supplement

**Exact range `757cd719c..ec162be0d`**, a single commit `ec162be0d`, read via `git diff`/`git archive`. It changes
`notes/z89/OBSTRUCT.md` (§0, small edits to §§1/6/7, new §§9–10) and adds `scripts/z89_obstruct_dual.py`. No master file
is touched. It follows my R1–R1b report `REVIEW_OBSTRUCT_OPUS.md` (8e5a353c8). Reviewer: Claude Opus (author lane:
Astra). No descendants.

**Verdict: ACCEPT as labelled.** I found no mathematical error in §§9–10. Every identity, inequality and the
classification survive hand verification and exhaustive independent replay on small primes. Triage stays NULL: these
are descent bookkeeping and necessary conditions at a local minimum, with no forced exit. **No STATUS promotion and no
ES advance.** There is no CLAIMED-level content.

## Earlier fixes (R1–R1b report): all applied
* §0 Result now reads "At primes p≡1 (24), every t coprime to pq with χ(t)=1 …; refactoring escapes the failed lifts
  at 329617, 1724209 and 183783601". The unexplained "three §4 traps" is gone. **Required fix done.**
* §1 now has "p∤k for X". The odd-square sentence is made precise via the Jacobi symbol with gcd(r,n)=1.
* §6 table now says "(SymPy divisor order)". §7 now says "q≥q₀(C) large enough for H<ℓ".
* The Review line is accurate for R1–R1b and says "§§9ff not reviewed". **Update it** to cite this supplement.

## §9 slopes and carry equations: PASS
* **Row (9).** Hand derivations:
  * 4cd−1 = H(4mnH−4mR−4nE+p), so W=4mnH−k−l−p is an integer;
  * kl−pW=4mn;
  * k+W=4n(mH−E)=4nc;
  * RW+n=kd, by expanding and using 4RE=pH+1;
  * l+W and EW+m=lc follow by the R↔E symmetry.

  Bounds: c>0 since k≡3 (4) gives kH>1, and c<H since k<4R. W≡1 (4) since H≡3 (4).
* **(10).** n=⌈R/H⌉ and d=−R mod H follow directly from 0<d<H. H<4R since E<p, so d<3R and W<4d<12R. Next,
  4(n−1)c<4Rc/H<k gives 0<W<4c. Since W<4c, 4c∤k, so n=⌈k/(4c)⌉.
* **Bottom.** At W=1 the row is §1 with (S,A,T,B)=(n,c,d,m): q=4nc−1=k, Q=l, h=H, r=kd−n=R, s=E. For the converse, 4r>q
  holds because 4r≥4q−4S and 3q>4S. So the row built from r recovers m=B, n=S, c=A, d=T.
* **Type I tests.** c|m²R ⇔ cR|X_k². 4cR=kH−1≡−1 (k), which feeds §2's third decoder. The identity
  m²R≡m(p−W)/4 (mod c) uses k=4nc−W.
* **Double reduction (11).** For a divisor Z of R, the least representative of −p mod 4Z is k mod 4Z, and that of
  −1/p mod 4Z is H mod 4Z. Each H_Z<4Z because U<p. Then (10) gives N and W_Z; the case Z|E is the R↔E symmetry.
  Since W_Z<12Z, there is a contraction at any negative divisor with 12Z≤W.
* **Three full misses.** Replayed independently with my own row, allocation-set and exit code:
  * every row in the table: R or E is an actual §6 allocation at v=c;
  * W=9, 114365, 5 → W_Z=1, with K=l mod 4Z and J=H mod 4Z;
  * the raw values 21993, 480001 and 243781 are all increases;
  * the X triples pass `Fraction`;
  * none of the 24, 8, 36 oriented allocations exits, and all of them pass my (12)/(13) audits.

## §10 local-minimum conditions: PASS
* **(12) X slopes.** X_k=mR<p, so Z<p and gcd(Z,k)=1. b=M′J−U, since 4Z(M′J−U)=kJ−1; it lies in [1,k) because J<4Z.
  M′≥m_Z, so the raw price ≥W_Z, with equality iff k<4Z. The generic identity 4m′d′−L=4n_Z c′−k′ holds for every
  representation (I checked it algebraically). Next, kU=pb+M′ gives k/(4b)>p/(4U), and positivity of the raw price
  gives n_Z>k/(4b); k is odd, so 4b∤k. Hence n_Z=⌈k/(4b)⌉. The corollary "W≥k ⇒ b≥(k+W)/4" is right: a ceiling ≥2
  gives a left-hand side <4b<k.
* **(13) Y products.** min(Z,F)<p, and F is negative too. ⌈p/(4F)⌉=⌈Z/H⌉ because Z/H−p/(4F)=1/(4FH)<1/H and Z/H is not
  integral. This gives the prices H−x′ and H−y′. For Z=Z₀+jp I checked:
  * d₀=n′H₀−Z₀ (the F-side price), and the raw second price is d₀+jL;
  * raw W−reduced W=4(jL−(m₀−1)d₀), and 4(m₀−1)d₀<L, so the difference is >3L;
  * if Z>p then F<H, so y′=F.
* **Factor interval.** tx′≡x (H) gives x′≥x/t. Then (H−x/t)(H−ty)<(H−x)(H−y) ⇔ ty>x, and (H−x)(H−y)=cd by (10).
  "W≥2H ⇒ x,y<H/2" follows. The parity remark is right, with t=2 positive at p≡1 (8). The W/12 bound for negative
  primes holds in all five budgets.
* **Isolation classification.** Both directions checked by hand:
  * Case (R,E)=1: E>(m−1)H≥m; fR<X_k<p; R³ is excluded; the intervals 4j(j−1)<p<4j² are disjoint; R∤C_k because that
    would give p≡1 (R), and then χ(R)=1.
  * Case (R,E)>1: R=E would make 2R±1≡0, so χ(R)=1; E=R³ would force p≤2R²+1<R³; n<R because H≥3; and m<E=Rf excludes
    R², f² and Rf.

**Independent replay** (my own code: `/tmp/rv162/rv2.py`, `rv3.py`, `rv4.py`, not committed):
* **Exhaustive over all negative R at 404 primes p≡1 (24) in [1000, 6·10⁴), 3,203,124 rows.** All of (9) and (10)
  asserted on every row. The W=1 rows coincide exactly with {r,s} over §1 incidences, using my R1 enumerator, with
  (S,A,T,B)=(n,c,d,m). Isolation computed by brute force agrees with the stated classification **on every row**
  (1,792 isolated; the (R,E)>1 branch occurs about 10 times). The (12)/(13) raw-vs-reduced inequalities and their
  equality cases, plus the >3L margin, were checked on a subsample of each prime and on every global minimiser. Every
  Type I hit c|m²R or d|n²E decoded to a `Fraction`-verified triple.
* **Local minima** (no move in the five budgets decreases W), at all primes p≡1 (24) below 12000: 456,000 rows, 7,966
  local minima. The t-interval exclusion (30,454 checks), the W≥2H residue/parity claim (88 cases) and "negative
  primes >W/12" all hold.
* **The 2094481 isolated row.** It reproduces: E=1753519, H=1753555, m=n=1, k=43, c=36, d=1229924, W=101. It is
  isolated by brute force and by the classification, with no exit, and χ(101)=−1. Seeding at 101 gives H′=39, K=259,
  W′=41 and the stated X triple.
* The lane script `-m scripts.z89_obstruct_dual` replays in 0.3 s and matches.

## Scope and optional items
* The scope is correct. §10's conditions are necessary only under "no move decreases W" in the five specified budgets.
  The isolated example shows such a row can be a dead end for these moves while the transverse seed W still exits. The
  note says nothing forces χ(W)=−1 or a decrease, and the Gap paragraph is honest.
* Optional: §0 Result does not mention R2a (double reduction, (12)/(13), isolation classification). Add a clause, or
  leave it as is since triage is NULL.
* Optional notation clashes: n in §9 vs the odd square n in §1; N=⌈Z/J⌉ in (11) vs N=p+4v in §8. In the script,
  `q,v,*_=lift(p)` actually binds v=c. This is correct ("least c"), but the name is misleading.
* Optional: "at any negative prime … ≤W/12" holds for any negative divisor. For the parity remark, at x=y both wings
  must be odd.

## Not checked
* External priority.
* The behaviour of the descent at large p beyond the three cited misses.
* Whether W-seeding (the transverse step) generalises. The note does not claim it does.
* Lean.
* Master-file consistency (no master edit in this range).
* Exhaustive (12)/(13) audits on every row: these were done on a subsample per prime plus all global minimisers; the
  identities and the classification were checked on every row.
