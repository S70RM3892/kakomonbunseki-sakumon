"""セット08 の検算 (s08-q1 砂の台車, s08-q2 RC 回路, s08-q3 光子の運動量)"""
import sympy as sp, numpy as np
from common_s06_10 import ok, rk4
print("=== s08-q1 ===")
M, mu, v0, t, F, u, mc, v, dm = sp.symbols('M mu v0 t F u m_c v Delta_m', positive=True)
dv = sp.symbols('dv')
sol = sp.solve(sp.Eq((mc + dm)*(v + dv), mc*v), dv)[0]
ok("ア Δv 1次", sp.series(sol, dm, 0, 2).removeO(), -v*dm/mc)
vt = M*v0/(M + mu*t); ok("イ v(t)", vt, M*v0/(M + mu*t))
ok("ウ 半分の時刻", sp.solve(sp.Eq(vt, v0/2), t)[0], M/mu)
KEloss = sp.Rational(1,2)*M*v0**2 - sp.Rational(1,2)*(M + mu*t)*vt**2
ok("エ KE 減少", KEloss, M*v0**2*mu*t/(2*(M + mu*t)))
# 数値: 微小時間ごとの運動量保存を積み上げる
Mn, mun, v0n = 2.0, 0.5, 3.0; dt = 1e-4; mcur, vcur = Mn, v0n
for i in range(int(4.0/dt)):
    dmn = mun*dt; vcur = mcur*vcur/(mcur + dmn); mcur += dmn
print(f"数値: t=4 で v = {vcur:.6f}, 理論 {Mn*v0n/(Mn + mun*4):.6f}")
# (2) 一定速度
ok("カ 仕事率/キ KE 増加率 = 2", (mu*u*u)/(sp.Rational(1,2)*mu*u**2), 2)
# 台車系で見た散逸: Δm が相対速さ u から止まる → (1/2)Δm u^2
# (3) 一定の力 F で静止から: d(mv)/dt = F → mv = Ft
v3 = F*t/(M + mu*t); ok("問2 v(t)", v3, F*t/(M + mu*t))
ok("コ 終端速度", sp.limit(v3, t, sp.oo), F/mu)
# シ: 終端での発熱/仕事 = 1/2 ; 全時間平均でも検証
Wt = sp.integrate(F*v3, (t, 0, t)); KE = sp.Rational(1,2)*(M + mu*t)*v3**2
ratio = sp.limit((Wt - KE)/Wt, t, sp.oo); ok("シ 長時間で 発熱/仕事 → 1/2", ratio, sp.Rational(1,2))
# 数値: 力 F で砂を積み込み
Fn = 1.5; mcur, p = Mn, 0.0
for i in range(int(200/dt)):
    p += Fn*dt; mcur += mun*dt
print(f"数値: t=200 で v = {p/mcur:.5f}, 終端 F/mu = {Fn/mun}")

print("=== s08-q2 ===")
E, R, C = 6.0, 2.0e3, 1.0e-3
tau = R*C; I0 = E/R
rng = np.random.default_rng(8)
tdata = np.arange(0, 8.01, 1.0)
Idata = I0*np.exp(-tdata/tau)*(1 + rng.uniform(-0.015, 0.015, len(tdata)))
Idata[0] = I0
print("表の値 (mA):", [f"{x*1e3:.2f}" for x in Idata])
# 読み取り: 片対数フィットで τ, R
A = np.vstack([np.ones_like(tdata), -tdata]).T
coef = np.linalg.lstsq(A, np.log(Idata), rcond=None)[0]
print(f"フィット: I0 = {np.exp(coef[0])*1e3:.3f} mA, τ = {1/coef[1]:.3f} s")
thalf = tau*np.log(2); print(f"半減時間 理論 {thalf:.3f} s;  ln2=0.69 で C = t_half/(R*0.69)")
for th in [1.35, 1.4, 1.45]:
    print(f"  t_half={th} → C = {th/(R*0.69):.3e} F")
print(f"面積 = I0 τ = {I0*tau*1e3:.2f} mC = CE = {C*E*1e3:.2f} mC")
Es, Rs, Cs, N, k = sp.symbols('E R C N k', positive=True)
ok("ト 電池の仕事", Cs*Es*Es, Cs*Es**2)
J = Cs*Es**2 - sp.Rational(1,2)*Cs*Es**2; ok("チ ジュール熱", J, Cs*Es**2/2)
# 段階充電: 第 k 段で (k-1)E/N → kE/N, 電池 kE/N
Jk = (Cs*Es/N)*(k*Es/N) - (sp.Rational(1,2)*Cs*(k*Es/N)**2 - sp.Rational(1,2)*Cs*((k-1)*Es/N)**2)
ok("第k段の熱", Jk, Cs*Es**2/(2*N**2))
ok("リ N=2 第1段", Jk.subs({N:2, k:1}), Cs*Es**2/8); ok("ヌ N=2 第2段", Jk.subs({N:2, k:2}), Cs*Es**2/8)
ok("問2 合計", sp.summation(Jk, (k, 1, N)), Cs*Es**2/(2*N))
# 差分で過渡電流を追って熱を確認 (N=2)
dt = 1e-5; q = 0.0; heat = 0.0
for Eb in [E/2, E]:
    for i in range(int(10*tau/dt)):
        I = (Eb - q/C)/R; heat += I*I*R*dt; q += I*dt
print(f"数値: 2 段階充電の熱 = {heat:.5f} J, 理論 CE^2/4 = {C*E*E/4:.5f} J")
# 放電 R' = 2R
print(f"放電: 初期電流 = -{E/(2*R)*1e3:.2f} mA, 時定数 = {2*R*C:.1f} s, ル 放電の熱 = (1/2)CE^2 = {C*E*E/2:.4f} J")

print("=== s08-q3 ===")
h, c, me, lam, lam2, phi = sp.symbols('h c m lambda lambda_p phi', positive=True)
px = h/lam - h/lam2*sp.cos(phi); py = -(h/lam2)*sp.sin(phi)   # 電子の運動量 (散乱光は +y 側)
K = h*c/lam - h*c/lam2
p2 = sp.expand(px**2 + py**2)
ok("え (mv)^2", 2*me*K, 2*me*h*c*(1/lam - 1/lam2))
# (mv)^2 = 2mK → h^2(1/λ^2 + 1/λ'^2 - 2cosφ/(λλ')) = 2mhc(λ'-λ)/(λλ')
eq = sp.simplify((p2 - 2*me*K)*lam*lam2/h)
print("整理した式:", sp.expand(eq), " = 0")
# λ/λ' + λ'/λ ≈ 2 を使う
dl = sp.symbols('dl')
dl_sol = sp.solve(sp.Eq(h*(2 - 2*sp.cos(phi)), 2*me*c*dl), dl)[0]
ok("問1 Δλ", dl_sol, h*(1 - sp.cos(phi))/(me*c))
hn, cn, men = 6.6e-34, 3.0e8, 9.1e-31
print(f"お Δλ(90°) = {hn/(men*cn):.3e} m")
# 厳密 (相対論) との比較: λ=7.1e-11 m (X線) のとき, 非相対論の厳密解と比べる
lamn = 7.1e-11
for ph in [np.pi/2, np.pi]:
    # 非相対論の厳密解 (近似なし) を数値で解く
    f = lambda L2: (hn/lamn - hn/L2*np.cos(ph))**2 + (hn/L2*np.sin(ph))**2 - 2*men*(hn*cn/lamn - hn*cn/L2)
    lo, hi = lamn*(1+1e-9), lamn*1.2
    for _ in range(200):
        mid = (lo+hi)/2
        if f(lo)*f(mid) <= 0: hi = mid
        else: lo = mid
    print(f"  φ={np.degrees(ph):.0f}°: 近似なし Δλ = {mid - lamn:.4e}, 近似式 {hn/(men*cn)*(1-np.cos(ph)):.4e}")
P, I_, A, Mass, r, v = sp.symbols('P I A M r v', positive=True)
Nph = P*lam/(h*c); ok("か 光子数/s", Nph, P*lam/(h*c))
ok("き 完全反射の力", Nph*2*h/lam, 2*P/c)
Fr = Nph*(r*2*h/lam + (1-r)*h/lam); ok("く 反射率 r", Fr, (1+r)*P/c)
In, An, Mn_, rn = 1.4e3, 2.0e2, 2.0, 0.90
an = (1+rn)*In*An/cn/Mn_; print(f"け 加速度 = {an:.3e} m/s^2  (力 {(1+rn)*In*An/cn:.3e} N)")
th = sp.symbols('theta', positive=True)
Fn_normal = (1+r)*I_*A*sp.cos(th)**2/c; Ft = (1-r)*I_*A*sp.cos(th)*sp.sin(th)/c
# ベクトルで確認: 入射方向 d=(cosθ, sinθ) (法線 x 方向), 吸収分は d 方向, 反射分は法線方向 2cosθ
d = sp.Matrix([sp.cos(th), sp.sin(th)]); nrm = sp.Matrix([1, 0])
Fvec = (I_*A*sp.cos(th)/c)*((1-r)*d + r*2*sp.cos(th)*nrm)
ok("こ 法線成分", Fvec[0], Fn_normal); ok("面に沿う成分", Fvec[1], Ft)
# 問2: 動く帆 (速さ v) でのエネルギー収支 (1 次)
beta = sp.symbols('beta', positive=True)  # v/c
E1 = h*c/lam; E2 = h*c/(lam*(1+2*beta))
loss = sp.series(E1 - E2, beta, 0, 2).removeO(); ok("問2 光子1個あたりのエネルギー減少", loss, 2*beta*h*c/lam)
Nmov = Nph*(1 - beta)
Ploss = sp.series(Nmov*(E1 - E2), beta, 0, 2).removeO(); ok("問2 損失 = F v (1次)", Ploss, (2*P/c)*(beta*c))
print("=== s08-q1 (追加) ===")
ok("サ 終端速度の半分になる時刻", sp.solve(sp.Eq(F*t/(M + mu*t), F/(2*mu)), t)[0], M/mu)
uT = F/mu; ok("参考: 終端での発熱率 = F u/2", F*uT - sp.Rational(1,2)*mu*uT**2, F*uT/2)
# ス: 底からもれる場合 (もれる砂は台車と同じ速度をもつ) → 速度一定を数値で
mcur, vcur = 4.0, 3.0
for i in range(30000):
    dmn = 1e-4; p_before = mcur*vcur; mcur -= dmn; vcur = (p_before - dmn*vcur)/mcur
print(f"ス 数値: もれた後の速さ = {vcur:.6f} (初め 3.0)")
print("=== s08-q2 (追加: 1/e で読む) ===")
Id = np.array([3.00, 1.85, 1.10, 0.68, 0.41, 0.25, 0.15, 0.09, 0.05]); td = np.arange(9.0)
target = 0.37*3.00
t_lin = np.interp(-target, -Id, td); t_log = np.interp(-np.log(target), -np.log(Id), td)
print(f"I0/e = {target:.3f} mA になる時刻: 直線補間 {t_lin:.3f} s, 対数補間 {t_log:.3f} s")
for tt in [t_lin, t_log, 1.9, 2.1]:
    print(f"  τ={tt:.2f} s → C = τ/R = {tt/2.0e3:.2e} F (2 桁で 1.0e-3 か: {round(tt/2.0e3, 4) == 1.0e-3 or abs(tt/2e3 - 1e-3) < 0.05e-3})")
print(f"Δt=1 s ごとの比 I(n+1)/I(n):", np.round(Id[1:]/Id[:-1], 3))
print(f"t=10 s での充電率 1-e^-5 = {1-np.exp(-5):.4f}")
