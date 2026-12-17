"""セット01〜05 の図。python3 make_figures_s01-05.py で SVG を出す(PNG 確認は --png)。"""
import sys, math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = ["IPAGothic", "WenQuanYi Zen Hei"]
plt.rcParams["mathtext.fontset"] = "cm"
plt.rcParams["svg.fonttype"] = "path"
JP = 'font-family="IPAGothic, WenQuanYi Zen Hei, sans-serif"'
IT = 'font-family="DejaVu Serif, serif" font-style="italic"'
import re
def _sub(s_, size):
    # "X_a" / "X_{ab}" を下付きの tspan にする(cairosvg 用に dy で上下させる)
    out = []; pos = 0; low = False
    for m_ in re.finditer(r"_\{([^}]*)\}|_(\S)", s_):
        piece = s_[pos:m_.start()]
        out.append(piece if not low else f'<tspan dy="-4">{piece if piece else " "}</tspan>')
        out.append(f'<tspan dy="4" font-size="{size*0.68:.0f}">{m_.group(1) or m_.group(2)}</tspan>')
        low = True; pos = m_.end()
    rest = s_[pos:]
    if rest: out.append(f'<tspan dy="-4">{rest}</tspan>' if low else rest)
    return "".join(out)

# ---------- SVG 部品 ----------
def line(x1, y1, x2, y2, w=1.5, dash=None, col="black"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{d}/>'
def arrow(x1, y1, x2, y2, w=1.5, col="black", head=8):
    ang = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head*math.cos(ang - 0.4), y2 - head*math.sin(ang - 0.4))
    p2 = (x2 - head*math.cos(ang + 0.4), y2 - head*math.sin(ang + 0.4))
    return (line(x1, y1, x2, y2, w, col=col) +
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')
def darrow(x1, y1, x2, y2, w=1.0):
    return arrow((x1+x2)/2, (y1+y2)/2, x2, y2, w, head=7) + arrow((x1+x2)/2, (y1+y2)/2, x1, y1, w, head=7)
def text(x, y, s, size=15, jp=False, anchor="start", it=None):
    fam = JP if jp else (IT if it is None or it else 'font-family="serif"')
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" {fam} text-anchor="{anchor}">{_sub(s, size)}</text>'
def rect(x, y, w, h, fill="white", sw=1.5, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="black" stroke-width="{sw}" {extra}/>'
def circle(x, y, r, fill="white", sw=1.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="black" stroke-width="{sw}"/>'
def poly(pts, fill="none", sw=1.5, closed=False):
    tag = "polygon" if closed else "polyline"
    return f'<{tag} fill="{fill}" stroke="black" stroke-width="{sw}" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>'
def spring(x1, y1, x2, y2, n=8, h=7):
    L = math.hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/L, (y2-y1)/L; px, py = -uy, ux
    pts = [(x1, y1), (x1 + ux*L*0.1, y1 + uy*L*0.1)]
    for i in range(1, 2*n):
        s = 0.1 + 0.8*i/(2*n); sg = h if i % 2 else -h
        pts.append((x1 + ux*L*s + px*sg, y1 + uy*L*s + py*sg))
    pts += [(x1 + ux*L*0.9, y1 + uy*L*0.9), (x2, y2)]
    return poly(pts)
def hatch_ground(x1, x2, y, down=True, step=10):
    s = line(x1, y, x2, y, 2)
    for x in np.arange(x1, x2, step):
        s += line(x, y, x - 8, y + (8 if down else -8), 0.8)
    return s
def hatch_wall(x, y1, y2, left=True, step=10):
    s = line(x, y1, x, y2, 2)
    for y in np.arange(y1, y2, step):
        s += line(x, y, x + (-8 if left else 8), y + 8, 0.8)
    return s
def resistor(x1, y, x2, n=6, h=6):
    seg = (x2 - x1)/(2*n); pts = [(x1, y)] + [(x1 + i*seg, y + (h if i % 2 else -h)) for i in range(1, 2*n)] + [(x2, y)]
    return poly(pts)
def resistor_v(x, y1, y2, n=6, h=6):
    seg = (y2 - y1)/(2*n); pts = [(x, y1)] + [(x + (h if i % 2 else -h), y1 + i*seg) for i in range(1, 2*n)] + [(x, y2)]
    return poly(pts)
def capacitor_h(x1, y, x2, gap=6, plate=18):
    m = (x1 + x2)/2
    return (line(x1, y, m - gap/2, y) + line(m - gap/2, y - plate/2, m - gap/2, y + plate/2, 2.5)
            + line(m + gap/2, y - plate/2, m + gap/2, y + plate/2, 2.5) + line(m + gap/2, y, x2, y))
def coil_h(x1, y, x2, n=5):
    r = (x2 - x1)/(2*n); d = f"M {x1:.1f} {y:.1f} " + " ".join(f"a {r:.1f} {r:.1f} 0 0 1 {2*r:.1f} 0" for _ in range(n))
    return f'<path d="{d}" fill="none" stroke="black" stroke-width="1.5"/>'
def battery_v(x, y1, y2):
    m = (y1 + y2)/2
    return line(x, y1, x, m - 4) + line(x - 12, m - 4, x + 12, m - 4) + line(x - 6, m + 4, x + 6, m + 4, 3) + line(x, m + 4, x, y2)
def ac_source_v(x, y1, y2, r=14):
    m = (y1 + y2)/2
    return (line(x, y1, x, m - r) + circle(x, m, r) + line(x, m + r, x, y2) +
            f'<path d="M {x-8} {m} q 4 -9 8 0 t 8 0" fill="none" stroke="black" stroke-width="1.3"/>')
def otimes(x, y, r=6):
    return circle(x, y, r, sw=1) + line(x-r*0.7, y-r*0.7, x+r*0.7, y+r*0.7, 1) + line(x-r*0.7, y+r*0.7, x+r*0.7, y-r*0.7, 1)
def odot(x, y, r=6):
    return circle(x, y, r, sw=1) + f'<circle cx="{x}" cy="{y}" r="1.8" fill="black"/>'
def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="100%" height="100%" fill="white"/>' + "".join(body) + '</svg>')
OUT = []
def save(name, content):
    open(name, "w").write(content); OUT.append(name)
def savefig(fig, name):
    fig.savefig(name, format="svg"); plt.close(fig); OUT.append(name)
def axes_clean(ax):
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")

# ================= s01 =================
def s01_q1_1():
    b = []
    b.append(hatch_ground(20, 480, 250))
    b.append(text(440, 244, "床(なめらか)", 13, True, "end"))
    # 台車
    b.append(rect(140, 170, 220, 60)); b.append(circle(175, 240, 10)); b.append(circle(325, 240, 10))
    b.append(text(250, 208, "台車", 14, True, "middle")); b.append(text(250, 226, "M", 15, anchor="middle"))
    # 支柱と腕
    b.append(rect(170, 60, 10, 110, fill="#ddd")); b.append(rect(170, 58, 120, 8, fill="#ddd"))
    px, py = 280, 66; L = 85; th = math.radians(28)
    bx, by = px - L*math.sin(th), py + L*math.cos(th)
    b.append(line(px, py, bx, by, 1.2)); b.append(circle(bx, by, 9, fill="#bbb"))
    b.append(line(px, py, px, py + 95, 1, "4,3"))
    b.append(f'<path d="M {px} {py+40} A 40 40 0 0 1 {px-40*math.sin(th):.1f} {py+40*math.cos(th):.1f}" fill="none" stroke="black" stroke-width="1"/>')
    b.append(text(px - 18, py + 52, "θ", 14, it=True))
    b.append(text(bx - 22, by + 4, "m", 15)); b.append(text((px+bx)/2 - 14, (py+by)/2, "ℓ", 15, True))
    b.append(text(px + 6, py + 6, "O", 13, it=False))
    b.append(arrow(30, 285, 120, 285)); b.append(text(124, 290, "x", 15)); b.append(text(30, 302, "右向きを正", 12, True))
    save("s01-q1-1.svg", svg(500, 310, b))

def s01_q1_xt(ans):
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    w = 1.0; t = np.linspace(0, 2*np.pi, 400)
    if ans:
        xc = -(1 - np.cos(t))/3; xb = -1/3 - 2/3*np.cos(t)
        ax.plot(t, xc, "k-", lw=2, label="台車")
        ax.plot(t, xb, "k--", lw=2, label="小球")
        ax.plot(t, -np.ones_like(t)/3, ":", color="gray", lw=1)
        ax.text(2*np.pi + 0.1, -1/3, "重心", fontsize=10, va="center")
        ax.text(np.pi, -0.80, "台車", fontsize=10, ha="center"); ax.text(np.pi, 0.40, "小球", fontsize=10, ha="center")
    for yv in [1/3, -1/3, -2/3, -1]:
        ax.axhline(yv, color="gray", lw=0.5, ls=":")
    for xv in [np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]:
        ax.axvline(xv, color="gray", lw=0.5, ls=":")
    ax.set_xlim(0, 2*np.pi + 0.8); ax.set_ylim(-1.2, 0.55)
    axes_clean(ax)
    ax.set_xticks([np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]); ax.set_xticklabels([r"$\frac{\pi}{2\omega}$", r"$\frac{\pi}{\omega}$", r"$\frac{3\pi}{2\omega}$", r"$\frac{2\pi}{\omega}$"])
    ax.set_yticks([1/3, -1/3, -2/3, -1]); ax.set_yticklabels([r"$\frac{\ell\theta_0}{3}$", r"$-\frac{\ell\theta_0}{3}$", r"$-\frac{2\ell\theta_0}{3}$", r"$-\ell\theta_0$"])
    ax.text(2*np.pi + 0.75, 0.04, "$t$", fontsize=13); ax.text(0.08, 0.5, "$x$", fontsize=13)
    fig.tight_layout(); savefig(fig, "s01-q1-ans-1.svg" if ans else "s01-q1-2.svg")

def s01_q2_1():
    b = []
    xL, xR = 150, 330
    b.append(line(xL, 40, xL, 330, 3)); b.append(line(xR, 40, xR, 330, 3))
    b.append(line(xL, 40, 210, 40)); b.append(line(270, 40, xR, 40))
    b.append(rect(210, 25, 60, 30)); b.append(text(240, 46, "X", 16, anchor="middle"))
    for gx in range(175, 320, 40):
        for gy in [75, 120, 230, 275, 320]:
            b.append(otimes(gx, gy))
        b.append(otimes(gx, 150))
    b.append(text(345, 120, "B", 16)); b.append(text(345, 140, "(紙面の表から裏)", 12, True))
    b.append(rect(xL - 6, 168, xR - xL + 12, 10, fill="#999"))
    b.append(text(xR + 12, 180, "導体棒(質量 m)", 13, True))
    b.append(darrow(xL, 205, xR, 205)); b.append(text(240, 222, "ℓ", 15, True, "middle"))
    b.append(arrow(80, 120, 80, 200)); b.append(text(58, 140, "y", 15)); b.append(text(20, 215, "下向きを正", 12, True))
    b.append(text(240, 360, "X : (1) 抵抗 R   (2) コンデンサー C   (3) コイル L", 13, True, "middle"))
    save("s01-q2-1.svg", svg(480, 375, b))

def s01_q2_vt(ans):
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    t = np.linspace(0, 2*np.pi, 400)
    if ans: ax.plot(t, np.sin(t), "k-", lw=2)
    for yv in [1, -1]: ax.axhline(yv, color="gray", lw=0.5, ls=":")
    for xv in [np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]: ax.axvline(xv, color="gray", lw=0.5, ls=":")
    ax.set_xlim(0, 2*np.pi + 0.8); ax.set_ylim(-1.35, 1.35); axes_clean(ax)
    ax.set_xticks([np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]); ax.set_xticklabels([r"$\frac{\pi}{2\omega}$", r"$\frac{\pi}{\omega}$", r"$\frac{3\pi}{2\omega}$", r"$\frac{2\pi}{\omega}$"])
    ax.set_yticks([1, -1]); ax.set_yticklabels([r"$v_1$", r"$-v_1$"])
    ax.text(2*np.pi + 0.75, 0.06, "$t$", fontsize=13); ax.text(0.08, 1.25, "$v$", fontsize=13)
    fig.tight_layout(); savefig(fig, "s01-q2-ans-1.svg" if ans else "s01-q2-2.svg")

def s01_q3_1():
    b = []
    # フラスコ(大きな容器)
    b.append(rect(100, 170, 220, 150, extra='rx="18"'))
    b.append(text(210, 255, "気体", 15, True, "middle")); b.append(text(152, 278, "体積 V_0(つり合い)", 13, True))
    b.append(rect(195, 40, 30, 131, fill="white")); b.append(line(196, 170, 224, 170, 3, col="white"))
    b.append(circle(210, 105, 14, fill="#aaa"))
    b.append(text(240, 100, "球(質量 m)", 13, True)); b.append(text(240, 60, "断面積 S の管", 13, True))
    b.append(text(240, 30, "大気圧 p_a", 13, True))
    b.append(line(160, 105, 190, 105, 1, "3,3")); b.append(arrow(150, 125, 150, 70)); b.append(text(130, 75, "x", 15))
    b.append(text(118, 120, "0", 13, it=False))
    save("s01-q3-1.svg", svg(420, 335, b))

# ================= s02 =================
def s02_q1_1():
    b = []
    def balls(cx, base, gap, labelv=None):
        s = circle(cx, base - 22, 22, fill="#ccc") + text(cx, base - 17, "A", 14, it=False, anchor="middle")
        s += circle(cx, base - 44 - gap - 12, 12, fill="white") + text(cx, base - 52 - gap, "B", 12, it=False, anchor="middle")
        return s
    b.append(hatch_ground(20, 560, 300))
    b.append(balls(90, 160, 0)); b.append(darrow(40, 160, 40, 300)); b.append(text(28, 235, "h", 15))
    b.append(text(90, 330, "(a) 静かに放す", 13, True, "middle"))
    b.append(balls(280, 300, 0)); b.append(arrow(320, 230, 320, 270)); b.append(text(326, 254, "v_0", 14))
    b.append(text(280, 330, "(b) A が床に達する", 13, True, "middle"))
    b.append(circle(470, 278, 22, fill="#ccc")); b.append(text(470, 283, "A", 14, it=False, anchor="middle"))
    b.append(circle(470, 230, 12)); b.append(text(470, 235, "B", 12, it=False, anchor="middle"))
    b.append(arrow(505, 290, 505, 255)); b.append(text(510, 275, "v_0", 14))
    b.append(arrow(505, 200, 505, 235)); b.append(text(510, 215, "v_0", 14))
    b.append(text(470, 330, "(c) A がはね返った直後", 13, True, "middle"))
    b.append(text(560, 30, "質量: A は M,B は m", 13, True, "end"))
    save("s02-q1-1.svg", svg(580, 345, b))

def s02_q2_1():
    b = []
    b.append(ac_source_v(50, 50, 230)); b.append(line(50, 50, 120, 50)); b.append(resistor(120, 50, 200))
    b.append(line(200, 50, 260, 50)); b.append(coil_h(260, 50, 340)); b.append(line(340, 50, 420, 50))
    b.append(line(420, 50, 420, 110)); b.append(capacitor_h(380, 140, 460).replace("", "") if False else "")
    # コンデンサーは縦向き
    m = 140; b.append(line(420, 110, 420, m - 3)); b.append(line(408, m - 3, 432, m - 3, 2.5)); b.append(line(408, m + 3, 432, m + 3, 2.5))
    b.append(line(420, m + 3, 420, 230)); b.append(line(420, 230, 50, 230))
    b.append(text(160, 36, "R", 15, anchor="middle")); b.append(text(300, 36, "L", 15, anchor="middle")); b.append(text(440, 146, "C", 15))
    b.append(text(14, 145, "V(t)", 14)); b.append(arrow(90, 62, 120, 62, 1.2)); b.append(text(92, 80, "I", 14))
    b.append(text(240, 262, "V(t) = V_0 sin ωt", 14, anchor="middle"))
    save("s02-q2-1.svg", svg(480, 275, b))

def s02_q2_2():
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.9), gridspec_kw={"width_ratios": [1, 1.6]})
    ax = axs[0]; th = np.radians(50)
    c = plt.Circle((0, 0), 1, fill=False, ls=":", color="gray"); ax.add_patch(c)
    ax.annotate("", xy=(np.cos(th), np.sin(th)), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=1.8, color="k"))
    ax.plot([np.cos(th), 0], [np.sin(th), np.sin(th)], "k--", lw=0.8)
    ax.text(0.2, 0.08, r"$\omega t$", fontsize=11); ax.text(np.cos(th)+0.03, np.sin(th)+0.05, r"$A$", fontsize=12)
    ax.annotate("", xy=(1.35, 0), xytext=(-1.3, 0), arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("", xy=(0, 1.35), xytext=(0, -1.3), arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.text(-0.55, np.sin(th), r"$A\sin\omega t$", fontsize=10, ha="right", va="center")
    ax.text(1.1, 1.15, "反時計回りに\n角速度 ω で回転", fontsize=8)
    ax.set_aspect("equal"); ax.set_xlim(-1.6, 1.8); ax.set_ylim(-1.4, 1.5); ax.axis("off")
    ax.set_title("(a) 回転ベクトル", fontsize=10)
    ax = axs[1]; t = np.linspace(0, 4*np.pi, 400)
    ax.plot(t, np.sin(t), "k-", lw=1.5); ax.plot(t, 0.7*np.sin(t + np.pi/2), "k--", lw=1.2)
    ax.text(4*np.pi + 0.2, 0, r"$\omega t$", fontsize=11, va="center")
    ax.text(0.5, 1.05, "実線: sin ωt,  破線: 位相が π/2 進んだ量", fontsize=8)
    axes_clean(ax); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(-1.2, 1.3)
    ax.set_title("(b) y 成分(射影)の時間変化", fontsize=10)
    fig.tight_layout(); savefig(fig, "s02-q2-2.svg")

def s02_q2_3():
    R, f0, df = 100.0, 1000.0, 50.0
    L = R/(2*np.pi*df); C = 1/((2*np.pi*f0)**2*L)
    f = np.linspace(850, 1150, 800); w = 2*np.pi*f
    I = 5.0/np.sqrt(R**2 + (w*L - 1/(w*C))**2)*1e3
    f1 = (-df + np.sqrt(df**2 + 4*f0**2))/2; f2 = f1 + df
    fig, ax = plt.subplots(figsize=(5.4, 3.2))
    ax.plot(f, I, "k-", lw=1.8)
    ax.axhline(50/np.sqrt(2), color="k", ls="--", lw=0.8); ax.axhline(50, color="gray", ls=":", lw=0.8)
    for fv in [f1, f2, f0]: ax.axvline(fv, color="gray", ls=":", lw=0.8)
    ax.text(860, 50/np.sqrt(2) + 1.2, "最大値の $1/\\sqrt{2}$ 倍", fontsize=9)
    ax.set_xticks([900, f1, f0, f2, 1100]); ax.set_xticklabels(["900", "975", "1000", "1025", "1100"], fontsize=9)
    ax.set_yticks([0, 10, 20, 30, 40, 50]); ax.set_ylim(0, 56); ax.set_xlim(850, 1150)
    ax.set_xlabel("振動数 f [Hz]"); ax.set_ylabel("電流の振幅 $I_0$ [mA]")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    fig.tight_layout(); savefig(fig, "s02-q2-3.svg")

def s02_q2_phasor(ans):
    fig, ax = plt.subplots(figsize=(3.8, 4.2))
    for g in range(-3, 4):
        ax.axhline(g, color="gray", lw=0.4, ls=":"); ax.axvline(g, color="gray", lw=0.4, ls=":")
    ax.annotate("", xy=(3.4, 0), xytext=(-3.3, 0), arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("", xy=(0, 3.4), xytext=(0, -3.3), arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.text(3.0, -0.4, "電流 $I$ の\n回転ベクトルの向き", fontsize=7, ha="center")
    ax.text(1.0, -3.3, "1 目盛り = $RI_0$", fontsize=8)
    if ans:
        kw = dict(arrowstyle="-|>", lw=1.8, color="k")
        ax.annotate("", xy=(1, 0), xytext=(0, 0), arrowprops=kw); ax.text(0.4, 0.15, "$V_R$", fontsize=11)
        ax.annotate("", xy=(0, 2), xytext=(0, 0), arrowprops=kw); ax.text(0.1, 1.6, "$V_L$", fontsize=11)
        ax.annotate("", xy=(0, -3), xytext=(0, 0), arrowprops=kw); ax.text(0.1, -2.6, "$V_C$", fontsize=11)
        ax.annotate("", xy=(1, -1), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=2.6, color="k")); ax.text(1.05, -1.25, "$V$", fontsize=12)
        ax.plot([1, 1], [0, -1], "k--", lw=0.8)
        ax.text(0.55, -0.35, r"$45^\circ$", fontsize=9)
        ax.text(-3.2, 2.8, "$|V|=\\sqrt{2}RI_0$\n電圧は電流より\n位相が $\\pi/4$ 遅れる", fontsize=8, va="top")
    ax.set_aspect("equal"); ax.set_xlim(-3.4, 3.6); ax.set_ylim(-3.5, 3.5); ax.axis("off")
    fig.tight_layout(); savefig(fig, "s02-q2-ans-1.svg" if ans else "s02-q2-4.svg")

def s02_q3_1():
    b = []
    b.append(rect(30, 110, 40, 50, fill="#ddd")); b.append(text(50, 140, "S", 14, it=False, anchor="middle"))
    b.append(text(50, 100, "音源", 12, True, "middle"))
    b.append(circle(50, 195, 10)); b.append(line(50, 205, 50, 222)); b.append(text(50, 240, "マイク", 12, True, "middle"))
    b.append(hatch_wall(560, 70, 230, left=False))
    b.append(rect(395, 80, 10, 140, fill="#888"))
    b.append(text(400, 70, "反射板(質量 M)", 12, True, "middle"))
    b.append(spring(405, 150, 560, 150, n=9))
    b.append(text(480, 135, "k", 15))
    b.append(line(400, 222, 400, 262, 1, "3,3")); b.append(line(50, 250, 50, 262, 1, "3,3"))
    b.append(darrow(50, 258, 400, 258)); b.append(text(225, 275, "L(板のつり合いの位置まで)", 12, True, "middle"))
    b.append(arrow(400, 290, 470, 290)); b.append(text(475, 295, "x", 15)); b.append(text(400, 312, "0", 13, it=False, anchor="middle"))
    b.append(text(120, 135, "〜〜〜〜〜▶", 14, True))
    b.append(text(120, 175, "◀〜〜〜〜〜", 14, True)); b.append(text(150, 195, "反射音", 12, True))
    b.append(text(140, 120, "振動数 f_0", 12, True))
    save("s02-q3-1.svg", svg(600, 320, b))

def s02_q3_ft(ans):
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    t = np.linspace(0, 2*np.pi, 400)
    if ans: ax.plot(t, 850 - 5*np.cos(t), "k-", lw=2)
    for yv in [845, 850, 855]: ax.axhline(yv, color="gray", lw=0.5, ls=":")
    for xv in [np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]: ax.axvline(xv, color="gray", lw=0.5, ls=":")
    ax.set_xlim(0, 2*np.pi + 0.6); ax.set_ylim(842, 858)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]); ax.set_xticklabels(["0", r"$\frac{T}{4}$", r"$\frac{T}{2}$", r"$\frac{3T}{4}$", r"$T$"])
    ax.set_yticks([845, 850, 855]); ax.set_xlabel("$t$"); ax.set_ylabel("受ける反射音の振動数 [Hz]", fontsize=9)
    fig.tight_layout(); savefig(fig, "s02-q3-ans-1.svg" if ans else "s02-q3-2.svg")

# ================= s03 =================
def s03_q1_1():
    b = []
    b.append(hatch_ground(20, 520, 230)); b.append(text(510, 250, "床(板との動摩擦係数 μ')", 12, True, "end"))
    b.append(rect(120, 200, 300, 30, fill="#ddd")); b.append(text(270, 220, "板 M", 14, True, "middle"))
    b.append(rect(150, 160, 50, 40)); b.append(text(175, 186, "m", 15, anchor="middle"))
    b.append(text(150, 150, "物体(板との静止摩擦係数 μ_0,動摩擦係数 μ)", 12, True))
    b.append(arrow(420, 215, 490, 215, 2.5)); b.append(text(470, 205, "F", 16))
    b.append(arrow(40, 280, 120, 280)); b.append(text(124, 285, "x", 15))
    save("s03-q1-1.svg", svg(540, 300, b))

def s03_q1_vt(ans):
    fig, ax = plt.subplots(figsize=(5.4, 3.2))
    if ans:
        ax.plot([0, 1, 1.4, 7], [0, 2, 1.4, 0], "k-", lw=2, label="板")
        ax.plot([0, 1.4], [0, 1.4], "k--", lw=2, label="物体")
        ax.legend(frameon=False, fontsize=9)
        ax.annotate("", xy=(1.4, 1.4), xytext=(2.1, 1.75), arrowprops=dict(arrowstyle="->", lw=0.7))
        ax.text(2.15, 1.75, r"$t=1.4T_0$ で一体", fontsize=9)
    ax.set_xticks(range(0, 8)); ax.set_xticklabels([str(i) if i else "0" for i in range(8)])
    ax.set_yticks(np.arange(0, 2.2, 0.2)); ax.set_yticklabels([f"{v:.1f}" if i % 2 == 0 else "" for i, v in enumerate(np.arange(0, 2.2, 0.2))])
    ax.grid(True, ls=":", lw=0.5, color="gray"); ax.set_xlim(0, 7.5); ax.set_ylim(0, 2.2)
    ax.set_xlabel(r"$t\ /\ T_0$"); ax.set_ylabel(r"$v\ /\ (\mu g T_0)$")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    fig.tight_layout(); savefig(fig, "s03-q1-ans-1.svg" if ans else "s03-q1-2.svg")

def s03_q2_1():
    b = []
    # 直方体(等角図): x 右, y 奥(右上), z 上
    ox, oy = 120, 230; X = (260, 0); Y = (90, -60); Z = (0, -70)
    P = lambda a, bb, c: (ox + a*X[0] + bb*Y[0] + c*Z[0], oy + a*X[1] + bb*Y[1] + c*Z[1])
    face = lambda pts, fill: poly([P(*p) for p in pts], fill=fill, closed=True)
    b.append(face([(0,0,0),(1,0,0),(1,0,1),(0,0,1)], "#eee"))   # 手前(y=0) = Q 面
    b.append(face([(0,0,1),(1,0,1),(1,1,1),(0,1,1)], "#f7f7f7"))  # 上面
    b.append(face([(1,0,0),(1,1,0),(1,1,1),(1,0,1)], "#ddd"))   # 右側面
    b.append(text(*P(0.45, 0, 0.45), "Q 面", 13, True))
    q = P(0.5, 1, 0.5); b.append(text(q[0] + 10, q[1] - 48, "P 面(奥, y = w)", 12, True))
    b.append(line(*P(0.5, 1, 0.75), q[0] + 20, q[1] - 45, 0.8, "3,2"))
    # 電流
    a1 = P(-0.25, 0.5, 0.5); a2 = P(0, 0.5, 0.5); b.append(arrow(a1[0] - 20, a1[1], a2[0], a2[1], 2.5)); b.append(text(a1[0] - 30, a1[1] - 8, "I", 16))
    a3 = P(1, 0.5, 0.5); b.append(arrow(a3[0], a3[1], a3[0] + 60, a3[1], 2.5))
    # B
    bz = P(0.85, 0.5, 1); b.append(arrow(bz[0], bz[1] - 5, bz[0], bz[1] - 70, 2)); b.append(text(bz[0] + 6, bz[1] - 60, "B", 16))
    # 寸法
    d0 = P(0, 0, 0); d1 = P(0, 0, 1); b.append(darrow(d0[0] - 15, d0[1], d1[0] - 15, d1[1])); b.append(text(d0[0] - 32, (d0[1]+d1[1])/2 + 5, "d", 15))
    w0 = P(1, 0, 0); w1 = P(1, 1, 0); b.append(darrow(w0[0] + 12, w0[1] + 8, w1[0] + 12, w1[1] + 8)); b.append(text((w0[0]+w1[0])/2 + 22, (w0[1]+w1[1])/2 + 16, "w", 15))
    # 座標軸
    o = (40, 300); b.append(arrow(o[0], o[1], o[0] + 50, o[1])); b.append(text(o[0] + 54, o[1] + 5, "x", 14))
    b.append(arrow(o[0], o[1], o[0] + 30, o[1] - 20)); b.append(text(o[0] + 33, o[1] - 22, "y", 14))
    b.append(arrow(o[0], o[1], o[0], o[1] - 45)); b.append(text(o[0] - 12, o[1] - 42, "z", 14))
    # 電圧計
    b.append(text(150, 300, "P 面と Q 面の間の電位差 V_H = V_P − V_Q を測る", 12, True))
    save("s03-q2-1.svg", svg(560, 320, b))

def s03_q2_2():
    Bd = np.array([0.10, 0.20, 0.30, 0.40, 0.50]); VH = np.array([2.48, 5.06, 7.43, 10.05, 12.47])
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    ax.plot(Bd, VH, "ko", ms=5)
    ax.set_xlim(0, 0.55); ax.set_ylim(0, 14); ax.grid(True, ls=":", lw=0.5)
    ax.set_xlabel("磁束密度 B [T]"); ax.set_ylabel("$V_H$ [mV]")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    fig.tight_layout(); savefig(fig, "s03-q2-2.svg")

def s03_q3_1():
    b = []
    b.append(rect(160, 40, 120, 220, fill="#e6e6e6")); b.append(rect(280, 40, 60, 220, fill="#bbb"))
    b.append(text(220, 150, "層 1", 14, True, "middle")); b.append(text(220, 172, "κ_1", 15, anchor="middle"))
    b.append(text(310, 150, "層 2", 14, True, "middle")); b.append(text(310, 172, "κ_2", 15, anchor="middle"))
    b.append(darrow(160, 280, 280, 280)); b.append(text(220, 298, "L_1", 15, anchor="middle"))
    b.append(darrow(280, 280, 340, 280)); b.append(text(310, 298, "L_2", 15, anchor="middle"))
    b.append(text(80, 140, "室内", 14, True, "middle")); b.append(text(52, 162, "温度 T_H", 13, True))
    b.append(text(410, 140, "屋外", 14, True, "middle")); b.append(text(382, 162, "温度 T_C", 13, True))
    b.append(arrow(110, 210, 150, 210, 2.5)); b.append(arrow(350, 210, 390, 210, 2.5)); b.append(text(360, 230, "Φ", 15))
    b.append(arrow(160, 320, 380, 320)); b.append(text(384, 325, "x", 15)); b.append(text(160, 338, "0", 13, it=False, anchor="middle"))
    b.append(text(250, 25, "壁の面積 S(厚さに比べて十分広い)", 12, True, "middle"))
    save("s03-q3-1.svg", svg(480, 345, b))

def s03_q3_Tx(ans):
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    if ans:
        ax.plot([0, 2], [20, 10], "k-", lw=2); ax.plot([2, 3], [10, -10], "k-", lw=2)
        ax.plot([-0.6, 0], [20, 20], "k-", lw=1); ax.plot([3, 3.6], [-10, -10], "k-", lw=1)
        ax.plot(2, 10, "ko", ms=4); ax.text(2.05, 11.5, "10 ℃", fontsize=9)
    ax.axvspan(0, 2, color="0.92"); ax.axvspan(2, 3, color="0.8")
    ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "", r"$L_1=2L_2$", r"$L_1+L_2$"], fontsize=9)
    ax.set_yticks(range(-10, 25, 5)); ax.grid(True, axis="y", ls=":", lw=0.5)
    ax.set_xlim(-0.6, 3.6); ax.set_ylim(-12, 24); ax.axhline(0, color="k", lw=0.6)
    ax.set_xlabel("$x$"); ax.set_ylabel("温度 [℃]")
    ax.text(1.0, -8, "層 1", ha="center", fontsize=9); ax.text(2.5, 21, "層 2", ha="center", fontsize=9)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    fig.tight_layout(); savefig(fig, "s03-q3-ans-1.svg" if ans else "s03-q3-2.svg")

def s03_q3_3():
    b = []
    # 熱回路: T_H —R1—R2— T_C と並列 R_w, 容量 C
    b.append(text(30, 75, "T_H", 15)); b.append(line(70, 70, 110, 70)); b.append(resistor(110, 70, 190))
    b.append(line(190, 70, 230, 70)); b.append(resistor(230, 70, 310)); b.append(line(310, 70, 360, 70))
    b.append(text(368, 75, "T_C", 15)); b.append(text(150, 55, "R_1", 14, anchor="middle")); b.append(text(270, 55, "R_2", 14, anchor="middle"))
    b.append(line(90, 70, 90, 140)); b.append(line(90, 140, 160, 140)); b.append(resistor(160, 140, 260)); b.append(line(260, 140, 340, 140)); b.append(line(340, 140, 340, 70))
    b.append(text(186, 125, "R_w(窓)", 13, True))
    b.append(text(200, 180, "温度 ↔ 電位,熱流 Φ ↔ 電流,熱抵抗 ↔ 電気抵抗", 12, True, "middle"))
    save("s03-q3-3.svg", svg(420, 195, b))

# ================= s04 =================
def s04_q1_1():
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    t = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), "k-", lw=1.2); ax.plot(4*np.cos(t), 4*np.sin(t), "k-", lw=1.2)
    a = 2.5; e = 0.6; b_ = a*np.sqrt(1 - e**2)
    tt = np.linspace(0, np.pi, 300); x = -a*e + a*np.cos(tt); y = b_*np.sin(tt)
    ax.plot(x, y, "k--", lw=1.5)
    ax.plot(0, 0, "o", color="0.4", ms=12); ax.text(0.15, -0.45, "地球 O", fontsize=9)
    ax.plot(1, 0, "ko", ms=4); ax.text(1.08, -0.35, "P", fontsize=11)
    ax.plot(-4, 0, "ko", ms=4); ax.text(-4.45, -0.35, "A", fontsize=11)
    ax.annotate("", xy=(0, 1), xytext=(0, 0), arrowprops=dict(arrowstyle="<->", lw=0.8)); ax.text(0.05, 0.45, "$r_1$", fontsize=11)
    ax.annotate("", xy=(2.83, -2.83), xytext=(0, 0), arrowprops=dict(arrowstyle="<->", lw=0.8)); ax.text(1.6, -1.3, "$r_2$", fontsize=11)
    ax.annotate("", xy=(1.0, 0.6), xytext=(1.0, 0.0), arrowprops=dict(arrowstyle="-|>", lw=1.5)); ax.text(1.05, 0.5, "$v_P$", fontsize=10)
    ax.text(-2.6, 2.4, "楕円軌道(破線)", fontsize=9); ax.text(2.4, 3.4, "円軌道 2", fontsize=9); ax.text(0.5, 0.95, "円軌道 1", fontsize=8)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-4.6, 4.6); ax.set_ylim(-4.3, 4.3)
    fig.tight_layout(); savefig(fig, "s04-q1-1.svg")

def s04_q2_1():
    b = []
    b.append(rect(140, 90, 260, 8, fill="#555")); b.append(rect(140, 182, 260, 8, fill="#555"))
    b.append(rect(140, 98, 110, 84, fill="#cfcfcf")); b.append(rect(250, 98, 110, 84, fill="#cfcfcf", extra='stroke-dasharray="4,3"'))
    b.append(text(200, 145, "誘電体", 13, True, "middle")); b.append(text(200, 165, "ε_r", 14, anchor="middle"))
    b.append(darrow(140, 75, 250, 75)); b.append(text(195, 68, "x", 15, anchor="middle"))
    b.append(darrow(140, 215, 400, 215)); b.append(text(270, 232, "a", 15, anchor="middle"))
    b.append(darrow(420, 98, 420, 182)); b.append(text(428, 145, "d", 15))
    b.append(arrow(30, 140, 110, 140, 2)); b.append(text(40, 130, "差し込む", 12, True))
    b.append(line(270, 90, 270, 40)); b.append(line(270, 190, 270, 270)); b.append(line(270, 40, 480, 40)); b.append(line(270, 270, 480, 270))
    b.append(battery_v(480, 40, 270)); b.append(text(492, 160, "V", 15))
    b.append(text(250, 300, "極板は一辺 a の正方形(上から見た幅も a),誘電体の厚さ d・幅 a・長さ a", 12, True, "middle"))
    save("s04-q2-1.svg", svg(540, 315, b))

def s04_q3_1():
    b = []
    G = (250, 140)
    b.append(f'<ellipse cx="{G[0]}" cy="{G[1]}" rx="170" ry="60" fill="none" stroke="gray" stroke-dasharray="4,3"/>')
    b.append(f'<ellipse cx="{G[0]}" cy="{G[1]}" rx="40" ry="14" fill="none" stroke="gray" stroke-dasharray="4,3"/>')
    b.append(circle(G[0] - 40, G[1], 14, fill="#999")); b.append(text(G[0] - 40, G[1] + 5, "+", 15, it=False, anchor="middle"))
    b.append(circle(G[0] + 170, G[1], 6, fill="white")); b.append(text(G[0] + 182, G[1] - 8, "電子 m", 13, True))
    b.append(text(G[0] - 62, G[1] - 22, "原子核 M", 13, True, "middle"))
    b.append(f'<circle cx="{G[0]}" cy="{G[1]}" r="3" fill="black"/>'); b.append(text(G[0] + 2, G[1] + 18, "G", 13, it=False))
    b.append(line(G[0] - 40, G[1] + 35, G[0] - 40, G[1] + 75, 0.8, "3,2")); b.append(line(G[0] + 170, G[1] + 10, G[0] + 170, G[1] + 75, 0.8, "3,2"))
    b.append(line(G[0], G[1] + 5, G[0], G[1] + 75, 0.8, "3,2"))
    b.append(darrow(G[0] - 40, G[1] + 70, G[0], G[1] + 70)); b.append(text(G[0] - 20, G[1] + 90, "r_N", 13, anchor="middle"))
    b.append(darrow(G[0], G[1] + 70, G[0] + 170, G[1] + 70)); b.append(text(G[0] + 85, G[1] + 90, "r_e", 13, anchor="middle"))
    b.append(text(250, 30, "2 つの粒子は,距離 r を保ち,重心 G のまわりを同じ角速度 ω で回る", 12, True, "middle"))
    save("s04-q3-1.svg", svg(500, 250, b))

def s04_q3_lv(ans):
    fig, ax = plt.subplots(figsize=(4.6, 4.0))
    for y in np.arange(-14, 1, 1): ax.axhline(y, color="gray", lw=0.3, ls=":")
    ax.set_xlim(0, 4); ax.set_ylim(-14.5, 1.5)
    ax.set_xticks([1, 3]); ax.set_xticklabels(["水素原子\n(原子核固定)", "ポジトロニウム"], fontsize=9)
    ax.set_yticks(range(-14, 1, 2)); ax.set_ylabel("エネルギー [eV]")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    if ans:
        for n in [1, 2, 3]:
            EH = -13.6/n**2; EP = EH/2
            ax.plot([0.4, 1.6], [EH, EH], "k-", lw=1.8); ax.plot([2.4, 3.6], [EP, EP], "k-", lw=1.8)
            ax.text(1.65, EH, f"n={n}: {EH:.2f}", fontsize=7, va="center"); ax.text(3.62, EP, f"{EP:.2f}", fontsize=7, va="center")
        ax.plot([0.4, 1.6], [0, 0], "k--", lw=1); ax.plot([2.4, 3.6], [0, 0], "k--", lw=1)
        ax.text(1.65, 0.3, "n=∞: 0", fontsize=7); ax.text(3.62, 0.3, "0", fontsize=7)
    fig.tight_layout(); savefig(fig, "s04-q3-ans-1.svg" if ans else "s04-q3-2.svg")

# ================= s05 =================
def s05_q1_1():
    b = []
    b.append(hatch_ground(20, 420, 335)); b.append(hatch_wall(380, 30, 335, left=False))
    Ax, Ay = 160, 335; th = math.atan2(4, 3); L = 275
    Bx, By = Ax + L*math.cos(th), Ay - L*math.sin(th)
    Bx = 380; By = Ay - (380 - Ax)*4/3
    b.append(line(Ax, Ay, Bx, By, 5, col="#777"))
    b.append(text(Ax - 18, Ay - 6, "A", 14, it=False)); b.append(text(Bx - 22, By - 4, "B", 14, it=False))
    b.append(f'<path d="M {Ax+40} {Ay} A 40 40 0 0 0 {Ax+40*math.cos(th):.1f} {Ay-40*math.sin(th):.1f}" fill="none" stroke="black"/>'); b.append(text(Ax + 46, Ay - 14, "θ", 14))
    sx, sy = Ax + 0.4*(Bx - Ax), Ay + 0.4*(By - Ay)
    b.append(circle(sx - 4, sy - 40, 8)); b.append(line(sx - 4, sy - 32, sx - 4, sy - 10, 2)); b.append(line(sx - 4, sy - 10, sx, sy, 2)); b.append(line(sx - 4, sy - 10, sx - 12, sy + 2, 2))
    b.append(text(sx - 40, sy - 40, "人 m", 13, True))
    b.append(text(230, 378, "はしご: 長さ ℓ,質量 M(一様)。壁はなめらか,床との静止摩擦係数 μ", 12, True, "middle"))
    b.append(text(sx + 8, sy + 22, "AP = s", 12))
    save("s05-q1-1.svg", svg(460, 392, b))

def s05_q1_2():
    b = []
    b.append(hatch_ground(20, 480, 300))
    th = math.radians(30); Ax, Ay = 80, 300; L = 380
    Bx, By = Ax + L*math.cos(th), Ay - L*math.sin(th)
    c = L/2; Cx, Cy = Ax + c*math.cos(th), Ay - c*math.sin(th)
    b.append(rect(Cx, Cy, 50, Ay - Cy, fill="#ddd")); b.append(text(Cx + 25, Cy + 50, "塀", 13, True, "middle"))
    b.append(line(Ax, Ay, Bx, By, 5, col="#777"))
    b.append(rect(Ax - 18, Ay - 14, 10, 14, fill="#444")); b.append(text(Ax - 40, Ay - 22, "止め具", 11, True))
    b.append(text(Ax + 2, Ay - 8, "A", 14, it=False)); b.append(text(Cx - 6, Cy - 10, "C", 14, it=False)); b.append(text(Bx + 4, By, "B", 14, it=False))
    b.append(f'<path d="M {Ax+45} {Ay} A 45 45 0 0 0 {Ax+45*math.cos(th):.1f} {Ay-45*math.sin(th):.1f}" fill="none" stroke="black"/>'); b.append(text(Ax + 52, Ay - 8, "θ", 14))
    b.append(text(260, 335, "AC = c,塀の角 C はなめらか(はしごが受ける力ははしごに垂直)", 12, True, "middle"))
    save("s05-q1-2.svg", svg(500, 345, b))

def s05_q1_reg(ans):
    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    mu = np.linspace(0, 0.8, 200)
    if ans:
        s = np.clip(8*mu/3 - 0.5, 0, 1)
        ax.fill_between(mu, 0, s, where=mu >= 3/16, color="0.75")
        ax.plot(mu[mu >= 3/16], s[mu >= 3/16], "k-", lw=2)
        ax.text(0.5, 0.35, "すべらない", fontsize=10); ax.text(0.15, 0.75, "すべる", fontsize=10)
    ax.set_xticks([0, 3/16, 3/8, 9/16, 0.75]); ax.set_xticklabels(["0", "3/16", "3/8", "9/16", "3/4"], fontsize=9)
    ax.set_yticks([0, 0.5, 1]); ax.set_yticklabels(["0", "1/2", "1"])
    ax.grid(True, ls=":", lw=0.5); ax.set_xlim(0, 0.8); ax.set_ylim(0, 1.1)
    ax.set_xlabel(r"$\mu$"); ax.set_ylabel(r"$s/\ell$")
    for s_ in ["top", "right"]: ax.spines[s_].set_visible(False)
    fig.tight_layout(); savefig(fig, "s05-q1-ans-1.svg" if ans else "s05-q1-3.svg")

def bulbI(V):
    p = np.log(0.50/0.30)/np.log(10/4); return 0.50*(np.asarray(V)/10)**p
def s05_q2_iv(ans):
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    V = np.linspace(0, 12, 400); ax.plot(V, bulbI(V), "k-", lw=2)
    ax.set_xticks(range(0, 13)); ax.set_yticks(np.arange(0, 0.65, 0.05))
    ax.set_yticklabels([f"{v:.1f}" if abs(v*10 - round(v*10)) < 1e-6 else "" for v in np.arange(0, 0.65, 0.05)])
    ax.grid(True, ls=":", lw=0.5); ax.set_xlim(0, 12); ax.set_ylim(0, 0.6)
    ax.set_xlabel("電球の両端の電圧 V [V]"); ax.set_ylabel("電球を流れる電流 I [A]")
    if ans:
        ax.plot([0, 10], [0.5, 0], "k--", lw=1.5); ax.plot(4, 0.30, "ko", ms=6)
        ax.text(4.2, 0.315, "動作点 (4.0 V, 0.30 A)", fontsize=9)
        ax.text(7.2, 0.17, r"$I=\frac{10-V}{20}$", fontsize=11)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    fig.tight_layout(); savefig(fig, "s05-q2-ans-1.svg" if ans else "s05-q2-1.svg")

def bulb_sym(x, y, r=12):
    return circle(x, y, r) + line(x - r*0.7, y - r*0.7, x + r*0.7, y + r*0.7, 1) + line(x - r*0.7, y + r*0.7, x + r*0.7, y - r*0.7, 1)
def s05_q2_2():
    b = []
    def frame(x0, y0, w, h):
        return line(x0, y0, x0 + w, y0) + line(x0 + w, y0, x0 + w, y0 + h) + line(x0, y0 + h, x0 + w, y0 + h)
    # (a)
    x0 = 45; b.append(battery_v(x0, 40, 160)); b.append(frame(x0, 40, 120, 120)); b.append(f'<rect x="{x0+108}" y="88" width="24" height="24" fill="white"/>'); b.append(bulb_sym(x0 + 120, 100))
    b.append(text(x0 - 15, 104, "E", 14, anchor="end")); b.append(text(x0 + 60, 195, "(a)", 13, it=False, anchor="middle"))
    # (b)
    x0 = 225; b.append(battery_v(x0, 40, 160)); b.append(line(x0, 40, x0 + 30, 40)); b.append(resistor(x0 + 30, 40, x0 + 90)); b.append(line(x0 + 90, 40, x0 + 120, 40))
    b.append(line(x0 + 120, 40, x0 + 120, 88)); b.append(bulb_sym(x0 + 120, 100)); b.append(line(x0 + 120, 112, x0 + 120, 160)); b.append(line(x0, 160, x0 + 120, 160))
    b.append(text(x0 + 60, 28, "R", 14, anchor="middle")); b.append(text(x0 - 15, 104, "E", 14, anchor="end")); b.append(text(x0 + 60, 195, "(b)", 13, it=False, anchor="middle"))
    # (c)
    x0 = 410; b.append(battery_v(x0, 40, 160)); b.append(line(x0, 40, x0 + 120, 40)); b.append(line(x0 + 120, 40, x0 + 120, 58)); b.append(bulb_sym(x0 + 120, 70))
    b.append(line(x0 + 120, 82, x0 + 120, 118)); b.append(bulb_sym(x0 + 120, 130)); b.append(line(x0 + 120, 142, x0 + 120, 160)); b.append(line(x0, 160, x0 + 120, 160))
    b.append(text(x0 - 15, 104, "E", 14, anchor="end")); b.append(text(x0 + 60, 195, "(c)", 13, it=False, anchor="middle"))
    # (d)
    x0 = 620; b.append(battery_v(x0, 40, 160)); b.append(rect(x0 - 22, 70, 44, 60, fill="none", extra='stroke-dasharray="4,3"'))
    b.append(text(x0 - 26, 145, "電池", 12, True, "end")); b.append(text(x0 - 26, 162, "(E, r)", 12, True, "end"))
    b.append(line(x0, 40, x0 + 140, 40)); b.append(line(x0, 160, x0 + 140, 160))
    for xx in [x0 + 80, x0 + 140]:
        b.append(line(xx, 40, xx, 88)); b.append(bulb_sym(xx, 100)); b.append(line(xx, 112, xx, 160))
    b.append(text(x0 + 70, 195, "(d)", 13, it=False, anchor="middle"))
    b.append(text(395, 225, "⊗ は電球。(a)〜(c) の電池は内部抵抗を無視できる", 12, True, "middle"))
    save("s05-q2-2.svg", svg(790, 240, b))

def s05_q3_1():
    b = []
    # 気柱
    b.append(rect(60, 60, 320, 50, fill="none")); b.append(line(61, 60, 61, 110, 3, col="white"))
    b.append(rect(250, 62, 12, 46, fill="#777")); b.append(line(262, 85, 400, 85, 3)); b.append(text(408, 90, "ピストン", 12, True))
    b.append(f'<polygon points="20,70 40,78 40,92 20,100" fill="#ccc" stroke="black"/>'); b.append(text(12, 125, "スピーカー", 12, True))
    b.append(darrow(60, 130, 250, 130)); b.append(text(155, 148, "管口からピストンまでの距離 x", 12, True, "middle"))
    b.append(text(220, 40, "(a) 一端を閉じた気柱(ピストンを動かして共鳴させる)", 12, True, "middle"))
    # 弦
    b.append(rect(60, 220, 330, 14, fill="#ddd")); b.append(poly([(100, 220), (108, 205), (116, 220)], fill="#999", closed=True)); b.append(poly([(320, 220), (328, 205), (336, 220)], fill="#999", closed=True))
    b.append(line(70, 205, 400, 205, 1.2)); b.append(line(400, 205, 400, 260, 1.2)); b.append(rect(390, 260, 20, 26, fill="#666"))
    b.append(text(416, 280, "張力 S", 12, True))
    b.append(f'<path d="M 108 205 Q 218 188 328 205" fill="none" stroke="black" stroke-dasharray="3,2"/>')
    b.append(darrow(108, 250, 328, 250)); b.append(text(218, 268, "a(こまの間)", 12, True, "middle"))
    b.append(text(220, 190, "(b) 弦(線密度 ρ)の基本振動", 12, True, "middle"))
    save("s05-q3-1.svg", svg(480, 295, b))

ALL = [s01_q1_1, lambda: s01_q1_xt(False), lambda: s01_q1_xt(True), s01_q2_1, lambda: s01_q2_vt(False), lambda: s01_q2_vt(True), s01_q3_1,
       s02_q1_1, s02_q2_1, s02_q2_2, s02_q2_3, lambda: s02_q2_phasor(False), lambda: s02_q2_phasor(True), s02_q3_1, lambda: s02_q3_ft(False), lambda: s02_q3_ft(True),
       s03_q1_1, lambda: s03_q1_vt(False), lambda: s03_q1_vt(True), s03_q2_1, s03_q2_2, s03_q3_1, lambda: s03_q3_Tx(False), lambda: s03_q3_Tx(True), s03_q3_3,
       s04_q1_1, s04_q2_1, s04_q3_1, lambda: s04_q3_lv(False), lambda: s04_q3_lv(True),
       s05_q1_1, s05_q1_2, lambda: s05_q1_reg(False), lambda: s05_q1_reg(True), lambda: s05_q2_iv(False), lambda: s05_q2_iv(True), s05_q2_2, s05_q3_1]
if __name__ == "__main__":
    for f in ALL: f()
    if "--png" in sys.argv:
        import cairosvg, os
        os.makedirs("/tmp/figpng", exist_ok=True)
        for n in OUT: cairosvg.svg2png(url=n, write_to="/tmp/figpng/" + n.replace(".svg", ".png"), output_width=None)
    print(len(OUT), "files:", " ".join(OUT))
