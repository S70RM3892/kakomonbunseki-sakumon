# セット06〜10 の図（SVG）を作る。実行: python3 make_figures_s06-10.py（このフォルダで）
import math, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle, FancyArrowPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

plt.rcParams['font.family'] = 'IPAGothic'
plt.rcParams['svg.fonttype'] = 'path'
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 11
OUT = os.path.dirname(os.path.abspath(__file__))

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), format='svg', bbox_inches='tight')
    plt.close(fig)

def axes2d(ax, xl, yl, xlabel='x', ylabel='y'):
    ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.8)
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect('equal')
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel, rotation=0)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)

# ---------------- s06-q2 差の表 ----------------
def s06_q2():
    n = 6
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    for i in range(1, n+1):
        for j in range(1, n+1):
            d = abs(i-j)
            col = 'white' if i >= j else plt.cm.Blues(0.15 + 0.13*d)
            ax.add_patch(Rectangle((j-0.5, n-i+0.5), 1, 1, fc=col, ec='gray'))
            if i < j: ax.text(j, n-i+1, str(d), ha='center', va='center')
    ax.set_xlim(0.5, n+0.5); ax.set_ylim(0.5, n+0.5); ax.set_aspect('equal')
    ax.set_xticks(range(1, n+1)); ax.set_yticks(range(1, n+1)); ax.set_yticklabels(range(n, 0, -1))
    ax.set_xlabel('大きい方の番号 j'); ax.set_ylabel('小さい方 i')
    ax.set_title('n=6: 差 d の組は斜めに n−d 個並ぶ', fontsize=10)
    save(fig, 's06-q2-1.svg')

# ---------------- s06-q3 正八面体の断面 ----------------
def s06_q3():
    V = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], float)
    faces = []
    for sx in (1,-1):
        for sy in (1,-1):
            for sz in (1,-1):
                faces.append([V[0 if sx>0 else 1], V[2 if sy>0 else 3], V[4 if sz>0 else 5]])
    def section(k):
        pts = []
        import itertools
        for a, b in itertools.combinations(range(6), 2):
            P, Q = V[a], V[b]
            if np.dot(P, Q) == -1: continue
            fP, fQ = P.sum()-k, Q.sum()-k
            if abs(fP) < 1e-12: pts.append(P)
            if abs(fQ) < 1e-12: pts.append(Q)
            if fP*fQ < 0: pts.append(P + fP/(fP-fQ)*(Q-P))
        pts = np.unique(np.round(np.array(pts), 10), axis=0)
        c = pts.mean(axis=0); n = np.ones(3)/math.sqrt(3)
        e1 = np.array([1,-1,0])/math.sqrt(2); e2 = np.cross(n, e1)
        ang = np.arctan2((pts-c)@e2, (pts-c)@e1)
        return pts[np.argsort(ang)], e1, e2
    # 見取り図
    fig = plt.figure(figsize=(5, 5)); ax = fig.add_subplot(111, projection='3d')
    ax.add_collection3d(Poly3DCollection(faces, facecolor=(0.8,0.85,0.95,0.15), edgecolor='k', lw=0.7))
    P, _, _ = section(0.5)
    ax.add_collection3d(Poly3DCollection([P], facecolor=(0.95,0.5,0.3,0.7), edgecolor='firebrick', lw=1.5))
    for lab, p in [('(1,0,0)',(1.08,0,0)),('(0,1,0)',(0,1.1,0)),('(0,0,1)',(0,0,1.08))]:
        ax.text(*p, lab, fontsize=9)
    ax.set_xlim(-1,1); ax.set_ylim(-1,1); ax.set_zlim(-1,1); ax.set_box_aspect((1,1,1))
    ax.view_init(elev=18, azim=25); ax.set_axis_off()
    ax.set_title('k=1/2 の断面（橙）', fontsize=10)
    save(fig, 's06-q3-1.svg')
    # 断面の形（平面上）
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.2))
    for ax, k in zip(axs, [0, 0.5, 0.8, 1.0]):
        P, e1, e2 = section(k); c0 = np.ones(3)*k/3
        uv = np.array([[(p-c0)@e1, (p-c0)@e2] for p in P])
        ax.add_patch(Polygon(uv, closed=True, fc=(0.95,0.6,0.4,0.6), ec='firebrick', lw=1.5))
        # 立方体の断面としての正三角形 2 つ（補助）
        ax.plot(*np.vstack([uv, uv[:1]]).T, 'o', ms=3, color='firebrick')
        if len(uv) == 6:
            for i in range(6):
                m = (uv[i]+uv[(i+1)%6])/2; L = np.linalg.norm(uv[i]-uv[(i+1)%6])
                ax.text(m[0]*1.18, m[1]*1.18, '%.2f' % L, fontsize=8, ha='center', va='center')
        ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.1,1.1); ax.set_aspect('equal'); ax.axis('off')
        S = math.sqrt(3)/4*(3-k*k)
        ax.set_title('k=%s  S=%.3f' % ({0:'0',0.5:'1/2',0.8:'0.8',1.0:'1'}[k], S), fontsize=10)
    fig.suptitle('断面の形（平面 x+y+z=k 上で見た図）: 辺の長さは (1−k)/√2 と (1+k)/√2 が交互, k=1 で正三角形', fontsize=10)
    save(fig, 's06-q3-2.svg')
    # 立方体への言い換え
    fig = plt.figure(figsize=(5, 5)); ax = fig.add_subplot(111, projection='3d')
    k = 0.5; lo, hi = (k-1)/2, (k+1)/2
    import itertools
    cube = [(x,y,z) for x in (lo,hi) for y in (lo,hi) for z in (lo,hi)]
    for a, b in itertools.combinations(cube, 2):
        if sum(abs(np.array(a)-np.array(b)) > 1e-9) == 1:
            ax.plot(*zip(a, b), color='steelblue', lw=1)
    ax.add_collection3d(Poly3DCollection(faces, facecolor=(0.8,0.85,0.95,0.08), edgecolor='gray', lw=0.5))
    P, _, _ = section(k)
    ax.add_collection3d(Poly3DCollection([P], facecolor=(0.95,0.5,0.3,0.7), edgecolor='firebrick', lw=1.5))
    ax.set_xlim(-1,1); ax.set_ylim(-1,1); ax.set_zlim(-1,1); ax.set_box_aspect((1,1,1))
    ax.view_init(elev=18, azim=25); ax.set_axis_off()
    ax.set_title('平面上では八面体 = 1 辺 1 の立方体（青）\n(k−1)/2 ≦ x, y, z ≦ (k+1)/2', fontsize=10)
    save(fig, 's06-q3-3.svg')

# ---------------- s06-q4 状態の図 ----------------
def s06_q4():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axis('off')
    pos = {'00': (0, 1), '10': (2.4, 1.9), '01': (2.4, 1), '11': (2.4, 0.1)}
    lab = {'00': '(偶,偶)\n平方', '10': '(奇,偶)', '01': '(偶,奇)', '11': '(奇,奇)'}
    for s, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), 0.42 if s == '00' else 0.36, fc='#fde3c8' if s == '00' else '#e3ecf7', ec='k'))
        ax.text(x, y, lab[s], ha='center', va='center', fontsize=7.5 if s == '00' else 9)
    for s, face in [('10', '2'), ('01', '3'), ('11', '6')]:
        x, y = pos[s]
        ax.add_patch(FancyArrowPatch((x-0.36, y), (0.36, 1+(y-1)*0.3), arrowstyle='<->', mutation_scale=12, color='firebrick'))
        ax.text((x)/2+0.1, (y+1)/2+0.12, '目 ' + face, color='firebrick', fontsize=9)
    ax.text(3.2, 1.75, '2 の指数, 3 の指数の偶奇の組\n（5 の目を除く 5 面: 1,2,3,4,6）\n\n・どの状態でも 1 と 4 で「その場」\n・(偶,偶)以外の状態から\n  (偶,偶)へ戻す目はちょうど 1 つ', fontsize=9, va='top')
    ax.set_xlim(-0.6, 6.4); ax.set_ylim(-0.4, 2.4); ax.set_aspect('equal')
    save(fig, 's06-q4-1.svg')

# ---------------- s06-q5 法線 ----------------
def s06_q5():
    fig, ax = plt.subplots(figsize=(6, 5))
    x = np.linspace(-2.2, 2.2, 400); ax.plot(x, x**2, 'k', lw=1.5)
    for t, col, lab in [(0.5, 'firebrick', 't=1/2（面積最小）'), (1/math.sqrt(2), 'steelblue', 't=1/√2（PQ 最短）')]:
        s = -t - 1/(2*t)
        xs = np.linspace(s, t, 200); yl = t*t - (xs-t)/(2*t)
        ax.plot(np.linspace(s-0.2, t+0.3, 10), t*t-(np.linspace(s-0.2, t+0.3, 10)-t)/(2*t), color=col, lw=1.2, label=lab)
        if t == 0.5: ax.fill_between(xs, xs**2, yl, color=col, alpha=0.2)
        ax.plot([t, s], [t*t, s*s], 'o', color=col, ms=4)
    ax.annotate('P(1/2, 1/4)', (0.5, 0.25), (0.8, 0.0), fontsize=9)
    ax.annotate('Q(−3/2, 9/4)', (-1.5, 2.25), (-2.2, 2.9), fontsize=9)
    ax.text(-0.75, 0.55, 'S=4/3', color='firebrick')
    axes2d(ax, (-2.4, 2.4), (-0.3, 4.2)); ax.legend(loc='upper right', fontsize=9)
    ax.set_title('y=x² と P における法線', fontsize=10)
    save(fig, 's06-q5-1.svg')

# ---------------- s06-q6 e^x/x^3 ----------------
def s06_q6():
    fig, ax = plt.subplots(figsize=(6, 4))
    x = np.linspace(0.6, 6.5, 500); g = np.exp(x)/x**3
    ax.plot(x, g, 'k', lw=1.5, label=r'$y=e^x/x^3$')
    m = math.e**3/27
    ax.axhline(1, color='firebrick', lw=1, ls='--'); ax.text(0.15, 1.05, 'k=1', color='firebrick')
    ax.axhline(m, color='steelblue', lw=1, ls=':'); ax.text(0.15, m-0.13, 'k=e³/27≈0.744', color='steelblue', fontsize=9)
    for xv, lab in [(4, r'$g(4)=e^4/64<1$'), (5, r'$g(5)=e^5/125>1$')]:
        ax.plot(xv, math.exp(xv)/xv**3, 'o', color='k', ms=4); ax.text(xv+0.1, math.exp(xv)/xv**3-(0.25 if xv == 4 else -0.05), lab, fontsize=9)
    ax.plot(3, m, 'o', color='steelblue', ms=4); ax.text(2.6, m-0.2, '(3, e³/27)', fontsize=9, color='steelblue')
    ax.plot([1.857, 4.536], [1, 1], 's', color='firebrick', ms=4)
    ax.text(1.75, 1.08, 'α', color='firebrick'); ax.text(4.45, 1.08, 'β', color='firebrick')
    ax.set_xlim(0, 6.6); ax.set_ylim(0, 2.5); ax.set_xlabel('x'); ax.set_ylabel('y', rotation=0)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.set_title(r'$k=e^x/x^3$ と定数分離（共有点の個数 = 解の個数）', fontsize=10)
    save(fig, 's06-q6-1.svg')

# ---------------- s07 ----------------
def s07_q1():
    fig, ax = plt.subplots(figsize=(6, 3.4))
    x = np.linspace(0, math.pi, 400)
    ax.plot(x, x*np.sin(x)**2, 'k', lw=1.5, label='y = x sin²x')
    ax.plot(x, (math.pi-x)*np.sin(x)**2, 'steelblue', lw=1.2, ls='--', label='y = (π−x) sin²x')
    ax.plot(x, math.pi*np.sin(x)**2/2, 'firebrick', lw=1, ls=':', label='平均 (π/2) sin²x')
    ax.set_xticks([0, math.pi/2, math.pi]); ax.set_xticklabels(['0', 'π/2', 'π'])
    ax.legend(fontsize=9, loc='upper left'); ax.set_title('x → π−x で入れ替わる 2 曲線（面積は等しい）', fontsize=10)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's07-q1-1.svg')

def s07_q2():
    # 平面 ABC に垂直で中心を通る平面での断面（模式図）
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    R = 3; d = math.sqrt(3)
    t = np.linspace(0, 2*math.pi, 400); ax.plot(R*np.cos(t), R*np.sin(t), 'k', lw=1.3)
    w = math.sqrt(R*R-d*d)
    ax.plot([-4, 4], [d, d], color='firebrick', lw=1.5); ax.text(3.2, d+0.15, '平面 ABC', color='firebrick')
    ax.plot([-w, w], [d, d], 'o', color='firebrick', ms=4)
    ax.text(-1.2, d+0.55, '断面の円（A, B, C を通る）', fontsize=8.5, color='firebrick', ha='center')
    ax.plot(0, 0, 'o', color='steelblue'); ax.text(0.12, -0.25, '中心 (1,2,3)', color='steelblue', fontsize=9)
    ax.plot(0, -R, 'o', color='k'); ax.text(0.15, -R-0.35, 'P（平面から最も遠い点）', fontsize=9)
    ax.annotate('', (0, d), (0, 0), arrowprops=dict(arrowstyle='<->', color='steelblue')); ax.text(-0.75, d/2, '√3', color='steelblue')
    ax.annotate('', (-0.9, -R), (-0.9, d), arrowprops=dict(arrowstyle='<->', color='k')); ax.text(-2.0, -0.8, '高さ\n3+√3', fontsize=9)
    ax.set_xlim(-4.2, 4.6); ax.set_ylim(-3.8, 3.4); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('中心を通り平面 ABC に垂直な平面で切った図', fontsize=10)
    save(fig, 's07-q2-1.svg')

def s07_q5():
    fig, ax = plt.subplots(figsize=(6.2, 2.6)); ax.axis('off')
    pos = {'S': (0, 0), 'H': (2.6, 0), 'E': (5.2, 0)}
    lab = {'S': '状態 0\n(直前が裏\nまたは開始)', 'H': '状態 1\n(直前が表)', 'E': '終了\n(HH)'}
    for s, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), 0.62, fc='#e3ecf7' if s != 'E' else '#fde3c8', ec='k'))
        ax.text(x, y, lab[s], ha='center', va='center', fontsize=8.5)
    ax.add_patch(FancyArrowPatch((0.62, 0.15), (1.98, 0.15), arrowstyle='->', mutation_scale=12))
    ax.text(1.3, 0.3, '表 1/2', ha='center', fontsize=9)
    ax.add_patch(FancyArrowPatch((1.98, -0.15), (0.62, -0.15), arrowstyle='->', mutation_scale=12))
    ax.text(1.3, -0.45, '裏 1/2', ha='center', fontsize=9)
    ax.add_patch(FancyArrowPatch((3.22, 0), (4.58, 0), arrowstyle='->', mutation_scale=12)); ax.text(3.9, 0.15, '表 1/2', ha='center', fontsize=9)
    ax.add_patch(FancyArrowPatch((-0.3, 0.6), (0.3, 0.6), connectionstyle='arc3,rad=-1.8', arrowstyle='->', mutation_scale=12))
    ax.text(0, 1.15, '裏 1/2', ha='center', fontsize=9)
    ax.set_xlim(-1, 6); ax.set_ylim(-1, 1.5); ax.set_aspect('equal')
    save(fig, 's07-q5-1.svg')

def s07_q6():
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    th = np.linspace(0, 2*math.pi, 500)
    ax.plot(th-np.sin(th), 1-np.cos(th), 'k', lw=1.5)
    t0 = 2*math.pi/3; xP = t0-math.sin(t0); yP = 1-math.cos(t0); m = 1/math.sqrt(3); x0 = xP - yP/m
    xs = np.linspace(x0-0.3, xP+1.5, 10); ax.plot(xs, yP+m*(xs-xP), 'firebrick', lw=1.2, label='接線 ℓ')
    # 領域
    tt = np.linspace(0, t0, 200)
    poly = [(x0, 0), (0, 0)] + list(zip(tt-np.sin(tt), 1-np.cos(tt))) + [(xP, yP)]
    ax.add_patch(Polygon(poly, closed=True, fc=(0.95,0.5,0.3,0.35), ec='none'))
    ax.plot(xP, yP, 'o', color='firebrick', ms=4); ax.text(xP+0.05, yP+0.1, 'P(2π/3−√3/2, 3/2)', fontsize=9)
    ax.text(x0-0.1, -0.25, '2π/3−2√3', fontsize=9, ha='center')
    ax.text(2*math.pi, -0.25, '2π', fontsize=9); ax.text(-0.15, -0.25, 'O', fontsize=9)
    tq = np.linspace(0, 2*math.pi/3, 2); ax.text(0.15, 0.75, '弧 OP\n長さ 2', fontsize=9)
    ax.text(5.0, 1.8, '弧全体の長さ 8', fontsize=9)
    ax.text(-1.0, 0.45, '面積 9√3/4 − π', color='firebrick', fontsize=9)
    axes2d(ax, (-1.9, 6.6), (-0.4, 2.4)); ax.legend(fontsize=9, loc='upper right')
    save(fig, 's07-q6-1.svg')

# ---------------- s08 ----------------
def s08_q1():
    fig, ax = plt.subplots(figsize=(5.4, 3.6))
    x = np.linspace(0, 1, 300); f = lambda t: (1+t)/(1+t*t)
    ax.plot(x, f(x), 'k', lw=1.5, label='y=(1+x)/(1+x²)')
    n = 8
    for k in range(1, n+1):
        ax.add_patch(Rectangle(((k-1)/n, 0), 1/n, f(k/n), fc=(0.3,0.5,0.8,0.25), ec='steelblue', lw=0.6))
    ax.set_xlim(0, 1.05); ax.set_ylim(0, 1.35); ax.legend(fontsize=9, loc='lower left')
    ax.set_title('Σ (n+k)/(n²+k²) = (1/n) Σ f(k/n)（n=8 の長方形）', fontsize=10)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's08-q1-1.svg')

def s08_q2():
    fig, ax = plt.subplots(figsize=(5.6, 3.6))
    x = np.linspace(0, 3.2, 400)
    ax.plot(x, np.sin(x), 'k', lw=1.8, label='sin x')
    ax.plot(x, x-x**3/6, 'steelblue', ls='--', label='x − x³/6')
    ax.plot(x, x-x**3/6+x**5/120, 'firebrick', ls=':', label=r'$x-x^3/6+x^5/120$')
    ax.plot(x, x, 'gray', lw=0.8, label='x')
    ax.set_ylim(-0.6, 1.6); ax.legend(fontsize=9); ax.set_title('sin x を上下から挟む多項式', fontsize=10)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's08-q2-1.svg')

def s08_q3():
    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    w = (1+1j)/2; z = [0j]
    for _ in range(30): z.append(w*z[-1]+1)
    al = 1+1j
    for i in range(10):
        ax.add_patch(Polygon([(al.real, al.imag), (z[i].real, z[i].imag), (z[i+1].real, z[i+1].imag)], fc=plt.cm.Oranges(0.2+0.06*i), ec='none', alpha=0.6))
    zz = np.array(z); ax.plot(zz.real, zz.imag, 'k.-', lw=1, ms=4)
    for i in range(5): ax.text(z[i].real+0.03, z[i].imag-0.1, r'$z_%d$' % (i+1), fontsize=10)
    ax.plot(1, 1, 'o', color='firebrick'); ax.text(1.04, 1.06, 'α=1+i', color='firebrick')
    axes2d(ax, (-0.2, 1.8), (-0.3, 1.8), 'Re', 'Im')
    ax.set_title(r'$z_{n+1}-\alpha=\frac{1+i}{2}(z_n-\alpha)$: 45° 回転して 1/√2 倍', fontsize=10)
    save(fig, 's08-q3-1.svg')

def s08_q4():
    def N(n): return sum(1 for y in range(n//5+1) if (n-5*y) % 3 == 0)
    fig, ax = plt.subplots(figsize=(8, 2.8))
    for row in range(4):
        for r in range(15):
            n = 15*row + r; v = N(n)
            ax.add_patch(Rectangle((r, 3-row), 1, 1, fc=plt.cm.YlOrRd(0.12+0.2*v) if v else '#d9d9d9', ec='white'))
            tc = 'white' if v >= 3 else 'k'
            ax.text(r+0.5, 3-row+0.62, str(n), ha='center', fontsize=7.5, color=tc)
            ax.text(r+0.5, 3-row+0.22, str(v), ha='center', fontsize=9, weight='bold', color=tc)
    ax.set_xlim(0, 15); ax.set_ylim(0, 4); ax.axis('off')
    ax.set_title('上: n, 下(太字): N(n)。灰色は N(n)=0。1 段下がる（n+15）と N が 1 増える', fontsize=10)
    save(fig, 's08-q4-1.svg')

def s08_q5():
    fig = plt.figure(figsize=(5.4, 4.8)); ax = fig.add_subplot(111, projection='3d')
    p, q, r = 3, 2, 1
    import itertools
    box = [(x, y, z) for x in (0, p) for y in (0, q) for z in (0, r)]
    for a, b in itertools.combinations(box, 2):
        if sum(np.array(a) != np.array(b)) == 1: ax.plot(*zip(a, b), color='lightgray', lw=1)
    D, A, B, C = (0,0,0), (0,q,r), (p,0,r), (p,q,0)
    faces = [[A,B,C],[D,A,B],[D,B,C],[D,C,A]]
    ax.add_collection3d(Poly3DCollection(faces, facecolor=(0.95,0.6,0.4,0.35), edgecolor='firebrick', lw=1.3))
    for P, n in zip([D, A, B, C], 'DABC'): ax.text(*(np.array(P)+np.array([0.05,0.05,0.08])), n, fontsize=11)
    ax.text(p/2, -0.35, 0, 'p', color='steelblue'); ax.text(p+0.15, q/2, 0, 'q', color='steelblue'); ax.text(p+0.1, q+0.05, r/2, 'r', color='steelblue')
    ax.set_box_aspect((p, q, r*1.4)); ax.view_init(elev=22, azim=-60); ax.set_axis_off()
    ax.set_title('直方体の 1 つおきの 4 頂点 = 等面四面体\n対辺の組 = 3 組の面の対角線', fontsize=10)
    save(fig, 's08-q5-1.svg')

def s08_q6():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.2), gridspec_kw={'width_ratios': [1.3, 1]})
    ax = axs[0]; ax.axis('off')
    for i, r in enumerate([0, 2, 4, 6, 8, 10]):
        ax.add_patch(Circle((1.6*i, 0), 0.42, fc='#fde3c8' if r == 4 else '#e3ecf7', ec='k')); ax.text(1.6*i, 0, '赤%d' % r, ha='center', va='center', fontsize=9)
    ax.add_patch(FancyArrowPatch((3.2+0.42, 0.25), (4.8-0.42, 0.25), arrowstyle='->', connectionstyle='arc3,rad=-0.5', mutation_scale=10))
    ax.text(4.0, 0.75, '白白 15/45', ha='center', fontsize=8.5)
    ax.add_patch(FancyArrowPatch((3.2-0.42, -0.25), (1.6+0.42, -0.25), arrowstyle='->', connectionstyle='arc3,rad=-0.5', mutation_scale=10))
    ax.text(2.4, -0.85, '赤赤 6/45', ha='center', fontsize=8.5)
    ax.text(3.2, -1.25, '赤白 24/45 は個数そのまま', ha='center', fontsize=8.5)
    ax.set_xlim(-0.6, 8.6); ax.set_ylim(-1.5, 1.2); ax.set_aspect('equal')
    ax.set_title('赤 4 個の状態からの推移（例）', fontsize=10)
    ax = axs[1]; n = np.arange(0, 11); ax.plot(n, 5-(3/5)**n, 'o-', color='firebrick', ms=4, label=r'$E_n=5-(3/5)^n$')
    ax.axhline(5, color='gray', ls='--', lw=0.8); ax.set_xlabel('n'); ax.set_ylim(3.8, 5.2); ax.legend(fontsize=9)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's08-q6-1.svg')

# ---------------- s09 ----------------
def s09_q1():
    fig, ax = plt.subplots(figsize=(4.4, 4.4))
    t = np.linspace(0, math.pi/2, 200); ax.plot(2*np.cos(t), 2*np.sin(t), 'k', lw=1.5)
    ax.add_patch(Polygon([(0, 0), (1, 0), (1, math.sqrt(3))], fc=(0.3,0.5,0.8,0.3), ec='steelblue'))
    tt = np.linspace(math.pi/3, math.pi/2, 50)
    ax.add_patch(Polygon([(0, 0)] + list(zip(2*np.cos(tt), 2*np.sin(tt))), fc=(0.95,0.5,0.3,0.35), ec='firebrick'))
    ax.text(0.6, 0.45, '三角形\n√3/2', fontsize=9, color='steelblue'); ax.text(0.15, 1.4, '扇形\nπ/3', fontsize=9, color='firebrick')
    ax.text(1.03, 1.75, '(1, √3)', fontsize=9); ax.text(0.95, -0.2, '1', fontsize=9); ax.text(1.95, -0.2, '2', fontsize=9)
    axes2d(ax, (-0.2, 2.3), (-0.3, 2.3)); ax.set_title(r'$\int_0^1\sqrt{4-x^2}\,dx$ = 扇形 + 三角形', fontsize=10)
    save(fig, 's09-q1-1.svg')

def s09_q3():
    fig = plt.figure(figsize=(5.4, 5)); ax = fig.add_subplot(111, projection='3d')
    O = np.zeros(3); A = np.array([1, 0, 0.]); B = np.array([0.5, math.sqrt(3)/2, 0]); C = np.array([0.5, math.sqrt(3)/6, math.sqrt(6)/3])
    # O を上に見せるため z を反転させた配置: O を頂点にする
    T = lambda v: np.array([v[0], v[1], -v[2]]) + np.array([0, 0, math.sqrt(6)/3])
    O2, A2, B2, C2 = T(C), T(A), T(B), T(O)  # 見やすさのため置き換え: 頂点 O を上
    O2 = np.array([0.5, math.sqrt(3)/6, math.sqrt(6)/3]); A2 = np.array([0, 0, 0.]); B2 = np.array([1, 0, 0.]); C2 = np.array([0.5, math.sqrt(3)/2, 0])
    for a, b in [(O2,A2),(O2,B2),(O2,C2),(A2,B2),(B2,C2),(C2,A2)]: ax.plot(*zip(a, b), color='k', lw=1)
    P = O2 + (A2-O2)/2; Q = O2 + 2*(B2-O2)/3; R = O2 + 2*(C2-O2)/5
    G = (A2+B2+C2)/3; X = (O2+G)/2
    ax.add_collection3d(Poly3DCollection([[P, Q, R]], facecolor=(0.95,0.5,0.3,0.45), edgecolor='firebrick'))
    ax.plot(*zip(O2, G), color='steelblue', ls='--')
    for v, n in [(O2,'O'),(A2,'A'),(B2,'B'),(C2,'C'),(P,'P'),(Q,'Q'),(R,'R'),(G,'G'),(X,'X')]:
        ax.scatter(*v, color='k', s=8); ax.text(*(v+np.array([0.02,0.02,0.03])), n)
    ax.set_box_aspect((1,1,0.85)); ax.view_init(elev=18, azim=-10); ax.set_axis_off()
    ax.set_title('OP:PA=1:1, OQ:QB=2:1, OR:RC=2:3, X は OG の中点', fontsize=10)
    save(fig, 's09-q3-1.svg')

def s09_q4():
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    x = np.linspace(0, math.pi/2, 300)
    for n in [1, 2, 4, 8, 16, 32]: ax.plot(x, np.sin(x)**n, lw=1.2, label='n=%d' % n)
    ax.set_xticks([0, math.pi/4, math.pi/2]); ax.set_xticklabels(['0', 'π/4', 'π/2'])
    ax.legend(fontsize=8, ncol=2); ax.set_title(r'$\sin^n x$ のグラフ: n が大きいほど面積は小さい（J の被積分関数は x=cos θ で $\sin^{n}\theta$ 型に）', fontsize=9)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's09-q4-1.svg')

def s09_q6():
    fig, ax = plt.subplots(figsize=(6.2, 5.2))
    y = np.linspace(-3, 3, 400)
    for sgn in (1, -1): ax.plot(sgn*2*np.sqrt(1+y**2), y, 'k', lw=1.5)
    x = np.linspace(-4.5, 4.5, 10); ax.plot(x, x/2, 'gray', ls='--', lw=0.8); ax.plot(x, -x/2, 'gray', ls='--', lw=0.8)
    t = np.linspace(0, 2*math.pi, 400); ax.plot(math.sqrt(3)*np.cos(t), math.sqrt(3)*np.sin(t), color='firebrick', lw=2, label='軌跡 x²+y²=3')
    a, b = 2*math.sqrt(15)/5, math.sqrt(15)/5
    for sx in (1, -1):
        for sy in (1, -1): ax.plot(sx*a, sy*b, 'o', mfc='white', mec='firebrick', ms=7, mew=1.5)
    ax.text(a+0.1, b+0.2, '(2√15/5, √15/5)\n除く', fontsize=8.5, color='firebrick')
    # 例: P=(0,√3) から傾き ±1 の接線（c²=4·1−1=3）
    xx = np.linspace(-3.5, 3.5, 10); ax.plot(xx, xx+math.sqrt(3), 'steelblue', lw=0.9); ax.plot(xx, -xx+math.sqrt(3), 'steelblue', lw=0.9)
    ax.text(0.1, 2.05, 'P(0,√3) からの\n直交する接線', fontsize=8.5, color='steelblue')
    axes2d(ax, (-4.5, 4.5), (-3, 3.2)); ax.legend(fontsize=9, loc='lower right')
    ax.set_title('双曲線 x²/4 − y² = 1, 漸近線 y=±x/2（破線）', fontsize=10)
    save(fig, 's09-q6-1.svg')

# ---------------- s10 ----------------
def s10_q1():
    fig, ax = plt.subplots(figsize=(5.6, 3.6))
    x = np.linspace(1.2, 7, 400); ax.plot(x, np.log(x)/x, 'k', lw=1.5, label='y = log x / x')
    for v, lab in [(math.e, 'e'), (3, '3'), (math.pi, 'π')]:
        ax.plot(v, math.log(v)/v, 'o', ms=4); ax.text(v+{'e':-0.15,'3':0.0,'π':0.15}[lab], math.log(v)/v+0.004, lab, ha='center')
    ax.axvline(math.e, color='gray', ls=':', lw=0.8)
    ax.set_ylim(0.12, 0.39); ax.set_title('x>e で減少: f(e) > f(3) > f(π)', fontsize=10); ax.legend(fontsize=9, loc='lower right')
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's10-q1-1.svg')

def s10_q3():
    fig, ax = plt.subplots(figsize=(4.4, 4.2))
    p = np.linspace(0, 1, 300); ax.plot(p, 10*p**3-15*p**4+6*p**5, 'firebrick', lw=1.6, label='P(p)')
    ax.plot(p, p, 'gray', ls='--', lw=1, label='y=p')
    ax.fill_between(p, p, 10*p**3-15*p**4+6*p**5, where=p > 0.5, color='firebrick', alpha=0.15)
    ax.set_aspect('equal'); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.legend(fontsize=9)
    ax.set_xlabel('p'); ax.set_title('P(p) > p ⇔ 1/2 < p < 1', fontsize=10)
    save(fig, 's10-q3-1.svg')

def s10_q4():
    fig = plt.figure(figsize=(5.2, 5.2)); ax = fig.add_subplot(111, projection='3d')
    z = np.linspace(0, 2, 40); th = np.linspace(0, 2*math.pi, 60); Z, TH = np.meshgrid(z, th)
    Rr = np.sqrt(1.25*Z**2-4*Z+4)
    ax.plot_surface(Rr*np.cos(TH), Rr*np.sin(TH), Z, color='lightsteelblue', alpha=0.35, lw=0)
    ax.plot([2, 0], [0, 1], [0, 2], color='firebrick', lw=2.5); ax.text(2.05, 0, 0, 'A(2,0,0)', fontsize=9); ax.text(0, 1.05, 2.05, 'B(0,1,2)', fontsize=9)
    ax.plot([0, 0], [0, 0], [-0.2, 2.4], 'k', lw=1); ax.text(0, 0, 2.45, 'z', fontsize=10)
    ax.set_box_aspect((1, 1, 0.8)); ax.view_init(elev=18, azim=30); ax.set_axis_off()
    ax.set_title('線分 AB の回転面（くびれは z=8/5）', fontsize=10)
    save(fig, 's10-q4-1.svg')
    fig, ax = plt.subplots(figsize=(4.8, 4))
    zz = np.linspace(0, 2, 200); r = np.sqrt(1.25*zz**2-4*zz+4)
    ax.fill_betweenx(zz, -r, r, color='lightsteelblue', alpha=0.5)
    ax.plot(r, zz, 'k', lw=1.4); ax.plot(-r, zz, 'k', lw=1.4)
    ax.plot([0, 2/math.sqrt(5)], [1.6, 1.6], color='firebrick'); ax.text(0.05, 1.67, 'z=8/5 で幅最小 |x|≦2/√5', color='firebrick', fontsize=8.5)
    ax.text(1.55, 0.55, '境界は双曲線\nx² − (5/4)(z−8/5)² = 4/5', fontsize=8.5)
    ax.set_xlabel('x'); ax.set_ylabel('z', rotation=0)
    ax.set_title('平面 y=0 による断面: x² ≦ (5/4)z² − 4z + 4, 0≦z≦2', fontsize=9)
    ax.set_aspect('equal')
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's10-q4-2.svg')

def s10_q5():
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    n = np.arange(1, 21); a = (1+1/n)**n
    ax.plot(n, a, 'o-', color='firebrick', ms=4, label=r'$a_n=(1+1/n)^n$'); ax.plot(n, 3-1/n, 's--', color='steelblue', ms=3, label='3 − 1/n')
    ax.axhline(math.e, color='gray', ls=':', lw=0.8); ax.text(20.3, math.e, 'e', fontsize=9)
    ax.set_xlabel('n'); ax.set_xticks([1, 5, 10, 15, 20]); ax.legend(fontsize=9); ax.set_ylim(1.9, 3.05)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    save(fig, 's10-q5-1.svg')

def s10_q6():
    s = 4/math.sqrt(5)
    fig, axs = plt.subplots(1, 2, figsize=(9, 4.4))
    ax = axs[0]
    ax.add_patch(Rectangle((0, 0), s, s, fc='none', ec='k', lw=1.5))
    for cy, col in [(s/4, 'steelblue'), (3*s/4, 'firebrick')]:
        ax.add_patch(Circle((s/2, cy), 1, fc=col, alpha=0.15, ec=col))
        ax.plot(s/2, cy, '+', color=col)
    ax.plot([0, s], [0, s/2], color='steelblue', ls=':'); ax.text(0.15, 0.35, '直径 2', color='steelblue', fontsize=9)
    ax.text(s/2, -0.3, '4/√5', ha='center')
    ax.set_xlim(-1, s+1); ax.set_ylim(-1, s+1); ax.set_aspect('equal'); ax.axis('off'); ax.set_title('1 辺 4/√5 は覆える', fontsize=10)
    ax = axs[1]; s2 = 1.9
    ax.add_patch(Rectangle((0, 0), s2, s2, fc='none', ec='k', lw=1.5))
    pts = {'A': (0, 0), 'B': (s2, 0), 'C': (s2, s2), 'D': (0, s2), 'E': (s2/2, 0), 'H': (0, s2/2)}
    for k, (x, y) in pts.items():
        ax.plot(x, y, 'o', color='k', ms=4); ax.text(x+(0.08 if x >= s2/2 else -0.2), y+(0.08 if y >= s2/2 else -0.22), k)
    ax.plot([0, s2], [s2/2, 0], color='firebrick', lw=1.2); ax.plot([0, s2], [s2/2, s2], color='firebrick', lw=1.2)
    ax.text(s2*0.55, s2*0.17, 'HB', color='firebrick', fontsize=9); ax.text(s2*0.55, s2*0.8, 'HC', color='firebrick', fontsize=9)
    ax.plot([0, s2], [0, s2], color='gray', lw=0.6, ls='--'); ax.plot([0, s2], [s2, 0], color='gray', lw=0.6, ls='--')
    ax.text(s2/2, -0.45, 'HB = HC = ED = EC = (√5/2)s > 2', ha='center', fontsize=9, color='firebrick')
    ax.set_xlim(-0.6, s2+0.6); ax.set_ylim(-0.7, s2+0.6); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('s>4/√5: A,C と B,D は別の円板。\n{A,B},{C,D} なら H が, {A,D},{B,C} なら E が覆えない', fontsize=9)
    save(fig, 's10-q6-1.svg')

if __name__ == '__main__':
    for f in [s06_q2, s06_q3, s06_q4, s06_q5, s06_q6, s07_q1, s07_q2, s07_q5, s07_q6,
              s08_q1, s08_q2, s08_q3, s08_q4, s08_q5, s08_q6, s09_q1, s09_q3, s09_q4, s09_q6,
              s10_q1, s10_q3, s10_q4, s10_q5, s10_q6]:
        f(); print('ok', f.__name__)
