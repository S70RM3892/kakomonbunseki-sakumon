# 年度別データ(data/YYYY.json)と年度別 Markdown(years/YYYY.md)を同じ元データから生成する。
# 使い方: python3 build_years.py   (このファイルの親の親 = analysis/ に出力)
# 本文・設問文は写さない。要旨と構造だけ。
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ANA = os.path.dirname(HERE)

U = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/"
R08_P = U + "admissionsundergradpast_eqR08_eqdocumentsR08_1M02-3f1769f63ab743fd3abca992aa3c66f8.pdf"
R08_I = U + "admissionsundergradpast_eqR08_eqdocumentsR08_1_M02-9bd470db368d73c4a7125d00d7f22ef0.pdf"
R07_P = U + "admissionsundergradpast_eqR07_eqdocumentsR07_1M02-014a5ec6260390419b8db9eef789e7b8.pdf"
R07_I = U + "admissionsundergradpast_eqR07_eqdocumentsR07_1M02-abbb253d55c81f849b054e0e39f4e2fd.pdf"
R06_I = "https://kyoto-u.ac.jp/sites/default/files/inline-files/02admissionsundergradpast_eqR06_eqdocumentsR06_1M02k-b8721ab56941be2b11176291a4b54252.pdf"
R05_I = U + "02admissionsundergradpast_eqR05_eqdocumentsR05_1M02k-50336156d76837367409b9f5dba3c29d.pdf"

KW26 = "https://kaisoku.kawai-juku.ac.jp/nyushi/honshi/26/k01-31c.pdf"
KW25 = "https://www.kawai-juku.ac.jp/nyushi/honshi/25/k01-32c.pdf"
KW24 = "https://www.kawai-juku.ac.jp/nyushi/honshi/24/k01-32c.pdf"
KW23 = "https://www.kawai-juku.ac.jp/nyushi/honshi/23/k01-32c.pdf"
Z26 = "https://www.zkai.co.jp/kyodai-exam/bunseki/rikeikokugo/"
Z24 = "https://www.zkai.co.jp/kyodai-exam/bunseki/rikeikokugo-2024/"
Z23 = "https://www.zkai.co.jp/kyodai-exam/bunseki/rikeikokugo-2023/"
KEINET = "https://www.keinet.ne.jp/learning/univ/1280.html"


def Q(no, q_type, prompt_form, lines, difficulty, intent, condition="", memo="", lines_basis="河合塾"):
    return dict(no=no, q_type=q_type, prompt_form=prompt_form, condition=condition,
                lines=lines, chars_est=(lines * 25 if lines else None), lines_basis=lines_basis,
                difficulty=difficulty, intent=intent, memo=memo)


def D(**kw):
    base = dict(common_with_bunkei=False, points=None, genre_note="", text_chars=None,
                text_chars_basis=None, waka="なし", kanbun="なし", memo="", note="")
    base.update(kw)
    return base


YEARS = {}

# ---------------------------------------------------------------- 2026
YEARS[2026] = dict(
  year=2026, reiwa=8,
  sources=dict(problems=R08_P, intent=R08_I, prep=[KW26, Z26, KEINET]),
  exam_format=dict(num_daimon=3, minutes=90, minutes_basis="河合塾(問題冊子の表紙に時間の記載なし)",
                   points_total=100, points=[40, 30, 30], points_basis="公式問題PDF(表紙「100点満点」、各大問冒頭の配点)",
                   total_lines=33),
  daimon=[
    D(no=1, kind="現代文", common_with_bunkei=True, points=40,
      source=dict(author="坂口安吾", title="恋愛論", year=1947, note="冊子に「一部省略」"),
      genre="随筆", genre_note="河合塾・Z会とも随筆", era="1947",
      text_chars=2500, text_chars_basis="冊子から概算(本文 4 ページ弱)",
      theme="外来の概念を翻訳した語が日本語の中で落ち着かないことを入口に、言葉が物事の手触りを覆い隠してしまう不安と、それでも言葉で考え・書くことの意味を語る",
      questions=[
        Q(1, "内容説明", "どういうことか", 4, "標準", "第一段落を手がかりに、筆者が言う『苦労』の中身を適切に要約する", memo="冒頭の傍線=冒頭段落の要約。具体例→一般化"),
        Q(2, "内容説明", "〜とはどういうものか", 3, "標準", "外来文化とともに増えた言葉と、言語使用の実態を理解し、筆者の『不安』の在処を明確に記述する", memo="カギ括弧の語の中身を問う。直後の『すなわち』以下が根拠(Z会)"),
        Q(3, "理由説明", "なぜか", 3, "標準", "類似した表現の反復に注目し、言葉で表現することに対する筆者の捉え方を説明する", memo="具体性を欠く傍線部の意味を開く(Z会)"),
        Q(4, "筆者の考え", "どのように考えているか", 4, "標準", "恋愛について考えることと、それを小説に書くことの意味という二つの要素を、本文全体から明確に記述する", condition="(実質)本文全体", memo="最終問=二要素を本文全体からまとめる"),
      ],
      official_intent="身近な題材(恋愛)から筆者の言語観・表現論を読み取り、行論に従って主張を的確に読み取る力と、簡潔かつ明確に表現する力を問う",
      source_basis=["公式問題PDF", "公式出題意図", "予備校分析"],
      memo="文理共通の本文。理系は文系の問二(比喩的な語句の意味)が抜けて 4 問。著作権の切れた文章(安吾は 1955 年没)",
      note="理系冊子では設問番号が問一〜問四に振り直されている。河合塾の総括は大問一の合計を『昨年度と同じ 14 行』とするが、河合塾 2025 年分析では 2025 は 12 行(どちらかの誤記)"),
    D(no=2, kind="現代文", points=30,
      source=dict(author="松永澄夫", title="感情と意味世界", year=None, note="冊子に「一部省略」"),
      genre="評論", era=None,
      text_chars=1700, text_chars_basis="冊子から概算(本文 2 ページ強)",
      theme="生物学の術語だった『共生』が社会のスローガンとして広まると、事実の確認に見えて特定の生き方への同意を求める構造をもち、具体的な中身が抜け落ちていく(語の空洞化)",
      questions=[
        Q(1, "内容説明", "どういうことか", 3, "標準", "『共生』がスローガンとして広まるとはどういうことかを、筆者の段階的な考察をたどって説明する", memo="前後の段落から指示内容をまとめる(Z会)"),
        Q(2, "内容説明", "どういうことか", 3, "標準", "あるフレーズが特定の選択と価値の承認を否応なく求める構造を、複雑な理路を整理して説明する", memo="主語と指示語の内容を補う(Z会)"),
        Q(3, "比喩説明", "どういうことか", 4, "標準", "スローガンとなった語が『空洞』をもつに至る経緯を本文の論述に即して説明する", memo="比喩表現の説明(Z会)。最終問=結論"),
      ],
      official_intent="語が権威化してスローガンとなる過程と『語の空洞化』の仕組みを論じた文章を読み、その理解を明確な言葉で表現する力",
      source_basis=["公式問題PDF", "公式出題意図", "予備校分析"],
      memo="理系独自。新聞記事の一節を導入に引用 → 語の意味変化の一般論 → 結論の『空洞化』。3 問とも『どういうことか』"),
    D(no=3, kind="古文", points=30,
      source=dict(author="未詳", title="一言芳談", year=None, note="リード文で『中世の念仏行者の言葉を集めた書』と説明。注 2 つ"),
      genre="法語", era="鎌倉",
      text_chars=450, text_chars_basis="河合塾(約450字)。冊子では本文約 1 ページ",
      theme="遁世者は質素で素直な暮らしを理想とすべきで、世の無常を思えば住まいや衣食にこだわる心は不要だ、と弟子に説く",
      questions=[
        Q(1, "現代語訳", "現代語訳せよ", 3, "標準", "逐語訳を前提に、文脈にふさわしい訳語を選択できているか"),
        Q(2, "古文説明", "どういうことか", 3, "標準", "傍線部までの本文を手がかりに傍線部の内容を読解できているか"),
        Q(3, "古文説明", "どういうことか", 3, "標準", "傍線部に続く本文の内容を踏まえ、本文に即して的確にまとめる"),
      ],
      official_intent="中世の遁世者の理想とする信仰生活を、古語・古典文法の知識をもとに本文から正確に読み取り、表現する力",
      source_basis=["公式問題PDF", "公式出題意図", "予備校分析"],
      memo="中世の法語は理系初(数強塾の一覧による)。『徒然草』に影響したと出題意図が紹介。訳 1+説明 2"),
  ],
  overall_note="現代文 2 題(随筆・評論)+古文 1 題、配点 40・30・30、全 10 問すべて記述。解答欄は 14+10+9=33 行(約 830 字)。予備校の評価は全問『標準』で例年並み。大問一・二とも『言葉』をめぐる文章で、二は『語の空洞化』という評論の典型。古文は中世の法語。漢文・和歌なし。",
)

# ---------------------------------------------------------------- 2025
YEARS[2025] = dict(
  year=2025, reiwa=7,
  sources=dict(problems=R07_P, intent=R07_I, prep=[KW25, KEINET]),
  exam_format=dict(num_daimon=3, minutes=90, minutes_basis="河合塾(問題冊子の表紙に時間の記載なし)",
                   points_total=100, points=[40, 30, 30], points_basis="公式問題PDF(表紙「100点満点」、各大問冒頭の配点)",
                   total_lines=29),
  daimon=[
    D(no=1, kind="現代文", common_with_bunkei=True, points=40,
      source=dict(author="中井久夫", title="現代社会に生きること", year=1964, note="冊子に「一部改変」"),
      genre="随筆", era="1964",
      text_chars=2300, text_chars_basis="冊子から概算(本文 3 ページ)",
      theme="1960 年代の急速な都市化が、自然との直接の関わりや見知らぬ他人との交感を奪い、人の心に目に見えない影響を与えていることを、かつての都市や友人の体験談と対比して考える",
      questions=[
        Q(1, "内容説明", "どういうことか", 2, "標準", "かつての都市を『かわいらしいもの』と表現した意図を、都市についての叙述を手がかりに説明する", memo="比喩的な形容の中身を開く"),
        Q(2, "内容説明", "どういうことか", 3, "標準", "筆者の『都市化』の捉え方を踏まえ、『疎外』の語が人間と自然の関係の何を表すかを説明する", memo="河合塾は『心情説明』と分類。キーワード(疎外)の意味を本文で定義し直す"),
        Q(3, "内容説明", "どういうことか", 3, "標準", "『大地の感覚』の意味と、それと『自己の存在』との関係についての考察をまとめる", memo="二つの概念の関係を書く"),
        Q(4, "筆者の考え", "〜を受けとめてどのように考えているか", 4, "標準", "友人の言葉への『同感』を基にした筆者の考察の理路をたどり、全体を表現する", memo="引用された他者の発言 → 筆者の一般化"),
      ],
      official_intent="都市化が人間の心に及ぼす見えざる影響を考察した文章について、論点に沿った理解と、明晰で統御された表現力を問う",
      source_basis=["公式問題PDF", "公式出題意図", "予備校分析"],
      memo="文理共通。理系は文系の問五がない。合計 12 行(河合塾 2025)",
      note="河合塾 2026 の総括は 2025 の大問一を 14 行とする。ここでは 2025 年版の分析(2+3+3+4=12)を採用"),
    D(no=2, kind="現代文", points=30,
      source=dict(author="佐野洋子", title="友だちは無駄である", year=None, note="あとがき(出題意図)"),
      genre="随筆", era=None,
      text_chars=1500, text_chars_basis="冊子から概算(本文 2 ページ弱)",
      theme="入院した友人とのやりとりなどの思い出を通じて、役に立たない時間を分け合うことこそが友情であり、無駄なものが人を育てると気づく",
      questions=[
        Q(1, "心情説明", "『私』はどういうことを了解したのか", 3, "標準", "著者の経験した状況とその時感じたことを読み取り、友人との関係を踏まえて著者が了解したことを説明する"),
        Q(2, "内容説明", "どういうことか", 3, "標準", "二人のやりとりから出来事を把握し、関係を踏まえてその意味を表現する"),
        Q(3, "理由説明", "なぜか", 4, "標準", "『感謝したい気持ち』に至った経緯を踏まえ、そう感じた理由を具体的に説明する", memo="最終問=本文後半の一般論(無駄の価値)まで入れる"),
      ],
      official_intent="友人を持つことや、一見無駄なものごとの意味を考える文章の、文章特有の論理や感覚を丁寧に捉え、表現する",
      source_basis=["公式問題PDF", "公式出題意図", "予備校分析"],
      memo="理系独自。エピソード中心の随筆で心情・関係を問う。評論ではない年もある"),
    D(no=3, kind="古文", points=30,
      source=dict(author="本居宣長", title="玉勝間", year=None, note="一編全文(出題意図)。注 4 つ"),
      genre="随筆", era="江戸中期",
      text_chars=520, text_chars_basis="河合塾(約520字)",
      theme="仮名遣いの誤りを笑う風潮を戒めつつ、学ぶ者は先人の書に頼るだけでなく自分で確かめるべきだ、という学問の姿勢を説く",
      questions=[
        Q(1, "現代語訳", "現代語訳せよ", 1, "標準", "単語の区切りと各語の意味を理解できているか"),
        Q(2, "古文説明", "〜と対比しつつ説明せよ", 4, "標準", "文章の展開を把握し、筆者が示す対立的な捉え方を読み取って分かりやすく説明する", condition="本文の別の事柄と対比して"),
        Q(3, "現代語訳", "現代語訳せよ", 2, "やや易", "直訳では文意が伝わりにくい箇所で、適切な補充や言い換えができるか"),
      ],
      official_intent="仮名遣いの学習を主なトピックに、学問の望ましい姿勢を論じた文章から、主張と根拠を読み取り、現代語訳・説明できるか",
      source_basis=["公式問題PDF", "公式出題意図", "予備校分析"],
      memo="宣長は 2024 に続き 2 年連続(『玉勝間』は理系で 2013 にも出たとの一覧あり、未照合)。訳 2+説明 1、合計 7 行と少なめ"),
  ],
  overall_note="現代文 2 題(随筆 2)+古文 1 題、配点 40・30・30。解答欄は 12+10+7=29 行(約 730 字)で 4 年間で最少。全体に例年並(河合塾)。大問二はエピソード型の随筆で心情を問う。古文は近世の学問論(宣長)。漢文・和歌なし。",
)

# ---------------------------------------------------------------- 2024
YEARS[2024] = dict(
  year=2024, reiwa=6,
  sources=dict(problems=None, intent=R06_I, prep=[KW24, Z24]),
  exam_format=dict(num_daimon=3, minutes=90, minutes_basis="河合塾・Z会",
                   points_total=100, points=None,
                   points_basis="問題PDFは掲載期限切れ。2025・2026 と同じ 40・30・30 と推定(未確認)",
                   total_lines=31),
  daimon=[
    D(no=1, kind="現代文", common_with_bunkei=True,
      source=dict(author="奈倉有里", title="夕暮れに夜明けの歌を――文学を探しにロシアに行く", year=2021, note="出典名は予備校。公式は出典を記さない"),
      genre="随筆", era="2021",
      theme="ロシア語の学習で自分の思考の殻が崩れ、見慣れた世界に新しい名前がついていく喜びと、ある詩の言葉の意味に迫りながらそれがすり抜けていくもどかしさを語る",
      waka="本文のみ", waka_note="",
      questions=[
        Q(1, "比喩説明", "〜について説明せよ(何に幸福を覚えているか)", 3, "標準", "複数の比喩を手がかりに、筆者が何に幸福を覚えているかを簡潔に説明する", memo="公式:『単に本文中の表現を拾って傍線部を繰り返している解答の評価は低かった』"),
        Q(2, "心情説明", "〜を加えて説明する筆者の心情", 2, "標準", "文脈と曽祖父のエピソードから心情を読み取り的確に表現する"),
        Q(3, "比喩説明", "どういうことか", 3, "標準", "個人的な言語学習の経験を、より普遍的な体験として捉え直す箇所の比喩を説明する", memo="具体→普遍への『かみ砕き』が鍵(公式)"),
        Q(4, "理由説明", "段階的に説明(公式)", 5, "標準", "詩の言葉を辞書どおりの意味から疑い、真理に迫りつつ取り逃がすもどかしさを段階的に説明する", memo="公式:『前後の表現を単純な言い換えでつないだ解答の評価は低かった』"),
      ],
      official_intent="新しい言語の学習で思考の殻が崩れ、世界の見え方とともに自分が再生する体験を捉える",
      source_basis=["公式出題意図", "予備校分析"],
      memo="文理共通。理系は文系の問四がなく 4 問、合計 13 行。本文中に詩(歌)が引用され、問四で関わる(河合塾)",
      note="Z会は第一問を『全体的に難度が高い』とする。本文の分量は前年より数行増(河合塾)"),
    D(no=2, kind="現代文",
      source=dict(author="石原純", title="永遠への理想", year=1925, note="出版年は公式出題意図。題名は予備校"),
      genre="随筆", genre_note="河合塾『随筆(エッセイ)』、Z会『評論に近い随筆』、公式『論説文』",
      era="1925",
      theme="時とともに失われる芸術作品の運命と、法則として残り続ける科学とを対比し、芸術と科学の関係を論じる(物理学者による文章)",
      questions=[
        Q(1, "理由説明", "なぜか", 2, "やや易", "筆者の言う『運命』の内容を踏まえ、それを『悲しむべき』とする理由を説明する"),
        Q(2, "内容説明", "どういうことか", 3, "標準", "美術作品の特性を踏まえ、筆者が言わんとするところを明確に説明する"),
        Q(3, "筆者の考え", "何をなぜ必要と考えるか", 4, "標準", "芸術と科学の関係について本文全体を踏まえ、筆者が何をなぜ『必要』と考えるかを十全に説明する", condition="本文全体を踏まえて(公式)"),
      ],
      official_intent="論説文の表現と議論の展開を理解し、論じられた内容と筆者の考えと根拠の関係を明解に述べる",
      source_basis=["公式出題意図", "予備校分析"],
      memo="理系独自。科学者の書いた芸術論=理系向けの『分野融合』の題材。分量は 2023 より約 1 ページ増(Z会)"),
    D(no=3, kind="古文",
      source=dict(author="本居宣長", title="草庵集玉箒", year=None, note="公式は『江戸時代の国学者の和歌注釈書』とだけ書く。書名は予備校"),
      genre="注釈", era="江戸中期",
      text_chars=380, text_chars_basis="河合塾(約380字)",
      theme="ある和歌の一節について先行する注釈の解釈を退け、歌は理屈の正しさではなく作者が見て感じた心で詠むものだという立場を示す",
      waka="本文のみ",
      questions=[
        Q(1, "古文説明", "どういうことか", 2, "標準", "傍線部が和歌の一節に対する先行注釈の解釈であることを理解し、適切に説明する"),
        Q(2, "古文説明", "どういうことか", 5, "やや難", "本文中の二つの概念が具体的に何を指すかを読み取り、傍線部の意味を説明する", memo="5 行の説明問題(Z会)"),
        Q(3, "現代語訳", "現代語訳せよ", 2, "標準", "傍線部における筆者の考えを理解し、的確な現代語に置き換える", memo="多義語の訳し分けが必要(Z会)"),
      ],
      official_intent="古語・古典文法の基礎知識に基づき、和歌注釈書の原文を正確に読解し、的確に説明する力",
      source_basis=["公式出題意図", "予備校分析"],
      memo="和歌は本文にあるが直接は問わない(河合塾)。説明 2+訳 1"),
  ],
  overall_note="現代文 2 題(随筆・論説)+古文 1 題。解答欄は 13+9+9=31 行(約 780 字)。問題 PDF は掲載期限切れで、配点と本文の字数は確認できない。大問一の出題意図に『本文の表現を拾って繰り返すだけの解答は低評価』と採点の観点が明記された年。大問二は物理学者の芸術論、古文は近世の和歌注釈。",
)

# ---------------------------------------------------------------- 2023
YEARS[2023] = dict(
  year=2023, reiwa=5,
  sources=dict(problems=None, intent=R05_I, prep=[KW23, Z23]),
  exam_format=dict(num_daimon=3, minutes=90, minutes_basis="河合塾",
                   points_total=100, points=None,
                   points_basis="問題PDFは掲載期限切れ。2025・2026 と同じ 40・30・30 と推定(未確認)",
                   total_lines=32),
  daimon=[
    D(no=1, kind="現代文", common_with_bunkei=True,
      source=dict(author="福田恆存", title="芸術とはなにか", year=1950, note="出典名は予備校"),
      genre="評論", genre_note="河合塾は大問分析で『随筆』、総括で『評論』。Z会『演劇論(評論)』。公式『論説文』",
      era="1950",
      theme="演劇は観客とともにその場で『為される』ものだという考えから、映画と演劇の違い、ものまねを見る側と見せる側の違いを論じ、芸術の営みの中で皆が孤独に陥っていると述べる",
      questions=[
        Q(1, "内容説明", "どういうことか", 3, "標準", "演劇についての筆者の考えを理解し、ドラマが『為されるもの』という表現の内容を適切かつ明確に表現する"),
        Q(2, "理由説明", "なぜか", 3, "標準", "映画と演劇の違いについての考えを理解し、ある呼吸が映画では『不可能』だと考える理由を説明する"),
        Q(3, "理由説明", "なぜか(主張の根拠)", 3, "標準", "ものまねを見せられる側と見せる側の違いを把握し、主張の根拠を明確に説明する"),
        Q(4, "筆者の考え", "どういうことか", 5, "標準", "芸術の営みで皆が『孤独におちいっている』とする考えを、本文全体を踏まえて十全に説明する", condition="本文全体を踏まえて", memo="Z会は難度が高いとする"),
      ],
      official_intent="論説文における表現と議論の展開を適切に理解する力",
      source_basis=["公式出題意図", "予備校分析"],
      memo="文理共通。理系は文系の問四がなく 4 問、合計 14 行(前年 15 行)",
      note="本文は前年より約半ページ減(河合塾)"),
    D(no=2, kind="現代文",
      source=dict(author="福永武彦", title="小山わか子さんの歌", year=1949, note="公式は『同じ療養所にいた筆者が、結核で亡くなった歌人を追悼した文章』と記す"),
      genre="随筆", era="1949",
      theme="亡くなった療養所の仲間の歌集を読み、死者を忘れないことと、他者を自分のうちに持ちながら自己を失わずに生きることを考える",
      waka="本文のみ",
      questions=[
        Q(1, "理由説明", "なぜか", 2, "標準", "『忘却が死者の最大の敵』と言える理由を、生者における死者の記憶のありようから説明する"),
        Q(2, "内容説明", "どういうことか(二つの事柄の関係)", 3, "標準", "自分の問題の不安と他者の問題の不安という二つがどう結びつくか、その関係を説明する"),
        Q(3, "内容説明", "どういうことか", 4, "やや難", "他者を自己のうちに持つことが自己を希薄にしないとはどういうことかを、後段の歌集の所感と関連させて説明する", condition="後段と関連させて(公式)"),
      ],
      official_intent="歌集を読んで筆者が感じたこと・考えたことを正確に読み取り、設問に応じて的確に説明する力",
      source_basis=["公式出題意図", "予備校分析"],
      memo="理系独自。追悼文。歌集への言及はあるが和歌の解釈は問わない(Z会)"),
    D(no=3, kind="古文",
      source=dict(author="松岡行義", title="後松日記", year=None, note="作者名は公式出題意図の表記"),
      genre="随筆", genre_note="河合塾・Z会『随筆(江戸後期)』。考証随筆",
      era="江戸後期",
      text_chars=600, text_chars_basis="河合塾(約600字)",
      theme="江戸時代の標準的な論説的文章。ある事柄についての筆者の主張を、比喩や指示語を交えて展開する",
      questions=[
        Q(1, "古文説明", "なぜか", 3, "標準", "傍線部の意味を理解したうえで、本文で展開される主張を読み解き、適切に説明する", memo="直後だけでなく後続の内容も含める(Z会)"),
        Q(2, "現代語訳", "現代語訳せよ", 3, "標準", "基本古語・文法に基づき、指示語や比喩の内容を明らかにして的確な現代語に置き換える", condition="指示語と比喩の内容を明らかにして"),
        Q(3, "古文説明", "どういうことか", 3, "標準", "本文全体の論理展開を踏まえ、傍線部の内容を分かりやすく説明する", condition="本文全体を踏まえて"),
      ],
      official_intent="江戸時代の標準的なレベルの論説的文章を題材に、文法・古語の知識に基づく正確な現代語訳と論旨の把握・説明",
      source_basis=["公式出題意図", "予備校分析"],
      memo="条件付き現代語訳(指示語・比喩を明らかに)は作問で再利用しやすい型。和歌なし(前年は和歌あり)",
      note="本文の要旨は出題意図と予備校の記述からの推定(本文は未見)"),
  ],
  overall_note="現代文 2 題(評論・追悼の随筆)+古文 1 題。解答欄は 14+9+9=32 行(約 800 字)。問題 PDF は掲載期限切れ。全体に例年並(河合塾)。古文は近世の考証随筆で、条件付き現代語訳が出た。",
)


# ---------------------------------------------------------------- 出力
def md(y):
    e = y["exam_format"]
    pts = "・".join(str(p) for p in e["points"]) if e["points"] else "未確認"
    L = []
    L.append(f"# 京大国語(理系) {y['year']}年度(令和{y['reiwa']}年度)\n")
    L.append("## 全体\n")
    L.append(f"- 出典: 問題 {y['sources']['problems'] or '掲載期限切れ(公式サイトから外れている)'} / 出題意図 {y['sources']['intent']}")
    L.append(f"- 予備校分析: " + " / ".join(y['sources']['prep']))
    L.append(f"- 形式: 大問 {e['num_daimon']} 題、{e['points_total']} 点満点、配点 {pts}({e['points_basis']})、試験時間 {e['minutes']} 分({e['minutes_basis']})")
    L.append(f"- 解答欄の合計: {e['total_lines']} 行(1 行 25 字換算で約 {e['total_lines']*25} 字)")
    L.append(f"- {y['overall_note']}\n")
    kanji = {1: "一", 2: "二", 3: "三"}
    for d in y["daimon"]:
        s = d["source"]
        yr = f"({s['year']}年)" if s.get("year") else ""
        pt = f"{d['points']}点" if d["points"] else "配点未確認"
        L.append(f"## {kanji[d['no']]}({d['kind']}/{d['genre']}・{pt})\n")
        L.append(f"- 根拠: {'・'.join(d['source_basis'])}")
        L.append(f"- 出典: {s['author']}『{s['title']}』{yr}。{s.get('note','')}")
        if d.get("genre_note"):
            L.append(f"- ジャンルの判定: {d['genre_note']}")
        if d["common_with_bunkei"]:
            L.append("- 文理共通の本文(理系は設問が文系より 1 問少ない)")
        tc = f"約 {d['text_chars']} 字({d['text_chars_basis']})" if d["text_chars"] else "未確認"
        L.append(f"- 本文の分量: {tc}")
        L.append(f"- 時代: {d['era'] or '未確認'} / 和歌: {d['waka']} / 漢文: {d['kanbun']}")
        L.append(f"- 要旨: {d['theme']}")
        L.append(f"- 出題意図(公式の要旨): {d['official_intent']}\n")
        L.append("| 問 | 型 | 指示文の型 | 条件 | 行 | 字数目安 | 難易(河合塾) | 出題意図(要旨) |")
        L.append("|---|---|---|---|---|---|---|---|")
        for q in d["questions"]:
            L.append(f"| 問{kanji.get(q['no'], q['no']) if q['no']<=3 else '四'} | {q['q_type']} | {q['prompt_form']} | {q['condition'] or '−'} | {q['lines']} | {q['chars_est']} | {q['difficulty']} | {q['intent']} |")
        L.append("")
        tl = sum(q["lines"] for q in d["questions"])
        L.append(f"- 解答欄の合計: {tl} 行")
        memos = [f"問{['','一','二','三','四'][q['no']]}: {q['memo']}" for q in d["questions"] if q["memo"]]
        if memos:
            L.append("- 設問メモ: " + " / ".join(memos))
        if d["memo"]:
            L.append(f"- 作問メモ: {d['memo']}")
        if d["note"]:
            L.append(f"- 注: {d['note']}")
        L.append("")
    return "\n".join(L)


if __name__ == "__main__":
    for yr, y in YEARS.items():
        with open(os.path.join(ANA, "data", f"{yr}.json"), "w", encoding="utf-8") as f:
            json.dump(y, f, ensure_ascii=False, indent=2)
        with open(os.path.join(ANA, "years", f"{yr}.md"), "w", encoding="utf-8") as f:
            f.write(md(y))
        print("wrote", yr)
