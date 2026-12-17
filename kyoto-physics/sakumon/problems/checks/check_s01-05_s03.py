"""セット03 の検算。python3 check_s01-05_s03.py"""
import sympy as sp, numpy as np
ok = lambda a, b: sp.simplify(a - b) == 0

print("===== s03-q1 板と物体 =====")
M, m, g, mu, mu0, mup, F, F1, T0 = sp.symbols("M m g mu mu0 mu' F F1 T0", positive=True)
a = F/(M+m) - mup*g
print("イ a =", a, " ウ 摩擦 m a =", sp.expand(m*a))
Fmax = sp.solve(sp.Eq(m*a, mu0*m*g), F)[0]
print("エ F_max =", sp.factor(Fmax))
a2 = (F1 - mu*m*g - mup*(M+m)*g)/M
a2p = -(mu*m*g + mup*(M+m)*g)/M
print("カ a2 =", a2, " キ a2' =", a2p)
sub = {M: m, mup: mu/4, F1: sp.Rational(7, 2)*mu*m*g}
a2n, a2pn = sp.simplify(a2.subs(sub)), sp.simplify(a2p.subs(sub))
print("  数値条件で a2 =", a2n, " a2' =", a2pn)
t = sp.symbols('t', positive=True)
v1 = mu*g*T0; v2 = a2n*T0
tu = sp.solve(sp.Eq(v1 + mu*g*t, v2 + a2pn*t), t)[0]
print("ク 一体化までの時間(力を除いてから) =", tu, " 時刻 =", sp.simplify(T0 + tu))
vc = sp.simplify(v1 + mu*g*tu)
print("ケ 共通の速さ =", vc)
ts = sp.simplify(T0 + tu + vc/(mu*g/4))
print("コ 停止時刻 =", ts)
# 相対すべり
xb_block = sp.integrate(mu*g*t, (t, 0, T0 + tu))
xb_board = sp.integrate(a2n*t, (t, 0, T0)) + sp.integrate(v2 + a2pn*t, (t, 0, tu))
print("サ 相対すべり =", sp.simplify(xb_board - xb_block))
D = xb_board + vc**2/(2*mu*g/4)
WF = sub[F1]*sp.integrate(a2n*t, (t, 0, T0))
Q1 = mu*m*g*(xb_board - xb_block); Q2 = sub[mup]*(2*m)*g*D
print("問2 W_F =", sp.simplify(WF), " 熱 物体-板 =", sp.simplify(Q1), " 板-床 =", sp.simplify(Q2), " 和 =", sp.simplify(Q1+Q2), ok(WF, Q1+Q2))
print("  すべる条件 F1 > (M+m)(μ0+μ')g ⇔ μ0 <", sp.solve(sp.Eq(sub[F1], 2*m*(mu0 + mu/4)*g), mu0)[0])
# 数値シミュレーション(μ=0.4, g=9.8, T0=1, m=1)
mun, gn = 0.4, 9.8; mupn = mun/4; F1n = 3.5*mun*gn
dt = 1e-5; vb = 0.0; vB = 0.0; tt = 0.0; xb = 0.0; xB = 0.0; t_u = None; stuck = False
while tt < 8:
    Fn = F1n if tt < 1 else 0.0
    if not stuck:
        ab = mun*gn; aB = (Fn - mun*gn - mupn*2*gn)   # 板の方が速い(物体は前向きの動摩擦)
    else:
        ab = aB = (Fn - mupn*2*gn)/2                  # 一体で床の動摩擦
    vb += ab*dt; vB += aB*dt; xb += vb*dt; xB += vB*dt; tt += dt
    if not stuck and tt > 1e-3 and vB - vb <= 0:
        stuck = True; t_u = tt; slip = xB - xb; vb = vB = (vb + vB)/2
    if stuck and vB <= 0:
        break
print(f"  数値: 一体化 t = {t_u:.4f} (理論 1.4), 停止 t = {tt:.4f} (理論 7.0), 相対すべり {slip/(mun*gn):.4f} μgT0^2 (理論 0.7)")

print("===== s03-q2 ホール効果 =====")
B = np.array([0, 0, 1.0])
for q, vx in [(+1, +1.0), (-1, -1.0)]:
    Fm = q*np.cross([vx, 0, 0], B)
    print(f"  q={q:+d}, 速度 x 成分 {vx:+}: 磁気力 {Fm} → -y 側(Q 面)へ")
q, n, v, w, d, Bz, I = sp.symbols('q n v w d B I')
Ey = v*Bz
VH = -Ey*w
VHI = VH.subs(v, I/(q*n*w*d))
print("ホ V_H = V_P - V_Q =", sp.simplify(VHI))
# データ
Bd = np.array([0.10, 0.20, 0.30, 0.40, 0.50]); VHd = np.array([2.48, 5.06, 7.43, 10.05, 12.47])*1e-3
slope = np.sum(Bd*VHd)/np.sum(Bd**2)   # 原点を通る最小二乗
e = 1.602e-19; In = 2.0e-3; dn = 0.50e-3
nn = In/(e*dn*slope)
print(f"ト 傾き {slope:.5f} V/T → n = {nn:.3e} m^-3 (e=1.602e-19)")
slope2 = np.polyfit(Bd, VHd, 1); print("  切片ありの直線:", slope2, " → n =", In/(e*dn*slope2[0]))
nCu = 8.5e28
print(f"チ 銅の V_H(同じ I, B=0.40 T, d) = {In*0.40/(nCu*e*dn):.2e} V, 比 = {nCu/nn:.2e}")
mu_, l_, Vx = sp.symbols('mu ell V_x', positive=True)
mu_expr = sp.solve(sp.Eq(I, q*n*mu_*(Vx/l_)*w*d), mu_)[0]
print("リ μ =", mu_expr)
ratio = sp.simplify((I*Bz/(q*n*d))/Vx).subs(I, q*n*mu_*(Vx/l_)*w*d)
print("ヌ |V_H|/V_x =", sp.simplify(ratio))
ln, wn, Vxn, VHn, Bn = 10e-3, 4.0e-3, 0.156, 10.0e-3, 0.40
print(f"問1 μ = (V_H/V_x)(ℓ/(Bw)) = {VHn/Vxn*ln/(Bn*wn):.4f} m^2/(V s)")
print(f"  n=1.0e21 で V_x を逆算: {In*ln/(e*1.0e21*0.40*wn*dn):.4f} V")
print("ル 全キャリアの磁気力 = n w d ℓ q v B =", sp.simplify((n*w*d*sp.Symbol('L')*q*v*Bz).subs(v, I/(q*n*w*d))))

print("===== s03-q3 2 層の壁 =====")
k1, k2, L1, L2, S, TH, TC = sp.symbols('kappa1 kappa2 L1 L2 S T_H T_C', positive=True)
Tm = sp.symbols('T_m')
Tms = sp.solve(sp.Eq(k1*S*(TH - Tm)/L1, k2*S*(Tm - TC)/L2), Tm)[0]
print("う T_m =", sp.simplify(Tms))
Phi = sp.simplify(k1*S*(TH - Tms)/L1)
print("え Φ =", Phi, ok(Phi, (TH-TC)/(L1/(k1*S) + L2/(k2*S))))
print("お 温度勾配の比(層2/層1) =", sp.simplify(((Tms-TC)/L2)/((TH-Tms)/L1)))
num = {k1: 4, k2: 1, L1: 2, L2: 1, TH: 20, TC: -10}
print("問1 数値 T_m =", Tms.subs(num), "℃")
# 窓: 面積 S_w, 熱抵抗 R_w = 1/(U S_w) 型で与える → 並列
Rw, Rwall = sp.symbols('R_w R_wall', positive=True)
print("か 並列 Φ =", sp.simplify((TH-TC)/Rwall + (TH-TC)/Rw))
# 断熱材で半分: L3/(k3 S) = R1+R2
k3, L3 = sp.symbols('kappa3 L3', positive=True)
L3s = sp.solve(sp.Eq(L3/(k3*S), L1/(k1*S) + L2/(k2*S)), L3)[0]
print("こ L3 =", sp.expand(L3s))
# 問2: τ = R C。数値で差分
Rn, Cn = 0.020, 1.0e5; Tout, Tst = -10.0, 20.0
dt = 1.0; T_ = Tst; ts = np.arange(0, 4000, dt); Ts = []
for _ in ts:
    Ts.append(T_); T_ += -(T_ - Tout)/(Rn*Cn)*dt
Ts = np.array(Ts)
th = Tout + (Tst - Tout)*np.exp(-ts/(Rn*Cn))
print(f"問2 τ = RC = {Rn*Cn} s, 差分と指数関数の最大差 {np.max(np.abs(Ts-th)):.3f} K")
Vh = sp.symbols('V_h', positive=True)
print("け r = V^2 R_th/(T_H-T_C), く P = 30/0.020 = 1500 W")
