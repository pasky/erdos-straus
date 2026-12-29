# Hostile review — z131 SMALL §6 ("Halving, not necessarily payment") at 07e819c19

Reviewer: Claude Opus (cross-lab, on Astra work). Scope: the new §6 and the §0 sentence added by 07e819c19
(`git diff e9f9ad99a..07e819c19` touches only `notes/z131/SMALL.md`; no scripts or data). §§1–5 were used as given,
except the ingredients §6 re-uses, which I re-derived (below). No broad replay.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are form/precision; no mathematical error found).
**Triage:** NULL stands (pointwise extension of the §4 test). STATUS delta: none. No CLAIMED proof.

## 1. Line-by-line check of §6

1. *"At any even debt h=2t, (9) is necessary and sufficient for (3) with this t."* Correct. Multiply `n | pz+yt²` by λ
   (invertible mod n since λ|C and `4C≡1`) and use `pλ≡−dh² (mod n)` from (2): `n | pz+yt² ⇔ n | t²(4dz−λy)`.
   `(h,n)=1`: a prime r|h,n divides pλ by (2); r≠p (h<p) and r∤λ. So the condition is `n | 4dz−λy`, `yzw=C`, which
   does not involve p or t. — OK.
2. *"The whole signed-quotient proof and (10) work unchanged."* Checked the §4 ingredients: integrality of A,B uses only
   E and `(yz,n)=1`; `E=0` gives `4z²w=Gλ²`, impossible for odd λ and squarefree G (independent of t; the §2 route gives
   `h|t`, also a contradiction); the negative branch uses that λ is odd. **λ odd holds because h is even and `(h,λ)=1`** —
   true, but §6 does not say it, and it is the one place where §4 used `h=2` (fix F1).
3. *Sufficiency* re-derived without §4's prose: with `y₀=λ/J, z₀=GdJ/a, w₀=a`, (9) gives `4dz₀−λy₀=Jn`, hence `E=J`.
   *`x′=x−at²`*: `x−x′=(R−R′)/n=t²(4Gd²−a(λ/J)²)/n=at²`. — OK. Also `R′<R`, so `0<k′<k<p`, `k′≡3 mod 4` (p≡1 mod 4).
4. *"y₀/z₀ is reduced: λ/J ≡ 1 mod GJ by (10), coprime to d/J."* Correct (in fact `λ ≡ J mod 4GJ²`, so
   `λ/J ≡ 1 mod 4GJ`); since `z₀ | GdJ = G·J·(d/J)`, `(y₀,z₀)=1`. Relies on λ being a term of (10), which §4 proves in
   both directions. — OK.
5. *"All representations have y=iy₀, z=iz₀, w=a/i², i²|a."* Correct: every solution has `A=a`, `B=GJ²`, so
   `y/z = aλ/(GdJ²) = y₀/z₀`; reducedness gives the multiples, and every `i | s(a)` works since `4d(iz₀)−λ(iy₀)=iJn`.
6. *"Actual debt t/(t,iz₀) by (4), because (np,t)=1."* Correct: `d′=(iy₀t, i²y₀(pz₀+y₀t²)/n) = iy₀·(t, i(pz₀+y₀t²)/n)`,
   and `(t,n)=1` lets n be dropped, `(t,p)=1` reduces to `(t,iz₀)`. **Form:** all i give the *same* ES lift
   (`R′=a y₀²t²`, `x′=a y₀(pz₀+y₀t²)/n` are i-independent); i only changes the factorisation `R′=G′u′²`, with
   `i=s(a)` the squarefree-G′ normal form. "this displayed lift" (i=1) vs. the i-formula and "Among these lifts" blur this
   (fix F2).
7. *"t | s(a)z₀ gives an actual payment."* Correct; replayed with explicit ES triples (§2 below). Since `(t,λ)=1`, at the
   initial term this is `t | G s(a)` — consistent with (7): `h/(t/(t,Gs(a))) = 2(t,Gs(a)) = gcd(h,2Gs(d/λ))`. Good
   cross-check of §6 against §3 for `λ|d`, `2|h`.
8. *"A global even minimum on Type II forbids (9) altogether."* Correct by §1 (`R′<R`, new debt ≤ t < h). It strictly
   extends the §3 global consequence (`λ|d` forces h odd) to every term of (10), with no size hypothesis. Wording should say
   "(9) at that minimiser's own (G,d,λ)" and keep the §1 standing hypothesis `1<h<p` (fix F3).
9. *"Failure of the formal test does not preclude a cheaper lift via another t."* Correct and properly hedged.

§0 sentence "decides formal halving of any even debt": true, but "formal halving" is undefined in §0; say "(3) at
`t=h/2`; the resulting debt is `t/(t,s(a)z₀) ≤ h/2`" (fix F4). Label PROVED (elementary) is appropriate for §6.
Scope/falsifier screens: §6 makes no supply claim, no global-minimum claim; F1–F4 table unaffected.

## 2. Independent replay (own scripts, `mktemp -d` scratch, uv, `ulimit -v 1000000`, one process)

* **p-free test.** All squarefree `G≤30`, odd `λ<120`, `d` with `Gdλ≤3000` (20 427 triples, 5 246 satisfying (9)):
  existence of `yzw=C, n|4dz−λy` ⇔ (9) — 0 failures; the full solution set equals `{(iy₀,iz₀,a/i²)}` and `(y₀,z₀)=1`
  — 0 failures.
* **Actual primes, h=2t.** 30 triples `(G,d,λ)` satisfying (9): all 10 noninitial ones with `G∈{1,2,3,5,6,7,10}`,
  `λ<60`, `Gdλ≤2500` (e.g. (1,6,5), (1,110,21), (5,22,21)), 15 initial with λ>1, 5 with λ=1; `t≤12`, `(2t,λ)=1`; up to
  two primes p each found by the congruences of (2). 490 actual lifts, each checked for (1)–(2) (`x=GdV`, `k|p+4R`,
  `d=(u,x/G)`, `0<k<p`, `k≡3 mod 4`). For each: the solution set of (3) at the actual p equals the p-free set; for every
  solution `x′=x−at²`, `0<k′<k`, `G′|x′`, and the debt equals `t/(t,iz₀)` — 0 failures. 152 lifts with debt `<t`.
  162 debt-1 lifts each verified by an explicit ES triple `4/p=1/x′+1/Y+1/Z` (160 by bounded search; 2 at (1,110,21),
  t=1 and t=11, where the bounded search was too short, by a divisor-pair search, e.g. p=217001:
  `(54285, 501272310, 101990470)`).

## 3. Not checked
§§1–3 and 5 (beyond the ingredients and the (7) cross-check above); §4's cubic corollary (13) and §5 examples; CHARGE,
HEIR, REMDESC; earlier review history; no Lean. The replay is bounded (small C, t≤12, ≤2 primes per case).

## 4. Required fixes (all in `notes/z131/SMALL.md`)
* **F1 (§6, 2nd sentence):** add "λ is odd since h is even and `(h,λ)=1`" — the only use of `h=2` in §4's proof.
* **F2 (§6, "Consequently… / The actual debt of this displayed lift…"):** say that all i give the same `x′,k′,R′` and
  differ only in `G′=a/i², u′=iy₀t`; the minimum `t/(t,s(a)z₀)` is the squarefree normal form `i=s(a)` (cf. §1's
  square-removal remark). Replace "displayed lift" by the i-indexed factorisation.
* **F3 (§6, "A global even minimum…"):** "…forbids (9) at the minimiser's own `(G,d,λ)` (any `1<h<p` even)".
* **F4 (§0 Result):** define "formal halving" as (3) at `t=h/2` and quote the resulting debt `≤h/2`; update
  `Review:` to point to this file.
* Optional: "Remaining gap" could note the §6 corollary that for `d<λ` (a=0) no even debt is halved at this n.
