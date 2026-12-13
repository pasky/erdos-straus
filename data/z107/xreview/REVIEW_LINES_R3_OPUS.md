# Cross-lab hostile review R3 (Claude Opus): z107 `notes/z107/LINES.md` §7 at c67fd6fe3

**Reviewer:** Claude Opus 5.5.

**Assigned diff:** `git diff a27b22ba9 c67fd6fe3`. It changes the §0 Scope and Review lines, retitles the §6 decision, adds §7, and adds `scripts/z107_lines_level.py` and `data/z107/lines/level.txt`.

**Dependencies.** §§1–6 were read only for what §7 uses: the §3 seed, the coordinates (3), the derivation of (5), the short leg (§4), and (6)–(8) (§5). The separate §§4–6 review is in progress.

**Limits:** STOP was absent at the start and at the end. I ran only throwaway exact checks (§5) and originated nothing.

## 0. Verdict

**§7: ACCEPT. PROVED, relative to the quaternion discriminant/ramification facts and quadratic ideal/unit facts.** I found no mathematical error. There are no required fixes, only presentation and label items (§4).

The **level swap** is a genuine construction, checked in an explicit algebra (§5):
* P=R, Q=R+(W+V)/2 is integral in O, orthogonal, of index J=a, and exits at u=1.
* Conversely, every u=1 Type II exit (the b=1 line) arises this way from a suitable §3 seed.

The **AP example** is a genuine nonparallel turn beyond the swap, at index 18, verified at p=63841.

The **summability claim** for nonparallel outputs that do not normalize to u=1 is correct. I re-derived it: O_ε(Z^{9/10+ε}) classes per modulus dyad.

The **scope** is accurately stated in §0: the b=1 channel is unsummed, and there is no miss theorem for the union.

The **finite attack** replays byte-identically. It is a valid *necessary-condition* exhaustion: no tuple at 193, 2521 or 66529 admits (10).

**No flaw found in the §§4–6 parts that §7 uses.** I re-derived (10) from the pure-Gram/cross-product identity, which justifies "(5) with 4J in place of 4F²", and (3) holds exactly.

## 1. Level swap and its converse

* **Necessity (10).**
  * P is in the old plane (C_P=0), as I check below. So the pure cross product splits into a V-component and a component perpendicular to V.
  * With T×W=V (from 2V=T×(T+2W)) and N(V)=pe, this gives det Gram(2P−1,2Q−1) = pe[(LB_Q−tB_P)²+AC²].
  * Orthogonality gives ⟨2P−1,2Q−1⟩=−1, so the determinant is 4(4ab−a−b)=4peJ.
  * Hence H²+AC²=4J, with H=−(LB_Q−tB_P)=(Lj−2Nt)/k an integer. ✔
* **J | EF².** Since eJ=EF², J divides EF², and the payment pF+u+v=4EFuv follows from 4ab−a−b=peJ. ✔
* **Short leg with E.**
  * K=4Euv−p≡3 (4), so K≥3.
  * Then A=4EFu−1<8Euv/K=2(p+K)/K<p, so N(2P−1)<pe, which forces C_P=0. ✔
* **The swap.**
  * 2a=en forces r=−n/2, i.e. m=n(k−2n)/2.
  * ⟨R,W⟩=h/2−a=−en, so ⟨R,Q⟩=a−en/2=0.
  * 2Q−1=T+W+V, with B≡C≡1 (mod 2), is integral.
  * H=−1 and C=1 give 4J=1+(4a−1), so J=a.
  * (4a−1)b=pea+a gives u=1.
* **The converse.** From (E,F,1,v), set e=F, n=2E, k=K+4E, m=EK. Then:
  * em=(p+k)/4, since 4EFK=4E+K+p;
  * m+n²=Ek;
  * 0<n<k;
  * k≡3 (4);
  * (4EF−1)k=p+4en², so p∤k;
  * r=−E, so a=eE=EF and 2a=en.

  All are verified. ✔
* **3361.**
  * (29,10,1,29) satisfies 33610+30=33640=4·29·10·29.
  * The seed is (10,58,119,87), with 58²+87=29·119.
  * The index is J=290, and §5's (6) fails there (A=1159>4F²=400).
  * Checked in the explicit algebra (§5).

## 2. AP example

* **Setup.**
  * e=1, n=14, k=K+16, m=12k−196, with K=(p+32)/47.
  * em=(p+k)/4 ⇔ 12K−4=(48K−16)/4.
  * m+n²=12k, so r=−2, N(R)=12 and A=47.
* **The line fails** for k>28: any u≡±14 and v≡∓14 (mod k) with u,v>0 have uv≥14(k−14)>m.
* **The turn.** 2Q−1=−3T−5W+V, with L=−3, B=−5, C=1.
  * The coordinates are t=−3 and j=2nt−kB=−84+5k.
  * Then H=(Lj−2Nt)/k=5, and 25+47=72=4·18.
* **The output** is (E,F,u,v)=(2,3,2,3K−2), which satisfies the Type II identity: 3p+3K=144K−96.
  * Here u=2 does not divide v=3K−2, so it does not normalize to u=1.
* **p=63841.** It is ≡1 (840), ≡−32 (47) and prime. The explicit-algebra check (§5) confirms orthogonality, integrality, index 18, N(Q)=24450 and N([P,Q])=peJ.

## 3. Summability beyond the swap (re-derived)

* **Factorization.** a=hst and J=hs² with gcd(s,t)=1. This is legitimate since J|a², by eJ·eEu²=e·a². Then (10) is equivalent to H²−C²=4hs(s−tC²), which is (11).
* **The case split.**
  * C²≤4hs²/A<2s/t (for 4hst>2), and H²≥0, give s−tC²>−1.
  * If s=tC², then t=1, so u|F|… and u|v, and the output normalizes to u=1 (divide u,v,F by u, multiply E by u²).
  * If ht²C²=1, then e=E=u=1.
  * So beyond the swap, s−tC²≥1 and ht²C²>1.
* **Norm equation.** (2hs−htC²)²−hH² = hC²(ht²C²−1) > 0, with X=h(2s−tC²)>0.
  * Per (h,t,C) this gives O_ε(Z^ε) values of s: by the divisor bound when h is a square; otherwise by ideals of norm N in ℚ(√h) (≤τ(N)), and generators with both embeddings in a polynomial range differ by O(log Z) units (the uniform unit gap). No class number or regulator bound is needed.
* **Counting.** Dyads h≍B, s≍D, t≍T₀ with BDT₀≍Z.
  * First count: ≪Z^ε·B·T₀·√(D/T₀) = Z^{1+ε}/√(T₀D) ≤ Z^{1+ε}/√D.
  * Second count: fix (s,t,C) and H, which determines h. This gives ≪D·T₀·√(D/T₀)·√B·D ≍ Z^{1/2}D².
  * Splitting at D=Z^{1/5} gives O_ε(Z^{9/10+ε}) per dyad. Recovering (e,E,F,u) costs only divisor factors.
  * Each row gives p≡−4Eu² (mod A), from v(4EFu−1)=pF+u.
  * Hence Σ(classes)/φ(A) converges. ✔
* **Scope.** These are counts of classes, not of outputs. They say nothing about the proportion covered among b=1 misses, and the u=1 channel (via the swap) is unsummed. §0 Scope says exactly this.

## 4. Presentation and label weaknesses (fixable)

* **P1 (notation clash).** `J` denotes both the (3) coordinate `J=2nL−kB` (with N=J/2) and the index in §§6–7. In §7 both meanings appear near each other. Rename the (3) coordinate.
* **P2 (§0).** The Result and Label lines do not mention §7, although the Scope does. Add a Result clause along these lines: "allowing any index, a level swap realizes every b=1 exit; other nonparallel outputs fit O(Z^{9/10+ε}) classes per modulus dyad". Add "quadratic ideal/unit facts" to the Label; at present they appear only in Scope.
* **P3 ("summable list").** Spell out the meaning: Σ over the listed classes of 1/φ(A) converges, with O_ε(Z^{9/10+ε}) classes for A∈[Z,2Z).
* **P4 (finite attack).** The script allows every J|EF² (a superset) and all tuples with K≤u+v, including nonprimitive ones. That makes its "none admits (10)" a valid necessary-condition exhaustion. Say explicitly that it does not test parallel exits, which (10) does not control (stated later in §7).
* **P5.** "Conversely every u=1 exit … can be made in this way" should say "by some §3 seed (a different order for each exit)". The swap does not stay in a fixed supplied order.

## 5. Replay and checks (throwaway, not committed)

* **Script.** `scripts/z107_lines_level.py`, run from a `git archive` of c67fd6fe3, matches `data/z107/lines/level.txt` byte-identically:
  * 193, 2521 and 66529 have 2, 3 and 18 tuples, none admitting (10);
  * 3361 has (290,1,1);
  * the 63841 control holds.
* **Explicit algebra** i²=−(4a₀−1), j²=−pe, with T,U,R,S as in §3, exact rationals:
  * 3361 swap (seed e=10, n=58, k=119): P·Q orthogonal, trace one, Q and PQ integral in O, index 290, N(P)=290, N(Q)=8410=EFv, N([P,Q])=peJ=9746900.
  * 63841 turn (e=1, n=14, k=1375): orthogonal, integral, index 18, N(P)=12, N(Q)=24450, N([P,Q])=1149138=peJ.
  * Formula (3) on 200 random integral (L,B,C) at the 3361 seed: 0 violations.

## 6. Scope (strict)

**Proved:**
* An actual level-swap construction realizing every u=1 (b=1) exit.
* An explicit nonparallel turn beyond it, on an AP containing 63841≡1 (840).
* A summability bound for the remaining nonparallel outputs.
* An exhaustive necessary-condition failure of the whole nonparallel proposal at the three b=1 zero primes (EVIDENCE, one engine).

**Not shown:**
* parallel exits;
* rational (denominator) turns;
* coverage or misses of the union;
* any ES claim.

No provider, auth or quota error occurred.
