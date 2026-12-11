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
- `kyoto-english/` 京都大学 英語
  - `analysis/CODEBOOK.md` 分析の物差し(語彙レベル V0〜V3、和文和訳の必要度 J0〜J2 など)
  - `analysis/years/YYYY.md` 年度別の分析(2004〜2026)
  - `analysis/data/YYYY.json` 同、集計用データ
  - `analysis/trend.md` 横断分析の結論
  - `analysis/official-intent.md` 京大公式「出題意図」の要点
  - `analysis/scoring-research.md` 採点方法の調査(根拠の強さ別)
  - `analysis/style.md` 読解英文の文体(過去問 2004〜2023 の実測値と特徴。自作英文の照合用)
  - `sakumon/blueprint.md` 作問設計図
  - `sakumon/saiten.md` 採点基準(自己採点・添削用、厳格版)
  - `sakumon/problems/` 作った問題(1 題 1 ファイル)
  - `sakumon/build-pdf.mjs` 問題から PDF を作る(`pdf/NNセット/問題/`、`pdf/NNセット/回答/`)
  - `tango/` 分析データから作った単語帳(`tango.md`、`京大英語_単語帳.pdf`、`anki.tsv`。`build.py` で再生成)
- `docs/` 単語帳アプリ(GitHub Pages 用の静的サイト。学習・テスト・一覧、デッキごとの出題キャラクター)
  - `data.json` は `kyoto-english/tango/build.py` が生成する(既出=過去問分析、未出=`tango/extra/*.json` の自作予想)
  - 公開するには Settings → Pages で、このブランチの `/docs` を Source に指定する

## 方針

- 過去問の PDF・問題文そのものは著作物なのでリポジトリに入れない。分析は要旨と構造だけを書く。
- 科目を増やすときは `大学-科目/` を同じ構成で追加する。
