# Independent Opus replay for notes/z108/SEEDS.md (934aaa6c8): toy-scale test of §2/§3 algebra.
# Not a replay of the analytic §§4-5 (no finite check possible). Uses sympy only.
import itertools, random, sys
from sympy import isprime, factorint, legendre_symbol, nextprime
from fractions import Fraction

def success(N_fact, k):
    """exact ES window test: -1 is a signed-exponent-box ratio of divisors of N mod k ((N,k)=1)."""
    primes = list(N_fact)
    res = {1 % k}
    for pr in primes:
        e = N_fact[pr]; g = pr % k; gi = pow(g, -1, k)
        pw = [pow(g, a, k) for a in range(e+1)] + [pow(gi, a, k) for a in range(1, e+1)]
        res = {(r*w) % k for r in res for w in pw}
    return (k-1) in res

def const_exp_hits(N_fact, Fprimes, k):
    """residues reachable with CONSTANT exponent on all F primes; return True if -1 reachable."""
    others = [pr for pr in N_fact if pr not in Fprimes]
    res = {1 % k}
    for pr in others:
        e = N_fact[pr]; g = pr % k; gi = pow(g, -1, k)
        pw = [pow(g, a, k) for a in range(e+1)] + [pow(gi, a, k) for a in range(1, e+1)]
        res = {(r*w) % k for r in res for w in pw}
    F = 1
    for f in Fprimes: F *= f
    Fm = F % k
    return any(((r * pow(Fm, f, k)) % k) == k-1 for r in res for f in (-1, 0, 1))

# --- 1. Potter-Foxworth example
p, u = 2689, 19; x = (p+u)//4
assert x == 677 and isprime(p) and isprime(x) and isprime((p+3)//4) and ((p+3)//4) % 3 == 1
assert legendre_symbol(p % u, u) == -1
S = sorted({(a*b) % u for a in (1, p, p*p) for b in (1, x, x*x)})
print("PF example: -px mod 19 =", (-p*x) % u, "divisor residues", S, "-> fails:", not success({p:1, x:1}, u))

# --- 2. toy §3: R=1, M=2, B=3, b=73 (prime, 1 mod 24)
b, M = 73, 2
assert isprime(b) and b % 24 == 1
def clist_i(i):
    out = []
    ip = factorint(i)
    rngs = [range(-v, v+1) for v in ip.values()]
    for e in (-1, 0, 1):
        for f in (-1, 0, 1):
            for es in itertools.product(*rngs):
                c = Fraction(b)**e * (Fraction(b, 4*i))**f
                for pr, ee in zip(ip, es): c *= Fraction(pr)**ee
                out.append(c)
    return out
ls = []
cand = 4*b + 1
for i in range(1, M+1):
    while True:
        if isprime(cand) and all(((c.numerator + c.denominator) % cand) != 0 for c in clist_i(i)) and cand not in ls:
            ls.append(cand); cand += 4*b; break
        cand += 4*b
print("test primes l_i:", ls, "(list -1 check done directly, not via size)")
# q: 3 mod 8, 1 mod 3, nonsquare mod b, 4 i q = b mod l_i
q = 10**9
while True:
    q = nextprime(q)
    if q % 8 == 3 and q % 3 == 1 and legendre_symbol(q % b, b) == -1 and all((4*(i+1)*q - b) % l == 0 for i, l in enumerate(ls)):
        break
print("q =", q)
for c in [Fraction(b)**e * Fraction(b, 4)**f for e in (-1,0,1) for f in (-1,0,1)]:
    assert (c.numerator + c.denominator) % q != 0
# p class: p = b mod 16, mod 3, mod each l_i, mod q (q^2 not imposed; v_q checked per sample)
mod = 16*3*q
for l in ls: mod *= l
ks = [q] + [4*i*q - b for i in range(1, M+1)]
random.seed(108)
stats = {k: [0, 0, 0, 0, 0, 0] for k in ks}  # + [mod-l successes, mod-l constant-exponent hits]  # samples, success, F prime count, lemma violations
n = 0; t = 1
while n < int(sys.argv[1]) if len(sys.argv) > 1 else n < 150:
    t += random.randint(1, 50)
    p = b + mod*t
    if not isprime(p): continue
    n += 1
    assert legendre_symbol(p % q, q) == -1
    for idx, k in enumerate(ks):
        xk = (p + k)//4; assert (p + k) % 4 == 0
        sk = 1 if idx == 0 else idx*q
        assert xk % sk == 0
        F = xk // sk
        if F % q == 0: continue
        fF = factorint(F)
        if any(v > 1 for v in fF.values()): continue
        Nf = factorint(sk); Nf[p] = 1
        for pr, v in fF.items(): Nf[pr] = Nf.get(pr, 0) + v
        st = stats[k]; st[0] += 1
        succ = success(Nf, k)
        st[1] += succ
        if len(fF) == 1: st[2] += 1; assert not succ
        if const_exp_hits(Nf, set(fF), k): st[3] += 1
        if idx > 0:
            l = ls[idx-1]
            st[4] += success(Nf, l)
            st[5] += const_exp_hits(Nf, set(fF), l)
for k, st in stats.items():
    print(f"k={k}: squarefree samples {st[0]}, full successes {st[1]}, F prime {st[2]} (all failed), constant-exponent hits {st[3]}; mod test prime: successes {st[4]}, constant-exponent hits {st[5]}")
