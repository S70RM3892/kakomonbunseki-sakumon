"""セット02 検算 (s02-q1 .. s02-q6)"""
from sympy import *
from fractions import Fraction as Fr
import itertools, math
import numpy as np
x = symbols('x')
print("== s02-q1")
print(solve(sin(2*x)-sin(x), x))
S = integrate(sin(2*x)-sin(x), (x,0,pi/3)) + integrate(sin(x)-sin(2*x), (x,pi/3,pi))
print("面積 =", simplify(S))
xs = np.linspace(0, np.pi, 2000001)
print("数値:", np.trapezoid(np.abs(np.sin(xs)-np.sin(2*xs)), xs))

print("== s02-q2")
print("7^n mod 100 (n=1..8):", [pow(7,n,100) for n in range(1,9)])
print("7^n ≡ 1 mod 100 となる n<=40:", [n for n in range(1,41) if pow(7,n,100)==1])
print("7^2026 mod 1000 =", pow(7,2026,1000))

print("== s02-q3 z, z^2, z^3 が二等辺三角形")
def iso(z, tol=1e-9):
    A,B,C = z, z*z, z**3
    a,b,c = abs(B-C), abs(C-A), abs(A-B)
    if min(a,b,c) < 1e-12: return None
    if abs(((B-A)/(C-A)).imag) < 1e-12: return None  # 一直線
    return min(abs(a-b),abs(b-c),abs(c-a))
def on_locus(z, tol=1e-6):
    return abs(abs(z+1)-1) < tol or abs(abs(z)-1) < tol or abs(z.real+0.5) < tol
# 3 つの曲線上の点は二等辺, 外の点は二等辺でない
rng = np.random.default_rng(1); bad=0
for th in np.linspace(0.1, 6.2, 50):
    for z in [-1+np.exp(1j*th), np.exp(1j*th), -0.5+1j*(th-3.1)]:
        if abs(z.imag) < 1e-6: continue
        if iso(z) is None or iso(z) > 1e-9: bad+=1
for _ in range(20000):
    z = complex(*rng.uniform(-3,3,2))
    if on_locus(z, 1e-3) or abs(z.imag)<1e-3: continue
    if iso(z) < 1e-9: bad+=1
print("不一致", bad)
zz = symbols('z')
print("正三角形: |z|=1 かつ |z+1|=1 →", solve([symbols('X')**2+symbols('Y')**2-1, (symbols('X')+1)**2+symbols('Y')**2-1]))
for z in [complex(-0.5, math.sqrt(3)/2), complex(-0.5, -math.sqrt(3)/2)]:
    A,B,C = z, z*z, z**3; print(z, abs(A-B), abs(B-C), abs(C-A))
print("実軸上の除外点(退化): z=0,±1,-2,-1/2:", [ (z, z*z, z**3) for z in [0,1,-1,-2,-0.5]])

print("== s02-q4 プレゼント交換")
for n in range(1, 8):
    cnt = {}
    for p in itertools.permutations(range(n)):
        k = sum(1 for i in range(n) if p[i]==i); cnt[k] = cnt.get(k,0)+1
    E = Fr(sum(k*v for k,v in cnt.items()), math.factorial(n))
    print(n, "E[X] =", E, " 分布:", {k: Fr(v, math.factorial(n)) for k,v in sorted(cnt.items())} if n==5 else "")

print("== s02-q5 2x2x1 の直方体を対角線に垂直な平面で切る")
V = [np.array(v, float) for v in itertools.product([0,2],[0,2],[0,1])]
E = [(i,j) for i in range(8) for j in range(i+1,8) if np.sum(np.abs(V[i]-V[j])>0)==1]
nvec = np.array([2.,2.,1.])
def section(t):
    pts=[]
    for i,j in E:
        fi, fj = V[i]@nvec - t, V[j]@nvec - t
        if fi == 0: pts.append(V[i])
        if fi*fj < 0: pts.append(V[i] + (V[j]-V[i])*fi/(fi-fj))
    # 重複除去
    U=[]
    for p in pts:
        if all(np.linalg.norm(p-q)>1e-9 for q in U): U.append(p)
    if len(U) < 3: return len(U), 0.0
    c = sum(U)/len(U)
    e1 = U[0]-c; e1/=np.linalg.norm(e1); e2 = np.cross(nvec/3, e1)
    U.sort(key=lambda p: math.atan2((p-c)@e2, (p-c)@e1))
    area = 0.5*abs(sum(np.cross(U[k]-c, U[(k+1)%len(U)]-c)@(nvec/3) for k in range(len(U))))
    return len(U), area
for t in [0.5, 1, 2.5, 4, 4.25, 4.5, 4.75, 5, 6.5, 8.5]:
    print(" t=%.2f (OP=%.4f): %d角形, 面積 %.6f" % (t, t/3, *section(t)))
def Aproj(t):
    # 射影: (t-1)/2 <= x+y <= t/2 の部分の面積 (正方形 [0,2]^2)
    def F(c):
        c = min(max(c,0),4)
        return c*c/2 if c<=2 else 4-(4-c)**2/2
    return F(t/2) - F((t-1)/2)
ts = np.linspace(0.01, 8.99, 899)
print("射影公式 S=3A との最大誤差:", max(abs(section(t)[1]-3*Aproj(t)) for t in ts))
best = max(ts, key=lambda t: section(t)[1]); print("最大を与える t ≈", best, "最大値 ≈", section(best)[1], " 45/16 =", 45/16)
print("六角形になる t の範囲(数値):", min(t for t in ts if section(t)[0]==6), "〜", max(t for t in ts if section(t)[0]==6))
uu = symbols('u')
Sh = 3*( (uu**2/2 if False else 0) )
# 六角形の範囲 4<t<5 での式
t = symbols('t')
A_hex = (4-(4-t/2)**2/2) - ((t-1)/2)**2/2
print("六角形の面積 S(t) =", expand(3*A_hex), " 最大:", maximum(3*A_hex, t, Interval(4,5)))

print("== s02-q6 a1=0, a_{n+1}=sqrt(2+a_n)")
import mpmath as mp
mp.mp.dps = 60
a = mp.mpf(0)
for n in range(1, 41):
    if n in (1,2,3,5,10,20,40):
        print(n, mp.nstr(a, 20), " 2cos(pi/2^n) =", mp.nstr(2*mp.cos(mp.pi/2**n), 20), " 4^n(2-a_n) =", mp.nstr(4**n*(2-a), 15))
    a = mp.sqrt(2+a)
print("pi^2 =", mp.nstr(mp.pi**2, 15))
