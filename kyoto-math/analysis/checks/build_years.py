# 年度別データ(data/YYYY.json)と年度別 Markdown(years/YYYY.md)を同じ元データから生成する。
# 使い方: python3 build_years.py   (このファイルの親の親 = analysis/ に出力)
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ANA = os.path.dirname(HERE)

R08_P = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/admissionsundergradpast_eqR08_eqdocumentsR08_3M04-67eab9889126ec2b1c07384f2e5e4fff.pdf"
R08_I = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/admissionsundergradpast_eqR08_eqdocumentsR08_3_M04-c07252a84dded205bf1b783c16958a54.pdf"
R07_P = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/admissionsundergradpast_eqR07_eqdocumentsR07_3M04-9acd1fcb2bd4a749430c5d4444aa5419.pdf"
R07_I = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/admissionsundergradpast_eqR07_eqdocumentsR07_3M04-fa877291099b827b01bb54be3f57c828.pdf"
R06_I = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/07admissionsundergradpast_eqR06_eqdocumentsR06_3M07k-e1df7921532631aa38d6143dcb3af2e6.pdf"
R05_I = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/07admissionsundergradpast_eqR05_eqdocumentsR05_3M07k-a6cb13227759c3a84a2f0125ff7b69e9.pdf"

MIN_NOTE = "150分。問題冊子の表紙には時間の記載がない。募集要項の時間割は抽出が崩れて読めず、受験界で広く知られた値を採用(未確認)"

def P(**kw):
    base = dict(part="", sub_fields=[], curriculum=[], statement_lines=None, guidance="なし",
                abilities=[], typicality=None, difficulty=None, difficulty_reason="", answer_form=[],
                approach="", key_idea="", answer=None, answer_status="自力で解いた、未照合",
                official_intent="", source_basis="公式問題PDF", memo="", note="")
    base.update(kw)
    return base

YEARS = {}

# ---------------------------------------------------------------- 2026
YEARS[2026] = dict(
  year=2026, reiwa=8, sources=dict(problems=R08_P, intent=R08_I),
  exam_format=dict(num_problems=6, minutes=150, minutes_note=MIN_NOTE, points_total=200, points=[30,30,35,35,35,35]),
  problems=[
    P(no=1, points=30, field="微分", sub_fields=["図形と方程式","指数対数・三角関数"], curriculum=["数学III 微分法","数学II 領域"],
      theme="1 より大きい定数 a を含む、x^2 と log(a/x) の 2 乗の積の逆数で表される関数(0<x<1)のグラフと水平線 y=k の共有点がちょうど 2 個になる (a,k) の集合を図示する",
      statement_lines=5, abilities=["方針発見","計算"], typicality="やや典型", difficulty="標準",
      difficulty_reason="分母の x log(a/x) だけを調べればよいと気づけば増減は 1 回の微分で済む。a と e の大小の場合分けと端点の扱いが勝負",
      answer_form=["図示"],
      approach="g(x)=x log(a/x) とおくと f=1/g^2、g>0。g'(x)=log a − log x − 1 で極大点 x=a/e。a≥e なら g は (0,1) で単調増加なので共有点は高々 1 個。1<a<e なら g は 0 から極大値 a/e まで増え、x→1 で log a に減る",
      key_idea="f の代わりに分母 g を調べる(逆数・2乗は単調変換)。x→+0 で g→0 は与えられた極限から",
      answer="1<a<e かつ e^2/a^2 < k < 1/(log a)^2 (境界は含まない。2 曲線 k=e^2/a^2 と k=1/(log a)^2 は a=e で k=1 で接して終わる)",
      official_intent="数学IIIの微分法についての理解と計算力",
      memo="関数を『単調変換で簡単な関数に置き換える』+『パラメータ 2 つの領域を図示』の型。端点 x=1 が定義域に入らない(開区間)ことが答えの境界に効く"),
    P(no=2, points=30, field="ベクトル・空間図形", sub_fields=[], curriculum=["数学C ベクトル","数学A 空間図形"],
      theme="1 辺 1 の正四面体で、ある辺上のどこに中心をとっても、半径 r の球面がねじれの位置の対辺(線分)と共有点をもたないような r の範囲を求める",
      statement_lines=4, abilities=["論証","図形把握"], typicality="やや典型", difficulty="標準",
      difficulty_reason="球面(表面)が線分と交わらない ⇔ r が『中心から線分までの最短距離』より小さいか『最長距離』より大きい、と言い換えられるかが鍵。計算は軽い",
      answer_form=["範囲"],
      approach="中心 P から線分 BC までの最短距離 d(P) と最長距離 D(P)=PB=PC を求め、P を動かしたときの区間 [d(P), D(P)] の和集合を除く。最短距離の最小はねじれの辺の距離 √2/2(中点どうし)、最長距離の最大は 1(P が端点)",
      key_idea="『球面と線分が共有点をもつ ⇔ d ≤ r ≤ D』(中間値の定理)。和集合が区間 [√2/2, 1] になることを連続性で確認",
      answer="0 < r < √2/2 または r > 1",
      official_intent="空間ベクトルと空間図形に関する基礎的な理解と論証力",
      memo="『どこにあっても〜しない』=全称条件を、区間の和集合の補集合として扱う型。球面(表面)なので『線分全体が球の内部』も共有点なしに入る点が落とし穴"),
    P(no=3, points=35, field="整数", sub_fields=["式と証明"], curriculum=["数学A 整数の性質","数学II 二項定理"],
      theme="2 の累乗べきで作った 2 つの整数係数多項式の差について、すべての係数を割り切る 2 の累乗の最大の指数が n+1 であることを示す",
      statement_lines=4, abilities=["論証","方針発見"], typicality="非典型", difficulty="やや難",
      difficulty_reason="上界(x の 1 次の係数がちょうど 2^(n+1))はすぐだが、すべての係数が 2^(n+1) で割り切れることの証明に、因数分解による帰納法か二項係数の 2 進付値の評価が要る",
      answer_form=["証明"],
      approach="(x+1)^2=(x^2+1)+2x と見る。帰納法なら P_n=(u−w)(u+w) と因数分解し、u+w=P_{n−1}+2w が 2 で割り切れることを使う。または二項展開して C(2^n,k)·2^k の 2 の指数 n−v2(k)+k ≥ n+1 を示す",
      key_idea="上界は x の係数 C(2^(n+1),1)=2^(n+1) で決まる。下界は差 = (A+B)^N − A^N の形を作ること",
      answer="(証明問題) 最大の m は n+1",
      official_intent="整数を題材として、正しく推論をしてそれを的確に記述する力",
      memo="『最大値が○であることを示せ』=『○で割り切れる』と『○+1 では割り切れない反例の係数』の 2 本立て。多項式の係数の整除は京大の定番の整数の出し方"),
    P(no=4, points=35, field="平面図形", sub_fields=["指数対数・三角関数"], curriculum=["数学I 図形と計量","数学II 三角関数"],
      theme="1 辺 1 の正方形を(頂点が内部または辺上にあるように)含むことのできる正三角形の 1 辺の長さの最小値を求める",
      statement_lines=3, abilities=["方針発見","論証"], typicality="非典型", difficulty="難",
      difficulty_reason="答え(正方形の 1 辺を正三角形の底辺に載せた形)は予想できても、正方形を傾けた場合を含めて最小であることの論証が難しい",
      answer_form=["値"],
      approach="正三角形の内部の点から 3 辺までの距離の和は高さに等しい。正方形の中心から各辺に平行な支持線までの距離(正方形を傾けた角 θ の関数)の和が高さ以下、と立式し、その和の最小を三角関数で調べる",
      key_idea="高さ = 3 方向の『はみ出さないための距離』の和、という定和の性質で回転の自由度を 1 変数 θ に落とす",
      answer="1 + 2√3/3 (= 1 + 2/√3)",
      official_intent="平面図形に関して、的確に記述する理解力と論証力",
      note="数値で回転角を走査し、最小値が 2.1547…(=1+2/√3)で辺が平行な配置のとき、と確認(checks/check_2026_q1q2q4.py)",
      memo="『図形 A を含む図形 B の最小』型。存在の例示(上界)と、すべての配置での下界の 2 本立て。下界に定和(距離の和・面積の和)を使う"),
    P(no=5, points=35, field="積分", sub_fields=["指数対数・三角関数"], curriculum=["数学III 積分法(回転体の体積)"],
      theme="0<a<π の定数 a で平行移動した 2 つの正弦曲線が −π/2≤x≤π/2 で囲む領域を x 軸のまわりに回転した立体の体積を求める",
      statement_lines=3, abilities=["図形把握","計算"], typicality="典型", difficulty="標準",
      difficulty_reason="領域が x 軸をまたぐので、断面が円板か円環かの場合分けが要る。2 曲線の差が 2 sin a cos x ≥ 0 で、上下の絶対値の大小が sin 2x sin 2a で決まることに気づけば計算は素直",
      answer_form=["値"],
      approach="対称性(x→−x で区間が符号反転)で 0≤x≤π/2 の 2 倍。0<a≤π/2 では上の曲線が常に x 軸より上で絶対値も大きく、x<a では円板、x≥a では円環。π/2<a<π は a→π−a の対称性で帰着",
      key_idea="x 軸をまたぐ領域の回転は『各断面で軸から最も遠い点の半径の円板(軸を含む場合)』",
      answer="0<a≤π/2 のとき π(a + (3/2) sin 2a)、π/2≤a<π のとき π(π − a − (3/2) sin 2a)",
      official_intent="数学IIIの積分法についての理解と計算力",
      note="数値積分と一致(checks/check_2026_q5_volume.py)。a=π/2 で両式とも π^2/2",
      memo="『x 軸をまたぐ領域の回転体』+『パラメータによる場合分け』の型。折り返して重なる部分を数えない処理が採点ポイント"),
    P(no=6, points=35, field="確率", sub_fields=["数列"], curriculum=["数学A 場合の数と確率","数学B 数列(和)"],
      theme="1 から n までの番号札 n 枚から 3 枚を同時に取り出したときの最大の番号の期待値を求める",
      statement_lines=3, abilities=["計算"], typicality="典型", difficulty="易",
      difficulty_reason="最大値が k となる取り出し方は C(k−1,2) 通り。Σ k C(k−1,2) を二項係数の和の公式でまとめるだけ",
      answer_form=["値"],
      approach="P(X=k)=C(k−1,2)/C(n,3)。k·C(k−1,2)=3C(k,3) を使うと Σ_{k=3}^n 3C(k,3)=3C(n+1,4)",
      key_idea="k·C(k−1,2)=3C(k,3) とホッケースティック恒等式",
      answer="3(n+1)/4",
      official_intent="確率を題材として、正しく推論をしてそれを的確に記述する力",
      note="n=3〜8 で全列挙と一致",
      memo="最大値(最小値)の分布 → 期待値。易しいが配点 35。難易と配点は一致しない"),
  ],
  overall_note="6 題とも問題文 3〜5 行で、(1)(2) の誘導が 1 題もない。易(第6問)から難(第4問)まで幅があり、差がつくのは第3問(整数の証明)と第4問(図形の最小値の論証)。答えの形は値・範囲が中心で、証明 1 題・図示 1 題。配点は 30・30・35・35・35・35。")

# ---------------------------------------------------------------- 2025
YEARS[2025] = dict(
  year=2025, reiwa=7, sources=dict(problems=R07_P, intent=R07_I),
  exam_format=dict(num_problems=6, minutes=150, minutes_note=MIN_NOTE, points_total=200, points=[35,35,30,35,30,35]),
  problems=[
    P(no=1, part="問1", points=None, field="複素数平面", curriculum=["数学C 複素数平面"],
      theme="絶対値 2 の複素数 z を動かすときの、z から i/z を引いた複素数の絶対値の最大値と最小値",
      statement_lines=2, guidance="独立小問", abilities=["計算"], typicality="典型", difficulty="易",
      difficulty_reason="極形式にすると、半径 2 の円上の点と半径 1/2 の円上の点の距離の問題になる",
      answer_form=["値"], approach="z=2(cosθ+i sinθ) とし、e^{−iθ} を掛けて 2 − (1/2)e^{i(π/2−2θ)} の絶対値を見る",
      key_idea="絶対値は回転で変わらない", answer="最大値 5/2、最小値 3/2",
      official_intent="複素数に関する基礎的な理解", memo="小問集合の 1 問目。数 C の基本確認。配点は大問全体で 35"),
    P(no=1, part="問2", points=None, field="積分", curriculum=["数学III 積分法"],
      theme="(1) √ を含む有理式の定積分(0〜√3)、(2) √((1−cos x)/(1+cos x)) の 0〜π/2 の定積分",
      statement_lines=2, guidance="独立小問", abilities=["計算"], typicality="典型", difficulty="易",
      difficulty_reason="(1) は 3 つの項に分ければ基本形、(2) は半角の公式で tan(x/2) になる",
      answer_form=["値"], approach="(1) x/√(x²+1) + 2x − 2x/(x²+1) + 1/(x²+1) に分ける。(2) 被積分関数 = tan(x/2)",
      key_idea="分割と半角公式", answer="(1) 4 − 2 log 2 + π/3、(2) log 2",
      official_intent="数学IIIの積分法についての理解と計算力", note="sympy で確認", memo="計算小問。取りこぼし禁止枠"),
    P(no=2, points=35, field="整数", curriculum=["数学A 整数の性質"],
      theme="9 z^2 が x^6 + y^4 に等しくなる正の整数 x, y, z で表される正の整数 N の最小値を求める",
      statement_lines=3, abilities=["方針発見","論証"], typicality="やや典型", difficulty="標準",
      difficulty_reason="mod 3 で x, y がともに 3 の倍数と分かれば、残りは小さい場合の確認。最小性の論証の書き方で差がつく",
      answer_form=["値"], approach="6 乗・4 乗は 3 で割って 0 か 1 余る → 和が 3 の倍数なら x=3a, y=3b。すると z=3c、c^2 = 9a^6 + b^4。a=1, b=1 は不可、a=1, b=2 で c=5",
      key_idea="剰余で絞ってから小さい順に調べる。N は a, b について単調増加なので最小性が言える",
      answer="N = 2025 (x=3, y=6, z=15)",
      official_intent="整数を題材として、正しく推論をしてそれを的確に記述する力",
      note="全探索でも最小が 2025 と一致", memo="『最小値を求めよ』だが中身は必要条件で絞る論証。答えが年号になる遊び心"),
    P(no=3, points=30, field="微分", sub_fields=["指数対数・三角関数"], curriculum=["数学III 微分法"],
      theme="x^2 log x の曲線上の点での接線に垂直で、別の関数のグラフ上の点を通る直線が x 軸と交わる点の x 座標 p(t) の値域(t の範囲つき)",
      statement_lines=6, abilities=["計算"], typicality="典型", difficulty="標準",
      difficulty_reason="p(t) を求めると t^3 log t (1+2 log t) と簡単になるように作られている。u = log t と置くと増減が明快",
      answer_form=["範囲"], approach="f'(t)=t(1+2 log t)。x 切片は t + g(t) f'(t) = t^3 log t (1 + 2 log t)。u=log t で e^{3u}(2u^2+u) を −1/2<u≤1 で調べる。導関数 e^{3u}(6u+1)(u+1)",
      key_idea="g は f'(t) との積が簡単になるよう設計されている(問題文の式の意味を読む)",
      answer="−1/(9√e) ≤ p(t) ≤ 3e^3",
      official_intent="数学IIIの微分法についての理解と計算力",
      note="数値で確認。t→1/√e で p→0(含まない)が最小値側に影響しないことに注意", memo="法線と x 切片 → 1 変数関数の値域。置換で多項式×指数にする"),
    P(no=4, points=35, field="ベクトル・空間図形", curriculum=["数学C 空間ベクトル"],
      theme="四面体 OABC の 3 辺の延長上に係数 s, t, u で点 L, M, N をとる。1/s + 2/t + 3/u が一定のとき平面 LMN が定点を通り、それがただ一つであることを示し、その点と底面 ABC でできる四面体の体積を求める",
      statement_lines=7, guidance="小問誘導", abilities=["論証","計算"], typicality="典型", difficulty="標準",
      difficulty_reason="平面上の点の条件『係数の和が 1』に定数条件を割り算で合わせれば定点が見える。『ただ一つ』の論証と符号つき体積比が採点ポイント",
      answer_form=["証明","値"], approach="平面 LMN 上の点は (α/s)·s + … の形で、α/s + β/t + γ/u = 1 を満たす αOA+βOB+γOC。条件を 4 で割ると (α,β,γ)=(1/4,1/2,3/4)。一意性は (s,t,u) を 3 通り以上選んで連立",
      key_idea="共面条件(係数和 1)と与えられた一次条件の比較", answer="P は OP = (OA + 2OB + 3OC)/4 の点。四面体 PABC の体積は V/2",
      official_intent="空間ベクトルと空間図形に関する基礎的な理解と論証力",
      note="体積比は |1 − (1/4+1/2+3/4)| = 1/2", memo="『定点を通る』+『ただ一つ』= 存在と一意性の 2 段論証。京大が好む必要十分の書き分け"),
    P(no=5, points=30, field="図形と方程式", sub_fields=["ベクトル・空間図形"], curriculum=["数学C 2次曲線","数学B/C 空間座標"],
      theme="z 軸上の定点と、θ でパラメータ表示された空間の点を結ぶ直線が xy 平面と交わる点の軌跡(θ の範囲つき)を求めて図示する",
      statement_lines=4, abilities=["計算","論証"], typicality="やや典型", difficulty="標準",
      difficulty_reason="交点を θ で表して消去すると双曲線になる。θ の範囲から双曲線のどの部分になるかの確定(全体か一部か)で差がつく",
      answer_form=["式","図示"], approach="交点 Q = k(cosθ, sinθ) で k = √2/(√2 − 2cosθ) < 0。|OQ| = −√2 X − 1 となり、2 乗して (X+√2)^2 − Y^2 = 1。θ の範囲で X ≤ −√2 − 1 の枝全体",
      key_idea="原点が双曲線の焦点になっている(極方程式)。範囲の確定は r=|k| が [√2+1, ∞) を動くことと符号から",
      answer="双曲線 (x+√2)^2 − y^2 = 1 のうち x ≤ −1−√2 の部分(左側の枝全体)",
      official_intent="空間座標と 2 次曲線を題材として、軌跡を求めるための的確な計算力と論証力",
      note="数値で双曲線上にあることを確認", memo="空間の射影 → 平面の 2 次曲線。パラメータの範囲から曲線の『どの部分か』を確定させるのが採点の中心"),
    P(no=6, points=35, field="確率", sub_fields=["数列"], curriculum=["数学A 確率","数学B 漸化式"],
      theme="硬貨を n 回投げ、表を 1・裏を 0 として、隣り合う 2 回の積の和が奇数になる確率 p_n を求める",
      statement_lines=6, abilities=["方針発見","計算"], typicality="やや典型", difficulty="やや難",
      difficulty_reason="『最後が表か裏か』と『和の偶奇』の 4 状態で漸化式を立てる設計が要る。偶奇で式が変わり、答えに切り捨て(床関数)が入る",
      answer_form=["式"], approach="a_n, b_n, c_n, d_n =(偶,裏)(偶,表)(奇,裏)(奇,表) の確率で漸化式。または表の連(ラン)の長さで数える",
      key_idea="状態を最後の 1 回と偶奇の組で持つ", answer="p_n = 1/2 − (1/2)^{[n/2]+1} ([ ] はガウス記号)",
      official_intent="確率を題材として、正しく推論をしてそれを的確に記述する力",
      note="n=2〜11 の全列挙と一致", memo="偶奇・状態遷移型の確率漸化式。一般項に n の偶奇が出るのが京大らしい"),
  ],
  overall_note="第1問が小問集合(複素数+定積分)。第4問だけ (1)(2) の誘導があり、ほかは誘導なし。全体として典型度が高く、差がつくのは第2問(整数の最小性の論証)と第6問(確率の状態設計)。証明 1 題(第4問(1))、図示 1 題(第5問)。配点は 35・35・30・35・30・35。")

# ---------------------------------------------------------------- 2024
YEARS[2024] = dict(
  year=2024, reiwa=6, sources=dict(problems=None, intent=R06_I),
  exam_format=dict(num_problems=6, minutes=150, minutes_note=MIN_NOTE, points_total=200, points=None),
  problems=[
    P(no=1, points=None, field="確率", sub_fields=["極限"], curriculum=["数学A 場合の数と確率","数学III 数列の極限"],
      theme="(1) 確率の計算、(2) その確率の数列の極限(問題文は未入手)", guidance="小問誘導",
      abilities=["計算","論証"], answer_form=[], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="(1) 場合の数と確率の諸性質を理解し適切に使って計算できるか、(2) さらに数列の極限の計算力と論理性",
      memo="確率→極限の 2 段。極限部分で論理性(はさみうち等)を見る"),
    P(no=2, points=None, field="複素数平面", curriculum=["数学C 複素数平面"],
      theme="複素数平面上の図形と複素数の関わり(問題文は未入手)", abilities=["図形把握"], answer_form=[], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="複素数平面上の図形と複素数の関わりの理解"),
    P(no=3, points=None, field="ベクトル・空間図形", curriculum=["数学C 空間ベクトル"],
      theme="ねじれの位置にある直線に関する条件(問題文は未入手)", abilities=["論証"], answer_form=["証明"], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="ねじれの位置に関する題意を必要十分条件で適切に表現し、論証して結論を導けるか、説明できるか",
      memo="出題意図が『必要十分条件で表現』を明言。空間の位置関係を式の条件に翻訳する型"),
    P(no=4, points=None, field="数列", curriculum=["数学B 漸化式"],
      theme="漸化式で定義された数列についての条件(問題文は未入手)", abilities=["論証"], answer_form=[], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="漸化式で与えられた数列について、題意に基づき必要十分条件を適切に論じ説明できるか"),
    P(no=5, points=None, field="積分", sub_fields=["極限"], curriculum=["数学III 積分法","数学III 関数の極限"],
      theme="(1) 領域の面積を定積分で表して計算、(2) 関数の極限(問題文は未入手)", guidance="小問誘導",
      abilities=["計算","論証"], answer_form=[], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="(1) 与えられた領域の面積を定積分で表し正しく計算できるか、(2) 関数の極限に関わる計算力と論理性"),
    P(no=6, points=None, field="極限", sub_fields=["指数対数・三角関数"], curriculum=["数学II 指数・対数関数","数学III 極限"],
      theme="条件を指数・対数関数で表し、極限を求める(問題文は未入手)", abilities=["方針発見","論証"], answer_form=[], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="与えられた条件を指数関数、対数関数を使って適切に表現できるか、その上で極限を求める計算力と論理性、それを説明できるか"),
  ],
  overall_note="問題 PDF は公式サイトの掲載期限切れで未入手。公式の出題意図から分野と問う力だけを記録した。6 題中 4 題(1, 3, 4, 6)で『論理性』『必要十分条件』『説明できるか』が明記され、極限が 3 題(1, 5, 6)に絡む。難易度・答え・配点は未判定。")

# ---------------------------------------------------------------- 2023
YEARS[2023] = dict(
  year=2023, reiwa=5, sources=dict(problems=None, intent=R05_I),
  exam_format=dict(num_problems=6, minutes=150, minutes_note=MIN_NOTE, points_total=200, points=None),
  problems=[
    P(no=1, part="問1", points=None, field="積分", curriculum=["数学III 定積分"],
      theme="√x と対数の積の定積分(記憶による要旨: 1 から 4 まで √x·log(x^2))", guidance="独立小問",
      abilities=["計算"], typicality="典型", difficulty="易", difficulty_reason="部分積分 1 回", answer_form=["値"],
      approach="log(x^2)=2 log x として部分積分", answer="(64/3) log 2 − 56/9(記憶の問題文による)",
      answer_status="記憶の問題文で自力で解いた、未照合", source_basis="記憶(未照合)",
      official_intent="数学IIIの定積分に関し、基礎的な理解と計算力"),
    P(no=1, part="問2", points=None, field="式と証明", sub_fields=["整数"], curriculum=["数学II 整式の除法"],
      theme="高次の 1 項式から 1 を引いた整式を、4 次の円分多項式型の整式で割った余り(記憶による要旨: x^2023 − 1 を x^4+x^3+x^2+x+1 で)", guidance="独立小問",
      abilities=["方針発見"], typicality="典型", difficulty="易", difficulty_reason="x^5−1 がその整式で割り切れることに気づけば一発", answer_form=["式"],
      approach="x^5 ≡ 1 を使って次数を下げる", answer="x^3 − 1(記憶の問題文による)",
      answer_status="記憶の問題文で自力で解いた、未照合", source_basis="記憶(未照合)",
      official_intent="整式の割り算に関する基礎的な理解"),
    P(no=2, points=None, field="ベクトル・空間図形", curriculum=["数学C 空間ベクトル"],
      theme="空間図形と空間ベクトルの計量(問題文は未入手)", abilities=["計算"], answer_form=[], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="空間図形と空間ベクトルに関する基礎的な理解と計算力"),
    P(no=3, points=None, field="確率", curriculum=["数学A 確率"],
      theme="余事象を使う確率(問題文は未入手)", abilities=["計算","論証"], answer_form=["値"], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="確率の基本的な理解と余事象を用いた確率の計算について、計算方法を適切に説明して計算が行えるか"),
    P(no=4, points=None, field="微分", curriculum=["数学III 微分法"],
      theme="指数関数と 2 次式の和 t を作り、t + 1/t の最大・最小を −1≦x≦1 で求める(記憶による要旨)",
      abilities=["方針発見","論証"], typicality="やや典型", difficulty="易", difficulty_reason="t の範囲を出し、t+1/t が t>1 で増加することを使う 2 段階",
      answer_form=["値"], approach="t(x) は x=0 で最大 2、x=±1 で最小。t>1 で t+1/t は単調増加",
      answer="最大値 5/2 (x=0)、最小値 (e^{-1}+5/4) + 1/(e^{-1}+5/4) (x=±1)(記憶の問題文による)",
      answer_status="記憶の問題文で自力で解いた、未照合", source_basis="記憶(未照合)",
      official_intent="数学IIIの微分法を利用して、論証を伴って最大値と最小値の求値ができるかの論理力と計算力"),
    P(no=5, points=None, field="積分", sub_fields=["ベクトル・空間図形"], curriculum=["数学III 体積"],
      theme="式で与えられた空間図形の回転体の体積(問題文は未入手)", abilities=["図形把握","計算"], answer_form=["値"], answer_status="未入手", source_basis="公式出題意図のみ",
      official_intent="回転体の体積を題材として、式から空間図形を的確に把握する力と体積を求めるための正確な計算力"),
    P(no=6, points=None, field="整数", sub_fields=["指数対数・三角関数"], curriculum=["数学II 三角関数","数学A 整数の性質"],
      theme="3 以上の素数 p について cos θ = 1/p のとき、倍角の余弦の分母の形を調べ、θ/π が有理数でないことを示す(記憶による要旨)",
      abilities=["論証","方針発見"], typicality="やや典型", difficulty="やや難", difficulty_reason="cos nθ を p^n を分母とする分数で表し分子が p で割り切れないことを帰納法で示すところが山",
      answer_form=["証明"], approach="cos(n+1)θ + cos(n−1)θ = 2cosθ cos nθ で帰納法。θ/π が有理数なら cos nθ = ±1 となる n があり矛盾",
      answer="(証明問題)", answer_status="記憶の問題文、未照合", source_basis="記憶(未照合)",
      official_intent="三角関数と整数を題材として、正しく推論をしてそれを的確に記述する力",
      memo="三角関数 × 整数(無理性の証明)。京大の融合型整数の代表"),
  ],
  overall_note="問題 PDF は掲載期限切れで未入手。第1問(小問集合)・第4問・第6問は作成者の記憶で要旨を補ったが一次資料と照合していない。公式の出題意図では、第1問が小問集合、第6問が三角関数と整数の融合。")

def md_for(Y):
    y = Y["year"]; ef = Y["exam_format"]
    L = [f"# 京大数学(理系) {y}年度(令和{Y['reiwa']}年度)", "", "## 全体", ""]
    L.append(f"- 出典: 問題 {Y['sources']['problems'] or '(公式サイト掲載期限切れで未入手)'} / 出題意図 {Y['sources']['intent']}")
    pts = ef['points']
    L.append(f"- 形式: {ef['num_problems']} 題、{ef['points_total']} 点満点(素点)" + (f"、配点 {'・'.join(map(str,pts))}" if pts else "、大問ごとの配点は未確認") + f"、試験時間 {ef['minutes']} 分(注: {ef['minutes_note']})")
    L.append(f"- {Y['overall_note']}")
    for p in Y["problems"]:
        head = f"第{p['no']}問" + (f" {p['part']}" if p['part'] else "")
        L += ["", f"## {head}({p['field']}" + (f"+{'・'.join(p['sub_fields'])}" if p['sub_fields'] else "") + (f" / {p['points']}点" if p['points'] else "") + ")", ""]
        L.append(f"- 根拠: {p['source_basis']}")
        L.append(f"- 要旨: {p['theme']}")
        if p['approach']: L.append(f"- 方針: {p['approach']}")
        if p['key_idea']: L.append(f"- 核心: {p['key_idea']}")
        if p['answer']: L.append(f"- 答え: {p['answer']}({p['answer_status']})")
        attrs = [p['difficulty'] or '難易度未判定', p['typicality'] or '典型度未判定', f"誘導{p['guidance']}" if p['guidance']=='なし' else p['guidance'],
                 '答え=' + ('・'.join(p['answer_form']) if p['answer_form'] else '未確認'), '力=' + '・'.join(p['abilities'])]
        L.append(f"- 難易度・型: {' / '.join(attrs)}" + (f"。{p['difficulty_reason']}" if p['difficulty_reason'] else ""))
        L.append(f"- 出題意図(公式の要旨): {p['official_intent']}")
        if p['memo']: L.append(f"- 作問メモ: {p['memo']}")
        if p['note']: L.append(f"- 注: {p['note']}")
    return "\n".join(L) + "\n"

for y, Y in YEARS.items():
    with open(os.path.join(ANA, "data", f"{y}.json"), "w") as f:
        json.dump(Y, f, ensure_ascii=False, indent=2)
    with open(os.path.join(ANA, "years", f"{y}.md"), "w") as f:
        f.write(md_for(Y))
print("written", sorted(YEARS))
