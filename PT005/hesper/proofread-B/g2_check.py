from fractions import Fraction as Fr
# Lemma 3.4 bookkeeping: K15/tau_r = prod_{j<=14-r} c_j
B=[Fr(0)]+[Fr(j*j,64*(16-j)**2) for j in range(1,15)]
c=[None]+[B[j]-B[j-1] for j in range(1,15)]
K=1
for j in range(1,15): K*=c[j]
for r in range(4,9):
    tau=1
    for j in range(15-r,15): tau*=c[j]
    low=1
    for j in range(1,15-r): low*=c[j]
    print("r=%d K15/tau_r == prod_{j<=%d} c_j:"%(r,14-r), K/tau==low, " tau_r =",tau)
# Corollary: min(k,s-1) <= k*s/(k+1) for all 1<=s<=15, 1<=k<=14
ok=all(Fr(min(k,s-1))<=Fr(k*s,k+1) for k in range(1,15) for s in range(1,16))
print("corollary inequality all k,s:",ok, "; (1-c)/2 with c=k/(k+1) equals 1/(2(k+1)):", all((1-Fr(k,k+1))/2==Fr(1,2*(k+1)) for k in range(1,15)))
