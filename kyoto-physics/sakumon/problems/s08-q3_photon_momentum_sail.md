---
set: 8
daimon: 3
field: 原子
title: 光子の運動量 — コンプトン散乱から光の帆まで
points: 33
minutes: 35
---
# 光子の運動量(コンプトン散乱と光の帆)(空欄補充+問 / 原子・力学融合 / 35 分 / やや難)

狙い: 2025 III・2020 III 型の原子分野(光子のエネルギーと運動量の保存)に,力学(力積・加速度・仕事)を融合する。L1: 近似式と動く鏡で反射した光の波長はその場で与える。既知の場合(コンプトン散乱)→ 一般化(多数の光子が面に当たるときの力,反射率,斜め入射)→ 検算(動く帆で「光が失うエネルギー = 力のする仕事」を確かめる)の誘導。

## 問題

次の文章を読んで,[ ] に適した式または数値を,{ } からは適切なものを一つ選びその番号を,それぞれの解答欄に記入せよ.なお,[[ ]] はすでに [ ] で与えられたものと同じものを表す.また,問1,問2 では,指示にしたがって,解答をそれぞれの解答欄に記入せよ.

プランク定数を $h$,真空中の光速を $c$ とする.振動数 $\nu$,波長 $\lambda$ の光は,エネルギー $h\nu=\dfrac{hc}{\lambda}$,運動量の大きさ $\dfrac{h}{\lambda}$ をもつ粒子(光子)の集まりとしてふるまう.数値を求めるときは $h=6.6\times10^{-34}\ \mathrm{J\cdot s}$,$c=3.0\times10^{8}\ \mathrm{m/s}$,電子の質量 $m=9.1\times10^{-31}\ \mathrm{kg}$ を用い,有効数字 2 桁で答えよ.

(1) 図1 のように,$x$ 軸の正の向きに進む波長 $\lambda$ の X 線の光子が,静止している質量 $m$ の電子に衝突し,光子は $x$ 軸と角 $\varphi$ をなす向き($y>0$ の側)に波長 $\lambda'$ となって散乱され,電子は速さ $v$ ではね飛ばされた.$v$ は $c$ に比べて十分小さく,電子の運動エネルギーは $\dfrac12mv^2$ で表されるものとする.

![図1](figures/s08-q3-1.svg)

図1

エネルギー保存則から $\dfrac12mv^2=$ [ あ ] である.また,運動量保存則から,はね飛ばされた電子の運動量の $x$ 成分は [ い ],$y$ 成分は [ う ] である(いずれも $h$,$\lambda$,$\lambda'$,$\varphi$ を用いて表せ).一方,[ あ ] を用いると,電子の運動量の大きさの 2 乗は $(mv)^2=$ [ え ] と表される($m$,$h$,$c$,$\lambda$,$\lambda'$ を用いて表せ).

問1 [ い ],[ う ],[ え ] の関係から,波長の変化 $\Delta\lambda=\lambda'-\lambda$ を $h$,$m$,$c$,$\varphi$ を用いて求めよ.ただし $\Delta\lambda$ は $\lambda$ に比べて十分小さく,$\dfrac{\lambda}{\lambda'}+\dfrac{\lambda'}{\lambda}\fallingdotseq2$ と近似してよい.導出過程も書くこと.

問1 の結果から,$\varphi=90^\circ$ の向きに散乱された X 線の波長の変化は $\Delta\lambda=$ [ お ] $\mathrm{m}$ である.

(2) 1 個の光子が電子に当たるとき運動量をやりとりするのと同じように,多数の光子が物体の面に当たると,物体は光から力を受ける.出力(単位時間あたりに運ぶエネルギー)$P$,波長 $\lambda$ のレーザー光を,真空中に固定された平面鏡に垂直に当てる.単位時間あたりに鏡に当たる光子の数は [ か ] である($P$,$\lambda$,$h$,$c$ を用いて表せ).光がすべて垂直に反射されるとき,鏡が光から受ける力の大きさは [ き ] である($P$,$c$ を用いて表せ).

次に,当たった光のうち割合 $r$($0\le r\le1$)が垂直に反射され,残りは吸収される面を考える.この面に出力 $P$ の光を垂直に当てたとき,面が受ける力の大きさは [ く ] である.

(3) 太陽光を受けて宇宙空間を進む「光の帆」を考える.帆は面積 $A=2.0\times10^{2}\ \mathrm{m^2}$ の平らな膜で,探査機と帆をあわせた質量は $M=2.0\ \mathrm{kg}$,帆の反射率は $r=0.90$ である.帆の位置での太陽光の強さ(光の進む向きに垂直な単位面積を単位時間に通過するエネルギー)は $I=1.4\times10^{3}\ \mathrm{W/m^2}$ である.太陽の重力や他の天体の影響は考えない.帆の面に太陽光が垂直に当たるとき,探査機の加速度の大きさは [ け ] $\mathrm{m/s^2}$ である.

図2 のように,帆の法線と太陽光の進む向きのなす角が $\theta$ のとき,帆に当たる光の出力は $IA\cos\theta$ である.反射された光は,反射の法則にしたがって進むものとする.このとき帆が受ける力の,帆の面に垂直な成分の大きさは [ こ ] である($r$,$I$,$A$,$c$,$\theta$ を用いて表せ).とくに $r=1$ のとき,帆が受ける力の向きは { さ : ① 太陽光の進む向き ② 帆の面に垂直な向き ③ 帆の面に沿う向き ④ 反射光の進む向き } である.

![図2](figures/s08-q3-2.svg)

図2

問2 (2) の完全に反射する鏡が,光の進む向きに一定の速さ $V$($V\ll c$)で遠ざかっている場合を考える.光源から見た光の出力は $P$,波長は $\lambda$ のままである.このとき,単位時間あたりに鏡に当たる光子の数は,鏡が静止しているときの $\left(1-\dfrac{V}{c}\right)$ 倍になり,反射された光の波長は $\lambda\left(1+\dfrac{2V}{c}\right)$ になる.この 2 つを用いて,反射によって光が単位時間あたりに失うエネルギーを求め,それが $\dfrac{V}{c}$ について 1 次の近似で,[ き ] の力が鏡にする単位時間あたりの仕事に等しいことを示せ.

## 解答

- あ: $\dfrac{hc}{\lambda}-\dfrac{hc}{\lambda'}$
- い: $\dfrac{h}{\lambda}-\dfrac{h}{\lambda'}\cos\varphi$
- う: $-\dfrac{h}{\lambda'}\sin\varphi$
- え: $2mhc\left(\dfrac{1}{\lambda}-\dfrac{1}{\lambda'}\right)$
- お: $2.4\times10^{-12}$
- か: $\dfrac{P\lambda}{hc}$
- き: $\dfrac{2P}{c}$
- く: $\dfrac{(1+r)P}{c}$
- け: $8.9\times10^{-4}$
- こ: $\dfrac{(1+r)IA\cos^{2}\theta}{c}$
- さ: ②

問1(答案例)
い,う より
$$(mv)^2=\left(\frac{h}{\lambda}-\frac{h}{\lambda'}\cos\varphi\right)^2+\left(\frac{h}{\lambda'}\sin\varphi\right)^2=h^2\left(\frac{1}{\lambda^2}+\frac{1}{\lambda'^2}-\frac{2\cos\varphi}{\lambda\lambda'}\right)$$
これを え と等しいとおき,両辺に $\dfrac{\lambda\lambda'}{h}$ をかけると
$$h\left(\frac{\lambda'}{\lambda}+\frac{\lambda}{\lambda'}-2\cos\varphi\right)=2mc(\lambda'-\lambda)$$
左辺の近似 $\dfrac{\lambda}{\lambda'}+\dfrac{\lambda'}{\lambda}\fallingdotseq2$ を用いて $2h(1-\cos\varphi)=2mc\,\Delta\lambda$,よって
$$\Delta\lambda=\frac{h}{mc}(1-\cos\varphi)$$

問2(答案例)
静止しているときの単位時間あたりの光子数は か の $\dfrac{P\lambda}{hc}$ なので,動いているときは $\dfrac{P\lambda}{hc}\left(1-\dfrac{V}{c}\right)$。光子 1 個が反射で失うエネルギーは
$$\frac{hc}{\lambda}-\frac{hc}{\lambda(1+2V/c)}\fallingdotseq\frac{hc}{\lambda}\cdot\frac{2V}{c}$$
($\frac{1}{1+x}\fallingdotseq1-x$ を用いた)。よって光が単位時間に失うエネルギーは
$$\frac{P\lambda}{hc}\left(1-\frac{V}{c}\right)\cdot\frac{hc}{\lambda}\cdot\frac{2V}{c}\fallingdotseq\frac{2PV}{c}$$
($\frac{V}{c}$ の 2 次を省いた)。一方,鏡が受ける力 $\dfrac{2P}{c}$ が単位時間にする仕事は $\dfrac{2P}{c}\cdot V=\dfrac{2PV}{c}$ で,両者は 1 次の近似で等しい。

## 採点基準

満点 33 点。

| 空欄・問 | 点 | 部分点・別解 |
|---|---|---|
| あ | 2 | |
| い | 2 | |
| う | 2 | 符号のないもの($\frac{h}{\lambda'}\sin\varphi$)は 1 点 |
| え | 2 | $\frac{2mhc(\lambda'-\lambda)}{\lambda\lambda'}$ も可 |
| お | 2 | $2.42\times10^{-12}$ も可 |
| か | 2 | |
| き | 2 | |
| く | 2 | |
| け | 2 | く の形が正しく数値計算だけ誤ったものは 1 点 |
| こ | 3 | $\cos\theta$ が 1 乗のもの → 1 点。吸収分と反射分を分けて正しく立てたが整理を誤ったもの → 2 点 |
| さ | 1 | |
| 問1 | 6 | 運動量の大きさの 2 乗を い,う から作る 2 / え と等置して整理 2 / 近似を用いて結論 2。近似を使わずに途中で止まったものは 4 点まで。答えのみ 2 点 |
| 問2 | 5 | 光子数 $\frac{P\lambda}{hc}(1-\frac{V}{c})$ 1 / 光子 1 個のエネルギー減少 $\frac{hc}{\lambda}\cdot\frac{2V}{c}$ 2 / 1 次の近似で $\frac{2PV}{c}$ となり $F V$ と等しいと結論 2 |

(空欄 22 点+問 11 点 = 33 点)

## 解説

**(1) コンプトン散乱(既知の場合)**
- 散乱光は $y>0$ の側に出るので,電子は $y<0$ の側に飛ぶ(う は負)。
- 問1 は,運動量の式から $(mv)^2$ を作り,エネルギーの式から作った え と比べるのが定石。$\lambda\lambda'$ をかけると $\frac{\lambda}{\lambda'}+\frac{\lambda'}{\lambda}$ が現れ,これが $2+\left(\frac{\Delta\lambda}{\lambda}\right)^2$ 程度なので 2 で置き換えてよい。
- $\frac{h}{mc}=2.4\times10^{-12}\ \mathrm{m}$(コンプトン波長)。$\varphi=180^\circ$ で最大の $4.8\times10^{-12}\ \mathrm{m}$。

**(2) 光の圧力(一般化)**
- 完全反射では 1 個あたり $\frac{2h}{\lambda}$ の運動量を渡すので,力は $\frac{P\lambda}{hc}\cdot\frac{2h}{\lambda}=\frac{2P}{c}$。波長によらない。
- 反射率 $r$: 反射分 $r\cdot\frac{2P}{c}$,吸収分 $(1-r)\frac{P}{c}$,合計 $\frac{(1+r)P}{c}$。$r=0$(完全吸収)で $\frac{P}{c}$,$r=1$ で $\frac{2P}{c}$(検算)。

**(3) 光の帆**
- $a=\frac{(1+r)IA}{Mc}=\frac{1.9\times1.4\times10^3\times2.0\times10^2}{2.0\times3.0\times10^8}=8.9\times10^{-4}\ \mathrm{m/s^2}$。小さいが,1 日($8.6\times10^4\ \mathrm{s}$)で約 $77\ \mathrm{m/s}$ の速さになる。
- 斜め入射: 当たる出力は $IA\cos\theta$(帆が光を受ける実効的な断面積が $A\cos\theta$)。吸収分は光の進む向きに $\frac{(1-r)IA\cos\theta}{c}$,反射分は法線方向に運動量の変化が $2\cos\theta$ 倍で $\frac{2rIA\cos^2\theta}{c}$。法線成分の合計 $\frac{(1+r)IA\cos^2\theta}{c}$。面に沿う成分は $\frac{(1-r)IA\cos\theta\sin\theta}{c}$ で,$r=1$ なら $0$,力は法線方向。帆の向きを変えて力の向きを操れる。

**問2(検算)**
- 鏡が遠ざかると,反射光は波長が長くなり(ドップラー効果),光子 1 個のエネルギーが減る。減ったエネルギーは,鏡が力を受けて動くことで鏡の運動エネルギーとして受け取る仕事 $FV$ と一致する。運動量の受け渡し(力)とエネルギーの受け渡し(仕事)の整合を確かめる問題。

## 出典・検証

- 光子の運動量 $p=h/\lambda$: https://en.wikipedia.org/wiki/Photon(確認済み)。
- コンプトン波長 $h/(m_ec)=2.43\times10^{-12}\ \mathrm{m}$,散乱の公式: https://en.wikipedia.org/wiki/Compton_scattering(確認済み)。
- 放射圧が $I/c$(吸収),反射で 2 倍,斜め入射で $\cos^2$ がかかること,太陽定数 $1361\ \mathrm{W/m^2}$(本文では 2 桁で $1.4\times10^3$),太陽帆の反射率がおよそ 90% であること,IKAROS: https://en.wikipedia.org/wiki/Radiation_pressure(確認済み)。
- 帆の面積 $2.0\times10^{2}\ \mathrm{m^2}$ と質量 $2.0\ \mathrm{kg}$ は作題用の設定値(実在の探査機の値ではない)。
- 検算スクリプト: `problems/checks/check_s06-10_set08.py`。
  - sympy: え,問1(近似式から $\Delta\lambda$),か,き,く,こ(力をベクトルで合成して法線成分と面に沿う成分),問2(1 次の展開で損失 $=FV$)がすべて OK。
  - 数値: $\frac{h}{mc}=2.418\times10^{-12}\ \mathrm{m}$。近似を使わない(非相対論の)方程式を二分法で解くと,$\lambda=7.1\times10^{-11}\ \mathrm{m}$ のとき $\varphi=90^\circ$ で $2.4189\times10^{-12}$,$180^\circ$ で $4.8404\times10^{-12}$(近似式との差 0.1% 程度)。け は $8.867\times10^{-4}\ \mathrm{m/s^2}$。
- 未検証の点: 問題文の近似「光子数が $(1-V/c)$ 倍,波長が $\lambda(1+2V/c)$」は 1 次のドップラー効果として本文で与えたもので,外部の典拠では確かめていない(sympy で,この 2 つを用いると損失が $FV$ に一致することは確認した)。
