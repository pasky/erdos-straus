# REVIEW_BACK_OPUSB — hostile cross-lab review (Opus) of `notes/z131/BACK.md` at `6cf3a9682`

Reviewer: Claude Opus (side agent z131-rbackb). Author lab: Astra. Baseline `17efde840` (no earlier BACK review in tree).
Read via `git show 6cf3a9682:notes/z131/BACK.md`; diff `17efde840..6cf3a9682` touches only the note (+11/−2: §0 sentence,
§1 "global check on full credit" paragraph, §2 replacement of the converse sentence by the m-parametrized level and two
bullets). No scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES** (all fixes minor/wording). **Triage: NULL** (agree). **STATUS delta: none** (agree).
Label PROVED (elementary) is justified for §1 and the new §2 bullets. No CLAIMED proof, no major flaw.

## 1. Line-by-line checks (by hand)

**§1 setting.** Lift `x=Gdv`, `u=dh`; `d=(u,x/G)` ⟺ `(h,v)=1` ✓. Multiplying by v: I `k|v+pdh²`, II `k|v+dh²`
(uses `4x≡p`, `(p,k)=1`, `(x,k)=1`) ✓. (a,c) units mod k from `(a,c)=1`, `k|cp+a`, `p∤k` ✓.

**(2) exclusion.** I: if `v,d<k/(8P³)` then `cv<k/(8P²)`, `adh²<k/2`, so `cv=adh²` ✓. II: positivity gives
`v≥k/2` or `d≥k/(8P²)` ✓. v-large: `x<p/2`, `x/v≤4p^.25`, `Gd²≤16p^.5≤64p^.5`; I dividend `≤1+1024p^.6<k`; II gives
`|4Gd²h²c−a|≤1024p^.65<k`, zero ⟹ `c|a`, impossible for `c>1` ✓. d-large: `4Gvd=4x≡p` gives `4Gv²+p²h²`, `4Gv²+ph²` ✓;
after ×c², ×c: `4Gv²c²+a²h²` (positive, `<k`) and `4Gv²c−ah²` ✓. Converse (2)⟹congruence ✓. Explicit onset: the binding
inequality is `p^.25>1024`, i.e. `p>2^40` (plus "large" elsewhere) — the note never states it (optional fix F5).

**I test.** `h²|c` from `(v,h)=1` ✓; `v=an`, `d=(c/h²)n` from `(a,c/h²)=1` ✓; `ac/h²|x ⟺ s(ac/(ac,x))|h` ✓ (coprime
reduction); valid h are exactly `I|h`, `h²|c`, so the entry exists iff `I²|c` ✓. Credit `x/(an)`, all dividing `x/a` ✓.

**II test.** `4c|ah² ⟺ H|h` ✓. With `h=Ht`, `Gv²=Dt²`, `(t,v)=1` ⟹ `t²|G`; the refit `(G/t²,dt²,H)` keeps `(H,v)=1`, so
`d′=(u′,x/G′)` is correct ✓. At H: `v²|D`, `(v,H)=1` ⟺ `v|V` (V is lcm-closed, well defined) ✓; `D/v|x ⟺ v₀|v` ✓.
Order: `I≤√c≤H≤2c` ✓; `D=(a/g)sf(4c/g)|a·sf(c)` in all three cases g∈{1,2,4} (g=2 forces c odd) ✓; I-entry ⟹
`a·sf(c)|ac/I²|x` ⟹ `v₀=1` ✓. Corollary I noticed (consistent with the new paragraph): for `4∤a` the II entry also forces
the I entry, so "II only" occurs only when `4|a` (as in the example `(4,7,17)`).

**New "global check on full credit".** `G′=x/G, d′=G, v′=1, h′=2u`: `(u′,x/G′)=(2uG,G)=G` ✓; `p+4G′u′²=p+16xGu²≡p(1+4Gu²)≡0` ✓.
Converse: v=1 gives `k|1+dh²`; I with coefficient d (`d|x`), root h/2 has debt `≤h/2<h` ✓; with `4|d`, coefficient d/4,
root h, debt `≤h` ✓. Hence a full-credit II **minimizer over both types** has odd debt ✓.

**New §2 level.** b odd ⟹ m odd ⟹ `m|p+v` from `4(p+v)=4p+b+m` ✓. `k=4Av−p=v+Ab ⟺ A(4v−b)=p+v` ✓; `mk=pb+4v²` ✓;
`k≡−p≡3 (4)` ✓. `(v,b)=1`: a common prime divides `m=4v−b`, hence `4p` ✓. `k≥pb/m≥p/(2√P)≥p^.9` ✓; `k<p` uses
`m≥b+2` (m−b≡2 mod 4) and `4v²≤P<2p` (the note's "m≤2√P" is for the lower bound only) ✓. Then `g=4`, `H=b`, `D=bv²`,
`V=v`; `v₀|V ⟺ D|xV ⟺ bv|Av ⟺ b|A` ✓, and since an I entry implies the II entry, "a lift of either type with debt ≤2P
exists iff b|A" ✓. If `b|A`: `4p+b=m(4bd−1)` ✓; `(b,A/b,b)` satisfies `k|v+dh²` exactly (`v+Ab=k`) ✓; I: `I²|b`
squarefree ⟹ `I=1`, present iff `4v²b|bdv ⟺ 4v|d` ✓. ★ word `4p=4dbm−b−m` ✓. For `4|d`, e=d/4:
`4/p=1/(bme)+1/(4mep)+1/(4bep)` (verified as an identity) ✓ — a genuine Type II solution at p, as stated.

## 2. Independent replays (all in `mktemp -d`, `ulimit -v 2000000`, `timeout ≤120`, one process, sympy via `uv --with`)

1. **Test vs brute-force (equality layer).** 1,832 random coprime `(a,c)` (c≤60, a≤60) with structured x: enumerate all
   `Gdv=x`, `h≤2c`, `(h,v)=1` satisfying (2); min debt, max credit, divisibility of credits, and the order/tie/`v₀=1`
   claims all match the two tests. 0 mismatches.
2. **FAN §4 prime, full congruence, exhaustive.** For `(a,c,j)=(1,96,191),(4,7,17),(52,25,131)`: k integral, `≡3 (4)`,
   `p^.9≤k<p`, `a,c≤P`. x fully factored (cofactors prime; 128/4/12 divisors). Exhaustive over all `(G,d,v)` and
   `h≤871=⌊2P⌋`, **congruences not equalities**: minima `(I,H)=(2,48),(absent,7),(5,5)`, attained credits x/a and x,
   unique at the minimum; `v₀=1` in all three ✓. This checks §1's full claim (including the size exclusion) at one finite p.
3. **Global check.** All primes `p≡1 (4)`, `p<1200`, all `k≡3 (4)`, `h≤40`: 58,698 I lifts each give the stated full-credit
   II lift; 26,836 full-credit II lifts, 13,587 with even h (I lift with debt ≤h/2 found every time), 4,935 with `4|d`
   (I lift with debt ≤h found every time). 0 failures.
4. **§2 construction.** Random primes `p≡1 (4)` in `[10⁶,10⁸]`, `b∈{3,…,35}` odd squarefree, all divisors m: 39,952
   levels; identities `k=v+Ab`, `mk=pb+4v²`, `(v,b)=1`; "II entry ⟺ b|A" (via the §1 tests), I⟹II, and for the 5,518
   with `b|A`: (4), `I=1 ⟺ 4v|d`, the Type II identity when `4|d`. 0 failures. (Small p: this checks the divisor algebra,
   not the asymptotic range (1).)

**Not checked:** the asymptotic range beyond the one FAN prime; the citations into CHARGE/SWAP/SIGN/BIT/FAN beyond the
lift definition (CHARGE §1) and FAN §4 data; the F1–F4 screen sentences beyond plausibility; priority/novelty (elementary,
none claimed); the unchanged §2 opening paragraph beyond the `a=1,c=b²` formula `I=b/r` (✓ prime-by-prime) and (3) (✓).

## 3. Required fixes (minor)

* **F1 (§1 "global check", "This usually loses the price comparison").** It **always** loses: II price
  `G′u′=2xu>Gu` and debt `2u>h`. Say "always".
* **F2 (§2 bullet 2, "attains the II minimum").** It attains the minimum **debt** b; its credit `A=x/v` is the maximal
  II credit only when `(v,d)=1` (here `v₀=v/(v,d)`). Say so.
* **F3 (§2 bullet 1).** Make the two links explicit: "since an I entry implies the II entry (§1 end)", and
  "`v₀|V ⟺ D|xV ⟺ D/V|x`".
* **F4 (§1 proof, "sf … squarefree kernel").** `s(n)²/n` is the squarefree **part**, not the kernel (radical): n=4 gives 1.
* **F5 (optional, §1).** State the onset, e.g. "p>2^40 suffices for all size steps", or keep "sufficiently large".
* **F6 (§0).** "cheap" = debt ≤2P; define it once in §0. Update `Review:` after reviews.

No change to label, scope, triage or STATUS delta is required.
