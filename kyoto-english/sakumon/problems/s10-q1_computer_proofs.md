---
set: 10
daimon: 1
field: 長文読解(科学)
title: コンピュータが検証した証明を「理解した」と言えるか
points: 50
minutes: 35
words: 713
---
# コンピュータが検証した証明(長文読解 / 科学・数学×情報×哲学 / 35 分 / やや難)

狙い: 2026 I 型(和訳 2+要約説明 1、本文 700 語超)。見慣れない語 proof assistant を本文中で定義する型。公式出題意図 2026 I の「nothing but A and B」「強調の did indeed」に合わせ、(1)に nothing but A and B・what 節の主語・with を使った付帯の名詞句と関係詞、(2)に強調の do・挿入(it must be admitted / however careful)・多義語 match を仕込んだ。(3)は結論文を、本文の 2 つの事例と論点を集めて説明させる要約型。依頼主の志望(情報学科)に合わせ、数学×情報の融合にした。

## 問題

次の文章を読み,下の設問(1)〜(3)に答えなさい。(50 点)

<!-- passage:start -->
For most of its history, mathematics has rested on a simple idea of what a proof is. A proof is an argument that leads a reader, step by step, from statements already accepted to a new one, and to follow it is not only to be convinced that the new statement is true but to see why it must be. Mathematicians often speak of a good proof as if it were a kind of window: once you have looked through it, the result no longer seems surprising, because you understand what makes it so.

That picture was shaken in 1976, when two mathematicians announced a proof of the four color theorem, the claim that any map drawn on a flat surface can be colored with no more than four colors in such a way that no two neighboring regions share a color. Their argument reduced the problem to a large but finite collection of special arrangements, roughly fifteen hundred of them, and then used a computer to check each one. The checking took some twelve hundred hours of machine time. No human being could have repeated it by hand, and none did. <u>(1)What troubled many readers was that the computer's part of the argument consisted of nothing but an enormous number of checked cases and a final verdict, with no line of reasoning that a person could hold in mind from beginning to end.</u> Independent checks eventually persuaded nearly everyone that the theorem was true. Whether it had been understood was another matter.

Two decades later, a similar story unfolded around an even older problem, the question of the most efficient way to stack spheres, which had been posed in the early seventeenth century. A proof announced in 1998 ran to some three hundred pages and relied heavily on computer calculations. A team of twelve referees worked on it for four years and reported that they were almost, but not entirely, certain it was correct. Unsatisfied, the author set out to remove the remaining doubt by an unusual route. Together with a group of collaborators, the author translated the entire argument into a form that could be checked by a proof assistant, a computer program that accepts a step only if it follows from the basic rules of logic and from steps it has already accepted. The work took eleven years and was completed in 2014.

Proof assistants are now used far beyond such famous cases, and their supporters argue persuasively that they will change how mathematics is done. <u>(2)Such programs do provide, it must be admitted, a kind of certainty that no human referee, however careful, can match, but certainty is not the same thing as insight.</u> A proof that has been checked line by line by a machine is guaranteed to contain no gaps, yet a reader may finish it, if a reader can finish it at all, with no clearer sense of why the result holds than before.

Some mathematicians respond that this worry is old-fashioned. Long human proofs, they point out, have always been checked by a handful of specialists and taken on trust by everyone else; few working mathematicians have personally followed every step of the results they use, and a single important theorem may depend on dozens of earlier papers, each read closely by only a few people. On this view, the machine merely makes explicit a division of labor that already existed. Others reply that the trust placed in a human expert differs in kind from the trust placed in a program, because the expert could, in principle, explain the proof to anyone willing to learn.

Both sides agree on one thing: the two goals that a proof once served together, certainty and understanding, are beginning to separate. A computer can now supply the first in quantities no person could match, while the second remains, at least for the present, a human achievement. This need not be a loss. Freed from the burden of checking, mathematicians may be able to devote more of their attention to the search for explanations, the kind of proof that makes a reader say not merely "so it is true" but "of course." <u>(3)The real effect of the computer, then, may be to change not what mathematicians know but what they mean by knowing.</u>

<!-- passage:end -->

(1) 下線部(1)を和訳しなさい。

(2) 下線部(2)を和訳しなさい。

(3) 下線部(3)のように筆者が述べるのはなぜか。本文に即して具体的に説明しなさい。(解答欄の目安: 1 行 25 字 × 8 行)

## 解答

(1) 多くの読者を困惑させたのは,その証明のうちコンピュータが担った部分が,膨大な数の確認済みの場合と最後の判定だけから成り,人間が最初から最後まで頭の中に保っておける推論の筋道がまったくなかったことである。

(2) 確かに,そのようなプログラムは,認めなければならないが,どれほど注意深い人間の査読者でも及ばないような確実性を実際にもたらす。しかし,確実性は洞察と同じものではない。

(3) 従来,証明は定理が真だと確信させると同時に,なぜ真なのかを理解させるものだった。しかし四色定理や球の詰め方の証明では,コンピュータが人間には追えない膨大な場合を確認し,真であるという確実性は得られても理解は伴わなかった。証明支援ソフトも隙のない確実性を与えるが洞察は与えない。こうして確実性と理解が分かれ始め,定理を「知っている」ということの意味自体が変わりつつあるから。(186 字)

## 採点基準

満点 50 点 = (1) 15 点 + (2) 15 点 + (3) 20 点。各採点単位の下限は 0 点。

### (1) 15 点

| 採点単位 | 配点 | 満点の条件 / 主な減点 |
|---|---|---|
| a. What troubled many readers was that ~ | 3 | what 節が主語、that 節が補語。trouble「困らせる・悩ませる」。「多くの読者を困らせたもの」で可 |
| b. the computer's part of the argument consisted of | 3 | 「証明(論証)のうちコンピュータの部分」。consist of「〜から成る」。argument を「口論」: −2 |
| c. nothing but an enormous number of checked cases and a final verdict | 5 | nothing but A and B「A と B だけ」(but は「〜以外の」)。A と B の 2 つが nothing but の範囲。「何もないが…」と取る: 0 点。verdict「判定・評決」(「判決」は −1) |
| d. with no line of reasoning that a person could hold in mind from beginning to end | 4 | with no ~「~がまったくない状態で」。that は line of reasoning を先行詞とする関係詞(hold の目的語)。hold in mind「頭に保つ・覚えておく」。line を「線」: −1 |

### (2) 15 点

| 採点単位 | 配点 | 満点の条件 / 主な減点 |
|---|---|---|
| a. Such programs do provide | 4 | 強調の do「確かに/実際に〜する」。強調の訳出なし: −2 |
| b. it must be admitted | 3 | 挿入「認めなければならないが」。主節と取り違えて文が崩れる: 0 点 |
| c. a kind of certainty that no human referee, however careful, can match | 5 | that は certainty を先行詞とする関係詞。however careful は挿入の譲歩(= however careful he or she may be)。match は多義語「〜に匹敵する・及ぶ」。match を「合わせる・試合」: −2。no の否定が全体にかかる(「どんな査読者も及ばない」)ことが出ていない: −2 |
| d. but certainty is not the same thing as insight | 3 | the same A as B「B と同じ A」。insight「洞察・(なぜかの)理解」 |

### (3) 20 点

| 要素 | 配点 | 内容 |
|---|---|---|
| A | 5 | 従来の証明は、定理が真だと確信させると同時に、なぜ真かを理解させるものだった(窓の比喩) |
| B | 5 | 四色定理(1976)や球の詰め方の問題(1998)では、コンピュータが人間に追えない量の確認・計算をして、真であることは確かめられても理解は伴わなかった |
| C | 5 | 証明支援ソフトは隙のない確実性を与えるが、洞察(なぜ成り立つか)は与えない |
| D | 5 | 確実性と理解という、証明が一緒に果たしてきた 2 つの目的が分かれ始め、「知る」とは何かの意味が変わる |

- 「コンピュータは間違えるから信用できない」など本文と逆の内容: その要素 0 点、さらに −2。
- 事例(B)を挙げずに抽象論だけ: B 0 点。
- 解答欄(目安 200 字)を大きく超える(260 字以上): −2。

## 解説

### 本文の要旨

| 段落 | 要旨 |
|---|---|
| 1 | 通説: 証明は読者を一歩ずつ導き、真だと確信させるだけでなく、なぜ真かを分からせる(窓の比喩) |
| 2 | 具体例 1: 1976 年の四色定理の証明。約 1500 の配置をコンピュータが 1200 時間かけて確認。人が追える筋道がない。真だとは認められたが、理解されたかは別 |
| 3 | 具体例 2: 球を最も効率よく積む問題。1998 年の証明は 300 ページ、12 人の査読者が 4 年かけても完全には確信できず。著者らは証明支援ソフト(論理の基本規則から一歩ずつ確かめるプログラム)で 11 年かけて検証、2014 年に完了 |
| 4 | 転換: 証明支援ソフトは人間に及ばない確実性を与えるが、確実性は洞察ではない |
| 5 | 反論と再反論: 人間の長い証明も少数の専門家が確かめ、他は信頼しているだけ/専門家なら説明できるが、プログラムは説明しない |
| 6 | 結論: 確実性と理解が分かれ始めた。機械が確認を引き受けるなら、人は説明の探求に力を注げる。変わるのは「知っていること」でなく「知るとは何か」 |

### 下線部の構文図

(1)
```
[S What troubled many readers] [V was] [C that S' the computer's part of the argument V' consisted of
        nothing but [A an enormous number of checked cases] and [B a final verdict],
        └ nothing but A and B「A と B だけ」
    (with no line of reasoning [that a person could hold in mind from beginning to end])]
       └ with + 名詞(付帯)      └ 関係詞 that(hold の目的語)
```
この下線部の採点ポイント: ① nothing but A and B の範囲 ② what 節と that 節 ③ with no ~ と関係詞。

(2)
```
[S Such programs] [V do provide], (it must be admitted), [O a kind of certainty [that no human referee, (however careful), can match]],
                     └ 強調の do     └ 挿入                                  └ 関係詞 that(match の目的語)  └ 挿入の譲歩
but [S certainty] [V is not] [C the same thing as insight]
```
この下線部の採点ポイント: ① 強調の do ② 2 つの挿入 ③ match の語義と no の否定。

(3) 説明問題の骨組み

| 証明の 2 つの目的 | 人間の従来の証明 | コンピュータを使った証明 |
|---|---|---|
| 確実性(真だと確信する) | ○(ただし少数の専門家の確認に頼る) | ◎(隙がない) |
| 理解(なぜ真かが分かる) | ○ | ×(追える筋道がない) |

### 本文の重要語彙リスト

| 語 | 品詞 | 本文での意味 | 推測の手がかり | 重要度 |
|---|---|---|---|---|
| rest on | 句 | 〜に基づく | 多義語: rest「休む」→ rest on an idea「考えに拠って立つ」 | ★★★ |
| statement | 名 | (数学の)命題 | statements already accepted → a new one(証明の出発点と結論) | ★★ |
| shake | 動 | (考えを)揺るがす | That picture was shaken(前段落の証明観が揺らいだ) | ★★ |
| theorem | 名 | 定理 | the four color theorem, the claim that …(同格で中身を説明) | ★★★ |
| finite | 形 | 有限の | 対比: large but finite(大きいが限りがある) | ★★ |
| verdict | 名 | 判定 | 基本「評決」→ 確認の最後に出る答え | ★★ |
| unfold | 動 | (話が)展開する | 基本「広げる」→ a similar story unfolded | ★★ |
| efficient | 形 | 効率のよい | the most efficient way to stack spheres | ★★★ |
| stack | 動 | 積み重ねる | 球をどう「積む」か | ★★ |
| sphere | 名 | 球 | 形の語。stack(積む)の目的語 | ★★ |
| pose | 動 | (問題を)出す | 多義語: 「ポーズ」→ a problem … posed in the early seventeenth century | ★★★ |
| referee | 名 | (論文の)査読者 | 基本「審判」→ 証明を何年もかけて確かめる人 | ★★ |
| collaborator | 名 | 共同研究者 | co-(共に)+ labor(働く) | ★★ |
| proof assistant | 名 | 証明支援ソフト | 定義: a computer program that accepts a step only if it follows from the basic rules of logic … | ★ |
| persuasively | 副 | 説得力をもって | persuade + -ive + -ly | ★★ |
| match | 動 | 〜に匹敵する | 多義語: 基本「試合・合う」→ no human referee … can match「どんな人も及ばない」 | ★★★ |
| insight | 名 | 洞察、(本質の)理解 | 対比: certainty is not the same thing as insight / why the result holds | ★★★ |
| hold | 動 | (結果が)成り立つ | 多義語: 基本「持つ」→ why the result holds「なぜその結果が成り立つか」 | ★★★ |
| take on trust | 句 | 信用して受け入れる | 対比: checked by a handful of specialists ↔ everyone else | ★★ |
| explicit | 形 | はっきりした、明示的な | makes explicit a division of labor that already existed(隠れていたものを表に出す) | ★★★ |
| division of labor | 句 | 分業 | 専門家が確認し、他は信頼する関係 | ★★ |
| differ in kind | 句 | 種類が違う(程度でなく質が違う) | in degree(程度)と対になる表現 | ★★ |
| in principle | 句 | 原理的には | could, in principle, explain(実際にするかは別) | ★★★ |

### 推測の練習(意味を見る前に予想する)

1. **proof assistant**: assistant「助手」から「証明の助手」と見当をつけ、直後のコンマ以下(a computer program that accepts a step only if …)で確かめる。同格のコンマの後ろは定義であることが多い。
2. **finite**: large but finite の but に注目。「大きい」と逆向きで、しかも 1500 という数が続く。→「限りがある(有限の)」。infinite(無限の)を知っていれば in- を外す。
3. **hold**: why the result holds は「結果が持つ」では意味が通らない。直前の guaranteed to contain no gaps と対比され、「なぜその結果が正しい(成り立つ)のか」。数学・論理の文脈の hold =「成り立つ」。

## 出典・検証

本文は作成者のオリジナル。人物名・発言は出していない(研究者の性別に触れる代名詞も使っていない)。本文中の事実と典拠:

- 四色定理: 1976 年に完全な解決。約 1500 の配置からなる不可避集合を作り、1200 時間のコンピュータ時間を使った。初めは懸念もあったが、独立の検証で定理の証明が認められた(St Andrews 大学 MacTutor)。https://mathshistory.st-andrews.ac.uk/HistTopics/The_four_colour_theorem/
- ケプラー予想(本文では「球を最も効率よく積む方法」): 1998 年の証明は計 300 ページで、12 人の査読者が 4 年かけて検証。著者は 99% の確実性では満足せず、HOL Light と Isabelle による形式的証明(Flyspeck)を 11 年かけて完成、2014 年 8 月に発表(phys.org, 2014)。https://m.phys.org/news/2014-08-team-formal-computer-verified-proof-kepler.html 。本文「almost, but not entirely, certain」「eleven years … completed in 2014」はこれに合わせた。
- 「17 世紀初めに提起された」(ケプラーの 1611 年の著作)は一般に知られた年代として書いた(今回は典拠を開いて確認していない・未検証)。
- 「重要な定理が数十の先行論文に依存する」は一般的な記述(特定の定理の数値ではない)。

textstats.py の出力:

```
語数 713 / 文数 28 / 平均 25.5 語/文 / 最長 55 語 / 35 語以上の文 7
段落数 6
語彙の帯: A (>=5.0) 77.4% / B (4.0-5.0) 18.7% / C1 (3.5-4.0) 2.4% / C1-C2 (3.0-3.5) 1.4% / C2/専門 (<3.0) 0.1%
Zipf < 3.5 の異なり語 6: unsatisfied(3.0), mathematician(3.2), collaborators(3.3), seventeenth(3.4), persuasive(3.4), unfold(3.5)
下線部1: 42 語 / 下線部2: 29 語 / 下線部3: 21 語
```

blueprint 2.2 との照合: 語数 713(割り当て 720、I の目安 600〜730)、段落 6、平均文長 25.5、35 語以上の文 7(目安をやや超える)。Zipf < 3.5 の異なり語は目安を下回るが、theorem・finite・verdict・referee・insight など C1 帯の学術語と、多義語(rest on, pose, match, hold)で負荷をかけた。解答(3) 186 字。
