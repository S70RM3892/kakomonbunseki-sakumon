---
set: 9
daimon: 3
field: 空間ベクトル・空間図形
title: 平面 PQR が OG の中点を通るときの R の位置と三角形 PQR の面積
points: 35
minutes: 25
---
# 平面 PQR が OG の中点を通るときの R の位置（空間ベクトル: 共面条件 / 25 分 / 標準）

狙い: 2025 第4問(平面上の点 ⇔ 係数の和が 1)の基本を, 逆向き(通る点を指定して辺上の点を決める)に使う。係数比較の根拠(1 次独立による表し方の一意性)を書けるかを採点する。後半は正四面体の内積 $\vec a\cdot\vec b=\frac12$ を使った面積の計算で, 「空間ベクトルの基礎的な理解と計算力」(2023 第2問の出題意図)を見る。

## 問題

1 辺の長さが $1$ の正四面体 OABC において, 辺 OA の中点を P, 辺 OB を $2:1$ に内分する点を Q とする. また三角形 ABC の重心を G とする. 辺 OC 上の点 R を, 平面 PQR が線分 OG の中点を通るようにとるとき, $\mathrm{OR}:\mathrm{RC}$ を求めよ. さらに, そのときの三角形 PQR の面積を求めよ.

## 解答

$\vec a=\overrightarrow{\rm OA}$, $\vec b=\overrightarrow{\rm OB}$, $\vec c=\overrightarrow{\rm OC}$ とおく。これらは同一平面上になく(1 次独立), 空間の任意のベクトルは $x\vec a+y\vec b+z\vec c$ の形にただ 1 通りに表せる。

$\overrightarrow{\rm OP}=\frac12\vec a$, $\overrightarrow{\rm OQ}=\frac23\vec b$, $\overrightarrow{\rm OR}=t\vec c$($0<t\le1$)とする。OG の中点 M は
$$\overrightarrow{\rm OM}=\frac12\cdot\frac{\vec a+\vec b+\vec c}{3}=\frac{\vec a+\vec b+\vec c}{6}=\frac13\overrightarrow{\rm OP}+\frac14\overrightarrow{\rm OQ}+\frac{1}{6t}\overrightarrow{\rm OR}.$$
P, Q, R は同一直線上にない(O を通らない平面上の 3 点で, $\overrightarrow{\rm OP},\overrightarrow{\rm OQ},\overrightarrow{\rm OR}$ が 1 次独立)ので, 点 X が平面 PQR 上にあることは, $\overrightarrow{\rm OX}=s_1\overrightarrow{\rm OP}+s_2\overrightarrow{\rm OQ}+s_3\overrightarrow{\rm OR}$ と表したとき $s_1+s_2+s_3=1$ となることと同値。表し方は一意だから, M が平面 PQR 上にある条件は
$$\frac13+\frac14+\frac{1}{6t}=1\iff\frac1{6t}=\frac5{12}\iff t=\frac25 .$$
$0<\frac25\le1$ なので R は辺 OC 上にあり, $\mathrm{OR}:\mathrm{RC}=2:3$。

**面積**: 正四面体なので $|\vec a|=|\vec b|=|\vec c|=1$, $\vec a\cdot\vec b=\vec b\cdot\vec c=\vec c\cdot\vec a=\frac12$。
$$\overrightarrow{\rm PQ}=\frac23\vec b-\frac12\vec a,\qquad \overrightarrow{\rm PR}=\frac25\vec c-\frac12\vec a .$$
$$|\overrightarrow{\rm PQ}|^2=\frac49+\frac14-2\cdot\frac23\cdot\frac12\cdot\frac12=\frac{13}{36},\qquad |\overrightarrow{\rm PR}|^2=\frac4{25}+\frac14-2\cdot\frac25\cdot\frac12\cdot\frac12=\frac{21}{100},$$
$$\overrightarrow{\rm PQ}\cdot\overrightarrow{\rm PR}=\frac4{15}\cdot\frac12-\frac13\cdot\frac12-\frac15\cdot\frac12+\frac14=\frac{7}{60}.$$
よって
$$\triangle\mathrm{PQR}=\frac12\sqrt{|\overrightarrow{\rm PQ}|^2|\overrightarrow{\rm PR}|^2-(\overrightarrow{\rm PQ}\cdot\overrightarrow{\rm PR})^2}=\frac12\sqrt{\frac{273}{3600}-\frac{49}{3600}}=\frac12\cdot\frac{\sqrt{224}}{60}=\frac{\sqrt{14}}{30}.$$

**答**: $\mathrm{OR}:\mathrm{RC}=2:3$, 三角形 PQR の面積 $\dfrac{\sqrt{14}}{30}$

## 採点基準

満点 35 点。

- 方針(10 点)
  - $\overrightarrow{\rm OM}$ を $\overrightarrow{\rm OP},\overrightarrow{\rm OQ},\overrightarrow{\rm OR}$ で表した: 5 点
  - 「平面上 ⇔ 係数の和が 1」と, 表し方の一意性(1 次独立)の根拠: 5 点(一意性に触れないものは −3 点)
- 位置(10 点)
  - $t=\frac25$: 6 点
  - R が辺上にあることの確認と比 $2:3$: 4 点
- 面積(15 点)
  - 内積 $\frac12$ の使用と $|\overrightarrow{\rm PQ}|^2,|\overrightarrow{\rm PR}|^2,\overrightarrow{\rm PQ}\cdot\overrightarrow{\rm PR}$: 各 3 点(計 9 点)
  - 面積の公式と答: 6 点
- 計算ミス: 各 −3 点。

## 解説

**一手目**: 「平面 PQR 上の点」は, O を始点に $\overrightarrow{\rm OP},\overrightarrow{\rm OQ},\overrightarrow{\rm OR}$ で表したときの係数の和が 1。M はもともと $\vec a,\vec b,\vec c$ で表されているので, $\vec a=2\overrightarrow{\rm OP}$ のように書き換えるだけで係数が読める。一般に $\mathrm{OP}=p\,\mathrm{OA}$ などのとき, 平面 PQR が OG を $\mathrm{OX}:\mathrm{OG}=\tau$ で切る条件は $\frac{\tau}{3}\left(\frac1p+\frac1q+\frac1r\right)=1$ と覚えられる。

![図1](figures/s09-q3-1.svg)

**検算のしかた**: M の係数 $\left(\frac13,\frac14,\frac{5}{12}\right)$ はすべて正なので, M は三角形 PQR の内部にある(図と合う)。

**別解(面積を座標で)**: O$(0,0,0)$, A$(1,0,0)$, B$\left(\frac12,\frac{\sqrt3}2,0\right)$, C$\left(\frac12,\frac{\sqrt3}6,\frac{\sqrt6}3\right)$ と置いて外積で計算しても $\frac{\sqrt{14}}{30}\approx0.1247$。

## 出典・検証

- 自作問題。blueprint.md セット 09 第3問(3 辺上の点を通る平面と OG の交点)を, 交点を指定して R の位置を決める逆向きの問いに変え, 面積を加えた。
- 検算: `checks/check_s06-10_set09.py`(q3)。sympy で $t=\frac25$。座標を入れて外積で面積 $0.124721913$ を計算し $\frac{\sqrt{14}}{30}=0.124721913$ と一致。M が平面 PQR 上にあること(法線との内積 $\approx10^{-17}$), 係数 $(0.3333,0.25,0.4167)$, 和 1 を確認。
- 未検証の点: なし。
