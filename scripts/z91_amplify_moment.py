"""Order-p-1 trace on a Lucas quotient, without factoring the modulus polynomial."""
from math import comb
from .z91_amplify import prime


def moments(p):
    assert 5 <= p <= 4000 and p % 8 == 1 and prime(p)
    n, d = (p-1)//2, (p-1)//4
    # Standard B_1=-1/2 recurrence. Only indices through p-3.
    B = [1]
    reciprocal = [0]+[pow(i,-1,p) for i in range(1,p)]
    for i in range(1, p-2):
        c, s = 1, 0
        for j, b in enumerate(B):
            s += c*b
            c = c*(i+1-j)*reciprocal[j+1] % p
        B.append(-s*reciprocal[i+1] % p)
    b = [0]+[B[i]*pow(i,-1,p) % p for i in range(1,len(B))]
    # P_n(w) = sum (-w)^i n/(n-i) binom(n-i,i).
    H = [(-1)**i*n*comb(n-i,i)//(n-i) % p for i in range(d+1)]
    H = [z*pow(H[-1], -1, p) % p for z in H]
    # Products of two degree < d polynomials fit in 2d coefficient slots.
    size = ((p*p*(d+1)).bit_length()+7)//8

    def conv(a, c):
        def pack(v):
            return int.from_bytes(b''.join(i.to_bytes(size,'little') for i in v),'little')
        raw = (pack(a)*pack(c)).to_bytes(size*(len(a)+len(c)-1), 'little')
        return [int.from_bytes(raw[i:i+size],'little') % p for i in range(0,len(raw),size)]

    inv = [1]
    for i in range(1,d):
        inv.append(-sum(H[d-i+j]*v for j,v in enumerate(inv)) % p)

    def mul(a,c):
        v = conv(a,c)
        q = conv(v[:d-1:-1],inv)[:d-1][::-1]
        return [(i-j)%p for i,j in zip(v[:d],conv(q,H))]

    def add(a,c,k=1):
        return [(i+k*j)%p for i,j in zip(a,c)]

    def power(a,e):
        r = one
        for bit in bin(e)[2:]:
            r = mul(r,r)
            if bit=='1':
                r = mul(r,a)
        return r

    one = [1]+[0]*(d-1)
    zero = [0]*d
    w = [0,1]+[0]*(d-2)
    wi = [-h*pow(H[0],-1,p) % p for h in H[1:]]
    assert mul(w,wi)==one and power(w,n)==[p-1]+zero[1:]
    two = add(one,one)
    # V_i = (u/v)^i + (v/u)^i with sum V_1=1/w-2.
    V0,V1 = two,add(wi,two,-1)
    sigma = V1
    U0,U1 = zero,one
    G = add(zero,one,2*sum(b))
    U = [U0]
    for c in b[1:]:
        G = add(G,V1,-c)
        U.append(U1)
        V0,V1 = V1,add(mul(sigma,V1),V0,-1)
        U0,U1 = U1,add(U1,mul(w,U0),-1)
    weights = [add(zero,u,c) for u,c in zip(U,b)]
    Z0 = zero
    for weight in weights:
        Z0 = add(Z0,weight,-1)
    def evaluate(S):
        # Horner in S² for the nonzero even Bernoulli coefficients.
        sq = mul(S,S)
        z = zero
        for i in range(len(b)-1,1,-2):
            z = mul(add(z,weights[i]),sq)
        return add(add(z,Z0),S,b[1])
    Z = evaluate(G)
    proj = add(one,power(Z,p-1),-1)
    assert mul(proj,proj)==proj and mul(proj,Z)==zero
    def trace(a):
        return mul([(i+1)*H[i+1]%p for i in range(d)],a)[-1]
    assert trace(one)==d
    if p <= 577:
        # Recover the top moment from even moments at most (p-1)/2.
        z2 = mul(add(one,w,-4),mul(Z,Z))
        r = one
        power_sums = [0]
        coeffs = [1]
        for k in range(1,d+1):
            r = mul(r,z2)
            power_sums.append(trace(r))
            coeffs.append(-sum(coeffs[k-i]*power_sums[i] for i in range(1,k+1))*reciprocal[k] % p)
        assert d-max(i for i,v in enumerate(coeffs) if v) == trace(proj)
    if p % 24 == 1 and p <= 577:
        a, c = [evaluate(add(zero,G,reciprocal[t])) for t in (2,3)]
        norm = add(mul(a,a),mul(w,mul(c,c)),-1)
        assert add(one,power(norm,p-1),-1)==proj
        print('ranks 2,3,intersection',*[trace(add(one,power(t,p-1),-1)) for t in (a,c,norm)])
    if p in (193,1201):
        shifted = add(G,one)
        assert power(shifted,p-1)==one and power(evaluate(shifted),p-1)==one
    return d,trace(proj),trace(mul(proj,w)),sum(1 for c in Z if c),trace(power(Z,2))


if __name__=='__main__':
    for p in (17,41,73,97,193,241,409,577,1201,2521,3361):
        print(p,*moments(p),flush=True)
