# Hostile cross-lab review D of z128 DEFECT (Opus 5.5 on Astra work)

Target: `notes/z128/DEFECT.md` at `3f049a168`. I read the full note and the diff `0d875105d..3f049a168` (commits
`f09cd37a7`, which adds the §0 addendum and §4, and `3f049a168`, which fixes the unit support in §3). The diff
touches only the note, with no scripts or data. Context read: REM §§1,4,5 (`notes/z121/REM.md`), BANK §0
(`notes/z127/BANK.md`), LIT_SCOUT §2 (for the GRH label convention), and RETUNE §§1–4 **from the sibling branch** at
`7fd677bff`, because it is not in the tree at `3f049a168` (see F1).

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and scope wording. I found no mathematical error in §§1–4.
There is no CLAIMED proof and no major flaw. **Triage: NULL** (agree). **STATUS delta: none** (agree).

## 1. Line-by-line checks (by hand, then replayed numerically)

**§1 supply.**
* The orientation for `gcd(4Gd h₀−1,k)=1` works prime by prime: both `±h₀` failing at an odd `l|k` would force `2≡0`.
  Fine for nonsquarefree k as well.
* For prime `k≡−p mod 4Gd`: `(−p/k)=−χ(k)=1` and `(G/k)=(−k/G)=(p/G)=χ(G)=1`, so the root exists and `Gd|X`.
* `F≤exp(.00002J)` by PNT. "At least half the divisors G": `G↦χ(G)` is a character on the divisor group.

**§2 algebra.** Hand-verified:
* `kC=X+Gd²h²` and `kt=I+dh²`; identity (3); reducedness via `l|h,t ⇒ l|I`; credit `gcd(dh,dI)=d`.
* `I′` is integral: `dh(4Gp+b²)≡p+dhb² mod m`.
* `k′=4GdhI′−p=I′+dhb²`, `C′=Gdh`, `t′=1`; identity (4); `(I′,b)|p`.
* REM: `w=dh²`, because `k(qI−pt)=dh²(4GdI−p)=dh²k`. Also `r=4vw−q=qQ−4vtp`, `w′=dhb²`, `r′=4w′−m`, and
  `r′/r<b²/(mh)`.
* `b/h<8Gd·e^{−.001J}≤e^{−.0008J}`.
* Signs: `χ(q)=χ(G)χ(k)` comes from `kq≡4Gd²h² (p)`. For `χ(m)=−1`, `(G/m)=(−1/G)(−1)^{(G−1)/2}=1` at
  `m≡−1 (4G)`, `(m−1)/2` is odd, and `(−Gp/m)=1`.
* The RETUNE §4 test at `d=1` (`m|4Gp+b² ⇔ m|p+4Gh²b²`) matches RETUNE §4 (7) with `G′=G, w=b`.

**§3 analytics.** Checked to order of magnitude:
* `m=(L^{20})^{J(1+o(1))}=p^{.1+o(1)}`.
* `(L^{−9})^J=p^{−.045}`, `(L^{−9})^{7J/8}=p^{−.039375}`, `P≤p^{.0125}`, and `J!(log L/Y)^J=p^{−.095+o(1)}`.
* The `3f049a168` fix is correct and needed. The equality `P(class)=(1+o(1))/φ(A)` requires every draw to be a unit
  modulo A, so A must be supported on excluded primes. Otherwise only the upper bound holds, because the principal
  term is `≤1`. Each later use matches the right version:
  * the M-class, the Bonferroni moduli `Ma` with `a|X`, and the J−2 repeat bound need equality and use excluded
    supports;
  * the Fourier step modulo PM, where P is a product of draws, needs only the upper bound, and the note now says so.
* The Bonferroni lower bound is valid: truncation is odd, and the tail is `(O(log log L))^{100log L}/(100 log L)!`.
* Middle primes cost `O(L^{−4})`. Large primes cost `≤100·p^{.005−.01+o(1)}`.
* Fourier step:
  * the sign-averaged coefficient is exactly `∏|cos(2πj z_r (Nm/r)^{−1}/r)|`;
  * `E|cos|≤√((r−2)/(2(r−1)))<1/√2`;
  * the product of means, using the CRT upper bound and nonnegativity, gives
    `≤2^{−(J/16)(1−o(1))}=e^{−.0433J}`.
* The Erdős–Turán step and the interval length `e^{−.001J}/N≫e^{−.005J}` hold. Using `b=1+N[(z−1)/N]_m` to get
  `(b,Gd)=1` for free is a neat device and correct.

**§4 two transfers.** Hand-verified:
* `X` is odd, since `k≡3 (8)`. Hensel lifting works because `−4p` is a unit QR mod k. At least one root has `k∤4h−1`.
  For h odd, `m≡3 (8)`, so the m-class mod `8k²` is a unit class.
* `4kH≡4kh₀ (k²)`, so `H≡h₀ (k)`.
* `I=(k+h²)/4` exactly, from `p=(kQ−h²)/4`.
* Middle level: `k″=4HI−p=(p+4H²h²)/Q=(ph²+(k+h²)²/4)/k>p`.
* All three identities hold, and the three credits are exact (`1`, `H`, `h`).
* Sieve equivalences: `l|X: l|H ⇔ h²≡3k`; `l|4p+k: l|h ⇔ l|(H,h)`; `l|(H,m) ⇒ l|64p+1+16k`.
* Support intersection: `3p`. At most one class is removed at 3, so no prime is killed, and the survival product is
  `≫(log L)^{−2}`.
* REM: the h²-site has `w=kH−p=I`, `r=kQ−4p=h²`, and both diagonals negative.
* Rebound: `r_v=v(k+h²)−k`, with `m|4Hv−1`.
* Successor: `z=SW=h²b²=UV` and `4z≡−p (m)` (REM §1 (1)). It is a legal reset, because `m|kQ_v`, and REM §5 imposes no
  further link (`4bz≡r` mod m is automatic).

**Toy replay** (EVIDENCE for the algebra only, not for the asymptotics). I used a pure-Python script in a
`mktemp -d` scratch directory, under `ulimit -v 2000000`, running in 22 s. It is not committed, as instructed;
sha256 prefixes: toy `bbc4180482feb565`, sieve `79bc3cbf85e8d4ab`.
* **§2:** 1,174 instances at 60 primes `p≈10⁷`, `p≡1 (8)`.
  * Inputs: `k` prime, `≡3 (4)`, `χ(k)=−1`; `G∈{1,…,35}` with `χ(G)=1`; `d∈{1,3,5,7,9}` (582 instances have
    `d>1`); h the first admissible lift with m squarefree; b the least root.
  * Every instance passed (3), (4), reducedness, the exact credits `Gd→Gdh`, `k′` (both forms), `w=dh²`, `4mw<r≤8mw`,
    `m|Q`, `w′=dhb²`, `χ(q)=χ(m)=−1`.
* **§4:** 480 full chains at 80 primes `p≈10⁹`, with k prime `≡3 (8)`, `χ(k)=−1`. Every chain passed:
  * the three identities, the reduced numerators `H²,h²,b²` and the credits `1,H,h`;
  * `H≡h₀`, `k″>p` and the exact `k″` formula;
  * REM `w=I`, `r=h²=kQ−4p`, `χ(Q)=−1`, the rebound `r_v` formula and `w‴=hb²`.
* **§4 sieve equivalences:** 90,080 `(p,k,h)` triples, 0 failures.

## 2. Challenges and required fixes

**F1 (form, required). Dangling dependency.**
* The problem: at `3f049a168` the file `notes/z128/RETUNE.md` does not exist. It lives only on
  `side-agent/z128-retune` (`75851eccb`, `7fd677bff`), which is not an ancestor. The note leans on RETUNE for:
  * the (credit, cost) notation (§1, header of §2);
  * the all-lift minimum (§0 Scope, Limit);
  * the §4 residue test.
* Fix, either of:
  * merge RETUNE first, or together with DEFECT;
  * or pin `RETUNE.md@7fd677bff` and restate the two facts used. These are the definition `d=gcd(u,x/G)`, `h=u/d`,
    and RETUNE §4 (7).

**F2 (scope, required). §0 addendum.** Add two disclosures, both now only implicit in §4:
* **(a) The first lift is inflated.** `H∼p/k` is a deliberately inflated lift. It is not a compact BANK start
  (`Gu²≫p`), and the REM activation fails at its width `H²`, which the note says only in the last paragraph.
* **(b) The credits are not cumulative.** The credit goes `H→h`, not `H→Hh`. So the second change is **not** a RETUNE
  transition, which requires `D_i|D_{i+1}`. "Full transfer" here means only that each unpaid cofactor becomes the next
  credit exactly.

Without these, the phrase "two successive full transfers" can read as a RETUNE-style chain of length 2 in which the
debt is reduced.

**F3 (clarity). §4, "For H integral with …".** The sentence order runs backwards, because H is defined from h.
Suggested reading: "to make H integral with `H≡h₀ mod k` (so `4H²≡−p mod k`), impose …".

**F4 (clarity). §4, `(H,h)=1`.** The note requires it but never uses it. No identity, reducedness or credit
computation needs it, and the middle credit `gcd(Hh,HI)=H` holds regardless. Either state its purpose (for example,
disjoint prime support between successive debts) or drop it. Dropping it would also remove the `4p+k` sieve class at
`h≡0`. The `4p+k` exclusion from the draws would still be harmless.

**F5 (wording). §4 REM paragraph.**
* "drop … to §2's successor at m" is a misnomer. §2's successor of the **middle** row would sit at `4Hh−1∼p^{1.1}`.
* What is meant is the site of the (h,b) row in §2's shape with `G=d=1`, `(S,T)=(h,1)`, `(I,B)=(I‴,1)`.
* Say so, and note that `r′=4hb²−m>h²` at the scales used (`b≈4h e^{−.001J}`). Otherwise "Nor is the net change a
  decrease" reads as possibly an inequality the other way.

**F6 (minor). §4, the exceptional set.**
* §3 states the Markov/Fourier exceptional set as `o(1/log L)`. §4's survival is only `≫(log L)^{−2}`, so "the same
  root estimate" needs `o((log L)^{−2})`.
* This holds, since the actual bound is `e^{−.015J}`. Write that bound explicitly rather than inheriting `o(1/log L)`.

**F7 (optional). Limit paragraph.**
* "density sum `≤log L+O(1)`, product `≫L^{−2}`" is true but needlessly crude. The truth is `φ(X)/X≫1/log L`.
* Harmless, because only `exp(O((log L)²))` matters.

**F8.** Update the Review line with this file (and any sibling reviews).

## 3. Stress points that held

* **Middle level `>p`.** RETUNE §1 states the notation for `0<k<p`, but RETUNE §4 itself drops `k′<p`, and the
  identities need only `p∤k′`. This is disclosed.
* **Probability bookkeeping when `k²≍Y`.** In §4 the conditioning modulus `8k²≍L^{20}` is comparable to the size of
  the draws. This is harmless, since the GRH bound is modulus-uniform up to `p²` and `k` is excluded.
* **Removing two classes at small primes.** Only `l=3` has `l−1=2`, and there at most one class is removed. The
  forbidden class `m≡0` (when `48k≡1 (l)`) is already excluded by `(m,X)=1`.
* **Independence of the retained cosines from the M-digit.** This was handled correctly via the CRT upper bound
  modulo PM.

## 4. Coverage and what was not checked

* **Checked:** everything in §1 above.
* **Not checked:**
  * the GRH explicit-formula constants, beyond exponents;
  * the proofs of REM §4 and UNWIND §9 activation/compulsion (used as black boxes);
  * RETUNE beyond §§1,4 notation;
  * any numerical onset (none is claimed);
  * priority;
  * BANK §8 beyond its use as a source of starts.
* Toy sizes do not exercise the asymptotic inequalities: about 24% of toy §4 chains had `r′≥r_v`, because b was the
  least root rather than one in the short window.
