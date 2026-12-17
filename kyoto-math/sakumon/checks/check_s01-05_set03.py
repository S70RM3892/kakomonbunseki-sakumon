"""セット03 検算 (s03-q1 .. s03-q6)"""
from sympy import *
from fractions import Fraction as Fr
import itertools, math
import numpy as np
x = symbols('x')
print("== s03-q1")
al = exp(2*pi*I/7)
p1 = prod([1-al**k for k in range(1,7)]); p2 = prod([2-al**k for k in range(1,7)])
print("Π(1-α^k) =", N(p1, 20), "  Π(2-α^k) =", N(p2, 20))
for k in range(1,7):  # α を他の原始7乗根にしても同じ
    a2 = exp(2*pi*I*k/7); print(k, N(prod([1-a2**j for j in range(1,7)]),12), N(prod([2-a2**j for j in range(1,7)]),12))
J = integrate(tan(x)**3, (x, 0, pi/4)); print("問2:", simplify(J), N(J), N(Rational(1,2)-log(2)/2))

print("== s03-q2 立方体の表面上の P, PA・PB")
A = np.array([0,0,0.]); B = np.array([1,0.5,1.])   # B は辺の中点
rng = np.random.default_rng(2)
best = [9, -9]
for face in range(6):
    ax, val = face//2, face%2
    pts = rng.random((200000,3)); pts[:,ax] = val
    ip = np.einsum('ij,ij->i', A-pts, B-pts)
    best = [min(best[0], ip.min()), max(best[1], ip.max())]
print("最小 ≈", best[0], "最大 ≈", best[1])
for P in [np.array([.5,0,.5]), np.array([0,1,0.]), np.array([1,1,0.]), np.array([0,1,1.]), np.array([1,1,1.]), np.array([0,0,0.])]:
    print(P, (A-P)@(B-P))

print("== s03-q3")
xs = np.linspace(1e-6, 60, 600000)
print("e^x - (1+x+x^2/2+x^3/6) の最小値(x>0):", np.min(np.exp(xs)-(1+xs+xs**2/2+xs**3/6)))
for v in [1e-2,1e-4,1e-8,1e-16,1e-40]:
    print(v, v*math.log(v)**2)
print("sympy limit:", limit(x*log(x)**2, x, 0, '+'))

print("== s03-q4 円周の 2n 等分点から 3 点")
for n in range(2, 13):
    pts = range(2*n); ac = rt = ob = 0
    for a,b,c in itertools.combinations(pts, 3):
        gaps = sorted([b-a, c-b, 2*n-(c-a)])  # 弧の長さ(単位: π/n)
        g = gaps[-1]
        if g < n: ac += 1
        elif g == n: rt += 1
        else: ob += 1
    tot = math.comb(2*n,3)
    assert Fr(ac,tot) == Fr(n-2, 2*(2*n-1)) and Fr(rt,tot) == Fr(3, 2*n-1), n
    print(n, "鋭角", Fr(ac,tot), "直角", Fr(rt,tot), "鈍角", Fr(ob,tot))
print("式 (n-2)/(2(2n-1)), 3/(2n-1) と一致。n→∞ で 1/4, 0")

print("== s03-q5 gcd(2^m-1, 2^n-1) = 2^gcd(m,n)-1")
assert all(math.gcd(2**m-1, 2**n-1) == 2**math.gcd(m,n)-1 for m in range(1,61) for n in range(1,61))
print("m,n<=60 で成立")
L = [n for n in range(1,61) if math.gcd(2**n-1, 2**24-1) == 15]
print("1<=n<=60 で gcd(2^n-1, 2^24-1)=15 となる n:", L, len(L))

print("== s03-q6 直交する 2 接線の接点を結ぶ弦の通過領域")
# 弦の上の点を集める
pts = []
for a in np.concatenate([np.linspace(0.01, 30, 3000), -np.linspace(0.01,30,3000)]):
    b = -1/(4*a)
    for s in np.linspace(0,1,201):
        X = a + (b-a)*s; pts.append((X, X*X + 0 if False else (a*a + (b*b-a*a)*s)))
pts = np.array(pts)
print("すべて y >= x^2:", np.all(pts[:,1] >= pts[:,0]**2 - 1e-9))
print("x=0 上の点の y:", np.unique(np.round(pts[np.abs(pts[:,0])<1e-12][:,1], 9)))
# 逆向き: y > x^2, x≠0 の点が弦に乗るか (焦点を通る傾き m の直線の弦)
rng = np.random.default_rng(3); bad = 0
for _ in range(20000):
    X = rng.uniform(-3,3); Y = rng.uniform(X*X, X*X+5)
    if abs(X) < 1e-6: continue
    m = (Y-0.25)/X  # 焦点 (0,1/4) を通る直線
    r = np.roots([1, -m, -0.25]); a, b = r.min(), r.max()
    if not (abs(a*b + 0.25) < 1e-9 and a <= X <= b): bad += 1
print("y>x^2, x≠0 の点が弦上にない例:", bad)
