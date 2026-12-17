# 年度別データ(data/YYYY.json)と年度別 Markdown(years/YYYY.md)を同じ元データから生成する。
# 使い方: python3 build_years.py   (このファイルの親の親 = analysis/ に出力)
# 物差しは ../CODEBOOK.md。過去問の本文・問題文は写さず、要旨と構造だけを書く。
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ANA = os.path.dirname(HERE)

# ---------------------------------------------------------------- 出典
KU = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/"
R08_P = KU + "admissionsundergradpast_eqR08_eqdocumentsR08_5M05-8947b3a61478121834c4ac70a00c229c.pdf"
R08_I = KU + "admissionsundergradpast_eqR08_eqdocumentsR08_5_M05-ec2f8a6a4cd11ac01de30b2807d0f039.pdf"
R07_P = KU + "admissionsundergradpast_eqR07_eqdocumentsR07_5M05-d8d36bac3e06b6861f3cd42491e2846c.pdf"
R07_I = KU + "admissionsundergradpast_eqR07_eqdocumentsR07_5M05-fc31cc2bb68a563cf77d85e6e34c6291.pdf"
R06_I = "https://kyoto-u.ac.jp/sites/default/files/inline-files/12admissionsundergradpast_eqR06_eqdocumentsR06_5M12k-ce08f11c7651d3e84bd5e9088ab8f4e7.pdf"
R05_I = KU + "12admissionsundergradpast_eqR05_eqdocumentsR05_5M12k-8f62078478c82f4cc97167c3a0647884.pdf"
PAGE_R8 = "https://www.kyoto-u.ac.jp/ja/admissions/undergrad/past-eq/r8-eq"
PAGE_R7 = "https://www.kyoto-u.ac.jp/ja/admissions/undergrad/past-eq/r7-eq"

ZK = "https://www.zkai.co.jp/kyodai-exam/bunseki/"
KAWAI26 = "https://kaisoku.kawai-juku.ac.jp/nyushi/honshi/26/k01-11c.pdf"
YOZEMI26 = "https://sokuho.yozemi.ac.jp/sokuho/k_mondaitokaitou/2/pdf/kyoto_zenki_english_gaihyou.pdf"
KEIRIN26 = "https://www.shinko-keirin.co.jp/keirinkan/kou/kou_wp/wp-content/uploads/2026/04/2026大学入試分析_英語.pdf"
KEIRIN25 = "https://www.shinko-keirin.co.jp/keirinkan/kou/kou_wp/wp-content/uploads/2025/05/2025大学入試分析_英語.pdf"
NAGOYA26 = "https://nagoya-eigotokkun.com/kyodai2026/"

MIN_NOTE = "120分(河合塾・代ゼミの 2026 年度分析に明記。公式の問題冊子の表紙には時間の記載がない)"


def Q(q, type, focus=None, limit=None, basis="公式出題意図", note=""):
    return dict(q=q, type=type, focus=focus or [], limit=limit, basis=basis, note=note)


def R(no, kind, points, **kw):
    base = dict(no=no, kind=kind, points=points, points_basis="", field=None, sub_field="", theme="",
                text_source=None, words=None, words_source="", questions=[], difficulty=None,
                difficulty_source="", jp_chars=None, jp_sentences=None, jp_features=[],
                prompt_lang=None, word_limit=None, conditions=[], official_intent="", memo="", note="")
    base.update(kw)
    return base


YEARS = {}

# ================================================================ 2026(令和8)
YEARS[2026] = dict(
  year=2026, reiwa=8, source_basis="公式問題PDF(III・IV)+公式出題意図+予備校分析(I・II の語数・出典)",
  sources=dict(problems=R08_P, intent=R08_I, page=PAGE_R8,
               secondary=[ZK + "eigo/", KAWAI26, YOZEMI26, KEIRIN26, NAGOYA26]),
  exam_format=dict(num_problems=4, minutes=120, minutes_note=MIN_NOTE, points_total=150,
                   points=[50, 50, 25, 25],
                   points_note="150点満点と III・IV の各 25 点は問題冊子に印刷。I・II は冊子が非公開で、残り 100 点を 50・50 とするのは受験界の通説(未確認)",
                   booklet="表紙のほかに 7 ページ。III は p.6、IV は p.7(I・II は p.1〜5)"),
  problems=[
    R("I", "長文読解", 50, points_basis="推定", field="科学", sub_field="生物学・科学史",
      theme="大気中を浮遊・移動する生物を扱う研究分野(大気生物学)が、いったん停滞したのち近年あらためて伸びてきた経緯を論じた論説",
      text_source="Carl Zimmer, Air-Borne (2025)(河合塾の分析による)",
      words=728, words_source="代ゼミ 728 語 / 河合塾 715 語 / Z会 約730 語",
      questions=[
        Q("(1)", "下線部和訳", ["強調の did indeed", "For one thing の意味", "比較級", "to 不定詞を含む文の構造"]),
        Q("(2)", "下線部和訳", ["2 種類の that の区別", "nothing but A and B"]),
        Q("(3)", "内容説明(要約)", ["関連箇所の整理", "具体的な情報を踏まえた要約"], note="字数指定なし。解答欄に余裕(河合塾)"),
      ],
      difficulty="標準", difficulty_source="河合塾・代ゼミ・Z会は標準、名古屋英語特訓はやや易。啓林館は『なじみのない分野で戸惑った受験生が多い』",
      official_intent="強調の did indeed と For one thing の意味、比較級・to 不定詞を含む文の構造理解、2種類の that の区別と nothing but A and B の構文理解、関連箇所を整理し具体情報を踏まえて要約する力",
      memo="未知の学問分野名(造語に近い専門語)を本文の定義・言い換えから理解させる型。構文は標準的でも『分野の見慣れなさ』で負荷をかける"),
    R("II", "長文読解", 50, points_basis="推定", field="人文", sub_field="歴史・情報の保存",
      theme="古代メソポタミアの碑文がどのように保存されてきたかという歴史から、現代文明の記録を残す方法への教訓を引き出す論説",
      text_source="Selena Wisnom, The Library of Ancient Wisdom (2025)(河合塾の分析による)",
      words=579, words_source="代ゼミ・河合塾 579 語 / Z会 約580 語",
      questions=[
        Q("(1)", "下線部和訳", ["if only", "Just as ~, so ~ の構文"]),
        Q("(2)", "内容説明(要約)", ["to do so の指す内容", "『現代的な考え方の誤り』が指す内容の把握と要約"], note="解答欄は罫線 13 行(河合塾)"),
        Q("(3)", "下線部和訳(指示内容を補う)", ["returning to them の指示内容", "have come full circle", "matter の語義"], note="啓林館は『語句の内容を補いながら和訳する問題』と分類"),
      ],
      difficulty="標準", difficulty_source="河合塾・代ゼミ・Z会",
      official_intent="if only や Just as ~, so ~ を含む文の構造理解、指示内容と慣用表現(have come full circle)と多義語 matter の理解、to do so や誤謬の内容を把握して要約する力",
      memo="歴史の具体例 → 現代への一般化、という二層構造。最後の和訳で指示語を補わせ、本文の論旨(一周して元に戻る)を理解しているかを見る",
      note="河合塾の速報 PDF の設問分類は公式出題意図と順序が食い違う箇所がある。本ファイルは公式出題意図に従った"),
    R("III", "和文英訳", 25, points_basis="問題冊子に記載", theme="進む道を決めるときの事前の検討と、実際に経験してみることの必要性",
      jp_chars=180, jp_sentences=4,
      jp_features=["『〜したいものだ』(願望の文末)", "『実りをもたらす』(比喩)", "『〜するほかない』", "『避けがたい試練』", "『岐路に立つ』", "『腹をくくる』(慣用句)"],
      questions=[Q("全文", "和文英訳(下線なし・全文)", ["文意の正確さ", "自然な英語表現・語彙選択"])],
      difficulty="標準", difficulty_source="河合塾(2025 年度と同様に処理しやすい)・代ゼミ・Z会",
      official_intent="平易な日本語の小文を、意味を正確に、自然な英語表現と適切な語彙で英訳する",
      memo="慣用句・比喩(腹をくくる、実り)を『覚悟を決める=accept / be ready』『よい結果=good results』に言い換える型。主語の補い(we / you)が要る",
      note="字数は問題冊子の画面から作成者が目算(約 4.8 行 × 37 字)。本文は写していない"),
    R("IV", "自由英作文", 25, points_basis="問題冊子に記載", theme="世界をより住みやすい場所にするためにできることを 1 つ説明する",
      prompt_lang="英語(指示文が英語、語数条件・数え方は日本語)", word_limit="80〜100 語",
      conditions=["1 段落(a paragraph)で書く", "主張を要約する文で始め、支える論点を続け、最後の 1 文で締める", "解答欄の下線 1 つに 1 語。記号は直前の語に含める。短縮形は 1 語"],
      questions=[Q("全文", "自由英作文(意見説明・1 段落)", ["導入・展開・結論の流れ", "適切な語句", "正しい文法"])],
      difficulty="標準", difficulty_source="河合塾・代ゼミ・Z会",
      official_intent="指定条件のもとで、導入・展開・結論の流れに沿った論理的な英文を、適切な語句と正しい文法で書く",
      memo="テーマが漠然としている(啓林館)ので、具体的な 1 案に絞って理由と例を 2 つ書く型。解答用紙は 1 行 4 語・20 語ごとに印(河合塾)",
      note="啓林館の 2026 分析は『語数指定は明記されていない』とするが、公式の問題冊子に 80〜100 語の指定がある(作成者が冊子の画面で確認)"),
  ],
  overall_note="2025 年度と同じ 4 題構成(読解 2・和文英訳・自由英作文)。I・II とも和訳 2+説明 1 で、説明は 2 題とも『要約』型。I の本文が前年より約 170 語長い(550→728 語、代ゼミ)。IV は指示文が英語になった(代ゼミ・河合塾)。全体に標準〜やや易の評価。",
)

# ================================================================ 2025(令和7)
YEARS[2025] = dict(
  year=2025, reiwa=7, source_basis="公式問題PDF(III・IV)+公式出題意図+予備校分析",
  sources=dict(problems=R07_P, intent=R07_I, page=PAGE_R7,
               secondary=[ZK + "eigo-2025/", KEIRIN25, YOZEMI26]),
  exam_format=dict(num_problems=4, minutes=120, minutes_note=MIN_NOTE, points_total=150,
                   points=[50, 50, 25, 25],
                   points_note="150点満点と III・IV の各 25 点は問題冊子に印刷。I・II の 50・50 は通説(未確認)",
                   booklet="表紙のほかに 6 ページ。III は p.5、IV は p.6"),
  problems=[
    R("I", "長文読解", 50, points_basis="推定", field="人文", sub_field="言語",
      theme="少数言語が急速に失われている現状を踏まえ、言語の多様性を保つことの意味を多面的に論じた論説",
      words=550, words_source="代ゼミ 550 語(2026 年度分析の前年欄) / Z会 約550 語",
      questions=[
        Q("(1)", "下線部和訳", ["無生物主語の構文", "however の用法"]),
        Q("(2)", "下線部和訳", ["数量表現の訳し分け", "多義語の文脈に合う語義"]),
        Q("(3)", "下線部和訳", ["関係代名詞節の先行詞", "代名詞 it の指示内容"]),
      ],
      difficulty="やや易", difficulty_source="Z会",
      official_intent="無生物主語と however、数量表現と多義語、関係詞の先行詞と it の指示内容を正しく捉えて訳す",
      memo="和訳 3 題だけの定番型。構文より『多義語の語義選択』『数量表現』など語の運用で差をつける"),
    R("II", "長文読解", 50, points_basis="推定", field="科学", sub_field="宇宙論・科学論",
      theme="ビッグバンをめぐる議論を、現在の観測技術・科学の状況を踏まえて論じた論説",
      words=589, words_source="代ゼミ 589 語 / Z会 約590 語",
      questions=[
        Q("(1)", "内容説明(指示対象)", ["指示対象の特定", "限られた字数で要点をまとめる"], limit="字数制限あり(字数は資料で未確認)"),
        Q("(2)", "下線部和訳", ["関係代名詞節", "等位接続詞 or の解釈"]),
        Q("(3)", "下線部和訳", ["not so much ~ but … の構造", "that 節の内容", "長い文を取りこぼさない"]),
      ],
      difficulty="標準", difficulty_source="Z会",
      official_intent="指示対象を特定し字数内でまとめる力、関係詞節と or、not so much ~ but … と長い that 節を取りこぼさず訳す力",
      memo="内容説明は 2022 年度以来 3 年ぶり(Z会・啓林館)。科学の論説で、比較構文の変形(not so much ~ but …)を訳させる"),
    R("III", "和文英訳", 25, points_basis="問題冊子に記載", theme="人の心と顔の表情の関係(表情が心を映すとは限らず、表情を変えることが心を動かす可能性もある)",
      jp_chars=175, jp_sentences=4,
      jp_features=["『一般的なイメージ以上に込み入っている』(比較+抽象語)", "『心を映す鏡』(比喩)", "『ポーカーフェイス』(外来語の慣用表現)", "『〜とは限らない』(部分否定)", "『〜と示唆する研究もある』", "『口角を少し上げる』『前向きな気持ち』"],
      questions=[Q("全文", "和文英訳(下線なし・全文)", ["文意の正確さ", "自然な英語表現・適切な語彙"])],
      difficulty="標準", difficulty_source="Z会(例年どおり)・啓林館(処理しやすい)",
      official_intent="平易な日本語の小文を、文意を正確に、自然な英語表現と適切な語彙で英訳する",
      memo="比喩(鏡)・身体表現(口角)を平易な英語に開く型。『口角を上げる』→ smile a little で十分",
      note="字数は問題冊子の画面から作成者が目算。本文は写していない"),
    R("IV", "自由英作文", 25, points_basis="問題冊子に記載", theme="人工知能の普及で人間の想像力は豊かになるか乏しくなるか、どちらかの主張を選んで論証する",
      prompt_lang="日本語", word_limit="80〜100 語",
      conditions=["選んだ主張を示す文、理由や例で妥当性を論証する文、全体を総括する文を必ず含める", "解答欄の下線 1 つに 1 語(数え方の規定は 2026 年度と同じ)"],
      questions=[Q("全文", "自由英作文(二択の意見論証)", ["導入・展開・結論の流れ", "適切な語句", "文法的に正しい英語"])],
      difficulty="標準", difficulty_source="Z会",
      official_intent="指定条件のもとで、導入・展開・結論の流れに沿って論理的な議論を展開する",
      memo="二択から 1 つ選び、主張→理由・例→総括の 3 部で書く型。段落構成の指示が付いたのは 2025 年度が初(啓林館)"),
  ],
  overall_note="2024 年度の 3 題構成から、長文 2・和文英訳・自由英作文の 4 題構成に戻った(Z会)。読解の語数は約 80 語減、全体はやや易化(Z会)。下線部和訳 5 題+指示内容の説明 1 題。IV に段落構成(主張・論証・総括)の条件が付いた。",
)

# ================================================================ 2024(令和6)
YEARS[2024] = dict(
  year=2024, reiwa=6, source_basis="公式出題意図(I〜III)+予備校分析。問題 PDF は公式サイトに見当たらず。出題意図 PDF は 2026-12-15 にブラウザで開くと 404 で、WebFetch の保存コピー(取得日不明)で読んだ",
  sources=dict(problems=None, intent=R06_I, page=None, secondary=[ZK + "eigo-2024/"]),
  exam_format=dict(num_problems=3, minutes=120, minutes_note="120分(通説。2024 年度の資料では未確認)", points_total=150,
                   points=None,
                   points_note="大問 3 題(公式出題意図が I〜III のみ、Z会も 3 題として分析)。大問ごとの配点は資料で確認できない",
                   booklet=None),
  problems=[
    R("I", "長文読解", None, points_basis="不明", field="人文", sub_field="言語・概念史",
      theme="creativity という語が使われ始めた歴史と、その語に特有のニュアンスを論じた論説",
      words=690, words_source="Z会 約690 語",
      questions=[
        Q("(1)", "下線部和訳", ["最初に書き言葉に現れた例(occurrence)の訳出", "making it an infant as far as words go(語としては幼い)", "goes back a bit further", "修飾関係(dealing explicitly with …)の把握"]),
        Q("(2)", "空所補充", ["語のニュアンスという主題と第 2〜3 段落の流れの理解"], note="2019 年度以来の空所補充(Z会)。形式の詳細は未確認"),
        Q("(3)", "下線部和訳", ["constellation の自然な訳出", "appeal の自然な訳出"]),
      ],
      difficulty="標準", difficulty_source="Z会",
      official_intent="語の歴史に関する比喩的表現・修飾関係の把握、主題と段落の流れの理解、比喩的に使われた語(constellation, appeal)の自然な訳出",
      memo="比喩的に使われた語(星座→『組み合わせ・まとまり』)を文脈に合う日本語に置き換えさせる型"),
    R("II", "長文読解", None, points_basis="不明", field="社会", sub_field="経済・マーケティング",
      theme="マーケティングで人々を分類する方法(セグメンテーション)と、その使い方の注意点",
      words=530, words_source="Z会 約530 語",
      questions=[
        Q("(1)", "下線部和訳", ["to pursue を含む文構造", "that の働き", "第 1 段落の流れ"]),
        Q("(2)", "下線部和訳", ["関係代名詞を含む構造", "help を含む構造"]),
        Q("(3)", "英語で説明(80〜100 語)", ["本文の主旨に沿った具体例を自分で考える", "論理的に展開する表現力"], limit="80〜100 語(Z会)", note="下線部の理由を本文にない具体例を挙げて英語で説明(Z会)"),
        Q("(4)", "下線部和訳", ["第 3 段落の流れ", "口語表現", "難しい単語"]),
      ],
      difficulty=None, difficulty_source="",
      official_intent="文構造と that・help の働きの把握、主旨に沿った例を独自に考えて論理的に展開する力、口語表現と難語の訳出",
      memo="読解の中に自由英作文を組み込む型(2019 年度 II(4) と同系統)。本文の主張を自分の例で言い換える"),
    R("III", "和文英訳", None, points_basis="不明", theme="学ぶということ",
      jp_features=["1 文が例年より長い(Z会)"],
      questions=[Q("全文", "和文英訳", ["標準的な構文・語彙", "適切な主語と時制", "文意を反映した自然な英語"])],
      difficulty="標準", difficulty_source="Z会(例年どおり)",
      official_intent="標準的な構文・語彙・語句と、適切な主語・時制を用いて、文意を的確に反映した自然な英語にする",
      memo="長い 1 文を英語では 2 文に切る判断と、主語(we / people)・時制の一貫性が採点の中心"),
  ],
  overall_note="大問 3 題(独立した自由英作文の大問なし)。自由英作文は II(3) に『本文にない具体例を挙げて英語で説明(80〜100 語)』として組み込まれた(Z会)。I に空所補充(2019 年度以来)。分量やや減、難易度標準(Z会)。",
)

# ================================================================ 2023(令和5)
YEARS[2023] = dict(
  year=2023, reiwa=5, source_basis="公式出題意図+予備校分析。問題 PDF は公式サイトに見当たらず。出題意図 PDF は一覧ページから外れており、WebFetch の保存コピー(取得日不明)で読んだ",
  sources=dict(problems=None, intent=R05_I, page=None, secondary=[ZK + "eigo-2023/", KEIRIN25]),
  exam_format=dict(num_problems=4, minutes=120, minutes_note="120分(通説)", points_total=150,
                   points=[50, 50, 25, 25], points_note="通説(未確認)", booklet=None),
  problems=[
    R("I", "長文読解", 50, points_basis="推定", field="社会", sub_field="情報社会",
      theme="情報があふれるインターネット時代に、思考を止めずに情報と向き合い判断するにはどうするか",
      words=590, words_source="Z会 約590 語",
      questions=[
        Q("(1)", "下線部和訳", ["慣用表現の丸暗記でなく文法に基づく読解"]),
        Q("(2)", "下線部和訳", ["一見複雑な文どうしのつながり"]),
        Q("(3)", "下線部和訳", ["文構造の的確な把握"]),
      ],
      difficulty="標準", difficulty_source="Z会",
      official_intent="慣用表現を安易に暗記で処理せず文法から読む力、文と文のつながり、文構造の把握",
      memo="和訳 3 題。『知っている熟語に見えるが文法的には別の読み』を仕込む型"),
    R("II", "長文読解", 50, points_basis="推定", field="科学", sub_field="脳科学・哲学",
      theme="意識とは何かをめぐる議論の現状を一般の知識人向けに解説した論説",
      words=730, words_source="Z会 約730 語",
      questions=[
        Q("(1)", "下線部和訳", ["直訳のきかない口語的表現"]),
        Q("(2)", "下線部和訳", ["対比的な文章構造"]),
        Q("(3)", "下線部和訳", ["繰り返し現れる特徴的な言い回しを文脈に即して訳す"]),
      ],
      difficulty="標準", difficulty_source="Z会",
      official_intent="口語的表現を自然な日本語に、対比構造の把握、特徴的な言い回しを文脈で訳す。前提は基本語の正確な知識と確実な文法",
      memo="抽象度の高い科学哲学。口語・言い回しの『文脈訳』が差になる"),
    R("III", "和文英訳", 25, points_basis="推定", theme="『情けは人のためならず』ということわざ",
      jp_features=["ことわざ(誤用されやすい意味を含む)"],
      questions=[Q("全文", "和文英訳", ["標準的な語彙・文法で自然で簡潔な英語", "日本語特有の言い回し・慣用表現の理解"])],
      difficulty="標準", difficulty_source="Z会",
      official_intent="比較的平易な日本語を、標準的な語彙・文法で自然かつ簡潔に。日本語特有の言い回しや慣用表現の的確な理解",
      memo="ことわざの意味を説明的に英語にする(Kindness to others will come back to you)型"),
    R("IV", "会話文の空所補充(英作文)", 25, points_basis="推定", theme="white lie(罪のない嘘)をめぐる会話",
      prompt_lang="日本語", word_limit="空所 4 か所: 12 語以内・24 語以内・12 語以内・16 語以内",
      questions=[Q("(1)〜(4)", "会話文空所補充", ["空所前後の正確な理解", "場面に応じた応答", "語彙を生かした円滑な会話", "文法的正確さ", "語数制限内で豊かな表現"])],
      difficulty="標準", difficulty_source="Z会(日常的で取り組みやすい)",
      official_intent="空所の前後を理解し、場面に応じた応答を組み立て、語数制限内で文法的に正確な英文を書く",
      memo="会話の流れ(賛成・反論・具体例)を読んで、指定語数以内の 1〜2 文を書く型"),
  ],
  overall_note="I・II とも和訳 3 題だけ(内容説明なし)。読解の語数は前年より各 100 語以上増(Z会)。IV は 2021 年度と同じく語数制限つきの会話文空所補充。",
)

# ================================================================ 2018〜2022(予備校分析のみ)
def zk_only(y):
    return dict(problems=None, intent=None, page=None, secondary=[ZK + f"eigo-{y}/"])

YEARS[2022] = dict(
  year=2022, reiwa=4, source_basis="予備校分析のみ(Z会)。公式の問題・出題意図は見つからず",
  sources=zk_only(2022),
  exam_format=dict(num_problems=4, minutes=120, minutes_note="120分(通説)", points_total=150, points=[50, 50, 25, 25], points_note="通説(未確認)", booklet=None),
  problems=[
    R("I", "長文読解", 50, points_basis="推定", field="科学", sub_field="環境・地球科学", theme="人新世(人類が地球環境に大きな影響を及ぼす時代)",
      words=450, words_source="Z会 約450 語",
      questions=[Q("-", "内容説明", basis="Z会"), Q("-", "下線部和訳", basis="Z会"), Q("-", "下線部和訳", basis="Z会")],
      memo="設問の順番は資料で未確認"),
    R("II", "長文読解", 50, points_basis="推定", field="社会", sub_field="情報社会", theme="インターネット時代の情報と知識",
      words=600, words_source="Z会 約600 語",
      questions=[Q("-", "下線部和訳", basis="Z会"), Q("-", "下線部和訳", basis="Z会"), Q("-", "内容説明(下線部和訳を含む)", basis="Z会")]),
    R("III", "和文英訳", 25, points_basis="推定", theme="旅の楽しみとしての車窓からの眺め", questions=[Q("全文", "和文英訳", basis="Z会")]),
    R("IV", "自由英作文", 25, points_basis="推定", theme="大学での研究で最も重視することを 1 つ挙げ、理由を 2 つ書く",
      word_limit="100 語程度", questions=[Q("全文", "自由英作文(意見陳述)", basis="Z会")], memo="2019 年度以来の意見陳述型(Z会)"),
  ],
  overall_note="分量やや減、難易度標準(Z会)。内容説明が I・II に 1 題ずつ。IV は理由 2 つを求める意見陳述。",
)

YEARS[2021] = dict(
  year=2021, reiwa=3, source_basis="予備校分析のみ(Z会)", sources=zk_only(2021),
  exam_format=dict(num_problems=4, minutes=120, minutes_note="120分(通説)", points_total=150, points=[50, 50, 25, 25], points_note="通説(未確認)", booklet=None),
  problems=[
    R("I", "長文読解", 50, points_basis="推定", field="人文", sub_field="文学", theme="フィクションの効用",
      words=570, words_source="Z会 約570 語",
      questions=[Q("(1)", "下線部和訳", basis="Z会"), Q("(2)", "下線部和訳", basis="Z会"), Q("(3)", "下線部和訳", basis="Z会", note="難しい表現を含む")],
      difficulty="標準", difficulty_source="Z会(標準的な語彙で読みやすい)"),
    R("II", "長文読解", 50, points_basis="推定", field="科学", sub_field="科学史", theme="同時代の批評家の評価から読み解く、ダーウィン『種の起源』が影響力を持った背景",
      words=720, words_source="Z会 約720 語",
      questions=[Q("(1)", "内容説明", basis="Z会"), Q("(2)", "下線部和訳", basis="Z会", note="下線部が長く構造が取りにくい"), Q("(3)", "下線部和訳", basis="Z会", note="同上")],
      difficulty="やや難", difficulty_source="Z会の記述から作成者が判定"),
    R("III", "和文英訳", 25, points_basis="推定", theme="一歩踏み出す勇気の大切さ", jp_features=["日本語独特の言い回し"], questions=[Q("全文", "和文英訳", basis="Z会")]),
    R("IV", "会話文の空所補充(英作文)", 25, points_basis="推定", theme="対話文(テーマは資料に記載なし)",
      word_limit="空所 3 か所、各空所の語数と使う語の一部を指定", questions=[Q("(1)〜(3)", "会話文空所補充", basis="Z会")],
      memo="2018 年度以来の空所補充型。語の指定と空所ごとの語数指定は初(Z会)"),
  ],
  overall_note="分量増加・やや難(Z会)。下線部和訳中心に戻った年(Wikibooks も同旨)。",
)

YEARS[2020] = dict(
  year=2020, reiwa=2, source_basis="予備校分析のみ(Z会)", sources=zk_only(2020),
  exam_format=dict(num_problems=4, minutes=120, minutes_note="120分(通説)", points_total=150, points=[50, 50, 25, 25], points_note="通説(未確認)", booklet=None),
  problems=[
    R("I", "長文読解", 50, points_basis="推定", field="科学", sub_field="動物行動学", theme="動物の認知能力",
      words=560, words_source="Z会 約560 語",
      questions=[Q("(1)", "内容説明", basis="Z会"), Q("(2)", "内容説明", basis="Z会"), Q("(3)", "下線部和訳", basis="Z会", note="構文は前年より容易で、難語の推測が差になった")]),
    R("II", "長文読解", 50, points_basis="推定", field="人文", sub_field="歴史", theme="アメリカ先住民の歴史",
      words=630, words_source="Z会 約630 語",
      questions=[Q("(1)", "内容説明(第 2・第 4 段落に基づく)", basis="Z会"), Q("(2)", "内容説明(下線部の理由)", basis="Z会")],
      memo="和訳なし・説明 2 問だけ"),
    R("III", "和文英訳", 25, points_basis="推定", theme="モノがないからこそ大切にする", questions=[Q("全文", "和文英訳", basis="Z会")]),
    R("IV", "自由英作文", 25, points_basis="推定", theme="奨学金制度への問い合わせ(架空の場面設定)",
      questions=[Q("全文", "自由英作文(問い合わせ型)", basis="Z会")], memo="京大初の問い合わせ型(Z会)。語数は資料に記載なし"),
  ],
  overall_note="説明問題が最も多かった年(I・II で説明 4、和訳 1)。IV は場面設定つきの問い合わせ文。",
)

YEARS[2019] = dict(
  year=2019, reiwa=1, source_basis="予備校分析のみ(Z会)", sources=zk_only(2019),
  exam_format=dict(num_problems=3, minutes=120, minutes_note="120分(通説)", points_total=150, points=None, points_note="大問 3 題。配点は資料で未確認", booklet=None),
  problems=[
    R("I", "長文読解", None, points_basis="不明", field="科学", sub_field="情報技術・哲学", theme="仮想現実",
      words=580, words_source="Z会 約580 語",
      questions=[Q("(1)", "内容説明", basis="Z会"), Q("(2)", "内容説明", basis="Z会"), Q("(3)", "下線部和訳", basis="Z会", note="構造の取りにくい箇所あり"),
                 Q("(4)", "空所補充(与えられた動詞を適切な形にする・4 か所)", basis="Z会")]),
    R("II", "長文読解+自由英作文", None, points_basis="不明", field="人文", sub_field="文化・メディア", theme="写真のデジタル化による変化",
      words=580, words_source="Z会 約580 語",
      questions=[Q("(1)", "下線部和訳", basis="Z会"), Q("(2)", "内容説明", basis="Z会"), Q("(3)", "下線部和訳", basis="Z会"),
                 Q("(4)", "自由英作文(約 100 語、camera phone を使う場合という条件)", basis="Z会")]),
    R("III", "和文英訳", None, points_basis="不明", theme="マイノリティ", jp_features=["日本語特有の言い回しを読み換える高度な和文英訳(Z会)"], questions=[Q("全文", "和文英訳", basis="Z会")]),
  ],
  overall_note="大問 3 題。読解の中に約 100 語の自由英作文を組み込んだ初の年(Z会)。やや難化。",
)

YEARS[2018] = dict(
  year=2018, reiwa=None, source_basis="予備校分析のみ(Z会)", sources=zk_only(2018),
  exam_format=dict(num_problems=4, minutes=120, minutes_note="120分(通説)", points_total=150, points=[50, 50, 25, 25], points_note="通説(未確認)", booklet=None),
  problems=[
    R("I", "長文読解", 50, points_basis="推定", field="社会", sub_field="倫理・国際協力", theme="人を助けるときの姿勢(savior complex)",
      words=540, words_source="Z会 約540 語",
      questions=[Q("(1)", "内容説明(解答欄に収める)", basis="Z会"), Q("(2)", "下線部和訳", basis="Z会"), Q("(3)", "空所補充(選択肢から 5 か所)", basis="Z会")]),
    R("II", "長文読解", 50, points_basis="推定", field="科学", sub_field="宇宙探査", theme="小惑星や彗星の探査",
      words=530, words_source="Z会 約530 語",
      questions=[Q("(1)", "内容説明", basis="Z会", note="解答欄に収める取捨選択が難しい"), Q("(2)", "下線部和訳", basis="Z会"), Q("(3)", "下線部和訳", basis="Z会", note="専門語の訳出が難しい")],
      memo="構文は複雑でないが専門寄りの語の訳出で差がつく(Z会)"),
    R("III", "条件英作文(空所つき和文英訳)", 25, points_basis="推定", theme="和食の味と、文化・育った環境による味覚の違い",
      questions=[Q("全文", "和文中の空所の内容を自分で考え、全文を英訳", basis="Z会")]),
    R("IV", "会話文の空所補充(英作文)", 25, points_basis="推定", theme="レポート提出をめぐる教師と学生のやりとり",
      word_limit="指定なし(空所 4 か所)", questions=[Q("(1)〜(4)", "会話文空所補充", basis="Z会")], memo="目上への丁寧な依頼表現が使える"),
  ],
  overall_note="4 題。I に選択式の空所補充、III は空所の内容を考えさせる条件英作文。",
)


# ---------------------------------------------------------------- 出力
def md_year(d):
    L = [f"# 京大英語 {d['year']}年度" + (f"(令和{d['reiwa']}年度)" if d.get('reiwa') else ""), "", "## 全体", ""]
    s = d["sources"]
    if s.get("problems"):
        L.append(f"- 公式 問題 PDF(III・IV のみ公開): {s['problems']}")
    if s.get("intent"):
        L.append(f"- 公式 出題意図: {s['intent']}")
    if s.get("page"):
        L.append(f"- 公式 一覧ページ: {s['page']}")
    for u in s.get("secondary", []):
        L.append(f"- 予備校等の分析: {u}")
    L.append(f"- 根拠のレベル: {d['source_basis']}")
    f = d["exam_format"]
    pts = "・".join(str(p) for p in f["points"]) if f.get("points") else "不明"
    L.append(f"- 形式: 大問 {f['num_problems']} 題、{f['points_total']} 点満点(素点)、配点 {pts}({f['points_note']})、試験時間 {f['minutes_note']}")
    if f.get("booklet"):
        L.append(f"- 冊子: {f['booklet']}")
    L += ["", d["overall_note"], ""]
    for p in d["problems"]:
        head = f"## 大問{p['no']}({p['kind']}"
        if p.get("field"):
            head += f" / {p['field']}・{p['sub_field']}"
        head += f" / {p['points'] if p['points'] else '?'}点)"
        L += [head, ""]
        L.append(f"- 題材: {p['theme']}")
        if p.get("text_source"):
            L.append(f"- 出典: {p['text_source']}")
        if p.get("words"):
            L.append(f"- 本文語数: 約 {p['words']} 語({p['words_source']})")
        if p.get("jp_chars"):
            L.append(f"- 日本語: 約 {p['jp_chars']} 字・{p['jp_sentences']} 文(目算)")
        if p.get("jp_features"):
            L.append(f"- 日本語の性質(言い換えが要る所): " + "、".join(p["jp_features"]))
        if p.get("prompt_lang"):
            L.append(f"- 指示文の言語: {p['prompt_lang']}")
        if p.get("word_limit"):
            L.append(f"- 語数: {p['word_limit']}")
        for c in p.get("conditions", []):
            L.append(f"- 条件: {c}")
        L.append("- 設問:")
        for q in p["questions"]:
            line = f"  - {q['q']} {q['type']}"
            if q["focus"]:
                line += f" — 見ているもの({q['basis']}): " + "、".join(q["focus"])
            if q.get("limit"):
                line += f" [{q['limit']}]"
            if q.get("note"):
                line += f"(注: {q['note']})"
            L.append(line)
        if p.get("difficulty"):
            L.append(f"- 難易度: {p['difficulty']}({p['difficulty_source']})")
        if p.get("official_intent"):
            L.append(f"- 出題意図(公式の要旨): {p['official_intent']}")
        if p.get("memo"):
            L.append(f"- 作問メモ: {p['memo']}")
        if p.get("note"):
            L.append(f"- 注: {p['note']}")
        L.append("")
    return "\n".join(L)


if __name__ == "__main__":
    for y, d in sorted(YEARS.items()):
        with open(os.path.join(ANA, "data", f"{y}.json"), "w", encoding="utf-8") as fp:
            json.dump(d, fp, ensure_ascii=False, indent=2)
        with open(os.path.join(ANA, "years", f"{y}.md"), "w", encoding="utf-8") as fp:
            fp.write(md_year(d))
    print("wrote", sorted(YEARS))
