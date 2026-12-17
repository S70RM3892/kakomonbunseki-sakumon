"""セット01 の検算(sympy + 数値計算)。python3 check_s01-05_s01.py"""
import sympy as sp, numpy as np

def rk4(f, y0, t):
    y = np.zeros((len(t), len(y0))); y[0] = y0
    for i in range(len(t) - 1):
        h = t[i+1]-t[i]; k1 = f(t[i], y[i]); k2 = f(t[i]+h/2, y[i]+h/2*k1)
        k3 = f(t[i]+h/2, y[i]+h/2*k2); k4 = f(t[i]+h, y[i]+h*k3)
        y[i+1] = y[i] + h/6*(k1+2*k2+2*k3+k4)
    return y

ok = lambda a, b: sp.simplify(a - b) == 0
print("===== s01-q1 台車に吊るした振り子 =====")
M, m, l, g, th0 = sp.symbols('M m l g theta0', positive=True)
v, V = sp.symbols('v V')
sol = sp.solve([m*v + M*V, sp.Eq(m*g*l*(1-sp.cos(th0)), m*v**2/2 + M*V**2/2)], [v, V], dict=True)
s = [d for d in sol if d[v].is_positive is not False and sp.simplify(d[v]).could_extract_minus_sign() is False][0]
vans = sp.sqrt(2*M*g*l*(1-sp.cos(th0))/(M+m))
print("エ v =", sp.simplify(s[v]), ok(s[v], vans))
print("オ V =", sp.simplify(s[V]), ok(s[V], -m/M*vans))
u = s[v] - s[V]
T = m*g + m*u**2/l   # 最下点で台車の加速度 0 → 台車は慣性系
Tans = m*g*(1 + 2*(M+m)*(1-sp.cos(th0))/M)
print("問1 張力 T =", sp.simplify(T), ok(T, Tans))
print("  M→∞ で mg(3-2cosθ0):", sp.simplify(sp.limit(Tans, M, sp.oo) - m*g*(3-2*sp.cos(th0))) == 0)
print("カ 台車の往復の幅 2mℓsinθ0/(M+m) (重心不動)")
# (3) 微小振動
th = sp.symbols('theta')
A = m*g*th/M
omega = sp.sqrt((M+m)*g/(M*l))
print("コ ω =", omega)
print("サ 周期比 =", sp.simplify(sp.sqrt(g/l)/omega))
# 小振幅の検算: エ の v を θ0 小で展開 → 相対速度 ℓθ0ω
urel = sp.series(sp.simplify(u.subs(th0, th0)), th0, 0, 2).removeO()
print("  相対速度の θ0 一次:", sp.simplify(urel), "= ℓθ0ω ?", ok(urel, l*th0*omega))
# 数値: 厳密な 2 自由度の運動方程式(ラグランジアン)で角振動数を確認
def sim(Mv, mv, lv, gv, a0):
    # 変数 X(台車), θ。x_b = X + l sinθ, y_b = -l cosθ
    def f(t, y):
        X, th_, Xd, thd = y
        # (M+m)Xdd + m l cos th thdd = m l sin th thd^2
        # cos th Xdd + l thdd = -g sin th
        A_ = np.array([[Mv+mv, mv*lv*np.cos(th_)], [np.cos(th_), lv]])
        b = np.array([mv*lv*np.sin(th_)*thd**2, -gv*np.sin(th_)])
        Xdd, thdd = np.linalg.solve(A_, b)
        return np.array([Xd, thd, Xdd, thdd])
    t = np.linspace(0, 20, 40001)
    y = rk4(f, np.array([0.0, a0, 0.0, 0.0]), t)
    thv = y[:, 1]
    # ゼロ交差から周期
    idx = np.where((thv[:-1] > 0) & (thv[1:] <= 0))[0]
    tz = t[idx] + (t[idx+1]-t[idx])*thv[idx]/(thv[idx]-thv[idx+1])
    per = np.mean(np.diff(tz))
    return per, y, t
for a0 in [0.3, 0.1, 0.03]:
    per, y, t = sim(2.0, 1.0, 1.0, 9.8, a0)
    wth = np.sqrt(3*9.8/2)
    print(f"  θ0={a0}: 数値周期 {per:.5f}, 理論 2π/ω {2*np.pi/wth:.5f}, 相対誤差 {per/(2*np.pi/wth)-1:.2e}")
# x-t: M=2m, 台車は 0〜-2ℓθ0/3, 小球は -ℓθ0〜ℓθ0/3
per, y, t = sim(2.0, 1.0, 1.0, 9.8, 0.03)
X = y[:, 0]; xb = X + np.sin(y[:, 1])
print(f"  M=2m θ0=0.03(小球を左に): 台車 x の範囲 [{X.min():.5f}, {X.max():.5f}] 理論 [-0.02, 0]")
print(f"                        小球 x の範囲 [{xb.min():.5f}, {xb.max():.5f}] 理論 [-0.03, 0.01]")
# 注意: sim は θ0>0(小球を右)で計算しているので、問題(小球を左)とは x の符号が逆の鏡像になる
# 最下点での張力の数値検算(θ0 大)
Mv, mv, lv, gv, a0 = 2.0, 1.0, 1.0, 9.8, 1.0
per, y, t = sim(Mv, mv, lv, gv, a0)
i = np.argmin(np.abs(y[:200, 1]) + (np.arange(200) < 5)*10) if False else None
# 最初に θ=0 を通る点
idx = np.where((y[:-1, 1] > 0) & (y[1:, 1] <= 0))[0][0]
thd = y[idx, 3]; Xd = y[idx, 2]
# 張力 = 台車の運動方程式から: M Xdd = T sinθ … θ=0 では 0。小球の y 方向: m ydd = T cosθ - m g
# ydd = l(cosθ thd^2 + sinθ thdd) → θ=0: l thd^2
Tnum = mv*gv + mv*lv*thd**2
Tth = float(Tans.subs({M: Mv, m: mv, l: lv, g: gv, th0: a0}))
print(f"  張力 数値 {Tnum:.5f} 理論 {Tth:.5f}")
vb = Xd + lv*thd
print(f"  最下点 小球の速さ 数値 {abs(vb):.5f} 理論 {float(vans.subs({M:Mv,m:mv,l:lv,g:gv,th0:a0})):.5f}")

print("===== s01-q2 鉛直レールの導体棒 =====")
B, L_, R, C, Lc, t = sp.symbols('B ell R C L t', positive=True)
vf = m*g*R/(B**2*L_**2)
print("ニ 終端速度", vf, " ヘ τ = v_f/g =", sp.simplify(vf/g))
a = sp.symbols('a')
asol = sp.solve(sp.Eq(m*a, m*g - C*B**2*L_**2*a), a)[0]
print("ト a =", asol)
# エネルギー比: コンデンサーのエネルギー / 位置エネルギーの減少
vv, h = sp.symbols('vv h', positive=True)
ratio = (C*(vv*B*L_)**2/2)/(m*g*h)
ratio = ratio.subs(h, vv**2/(2*asol))
print("チ 比 =", sp.simplify(ratio))
w = B*L_/sp.sqrt(m*Lc); y0 = m*g*Lc/(B**2*L_**2)
print("リ ω =", w, " ヌ y0 =", y0, " ル 2y0 =", 2*y0, " ヲ vmax =", sp.simplify(w*y0))
# 数値: (1) R の場合 v(t) と τ、(3) L の場合
mv, gv, Bv, lv, Rv, Cv, Lv = 0.1, 9.8, 0.5, 0.4, 2.0, 0.5, 0.2
def fR(t, y):
    v_ = y[1]; return np.array([v_, gv - Bv**2*lv**2*v_/(mv*Rv)])
tt = np.linspace(0, 20, 20001); yR = rk4(fR, np.array([0., 0.]), tt)
vfv = mv*gv*Rv/(Bv*lv)**2; tau = vfv/gv
k = np.searchsorted(tt, tau)
print(f"  R: 終端 {yR[-1,1]:.4f} 理論 {vfv:.4f}; v(τ)/v_f = {yR[k,1]/vfv:.4f} (1-1/e = {1-np.exp(-1):.4f})")
def fL(t, y):  # y = [y, v, I]
    yy, v_, I = y
    return np.array([v_, gv - I*Bv*lv/mv, v_*Bv*lv/Lv])
yL = rk4(fL, np.array([0., 0., 0.]), tt)
wv = Bv*lv/np.sqrt(mv*Lv)
print(f"  L: 最大落下 {yL[:,0].max():.5f} 理論 {2*mv*gv*Lv/(Bv*lv)**2:.5f}; 最大速さ {yL[:,1].max():.5f} 理論 {gv/wv:.5f}")
# C の場合は I = C Bℓ dv/dt なので運動方程式は代数的。a の値だけ表示
print(f"  C: a = {mv*gv/(mv+Cv*Bv**2*lv**2):.5f}")
# 向き: v 下向き(-y), B 紙面奥(-z) → v×B
print("  ホ v×B =", np.cross([0, -1, 0], [0, 0, -1]), "→ +x(右向き)")

print("===== s01-q3 リュッハルト法 =====")
P0, S_, V0, x, gam, pa, T0 = sp.symbols('P0 S V0 x gamma p_a T0', positive=True)
Piso = P0*V0/(V0 + S_*x)
print("い 等温 ΔP 一次:", sp.series(Piso - P0, x, 0, 2).removeO())
Pad = P0*(V0/(V0+S_*x))**gam
dPad = sp.series(Pad - P0, x, 0, 2).removeO()
print("え 断熱 ΔP 一次:", sp.simplify(dPad))
k_ = gam*P0*S_**2/V0
Tper = 2*sp.pi*sp.sqrt(m*V0/(gam*P0*S_**2))
print("か 周期:", Tper)
Tp = sp.symbols('T_p', positive=True)
print("き γ =", sp.solve(sp.Eq(Tp, Tper), gam)[0])
Tad = T0*(V0/(V0+S_*x))**(gam-1)
print("問1 ΔT 一次:", sp.simplify(sp.series(Tad - T0, x, 0, 2).removeO()))
# 数値
mv, Sv, V0v, pav, gv = 16.0e-3, 2.00e-4, 1.00e-2, 1.013e5, 9.80
P0v = pav + mv*gv/Sv
print(f"く P0 = {P0v:.5e} Pa")
Tmeas = 1.05
gv_ = 4*np.pi**2*mv*V0v/(P0v*Sv**2*Tmeas**2)
print(f"け γ = {gv_:.4f}  (T=1.05 s)")
for Tm in [1.04, 1.06]:
    print(f"   T={Tm}: γ={4*np.pi**2*mv*V0v/(P0v*Sv**2*Tm**2):.4f}")
print(f"   γ=1.40 なら T = {2*np.pi*np.sqrt(mv*V0v/(1.40*P0v*Sv**2)):.4f} s")
print("こ Cv/R = 1/(γ-1) =", 1/(1.40-1))
print("さ T_Ar/T_air = sqrt(1.40/(5/3)) =", np.sqrt(1.40/(5/3)))
# 近似なしの数値: 断熱の非線形な復元力で周期
def fr(t, y):
    xx, vv_ = y
    P = P0v*(V0v/(V0v+Sv*xx))**1.40
    return np.array([vv_, ((P - pav)*Sv - mv*gv)/mv])
tt = np.linspace(0, 10.5, 105001)
for amp in [0.05, 0.02, 0.005]:
    yy = rk4(fr, np.array([amp, 0.]), tt)
    xs = yy[:, 0]
    idx = np.where((xs[:-1] > 0) & (xs[1:] <= 0))[0]
    tz = tt[idx] + (tt[idx+1]-tt[idx])*xs[idx]/(xs[idx]-xs[idx+1])
    per = np.mean(np.diff(tz))   # 正→負の交差は 1 周期に 1 回
    print(f"   振幅 {amp} m: 数値周期 {per:.5f} s, 線形 {2*np.pi*np.sqrt(mv*V0v/(1.40*P0v*Sv**2)):.5f} s")
print("s01-q2 追加: ヲ 最大電流 (Bℓ/L)·2y0 =", sp.simplify(B*L_/Lc*2*y0), f"; 数値 最大電流 {yL[:,2].max():.5f} 理論 {2*0.1*9.8/(0.5*0.4):.5f}(m=0.1, g=9.8, B=0.5, ℓ=0.4)")
