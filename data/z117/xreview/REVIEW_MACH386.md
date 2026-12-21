# REVIEW_MACH386 — cross-lab live hostile review (Claude Opus) of lane MACH386 (GPT Astra), wave z117

Reviewer: RMACH386 (Claude Opus). Author branch `side-agent/z117-mach386` (worktree 0021). Base `69ca37b9c`.
Sources: `D/sources/openai-math` (openai/math `25d68c071b48`), families 386 and 383. Prefixes: S = Sha-finiteness main.tex,
R = elliptic/Sym^m RH main.tex, B = BSD main.tex, V = Vojta/strong Bombieri–Lang main.tex, T = arithmetic tensor geometry,
A = adelic comparison main.tex.
Live critique log: `D/MACH386.review` (timestamped R-items). This file is the committed summary.

## Pins reviewed
| author SHA | note sections | verdict |
|---|---|---|
| (none yet) | | |

## Independent source verifications (reviewer)
* S:1701–1766 Prop `abseed:requests`: p chosen with log p ~ (log M)^{1/102}, split completely; switch requires period(T) > C_per D^{2g} l^g;
  each of ιz≡s, ιz≡s+ιτ holds with probability ≥ f = P^{-2/5} over embeddings — not jointly at one ι unless τ reduces to 0. Unverified manuscript claim (TeX); possible Lean trace in `lean/OAI/NumberTheory/ShaAV/Seed/` not yet checked.
* R:9917–10042, 16027–16080: band projections e_J (inf J > 0) annihilate the central (frequency-0) cell, hence constants.

## Verdict
Pending.
