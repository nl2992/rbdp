"""Exact (Fraction) checks of the closed-form identities at 400 random rational (r,g) in (0,1)^2.
Each identity is between rational functions of degree <= 8 in r and 2 in g, so agreement at this many
generic points is (with probability 1) an identity; the hand derivation is in B3_ABOVE_rA.md."""
from fractions import Fraction as Fr
import random
random.seed(1)
ok=True
for _ in range(400):
    r=Fr(random.randint(1,999),1000); g=Fr(random.randint(1,999),1000)
    u=g*r/(1-r*r); v1=g*r/(2*(1-r))
    P1=lambda x: r*u*(1+x/g)+v1*(1+x)
    qA=(2+g)*r*r+(1+g)*r-3; fB=(2+g)*r**3+g*r*r-r-1
    V2=u*(1+r)+v1*(1+g*r)
    c=[P1(g*r)-(u+2*v1)==u/2*qA,
       P1(g*r*r)-(r*u+2*v1)==u/2*fB,
       fB==r*qA-(1-r)**2,
       V2==(1+r)*(3+g*r)*u/2,
       1-(P1(g*r)+r*u+2*v1)/2/V2==(3-(1-g)*r-(2-g)*r*r)/(2*(1+r)*(3+g*r)),
       1-(P1(g*r)+P1(g*r*r))/2/V2==(4+g*r-2*r*r-(2+g)*r**3)/(2*(1+r)*(3+g*r)),
       (3-(1-g)*r-(2-g)*r*r)/(2*(1+r)*(3+g*r))-g*r/(3+g*r)==-qA/(2*(1+r)*(3+g*r)),
       (4+g*r-2*r*r-(2+g)*r**3)/(2*(1+r)*(3+g*r))-(3-(1-g)*r-(2-g)*r*r)/(2*(1+r)*(3+g*r))==-fB/(2*(1+r)*(3+g*r)),
       1-3*v1/V2==g*r/(3+g*r)]
    if not all(c): ok=False; print('FAIL',r,g,c)
print('all identities exact at 400 points:',ok)
