"""analysis/data/YYYY.json を作る。値は years/YYYY.md と同じ(手で読んだ結果)。"""
import json, pathlib, sys
OUT = pathlib.Path(sys.argv[1])
U = "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/"
def P(**k):
    base = dict(sub_fields=[], novel_context=[], num_choice_blanks=0, num_figures=None,
                graph_or_drawing=[], beyond_items=[], hard_blanks=[], key_answers={}, note="")
    base.update(k); return base
def B(concept, kind, level, how, used):
    return dict(concept=concept, kind=kind, level=level, how_given=how, used_in=used)

years = {}
years[2026] = dict(year=2026, reiwa=8,
  sources=dict(problems=U+"admissionsundergradpast_eqR08_eqdocumentsR08_4M101-498690230bfe76e4a71b55f989601037.pdf",
               intent=U+"admissionsundergradpast_eqR08_eqdocumentsR08_4_M101-0d8d15ec0534bc363a9803616a9f7815.pdf"),
  source_basis="公式問題PDF+出題意図",
  exam_format=dict(num_problems=3, points_total=100, points_each="冊子に記載なし", pages="1-17(6は白紙)",
                   time_note="冊子に記載なし。理科2科目180分は受験界で既知の値(未確認)"),
  problems=[
   P(problem="I", field="力学", sub_fields=["電磁気"], theme="斜面台からすべり出た物体と、鉛直磁場中で円運動する帯電物体の衝突",
     stages=["(1) 固定/可動の斜面台、摩擦の有無で3通り、問1 逆向きの台を登る高さ","(2) 一様磁場中の円運動","(3) 弾性衝突ではね返る/合体する、問4 軌道の作図"],
     num_blanks=14, num_choice_blanks=2, num_questions=4,
     answer_types={"空欄(式)":12,"空欄(選択)":2,"問(導出)":3,"問(説明)":0,"問(図示)":1,"問(答のみ)":0},
     num_figures=5, graph_or_drawing=["問4 衝突後の物体Fの軌道(例つき)"], max_level="L0",
     abilities=["立式","文字式処理","向きの判断"], difficulty="標準", difficulty_reason="各段は定番。問3・問4で前の結果の使い回しと作図の向きに注意が要る",
     hard_blanks=["問3","問4"],
     key_answers={"オ":"√(2Mgh/(M+m))","問1":"M²h/(M+m)²","コ":"QBR/m","問2":"w=V, V1=v","問3":"mM(w−u)²/{2g(M+m)}","ス":"(v−V)²/{2(v²+V²)}","問4":"半径R/2、Pの下側に中心の時計回りの円"},
     answer_status="自力で解いた、未照合", official_intent="運動量と力学的エネルギーの保存の連立、ローレンツ力と向心力、重心系または反発係数での衝突、条件が変わったときの軌道の作図"),
   P(problem="II", field="電磁気", sub_fields=["力学"], theme="ターンテーブル上の導体と直線電流の磁場で、つり合い・円運動・単振動・発電を順に起こす",
     stages=["(1) 一様磁場中の2本の導体と力のモーメント","(2) 直線電流の磁場と枠の円運動(向心力)","(3) 一様磁場中の枠の単振動、問1 Y-tグラフ","(4) 回転による誘導起電力とジュール熱"],
     num_blanks=17, num_choice_blanks=4, num_questions=1,
     answer_types={"空欄(式)":13,"空欄(選択)":4,"問(導出)":0,"問(説明)":0,"問(図示)":1,"問(答のみ)":0},
     num_figures=5, graph_or_drawing=["問1 変位Yの時間変化"],
     beyond_items=[B("磁場から受ける力で枠が単振動する設定(微小角でOLに垂直な成分をy方向とみなす)","近似の指示","L1","冒頭で sinα≒α、本文で成分の近似を指示","ヌ・ル・ヲ"),
                   B("sin²ωt=(1−cos2ωt)/2 による平均電力","式の提示","L1","本文で与える","ヨ・タ")],
     max_level="L1", abilities=["向きの判断","立式","近似"], difficulty="やや難", difficulty_reason="立体の装置を3方向の図から把握し、電流・力・回転の向きを何度も判断する",
     hard_blanks=["ト","ヌ","ヲ","カ"],
     key_answers={"ハ":"dI_D/ℓ","ト":"2πMω²d(d+ℓ)/(μI_Dℓ)","ヌ":"−I_L B","ル":"I_L Bℓ²/2","ヲ":"π√(M/(I_L B))","カ":"大きさBωℓ²(符号は要照合)","タ":"πV0²/(Rω)","レ":"③"},
     answer_status="自力で解いた、未照合(選択ロ・ヘ・チは図の読み取り依存)", official_intent="電流が磁場から受ける力と力のモーメント、直線電流の磁場、向心力から電流、微小角のベクトル分解、力−距離図の面積、単振動の半周期、誘導起電力・電力・ジュール熱"),
   P(problem="III", field="熱", sub_fields=["力学"], theme="可動壁のある容器を液体に沈め、液面と温度で4過程のサイクルを作る",
     stages=["(1) 大気中でのつり合いと定圧加熱、問1 断熱圧縮の仕事","(2) 液体中の圧力と温度の範囲","(3) 4過程のサイクル、問2 P-xグラフ、問3 熱効率"],
     num_blanks=14, num_choice_blanks=1, num_questions=3,
     answer_types={"空欄(式)":13,"空欄(選択)":1,"問(導出)":2,"問(説明)":0,"問(図示)":1,"問(答のみ)":0},
     num_figures=3, graph_or_drawing=["問2 P-xグラフ(P1〜P4の値つき)"],
     beyond_items=[B("断熱過程で T V^(γ−1) 一定","式の提示","L1","問1で与える","問1")],
     max_level="L1", abilities=["立式","グラフ読解","文字式処理"], difficulty="標準", difficulty_reason="計算は台形の面積。ストッパーで止まる定積の段をグラフに正しく描けるかで差",
     hard_blanks=["問2","せ","問3"],
     key_answers={"い":"nRT/(P0S−mg)−2L","問1":"(P0S−mg)L{2(3/2)^γ−3}/(γ−1)","お":"P0+ρg(z+x+L)","か":"(P0+ρgL)S/g","こ":"9ρgL²S/2","し":"−7ρgL²S/2","せ":"⑦","問3":"吸熱18ρgL²S、仕事ρgL²S、効率1/18"},
     answer_status="自力で解いた、未照合(数値はchecks/check_2025_2026.pyで確認)", official_intent="状態方程式とつり合い、第一法則、断熱と仕事の符号、液体の圧力、サイクルの表現、グラフからの仕事と吸熱・排熱、熱効率")],
  overall_note="I力学+電磁気、II電磁気、III熱。未習モデルは軽く(L1まで)、図示の答えが3つと増えた。装置の把握と向きの判断が勝負")

years[2025] = dict(year=2025, reiwa=7,
  sources=dict(problems=U+"admissionsundergradpast_eqR07_eqdocumentsR07_4M101-af6cad6fd6ee277a7b5f3fcaabcbe770.pdf",
               intent=U+"admissionsundergradpast_eqR07_eqdocumentsR07_4M101-48a28424405b7a93328b84b83d41604a.pdf"),
  source_basis="公式問題PDF+出題意図",
  exam_format=dict(num_problems=3, points_total=100, points_each="冊子に記載なし", pages="1-16(8は白紙)",
                   time_note="表紙に時間の記載なし。工学部は物理・化学の2科目を解答(表紙の注意)"),
  problems=[
   P(problem="I", field="力学", theme="ばね・ひも・棒でつないだ小球の円運動、重心運動と重心まわりの回転",
     stages=["(1) ばねの円運動と遠心力、問1 ωの範囲","(2) ひもが切れた後の重心と相対運動","(3) 鉛直面内で回る2球の剛体、外れた後の落下と回転"],
     num_blanks=16, num_choice_blanks=3, num_questions=1,
     answer_types={"空欄(式)":13,"空欄(選択)":3,"問(導出)":0,"問(説明)":0,"問(図示)":0,"問(答のみ)":1},
     num_figures=4,
     beyond_items=[B("回転座標系の遠心力","概念定義","L1","本文で遠心力として扱う","ア〜ウ"),
                   B("重心運動と重心まわりの運動への分解","モデルの提示","L1","重心の運動は質量が集中したものとして考えると明示","エ〜サ・タ")],
     max_level="L1", abilities=["立式","文字式処理"], difficulty="標準", difficulty_reason="(3)タで回転の周期と落下時間を結ぶ発想が要る",
     hard_blanks=["ソ","タ"],
     key_answers={"ウ":"kL/(k−Mω²)","カ":"mbω/(M+m)","ク":"Mmbω²/(M+m)","シ":"17mV0²/18","ス":"7mga sinθ","ソ":"√(31g/(17a))","タ":"3a+34π²a/31"},
     answer_status="自力で解いた、未照合", official_intent="遠心力と復元力、重心と相対速度、重心まわりの回転、回転か振動かの判定、重心の自由落下と回転の組み合わせ"),
   P(problem="II", field="電磁気", sub_fields=["熱","力学"], theme="伸縮自在の膜に巻いたソレノイドで、エネルギー収支から磁気圧を導く",
     stages=["(1) コイルの基本と蓄えられるエネルギー","(2) 半径が増えるときの収支と側面の圧力","(3) 長さが伸びるときの収支、問1〜3 端面の圧力と平行電流の力"],
     num_blanks=14, num_choice_blanks=1, num_questions=3,
     answer_types={"空欄(式)":13,"空欄(選択)":1,"問(導出)":0,"問(説明)":1,"問(図示)":0,"問(答のみ)":2},
     num_figures=2, novel_context=["バルーンアート用の風船のような膜"],
     beyond_items=[B("磁気圧B²/(2μ)(名称は伏せる)","モデルの提示","L2","電源の仕事+圧力差の仕事=コイルのエネルギーの増加、という収支を空欄で誘導","ヲ・問1"),
                   B("近似式(x+Δx)²−x²≒2xΔx、1/(x+Δx)−1/x≒−Δx/x²","近似の指示","L1","本文で与える","ニ・カ")],
     max_level="L2", abilities=["立式","文字式処理","近似"], difficulty="やや難", difficulty_reason="仮想仕事の考え方が初見。符号(長さが伸びるとLが減る)で崩れやすい",
     hard_blanks=["ル","ヲ","カ","問1"],
     key_answers={"ハ":"μπr²N²/d","ト":"2πμN²Irv/d","ヲ":"B²/(2μ)","ワ":"①","カ":"−πμr²N²I²v/d²","問1":"−B²/(2μ)","問2":"②"},
     answer_status="自力で解いた、未照合(ヲ・問1はchecksで確認)", official_intent="コイルの基本、ファラデーの法則、体積変化と圧力の仕事、電源と気体の仕事がエネルギーになることから圧力差、平行電流の引力との整合"),
   P(problem="III", field="熱", theme="断熱変化の離散モデルとポアソンの式、U=3PVに従う気体のサイクルとエネルギー密度の温度依存",
     stages=["(1) おもりを1個ずつ取る断熱膨張とN→∞の連続化、問1 断熱と等温の比較","(2) U=3PVの気体の断熱、2等温2断熱サイクル、問2 定圧モル比熱"],
     num_blanks=14, num_choice_blanks=1, num_questions=2,
     answer_types={"空欄(式)":13,"空欄(選択)":1,"問(導出)":0,"問(説明)":2,"問(図示)":0,"問(答のみ)":0},
     num_figures=2,
     beyond_items=[B("断熱変化の離散化と連続極限","近似の指示","L1","操作αを定義しN→∞で連続とみなすと説明","う〜お"),
                   B("U=3PV、u=aT^x(光子気体。名称は伏せる)","式の提示","L2","気体Fの性質として与える","き〜せ・問2"),
                   B("Q_H/T_H+Q_L/T_L=0","式の提示","L2","一般に知られた事実として本文で与える","し・す・せ")],
     max_level="L2", abilities=["文字式処理","近似","説明"], difficulty="やや難", difficulty_reason="未知の気体に第一法則を当てはめる。等温=定圧の性質に気づけないと問2が書けない",
     hard_blanks=["え","し","す","問2"],
     key_answers={"え":"(3P_k+2P_{k+1})/(5P_{k+1})","お":"5/3","か":"①","く":"4/3","こ":"4P_B(V_C−V_B)","せ":"4"},
     answer_status="自力で解いた、未照合(せはchecksで確認)", official_intent="つり合い、第一法則から断熱のP-V関係、断熱と等温の比較の説明、理想気体でない気体のポアソンの関係、等温過程の吸熱、エネルギー密度の温度依存、定圧モル比熱の意味")],
  overall_note="I力学、II電磁気、III熱。IIとIIIの後半がL2(磁気圧、光子気体)。図示0、説明3。前半で既習の導出をなぞらせ、後半で同じ手順を未知の対象に使わせる構造が2題")

def intent_only(year, reiwa, url, probs, note):
    return dict(year=year, reiwa=reiwa, sources=dict(problems=None, intent=url), source_basis="出題意図のみ(問題PDFは掲載期限切れ)",
                exam_format=dict(num_problems=3, points_total=100, points_each="不明", pages="不明", time_note="不明"),
                problems=probs, overall_note=note)
years[2024] = intent_only(2024, 6, "https://kyoto-u.ac.jp/sites/default/files/inline-files/08admissionsundergradpast_eqR06_eqdocumentsR06_4M08k-e6f85a5ec576d3a967273b581e5fb1f2.pdf", [
   P(problem="I", field="力学", theme="単振り子、ばねつき振り子、ばねで連結した2つの振り子(連成振動)", stages=["(1) 単振り子","問1 ばねを棒で取り付けた振り子","(2) 連成振動の基準振動、問2 取り付け位置の説明"],
     num_blanks=14, num_questions=1, answer_types={"空欄(式)":14,"問(説明)":1},
     beyond_items=[B("連成振動の基準振動","概念定義","L1","同じ角振動数で振動する特別な状態として導入(推定)","シ〜セ")], max_level="L1",
     abilities=["立式","近似","説明"], difficulty="標準", difficulty_reason="推定。微小振動の近似と2体の運動方程式",
     answer_status="出題意図のみで答えなし", official_intent="微小振動の復元力と角振動数、力のモーメントによる復元力、基準振動の角振動数と振幅比、取り付け位置の説明"),
   P(problem="II", field="電磁気", sub_fields=["力学"], theme="一様でない磁場や外力のもとでの荷電粒子のドリフト運動", stages=["(1) 直線電流の磁場と電磁誘導","(2) 等速円運動、問1・問2 ドリフトの速さと初期条件","(3) 保存力のもとでのドリフト、問3 依存性と電荷によらない理由"],
     num_blanks=13, num_questions=3, answer_types={"空欄(式)":13,"問(説明)":2,"問(答のみ)":1},
     beyond_items=[B("2領域で半径の違う円運動をつなぐドリフトのモデル","モデルの提示","L2","意図に「モデルを理解し」と明記","ル〜ワ・問3")], max_level="L2",
     abilities=["立式","向きの判断","説明"], difficulty="やや難", difficulty_reason="推定。モデルの読解と向きの判断",
     answer_status="出題意図のみで答えなし", official_intent="等速円運動、具体的な磁場でのドリフトの速さ、初期条件の考察、保存力とエネルギー保存、モデルからドリフトの向きと速さ、電場の場合に電荷によらない理由"),
   P(problem="III", field="波動", theme="光ファイバーの全反射とモード、FBGセンサーによる熱膨張の測定", stages=["(1) 反射・屈折・全反射","(2) コアとクラッドでの全反射条件","(3) モードと通れる波長","(4) 回折格子","(5) センサーの特性係数、問1 熱膨張の測定"],
     num_blanks=13, num_questions=1, answer_types={"空欄(式)":13,"問(答のみ)":1}, novel_context=["光ファイバー","ファイバー・ブラッグ・グレーティング"],
     beyond_items=[B("光ファイバーのモード","概念定義","L2","減衰せずに進む条件として導入","き〜こ"),
                   B("FBGセンサーと測定グラフ","データ読解","L2","グラフから特性係数を読む","す・問1")], max_level="L2",
     abilities=["立式","グラフ読解"], difficulty="やや難", difficulty_reason="推定。5段の積み上げと数値処理(有効数字)",
     answer_status="出題意図のみで答えなし", official_intent="反射・屈折・全反射、全反射の条件、モード、回折格子の応用、微小な伸縮、グラフの読み取りと定量計算")],
  "I力学、II電磁気、III波動。II・IIIで高校範囲を超える現象(ドリフト、モード、FBG)を簡略モデルで扱わせる")
years[2023] = intent_only(2023, 5, U+"08admissionsundergradpast_eqR05_eqdocumentsR05_4M08k-19faa06e8e443d5050ad9420544400fc.pdf", [
   P(problem="I", field="力学", theme="万有引力と楕円軌道、円軌道まわりの微小振動、1/r^kの引力への一般化", stages=["(1) 面積速度と有効ポテンシャル、問1","(2) 円軌道に弱い力を加えたときの微小振動","(3) 1/r^kの引力、問2 単振動しない場合"],
     num_blanks=14, num_questions=2, answer_types={"空欄(式)":14,"問(答のみ)":1,"問(説明)":1},
     beyond_items=[B("面積速度で書いた有効ポテンシャルV(r)","概念定義","L2","rに依存する項をV(r)にまとめさせる","ウ・問1"),
                   B("円軌道の動径方向の微小振動と1/r^kへの一般化","モデルの提示","L2","段を追って誘導","カ〜セ・問2")], max_level="L2",
     abilities=["近似","文字式処理","説明"], difficulty="やや難", difficulty_reason="推定。近似の連続と一般化",
     answer_status="出題意図のみで答えなし", official_intent="エネルギーと面積速度、E≥V(r)からの判断、ケプラー第2法則、近似、単振動、べき乗則への一般化とk=2での整合"),
   P(problem="II", field="電磁気", sub_fields=["原子"], theme="球形コンデンサーと半球型電子エネルギー分析器、光電効果", stages=["(1)〜(4) 導体球の電場・電位、静電誘導と接地、問1 電位のグラフ","(5) 分析器","(6) 光電効果、問2 光電子のエネルギー分布のグラフ"],
     num_blanks=11, num_questions=2, answer_types={"空欄(式)":11,"問(図示)":2}, novel_context=["半球型電子エネルギー分析器"],
     beyond_items=[B("半球型電子エネルギー分析器","装置の説明","L1","装置として説明(推定)","リ・ヌ")], max_level="L1",
     abilities=["立式","グラフ読解"], difficulty="標準", difficulty_reason="推定。静電気の定番が中心",
     answer_status="出題意図のみで答えなし", official_intent="導体球の電場と電位、電位のグラフ、静電誘導と接地、コンデンサー、分析器の電場と運動エネルギー、光電効果、光電子のグラフ"),
   P(problem="III", field="波動", theme="偏光板による偏光の制御、偏光方向で屈折率が違う媒質と光路差、偏光顕微鏡の色", stages=["(1) 偏光板と信号","(2) 複数の偏光板と極限","(3) 偏光干渉計、問1","(4) 厚さと波長、問2"],
     num_blanks=12, num_questions=2, answer_types={"空欄(式)":12,"問(図示)":1,"問(答のみ)":1},
     beyond_items=[B("電場ベクトルの射影としての偏光","モデルの提示","L2","偏光板を射影として扱う","う〜か"),
                   B("偏光方向で屈折率が違う媒質(複屈折)","概念定義","L2","偏光干渉計として導入","き〜し・問1・問2")], max_level="L2",
     abilities=["近似","グラフ読解","文字式処理"], difficulty="難", difficulty_reason="推定。ベクトル計算と光路差の両方を初見の設定で使う",
     answer_status="出題意図のみで答えなし", official_intent="偏光板と信号強度、偏光の制御、極限での透過率、光路差と位相、直交条件、ベクトルとグラフ、厚さと波長依存")],
  "I力学、II電磁気(+原子の光電効果)、III波動。IとIIIがL2で、既知の場合で練習→一般化の構造")

OUT.mkdir(parents=True, exist_ok=True)
for y, d in years.items():
    (OUT/f"{y}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", y)
