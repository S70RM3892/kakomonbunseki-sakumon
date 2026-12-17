import sympy as sp, numpy as np, random
def ok(name, a, b):
    d = sp.simplify(sp.factor(sp.sympify(a) - sp.sympify(b)))
    if d == 0:
        print(f"{name:30s} OK"); return
    fs = sorted(d.free_symbols, key=str); rng = random.Random(1)
    for _ in range(5):
        sub = {s: rng.uniform(0.5, 3.0) for s in fs}
        val = complex(sp.N(d.subs(sub)))
        ref = complex(sp.N(sp.sympify(a).subs(sub)))
        assert abs(val) < 1e-10*max(1, abs(ref)), f"{name}: NG diff={d}"
    print(f"{name:30s} OK(数値代入)")
def rk4(f, y0, t):
    y = np.zeros((len(t), len(y0))); y[0] = y0
    for i in range(len(t) - 1):
        h = t[i+1]-t[i]; k1=f(t[i],y[i]); k2=f(t[i]+h/2,y[i]+h/2*k1); k3=f(t[i]+h/2,y[i]+h/2*k2); k4=f(t[i]+h,y[i]+h*k3)
        y[i+1]=y[i]+h/6*(k1+2*k2+2*k3+k4)
    return y
def points(name, lst, total):
    s = sum(lst); print(f"配点 {name}: 合計 {s} / {total}", "OK" if s == total else "NG"); assert s == total
