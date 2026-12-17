---
set: 5
daimon: 4
field: 空間ベクトル・空間図形
title: ねじれの位置の 2 直線に接する最小の球面
points: 35
minutes: 25
---
# ねじれの位置の 2 直線に接する最小の球面(共通垂線と最小性の論証 / 空間 / 25 分 / 標準)

狙い: 2024 第3問(ねじれの位置を「必要十分条件で適切に表現し、論証して結論を導けるか」)と 2026 第2問(空間の論証力)の型。設計図の題材「共通垂線の足・最短距離・それを直径とする球」を、**「両方に接する球面のうち半径最小のものがただ 1 つ」を示させる**問いに変えた。問題文は共通垂線を言わない。共通垂線に気づく(一手目)と、最小性は三角不等式、一意性は等号条件で論証できる。

## 問題

座標空間において, 2 点 $(0,0,1),\ (3,0,-2)$ を通る直線を $\ell_1$, 2 点 $(2,3,2),\ (5,-3,2)$ を通る直線を $\ell_2$ とする. $\ell_1,\ \ell_2$ の両方に接する球面のうち, 半径が最小のものがただ 1 つ存在することを示し, その球面の中心の座標と半径を求めよ.

## 解答

$\vec u=(1,0,-1)$, $\vec v=(1,-2,0)$ とすると, $\ell_1,\ \ell_2$ 上の点は
$$\mathrm P(s)=(3s,\ 0,\ 1-3s),\qquad \mathrm Q(t)=(2+3t,\ 3-6t,\ 2)$$
と表せ, $\ell_1\parallel\vec u$, $\ell_2\parallel\vec v$, $\vec u\nparallel\vec v$.

**(1) 共通垂線.** $\overrightarrow{\mathrm{P(s)Q(t)}}=(2+3t-3s,\ 3-6t,\ 1+3s)$ が $\vec u,\vec v$ の両方と垂直となる条件は
$$(2+3t-3s)-(1+3s)=0,\qquad(2+3t-3s)-2(3-6t)=0,$$
すなわち $3t-6s+1=0,\ 15t-3s-4=0$. これを解いて $s=t=\frac13$. $\mathrm P_0=(1,0,0)$, $\mathrm Q_0=(3,1,2)$, $\overrightarrow{\mathrm P_0\mathrm Q_0}=(2,1,2)$, $\mathrm P_0\mathrm Q_0=3$.

**(2) 2 直線上の点の距離.** $\ell_1$ 上の点 X, $\ell_2$ 上の点 Y は $\overrightarrow{\mathrm{OX}}=\overrightarrow{\mathrm{OP_0}}+\alpha\vec u$, $\overrightarrow{\mathrm{OY}}=\overrightarrow{\mathrm{OQ_0}}+\beta\vec v$ と書ける. $\overrightarrow{\mathrm P_0\mathrm Q_0}\perp\vec u,\vec v$ より
$$\mathrm{XY}^2=\left|\overrightarrow{\mathrm P_0\mathrm Q_0}+(\beta\vec v-\alpha\vec u)\right|^2=9+|\beta\vec v-\alpha\vec u|^2\ge9 .$$
等号は $\beta\vec v=\alpha\vec u$, すなわち($\vec u\nparallel\vec v$ より)$\alpha=\beta=0$ のときに限る. よって $\mathrm{XY}\ge3$, 等号は $\mathrm X=\mathrm P_0,\ \mathrm Y=\mathrm Q_0$ のときだけ. (特に $\ell_1,\ell_2$ は共有点をもたず平行でもないので, ねじれの位置にある.)

**(3) 半径の下界.** 中心 C, 半径 $\rho$ の球面が直線に接する $\iff$ C と直線の距離が $\rho$. ($\ell_1$ に接する球面は, 共有点がただ 1 つで, それは C から $\ell_1$ に下ろした垂線の足.) よって, $\ell_1,\ell_2$ の両方に接する球面について, C から $\ell_1,\ell_2$ に下ろした垂線の足を X, Y とすると $\mathrm{CX}=\mathrm{CY}=\rho$ で,
$$3\le\mathrm{XY}\le\mathrm{CX}+\mathrm{CY}=2\rho .$$
したがって $\rho\ge\frac32$.

**(4) 等号の場合.** $\rho=\frac32$ なら上の 2 つの不等式はともに等号. 1 つ目の等号から $\mathrm X=\mathrm P_0,\ \mathrm Y=\mathrm Q_0$. 2 つ目の等号から C は線分 $\mathrm P_0\mathrm Q_0$ 上にあり, $\mathrm{CP_0}=\mathrm{CQ_0}=\frac32$ なので C は線分 $\mathrm P_0\mathrm Q_0$ の中点 $\mathrm M\left(2,\ \frac12,\ 1\right)$.

逆に, 中心 M, 半径 $\frac32$ の球面を考える. $\overrightarrow{\mathrm{MP_0}}=-\frac12\overrightarrow{\mathrm P_0\mathrm Q_0}\perp\vec u$ なので P$_0$ は M から $\ell_1$ への垂線の足で, M と $\ell_1$ の距離は $\mathrm{MP_0}=\frac32$. 同様に M と $\ell_2$ の距離も $\frac32$. よってこの球面は $\ell_1,\ell_2$ の両方に接する.

以上より, 両方に接する球面の半径は $\frac32$ 以上で, 半径 $\frac32$ のものはただ 1 つ存在する. 求める球面は
$$\boxed{\text{中心}\ \left(2,\ \frac12,\ 1\right),\quad\text{半径}\ \frac32}$$
(方程式 $(x-2)^2+\left(y-\frac12\right)^2+(z-1)^2=\frac94$).

![図1 共通垂線 PQ と、それを直径とする球面](figures/s05-q4-1.svg)

## 採点基準

満点 35 点。
- 方針・立式(10 点): 2 直線のパラメータ表示(2 点)。共通垂線(両方向に垂直)の条件を立てて $\mathrm P_0,\mathrm Q_0$ を求める(6 点)。「球面が直線に接する ⇔ 中心と直線の距離 = 半径」の言い換え(2 点)。
- 主要な論証(15 点): 2 直線上の点の距離 $\ge3$ と等号条件(5 点。等号条件がないものは −2 点)。三角不等式による $\rho\ge\frac32$(5 点)。等号から中心が中点に限ること(一意性)(5 点)。
- 結論・十分性(10 点): 中点の球面が実際に両方に接すること(存在)の確認(5 点。確認がないものは −5 点)、中心と半径(5 点)。
- 共通垂線の中点を中心とする球を答えただけで、最小性・一意性の論証がない場合は 35 点中 12 点まで(共通垂線の計算が正しい場合)。
- 計算ミスで $\mathrm P_0,\mathrm Q_0$ の値が違い、以降の論証が正しいものは −6 点。

## 解説

- 一手目: 2 直線の「一番近いところ」は共通垂線の足。球面が 2 直線の両方に接するには、2 つの接点の距離を直径以下にしなければならず、接点の距離は共通垂線の長さ以上。この 2 つの不等式を並べると $\rho\ge\frac{\mathrm P_0\mathrm Q_0}2$。
- 「ただ 1 つ」は等号成立の条件を追うことで示す(京大の「存在と一意性」の 2 段論証。2025 第4問と同じ構図)。存在(実際に接すること)の確認を忘れない。
- 計算: $\vec u\times\vec v=(-2,-1,-2)$ が $\overrightarrow{\mathrm P_0\mathrm Q_0}=(2,1,2)$ に平行であることでも検算できる(外積は高校範囲外なので答案には使わない)。

## 出典・検証

- 検算: `kyoto-math/sakumon/checks/check_s01-05_set05.py`(s05-q4 の部分)。
  - sympy で共通垂線の条件を解き $s=t=1/3$、$\mathrm P_0=(1,0,0)$、$\mathrm Q_0=(3,1,2)$、$\mathrm P_0\mathrm Q_0=3$、中心 $(2,1/2,1)$、半径 $3/2$。$\overrightarrow{\mathrm P_0\mathrm Q_0}\parallel\vec u\times\vec v$。ねじれ: $(\overrightarrow{A_1A_2})\cdot(\vec u\times\vec v)=-9\ne0$。
  - 数値: 中心 C を乱数で 40 万点とり、$\max(d(C,\ell_1),d(C,\ell_2))$ の最小 $\approx1.5054$(接する球の半径は $\ge1.5$ と整合)。中点での距離はともに $1.5$。
- 独立検算: 記号計算と乱数探索の 2 通り。
- 過去問との重複: 2024 第3問(ねじれの位置の必要十分条件)は出題意図のみ確認、2026 第2問は正四面体の球面とねじれの辺で、題材は異なる。
- 未検証の点: なし。
