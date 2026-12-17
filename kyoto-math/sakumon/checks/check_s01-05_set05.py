"""セット05 検算 (s05-q1 .. s05-q6)"""
from sympy import *
from fractions import Fraction as Fr
import itertools, math
import numpy as np
x = symbols('x')
print("== s05-q1")
print("2^m = 3^n (m,n>=1) の解 m,n<=60:", [(m,n) for m in range(1,61) for n in range(1,61) if 2**m == 3**n])
J = integrate(1/(exp(x)+1), (x,0,1))
print("問2:", simplify(J), N(J), N(1+log(2)-log(E+1)), N(log(2*E/(E+1))))

print("== s05-q2 AB=5, AC=8, BC=7")
A = Matrix([0,0]); B = Matrix([5,0]); C = Matrix([4, 4*sqrt(3)])
print("BC =", sqrt(((B-C).T*(B-C))[0]))
a, b, c = 7, 8, 5
K = Rational(1,2)*5*8*sqrt(3)/2
s = Rational(a+b+c, 2); r = K/s; R = Rational(a*b*c)/(4*K)
Iv = (a*A + b*B + c*C)/(a+b+c)
X, Y = symbols('X Y')
Ov = solve([ (X-A[0])**2+(Y-A[1])**2 - ((X-B[0])**2+(Y-B[1])**2), (X-A[0])**2+(Y-A[1])**2 - ((X-C[0])**2+(Y-C[1])**2)], [X,Y])
Ov = Matrix([Ov[X], Ov[Y]])
print("面積", K, " r =", simplify(r), " R =", simplify(R), " I =", list(Iv), " O =", list(Ov))
print("OI =", simplify(sqrt(((Ov-Iv).T*(Ov-Iv))[0])), " (オイラーの式 R^2-2Rr =", simplify(R**2-2*R*r), ")")

print("== s05-q3 n! が 2^(n-1) で割り切れる n")
def v2(m):
    k=0
    while m%2==0: m//=2; k+=1
    return k
L = [n for n in range(1,1025) if v2(math.factorial(n)) >= n-1]
print("n<=1024:", L)
assert all(v2(math.factorial(n)) == n - bin(n).count('1') for n in range(1,1025))
print("v2(n!) = n - (2進の1の個数) を n<=1024 で確認")

print("== s05-q4 2直線に接する球面の半径の最小")
s_, t_ = symbols('s t')
P = Matrix([0,0,1]) + s_*Matrix([3,0,-3]); Q = Matrix([2,3,2]) + t_*Matrix([3,-6,0])
u = Matrix([1,0,-1]); v = Matrix([1,-2,0])
sol = solve([(Q-P).dot(u), (Q-P).dot(v)], [s_, t_]); print(sol)
P0 = P.subs(sol); Q0 = Q.subs(sol); M = (P0+Q0)/2
print("P =", list(P0), " Q =", list(Q0), " PQ =", sqrt((Q0-P0).dot(Q0-P0)), " 中心 =", list(M), " 半径 =", sqrt((Q0-P0).dot(Q0-P0))/2)
n_ = u.cross(v); print("u×v =", list(n_), " (Q0-P0)∥n:", (Q0-P0).cross(n_) == zeros(3,1))
print("ねじれ: (A2-A1)・(u×v) =", (Matrix([2,3,2])-Matrix([0,0,1])).dot(n_), "≠0")
# 数値: 中心 C を乱数でとり, d(C,ℓ1)=d(C,ℓ2) となる点の上で半径の最小を探す
def dl(Cp, A0, d):
    w = Cp - A0; d = d/np.linalg.norm(d); return np.linalg.norm(w - (w@d)*d)
A1 = np.array([0,0,1.]); d1 = np.array([1,0,-1.]); A2 = np.array([2,3,2.]); d2 = np.array([1,-2,0.])
rng = np.random.default_rng(5); best = 9
for _ in range(400000):
    Cp = rng.uniform(-3,6,3)
    r1, r2 = dl(Cp,A1,d1), dl(Cp,A2,d2)
    best = min(best, max(r1, r2))   # 接する球面の半径は r1=r2 で, max(r1,r2) >= 最小値
print("数値で max(d1,d2) の最小 ≈", best, " (3/2 以上であることの確認)")
Mn = np.array([float(c) for c in M]); print("中心での距離:", dl(Mn,A1,d1), dl(Mn,A2,d2))

print("== s05-q5 ランダムウォーク")
def absorb(p, nmax=4000):
    p = Fr(p) if not isinstance(p, float) else p
    q = 1 - p
    dist = {0: 1}; win = 0; Et = 0
    for n in range(1, nmax):
        new = {}
        for k, pr in dist.items():
            for k2, w in ((k+1, p), (k-1, q)):
                if k2 == 3: win += pr*w; Et += n*pr*w
                elif k2 == -1: Et += n*pr*w
                else: new[k2] = new.get(k2, 0) + pr*w
        dist = new
    return win, Et
for p in [0.5, 0.3, 0.7, 0.9]:
    w, Et = absorb(p)
    q = 1-p
    print("p=%.1f  P(3に到達) 数値 %.12f 式 %.12f   E[T] 数値 %.10f 式 %.10f" % (p, w, p**3/(p*p+q*q), Et, 1+2*p/(p*p+q*q)))
pp = symbols('p', positive=True); qq = 1-pp
r = qq/pp
print("ギャンブラーの破産の式と一致:", simplify((1-r)/(1-r**4) - pp**3/(pp**2+qq**2)))

print("== s05-q6 F(x) = ∫_0^π |sin t - x| dt")
ts = np.linspace(0, np.pi, 200001)
F = lambda xx: np.trapezoid(np.abs(np.sin(ts)-xx), ts)
xs = np.linspace(0,1,2001); vals = [F(v) for v in xs]
i = int(np.argmin(vals)); print("最小 ≈", vals[i], "at x ≈", xs[i], "  2√2-2 =", 2*math.sqrt(2)-2, " 1/√2 =", 1/math.sqrt(2))
al = symbols('alpha')
Fa = 4*cos(al) + 4*al*sin(al) - pi*sin(al) - 2
print("F(α) の導関数:", factor(simplify(diff(Fa, al))), " F(π/4) =", simplify(Fa.subs(al, pi/4)))
print("端: F(0) =", F(0.0), " F(1) =", F(1.0), " 式:", float(Fa.subs(al,0)), float(Fa.subs(al,pi/2)))
