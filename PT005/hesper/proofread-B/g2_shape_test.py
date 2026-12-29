# TEST only (floating point, random search + hill climb): sup over 1=u1>=...>=u15>0 of
# 900*(prod u)^(2/15)/(sum u^2 * prod_{i>=r+2} q_i), q=1+2u-u^2. Compare with C_r of (schur-constants).
import numpy as np
rng=np.random.default_rng(7)
def f(u,r):
    u=np.sort(u)[::-1]; u[0]=1.0
    q=1+2*u-u*u
    return 900*np.exp(2/15*np.log(u).sum())/((u*u).sum()*np.prod(q[r+1:]))
C={4:11/4,5:359/100,6:47/10,7:31/5,8:609/50}
for r in range(4,9):
    best=0;bu=None
    for t in range(60):
        u=rng.uniform(0.05,1,15)
        v=f(u,r);s=0.2
        for it in range(6000):
            w=np.clip(u+rng.normal(0,s,15),1e-4,1); fw=f(w,r)
            if fw>v: u,v=w,fw
            if it%1000==999: s*=0.5
        if v>best: best,bu=v,np.sort(u)[::-1]
    print(r,"numeric sup ~%.5f"%best,"C_r=",C[r],"below:",best<C[r]," u~",np.round(bu,3).tolist())
