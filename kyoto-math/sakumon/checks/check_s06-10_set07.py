# セット07 の検算
from fractions import Fraction as F
from itertools import product
import sympy as sp, numpy as np, math

# ---- s07-q1 問1: 2026=a^2+b^2
sol=[(a,b) for a in range(1,46) for b in range(1,46) if a*a+b*b==2026]
print("q1-1:",sol, " 1013 prime?",sp.isprime(1013))
# 問2
x=sp.symbols('x')
print("q1-2:",sp.integrate(x*sp.sin(x)**2,(x,0,sp.pi)))

# ---- s07-q2: 4 点を通る球
A,B,C,D=[sp.Matrix(p) for p in [(4,2,3),(1,5,3),(1,2,6),(-1,0,2)]]
cx,cy,cz,r=sp.symbols('cx cy cz r')
Cc=sp.Matrix([cx,cy,cz])
eqs=[ (P-Cc).dot(P-Cc)-r**2 for P in (A,B,C,D)]
sol=sp.solve(eqs,[cx,cy,cz,r],dict=True); print("q2 center/radius:",sol)
cen=sp.Matrix([1,2,3]); R=3
n=(B-A).cross(C-A); print("  normal ABC:",n.T)
d=abs(n.dot(cen-A))/n.norm(); print("  dist center-plane ABC:",sp.nsimplify(d))
areaABC=n.norm()/2; print("  area ABC:",sp.nsimplify(areaABC))
Vmax=sp.nsimplify(areaABC*(d+R)/3); print("  Vmax:",Vmax, float(Vmax))
print("  vol ABCD:",abs((B-A).dot((C-A).cross(D-A)))/6)
# 数値で P を球面上に走査
best=0
for th in np.linspace(0,np.pi,721):
    for ph in np.linspace(0,2*np.pi,1441):
        P=np.array([1,2,3])+3*np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])
        v=abs(np.dot(np.array(n,dtype=float).flatten(),P-np.array(A,dtype=float).flatten()))/6
        best=max(best,v)
print("  numeric Vmax:",best)

# ---- s07-q3: a1=1/6, a_{n+1}=a_n/(1+3(n+1)(n+2)a_n)
a=F(1,6); S=F(0)
for n in range(1,40):
    assert a==F(1,n*(n+1)*(n+2)),n
    S+=a; assert S==F(1,4)-F(1,2*(n+1)*(n+2))
    a=a/(1+3*(n+1)*(n+2)*a)
n=sp.symbols('n',positive=True)
print("q3 ok; lim n^2(1/4-S_n)=",sp.limit(n**2/(2*(n+1)*(n+2)),n,sp.oo))

# ---- s07-q4: x^n-3x+2027 に有理数解なし
for N in range(2,12):
    xx=sp.symbols('xx'); p=sp.Poly(xx**N-3*xx+2027,xx)
    rr=[r for r in sp.roots(p,filter='Q')]  # 有理根
    assert rr==[],N
    assert (0**N-0+2027)%2==1 and (1-3+2027)%2==1
print("q4 ok: no rational roots n=2..11")
# 主張の全探索確認: 係数 -3..3 の 3 次式で f(0),f(1) 奇数なら整数解なし
cnt=0
for c in product(range(-3,4),repeat=4):
    f=lambda t: c[0]*t**3+c[1]*t**2+c[2]*t+c[3]
    if f(0)%2==1 and f(1)%2==1:
        assert all(f(t)!=0 for t in range(-50,51)); cnt+=1
print("  claim brute ok over",cnt,"polys")

# ---- s07-q5: 表が 2 回続けて出たら止める
def p_exact(N):
    cnt=0
    for t in product('HT',repeat=N):
        s=''.join(t)
        if s.endswith('HH') and 'HH' not in s[:-1]: cnt+=1
    return F(cnt,2**N)
fib=[0,1,1]
for i in range(3,420): fib.append(fib[-1]+fib[-2])
for N in range(2,16): assert p_exact(N)==F(fib[N-1],2**N)
k=sp.symbols('k',integer=True,positive=True)
phi=(1+sp.sqrt(5))/2; psi=(1-sp.sqrt(5))/2
pn=lambda m:((phi**(m-1)-psi**(m-1))/sp.sqrt(5))/2**m
for m in range(2,10): assert sp.simplify(pn(m)-sp.Rational(fib[m-1],2**m))==0
E=sum(m*sp.Rational(fib[m-1],2**m) for m in range(2,400))
print("q5 ok; E partial(400)=",float(E))
# 閉じた式: E_N=sum_{m=2}^N m p_m の厳密値
Nn=sp.symbols('N',integer=True,positive=True)
print("  E exact =", sp.nsimplify(sp.summation(k*((phi**(k-1)-psi**(k-1))/sp.sqrt(5))/2**k,(k,2,sp.oo)).simplify()))

# ---- s07-q6: サイクロイド
th=sp.symbols('theta')
X=th-sp.sin(th); Y=1-sp.cos(th)
L=sp.integrate(2*sp.sin(th/2),(th,0,2*sp.pi)); print("q6 total length:",L)
t0=2*sp.pi/3
print("  s(2pi/3)=",sp.simplify(sp.integrate(2*sp.sin(th/2),(th,0,t0))))
xP=X.subs(th,t0); yP=Y.subs(th,t0); m=sp.simplify((sp.sin(th)/(1-sp.cos(th))).subs(th,t0))
x0=sp.simplify(xP-yP/m); print("  P=",xP,yP," slope",m," x-intercept",x0, float(x0))
under=sp.integrate(Y*sp.diff(X,th),(th,0,t0))
tri=sp.Rational(1,2)*(xP-x0)*yP
area=sp.simplify(tri-under); print("  area=",area, float(area))
# 数値: 領域 {0<=y, y<=接線, y>=サイクロイド(x>=0のとき)} の面積を格子で
xs=np.linspace(float(x0),float(xP),4001)
def cyc_y(xv):
    # x>=0 で θ を数値的に解く
    lo,hi=0.0,float(t0)
    for _ in range(60):
        mid=(lo+hi)/2
        if mid-math.sin(mid)<xv: lo=mid
        else: hi=mid
    return 1-math.cos(lo)
tl=lambda xv: float(yP)+float(m)*(xv-float(xP))
vals=[tl(xv)-(cyc_y(xv) if xv>0 else 0) for xv in xs]
print("  numeric area:",np.trapezoid(vals,xs))
