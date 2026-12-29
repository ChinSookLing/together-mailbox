from fractions import Fraction as Fr
import math
L=Fr(7793654,10**8); U=Fr(7793655,10**8)
g=lambda z:15*z*z-14*z+1
print("15L^2-14L+1>0:",g(L)>0," 15U^2-14U+1<0:",g(U)<0," U<1/10:",U<Fr(1,10))
xi=(7-math.sqrt(34))/15; print("xi ~",xi," L<xi<U (float TEST):",float(L)<xi<float(U))
q=lambda z:1+2*z-z*z
# h(1/16) > h(1)=1/2  <=> (1/16)^(1/8)/q(1/16) > 1/2 <=> (1/16) > (q(1/16)/2)^8
print("h(1/16)>1/2:", Fr(1,16) > (q(Fr(1,16))/2)**8)
# derivative sign: h'/h = (15z^2-14z+1)/(8 z q): check symbolic numerator
import itertools
print("numerator identity q-16z(1-z) == 15z^2-14z+1 at sample z:", all(q(Fr(k,7))-16*Fr(k,7)*(1-Fr(k,7))==g(Fr(k,7)) for k in range(8)))
rows={4:(Fr(83,120),Fr(11,4)),5:(Fr(151,240),Fr(359,100)),6:(Fr(17,30),Fr(47,10)),7:(Fr(121,240),Fr(31,5)),8:(Fr(53,120),Fr(206,25))}
C={4:Fr(11,4),5:Fr(359,100),6:Fr(47,10),7:Fr(31,5),8:Fr(609,50)}
for r,(w0,D) in rows.items():
    m=14-r
    assert w0==1-Fr(r,15)-Fr(m,240), r
    e=240*w0; assert e.denominator==1; e=int(e)
    lhs=Fr(900)**240 * w0**e * Fr(1,15)**(16*r) * Fr(1,240)**m * U**(30*m) / q(L)**(240*m)
    ok=lhs < D**240
    # log margin (TEST)
    lm=(math.log(lhs.numerator)-math.log(lhs.denominator))/240
    print("r=%d m=%d w0=%s 240w0=%d : bound^240 < D^240: %s ; C'_r <= %.6f < D=%.4f ; D<=C_r: %s"%(r,m,w0,e,ok,math.exp(lm),float(D),D<=C[r]))
