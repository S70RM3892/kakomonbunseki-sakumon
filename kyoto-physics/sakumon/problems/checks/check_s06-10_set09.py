"""セット09 の検算 (s09-q1 電車内の振り子, s09-q2 ミリカン, s09-q3 空気塊の断熱膨張)"""
import sympy as sp, numpy as np
from common_s06_10 import ok, rk4
print("=== s09-q1 ===")
m, g, a, l = sp.symbols('m g a l', positive=True)
th0 = sp.atan(a/g)
ok("ウ 張力", m*g*sp.cos(th0) + m*a*sp.sin(th0), m*sp.sqrt(g**2 + a**2))
Tp = 2*sp.pi*sp.sqrt(l/sp.sqrt(g**2 + a**2)); T = 2*sp.pi*sp.sqrt(l/g)
# 最大角 2θ0 での張力 (速さ 0): m g' cos θ0
ok("ク 最大角での張力", m*sp.sqrt(g**2 + a**2)*sp.cos(th0), m*g)
# 厳密(非線形)に数値積分: 電車系, 前向きを θ 正. ブレーキ中: 慣性力 m a 前向き
gn, an, ln = 9.8, 0.98, 1.0
th0n = np.arctan(an/gn); gp = np.hypot(gn, an)
Tpn = 2*np.pi*np.sqrt(ln/gp); Tn = 2*np.pi*np.sqrt(ln/gn)
def f_brake(t, s): return np.array([s[1], (-gn*np.sin(s[0]) + an*np.cos(s[0]))/ln])
def f_stop(t, s): return np.array([s[1], -gn*np.sin(s[0])/ln])
tt = np.linspace(0, Tpn, 200001); s = rk4(f_brake, np.array([0.0, 0.0]), tt)
i = np.argmax(s[:,0]); print(f"数値: 最大角/θ0 = {s[i,0]/th0n:.5f} (2), 時刻/T' = {tt[i]/Tpn:.5f} (0.5);  T'/T = {Tpn/Tn:.5f}")
# 最大角での張力 (数値): T_s = m(g cos θ + a sin θ) (電車系、θ'=0)
thm = s[i,0]; print(f"数値: 最大角での張力/mg = {(gn*np.cos(thm) + an*np.sin(thm))/gn:.6f} (1)")
# t1 = T'/2 で停止 → 振幅 2θ0
t1 = Tpn/2; tt1 = np.linspace(0, t1, 100001); s1 = rk4(f_brake, np.array([0.0, 0.0]), tt1)
tt2 = np.linspace(0, Tn, 100001); s2 = rk4(f_stop, s1[-1], tt2)
print(f"数値: t1=T'/2 停止後の振幅/θ0 = {np.max(np.abs(s2[:,0]))/th0n:.5f} (2)")
# t1 = T'/4 → 振幅 θ0 sqrt(1 + (T/T')^2)
t1 = Tpn/4; tt1 = np.linspace(0, t1, 100001); s1 = rk4(f_brake, np.array([0.0, 0.0]), tt1)
s2 = rk4(f_stop, s1[-1], tt2)
print(f"数値: t1=T'/4 停止後の振幅/θ0 = {np.max(np.abs(s2[:,0]))/th0n:.5f}, 理論 {np.sqrt(1 + (Tn/Tpn)**2):.5f}")
# t1 = T' → 停止後ほぼ静止
t1 = Tpn; tt1 = np.linspace(0, t1, 100001); s1 = rk4(f_brake, np.array([0.0, 0.0]), tt1)
s2 = rk4(f_stop, s1[-1], tt2)
print(f"数値: t1=T' 停止後の振幅/θ0 = {np.max(np.abs(s2[:,0]))/th0n:.2e} (0)")
# 線形(小角)解析: θ(t)=θ0(1-cos ω't), 停止後 θ(t1)=θ0(1-cos ω't1), θ'(t1)=θ0 ω' sin ω't1
w, wp, t1s = sp.symbols('omega omega_p t1', positive=True)
th0s = sp.symbols('theta0', positive=True)
amp2 = (th0s*(1 - sp.cos(wp*t1s)))**2 + (th0s*wp*sp.sin(wp*t1s)/w)**2
print("停止後の振幅^2 =", sp.simplify(amp2), " → 0 となるのは cos ω't1 = 1 かつ sin = 0 → t1 = nT'")
ok("サ t1=T'/4", sp.sqrt(amp2.subs(t1s, sp.pi/(2*wp))), th0s*sp.sqrt(1 + wp**2/w**2))

print("=== s09-q2 ===")
eta, rho, gg, rr, d, V = 1.8e-5, 9.0e2, 9.8, 1.0e-6, 5.0e-3, None
r_, eta_, rho_, g_, v1_, v2_, k_, V_, d_, q_ = sp.symbols('r eta rho g v1 v2 k V d q', positive=True)
mass = sp.Rational(4,3)*sp.pi*r_**3*rho_
v1e = mass*g_/(6*sp.pi*eta_*r_); ok("ロ v1", v1e, 2*rho_*g_*r_**2/(9*eta_))
rsol = sp.solve(sp.Eq(v1e, v1_), r_)[0]; ok("ハ r", rsol, 3*sp.sqrt(eta_*v1_/(2*rho_*g_)))
ok("ニ 時定数 m/k = v1/g", mass/(6*sp.pi*eta_*r_), v1e/g_)
qsol = sp.solve(sp.Eq(q_*V_/d_, mass*g_ + 6*sp.pi*eta_*r_*v2_), q_)[0]
ok("ト q", qsol, 6*sp.pi*eta_*r_*d_*(v1e + v2_)/V_)
# 数値データの作成
k = 6*np.pi*eta*rr; m = 4/3*np.pi*rr**3*rho; v1 = m*gg/k
print(f"v1 = {v1:.4e} m/s, k = {k:.4e} kg/s, m = {m:.4e} kg, m/k = {m/k:.3e} s")
e = 1.602e-19; Vn = 600.0; E = Vn/d
ns = [3, 5, 4, 7, 6]
rng = np.random.default_rng(9)
v2 = [(n*e*E/k - v1)*(1 + rng.uniform(-0.01, 0.01)) for n in ns]
print("表 v2 (×1e-4 m/s):", [f"{x*1e4:.2f}" for x in v2], " v1 =", f"{v1*1e4:.2f}e-4")
# 受験生の手順: 表の丸めた値から
v1r = round(v1*1e4, 2)*1e-4; v2r = [round(x*1e4, 2)*1e-4 for x in v2]
rr_est = 3*np.sqrt(eta*v1r/(2*rho*gg)); k_est = 6*np.pi*eta*rr_est
qs = [k_est*(v1r + x)*d/Vn for x in v2r]
print(f"推定 r = {rr_est:.3e} m, k = {k_est:.3e}")
print("q (×1e-19 C):", [f"{x*1e19:.2f}" for x in qs])
qs_sorted = sorted(qs); diffs = np.diff(qs_sorted); print("差:", [f"{x*1e19:.2f}" for x in diffs])
n_est = [x/qs_sorted[0]*3 for x in qs]; print("q/q_min*3 :", [f"{x:.2f}" for x in n_est])
e_est = sum(qs)/sum(ns); print(f"e の推定 = Σq/Σn = {e_est:.3e} C")
print(f"最小の q = {qs_sorted[0]:.3e} C (n=3)")
print(f"レイノルズ数 Re = ρ_air v (2r)/η = {1.2*v1*2*rr/eta:.2e} (≪1, ストークス則が使える)")

print("=== s09-q3 ===")
M, R, g, n, V, dP, P, T, z = sp.symbols('M R g n V Delta_P P T z', positive=True)
rho = P*M/(R*T); ok("あ ρ", rho, P*M/(R*T))
ok("い ΔP/P 係数", -rho*g/P, -M*g/(R*T))
dT = sp.symbols('dT'); dV = sp.symbols('dV')
# 第1法則 (断熱): n Cv dT = -P dV, 状態方程式の微小変化: P dV + V dP = n R dT
sol = sp.solve([sp.Eq(n*sp.Rational(5,2)*R*dT, -P*dV), sp.Eq(P*dV + V*dP, n*R*dT)], [dT, dV])
ok("う ΔT", sol[dT], 2*V*dP/(7*n*R))
Gam = -(sol[dT].subs(dP, -rho*g)).subs(V, n*R*T/P)   # Δz=1 あたり
ok("問1 Γ", Gam, 2*M*g/(7*R))
Gn = 2*2.9e-2*9.8/(7*8.3); print(f"え Γ = {Gn:.4e} K/m")
# ポアソンの式との一致: T P^(-2/7) 一定 で dT/dz を数値で
Pn, Tn = 1.013e5, 298.0
dz = 1.0; rhon = Pn*2.9e-2/(8.3*Tn); P2 = Pn - rhon*9.8*dz; T2 = Tn*(P2/Pn)**(2/7)
print(f"ポアソンの式から 1 m あたりの温度低下 = {Tn - T2:.4e} K")
# 雲底・フェーン
T0, Td, hm, Gp = 298.0, 288.0, 3.0e3, 5.0e-3
for G in [Gn, 9.8e-3]:
    zc = (T0 - Td)/G; dTl = (G - Gp)*(hm - zc)
    print(f"Γ={G:.4e}: か z_c = {zc:.1f} m,  こ 風下の昇温 = {dTl:.3f} K,  風下の温度 = {T0 + dTl - 273:.2f} °C")
L_, c_, Cp_ = sp.symbols('L c C_p', positive=True)
dT2 = sp.solve(sp.Eq(n*Cp_*dT, V*dP + L_*c_*n*1), dT)[0]   # Δz = 1 m あたり n c mol 凝結
Gm = -(dT2.subs(dP, -rho*g)).subs(V, n*R*T/P); ok("く Γ'", Gm, M*g/Cp_ - L_*c_/Cp_)
print("=== s09-q2 (追加) ===")
k2 = 6*3.14*1.8e-5*1.0e-6; print(f"受験生の値 k = {k2:.3e},  k d / V = {k2*5e-3/600:.3e}")
print(f"ル 静止させる電圧 = k v1 d/(3e) = {k2*1.09e-4*5e-3/(3*1.6e-19):.1f} V")
print(f"測定時間: 1.0 mm / v1 = {1e-3/1.09e-4:.1f} s, 1.0 mm / (2.89e-4) = {1e-3/2.89e-4:.1f} s")
