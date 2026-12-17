# セット09 の検算
from fractions import Fraction as F
from itertools import product
import sympy as sp, numpy as np, math

# ---- s09-q1
z=1+sp.sqrt(3)*sp.I
res=[(n,sp.expand(z**n)) for n in range(1,30) if sp.im(sp.expand(z**n))==0]
print("q1-1 real powers:",res[:6])
print("  smallest n with real value >1000:",[ (n,v) for n,v in res if v>1000][0])
x=sp.symbols('x'); print("q1-2:",sp.simplify(sp.integrate(sp.sqrt(4-x**2),(x,0,1))))

# ---- s09-q2: n 回, max-min>=2
for n in range(1,8):
    cnt=sum(1 for t in product(range(1,7),repeat=n) if max(t)-min(t)>=2)
    assert F(cnt,6**n)==1-F(5*2**n-4,6**n),n
print("q2 ok: 1-(5*2^n-4)/6^n ; n=3:",1-F(5*8-4,216))

# ---- s09-q3: 正四面体 OABC 1 辺 1
s1,s2,s3=sp.Rational(1,2),sp.Rational(2,3),sp.symbols('s3',positive=True)
# X=t(a+b+c)/3 が平面 PQR 上: t/3(1/s1+1/s2+1/s3)=1, t=1/2
sol=sp.solve(sp.Rational(1,6)*(1/s1+1/s2+1/s3)-1,s3); print("q3 s3=",sol)
# 座標で面積
O=np.zeros(3); A=np.array([1,0,0.]); B=np.array([0.5,math.sqrt(3)/2,0]); C=np.array([0.5,math.sqrt(3)/6,math.sqrt(6)/3])
P=A/2; Q=2*B/3; R=2*C/5
S=np.linalg.norm(np.cross(Q-P,R-P))/2; print("  area PQR:",S," sqrt14/30=",math.sqrt(14)/30)
G=(A+B+C)/3; Xp=G/2
nrm=np.cross(Q-P,R-P); print("  X on plane PQR? ",np.dot(nrm,Xp-P))
# X の三角形 PQR 内での係数
M=np.array([P,Q,R]).T; coef=np.linalg.solve(M,Xp); print("  X coefficients (p,q,r):",coef,coef.sum())

# ---- s09-q4: J_n=int_0^1 (1-x^2)^{n/2}
def J(n): return sp.integrate((1-x**2)**sp.Rational(n,2),(x,0,1))
Js=[sp.simplify(J(n)) for n in range(0,12)]
print("q4 J_0..:",Js[:6])
for n in range(1,12): assert sp.simplify((n+1)*Js[n]*Js[n-1]-sp.pi/2)==0
print("  (n+1)J_nJ_{n-1}=pi/2 ok n=1..11")
for n in [10,100,1000,10000]:
    # J_n = I_{n+1}, 数値
    xs=np.linspace(0,1,2000001); v=np.trapezoid((1-xs**2)**(n/2),xs); print("   n=%d sqrt(n)J_n=%.6f"%(n,math.sqrt(n)*v))
print("   sqrt(pi/2)=",math.sqrt(math.pi/2))

# ---- s09-q5: (a+1)(b+1)(c+1)=k abc
ks={}
for a in range(1,60):
    for b in range(a,400):
        for c in range(b,3000):
            num=(a+1)*(b+1)*(c+1); den=a*b*c
            if num%den==0: ks.setdefault(num//den,[]).append((a,b,c))
            if num<den*2: break   # k>=2 しかありえない（k=1 は不可能）。以降 c 増でさらに小さい
print("q5 k values:",sorted(ks))
for k in sorted(ks): print("  k=%d:"%k,ks[k])

# ---- s09-q6: 双曲線 x^2/4-y^2=1 に直交する 2 接線
# P(X,Y) を通る傾き m の直線 y=m(x-X)+Y が接する ⇔ |m|>1/2 かつ (Y-mX)^2=4m^2-1 ; 鉛直接線は x=±2
def perp_tangents(X,Y,tol=1e-9):
    A=X*X-4; Bq=-2*X*Y; Cq=Y*Y+1
    ms=[]
    if abs(A)<1e-12:
        if abs(Bq)>1e-12: ms=[-Cq/Bq]
    else:
        D=Bq*Bq-4*A*Cq
        if D>=0: ms=[(-Bq+math.sqrt(D))/(2*A),(-Bq-math.sqrt(D))/(2*A)]
    ms=[m for m in ms if abs(m)>0.5+1e-12]
    for i in range(len(ms)):
        for j in range(i+1,len(ms)):
            if abs(ms[i]*ms[j]+1)<1e-7: return True
    # 鉛直接線 x=±2 と水平接線（存在しない）
    return False
# 円周上の点を走査
bad=[]
for th in np.linspace(0,2*np.pi,3601):
    X,Y=math.sqrt(3)*math.cos(th),math.sqrt(3)*math.sin(th)
    if not perp_tangents(X,Y): bad.append((round(X,4),round(Y,4)))
print("q6 circle points failing:",bad)
print("  expected excluded:",(2*math.sqrt(15)/5,math.sqrt(15)/5))
# 漸近線との交点そのもの
for sx in (1,-1):
    for sy in (1,-1):
        print("  at",(sx*2*math.sqrt(15)/5,sy*math.sqrt(15)/5),perp_tangents(sx*2*math.sqrt(15)/5,sy*math.sqrt(15)/5))
# 円の外の点で成立しないこと（ランダム）
rng=np.random.default_rng(2); cnt=0
for _ in range(20000):
    X,Y=rng.uniform(-4,4,2)
    if abs(X*X+Y*Y-3)>1e-3 and perp_tangents(X,Y): cnt+=1
print("  off-circle points with perpendicular tangents:",cnt)
