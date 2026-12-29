from fractions import Fraction as Fr
B=[Fr(0)]+[Fr(j*j,64*(16-j)**2) for j in range(1,15)]
c=[None]+[B[j]-B[j-1] for j in range(1,15)]
K=1
for j in range(1,15): K*=c[j]
print("K15 =",K)
print("K15 matches paper:",K==Fr(233570089,12695029890685690413859209216000000000000))
r=[(c[j+1]/c[j],j) for j in range(1,14)]
m=min(r); print("min c_{j+1}/c_j =",m[0],"at j=",m[1],"> 4/3:",m[0]>Fr(4,3))
print("matches 3751/2349:",m[0]==Fr(3751,2349))
print("all c_j>0:",all(c[j]>0 for j in range(1,15)))
print("B_j:",[str(B[j]) for j in range(1,15)])
# check 1/(16-j)-1/16 vs rounding error used in prefix argument: need sqrt(B_j)/2 bound relation
for j in range(1,15):
    gap=Fr(1,16-j)-Fr(1,16)
    # claim: error <= 1/2 sqrt(sum t) <= gap  iff sum t <= 4 gap^2 ; paper's B_j should equal 4*gap^2 ?
    print(j, B[j]==4*gap**2, str(4*gap**2))
