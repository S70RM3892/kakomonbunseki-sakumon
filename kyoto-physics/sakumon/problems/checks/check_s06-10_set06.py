"""セット06 の検算 (s06-q1 鉛直ばねの台, s06-q2 相互誘導, s06-q3 ヒートポンプ)"""
import sympy as sp, numpy as np
from common_s06_10 import ok, rk4, points

print("=== s06-q1 ===")
M, m, k, g, h, y, t = sp.symbols('M m k g h y t', positive=True)
# 上向き正、原点はばね自然長のときの台の上面
y0 = -M*g/k                      # ア
v_in = sp.sqrt(2*g*h)            # イ
V = m*v_in/(M+m)                 # ウ (下向き)
y1 = -(M+m)*g/k                  # エ
w = sp.sqrt(k/(M+m)); T = 2*sp.pi/w   # オ
A = sp.sqrt((y0-y1)**2 + (V/w)**2)    # カ
A_ans = m*g/k*sp.sqrt(1 + 2*k*h/((M+m)*g))
ok("カ 振幅", A, A_ans)
hs = 3*(M+m)*g/(2*k)
ok("キ A=2mg/k", A.subs(h, hs), 2*m*g/k)
# u = y - y1 = A cos(wt + pi/3)
u0 = (y0-y1); ok("u(0)=A/2", u0, (2*m*g/k)/2)
ok("u'(0)=-V", -(2*m*g/k)*w*sp.sin(sp.pi/3), -V.subs(h, hs))
print("ク 最下点の時刻 = T/3 (wt+pi/3=pi)")
# ケ: 垂直抗力 N(y)
a = -k/(M+m)*(y - y1)
N = m*a + m*g
ok("ケ N(y)", N, -m*k*y/(M+m))
# 問2 離れる条件 A > (M+m)g/k
hc = sp.solve(sp.Eq(A_ans**2, ((M+m)*g/k)**2), h)[0]
ok("問2 h_c", hc, M*(M+2*m)*(M+m)*g/(2*k*m**2))
# サ: M=m の離れる瞬間の速さ
vsep2 = w**2*(A_ans**2 - ((M+m)*g/k)**2)
ok("サ v^2 (M=m)", vsep2.subs(M, m), g*(h - 3*m*g/k)/2)
# エネルギー保存による独立検算: 衝突直後 → y=0
Eafter = sp.Rational(1,2)*(M+m)*V**2 + sp.Rational(1,2)*k*y0**2 + (M+m)*g*y0
vE2 = 2*(Eafter - 0)/(M+m)   # y=0 でばねのエネルギー0、位置エネルギー0
ok("サ 独立(エネルギー)", vE2.subs(M, m), g*(h - 3*m*g/k)/2)
ok("シ 周期比", sp.sqrt(M/(M+m)).subs(M, m), 1/sp.sqrt(2))
# 数値: 付着の場合 (h=hs) を数値積分して最下点の時刻・位置
Mn, mn, kn, gn = 1.0, 1.0, 100.0, 9.8
hn = 3*(Mn+mn)*gn/(2*kn)
Vn = mn*np.sqrt(2*gn*hn)/(Mn+mn)
f = lambda tt, s: np.array([s[1], -kn/(Mn+mn)*s[0] - gn])
tt = np.linspace(0, 2*np.pi*np.sqrt((Mn+mn)/kn), 200001)
s = rk4(f, np.array([-Mn*gn/kn, -Vn]), tt)
i = np.argmin(s[:,0]); Tn = 2*np.pi*np.sqrt((Mn+mn)/kn)
print(f"数値: 最下点時刻/T = {tt[i]/Tn:.5f} (1/3), 最下点 y = {s[i,0]:.5f}, 理論 {-(Mn+3*mn)*gn/kn:.5f}")
# 付着しない場合 (M=m, h=2*3mg/k > 3mg/k): 離れる位置と速さ
hn2 = 6*mn*gn/kn; Vn2 = mn*np.sqrt(2*gn*hn2)/(Mn+mn)
s2 = rk4(f, np.array([-Mn*gn/kn, -Vn2]), tt)
Nn = -mn*kn*s2[:,0]/(Mn+mn)
j = np.where((tt > 0.01) & (Nn < 0))[0][0]
print(f"数値: 離れる y = {s2[j,0]:.4f} (0), 速さ {s2[j,1]:.4f}, 理論 {np.sqrt(gn*(hn2-3*mn*gn/kn)/2):.4f}")

print("=== s06-q2 ===")
mu, S, l, N1, N2, I1, I2, I0, tau, V0, om, R, tt_ = sp.symbols('mu S l N1 N2 I1 I2 I0 tau V0 omega R t', positive=True)
Phi = mu*S*(N1*I1 + N2*I2)/l
L1 = mu*S*N1**2/l; L2 = mu*S*N2**2/l; Mm = mu*S*N1*N2/l
ok("ニ M=sqrt(L1L2)", Mm, sp.sqrt(L1*L2))
# 規約: V1 = Va - Vb = N1 dPhi/dt, V2 = Vc - Vd = N2 dPhi/dt (I1 は a から, I2 は c から入る向きが正)
ok("ホ V1 (0<t<tau)", N1*sp.diff(Phi.subs(I2,0).subs(I1, I0*tt_/tau), tt_), L1*I0/tau)
ok("ヘ V2 (0<t<tau)", N2*sp.diff(Phi.subs(I2,0).subs(I1, I0*tt_/tau), tt_), Mm*I0/tau)
# 交流: V1 = V0 sin wt = N1 dPhi/dt, Phi の平均 0
PhiT = -V0*sp.cos(om*tt_)/(N1*om)
ok("ト Phi(t)", N1*sp.diff(PhiT, tt_), V0*sp.sin(om*tt_))
I2T = -N2*sp.diff(PhiT, tt_)/R           # R を c→d に流れる電流 = V2/R = -I2
ok("チ I2(t)", I2T, -N2*V0*sp.sin(om*tt_)/(N1*R))
I1T = sp.solve(sp.Eq(Phi.subs(I2, I2T), PhiT), I1)[0]
ok("問2 I1(t)", I1T, -V0*sp.cos(om*tt_)/(om*L1) + (N2/N1)**2*V0*sp.sin(om*tt_)/R)
Tp = 2*sp.pi/om
Pin = sp.integrate(V0*sp.sin(om*tt_)*I1T, (tt_, 0, Tp))/Tp
PR = sp.integrate(R*I2T**2, (tt_, 0, Tp))/Tp
ok("リ 平均電力", Pin, N2**2*V0**2/(2*N1**2*R)); ok("ヌ 等しい", Pin, PR)
ok("ル mu->inf I1/I2", sp.limit(I1T/I2T, mu, sp.oo), -N2/N1)
Reff = sp.limit((V0*sp.sin(om*tt_))/I1T, mu, sp.oo)
ok("ヲ 等価抵抗", Reff, (N1/N2)**2*R)
# 振幅の式 (解説用)
print("I1 振幅 =", sp.sqrt((V0/(om*L1))**2 + ((N2/N1)**2*V0/R)**2))

print("=== s06-q3 ===")
P0, V0_, n, Rg = sp.symbols('P0 V0 n R', positive=True)
T0 = P0*V0_/(n*Rg)
def Q_iso_p(P, Va, Vb): return sp.Rational(5,2)*P*(Vb-Va)
def Q_iso_v(V, Pa, Pb): return sp.Rational(3,2)*V*(Pb-Pa)
A_=(P0,V0_); B_=(P0,3*V0_); C_=(2*P0,3*V0_); D_=(2*P0,V0_)
QAB = Q_iso_p(P0, V0_, 3*V0_); QBC = Q_iso_v(3*V0_, P0, 2*P0)
QCD = Q_iso_p(2*P0, 3*V0_, V0_); QDA = Q_iso_v(V0_, 2*P0, P0)
ok("う Q_AB", QAB, 5*P0*V0_); ok("え Q_BC", QBC, sp.Rational(9,2)*P0*V0_)
Wrect = -(QAB+QBC+QCD+QDA)   # 外から気体にされた正味の仕事 = 放出 - 吸収
ok("お W_rect", Wrect, 2*P0*V0_)
QHr = -(QCD+QDA); ok("Q_H rect", QHr, sp.Rational(23,2)*P0*V0_)
ok("か eps_rect", QHr/Wrect, sp.Rational(23,4))
# 三角形 A->B->C->A, C->A は直線
Vv = sp.symbols('Vv', positive=True)
Pline = P0/(2*V0_)*(Vv + V0_)
ok("直線 C", Pline.subs(Vv, 3*V0_), 2*P0); ok("直線 A", Pline.subs(Vv, V0_), P0)
QCA = sp.Rational(3,2)*(P0*V0_ - 6*P0*V0_) + sp.integrate(Pline, (Vv, 3*V0_, V0_))
ok("く Q_CA", QCA, -sp.Rational(21,2)*P0*V0_)
Wtri = -(QAB+QBC+QCA); ok("き W_tri", Wtri, P0*V0_)
ok("け eps_tri", -QCA/Wtri, sp.Rational(21,2))
dQdV = sp.Rational(3,2)*sp.diff(Pline*Vv, Vv) + Pline
print("C->A で dQ/dV =", sp.factor(dQdV), " (V>0 で正 → dV<0 なので常に放熱)")
# P-T 図の曲線 (問題図): T/T0 = 2 (P/P0)^2 - P/P0
p = sp.symbols('p', positive=True)
Vp = sp.solve(sp.Eq(Pline, p*P0), Vv)[0]
ok("P-T 曲線", sp.simplify(p*P0*Vp/(n*Rg)/T0), 2*p**2 - p)
# 数値積分で面積確認
Vg = np.linspace(1, 3, 100001)
print("三角形の面積(数値) =", np.trapezoid(0.5*(Vg+1), Vg) - 1*2, "(1 = P0V0)")
# モーター
E, I, r = 100.0, 10.0, 1.0
Pm = E*I - r*I**2; eps = 4.0
heat = eps*Pm + r*I**2
print("さ 機械的仕事率 =", Pm, "W;  し 式 eps(EI-rI^2)+rI^2;  す 数値 =", heat, "W =", heat/1000, "kW")

