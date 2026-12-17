---
set: 9
daimon: 4
field: 積分(漸化式・極限)
title: ∫(1−x^2)^(n/2) の積の不変量と √n 倍の極限
points: 35
minutes: 25
---
# $\int_0^1(1-x^2)^{n/2}dx$ の積の不変量と $\sqrt n$ 倍の極限（数III 積分＋極限 / 25 分 / 標準）

狙い: 2024 第5問(定積分 → 極限の論理性)・2024 第6問の型。ウォリス積分は有名なので, $\sin^nx$ を直接与えず $(1-x^2)^{n/2}$ の形で与え, 「$x=\cos\theta$ で $\sin$ のべきの積分に直す」一手目を自分で見つけさせる。不変量は $(n+1)J_nJ_{n-1}$ と添字が 1 ずれた形になる。極限ははさみうちで, 単調性の根拠を採点する。

## 問題

$0$ 以上の整数 $n$ に対して
$$J_n=\int_0^1(1-x^2)^{\frac n2}\,dx$$
とおく. $n\ge1$ のとき $(n+1)J_nJ_{n-1}$ は $n$ によらない定数であることを示し, その値を求めよ. さらに, 極限 $\displaystyle\lim_{n\to\infty}\sqrt n\,J_n$ を求めよ.

## 解答

$x=\cos\theta$ とおくと $x:0\to1$ で $\theta:\frac\pi2\to0$, $dx=-\sin\theta\,d\theta$, $0\le\theta\le\frac\pi2$ で $\sqrt{1-\cos^2\theta}=\sin\theta$ より
$$J_n=\int_0^{\pi/2}\sin^{n}\theta\cdot\sin\theta\,d\theta=I_{n+1},\qquad I_m=\int_0^{\pi/2}\sin^m\theta\,d\theta .$$

**$I_m$ の漸化式**: $m\ge2$ のとき, 部分積分で
$$I_m=\int_0^{\pi/2}\sin^{m-1}\theta\cdot\sin\theta\,d\theta=\Bigl[-\sin^{m-1}\theta\cos\theta\Bigr]_0^{\pi/2}+(m-1)\int_0^{\pi/2}\sin^{m-2}\theta\cos^2\theta\,d\theta=(m-1)(I_{m-2}-I_m).$$
よって $mI_m=(m-1)I_{m-2}$。両辺に $I_{m-1}$ を掛けると
$$mI_mI_{m-1}=(m-1)I_{m-1}I_{m-2}\quad(m\ge2).$$
したがって $mI_mI_{m-1}$ は $m\ge1$ で一定で, $1\cdot I_1I_0=1\cdot1\cdot\frac\pi2=\frac\pi2$。$m=n+1$ とすると
$$(n+1)J_nJ_{n-1}=(n+1)I_{n+1}I_n=\frac\pi2\qquad(n\ge1).$$

**極限**: $0\le\theta\le\frac\pi2$ で $0\le\sin\theta\le1$ なので $\sin^{m+1}\theta\le\sin^m\theta$, よって $I_{m+1}\le I_m$, すなわち $J_n\le J_{n-1}$。また $J_n>0$。したがって
$$J_n^2\le J_nJ_{n-1}=\frac{\pi}{2(n+1)},\qquad J_n^2\ge J_nJ_{n+1}=\frac{\pi}{2(n+2)} .$$
$$\sqrt{\frac{\pi}{2}\cdot\frac{n}{n+2}}\le\sqrt n\,J_n\le\sqrt{\frac\pi2\cdot\frac n{n+1}}$$
で, 両端は $n\to\infty$ で $\sqrt{\frac\pi2}$ に収束するので, はさみうちの原理より
$$\lim_{n\to\infty}\sqrt n\,J_n=\sqrt{\frac\pi2}=\frac{\sqrt{2\pi}}2 .$$

**答**: $(n+1)J_nJ_{n-1}=\dfrac\pi2$, $\displaystyle\lim_{n\to\infty}\sqrt n\,J_n=\sqrt{\frac\pi2}$

## 採点基準

満点 35 点。

- 方針(10 点)
  - $x=\cos\theta$(または $x=\sin\theta$)の置換で $J_n=\int_0^{\pi/2}\sin^{n+1}\theta\,d\theta$ の形にした: 7 点
  - 根号の処理(符号)と積分範囲: 3 点
- 主要な計算・論証(15 点)
  - 部分積分による漸化式 $mI_m=(m-1)I_{m-2}$(または $J_n$ の漸化式 $(n+1)J_n=nJ_{n-2}$): 7 点
  - 積が一定であることの論証と値 $\frac\pi2$($J_0=1$, $J_1=\frac\pi4$ から計算してもよい): 8 点
- 結論(10 点)
  - $J_n$ が減少であることの根拠: 4 点
  - はさみうちの不等式: 4 点
  - 極限値: 2 点
- 定数であることを $n=1,2,3$ で確かめただけ: 方針点まで。
- 計算ミス: −4 点。

## 解説

**一手目**: $(1-x^2)^{n/2}$ は $n$ が奇数のとき根号が残るので, 直接は積分しにくい。$x=\cos\theta$(または $\sin\theta$)で根号を消すのが自然で, これで有名な $\int\sin^m$ に帰着する。グラフ(図1)で $n$ が大きいほど被積分関数が小さくなり, 単調減少が見える。

![図1](figures/s09-q4-1.svg)

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $J_n$ | $1$ | $\frac\pi4$ | $\frac23$ | $\frac{3\pi}{16}$ | $\frac8{15}$ | $\frac{5\pi}{32}$ |
| $(n+1)J_nJ_{n-1}$ | | $\frac\pi2$ | $\frac\pi2$ | $\frac\pi2$ | $\frac\pi2$ | $\frac\pi2$ |

**はさみうちのコツ**: 「$J_n\le J_{n-1}$」を $J_n^2\le J_nJ_{n-1}$ と $J_n$ を掛けて使うのがポイント。比 $\frac{J_n}{J_{n-1}}\to1$ を示してから使う方法もあるが, 上の方が 1 行短い。

**数値**: $\sqrt{\pi/2}=1.25331$。$n=10000$ で $\sqrt nJ_n=1.25322$。

## 出典・検証

- 自作問題。blueprint.md セット 09 第4問(ウォリス積分)。有名題材なので, 被積分関数を $(1-x^2)^{n/2}$ にして置換を自分で見つけさせ, 不変量の添字もずらした。
- 検算: `checks/check_s06-10_set09.py`(q4)。sympy で $J_0\sim J_{11}$ を計算し, $(n+1)J_nJ_{n-1}=\frac\pi2$ が $n=1\sim11$ で成り立つことを確認。$n=10,100,1000,10000$ の数値計算(ガンマ関数表示)で $\sqrt nJ_n=1.1682,1.2440,1.2524,1.2532$ と $\sqrt{\pi/2}=1.2533$ に近づく。
- 未検証の点: なし。
