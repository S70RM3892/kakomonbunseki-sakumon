"""セット05 の検算。python3 check_s01-05_s05.py"""
import sympy as sp, numpy as np
ok = lambda a, b: sp.simplify(a - b) == 0

print("===== s05-q1 はしごと人 =====")
M, m, g, l, th, mu, s, c = sp.symbols('M m g ell theta mu s c', positive=True)
# (1)(2) なめらかな鉛直壁。A まわりのモーメント: N_w ℓ sinθ = (Mℓ/2 + m s) g cosθ
Nw = (M*l/2 + m*s)*g*sp.cos(th)/(l*sp.sin(th))
print("ア N_w(人なし) =", sp.simplify(Nw.subs(m, 0)), " ウ μ の最小 =", sp.simplify((Nw.subs(m, 0)/(M*g))))
smax = sp.solve(sp.Eq(Nw, mu*(M+m)*g), s)[0]
print("オ s_max =", sp.simplify(smax))
sub = {M: m, sp.tan(th): sp.Rational(4, 3)}
smax_n = sp.simplify(smax.subs(th, sp.atan(sp.Rational(4, 3))).subs(M, m)/l)
print("問1 M=m, tanθ=4/3: s_max/ℓ =", smax_n, "; s=0 の μ:", sp.solve(smax_n, mu), " s=ℓ の μ:", sp.solve(smax_n - 1, mu))
print("   人なしの限界 μ = 1/(2tanθ) =", sp.Rational(3, 8))
# (3) 塀の角 C(なめらか, はしごに垂直な抗力), 床なめらか + 止め具
N = (M*l/2 + m*s)*g*sp.cos(th)/c
Rf = (M+m)*g - N*sp.cos(th)
Fs = N*sp.sin(th)
st = sp.solve(sp.Eq(Rf, 0), s)[0]
print("カ N =", N, " キ R =", Rf, " ケ 止め具 =", Fs, " ク s_t =", sp.simplify(st))
st_n = sp.simplify(st.subs({M: m, th: sp.pi/6, c: l/2})/l)
print("サ M=m, θ=30°, c=ℓ/2: s_t/ℓ =", st_n)
# 問2: 摩擦 μ でのすべりと浮き上がりの比較
Ns = sp.solve(sp.Eq(N*sp.sin(th), mu*Rf), s)[0]
print("問2 すべり出す s_s =", sp.simplify(Ns))
print("    s_t - s_s > 0 ?", sp.simplify(st - Ns))
# 数値: μ を変えて s_s < s_t
for muv in [0.1, 0.5, 2.0]:
    vals = {M: 1, m: 1, g: 9.8, l: 1, th: np.pi/6, c: 0.5, mu: muv}
    print(f"   μ={muv}: s_s={float(Ns.subs(vals)):.4f}, s_t={float(st.subs(vals)):.4f}")

print("===== s05-q2 電球の電流-電圧特性 =====")
p = np.log(0.50/0.30)/np.log(10/4)
def Ib(V): return 0.50*(V/10)**p
print(f"  特性 I = 0.50 (V/10)^{p:.4f}: I(2)={Ib(2):.3f} I(4)={Ib(4):.3f} I(5)={Ib(5):.3f} I(6)={Ib(6):.3f} I(8)={Ib(8):.3f} I(10)={Ib(10):.3f}")
# (2) 直列 R=20, E=10
from math import isclose
def solve(f, a, b):
    for _ in range(200):
        mid = (a+b)/2
        if f(a)*f(mid) <= 0: b = mid
        else: a = mid
    return (a+b)/2
V2 = solve(lambda V: Ib(V) - (10 - V)/20, 0.01, 10)
print(f"ヘ・ト 動作点 V={V2:.4f} V, I={Ib(V2):.4f} A, チ 電力 {V2*Ib(V2):.4f} W")
print(f"リ・ヌ 直列 2 個: I={Ib(5):.4f} A, 全電力 {10*Ib(5):.4f} W; 一定抵抗 20Ω とみなすと {10/40:.3f} A")
# (4) 内部抵抗 r=10 Ω の電池に 2 個並列: V + 2 I r = E
r = 10
V4 = solve(lambda V: 2*Ib(V) - (10 - V)/r, 0.01, 10)
print(f"ル 端子電圧 {V4:.4f} V, 各電流 {Ib(V4):.4f} A, ヲ 効率 {2*V4*Ib(V4)/(10*2*Ib(V4)):.4f}")
print(f"問2 r = (E - V)/(2I) = {(10-4.0)/(2*0.30):.3f} Ω")
# 1 個だけのとき(参考)
V1 = solve(lambda V: Ib(V) - (10 - V)/r, 0.01, 10); print(f"  参考: 1 個だけ V={V1:.3f} I={Ib(V1):.3f}")

print("===== s05-q3 気柱と弦 =====")
f = 440.0; L1, L2 = 18.5e-2, 57.9e-2
lam = 2*(L2 - L1); vv = f*lam; De = (L2 - 3*L1)/2
print(f"あ λ = {lam:.4f} m, え v = {vv:.2f} m/s, お Δ = {De*100:.2f} cm")
gam, R, Mm = 1.40, 8.31, 2.90e-2
T = vv**2*Mm/(gam*R)
print(f"か T = {T:.1f} K")
T0s, dT, f0s = sp.symbols('T0 dT f0', positive=True)
ratio = sp.sqrt((T0s + dT)/T0s)
print("け 一次:", sp.series(ratio, dT, 0, 2).removeO(), " → うなり f0 ΔT/(2T0)")
print(f"こ うなり f0ΔT/(2T0) = {440*6/(2*300):.3f} Hz, 厳密 {440*(np.sqrt(306/300)-1):.3f} Hz")
print(f"問1 ΔL1 = (λ/4)(ΔT/(2T0)) = {lam/4*6/600*1000:.3f} mm, 厳密 {(lam/4*(np.sqrt(306/300)-1))*1000:.3f} mm")
print("し S'/S = T/T0 (厳密に) =", 306/300)
