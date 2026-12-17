---
set: 3
daimon: 2
field: 空間ベクトル
title: 立方体の表面上を動く点と内積の最大・最小
points: 30
minutes: 15
---
# 立方体の表面上を動く点と内積の最大・最小(ベクトルの式変形 / 空間 / 15 分 / 易)

狙い: 2026 第2問(空間ベクトルの基礎的な理解と論証力。距離の最大・最小に言い換える)の易しい版。内積 $\overrightarrow{\mathrm{PA}}\cdot\overrightarrow{\mathrm{PB}}$ を中点 M までの距離の 2 乗に直す一手目を問題文に書かない。最大・最小を「とる点」まで示させ、値の問題でも十分性(実際にとれること)を採点する。

## 問題

座標空間において, 立方体 $K:\ 0\le x\le1,\ 0\le y\le1,\ 0\le z\le1$ と 2 点 $\mathrm A(0,0,0)$, $\mathrm B\left(1,\ \dfrac12,\ 1\right)$ を考える. 点 P が $K$ の表面上を動くとき, 内積 $\overrightarrow{\mathrm{PA}}\cdot\overrightarrow{\mathrm{PB}}$ の最大値と最小値, およびそれらを与える P をすべて求めよ.

## 解答

線分 AB の中点を $\mathrm M\left(\frac12,\ \frac14,\ \frac12\right)$ とすると $\overrightarrow{\mathrm{PA}}=\overrightarrow{\mathrm{PM}}+\overrightarrow{\mathrm{MA}}$, $\overrightarrow{\mathrm{PB}}=\overrightarrow{\mathrm{PM}}-\overrightarrow{\mathrm{MA}}$ だから
$$\overrightarrow{\mathrm{PA}}\cdot\overrightarrow{\mathrm{PB}}=|\overrightarrow{\mathrm{PM}}|^2-|\overrightarrow{\mathrm{MA}}|^2=\mathrm{PM}^2-\frac{\mathrm{AB}^2}{4}=\mathrm{PM}^2-\frac{9}{16}$$
($\mathrm{AB}^2=1+\frac14+1=\frac94$). よって $\mathrm{PM}$ の最大・最小を調べればよい. $\mathrm P(x,y,z)$ とすると
$$\mathrm{PM}^2=\left(x-\tfrac12\right)^2+\left(y-\tfrac14\right)^2+\left(z-\tfrac12\right)^2 .$$

**最大.** $0\le x,y,z\le1$ より $\left(x-\frac12\right)^2\le\frac14$, $\left(y-\frac14\right)^2\le\frac9{16}$, $\left(z-\frac12\right)^2\le\frac14$. よって $\mathrm{PM}^2\le\frac{17}{16}$ で, 等号は $x\in\{0,1\},\ y=1,\ z\in\{0,1\}$ のとき. これらは $K$ の頂点で表面上にある. 最大値は $\frac{17}{16}-\frac9{16}=\boxed{\dfrac12}$, それを与える P は
$$(0,1,0),\ (1,1,0),\ (0,1,1),\ (1,1,1).$$

**最小.** P は表面上なので, $x,y,z$ のいずれかが 0 または 1. それぞれの場合に $\mathrm{PM}^2$ はその座標の項だけで下から押さえられる:
- $x=0$ または $1$: $\mathrm{PM}^2\ge\frac14$, $\ y=1$: $\mathrm{PM}^2\ge\frac9{16}$, $\ z=0$ または $1$: $\mathrm{PM}^2\ge\frac14$,
- $y=0$: $\mathrm{PM}^2\ge\frac1{16}$ で, 等号は $x=z=\frac12$.

よって $\mathrm{PM}^2\ge\frac1{16}$ で, 等号は $\mathrm P=\left(\frac12,0,\frac12\right)$(面 $y=0$ の中心)のときに限る. 最小値は $\frac1{16}-\frac9{16}=\boxed{-\dfrac12}$, それを与える P は $\left(\frac12,\ 0,\ \frac12\right)$.

![図1 M は立方体の内部。最小は面 y=0 の中心、最大は y=1 の面の 4 頂点](figures/s03-q2-1.svg)

## 採点基準

満点 30 点。
- 方針・立式(8 点): $\overrightarrow{\mathrm{PA}}\cdot\overrightarrow{\mathrm{PB}}=\mathrm{PM}^2-\frac{\mathrm{AB}^2}4$ への変形(座標で直接展開して平方完成しても同じ点)。
- 主要な論証(14 点): 最大(6 点: 不等式 3 点、等号成立の P が表面上にあること 3 点)。最小(8 点: 表面上なので座標のどれかが 0 か 1、の場合分け 4 点、各面での下界と等号 4 点)。
- 結論(8 点): 最大値 $\frac12$ と P(4 点。P が 4 点そろっていなければ −2 点)、最小値 $-\frac12$ と P(4 点)。
- 減点: 最小値を「M が立方体の内部にあるので PM の最小は 0」として $-\frac9{16}$ と答えたもの(P が表面上であることを無視)は最小の部分を 0 点。値だけで P がないものは各 −2 点。
- 答えのみは 8 点。

## 解説

- 一手目: 2 点 A, B を見込む内積は「中点からの距離の 2 乗 − 半分の長さの 2 乗」(中線定理のベクトル版)。これで「内積の最大最小」が「定点 M からの距離の最大最小」になる。
- 最大は M から最も遠い頂点、最小は M に最も近い面。M の座標 $(\frac12,\frac14,\frac12)$ を見ると、$y=0$ の面までの距離 $\frac14$ が最短で、$y=1$ 側の頂点が最も遠い。
- よくある誤り: P は「表面上」であって内部ではない。M は内部の点なので、内部まで動けるなら最小は $-\frac9{16}$($\mathrm P=\mathrm M$)になってしまう。

## 出典・検証

- 検算: `kyoto-math/sakumon/checks/check_s01-05_set03.py`(s03-q2 の部分)。6 つの面それぞれに乱数 20 万点をとって内積を計算 → 最小 $\approx-0.499998$、最大 $\approx0.4986$(面上の乱数なので頂点にはわずかに届かない)。P$=(\frac12,0,\frac12)$ で $-\frac12$、4 頂点 $(0,1,0),(1,1,0),(0,1,1),(1,1,1)$ で $\frac12$ を確認。
- 独立検算: 座標で $\overrightarrow{\mathrm{PA}}\cdot\overrightarrow{\mathrm{PB}}=x(x-1)+y(y-\frac12)+z(z-1)$ と直接展開し、各座標ごとの最大最小を組み合わせても同じ結果。
- 過去問との重複: なし。
- 未検証の点: なし。
