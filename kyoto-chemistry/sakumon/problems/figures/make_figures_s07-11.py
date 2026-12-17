# セット07〜11 の図(SVG)を生成する。  python3 make_figures_s07-11.py
# 既存の make_figures.py(セット01用)・make_figures_s02-06.py とは独立。補助関数は同じ書き方にそろえてある。
import math
import os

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
    """文字列のおおよその幅。"""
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
        w += 1.0 if ord(c) > 0x2E80 else (0.72 if c in 'OHCRNSPMGABTXQWKZ' else 0.5)
        i += 1
    return w * fs


def text(x, y, s, fs=16, anchor='middle', extra=''):
    if ('_' in s or '^' in s) and anchor != 'start':
        x -= tw(s, fs) / (2 if anchor == 'middle' else 1)
        anchor = 'start'
    return f'<text x="{x:.1f}" y="{y + fs * 0.34:.1f}" font-size="{fs}" text-anchor="{anchor}" {extra}>{rich(s, fs)}</text>'


def line(x1, y1, x2, y2, w=1.3, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{w}" {extra}/>'


def dline(x1, y1, x2, y2, w=1.0):
    return line(x1, y1, x2, y2, w, 'stroke-dasharray="5,4"')


def rect(x, y, w, h, fill='none', sw=1.3, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="#000" stroke-width="{sw}" {extra}/>'


def circle(x, y, r, fill='#fff', sw=1.2, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="#000" stroke-width="{sw}" {extra}/>'


def poly(pts, fill='none', sw=1.3, closed=True, extra=''):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    tag = 'polygon' if closed else 'polyline'
    return f'<{tag} points="{p}" fill="{fill}" stroke="#000" stroke-width="{sw}" {extra}/>'


def path(d, fill='none', sw=1.3, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="#000" stroke-width="{sw}" {extra}/>'


def arrow(x1, y1, x2, y2, label='', w=1.3, below=''):
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    px, py = -uy, ux
    hx, hy = x2 - ux * 10, y2 - uy * 10
    b = [line(x1, y1, hx, hy, w),
         f'<path d="M{x2:.1f},{y2:.1f} L{hx + px * 4.5:.1f},{hy + py * 4.5:.1f} L{hx - px * 4.5:.1f},{hy - py * 4.5:.1f} z" fill="#000"/>']
    if label:
        b.append(text((x1 + x2) / 2, (y1 + y2) / 2 - 14, label, 13))
    if below:
        b.append(text((x1 + x2) / 2, (y1 + y2) / 2 + 14, below, 13))
    return b


def eqarrow(x1, x2, y):
    """⇄(平衡・相互変換)"""
    b = arrow(x1, y - 4, x2, y - 4)
    b += arrow(x2, y + 4, x1, y + 4)
    return b


def save(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n' + '\n'.join(body) + '\n</svg>\n')
    with open(os.path.join(HERE, name), 'w') as f:
        f.write(svg)


def bond_between(x1, y1, x2, y2, gap1=10, gap2=10, w=1.3, double=False):
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    a = (x1 + ux * gap1, y1 + uy * gap1)
    b_ = (x2 - ux * gap2, y2 - uy * gap2)
    if not double:
        return [line(a[0], a[1], b_[0], b_[1], w)]
    px, py = -uy * 2.6, ux * 2.6
    return [line(a[0] + px, a[1] + py, b_[0] + px, b_[1] + py, w), line(a[0] - px, a[1] - py, b_[0] - px, b_[1] - py, w)]


# =====================================================================
# s07-q1-1 酸化アルミニウムの溶融塩電解
def s07_q1():
    b = []
    # 容器(内張りの炭素が陰極)
    b.append(rect(70, 120, 420, 180, '#fff', 3))
    b.append(rect(80, 130, 400, 160, '#fff', 1))
    # 液体アルミニウム
    b.append(rect(80, 250, 400, 40, '#d9d9d9', 1))
    b.append(text(280, 270, '液体のアルミニウム', 14))
    b.append(text(280, 205, 'Al_2O_3 を溶かした融解氷晶石', 14))
    # 陽極(炭素)
    for x in (130, 330):
        b.append(rect(x, 80, 90, 105, '#808080', 1.3))
        b.append(line(x + 45, 80, x + 45, 50, 1.5))
        # 気泡
        for dx, dy in ((-8, 0), (5, -9), (14, 4)):
            b.append(circle(x + 45 + dx + (64 if x == 130 else -74), 172 + dy, 4, '#fff', 1))
    b.append(line(175, 50, 375, 50, 1.5))
    b.append(text(275, 143, 'CO_2 の気泡', 13))
    # 電源
    b.append(line(275, 50, 275, 30, 1.5))
    b.append(line(262, 30, 288, 30, 2.5))
    b.append(line(268, 22, 282, 22, 1.5))
    b.append(text(300, 32, '+', 15, 'start'))
    b.append(line(275, 22, 275, 12, 1.5))
    b.append(line(275, 12, 530, 12, 1.5))
    b.append(line(530, 12, 530, 285, 1.5))
    b.append(line(530, 285, 490, 285, 1.5))
    b.append(text(300, 18, '−', 15, 'start'))
    b.append(text(250, 26, '電源', 13, 'end'))
    # ラベル
    b.append(line(220, 100, 255, 100, 0.8))
    b.append(text(258, 100, '陽極(炭素)', 13, 'start'))
    b.append(line(470, 296, 470, 318, 0.8))
    b.append(text(470, 326, '陰極(炭素の内張り)', 13, 'middle'))
    b.append(text(280, 118, '', 13))
    save('s07-q1-1.svg', 560, 345, b)


# s07-q2-1 分液漏斗
def s07_q2():
    b = []
    body = 'M135,60 L165,60 C215,90 230,150 222,200 C215,250 175,285 160,300 L140,300 C125,285 85,250 78,200 C70,150 85,90 135,60 Z'
    b.append('<defs><clipPath id="fun"><path d="' + body + '"/></clipPath></defs>')
    b.append(f'<rect x="60" y="120" width="180" height="85" fill="#efefef" clip-path="url(#fun)"/>')
    b.append(f'<rect x="60" y="205" width="180" height="100" fill="#bdbdbd" clip-path="url(#fun)"/>')
    b.append(path(body, 'none', 1.6))
    b.append(line(82, 120, 218, 120, 1))
    b.append(line(78, 205, 222, 205, 1))
    # 首と栓
    b.append(rect(138, 30, 24, 30, '#fff', 1.4))
    b.append(rect(134, 18, 32, 14, '#999', 1.2))
    # 脚とコック
    b.append(rect(144, 300, 12, 70, '#fff', 1.4))
    b.append(rect(128, 318, 44, 12, '#999', 1.2))
    b.append(text(250, 160, '上の層', 14, 'start'))
    b.append(line(222, 160, 246, 160, 0.8))
    b.append(text(250, 245, '下の層', 14, 'start'))
    b.append(line(212, 245, 246, 245, 0.8))
    b.append(text(178, 324, 'コック', 13, 'start'))
    b.append(text(172, 25, '栓', 13, 'start'))
    save('s07-q2-1.svg', 320, 385, b)


# s07-q3-1 反応1〜4
def s07_q3():
    b = []
    rows = [
        ('反応 1', 'R–MgX　+　R^1–CO–R^2', 'R^1–C(R)(R^2)–OH'),
        ('反応 2', '2 R–MgX　+　R\'–CO–O–R\'\'', 'R\'–C(R)_2–OH　+　R\'\'–OH'),
        ('反応 3', 'R–MgX　+　CO_2', 'R–COOH'),
        ('反応 4', 'R–MgX　+　H–O–R\'\'\'', 'R–H'),
    ]
    y = 34
    for lab, left, right in rows:
        b.append(text(20, y, lab, 15, 'start'))
        b.append(text(95, y, left, 16, 'start'))
        b += arrow(335, y, 395, y)
        b.append(text(405, y, right, 16, 'start'))
        y += 48
    b.append(text(20, y - 8, '反応 1〜3 は,反応後に希塩酸を加えたときの生成物を示す。R^1,R^2 は H または炭化水素基。', 12, 'start'))
    save('s07-q3-1.svg', 640, y + 6, b)


# s07-q4-1 臭化シアンによる切断
def s07_q4():
    b = []
    y = 70
    b.append(text(20, y, '…–NH–CH–CO–NH–…', 16, 'start'))
    cx = 20 + tw('…–NH–', 16) + tw('CH', 16) / 2
    b.append(line(cx, y + 10, cx, y + 24))
    b.append(text(cx, y + 34, 'CH_2', 15))
    b.append(line(cx, y + 44, cx, y + 56))
    b.append(text(cx, y + 66, 'CH_2', 15))
    b.append(line(cx, y + 76, cx, y + 88))
    b.append(text(cx, y + 98, 'S–CH_3', 15))
    b.append(text(cx - 5, y - 26, 'Met の部分', 12))
    b += arrow(215, y, 290, y, 'BrCN', below='H_2O')
    # ホモセリンラクトン(五員環)
    x0 = 300
    b.append(text(x0, y, '…–NH–CH', 16, 'start'))
    ca = (x0 + tw('…–NH–', 16) + tw('CH', 16) / 2, y)
    R = 30
    c = (ca[0] + R * 0.95, y + R * 0.95)
    pts = []
    for k in range(5):
        ang = math.radians(162 - 72 * k)
        pts.append((c[0] + R * math.cos(ang), c[1] - R * math.sin(ang)))
    # pts[0] を Cα に合わせる
    dx, dy = ca[0] - pts[0][0], ca[1] - pts[0][1]
    pts = [(px + dx, py + dy) for px, py in pts]
    labs = [None, 'C', 'O', 'CH_2', 'CH_2']
    for k in range(5):
        (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % 5]
        b += bond_between(x1, y1, x2, y2, 10, 11)
    for (px, py), lab in zip(pts[1:], labs[1:]):
        b.append(text(px + (8 if lab == 'CH_2' and px > ca[0] + 20 else 0), py, lab, 15))
    # C=O
    cpx, cpy = pts[1]
    b.append(line(cpx - 2.5, cpy - 11, cpx - 2.5, cpy - 26))
    b.append(line(cpx + 2.5, cpy - 11, cpx + 2.5, cpy - 26))
    b.append(text(cpx, cpy - 36, 'O', 15))
    b.append(text(ca[0] + 25, y + 88, 'ホモセリンラクトン(Hsl)', 12))
    b.append(text(470, y, '+　H_2N–…', 16, 'start'))
    b.append(text(470, y + 40, '+　CH_3SCN', 16, 'start'))
    save('s07-q4-1.svg', 600, 180, b)


# s08-q1-1 三方両錐と正八面体
def s08_q1():
    b = []
    # (a) 三方両錐
    cx, cy = 140, 140
    b.append(circle(cx, cy, 5, '#000'))
    ax = [(cx, cy - 95), (cx, cy + 95)]
    eq = [(cx + 90, cy + 8), (cx - 55, cy + 32), (cx - 40, cy - 28)]
    for p in ax:
        b.append(line(cx, cy, p[0], p[1], 1.5))
        b.append(circle(p[0], p[1], 4, '#fff'))
    for p in eq:
        b.append(line(cx, cy, p[0], p[1], 1.5))
        b.append(circle(p[0], p[1], 4, '#fff'))
    b.append(poly(eq, 'none', 0.9, True, 'stroke-dasharray="4,3"'))
    b.append(text(cx + 14, cy - 95, 'a', 15, 'start'))
    b.append(text(cx + 14, cy + 95, 'a', 15, 'start'))
    b.append(text(eq[0][0] + 14, eq[0][1], 'e', 15, 'start'))
    b.append(text(eq[1][0] - 12, eq[1][1] + 6, 'e', 15, 'end'))
    b.append(text(eq[2][0] - 12, eq[2][1] - 4, 'e', 15, 'end'))
    b.append(text(cx, 268, '(a) 三方両錐', 15))
    b.append(text(cx, 290, 'a: 軸位　e: 赤道位', 13))
    # (b) 正八面体
    cx, cy = 400, 140
    b.append(circle(cx, cy, 5, '#000'))
    sq = [(cx + 80, cy + 10), (cx + 30, cy + 42), (cx - 80, cy - 10), (cx - 30, cy - 42)]
    vt = [(cx, cy - 95), (cx, cy + 95)]
    for p in sq + vt:
        b.append(line(cx, cy, p[0], p[1], 1.5))
        b.append(circle(p[0], p[1], 4, '#fff'))
    b.append(poly(sq, 'none', 0.9, True, 'stroke-dasharray="4,3"'))
    b.append(text(cx, 268, '(b) 正八面体', 15))
    b.append(text(270, 312, '● 中心原子　○ 電子対の向く方向(頂点)', 13))
    save('s08-q1-1.svg', 540, 325, b)


# s08-q2-1 浸透圧の測定装置
def s08_q2():
    b = []
    # U 字管
    L1, L2, R1, R2 = 80, 120, 220, 260
    bottom = 300
    b.append(path(f'M{L1},40 L{L1},{bottom} L{R2},{bottom} L{R2},40', 'none', 1.6))
    b.append(path(f'M{L2},40 L{L2},{bottom - 40} L{R1},{bottom - 40} L{R1},40', 'none', 1.6))
    # 液
    hl, hr = 90, 170
    b.append(f'<rect x="{L1 + 0.8}" y="{hl}" width="{L2 - L1 - 1.6}" height="{bottom - hl - 0.8}" fill="#cfcfcf"/>')
    b.append(f'<rect x="{L2}" y="{bottom - 40 + 0.8}" width="{(R1 - L2) / 2}" height="{39.2}" fill="#cfcfcf"/>')
    b.append(f'<rect x="{(L2 + R1) / 2}" y="{bottom - 40 + 0.8}" width="{(R1 - L2) / 2}" height="{39.2}" fill="#f2f2f2"/>')
    b.append(f'<rect x="{R1 + 0.8}" y="{hr}" width="{R2 - R1 - 1.6}" height="{bottom - hr - 0.8}" fill="#f2f2f2"/>')
    b.append(path(f'M{L1},40 L{L1},{bottom} L{R2},{bottom} L{R2},40', 'none', 1.6))
    b.append(path(f'M{L2},40 L{L2},{bottom - 40} L{R1},{bottom - 40} L{R1},40', 'none', 1.6))
    # 半透膜
    mx = (L2 + R1) / 2
    b.append(line(mx, bottom - 40, mx, bottom, 2.5, 'stroke-dasharray="3,2"'))
    b.append(line(mx, bottom, mx, bottom + 18, 0.8))
    b.append(text(mx, bottom + 28, '半透膜', 13))
    # 液面と h
    b.append(dline(L2, hl, 300, hl))
    b.append(dline(R2, hr, 300, hr))
    b += arrow(295, (hl + hr) / 2, 295, hl + 1)
    b += arrow(295, (hl + hr) / 2, 295, hr - 1)
    b.append(text(305, (hl + hr) / 2, 'h', 16, 'start', 'font-style="italic"'))
    b.append(text(100, 28, '溶液', 14))
    b.append(text(240, 28, 'トルエン', 14))
    save('s08-q2-1.svg', 340, 345, b)


# いす形シクロヘキサン(3 次元座標から投影)
def chair(ox, oy, scale=1.0, flip=1):
    """教科書型のいす形。戻り値は炭素 0〜5 の座標・垂直位の先端・平行位の先端・上下(+1 上向き)。
    炭素 0 は ⓟ(flip=1)で右端の上向きの炭素。flip=-1 は環の反転後(左右を反転した図)で,
    各炭素の結合が面の上下どちらを向くかは保たれる。"""
    L, BL, BR, R = (0, 32), (33, 0), (100, 14), (148, 4)
    FR = (R[0] - (BL[0] - L[0]), R[1] - (BL[1] - L[1]))
    FL = (FR[0] - (BR[0] - BL[0]), FR[1] - (BR[1] - BL[1]))
    ring = [L, BL, BR, R, FR, FL]              # 環の順
    updown = [-1, 1, -1, 1, -1, 1]
    if flip == 1:
        idx = [3, 4, 5, 0, 1, 2]              # 炭素 0..5 → R, FR, FL, L, BL, BR
    else:
        ring = [(148 - x, y) for x, y in ring]  # 左右反転
        idx = [0, 5, 4, 3, 2, 1]              # 炭素 0..5 → L', FL', FR', R', BR', BL'
    pts = [(ox + scale * x, oy + scale * y) for x, y in ring]
    cx = sum(p[0] for p in pts) / 6
    cy = sum(p[1] for p in pts) / 6
    P, AX, EQ, UP = [], [], [], []
    for c in range(6):
        k = idx[c]
        x, y = pts[k]
        up = updown[k]
        a_, b_ = pts[(k + 1) % 6], pts[(k + 2) % 6]
        dx, dy = b_[0] - a_[0], b_[1] - a_[1]
        d = math.hypot(dx, dy)
        ux, uy = dx / d, dy / d
        if (x - cx) * ux + (y - cy) * uy < 0:
            ux, uy = -ux, -uy
        P.append((x, y))
        UP.append(up)
        AX.append((x, y - up * 40 * scale))
        EQ.append((x + ux * 36 * scale, y + uy * 36 * scale))
    return P, AX, EQ, UP


def s08_q3():
    b = []
    # (a)
    for (ox, flip, name) in ((125, 1, 'ⓟ'), (480, -1, 'ⓠ')):
        P, AX, EQ, UP = chair(ox - 85, 105, 1.15, flip)
        for k in range(6):
            b.append(line(*P[k], *P[(k + 1) % 6], 1.8))
        for k in range(6):
            if k == 0:
                continue
            b.append(line(*P[k], *AX[k], 2.8))
            b.append(line(*P[k], *EQ[k], 1.0))
        # 炭素 0 には置換基 X
        ring_ = [P[0], P[1], P[2], P[3], P[4], P[5]]
        if flip == 1:
            b.append(line(*P[0], *AX[0], 2.8))
            b.append(text(AX[0][0], AX[0][1] - 10, 'X', 15))
            b.append(line(*P[0], *EQ[0], 1.0))
            b.append(text(EQ[0][0] + 10, EQ[0][1], 'H', 13, 'start'))
            for k in (2, 4):
                b.append(text(AX[k][0], AX[k][1] - 9, 'H', 13))
            mx = (AX[2][0] + AX[4][0]) / 2
            my = (AX[2][1] + AX[4][1]) / 2 - 8
            rx = abs(AX[2][0] - AX[4][0]) / 2 + 22
            ry = abs(AX[2][1] - AX[4][1]) / 2 + 16
            b.append(f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="#000" stroke-width="1" stroke-dasharray="5,4"/>')
        else:
            b.append(line(*P[0], *AX[0], 2.8))
            b.append(text(AX[0][0], AX[0][1] + 10, 'H', 13))
            b.append(line(*P[0], *EQ[0], 1.0))
            b.append(text(EQ[0][0] + 10, EQ[0][1], 'X', 15, 'start'))
        b.append(text(ox, 225, name, 18))
    b += eqarrow(275, 345, 125)
    b.append(text(310, 103, '環の反転', 13))
    b.append(text(320, 255, '(a) いす形(太線: 垂直位の結合,細線: 平行位の結合)', 14))
    # (b) 取り除かれる H と Cl
    P, AX, EQ, UP = chair(230, 345, 1.25, 1)
    for k in range(6):
        b.append(line(*P[k], *P[(k + 1) % 6], 1.8))
    k1 = 3  # 下向きの垂直位をもつ炭素(左端)
    k2 = 4  # 隣の炭素(上向きの垂直位)
    b.append(line(*P[k1], *AX[k1], 2.8))
    b.append(text(AX[k1][0], AX[k1][1] + 12, 'Cl', 16))
    b.append(line(*P[k2], *AX[k2], 2.8))
    b.append(text(AX[k2][0], AX[k2][1] - 12, 'H', 16))
    b.append(text(320, 465, '(b) 垂直位の Cl と,隣の炭素原子の反対向きの垂直位の H', 14))
    save('s08-q3-1.svg', 650, 480, b)


# s08-q4-1 ホスファチジルコリン
def s08_q4():
    b = []
    x = 60
    ys = [50, 115, 180]
    labs = ['CH_2', 'CH', 'CH_2']
    for i, (y, lab) in enumerate(zip(ys, labs)):
        b.append(text(x, y, lab, 16))
        b.append(text(x - 32, y, str(i + 1), 13, 'middle'))
    for i in range(2):
        b.append(line(x, ys[i] + 11, x, ys[i + 1] - 11))
    rest = ['–O–CO–R^1', '–O–CO–R^2', '–O–P(=O)(O^-)–O–CH_2–CH_2–N^+(CH_3)_3']
    for y, r, lab in zip(ys, rest, labs):
        b.append(text(x + tw(lab, 16) / 2 + 1, y, r, 16, 'start'))
    # 2 位のエステル結合 O–C の位置に矢印
    xo = x + tw('CH', 16) / 2 + 1 + tw('–O', 16) + 2
    b += arrow(xo + 5, 150, xo + 5, 125)
    b.append(text(xo + 14, 154, '酵素 Z が加水分解する結合', 12, 'start'))
    save('s08-q4-1.svg', 470, 205, b)


# s09-q1-1 実験の流れ
def box(x, y, w, h, s, fs=13):
    lines = s.split('\n')
    b = [rect(x, y, w, h, '#fff', 1.2)]
    for i, t in enumerate(lines):
        b.append(text(x + w / 2, y + h / 2 + (i - (len(lines) - 1) / 2) * (fs + 5), t, fs))
    return b


def s09_q1():
    b = []
    b.append(text(120, 20, '実験1', 15))
    b += box(30, 35, 180, 40, '試料 1.000 g')
    b += arrow(120, 75, 120, 115, '', below='')
    b.append(text(130, 95, '空気中,1000 ℃ に加熱', 12, 'start'))
    b += box(30, 115, 180, 40, 'Mn_3O_4　0.858 g')
    b.append(text(400, 20, '実験2', 15))
    b += box(310, 35, 180, 40, '試料 0.500 g')
    b += arrow(400, 75, 400, 120)
    b.append(text(410, 90, 'FeSO_4 水溶液(0.500 mol/L)25.0 mL', 12, 'start'))
    b.append(text(410, 106, '+ 希硫酸', 12, 'start'))
    b += box(310, 120, 180, 50, 'Mn^{2+},Fe^{3+},\n残った Fe^{2+} を含む溶液')
    b += arrow(400, 170, 400, 215)
    b.append(text(410, 185, 'K_2Cr_2O_7 水溶液(0.0200 mol/L)', 12, 'start'))
    b.append(text(410, 201, 'で滴定:19.9 mL', 12, 'start'))
    b += box(310, 215, 180, 40, '滴定の終点')
    save('s09-q1-1.svg', 640, 270, b)


# s09-q2-1 蒸気圧のグラフ
def s09_q2():
    b = []
    X0, X1, Y0, Y1 = 2.8, 4.1, 2.5, 5.0
    left, right, top, bot = 80, 500, 30, 330

    def px(x):
        return left + (x - X0) / (X1 - X0) * (right - left)

    def py(y):
        return bot - (y - Y0) / (Y1 - Y0) * (bot - top)
    b.append(line(left, bot, right, bot, 1.3))
    b.append(line(left, bot, left, top, 1.3))
    for k in range(3, 9):
        x = 2.8 + 0.2 * k - 0.6
        x = round(2.8 + 0.2 * (k - 2), 1)
        if x > X1:
            continue
        b.append(line(px(x), bot, px(x), bot + 5))
        b.append(text(px(x), bot + 18, f'{x:.1f}', 13))
    for y in (2.5, 3.0, 3.5, 4.0, 4.5, 5.0):
        b.append(line(left - 5, py(y), left, py(y)))
        b.append(text(left - 9, py(y), f'{y:.1f}', 13, 'end'))
    b.append(text((left + right) / 2, bot + 42, '1000 / T 〔1/K〕', 14))
    b.append(f'<text x="22" y="{(top + bot) / 2:.0f}" font-size="14" text-anchor="middle" transform="rotate(-90 22 {(top + bot) / 2:.0f})">log<tspan dy="4" font-size="10">10</tspan><tspan dy="-4"> p</tspan></text>')
    xt = (11.90 - 10.04) / (2.30 - 1.78)
    liq = lambda x: 10.04 - 1.78 * x
    sol = lambda x: 11.90 - 2.30 * x
    b.append(line(px(2.85), py(liq(2.85)), px(xt), py(liq(xt)), 1.6))
    b.append(line(px(xt), py(sol(xt)), px(4.05), py(sol(4.05)), 1.6))
    for x, y in ((3.00, 4.700), (3.40, 3.988)):
        b.append(circle(px(x), py(y), 4.5, '#fff', 1.4))
    for x, y in ((3.80, 3.160), (4.00, 2.700)):
        b.append(circle(px(x), py(y), 4.5, '#000', 1.4))
    b.append(text(px(3.1), py(liq(3.1)) - 22, '液体', 14))
    b.append(text(px(3.92), py(sol(3.92)) + 24, '固体', 14))
    save('s09-q2-1.svg', 530, 390, b)


# s09-q3-1 反応1・反応2 の例
def s09_q3():
    b = []
    b.append(text(20, 30, '反応 1 の例', 15, 'start'))
    b.append(text(30, 75, '(CH_3)_2C(OH)–CH_2–OH', 16, 'start'))
    b += arrow(250, 75, 320, 75, '酸')
    b.append(text(330, 75, '(CH_3)_2CH–CHO　+　H_2O', 16, 'start'))
    b.append(text(20, 130, '反応 2 の例', 15, 'start'))
    b.append(text(30, 175, '(CH_3)_2C(OH)–CH_2–OH', 16, 'start'))
    b += arrow(250, 175, 320, 175, 'HIO_4')
    b.append(text(330, 175, '(CH_3)_2C=O　+　HCHO', 16, 'start'))
    save('s09-q3-1.svg', 600, 200, b)


# s09-q4-1 共重合体の組成曲線 ①〜④
def s09_q4():
    b = []
    sets = [(2.5, 0.40), (0.40, 0.040), (0.040, 0.40), (0.01, 0.01)]
    size = 150
    for i, (r1, r2) in enumerate(sets):
        ox = 60 + (i % 2) * 250
        oy = 30 + (i // 2) * 230
        b.append(rect(ox, oy, size, size, 'none', 1.2))
        b.append(dline(ox, oy + size, ox + size, oy, 0.8))
        pts = []
        for k in range(0, 201):
            f = k / 200
            if f in (0.0, 1.0):
                F = f
            else:
                x = f / (1 - f)
                y = x * (r1 * x + 1) / (x + r2)
                F = y / (1 + y)
            pts.append((ox + f * size, oy + size - F * size))
        b.append(poly(pts, 'none', 1.8, False))
        for t in (0, 0.5, 1):
            b.append(text(ox + t * size, oy + size + 14, f'{t:g}', 11))
            b.append(text(ox - 6, oy + size - t * size, f'{t:g}', 11, 'end'))
        b.append(text(ox + size / 2, oy + size + 32, '単量体中の S の割合', 12))
        b.append(f'<text x="{ox - 34}" y="{oy + size / 2:.0f}" font-size="12" text-anchor="middle" transform="rotate(-90 {ox - 34} {oy + size / 2:.0f})">共重合体中の S の割合</text>')
        b.append(text(ox + size + 18, oy + 10, '①②③④'[i], 18))
    save('s09-q4-1.svg', 510, 460, b)


# s10-q1-1 閃亜鉛鉱型構造と四面体配位
def s10_q1():
    b = []
    a = 160
    ox, oy = 40, 235
    dxz, dyz = 0.45, -0.32

    def P(x, y, z):  # x 右,y 上,z 奥(斜投影)
        return (ox + a * (x + dxz * z), oy - a * y + a * dyz * z * -1 * -1)

    def Q(x, y, z):
        return (ox + a * (x + 0.5 * z), oy - a * (y + 0.2 * z))
    corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    edges = [(c1, c2) for c1 in corners for c2 in corners if c1 < c2 and sum(abs(p - q) for p, q in zip(c1, c2)) == 1]
    for c1, c2 in edges:
        hidden = (c1[0] == 0 and c2[0] == 0 and (c1[2] == 1 and c2[2] == 1)) or False
        p1, p2 = Q(*c1), Q(*c2)
        back = (0 in (c1[0], c2[0])) and (c1[0] == c2[0] == 0) and (c1[1] == c2[1] == 0 or c1[2] == c2[2] == 1)
        if (c1 == (0, 0, 1) or c2 == (0, 0, 1)):
            b.append(dline(*p1, *p2, 0.9))
        else:
            b.append(line(*p1, *p2, 1.0))
    fcc = corners + [(0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5)]
    zn = [(0.25, 0.25, 0.25), (0.75, 0.75, 0.25), (0.75, 0.25, 0.75), (0.25, 0.75, 0.75)]
    atoms = [(c, 'S') for c in fcc] + [(c, 'Zn') for c in zn]
    atoms.sort(key=lambda t: -t[0][2])
    for (c, kind) in atoms:
        x, y = Q(*c)
        if kind == 'S':
            b.append(circle(x, y, 11, '#fff', 1.3))
        else:
            b.append(circle(x, y, 7, '#000', 1))
    b.append(text(ox + a * 0.75, 272, '(a) 閃亜鉛鉱型構造の単位格子', 14))
    b.append(circle(ox + 20, 300, 10, '#fff'))
    b.append(text(ox + 36, 300, 'S^{2-}', 13, 'start'))
    b.append(circle(ox + 110, 300, 6, '#000'))
    b.append(text(ox + 122, 300, 'Zn^{2+}', 13, 'start'))
    # (b)
    a = 130
    ox, oy = 410, 215
    corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    edges = [(c1, c2) for c1 in corners for c2 in corners if c1 < c2 and sum(abs(p - q) for p, q in zip(c1, c2)) == 1]
    for c1, c2 in edges:
        p1, p2 = Q(*c1), Q(*c2)
        if (c1 == (0, 0, 1) or c2 == (0, 0, 1)):
            b.append(dline(*p1, *p2, 0.9))
        else:
            b.append(line(*p1, *p2, 1.0))
    tet = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    cen = Q(0.5, 0.5, 0.5)
    for c in tet:
        b.append(dline(*cen, *Q(*c), 0.8))
    for c in sorted(tet, key=lambda t: -t[2]):
        b.append(circle(*Q(*c), 13, '#fff', 1.3))
    b.append(circle(*cen, 6, '#000', 1))
    p1, p2 = Q(0, 0, 0), Q(1, 0, 0)
    b.append(text((p1[0] + p2[0]) / 2, p1[1] + 20, 's', 16, 'middle', 'font-style="italic"'))
    b.append(text(ox + a * 0.7, 272, '(b) 陰イオン 4 個と陽イオン 1 個', 14))
    save('s10-q1-1.svg', 660, 320, b)


# s10-q2-1 分子のまま吸着/解離して吸着
def s10_q2():
    b = []
    for side, ox in ((0, 30), (1, 330)):
        y = 150
        for k in range(6):
            b.append(rect(ox + 40 * k, y, 40, 22, '#e6e6e6', 1))
        if side == 0:
            b.append(circle(ox + 60, y - 14, 13, '#fff', 1.3))
            b.append(text(ox + 60, y - 14, 'A', 13))
            b.append(circle(ox + 180, 50, 13, '#fff', 1.3))
            b.append(text(ox + 180, 50, 'A', 13))
            b += arrow(ox + 180, 66, ox + 180, y - 8)
            b.append(text(ox + 120, 215, '分子のまま吸着', 14))
        else:
            b.append(circle(ox + 60, y - 11, 10, '#fff', 1.3))
            b.append(text(ox + 60, y - 11, 'H', 12))
            b.append(circle(ox + 100, y - 11, 10, '#fff', 1.3))
            b.append(text(ox + 100, y - 11, 'H', 12))
            b.append(circle(ox + 151, 50, 10, '#fff', 1.3))
            b.append(circle(ox + 169, 50, 10, '#fff', 1.3))
            b.append(text(ox + 151, 50, 'H', 12))
            b.append(text(ox + 169, 50, 'H', 12))
            b += arrow(ox + 160, 66, ox + 160, y - 8)
            b.append(path(f'M{ox + 122},{y + 26} L{ox + 122},{y + 31} L{ox + 198},{y + 31} L{ox + 198},{y + 26}', 'none', 0.8))
            b.append(text(ox + 160, y + 44, '隣り合う 2 個の空いた席', 11))
            b.append(text(ox + 120, 215, '解離して吸着', 14))
        b.append(text(ox + 120, 238, '(□ は 1 個の席)', 12))
    save('s10-q2-1.svg', 620, 255, b)


# s10-q3-1 オキシムの幾何異性体と転位
def oxime(cx, cy, oh_up):
    b = []
    b.append(text(cx, cy, 'C', 16))
    r1 = (cx - 45, cy - 30)
    r2 = (cx - 45, cy + 30)
    b += bond_between(cx, cy, *r1, 9, 12)
    b += bond_between(cx, cy, *r2, 9, 12)
    b.append(text(r1[0] - 6, r1[1], 'R^1', 16))
    b.append(text(r2[0] - 6, r2[1], 'R^2', 16))
    n = (cx + 50, cy)
    b += bond_between(cx, cy, *n, 9, 9, double=True)
    b.append(text(n[0], n[1], 'N', 16))
    oh = (n[0] + 40, cy - 30 if oh_up else cy + 30)
    b += bond_between(*n, *oh, 9, 12)
    b.append(text(oh[0] + 8, oh[1], 'OH', 16))
    return b


def s10_q3():
    b = []
    b += oxime(80, 70, True)
    b.append(text(20, 130, '(a)', 15, 'start'))
    b += arrow(200, 70, 270, 70, '濃硫酸')
    b.append(text(280, 70, 'R^1–CO–NH–R^2', 16, 'start'))
    b.append(text(280, 98, '(R^2 が窒素原子へ移る)', 12, 'start'))
    b += oxime(80, 190, False)
    b.append(text(20, 250, '(b)', 15, 'start'))
    b += arrow(200, 190, 270, 190, '濃硫酸')
    b.append(text(280, 190, 'R^2–CO–NH–R^1', 16, 'start'))
    b.append(text(280, 218, '(R^1 が窒素原子へ移る)', 12, 'start'))
    save('s10-q3-1.svg', 470, 265, b)


def s10_q3_ans():
    b = []
    cx, cy, R = 150, 120, 62
    labs = ['N', 'C', 'CH_2', 'CH_2', 'CH_2', 'CH_2', 'CH_2']
    pts = []
    for k in range(7):
        ang = math.radians(90 + 360 * k / 7)
        pts.append((cx + R * math.cos(ang), cy - R * math.sin(ang)))
    for k in range(7):
        b += bond_between(*pts[k], *pts[(k + 1) % 7], 11, 11)
    for (x, y), lab in zip(pts, labs):
        b.append(text(x, y, lab, 15))
    # N–H
    nx, ny = pts[0]
    b.append(line(nx, ny - 11, nx, ny - 25))
    b.append(text(nx, ny - 34, 'H', 15))
    # C=O(外向き)
    x, y = pts[1]
    ux, uy = (x - cx) / R, (y - cy) / R
    px, py = -uy * 2.6, ux * 2.6
    for s in (1, -1):
        b.append(line(x + ux * 11 + s * px, y + uy * 11 + s * py, x + ux * 26 + s * px, y + uy * 26 + s * py))
    b.append(text(x + ux * 37, y + uy * 37, 'O', 15))
    save('s10-q3-ans-H.svg', 300, 230, b)


# s10-q4-1 セルロースのグルコース単位
def s10_q4():
    b = []
    # ハース式(簡略): C1 右,C2 右下,C3 左下,C4 左,C5 左上(奥),O 右上(奥)
    C = {1: (330, 120), 2: (285, 160), 3: (195, 160), 4: (150, 120), 5: (195, 82), 'O': (285, 82)}
    ringorder = [1, 2, 3, 4, 5, 'O']
    for i in range(6):
        p1, p2 = C[ringorder[i]], C[ringorder[(i + 1) % 6]]
        w = 3.5 if (ringorder[i], ringorder[(i + 1) % 6]) in ((2, 3),) else 1.5
        if ringorder[i] == 'O' or ringorder[(i + 1) % 6] == 'O':
            b += bond_between(*p1, *p2, 9 if ringorder[i] == 'O' else 0, 9 if ringorder[(i + 1) % 6] == 'O' else 0, 1.5)
        else:
            b.append(line(*p1, *p2, w))
    b.append(text(*C['O'], 'O', 16))
    for k in (1, 2, 3, 4, 5):
        x, y = C[k]
        b.append(text(x + (10 if k in (1, 2) else -10), y + (14 if k in (2, 3) else -2) - (0 if k in (2, 3) else 10), str(k), 11))
    # 置換基
    x, y = C[1]
    b.append(line(x, y, x, y - 34))
    b.append(text(x, y - 44, 'O', 16))
    b.append(line(x + 9, y - 44, x + 40, y - 44))
    b.append(text(x + 46, y - 44, '…', 16, 'start'))
    b.append(line(x, y, x, y + 26))
    b.append(text(x, y + 36, 'H', 14))
    x, y = C[2]
    b.append(line(x, y, x, y + 30))
    b.append(text(x, y + 42, 'OH', 15))
    b.append(line(x, y, x, y - 24))
    b.append(text(x, y - 32, 'H', 14))
    x, y = C[3]
    b.append(line(x, y, x, y - 30))
    b.append(text(x, y - 40, 'OH', 15))
    b.append(line(x, y, x, y + 24))
    b.append(text(x, y + 34, 'H', 14))
    x, y = C[4]
    b.append(line(x, y, x, y + 32))
    b.append(text(x, y + 42, 'O', 16))
    b.append(line(x - 9, y + 42, x - 40, y + 42))
    b.append(text(x - 46, y + 42, '…', 16, 'end'))
    b.append(line(x, y, x, y - 24))
    b.append(text(x, y - 32, 'H', 14))
    x, y = C[5]
    b.append(line(x, y, x, y - 30))
    b.append(text(x, y - 40, 'CH_2OH', 15))
    b.append(text(x - 38, y - 40, '6', 11))
    b.append(text(240, 230, '「…」はとなりのグルコース単位につながることを示す', 13))
    save('s10-q4-1.svg', 480, 245, b)


# s11-q1-1 NO2 の分圧の時間変化 ①〜④
def s11_q1():
    b = []
    curves = [
        lambda t: 1.5 if t < 0 else 2.25 + 0.75 * math.exp(-t / 0.25),
        lambda t: 1.5 if t < 0 else 1.5 + 1.5 * math.exp(-t / 0.25),
        lambda t: 1.5 if t < 0 else 2.25 - 0.75 * math.exp(-t / 0.25),
        lambda t: 1.5 if t < 0 else 3.0,
    ]
    W, H = 190, 130
    for i, f in enumerate(curves):
        ox = 50 + (i % 2) * 270
        oy = 40 + (i // 2) * 205
        b.append(line(ox, oy + H, ox + W, oy + H))
        b.append(line(ox, oy + H, ox, oy))

        def py(p):
            return oy + H - p / 3.5 * H
        for p in (1.0, 2.0, 3.0):
            b.append(line(ox - 4, py(p), ox, py(p)))
            b.append(text(ox - 8, py(p), f'{p:.1f}', 11, 'end'))
            b.append(f'<line x1="{ox}" y1="{py(p):.1f}" x2="{ox + W}" y2="{py(p):.1f}" stroke="#999" stroke-width="0.5" stroke-dasharray="2,3"/>')
        t0 = ox + 40
        b.append(line(t0, oy + H, t0, oy + H + 5))
        b.append(text(t0, oy + H + 15, '0', 11))
        b.append(text(ox + W - 6, oy + H + 15, '時間', 11, 'end'))
        pts = []
        for k in range(-40, 151):
            t = k / 100
            x = t0 + k
            pts.append((x, py(f(t))))
        # 時刻 0 の不連続を縦線で
        seg1 = [p for p, k in zip(pts, range(-40, 151)) if k < 0] + [(t0, py(1.5))]
        seg2 = [(t0, py(f(0)))] + [p for p, k in zip(pts, range(-40, 151)) if k >= 0]
        b.append(poly(seg1, 'none', 1.8, False))
        if abs(f(0) - 1.5) > 1e-6:
            b.append(line(t0, py(1.5), t0, py(f(0)), 1.8))
        b.append(poly(seg2, 'none', 1.8, False))
        b.append(text(ox + W + 18, oy + 8, '①②③④'[i], 18))
        b.append(text(ox - 30, oy - 14, 'NO_2 の分圧〔×10^4 Pa〕', 11, 'start'))
    save('s11-q1-1.svg', 560, 400, b)


# s11-q2-1 ミセルの模式図
def s11_q2():
    b = []
    cx, cy, R = 170, 160, 95
    n = 18
    for k in range(n):
        th = 2 * math.pi * k / n
        hx, hy = cx + R * math.cos(th), cy + R * math.sin(th)
        # 尾(ジグザグ)
        pts = []
        for j in range(7):
            r = R - 10 - j * 10
            off = 5 if j % 2 else -5
            pts.append((cx + r * math.cos(th) - off * math.sin(th), cy + r * math.sin(th) + off * math.cos(th)))
        b.append(poly(pts, 'none', 1.1, False))
        b.append(circle(hx, hy, 8, '#fff', 1.2))
        b.append(text(hx, hy, '−', 11))
    # Na+
    for k in (1, 4, 7, 10, 13, 16):
        th = 2 * math.pi * (k + 0.5) / n
        b.append(text(cx + (R + 17) * math.cos(th), cy + (R + 17) * math.sin(th), 'Na^+', 11))
    for (x, y) in ((330, 50), (350, 250), (25, 285), (40, 30)):
        b.append(text(x, y, 'Na^+', 12))
    b.append(circle(320, 160, 8, '#fff', 1.2))
    b.append(text(320, 160, '−', 11))
    pts = [(320 + 10 + 10 * j, 160 + (5 if j % 2 else -5)) for j in range(7)]
    b.append(poly(pts, 'none', 1.1, False))
    b.append(text(370, 185, 'ミセルに入っていない DS^-', 12))
    b.append(text(250, 320, '○(−):–OSO_3^- の部分　ジグザグ線:C_{12}H_{25}– の部分', 12))
    save('s11-q2-1.svg', 500, 340, b)


# s11-q3-1 シン付加とアンチ付加
def s11_q3():
    b = []
    for i, (name, below) in enumerate((('シン付加', False), ('アンチ付加', True))):
        ox = 40 + i * 290
        plane = [(ox, 120), (ox + 160, 120), (ox + 210, 70), (ox + 50, 70)]
        b.append(poly(plane, '#efefef', 1.0))
        c1, c2 = (ox + 70, 95), (ox + 140, 95)
        b.append(line(c1[0] + 8, c1[1] - 2.5, c2[0] - 8, c2[1] - 2.5, 1.5))
        b.append(line(c1[0] + 8, c1[1] + 2.5, c2[0] - 8, c2[1] + 2.5, 1.5))
        b.append(text(*c1, 'C', 15))
        b.append(text(*c2, 'C', 15))
        b.append(circle(c1[0], 30, 11, '#fff'))
        b.append(text(c1[0], 30, 'X', 13))
        b += arrow(c1[0], 42, c1[0], 82)
        if below:
            b.append(circle(c2[0], 165, 11, '#fff'))
            b.append(text(c2[0], 165, 'Y', 13))
            b += arrow(c2[0], 153, c2[0], 108)
        else:
            b.append(circle(c2[0], 30, 11, '#fff'))
            b.append(text(c2[0], 30, 'Y', 13))
            b += arrow(c2[0], 42, c2[0], 82)
        b.append(text(ox + 105, 200, name, 15))
    b.append(text(290, 228, '灰色の面: C=C 結合の 2 個の炭素原子と,それに結合した 4 個の原子を含む平面', 12))
    save('s11-q3-1.svg', 580, 245, b)


# s11-q4-1 電気泳動の結果
def s11_q4():
    b = []
    S = 'AGCTTGACCATG'
    lanes = [('G', 'G'), ('A+G', 'AG'), ('C+T', 'CT'), ('C', 'C')]
    top, step = 60, 26
    x0, lw = 110, 80

    def ypos(L):
        return top + (11 - L) * step + 10
    b.append(rect(x0 - 20, top - 15, len(lanes) * lw + 20, 11 * step + 30, '#fafafa', 1))
    for L in range(1, 12):
        b.append(text(x0 - 30, ypos(L), str(L), 13, 'end'))
    for j, (name, bases) in enumerate(lanes):
        cx = x0 + j * lw + lw / 2 - 10
        b.append(text(cx, top - 30, name, 15))
        b.append(rect(cx - 25, top - 12, 50, 6, '#888', 0.8))
        for p in range(2, 13):
            if S[p - 1] in bases:
                b.append(rect(cx - 25, ypos(p - 1) - 4, 50, 8, '#000', 0.5))
    b.append(text(x0 - 30, top - 30, '長さ', 12, 'end'))
    b += arrow(x0 + 4 * lw + 20, top, x0 + 4 * lw + 20, top + 11 * step)
    b.append(text(x0 + 4 * lw + 32, top + 5.5 * step, '泳動の向き', 12, 'start'))
    b.append(text(x0 + 2 * lw - 10, top + 11 * step + 40, '上端の灰色の帯は試料を入れた位置', 12))
    save('s11-q4-1.svg', 580, top + 11 * step + 60, b)


if __name__ == '__main__':
    for f in (s07_q1, s07_q2, s07_q3, s07_q4, s08_q1, s08_q2, s08_q3, s08_q4,
              s09_q1, s09_q2, s09_q3, s09_q4, s10_q1, s10_q2, s10_q3, s10_q3_ans,
              s10_q4, s11_q1, s11_q2, s11_q3, s11_q4):
        f()
    print('done')
