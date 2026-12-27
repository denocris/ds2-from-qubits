import numpy as np,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gf4096 import *; import splits_core as sc
def report(name,h):
    r=rk(h)
    if r<24: print(name,"-> rank H =",r,"(fails)");return
    U=forms(h);k=rk(sel(U,255)); print(name,"-> entropies ok, nonzero triples, bad pairs:",analyse(U,k,x))
h=H(); report("true rule",h)
g=h.copy(); g[1]=g[0]; report("duplicate one check row",g)
report("coefficients reduced to one bit (field F2)",h&1)
report("coefficients reduced to two bits taken in subfield-free positions",h&3)
g=h.copy(); r0=0
# path-type (routing-like) checks: at each vertex equate consecutive incident edges -> right ranks for some cuts only
rows=[]
for v in "abcdefghijk":
    inc=[i for i,ed in enumerate(edges) if v in ed]
    for r in range(len(inc)//2):
        q=np.zeros(36,int);q[inc[2*r]]=q[inc[2*r+1]]=1;rows.append(q)
report("naive pairing of incident edges",np.array(rows))
# near-saturation test of  max_b L_b >= delta  around GHZ5
rng=np.random.default_rng(1);m=9
for eps in (1e-1,1e-2,1e-3,1e-4):
    lo=9
    for _ in range(150):
        p=sc.g8+eps*rng.normal(size=[2]*8)/16*(rng.random([2]*8)<rng.random()); p=p/np.linalg.norm(p)
        lo=min(lo,max(sc.costs(p))-sc.delta(p))
    print("GHZ5 perturbation",eps,"min(max cost - delta) =",f"{lo:.3e}")
    assert np.isfinite(lo) and lo >= -1e-8
