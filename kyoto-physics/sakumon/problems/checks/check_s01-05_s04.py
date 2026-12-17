"""セット04 の検算。python3 check_s01-05_s04.py"""
import sympy as sp, numpy as np
ok = lambda a, b: sp.simplify(a - b) == 0

print("===== s04-q1 ホーマン型の軌道遷移 =====")
G, M, m, r1, r2 = sp.symbols('G M m r1 r2', positive=True)
v1 = sp.sqrt(G*M/r1); T1 = 2*sp.pi*r1/v1
print("ア v1 =", v1, " イ T1 =", sp.simplify(T1), " ウ E1 =", -G*M*m/(2*r1))
vP, vA = sp.symbols('v_P v_A', positive=True)
sol = sp.solve([sp.Eq(r1*vP, r2*vA), sp.Eq(vP**2/2 - G*M/r1, vA**2/2 - G*M/r2)], [vP, vA], dict=True)[0]
print("オ vP =", sp.simplify(sol[vP]), ok(sol[vP], sp.sqrt(2*G*M*r2/(r1*(r1+r2)))))
print("カ vA =", sp.simplify(sol[vA]), ok(sol[vA], sp.sqrt(2*G*M*r1/(r2*(r1+r2)))))
Eell = sp.simplify(m*sol[vP]**2/2 - G*M*m/r1)
print("ク E =", Eell, ok(Eell, -G*M*m/(r1+r2)))
dv2 = sp.sqrt(G*M/r2) - sol[vA]
print("コ Δv2 =", sp.simplify(dv2))
Ttr = sp.simplify(T1/2*((r1+r2)/(2*r1))**sp.Rational(3, 2))
print("問1 遷移時間 =", Ttr, ok(Ttr, sp.pi*sp.sqrt((r1+r2)**3/(8*G*M))))
s4 = {r2: 4*r1}
d1 = sp.simplify((sol[vP] - v1).subs(s4)/v1); d2 = sp.simplify(dv2.subs(s4)/v1)
print(f"サ Δv1/v1 = {sp.nsimplify(d1)} = {float(d1):.4f}; Δv2/v1 = {sp.nsimplify(d2)} = {float(d2):.4f}; 和 {float(d1+d2):.4f}; 脱出 √2-1 = {np.sqrt(2)-1:.4f}")
print(f"  遷移時間/T1 (r2=4r1) = {float((Ttr/T1).subs(s4)):.4f}")
# 比 r2/r1 = x で和と脱出の比較(どこから脱出より大きいか)
xs = np.linspace(1.01, 30, 300000)
tot = np.sqrt(2*xs/(1+xs)) - 1 + np.sqrt(1/xs) - np.sqrt(2/(xs*(1+xs)))
cross = xs[np.argmax(tot > np.sqrt(2)-1)]
print(f"  Δv の和が脱出の Δv を超える r2/r1 ≈ {cross:.3f}")
# 数値: 軌道を積分して遠地点距離と到達時間を確認(GM=1, r1=1)
def rk4(f, y0, t):
    y = np.zeros((len(t), len(y0))); y[0] = y0
    for i in range(len(t)-1):
        h = t[i+1]-t[i]; k1=f(t[i],y[i]); k2=f(t[i]+h/2,y[i]+h/2*k1); k3=f(t[i]+h/2,y[i]+h/2*k2); k4=f(t[i]+h,y[i]+h*k3)
        y[i+1] = y[i] + h/6*(k1+2*k2+2*k3+k4)
    return y
def f(t, y):
    x_, y_, vx, vy = y; r = np.hypot(x_, y_)
    return np.array([vx, vy, -x_/r**3, -y_/r**3])
vPn = np.sqrt(2*4/5)
tt = np.linspace(0, 14, 140001)
Y = rk4(f, np.array([1.0, 0, 0, vPn]), tt)
r = np.hypot(Y[:, 0], Y[:, 1]); i = np.argmax(r)
print(f"  数値: 遠地点 r = {r[i]:.5f} (理論 4), 到達時刻 {tt[i]:.4f} (理論 {np.pi*np.sqrt(5**3/8):.4f}), そこでの速さ {np.hypot(Y[i,2],Y[i,3]):.5f} (理論 {np.sqrt(2/20):.5f})")

print("===== s04-q2 誘電体の差し込み =====")
e0, er, a, d, x, V, Q, dx, mm = sp.symbols('epsilon0 epsilon_r a d x V Q Delta_x m', positive=True)
C = e0*a*(a + (er-1)*x)/d
dC = sp.simplify(C.subs(x, x+dx) - C)
print("イ C =", C, " ニ ΔC =", dC)
Wb = V**2*dC; dU = V**2*dC/2
F = sp.simplify((Wb - dU)/dx)
print("チ F(電池つなぐ) =", F)
U_Q = Q**2/(2*C)
FQ = sp.simplify(-sp.diff(U_Q, x))
print("ヌ F(Q 一定) =", sp.factor(FQ), " x で減少:", sp.simplify(sp.diff(FQ, x)).could_extract_minus_sign())
vx = sp.sqrt(2*F*a/mm)
print("ヲ x=a での速さ =", sp.simplify(vx))
ta = sp.sqrt(2*a*mm/F)
print("問1 周期 4 t_a =", sp.simplify(4*ta))
# 数値: V 一定のときの全エネルギー(運動 + 静電 - 電池の仕事)保存
e0n, ern, an, dn, Vn, mn = 8.85e-12, 3.0, 0.1, 1e-3, 1000.0, 1e-3
Cf = lambda xx: e0n*an*(an + (ern-1)*min(max(xx, 0), an) - (ern-1)*max(0, min(xx-an, an)))/dn
Fn = 0.5*Vn**2*e0n*an*(ern-1)/dn
print(f"  F = {Fn:.4e} N, 周期 = {4*np.sqrt(2*an*mn/Fn):.4f} s")
# 力は 0<x<a で +F, a<x<2a で -F(電池つなぐ、端の効果は無視)。区分的に一定なので解析的にも積分できるが数値で確認
def Fx(xx):
    return Fn if xx < an else -Fn   # 2a を越える数値誤差の分も引き戻す(x=2a で速さ 0 になるはず)
dt = 2e-6; xx = 1e-12; vv = 0.0; t = 0.0; xmax = 0.0; t_ret = None
while t < 3.0:
    vold = vv
    vv += Fx(xx)/mn*dt; xx += vv*dt; t += dt; xmax = max(xmax, xx)
    if t > 0.1 and vold < 0 <= vv:      # x=0 付近で折り返す時刻 = 1 周期
        t_ret = t; break
print(f"  数値: x の最大 {xmax:.5f} (理論 2a = {2*an}), x=0 で折り返す時刻 {t_ret:.4f} s (理論 {4*np.sqrt(2*an*mn/Fn):.4f} s)")
# エネルギー収支(電池つなぐ): 電池の仕事 V^2 ΔC = 運動エネルギー + 静電エネルギーの増加
ΔC_a = e0n*an*(ern-1)*an/dn
print(f"  x=0→a: 電池の仕事 {Vn**2*ΔC_a:.4e} J = 静電 {0.5*Vn**2*ΔC_a:.4e} J + 運動 {Fn*an:.4e} J")

print("===== s04-q3 換算質量とボーア模型 =====")
k, Z, e, mE, Mn_, h, n, r, w = sp.symbols('k Z e m M h n r omega', positive=True)
re = Mn_*r/(Mn_+mE); rN = mE*r/(Mn_+mE)
mu = mE*Mn_/(mE+Mn_)
print("お r_e =", re, " か μ =", mu, ok(mE*w**2*re, mu*w**2*r))
Ltot = sp.simplify(mE*w*re**2 + Mn_*w*rN**2)
print("き L =", sp.factor(Ltot), ok(Ltot, mu*w*r**2))
wsol = sp.solve(sp.Eq(k*Z*e**2/r**2, mu*w**2*r), w)[0]
rsol = sp.solve(sp.Eq(mu*wsol*r**2, n*h/(2*sp.pi)), r)[0]
KE = sp.simplify((mE*(w*re)**2 + Mn_*(w*rN)**2)/2)
E = sp.simplify((KE - k*Z*e**2/r).subs(w, wsol).subs(r, rsol))
print("問1 E_n =", sp.factor(E), ok(E, -2*sp.pi**2*k**2*mu*Z**2*e**4/(n**2*h**2)))
print("い r_n(原子核固定) =", sp.simplify(rsol.subs(Mn_, sp.oo)) if False else sp.limit(rsol, Mn_, sp.oo))
print("く E_n(μ)/E_n(m) =", sp.simplify(E/sp.limit(E, Mn_, sp.oo)))
# 数値
me_mp = 1/1836.15267; mD_mp = 2.01355321/1.00727647
muH = 1/(1 + me_mp); muD = 1/(1 + me_mp/mD_mp)
print(f"け λ_D/λ_H = μ_H/μ_D = {muH/muD:.7f}; 近似 1 - m/(2m_p) = {1 - me_mp/2:.7f}")
lamH = 656.28
print(f"さ Δλ(厳密 mD) = {lamH*(1-muH/muD):.4f} nm, 近似 λ m/(2 m_p) = {lamH*me_mp/2:.4f} nm")
print("え He+ 2→1 =", 13.6*4*(1-1/4), "eV;  し ポジトロニウム基底 =", -13.6/2, "eV(水素の μ 補正を除いた値 13.6 eV を基準)")
print(f"  水素原子の実際の基底 13.6 eV は μ を含む: 無限大質量のリュードベリ 13.6057 eV × μ_H = {13.6057*muH:.4f} eV")
