"""セット01〜05 の図を作る (python3 make_figures_s01-05.py)。出力: このフォルダの sNN-qK-M.svg"""
import math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch, Ellipse
plt.rcParams["font.family"] = "IPAGothic"
plt.rcParams["svg.fonttype"] = "path"
plt.rcParams["axes.unicode_minus"] = False
HERE = os.path.dirname(os.path.abspath(__file__))
def save(fig, name):
    fig.savefig(os.path.join(HERE, name), format="svg", bbox_inches="tight")
    plt.close(fig)
def axes_cross(ax, xr, yr, xl="x", yl="y"):
    ax.annotate("", xy=(xr[1], 0), xytext=(xr[0], 0), arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("", xy=(0, yr[1]), xytext=(0, yr[0]), arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.text(xr[1], -0.04*(yr[1]-yr[0]), xl, ha="right", va="top")
    ax.text(0.02*(xr[1]-xr[0]), yr[1], yl, ha="left", va="top")
    ax.set_xlim(*xr); ax.set_ylim(*yr); ax.axis("off")
# 空間図形の斜投影 (x: 手前左下, y: 右, z: 上)
def pj(p):
    x, y, z = p
    return np.array([y - 0.42*x, z - 0.30*x])
def seg3(ax, a, b, ls="-", c="k", lw=1.2):
    A, B = pj(a), pj(b); ax.plot([A[0], B[0]], [A[1], B[1]], ls=ls, color=c, lw=lw)
def lab3(ax, p, s, dx=0.0, dy=0.0, **kw):
    P = pj(p); ax.text(P[0]+dx, P[1]+dy, s, **kw)
def state_diagram(ax, nodes, edges, loops):
    for name, (x, y) in nodes.items():
        ax.add_patch(Circle((x, y), 0.32, fill=False, lw=1.3)); ax.text(x, y, name, ha="center", va="center", fontsize=12)
    for a, b, s, rad in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        ar = FancyArrowPatch((x1, y1), (x2, y2), connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=14, lw=1.1, shrinkA=16, shrinkB=16)
        ax.add_patch(ar)
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx - rad*(y2-y1)*0.6, my + rad*(x2-x1)*0.6 + 0.12, s, ha="center", fontsize=11)
    for a, s in loops:
        x, y = nodes[a]
        ar = FancyArrowPatch((x-0.2, y+0.26), (x+0.2, y+0.26), connectionstyle="arc3,rad=-1.6", arrowstyle="-|>", mutation_scale=12, lw=1.0)
        ax.add_patch(ar); ax.text(x, y+0.95, s, ha="center", fontsize=11)

# ---------------- セット01 ----------------
def s01_q2():
    fig, ax = plt.subplots(figsize=(6.4, 2.4))
    nodes = {"3人": (0, 0), "2人": (2.6, 0), "1人": (5.2, 0)}
    state_diagram(ax, nodes, [("3人", "2人", "1/3", 0), ("2人", "1人", "2/3", 0)],
                  [("3人", "あいこ 1/3"), ("2人", "あいこ 1/3")])
    ar = FancyArrowPatch((0, 0), (5.2, 0), connectionstyle="arc3,rad=0.35", arrowstyle="-|>", mutation_scale=14, lw=1.1, shrinkA=16, shrinkB=16)
    ax.add_patch(ar); ax.text(2.6, -1.05, "1/3 (一度に 1 人勝ち)", ha="center", fontsize=11)
    ax.text(5.2, -0.55, "終了", ha="center", fontsize=10)
    ax.set_xlim(-0.6, 5.9); ax.set_ylim(-1.4, 1.4); ax.set_aspect("equal"); ax.axis("off")
    save(fig, "s01-q2-1.svg")

def s01_q4():
    O = np.array([0, 0, 0.]); A = np.array([2.2, -0.6, 0.]); B = np.array([0.4, 2.6, 0.]); C = np.array([0.6, 0.9, 2.2])
    P = (O+A)/2; Q = O + 2*(B-O)/3; R = (B+C)/2; S = A + 2*(C-A)/3
    fig, ax = plt.subplots(figsize=(5, 4.2))
    for a, b in [(O, A), (A, B), (A, C), (B, C), (O, C)]: seg3(ax, a, b)
    seg3(ax, O, B, ls="--")
    poly = np.array([pj(p) for p in [P, Q, R, S]])
    ax.add_patch(Polygon(poly, closed=True, fc="#9ecae1", ec="#08519c", alpha=0.55, lw=1.2))
    for p, s, dx, dy in [(O, "O", -0.15, -0.05), (A, "A", -0.15, -0.2), (B, "B", 0.06, -0.05), (C, "C", 0.0, 0.08),
                         (P, "P", -0.2, -0.12), (Q, "Q", 0.0, -0.22), (R, "R", 0.08, 0.0), (S, "S", -0.25, 0.02)]:
        lab3(ax, p, s, dx, dy, fontsize=12)
    for p in [P, Q, R, S]:
        pp = pj(p); ax.plot(pp[0], pp[1], "o", color="#08519c", ms=4)
    ax.text(-0.9, 2.3, "OP:PA=1:1, OQ:QB=2:1\nBR:RC=1:1 → AS:SC=2:1", fontsize=10)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "s01-q4-1.svg")

def s01_q5():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    a = np.linspace(-1.2, 6.5, 2000)
    f = a*np.exp(-a); l = (4-a)*np.exp(-2)
    lo = np.maximum(0, np.minimum(f, l)); hi = np.maximum(f, l)
    ax.fill_between(a, lo, hi, where=hi > lo, color="#fdae6b", alpha=0.6, lw=0)
    ax.plot(a, f, "--", color="k", lw=1.2); ax.plot(a, l, "--", color="#d94801", lw=1.2)
    ax.plot(a, 0*a, "--", color="gray", lw=1.0)
    ax.plot([2], [2*math.exp(-2)], "o", mfc="white", mec="k", ms=6)
    ax.text(2.05, 2*math.exp(-2)+0.03, "(2, 2/e²) 除く", fontsize=10)
    ax.text(0.35, 0.5, r"$b=(4-a)e^{-2}$(変曲点での接線)", color="#d94801", fontsize=10)
    ax.text(4.2, 0.13, r"$b=ae^{-a}$", fontsize=11)
    ax.text(4.05, -0.07, "4", fontsize=10); ax.text(-0.12, -0.07, "O", fontsize=10)
    ax.text(0.6, 0.15, "接線3本", fontsize=10, color="#7f2704"); ax.text(2.6, 0.21, "接線3本", fontsize=10, color="#7f2704")
    ax.text(3.3, 0.36, "境界はすべて含まない(破線)", fontsize=9)
    axes_cross(ax, (-1.3, 6.7), (-0.35, 0.75), "a", "b")
    save(fig, "s01-q5-1.svg")

def s01_q6():
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.4))
    x = np.linspace(0.7, 5.3, 400)
    ax = axs[0]
    ax.plot(x, 1/x, "k", lw=1.3)
    for k in range(1, 5):
        ax.add_patch(Polygon([[k, 0], [k, 1/k], [k+1, 1/(k+1)], [k+1, 0]], fc="#c6dbef", ec="#2171b5", lw=0.9))
    ax.set_title(r"台形の面積 $>\int_k^{k+1}\frac{dx}{x}$ (下に凸)", fontsize=11)
    ax.set_xlim(0.5, 5.6); ax.set_ylim(0, 1.15); ax.set_xticks([1, 2, 3, 4, 5]); ax.set_yticks([])
    ax = axs[1]
    ax.plot(x, 1/x, "k", lw=1.3)
    for k in range(1, 5):
        ax.add_patch(Polygon([[k-0.5, 0], [k-0.5, 1/k], [k+0.5, 1/k], [k+0.5, 0]], fc="#fdd0a2", ec="#d94801", lw=0.9, alpha=0.8))
    ax.set_title(r"長方形 $\frac{1}{k}<\int_{k-1/2}^{k+1/2}\frac{dx}{x}$", fontsize=11)
    ax.set_xlim(0.3, 5.6); ax.set_ylim(0, 2.1); ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5]); ax.set_yticks([])
    save(fig, "s01-q6-1.svg")

# ---------------- セット02 ----------------
def s02_q1():
    fig, ax = plt.subplots(figsize=(6, 3.4))
    x = np.linspace(0, np.pi, 600)
    ax.plot(x, np.sin(x), "k", lw=1.3, label="y=sin x"); ax.plot(x, np.sin(2*x), "#2171b5", lw=1.3, label="y=sin 2x")
    ax.fill_between(x, np.sin(x), np.sin(2*x), color="#fdae6b", alpha=0.6)
    ax.text(0.45, 0.82, "1/4", fontsize=11); ax.text(1.9, 0.2, "9/4", fontsize=11)
    ax.plot([np.pi/3], [math.sqrt(3)/2], "ko", ms=4); ax.text(np.pi/3+0.05, math.sqrt(3)/2+0.05, r"$(\pi/3,\ \sqrt{3}/2)$", fontsize=10)
    ax.text(np.pi-0.05, -0.12, "π", fontsize=11)
    ax.legend(loc="lower left", fontsize=9, frameon=False)
    axes_cross(ax, (-0.2, 3.5), (-1.1, 1.2))
    save(fig, "s02-q1-1.svg")

def s02_q3():
    fig, ax = plt.subplots(figsize=(5.6, 5.0))
    th = np.linspace(0, 2*np.pi, 500)
    ax.plot(-1+np.cos(th), np.sin(th), color="#2171b5", lw=1.4, label="|z+1|=1 : z が頂角の頂点")
    ax.plot(np.cos(th), np.sin(th), color="#cb181d", lw=1.4, label="|z|=1 : z² が頂角の頂点")
    ax.plot([-0.5, -0.5], [-1.6, 1.6], color="#238b45", lw=1.4, label="Re z=−1/2 : z³ が頂角の頂点")
    for p in [0, 1, -1, -2, -0.5]:
        ax.plot([p], [0], "o", mfc="white", mec="k", ms=6, zorder=5)
    for s in [1, -1]:
        ax.plot([-0.5], [s*math.sqrt(3)/2], "s", color="k", ms=6, zorder=6)
    ax.annotate("−1/2 ± (√3/2) i\n(正三角形)", xy=(-0.5, math.sqrt(3)/2), xytext=(-2.35, 1.2), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.7))
    ax.annotate("", xy=(-0.5, -math.sqrt(3)/2), xytext=(-1.9, 1.15), arrowprops=dict(arrowstyle="->", lw=0.7))
    for p, s in [(0, "0"), (1, "1"), (-1, "-1"), (-2, "-2")]:
        ax.text(p+0.04, -0.17, s, fontsize=10)
    ax.text(0.1, 1.45, "白丸 (実軸上の 5 点) は除く", fontsize=9)
    axes_cross(ax, (-2.4, 1.6), (-1.7, 1.7), "実軸", "虚軸")
    ax.set_aspect("equal")
    ax.legend(loc="lower left", fontsize=8, frameon=False)
    save(fig, "s02-q3-1.svg")

def box_vertices():
    return [np.array(v, float) for v in [(0,0,0),(2,0,0),(2,2,0),(0,2,0),(0,0,1),(2,0,1),(2,2,1),(0,2,1)]]
def section_pts(t):
    V = box_vertices(); E = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
    n = np.array([2,2,1.]); pts = []
    for i, j in E:
        fi, fj = V[i]@n - t, V[j]@n - t
        if fi*fj < 0: pts.append(V[i] + (V[j]-V[i])*fi/(fi-fj))
    c = sum(pts)/len(pts); e1 = pts[0]-c; e1 /= np.linalg.norm(e1); e2 = np.cross(n/3, e1)
    pts.sort(key=lambda p: math.atan2((p-c)@e2, (p-c)@e1)); return pts
def s02_q5():
    V = box_vertices()
    fig, ax = plt.subplots(figsize=(5.4, 4.4))
    vis = [(1,2),(2,3),(4,5),(5,6),(6,7),(7,4),(1,5),(2,6),(3,7)]
    hid = [(0,1),(3,0),(0,4)]   # この投影では O が見えない頂点
    for i, j in vis: seg3(ax, V[i], V[j])
    for i, j in hid: seg3(ax, V[i], V[j], ls="--")
    seg3(ax, V[0], V[6], ls=":", c="#cb181d")
    pts = section_pts(4.5)
    ax.add_patch(Polygon(np.array([pj(p) for p in pts]), fc="#9ecae1", ec="#08519c", alpha=0.6, lw=1.2))
    lab3(ax, V[0], "O", -0.2, -0.15, fontsize=12); lab3(ax, V[6], "G", 0.05, 0.05, fontsize=12)
    lab3(ax, (2,0,0), "(2,0,0)", -0.35, -0.25, fontsize=9); lab3(ax, (0,2,0), "(0,2,0)", 0.05, -0.2, fontsize=9); lab3(ax, (0,0,1), "(0,0,1)", -0.55, 0.05, fontsize=9)
    Pm = pj((1,1,0.5)); ax.plot(*Pm, "o", color="#cb181d", ms=4); ax.text(Pm[0]+0.05, Pm[1]+0.05, "P", fontsize=11, color="#cb181d")
    ax.text(-0.9, 1.9, "OP=3/2 (中点) での断面\n= 六角形, 面積 45/16", fontsize=10)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "s02-q5-1.svg")
    # 射影と S(t) のグラフ
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 3.8))
    ax = axs[0]
    ax.add_patch(Polygon([[0,0],[2,0],[2,2],[0,2]], fill=False, lw=1.2))
    u = 4.5/2
    xs = np.linspace(0, 2, 200)
    lo = np.clip(u-0.5-xs, 0, 2); hi = np.clip(u-xs, 0, 2)
    ax.fill_between(xs, lo, hi, color="#9ecae1", alpha=0.8)
    ax.plot(xs, u-xs, "#08519c", lw=1); ax.plot(xs, u-0.5-xs, "#08519c", lw=1)
    ax.text(1.3, 1.15, "x+y=t/2", fontsize=9, color="#08519c"); ax.text(0.05, 1.2, "x+y=(t−1)/2", fontsize=9, color="#08519c")
    ax.set_title("xy 平面への正射影 (t=9/2): 面積 A=15/16", fontsize=10)
    ax.set_aspect("equal"); ax.set_xlim(-0.2, 2.3); ax.set_ylim(-0.2, 2.3)
    ax = axs[1]
    t = np.linspace(0, 9, 901)
    def F(c):
        c = np.clip(c, 0, 4); return np.where(c <= 2, c*c/2, 4-(4-c)**2/2)
    S = 3*(F(t/2) - F((t-1)/2))
    ax.plot(t/3, S, "k", lw=1.3)
    for b in [1/3, 4/3, 5/3, 8/3]: ax.axvline(b, color="gray", ls=":", lw=0.8)
    for xm, s in [(1/6, "三角形"), (5/6, "台形"), (1.5, "六角形"), (13/6, "台形"), (17/6, "三角形")]:
        ax.text(xm, 0.15, s, ha="center", fontsize=8)
    ax.plot([1.5], [45/16], "ro", ms=4); ax.text(1.55, 45/16+0.05, "最大 45/16", fontsize=9)
    ax.set_xlabel("OP"); ax.set_ylabel("断面積 S"); ax.set_xticks([0, 1/3, 4/3, 5/3, 8/3, 3]); ax.set_xticklabels(["0", "1/3", "4/3", "5/3", "8/3", "3"])
    ax.set_title("断面積 S を OP の関数として", fontsize=10)
    save(fig, "s02-q5-2.svg")

def s02_q6():
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    th = np.linspace(0, np.pi/2, 200)
    ax.plot(2*np.cos(th), 2*np.sin(th), "k", lw=1.2)
    for n in range(1, 6):
        a = np.pi/2**n
        ax.plot([0, 2*np.cos(a)], [0, 2*np.sin(a)], color="#2171b5", lw=0.9)
        ax.plot([2*np.cos(a)], [0], "o", color="#cb181d", ms=4)
        ax.plot([2*np.cos(a), 2*np.cos(a)], [0, 2*np.sin(a)], ":", color="gray", lw=0.8)
    for n, s in [(1, r"$a_1=0$"), (2, r"$a_2$"), (3, r"$a_3$")]:
        ax.text(2*np.cos(np.pi/2**n)-0.05, -0.17, s, fontsize=10)
    ax.text(0.15, 0.6, r"$a_n=2\cos\frac{\pi}{2^n}$", fontsize=13)
    ax.text(1.95, -0.17, "2", fontsize=10)
    axes_cross(ax, (-0.2, 2.4), (-0.3, 2.3))
    ax.set_aspect("equal")
    save(fig, "s02-q6-1.svg")

def s02_q4():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    k = [0, 1, 2, 3, 4, 5]; p = [44, 45, 20, 10, 0, 1]
    ax.bar(k, p, color="#6baed6", ec="#08519c")
    for kk, pp in zip(k, p): ax.text(kk, pp+1, f"{pp}/120", ha="center", fontsize=9)
    ax.set_xlabel("自分の品を受け取る人数 X"); ax.set_ylabel("場合の数 (全 120 通り)")
    ax.set_ylim(0, 55); ax.set_title("n=5 のときの X の分布 (期待値は 1)", fontsize=10)
    save(fig, "s02-q4-1.svg")

# ---------------- セット03 ----------------
def cube_frame(ax, s=1.0):
    V = [np.array(v, float)*s for v in [(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)]]
    vis = [(1,2),(2,3),(4,5),(5,6),(6,7),(7,4),(1,5),(2,6),(3,7)]
    hid = [(0,1),(3,0),(0,4)]   # この投影では原点が見えない頂点
    # 手前は x が大きい側
    for i, j in vis: seg3(ax, V[i], V[j])
    for i, j in hid: seg3(ax, V[i], V[j], ls="--", lw=0.9)
    return V
def s03_q2():
    fig, ax = plt.subplots(figsize=(5, 4.2))
    V = cube_frame(ax)
    A = np.array([0,0,0.]); B = np.array([1,0.5,1.]); M = (A+B)/2
    seg3(ax, A, B, ls="-.", c="#cb181d")
    for p, s, dx, dy in [(A, "A(0,0,0)", -0.35, -0.12), (B, "B(1,1/2,1)", 0.03, 0.04), (M, "M", 0.03, 0.02)]:
        P = pj(p); ax.plot(P[0], P[1], "o", color="#cb181d", ms=4); ax.text(P[0]+dx, P[1]+dy, s, fontsize=10)
    Pm = np.array([0.5, 0, 0.5]); seg3(ax, M, Pm, ls=":", c="#08519c")
    P = pj(Pm); ax.plot(P[0], P[1], "s", color="#08519c", ms=4); ax.text(P[0]-0.32, P[1]-0.12, "最小: 面 y=0 の中心", fontsize=9, color="#08519c")
    for v in [(0,1,0),(1,1,0),(0,1,1),(1,1,1)]:
        P = pj(v); ax.plot(P[0], P[1], "^", color="#238b45", ms=6)
    ax.text(0.8, 1.25, "▲ 最大を与える 4 頂点 (y=1)", fontsize=9, color="#238b45")
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "s03-q2-1.svg")

def s03_q3():
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    x = np.linspace(0, 3.2, 300)
    ax.plot(x, np.exp(x), "k", lw=1.4, label=r"$y=e^x$")
    ax.plot(x, 1+x+x**2/2+x**3/6, "#cb181d", lw=1.2, ls="--", label=r"$y=1+x+\frac{x^2}{2}+\frac{x^3}{6}$")
    ax.plot(x, x**3/6, "#2171b5", lw=1.0, ls=":", label=r"$y=\frac{x^3}{6}$")
    ax.legend(fontsize=9, frameon=False); ax.set_xlim(0, 3.2); ax.set_ylim(0, 25)
    ax.set_title("x>0 では e^x が 3 次までの多項式より上", fontsize=10)
    save(fig, "s03-q3-1.svg")

def s03_q4():
    fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.4))
    n = 6; ang = [np.pi/2 - 2*np.pi*k/(2*n) for k in range(2*n)]
    pts = np.array([[np.cos(a), np.sin(a)] for a in ang])
    for ax, tri, title in [(axs[0], [0, 4, 8], "鋭角(中心を内部に含む)"), (axs[1], [0, 6, 2], "直角(直径を含む)"), (axs[2], [0, 1, 4], "鈍角(半円の中)")]:
        th = np.linspace(0, 2*np.pi, 300); ax.plot(np.cos(th), np.sin(th), "k", lw=0.8)
        ax.plot(pts[:, 0], pts[:, 1], "o", color="gray", ms=4)
        ax.add_patch(Polygon(pts[tri], fc="#9ecae1", ec="#08519c", alpha=0.6))
        ax.plot([0], [0], "k+", ms=8)
        ax.set_title(title, fontsize=10); ax.set_aspect("equal"); ax.axis("off")
    axs[2].text(-1.0, -1.35, "最初の頂点から反時計回りに n-1 個以内", fontsize=8)
    fig.suptitle("2n=12 等分点の例", fontsize=10)
    save(fig, "s03-q4-1.svg")

def s03_q6():
    fig, ax = plt.subplots(figsize=(5.4, 4.6))
    x = np.linspace(-2.1, 2.1, 400)
    ax.fill_between(x, x**2, 4.6, color="#fdae6b", alpha=0.6, lw=0)
    ax.plot(x, x**2, "k", lw=1.4)
    ax.plot([0, 0], [0, 4.6], color="white", lw=2.5)
    ax.plot([0, 0], [0, 4.6], "--", color="gray", lw=1.0)
    ax.plot([0], [0], "o", mfc="white", mec="k", ms=6, zorder=5)
    ax.plot([0], [0.25], "o", color="k", ms=5, zorder=6)
    ax.text(0.08, 0.28, "F(0,1/4) は含む", fontsize=10)
    ax.text(0.08, -0.25, "原点は除く", fontsize=9)
    a = 1.2; b = -1/(4*a)
    ax.plot([a, b], [a*a, b*b], color="#08519c", lw=1.2)
    ax.plot([a, b], [a*a, b*b], "o", color="#08519c", ms=4)
    for t in [a, b]:
        xx = np.linspace(t-0.9, t+0.9, 10); ax.plot(xx, 2*t*(xx-t)+t*t, ":", color="#08519c", lw=0.9)
    ax.text(0.75, 0.02, "放物線上(原点以外)は含む\ny 軸上は F 以外除く", fontsize=9)
    axes_cross(ax, (-2.2, 2.3), (-0.5, 4.6))
    ax.set_aspect("equal")
    save(fig, "s03-q6-1.svg")

# ---------------- セット04 ----------------
def s04_q1():
    fig, ax = plt.subplots(figsize=(6, 3.4))
    x = np.linspace(0, 1.6, 300)
    ax.plot(x, np.sqrt(x), "k", lw=1.3); ax.plot(x, -np.sqrt(x), "k", lw=0.6, alpha=0.4)
    xl = np.linspace(-1, 1.6, 10); ax.plot(xl, (xl+1)/2, "#2171b5", lw=1.2)
    xx = np.linspace(-1, 1, 300)
    ax.fill_between(xx, np.where(xx > 0, np.sqrt(np.clip(xx, 0, None)), 0), (xx+1)/2, color="#fdae6b", alpha=0.7)
    ax.plot([1], [1], "ko", ms=4); ax.text(1.03, 1.03, "(1,1)", fontsize=10)
    ax.text(-1.05, -0.15, "-1", fontsize=10); ax.text(0.2, 0.75, "y=(x+1)/2", color="#2171b5", fontsize=10)
    ax.text(1.4, 0.95, r"$y=\sqrt{x}$", fontsize=11)
    ax.text(-0.6, -0.65, "x 軸のまわりに回転: 円錐(体積 2π/3) − 放物面の部分(π/2)", fontsize=9)
    axes_cross(ax, (-1.3, 1.8), (-0.8, 1.4))
    ax.set_aspect("equal")
    save(fig, "s04-q1-1.svg")

def s04_q2():
    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    def node(x, y, s): ax.text(x, y, s, ha="center", va="center", fontsize=10, bbox=dict(boxstyle="round", fc="white", ec="k"))
    node(0, 0, "コイン")
    node(2, 1, "袋A 赤3白2"); node(2, -1, "袋B 赤1白4")
    node(4.4, 1, "1個目 赤\n1/2·3/5=3/10"); node(4.4, -1, "1個目 赤\n1/2·1/5=1/10")
    node(6.8, 1, "2個目 赤\n3/10·2/4"); node(6.8, -1, "2個目 赤\n1/10·0/4")
    for (x1, y1, x2, y2, s) in [(0.45, 0.1, 1.3, 0.9, "1/2"), (0.45, -0.1, 1.3, -0.9, "1/2"), (2.75, 1, 3.65, 1, "3/5"), (2.75, -1, 3.65, -1, "1/5"), (5.2, 1, 6.1, 1, "2/4"), (5.2, -1, 6.1, -1, "0")]:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->"))
        ax.text((x1+x2)/2, (y1+y2)/2+0.15, s, fontsize=9, ha="center")
    ax.set_xlim(-0.6, 7.7); ax.set_ylim(-1.6, 1.6); ax.axis("off")
    save(fig, "s04-q2-1.svg")

def s04_q3():
    fig, ax = plt.subplots(figsize=(5.6, 4.0))
    y = np.linspace(0, 16, 300); ax.plot(np.sqrt(1+3*y*y), y, "k", lw=1.2)
    pts = [(1, 0), (2, 1), (7, 4), (26, 15)]
    for (X, Y) in pts: ax.plot(X, Y, "o", color="#cb181d", ms=5); ax.text(X+0.4, Y-0.6, f"({X},{Y})", fontsize=9)
    for (X2, Y2), (X1, Y1) in zip(pts[1:], pts[:-1]):
        ax.annotate("", xy=(X1+0.3, Y1+0.2), xytext=(X2-0.3, Y2-0.2), arrowprops=dict(arrowstyle="->", color="#08519c", connectionstyle="arc3,rad=0.25"))
    ax.text(13, 4.5, "(x,y) → (2x−3y, 2y−x)\n= ×(2−√3) で y が減る", fontsize=9, color="#08519c")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_title(r"$x^2-3y^2=1$ の格子点と降下", fontsize=10)
    ax.set_xlim(0, 30); ax.set_ylim(-1, 17)
    save(fig, "s04-q3-1.svg")

def s04_q4():
    # z 軸と P を含む平面での断面図
    fig, ax = plt.subplots(figsize=(5.6, 3.8))
    th = np.linspace(0, 2*np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), "k", lw=1.0)
    ax.plot([-1.4, 2.4], [0, 0], color="gray", lw=0.8); ax.text(2.0, 0.06, "xy 平面", fontsize=9)
    ax.plot([0, 0], [-1.2, 1.3], color="gray", lw=0.8); ax.text(0.04, 1.2, "z", fontsize=10)
    ax.plot([0], [1], "ko", ms=4); ax.text(-0.55, 1.07, "N(0,0,1)", fontsize=10)
    for ang, nm, col in [(25, "1", "#cb181d"), (-40, "2", "#2171b5")]:
        a = math.radians(ang); P = np.array([math.cos(a), math.sin(a)]); Q = np.array([P[0]/(1-P[1]), 0])
        far = Q if Q[0] > P[0] else P
        ax.plot([0, far[0]], [1, far[1]], color=col, lw=1.0)
        ax.plot(*P, "o", color=col, ms=4); ax.text(P[0]+0.05, P[1]+0.03, "P" + nm, fontsize=10, color=col)
        ax.plot(*Q, "s", color=col, ms=4); ax.text(Q[0]-0.05, Q[1]-0.18, "Q" + nm, fontsize=10, color=col)
    ax.text(-1.45, -1.55, "z>0 の点 (P1) の像は単位円の外, z<0 の点 (P2) の像は内側\nQ = (x/(1−z), y/(1−z)),  逆に P = (2X, 2Y, X²+Y²−1)/(X²+Y²+1)", fontsize=8.5)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.5, 2.5); ax.set_ylim(-1.7, 1.4)
    save(fig, "s04-q4-1.svg")
    # 像の円と z>0 の部分
    fig, ax = plt.subplots(figsize=(4.8, 4.6))
    th = np.linspace(0, 2*np.pi, 400)
    ax.plot(0.5+np.sqrt(0.5)*np.cos(th), 0.5+np.sqrt(0.5)*np.sin(th), color="gray", lw=1.0, ls="--")
    th2 = np.linspace(-np.pi/4, 3*np.pi/4, 200)
    ax.plot(0.5+np.sqrt(0.5)*np.cos(th2), 0.5+np.sqrt(0.5)*np.sin(th2), color="#cb181d", lw=2.2)
    ax.plot(np.cos(th), np.sin(th), color="#bdbdbd", lw=0.8); ax.text(-0.95, -0.85, "単位円 X²+Y²=1", fontsize=8, color="gray")
    for p in [(1, 0), (0, 1)]: ax.plot(*p, "o", mfc="white", mec="#cb181d", ms=6, zorder=5)
    ax.plot([0.5], [0.5], "k+", ms=8); ax.text(0.53, 0.42, "(1/2,1/2)", fontsize=9)
    ax.text(1.05, 1.15, "z>0 の部分の像\n(X+Y>1 の弧, 端点除く)", fontsize=9, color="#cb181d")
    ax.text(-0.45, -0.32, "C 全体の像: 円 (X−1/2)²+(Y−1/2)²=1/2", fontsize=9)
    axes_cross(ax, (-1.2, 1.9), (-1.1, 1.9), "X", "Y")
    ax.set_aspect("equal")
    save(fig, "s04-q4-2.svg")

def s04_q5():
    fig, ax = plt.subplots(figsize=(6, 4.6))
    r = 2+math.sqrt(3); A = r+1/r; B = r-1/r
    th = np.linspace(0, 2*np.pi, 400)
    ax.plot(A*np.cos(th), B*np.sin(th), "#cb181d", lw=1.2, label="r=2+√3 (境界)")
    r2 = 2.2; ax.plot((r2+1/r2)*np.cos(th), (r2-1/r2)*np.sin(th), "#2171b5", lw=1.0, ls="--", label="r=2.2 の例")
    ax.plot([2, -2], [0, 0], "ks", ms=5); ax.text(1.85, -0.5, "2", fontsize=10); ax.text(-2.2, -0.5, "-2", fontsize=10)
    ax.plot([2], [3], "ko", ms=5); ax.text(2.1, 3.05, "2+3i", fontsize=11)
    ax.plot([2, 2], [0, 3], ":", color="gray"); ax.plot([-2, 2], [0, 3], ":", color="gray")
    ax.text(2.05, 1.3, "3", fontsize=9, color="gray"); ax.text(-0.5, 1.7, "5", fontsize=9, color="gray")
    ax.text(-4.2, -4.4, "焦点 ±2 (r によらない), 長軸の長さ 2(r+1/r)", fontsize=9)
    axes_cross(ax, (-4.6, 4.8), (-4.6, 4.3), "実軸", "虚軸")
    ax.set_aspect("equal"); ax.legend(loc="upper left", fontsize=8, frameon=False)
    save(fig, "s04-q5-1.svg")

def s04_q6():
    fig, ax = plt.subplots(figsize=(5.6, 3.6))
    x = np.linspace(0, 1, 400)
    for n in [1, 2, 4, 8, 16]:
        ax.plot(x, x**n, lw=1.0, label=f"y=x^{n}")
    ax.plot(x, 1-x, "k", lw=1.4, label="y=1−x")
    for n in [1, 2, 4, 8, 16]:
        # 交点
        lo, hi = 0, 1
        for _ in range(60):
            m = (lo+hi)/2
            if m**n + m - 1 < 0: lo = m
            else: hi = m
        ax.plot([lo], [1-lo], "ko", ms=3)
    ax.set_title("a_n は y=x^n と y=1−x の交点の x 座標 (n とともに 1 へ)", fontsize=9)
    ax.legend(fontsize=8, frameon=False, loc="upper left"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    save(fig, "s04-q6-1.svg")

# ---------------- セット05 ----------------
def s05_q2():
    A = np.array([0, 0.]); B = np.array([5, 0.]); C = np.array([4, 4*math.sqrt(3)])
    I = np.array([3, math.sqrt(3)]); O = np.array([2.5, 11*math.sqrt(3)/6]); r = math.sqrt(3); R = 7/math.sqrt(3)
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.add_patch(Polygon([A, B, C], fill=False, lw=1.3))
    ax.add_patch(Circle(I, r, fill=False, ec="#2171b5", lw=1.1)); ax.add_patch(Circle(O, R, fill=False, ec="#cb181d", lw=1.1))
    for p, s, d in [(A, "A", (-0.4, -0.3)), (B, "B", (0.15, -0.3)), (C, "C", (0.1, 0.15)), (I, "I", (0.12, -0.35)), (O, "O", (0.12, 0.1))]:
        ax.plot(*p, "ko", ms=3); ax.text(p[0]+d[0], p[1]+d[1], s, fontsize=12)
    ax.plot(*zip(O, I), color="#238b45", lw=1.5); ax.text(2.0, 2.4, "OI=√21/3", fontsize=10, color="#238b45")
    ax.text(2.2, -0.45, "5", fontsize=10); ax.text(1.5, 3.6, "8", fontsize=10); ax.text(4.7, 3.3, "7", fontsize=10)
    ax.text(-1.3, 8.6, "A(0,0), B(5,0), C(4,4√3)\nr=√3, R=7√3/3", fontsize=9)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.2, 7.3); ax.set_ylim(-1.0, 9.5)
    save(fig, "s05-q2-1.svg")

def s05_q4():
    fig, ax = plt.subplots(figsize=(5.6, 4.6))
    P = np.array([1, 0, 0.]); Q = np.array([3, 1, 2.]); u = np.array([1, 0, -1.]); v = np.array([1, -2, 0.])
    for c, d, s, col in [(P, u, r"$\ell_1$", "#2171b5"), (Q, v, r"$\ell_2$", "#cb181d")]:
        seg3(ax, c-1.6*d, c+1.6*d, c=col, lw=1.4); E = pj(c+1.6*d); ax.text(E[0]+0.05, E[1], s, color=col, fontsize=12)
    seg3(ax, P, Q, ls="--", c="k")
    M = (P+Q)/2; Mp = pj(M)
    # 球面(見かけの円): 投影で半径はおおよそ 1.5 を縮尺 1 と見て描く
    ax.add_patch(Circle(Mp, 1.5*0.95, fill=False, ec="#238b45", lw=1.0, ls="-"))
    for p, s, d in [(P, "P(1,0,0)", (0.08, -0.2)), (Q, "Q(3,1,2)", (0.08, 0.05)), (M, "中心 (2,1/2,1)", (0.1, -0.05))]:
        pp = pj(p); ax.plot(*pp, "ko", ms=3.5); ax.text(pp[0]+d[0], pp[1]+d[1], s, fontsize=9)
    ax.text(-2.4, 3.3, r"PQ $\perp \ell_1$, PQ $\perp \ell_2$, PQ=3"+"\n半径 3/2 の球面が両直線に接する", fontsize=9)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "s05-q4-1.svg")

def s05_q5():
    fig, ax = plt.subplots(figsize=(7.4, 2.8))
    xs = [-1, 0, 1, 2, 3]
    for x in xs:
        ec = "k" if x in (-1, 3) else "#2171b5"
        ax.add_patch(Circle((x*1.6, 0), 0.3, fill=(x in (-1, 3)), fc="#fdd0a2" if x in (-1, 3) else "white", ec=ec, lw=1.2))
        ax.text(x*1.6, 0, str(x), ha="center", va="center", fontsize=12)
    for x in [0, 1, 2]:
        ax.add_patch(FancyArrowPatch((x*1.6, 0.3), ((x+1)*1.6, 0.3), connectionstyle="arc3,rad=-0.4", arrowstyle="-|>", mutation_scale=12, shrinkA=4, shrinkB=4))
        ax.text(x*1.6+0.8, 0.85, "p", ha="center", fontsize=11)
        ax.add_patch(FancyArrowPatch((x*1.6, -0.3), ((x-1)*1.6, -0.3), connectionstyle="arc3,rad=-0.4", arrowstyle="-|>", mutation_scale=12, shrinkA=4, shrinkB=4))
        ax.text(x*1.6-0.8, -0.95, "q", ha="center", fontsize=11)
    ax.text(-1.6, -1.6, "1 から 2 回で: 3 へ p² ／ −1 へ q² ／ 1 に戻る 2pq", fontsize=10)
    ax.set_xlim(-2.3, 5.5); ax.set_ylim(-1.9, 1.3); ax.set_aspect("equal"); ax.axis("off")
    save(fig, "s05-q5-1.svg")

def s05_q6():
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 3.3))
    ax = axs[0]
    t = np.linspace(0, np.pi, 400); xv = 0.6; al = math.asin(xv)
    ax.plot(t, np.sin(t), "k", lw=1.3); ax.axhline(xv, color="#2171b5", lw=1.1)
    ax.fill_between(t, np.sin(t), xv, where=np.sin(t) > xv, color="#fdae6b", alpha=0.7)
    ax.fill_between(t, np.sin(t), xv, where=np.sin(t) < xv, color="#9ecae1", alpha=0.7)
    ax.text(0.05, xv+0.04, "y=x", color="#2171b5", fontsize=10)
    ax.set_xticks([0, al, np.pi-al, np.pi]); ax.set_xticklabels(["0", "α", "π−α", "π"]); ax.set_yticks([0, xv, 1]); ax.set_yticklabels(["0", "x=sin α", "1"])
    ax.set_title("|sin t − x| の積分 = 色の付いた部分の面積", fontsize=10)
    ax = axs[1]
    a = np.linspace(0, np.pi/2, 300); F = 4*np.cos(a) + 4*a*np.sin(a) - np.pi*np.sin(a) - 2
    ax.plot(np.sin(a), F, "k", lw=1.3)
    ax.plot([1/math.sqrt(2)], [2*math.sqrt(2)-2], "ro", ms=4); ax.text(0.35, 1.0, "最小 2√2−2 (x=1/√2)", fontsize=9)
    ax.set_xlabel("x"); ax.set_ylabel("F(x)"); ax.set_xticks([0, 1/math.sqrt(2), 1]); ax.set_xticklabels(["0", "1/√2", "1"])
    ax.set_title("F(x) のグラフ (F(0)=2, F(1)=π−2)", fontsize=10)
    save(fig, "s05-q6-1.svg")

if __name__ == "__main__":
    for f in [s01_q2, s01_q4, s01_q5, s01_q6, s02_q1, s02_q3, s02_q4, s02_q5, s02_q6, s03_q2, s03_q3, s03_q4, s03_q6,
              s04_q1, s04_q2, s04_q3, s04_q4, s04_q5, s04_q6, s05_q2, s05_q4, s05_q5, s05_q6]:
        f()
    print("done")
