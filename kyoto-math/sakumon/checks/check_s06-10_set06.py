# セット06 の検算（全探索・sympy・数値）
from fractions import Fraction as F
from itertools import product, combinations
import sympy as sp
import numpy as np

# ---- s06-q1: a1=1, a_{n+1}=3a_n+2^n
a=[None,1]
for n in range(1,30): a.append(3*a[n]+2**n)
assert all(a[n]==3**n-2**n for n in range(1,31))
S=0
for n in range(1,31):
    S+=a[n]; assert 2*S==3**(n+1)-2**(n+2)+1
print("q1 ok: a_n=3^n-2^n, S_n=(3^(n+1)-2^(n+2)+1)/2")
# 5 で割り切れる n（解説用）
print("  a_n mod 5 for n=1..12:", [a[n]%5 for n in range(1,13)])

# ---- s06-q2: 1..n から 2 枚, X=|差|
for n in range(2,15):
    pairs=list(combinations(range(1,n+1),2))
    E=F(sum(b-a_ for a_,b in pairs),len(pairs))
    assert E==F(n+1,3)
    ev=F(sum(1 for a_,b in pairs if (b-a_)%2==0),len(pairs))
    m=n//2
    if n%2==0: exp=F(m-1,2*m-1)
    else: exp=F(m+1-1,2*m+1)  # n=2m+1: (m)/(2m+1)
    # 式:  n 偶数 (n-2)/(2(n-1)), n 奇数 (n-1)/(2n)
    exp2 = F(n-2,2*(n-1)) if n%2==0 else F(n-1,2*n)
    assert ev==exp2, (n,ev,exp2)
print("q2 ok: E=(n+1)/3, P(even)= (n-2)/(2(n-1)) [n even], (n-1)/(2n) [n odd]")

# ---- s06-q3: 正八面体 |x|+|y|+|z|<=1 と x+y+z=k
def section_area(k,N=None):
    # 断面 = 平面上で各座標が [(k-1)/2,(k+1)/2] → 多角形を厳密に求める
    import itertools
    pts=[]
    # 八面体の 12 辺と平面の交点
    V=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for P,Q in itertools.combinations(V,2):
        if np.dot(P,Q)==-1: continue  # 対頂点
        P=np.array(P,float);Q=np.array(Q,float)
        fP=P.sum()-k; fQ=Q.sum()-k
        if fP==0: pts.append(P)
        if fQ==0: pts.append(Q)
        if fP*fQ<0:
            t=fP/(fP-fQ); pts.append(P+t*(Q-P))
    pts=np.unique(np.round(np.array(pts),12),axis=0)
    n=np.array([1,1,1])/np.sqrt(3)
    e1=np.array([1,-1,0])/np.sqrt(2); e2=np.cross(n,e1)
    uv=np.array([[p@e1,p@e2] for p in pts])
    c=uv.mean(axis=0); ang=np.arctan2(uv[:,1]-c[1],uv[:,0]-c[0]); uv=uv[np.argsort(ang)]
    x,y=uv[:,0],uv[:,1]
    return 0.5*abs(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1))), len(uv), pts
for k in [0,0.1,0.3,0.5,0.7,0.9,0.99,1.0,-0.4]:
    A,nv,pts=section_area(k)
    exact=np.sqrt(3)/4*(3-k*k)
    assert abs(A-exact)<1e-9,(k,A,exact)
print("q3 ok: S(k)=sqrt3/4*(3-k^2) (|k|<=1), vertices count at k=0.5:",section_area(0.5)[1], "at k=1:",section_area(1.0)[1])
# 辺の長さ（k=0.5）
A,nv,pts=section_area(0.5)
n=np.array([1,1,1])/np.sqrt(3); e1=np.array([1,-1,0])/np.sqrt(2); e2=np.cross(n,e1)
uv=np.array([[p@e1,p@e2] for p in pts]); c=uv.mean(axis=0); o=np.argsort(np.arctan2(uv[:,1]-c[1],uv[:,0]-c[0])); uv=uv[o]
L=[np.linalg.norm(uv[i]-uv[(i+1)%6]) for i in range(6)]
print("  k=0.5 side lengths:",np.round(L,6),"expected",(1-0.5)/np.sqrt(2),(1+0.5)/np.sqrt(2))
# モンテカルロでも面積を確認（k=0.5）
rng=np.random.default_rng(0)
k=0.5; M=2_000_000
u=rng.uniform(-1.5,1.5,M); v=rng.uniform(-1.5,1.5,M)
P=np.outer(u,e1)+np.outer(v,e2)+k*n/np.sqrt(3)*np.sqrt(3)/np.sqrt(3)  # 点 (k/3)(1,1,1)
P=np.outer(u,e1)+np.outer(v,e2)+np.array([k/3]*3)
inside=(np.abs(P).sum(axis=1)<=1).mean()*9
print("  MC area k=0.5:",inside,"exact",np.sqrt(3)/4*(3-0.25))

# ---- s06-q4: さいころ n 回の積が平方数
def issq(m):
    r=int(round(m**0.5)); return r*r==m
for n in range(1,8):
    cnt=sum(1 for t in product(range(1,7),repeat=n) if issq(int(np.prod(t))))
    p=F(cnt,6**n)
    f=F(1,8)*(1+F(2,3)**n+3*F(1,3)**n)
    assert p==f,(n,p,f)
print("q4 ok: P_n=(1+(2/3)^n+3(1/3)^n)/8 for n=1..7")
# 5 の面を除いた q_m=(1+3(1/5)^m)/4 の確認
for m in range(0,7):
    cnt=sum(1 for t in product([1,2,3,4,6],repeat=m) if issq(int(np.prod(t)) if m>0 else 1))
    assert F(cnt,5**m)==F(1,4)*(1+3*F(1,5)**m)
print("  q_m ok")

# ---- s06-q5: 放物線 y=x^2 の法線
t=sp.symbols('t',positive=True); x=sp.symbols('x')
s=sp.solve(sp.Eq(x**2, t**2-(x-t)/(2*t)),x)
s2=[r for r in s if sp.simplify(r-t)!=0][0]
print("  other intersection:",sp.simplify(s2))
Sarea=sp.integrate(t**2-(x-t)/(2*t)-x**2,(x,s2,t))
Sarea=sp.simplify(Sarea); print("  S(t)=",sp.factor(Sarea))
assert sp.simplify(Sarea-(2*t+1/(2*t))**3/6)==0
crit=sp.solve(sp.diff(Sarea,t),t); print("  S crit:",crit, "S min:",sp.simplify(Sarea.subs(t,crit[0])))
L2=sp.simplify((t-s2)**2*(1+1/(4*t**2)))
critL=sp.solve(sp.diff(L2,t),t); print("  L crit:",critL,"L min:",sp.sqrt(sp.simplify(L2.subs(t,critL[0]))))
# 数値
ts=np.linspace(0.05,3,200001)
Sv=(2*ts+1/(2*ts))**3/6; Lv=np.sqrt((2*ts+1/(2*ts))**2*(1+1/(4*ts**2)))
print("  numeric S min at t=",ts[Sv.argmin()],Sv.min()," L min at t=",ts[Lv.argmin()],Lv.min())

# ---- s06-q6: e^x=k x^3
g=lambda X: np.exp(X)/X**3
print("q6: min g = g(3)=",np.e**3/27, " g(1),g(2),g(4),g(5)=",g(1.),g(2.),g(4.),g(5.))
print("  bounds: 2.8^4=",2.8**4,"<64 ; 2.7^5=",2.7**5,">125 ; e<3 -> e^3/27<1")
X_=sp.symbols('X_')
print("  k=1 roots:",sp.nsolve(sp.exp(X_)-X_**3,X_,1.8),sp.nsolve(sp.exp(X_)-X_**3,X_,4.5))
# 解の個数の走査
for kk in [0.5,0.74,np.e**3/27,0.75,1,5]:
    X=np.linspace(1e-3,40,4_000_001); h=np.exp(X)-kk*X**3
    print("  k=%.5f sign changes:"%kk, np.sum(np.sign(h[1:])!=np.sign(h[:-1])))
