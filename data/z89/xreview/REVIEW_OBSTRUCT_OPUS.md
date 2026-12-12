# z89 OBSTRUCT R1–R1b — Opus hostile cross-lab review

**Exact tree `757cd719c45984469e3c7b98798534ffedcf3d32`** (R1 = `59cebdb0e`, R1b = `757cd719c`), archived via `git archive`:
`notes/z89/OBSTRUCT.md` §§0–8, `scripts/z89_obstruct.py`, `scripts/z89_obstruct_lift.py`, inputs `data/z58/screens/`.
The commit touches no master file. Reviewer: Claude Opus (author lane: Astra), single pass, no descendants.

**Verdict: ACCEPT as labelled (PROVED elementary / EVIDENCE finite), with one required wording fix in §0 and optional
clarifications.** I found no mathematical error in §§1–8. Triage NULL is right. **No STATUS promotion and no ES advance.**
At most, the §7 mark lemma deserves a one-line FRONTIER §6/§7 mention at export, scoped to p≡1 (24). Every result is a
necessary condition on a hypothetical failure or a sign/cost supply. None forces a payable divisor. The note says so (§3
"Open step", §6 "Gap after R1b").

## Required fix

* **§0 Result:** "escapes all three §4 traps" has no referent. Note §4 defines no traps, and FRONTIER §4 is a checklist
  of screens, not three traps. Probably it means the three exact tests of §6 (or the three cautions in §§4/6: Y_h≠Y-level
  for v≠1, the raw refactor changing v by p·(…), and no descent to S=B=1). Name them explicitly, or else delete the clause.
  §0 is the text that gets quoted, so the fix is required.

## Optional
* §0 Result: put "p≡1 (24)" in the sentence itself. Only the Scope line says it now. Also add "t coprime to p (implied by
  χ(t)=1)".
* §1: the claim that the gcd is prime to k needs p∤k for the X budget (gcd(X_k,k) | p). This holds at every level the
  note actually uses (all are <p or coprime to p), but "any positive k≡3 (4)" is broader than that.
* §1: "impossible at odd squares on unit levels" is vague. State that it uses the Jacobi symbol with gcd(r,n)=1.
* §6 table: "first successful allocation" depends on the order of SymPy's divisor list. My independent order gave the
  same first three rows but a different first hit at 7623960367129 (D=13, X at 11). This is harmless because the note
  says "in the replay", but it could add "(SymPy divisor order)".
* §7 Lemma: say explicitly that the 3|q branch needs q≥q₀ so that H<ℓ=q/3. The proof uses this for χ(m)=1 and for
  "units ≤H ⇔ 3∤m". It is already implicit in "large q / bounded q via §4".

## Per-section verification

**§1 signs and size: PASS.** I checked all nine identities symbolically with SymPy, including `Y_h=rs`, `qh=4Ar+1`,
`Qh=4Ts+1`, `M=Br−SA=Ss−BT`, and the converse from the Y end. The converse step works: `4AT≡1, r≡−T ⇒ s≡−A (h)`, so B is
integral, and S,B≥1 follow from r+T>0 and s+A>0. Sign: for an odd ℓ|r, `p≡−q (ℓ)` and Jacobi reciprocity give
(ℓ/p)=(ℓ/q). For ℓ=2, 8|p+q and (2/·) is even under negation mod 8. gcd(r,q)=1 because r≡−S and 4S|q+1. Also (S/q)=1
because 4S|q+1, by the supplement at 2 when 2|S. Hence (r/p)=(−S/q)=−1, and likewise for s with s≡−B (Q), B|C_Q.
Size: 4SB≤(q+1)(Q+1)/4 and 9(q+1)(Q+1)≤16qQ for q,Q≥3 give p≥(5/9)qQ. p is increasing in S and B (∂_S ∝ 4ATB−A−B>0),
so p≥(4A−1)(4T−1)−4, and p−h≥12AT−4A−4T−2>0.

**§2 four tests and decoders: PASS.** The equivalences `B|MA⇔B|SA²` etc. follow from the two expressions for M. Each
decoder was checked by hand:
* `D|C_k²` splits as d₁=gcd(D,C_k), d₂=D/d₁, both dividing C_k. With `C_k≡1/4 (k)`, `d₁ ≡ −p·C_k/d₂`. This gives
  opposite divisors of pC_k after 1/(pC_k).
* For `Ar|X_q²`: `X_q≡p/4`, so the ratio is −1/p. This gives opposite divisors of pX_q after 1/X_q.
* All the gcds needed are prime to the level.

The λ bound holds: a reduced entry that does not divide M is ≥λ; then q≥3SA, Q≥3TB and p≥(5/9)qQ give p≥5λ⁴.

**Independent replay** (`rv/inc.py`, my own enumerator over q, S|C_q, r|X_q, with SymPy divisors): every incidence at
every prime p≡1 (4) below 4·10⁵, **703,100 incidences** in all. All §1 identities and signs held, along with q,Q,h<p and
both forms of each of the four tests. On every one of the 670,361 incidences with a test hit, the stated decoder gave
opposite divisors. On every all-miss incidence, min(S,A,T,B)≥λ and p≥5λ⁴. For test 1 at level q I built the actual
triple and checked it with `Fraction`.

**§3 isolated incidence: PASS.** For 1724209 I reproduce 57 incidences (q≤Q). (9,7,14,123) has labels (251,6887,391),
all negative, with r=3505 and s=48086. The swap (S,A,T,B)↦(B,T,A,S) exchanges q and Q and fixes h, so "q≤Q" loses
nothing and no other incidence shares a label. I wrote my own exit tests: after 1/X_k with budget pX_k, after 1/(pC_k)
with budget pC_k, and after 1/(pY_k) with budget Y_k. Each is an exact criterion: coprime u,v with uv|N and k|u+v,
where gcd(k,N)=1. All three labels are sterile under them. The bare-X_k budget is redundant (it is a subset of pX_k), so
"four budgets" really means three distinct first denominators. Harmless.

**§4 dyadic lift: PASS.** Checked line by line:
* q≤3ℓ<p: the quotient/remainder argument with ℓ>√p is correct.
* A negative n<q is P or 2P with P≡1 (4).
* The iterates stay below q/2, so they are prime again.
* The invariant `m_j d_j≡c` holds, and 3d_j>q is strict by coprimality.
* `3d_{j+1}−q=(3d_j−q)/4` gives the bound 4^J≤4(3d₀−q).
* The cases m₀∈{1,2} give m_J<8q, and v<8q² follows.
* When 3∤q, d_{j+1}≡d_j+q (3) forces a multiple of 3 among d₀,d₁,d₂, and that multiple cannot be negative. So J≤2 and
  v<32q.
* The sign claims hold via `qQ≡4v (p)` and `X_k≡k/4 (p)`.

I checked the shifted identities symbolically and the v|A² decoder by hand.

**Independent replay** (`rv/lift.py`): every prime p≡1 (24) below 3·10⁶, and for **every unit a mod q** (not only c),
since §7 needs this. All §4 assertions held:
* χ(v)=1, m<8q, v<8q²;
* v<32q and m≤32 when 3∤q (observed max v/q is 2.98);
* χ(Q), χ(X_q) and χ(X_Q) are all −1;
* when 3|q, q=3ℓ with ℓ≡1 (4) (3,587 such primes).

The four rerooting examples (329617, 1724209, 183783601, and 7909441 with v=36=A²) reproduce under my exit tests.

**§6 R1b rule: PASS.** 4RE≡4rs/v≡1 (p), because 4rs=ph+v holds for any v. χ(R)=χ(Du)=−1 then forces χ(E)=−1. H>0 and
H≡3 (4). With k=−p mod 4R, `X_k=R⌈p/4R⌉` is prime to p and k is not a multiple of p. Also `kH≡−pH≡1 (4R)` and
C_k≤R<p. The intermediate-v′ variant gives `4RE≡v′`, with H possibly ≤0, as stated. The caution `Δv=p(r+s−r′−s′)` was
checked symbolically. I also ran 20,792 random rule instances, including intermediate v′. The joint all-miss restriction
is correctly a necessary condition, since each test is a sufficient exit with gcd(level, budget)=1.

**Exact completion table: PASS.** I reimplemented step/run independently with my own exit tests and a `Fraction` check of
every hit:
* the three table rows (329617: m=2, v=16, D=39, u=4, X at 39; 1724209: m=3, v=54, D=37483, Y at 179; 183783601: v=9,
  D=74, Y at 239) are identical;
* 1724209 needs 2^15: j≤14 miss, j=15 gives X at 79;
* s=449796=12·37483;
* the near-squares 1299601=1140²+1 and 7623960367129=2761152²+25 pass at m≤3, as do 4189609, 322030801 and
  3153419441929;
* the panels: 14/14 star zeros and 6/6 R₈ zeros (p≡1 (24)) pass, and the G-star zeros miss exactly at
  {2094481, 4617649};
* "full, least c" over all signed allocations: a hit at 329617 (my order found D=78, X at 167; the note's D=661, Y at 599 triple and the other lane-reported triples
  were independently re-checked with `Fraction`)
  and at 183783601, and None at 1724209, 2094481 and 4617649.

The lane scripts also replay as documented (0.7 s and 0.5 s).

**§7 mark lemma, including the joint lcm argument: PASS.**
* In the 3|q case, q=3ℓ and ℓ≡1 (4). Under joint negativity, d_m=e_mℓ+g_m with 0<g_m<2ℓ, and P>ℓ by coprimality.
* `g_{2m}=g_m/2`: in the odd case (d_m+3ℓ)/2≡0 (2) and is negative, hence 2P′. This was also checked numerically on
  1,192 instances where both values are negative.
* `g_m=j g_{mj}`: the difference is a multiple of ℓ and of the 2-power 2^i≤H/(mj) with 2^i>2j, because H/(mj)≥4j.
  Since |diff|<2jℓ<2^iℓ, the difference is 0.
* The lcm of units ≥ exp(c₀U): C(n,⌊n/2⌋) | lcm(1..n) by the Legendre floor differences. For P≠3 the top power P^a≤U is
  itself a unit, and removing the 3-part and the ℓ-part costs ≤U.
* Final step: for m≤H/(K log²H), U=√(H/m)/2≥√K·log H/2 gives lcm>2H. So g₁−m g_m (≡0 mod ℓ, |·|<2Hℓ) vanishes, and g₁
  is divisible by all units up to H/(K log²H). Then log 2ℓ ≫ H/log²H ≍ C log q, a contradiction for C large. Constants
  are absolute.
* m<ℓ, so χ(m)=1; bounded q fall back on §4.

The corollary (v=tw, t|v, v≡−p/4 (q), χ(v)=1) and the CRT self-attack are correct. The 54211053961 example reproduces:
q=123=3·41, c=89, χ(89)=χ(212)=−1, χ(335)=1, d₅=67. At that prime the least unit m over all a mod 123 is ≤5; for
p<3·10⁶ with 3|q it is ≤7. So the lemma's polylog bound is valid, just far from sharp.

**§8 limits of the prime sign obstruction: PASS.**
* (1) N=qQ gives χ(q)χ(Q)=χ(v). A 3 mod 4 prime, multiplied by a negative 1 mod 4 prime if needed, gives a negative end,
  and the cofactor is ≡3 (4)≠1.
* (2) A choice exists iff some prime of v·X_q·X_Q is negative. Over all splits this needs all primes of vN∏X_k to be
  positive, using χ(X_k)=χ(k). That condition is also sufficient.
* The consequence (χ(X_q)=−1 at v=c) is correct.

An independent brute-force check confirmed (1) on 16,226 and (2) on 31,800 random (p,v) pairs, with p≈10⁵ and all
splits. **The scope is right**: this excludes only a *sign* obstruction to orienting a defect-one row, not a divisor
obstruction, and §8 "Gap after R1b" says so.

**§5 screens: PASS.** F1: there is no nonresidue at a square, so this is consistent. F2: brute-force three-term search
(my own, over x∈(n/8,3n/8] and then y) confirms that 8/11, 8/17, 8/131 and 8/241 have no solution, with control 8/13
soluble. F4 counts are 14/30/6 at 1 mod 24. F3 is correctly scoped by primality.

## Self-attack and scope audit
The labels are honest. The rule and the lemma supply **signs and cost**, never the needed divisor class. §7 "Self-attack"
correctly notes that without a cost bound CRT makes the marking trivial. No averaging over p, no pooling, and no parity
main term is used. The note never claims ES for any prime beyond explicit checked triples, nor any obstruction at an
actual prime. There is no CLAIMED-level content.

## Not checked
* External priority. I only grepped the repository for the lcm and joint-negativity argument and compared with z86 WILD
  (a different object); no literature search.
* Correctness of the `data/z58/screens` panels themselves.
* The "first allocation" outputs under other divisor orders, beyond noting that the order matters.
* Any R2 material, Lean, and FRONTIER/STATUS consistency (no master edit in this commit).

Replay scripts: `/tmp/rv757/rv/{sym,inc,lift,ex7,r1b,s8}.py` (not committed; total runtime about 2 min,
ulimit -v ≤4 GB).
