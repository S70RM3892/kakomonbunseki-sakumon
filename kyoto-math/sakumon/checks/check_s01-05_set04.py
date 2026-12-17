"""セット04 検算 (s04-q1 .. s04-q6)"""
from sympy import *
from fractions import Fraction as Fr
import itertools, math
import numpy as np
x = symbols('x')
print("== s04-q1")
V = pi*integrate(((x+1)/2)**2, (x,-1,1)) - pi*integrate(x, (x,0,1))
print("体積 =", simplify(V))
xs = np.linspace(-1,1,2000001)
r_out = (xs+1)/2; r_in = np.where(xs>0, np.sqrt(np.clip(xs,0,None)), 0)
print("数値(円環の断面積を積分):", np.trapezoid(np.pi*(r_out**2-r_in**2), xs), float(pi/6))

print("== s04-q2")
pA = Fr(1,2)*Fr(3,5); pB = Fr(1,2)*Fr(1,5)
post = pA/(pA+pB); print("P(A|赤) =", post)
print("2個目も赤:", post*Fr(2,4) + (1-post)*Fr(0,4))
# 全列挙で確認
tot = Fr(0); red1 = Fr(0); red12 = Fr(0); red1A = Fr(0)
for bag, balls in [("A", "RRRWW"), ("B", "RWWWW")]:
    for i, j in itertools.permutations(range(5), 2):
        p = Fr(1,2)*Fr(1,20)
        if balls[i]=="R":
            red1 += p
            if bag=="A": red1A += p
            if balls[j]=="R": red12 += p
print("全列挙:", red1A/red1, red12/red1)

print("== s04-q3 x^2-3y^2=1, y<=1000")
sols = [(int(math.isqrt(1+3*y*y)), y) for y in range(1, 10**5) if math.isqrt(1+3*y*y)**2 == 1+3*y*y]
print("全探索 y<1e5:", sols)
a, b = 2, 1; L=[]
for n in range(1, 9):
    L.append((a,b)); a, b = 2*a+3*b, a+2*b
print("(2+√3)^n:", L)
print("y<=1000:", [s for s in sols if s[1] <= 1000])
# 降下写像の確認
for (X,Y) in sols[1:]:
    assert (2*X-3*Y, 2*Y-X) in sols and 0 < 2*Y-X < Y

print("== s04-q4 立体射影")
X, Y = symbols('X Y', real=True)
R2 = X**2+Y**2
px, py, pz = 2*X/(R2+1), 2*Y/(R2+1), (R2-1)/(R2+1)
eq = simplify((px + py - pz - 1)*(R2+1))
print("像の方程式:", expand(eq), "=0 →", expand(-eq/2))
# 数値: C 上の点をとって射影
n = np.array([1,1,-1])/math.sqrt(3); d = 1/math.sqrt(3)
c0 = n*d; rr = math.sqrt(1-d*d)
e1 = np.array([1,-1,0])/math.sqrt(2); e2 = np.cross(n, e1)
mx = 0
for th in np.linspace(0, 2*np.pi, 721):
    P = c0 + rr*(np.cos(th)*e1 + np.sin(th)*e2)
    Q = P[:2]/(1-P[2])
    mx = max(mx, abs(np.hypot(Q[0]-0.5, Q[1]-0.5) - math.sqrt(0.5)))
    # z>0 ⇔ X+Y>1
    if abs(P[2]) > 1e-9: assert (P[2] > 0) == (Q[0]+Q[1] > 1)
print("中心(1/2,1/2) 半径 1/√2 からのずれの最大:", mx)
print("C の z の範囲:", min(c0[2] + rr*(np.cos(t)*e1[2]+np.sin(t)*e2[2]) for t in np.linspace(0,2*np.pi,2001)), max(c0[2] + rr*(np.cos(t)*e1[2]+np.sin(t)*e2[2]) for t in np.linspace(0,2*np.pi,2001)))

print("== s04-q5 w = z + 1/z, |z| = r")
for r in [1.5, 2+math.sqrt(3)-1e-6, 2+math.sqrt(3)+1e-6, 5]:
    A_, B_ = r+1/r, r-1/r
    w0 = 2+3j
    inside = (w0.real/A_)**2 + (w0.imag/B_)**2 < 1
    print("r=%.6f 長半径 %.4f 短半径 %.4f 焦点距離^2 %.4f 2+3i 内部: %s" % (r, A_, B_, A_*A_-B_*B_, inside))
print("|w0-2|+|w0+2| =", abs(2+3j-2)+abs(2+3j+2))

print("== s04-q6 x^n + x - 1 = 0")
import mpmath as mp
mp.mp.dps = 120
prev = 0
def eps(n):
    # 1-a_n = ε は n*log(1-ε) = log ε の解 (0<ε<1/2)。二分法
    lo, hi = mp.mpf(10)**(-mp.mp.dps+5), mp.mpf('0.5')
    for _ in range(400):
        mid = (lo+hi)/2
        if n*mp.log1p(-mid) - mp.log(mid) > 0: lo = mid
        else: hi = mid
    return (lo+hi)/2
for n in [1,2,3,4,5,10,100,10**3,10**4,10**6,10**9,10**12,10**20,10**40]:
    e = eps(n); a = 1-e
    assert abs(a**n + a - 1) < mp.mpf(10)**-30
    print(n, "a_n =", mp.nstr(a, 12), " n(1-a_n)/log n =", mp.nstr(n*e/mp.log(n), 10) if n>1 else "-", " 下からの評価 a_n(1-loglog n/log n) =", mp.nstr(a*(1-mp.log(mp.log(n))/mp.log(n)), 10) if n>2 else "")
    if n >= 3: assert a*(1-mp.log(mp.log(n))/mp.log(n)) < n*e/mp.log(n) < 1
    assert a > prev; prev = a
