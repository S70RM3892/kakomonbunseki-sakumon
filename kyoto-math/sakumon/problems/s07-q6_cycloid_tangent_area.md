---
set: 7
daimon: 6
field: 微分(媒介変数)
title: サイクロイドの弧を 1:3 に分ける点の接線と囲まれた部分
points: 35
minutes: 30
---
# サイクロイドの弧を 1:3 に分ける点での接線と囲まれた部分（数III 微分・積分: 媒介変数 / 微分＋積分 / 30 分 / やや難）

狙い: 2025 第3問(曲線上の点での接線・法線から量を作る)・2023 第5問(式から図形を把握し正確に計算)の型。弧長で点を決め(半角公式が鍵), 接線と $x$ 軸と弧で囲む部分を把握する。接線の $x$ 切片が負になり, 領域が $y$ 軸の左にはみ出す点と, 弧が接線の下にあること(凹性)の確認が把握の山。

## 問題

座標平面上の曲線 $C$ を, 媒介変数 $\theta$ を用いて
$$x=\theta-\sin\theta,\qquad y=1-\cos\theta\qquad(0\le\theta\le2\pi)$$
で定める. 原点 O から $C$ に沿って測った弧の長さが $C$ 全体の長さの $\dfrac14$ となる $C$ 上の点を P とする. P における $C$ の接線を $\ell$ とするとき, $\ell$ と $x$ 軸, および $C$ の O から P までの部分で囲まれた図形の面積を求めよ.

## 解答

**弧長**: $\frac{dx}{d\theta}=1-\cos\theta$, $\frac{dy}{d\theta}=\sin\theta$ より
$$\left(\frac{dx}{d\theta}\right)^2+\left(\frac{dy}{d\theta}\right)^2=2-2\cos\theta=4\sin^2\frac\theta2 .$$
$0\le\theta\le2\pi$ で $\sin\frac\theta2\ge0$ なので, $\theta=0$ から $\theta$ までの弧長は
$$s(\theta)=\int_0^\theta2\sin\frac u2\,du=4\left(1-\cos\frac\theta2\right).$$
全体の長さは $s(2\pi)=8$。$s(\theta)=2$ となるのは $\cos\frac\theta2=\frac12$, $0\le\frac\theta2\le\pi$ より $\theta=\frac{2\pi}3$。よって
$$\mathrm P\left(\frac{2\pi}3-\frac{\sqrt3}2,\ \frac32\right).$$

**接線**: $0<\theta<2\pi$ で $\frac{dy}{dx}=\frac{\sin\theta}{1-\cos\theta}=\frac{1}{\tan\frac\theta2}$ なので P での傾きは $\frac1{\sqrt3}$。
$$\ell:\ y=\frac{1}{\sqrt3}\left(x-x_{\rm P}\right)+\frac32,\qquad x_{\rm P}=\frac{2\pi}3-\frac{\sqrt3}2 .$$
$\ell$ と $x$ 軸の交点の $x$ 座標は $x_0=x_{\rm P}-\frac{3\sqrt3}2=\frac{2\pi}3-2\sqrt3$。$\frac{2\pi}3<2.1<3.4<2\sqrt3$ なので $x_0<0$。

**弧と接線の位置関係**: $0<\theta<2\pi$ で
$$\frac{d^2y}{dx^2}=\frac{d}{d\theta}\left(\frac1{\tan\frac\theta2}\right)\Big/\frac{dx}{d\theta}=\frac{-\frac{1}{2\sin^2\frac\theta2}}{2\sin^2\frac\theta2}=-\frac{1}{4\sin^4\frac\theta2}<0 .$$
$x=\theta-\sin\theta$ は $\theta$ について増加なので $C$ は $y=Y(x)$ $(0\le x\le2\pi)$ のグラフで, 上に凸。よって $0\le x\le x_{\rm P}$ で $C$ は $\ell$ の下側にあり, P 以外で $\ell$ と共有点をもたない。また $C$ は $y\ge0$ にある。

したがって囲まれた図形は, $x$ 軸上の点 $(x_0,0)$, $(x_{\rm P},0)$ と P を頂点とする三角形から, $C$ と $x$ 軸と直線 $x=x_{\rm P}$ で囲まれた部分を除いたもの(図1)。

三角形の面積は $\frac12\cdot\frac{3\sqrt3}2\cdot\frac32=\frac{9\sqrt3}8$。除く部分の面積は
$$\int_0^{x_{\rm P}}y\,dx=\int_0^{2\pi/3}(1-\cos\theta)^2d\theta=\int_0^{2\pi/3}\left(\frac32-2\cos\theta+\frac{\cos2\theta}2\right)d\theta$$
$$=\left[\frac32\theta-2\sin\theta+\frac{\sin2\theta}4\right]_0^{2\pi/3}=\pi-\sqrt3-\frac{\sqrt3}8=\pi-\frac{9\sqrt3}8 .$$
よって求める面積は
$$\frac{9\sqrt3}8-\left(\pi-\frac{9\sqrt3}8\right)=\frac{9\sqrt3}4-\pi .$$

**答**: $\dfrac{9\sqrt3}{4}-\pi$

## 採点基準

満点 35 点。

- 方針・立式(10 点)
  - 速さ $2\sin\frac\theta2$(半角公式, 絶対値の処理)と弧長の式: 6 点
  - 全長 8 と $\theta=\frac{2\pi}3$, P の座標: 4 点
- 主要な計算・把握(15 点)
  - 接線の方程式と $x$ 切片 $\frac{2\pi}3-2\sqrt3$: 4 点
  - $x_0<0$ の確認と, 弧が接線の下にあること(凹性またはそれに代わる根拠): 5 点(凹性の根拠がなく図だけ: 2 点)
  - $\int y\,dx$ の置換と計算 $\pi-\frac{9\sqrt3}8$: 6 点
- 結論(10 点)
  - 三角形 − 弧の下の面積 という立式: 5 点
  - 答: 5 点
- $\sqrt{2-2\cos\theta}$ を $2\sin\theta$ などと誤った場合: 弧長の 6 点は 0, 以降は誤った $\theta$ に沿って処理していれば方針点のみ。
- 計算ミスで答えだけ違う: −5 点。

## 解説

**把握のポイント**: 図を描くと, 接線は O の左で $x$ 軸に達し, 領域は「三角形から弧の下を引いたもの」とわかる。答案では凹性(または $\ell$ と $C$ の差の符号)で「弧が接線より下」を一言示すと論証が閉じる。

![図1](figures/s07-q6-1.svg)

**弧長の 1:3**: 弧長 $4(1-\cos\frac\theta2)$ は $\theta$ に比例しない。「$\theta$ を 4 等分して $\theta=\frac\pi2$」とするのが典型的な誤り($s(\frac\pi2)=4-2\sqrt2\approx1.17$)。

**接線の傾き**: $\frac{dy}{dx}=\cot\frac\theta2$ なので, 接線は「P と弧の頂点 $(\pi,2)$ を結ぶ…」のような幾何的性質(接線は転がる円の最高点を通る)からも求まる。P の時点で円の中心は $(\frac{2\pi}3,1)$, 最高点は $(\frac{2\pi}3,2)$ で, P から最高点への傾きは $\frac{2-\frac32}{\frac{\sqrt3}2}=\frac1{\sqrt3}$。

## 出典・検証

- 自作問題。blueprint.md セット 07 第6問。
- 検算: `checks/check_s06-10_set07.py`(q6)。sympy で全長 8, $s(\frac{2\pi}3)=2$, 傾き $\frac{\sqrt3}3$, $x$ 切片 $\frac{2\pi}3-2\sqrt3\approx-1.3697$, 面積 $\frac{9\sqrt3}4-\pi\approx0.75552$。$x$ 方向に 4001 点で「接線 − 弧(または 0)」を台形積分した値 $0.755521$ と一致。
- 未検証の点: なし。
