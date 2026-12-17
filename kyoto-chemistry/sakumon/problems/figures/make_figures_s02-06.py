# セット02〜06 の図(SVG)を生成する。  python3 make_figures_s02-06.py
# 既存の make_figures.py(セット01用)とは独立。補助関数は同じ書き方にそろえてある。
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = 'font-family="Latin Modern Roman, IPAexMincho, IPAGothic, serif"'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def rich(s, fs):
    """'CH_2OH' や 'O^{2-}' を下付き・上付きにする(dy で上下させるので cairosvg でも崩れない)。"""
    segs, i, buf = [], 0, ''
    while i < len(s):
        c = s[i]
        if c in '_^' and i + 1 < len(s):
            if buf:
                segs.append((buf, 0))
                buf = ''
            if s[i + 1] == '{':
                k = s.index('}', i)
                tok, i = s[i + 2:k], k + 1
            else:
                tok, i = s[i + 1], i + 2
            segs.append((tok, 1 if c == '_' else -1))
        else:
            buf += c
            i += 1
    if buf:
        segs.append((buf, 0))
    out, cur = '', 0.0
    for tok, k in segs:
        target = {0: 0.0, 1: fs * 0.28, -1: -fs * 0.38}[k]
        dy = target - cur
        cur = target
        size = f' font-size="{fs * 0.7:.1f}"' if k else ''
        if abs(dy) < 1e-9 and not k:
            out += esc(tok)
        else:
            out += f'<tspan dy="{dy:.1f}"{size}>{esc(tok)}</tspan>'
    return out


def tw(s, fs):
    w, i = 0.0, 0
    while i < len(s):
        c = s[i]
        if c in '_^' and i + 1 < len(s):
            if s[i + 1] == '{':
                k = s.index('}', i)
                w += 0.36 * (k - i - 2)
                i = k + 1
            else:
                w += 0.36
                i += 2
            continue
        w += 1.0 if ord(c) > 0x2E80 else (0.75 if c in 'OHCRNSPM' else 0.5)
        i += 1
    return w * fs


def text(x, y, s, fs=17, anchor='middle', extra=''):
    if ('_' in s or '^' in s) and anchor != 'start':
        x -= tw(s, fs) / (2 if anchor == 'middle' else 1)
        anchor = 'start'
    return f'<text x="{x:.1f}" y="{y + fs * 0.34:.1f}" font-size="{fs}" text-anchor="{anchor}" {extra}>{rich(s, fs)}</text>'


def line(x1, y1, x2, y2, w=1.3, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{w}" {extra}/>'


def poly(pts, w=1.5, extra='', close=False, fill='none'):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + (' Z' if close else '')
    return f'<path d="{d}" fill="{fill}" stroke="#000" stroke-width="{w}" {extra}/>'


def circle(x, y, r, fill='#fff', w=1.2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="#000" stroke-width="{w}"/>'


def save(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n' + '\n'.join(body) + '\n</svg>\n')
    with open(os.path.join(HERE, name), 'w') as f:
        f.write(svg)


def arrow(x1, y, x2, label='', fs=14, label2=''):
    b = [line(x1, y, x2, y), f'<path d="M{x2},{y} l-9,-4.5 v9 z" fill="#000"/>']
    if label:
        b.append(text((x1 + x2) / 2, y - 14, label, fs))
    if label2:
        b.append(text((x1 + x2) / 2, y + 14, label2, fs))
    return b


def arrow_xy(x1, y1, x2, y2, w=1.3):
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    px, py = -uy, ux
    tip = f'M{x2:.1f},{y2:.1f} L{x2 - 9 * ux + 4.5 * px:.1f},{y2 - 9 * uy + 4.5 * py:.1f} L{x2 - 9 * ux - 4.5 * px:.1f},{y2 - 9 * uy - 4.5 * py:.1f} Z'
    return [line(x1, y1, x2 - 6 * ux, y2 - 6 * uy, w), f'<path d="{tip}" fill="#000"/>']


def eqarrow(x1, y, x2):
    """平衡の矢印(上が右向き,下が左向き)"""
    return [line(x1, y - 3, x2, y - 3), f'<path d="M{x2},{y - 3} l-8,-5 v5 z" fill="#000"/>',
            line(x1, y + 3, x2, y + 3), f'<path d="M{x1},{y + 3} l8,5 v-5 z" fill="#000"/>']


# ---------- 鎖状の構造式: tokens = [(ラベル, 上の置換基 or None, 下の置換基 or None), ...] ----------
def chain(x, y, tokens, fs=17, bond=15, dbl_top=True):
    """上の置換基は二重結合(=O など)、下の置換基は単結合として描く。"""
    b = []
    for i, tok in enumerate(tokens):
        lab, top = tok[0], tok[1]
        bot = tok[2] if len(tok) > 2 else None
        w = tw(lab, fs)
        if i:
            bt = tok[3] if len(tok) > 3 else '-'
            if bt == '=':
                b.append(line(x + 2, y - 2.5, x + bond - 2, y - 2.5))
                b.append(line(x + 2, y + 2.5, x + bond - 2, y + 2.5))
            elif bt == '≡':
                for d in (-3.5, 0, 3.5):
                    b.append(line(x + 2, y + d, x + bond - 2, y + d))
            elif bt != '':
                b.append(line(x + 2, y, x + bond - 2, y))
            x += bond
        cx = x + w / 2 if len(lab) <= 2 or lab[0] in 'CNO' else x + tw(lab[0], fs) / 2
        if lab.startswith('CH') or lab.startswith('C'):
            cx = x + tw('C', fs) / 2
        b.append(text(x, y, lab, fs, 'start'))
        if top:
            if top.startswith('|'):
                top = top[1:]
                b.append(line(cx, y - 11, cx, y - 27))
            else:
                b.append(line(cx - 2.5, y - 11, cx - 2.5, y - 27))
                b.append(line(cx + 2.5, y - 11, cx + 2.5, y - 27))
            b.append(text(cx, y - 37, top, fs))
        if bot:
            b.append(line(cx, y + 11, cx, y + 27))
            b.append(text(cx - tw(bot[0], fs) / 2, y + 37, bot, fs, 'start'))
        x += w
    return b, x


def fischer(x, y, top, rows, bottom, fs=16, step=34, numbers=False):
    b = [text(x, y, top, fs)]
    yy = y + step
    for i, (l, r) in enumerate(rows):
        b.append(line(x, yy - step + (12 if i == 0 else 0), x, yy))
        b.append(line(x - 26, yy, x + 26, yy))
        b.append(text(x - 30, yy, l, fs, 'end'))
        b.append(text(x + 30, yy, r, fs, 'start'))
        if numbers:
            b.append(text(x + 7, yy - 11, str(i + 2), 10, 'start'))
        yy += step
    b.append(line(x, yy - step, x, yy - 12))
    b.append(text(x - tw('C', fs) / 2, yy, bottom, fs, 'start'))
    if numbers:
        b.append(text(x + 16, y - 13, '1', 10, 'start'))
        b.append(text(x + 7, yy - 16, str(len(rows) + 2), 10, 'start'))
    return b


# ---------- グラフ ----------
class Axes:
    def __init__(self, ox, oy, W, H, xr, yr):
        self.ox, self.oy, self.W, self.H, self.xr, self.yr = ox, oy, W, H, xr, yr

    def X(self, x):
        return self.ox + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.W

    def Y(self, y):
        return self.oy - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.H

    def frame(self, xticks, yticks, xlabel='', ylabel='', fs=14, xfmt=str, yfmt=str, box=False):
        b = [line(self.ox, self.oy, self.ox + self.W, self.oy, 1.2), line(self.ox, self.oy, self.ox, self.oy - self.H, 1.2)]
        if box:
            b += [line(self.ox + self.W, self.oy, self.ox + self.W, self.oy - self.H, 1.2), line(self.ox, self.oy - self.H, self.ox + self.W, self.oy - self.H, 1.2)]
        for t in xticks:
            X = self.X(t)
            b.append(line(X, self.oy, X, self.oy - 5, 1))
            b.append(text(X, self.oy + 14, xfmt(t), fs))
        for t in yticks:
            Y = self.Y(t)
            b.append(line(self.ox, Y, self.ox + 5, Y, 1))
            b.append(text(self.ox - 7, Y, yfmt(t), fs, 'end'))
        if xlabel:
            b.append(text(self.ox + self.W / 2, self.oy + 38, xlabel, fs + 1))
        if ylabel:
            b.append(f'<g transform="translate({self.ox - 52:.1f},{self.oy - self.H / 2:.1f}) rotate(-90)">' + text(0, 0, ylabel, fs + 1) + '</g>')
        return b

    def curve(self, f, x0, x1, n=200, w=1.8, extra=''):
        pts = [(self.X(x0 + (x1 - x0) * i / n), self.Y(f(x0 + (x1 - x0) * i / n))) for i in range(n + 1)]
        return poly(pts, w, extra)

    def path(self, pts, w=1.8, extra=''):
        return poly([(self.X(x), self.Y(y)) for x, y in pts], w, extra)

    def dot(self, x, y, r=3.5, fill='#000'):
        return circle(self.X(x), self.Y(y), r, fill, 1)

    def dash_to_axes(self, x, y):
        return [line(self.X(x), self.Y(y), self.X(x), self.oy, 0.9, 'stroke-dasharray="4 3"'),
                line(self.X(x), self.Y(y), self.ox, self.Y(y), 0.9, 'stroke-dasharray="4 3"')]


def fmt(v):
    s = f'{v:g}'
    return s


FIGS = {}


def fig(fn):
    FIGS[fn.__name__] = fn
    return fn


# ======================= セット02 =======================
def cube_edges(P, w=1.1):
    edges = [((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 0, 1)), ((1, 0, 1), (0, 0, 1)), ((0, 0, 1), (0, 0, 0)),
             ((0, 1, 0), (1, 1, 0)), ((1, 1, 0), (1, 1, 1)), ((1, 1, 1), (0, 1, 1)), ((0, 1, 1), (0, 1, 0)),
             ((0, 0, 0), (0, 1, 0)), ((1, 0, 0), (1, 1, 0)), ((1, 0, 1), (1, 1, 1)), ((0, 0, 1), (0, 1, 1))]
    b = []
    for p, q in edges:
        hidden = (0, 1, 0) in (p, q)
        b.append(line(*P(*p), *P(*q), w, 'stroke-dasharray="5 4"' if hidden else ''))
    return b


@fig
def s02_q1_1():
    """(a) 面心立方格子と八面体の隙間  (b) 体心立方格子と四面体の隙間(1 面分)"""
    b = []
    def Pa(x, y, z):
        return 60 + 150 * x + 70 * y, 235 - 150 * z - 45 * y
    b += cube_edges(Pa)
    metal = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    metal += [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
    holes = [(.5, .5, .5)] + [(.5, y, z) for y in (0, 1) for z in (0, 1)] + [(x, .5, z) for x in (0, 1) for z in (0, 1)] + [(x, y, .5) for x in (0, 1) for y in (0, 1)]
    items = [(p, 'M') for p in metal] + [(p, 'H') for p in holes]
    for p, k in sorted(items, key=lambda a: -a[0][1]):
        X, Y = Pa(*p)
        b.append(circle(X, Y, 12, '#fff') if k == 'M' else circle(X, Y, 5, '#000', 1))
    # 中心の八面体を細線で示す
    c = Pa(.5, .5, .5)
    for q in [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]:
        b.append(line(*c, *Pa(*q), 0.7, 'stroke-dasharray="2 2"'))
    b.append(text(150, 270, '(a) 面心立方格子(Pd)', 16))
    # (b) bcc
    def Pb(x, y, z):
        return 360 + 150 * x + 70 * y, 235 - 150 * z - 45 * y
    b += cube_edges(Pb)
    metal = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)] + [(.5, .5, .5)]
    # 右側の面(x=1)にある四面体の隙間 4 か所
    holes = [(1, .5, .25), (1, .5, .75), (1, .25, .5), (1, .75, .5)]
    items = [(p, 'M') for p in metal] + [(p, 'H') for p in holes]
    for p, k in sorted(items, key=lambda a: -a[0][1]):
        X, Y = Pb(*p)
        b.append(circle(X, Y, 12, '#fff') if k == 'M' else circle(X, Y, 5, '#000', 1))
    b.append(text(470, 270, '(b) 体心立方格子(V)', 16))
    b.append(circle(250, 300, 10, '#fff'))
    b.append(text(266, 300, '金属原子', 15, 'start'))
    b.append(circle(370, 300, 5, '#000', 1))
    b.append(text(382, 300, '隙間の中心', 15, 'start'))
    save('s02-q1-1.svg', 640, 320, b)


@fig
def s02_q1_2():
    """Pd–H の圧力–組成等温線(T1 = 300 K と T2)"""
    ax = Axes(90, 260, 430, 220, (0, 0.8), (0, 10))
    b = ax.frame([0, 0.2, 0.4, 0.6, 0.8], [0, 2, 4, 6, 8, 10], '水素吸蔵量 x(PdH_x の x)', 'H_2 の圧力〔kPa〕', xfmt=lambda t: f'{t:.1f}')
    def iso(xa, xb, pp, shape):
        pts = [(0, 0)]
        for i in range(1, 21):
            x = xa * i / 20
            pts.append((x, pp * (x / xa) ** shape))
        pts += [(xb, pp)]
        for i in range(1, 21):
            x = xb + (0.76 - xb) * i / 20
            pts.append((x, pp + 9.5 * ((x - xb) / (0.76 - xb)) ** 1.6))
        return [p for p in pts if p[1] <= 10]
    b.append(ax.path(iso(0.02, 0.58, 2.0, 2.0)))
    b.append(ax.path(iso(0.045, 0.52, 6.0, 2.0), 1.8, 'stroke-dasharray="7 4"'))
    b.append(text(ax.X(0.30), ax.Y(2.0) - 12, 'T_1 = 300 K', 14))
    b.append(text(ax.X(0.30), ax.Y(6.0) - 12, 'T_2', 14))
    b += [line(ax.X(0.02), ax.Y(2.0), ax.X(0.02), ax.oy, 0.8, 'stroke-dasharray="3 3"'),
          line(ax.X(0.58), ax.Y(2.0), ax.X(0.58), ax.oy, 0.8, 'stroke-dasharray="3 3"')]
    b.append(text(ax.X(0.02) + 4, ax.oy - 12, '0.020', 12, 'start'))
    b.append(text(ax.X(0.58) + 4, ax.oy - 12, '0.58', 12, 'start'))
    save('s02-q1-2.svg', 560, 320, b)


@fig
def s02_q2_1():
    """A → B → C の濃度の時間変化(k1 = ln2/10 /min, k2 = 3k1, [A]0 = 0.100 mol/L)"""
    k1 = math.log(2) / 10
    k2 = 3 * k1
    A = lambda t: 0.100 * math.exp(-k1 * t)
    B = lambda t: 0.100 * k1 / (k2 - k1) * (math.exp(-k1 * t) - math.exp(-k2 * t))
    C = lambda t: 0.100 - A(t) - B(t)
    ax = Axes(100, 270, 450, 230, (0, 40), (0, 0.100))
    b = ax.frame([0, 10, 20, 30, 40], [0, 0.02, 0.04, 0.06, 0.08, 0.10], '時間 t〔min〕', '濃度〔mol/L〕', yfmt=lambda t: f'{t:.2f}')
    b.append(ax.curve(A, 0, 40))
    b.append(ax.curve(B, 0, 40, extra='stroke-dasharray="7 4"'))
    b.append(ax.curve(C, 0, 40, extra='stroke-dasharray="2 3"'))
    b.append(text(ax.X(33), ax.Y(A(33)) - 12, '[A]', 14))
    b.append(text(ax.X(22), ax.Y(B(22)) + 14, '[B]', 14))
    b.append(text(ax.X(33), ax.Y(C(33)) + 14, '[C]', 14))
    b += ax.dash_to_axes(10, 0.050)
    tm = math.log(3) / (2 * k1)
    b.append(line(ax.X(tm), ax.Y(A(tm)), ax.X(tm), ax.oy, 0.9, 'stroke-dasharray="4 3"'))
    b.append(ax.dot(tm, B(tm)))
    b.append(ax.dot(tm, A(tm)))
    b.append(text(ax.X(tm) + 8, ax.Y(B(tm)) - 10, 'P', 14, 'start'))
    b.append(text(ax.X(tm) + 8, ax.Y(A(tm)) - 8, 'Q', 14, 'start'))
    save('s02-q2-1.svg', 600, 330, b)


@fig
def s02_q3_1():
    """アセトアルデヒドの反応1・反応2"""
    b = []
    y = 70
    b.append(text(14, y, '2', 16, 'start'))
    c, x = chain(30, y, [('CH_3', None), ('C', 'O', 'H')], fs=16)
    b += c
    b += arrow(x + 15, y, x + 85, '反応1', 13)
    c, x2 = chain(x + 100, y, [('CH_3', None), ('CH', None, 'OH'), ('CH_2', None), ('C', 'O', 'H')], fs=16)
    b += c
    b += arrow(x2 + 15, y, x2 + 95, '反応2', 13, '−H_2O')
    c, x3 = chain(x2 + 110, y, [('CH_3', None), ('CH', None), ('CH', None, None, '='), ('C', 'O', 'H')], fs=16)
    b += c
    save('s02-q3-1.svg', int(x3 + 20), 125, b)


def beads(x, y, labels, r=19, gap=12, fs=12, fill='#fff'):
    b, xs = [], []
    for i, lab in enumerate(labels):
        cx = x + i * (2 * r + gap)
        if i:
            b.append(line(cx - r - gap, y, cx - r, y, 1.4))
        b.append(circle(cx, y, r, fill))
        b.append(text(cx, y, lab, fs))
        xs.append(cx)
    return b, xs


@fig
def s02_q4_1():
    b = [text(20, 25, '(a) N 末端から 1 残基ずつ切り離す反応', 15, 'start')]
    c, xs = beads(70, 75, ['Ser', 'Leu', 'Gly', 'Val'])
    b += c
    b.append(text(30, 75, 'H_2N', 13, 'end'))
    b.append(line(32, 75, 51, 75, 1.4))
    b.append(text(xs[-1] + 26, 75, '…', 15, 'start'))
    b += arrow(xs[-1] + 55, 75, xs[-1] + 135, '1 回目', 13)
    x0 = xs[-1] + 175
    b.append(circle(x0, 75, 19, '#ddd'))
    b.append(text(x0, 75, 'Ser', 12))
    b.append(text(x0, 108, '(誘導体として同定)', 12))
    b.append(text(x0 + 32, 75, '+', 16))
    c, xs2 = beads(x0 + 90, 75, ['Leu', 'Gly', 'Val'])
    b += c
    b.append(text(xs2[0] - 21, 75, 'H_2N', 13, 'end'))
    b.append(text(xs2[-1] + 26, 75, '…', 15, 'start'))
    b.append(text(20, 150, '(b) トリプシン(T),キモトリプシン(C)が切断する位置の例', 15, 'start'))
    labs = ['Ala', 'Lys', 'Gly', 'Arg', 'Pro', 'Trp', 'Ser', 'Tyr', 'Leu']
    c, xs3 = beads(70, 228, labs)
    b += c
    b.append(text(30, 228, 'H_2N', 13, 'end'))
    b.append(line(32, 228, 51, 228, 1.4))
    b.append(text(xs3[-1] + 22, 228, '–COOH', 13, 'start'))
    mid = lambda i: (xs3[i] + xs3[i + 1]) / 2
    for i, lab, ok in [(1, 'T', True), (3, 'T', False), (5, 'C', True), (7, 'C', True)]:
        X = mid(i)
        b += arrow_xy(X, 186, X, 212)
        b.append(text(X, 177, lab, 14))
        if not ok:
            b.append(text(X, 258, '×', 18))
    b.append(text(mid(3), 280, '(後ろが Pro なので切断されない)', 12))
    save('s02-q4-1.svg', 640, 300, b)


# ======================= セット03 =======================
@fig
def s03_q1_1():
    """配位子 6 個の並び方の 3 つのモデル(頂点に番号)"""
    b = []
    # (a) 平面六角形
    cx, cy, R = 110, 130, 70
    pts = [(cx + R * math.cos(math.radians(90 - 60 * i)), cy - R * math.sin(math.radians(90 - 60 * i))) for i in range(6)]
    b.append(poly(pts, 1.2, close=True))
    for i, (x, y) in enumerate(pts):
        b.append(line(cx, cy, x, y, 0.8, 'stroke-dasharray="3 3"'))
        b.append(circle(x, y, 11))
        b.append(text(x, y, str(i + 1), 13))
    b.append(circle(cx, cy, 13, '#000'))
    b.append(text(cx, 235, '(a) 平面六角形', 15))
    # (b) 三角柱
    def Pp(i, top):
        ang = math.radians(90 + 120 * i)
        return 330 + 62 * math.cos(ang) * 1.0, (85 if top else 185) - 20 * math.sin(ang) * -1
    top = [Pp(i, True) for i in range(3)]
    bot = [Pp(i, False) for i in range(3)]
    b.append(poly(top, 1.2, close=True))
    b.append(poly(bot, 1.2, close=True))
    for i in range(3):
        b.append(line(*top[i], *bot[i], 1.2))
    b.append(circle(330, 135, 13, '#000'))
    for i, (x, y) in enumerate(top + bot):
        b.append(circle(x, y, 11))
        b.append(text(x, y, str(i + 1), 13))
    b.append(text(330, 235, '(b) 三角柱', 15))
    # (c) 正八面体
    cx, cy = 550, 130
    P = {1: (cx, cy - 85), 6: (cx, cy + 85), 2: (cx - 75, cy + 5), 4: (cx + 75, cy - 5), 3: (cx - 25, cy + 30), 5: (cx + 25, cy - 30)}
    eq = [2, 3, 4, 5]
    for a in range(4):
        p, q = P[eq[a]], P[eq[(a + 1) % 4]]
        hidden = 5 in (eq[a], eq[(a + 1) % 4])
        b.append(line(*p, *q, 1.0, 'stroke-dasharray="4 3"' if hidden else ''))
    for v in eq:
        for ax_ in (1, 6):
            b.append(line(*P[v], *P[ax_], 1.0, 'stroke-dasharray="4 3"' if v == 5 else ''))
    b.append(circle(cx, cy, 13, '#000'))
    for k, (x, y) in P.items():
        b.append(circle(x, y, 11))
        b.append(text(x, y, str(k), 13))
    b.append(text(cx, 235, '(c) 正八面体', 15))
    b.append(circle(245, 268, 9, '#000'))
    b.append(text(260, 268, '金属イオン', 14, 'start'))
    b.append(circle(380, 268, 9))
    b.append(text(395, 268, '配位子の位置', 14, 'start'))
    save('s03-q1-1.svg', 660, 290, b)


@fig
def s03_q2_1():
    """二相の平衡の模式図"""
    b = [f'<rect x="40" y="20" width="520" height="110" fill="none" stroke="#000" stroke-width="1.3"/>',
         f'<rect x="40" y="130" width="520" height="110" fill="none" stroke="#000" stroke-width="1.3"/>']
    b.append(text(60, 40, 'ベンゼン層', 15, 'start'))
    b.append(text(60, 150, '水層', 15, 'start'))
    b.append(text(200, 85, 'HA', 17))
    b += eqarrow(228, 85, 318)
    b.append(text(220 + 155, 85, '(HA)_2', 17))
    b.append(text(270, 63, 'K_2', 14))
    b.append(text(200, 195, 'HA', 17))
    b += eqarrow(228, 195, 318)
    b.append(text(380, 195, 'H^+ + A^−', 17))
    b.append(text(270, 173, 'K_a', 14))
    b += arrow_xy(193, 175, 193, 103)
    b += arrow_xy(207, 103, 207, 175)
    b.append(text(220, 140, 'K_D', 14, 'start'))
    save('s03-q2-1.svg', 600, 260, b)


@fig
def s03_q2_2():
    """D と C_w の関係(選択肢)。実線: 水層が強い酸性, 破線: 選択肢"""
    b = []
    W, H = 120, 110
    cases = [('①', 0.12, 0.55), ('②', 0.15, 0.20), ('③', 0.25, 0.85), ('④', 0.12, 0.85)]
    for i, (name, c, m) in enumerate(cases):
        ox, oy = 55 + i * 170, 150
        b += [line(ox, oy, ox + W + 8, oy), line(ox, oy, ox, oy - H - 8)]
        b.append(f'<path d="M{ox + W + 8},{oy} l-8,-4 v8 z M{ox},{oy - H - 8} l-4,8 h8 z" fill="#000"/>')
        b.append(line(ox, oy - 0.25 * H, ox + W, oy - (0.25 + 0.55) * H, 1.6))
        b.append(line(ox, oy - c * H, ox + W, oy - (c + m) * H, 1.6, 'stroke-dasharray="6 4"'))
        b.append(text(ox - 6, oy + 10, '0', 12, 'end'))
        b.append(text(ox + W + 2, oy + 20, 'C_w', 14))
        b.append(text(ox - 14, oy - H - 6, 'D', 14, 'middle', 'font-style="italic"'))
        b.append(text(ox + W / 2, oy + 45, name, 16))
    save('s03-q2-2.svg', 720, 215, b)


# ---- 骨格式の簡単な部品 ----
import math as _m


def hexpts(cx, cy, r, rot=0):
    """正六角形の頂点(0 番が真上から rot 度回した位置,時計回り)"""
    return [(cx + r * _m.sin(_m.radians(rot + 60 * k)), cy - r * _m.cos(_m.radians(rot + 60 * k))) for k in range(6)]


def bond(p, q, order=1, center=None, w=1.5, extra='', shrink=0.15):
    """p-q の結合。order=2 のとき,center 側に短い内側の線を足す(center なしなら平行 2 本)"""
    out = [line(p[0], p[1], q[0], q[1], w, extra)]
    if order >= 2:
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = _m.hypot(dx, dy)
        nx, ny = -dy / L, dx / L
        off = 5
        if center is not None:
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            if (center[0] - mx) * nx + (center[1] - my) * ny < 0:
                nx, ny = -nx, -ny
            a = (p[0] + dx * shrink + nx * off, p[1] + dy * shrink + ny * off)
            b = (q[0] - dx * shrink + nx * off, q[1] - dy * shrink + ny * off)
            out.append(line(a[0], a[1], b[0], b[1], w, extra))
        else:
            out = [line(p[0] + nx * 2.5, p[1] + ny * 2.5, q[0] + nx * 2.5, q[1] + ny * 2.5, w, extra),
                   line(p[0] - nx * 2.5, p[1] - ny * 2.5, q[0] - nx * 2.5, q[1] - ny * 2.5, w, extra)]
        if order == 3:
            out.append(line(p[0], p[1], q[0], q[1], w, extra))
    return out


def wedge(p, q, kind='bold'):
    """p(立体中心)から q へのくさび。bold: 手前,hash: 奥"""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = _m.hypot(dx, dy)
    nx, ny = -dy / L * 4, dx / L * 4
    if kind == 'bold':
        return [f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0] + nx:.1f},{q[1] + ny:.1f} L{q[0] - nx:.1f},{q[1] - ny:.1f} Z" fill="#000"/>']
    out = []
    for i in range(1, 7):
        t = i / 6
        x, y = p[0] + dx * t, p[1] + dy * t
        out.append(line(x + nx * t, y + ny * t, x - nx * t, y - ny * t, 1.2))
    return out


def ring(pts, doubles=(), w=1.5, skip=()):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    b = []
    n = len(pts)
    for i in range(n):
        if i in skip:
            continue
        b += bond(pts[i], pts[(i + 1) % n], 2 if i in doubles else 1, (cx, cy), w)
    return b


def lab(p, s, dx=0, dy=0, fs=15, anchor='middle'):
    return text(p[0] + dx, p[1] + dy, s, fs, anchor)


@fig
def s03_q3_1():
    """ディールス・アルダー反応の規則(結合の組み換えと立体)"""
    b = []
    # (a) 結合の組み換え
    b.append(text(20, 28, '(a)', 16, 'start'))
    P = hexpts(110, 110, 46, rot=-30)   # 0 左上,1 上,... 時計回り
    # ジエン: 頂点 4,5,0,1 を左側に → 回転して使う
    H = hexpts(110, 110, 46, rot=0)  # 0 上,1 右上,2 右下,3 下,4 左下,5 左上
    dien = [H[1], H[0], H[5], H[4]]
    dien = [(x - 18, y) for x, y in [H[0], H[5], H[4], H[3]]]
    # 図示: ジエン C1=C2-C3=C4 を左に,ジエノフィル Ca=Cb を右に
    D = [(90, 64), (60, 90), (60, 130), (90, 156)]
    cen = (110, 110)
    b += bond(D[0], D[1], 2, cen) + bond(D[1], D[2]) + bond(D[2], D[3], 2, cen)
    E = [(150, 74), (150, 146)]
    b += bond(E[0], E[1], 2, (200, 110))
    for p, s, dx, dy in [(D[0], '1', 0, -8), (D[1], '2', -12, 0), (D[2], '3', -12, 4), (D[3], '4', 0, 20),
                         (E[0], 'a', 10, -4), (E[1], 'b', 10, 12)]:
        b.append(lab(p, s, dx, dy, 13))
    b.append(text(105, 115, '+', 18))
    b += arrow(185, 110, 245, '加熱', 13)
    Q = [(300, 64), (270, 90), (270, 130), (300, 156), (330, 136), (330, 84)]
    b += bond(Q[0], Q[1]) + bond(Q[1], Q[2], 2, (300, 110)) + bond(Q[2], Q[3])
    b += bond(Q[3], Q[4], 1, w=3.2) + bond(Q[4], Q[5]) + bond(Q[5], Q[0], 1, w=3.2)
    for p, s, dx, dy in [(Q[0], '1', 0, -8), (Q[1], '2', -12, 0), (Q[2], '3', -12, 4), (Q[3], '4', 0, 20),
                         (Q[5], 'a', 10, -4), (Q[4], 'b', 10, 12)]:
        b.append(lab(p, s, dx, dy, 13))
    b.append(text(300, 195, '太線: 新しくできる結合', 13))
    # (b) ジエノフィルの立体
    b.append(text(400, 28, '(b)', 16, 'start'))
    D2 = [(480, 64), (450, 90), (450, 130), (480, 156)]
    cen2 = (500, 110)
    b += bond(D2[0], D2[1], 2, cen2) + bond(D2[1], D2[2]) + bond(D2[2], D2[3], 2, cen2)
    E2 = [(540, 74), (540, 146)]
    b += bond(E2[0], E2[1], 2, (600, 110))
    b += bond(E2[0], (566, 58)) + bond(E2[1], (566, 162))
    b.append(text(574, 58, 'X', 15, 'start'))
    b.append(text(574, 168, 'X', 15, 'start'))
    b.append(text(500, 115, '+', 18))
    b += arrow(600, 110, 650, '', 13)
    Q2 = [(700, 64), (670, 90), (670, 130), (700, 156), (730, 136), (730, 84)]
    b += ring(Q2, doubles=(1,))
    b += wedge(Q2[5], (758, 66)) + wedge(Q2[4], (758, 154))
    b.append(text(764, 66, 'X', 15, 'start'))
    b.append(text(764, 160, 'X', 15, 'start'))
    b.append(text(610, 195, 'シスの X どうしは環の同じ側に', 13))
    save('s03-q3-1.svg', 800, 210, b)


def cyclohexene(cx, cy, r=30):
    """二重結合を左側(頂点 4-5)に置いたシクロヘキセン。頂点 0 上,時計回り"""
    P = hexpts(cx, cy, r)
    return P, ring(P, doubles=(4,))


@fig
def s03_q3_2():
    """解答の構造式"""
    b = []
    # A
    P, rb = cyclohexene(70, 80)
    b += rb + bond(P[2], (P[2][0] + 22, P[2][1] + 13))
    b.append(text(P[2][0] + 25, P[2][1] + 20, 'CN', 15, 'start'))
    b.append(text(70, 150, 'A', 16))
    # C (cis)
    P, rb = cyclohexene(230, 80)
    b += rb + wedge(P[1], (P[1][0] + 26, P[1][1] - 12)) + wedge(P[2], (P[2][0] + 26, P[2][1] + 12))
    b.append(text(P[1][0] + 28, P[1][1] - 8, 'COOH', 14, 'start'))
    b.append(text(P[2][0] + 28, P[2][1] + 20, 'COOH', 14, 'start'))
    b.append(text(240, 150, 'C', 16))
    # D (trans)
    P, rb = cyclohexene(400, 80)
    b += rb + wedge(P[1], (P[1][0] + 26, P[1][1] - 12)) + wedge(P[2], (P[2][0] + 26, P[2][1] + 12), 'hash')
    b.append(text(P[1][0] + 28, P[1][1] - 8, 'COOH', 14, 'start'))
    b.append(text(P[2][0] + 28, P[2][1] + 20, 'COOH', 14, 'start'))
    b.append(text(410, 150, 'D(一方の鏡像体)', 14))
    # G
    P, rb = cyclohexene(590, 80)
    q = (P[2][0] + 24, P[2][1] + 14)
    b += rb + bond(P[2], q) + bond(q, (q[0] + 24, q[1] - 14), 2)
    b.append(text(600, 150, 'G', 16))
    # I (trans) と cis の比較
    P, rb = cyclohexene(730, 80)
    b += rb + wedge(P[0], (P[0][0], P[0][1] - 26)) + wedge(P[3], (P[3][0], P[3][1] + 26), 'hash')
    b.append(text(P[0][0] + 6, P[0][1] - 22, 'CH_3', 14, 'start'))
    b.append(text(P[3][0] + 6, P[3][1] + 26, 'CH_3', 14, 'start'))
    b.append(text(730, 150, 'I(問5(iii),一方の鏡像体)', 14))
    save('s03-q3-2.svg', 830, 165, b)


def fis_rows(code):
    return [('H', 'OH') if c == 'R' else ('HO', 'H') for c in code]


@fig
def s03_q4_1():
    """D-グルコースと D-アルドペントース 4 種のフィッシャー投影式"""
    b = []
    b += fischer(80, 40, 'CHO', fis_rows('RLRR'), 'CH_2OH', numbers=True)
    b.append(text(80, 260, 'D-グルコース', 15))
    for i, code in enumerate(['RLR', 'LRR', 'LLR', 'RRR']):
        x = 250 + i * 140
        b += fischer(x, 40, 'CHO', fis_rows(code), 'CH_2OH')
        b.append(text(x, 260, '①②③④'[i], 16))
    b.append(line(170, 20, 170, 270, 0.8, 'stroke-dasharray="4 4"'))
    save('s03-q4-1.svg', 760, 280, b)


@fig
def s03_q4_2():
    """解答のフィッシャー投影式"""
    b = []
    items = [('D-マンノース', 'CHO', 'LLRR'), ('D-ガラクトース', 'CHO', 'RLLR'), ('D-タロース', 'CHO', 'LLLR'),
             ('L-グロース', 'CHO', 'LLRL')]
    # D-フルクトース(手で描く)
    x, y, st = 80, 40, 34
    b.append(text(x, y, 'CH_2OH', 16))
    b.append(line(x, y + 12, x, y + st - 10))
    b.append(text(x, y + st, 'C', 16))
    b.append(line(x + 7, y + st, x + 26, y + st)); b.append(line(x + 7, y + st - 5, x + 26, y + st - 5))
    b.append(text(x + 30, y + st, 'O', 16, 'start'))
    yy = y + st
    for i, (l, r) in enumerate(fis_rows('LRR')):
        b.append(line(x, yy + 10 if i == 0 else yy, x, yy + st))
        yy += st
        b.append(line(x - 26, yy, x + 26, yy))
        b.append(text(x - 30, yy, l, 16, 'end'))
        b.append(text(x + 30, yy, r, 16, 'start'))
    b.append(line(x, yy, x, yy + st - 12))
    b.append(text(x - tw('C', 16) / 2, yy + st, 'CH_2OH', 16, 'start'))
    b.append(text(x, 262, 'D-フルクトース', 14))
    for i, (name, top, code) in enumerate(items):
        x = 230 + 150 * i
        b += fischer(x, 40, top, fis_rows(code), 'CH_2OH')
        b.append(text(x, 262, name, 14))
    save('s03-q4-2.svg', 860, 280, b)


@fig
def s04_q1_1():
    """沈殿の質量と電解時間(I = 96.5 mA, Br- 1.00e-4 mol, Cl- 2.00e-4 mol)"""
    ax = Axes(100, 280, 460, 240, (0, 400), (0, 70))
    b = ax.frame([0, 100, 200, 300, 400], [0, 10, 20, 30, 40, 50, 60, 70], '電解時間〔s〕', '沈殿の質量〔mg〕')
    t3 = 302.4
    m1, m2 = 18.8, 47.5
    b.append(ax.path([(0, 0), (100, m1), (300, m2), (t3, m2 + 0.0), (400, m2 + (400 - t3) * 0.166)]))
    b += ax.dash_to_axes(100, m1) + ax.dash_to_axes(300, m2)
    b.append(ax.dot(100, m1)); b.append(ax.dot(300, m2))
    b.append(text(ax.X(100) - 6, ax.Y(m1) - 12, 'P', 14, 'end'))
    b.append(text(ax.X(300) - 6, ax.Y(m2) - 12, 'Q', 14, 'end'))
    save('s04-q1-1.svg', 620, 340, b)


@fig
def s04_q2_1():
    """ベンゼン(A)-トルエン(B)の圧力-組成図(p_A* = 1.00e5, p_B* = 4.00e4 Pa)"""
    pa, pb = 10.0, 4.0
    ax = Axes(100, 300, 420, 260, (0, 1), (0, 11))
    b = ax.frame([0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 2, 4, 6, 8, 10], 'A のモル分率', '圧力〔×10^4 Pa〕',
                 xfmt=lambda t: f'{t:.1f}', box=True)
    b.append(ax.curve(lambda x: pb + (pa - pb) * x, 0, 1))
    b.append(ax.curve(lambda y: 1 / (y / pa + (1 - y) / pb), 0, 1, extra='stroke-dasharray="7 4"'))
    b.append(text(ax.X(0.42), ax.Y(pb + (pa - pb) * 0.42) - 14, '(a)', 14))
    yv = 0.62
    b.append(text(ax.X(yv) + 14, ax.Y(1 / (yv / pa + (1 - yv) / pb)) + 14, '(b)', 14, 'start'))
    b.append(line(ax.X(0), ax.Y(6), ax.X(1), ax.Y(6), 0.8, 'stroke-dasharray="3 3"'))
    save('s04-q2-1.svg', 560, 360, b)


@fig
def s04_q2_2():
    """理想溶液からずれた系の圧力-組成図(選択肢)。実線: 液体, 破線: 蒸気"""
    b = []
    W, H = 130, 110
    import math as mm
    def panel(ox, oy, liq, vap, name):
        out = [f'<rect x="{ox}" y="{oy - H}" width="{W}" height="{H}" fill="none" stroke="#000" stroke-width="1.1"/>']
        P = lambda f, n=60: poly([(ox + W * i / n, oy - H * f(i / n)) for i in range(n + 1)], 1.6)
        Pd = lambda f, n=60: poly([(ox + W * i / n, oy - H * f(i / n)) for i in range(n + 1)], 1.6, 'stroke-dasharray="6 4"')
        out.append(P(liq)); out.append(Pd(vap))
        out.append(text(ox + W / 2, oy + 18, 'x, y', 13))
        out.append(text(ox + W / 2, oy + 42, name, 16))
        return out
    lo, hi = 0.25, 0.55
    L1 = lambda x: lo + (hi - lo) * x + 0.81 * x * (1 - x)
    x1 = (hi - lo + 0.81) / 1.62
    L4 = lambda x: lo + (hi - lo) * x - 0.8 * x * (1 - x)
    x4 = (0.8 - (hi - lo)) / 1.6
    # ① 極大で液と蒸気が接する
    b += panel(40, 140, L1, lambda x: L1(x) - 2.2 * x * (1 - x) * (x - x1) ** 2, '①')
    # ② 極大だが,極大で液と蒸気が接しない
    b += panel(210, 140, L1, lambda x: L1(x) - 0.45 * x * (1 - x), '②')
    # ③ 理想溶液
    b += panel(380, 140, lambda x: lo + (hi - lo) * x, lambda x: 1 / (x / hi + (1 - x) / lo), '③')
    # ④ 極小で接する
    b += panel(550, 140, L4, lambda x: L4(x) - 2.2 * x * (1 - x) * (x - x4) ** 2, '④')
    save('s04-q2-2.svg', 720, 195, b)


def pentpts(cx, cy, r):
    return [(cx + r * _m.sin(_m.radians(72 * k)), cy - r * _m.cos(_m.radians(72 * k))) for k in range(5)]


@fig
def s04_q3_1():
    """エポキシドの生成と開環の規則(シクロペンテンの例)"""
    b = []
    # (a) シクロペンテン -> エポキシド
    b.append(text(20, 26, '(a)', 16, 'start'))
    P = pentpts(80, 105, 34)
    b += ring(P, doubles=(1,))   # 1-2 が二重結合(右側)
    b += arrow(140, 105, 230, 'RCO_3H', 13)
    Q = pentpts(300, 105, 34)
    b += ring(Q)
    # エポキシドの O(紙面の手前)
    c1, c2 = Q[1], Q[2]
    O = ((c1[0] + c2[0]) / 2 + 36, (c1[1] + c2[1]) / 2)
    b += wedge(c1, (O[0] - 6, O[1] - 3)) + wedge(c2, (O[0] - 6, O[1] + 3))
    b.append(text(O[0] + 2, O[1], 'O', 16, 'start'))
    b.append(text(300, 172, 'O は環の一方の側(ここでは手前)', 13))
    # (b) 開環
    b.append(text(440, 26, '(b)', 16, 'start'))
    R = pentpts(510, 105, 34)
    b += ring(R)
    c1, c2 = R[1], R[2]
    O = ((c1[0] + c2[0]) / 2 + 36, (c1[1] + c2[1]) / 2)
    b += wedge(c1, (O[0] - 6, O[1] - 3)) + wedge(c2, (O[0] - 6, O[1] + 3))
    b.append(text(O[0] + 2, O[1], 'O', 16, 'start'))
    b += arrow(598, 105, 688, 'Nu^−, 次に H^+', 13)
    S = pentpts(750, 105, 34)
    b += ring(S)
    b += wedge(S[1], (S[1][0] + 30, S[1][1] - 14))
    b.append(text(S[1][0] + 33, S[1][1] - 14, 'OH', 15, 'start'))
    b += wedge(S[2], (S[2][0] + 30, S[2][1] + 14), 'hash')
    b.append(text(S[2][0] + 33, S[2][1] + 20, 'Nu', 15, 'start'))
    b.append(text(700, 172, 'Nu は O の反対側(奥)から結合する', 13))
    save('s04-q3-1.svg', 860, 190, b)


@fig
def s04_q3_2():
    """問5 のエポキシド(メチルオキシラン)"""
    b = []
    C2, C1 = (80, 80), (130, 80)
    O = (105, 42)
    b += bond(C2, C1) + bond(C2, (O[0] - 5, O[1] + 8)) + bond(C1, (O[0] + 5, O[1] + 8))
    b.append(text(O[0], O[1], 'O', 16))
    b += wedge(C2, (52, 104))
    b.append(text(48, 110, 'H_3C', 15, 'end'))
    save('s04-q3-2.svg', 200, 130, b)


@fig
def s04_q3_3():
    """解答の構造式"""
    b = []
    # E(トランス)
    P = hexpts(70, 80, 30)
    b += ring(P)
    b += wedge(P[1], (P[1][0] + 26, P[1][1] - 12)); b.append(text(P[1][0] + 29, P[1][1] - 12, 'OH', 14, 'start'))
    b += wedge(P[2], (P[2][0] + 26, P[2][1] + 12), 'hash'); b.append(text(P[2][0] + 29, P[2][1] + 18, 'OH', 14, 'start'))
    b.append(text(80, 150, 'E(一方の鏡像体)', 14))
    # F(シス)
    P = hexpts(240, 80, 30)
    b += ring(P)
    b += wedge(P[1], (P[1][0] + 26, P[1][1] - 12)); b.append(text(P[1][0] + 29, P[1][1] - 12, 'OH', 14, 'start'))
    b += wedge(P[2], (P[2][0] + 26, P[2][1] + 12)); b.append(text(P[2][0] + 29, P[2][1] + 18, 'OH', 14, 'start'))
    b.append(text(250, 150, 'F', 15))
    # X: (E)-3-ヘキセン
    pts = [(360, 95), (385, 80), (410, 95), (440, 75), (465, 90), (490, 75)]
    for i in range(5):
        b += bond(pts[i], pts[i + 1], 2 if i == 2 else 1)
    b.append(text(425, 150, 'X(trans-3-ヘキセン)', 14))
    # I
    C2, C1 = (600, 80), (650, 80)
    O = (625, 42)
    b += bond(C2, C1)
    b += bond(C2, (O[0] - 5, O[1] + 8))
    b.append(text(O[0], O[1], 'OH', 15, 'start'))
    b += wedge(C2, (572, 104)); b.append(text(568, 110, 'H_3C', 14, 'end'))
    b += bond(C1, (C1[0] + 26, C1[1] - 15))
    b.append(text(C1[0] + 29, C1[1] - 15, 'O–CH_3', 14, 'start'))
    b.append(text(640, 150, 'I', 15))
    save('s04-q3-3.svg', 780, 165, b)


def haworth(cx, cy, subs, fs=13, label=''):
    """Haworth 式。subs: {炭素番号: (上の置換基, 下の置換基)}。C1 右,C2 右手前,C3 左手前,C4 左,C5 左奥,O 右奥"""
    V = {1: (cx + 62, cy), 2: (cx + 30, cy + 22), 3: (cx - 30, cy + 22), 4: (cx - 62, cy),
         5: (cx - 32, cy - 22), 'O': (cx + 32, cy - 22)}
    b = []
    order = [1, 2, 3, 4, 5, 'O', 1]
    for i in range(6):
        p, q = V[order[i]], V[order[i + 1]]
        if order[i] == 'O':
            p = (p[0] + 7, p[1] + 4)
        if order[i + 1] == 'O':
            q = (q[0] - 7, q[1] + 1)
        w = 4.0 if (order[i], order[i + 1]) in [(1, 2), (2, 3), (3, 4)] else 1.5
        b.append(line(p[0], p[1], q[0], q[1], w))
    b.append(text(V['O'][0] + 2, V['O'][1] - 2, 'O', fs + 1))
    for k, (up, dn) in subs.items():
        x, y = V[k]
        L = 26
        if up:
            Lu = 16 if k in (2, 3) else L
            b.append(line(x, y, x, y - Lu, 1.3))
            b.append(text(x, y - Lu - 8, up, fs))
        if k == 5:
            continue
        if dn:
            b.append(line(x, y, x, y + L, 1.3))
            b.append(text(x, y + L + 10, dn, fs))
    if label:
        b.append(text(cx, cy + 82, label, 15))
    return b


@fig
def s04_q4_1():
    """3 種のメチル α-D-ヘキソピラノシド(Haworth 式)"""
    b = []
    glc = {1: ('H', 'OCH_3'), 2: ('H', 'OH'), 3: ('OH', 'H'), 4: ('H', 'OH'), 5: ('CH_2OH', 'H')}
    man = dict(glc); man[2] = ('OH', 'H')
    gal = dict(glc); gal[4] = ('OH', 'H')
    for i, (s, lab_) in enumerate([(glc, '(ア)'), (man, '(イ)'), (gal, '(ウ)')]):
        b += haworth(110 + 240 * i, 95, s, label=lab_)
    save('s04-q4-1.svg', 720, 200, b)


def nh3_frac(K, P):
    lo, hi = 0.0, 0.999999
    for _ in range(80):
        a = (lo + hi) / 2
        n = 4 - 2 * a
        xN, xH, xA = (1 - a) / n, 3 * (1 - a) / n, 2 * a / n
        if xA ** 2 / (xN * xH ** 3) / P ** 2 < K:
            lo = a
        else:
            hi = a
    return 2 * a / (4 - 2 * a)


@fig
def s05_q1_1():
    """平衡混合物中の NH3 のモル分率と全圧(N2:H2 = 1:3 で仕込み)"""
    K1 = 5.3333 / (2.0e7) ** 2
    K2 = K1 * _m.exp(93e3 / 8.31 * (1 / 773 - 1 / 673))
    ax = Axes(100, 290, 440, 250, (0, 3.0), (0, 0.5))
    b = ax.frame([0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], [0, 0.1, 0.2, 0.3, 0.4, 0.5], '全圧〔×10^7 Pa〕', 'NH_3 のモル分率',
                 xfmt=lambda t: f'{t:.1f}', yfmt=lambda t: f'{t:.1f}')
    b.append(ax.curve(lambda p: nh3_frac(K1, max(p, 1e-4) * 1e7), 0.0, 3.0, n=120))
    b.append(ax.curve(lambda p: nh3_frac(K2, max(p, 1e-4) * 1e7), 0.0, 3.0, n=120, extra='stroke-dasharray="7 4"'))
    b.append(text(ax.X(2.6), ax.Y(nh3_frac(K1, 2.6e7)) - 12, '(a)', 14))
    b.append(text(ax.X(2.6), ax.Y(nh3_frac(K2, 2.6e7)) - 12, '(b)', 14))
    save('s05-q1-1.svg', 580, 350, b)


@fig
def s05_q1_2():
    """循環の流れ"""
    b = []
    def box(x, y, w, h, s):
        return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#000" stroke-width="1.4"/>',
                text(x + w / 2, y + h / 2 + 5, s, 15)]
    b += box(200, 40, 110, 50, '反応器') + box(400, 40, 110, 50, '冷却器')
    b.append(text(40, 70, '原料', 15, 'start'))
    b += arrow(80, 65, 148)
    b += arrow(150, 65, 200)
    b.append(circle(150, 65, 4, '#000'))
    b += arrow(310, 65, 400)
    b += arrow(510, 65, 590)
    b.append(text(598, 70, '液体の NH_3', 14, 'start'))
    b.append(poly([(455, 90), (455, 140), (150, 140), (150, 75)], 1.4))
    b.append('<path d="M150,71 l-5,10 h10 z" fill="#000"/>')
    b.append(text(300, 160, '未反応の N_2,H_2(循環)', 14))
    save('s05-q1-2.svg', 720, 175, b)


@fig
def s05_q2_1():
    """電位差滴定曲線: 0.0200 M NaCl 50.0 mL を 0.100 M AgNO3 で滴定。E = 0.059 log(0.100/[Ag+])"""
    Ksp = 1.8e-10
    def E(V):
        nAg = 0.100 * V / 1000
        vol = (50 + V) / 1000
        d = (nAg - 1.0e-3) / vol
        ag = (d + _m.sqrt(d * d + 4 * Ksp)) / 2
        return 0.059 * _m.log10(0.100 / ag)
    ax = Axes(100, 290, 440, 250, (0, 20), (0, 0.6))
    b = ax.frame([0, 5, 10, 15, 20], [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], '加えた AgNO_3 水溶液の体積〔mL〕', '起電力 E〔V〕',
                 yfmt=lambda t: f'{t:.1f}')
    b.append(ax.curve(E, 0.3, 20, n=400))
    b.append(ax.dot(10, E(10)))
    b.append(text(ax.X(10) + 8, ax.Y(E(10)) - 6, 'R', 14, 'start'))
    save('s05-q2-1.svg', 580, 350, b)


@fig
def s05_q3_1():
    """非等価な炭素の数え方の例(2-メチルブタンと 2,2-ジメチルプロパン)"""
    b = []
    def atom(x, y, s, lab_):
        out = [text(x, y + 5, s, 15)]
        out.append(text(x, y - 16, lab_, 13, 'middle', 'font-style="italic"'))
        return out
    # 2-メチルブタン: CH3(a)-CH(b)(CH3(a))-CH2(c)-CH3(d)
    xs = [50, 130, 210, 290]
    labs = [('CH_3', 'a'), ('CH', 'b'), ('CH_2', 'c'), ('CH_3', 'd')]
    for x, (s, l) in zip(xs, labs):
        b += atom(x, 70, s, l)
    for i in range(3):
        b.append(line(xs[i] + 22, 70, xs[i + 1] - 22, 70))
    b.append(line(130, 80, 130, 104))
    b.append(text(130, 122, 'CH_3', 15))
    b.append(text(150, 120, 'a', 13, 'start', 'font-style="italic"'))
    b.append(text(170, 158, '2-メチルブタン: 4 種類(a〜d)', 14))
    # 2,2-ジメチルプロパン
    cx, cy = 480, 80
    b.append(text(cx, cy + 5, 'C', 15)); b.append(text(cx + 14, cy - 12, 'b', 13, 'start', 'font-style="italic"'))
    for dx, dy in [(-70, 0), (70, 0), (0, -48), (0, 48)]:
        b.append(line(cx + dx * 0.18, cy + 1 + dy * 0.32, cx + dx * 0.62, cy + 1 + dy * 0.62))
        b.append(text(cx + dx, cy + dy + 5, 'CH_3', 15))
        b.append(text(cx + dx + (24 if dx >= 0 else -24), cy + dy - 10, 'a', 13, 'middle', 'font-style="italic"'))
    b.append(text(480, 158, '2,2-ジメチルプロパン: 2 種類', 14))
    save('s05-q3-1.svg', 620, 170, b)


@fig
def s05_q4_1():
    """過ヨウ素酸による開裂の規則の例(グリセリン)と,メチル α-D-グルコピラノシド"""
    b = []
    b.append(text(20, 26, '(a)', 16, 'start'))
    xs = [70, 160, 250]
    for x, top, bot in [(70, 'CH_2', 'OH'), (160, 'CH', 'OH'), (250, 'CH_2', 'OH')]:
        b.append(text(x, 75, top, 16))
        b.append(line(x, 82, x, 100))
        b.append(text(x, 116, bot, 16))
    b.append(line(90, 70, 140, 70)); b.append(line(180, 70, 228, 70))
    for x in (115, 204):
        b.append(line(x, 50, x, 92, 1.2, 'stroke-dasharray="4 3"'))
    b += arrow(290, 85, 360, '2 IO_4^−', 13)
    b.append(text(370, 90, '2 HCHO + HCOOH', 16, 'start'))
    b.append(text(160, 150, '点線: 切れる C–C 結合', 13))
    b.append(text(560, 26, '(b)', 16, 'start'))
    glc = {1: ('H', 'OCH_3'), 2: ('H', 'OH'), 3: ('OH', 'H'), 4: ('H', 'OH'), 5: ('CH_2OH', 'H')}
    cx, cy = 680, 95
    b += haworth(cx, cy, glc)
    save('s05-q4-1.svg', 800, 190, b)


@fig
def s06_q1_1():
    """排煙中の SO2 の定量装置の模式図"""
    b = []
    b.append(text(40, 66, '排煙', 15, 'start'))
    b += arrow(80, 60, 150)
    # 吸収びん
    b.append(f'<rect x="160" y="40" width="90" height="110" rx="8" fill="none" stroke="#000" stroke-width="1.4"/>')
    b.append(f'<path d="M162,85 L248,85" stroke="#000" stroke-width="1" stroke-dasharray="3 3"/>')
    b.append(poly([(150, 60), (185, 60), (185, 135)], 1.3))
    b.append(poly([(225, 55), (225, 30), (300, 30), (300, 60)], 1.3))
    for x, y in [(182, 128), (190, 116), (178, 104), (192, 96)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="3" fill="none" stroke="#000" stroke-width="0.9"/>')
    b.append(text(205, 172, 'I_2 水溶液', 14))
    b.append(text(205, 190, '(0.0100 mol/L,50.0 mL)', 13))
    b += arrow_xy(300, 60, 300, 75)
    b.append(f'<rect x="270" y="78" width="70" height="44" fill="none" stroke="#000" stroke-width="1.4"/>')
    b.append(text(305, 105, 'ガス計量器', 13))
    b += arrow(340, 100, 390)
    b.append(text(398, 105, '排気', 14, 'start'))
    save('s06-q1-1.svg', 470, 200, b)


@fig
def s06_q2_1():
    """グリシンの 3 つの化学種の存在比と pH(pK1 = 2.4, pK2 = 9.6)"""
    def fr(pH):
        h = 10 ** -pH
        k1, k2 = 10 ** -2.4, 10 ** -9.6
        d = h * h + k1 * h + k1 * k2
        return h * h / d, k1 * h / d, k1 * k2 / d
    ax = Axes(90, 270, 460, 230, (0, 14), (0, 1))
    b = ax.frame(list(range(0, 15, 2)), [0, 0.2, 0.4, 0.6, 0.8, 1.0], 'pH', '存在比', yfmt=lambda t: f'{t:.1f}')
    b.append(ax.curve(lambda p: fr(p)[0], 0, 14, n=280))
    b.append(ax.curve(lambda p: fr(p)[1], 0, 14, n=280, extra='stroke-dasharray="7 4"'))
    b.append(ax.curve(lambda p: fr(p)[2], 0, 14, n=280, extra='stroke-dasharray="2 3"'))
    b.append(text(ax.X(0.9), ax.Y(0.9) - 6, '(a)', 14))
    b.append(text(ax.X(6.0), ax.Y(1.0) - 10, '(b)', 14))
    b.append(text(ax.X(13.0), ax.Y(0.9) - 6, '(c)', 14))
    save('s06-q2-1.svg', 590, 330, b)


@fig
def s06_q2_2():
    """銅(II) の化学種の存在比と log[L-](log K1 = 8.0, log K2 = 7.0)"""
    def fr(x):
        L = 10 ** x
        a, c = 1e8 * L, 1e15 * L * L
        d = 1 + a + c
        return 1 / d, a / d, c / d
    ax = Axes(90, 270, 460, 230, (-10, -5), (0, 1))
    b = ax.frame([-10, -9, -8, -7, -6, -5], [0, 0.2, 0.4, 0.6, 0.8, 1.0], 'log_{10}[L^−]', '存在比', yfmt=lambda t: f'{t:.1f}')
    b.append(ax.curve(lambda x: fr(x)[0], -10, -5, n=250))
    b.append(ax.curve(lambda x: fr(x)[1], -10, -5, n=250, extra='stroke-dasharray="7 4"'))
    b.append(ax.curve(lambda x: fr(x)[2], -10, -5, n=250, extra='stroke-dasharray="2 3"'))
    b.append(text(ax.X(-9.7), ax.Y(0.85), '(d)', 14))
    b.append(text(ax.X(-7.5), ax.Y(fr(-7.5)[1]) - 10, '(e)', 14))
    b.append(text(ax.X(-5.3), ax.Y(0.85), '(f)', 14))
    save('s06-q2-2.svg', 590, 330, b)


@fig
def s06_q3_1():
    """トルエンとキシレン 3 種(位置番号つき)"""
    b = []
    sets = [('トルエン', (1,)), ('o-キシレン', (1, 2)), ('m-キシレン', (1, 3)), ('p-キシレン', (1, 4))]
    for i, (name, me) in enumerate(sets):
        cx, cy, r = 95 + 175 * i, 120, 36
        P = hexpts(cx, cy, r)
        b += ring(P, doubles=(0, 2, 4))
        for k in range(6):
            c = k + 1
            ix = cx + (P[k][0] - cx) * 0.5
            iy = cy + (P[k][1] - cy) * 0.5 + 4
            b.append(text(ix, iy, str(c), 11))
            if c in me:
                ux, uy = (P[k][0] - cx) / r, (P[k][1] - cy) / r
                q = (P[k][0] + ux * 22, P[k][1] + uy * 22)
                b.append(line(P[k][0], P[k][1], q[0], q[1], 1.5))
                tx, ty = P[k][0] + ux * 40, P[k][1] + uy * 34 + 5
                b.append(text(tx, ty, 'CH_3', 14))
        b.append(text(cx, 215, name, 15))
    save('s06-q3-1.svg', 700, 235, b)


@fig
def s06_q4_1():
    """モノガラクトシルジアシルグリセロール(MGDG)の構造(Haworth 式)"""
    b = []
    cx, cy = 120, 120
    gal = {1: ('O', 'H'), 2: ('H', 'OH'), 3: ('OH', 'H'), 4: ('OH', 'H'), 5: ('CH_2OH', '')}
    b += haworth(cx, cy, gal, fs=14)
    ox, oy = cx + 62, cy - 34
    b.append(line(ox + 9, oy - 5, 268, oy - 5, 1.5))
    b.append(text(272, oy, 'CH_2', 15, 'start'))
    b.append(line(279, oy + 8, 279, oy + 34, 1.5))
    b.append(text(272, oy + 50, 'CH–O–CO–R^2', 15, 'start'))
    b.append(line(279, oy + 58, 279, oy + 84, 1.5))
    b.append(text(272, oy + 100, 'CH_2–O–CO–R^1', 15, 'start'))
    b.append(text(420, oy + 2, '← グリセリンの C3', 13, 'start'))
    b.append(text(420, oy + 52, '← グリセリンの C2', 13, 'start'))
    b.append(text(420, oy + 102, '← グリセリンの C1', 13, 'start'))
    b.append(text(cx, 222, 'β-D-ガラクトピラノース部分', 13))
    save('s06-q4-1.svg', 560, 240, b)


if __name__ == '__main__':
    for _f in FIGS.values():
        _f()
