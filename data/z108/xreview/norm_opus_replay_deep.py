from norm_opus_replay import *
# Re-test unexplained thetas with deeper forbidden lists (s-hits induce n=R' with v_ell up to 2 v_ell(theta+s)).
for l,B,S,amax in [(19,360,76,4),(31,960,124,3),(43,1848,172,3)]:
    sq={(x*x)%l for x in range(1,l)}
    bad=[];deep=[]
    for theta in range(1,l**2):
        if theta%l==0 or theta%l in sq: continue
        hits=fixed_hits(l,theta,B,S)
        if not hits: continue
        why=theta_forbidden(theta,l,2)
        if why: continue
        need=max(max(h[-1],2*vp(theta+h[1],l)) if h[0]=='s' else h[-1] for h in hits)
        if need>amax: deep.append((theta,need)); continue
        why=theta_forbidden(theta,l,need)
        if not why: bad.append((theta,hits[:2]))
        else: print(l,theta,'explained deeper by',why)
    print(l,'UNEXPLAINED',bad,'beyond depth',deep)
