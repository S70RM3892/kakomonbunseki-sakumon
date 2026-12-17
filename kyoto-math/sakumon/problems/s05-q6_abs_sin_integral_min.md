---
set: 5
daimon: 6
field: 積分(微分)
title: 絶対値を含む定積分で表された関数の最小値
points: 35
minutes: 25
---
# 絶対値を含む定積分で表された関数の最小値(値 / 融合 微分・積分 / 25 分 / 標準)

狙い: 京大で繰り返し出る「定積分で表された関数の増減」の型。絶対値をはずす境目 $\sin t=x$ が $x$ によって動くので, 変数を $x$ のまま微分するより, $x=\sin\alpha$ と**境目の角 $\alpha$ を変数にする**と式が整理される(一手目、問題文には書かない)。導関数が $(4\alpha-\pi)\cos\alpha$ ときれいに因数分解でき, 最小値 $2\sqrt2-2$ が出る設計。

## 問題

$0\le x\le1$ に対して
$$F(x)=\int_0^{\pi}\left|\sin t-x\right|dt$$
とおく. $F(x)$ の最小値と, そのときの $x$ の値を求めよ.

## 解答

$x=\sin\alpha\ \left(0\le\alpha\le\frac{\pi}{2}\right)$ となる $\alpha$ がただ 1 つ定まり, $x$ と $\alpha$ は 1 対 1 に対応し, $x$ が増えると $\alpha$ も増える. $0\le t\le\pi$ において
$$\sin t\ge x\iff \alpha\le t\le\pi-\alpha .$$

**(1) $F$ を $\alpha$ で表す.** 区間 $[0,\alpha]$ と $[\pi-\alpha,\pi]$ では $\sin t\le x$, $[\alpha,\pi-\alpha]$ では $\sin t\ge x$ である. グラフが $t=\frac{\pi}{2}$ に関して対称なので
$$F=2\int_0^{\alpha}(x-\sin t)\,dt+\int_{\alpha}^{\pi-\alpha}(\sin t-x)\,dt .$$
それぞれ
$$\int_0^{\alpha}(x-\sin t)\,dt=x\alpha+\cos\alpha-1,\qquad \int_{\alpha}^{\pi-\alpha}(\sin t-x)\,dt=2\cos\alpha-(\pi-2\alpha)x .$$
よって, $x=\sin\alpha$ を代入して
$$F=4\cos\alpha+4\alpha\sin\alpha-\pi\sin\alpha-2\quad\left(=:G(\alpha)\right).$$

**(2) 増減.**
$$G'(\alpha)=-4\sin\alpha+4\sin\alpha+4\alpha\cos\alpha-\pi\cos\alpha=(4\alpha-\pi)\cos\alpha .$$
$0<\alpha<\frac{\pi}{2}$ で $\cos\alpha>0$ なので, $G'(\alpha)<0\ \left(0<\alpha<\frac{\pi}{4}\right)$, $G'(\alpha)>0\ \left(\frac{\pi}{4}<\alpha<\frac{\pi}{2}\right)$.

| $\alpha$ | $0$ | $\cdots$ | $\frac{\pi}{4}$ | $\cdots$ | $\frac{\pi}{2}$ |
|---|---|---|---|---|---|
| $G'(\alpha)$ | | $-$ | $0$ | $+$ | |
| $G(\alpha)$ | $2$ | ↘ | $2\sqrt2-2$ | ↗ | $\pi-2$ |

$G\left(\frac{\pi}{4}\right)=4\cdot\frac{\sqrt2}{2}+\left(\pi-\pi\right)\frac{\sqrt2}{2}-2=2\sqrt2-2$.

$x$ と $\alpha$ は 1 対 1 に対応するから, $F(x)$ は $x=\sin\frac{\pi}{4}=\frac{1}{\sqrt2}$ で最小となり,
$$\boxed{\text{最小値 }2\sqrt2-2\quad\left(x=\frac{\sqrt2}{2}\right)}.$$
(確認: $F(0)=\int_0^\pi\sin t\,dt=2$, $F(1)=\int_0^\pi(1-\sin t)\,dt=\pi-2\approx1.14$, $2\sqrt2-2\approx0.828$.)

![図1 左: y=sin t と y=x の間の面積が F(x)。右: F を α の関数として見たグラフ。α=π/4 で最小](figures/s05-q6-1.svg)

## 採点基準

満点 35 点。
- 方針(10 点): 絶対値をはずす境目 $\sin t=x$ の解 $\alpha,\ \pi-\alpha$ を置いて区間を分ける(6 点)。$\alpha$ を変数にする(または $x$ のまま微分して $F'(x)=4\alpha-\pi$ を得る)方針(4 点)。
- 主要な計算・論証(15 点): $F$ の式 $4\cos\alpha+4\alpha\sin\alpha-\pi\sin\alpha-2$(または同値な $x$ の式 $4\sqrt{1-x^2}+(4\,\mathrm{Sin}^{-1}x-\pi)x-2$ にあたるもの)(8 点)。導関数の因数分解 $(4\alpha-\pi)\cos\alpha$ と符号の判定(5 点)。$x$ と $\alpha$ が単調に対応することへの言及(2 点。ないものは −2 点)。
- 結論(10 点): 最小値 $2\sqrt2-2$(6 点)、そのときの $x=\frac{\sqrt2}{2}$(4 点)。
- 区間の分け方を誤って $\int_0^\pi(\sin t-x)dt$ のように絶対値を無視したものは 35 点中 5 点まで。
- 端点の値 $2,\ \pi-2$ との比較だけで最小を判断したもの(増減を調べていない)は −10 点。
- 答えのみは 8 点。

## 解説

- 一手目: 積分区間の分け目 $\alpha$ が $x$ に依存するので, $x$ で直接微分すると「積分区間の端の微分」が必要になる. $x=\sin\alpha$ と置けば $F$ は $\alpha$ の初等関数になり, 普通に微分できる.
- 別解($x$ のまま微分): $F(x)=2\int_0^{\alpha}(x-\sin t)dt+\int_\alpha^{\pi-\alpha}(\sin t-x)dt$ で $\alpha=\alpha(x)$. 端の項は $x-\sin\alpha=0$ で消えるので $F'(x)=2\alpha-(\pi-2\alpha)=4\alpha-\pi$. つまり $F'(x)=(\text{$\sin t<x$ の区間の長さ})-(\text{$\sin t>x$ の区間の長さ})$. これが 0 となるのは両者の長さが $\frac{\pi}{2}$ ずつ, すなわち $\alpha=\frac{\pi}{4}$ のとき.
- 一般化: $\int|f(t)-x|dt$ を最小にする $x$ は「$f$ の値の中央値」(区間の半分で $f>x$, 半分で $f<x$). 平均値 $\frac{2}{\pi}\approx0.637$ ではなく中央値 $\sin\frac{\pi}{4}\approx0.707$ になる点が, 統計の「絶対偏差の和は中央値で最小」と同じ構造.

## 出典・検証

- 検算: `kyoto-math/sakumon/checks/check_s01-05_set05.py`(s05-q6 の部分)。
  - 数値積分(台形則 20 万分割)で $x$ を 2001 点動かし, 最小 $\approx0.8284272$ at $x\approx0.707$。$2\sqrt2-2=0.8284271$, $\frac1{\sqrt2}=0.70711$ と一致。
  - sympy: $G(\alpha)$ の導関数 $=(4\alpha-\pi)\cos\alpha$, $G\left(\frac{\pi}{4}\right)=2\sqrt2-2$。
  - 端点: 数値 $F(0)=2.0000$, $F(1)=1.14159$ と式 $2,\ \pi-2$ が一致。
- 独立検算: 数値積分による直接計算と, 記号計算による式変形の 2 通り。
- 過去問との重複: 「定積分で表された関数の最小」は頻出の型だが, $|\sin t-x|$ を題材とした京大の過去問は分析資料の範囲では見当たらない。
