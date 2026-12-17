---
set: 8
daimon: 3
field: 複素数平面
title: 回転と縮小で近づく点列の折れ線の長さと三角形の面積の和
points: 35
minutes: 25
---
# 回転と縮小で近づく点列（複素数平面＋数列・極限 / 25 分 / 標準）

狙い: 2024 第2問(複素数平面上の図形と複素数の関わり)と 2024 第1問(2)(数列の極限)の融合。一手目は「不動点 $\alpha$ を引くと $z_n-\alpha$ が等比数列」で, これにより点列が $\alpha$ のまわりを $45^\circ$ ずつ回りながら $\frac1{\sqrt2}$ 倍に縮むと見抜く。長さの和と面積の和(無限等比級数)を問い, 図形的な意味を答案に書かせる。

## 問題

複素数平面上の点列 $z_1,z_2,z_3,\ldots$ を
$$z_1=0,\qquad z_{n+1}=\frac{1+i}{2}\,z_n+1\quad(n=1,2,3,\ldots)$$
で定める. 折れ線 $z_1z_2z_3\cdots$ の長さの総和 $\displaystyle L=\sum_{n=1}^{\infty}|z_{n+1}-z_n|$ を求めよ. また, $\displaystyle\alpha=\lim_{n\to\infty}z_n$ とおき, 3 点 $\alpha,\ z_n,\ z_{n+1}$ を頂点とする三角形の面積を $T_n$ とするとき, $\displaystyle\sum_{n=1}^{\infty}T_n$ を求めよ.

## 解答

$w=\frac{1+i}2$ とおく。$w=\frac{1}{\sqrt2}\left(\cos\frac\pi4+i\sin\frac\pi4\right)$, $|w|=\frac1{\sqrt2}$。

**不動点**: $\beta=w\beta+1$ を満たす $\beta$ は $\beta=\frac{1}{1-w}=\frac{2}{1-i}=1+i$。漸化式から $\beta=w\beta+1$ を引くと
$$z_{n+1}-\beta=w(z_n-\beta)\quad\text{より}\quad z_n-\beta=w^{n-1}(z_1-\beta)=-(1+i)w^{n-1}.$$
$|z_n-\beta|=\sqrt2\left(\frac1{\sqrt2}\right)^{n-1}\to0$ なので $\alpha=\lim z_n=1+i$。

**長さ**: $z_{n+1}-z_n=(z_{n+1}-\alpha)-(z_n-\alpha)=(w-1)(z_n-\alpha)$ なので
$$|z_{n+1}-z_n|=|w-1|\,|z_n-\alpha|=\frac{1}{\sqrt2}\cdot\sqrt2\left(\frac1{\sqrt2}\right)^{n-1}=\left(\frac1{\sqrt2}\right)^{n-1}$$
($|w-1|=\left|\frac{-1+i}2\right|=\frac1{\sqrt2}$)。公比 $\frac1{\sqrt2}$ の無限等比級数で
$$L=\frac{1}{1-\frac1{\sqrt2}}=\frac{\sqrt2}{\sqrt2-1}=2+\sqrt2 .$$

**面積**: $r_n=|z_n-\alpha|=\sqrt2\left(\frac1{\sqrt2}\right)^{n-1}$ とおく。$z_{n+1}-\alpha=w(z_n-\alpha)$ なので, 点 $z_{n+1}$ は点 $z_n$ を $\alpha$ のまわりに $\frac\pi4$ 回転し, $\alpha$ からの距離を $\frac1{\sqrt2}$ 倍した点。よって三角形 $\alpha z_nz_{n+1}$ は $\alpha$ での角が $\frac\pi4$, 2 辺が $r_n,\ \frac{r_n}{\sqrt2}$ で
$$T_n=\frac12\cdot r_n\cdot\frac{r_n}{\sqrt2}\cdot\sin\frac\pi4=\frac{r_n^2}{4}=\frac12\left(\frac12\right)^{n-1}.$$
したがって
$$\sum_{n=1}^\infty T_n=\frac12\cdot\frac{1}{1-\frac12}=1 .$$

**答**: $L=2+\sqrt2$, $\displaystyle\sum T_n=1$

## 採点基準

満点 35 点。

- 方針(10 点)
  - 不動点 $1+i$ を求め, $z_n-\alpha$ が公比 $w$ の等比数列と示した: 7 点
  - $|w|=\frac1{\sqrt2}$, 偏角 $\frac\pi4$(回転と拡大縮小の意味): 3 点
- 長さ(12 点)
  - $|z_{n+1}-z_n|=\left(\frac1{\sqrt2}\right)^{n-1}$(差も等比になることの根拠): 7 点
  - 無限等比級数の和 $2+\sqrt2$(有理化まで): 5 点
- 面積(13 点)
  - 三角形の角 $\frac\pi4$ と 2 辺の長さ: 6 点
  - $T_n$ の式: 3 点
  - 和 1: 4 点
- $\alpha$ の存在(収束)を示さずに $\alpha=1+i$ と置いた: −3 点。
- 計算ミス: 各 −4 点。

## 解説

**一手目**: $z_{n+1}=wz_n+1$ は一次の漸化式なので, 実数のときと同じく不動点 $\beta=w\beta+1$ を引く。複素数では「$w$ 倍 = 回転+拡大縮小」なので, 点列が渦巻き状に $\alpha$ に吸い込まれる様子が見える。

![図1](figures/s08-q3-1.svg)

| $n$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $z_n$ | $0$ | $1$ | $\frac32+\frac12i$ | $\frac32+i$ | $\frac54+\frac54i$ |
| $\lvert z_{n+1}-z_n\rvert$ | $1$ | $\frac1{\sqrt2}$ | $\frac12$ | $\frac1{2\sqrt2}$ | $\frac14$ |

**注意**: 三角形 $\alpha z_nz_{n+1}$ は 8 個ごとに一周して前の三角形と重なるので, $\sum T_n$ は「渦巻きが覆う部分の面積」ではない(問題は面積の和を問うている)。

**別解(長さ)**: $d_n=z_{n+1}-z_n$ とすると, 漸化式の差をとって $d_{n+1}=wd_n$, $d_1=z_2-z_1=1$。よって $|d_n|=\left(\frac1{\sqrt2}\right)^{n-1}$ がすぐ出る。

## 出典・検証

- 自作問題。blueprint.md セット 08 第3問に, 三角形の面積の和を加えた。
- 検算: `checks/check_s06-10_set08.py`(q3)。sympy で $z_{60}$ を計算し $1.0000000009+1.0000000009i$。長さの部分和(59 項)$3.4142135579$ が $2+\sqrt2=3.4142135624$ に一致, 三角形の面積の和(59 項)$1.0000$。
- 未検証の点: なし。
