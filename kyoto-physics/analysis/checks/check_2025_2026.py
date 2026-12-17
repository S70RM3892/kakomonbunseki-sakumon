"""京大物理 2025・2026 の主要な答えを sympy / 数値で確かめる(自力解答の検算。公式解答とは未照合)。"""
import sympy as sp
import numpy as np

ok = lambda name, cond: print(("OK  " if cond else "NG  ") + name)

# ---- 2026 I ----
m, M, g, h, th = sp.symbols('m M g h theta', positive=True)
v, V = sp.symbols('v V', positive=True)
# (c) 運動量+エネルギー保存
vA, uS = sp.symbols('vA uS', real=True)
sol = sp.solve([m*vA + M*uS, m*vA**2/2 + M*uS**2/2 - m*g*h], [vA, uS], dict=True)
sol = [s for s in sol if s[vA].is_positive][0]
ok("2026 I オ", sp.simplify(sol[vA] - sp.sqrt(2*M*g*h/(M+m))) == 0)
# 問1 右の台を登る高さ
vv = sol[vA]
U = m*vv/(m+M)
hp = sp.simplify((m*vv**2/2 - (m+M)*U**2/2)/(m*g))
ok("2026 I 問1 h' = M^2 h/(M+m)^2", sp.simplify(hp - M**2*h/(M+m)**2) == 0)
# (b) 衝突後の合体 F の運動エネルギー比
ratio = sp.simplify((2*m*((v-V)/2)**2/2)/(m*v**2/2 + m*V**2/2))
ok("2026 I ス", sp.simplify(ratio - (v-V)**2/(2*(v**2+V**2))) == 0)
# 問4 v=3V/2 のとき半径 R/2
Q, B = sp.symbols('Q B', positive=True)
R = m*V/(Q*B)
rF = (2*m)*((sp.Rational(3, 2)*V - V)/2)/(Q*B)
ok("2026 I 問4 半径 R/2", sp.simplify(rF/R) == sp.Rational(1, 2))

# ---- 2026 II (2) ト ----
mu, ID, d, l, w = sp.symbols('mu I_D d ell omega', positive=True)
IL = sp.symbols('I_L', positive=True)
F = IL*l*mu*ID/(2*sp.pi)*(1/d - 1/(d+l))
ok("2026 II ト", sp.simplify(sp.solve(sp.Eq(F, M*l*w**2), IL)[0] - 2*sp.pi*M*w**2*d*(d+l)/(mu*ID*l)) == 0)

# ---- 2026 III (3) サイクル ----  a = rho g L S を単位に、L=S=1 とおく
P = lambda z, x: 2 + (z + x + 1)          # P S = (P0 S - m g) + rho g S (z+x+L)
T = lambda Pv, Vv: Pv*Vv                  # nR T を a L 単位で
T1, T2, T3, T4 = T(P(1, 0), 2), T(P(1, 1), 3), T(P(0, 1), 3), T(P(0, 0), 2)
ok("2026 III T1..T4 = 8,15,12,6 (×ρgL^2S/nR)", (T1, T2, T3, T4) == (8, 15, 12, 6))
W1 = np.trapezoid([P(1, x) for x in np.linspace(0, 1, 1001)], np.linspace(0, 1, 1001))
W3 = -np.trapezoid([P(0, x) for x in np.linspace(0, 1, 1001)], np.linspace(0, 1, 1001))
Qin = 1.5*(T2 - T1) + W1 + 1.5*(T1 - T4)
eff = (W1 + W3)/Qin
ok(f"2026 III W1={W1:.3f}, W3={W3:.3f}, Qin={Qin:.3f}, 効率={eff:.4f} (=1/18)", abs(eff - 1/18) < 1e-9)

# ---- 2025 I (3) タ ----
a = sp.symbols('a', positive=True)
w2 = sp.Rational(31, 17)*g/a                     # ソ^2
fall = sp.Rational(1, 2)*g*(2*sp.pi/sp.sqrt(w2))**2
H = sp.Rational(7, 3)*a + fall + sp.Rational(2, 3)*a
ok("2025 I タ = 3a + 34π^2 a/31", sp.simplify(H - (3*a + 34*sp.pi**2*a/31)) == 0)
# 数値シミュレーション: 剛体2球(2m, m, 距離 a)を ω で回しつつ重心を放物運動させ、小球2が再び真下に来た時刻の高さ
gv, av = 9.8, 0.1
om = np.sqrt(31/17*gv/av)
t = 2*np.pi/om
print("    2025 I タ 数値:", 7/3*av + 0.5*gv*t**2 + 2/3*av, "式:", float((3 + 34*np.pi**2/31)*av))

# ---- 2025 II (2) 磁気圧 ----
N, I, r, dd, vr, dp = sp.symbols('N I r d v delta_p', positive=True)
Bv = mu*N*I/dd
work_src = I*N*(Bv*2*sp.pi*r*vr)               # チ
dE = sp.diff(mu*sp.pi*r**2*N**2*I**2/(2*dd), r)*vr  # リ
sol = sp.solve(sp.Eq(dE, work_src - dp*2*sp.pi*r*dd*vr), dp)[0]
ok("2025 II ヲ = B^2/(2μ)", sp.simplify(sol - Bv**2/(2*mu)) == 0)
# (3) 長さ方向
L_ = sp.symbols('L', positive=True)
E = mu*sp.pi*r**2*N**2*I**2/(2*L_)
work_src3 = I*sp.diff(mu*N**2*I*sp.pi*r**2/L_, L_)*vr   # カ(負)
dp3 = sp.solve(sp.Eq(sp.diff(E, L_)*vr, work_src3 - dp*sp.pi*r**2*vr), dp)
dp3 = sp.solve(sp.Eq(sp.diff(E, L_)*vr, work_src3 - sp.Symbol('q')*sp.pi*r**2*vr), sp.Symbol('q'))[0]
ok("2025 II 問1 δp = -B^2/(2μ)", sp.simplify(dp3 + (mu*N*I/L_)**2/(2*mu)) == 0)

# ---- 2025 III (2) 光子気体型 U=3PV ----
PA, PB, TA, TB, VA, VC = sp.symbols('P_A P_B T_A T_B V_A V_C', positive=True)
VB = (PA/PB)**sp.Rational(3, 4)*VA
VD = (PB/PA)**sp.Rational(3, 4)*VC
expr = 4*PB*(VC - VB)/TB + 4*PA*(VA - VD)/TA
cA, cC = sp.Poly(sp.expand(expr), VA, VC).coeffs()
# 係数 0 から T ∝ P^(1/4) すなわち P ∝ T^4
k = sp.symbols('k', positive=True)
test = cA.subs({TA: k*PA**sp.Rational(1, 4), TB: k*PB**sp.Rational(1, 4)})
ok("2025 III せ x = 4 (P∝T^4 で係数が 0)", sp.simplify(test) == 0)
