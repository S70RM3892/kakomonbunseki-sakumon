# kakomonbunseki-sakumon

過去問を分析し、それをもとに作問するための作業机。

## 構成

- `kyoto-chemistry/` 京都大学 化学
  - `analysis/CODEBOOK.md` 分析の物差し(範囲外度 L0〜L3 など)
  - `analysis/years/YYYY.md` 年度別の分析(2006〜2026、2009 を除く)
  - `analysis/data/YYYY.json` 同、集計用データ
  - `analysis/trend.md` 横断分析の結論
  - `analysis/official-intent.md` 京大公式「出題意図」の要点
  - `sakumon/blueprint.md` 作問設計図
  - `sakumon/problems/` 作った問題(1 題 1 ファイル)
  - `sakumon/pdf/NNセット/問題/`、`sakumon/pdf/NNセット/回答/` 大問ごとの PDF(`node build-pdf.mjs` で生成)
- `kyoto-math/` 京都大学 数学(理系)
- `kyoto-physics/` 京都大学 物理
- `kyoto-english/` 京都大学 英語
- `kyoto-kokugo/` 京都大学 国語(理系。現代文 2・古文 1)
  - どれも化学と同じく `analysis/`(CODEBOOK・年度別の分析・trend・official-intent)と `sakumon/`(blueprint・problems)を持つ。分析は京大公式サイトで公開中の年度(おおむね 2023〜2026)が中心。

## 作問の状況

| 科目 | セット | ファイル |
|---|---|---|
| 化学 | 01〜11 | `kyoto-chemistry/sakumon/problems/` |
| 数学 | 01〜10(各 6 題) | `kyoto-math/sakumon/problems/` |
| 物理 | 01〜10(各 3 題) | `kyoto-physics/sakumon/problems/` |
| 英語 | 01〜10(各 3〜4 題) | `kyoto-english/sakumon/problems/` |
| 国語 | 01〜10(各 3 題) | `kyoto-kokugo/sakumon/problems/` |

各題に満点と採点基準を付けてある。各ファイルの「出典・検証」に、典拠を確かめられなかった点を「未検証」「要確認」として書いてある。セット 02 以降の PDF はまだ作っていない。

## 方針

- 過去問の PDF・問題文そのものは著作物なのでリポジトリに入れない。分析は要旨と構造だけを書く。
- 科目を増やすときは `大学-科目/` を同じ構成で追加する。
