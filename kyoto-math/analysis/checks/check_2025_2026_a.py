import sympy as sp, itertools, math
from fractions import Fraction as F
x=sp.symbols('x',positive=True)
# 2026 Q3
for n in range(1,8):
    P=sp.Poly(sp.expand((x+1)**(2**(n+1))-(x**2+1)**(2**n)),x)
    g=0
    for c in P.all_coeffs():
        g=math.gcd(g,int(c))
    v=0
    while g%2==0: g//=2; v+=1
    print('2026Q3 n',n,'v2(gcd)=',v)
# 2026 Q6
for n in range(3,9):
    E=F(sum(max(c) for c in itertools.combinations(range(1,n+1),3)),math.comb(n,3))
    print('2026Q6',n,E,F(3*(n+1),4))
# 2025 Q1-2
print(sp.simplify(sp.integrate((x*sp.sqrt(x**2+1)+2*x**3+1)/(x**2+1),(x,0,sp.sqrt(3)))))
print(sp.N(sp.Integral(sp.sqrt((1-sp.cos(x))/(1+sp.cos(x))),(x,0,sp.pi/2))), math.log(2))
# 2025 Q2 brute
best=None
for X in range(1,60):
    for Y in range(1,2000):
        N=X**6+Y**4
        if best and N>=best[0]: break
        if N%9==0:
            z2=N//9; z=math.isqrt(z2)
            if z*z==z2:
                best=(N,X,Y,z); 
print('2025Q2',best)
# 2025Q6 DP
for n in range(2,12):
    cnt=0
    for bits in itertools.product([0,1],repeat=n):
        Y=sum(bits[k-1]*bits[k] for k in range(1,n))
        cnt+=Y%2
    print('2025Q6',n,F(cnt,2**n))
