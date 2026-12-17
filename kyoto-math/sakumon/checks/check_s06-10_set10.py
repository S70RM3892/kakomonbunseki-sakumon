# セット10 の検算
from fractions import Fraction as F
from itertools import product
import sympy as sp, numpy as np, math

# ---- s10-q1
x=sp.symbols('x',positive=True)
f=sp.log(x)/x; print("q1 crit:",sp.solve(sp.diff(f,x),x)," max of x^(1/x):",sp.exp(1/sp.E), float(sp.exp(1/sp.E)))
vals={'e^pi':math.e**math.pi,'pi^e':math.pi**math.e,'3^pi':3**math.pi,'pi^3':math.pi**3}
print("  ",sorted(vals.items(),key=lambda t:t[1]))
assert math.log(math.pi)/math.pi > math.log(4)/4 > 1/3 and math.e**2<8
print("   log(pi)/pi > log4/4 = log2/2 > 1/3 (e^2<8) ok")

# ---- s10-q2: n^7-n
from math import gcd
g=0
for n in range(-200,201): g=gcd(g,n**7-n)
print("q2 gcd n^7-n:",g," 2^7-2=",2**7-2," 3^7-3=",3**7-3,sp.factorint(126),sp.factorint(2184), "gcd(126,2184)=",gcd(126,2184))
for r in range(7): print("   n=%d mod7: n^2+n+1=%d n^2-n+1=%d"%(r,(r*r+r+1)%7,(r*r-r+1)%7))
go=0
for n in range(-301,302,2): go=gcd(go,n**7-n)
print("   odd n: gcd=",go," gcd(3^7-3,5^7-5)=",gcd(3**7-3,5**7-5))
assert go==168
for n in range(1,400,2): assert ((n-1)*(n+1))%8==0
print("   (n-1)(n+1) divisible by 8 for odd n ok")

# ---- s10-q3: 先に 3 勝
p=sp.symbols('p'); q=1-p
P=p**3*(1+3*q+6*q**2); P=sp.expand(P); print("q3 P(p)=",P, sp.factor(P-p))
def brute(pv):
    tot=0; Elen=0
    for seq in product([0,1],repeat=5):
        a=b=0; L=0
        for s in seq:
            L+=1
            if s: a+=1
            else: b+=1
            if a==3 or b==3: break
        # 長さ L の前半だけが意味を持つ: 重みは先頭 L 個で計算し, 残り 5-L 個は和が 1
        w=1
        for s in seq[:L]: w*= pv if s else 1-pv
        # 同じ先頭を持つ列の重複を除くため, 後半が全部 0 の列だけ数える
        if all(t==0 for t in seq[L:]):
            if a==3: tot+=w
            Elen+=w*L
    return tot,Elen
for pv in [F(1,2),F(1,3),F(3,4)]:
    t,E=brute(pv); assert t==P.subs(p,sp.Rational(pv.numerator,pv.denominator)),pv
    print("   p=",pv," P=",t," E[games]=",E)
print("  roots of 3p^2-3p-1:",sp.solve(3*p**2-3*p-1,p))

# ---- s10-q4: 線分 A(2,0,0)-B(0,1,2) を z 軸まわりに回転, z=0..2
t,z=sp.symbols('t z')
r2=sp.expand(((2-2*t)**2+t**2).subs(t,z/2)); print("q4 r^2(z)=",r2)
V=sp.pi*sp.integrate(r2,(z,0,2)); print("  V=",V)
zmin=sp.solve(sp.diff(r2,z),z); print("  waist at z=",zmin," r^2=",r2.subs(z,zmin[0]))
# モンテカルロ: 点 (x,y,z) が K に含まれる ⇔ 0<=z<=2, x^2+y^2<=r2(z)
rng=np.random.default_rng(3); M=3_000_000
X=rng.uniform(-2,2,M); Y=rng.uniform(-2,2,M); Z=rng.uniform(0,2,M)
inside=(X**2+Y**2<=1.25*Z**2-4*Z+4).mean()*32
print("  MC volume:",inside," exact",float(V))

# ---- s10-q5: (1+1/n)^n
for n in range(1,200):
    a=F(n+1,n)**n; a1=F(n+2,n+1)**(n+1)
    assert a<a1 and a<=3-F(1,n)
    if n==1: assert a==3-F(1,n)
print("q5 ok: increasing and <=3-1/n (equality only n=1) for n<200")
# 二項展開の各項比較の確認
for n in range(1,30):
    for k in range(0,n+1):
        tk=F(math.comb(n,k),n**k); tk1=F(math.comb(n+1,k),(n+1)**k)
        assert tk<=tk1 and tk<=F(1,math.factorial(k))
print("  termwise ok")

# ---- s10-q6: 半径 1 の円板 2 枚で覆える正方形
s=4/math.sqrt(5); print("q6 s_max=4/sqrt5=",s, " half-rect circumradius:",math.hypot(s,s/2)/2)
# 8 点の議論: s>4/sqrt5 なら どの 2 色塗り分けでも同色で距離>2 の組がある（s=1.79 で全塗り分け確認）
def check(sv):
    pts=[(0,0),(sv,0),(sv,sv),(0,sv),(sv/2,0),(sv,sv/2),(sv/2,sv),(0,sv/2)]
    for col in product([0,1],repeat=8):
        ok=True
        for c in (0,1):
            S=[pts[i] for i in range(8) if col[i]==c]
            # 2 点の距離が 2 を超えるなら半径 1 の円板に入らない
            if any(math.dist(P,Q)>2+1e-12 for P in S for Q in S): ok=False
        if ok: return False   # 反例となる塗り分けあり
    return True
print("  s=1.79 every 2-coloring has a far pair:",check(1.79), " s=4/sqrt5:",check(4/math.sqrt(5)))
# s<=4/sqrt5 で実際に覆えることの数値確認（格子点）
sv=4/math.sqrt(5); c1=(sv/2,sv/4); c2=(sv/2,3*sv/4)
g=np.linspace(0,sv,401); XX,YY=np.meshgrid(g,g)
cov=((XX-c1[0])**2+(YY-c1[1])**2<=1+1e-12)|((XX-c2[0])**2+(YY-c2[1])**2<=1+1e-12)
print("  covered all grid points:",cov.all())
