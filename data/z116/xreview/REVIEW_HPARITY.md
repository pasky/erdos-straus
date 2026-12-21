# REVIEW_HPARITY — cross-lab live hostile review of HPARITY (z116)

Reviewer: RHPARITY (Claude Opus). Author: HPARITY (GPT Astra), branch `side-agent/z116-hparity`
(worktree `erdos-straus-claude-agent-worktree-0021`). Live critiques: `.pi/side-agents/campaign-z116/HPARITY.review`.
Status: **FINAL** (author `.done` 17:30 UTC). Final author SHA `dc676a666d648b13f10013e1532f7e59ac3e5b0e`; all seven lane replays
(`scripts/z116_hparity_{real,rect,flips,effective,cycles,pell,words}.py | diff`) re-run by the reviewer at that SHA: identical.
`git diff --check 99d80fbd4..dc676a666` clean; only lane files touched (notes/z116/HPARITY.md, scripts/z116_hparity_*, data/z116/hparity/).

**Final verdict at `dc676a666`: ACCEPT** (all review fixes R2–R35 incorporated; none outstanding).
No ES proof, disproof, reduction or CLAIM; none warranted; no `D/CLAIMED-RHPARITY`. Labels and scopes in the note's §0 are
accurate: PROVED (§3 computer-assisted, one SymPy engine + reviewer BFS corroboration; §5, §6, §7 Thm 11 elementary;
Cor 10 rel. Dirichlet), CONDITIONAL on Dickson/Schinzel H for the infinitude/sharpness statements, CERTIFIED for the
six-prime word statement and finite barren examples. Triage METHOD-CX (§§1–2,4) / BARRIER-SCOPED (§§3,5–7); STATUS delta
none is right. Reviewer suggestion for export: one FRONTIER §6 line merging §3 into the EGYPT_DESCENT flip-descent dead end
("canonical 2-flip component is the 20-node barren one iff 2m+1,4m+1,6m+1 prime; infinitely many CONDITIONAL on Dickson"),
and one line recording that the h⁺(p) carrier reduces to the principal reduction path (§5 + R18).

## 0. Pins reviewed
| pin (full SHA) | content | verdict |
|---|---|---|
| 40e89d4fc00620694fd69bfd779474a0f1cf6dff | §1 Prop 1: disc-p/4p form values are χ=+1; II-x labels χ=−1, II-k χ=−χ(G), I has χ(G)=−1; 241 all lifted labels <p negative; raw-K panel 73/241/409 | ACCEPT-WITH-FIXES (METHOD-CX; Result needs "labels < p"; part 3 is panel-only, fails from 577) |
| 0f10bde2132900955e624a332791098315706801 | §2 normalized rank-one 4-term rectangles: odd set (W_odd source), Thm 2 χ(AB)=−1 ⇔ wing ⇔ some even denominator; marks classified; direction-preserving obstruction; enlarged shared-term components barren at 73,193,1321,2521,14281,51913,102001 | ACCEPT-WITH-FIXES (METHOD-CX/BARRIER-SCOPED; minor proof steps; F2: 8/131 carrier is odd) |
| 4890d5ee0f00b71a0ec89d3c41587e0e55d13886 | §3 Thm 3: canonical 4-term 2-flip component at large p=8m+1 has ≥20 nodes, =20 ⇔ 2m+1,4m+1,6m+1 prime, then barren (SymPy closure + Bézout/15-trick); infinitude CONDITIONAL on Dickson | ACCEPT-WITH-FIXES (BARRIER-SCOPED; proof hand-checked; reviewer numerics: ⇔ holds for all primes p≡1 (8) <10⁶, barren for all 673 quartet primes ≤4·10⁷; threshold ineffective) |
| dcd98d5d5b26b8da92c20f3f07accaa72924ac67 | §3 threshold removal (explicit Cauchy-type bounds, quartet sieve to m≤1.4·10⁶, finite substitution) | ACCEPT-WITH-FIXES (implicit numerical gcd(c(m),α(m))=1 needed for the lift congruence; closed by reviewer resultant check: primes ≤47 only) |
| a9dca05d647e146c2ca9c9f8ffa648519afa9580 | §3 R11 fixes: numerical gcd via resultants, labels | ACCEPT (Theorem 3 PROVED computer-assisted, one SymPy engine + reviewer BFS corroboration) |
| a0db00dcd26be60d30cd909c6580093acdcb53a2 | §4 odd 𝒳=P¹(F_p)/(z~q/z) + run pairing F,J on negative inverse pairs; support needs a mark on the [q],[−q] cycles; fails at 380881; 12721 exact j/b labels leave a 6-node unmarked component | ACCEPT (METHOD-CX; independently reproduced: 380881, 12721 6-node, 73 repair) |
| ec831ed9e4b65c096ea6175f6b7a933483ee355b | §5 h⁺ carrier = principal reduction path; Thm 4 arm exclusion Hp=4Ln²+4Bn+D (II n≤4HEL, I n≤43V³E²L²); Cor 5 (p=4X²+1: X≤4hℓ³ / 43h²ℓ⁵, affine version); sharp powers CONDITIONAL on H; exact cutoff A≥3a−2/3a−4; 14401 barren principal first folds; H-conditional infinite family | ACCEPT-WITH-FIXES (BARRIER-SCOPED; negative-coefficient subcases to be written; all identities/irreducibility independently verified) |
| 0bea2be9e7aaaf0113dfc05a3b9b51af9a23647f | absolute-value step (C≠0 ⇒ n≤|Y|) covering negative leading coefficients | ACCEPT (§5 BARRIER-SCOPED, Thm 4/Cor 5 PROVED elementary) |
| f8d30ed26fb4024d125b569f6954a8fe65cac218 | §6 cubic slack 4XYZ=p(ΣXY)+p³s; trace dictionary (de=W²−s(4s+1)); Thm 6 λ ≤ ∏(2F+1) ⇒ 729p⁷f⁶>U² (f>10⁹¹, 10¹⁰² at 28921/51913); Thm 7 no Type II f=1 contact for p>17; Thm 8 f>p^{7/18−ε} outside O(T^{1−δ}) primes | ACCEPT-WITH-FIXES (BARRIER-SCOPED; D≥v+1 step terse; (p,v)=1 needed in Thm 8 Type I — reviewer fix supplied) |
| f11b1e29ebd47030032383afc745088831a75447 | D>v ⇒ D≥v+1; Ab≡(Ap)a≡3a³ (mod v) without inverting p | ACCEPT (§6 BARRIER-SCOPED) |
| 4559c6e49813b09e507d1b966bba5799ad2c4736 | §6.5 trace scope (Q(√p) eigenvalue field ⇒ integral Pell slack); Thm 9 contact unit is the least f|V norm-1 unit, M primitive in PSL₂(Z); Cor 10 odd h⁺ of the contact order ⇒ f=1, base unit, Type I only (p>17); every ES solution lifts to contacts of unbounded conductor (p=73, f=33375) | ACCEPT (BARRIER-SCOPED; Cor 10 rel. Dirichlet; all steps hand-checked) |
| 184d0ada41ba053bee41a2fe9ea5da5477fa063a | §6.5 two-slot consequence: odd-h⁺-order contacts at p>17 force χ(v)=−1 in the surviving Type I case (none at p=4X₀²+1); primes l|(g,4s+1) put all slots ≡p/2 mod l, so no ES triple shares two equal coordinates with such contacts | ACCEPT (BARRIER-SCOPED; wording: 'equal coordinates') |
| 5297b9f9a00e1cb5dba0c028b23add787c3dea98 | §7 square-slack chamber ph=kab+d(ha+b), d=2w²−D, both types as marks at w=0; Thm 11: no α, β, T, α/β of a nonmark is ≡1 mod Q*·√p^Z·units; single-state words excluded at 241, 2521, 3361, 12721, 28921, 51913 (CERTIFIED) | ACCEPT (BARRIER-SCOPED; identities and decoder independently verified; oddness from the selected k=p−2 diagonal) |
| 65e243ec3167e179ac202b9be1fe45eb827e95e7 | §7 addendum: explicit unit-trivial words α^(m+1)β^(m+2) at p=(6A+1)²−8, A=(2^m+1)/3 (41, 353, 4481) | ACCEPT (p=41 verified by hand) |
| 0e3a1ade8ed2769a4a98366e1a1cbafd375a7a15 | editorial: review coverage, Theorem 11 wording (diagonal quotient excluded) | ACCEPT |
| 33a46f94be430be4b68dc412912e76358b13a788 | §7 mixed-state length bound (4p/3+2)^L > U^e (≥64/68 letters at 28921/51913; 127/136 for norm +1) | ACCEPT (bound and numbers independently recomputed) |
| dc676a666d648b13f10013e1532f7e59ac3e5b0e (FINAL) | review-coverage line only | ACCEPT (final; all seven replays identical) |

## 1. Prior-art screens applied
* `notes/z115/CRTWIND.md` (§7 Rédei-odd Pell carrier, §8 barren odd components 28921/51913, §13 single-flip collapse),
  `notes/z114/WINDMILL.md` §9, `data/z115/xreview/REVIEW_CRTWIND.md`, `Z52D_PARITY.md` §3 (no 2-power class-group signal in
  certificate parities), `notes/z84/EGYPT_DESCENT.md`, `data/z58/screens/`.

## 2. Live findings
* R0–R1a: pre-commitments; genus obstruction (real disc-p carrier lives in one genus, II labels χ=−1) — reviewer slip in R1
  (claimed for Type I too) corrected in R1a with own counts (`RHPARITY-scratch/chi.py`).
* R2 (pin 40e89d4fc): replay identical; independent reproduction of the 241 19-label list and of part 3 at 73/241/409
  (`real1.py`, own chamber enumerator `chamber.py` whose marks match own ES enumeration `es.py` at 73…28921). Control: raw K
  roots exist at 577 and 2017, so part 3 is a panel fact only. Hand-check of Prop 1 part 1: correct.
* R3–R6: Type I companion-k sign identity x²k_uk_v ≡ 4G(u+v)² (mod p) (reviewer derivation; R3 hostile note withdrawn
  inside the downset in R3a); NF3 finiteness checked; rectangle odd source = EGYPT_DESCENT W_odd defect; **wings are always
  even** (A↔B free off the middle) — so any proof must be a χ-reversing middle↔wing pairing.
* R7 (pin 0f10bde21): replay identical; own enumerator (`rect.py`, brute-force cross-check) and own shared-term union-find
  (`rectcomp.py`) reproduce all wing splits and source-component (size, marked) pairs at ten inputs up to 102001. Theorem 2 and
  the obstruction hand-checked. F2 point: the numerator-8 rectangle set is odd at 8/131 (U=132,T=2).
* R8–R10: 12721 six-node middle family (identities hand-verified; own slot-edge component = 5 nodes, R3 via j,b edges);
  §3 prime-quartet theorem hand-checked (Bézout bound, pigeonhole, constant-d via 15-trick); own 2-flip BFS (`flip.py`,
  `iff.py`, `dick.py`) corroborates: ⇔ exact for all 19,552 primes p≡1 (8) <10⁶; 673/673 quartet primes ≤4·10⁷ barren.
* R11 (pin dcd98d5d5): replay identical; bound logic checked; implicit gcd(c(m),α(m))=1 step identified and closed by
  reviewer resultant computation (`resck.py`: all Res(α,ℓ) nonzero ones have primes ≤ 47 < 331 ≤ any quartet line value).
* R13–R14 (unpinned lead, retired by author): negative inverse-pair map F[x]=[r+1] is a permutation with JFJ=F⁻¹ (hand-checked);
  own census: J never fixes a cycle (no odd carrier), the least-NR cycle pair is giant (≈92–93% of classes at 28921/51913),
  so panel "hits" are abundance; independent confirmation of the author's falsifier p=380881 (q-pair 27+27, 0 of 98 mark
  classes; `qcyc.py` from own ES enumeration).
* R15 (pin a0db00dcd): replay identical; §4 hand-checked; own slot+j/b union-find reproduces the 12721 6-node component.
* R16–R20: terminal-corner identities checked (REMDESC overlap flagged); arm carrier parity trap (per-a fibres even ⇒ only a=1
  counts); identification of reduced real triples + (S,T) with the h⁺(p) dihedral structure, principal orbit = only odd orbit
  (`redtrip.py`: #orbits=(h⁺+1)/2 at 229/401/577; principal size 3 at 8761); prior art Z52D_PELLCYCLE §1, Prop 2.4, §3.5.
  Theorem 4 hand-checked (minor gap: negative leading-coefficient subcases); `near.py` (6474 arms, 0 violations at
  p=4X²+1, X≤150) and `sharp.py` (sharp families, mod-3 irreducibility, 14401) independent.
* R22: unpinned leads in `.live` 15:11–15:25 (cubic slack s, Pell contacts: "direct Pell contact impossible for p>17" sketch,
  conductor target) — recorded here so they are not lost; NOT reviewed in detail (sketch only); p=17 contact checked. Advised
  writing a §6 verdict on the h⁺ carrier instead of an almost-all Pell-contact barrier. Author had provider errors
  (incident-HPARITY, #1–#2 at ~15:18–15:22 UTC).
* R23 (pin f8d30ed26): replay identical; own fibre enumerator + union-find (`slack.py`: 73/193/409/2521 source components
  barren) and own Pell CF (`pellU.py`: f bounds at 28921/51913 reproduced). Thms 6–8 hand-checked; two minor gaps (Thm 7 D≥v+1
  wording; Thm 8 needs (p,v)=1 — fix: p|v ⇒ p|3a² ⇒ p|a,f, impossible).
* R24–R26: §6 fixes accepted (f11b1e29e). Unpinned leads: {p=qk−ut} odd set (own enumeration `qkut.py`: odd at primes and
  odd squares, unique swap-fixed point ((p+1)/2,(p+1)/2,(p−1)/2,(p−1)/2) = W_odd again); (I,H) trajectory on [1,2P] — own
  replay (`ihpath.py`) reproduces the author's falsifier 36793 (path 22, no ES denominator at any H-pair) and shows the usual
  giant-path abundance elsewhere (2521: 1216/1260, 3361: 1546/1680, 28921: 10978/14460).
* R27–R29: §6.5 logic check (odd-class-number statement is a conditional usefulness criterion; p=73 f=33375 contact verified
  independently); Thm 9 / Cor 10 hand-checked line by line — ACCEPT.
* R30 (pin 184d0ada4): two-slot consequence hand-checked (Jacobi bookkeeping incl. l=2 via 4|u; residue obstruction) — ACCEPT.

## 3. Overall assessment (running; reviewer)
* **No ES proof, disproof or CLAIM** at any point; none warranted; no `D/CLAIMED-RHPARITY` written.
* The brief's h⁺(p) idea is settled negatively in a clean way: (i) disc-p/4p form values are all χ=+1 while Type II ES labels
  are χ=−1 (§1, PROVED); (ii) on reduced real triples the ⟨S,T⟩ involution pair has exactly one odd orbit — the principal
  reduction path (reviewer check `redtrip.py`: #orbits=(h⁺+1)/2) — so any ⟨S,T⟩-compatible windmill needs a mark on the
  principal path, which fails at 8761/14401 and, by §5 (Thm 4/Cor 5), cannot even come near low-height affine arms at
  p=4X²+1; crossing orbits is multiplication by a non-principal class (CRTWIND §13 collapse); (iii) §6: even conjugating whole
  cubic flags onto the real pencil meets a conductor obstruction, and contacts whose order has odd h⁺ cannot share two equal
  coordinates with any ES solution above 17.
* All odd carriers built in the lane (rectangles §2, 𝒳=P¹/(z~q/z) §4, {p=qk−ut}, (I,H) on [1,2P]) get their oddness from a
  trivial universal source ((p+1)/2-splitting / W_odd, or ±1/2, i/2 fixed points) present at odd squares too; every support
  test reduced to "some class/cycle carries a mark", true by abundance when the relevant path is giant and false when it is
  short (380881, 36793, 12721, 73/193/1321/… barren components).
* Durable side results: §3 prime-quartet theorem (EGYPT_DESCENT §6.3 barren canonical components ⇔ 2m+1,4m+1,6m+1 prime;
  infinitude CONDITIONAL on Dickson) — the most quotable output; §2 Thm 2 (χ law on rectangles); §5 Thm 4/Cor 5.
* R31–R33: square-slack chamber pre-check (per-k sets odd only via trivial point; union over k even at p≡1 (8); selected
  source k=p−2); §7 audit with own identity check (`sq7.py`) and ES→mark decoder check (`sq7m.py`) — ACCEPT.

## 4. Leads inventory (author `.leads`, confirmed against the note)
* KEEP (pinned): §2 rectangle χ-law; §3 prime-quartet theorem; §5 Thm 4/Cor 5; §6 conductor/primitivity/odd-order results;
  §7 square-slack chamber + Thm 11 + mixed-state length bound; effective symbolic saturation trick (§3).
* RETIRED (with falsifiers reproduced by the reviewer): real-label transfer (241, Prop 1); rank-one rotations / direction
  moves (73 five-node); least-NR run cycles (380881); (I,H) reflected tie matching (36793); principal real cycle arms
  (8761, 14401; §5); terminal-corner parity (193); crude (A,w)/(A,r)/Δ turns (2521, 3361; scratch, not replayed).
* Unpinned material recorded here only: the 15:11–16:57 UTC `.live` sketches (cubic slack s∈{0,1} at 193; {p=qk−ut} odd set;
  real-form signed chamber with H=w²) — superseded by §§6–7 or retired; nothing of value lost.
* Open (author's own statement, agreed): a second pairing crossing the valuation/level obstruction that forces a 4-specific
  mark; signed cross-state rational cancellations; non-unit valuation-changing moves; unrestricted conductors/classes.
