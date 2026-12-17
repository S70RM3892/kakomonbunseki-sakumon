"""セット07 の検算 (s07-q1 円筒面, s07-q2 鏡像法, s07-q3 蜃気楼)"""
import sympy as sp, numpy as np
from common_s06_10 import ok, rk4
print("=== s07-q1 ===")
m, g, R, v0, th, al, t = sp.symbols('m g R v0 theta alpha t', positive=True)
v2 = v0**2 - 2*g*R*(1 - sp.cos(th))                 # ア
N = m*v2/R + m*g*sp.cos(th)                          # イ
ok("イ N", N, m*v0**2/R - 2*m*g + 3*m*g*sp.cos(th))
ok("ウ 頂点で N=0 -> v0^2=5gR", sp.solve(sp.Eq(N.subs(th, sp.pi), 0), v0)[0], sp.sqrt(5*g*R))
ok("エ θ=π/2 で v=0", sp.solve(sp.Eq(v2.subs(th, sp.pi/2), 0), v0)[0], sp.sqrt(2*g*R))
v0s = sp.sqrt(sp.Rational(7,2)*g*R)
c1 = sp.solve(sp.Eq(N.subs(v0, v0s), 0), sp.cos(th))
print("カ cosθ1 =", c1, "→ θ1 = 2π/3")
v1 = sp.sqrt(v2.subs({v0: v0s, th: 2*sp.pi/3})); ok("キ v1", v1, sp.sqrt(g*R/2))
# 放物運動 (O 原点, 右向き x, 上向き y)
x = R*sp.sqrt(3)/2 - v1/2*t; y = R/2 + sp.sqrt(3)/2*v1*t - g*t**2/2
ttop = sp.solve(sp.diff(y, t), t)[0]; ok("ク t_top", ttop, sp.sqrt(3)/2*sp.sqrt(R/(2*g)))
ok("ケ y_max", y.subs(t, ttop), sp.Rational(11,16)*R)
tO = sp.solve(sp.Eq(x, 0), t)[0]; ok("問1 x=0 で y", y.subs(t, tO), -R)
ok("問1 x=0 の時刻", tO, sp.sqrt(6*R/g))
# 一般の α
v1a2 = g*R*sp.sin(al); xa = R*sp.cos(al) - sp.sqrt(v1a2)*sp.sin(al)*t
ya = R*sp.sin(al) + sp.sqrt(v1a2)*sp.cos(al)*t - g*t**2/2
ok("コ v1^2 = gR sinα (N=0)", (m*v1a2/R - m*g*sp.sin(al)), 0)
ta = sp.solve(sp.Eq(xa, 0), t)[0]
yO = sp.simplify(ya.subs(t, ta)); ok("x=0 での y", yO, R/sp.sin(al) - R*sp.cos(al)**2/(2*sp.sin(al)**3))
ok("サ tanα=1/√2 で y=0", yO.subs(al, sp.atan(1/sp.sqrt(2))), 0)
sa = 1/sp.sqrt(3)
v0O2 = g*R*sa + 2*g*R*(1 + sa); ok("シ v0^2", v0O2, (2 + sp.sqrt(3))*g*R)
# 数値: 円の内側を進み, 離れる点・軌道が円の内側にあるか
gn, Rn = 9.8, 1.0
for v0n, label in [(np.sqrt(3.5*gn*Rn), "v0^2=7gR/2"), (np.sqrt((2+np.sqrt(3))*gn*Rn), "v0^2=(2+√3)gR")]:
    f = lambda tt, s: np.array([s[1], -gn/Rn*np.sin(s[0])])
    tt = np.linspace(0, 2, 400001); s = rk4(f, np.array([0.0, v0n/Rn]), tt)
    Nn = Rn*s[:,1]**2 + gn*np.cos(s[:,0]); i = np.where(Nn < 0)[0][0]
    thn, wn = s[i,0], s[i,1]
    px, py = Rn*np.sin(thn), -Rn*np.cos(thn); vx, vy = Rn*wn*np.cos(thn), Rn*wn*np.sin(thn)
    T = np.linspace(0, 3, 300001); X = px + vx*T; Y = py + vy*T - gn*T**2/2
    j = np.where((T > 1e-3) & (X**2 + Y**2 > Rn**2))[0][0]
    print(f"{label}: 離れる θ = {np.degrees(thn):.3f}°, 円に再び当たる点 ({X[j]:.4f}, {Y[j]:.4f}), 途中 x=0 の y = {np.interp(0, X[:j][::-1], Y[:j][::-1]):.4f}")

print("=== s07-q2 ===")
q, d, r, kk, x, eps0, mm = sp.symbols('q d r k x epsilon_0 m', positive=True)
F = kk*q**2/(2*d)**2; ok("イ", F, kk*q**2/(4*d**2))
EH = 2*kk*q/d**2
Ez = lambda rr: 2*kk*q*d/(rr**2 + d**2)**sp.Rational(3,2)   # 平面に垂直な成分の大きさ
ok("ロ", Ez(0), EH)
sig = -Ez(r)/(4*sp.pi*kk)       # ε0 = 1/(4πk)
ok("ニ σ", sig, -q*d/(2*sp.pi*(r**2 + d**2)**sp.Rational(3,2)))
Qind = sp.integrate(sig*2*sp.pi*r, (r, 0, sp.oo)); ok("誘導電荷の総量", Qind, -q)
# 平面上の電位 0
X, Y, Z = sp.symbols('X Y Z', real=True)
phi = kk*q/sp.sqrt((X-d)**2 + Y**2 + Z**2) - kk*q/sp.sqrt((X+d)**2 + Y**2 + Z**2)
ok("平面上の電位", phi.subs(X, 0), 0)
W2 = kk*q**2/(2*d); ok("ヘ 2実電荷", W2, kk*q**2/(2*d))
ok("ト 固定電荷 -q/4 の力と同じ", kk*q*(q/4)/x**2, kk*q**2/(4*x**2))
W1 = sp.integrate(kk*q**2/(4*x**2), (x, d, sp.oo)); ok("チ 仕事 (積分)", W1, kk*q**2/(4*d))
ok("チ 固定電荷の位置エネルギーから", 0 - kk*q*(-q/4)/d, kk*q**2/(4*d)); ok("チ = ヘ/2", W1, W2/2)
v = sp.sqrt(2*(kk*q**2/(4*x) - kk*q**2/(4*d))/mm); ok("リ v(x)", v**2, kk*q**2*(d - x)/(2*mm*d*x))
Tfall = sp.pi*sp.sqrt(mm*(d/2)**3/(kk*q**2/4)); ok("問2 時間", Tfall, sp.pi*sp.sqrt(mm*d**3/(2*kk*q**2)))
# 数値: 運動方程式を積分して落下時間
kn, qn, mn, dn = 1.0, 1.0, 1.0, 1.0
f = lambda tt, s: np.array([s[1], -kn*qn**2/(4*s[0]**2)/mn])
tt = np.linspace(0, 1.2*np.pi*np.sqrt(mn*dn**3/(2*kn*qn**2)), 1200001)
s = rk4(f, np.array([dn, 0.0]), tt[:1199000])
i = np.where(s[:,0] < 1e-3)[0][0]
print(f"数値: x<1e-3 に達する時刻 {tt[i]:.5f}, 理論 {np.pi*np.sqrt(mn*dn**3/(2*kn*qn**2)):.5f}")
# 直交 2 平面
Fc = kk*q**2*(2*sp.sqrt(2) - 1)/(8*d**2)
pos = np.array([1.0, 1.0]); imgs = [(-1, np.array([-1.0, 1.0])), (-1, np.array([1.0, -1.0])), (1, np.array([-1.0, -1.0]))]
Fv = sum(sgn*(pos - p)/np.linalg.norm(pos - p)**3 for sgn, p in imgs)
print("ヲ 数値 (k=q=d=1):", Fv, "|F| =", np.linalg.norm(Fv), " 理論", float(Fc.subs({kk:1, q:1, d:1})), " 向き:", Fv/np.linalg.norm(Fv))
# 直交平面上の電位 0 の確認
phi2 = sum(sgn*1/np.hypot(*(np.array([0.0, yy]) - p)) for sgn, p in [(1, pos)] + imgs for yy in [0.7])
print("x=0 面の電位(数値) =", phi2)

print("=== s07-q3 ===")
n0m1, T0, Ts, gam, h, beta = 2.93e-4, 273.0, 330.0, 15.0, 1.2, None
ns_m1 = n0m1*T0/Ts
beta = ns_m1*gam/Ts
print(f"か n_s-1 = {ns_m1:.3e}  き β = {beta:.3e} /m")
phimax = np.sqrt(2*beta*h); D = np.sqrt(2*h/beta)
print(f"く φmax = {phimax:.3e} rad = {np.degrees(phimax):.3f}°,  さ D = {D:.1f} m")
# 近似の検証: n(y) を厳密に (n-1)∝1/T, T = Ts - γy で与え, 光線の式を数値積分
def n_of(y): return 1 + n0m1*T0/(Ts - gam*y)
def dn_dy(y): return n0m1*T0*gam/(Ts - gam*y)**2
f = lambda ss, u: np.array([np.cos(u[2]), np.sin(u[2]), dn_dy(u[1])/n_of(u[1])*np.cos(u[2])])
S = np.linspace(0, 700, 140001); u = rk4(f, np.array([0.0, 0.0, 0.0]), S)
xD = np.interp(h, u[:,1], u[:,0]); phD = np.interp(h, u[:,1], u[:,2])
print(f"厳密モデル(数値): 高さ {h} m に達する x = {xD:.1f} m (近似 {D:.1f} m, 相対差 {abs(xD-D)/D*100:.2f}%),  そこでの φ = {phD:.3e} (近似 {phimax:.3e})")
print(f"放物線係数: 数値 y/x^2 (x=200) = {np.interp(200, u[:,0], u[:,1])/200**2:.4e},  β/2 = {beta/2:.4e}")
print("n cosφ の保存(数値):", n_of(u[0,1])*np.cos(u[0,2]), n_of(u[-1,1])*np.cos(u[-1,2]))
# 追加: 最高点の x 座標 (s07-q1 問2)
ok("最高点の x", (R*sp.sqrt(3)/2 - v1/2*t).subs(t, ttop), 3*sp.sqrt(3)*R/8)
