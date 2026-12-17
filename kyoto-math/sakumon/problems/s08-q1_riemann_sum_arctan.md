---
set: 8
daimon: 1
field: 積分(区分求積)
title: 区分求積で求める和と積の極限
points: 30
minutes: 15
---
# 区分求積で求める和と積の極限（積分＋極限: 計算小問型 / 15 分 / 易）

狙い: 2024 第5問(2)・第6問(極限の計算力)と, 2025 第1問問2(定積分の計算力)の易しい融合。(1) は区分求積の基本形 $\frac1n\sum f\left(\frac kn\right)$ に直すだけ, (2) は対数をとって和に直す一手と部分積分。(2) の計算に (1) で出てくる $\int\frac{dx}{1+x^2}=\frac\pi4$ が再登場する。

## 問題

次の極限値を求めよ.

(1) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n}\frac{n+k}{n^2+k^2}$

(2) $\displaystyle\lim_{n\to\infty}\left\{\prod_{k=1}^{n}\left(1+\frac{k^2}{n^2}\right)\right\}^{\frac1n}$

## 解答

**(1)** 
$$\sum_{k=1}^n\frac{n+k}{n^2+k^2}=\frac1n\sum_{k=1}^n\frac{1+\frac kn}{1+\left(\frac kn\right)^2}$$
で, $f(x)=\frac{1+x}{1+x^2}$ は $[0,1]$ で連続なので
$$\lim_{n\to\infty}\sum_{k=1}^n\frac{n+k}{n^2+k^2}=\int_0^1\frac{1+x}{1+x^2}dx=\int_0^1\frac{dx}{1+x^2}+\int_0^1\frac{x}{1+x^2}dx .$$
第 1 項は $x=\tan\theta$ とおいて $\int_0^{\pi/4}\frac{1}{1+\tan^2\theta}\cdot\frac{d\theta}{\cos^2\theta}=\frac\pi4$。第 2 項は $\left[\frac12\log(1+x^2)\right]_0^1=\frac12\log2$。

**答**: $\dfrac\pi4+\dfrac12\log2$

**(2)** 中身は正なので, 対数をとると
$$\log\left\{\prod_{k=1}^n\left(1+\frac{k^2}{n^2}\right)\right\}^{\frac1n}=\frac1n\sum_{k=1}^n\log\left(1+\left(\frac kn\right)^2\right)\ \longrightarrow\ \int_0^1\log(1+x^2)\,dx .$$
部分積分で
$$\int_0^1\log(1+x^2)dx=\Bigl[x\log(1+x^2)\Bigr]_0^1-\int_0^1\frac{2x^2}{1+x^2}dx=\log2-\int_0^1\left(2-\frac{2}{1+x^2}\right)dx=\log2-2+\frac\pi2 .$$
$e^x$ は連続なので, 求める極限は
$$e^{\log2-2+\frac\pi2}=2e^{\frac\pi2-2}.$$

**答**: $2e^{\frac{\pi}{2}-2}$

## 採点基準

満点 30 点((1) 14 点, (2) 16 点)。

- (1)
  - $\frac1n\sum f\left(\frac kn\right)$ の形に直し定積分で表した: 6 点
  - $\int\frac{dx}{1+x^2}=\frac\pi4$(置換の過程): 4 点
  - $\int\frac{x}{1+x^2}=\frac12\log2$: 2 点
  - 答: 2 点
- (2)
  - 対数をとって区分求積の形にした: 5 点
  - 部分積分: 5 点
  - $\int\log(1+x^2)=\log2-2+\frac\pi2$: 3 点
  - 指数に戻して答(連続性の一言): 3 点
- $\int\frac{dx}{1+x^2}=\frac\pi4$ を置換なしで既知として使ったもの: −1 点(教科書範囲の扱いに合わせる)。
- 計算ミス: 各 −3 点。

## 解説

**一手目**: 分母分子を $n^2$ で割って $\frac1n\times\left(\frac kn\text{ の式}\right)$ を作る。図の長方形の面積の和が, $n\to\infty$ で曲線の下の面積に近づく。

![図1](figures/s08-q1-1.svg)

**(2) の言い換え**: 積の $\frac1n$ 乗は「対数の平均」。積の極限はこう処理するのが定石。

**数値**: (1) $\frac\pi4+\frac12\log2=1.13197\ldots$, (2) $2e^{\pi/2-2}=1.30205\ldots$。$n=10000$ で (1) の和は $1.131972$, $n=100000$ で (2) は $1.302059$。

## 出典・検証

- 自作問題。blueprint.md セット 08 第1問(区分求積 $\sum\frac{n}{n^2+k^2}$)。分子を $n+k$ に変え, 積の極限を加えて問い方を変えた。
- 検算: `checks/check_s06-10_set08.py`(q1)。sympy で $\int_0^1\frac{1+x}{1+x^2}dx=\frac{\log2}2+\frac\pi4$, $\int_0^1\log(1+x^2)dx=\log2-2+\frac\pi2$。$n=10,100,10000$ で和を数値計算し $1.13072, 1.13196, 1.131972$ と収束, 積も $n=10^5$ で $1.302059$。
- 未検証の点: なし。
