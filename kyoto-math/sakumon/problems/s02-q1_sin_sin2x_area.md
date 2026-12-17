---
set: 2
daimon: 1
field: 積分
title: y = sin x と y = sin 2x が囲む部分の面積
points: 30
minutes: 15
---
# y = sin x と y = sin 2x が囲む部分の面積(計算 / 積分 / 15 分 / 易)

狙い: 2025 第1問問2・2023 第1問問1(数III の定積分の基礎的な理解と計算力)に相当する取るべき枠。交点を正しく求め、上下関係が入れ替わる点で積分を分けられるかを見る。

## 問題

$0\le x\le\pi$ の範囲で, 2 曲線 $y=\sin x$ と $y=\sin 2x$ で囲まれた部分の面積を求めよ.

## 解答

**交点.** $\sin2x-\sin x=\sin x(2\cos x-1)$. $0\le x\le\pi$ で $\sin x=0$ は $x=0,\pi$, $\cos x=\frac12$ は $x=\frac\pi3$. よって交点の $x$ 座標は $0,\ \frac\pi3,\ \pi$.

**上下関係.** $0<x<\pi$ では $\sin x>0$ なので $\sin2x-\sin x$ の符号は $2\cos x-1$ の符号と同じ. よって
- $0<x<\frac\pi3$ で $\sin2x>\sin x$,
- $\frac\pi3<x<\pi$ で $\sin x>\sin2x$.

**面積.**
$$S_1=\int_0^{\frac\pi3}(\sin2x-\sin x)\,dx=\left[-\frac{\cos2x}{2}+\cos x\right]_0^{\frac\pi3}=\left(\frac14+\frac12\right)-\left(-\frac12+1\right)=\frac14,$$
$$S_2=\int_{\frac\pi3}^{\pi}(\sin x-\sin2x)\,dx=\left[-\cos x+\frac{\cos2x}{2}\right]_{\frac\pi3}^{\pi}=\left(1+\frac12\right)-\left(-\frac12-\frac14\right)=\frac94 .$$
求める面積は $S_1+S_2=\boxed{\dfrac52}$.

![図1 2 曲線で囲まれた部分](figures/s02-q1-1.svg)

## 採点基準

満点 30 点。
- 方針・立式(8 点): 交点 $x=0,\frac\pi3,\pi$ を求める(4 点)。上下関係を判定し、$x=\frac\pi3$ で積分を分ける(4 点)。
- 計算(14 点): $S_1=\frac14$(7 点)、$S_2=\frac94$(7 点)。
- 結論(8 点): $\frac52$。
- 上下関係を確かめず $\int_0^\pi(\sin x-\sin2x)dx=2$ と答えたものは 30 点中 8 点まで。上下関係の根拠(符号の判定)がなく図だけのものは −3 点。
- 計算ミスで最後の値だけ違うものは −5 点。答えのみは 8 点。

## 解説

- $\sin2x=2\sin x\cos x$ を使って差を因数分解すると、交点と上下関係が同時に分かる。
- $\frac\pi3<x<\pi$ の部分は $\sin2x$ が負になる区間($\frac\pi2<x<\pi$)を含むが、差 $\sin x-\sin2x$ をそのまま積分すればよく、$x$ 軸で分ける必要はない(図1)。
- 検算のこつ: $\int_0^\pi\sin x\,dx=2$, $\int_0^\pi\sin2x\,dx=0$ なので $S_2-S_1=2$ になるはず。実際 $\frac94-\frac14=2$。

## 出典・検証

- 検算: `kyoto-math/sakumon/checks/check_s01-05_set02.py`(s02-q1 の部分)。sympy で交点 $0,\pi/3$ と面積 $5/2$。数値積分($|\sin x-\sin2x|$ の台形公式、200 万分割)で $2.4999999\cdots$。
- 独立検算: 解説の $S_2-S_1=2$ の関係でも確認。
- 過去問との重複: なし。
- 未検証の点: なし。
