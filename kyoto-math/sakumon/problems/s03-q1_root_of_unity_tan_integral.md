---
set: 3
daimon: 1
field: 小問集合(複素数+積分)
title: 1 の 7 乗根の積と tan³x の定積分
points: 30
minutes: 15
---
# 1 の 7 乗根の積と tan³x の定積分(計算小問 / 小問集合 / 15 分 / 易)

狙い: 2025 第1問(問1 複素数の基礎、問2 数III の積分の計算力)の型。問1 は「$1,\alpha,\dots,\alpha^6$ が $x^7-1=0$ の 7 解」から因数分解の恒等式を作る一手目。問2 は $\tan^2x=\frac1{\cos^2x}-1$ で次数を下げる定番の計算。

## 問題

問1 $\alpha=\cos\dfrac{2\pi}{7}+i\sin\dfrac{2\pi}{7}$ とする. 2 つの積
$$(1-\alpha)(1-\alpha^2)(1-\alpha^3)(1-\alpha^4)(1-\alpha^5)(1-\alpha^6),\quad(2-\alpha)(2-\alpha^2)(2-\alpha^3)(2-\alpha^4)(2-\alpha^5)(2-\alpha^6)$$
の値をそれぞれ求めよ.

問2 定積分 $\displaystyle\int_0^{\frac\pi4}\tan^3x\,dx$ を求めよ.

## 解答

**問1** ド・モアブルの定理より $(\alpha^k)^7=\cos2k\pi+i\sin2k\pi=1$ なので, $1,\alpha,\alpha^2,\dots,\alpha^6$ はすべて $x^7=1$ の解. また偏角 $\frac{2k\pi}7\ (k=0,\dots,6)$ が $0\le\theta<2\pi$ で相異なるので, これらは相異なる 7 個の複素数. 7 次方程式 $x^7-1=0$ の解はこれで尽きるので
$$x^7-1=(x-1)(x-\alpha)(x-\alpha^2)\cdots(x-\alpha^6).$$
一方 $x^7-1=(x-1)(x^6+x^5+\cdots+x+1)$. 両辺を $x-1$ で割って(整式の等式として)
$$x^6+x^5+x^4+x^3+x^2+x+1=(x-\alpha)(x-\alpha^2)\cdots(x-\alpha^6).$$
$x=1$ を代入して $\displaystyle\prod_{k=1}^6(1-\alpha^k)=\boxed{7}$, $x=2$ を代入して $\displaystyle\prod_{k=1}^6(2-\alpha^k)=\frac{2^7-1}{2-1}=\boxed{127}$.

**問2** $\tan^2x=\dfrac1{\cos^2x}-1$ より
$$\int_0^{\frac\pi4}\tan^3x\,dx=\int_0^{\frac\pi4}\tan x\cdot\frac{1}{\cos^2x}\,dx-\int_0^{\frac\pi4}\tan x\,dx=\left[\frac{\tan^2x}2\right]_0^{\frac\pi4}+\Big[\log\cos x\Big]_0^{\frac\pi4}=\frac12+\log\frac1{\sqrt2}=\boxed{\frac12-\frac12\log2}.$$

## 採点基準

満点 30 点(問1 15 点、問2 15 点)。

**問1(15 点)**
- 方針(6 点): $1,\alpha,\dots,\alpha^6$ が $x^7=1$ の相異なる 7 解であることを示し、$x^7-1$ を 1 次式の積に分解する(相異なることの記述がないものは −2 点)。
- 論証(5 点): $x-1$ で割って $x^6+\cdots+1=\prod(x-\alpha^k)$ を得る(「$x=1$ を代入すると $0=0$」で止まらない)。
- 結論(4 点): 7 と 127(各 2 点)。
- 答えのみは 4 点。

**問2(15 点)**
- 変形(6 点): $\tan^2x=\frac1{\cos^2x}-1$ で分ける(または $t=\tan x$ と置換して $\int_0^1\frac{t^3}{1+t^2}dt$ にする)。
- 計算(6 点): $\int\tan x\cdot\frac1{\cos^2x}dx=\frac{\tan^2x}2$、$\int\tan x\,dx=-\log\cos x$。
- 結論(3 点): $\frac12-\frac12\log2$。符号ミス(例: $\frac12+\frac12\log2$)は −4 点。

## 解説

- 問1 の要は「$x^7-1$ の 7 個の解が全部分かっている → 1 次式の積に因数分解できる」。$\prod(1-\alpha^k)$ をそのまま展開しようとすると大変だが、恒等式に 1 を代入するだけになる。$x=1$ をそのまま $x^7-1$ の分解に入れると $0=0$ で何も出ないので、$x-1$ で割ってから代入するのがこつ。
- 一般に $\prod_{k=1}^{n-1}(1-\omega^k)=n$($\omega$ は 1 の原始 $n$ 乗根)。正 $n$ 角形の 1 頂点から他の頂点までの距離の積が $n$ になる、という図形の事実と同じ。
- 問2 別解: $t=\tan x$ とすると $dx=\frac{dt}{1+t^2}$、$\int_0^1\frac{t^3}{1+t^2}dt=\int_0^1\left(t-\frac{t}{1+t^2}\right)dt=\frac12-\frac12\log2$。

## 出典・検証

- 検算: `kyoto-math/sakumon/checks/check_s01-05_set03.py`(s03-q1 の部分)。sympy で $\alpha=e^{2\pi i/7}$ として 2 つの積を数値化 → $7.0$、$127.0$(虚部は $10^{-24}$ 以下)。$\alpha$ を他の原始 7 乗根に替えても同じ値。問2 は sympy で $1/2-\log2/2\approx0.153426$。
- 独立検算: 問2 は解説の置換積分でも同じ値。
- 過去問との重複: 2025 第1問問1 は $|z-i/z|$ で別題材。
- 未検証の点: なし。
