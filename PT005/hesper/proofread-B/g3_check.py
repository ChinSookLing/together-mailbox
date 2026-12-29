from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec=60
B=[Fr(0)]+[Fr(j*j,64*(16-j)**2) for j in range(1,16)]   # B_15 only for identity checks
c=[None]+[B[j]-B[j-1] for j in range(1,15)]
K=1
for j in range(1,15): K*=c[j]
print("B_{j+1} == 4(1/(15-j)-1/16)^2 for j=1..13:", all(B[j+1]==4*(Fr(1,15-j)-Fr(1,16))**2 for j in range(1,14)))
for r in range(4,13):
    m=14-r
    if m>=2:
        print("r=%d gamma(r,r+3)=1+c_{m+1}/c_m ="%r, 1+c[m+1]/c[m], " growth ok:", (c[m]+c[m+1])*3>=4*c[m-1])
g8=(4*(Fr(1,9)-Fr(1,16))**2-B[5])/c[6]
print("rank8 gamma =",g8," == 6100/2349:",g8==Fr(6100,2349), " == 1+c7/c6:", g8==1+c[7]/c[6])
alpha=Fr(122,125)**2
W={4:Fr(42),5:Fr(359,100)*666,6:Fr(47,10)*Fr(5764801,130),7:Fr(31,5)*Fr(185218112079,62500),8:Fr(609,50)*Fr(442188799299,1220)}
tau={}
for r in range(4,9):
    t=1
    for j in range(15-r,15): t*=c[j]
    tau[r]=t
fr={r:alpha/(W[r]*tau[r]) for r in range(4,9)}
for r in fr: print("r=%d alpha/(W tau) ="%r, fr[r], "~", float(fr[r]))
J=min(fr.values()); rmin=[r for r in fr if fr[r]==J]
print("J* =",J," argmin",rmin," == paper 4355451813888/29029584727:",J==Fr(4355451813888,29029584727)," >150:",J>150)
# (12): prod v <= (61/(1875 sqrt(K J)))^15  ; check algebra: sqrt(alpha/(900 K J)) == 61/(1875 sqrt(K J))
print("sqrt(alpha)/30 == 61/1875:", Fr(122,125)/30==Fr(61,1875))
D=lambda f: Decimal(f.numerator)/Decimal(f.denominator)
logb=15*(D(Fr(61,1875)).ln()) - Decimal(15)/2*(D(K*J).ln())
print("log prod v bound =", logb)
print("< 459.084:", logb<Decimal("459.084"), "; 459.083911 rounded:", round(logb,6))
L720720=Decimal(720720).ln(); print("log 720720 =", L720720)
print("target = bound - log720720 =", logb-L720720)
