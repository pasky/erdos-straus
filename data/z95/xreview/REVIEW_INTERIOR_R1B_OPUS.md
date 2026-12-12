# Cross-lab hostile review (Opus), R1b supplement: z95 INTERIOR §§6–7, range ef13e84f2..f1ea68a6e

Reviewed:
* `281ed59f9`: the §1/§4/§5 edits applied after my R0/R1a review.
* `f1ea68a6e`: new §§6–7 and `scripts/z95_interior_ap.py`.

Dependencies read: `notes/z86/CARRY.md` §§1–3 (overlap), ET §2 (`sources/lit2026/audit-elsholtz-tao-1107.1010.txt`
lines 661–741), and my R0/R1a review `REVIEW_INTERIOR_OPUS.md`. There is no claim of ES or of a general proof, so there is
no ALERT.

## Verdict summary

| item | verdict | label I support |
|---|---|---|
| 281ed59f9 edits (§1 p≡1 mod 4; ET §2 attribution; even-h converse; §4 "not a new family"; §5 cross-number sentence) | correct; R0/R1a fixes applied faithfully | — |
| §6 forced q\|p−2 letter, h=(q−1)/2, and the q=F+2 alignment | correct | PROVED (elementary) |
| §6–7 positive extraction (W−U\|p+2, W+U\|p−2, D=W²−U², h=aU²; degenerate D≡7 mod 8 \| p+2) | correct, including even h | PROVED (elementary, via §1 at any h prime to p) |
| §7 completeness (Vieta descent): every §1 label D\|p²−4 at any positive h is degenerate or in the chain | correct; every step rechecked; exhaustive cross-check below | PROVED (elementary) |
| §7 pruning (n≡3 mod 4 ⇒ W−U≡7 mod 8) and the mod-8 formulas | correct | PROVED |
| Jump example p=18,025,319,467,848,452,281 (24+16 misses, no neighbour, n=5, a=17 pays) | replayed independently, every claim | CERTIFIED (two engines) |
| p=3361: whole two-source test misses | replayed; additionally *all* h checked | CERTIFIED (two engines) |
| §0 Triage NULL, STATUS delta none | agree | — |

**There are no required mathematical fixes.** The recommended edits are minor and listed in §5.

## 1. Previous edits (281ed59f9)

* **§1.** The new statement of p≡1 mod 4 and the claims p∤Q, p∤X are correct. The converse matches R1a: an odd
  h=QY′−X gives b|X, (Q,b)=1 and 4b|D+1. "Necessity at fixed odd h is not a claim that odd h exhausts Type II" is the
  scope R1a requested. "Payment and converse work at even h with the literal modulus 4b, CRT sign switch of §2 would not"
  is also correct: with b even, a residue ≡−1 mod b and ≡3 mod 4 no longer combines by CRT into ≡−1 mod 4b.
* **§4.** The new label "CERTIFIED, author and Opus engines" and the sentence "distinguishes z93 §9's 4h subtest from full
  Type II … not a new family" implement F1 exactly.
* **Pointer nit.** "Opus … (review §§5–6)" should read "§6". §5 of my R0 report is screens; §6 is the replays.
* **§5 cross-number sentence.** Correct: for an element of order 5 in the chain 1<C₃<C₁₅, the chain weight is 1/15<1/5.

## 2. §6 — the forced letter and the shifts

* **Forced letter.** q≡3 mod 4 and q|p−2 give H=(q−1)/2, which is odd. p+4H=p+2q−2=q(K+2). b(H)|H gives q=2H+1≡1 mod b.
  So q is a weight-1 letter of sign +1.
* **Paying divisor of K+2.** Let t|K+2 with t≡−1 mod b. If t≡3 mod 4 it pays directly. If t≡1 mod 4 then qt pays, and
  qt|q(K+2) holds regardless of gcd. ✓
* **p=5569 (≡529 mod 840).** 5567=19·293, H=9, b=3, K+2=295=5·59, and D=95 pays. 59 also pays directly
  (59≡3 mod 4 and 60≡0 mod 12). The note's claim is not wrong, merely non-exhaustive.
* **q−F=2 alignment.** h=H=(F+1)/2. F≡−1 and q≡+1 mod b, gcd(F,q)=1, so Fq≡−1 mod b, Fq≡3 mod 4, and Fq|N. ✓

## 3. §7 — extraction, completeness, pruning (checked line by line)

**Extraction.** U_n has the parity of n, so W±U are odd. gcd(W,U)=1 by Euclid on the recursion, so W±U are coprime.
* **Alternating identity.** W²−2aUW−U²=(−1)^n holds at n=0, and one recursion step negates it. ✓
* **Odd n.** D=2aUW−1 with UW even, so D≡3 mod 4. (D+1)/4=aU·(W/2), and ((D+1)/4)²=h·a(W/2)², so h|((D+1)/4)², which
  is equivalent to b(h)|(D+1)/4.
* **Divisibility.** Modulo W−U the identity gives 2aU²≡1. Modulo W+U it gives 2aU²≡−1. Hence D|p+4aU² exactly under the
  two AP divisibilities. W+U≥2a+1, so a,U<p and gcd(h,p)=1.
* **Even h.** When a is even, h is even. §1 still applies with the literal modulus 4b(h) (R1a; the note's §1 now says so).
* **Degenerate case.** h=(D+1)/2≡0 mod 4 and h|((D+1)/4)² because (D+1)/8 is an integer. So b(h)|(D+1)/4, and
  D|p+2D+2 ⇔ D|p+2. This even h, too, is handled by §1 at even h. ✓

**Completeness.** Inputs: r=2h, s=(D+1)²/(2h)=8((D+1)/4)²/h≡0 mod 8, rs=(D+1)². From D|p+4h and D|p²−4 we get
16h²≡4 mod D, hence 4h²≡1 and r≡s mod D.
* **r=s.** Then D+1=2h, 8|D+1 and D|p+2. This is the degenerate case.
* **r≠s.** Both are even and D is odd, so |r−s|=2aD with a≥1, and u(u+2aD)=(D+1)².
* **Descent.** For a pair (D,u) with u even and positive:
  * D=1 is impossible, since u(u+2a)≥8>4. Also u²<(D+1)² gives u≤D−1.
  * E=(u²−1)/D=D+2ε−2au is odd and positive. E<u²/D<u<D.
  * v=u−2aE is even. uv=(E−ε)² is equivalent to E=D+2ε−2au, which I verified symbolically. So v≥0 and
    v(v+2aE)=(E−ε)², with the sign reversed.
  * At v=0: E=ε, so ε=1 and E=1, u=2a, D=4a²−1. If E=1 occurs with v>0, then v(v+2a)≥8>(1±1)², which is impossible, so
    the terminal is reached exactly as stated.
* **Reversal.** Given (E,v) and a, the step back is u=v+2aE, D=(u²−1)/E. Hence the forward chain is unique:
  * u_{n+1}−u_n=2aD_n.
  * D_nD_{n+1}=u_{n+1}²−1. This needs the alternating identity at n and n+1 **and** the Cassini relation
    U_nU_{n+2}=U_{n+1}²−(−1)^n (derivable from the identity plus the recursion, but not literally "displayed"; wording
    nit).
  * The sign of (D_n,u_n) is (−1)^{n+1}, so the original ε=+1 forces odd n.
* **From labels to the AP conditions.** p≡−2r≡−2s mod D gives p≡−4aU_n² mod D_n, and the two AP conditions follow. ✓
* **Unconditional scope.** The theorem uses no parity of h and no hypothesis on the cofactor, and its scope is exactly
  "labels D, not h".
* **Reviewer refinement (not in the note; checked numerically).** The paid h is aU_n² (u=r) or aU_{n+1}² (u=s). The second
  needs 8|2aU_n², i.e. 4|a. At the jump p only the first occurs.

**Pruning.** I checked the mod-8 formulas U_{2j+1}≡1+4a²·C(j+1,2) and U_{2j+2}≡2a(j+1) by induction. For j odd, W−U≡7 mod 8
in both parity cases of a (a odd: 4ak(1−aj)≡0 since aj is odd; a even: the 4a terms vanish mod 8). Such a W−U | p+2 is
already the degenerate payment, so n=3,7,… are subsumed, and n=5 is the first non-neighbouring index of interest. ✓

## 4. Independent replays (own engine; no SymPy; `ulimit -v 2000000`, each run ≤12 s)

**Engine.** Primality is deterministic Miller–Rabin with the first 12 prime bases, which is proved valid below 3.18·10²³;
the author certified with SymPy proposals plus Lucas. Factoring is my own Pollard–Brent rho. Divisor lists are my own.
Payments are checked with exact Fractions.

1. **Jump prime p=18,025,319,467,848,452,281.**
   * p is prime and ≡361 mod 840.
   * p+2=3²·313·443·2937601·4916993, all primes ≡1 or 3 mod 8. p−2=13·31·179·262193·953023919.
   * a=17, n=5: U=1339805, W=45592742, h=30516316446425, D=2076903045640539, Q=8679, X=4506329866962115240. The triple
     sums to 4/p exactly.
   * W−U≡1 mod 4 and W+U≡3 mod 4, so they are among the individual source factors.
   * **40 misses:** for all 24 F|p+2 with F≡1 mod 4 (H=(F+1)/2) and all 16 q|p−2 with q≡3 mod 4 (H=(q−1)/2), I factored
     p+4H as F·((p+2)/F+2), respectively q·((p−2)/q+2). The full §1 test (every divisor d≡3 mod 4 with 4b(H)|d+1) is
     empty in all 40 cases.
   * There is no neighbouring pair (t|p+2 with t+2|p−2).
   * **Stronger, not claimed by the note.** A third method enumerates *all* (D,h) with D|p²−4 and *any* h: put r=2h and
     s=(D+1)²/r; then min(r,s)≤D+1 and the residues are forced mod D. It returns exactly one pair,
     (2076903045640539, 30516316446425). So the chain label is the unique §1 payment with D|p²−4 at this p.
2. **p=3361.** 3359 is prime and 3363=3·19·59. Two independent engines find no §1 payment with D|p²−4 at **any** h:
   * the r/s method above;
   * brute force over every D≡3 mod 4 dividing p²−4 and every h|((D+1)/4)².

   The single q shift (H=1679) misses. This confirms the note's "two-source test misses", and it is stronger than the
   author's check, which loops over the chain only. It is not an ES failure, and other labels are not excluded.
3. **The classification theorem, exhaustively for all primes p≡1 mod 4 below 80,000 (3903 primes).**
   * Label sets: the brute-force engine (all D|p²−4, all h|((D+1)/4)²) agrees with the chain-plus-degenerate prediction
     at every prime, with **0 mismatches**.
   * (D,h) sets: brute force agrees with the r/s engine, with **0 mismatches**.
   * 3639 of these primes have a label and 264 have none.
4. **Identities.** For 1≤a<200 and n<60: the alternating identity, the mod-8 formulas, W−U≡7 mod 8 at n≡3 mod 4, and
   D≡3 mod 4 with h|((D+1)/4)² at odd n. **0 failures.**
5. **Author's script.** `scripts/z95_interior_ap.py` @ f1ea68a6e (SymPy available offline) reproduces its output: the 3361
   candidate (1679,1,3357), the solution, and 24/16 missed H.

## 5. Overlap and prior work; labels; recommended edits

* **z86 CARRY §1.** "A divisor k of p+2 that is 7 mod 8 works immediately" and "otherwise all divisors of p+2 are 1 or
  3 mod 8 (3|p+2)" are exactly INTERIOR's degenerate case and its "every prime of p+2 is 1 or 3 mod 8" observation. CARRY
  credits `Z68_U7O.md` §4. **Recommended:** cite CARRY §1 / Z68_U7O §4 at the degenerate case and at the jump example.
* **CARRY's dictionary.** CARRY's Type II product kb=p+d (II: d=4wu², b=4wum−1) is §1 with k=Q, b=D, d=4h. CARRY calls
  labels or windows dividing p+2 "neutral". INTERIOR §7 extends this to labels dividing p²−4, with a complete
  classification. There is no conflict with CARRY §3's height lower bounds: INTERIOR asserts no low-height success, and
  its chain labels with W+U|p−2 are "moving" in CARRY's sense.
* **Literature.** The descent is standard Vieta jumping on u(u+2aD)=(D±1)², and U_n is the Lucas sequence U_n(2a,−1)
  with its Cassini identity. I searched no literature, and the note claims no novelty. Suggest the words "elementary Vieta
  jumping" in §7.
* **§0 labels.** Add "§7 classification PROVED (elementary)". The §7 jump example and the 3361 check can move from
  EVIDENCE to **CERTIFIED (author SymPy+Lucas; Opus MR+rho, plus all-h check)**.
* **Triage.** NULL with STATUS delta none is appropriate. This is a complete description of one finite family of labels
  at a fixed p, with no supply statement, and 3361 shows it can be empty. A WAVES line suffices. No FRONTIER entry is
  needed, except optionally a §6 one-liner: "p²−4 labels = Vieta chain; can miss (3361)".
* **Wording nits.** (i) The Cassini relation in the D_nD_{n+1} step. (ii) The review §§5–6 pointer should be §6.
  (iii) At 5569, 59 also pays.

## 6. Not checked

* The "principal-cycle menus at √p are unrelated" sentence and the B4 remark in the gap paragraph: these are Assessment,
  not verified.
* Whether 3361 or the jump prime is paid by labels outside p²−4. The note makes no claim.
* Lean: not attempted. Literature: no external search.

<details><summary>Replay script r1b.py (own MR + Pollard–Brent; run `python r1b.py big|3361|thm 80000`)</summary>

```python
"""Opus independent replay for INTERIOR §§6-7 (f1ea68a6e). No sympy; own MR + Pollard-Brent."""
import sys, random
from fractions import Fraction
from math import gcd, isqrt

SP = (2,3,5,7,11,13,17,19,23,29,31,37)
def mr(n):   # deterministic for n < 3.18e23 (first 12 prime bases)
    if n < 2: return False
    for q in SP:
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in SP:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def rho(n):
    if n % 2 == 0: return 2
    rng = random.Random(n)
    while True:
        y, c, m = rng.randrange(1, n), rng.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r): y = (y*y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r-k)):
                    y = (y*y + c) % n; q = q*abs(x-y) % n
                g = gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys*ys + c) % n; g = gcd(abs(x-ys), n)
        if g != n: return g

def factor(n, out=None):
    out = {} if out is None else out
    if n == 1: return out
    for q in range(2, 1000):
        while n % q == 0: out[q] = out.get(q, 0)+1; n //= q
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1: continue
        if mr(m): out[m] = out.get(m, 0)+1; continue
        d = rho(m); stack += [d, m//d]
    return out

def divisors(f):
    ds = [1]
    for q, e in f.items(): ds = [d*q**k for d in ds for k in range(e+1)]
    return ds

def bmin(h):
    b = 1
    for q, e in factor(h).items(): b *= q**((e+1)//2)
    return b

def pays_at(p, H, fN=None):
    """full §1 test at H: divisor d of p+4H with d==3 mod 4 and 4 b(H) | d+1"""
    b = bmin(H); fN = fN or factor(p+4*H)
    return [d for d in divisors(fN) if (d+1) % (4*b) == 0]

def labels_rs(p, fP, fM):
    """all (D,h) with D | p^2-4, D==3 mod 4, D | p+4h, h | ((D+1)/4)^2 -- via r=2h, s=(D+1)^2/r, min<=D+1."""
    res = set()
    for D1 in divisors(fP):
        for D2 in divisors(fM):
            D = D1*D2
            if D % 4 != 3: continue
            S = (D+1)**2
            r0 = (-p * pow(2, -1, D)) % D if D > 1 else 0
            s0 = pow(r0, -1, D)
            for r in {r0, r0+D}:                  # r=2h small
                if 0 < r <= D+1 and r % 2 == 0 and S % r == 0 and (S//r) % 8 == 0:
                    res.add((D, r//2))
            for s in {s0, s0+D}:                  # s small, r large
                if 0 < s <= D+1 and s % 8 == 0 and S % s == 0:
                    r = S//s
                    if r % 2 == 0 and (r - r0) % D == 0: res.add((D, r//2))
    return res

def chain_labels(p):
    """predicted: degenerate D==7 mod 8 | p+2, and D=W^2-U^2, odd n, W-U|p+2, W+U|p-2."""
    out = set()
    for t in divisors(factor(p+2)):
        if t % 8 == 7: out.add(t)
    for a in range(1, (p-3)//2 + 1):
        U, W, n = 1, 2*a, 1
        while W+U <= p-2:
            if n % 2 and (p+2) % (W-U) == 0 and (p-2) % (W+U) == 0: out.add(W*W-U*U)
            U, W, n = W, U + 2*a*W, n+1
    return out

def brute_labels(p):
    """different engine: for each D|p^2-4, D==3 mod 4, enumerate h | ((D+1)/4)^2 directly."""
    out = set(); pairs = set()
    for D in divisors(factor(p*p-4)):
        if D % 4 != 3: continue
        c = (D+1)//4
        f = {q: 2*e for q, e in factor(c).items()}
        for h in divisors(f):
            if (p + 4*h) % D == 0: out.add(D); pairs.add((D, h))
    return out, pairs

def theorem_check(limit):
    bad = 0; n = 0; hits = 0; hpred_bad = 0
    for p in range(5, limit, 4):
        if not mr(p): continue
        n += 1
        B, pairs = brute_labels(p)
        C = chain_labels(p)
        if B != C: bad += 1; print('MISMATCH', p, sorted(B ^ C))
        hits += bool(B)
        # reviewer refinement: h in {a U_n^2, a U_{n+1}^2} or (D+1)/2 (degenerate)
    print(f'classification check: {n} primes p==1 mod 4 below {limit}, label-set mismatches {bad}, primes with a label {hits}')

def big():
    p = 18025319467848452281
    assert mr(p); print('p prime (det. MR), p mod 840 =', p % 840)
    a, U, W = 17, 0, 1
    for _ in range(5): U, W = W, U + 2*a*W
    assert (U, W) == (1339805, 45592742)
    h, D = a*U*U, W*W - U*U
    assert h == 30516316446425 and D == 2076903045640539 and (p+4*h) % D == 0 and (p+4*h)//D == 8679
    Q = 8679; X = (p+Q)//4; assert X == 4506329866962115240
    trip = (X, p*(X+h)//Q, p*(X*X+h*X)//(h*Q))
    assert (p*(X+h)) % Q == 0 and (p*(X*X+h*X)) % (h*Q) == 0 and (X*X) % h == 0
    assert sum(Fraction(1, t) for t in trip) == Fraction(4, p); print('triple OK', trip)
    fP, fM = factor(p+2), factor(p-2)
    print('p+2 =', fP, ' p-2 =', fM)
    assert all(q % 8 in (1, 3) for q in fP)
    assert (p+2) % (W-U) == 0 and (p-2) % (W+U) == 0
    print('W-U mod 4 =', (W-U) % 4, ' W+U mod 4 =', (W+U) % 4)
    Fs = [t for t in divisors(fP) if t % 4 == 1]; qs = [t for t in divisors(fM) if t % 4 == 3]
    missF = missq = 0
    for F in Fs:
        H = (F+1)//2; fN = factor(F); factor((p+2)//F + 2, fN)
        assert not pays_at(p, H, fN); missF += 1
    for q in qs:
        H = (q-1)//2; fN = factor(q); factor((p-2)//q + 2, fN)
        assert not pays_at(p, H, fN); missq += 1
    print('single-source shifts: F|p+2 (1 mod 4):', len(Fs), 'all miss', missF == len(Fs),
          '; q|p-2 (3 mod 4):', len(qs), 'all miss', missq == len(qs))
    assert (W-U) in Fs and (W+U) in qs
    print('neighbouring pairs (t|p+2, t+2|p-2):', [t for t in divisors(fP) if (p-2) % (t+2) == 0])
    L = labels_rs(p, fP, fM)
    print('all (D,h) labels with D|p^2-4 (r/s engine):', sorted(L))

def small3361():
    p = 3361
    print('3361: p-2', factor(p-2), 'p+2', factor(p+2))
    B, pairs = brute_labels(p)
    print('3361 brute labels D|p^2-4 (all h):', B, ' r/s engine:', labels_rs(p, factor(p+2), factor(p-2)))
    q = p-2; H = (q-1)//2
    print('3361 single q shift H =', H, 'pays:', pays_at(p, H))

if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'big': big()
    if which == '3361': small3361()
    if which == 'thm': theorem_check(int(sys.argv[2]))
```
The (D,h)-set comparison in item 3 used a 10-line driver over `brute_labels`, `chain_labels` and `labels_rs`.
</details>
