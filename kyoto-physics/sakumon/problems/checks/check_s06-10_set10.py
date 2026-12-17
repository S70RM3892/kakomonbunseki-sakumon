"""セット10 の検算 (s10-q1 ばねでつないだ 2 物体, s10-q2 コイルと磁場の帯, s10-q3 くさび形空気層)"""
import sympy as sp, numpy as np
from common_s06_10 import ok, rk4
print("=== s10-q1 ===")
m, M, k, d, t = sp.symbols('m M k d t', positive=True)
t1 = sp.pi/2*sp.sqrt(M/k); v0 = d*sp.sqrt(k/M)
ok("ウ 壁の力積 = M v0", M*v0, d*sp.sqrt(k*M))
vG = M*v0/(m + M); mu = m*M/(m + M); w = sp.sqrt(k/mu)
ok("オ ω", w, sp.sqrt(k*(m + M)/(m*M)))
xmax = v0/w; ok("問2 最大の伸び", xmax, d*sp.sqrt(m/(m + M)))
ok("問2 独立(エネルギー)", sp.sqrt((sp.Rational(1,2)*k*d**2 - sp.Rational(1,2)*(m+M)*vG**2)*2/k), d*sp.sqrt(m/(m+M)))
vAmax = 2*vG; vBmin = vG - m*v0/(m + M)
ok("キ A の最大速さ", vAmax, 2*M*v0/(m + M)); ok("ク B の最小速度", vBmin, (M - m)*v0/(m + M))
ok("ケ 重心の運動エネルギー割合", (sp.Rational(1,2)*(m+M)*vG**2)/(sp.Rational(1,2)*k*d**2), M/(m + M))
ok("シ M=m: A が止まる間隔", (2*sp.pi/w).subs(M, m), sp.pi*sp.sqrt(2*m/k))
mn, kn, dn = 1.0, 1.0, 1.0
def f(tt, s):
    xA, xB, vA, vB = s; ext = xB - xA - 1.0
    FA = kn*ext; FB = -kn*ext
    if xA <= 0 and FA < 0: FA = 0.0; vA = 0.0
    return np.array([vA, vB, FA/mn, FB/mn])
tt = np.linspace(0, 15, 300001); s = rk4(f, np.array([0.0, 1.0 - dn, 0.0, 0.0]), tt)
iA = np.where(s[:,0] > 1e-9)[0][0]
print(f"数値: A が壁を離れる時刻 {tt[iA]:.4f}, 理論 {np.pi/2:.4f}; 離れた後の最大の伸び {np.max(s[iA:,1]-s[iA:,0]-1):.4f}, 理論 {1/np.sqrt(2):.4f}")
print(f"数値: A の最大速さ {np.max(s[:,2]):.4f} (理論 2vG = v0 = 1), B の最小速さ(離れた後) {np.min(s[iA:,3]):.4f} (0)")
vA = s[iA+10:,2]; idx = np.where((vA[1:-1] < vA[:-2]) & (vA[1:-1] <= vA[2:]))[0] + 1
print("数値: A の速さが極小 (0) になる時刻:", np.round(tt[iA+10:][idx][:3], 4), " 間隔理論", round(np.pi*np.sqrt(2), 4))

print("=== s10-q2 ===")
B, a, R, m, v, x, v0 = sp.symbols('B a R m v x v0', positive=True)
F = B**2*a**2*v/R
dvdx = -F/(m*v); ok("参考 dv/dx", dvdx, -B**2*a**2/(m*R))
v1 = v0 - B**2*a**3/(m*R); v2 = v0 - 2*B**2*a**3/(m*R)
ok("v0+v2=2v1", v0 + v2, 2*v1)
ok("力積と電気量", m*(v0 - v1), B*a*(B*a**2/R))
tau = m*R/(B**2*a**2)
Jin = sp.Rational(1,2)*m*(v0**2 - v1**2); Jout = sp.Rational(1,2)*m*(v1**2 - v2**2)
ok("熱の比", Jin/Jout, (v0 + v1)/(v1 + v2))
ok("熱の合計", Jin + Jout, sp.Rational(1,2)*m*(v0**2 - v2**2))
Bn, an, Rn, mn, v0n, wn = 1.0, 1.0, 1.0, 1.0, 3.0, 2.0
def dphi(xf, vv):
    xb = xf - an; r = 0.0
    if 0 < xf < wn: r += vv
    if 0 < xb < wn: r -= vv
    return Bn*an*r
def g(tt, s):
    e = dphi(s[0], s[1]); return np.array([s[1], -(e*e/Rn)/s[1]/mn if s[1] > 0 else 0.0])
tt = np.linspace(0, 6, 600001); s = rk4(g, np.array([-0.5, v0n]), tt)
iin = np.where(s[:,0] > an)[0][0]; iout = np.where(s[:,0] - an > wn)[0][0]
print(f"数値: 入りきった速さ {s[iin,1]:.5f} (理論 {v0n - 1:.5f}), 出きった速さ {s[iout,1]:.5f} (理論 {v0n - 2:.5f})")
t_in = tt[iin] - tt[np.where(s[:,0] > 0)[0][0]]
print(f"数値: 入る時間 {t_in:.5f}, 理論 τ ln(v0/v1) = {np.log(v0n/(v0n-1)):.5f}")
# w < a の場合: 帯がコイルの内側に入りきっている間は電流 0
an2, wn2 = 2.0, 1.0
def dphi2(xf, vv):
    xb = xf - an2; r = 0.0
    if 0 < xf < wn2: r += vv
    if 0 < xb < wn2: r -= vv
    return Bn*an2*r
print("w<a: 前辺位置 x=1.5 (帯は 0<x<1, 後辺 -0.5) での dΦ/dt =", dphi2(1.5, 1.0), "→ 電流 0")

print("=== s10-q3 ===")
lam, L, D0, l0, alpha = 589e-9, 50e-3, 0.10e-3, 40e-3, 2.31e-5
print(f"さ 縞の間隔 = λL/(2D0) = {lam*L/(2*D0):.3e} m")
rate = alpha*l0/lam
print(f"x=L/2 で 1 K あたり移動する縞 = αℓ0/λ = {rate:.3f} 本/K")
rng = np.random.default_rng(10)
Ts = np.array([20, 30, 40, 50, 60, 70])
Ncount = np.round(rate*(Ts - 20) + np.r_[0, rng.uniform(-0.6, 0.6, len(Ts)-1)]).astype(int)
print("表: T", list(Ts), " N", list(Ncount))
slope = np.polyfit(Ts, Ncount, 1)[0]; ends = (Ncount[-1]-Ncount[0])/(Ts[-1]-Ts[0])
print(f"最小二乗の傾き = {slope:.4f} 本/K, 両端 = {ends:.4f}")
for sl in [slope, ends]:
    print(f"  α = slope*λ/ℓ0 = {sl*lam/l0:.3e} /K")
n1 = 2.9e-4*273/293; dn = -n1*40/313
print(f"空気が 40 K 上昇: Δn ≈ {dn:.2e}; x=L/2 (d=D0/2) の光路差の変化 2dΔn = {2*(D0/2)*dn:.2e} m = {2*(D0/2)*dn/lam:.3f} 波長")
x, Lx, dl, lm = sp.symbols('x L Delta_l lambda', positive=True)
Nx = 2*(x*dl/Lx)/lm
ok("x=L/2 で N=Δl/λ", Nx.subs(x, Lx/2), dl/lm)
print(f"ガラスの熱膨張の影響の目安: 台(石英)α=0.59e-6 なら ℓ0 の伸び比 {0.59e-6/alpha:.3f}")
print("=== s10-q3 (追加) ===")
n20 = 2.93e-4*273/293; n70 = 2.93e-4*273/343
print(f"n-1: 20°C {n20:.3e}, 70°C {n70:.3e}, Δn = {n70-n20:.2e}; x=L/2 の光路差の変化 = {2*(0.10e-3/2)*(n70-n20)/589e-9:.4f} 波長 (N≈78 に比べ無視できる)")
print(f"し 1 K あたり (α=2.3e-5) = {2.3e-5*40e-3/589e-9:.3f} 本/K")
print(f"こ の確認: 50 K で Δℓ = {2.3e-5*40e-3*50:.2e} m, 間隔 {589e-9*50e-3/(2*(0.10e-3+2.3e-5*40e-3*50)):.3e} m (加熱前 1.473e-4)")
