from fractions import Fraction as F
from math import isqrt
L=F(7793654,10**8); U=F(7793655,10**8)
quad=lambda z:15*z*z-14*z+1
q=lambda z:1+2*z-z*z
print("quad(L)>0",quad(L)>0,"quad(U)<0",quad(U)<0,"U<1/10",U<F(1,10))
# xi=(7-sqrt34)/15 in (L,U): 7-15U < sqrt34 < 7-15L
a,b=7-15*U,7-15*L; print("L<xi<U",a>0 and a*a<34<b*b)
print("h(1/16)>1/2", F(1,16) > (q(F(1,16))/2)**8)
rows=[(4,F(11,4)),(5,F(359,100)),(6,F(47,10)),(7,F(31,5)),(8,F(206,25))]
for r,D in rows:
    m=14-r; w0=1-F(r,15)-F(m,240); e=240*w0; assert e.denominator==1; e=int(e)
    lhs=F(900)**240 * w0**e * F(1,15)**(16*r) * F(1,240)**m * U**(30*m) / q(L)**(240*m)
    # 12-digit decimal of lhs^(1/240) by bisection on integers
    lo,hi=0,10**13
    while hi-lo>1:
        mid=(lo+hi)//2
        (lo,hi)=(mid,hi) if F(mid,10**12)**240<=lhs else (lo,mid)
    print(r,m,"w0=",w0,"lhs<D^240:",lhs<D**240,"C'<=",F(hi,10**12).__float__(),"D=",float(D))
print("609/50>206/25",F(609,50)>F(206,25))
