---
set: 1
daimon: 4
field: 空間ベクトル・空間図形
title: 四面体を 4 辺と交わる平面で切る
points: 35
minutes: 25
---
# 四面体を 4 辺と交わる平面で切る(空間の位置関係を式に落とす / 空間 / 25 分 / 標準)

狙い: 2025 第4問(四面体の辺上の点と平面、係数の和が 1 になる共面条件)の型。平面と残りの辺の交点を「共面条件」で求め、切り口が四角形になって 2 つの立体がどちらも四面体でない場面で体積比を出す。一手目は「平面を延長して大きな四面体を作る」こと(問題文には書かない)。

## 問題

四面体 OABC において, 辺 OA, OB, BC 上にそれぞれ点 P, Q, R を
$$\mathrm{OP}:\mathrm{PA}=1:1,\quad \mathrm{OQ}:\mathrm{QB}=2:1,\quad \mathrm{BR}:\mathrm{RC}=1:1$$
となるようにとる. 平面 PQR は辺 AC と交わることを示し, その交点を S とするとき $\mathrm{AS}:\mathrm{SC}$ を求めよ. さらに, 平面 PQR で四面体 OABC を 2 つの部分に分けるとき, それらの体積の比を求めよ.

## 解答

$\vec a=\overrightarrow{\mathrm{OA}},\ \vec b=\overrightarrow{\mathrm{OB}},\ \vec c=\overrightarrow{\mathrm{OC}}$ とおく. $\vec a,\vec b,\vec c$ は 1 次独立なので, 空間の点 X は $\overrightarrow{\mathrm{OX}}=x\vec a+y\vec b+z\vec c$ と一通りに表せる.
$$\overrightarrow{\mathrm{OP}}=\tfrac12\vec a,\quad \overrightarrow{\mathrm{OQ}}=\tfrac23\vec b,\quad \overrightarrow{\mathrm{OR}}=\tfrac12\vec b+\tfrac12\vec c .$$

**平面 PQR の式.** P, Q, R は一直線上にない(P は平面 OBC 上にないが Q, R は平面 OBC 上)ので平面 PQR が定まり, X が平面 PQR 上にある $\iff$ $\overrightarrow{\mathrm{OX}}=\alpha\overrightarrow{\mathrm{OP}}+\beta\overrightarrow{\mathrm{OQ}}+\gamma\overrightarrow{\mathrm{OR}}$, $\alpha+\beta+\gamma=1$ となる実数 $\alpha,\beta,\gamma$ がある. このとき
$$x=\tfrac{\alpha}{2},\quad y=\tfrac23\beta+\tfrac12\gamma,\quad z=\tfrac12\gamma$$
で, $\alpha=2x,\ \gamma=2z,\ \beta=\frac32(y-z)$ と $(x,y,z)$ から一通りに決まる. よって
$$\mathrm{X}\in\text{平面 PQR}\iff 2x+\tfrac32(y-z)+2z=1\iff 2x+\tfrac32y+\tfrac12z=1 .\qquad(*)$$

**交点 S.** 直線 AC 上の点は $\overrightarrow{\mathrm{OX}}=(1-u)\vec a+u\vec c$. これを $(*)$ に入れると $2(1-u)+\frac12u=1$, $u=\frac23$. $0<u<1$ なので交点 S は辺 AC 上にあり(辺 AC と交わる), $\mathrm{AS}:\mathrm{SC}=u:(1-u)=\boxed{2:1}$.

**体積比.** $f(\mathrm X)=2x+\frac32y+\frac12z$ とおくと $f(\mathrm O)=0,\ f(\mathrm C)=\frac12$(< 1), $f(\mathrm A)=2,\ f(\mathrm B)=\frac32$(> 1). よって平面 PQR は O, C を含む側と A, B を含む側に四面体を分ける. 四面体 OABC の体積を $V$ とし, O, C を含む側の体積 $V_1$ を求める.

直線 OC 上の点 $z\vec c$ が $(*)$ を満たすのは $z=2$. この点を T とすると $\overrightarrow{\mathrm{OT}}=2\vec c$ で, T は辺 OC の C 側への延長上にある. 四面体 OPQT の体積は
$$\frac{\mathrm{OP}}{\mathrm{OA}}\cdot\frac{\mathrm{OQ}}{\mathrm{OB}}\cdot\frac{\mathrm{OT}}{\mathrm{OC}}\cdot V=\frac12\cdot\frac23\cdot2\cdot V=\frac23V .$$
四面体 OPQT のうち平面 ABC より O 側の部分が $V_1$ である. 平面 ABC は辺 TO, TP, TQ とそれぞれ C, S, R で交わる(S は平面 PQR と平面 OAC の両方にあるので直線 TP 上, R は平面 PQR と平面 OBC の両方にあるので直線 TQ 上). よって, 取り除く部分は四面体 TCSR で, その比は
$$\overrightarrow{\mathrm{OS}}=\tfrac13\vec a+\tfrac23\vec c=\overrightarrow{\mathrm{OT}}+\tfrac23(\overrightarrow{\mathrm{OP}}-\overrightarrow{\mathrm{OT}}),\qquad
\overrightarrow{\mathrm{OR}}=\overrightarrow{\mathrm{OT}}+\tfrac34(\overrightarrow{\mathrm{OQ}}-\overrightarrow{\mathrm{OT}})$$
より $\mathrm{TS}:\mathrm{TP}=2:3$, $\mathrm{TR}:\mathrm{TQ}=3:4$, また $\mathrm{TC}:\mathrm{TO}=1:2$. したがって
$$V_{\mathrm{TCSR}}=\frac12\cdot\frac23\cdot\frac34\cdot\frac23V=\frac16V,\qquad V_1=\frac23V-\frac16V=\frac12V .$$
A, B を含む側の体積も $V-V_1=\frac12V$. 求める比は $\boxed{1:1}$.

![図1 切り口は四角形 PQRS](figures/s01-q4-1.svg)

## 採点基準

満点 35 点。
- 方針・立式(10 点): 平面 PQR 上の点の条件(共面条件、係数の和が 1)を正しく立てる(6 点)。S を AC 上の点 $(1-u)\vec a+u\vec c$ とおく(2 点)。体積を「延長して大きな四面体から引く」または「四面体に分割する」方針が立っている(2 点)。
- 主要な計算・論証(15 点): $u=2/3$ と $0<u<1$ による「辺と交わる」ことの確認(5 点。$0<u<1$ の確認がないものは −2 点)。どちら側に O, C と A, B があるかの判定(3 点)。体積の計算(7 点: 大きな四面体 $\frac23V$ 3 点、取り除く四面体 $\frac16V$ 4 点)。
- 結論(10 点): AS:SC = 2:1(4 点)、体積比 1:1(6 点)。
- 切り口を三角形 PQR と誤認して四面体の比で計算したものは、AS:SC が正しければ 35 点中 14 点まで。
- 計算ミスで比の値だけ違うものは −5 点。答えのみは 8 点。

## 解説

- 一手目: 「平面上の点 ⇔ 係数の 1 次式 = 1」と書くと、どの辺(や延長)との交点も 1 次方程式 1 本で出る。ここで OC の延長との交点 T が見えると、体積は「四面体 OPQT − 四面体 TCSR」の引き算になる。
- 別解(分割): O, C 側の立体を O から見た 3 つの四面体 OCRS, OPQR, OPRS に分けてもよい。$\vec a,\vec b,\vec c$ の係数の行列式で体積比が出て、それぞれ $\frac16,\frac16,\frac16$(合計 $\frac12$)になる。
- 体積比が 1:1 になるのは偶然ではなく数値の設計による。別の比で作った練習問題でも、「大きな四面体の比 × (1 − 先端の四面体の比)」の形は同じ。
- 切り口が三角形か四角形かは、4 頂点の $f$ の値が 1 の両側に「1 対 3」か「2 対 2」に分かれるかで決まる(今回は 2 対 2 なので四角形)。

## 出典・検証

- 検算: `kyoto-math/sakumon/checks/check_s01-05_set01.py`(s01-q4 の部分)。O=原点、A, B, C=単位ベクトルの四面体(体積比はアフィン変換で変わらない)で、
  - sympy で平面 PQR と直線 AC の交点 → $u=2/3$(AS:SC = 2:1)。
  - 3 つの四面体への分割の行列式 → O, C 側 = 1/2。
  - 解答の延長の方法(大きな四面体 2/3 × (1 − 1/4))→ 1/2。
  - モンテカルロ(約 50 万点)→ 0.4996。
- 独立検算: 分割の方法(解説の別解)と延長の方法の 2 通りで一致。
- 過去問との重複: 2025 第4問は「定点を通る平面」で、問われる量(交点の内分比・体積比)が異なる。
- 未検証の点: なし。
