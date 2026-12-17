"""セット01 検算 (s01-q1 .. s01-q6)"""
from sympy import *
from fractions import Fraction as Fr
import itertools, math
import numpy as np

x = symbols('x')
print("== s01-q1")
print("問1 余り:", rem(x**2027, x**2+x+1, x))
I = integrate(x**2*log(x), (x, 1, E))
print("問2:", simplify(I), "=", (2*E**3+1)/9, N(I), N((2*E**3+1)/9))

print("== s01-q2 じゃんけん: 状態遷移の全列挙と一般項 (2n-1)/3^n")
def step_probs(k):
    # k人が1回じゃんけん -> 残る人数の分布 (あいこは k のまま)
    out = {}
    for hands in itertools.product(range(3), repeat=k):
        s = set(hands)
        if len(s) != 2:
            nxt = k
        else:
            a, b = s
            win = a if (a - b) % 3 == 2 else b   # (勝ち手 - 負け手) % 3 == 2 となる規則: 0グー 1チョキ 2パー? 方向はどちらでも人数分布は同じ
            nxt = sum(1 for h in hands if h == win)
        out[nxt] = out.get(nxt, 0) + Fr(1, 3**k)
    return out
T3, T2 = step_probs(3), step_probs(2)
print("3人:", T3, " 2人:", T2)
dist = {3: Fr(1)}
for n in range(1, 9):
    new = {}
    done = Fr(0)
    for k, p in dist.items():
        for k2, q in (T3 if k == 3 else T2).items():
            if k2 == 1: done += p*q
            else: new[k2] = new.get(k2, 0) + p*q
    dist = new
    print(n, done, Fr(2*n-1, 3**n), done == Fr(2*n-1, 3**n))
print("総和:", sum(Fr(2*n-1, 3**n) for n in range(1, 200)) )

print("== s01-q3 p^q+q^p が素数")
ps = list(primerange(2, 80))
print([(p, q) for p in ps for q in ps if isprime(p**q + q**p)])

print("== s01-q4 四面体の切断")
# O原点, A=e1, B=e2, C=e3 (体積比はアフィン不変)
O = Matrix([0,0,0]); A = Matrix([1,0,0]); B = Matrix([0,1,0]); C = Matrix([0,0,1])
P = A/2; Q = Rational(2,3)*B; R = (B+C)/2
u = symbols('u')
nrm = (Q-P).cross(R-P)
X = A + u*(C-A)
su = solve((X-P).dot(nrm), u)[0]
print("S = A + u(C-A), u =", su, " → AS:SC =", su, ":", 1-su)
S = X.subs(u, su)
def tv(a,b,c,d): return abs(Matrix.hstack(b-a,c-a,d-a).det())/6
Vtot = tv(O,A,B,C)
Voc = tv(O,C,R,S) + tv(O,P,Q,R) + tv(O,P,R,S)
print("O,C 側の体積比:", Voc/Vtot, " A,B 側:", 1 - Voc/Vtot)
# 別解: 平面より O 側の四面体 (切片 1/2, 2/3, 2) から x+y+z>1 の部分を除く
Tbig = Rational(1,2)*Rational(2,3)*2 / 1   # 単体(体積1/6)に対する比
print("別解:", Tbig*(1 - Rational(1,2)*Rational(2,3)*Rational(3,4)))
rng = np.random.default_rng(0)
r = rng.random((3000000,3)); r = r[r.sum(1) <= 1]
print("モンテカルロ:", ((2*r[:,0]+1.5*r[:,1]+0.5*r[:,2]) <= 1).mean())

print("== s01-q5 y=xe^{-x} への接線の本数")
def ntangent(a, b):
    # g(t) = (t^2 - a t + a) e^{-t} = b の実数解の個数 (細かい格子で符号変化を数える)
    t = np.linspace(-12, 40, 400001)
    h = (t*t - a*t + a)*np.exp(-t) - b
    sg = np.sign(h)
    return int(np.sum(sg[1:]*sg[:-1] < 0))
def predicted(a, b):
    f = a*math.exp(-a); l = (4-a)*math.exp(-2)
    if abs(a-2) < 1e-12: return False
    return b > 0 and min(f, l) < b < max(f, l)
bad = 0; cnt = 0
for a in np.linspace(-1.5, 6, 31):
    for b in np.linspace(-0.4, 0.8, 25):
        if abs(b) < 1e-9: continue
        f = a*math.exp(-a); l = (4-a)*math.exp(-2)
        if min(abs(b-f), abs(b-l)) < 2e-3: continue   # 境界のごく近くは除く
        n = ntangent(a, b); cnt += 1
        if (n == 3) != predicted(a, b): bad += 1; print("不一致", a, b, n)
print("格子点", cnt, "個で不一致", bad)
# 境界上: b = 曲線上 (接点の重解) / 変曲点の接線上 → 2本以下
for (a,b) in [(1, math.exp(-1)), (0.5, 3.5*math.exp(-2)), (3, 3*math.exp(-3)), (2, 2*math.exp(-2)+0.01)]:
    t = np.linspace(-12, 40, 400001); h = (t*t - a*t + a)*np.exp(-t) - b
    ah = np.abs(h); dbl = int(np.sum((ah[1:-1] < ah[:-2]) & (ah[1:-1] < ah[2:]) & (ah[1:-1] < 1e-7) & (np.sign(h[:-2]) == np.sign(h[2:]))))
    print("境界・例外点", (a,b), "符号変化する解", ntangent(a,b), "+ 重解", dbl, "= 接線", ntangent(a,b)+dbl, "本")
# 2 点で接する直線(複接線)がないこと: f(x)-L が二重根を2つもたない → 変曲点 1 つから論証。数値でも確認
tt = symbols('t')
g = (tt**2 - symbols('a')*tt + symbols('a'))*exp(-tt)
print("g'(t) =", factor(simplify(diff(g, tt)*exp(tt))), "* e^{-t}")

print("== s01-q6 γ の小数第1位")
n = 10**7
H = sum(1.0/k for k in range(1, n+1))
print("a_n (n=1e7) =", H - math.log(n))
print("e_1 = 1 - log(3/2) =", 1 - math.log(1.5), "< 0.6:", 1-math.log(1.5) < 0.6)
print("与えた近似値で: 1 - (log3 - log2) =", 1 - (1.0986 - 0.6931))
ok = all(math.log((k+1)/k) < (1/k + 1/(k+1))/2 and math.log((k+0.5)/(k-0.5)) > 1/k for k in range(1, 10000))
print("台形・中点の不等式 k<1e4 で成立:", ok)
