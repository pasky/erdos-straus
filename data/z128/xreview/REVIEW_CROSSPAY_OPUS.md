# Hostile cross-lab review: z128 CROSSPAY §0–§1 (Opus 5.5)

Target: `notes/z128/CROSSPAY.md` at `9324823c6`. The diff `752b47eba..9324823c6` touches only this 50-line note: no scripts
or data. Scope of this review: §0 (labels, scope, the F1–F4 screens) and §1 (arithmetic, the role of the signs, divisibility,
credit). Later sections, if any are added, are not covered.

**Verdict: ACCEPT-WITH-FIXES.** §1 is correct as a sufficient condition at one prime. I found no gap in the main deduction and
no CLAIMED proof. Required fixes: one sign typo, a missing credit, and a misleading framing. The square-residue hypothesis
plays no role in the proof. It is implied at the Jacobi level by (2), so the F1 rationale has to be redone. Triage NULL
agreed. STATUS delta: none.

## 1. Line-by-line check of §1 (by hand)

Notation: as in the note, `p≡1 (4)` prime, `k≡3 (4)`, `3≤k<p`, `X=(p+k)/4`, `M:=(pn+1)/4`.

* **Units.** `gcd(X,k) | gcd(4X,k)=gcd(p,k)=1`, so G, a and X are units mod k, and "all divisions modulo k are by units"
  holds. The note does not say why. Suggested addition: "(X,k)=(p,k)=1".
* **(1).** `QR ≡ Ga²·u²/a² = Gu² ≡ −X (mod k)` from `4Gu²≡−p≡−4X`. So `k|N`. `Q=Ga²|G²a²t²=X²`. `Ga|X` and `Ga|QR`, so
  `Ga|N`. Hence `kGa|N` by coprimality, and `kQ=kGa² | (kGa)² | N²`. ✓. Also `N>0` whenever `f>0`, since `4N=p+f`. The note
  does not state this.
* **R is independent of u.** `R ≡ −X/Q (mod k)` for **every** root u, because all roots have the same `u²`. Writing
  `R≡(u/a)²` adds nothing.
* **(2)⇒(3), integrality.** `4m=nk−1≡−1 (mod n)` and `4kQ≡−1 (mod n)` give `m≡kQ (mod n)` and `(Q,n)=1`. With `t=m/Q` this
  gives `t≡k (mod n)`, so R is an integer. Then `f=k+4QR=k+(4kQ−4m)/n=(4kQ+1)/n`. ✓
* **Sign typo (REQUIRED FIX).** The proof says `QR≡−1/(4n)≡−X mod k`. In fact `nQR=Qk−m≡−m≡+1/4 (mod k)`, so
  `QR≡+1/(4n)`. Then `1/n≡−p` gives `QR≡−p/4≡−X`. The conclusion is right, but the middle term has the wrong sign. Replay at
  p=233, k=35, n=3, Q=1: `QR=3`, `1/12≡3`, `−1/12≡32 (mod 35)`.
* **Bounds.** `R=k/n−k/(4Q)+1/(4Qn)`, which is exact. In fact `−k/4<R≤k/3+1/12`, which is sharper than `|R|<k`. `R≠0`
  because X is a unit and k≥3. ✓
* **R>0 ⇒ n<k.** This is stated with only "Hence". A proof: if n≥k then `R≤1−k/(4Q)+1/(4Qn)<1`. Also `(n,k)=1`, from
  `pn≡−1`. So n is the least positive representative of `−1/p (mod k)`, and it must also be ≡3 (4). ✓ Add the line.
* **n<k and R<0 ⇒ 4Q<n**, because `R<0 ⟺ m>kQ ⟺ n>4Q+1/k`. There is at most one such Q, since `Q≡−1/(4k) (mod n)` and
  `Q<n/4`. ✓
* **Converse.** Suppose `f=k+4QR>0`, `R≡−X/Q (mod k)`, and `nf=4kQ+1`. Then `f≡3 (4)`, so `n≡3 (4)`. Also `f≡−p (mod k)`, so
  `pn≡−1 (mod k)`. And `nk−1=n(k−f)+4kQ` gives `m=Q(k−nR)`. ✓ This holds only **within family (1)**: see §3(b).
* **Payment.** `d=kG`, `c=N/(da)`, `b=nc−a`. Then `4dab=4nN−4kQ=n(p+f)−4kQ=pn+1` and `a+b=nc`. With these, `4dabc=c(pn+1)=p(a+b)+c`, which
  is `4/p=1/(dac)+1/(dbc)+1/(pdab)`. ✓ `p∤dab=(pn+1)/4`. If `p|c`, all three denominators would be
  multiples of p and `4=Σ1/x'≤3`, which is impossible. ✓ The multiple of p is `p(pn+1)/4`. ✓
* **"Q|X² ⟺ Ga|X"** with Q=Ga² and G squarefree. Per prime, `e≤2v(X) ⟺ ⌈e/2⌉≤v(X)`. ✓
* **Direct comparison.** At level f=k, `nk=4kQ+1` forces `kQ=m`, so the owner is m and the test is `m|X²`. ✓

## 2. Independent replay (exact rational arithmetic, Python via uv)

The runs were brute force, one process each, under `ulimit -v 2000000` and `timeout ≤85 s`, in scratch
`/tmp/tmp.Anu7iWDPK8`. Coverage was all primes `p≡1 (4)` with `5≤p<600`, `k≡3 (4)` with `k<min(p,40)`, every squarefree
`G|X`, every `a|X/G`, and `n≡3 (4)` with `n<200`.

* There were **36 hits of (2)**. All gave valid `4/p` identities via (3), with N from (1), `R≡−X/Q`, `0<|R|<k`, `f>0`,
  `4dab=pn+1`, and p dividing only z. There were 0 violations of "R>0 ⇒ n<k" and 0 of "n<k, R<0 ⇒ 4Q<n". The converse family
  scan found 36 cases with 0 failures.
* **7 of the 36 hits have no root u at all.** For example, at p=233, k=35, G=a=1, n=3: `u²≡3 (mod 35)` is insoluble, yet
  `m=26`, `R=3`, `f=47` and `4/233=1/70+1/350+1/40775` (checked by hand). Over `p<1500`, `n<160` there were 85 hits. All 69
  at **prime** k had a root. All 16 at composite k had Jacobi +1, and 11 of these had no root.
* **Relaxed test** `Ga|m` (instead of `Ga²|m`): 34 additional solutions in the first range, all valid Type I. One is p=17,
  k=3, G=1, a=5, n=7, m=5: `4/17=1/15+1/6+1/510`, at level f=43 with R=2/5 not an integer.
* **Jacobi lemma** (§3a): over `p<1200` there were 142 hits of the relaxed test, all with `((−X/G)/k)=+1`.
* **Odd squares** `p=s²`, `s=3…29` odd, with `(p,k)=1`: 0 hits of (2) and 0 of the relaxed test. This matches §3c.

Not checked: anything beyond these toy ranges, any later section, the cited dictionaries (SIGNED, LIFT, REMDESC, BANK)
beyond confirming the "u|X/G" payment test in BANK §8, and external priority beyond §3d.

## 3. Critique

**(a) The signed square residue is not used, and is implied (REQUIRED FIX to framing).** The proof of §1 never uses u. For
prime k, (2) even **implies** that the root exists. Proof, using Jacobi symbols:
* `−4kGa²≡1 (mod n)` gives `(−kG/n)=1`, so `(k/n)=−(G/n)`, and by reciprocity `(n/k)=(G/n)`.
* `pn≡−1 (mod k)` gives `(−p/k)=(n/k)=(G/n)`, so `(−pG/k)=(G/nk)=(G/(4m+1))`.
* This equals +1 when G|m. For odd q|G, `(q/4m+1)=((4m+1)/q)=1`. For q=2, m is even.
* So `((−X/G)/k)=+1`.

The argument needs only G|m, so it covers the relaxed test too. The title "spend a signed square residue", the clause "u is
**any** root" and "R≡(u/a)²" should therefore become `R≡−X/Q (mod k)`. Add a remark: (2) forces Jacobi +1, and at prime k
it forces the II root. The II start is not a hypothesis of the transfer. It is at most the motivation for which (k,G) one
tries.

**(b) Family (1) is narrower than the identity needs (RECOMMENDED; required if "exactly" is kept).** The missing
one-liner is `M=(pn+1)/4=nX−m`, and it is the actual "cross" mechanism. With it, the payment is ET's Type I e-slice at
`e=n` (FRONTIER §2: `ab|M`, `a≡−b (mod e)`), with `d=kG`. The conditions are:
* `kGa|M`. Given `Ga|X`, this is `Ga|m`, **not** `Ga²|m`.
* `kGa²≡−1/4 (mod n)`.

So `Q|m` is sufficient but not necessary: there were 34 extra solutions in the toy range. These lie at levels with
`f≢k (mod 4Q)`, i.e. non-integral R, which are outside (1). The "Conversely … yields **exactly** (2)–(3)" sentence is true
only inside (1). Either relax the test to `Ga|gcd(X,m)` or say plainly that the integral-R family is a choice. G need not be
squarefree for the identity either.

**(c) The F1 rationale addresses the wrong object (REQUIRED FIX).** F1 shows that a unit II start is impossible at an odd
square. But §1 does not need a II start (a), so this does not screen the transfer. The correct screen combines two facts:
* By (a), (2) forces `((−X/G)/k)=+1`.
* F1's own reciprocity computation gives `((X/G)/k)=+1` at `p=s²`, `(s,k)=1`.

Together these give `(−1/k)=+1`, which contradicts `k≡3 (4)`. So (2), and even the relaxed test, **never fires at odd
squares coprime to k**. The 0 hits of §2 match this. It is an instance of the standard square obstruction to ET Type I.
Replace F1 with this argument.

**(d) Credit (REQUIRED FIX).** The final identity, `4dab=pn+1`, `a+b=nc`, giving `(dac,dbc,pdab)`, is the standard Type I
parametrisation (Elsholtz–Tao 2013, Prop. 1.6; the e-slice in FRONTIER §2). Cite it. The new content is only the choice
`d=kG`, with a and G sourced from `gcd(X,m)` through `M=nX−m`. That content is elementary, so it supports a NULL triage and
not a mechanism claim. The §0 "Result" phrase "turn failed Type II starts into Type I triples" overstates the link (a).

**(e) Minor.**
* State `(X,k)=1`, `N>0`, and the one-line proof of "R>0 ⇒ n<k".
* Replace "one of the two representatives −k<R<k" by the sharper `−k/4<R≤k/3+1/12`, which says which representative it is.
* F3's "exhaustive payment dichotomy" is not defined in §1: point to it or drop it.
* F2 and F4 are fine.
* "No sign has been changed on a denominator" is rhetoric.

## 4. Labels, scope and falsifiers

"§1 PROVED, elementary" is correct after the typo fix. The scope ("sufficient condition at one prime; no ES or large-prime
proof") is correct and honest. Triage NULL is agreed, and given (d) it should not rise.

The falsifiers pass:
* Squares: by the corrected F1 (§3c), the test never fires.
* 8/p and composites: the argument is pointwise.

No STATUS, FRONTIER or WAVES change is warranted.

**Required fixes, by location:**
1. §1 proof, "QR≡−1/(4n)": change it to "+1/(4n)".
2. §0 Result, the title and §1 "u is any root": restate as `R≡−X/Q`, and add the Jacobi remark (§3a).
3. F1: replace it with the transfer-level argument (§3c).
4. §0 Label or §1: cite the ET Type I parametrisation and the e-slice (§3d).
5. §1 "Conversely … exactly": scope it to family (1), or relax the test to `Ga|gcd(X,m)` (§3b).
