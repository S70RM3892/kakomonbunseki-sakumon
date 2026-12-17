"""セット06〜10 の図 (python3 make_figures_s06-10.py)。装置図は SVG を文字列で、グラフは matplotlib で出す。"""
import math, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = ["IPAGothic", "WenQuanYi Zen Hei", "serif"]
plt.rcParams["mathtext.fontset"] = "cm"
plt.rcParams["svg.fonttype"] = "path"
plt.rcParams["axes.unicode_minus"] = False
OUT = os.path.dirname(os.path.abspath(__file__))
JP = "IPAGothic, 'WenQuanYi Zen Hei', sans-serif"

# ---------- SVG 部品 ----------
def line(x1, y1, x2, y2, w=1.5, dash=None, color="black"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'
def arrow(x1, y1, x2, y2, w=1.8, head=8, color="black", dash=None):
    ang = math.atan2(y2 - y1, x2 - x1); a1 = ang + math.radians(155); a2 = ang - math.radians(155)
    p1 = (x2 + head*math.cos(a1), y2 + head*math.sin(a1)); p2 = (x2 + head*math.cos(a2), y2 + head*math.sin(a2))
    return line(x1, y1, x2, y2, w, dash, color) + f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>'
def darrow(x1, y1, x2, y2, w=1.0, head=6):
    return arrow((x1+x2)/2, (y1+y2)/2, x1, y1, w, head) + arrow((x1+x2)/2, (y1+y2)/2, x2, y2, w, head)
def text(x, y, s, size=15, jp=False, anchor="start", italic=None, weight="normal"):
    if jp: fam = f'font-family="{JP}"'; st = ""
    else: fam = 'font-family="serif"'; st = ' font-style="italic"' if italic in (None, True) else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" {fam}{st} text-anchor="{anchor}" font-weight="{weight}">{s}</text>'
def rect(x, y, w, h, fill="white", sw=1.5, rx=0, stroke="black", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def circle(x, y, r, fill="white", sw=1.5, stroke="black", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def poly(pts, fill="none", sw=1.5, stroke="black", closed=True, dash=None):
    tag = "polygon" if closed else "polyline"; d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<{tag} points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def path(d, fill="none", sw=1.5, stroke="black", dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}/>'
def spring_v(x, y1, y2, n=8, wdt=10):   # 縦向きのばね (y1 上端, y2 下端)
    L = y2 - y1; lead = 0.08*L; seg = (L - 2*lead)/(2*n)
    pts = [(x, y1), (x, y1 + lead)]
    for i in range(1, 2*n): pts.append((x + (wdt if i % 2 else -wdt), y1 + lead + i*seg))
    pts += [(x, y2 - lead), (x, y2)]
    return poly(pts, closed=False)
def spring_h(x1, x2, y, n=8, h=9):
    L = x2 - x1; lead = 0.08*L; seg = (L - 2*lead)/(2*n)
    pts = [(x1, y), (x1 + lead, y)]
    for i in range(1, 2*n): pts.append((x1 + lead + i*seg, y + (h if i % 2 else -h)))
    pts += [(x2 - lead, y), (x2, y)]
    return poly(pts, closed=False)
def resistor(x1, y, x2, n=6, h=6):
    seg = (x2 - x1)/(2*n); pts = [(x1, y)] + [(x1 + i*seg, y + (h if i % 2 else -h)) for i in range(1, 2*n)] + [(x2, y)]
    return poly(pts, closed=False)
def resistor_v(x, y1, y2, n=6, w=6):
    seg = (y2 - y1)/(2*n); pts = [(x, y1)] + [(x + (w if i % 2 else -w), y1 + i*seg) for i in range(1, 2*n)] + [(x, y2)]
    return poly(pts, closed=False)
def capacitor_v(x, y1, y2, gap=8, plate=24):
    m = (y1 + y2)/2
    return (line(x, y1, x, m - gap/2) + line(x - plate/2, m - gap/2, x + plate/2, m - gap/2, 2.5)
            + line(x - plate/2, m + gap/2, x + plate/2, m + gap/2, 2.5) + line(x, m + gap/2, x, y2))
def battery_v(x, y1, y2):   # 上が正極
    m = (y1 + y2)/2
    return line(x, y1, x, m - 4) + line(x - 13, m - 4, x + 13, m - 4) + line(x - 6, m + 4, x + 6, m + 4, 3.5) + line(x, m + 4, x, y2)
HATCH = '<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="black" stroke-width="1"/></pattern></defs>'
def ground(x, y, w, h=10, side="down"):
    if side == "down": return line(x, y, x + w, y, 2) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#h)"/>'
    if side == "left": return line(x, y, x, y + w, 2) + f'<rect x="{x - h}" y="{y}" width="{h}" height="{w}" fill="url(#h)"/>'
    if side == "up": return line(x, y, x + w, y, 2) + f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="url(#h)"/>'
def svg(name, w, h, body):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
         f'<rect width="100%" height="100%" fill="white"/>' + HATCH + "".join(body) + '</svg>')
    open(os.path.join(OUT, name), "w").write(s)
def dot_B(x, y, r=7):   # ⊙ 紙面の裏から表
    return circle(x, y, r, sw=1.2) + circle(x, y, 1.8, fill="black", sw=0)
def cross_B(x, y, r=7):
    d = r*0.7
    return circle(x, y, r, sw=1.2) + line(x - d, y - d, x + d, y + d, 1.2) + line(x - d, y + d, x + d, y - d, 1.2)

# ---------- グラフ部品 ----------
def axes_fig(figsize=(5.2, 3.0)):
    fig, ax = plt.subplots(figsize=figsize)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    return fig, ax
def save(fig, name):
    fig.tight_layout(); fig.savefig(os.path.join(OUT, name)); plt.close(fig)
def arrow_axes(ax, xlab, ylab):
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, ms=5)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, ms=5)
    ax.set_xlabel(xlab, loc="right"); ax.set_ylabel(ylab, loc="top", rotation=0)

FIGS = []
def fig(f): FIGS.append(f); return f

# ======================= セット06 =======================
@fig
def s06_q1_1():
    b = [ground(60, 330, 200)]
    b += [spring_v(160, 200, 330, n=9, wdt=14), rect(110, 186, 100, 14, fill="#ddd"), text(222, 198, "M"),
          text(178, 270, "k")]
    b += [rect(145, 70, 30, 24, fill="#bbb"), text(184, 88, "m")]
    b += [line(110, 165, 230, 165, 1, "5,4"), text(236, 160, "ばねが自然長のときの", 12, jp=True), text(236, 176, "台の上面の位置 (y = 0)", 12, jp=True)]
    b += [darrow(95, 94, 95, 186), line(90, 94, 145, 94, 0.8, "3,3"), line(90, 186, 110, 186, 0.8, "3,3"), text(78, 146, "h")]
    b += [arrow(40, 320, 40, 60, 1.5), text(28, 56, "y")]
    svg("s06-q1-1.svg", 420, 350, b)

def _s06q1_axes(ans):
    fig_, ax = plt.subplots(figsize=(5.6, 3.4))
    T = 1.0; ys = {2: r"$y_1+\frac{2mg}{k}$", 1: r"$y_1+\frac{mg}{k}$", 0: r"$y_1$", -1: r"$y_1-\frac{mg}{k}$", -2: r"$y_1-\frac{2mg}{k}$"}
    for v in ys: ax.axhline(v, color="0.6", lw=0.6, ls="--")
    for i in range(1, 7): ax.axvline(i*T/6, color="0.6", lw=0.6, ls="--")
    ax.set_yticks(list(ys)); ax.set_yticklabels(list(ys.values()))
    ax.set_xticks([i/6 for i in range(7)]); ax.set_xticklabels(["0", r"$\frac{T}{6}$", r"$\frac{T}{3}$", r"$\frac{T}{2}$", r"$\frac{2T}{3}$", r"$\frac{5T}{6}$", "$T$"])
    ax.set_xlim(0, 1.05); ax.set_ylim(-2.4, 2.4); ax.set_xlabel("$t$", loc="right"); ax.set_ylabel("$y$", rotation=0, loc="top")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    if ans:
        t = np.linspace(0, 1, 400); ax.plot(t, 2*np.cos(2*np.pi*t + np.pi/3), "k", lw=2)
        for tt, yy, lab in [(0, 1, "衝突"), (1/3, -2, "最下点"), (5/6, 2, "最高点")]:
            ax.plot(tt, yy, "ko", ms=4); ax.annotate(lab, (tt, yy), (tt + 0.02, yy + (0.25 if yy < 2 else -0.45)), fontsize=9)
    save(fig_, "s06-q1-ans-1.svg" if ans else "s06-q1-2.svg")
@fig
def s06_q1_2(): _s06q1_axes(False)
@fig
def s06_q1_ans1(): _s06q1_axes(True)

@fig
def s06_q2_1():
    b = []
    # 鉄心 (環状) : 外枠 (120,60)-(420,300), 内枠 (170,110)-(370,250)
    b += [f'<path d="M120,60 H420 V300 H120 Z M170,110 V250 H370 V110 Z" fill="#e6e6e6" fill-rule="evenodd" stroke="black" stroke-width="1.5"/>']
    # 磁束の向き (時計回り) : 鉄心の中心線上に矢印
    b += [arrow(220, 85, 320, 85, 2.2, 10), arrow(395, 140, 395, 220, 2.2, 10), arrow(320, 275, 220, 275, 2.2, 10), arrow(145, 220, 145, 140, 2.2, 10)]
    b += [text(330, 80, "Φ", 16), text(344, 80, "の正の向き", 12, jp=True)]
    # コイル1 (左の脚), コイル2 (右の脚)
    for i in range(7):
        y = 130 + i*16
        b += [path(f"M112,{y} Q145,{y+8} 178,{y+4}", sw=1.6), path(f"M362,{y} Q395,{y+8} 428,{y+4}", sw=1.6)]
    b += [line(112, 130, 60, 130), line(112, 226, 60, 226), circle(60, 130, 4), circle(60, 226, 4), text(40, 135, "a"), text(40, 231, "b")]
    b += [line(428, 134, 480, 134), line(428, 230, 480, 230), circle(480, 134, 4), circle(480, 230, 4), text(492, 139, "c"), text(492, 235, "d")]
    b += [arrow(70, 112, 98, 112, 1.5, 7), text(78, 104, "I", 14), text(86, 108, "1", 10, italic=False)]
    b += [arrow(472, 116, 444, 116, 1.5, 7), text(450, 108, "I", 14), text(458, 112, "2", 10, italic=False)]
    b += [text(10, 330, "コイル1 (巻数 ", 13, jp=True), text(95, 330, "N", 14), text(105, 334, "1", 10, italic=False), text(113, 330, ")", 13, jp=True)]
    b += [text(345, 330, "コイル2 (巻数 ", 13, jp=True), text(430, 330, "N", 14), text(440, 334, "2", 10, italic=False), text(448, 330, ")", 13, jp=True)]
    b += [text(250, 190, "鉄心", 14, jp=True), text(232, 210, "(断面積 S, 長さ ℓ)", 11, jp=True)]
    svg("s06-q2-1.svg", 530, 350, b)

@fig
def s06_q2_2():
    fig_, ax = axes_fig((5.4, 2.8))
    t = [0, 1, 2, 3, 4, 4.6]; I = [0, 1, 1, -1, 0, 0]
    ax.plot(t, I, "k", lw=2)
    ax.set_xticks([1, 2, 3, 4]); ax.set_xticklabels([r"$\tau$", r"$2\tau$", r"$3\tau$", r"$4\tau$"])
    ax.set_yticks([-1, 0, 1]); ax.set_yticklabels([r"$-I_0$", "0", r"$I_0$"])
    for v in [1, 2, 3, 4]: ax.axvline(v, color="0.7", lw=0.6, ls="--")
    for v in [-1, 1]: ax.axhline(v, color="0.7", lw=0.6, ls="--")
    ax.axhline(0, color="k", lw=0.8); ax.set_xlim(0, 4.8); ax.set_ylim(-1.4, 1.4)
    ax.set_xlabel("$t$", loc="right"); ax.set_ylabel("$I_1$", rotation=0, loc="top")
    save(fig_, "s06-q2-2.svg")

def _s06q2_v(ans):
    fig_, ax = axes_fig((5.4, 3.0))
    ax.set_xticks([1, 2, 3, 4]); ax.set_xticklabels([r"$\tau$", r"$2\tau$", r"$3\tau$", r"$4\tau$"])
    ax.set_yticks([-2, -1, 0, 1, 2]); ax.set_yticklabels([r"$-\frac{2MI_0}{\tau}$", r"$-\frac{MI_0}{\tau}$", "0", r"$\frac{MI_0}{\tau}$", r"$\frac{2MI_0}{\tau}$"])
    for v in [1, 2, 3, 4]: ax.axvline(v, color="0.7", lw=0.6, ls="--")
    for v in [-2, -1, 1, 2]: ax.axhline(v, color="0.7", lw=0.6, ls="--")
    ax.axhline(0, color="k", lw=0.8); ax.set_xlim(0, 4.8); ax.set_ylim(-2.5, 2.5)
    ax.set_xlabel("$t$", loc="right"); ax.set_ylabel("$V_2$", rotation=0, loc="top")
    if ans:
        ax.plot([0, 1, 1, 2, 2, 3, 3, 4, 4, 4.6], [1, 1, 0, 0, -2, -2, 1, 1, 0, 0], "k", lw=2)
    save(fig_, "s06-q2-ans-1.svg" if ans else "s06-q2-3.svg")
@fig
def s06_q2_3(): _s06q2_v(False)
@fig
def s06_q2_ans1(): _s06q2_v(True)

@fig
def s06_q3_1():
    fig_, ax = axes_fig((4.2, 3.2))
    P = [1, 1, 2, 2, 1]; V = [1, 3, 3, 1, 1]
    ax.plot(V, P, "k", lw=2)
    for (v1, p1), (v2, p2) in zip(zip(V[:-1], P[:-1]), zip(V[1:], P[1:])):
        ax.annotate("", ((v1 + v2)/2 + (v2 - v1)*0.05, (p1 + p2)/2 + (p2 - p1)*0.05), ((v1 + v2)/2 - (v2 - v1)*0.05, (p1 + p2)/2 - (p2 - p1)*0.05), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.5))
    for v, p, lab, dx, dy in [(1, 1, "A", -0.22, -0.18), (3, 1, "B", 0.07, -0.18), (3, 2, "C", 0.07, 0.06), (1, 2, "D", -0.22, 0.06)]:
        ax.text(v + dx, p + dy, lab, fontsize=13)
    ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "$V_0$", "$2V_0$", "$3V_0$"])
    ax.set_yticks([0, 1, 2]); ax.set_yticklabels(["0", "$P_0$", "$2P_0$"])
    for v in [1, 3]: ax.axvline(v, color="0.75", lw=0.6, ls="--")
    for p in [1, 2]: ax.axhline(p, color="0.75", lw=0.6, ls="--")
    ax.set_xlim(0, 3.6); ax.set_ylim(0, 2.6); ax.set_xlabel("$V$", loc="right"); ax.set_ylabel("$P$", rotation=0, loc="top")
    save(fig_, "s06-q3-2.svg")

@fig
def s06_q3_2():
    fig_, ax = axes_fig((4.6, 3.2))
    ax.plot([1, 3], [1, 1], "k", lw=2); ax.plot([3, 6], [1, 2], "k", lw=2)
    p = np.linspace(1, 2, 200); ax.plot(2*p**2 - p, p, "k", lw=2)
    ax.plot([0, 6], [0, 2], color="0.6", lw=0.8, ls=":")
    def arr(x1, y1, x2, y2): ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.5))
    arr(1.9, 1, 2.1, 1); arr(4.4, 1.467, 4.6, 1.533)
    pm = 1.5; arr(2*(pm+0.03)**2 - (pm+0.03), pm + 0.03, 2*(pm-0.03)**2 - (pm-0.03), pm - 0.03)
    for v, pp, lab, dx, dy in [(1, 1, "A", -0.4, -0.05), (3, 1, "B", 0.05, -0.2), (6, 2, "C", 0.1, 0.0)]:
        ax.text(v + dx, pp + dy, lab, fontsize=13)
    ax.set_xticks([0, 1, 3, 6]); ax.set_xticklabels(["0", "$T_0$", "$3T_0$", "$6T_0$"])
    ax.set_yticks([0, 1, 2]); ax.set_yticklabels(["0", "$P_0$", "$2P_0$"])
    for v in [1, 3, 6]: ax.axvline(v, color="0.8", lw=0.6, ls="--")
    for pp in [1, 2]: ax.axhline(pp, color="0.8", lw=0.6, ls="--")
    ax.set_xlim(0, 7); ax.set_ylim(0, 2.5); ax.set_xlabel("$T$", loc="right"); ax.set_ylabel("$P$", rotation=0, loc="top")
    save(fig_, "s06-q3-3.svg")

def _s06q3_pv(ans):
    fig_, ax = axes_fig((4.2, 3.2))
    ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "$V_0$", "$2V_0$", "$3V_0$"])
    ax.set_yticks([0, 1, 2]); ax.set_yticklabels(["0", "$P_0$", "$2P_0$"])
    for v in [1, 2, 3]: ax.axvline(v, color="0.75", lw=0.6, ls="--")
    for p in [1, 2]: ax.axhline(p, color="0.75", lw=0.6, ls="--")
    ax.set_xlim(0, 3.6); ax.set_ylim(0, 2.6); ax.set_xlabel("$V$", loc="right"); ax.set_ylabel("$P$", rotation=0, loc="top")
    if ans:
        ax.plot([1, 3, 3, 1], [1, 1, 2, 1], "k", lw=2)
        for (x1, y1, x2, y2) in [(1.9, 1, 2.1, 1), (3, 1.4, 3, 1.6), (2.1, 1.55, 1.9, 1.45)]:
            ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.5))
        for v, p, lab, dx, dy in [(1, 1, "A", -0.22, -0.18), (3, 1, "B", 0.07, -0.18), (3, 2, "C", 0.07, 0.06)]:
            ax.text(v + dx, p + dy, lab, fontsize=13)
    save(fig_, "s06-q3-ans-1.svg" if ans else "s06-q3-4.svg")
@fig
def s06_q3_3(): _s06q3_pv(False)
@fig
def s06_q3_ans1(): _s06q3_pv(True)

@fig
def s06_q3_4():
    b = [rect(20, 40, 150, 170, fill="#eef4ff"), text(95, 65, "屋外 (低温)", 14, jp=True, anchor="middle"),
         rect(390, 40, 150, 170, fill="#fff1e8"), text(465, 65, "室内 (高温)", 14, jp=True, anchor="middle"),
         circle(280, 125, 50, fill="#f4f4f4"), text(280, 120, "気体の", 13, jp=True, anchor="middle"), text(280, 138, "サイクル", 13, jp=True, anchor="middle"),
         arrow(170, 125, 228, 125, 3, 12), text(185, 112, "Q", 15), text(196, 116, "L", 10, italic=False),
         arrow(332, 125, 390, 125, 3, 12), text(350, 112, "Q", 15), text(361, 116, "H", 10, italic=False),
         rect(245, 225, 70, 40, fill="white"), text(280, 250, "モーター", 13, jp=True, anchor="middle"),
         arrow(280, 225, 280, 177, 3, 12), text(288, 205, "W", 15),
         line(245, 245, 210, 245), line(315, 245, 350, 245), line(210, 245, 210, 300), line(350, 245, 350, 300),
         line(210, 300, 262, 300), line(350, 300, 292, 300)]
    # 電池を横向きに描く
    b += [line(276, 288, 276, 312, 1.5), line(286, 294, 286, 306, 3.5), line(262, 300, 276, 300), line(286, 300, 292, 300)]
    b += [text(275, 330, "E", 15), arrow(200, 270, 200, 290, 1.4, 7), text(184, 284, "I", 14)]
    svg("s06-q3-1.svg", 560, 345, b)

# ======================= セット07 =======================
@fig
def s07_q1_1():
    cx, cy, R = 200, 190, 140
    b = [circle(cx, cy, R + 8, fill="#e8e8e8", sw=0), circle(cx, cy, R, fill="white", sw=2),
         circle(cx, cy, 2.5, fill="black"), text(cx - 18, cy - 6, "O"),
         line(cx, cy, cx, cy + R, 1, "4,3")]
    th = math.radians(55); px, py = cx + R*math.sin(th), cy + R*math.cos(th)
    b += [line(cx, cy, px, py, 1, "4,3"), path(f"M{cx},{cy+40} A40,40 0 0 0 {cx+40*math.sin(th):.1f},{cy+40*math.cos(th):.1f}", sw=1), text(cx + 8, cy + 58, "θ", 15)]
    b += [circle(px - 9*math.sin(th), py - 9*math.cos(th), 9, fill="#999"), text(px + 4, py + 14, "P", 14)]
    b += [circle(cx, cy + R - 9, 9, fill="#999"), arrow(cx + 12, cy + R - 9, cx + 60, cy + R - 9, 2, 9), text(cx + 50, cy + R - 20, "v", 15), text(cx + 59, cy + R - 16, "0", 10, italic=False)]
    b += [text(cx - 70, cy + R/2 + 30, "R", 15), text(150, 25, "鉛直面内の円筒面 (内側はなめらか)", 13, jp=True, anchor="middle")]
    b += [arrow(380, 300, 380, 250, 1.4, 7), text(388, 262, "鉛直上向き", 11, jp=True)]
    svg("s07-q1-1.svg", 470, 350, b)

def _s07q1(ans):
    fig_, ax = plt.subplots(figsize=(4.0, 4.0))
    t = np.linspace(0, 2*np.pi, 400); ax.plot(np.cos(t), np.sin(t), "k", lw=1.5)
    ax.plot(0, 0, "ko", ms=3); ax.text(0.04, 0.04, "O", fontsize=11)
    ax.axhline(0, color="0.7", lw=0.6, ls="--"); ax.axvline(0, color="0.7", lw=0.6, ls="--")
    for v in [-0.5, 0.5]:
        ax.axhline(v, color="0.85", lw=0.5, ls=":"); ax.axvline(v, color="0.85", lw=0.5, ls=":")
    ax.set_xticks([-1, -0.5, 0, 0.5, 1]); ax.set_xticklabels(["$-R$", r"$-\frac{R}{2}$", "0", r"$\frac{R}{2}$", "$R$"])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1]); ax.set_yticklabels(["$-R$", r"$-\frac{R}{2}$", "0", r"$\frac{R}{2}$", "$R$"])
    ax.set_aspect("equal"); ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15)
    ax.set_xlabel("$x$", loc="right"); ax.set_ylabel("$y$", rotation=0, loc="top")
    if ans:
        th = np.linspace(0, 2*np.pi/3, 200); ax.plot(np.sin(th), -np.cos(th), "k", lw=3, alpha=0.5)
        g, R = 1.0, 1.0; v1 = np.sqrt(g*R/2); T = np.linspace(0, np.sqrt(6*R/g), 300)
        X = np.sqrt(3)/2 - v1/2*T; Y = 0.5 + np.sqrt(3)/2*v1*T - g*T**2/2
        ax.plot(X, Y, "k", lw=2, ls="--")
        ax.plot(np.sqrt(3)/2, 0.5, "ko", ms=5); ax.text(0.9, 0.52, "P (面を離れる)", fontsize=9)
        xt = np.sqrt(3)/2 - v1/2*(np.sqrt(3)/2*np.sqrt(R/(2*g)))
        ax.plot(xt, 11/16, "ks", ms=4); ax.text(xt - 0.1, 11/16 + 0.07, r"最高点 $y=\frac{11}{16}R$", fontsize=9, ha="center")
        ax.plot(0, -1, "k^", ms=6); ax.text(0.05, -0.93, "最下点に達する", fontsize=9)
    save(fig_, "s07-q1-ans-1.svg" if ans else "s07-q1-2.svg")
@fig
def s07_q1_2(): _s07q1(False)
@fig
def s07_q1_ans1(): _s07q1(True)

@fig
def s07_q2_1():
    b = [line(150, 30, 150, 300, 3), f'<rect x="110" y="30" width="40" height="270" fill="url(#h)"/>', text(60, 320, "接地した導体平面", 13, jp=True)]
    b += [line(150, 165, 330, 165, 1, "4,3"), circle(300, 165, 7, fill="#555"), text(294, 150, "+q", 15), text(150 - 14, 182, "H", 14)]
    b += [darrow(150, 200, 300, 200), text(220, 218, "d", 15)]
    b += [circle(150, 75, 3, fill="black"), text(158, 70, "Q", 14), darrow(165, 165, 165, 75), text(172, 125, "r", 15)]
    b += [path("M110,300 L90,320", sw=1.5), text(190, 320, "(鏡像電荷は描いていない)", 11, jp=True)]
    svg("s07-q2-1.svg", 380, 340, b)

@fig
def s07_q2_2():
    b = [line(60, 40, 60, 290, 3), f'<rect x="40" y="40" width="20" height="250" fill="url(#h)"/>',
         line(60, 290, 320, 290, 3), f'<rect x="60" y="290" width="260" height="20" fill="url(#h)"/>', text(42, 312, "O", 15)]
    b += [circle(190, 160, 7, fill="#555"), text(200, 150, "+q", 15), line(60, 160, 190, 160, 1, "4,3"), line(190, 160, 190, 290, 1, "4,3")]
    b += [text(120, 152, "d", 15), text(198, 230, "d", 15), text(110, 30, "導体平面 X (x = 0)", 12, jp=True), text(220, 280, "導体平面 Y (y = 0)", 12, jp=True)]
    b += [arrow(330, 290, 360, 290, 1.4, 7), text(362, 295, "x", 14), arrow(60, 40, 60, 14, 1.4, 7), text(68, 18, "y", 14)]
    svg("s07-q2-2.svg", 390, 330, b)

@fig
def s07_q3_1():
    b = []
    ys = [40, 100, 160, 220, 280]; ns = ["n₁", "n₂", "n₃", "n₄"]
    shades = ["#f7f7f7", "#ececec", "#e0e0e0", "#d4d4d4"]
    for i in range(4):
        b += [rect(40, ys[i], 360, 60, fill=shades[i], sw=0.8)]
        b += [text(360, ys[i] + 36, ["n", "n", "n", "n"][i], 15), text(370, ys[i] + 40, str(i + 1), 10, italic=False)]
    # 光線: 上の層から下へ, 屈折するごとに鉛直に近づく(下ほど n が大きい例)
    angs = [math.radians(a) for a in [55, 46, 39, 33]]
    x, y = 70, 40; pts = [(x, y)]
    for i in range(4):
        x += 60*math.tan(angs[i]); y += 60; pts.append((x, y))
    b += [poly(pts, closed=False, sw=2.2)]
    for i in range(4):
        (x1, y1), (x2, y2) = pts[i], pts[i+1]
        b += [arrow(x1, y1, x1 + (x2 - x1)*0.55, y1 + (y2 - y1)*0.55, 2.2, 9)]
    for i in range(1, 4):
        X, Y = pts[i]; b += [line(X, Y - 30, X, Y + 30, 1, "3,3")]
    X, Y = pts[1]; b += [text(X - 26, Y - 10, "θ", 14), text(X - 18, Y - 6, "1", 9, italic=False), text(X + 10, Y + 28, "θ", 14), text(X + 18, Y + 32, "2", 9, italic=False)]
    b += [text(220, 330, "(この図は下の層ほど屈折率が大きい場合の例)", 12, jp=True, anchor="middle")]
    svg("s07-q3-1.svg", 440, 345, b)

def _s07q3(ans):
    fig_, ax = plt.subplots(figsize=(6.4, 2.9))
    beta = 1.1e-5; h = 1.2; D = np.sqrt(2*h/beta)
    ax.add_patch(plt.Rectangle((-80, -0.25), 1300, 0.25, color="0.55"))
    ax.text(600, -0.17, "高温の路面", fontsize=10, color="white", ha="center")
    ax.plot([0, 0], [0, h], "k", lw=1.5); ax.plot(0, h, "ko", ms=6); ax.text(-60, h + 0.12, "観測者の目 E", fontsize=10)
    # 遠くの物体 (高さ 1.6 m の標識) at x = 1000 m
    xo = 2*D
    ax.plot([xo, xo], [0, 1.6], "k", lw=4); ax.plot(xo, 1.6, "kD", ms=6); ax.text(xo - 30, 1.75, "物体の上端 A", fontsize=10)
    ax.set_xlim(-100, 1150); ax.set_ylim(-0.3, 2.3)
    ax.set_xticks([0, 200, 400, 600, 800, 1000]); ax.set_yticks([0, 0.5, 1.0, 1.5, 2.0])
    ax.set_xlabel("観測者からの水平距離 $x$ [m]"); ax.set_ylabel("高さ $y$ [m]")
    ax.grid(color="0.85", lw=0.5)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.text(780, 2.05, "縦軸と横軸の縮尺は大きく異なる", fontsize=9, color="0.3")
    if ans:
        # A から出て路面すれすれ(頂点 y_t)で折り返して E に届く放物線: y = y_t + (β/2)(x - xt)^2
        # E(0, h), A(xo, 1.6) を通る放物線の頂点を数値で求める
        from math import sqrt
        best = None
        for yt in np.linspace(0, 1.2, 120001):
            x1 = sqrt(2*(h - yt)/beta); x2 = sqrt(2*(1.6 - yt)/beta)
            if abs(x1 + x2 - xo) < 0.05: best = (yt, x1); break
        yt, xt = best
        X = np.linspace(0, xo, 400); Y = yt + beta/2*(X - xt)**2
        ax.plot(X, Y, "k", lw=2)
        ax.annotate("", (X[60], Y[60]), (X[80], Y[80]), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.5))
        ax.annotate("", (X[330], Y[330]), (X[350], Y[350]), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.5))
        # 見かけの方向 (E での接線を延長)
        slope = beta*(0 - xt)
        Xs = np.linspace(0, (h + 0.25)/(-slope), 50); ax.plot(Xs, h + slope*Xs, "k--", lw=1)
        ax.annotate("E から見える向き\n(A の像は路面の下に倒立して見える)", (Xs[30], h + slope*Xs[30]), (60, 1.9), fontsize=9, arrowprops=dict(arrowstyle="-", color="0.4", lw=0.8))
        ax.plot(xt, yt, "ko", ms=3); ax.text(xt - 40, yt + 0.12, "最も低い点", fontsize=9)
        print(f"s07-q3 解答図: 頂点 y_t = {yt:.3f} m, x_t = {xt:.1f} m")
    save(fig_, "s07-q3-ans-1.svg" if ans else "s07-q3-3.svg")
@fig
def s07_q3_2(): _s07q3(False)
@fig
def s07_q3_ans1(): _s07q3(True)

@fig
def s07_q3_3():
    fig_, ax = axes_fig((3.6, 2.8))
    y = np.linspace(0, 1.4, 50); ax.plot(330 - 15*y, y, "k", lw=2)
    ax.set_xlim(305, 335); ax.set_ylim(0, 1.5)
    ax.set_xticks([310, 315, 320, 325, 330]); ax.set_yticks([0, 0.5, 1.0])
    ax.set_xlabel("温度 $T$ [K]"); ax.set_ylabel("高さ $y$ [m]"); ax.grid(color="0.85", lw=0.5)
    ax.text(317, 1.32, r"$T = T_s - \gamma y$", fontsize=12)
    save(fig_, "s07-q3-2.svg")

# ======================= セット08 =======================
def cart(x, y, w=150, h=50, label="M"):
    return [rect(x, y, w, h, fill="#ddd"), circle(x + 28, y + h + 12, 12), circle(x + w - 28, y + h + 12, 12), text(x + w/2 - 6, y + h/2 + 6, label, 16)]
@fig
def s08_q1_1():
    b = [ground(20, 362, 680), text(30, 30, "(a)", 15, italic=False)]
    # (a) 静止したホッパーから砂が落ちて積もる
    b += [poly([(120, 50), (200, 50), (170, 110), (150, 110)], fill="#eee"), text(205, 75, "ホッパー (静止)", 12, jp=True)]
    for i in range(9): b += [circle(158 + (i % 3)*3, 120 + i*14, 2, fill="#a07040", sw=0)]
    b += cart(90, 250); b += [poly([(110, 250), (140, 238), (190, 238), (220, 250)], fill="#d8b27a", sw=0.8)]
    b += [arrow(250, 275, 300, 275, 2.2, 10), text(272, 266, "v", 15)]
    b += [text(80, 232, "砂は鉛直に落ちる", 11, jp=True)]
    # (b) 底の穴から砂がもれる
    b += [text(380, 30, "(b)", 15, italic=False)]
    b += cart(440, 250, label="")
    b += [poly([(455, 250), (470, 222), (575, 222), (590, 250)], fill="#d8b27a", sw=0.8), text(505, 245, "砂", 13, jp=True)]
    for i in range(5): b += [circle(515, 310 + i*10, 2, fill="#a07040", sw=0)]
    b += [text(525, 340, "底の穴から", 11, jp=True), text(525, 354, "もれる", 11, jp=True), arrow(600, 275, 650, 275, 2.2, 10), text(622, 266, "v", 15)]
    svg("s08-q1-1.svg", 720, 380, b)

@fig
def s08_q2_1():
    b = [line(60, 40, 60, 110), battery_v(60, 110, 160), line(60, 160, 60, 230), text(30, 142, "E", 16),
         line(60, 40, 140, 40), resistor(140, 40, 220), text(172, 26, "R", 15), line(220, 40, 312, 40), circle(316, 40, 4),
         circle(360, 74, 4), line(357, 71, 320, 44, 2), circle(404, 40, 4), text(368, 80, "S", 15),
         text(306, 30, "1", 13, italic=False), text(400, 30, "2", 13, italic=False),
         line(360, 78, 360, 100), capacitor_v(360, 100, 200), text(380, 155, "C", 15), line(360, 200, 360, 230),
         line(408, 40, 520, 40), line(520, 40, 520, 100), resistor_v(520, 100, 180), line(520, 180, 520, 230), text(535, 145, "R'", 15),
         line(60, 230, 520, 230), arrow(345, 112, 345, 142, 1.5, 8), text(326, 132, "I", 15), text(372, 112, "a", 13), text(372, 198, "b", 13)]
    svg("s08-q2-1.svg", 580, 260, b)

E_, R_, C_ = 6.0, 2.0e3, 1.0e-3
I_DATA = [3.00, 1.85, 1.10, 0.68, 0.41, 0.25, 0.15, 0.09, 0.05]
@fig
def s08_q2_2():
    fig_, ax = plt.subplots(figsize=(5.6, 3.6))
    t = np.arange(0, 9); ax.plot(t, I_DATA, "ko", ms=5)
    ax.set_xlim(0, 8.2); ax.set_ylim(0, 3.3)
    ax.set_xticks(np.arange(0, 9, 1)); ax.set_xticks(np.arange(0, 8.2, 0.2), minor=True)
    ax.set_yticks(np.arange(0, 3.5, 0.5)); ax.set_yticks(np.arange(0, 3.3, 0.1), minor=True)
    ax.grid(which="major", color="0.6", lw=0.7); ax.grid(which="minor", color="0.88", lw=0.4)
    ax.set_xlabel("時刻 $t$ [s]"); ax.set_ylabel("電流 $I$ [mA]")
    save(fig_, "s08-q2-2.svg")

def _s08q2(ans):
    fig_, ax = plt.subplots(figsize=(6.0, 3.4))
    tau = R_*C_; I0 = E_/R_*1e3
    t1 = np.linspace(0, 10, 300); ax.plot(t1, I0*np.exp(-t1/tau), "k", lw=1.5)
    ax.axhline(0, color="k", lw=0.8); ax.axvline(10, color="0.5", lw=0.8, ls="--")
    ax.set_xlim(0, 22); ax.set_ylim(-3.3, 3.3)
    ax.set_xticks(np.arange(0, 23, 2)); ax.set_yticks(np.arange(-3, 3.5, 0.5))
    ax.grid(color="0.88", lw=0.5); ax.set_xlabel("時刻 $t$ [s]"); ax.set_ylabel("電流 $I$ [mA]")
    ax.text(10.2, 2.7, "S を 2 に切り替え", fontsize=9)
    if ans:
        t2 = np.linspace(10, 22, 300); ax.plot(t2, -I0/2*np.exp(-(t2 - 10)/(2*tau)), "k", lw=2.2)
        ax.plot([10, 10], [0, -1.5], "k", lw=1.2, ls=":"); ax.plot(10, -1.5, "ko", ms=4)
        ax.annotate(r"$-1.5$ mA (時定数 4.0 s)", (10, -1.5), (12.5, -2.6), fontsize=9, arrowprops=dict(arrowstyle="-", lw=0.8))
        ax.plot(14, -1.5*np.exp(-1), "ks", ms=4); ax.annotate(r"$t=14$ s で $-1.5/e\approx-0.55$ mA", (14, -0.55), (15, -1.4), fontsize=9, arrowprops=dict(arrowstyle="-", lw=0.8))
    save(fig_, "s08-q2-ans-1.svg" if ans else "s08-q2-3.svg")
@fig
def s08_q2_3(): _s08q2(False)
@fig
def s08_q2_ans1(): _s08q2(True)

@fig
def s08_q3_1():
    b = [arrow(30, 160, 170, 160, 2.2, 10), text(70, 148, "入射 X 線 (波長 λ)", 12, jp=True), circle(190, 160, 7, fill="#666"), text(178, 190, "電子 (静止)", 12, jp=True)]
    a = math.radians(40); b += [arrow(198, 154, 198 + 150*math.cos(a), 154 - 150*math.sin(a), 2.2, 10), text(300, 50, "散乱 X 線 (波長 λ')", 12, jp=True)]
    a2 = math.radians(-35); b += [arrow(198, 166, 198 + 120*math.cos(a2), 166 - 120*math.sin(a2), 2.2, 10), text(300, 255, "はね飛ばされた電子 (速さ v)", 12, jp=True)]
    b += [line(198, 160, 400, 160, 1, "4,3"), path(f"M{198+50},{160} A50,50 0 0 0 {198+50*math.cos(a):.1f},{160-50*math.sin(a):.1f}", sw=1), text(254, 145, "φ", 15)]
    b += [arrow(40, 300, 90, 300, 1.4, 7), text(94, 305, "x", 14), arrow(40, 300, 40, 250, 1.4, 7), text(46, 252, "y", 14)]
    svg("s08-q3-1.svg", 500, 320, b)

@fig
def s08_q3_2():
    b = []
    th = math.radians(30)
    cx, cy = 260, 160; L = 120
    ux, uy = math.sin(th), math.cos(th)   # 帆の面の向き (法線は (cosθ, -sinθ))
    b += [line(cx - L*ux, cy - L*uy, cx + L*ux, cy + L*uy, 5, color="#555"), text(cx + L*ux + 8, cy + L*uy, "帆", 13, jp=True)]
    nx, ny = math.cos(th), -math.sin(th)
    b += [line(cx, cy, cx + 120*nx, cy + 120*ny, 1, "4,3"), text(cx + 120*nx + 4, cy + 120*ny, "法線", 11, jp=True)]
    for k in [-60, 0, 60]:
        sx, sy = cx + k*ux, cy + k*uy
        b += [arrow(sx - 170, sy, sx - 10, sy, 1.8, 9)]
    b += [text(40, 60, "太陽光 (強さ I)", 12, jp=True)]
    b += [path(f"M{cx-40},{cy} A40,40 0 0 1 {cx - 40*nx:.1f},{cy - 40*ny:.1f}", sw=1), text(cx - 60, cy + 30, "θ", 15)]
    b += [line(cx, cy, cx - 120*nx, cy - 120*ny, 1, "4,3")]
    svg("s08-q3-2.svg", 440, 320, b)

# ======================= セット09 =======================
@fig
def s09_q1_1():
    b = [ground(20, 280, 520)]
    b += [rect(80, 60, 360, 180, fill="#f6f6f6", sw=2), circle(130, 262, 16), circle(390, 262, 16), line(80, 240, 440, 240, 2)]
    px, py = 260, 75; th = math.radians(14); L = 120
    bx, by = px - L*math.sin(th), py + L*math.cos(th)
    b += [line(220, 75, 300, 75, 3), line(px, py, px, py + L + 20, 1, "4,3"), line(px, py, bx, by, 1.6), circle(bx, by, 9, fill="#777")]
    b += [path(f"M{px},{py+45} A45,45 0 0 1 {px - 45*math.sin(th):.1f},{py + 45*math.cos(th):.1f}", sw=1), text(px - 26, py + 64, "θ", 15)]
    b += [text(px + 6, py + 60, "ℓ", 16, jp=True), text(bx + 12, by + 5, "m", 15)]
    b += [arrow(460, 150, 530, 150, 2.4, 10), text(470, 140, "進行方向", 12, jp=True), text(470, 175, "(前向き)", 12, jp=True)]
    svg("s09-q1-1.svg", 560, 300, b)

def _s09q1(ans):
    fig_, ax = plt.subplots(figsize=(6.4, 3.2))
    Tp = 0.98; T = 1.0          # T' を T よりわずかに短く描く (目盛りの意味が分かる程度)
    ax.axvline(Tp/2, color="0.4", lw=0.9, ls="--"); ax.text(Tp/2 + 0.01, 2.55, "停止", fontsize=9)
    for v in [-2, -1, 1, 2]: ax.axhline(v, color="0.85", lw=0.5, ls="--")
    ax.axhline(0, color="k", lw=0.8)
    ax.set_yticks([-2, -1, 0, 1, 2]); ax.set_yticklabels([r"$-2\theta_0$", r"$-\theta_0$", "0", r"$\theta_0$", r"$2\theta_0$"])
    xt = [0, Tp/4, Tp/2, Tp/2 + T/4, Tp/2 + T/2, Tp/2 + 3*T/4, Tp/2 + T]
    ax.set_xticks(xt); ax.set_xticklabels(["0", r"$\frac{T'}{4}$", r"$t_1=\frac{T'}{2}$", r"$t_1+\frac{T}{4}$", r"$t_1+\frac{T}{2}$", r"$t_1+\frac{3T}{4}$", r"$t_1+T$"], fontsize=8)
    for v in xt[1:]: ax.axvline(v, color="0.88", lw=0.5)
    ax.set_xlim(0, Tp/2 + T + 0.05); ax.set_ylim(-2.4, 2.8); ax.set_xlabel("$t$", loc="right"); ax.set_ylabel(r"$\theta$", rotation=0, loc="top")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    if ans:
        t1 = np.linspace(0, Tp/2, 200); ax.plot(t1, 1 - np.cos(2*np.pi*t1/Tp), "k", lw=2)
        t2 = np.linspace(0, T, 300); ax.plot(Tp/2 + t2, 2*np.cos(2*np.pi*t2/T), "k", lw=2)
        ax.axhline(1, xmax=(Tp/2)/(Tp/2 + T + 0.05), color="k", lw=0.8, ls=":")
        ax.text(0.02, 1.1, r"ブレーキ中のつり合い $\theta_0$", fontsize=8)
    save(fig_, "s09-q1-ans-1.svg" if ans else "s09-q1-2.svg")
@fig
def s09_q1_2(): _s09q1(False)
@fig
def s09_q1_ans1(): _s09q1(True)

@fig
def s09_q2_1():
    b = [rect(80, 60, 280, 14, fill="#999"), rect(80, 230, 280, 14, fill="#999"), text(370, 73, "極板 P", 12, jp=True), text(370, 243, "極板 Q", 12, jp=True)]
    b += [darrow(60, 74, 60, 230), text(42, 158, "d", 15)]
    b += [line(220, 40, 220, 60), line(220, 244, 220, 280), line(220, 40, 430, 40), line(220, 280, 430, 280), line(430, 40, 430, 130), battery_v(430, 130, 190), line(430, 190, 430, 280), text(445, 166, "V", 15)]
    b += [circle(220, 150, 6, fill="#c08030"), text(232, 145, "油滴", 12, jp=True), text(232, 162, "(半径 r)", 11, jp=True)]
    b += [rect(110, 140, 50, 20, fill="#ddd"), line(160, 150, 205, 150, 1, "3,3"), text(90, 135, "顕微鏡", 11, jp=True)]
    b += [circle(220, 66, 2, fill="black"), text(228, 58, "小さな穴", 10, jp=True)]
    svg("s09-q2-1.svg", 490, 300, b)

@fig
def s09_q3_1():
    b = [poly([(20, 330), (180, 330), (330, 90), (480, 330), (640, 330)], fill="#e9e3d6", sw=1.5)]
    b += [line(20, 330, 640, 330, 2), text(30, 350, "風上側の地表 (z = 0)", 12, jp=True), text(480, 350, "風下側の地表 (z = 0)", 12, jp=True)]
    b += [path("M60,315 C150,310 220,230 255,205", sw=2, dash="6,4"), arrow(254, 206, 262, 200, 2, 9)]
    b += [path("M262,200 C290,160 310,120 330,105", sw=2), arrow(325, 110, 332, 102, 2, 9)]
    b += [path("M332,102 C380,180 480,300 600,315", sw=2, dash="6,4"), arrow(595, 315, 604, 316, 2, 9)]
    b += [path("M235,210 q15,-25 40,-10 q20,-25 45,0 q25,0 15,20 z", fill="#f7f7f7", sw=1.2), text(250, 230, "雲", 12, jp=True)]
    b += [line(130, 207, 270, 207, 1, "3,3"), text(80, 212, "雲底", 11, jp=True)]
    b += [line(330, 90, 560, 90, 1, "3,3"), text(470, 84, "山頂 z = h", 11, jp=True)]
    b += [text(60, 300, "空気塊", 12, jp=True), arrow(600, 200, 600, 150, 1.4, 7), text(608, 165, "z", 15)]
    svg("s09-q3-1.svg", 660, 365, b)

def _s09q3(ans):
    fig_, ax = plt.subplots(figsize=(4.8, 4.0))
    ax.set_xlim(275, 312); ax.set_ylim(0, 3.3)
    ax.set_xticks(np.arange(275, 311, 5)); ax.set_xticks(np.arange(275, 311, 1), minor=True)
    ax.set_yticks(np.arange(0, 3.5, 0.5)); ax.set_yticks(np.arange(0, 3.3, 0.1), minor=True)
    ax.grid(which="major", color="0.6", lw=0.6); ax.grid(which="minor", color="0.9", lw=0.3)
    ax.set_xlabel("温度 $T$ [K]"); ax.set_ylabel("高さ $z$ [km]")
    if ans:
        G, Gp, T0, Td, h = 9.78e-3, 5.0e-3, 298.0, 288.0, 3.0e3
        zc = (T0 - Td)/G; Tc = Td; Th = Tc - Gp*(h - zc); Tl = Th + G*h
        ax.plot([T0, Tc], [0, zc/1e3], "k", lw=2, label="上昇 (風上)")
        ax.plot([Tc, Th], [zc/1e3, h/1e3], "k", lw=2)
        ax.plot([Th, Tl], [h/1e3, 0], "k--", lw=2, label="下降 (風下)")
        for T_, z_, lab, dx in [(T0, 0, "298 K", -5.0), (Tc, zc/1e3, "288 K, 1.0 km (雲底)", 0.6), (Th, h/1e3, "278 K, 3.0 km", 0.6), (Tl, 0, "307.5 K", 0.4)]:
            ax.plot(T_, z_, "ko", ms=4); ax.text(T_ + dx, z_ + 0.06, lab, fontsize=8)
        ax.legend(fontsize=8, loc="upper right")
        print(f"s09-q3 解答図: z_c={zc:.0f} m, 山頂 {Th:.2f} K, 風下 {Tl:.2f} K")
    save(fig_, "s09-q3-ans-1.svg" if ans else "s09-q3-2.svg")
@fig
def s09_q3_2(): _s09q3(False)
@fig
def s09_q3_ans1(): _s09q3(True)

# ======================= セット10 =======================
@fig
def s10_q1_1():
    b = [ground(40, 200, 520), ground(40, 60, 140, side="left")]
    b += [rect(40, 150, 50, 50, fill="#ccc"), text(58, 182, "A", 16), text(56, 140, "m", 14)]
    b += [spring_h(90, 300, 175, n=10), text(190, 158, "k", 15)]
    b += [rect(300, 150, 60, 50, fill="#999"), text(322, 182, "B", 16), text(320, 140, "M", 14)]
    b += [line(360, 120, 360, 145, 1, "3,3"), line(420, 120, 420, 145, 1, "3,3"), darrow(360, 130, 420, 130), text(384, 122, "d", 14), text(430, 125, "ばねが自然長のときの", 11, jp=True), text(430, 140, "B の位置からの縮み", 11, jp=True)]
    b += [arrow(40, 240, 120, 240, 1.4, 7), text(124, 245, "x", 14), text(30, 255, "O (壁)", 11, jp=True)]
    svg("s10-q1-1.svg", 600, 270, b)

def _s10q1(ans):
    fig_, ax = plt.subplots(figsize=(6.4, 3.4))
    # M = m, k/m = 1, d = 1, 自然長 ℓ = 3 (図の都合)
    l0, d = 3.0, 1.0; t1 = np.pi/2; w = np.sqrt(2.0); Tr = 2*np.pi/w
    ax.set_xlim(0, t1 + Tr + 0.2); ax.set_ylim(0, 8.0)
    xt = [0, t1, t1 + Tr/4, t1 + Tr/2, t1 + 3*Tr/4, t1 + Tr]
    ax.set_xticks(xt); ax.set_xticklabels(["0", "$t_1$", r"$t_1+\frac{T_r}{4}$", r"$t_1+\frac{T_r}{2}$", r"$t_1+\frac{3T_r}{4}$", "$t_1+T_r$"], fontsize=8)
    ax.set_yticks([0, l0 - d, l0]); ax.set_yticklabels(["0", r"$\ell-d$", r"$\ell$"])
    for v in xt[1:]: ax.axvline(v, color="0.85", lw=0.5)
    for v in [l0 - d, l0]: ax.axhline(v, color="0.85", lw=0.5)
    ax.set_xlabel("$t$", loc="right"); ax.set_ylabel("$x$", rotation=0, loc="top")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.text(0.1, 7.4, r"$m=M$ の場合 ($T_r$ は A が壁を離れた後の相対運動の周期)", fontsize=8)
    if ans:
        t = np.linspace(0, t1, 100); ax.plot(t, 0*t, "k", lw=2); ax.plot(t, l0 - d*np.cos(t), "k--", lw=2)
        v0 = d; vG = v0/2; u0 = v0/2   # 相対: 伸び s = (v0/w) sin w(t-t1)
        tt = np.linspace(0, Tr, 300); xG = (0 + l0)/2 + vG*tt
        s_ = (v0/w)*np.sin(w*tt)
        xA = xG - (l0 + s_)/2; xB = xG + (l0 + s_)/2
        ax.plot(t1 + tt, xA, "k", lw=2, label="A"); ax.plot(t1 + tt, xB, "k--", lw=2, label="B")
        ax.plot(t1 + tt, xG, color="0.5", lw=1, ls=":", label="重心")
        ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(0.0, 0.92))
    save(fig_, "s10-q1-ans-1.svg" if ans else "s10-q1-2.svg")
@fig
def s10_q1_2(): _s10q1(False)
@fig
def s10_q1_ans1(): _s10q1(True)

@fig
def s10_q2_1():
    b = [rect(260, 30, 200, 230, fill="#f3f3f3", sw=0)]
    for i in range(5):
        for j in range(6): b += [dot_B(282 + i*39, 52 + j*38)]
    b += [line(260, 20, 260, 270, 1, "5,4"), line(460, 20, 460, 270, 1, "5,4"), darrow(260, 285, 460, 285), text(355, 302, "w", 15)]
    b += [text(290, 20, "磁束密度 B (紙面の裏から表へ)", 11, jp=True)]
    b += [rect(70, 100, 100, 100, fill="none", sw=3), text(110, 155, "コイル", 12, jp=True), darrow(70, 215, 170, 215), text(115, 232, "a", 15)]
    b += [arrow(180, 150, 235, 150, 2.4, 10), text(195, 140, "v", 15), text(205, 144, "0", 10, italic=False)]
    b += [text(30, 92, "P", 14), text(172, 92, "Q", 14), arrow(480, 280, 530, 280, 1.4, 7), text(534, 285, "x", 14), text(470, 300, "(上から見た図)", 11, jp=True)]
    svg("s10-q2-1.svg", 560, 315, b)

def _s10q2(ans):
    fig_, ax = plt.subplots(figsize=(6.2, 3.2))
    tau = 1.0; v0, v1, v2 = 3.0, 2.0, 1.0   # 単位 B^2a^3/(mR) = 1, a = 1, w = 2
    t_in = tau*np.log(v0/v1); t_mid = (2 - 1)/v1; t_out = tau*np.log(v1/v2)
    ta = 0.5/v0; tb = ta + t_in; tc = tb + t_mid; td = tc + t_out
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xticks([ta, tb, tc, td]); ax.set_xticklabels(["$t_A$", "$t_B$", "$t_C$", "$t_D$"])
    ax.set_yticks([-3, -2, -1, 0, 1, 2, 3]); ax.set_yticklabels([r"$-3I_*$", r"$-2I_*$", r"$-I_*$", "0", r"$I_*$", r"$2I_*$", r"$3I_*$"])
    for v in [ta, tb, tc, td]: ax.axvline(v, color="0.8", lw=0.6, ls="--")
    for v in [-3, -2, -1, 1, 2, 3]: ax.axhline(v, color="0.9", lw=0.5)
    ax.set_xlim(0, td + 0.6); ax.set_ylim(-3.5, 3.5); ax.set_xlabel("$t$", loc="right"); ax.set_ylabel("$I$", rotation=0, loc="top")
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    if ans:
        t = np.linspace(ta, tb, 100); ax.plot(t, v0*np.exp(-(t - ta)/tau), "k", lw=2)
        ax.plot([0, ta], [0, 0], "k", lw=2); ax.plot([ta, ta], [0, 3], "k", lw=1, ls=":"); ax.plot([tb, tb], [2, 0], "k", lw=1, ls=":")
        ax.plot([tb, tc], [0, 0], "k", lw=2)
        t = np.linspace(tc, td, 100); ax.plot(t, -v1*np.exp(-(t - tc)/tau), "k", lw=2)
        ax.plot([tc, tc], [0, -2], "k", lw=1, ls=":"); ax.plot([td, td], [-1, 0], "k", lw=1, ls=":"); ax.plot([td, td + 0.6], [0, 0], "k", lw=2)
    save(fig_, "s10-q2-ans-1.svg" if ans else "s10-q2-2.svg")
@fig
def s10_q2_2(): _s10q2(False)
@fig
def s10_q2_ans1(): _s10q2(True)

@fig
def s10_q3_1():
    b = [rect(40, 250, 520, 18, fill="#ccc"), text(50, 290, "台 (熱膨張は無視できる)", 12, jp=True)]
    b += [rect(80, 200, 380, 14, fill="#dbe9f5"), text(90, 195, "ガラス板 1", 11, jp=True)]
    b += [rect(80, 214, 380, 36, fill="#ccc", sw=0.8)]
    ang = math.atan2(30, 380); b += [f'<g transform="rotate({-math.degrees(ang):.2f} 80 200)">' + rect(80, 186, 400, 14, fill="#dbe9f5") + '</g>', text(260, 160, "ガラス板 2", 11, jp=True)]
    b += [rect(462, 168, 20, 82, fill="#b0b0b0"), text(490, 220, "金属棒", 12, jp=True), text(490, 236, "(長さ ℓ", 12, jp=True), text(536, 240, "0", 10, italic=False), text(543, 236, ")", 12, jp=True)]
    b += [text(62, 205, "O", 14), darrow(80, 315, 472, 315), text(270, 335, "L", 15)]
    for k in range(5): b += [arrow(160 + k*60, 60, 160 + k*60, 150, 1.4, 7)]
    b += [text(190, 50, "真上から波長 λ の単色光を当て, 真上から観察", 12, jp=True)]
    b += [line(276, 300, 276, 330, 1, "3,3"), text(282, 304, "x = L/2 (印)", 11, jp=True)]
    svg("s10-q3-1.svg", 600, 345, b)
