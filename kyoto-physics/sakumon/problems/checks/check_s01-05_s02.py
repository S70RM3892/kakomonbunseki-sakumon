"""セット02 の検算。python3 check_s01-05_s02.py"""
import sympy as sp, numpy as np
ok = lambda a, b: sp.simplify(a - b) == 0

print("===== s02-q1 重ねた 2 球 =====")
M, m, g, h, e, ep = sp.symbols('M m g h e e_p', positive=True)
v0 = sp.sqrt(2*g*h)
VA, VB = sp.symbols('V_A V_B')
# 上向き正。床ではね返った A: +v0, まだ落下中の B: -v0
sol = sp.solve([sp.Eq(M*v0 - m*v0, M*VA + m*VB), sp.Eq(VB - VA, -ep*(-v0 - v0))], [VA, VB], dict=True)[0]
print("ケ V_B(一般 e') =", sp.factor(sol[VB]), ok(sol[VB], ((1+2*ep)*M - m)*v0/(M+m)))
s1 = {k: sp.factor(v.subs(ep, 1)) for k, v in sol.items()}
print("ウ V_B =", s1[VB], " エ V_A =", s1[VA])
HB = sp.factor(s1[VB]**2/(2*g))
print("カ H_B =", HB, " キ m/M→0:", sp.limit(HB.subs(m, sp.Symbol('r')*M), sp.Symbol('r'), 0))
print("ク M=3m: V_A =", sp.simplify(s1[VA].subs(M, 3*m)), " H_B =", sp.simplify(HB.subs(M, 3*m)))
# エネルギー保存の確認(e'=1)
KE = sp.simplify(M*s1[VA]**2/2 + m*s1[VB]**2/2 - (M+m)*v0**2/2)
print("  弾性で運動エネルギー保存:", KE == 0)
HBg = sp.limit((sol[VB]**2/(2*g)).subs(m, sp.Symbol('r')*M), sp.Symbol('r'), 0)
print("コ e' 一般, m/M→0:", sp.factor(HBg))
# 3 球, n 球
vs = [1]
for n in range(2, 7):
    vs.append(2*vs[-1] + 1)
print("サ・問1 n 球の最上段の速さ/v0:", vs, " 2^n-1:", [2**n-1 for n in range(1, 7)])
# 有限質量比での 3 球(数値): m1:m2:m3 = 1000:30:1 で 7 に近づく
def col(ma, va, mb, vb, ee=1.0):
    vA = (ma*va + mb*vb - mb*ee*(va - vb))/(ma+mb)
    vB = (ma*va + mb*vb + ma*ee*(va - vb))/(ma+mb)
    return vA, vB
for r in [10, 100, 1000]:
    m1, m2, m3 = r*r, r, 1.0
    v1, v2 = col(m1, 1.0, m2, -1.0)
    v2, v3 = col(m2, v2, m3, -1.0)
    print(f"  質量比 {r}: 最上段 {v3:.4f} v0")

print("===== s02-q2 RLC 直列共振 =====")
R, L, C, w, I0, t = sp.symbols('R L C omega I0 t', positive=True)
Z = sp.sqrt(R**2 + (w*L - 1/(w*C))**2)
w0 = 1/sp.sqrt(L*C)
# 共振時の蓄積エネルギー一定
I = I0*sp.sin(w0*t)
q = -I0/w0*sp.cos(w0*t)   # dq/dt = I
W = sp.simplify(L*I**2/2 + q**2/(2*C))
print("チ W =", W)
Wd = (I0**2*R/2)*(2*sp.pi/w0)
Q = sp.simplify(2*sp.pi*W/Wd)
print("リ Q =", Q, ok(Q, sp.sqrt(L/C)/R))
print("ヌ V_L0/V0 at 共振 =", sp.simplify((w0*L*I0)/(R*I0)), "= Q ?", ok(w0*L/R, Q))
# 半値: |ωL - 1/(ωC)| = R
w1, w2 = sp.symbols('w1 w2', positive=True)
sols = sp.solve(sp.Eq(w*L - 1/(w*C), R), w) + sp.solve(sp.Eq(w*L - 1/(w*C), -R), w)
pos = [s_ for s_ in sols if s_.subs({R: 1, L: 1, C: 1}).is_positive]
print("  半値の ω:", pos)
dw = sp.simplify(pos[0] - pos[1])
print("問2 Δω =", sp.simplify(sp.Abs(dw)), "  ω1ω2 =", sp.simplify(pos[0]*pos[1]))
# 数値の読み取り
V0n, Imax, f0, f1, f2 = 5.0, 50e-3, 1000.0, None, None
Rn = V0n/Imax
df = 50.0
Ln = Rn/(2*np.pi*df)
Cn = 1/((2*np.pi*f0)**2*Ln)
print(f"ヲ R = {Rn:.1f} Ω  ワ L = {Ln:.4f} H  (C = {Cn:.3e} F, Q = {f0/df})")
# グラフの f1, f2
f1 = (-df + np.sqrt(df**2 + 4*f0**2))/2; f2 = f1 + df
print(f"  f1 = {f1:.2f} Hz, f2 = {f2:.2f} Hz, f1 f2 = {f1*f2:.1f} (f0^2={f0**2})")
def Ia(f):
    ww = 2*np.pi*f; return V0n/np.sqrt(Rn**2 + (ww*Ln - 1/(ww*Cn))**2)
print(f"  I(f1)/Imax = {Ia(f1)/Imax:.5f}, I(f2)/Imax = {Ia(f2)/Imax:.5f}, 1/√2 = {1/np.sqrt(2):.5f}")
# 問1 位相図: ωL=2R, 1/(ωC)=3R
VR, VL, VC = 1.0, 2.0, 3.0
Vt = np.array([VR, VL - VC]); print("問1 V の長さ/(R I0) =", np.linalg.norm(Vt), " 角度(deg) =", np.degrees(np.arctan2(Vt[1], Vt[0])))
# 数値で回路を時間積分して位相差を確認
Rn2, Ln2, Cn2 = 1.0, 1.0, 1.0
wv = 0.5   # ωL = 0.5, 1/(ωC) = 2 → 容量性
dt = 1e-4; tt = np.arange(0, 200, dt); qv = 0.0; Iv = 0.0
Is = np.empty_like(tt)
for i, tv in enumerate(tt):
    Vs = np.sin(wv*tv)
    dI = (Vs - Rn2*Iv - qv/Cn2)/Ln2
    Iv += dI*dt; qv += Iv*dt; Is[i] = Iv
seg = tt > 150
amp = (Is[seg].max() - Is[seg].min())/2
Zth = np.sqrt(Rn2**2 + (wv*Ln2 - 1/(wv*Cn2))**2)
print(f"  数値: 電流振幅 {amp:.4f} 理論 1/Z = {1/Zth:.4f}")
# 位相: I = I0 sin(ωt - φ), tanφ = (ωL-1/ωC)/R
phi = np.arctan((wv*Ln2 - 1/(wv*Cn2))/Rn2)
fit = np.linalg.lstsq(np.vstack([np.sin(wv*tt[seg]), np.cos(wv*tt[seg])]).T, Is[seg], rcond=None)[0]
print(f"  数値の φ = {-np.arctan2(fit[1], fit[0]):.4f}, 理論 {phi:.4f}")

print("===== s02-q3 振動する反射板のドップラー効果 =====")
f0s, Vs_, u = sp.symbols('f0 V u', positive=True)
f1s = f0s*(Vs_ + u)/Vs_
f2s = f1s*Vs_/(Vs_ - u)
print("い f2 =", sp.simplify(f2s), " う 一次:", sp.series(f2s, u, 0, 2).removeO())
# 数値
f0n, Vn, Mn, kn = 850.0, 340.0, 2.0, 12.5
wn = np.sqrt(kn/Mn)
beat_max = 5.0
umax = beat_max*Vn/(2*f0n)
An = umax/wn
print(f"え ω = {wn} rad/s, け u_max = {umax} m/s, こ A = {An} m, さ うなりの回数 8f0A/V = {8*f0n*An/Vn}")
# 厳密計算: 板 x_p = A sin ωt (音源から遠ざかる向き正), L = 3.4 m。マイクで受ける反射音の位相から回数を数える
Ln_ = 3.4
# 時刻 t に受信する音は時刻 t' に板で反射、t = t' + (L + x_p(t'))/V。放出時刻 te = t' - (L + x_p(t'))/V
tp = np.linspace(0, 2*np.pi/wn*3, 300001)
xp = An*np.sin(wn*tp)
trec = tp + (Ln_ + xp)/Vn; te = tp - (Ln_ + xp)/Vn
frec = np.gradient(f0n*te, trec)   # 受信位相 = f0*te
print(f"  厳密: 受信振動数 最大 {frec.max():.4f} 最小 {frec.min():.4f}; 近似 f0(1±2Aω/V) = {f0n*(1+2*An*wn/Vn):.4f}, {f0n*(1-2*An*wn/Vn):.4f}")
# 1 周期のうなりの回数 = 直接音との位相差の変化量の合計
Tn = 2*np.pi/wn
sel = (trec >= trec[0] + 1) & (trec <= trec[0] + 1 + Tn)
ph = f0n*(te - trec)   # 直接音の位相 f0*t との差
print(f"  1 周期の |位相差| 変化の合計 = {np.sum(np.abs(np.diff(ph[sel]))):.4f} 回 (近似 8.0)")
# 最大値をとる時刻: 板が近づく速さ最大 = x_p 減少最速 = ωt' = π
print(f"  受信振動数最大の板の時刻 ωt' = {wn*tp[np.argmax(frec[:100000])]:.4f} (π={np.pi:.4f})")
print(f"  遅れ L/V = {Ln_/Vn} s, 周期 {Tn:.4f} s")
