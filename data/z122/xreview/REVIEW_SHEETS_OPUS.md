# REVIEW_SHEETS_OPUS — hostile cross-lab review of z122 `notes/z122/SHEETS.md` at `7dd74e0dc`

Reviewer: Claude Opus (Pi side agent `z122-rsheets`), independent of the Astra author.
Object: `git show 7dd74e0dc:notes/z122/SHEETS.md` and `scripts/z122_sheets.py` (the whole diff `b417d43b5..7dd74e0dc`; there is no `data/` part).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. The finite traps, the Schinzel-H admissibility certificate, §3,
the counting bound (3), the §4 converse and the §5 theorem all check line by line. The fixes are about labels and scope in §0
and §5, plus one heading. One fix strengthens the scope statement with new evidence: releasing S kills both traps at once
(F6). **No CLAIMED proof of ES, and no major flaw.** Agreed triage: **METHOD-CX / BARRIER-SCOPED**, at most one FRONTIER §6
line, STATUS delta none.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| author replay | `(ulimit -v 680000; timeout 30 uv run … scripts/z122_sheets.py)` on the committed script | both rows `OK` (10/25/30 and 9/22/26), 0.5 s |
| §2 traps, from the prose of §1 | **my own sympy engine** (App. A). It does not use the authors' `DATA` table. Least labels by brute progression scan; BFS from q over *all* odd divisors d>1 with χ(d)=−1 of the launching inventory; full divisor tests on all three faces at every launch label, at every marker ≡3 (4), and at 3 and 15 | marker sets {17, 75307, 22817239, 25676447} and {29, 10659479, 1055146231, 1055288357}; launch labels 351,303,1510431,354834423,195170175 and 75,99,36384355,2984653939,2984085435, as in the table (k,h,l,B,C); **10 and 9 tested labels, no payment**. The smallest paying label is k=7 at both p₀ (X face for g=2, Y face for g=1), so both are soluble |
| §2 Schinzel H, from scratch | sympy rebuild (App. B). The tails R(p₀) are taken from `DATA` as proposals and re-verified: prime, dividing N(p₀). M is recomputed (10⁹⁹ and 10¹⁰⁸). Each polynomial's integrality, positive LC, primitivity and irreducibility checked with `factor_list`; duplicates removed. Absence of a fixed prime divisor checked **directly** for every prime ℓ≤200 (above the degrees 30 and 26), and for ℓ>deg by primitivity. Rational-root test at every moving label and face redone with exact rationals. Fixed labels: tail slopes ≡0 mod f, and f divides M | **25 and 22 distinct polynomials of total degree 30 and 26**, as claimed. Duplicates: a=X_k-tail, b=Y_h-tail=X_B-tail, c=X_C-tail. No tail equals p on a face where p is a divisor. All checks pass |
| family structure at t=1,2 (p=p₀+Mt, not prime) | least X/Y labels recomputed by CRT, Jacobi signs of all r<q, q, a, b, c; inventory identities X_k=gqa, Y_h=gqb, Y_l=gac, X_B=g d_b b, X_C=g d_c c; the hit pair at 7 or 19 | all match the polynomial labels |
| §1 decoding (opposite divisors) | re-derived: (ku−N)(kv−N)=N², (k,N)=1 on all three faces, D | N² ⇔ D=N·d₁/d₂; both factors positive | correct |
| §3 | by hand: L≡15 (24), X_L, S_L, identity (1), χ(S_L)=−χ(q+d), the two d-ranges, the count, disjointness, q<√p+1 | correct |
| §4 (3), its divisor version, the converse | by hand: ≤9f paying labels; ω≤6H per integer <p⁴; one class mod m per inventory; harmonic sum ≤4H; step ratio 216/1000 (divisor version exactly 1/2, so the geometric sum is 2, which still matches 18Af); converse e-system, CRT mod 3T, k′≡15 (24), k′≤48RT<p³, reciprocity for T|x including the case 2|x | correct |
| §5 | by hand: GRH twisted PNT error, removal of R|b, progression length ≫p^.26, Burgess r=50 (threshold (r+1)/(4r)=.255<.26; saving p^{−.0001}·log p), L>0, L<p³, p∤L, R∤X_L,Y_L, product ≍p^{6.88} so ≤9 big primes, greedy 1/21, discard count p^{.69+o(1)} | correct |
| stress (EVIDENCE, new) | App. C: the same least-lift rules, but each launch label's S inventory is also used as a marker source | **both trap primes pay within 5–6 launches** (F6) |

**Not checked:**
* the statement of Elsholtz–Tao Prop. 1.7 (from memory, f(p)≪p^{3/5+O(1/log log p)}; consistent with the repo's earlier uses);
* the Lean-GRH status (taken from z84 `LIT_SCOUT` §2);
* Hu/OAI26 (taken from z108 `HU` §§0,4);
* z86 `CARRY` §5 (not opened). Only z121 `PIVOT` §6 was opened, to confirm the identification of the g=2 rule;
* actual prime specializations of the families (these would need Schinzel H). Specializations at t=1,2 were checked structurally only.

## 2. Line-by-line notes and challenges

**§1.**
* The rule is precise enough to implement without ambiguity, and my engine reproduces the authors' labels exactly.
* "every odd negative divisor" includes composite divisors. In both traps the only odd negative divisors are the four
  primes, since χ(qa)=χ(ac)=+1. I enumerated all divisors, not only primes.
* The identification with PIVOT §6 checks: least r≡5 (8) with 3Cr≡−P mod ℓ gives k=3r, the least label ≡15 (24) with
  ℓ | X_k (II) or ℓ | Y_k (I).

**§2.**
* "Every moving label is affine in p with nonzero constant term, hence prime to sufficiently large p": true, as a
  statement about p∤f.
* The script reads off quadratic coefficients from three values without asserting degree ≤2. This is safe by construction:
  sides of affine labels have degree ≤2, which my sympy `Poly` rebuild confirms. A one-line assert would make the script
  self-standing (optional).
* The rational-root argument is sound. If f=αt+β and G is a divisor sum of degree n, then α^nG(t)≡α^nG(−β/α) mod f(t) over
  ℤ, so f(t) | G(t) infinitely often forces G(root)=0.
* The divisor set at a specialization is a **subset** of the formal set whenever tails coincide with each other or with
  primes of A. So "no formal pair" suffices; nothing more is needed.

**§3.**
* All steps hold. I re-derived 4qS_L=p(hd−q)+q+d from 8qb=1+ph.
* Challenge: the heading "**forces a genuine escape**" reads, in this campaign's vocabulary (z121 `ESCAPE`), like a
  payment. What §3 proves is an escape from the closed marker set: fresh, pairwise disjoint negative primes. See F3.

**§4.**
* (3) is correct, and so is the divisor version, with step ratio exactly 1/2. The converse is correct, including the
  subtle point that the R=T case is handled directly, where 2Re≡P (mod T) would be unsolvable.
* Scope challenge: "arbitrary lifts" means labels ≤p³. This is stated in §4, but §0's Scope line drops it.

**§5.**
* Correct. The substantive challenge is that **the lower bound D(R)>p^.09 is a pure pigeonhole consequence of (3)**. *Any*
  family of more than p^{.69+o(1)} markers has all but p^{.69+o(1)} members with D>p^.09.
* The construction via (1) contributes only three things:
  * the private/disjoint structure;
  * the absence of a direct payment at the chosen L (which is in turn implied by D>1);
  * the fact that the R are reachable from q at all.
* Moreover, they are reachable only by **deliberately long lifts** d≍p^.96. The entry step b→L→R alone costs
  W(1+L/R)≫p^{1.26} in metric (2), so under (2) these are not cheap restarts from q.
* The note says this only at the very end of "Sharp scale". The §0 Result sentence presents the R as something the static
  inventory "can supply", without the long-lift qualifier. See F1.
* "Sharp scale": the corollary "≫log p/log log p steps" is placed under CONDITIONAL. It already holds rel. the §5 theorem's
  own inputs, with D>p^.09: steps ≥ .09 log p/log(O(log²p)). See F4.
* Outdegree: at most 9 is what the product bound gives; 10 is harmless.

**Labels.**
* §5 uses Dirichlet GRH for the prime supply. Repo convention (FRONTIER l.167, 613, 1524) writes this as "PROVED rel.
  Lean-checked Dirichlet GRH (unrefereed)", and the note's Label conforms in substance. Its wording, "Dirichlet GRH as
  reported in … §2, Lean-checked, unrefereed", is however ambiguous: it can be read as describing the note's own
  deduction as Lean-checked. Nothing in SHEETS is formalized. See F2.
* CERTIFIED: "one Python engine, no independent replay" can now be upgraded to "two engines (author script; Opus sympy
  engine, this review)".

**Falsifier screens.** F1–F4 are adequate: no square, no numerator-8 inference, no composite inference, and no ★ or type
restriction. The F2 example checks: (241+7)/4=62 and (241+7)/8=31.

## 3. Required fixes

* **F1 (§0 Result / Scope).** Add three things:
  * the ≫p^{.70}/log p supply is rel. Lean-checked Dirichlet GRH;
  * the R are reached by long lifts d≍p^{.96}, whose entry step costs ≫p^{1.26} in (2);
  * "arbitrary lifts" means labels ≤p³.

  Also state plainly that D(R)>p^{.09} is a counting consequence of (3), valid for all but p^{.69+o(1)} markers of any
  family, so it says nothing specific about the (1)-construction beyond privacy.
* **F2 (§0 Label).** Rephrase as: "§5 PROVED rel. Lean-checked Dirichlet GRH (z84 `LIT_SCOUT` §2; unrefereed), Burgess,
  Elsholtz–Tao Prop. 1.7, divisor bound; the deduction here is not formalized". Upgrade the CERTIFIED clause to two
  engines, citing this review. Update `Review:` to point here.
* **F3 (§3 heading).** Replace "forces a genuine escape" with "forces fresh negative markers", or with "escape from the
  closed marker set (not a payment)".
* **F4 (§5 "Sharp scale").** Move the "≫log p/log log p steps" corollary out of the CONDITIONAL paragraph. It holds with the
  constant .09 rel. the §5 inputs; the conditional hypothesis only improves the constant.
* **F5 (optional, script).** `assert` that each polynomial has degree ≤2 before reading coefficients from three values.
* **F6 (recommended, scope; EVIDENCE).** Add one sentence to §2 or §3. Releasing S as a restart source in the **same**
  least-lift rules (from an X-launch use X and S, from a Y-launch use Y and S) makes both trap primes pay at once:
  * g=2, p=10241401: S_303=76=4·19 at the very first Y-launch from q gives marker 19. Its least X-launch, k=207, pays on
    the X face (13+53081181383≡0 mod 207; 6 markers, 5 launches).
  * g=1, p=1236499489: S_{36384355} has the negative prime 151. Its least X-launch, k=251, pays on the X face (3+6534899799365≡0 mod 251;
    8 markers, 6 launches).

  So the four-prime traps are specific to the two-inventory rules. This corroborates §0's "the static inventory forces
  fresh primes", and it should be said so that nobody reads the traps as a barrier for the S-released rule. It does not
  transfer to the Schinzel families: X_207 and X_251 move with p.

## 4. Triage and master-file advice

* **Triage:** METHOD-CX (§2 traps, CERTIFIED + CONDITIONAL on Schinzel H) and BARRIER-SCOPED (§§4–5 cost metric (2),
  PROVED rel. Lean-checked Dirichlet GRH and the named inputs).
* **FRONTIER:** at most one §6 line, merged with the z121 PIVOT/ESCAPE least-restart line if one shares the root cause
  ("least-lift restarts on fixed inventories can close without payment; releasing S breaks the closure; (2)-cheap starts
  number ≤p^{.6+o(1)}").
* **STATUS delta:** none.
* **No ES claim.**

## Appendix A — trap replay (`uv run --offline --no-project --with sympy python -B`, ulimit -v 2000000, 4.6 min)

```python
"""Independent replay (Opus) of SHEETS §2 traps: rule implemented from the prose of §1, not from DATA."""
from sympy import factorint, isprime, jacobi_symbol, divisors
from itertools import product

ROWS = [(2, 10241401), (1, 1236499489)]

def chi(n, p):
    return jacobi_symbol(n % p, p)

def odd_neg_divisors(n, p):
    f = factorint(n)
    odd = {r: e for r, e in f.items() if r != 2}
    out = []
    for d in divisors(n):
        if d > 1 and d % 2 and d % p and chi(d, p) == -1:
            out.append(d)
    return out

def pays(k, p):
    """all three faces: N = pX, pS, Y; opposite divisors mod k."""
    assert k % 4 == 3 and k % p
    X, S, Y = (p + k)//4, (k + 1)//4, (1 + p*k)//4
    res = {}
    for name, N in (('X', p*X), ('S', p*S), ('Y', Y)):
        rs = {d % k for d in divisors(N)}
        hit = [r for r in rs if (-r) % k in rs]
        res[name] = hit[:1]
    return res

def least_label(z, p, g, face):
    period = 24 if g == 2 else 4
    cls = 15 if g == 2 else 3
    k = cls
    # brute force over progression up to period*z*4 (CRT-independent)
    while True:
        if k % p:
            inv = (p + k)//4 if face == 'X' else (1 + p*k)//4
            if inv % z == 0:
                return k, inv
        k += period

for g, p in ROWS:
    assert isprime(p) and p % 840 in (1, 121, 169, 289, 361, 529)
    q = next(r for r in range(2, 1000) if chi(r, p) == -1)
    print(f"g={g} p={p} q={q}")
    seen, todo, labels = set(), [q], {}
    while todo:
        z = todo.pop()
        if z in seen:
            continue
        seen.add(z)
        assert len(seen) < 50, 'no closure'
        for face in 'XY':
            k, inv = least_label(z, p, g, face)
            labels.setdefault(k, []).append((z, face))
            for d in odd_neg_divisors(inv, p):
                if d not in seen:
                    todo.append(d)
    print(' markers', sorted(seen), {m: dict(factorint(m)) for m in sorted(seen)})
    test = set(labels) | {m for m in seen if m % 4 == 3} | {3, 15}
    anypay = False
    for k in sorted(test):
        r = pays(k, p)
        flag = any(r.values())
        anypay |= flag
        print(' label', k, 'launch from' if k in labels else '(test only)', labels.get(k, ''), 'pays' if flag else 'miss', r if flag else '')
    print(' ANY PAYMENT:', anypay, ' #tested labels', len(test))
    # solubility check: smallest paying label overall
    k = 3
    while not any(pays(k, p).values()):
        k += 4
    print(' smallest paying label k≡3(4):', k, pays(k, p))
```

## Appendix B — Schinzel-H admissibility replay (0.6 s)

```python
"""Independent Schinzel-H admissibility replay (Opus) for SHEETS §2.
Tails R(p0) are the authors' factor proposals (verified here); everything else rebuilt with sympy."""
from sympy import symbols, Poly, Rational as Q, factorint, isprime, jacobi_symbol, divisors, factor_list, primerange, expand, factorial
from math import prod, gcd
from itertools import combinations_with_replacement

t = symbols('t')
TAILS = {
 10241401: {'3': (2560351, 0, 1097293), '15': (11329, 0, 19202627), 'k': (75307, 0, 47017), 'h': (643, 0, 22817239),
   'l': (20123, 613, None), 'B': (22817239, 333491, 12002917), 'C': (25676447, 1524767, 78893),
   'a': (2579177, 281, 11341899781), 'b': (413233, 18401, 13343899), 'c': (498859, 2011, 32526511)},
 1236499489: {'3': (309124873, 0, 71336509), '15': (3360053, 0, 14673649), 'k': (10659479, 0, 1027357),
   'h': (309124897, 0, 1055288357), 'l': (318220961, 1021, None), 'B': (1055288357, 375901, 5860281781),
   'C': (1055146231, 6121, 831789926850731), 'a': (4724087, 6833, 10783345717), 'c': (89939, 18841897, 63813517003)}}
ROWS = [(2, 10241401, 17, 351, 303, 880, 2, 1, (7, 1, 62)), (1, 1236499489, 29, 75, 99, 64, 1, 1, (19, 173, 701))]

def letters(P, g, q, k, h, j, db, dc):
    a = (P + k) / Q(4*g*q); b = (P*h + 1) / Q(4*g*q); c = (j*P + q) / Q(k)
    return {'3': Q(3), '15': Q(15), 'k': Q(k), 'h': Q(h), 'l': (j*P + j*k + q) / Q(q*k),
            'B': 4*g*db*b - P, 'C': 4*g*dc*c - P, 'a': a, 'b': b, 'c': c}

for g, p0, q, k, h, j, db, dc, (w, u, v) in ROWS:
    T = TAILS[p0]
    L0 = letters(Q(p0), g, q, k, h, j, db, dc)
    assert all(x.q == 1 for x in L0.values())
    labs = {n for n, x in L0.items() if x % 4 == 3} | {'3', '15', 'k', 'h', 'l', 'B', 'C'}
    assert labs == set(T), (labs, set(T))
    # fixed parts A
    A = {}
    for n in T:
        f = int(L0[n]); N = [(p0 + f)//4, (f + 1)//4, (1 + p0*f)//4]
        for i, R in enumerate(T[n]):
            if R is None:
                assert N[i] == g*int(L0['a'])*int(L0['c']); A[n, i] = g
            elif R == 0:
                A[n, i] = N[i]
            else:
                assert isprime(R) and N[i] % R == 0; A[n, i] = N[i] // R
    movingA = [A[n, i] for n in T for i in range(3) if T[n][i] not in (0, None)]
    M = 24*840*(4*g*q*k)*(4*u*v)*int(factorial(q))*(3*15*k*h)*prod(movingA)
    print(f'p0={p0}: log10 M = {len(str(M))-1}')
    P = p0 + M*t
    Lt = letters(P, g, q, k, h, j, db, dc)
    polys = {'p': Poly(P, t)}
    for n in 'abc':
        polys['m' + n] = Poly(expand(Lt[n]), t)
    faces_with_p = {}
    for n in T:
        f = Lt[n]
        N = [(P + f)/4, (f + 1)/4, (1 + P*f)/4]
        for i, R in enumerate(T[n]):
            if R in (0, None):
                continue
            pol = Poly(expand(N[i] / A[n, i]), t)
            assert pol.eval(0) == R
            polys[f'{n}{"XSY"[i]}'] = pol
            if i < 2:
                assert pol != polys['p'], 'tail equals p on a face containing p'
    for nm, pol in polys.items():
        assert all(c.q == 1 for c in pol.all_coeffs()), nm
        assert pol.LC() > 0 and pol.degree() >= 1, nm
        cs = [int(c) for c in pol.all_coeffs()]
        assert gcd(*cs) == 1 if len(cs) > 1 else True
        fl = factor_list(pol.as_expr())
        assert len(fl[1]) == 1 and fl[1][0][1] == 1 and fl[0] == 1, (nm, fl)
    uniq = {}
    for nm, pol in polys.items():
        uniq.setdefault(tuple(pol.all_coeffs()), []).append(nm)
    deg = sum(len(c) - 1 for c in uniq)
    print(' polys', len(polys), 'distinct', len(uniq), 'total degree', deg)
    print(' duplicates:', [v for v in uniq.values() if len(v) > 1])
    # no fixed prime divisor: direct check for all primes ell <= max(deg, 200)
    plist = [Poly(c, t) for c in uniq]
    for ell in primerange(2, max(deg, 200) + 1):
        ok = any(all(int(pp.eval(x)) % ell for pp in plist) for x in range(ell))
        assert ok, ('fixed prime', ell)
    print(' no fixed prime divisor up to', max(deg, 200), '(and >deg by primitivity)')
    # moving labels: rational-root test with formal divisor sets
    for n in T:
        if n in ('3', '15', 'k', 'h'):
            # fixed label: tails congruent mod f
            f = int(L0[n])
            for nm, pol in polys.items():
                if nm[:-1] == n:
                    assert all(int(c) % f == 0 for c in pol.all_coeffs()[:-1])
            assert M % f == 0
            continue
        froot = Poly(expand(Lt[n]), t)
        assert froot.degree() == 1
        z = -froot.all_coeffs()[1] / froot.all_coeffs()[0]
        Pz = P.subs(t, z)
        for i in range(3):
            R = T[n][i]
            if R is None:
                gens = [Lt['a'].subs(t, z), Lt['c'].subs(t, z)]
            elif R == 0:
                gens = []
            else:
                gens = [polys[f'{n}{"XSY"[i]}'].eval(z)]
            if i < 2:
                gens.append(Pz)
            ds = set(Q(d) for d in divisors(A[n, i]))
            for gval in gens:
                assert gval != 0
                ds |= {d*gval for d in ds}
            assert all(-d not in ds for d in ds), (n, i)
    # structural replay at t=1,2: least labels via CRT, signs, least nonresidue, hit pair
    for tt in (1, 2):
        p = p0 + M*tt
        assert p % 840 == p0 % 840
        assert all(jacobi_symbol(r, p) == 1 for r in range(2, q)) and jacobi_symbol(q, p) == -1
        Ls = {nm: int(x.subs(t, tt)) for nm, x in Lt.items()}
        for m in 'abc':
            assert jacobi_symbol(Ls[m], p) == -1
        assert (p + w) % (4*u*v) == 0
        per, cls = (24, 15) if g == 2 else (4, 3)
        def least(z, face):
            # solve k ≡ cls mod per, and z | X_k  <=> k ≡ -p mod 4z ; z | Y_k <=> k ≡ -1/p mod 4z
            target = (-p) % (4*z) if face == 'X' else (-pow(p, -1, 4*z)) % (4*z)
            mod = per*z  # z coprime to 6 here
            for kk in range(target, mod, 4*z):
                if kk % per == cls:
                    return kk
        for z, X, Y in [(q, 'k', 'h'), (Ls['a'], 'k', 'l'), (Ls['b'], 'B', 'h'), (Ls['c'], 'C', 'l')]:
            assert least(z, 'X') == Ls[X] and least(z, 'Y') == Ls[Y], (tt, z)
        # inventories exactly as claimed
        assert (p + Ls['k'])//4 == g*q*Ls['a'] and (1 + p*Ls['h'])//4 == g*q*Ls['b']
        assert (1 + p*Ls['l'])//4 == g*Ls['a']*Ls['c']
        assert (p + Ls['B'])//4 == g*db*Ls['b'] and (p + Ls['C'])//4 == g*dc*Ls['c']
    print(' structural replay at t=1,2 OK')
```

## Appendix C — release-S stress (EVIDENCE, 0.4 s)

```python
"""Stress (EVIDENCE only): least-lift restarts with S released as a marker source (SHEETS §3 'static' inventory).
From marker z: least X- and Y-launch labels on the sheet's progression; recurse from odd negative PRIME
factors of X,S,Y at each launched label. Test payment (3 faces) at every launched label. Bounded."""
import sys
from sympy import factorint, jacobi_symbol, divisors
from collections import deque

def pays(k, p):
    X, S, Y = (p + k)//4, (k + 1)//4, (1 + p*k)//4
    for N in (p*X, p*S, Y):
        rs = {d % k for d in divisors(N)}
        if any((-r) % k in rs for r in rs):
            return True
    return False

def least(z, p, g, face):
    per, cls = (24, 15) if g == 2 else (4, 3)
    if g == 2 and z % 3 == 0:
        return None
    target = (-p) % (4*z) if face == 'X' else (-pow(p, -1, 4*z)) % (4*z)
    kk = target
    while kk % per != cls or kk % p == 0:
        kk += 4*z
    return kk

ZMAX, NMAX = 10**11, 120
for g, p in [(2, 10241401), (1, 1236499489)]:
    q = next(r for r in range(2, 1000) if jacobi_symbol(r, p) == -1)
    seen, dq, tested, found, skipped = {q}, deque([q]), set(), None, 0
    while dq and found is None and len(seen) < NMAX:
        z = dq.popleft()
        for face in 'XY':
            k = least(z, p, g, face)
            if k is None or k in tested:
                continue
            tested.add(k); print("  launch",z,face,k)
            if pays(k, p):
                found = (z, face, k); break
            for N in (((p + k)//4 if face=='X' else (1 + p*k)//4), (k + 1)//4):
                for r in factorint(N):
                    if r % 2 and r != p and jacobi_symbol(r, p) == -1 and r not in seen:
                        if r > ZMAX:
                            skipped += 1; continue
                        seen.add(r); dq.append(r); print("  marker",r,"from label",k,"face",["X","S","Y"][[ (p + k)//4, (k + 1)//4, (1 + p*k)//4].index(N)])
    print(f'g={g} p={p}: markers {len(seen)}, labels tested {len(tested)}, payment {found}, skipped(>1e11) {skipped}', flush=True)
```
