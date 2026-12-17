---
set: 4
daimon: 6
field: 微分(極限)
title: x^n + x − 1 = 0 の解 a_n が 1 に近づく速さ
points: 35
minutes: 35
---
# xⁿ + x − 1 = 0 の解 aₙ が 1 に近づく速さ(方程式の解の数列と極限の評価 / 微分 / 35 分 / 難)

狙い: 2024 第6問(条件を指数・対数で表し極限を求める「計算力と論理性」)と 2024 第1・5問(極限の論理)の型。解 $a_n$ は式で書けないので、$1-a_n=a_n^n$ という関係式だけから評価を積み上げる。設計図の題材では $n(1-a_n)$ の極限を問うが、これは $\infty$ に発散するので、**正しい速さ $\log n$ で割った極限**を問う形に直した。上からの評価は易しく、下からの評価で $\log\log n$ の項を処理するところが難の山。

## 問題

$n$ を正の整数とする.

(1) 方程式 $x^n+x-1=0$ は $0<x<1$ の範囲にただ 1 つの実数解をもつことを示せ. その解を $a_n$ とするとき, $a_n<a_{n+1}$ を示せ.

(2) $\displaystyle\lim_{n\to\infty}\frac{n(1-a_n)}{\log n}$ を求めよ. ただし $\displaystyle\lim_{x\to\infty}\frac{\log x}{x}=0$ であることは用いてよい.

## 解答

**(1)** $f_n(x)=x^n+x-1$ は $0\le x\le1$ で狭義増加($x^n,\ x$ がともに増加)で, $f_n(0)=-1<0$, $f_n(1)=1>0$. 中間値の定理と狭義増加性より, $0<x<1$ にただ 1 つの解 $a_n$ をもつ. また $0<x<a_n$ で $f_n(x)<0$, $a_n<x<1$ で $f_n(x)>0$.

$a_n^n=1-a_n$ を使うと
$$f_{n+1}(a_n)=a_n^{n+1}+a_n-1=a_n^{n+1}-a_n^n=a_n^n(a_n-1)<0 .$$
よって $a_n<a_{n+1}$.

**(2)** $\varepsilon_n=1-a_n$ とおく. $a_n\ge a_1=\frac12$ より $0<\varepsilon_n\le\frac12$, また $a_n^n=1-a_n$ より
$$\varepsilon_n=(1-\varepsilon_n)^n .\qquad(\ast)$$

**(i) $\varepsilon_n\to0$.** $0<c<1$ を任意にとる. $c^n\to0$ なので, 十分大きい $n$ で $f_n(c)=c^n+c-1<0$, よって $c<a_n<1$. したがって $a_n\to1$, $\varepsilon_n\to0$.

**(ii) 対数の不等式.** $0<t<1$ で
$$t<-\log(1-t)<\frac{t}{1-t}.\qquad(\ast\ast)$$
($\varphi(t)=-\log(1-t)-t$ は $\varphi(0)=0$, $\varphi'(t)=\frac{t}{1-t}>0$. $\psi(t)=\frac t{1-t}+\log(1-t)$ は $\psi(0)=0$, $\psi'(t)=\frac{t}{(1-t)^2}>0$.)

**(iii) 評価.** $(\ast)$ の対数をとると $\log\frac1{\varepsilon_n}=n\{-\log(1-\varepsilon_n)\}$. $u_n=n\varepsilon_n$ とおくと, $(\ast\ast)$ に $t=\varepsilon_n$ を入れて $n$ 倍し,
$$(1-\varepsilon_n)\log\frac1{\varepsilon_n}<u_n<\log\frac1{\varepsilon_n}.\qquad(\dagger)$$
また $\log\frac1{\varepsilon_n}=\log\frac{n}{u_n}=\log n-\log u_n$.

(i) より $\log\frac1{\varepsilon_n}\to\infty$ なので, $(\dagger)$ の左辺($\ge\frac12\log\frac1{\varepsilon_n}$)より $u_n\to\infty$. よって十分大きい $n$ で $u_n\ge1$. 以下そのような $n$ を考える.

上から: $(\dagger)$ より $u_n<\log n-\log u_n\le\log n$. よって $\dfrac{u_n}{\log n}<1$. また $\log u_n<\log\log n$.

下から: $(\dagger)$ より
$$u_n>(1-\varepsilon_n)(\log n-\log u_n)>(1-\varepsilon_n)(\log n-\log\log n),$$
$$\frac{u_n}{\log n}>(1-\varepsilon_n)\left(1-\frac{\log\log n}{\log n}\right).$$
$X=\log n\to\infty$ とすると $\dfrac{\log\log n}{\log n}=\dfrac{\log X}{X}\to0$, また $\varepsilon_n\to0$ なので, 右辺 $\to1$.

はさみうちの原理より
$$\lim_{n\to\infty}\frac{n(1-a_n)}{\log n}=\lim_{n\to\infty}\frac{u_n}{\log n}=\boxed{1}.$$

![図1 aₙ は y = xⁿ と y = 1 − x の交点の x 座標](figures/s04-q6-1.svg)

| $n$ | 2 | 10 | $10^3$ | $10^6$ | $10^{12}$ | $10^{40}$ |
|---|---|---|---|---|---|---|
| $a_n$ | 0.6180 | 0.8351 | 0.99476 | 0.9999886 | $1-2.4\times10^{-11}$ | $1-9\times10^{-39}$ |
| $\dfrac{n(1-a_n)}{\log n}$ | 1.102 | 0.716 | 0.758 | 0.824 | 0.884 | 0.951 |

(1 への収束は遅い: 誤差はおよそ $\frac{\log\log n}{\log n}$.)

## 採点基準

満点 35 点((1) 10 点、(2) 25 点)。
- (1)(10 点): 解の存在(中間値の定理)と一意性(狭義増加)(5 点)。$f_{n+1}(a_n)<0$ から $a_n<a_{n+1}$(5 点。$f_{n+1}$ の符号と解の位置の関係の説明がなければ −2 点)。
- (2) 方針(7 点): $1-a_n=a_n^n$ の対数をとり、$\log\frac1{\varepsilon_n}=n\{-\log(1-\varepsilon_n)\}$ の形にする(4 点)。$-\log(1-t)$ を $t$ で上下から挟む方針(3 点)。
- (2) 主要な論証(13 点): $\varepsilon_n\to0$ の証明(4 点。「単調増加で上に有界だから収束、極限は 1」とする場合は、極限が 1 であることの論証が必要。欠ければ −2 点)。$(\ast\ast)$ の証明(3 点)。上からの評価 $u_n<\log n$(3 点。$u_n\ge1$ を確かめずに $-\log u_n\le0$ を使ったものは −1 点)。下からの評価 $(1-\varepsilon_n)(1-\frac{\log\log n}{\log n})$(3 点)。
- (2) 結論(5 点): 与えられた極限の使い方(2 点)、答え 1(3 点)。
- 「$a_n\approx1-\frac{\log n}{n}$」と推測して答えだけ合わせたものは (2) を 5 点まで。$n(1-a_n)$ の極限として $\infty$ を示しただけのものは (2) を 8 点まで。

## 解説

- (1) の一手目: $f_{n+1}(a_n)$ を計算するとき、$a_n$ が満たす式 $a_n+a_n^n=1$ で $a_n-1$ を $-a_n^n$ に置き換える。解を式で書けない数列の大小は、相手の関数に代入して符号を見るのが定石。
- (2) の発想: $\varepsilon=(1-\varepsilon)^n\approx e^{-n\varepsilon}$ なので $n\varepsilon\approx\log\frac1\varepsilon$。$\varepsilon\approx\frac{\log n}{n}$ を代入すると $\log\frac1\varepsilon\approx\log n-\log\log n$ で、主要部は $\log n$。この「近似」を不等式で正当化するのが答案。
- 上からはすぐ($u_n<\log n$)だが、下からは $\log u_n$ を上から押さえる必要があり、それに上からの評価をもう一度使う。評価を 2 回往復させるのが難しい点。
- 表のとおり収束は非常に遅い。数値実験で答えを当てるのは難しく、評価の式を作る力が問われる。

## 出典・検証

- 検算: `kyoto-math/sakumon/checks/check_s01-05_set04.py`(s04-q6 の部分)。mpmath(120 桁)で $n\log(1-\varepsilon)=\log\varepsilon$ を二分法で解き、$n=1\sim10^{40}$ の 14 個の $n$ で
  - $|a_n^n+a_n-1|<10^{-30}$、$a_n$ が増加(assert)。
  - $n\ge3$ のすべてで $a_n\left(1-\frac{\log\log n}{\log n}\right)<\frac{n(1-a_n)}{\log n}<1$(解答の挟み込みの不等式、assert)。値は $n=10^{40}$ で $0.9514$ と 1 に近づく。
- 独立検算: 数値の解(方程式を直接解く)で、解答の上下の評価式が成り立つことを確認した。極限値 1 そのものは数値では収束が遅く $0.95$ までしか確認できない(論証による)。
- 過去問との重複: 2024 第6問は出題意図のみ確認(題材は未照合)。
- 未検証の点: 極限値 1 は数値では $n=10^{40}$ で $0.951$ まで(収束が $\frac{\log\log n}{\log n}$ 程度と遅いため)。証明は解答の論証による。
