# E 造り方の用語 / F 規制の歴史（12/07 網羅調査・調べ役EF）

作成：2026-12-10。指示書3章E・Fの担当分。

## 0. 調べ方と前提（先に読むこと）

- このセッションでは、経済産業省の一次資料にほとんど届かなかった。www.meti.go.jp は全ページが 403（経産省側の拒否）で、産業保安監督部のサイト（safety-hokkaido / safety-kyushu / safety-chubu / safety-kinki / safety-chugoku）、e-Gov法令（laws.e-gov.go.jp）、衆議院、JICA報告書、土木学会図書館、JOGMEC金属資源情報（journal.jogmec.go.jp へ転送）は通信の設定で開けなかった。User-Agent を変えるなどの回避はしていない。
- そのため、国内の基準・指針の中身は、ほぼすべて検索結果の抜粋（【要旨】）にとどまる。技術指針（内規）の本文を開いて読むことはできていない。
- 本文を開いて読めたもの（【本文】）：EPA 1994（NEPIS）、WISE の2ページ（尾鉱ダム安全・決壊年表）、damfailures.org の2事例（Mount Polley、Feijão）、武富 2012（安全工学）、荒木 1977（安全工学、スキャン版を自分でOCRし1ページ目だけ）。Wikipedia は日英とも本文を読んだが、ルールに従い【要旨】扱いにする。
- 国内の用語については、地点の特定を避けるため、個別の鉱山名を挙げた企業開示資料は施設名を書かずに扱う。

---

## 1. 国内用語の定義の表

| 用語 | 定義（自分の言葉で要約） | 出典 | 確認度 |
|---|---|---|---|
| 集積場 | 現行の技術基準省令での法令用語。捨石、鉱さい、沈殿物（坑水・廃水の処理で生じたものに限る）を集積する場所。省令33条は、崩壊・流出の防止が要る場合に擁壁やかん止堤などの防護施設を設けること、崩壊や地滑りが起きない安定度をもつことを求める | 技術基準省令（平成16年経産省令97号）の条文抜粋（elaws.jp / legaldoc.jp の検索抜粋） | 【要旨】 |
| 集積場（旧用語としての位置） | 旧法令では、石炭鉱山保安規則が「集積場」、金属鉱山等保安規則が「たい積場」と呼び分けていたとされる | 青木 2015（検索抜粋） | 【要旨】（1出典のみ） |
| たい積場（堆積場） | 金属鉱山等保安規則で使われていた用語。今も業界・自治体・研究者は「鉱さいたい積場」「堆積場」を広く使う。1954年の基準名も「捨石鉱さいたい積場建設基準」 | 青木 2015（検索抜粋）、JAEA 2022（検索抜粋）、Wikipedia「鉱滓ダム」（別名として鉱滓堆積場を挙げる） | 【要旨】 |
| 鉱さい（鉱滓） | 鉱山保安法令では、選鉱・製錬などで出る固形の残りかすを広く指し、選鉱の残り（尾鉱）も含めて「鉱さいの集積場」と扱う。一方、一般の環境用語集では、鉱さいは乾式製錬で生じる目的外の溶融物（スラグ）とされる。分野で意味がずれる | 金属鉱業等鉱害対策特別措置法1条（Wikipedia ja が条文を引用）、EICネット「鉱さい」（検索抜粋） | 【要確認】（法令での使い方と一般用語集の定義が食い違う。下の注1） |
| 尾鉱 | 選鉱で得られる低品位側の産物。精鉱を取り除いた残りの砂泥。英語の tailings にあたる | JIS M 0102:2000 鉱山用語（規格情報サイトの検索抜粋）、コトバンク「尾鉱」（検索抜粋）、EPA 1994（tailings の説明） | 【要旨】（JIS本文は開けず） |
| 鉱滓 | 「鉱さい」の漢字表記。Wikipedia ja の「鉱滓」はスラグへの転送で、「鉱滓ダム」の項は選鉱・製錬で出る泥状のスラグ（スライム）を固形分と水に分けてためる施設と説明している。製錬スラグと選鉱尾鉱が混同されている | Wikipedia ja「鉱滓」「鉱滓ダム」 | 【要旨】【要確認】（注1） |
| かん止堤（扞止堤） | 集積物の崩壊や流出を防ぐため集積場に設ける堤状の構築物。材料はコンクリート、石塊、土など。技術指針の「土かん止堤」は、標準のり面勾配が上流側（内側）1:1.8、下流側（外側）1:2.5、上流側のり面に遮泥層を設ける、などとされる | 技術基準省令33条（検索抜粋）、技術指針（内規）2012（aa814.pdf の検索抜粋）、TD研究所（検索抜粋）、JAEA 用語解説（検索抜粋） | 【要旨】 |
| 基礎堤 | 築堤の最初に造る、かん止堤の土台になる堤。その後に鉱さいのたい積が始まる。英語の starter dam / starter dike にあたる。企業のテーリングダム開示資料でも、嵩上げ方式の欄に「内盛式」と並んで「基礎堤のみ」という区分が使われている | TD研究所（検索抜粋）、国内鉱山会社のテーリングダム開示資料（検索抜粋。施設名を含むため出典の詳細は記さない） | 【要旨】 |
| 内盛式 | かん止堤を内側（たい積物の側）へずらしながら嵩上げする方法。上流式（upstream）にあたる。TD研究所は、内盛式ではスライムのせん断強度不足で地震時に崩れるおそれがあると書く | TD研究所（検索抜粋）、企業開示資料で嵩上げ方式の区分として使用（検索抜粋） | 【要旨】。技術指針での定義文は確認できず |
| 外盛式 | かん止堤を外側（下流側）へずらしながら嵩上げする方法。下流式（downstream）にあたる。最初は外盛式で造り、容量を増やすため天端付近だけ内盛式にした混成の例もあるとされる。足尾の一堆積場について、会社は外盛式と説明し、科学者会議の報告は内盛式に近いと指摘したという例がある | TD研究所（検索抜粋）、個人サイトの足尾調査記事（検索抜粋） | 【要旨】 |
| 中盛式 | 見つからなかった。検索では「中盛式」という語の使用例は出ず、TD研究所は堤軸を動かさず真上に盛る方法を「センターライン式」と呼んでいる | TD研究所（検索抜粋） | 【要確認】（語の存在そのものが未確認） |
| スライム | 鉱さいのうち細粒のもの（シルトから粘土）。スラリーにして堤内へ放流されることが多い。英語の slimes。土木の杭工事の「スライム」（孔底の沈殿物）とは別の意味 | TD研究所（検索抜粋）、EPA 1994（slimes の使い方） | 【要旨】（国内一次資料での定義は未確認） |
| サンド | 鉱さいのうち粗粒の細砂。かん止堤の築堤材に使われることが多い。サンドとスライムはサイクロンで分ける。英語の sands / cycloned sand | TD研究所（検索抜粋）、EPA 1994 | 【要旨】（国内一次資料での定義は未確認） |
| 捨石集積場 | 採掘で出る岩石（ズリ、ボタ）を積んだ場所。工事計画の届出の対象は、金属鉱山等では地盤面からの鉛直高さの最大が10 m以上のものなどとされる | 技術指針・工事計画関係の通達（aa817.pdf の検索抜粋）、Wikipedia ja「ボタ山」 | 【要旨】 |

注1（鉱さいの意味のずれ）：法令（金属鉱業等鉱害対策特別措置法、技術基準省令）は「捨石又は鉱さいの集積場」と書き、選鉱尾鉱のたい積場もここに入る（【要旨】Wikipedia ja 金属鉱業等鉱害対策特別措置法、技術基準省令の抜粋）。一方、EICネットの環境用語集は鉱さいを乾式製錬の溶融物と定義する（【要旨】EIC）。発表では「たい積場にためているのは選鉱の尾鉱（法令上は鉱さいと呼ぶ）」と断って使うのが安全である（【推測】）。

注2（用語の一次資料）：技術指針（内規）の第25章「集積場（第33条関係）」に用語の扱いがあると見られるが、本文は開けなかった（【要旨】技術指針の目次抜粋）。内盛式・外盛式・基礎堤が技術指針の中で定義されているかは確認できていない。

---

## 2. 日英対応表

| 英語 | 日本語（国内で使われる語） | 英語側の意味（要約） | 出典 | 確認度 |
|---|---|---|---|---|
| tailings | 尾鉱、鉱さい（法令）、テーリング | 選鉱で有用鉱物を取った残りの砂泥 | EPA 1994；JIS M 0102（検索抜粋） | 英【本文】／日【要旨】 |
| tailings dam / tailings storage facility (TSF) / impoundment | 鉱さいたい積場、集積場（法令）、鉱滓ダム、尾鉱ダム | 尾鉱をためる施設。堤（embankment）とため池部（impoundment）からなる | EPA 1994；damfailures Mount Polley；Wikipedia ja | 英【本文】／日【要旨】 |
| embankment / dike | かん止堤 | 尾鉱をせき止める堤 | EPA 1994 | 英【本文】／日【要旨】 |
| starter dam / starter dike | 基礎堤（初期堤） | 最初に造る堤。のちの嵩上げの出発点で、排水や浸透対策を設計に含める | EPA 1994 4.1節；damfailures Mount Polley | 英【本文】／日【要旨】 |
| raise / lift | 嵩上げ | 堤を段階的に高くすること | EPA 1994 | 英【本文】 |
| upstream method | 内盛式（上流式） | 新しい堤を、前の段階でたまった尾鉱の浜（beach）の上に載せ、堤頂が上流（ため池側）へ移る方法。最も古く安い。浜が次の堤の基礎になるので、放流物に砂が40〜60%以上あることが目安とされる | EPA 1994 4.2.2節；damfailures Mount Polley | 英【本文】／日【要旨】 |
| downstream method | 外盛式（下流式） | 新しい段を前の段の下流側斜面の上に載せ、堤頂が下流へ移る方法。水ダムに近い設計ができ、最も安定だが最も高い | EPA 1994 4.2.3節；damfailures Mount Polley | 英【本文】／日【要旨】 |
| centerline method | 中盛式（語は未確認）、センターライン式 | 堤の中心線を保ったまま、浜側と下流斜面の両方に盛る方法。上流側の部分は浜の尾鉱に載る | EPA 1994 4.2.4節；TD研究所（検索抜粋） | 英【本文】／日【要確認】 |
| modified centerline | （対応する日本語は見つからず） | 中心線式の変形で、上流側に置いた尾鉱で芯を支える。Mount Polley で採用 | damfailures Mount Polley | 英【本文】 |
| beach | 浜、たい積面（定着した訳語は見つからず） | 堤頂から放流された尾鉱が堤の内側に作るゆるい斜面。粗い粒は放流点の近くに、細かい粒（slimes）は遠くにたまる | EPA 1994 4.3.2節 | 英【本文】／日 見つからず |
| spigot / spigotting | スピゴット放流、分散放流（定着した訳語は見つからず） | 堤に沿った本管から一定間隔の小管で尾鉱を出し、一様な浜をつくる方法 | EPA 1994 4.3.2節 | 英【本文】／日 見つからず |
| cyclone / cycloning | サイクロン（分級） | 遠心力で尾鉱を粗粒（sand）と細粒（slimes）に分ける。粗粒を築堤に使う | EPA 1994；TD研究所（検索抜粋） | 英【本文】／日【要旨】 |
| sands / cycloned sand | サンド | 尾鉱の粗粒部分。強度と透水性が高く築堤材に向く | EPA 1994 | 英【本文】／日【要旨】 |
| slimes | スライム | 尾鉱の細粒部分。浜の遠く、池の近くにたまる | EPA 1994 | 英【本文】／日【要旨】 |
| decant (system / tower / pipe) | 排水施設、上澄み水の排水（取水塔・排水管）（定着した訳語は見つからず） | ため池の上澄み水を抜く施設。ポンプや管で池の水を外へ出す | EPA 1994 3章（地表水の管理）；damfailures Mount Polley | 英【本文】／日 見つからず |
| pond / supernatant pond | 池、たまり水 | 浜の先にたまる水。堤頂から池までの距離を保つことが安定に効く | EPA 1994 4.2.2節 | 英【本文】 |
| phreatic surface | 浸潤線（浸潤面） | 堤内の地下水面。低く保つのが重要 | EPA 1994；技術指針の液状化判定（浸潤面以下）の検索抜粋 | 英【本文】／日【要旨】 |
| freeboard | 余裕高 | 池の水面から堤頂までの高さの余裕 | 指示書4章の Merriespruit の記述 | 【要旨】（本担当では未確認） |
| spillway / diversion channel | 洪水吐、転流水路 | 大雨の水を逃がす施設 | EPA 1994 | 英【本文】 |
| consequence classification | （GISTMの訳語は未定着。「被害想定区分」など） | 決壊したときの影響の大きさで施設を区分する。GISTM は Low から Extreme の5段階とする資料がある | GISTM（検索抜粋） | 【要旨】 |
| Engineer of Record (EOR) | 責任技術者（訳語は未定着） | 設計と安全性に責任を持つ技術者 | damfailures Mount Polley；GISTM（検索抜粋） | 【本文】／【要旨】 |
| Independent Tailings Review Board (ITRB) | 独立審査委員会（訳語は未定着） | 外部の専門家による審査会。BC州とGISTMが求める | damfailures Mount Polley；GISTM（検索抜粋） | 【本文】／【要旨】 |
| decharacterization（葡 descaracterização） | （廃止・無害化。訳語は未定着） | ブラジルで、上流式ダムを「ダムとしての性質を持たない状態」に変える措置 | ANM Res. 13/2019、Lei 14.066/2020（検索抜粋） | 【要旨】 |

注：英語の定義は EPA 1994（Vick 1990 を主な下敷きにした報告）と damfailures.org の事例解説の2つで確かめた。日本語側の対応（内盛式＝upstream など）は TD研究所の説明と指示書1章の研究の前提に基づく。国内の公的資料で「内盛式＝上流式」と明記したものは見つけられなかった（【要確認】）。

---

## 3. 日本の規制の年表

| 年 | 法令・基準 | 中身（要約） | きっかけの災害・背景 | 出典 | 確認度 |
|---|---|---|---|---|---|
| 1890 | 鉱業条例 | 鉱業に関する警察事務の規定を含み、鉱山保安の法制の始まりとされる | ― | 荒木 1977 | 【本文】（OCR） |
| 1897 | 足尾への鉱毒予防命令 | 予防命令に基づき足尾で堆積場が設けられた（京子内、宇都野など） | 足尾鉱毒事件 | J-STAGE 足尾廃水処理の論文（検索抜粋）、青木 2015（検索抜粋） | 【要旨】 |
| 戦前〜1949 | 鉱業警察規則など | 鉱業法の体系の中で、鉱業警察規則、石炭坑爆発取締規則、坑内用品取締規則の3つが保安を定めていた | ― | 荒木 1977 | 【本文】（OCR） |
| 1949 | 鉱山保安法（昭和24年5月16日法律第70号） | 鉱山労働者への危害と鉱害の防止を目的とする。GHQ天然資源局が1947年に鉱業警察規則の改正を求め、1948年8月にはGHQが単一の監督機関と鉱山保安法の早急な制定を覚書で求めた。米国連邦鉱山保安規程を原案にせよという要求と、商工省の案とのすり合わせがあった。鉱山保安規程の制定が新しい制度として入った | 戦時中の乱掘による坑内の荒廃と大災害の懸念（災害事故そのものではない） | 荒木 1977；Wikipedia ja「鉱山保安法」；武富 2012（検索抜粋の要約） | 【本文】（OCR）＋【要旨】 |
| 1949ごろ | 金属鉱山等保安規則（通商産業省令） | 鉱山保安法に基づく金属鉱山向けの規則。「たい積場」の用語を使った | ― | 青木 2015（検索抜粋）、roppou.mark-point.jp の省令名（検索抜粋） | 【要確認】（制定年と省令番号を一次資料で確かめられていない） |
| 1954（昭和29） | 捨石鉱さいたい積場建設基準 | 流出事故が止まらないため、ようやくたい積場の建設基準が定められ、認可（届出）が義務になった時期とされる。設計震度は0.1〜0.15だったとする資料がある | 堆積場からの流出事故の続発（個別の災害名は未確認） | 青木 2015（検索抜粋）、JAEA 2022（検索抜粋） | 【要旨】。震度の値は【要確認】（1973年の項と食い違う） |
| 1958（昭和33）12月 | 鉱山保安法改正（集積場等の義務の承継） | 鉱業権の移転や集積場の譲渡・放棄の後も、集積場等に係る義務が引き継がれる規定が入った | ― | 中国四国産業保安監督部「逐条解説」（検索抜粋） | 【要旨】（1出典） |
| 1971 | 休廃止鉱山鉱害防止等工事費補助金 | 地方公共団体や義務者が行う鉱害防止事業への補助を創設 | 公害問題の高まり（【推測】） | JICA 報告書（検索抜粋）、磯部 2010（JOGMEC 説明会資料、検索抜粋） | 【要旨】 |
| 1971〜1973ごろ | たい積場の指針（福岡教授の委員会） | 1971年ごろ福岡教授を長とする委員会が指針案づくりを始め、1973年ごろ報告。全たい積場に擬似静的解析を求め、地震係数0.15〜0.25 gを使うとした、と米陸軍工兵隊の報告が伝える | 公害対策の強化の流れ（【推測】） | USACE 1978 来日調査報告（検索抜粋） | 【要旨】【要確認】（日本側の一次資料なし。1954基準の0.1〜0.15と数値が違う） |
| 1973 | 金属鉱業等鉱害対策特別措置法（昭和48年5月1日法律第26号、7月1日施行） | 坑道と捨石・鉱さいの集積場を「特定施設」とし、使用中は鉱害防止積立金、使用後は鉱害防止事業計画の届出などを定める。鉱山保安法と合わせて鉱害を防ぐ | 閉山後の鉱害（休廃止鉱山）への対応 | Wikipedia ja（条文1条の引用あり）；METI 関係資料の検索抜粋 | 【要旨】 |
| 1978 | （災害）伊豆大島近海地震で持越鉱山のたい積場が液状化して決壊 | シアンを含む鉱さいが狩野川へ流出。1号堤は地震中、2号堤は余震後に決壊 | ― | WISE 決壊年表；Wikipedia ja「鉱滓ダム」；USACE 1978（検索抜粋） | 【本文】（WISE） |
| 1980（昭和55）ごろ | 技術指針の改正（液状化の考慮） | 現地調査や試験・解析をもとに、集積場独自の液状化強度の推定方法などが入ったとされる。石原ら（1981）は、持越の鉱さいの繰返し強度が「日本のたい積場設計基準」にある経験式で表せると書く | 1978年 持越の決壊 | 安田進 2023（地盤工学会関東支部資料、検索抜粋）；Ishihara 1984（検索抜粋）；kiso.co.jp（「昭和50年代に制定された建設基準」、検索抜粋） | 【要旨】（基準の本文は未確認） |
| 1992 | 金属鉱業等鉱害対策特別措置法改正（平成4年法律第48号） | 鉱害防止事業基金と指定鉱害防止事業機関の制度を新設 | 義務者が永続的に処理を続ける体制の必要 | Wikipedia ja | 【要旨】 |
| 1994 | 鉱山保安規則（平成6年通産省令第13号） | 規則を一本化。第17章第12節「捨石、鉱さい等の集積又はたい積による鉱害の防止」（817〜829条）があった | ― | Wikipedia ja「鉱山保安規則」 | 【要旨】 |
| 2004 | 鉱山保安法及び経済産業省設置法の一部を改正する法律（平成16年6月9日法律第94号）、鉱山保安法施行規則（省令96号）、鉱業上使用する工作物等の技術基準を定める省令（省令97号） | 国の関与を最小限にし、民間の自主性を主体とする考え方で、リスクマネジメントの手法を法体系に入れた。技術基準は省令で性能的に定め、詳細は技術指針（内規）に置く形になった | 規制緩和・規制改革の流れ（災害がきっかけではない） | 武富 2012；METI「手引書」（検索抜粋）；衆議院 法律第94号（検索抜粋）；中国四国監督部 逐条解説（検索抜粋） | 【本文】（武富）＋【要旨】 |
| 2005（4月1日） | 改正鉱山保安法の施行、鉱山保安規則の廃止 | 自主保安を基本とする制度へ移行。電気事業法（1997）、ガス事業法（2000）に続く | 同上 | 武富 2012；Wikipedia ja「鉱山保安規則」 | 【本文】＋【要旨】 |
| 2005ごろ | 技術基準省令の技術指針（旧版） | 2012年の指針より前にも技術指針があった | ― | METI お知らせ 2005 の技術指針PDF（検索結果の題名のみ） | 【要旨】（中身未確認） |
| 2011 | （災害）東日本大震災で東北の3か所の集積場から流出 | 大谷鉱山（宮城県気仙沼市）の堆積場が液状化し、ヒ素を含む土砂が流出、津波で広がった。運営会社は、当時の基準（レベル1）を満たしていたが揺れが想定を大きく超えたと説明 | ― | Wikipedia ja「大谷鉱山」「鉱滓ダム」；JX金属 休廃止鉱山の管理（検索抜粋）；kiso.co.jp（検索抜粋） | 【要旨】 |
| 2011〜2012 | 集積場管理対策の検討会・研究会 | 経産省に学識者の検討会を置き、原因と復旧を検討。2012年に報告書 | 2011年の流出 | kiso.co.jp（検索抜粋）；安田進 2023（検索抜粋） | 【要旨】【要確認】（会の正式名称が「検討会」と「研究会」で食い違う） |
| 2012（11月30日） | 技術基準を定める省令の技術指針（内規）（20121115商局第4号）制定 | 集積場の耐震性能を、レベル2地震動に対して下流の人家や重要構築物に重大な被害を生じさせないことと定め、そこに至らない滑りや変形は許容する。レベル1相当とレベル2相当の両方で安定を検討する。レベル2の評価はフィルダムや河川堤防の手法を参照し、二次元FEMの動的解析の例も示す。連動型地震の地域では長時間の揺れも検討する。下流に人家などがない場合は大規模地震の評価を省ける条件がある。常時・レベル1の安定解析は安全率1.20以上、設計震度は強震帯0.15・弱震帯0.12。液状化を考える範囲は、表面から20 m以内・浸潤面以下・N値20未満の部分。設計の降水量は100年に1回（石炭の捨石集積場は50年に1回）の最大降水量 | 2011年の流出 | 技術指針 aa814.pdf（複数回の検索抜粋） | 【要旨】（本文未読。数値は抜粋どうしで一致するが原典で要確認） |
| 2012（11月15日）〜2013 | 第5次基本方針（金属鉱業等鉱害対策特別措置法） | 改正指針による一斉点検を行い、対策が要る集積場は早く安定化する | 2011年の流出 | METI 第5次基本方針答申・中間レビュー（検索抜粋） | 【要旨】 |
| 2016 | 熊本地震後の要請 | 耐震対策工事に早く着手するよう要請 | 2016年熊本地震 | METI 中間レビュー資料（検索抜粋） | 【要旨】（1出典） |
| 2021年度末 | 対策の進み具合 | 耐震安定性に問題があった集積場の対策済みは、義務者がいる鉱山で59%、いない鉱山で50% | ― | METI 2022年7月資料（検索抜粋） | 【要旨】 |
| 2022（12月）〜2023（4月） | 第6次基本方針（令和5〜14年度） | 集積場の安定化対策を早く終えることに加え、豪雨などで処理前の坑廃水を放流する場合の環境影響を前もって評価するなど、自然災害へのレジリエンスを強める。答申は、改正指針に合う安定化工事が対象の約半数残っており、集中豪雨や地震が増えていると書く | 集中豪雨の増加（特定の災害名は未確認） | METI 中央鉱山保安協議会答申・概要（検索抜粋） | 【要旨】 |
| 2025（6月） | 豪雨・台風等の風水害に備えた防災態勢強化の依頼 | 通知 | 毎年の豪雨 | METI 鉱山保安ページ（検索抜粋） | 【要旨】（1出典） |
| 2025（7月7日）、2026（6月30日） | 施行規則と技術指針（内規）の一部改正 | 中身は確認できなかった（2025年改正の一部は火薬類取扱所や墜落防止の項目） | ― | METI 鉱山保安ページ、中国四国監督部のX投稿（検索抜粋） | 【要旨】（集積場への影響は未確認） |

「2013年以降の豪雨対策」について：集積場の設計降雨（100年確率）は2012年指針の時点ですでにある（【要旨】技術指針）。2013年以降に豪雨を理由に集積場の基準を改めたという一次資料は見つからなかった。見つかったのは第6次基本方針（2023〜）のレジリエンス強化と2025年の通知だけである。

---

## 4. 海外の規制の年表

| 国・地域 | 年 | 中身（要約） | きっかけの災害 | 出典 | 確認度 |
|---|---|---|---|---|---|
| チリ | 1965 | （災害）La Ligua 地震で多数の尾鉱ダムが液状化して決壊。El Cobre の新旧ダムから計約225万m³が流れ、約12 km下の El Cobre の町を埋めた。死者は200人超 | ― | WISE 決壊年表；Wikipedia en「1965 La Ligua earthquake」 | 【本文】（WISE）。死者数は【要確認】（WISE「200人超」、別資料「200〜350人」、Wikipedia「350〜400人」） |
| チリ | 1970 | 最高令第86号（DS86）「尾鉱ダムの建設と運用の規則」。上流式を受け入れられない方法とした | 1965年 El Cobre ほか | WISE 尾鉱ダム安全ページ；Espinace ら（検索抜粋）；チリ鉱業省 2021 国家計画（検索抜粋） | 【本文】（WISE）＋【要旨】。【要確認】：DS86 が上流式を全面禁止したとする資料と、例外つきで制限しただけで全面禁止は2007年とする資料がある |
| チリ | 2006署名・2007年4月11日公布 | 最高令第248号（DS248）「尾鉱堆積施設の設計・建設・運用・閉鎖の事業承認の規則」。上流式の使用を明文で禁止し、DS86 を廃止 | ― | DS248 本文の検索抜粋（consejominero.cl、sonami.cl）；Reuters 系記事（検索抜粋） | 【要旨】（本文は開けず） |
| チリ | 2019〜2021 | 鉱業省の作業部会で DS248 の改正を議論（2019年9月〜）。2021年3〜5月に改正案の意見募集（日常運用の追跡の仕組み、尾鉱の再処理など） | 2019年 Brumadinho（【推測】） | JOGMEC（検索抜粋）；BCN Res. Exenta 1295/2021；Induambiente（検索抜粋） | 【要旨】 |
| チリ | 2024 | DS248 に代わる新しい規則案の意見募集（Res. Exenta 1706、2024年7月2日、官報7月5日。募集は7月8日〜8月12日）。新しい堆積方法や既存施設からの尾鉱の取り出しへの対応を含む。公布されたかは確認できなかった | 国際基準への合わせ込み | BCN；官報；地方紙（検索抜粋） | 【要旨】 |
| ブラジル | 2015・2019 | （災害）2015年 Fundão、2019年1月25日 Brumadinho（Feijão B1、上流式） | ― | damfailures Feijão | 【本文】 |
| ブラジル（連邦・ANM） | 2019年2月15日 | ANM 決議第4号。上流式ダムへの予防措置（2022年8月15日までの廃止など）。のちに第13号で廃止 | Brumadinho | ANM 決議4号の掲載ページ（検索抜粋）；Machado Meyer（検索抜粋） | 【要旨】 |
| ブラジル（連邦・ANM） | 2019年8月8日（官報8月12日） | ANM 決議第13号。全国で上流式の嵩上げを禁止。廃止（descaracterização）の期限をため込み量で分け、1,200万m³以下は2022年9月15日、1,200万〜3,000万m³は2025年9月15日、3,000万m³超は2027年9月15日 | Brumadinho | ANM 決議13号（検索抜粋）；ANM 四半期報告 2021・2023（検索抜粋） | 【要旨】 |
| ブラジル（連邦法） | 2020年9月30日 | 法律第14.066号（国家ダム安全政策 法律12.334/2010 の改正）。上流式による建設と嵩上げを禁止。上流式ダムの廃止を2022年2月25日までに終えること（技術的に無理な場合は延長あり）。罰金は最大10億レアル | Brumadinho | 下院の法令データベース、大統領府の発表、法律事務所の解説（いずれも検索抜粋） | 【要旨】【要確認】（連邦法の期限2022年2月25日と ANM 決議13号の量別期限が違う、と解説自身が指摘） |
| ブラジル（ミナスジェライス州） | 2019年2月25日 | 州法第23.291号（「泥の海を二度と」法）。上流式ダムの運用・拡張の環境許可を出さない。稼働中の上流式は3年以内に別技術へ移り廃止、休止中のものも廃止義務 | Brumadinho（と2015年 Fundão） | 州議会の法令ページ・ニュース；FEAM 決議2.784/2019（検索抜粋） | 【要旨】【要確認】（法の公布から3年なら2022年2月25日だが、FEAM と州の広報は「2021年2月25日まで」と書く） |
| ブラジル | 2026年11月時点 | ミナスジェライス州の上流式ダムは54基から25基に減り、29基の廃止が完了 | ― | Itabira Online 2026-11-19（検索抜粋） | 【要旨】（1出典） |
| ブラジル | ― | Wikipedia は「州内の約50基を2035年までに廃止」と書き、Vale 社は2035年までに上流式を全廃する目標を持つ | ― | Wikipedia en「Tailings dam」；damfailures Feijão | 【要旨】＋【本文】 |
| カナダBC州 | 2014年8月4日 | （災害）Mount Polley の尾鉱施設が決壊 | ― | damfailures Mount Polley | 【本文】 |
| カナダBC州 | 2014〜2015 | 主任鉱山監督官が州内の全尾鉱施設の点検と第三者審査を命令。堤の下に Mount Polley と同じような基礎材料がないかの確認も命令。独立専門家委員会（Morgenstern, Vick, Van Zyl、2015年1月）は7つの勧告（最良の利用可能技術、企業統治、独立審査会、定量的な性能目標、技術者の実務と指針の強化など） | Mount Polley | damfailures Mount Polley；Gowling WLG（検索抜粋） | 【本文】＋【要旨】 |
| カナダBC州 | 2016年7月 | 「BC州鉱山の保健・安全・修復規程」第10部の改正。尾鉱施設ごとの Engineer of Record、独立尾鉱審査会（ITRB）などを求める。州は7勧告に対応したとする。鉱山法の罰則も強化。技術者団体（EGBC）は基礎調査の実務指針を作り、EOR の役割を明確にした | Mount Polley | BC州政府の勧告実施表（2021年改訂、検索抜粋）；damfailures Mount Polley | 【要旨】＋【本文】。批判として、最良技術の書き方が委員会の勧告より弱いという意見がある（MiningWatch、検索抜粋） |
| オーストラリア（ANCOLD） | 2012年5月 | ANCOLD「尾鉱ダムの指針（計画・設計・建設・運用・閉鎖）」。法令ではなく学会の指針で、州の規制が参照する。決壊時の影響区分が High/Extreme の場合、最大設計地震は年超過確率1/10,000 | ― | ANCOLD 2019 補遺；論文の検索抜粋 | 【要旨】 |
| オーストラリア（ANCOLD） | 2019年7月（改訂1） | 地震荷重を ANCOLD 2019 地震指針に合わせ、静的液状化の扱いを加えた補遺。High/Extreme では専門家チームによる第三者審査を考えるよう求める。2024/25年の年報では GISTM を踏まえた大幅改訂を進めている | 静的液状化による海外の決壊（Fundão 2015、Brumadinho 2019 など。【推測】） | ANCOLD 2019 補遺 PDF（検索抜粋）；ANCOLD 年報 2018/19・2024/25（検索抜粋） | 【要旨】。「上流式を禁止」とする二次資料の抜粋は文が崩れており【要確認】 |
| EU | 2006年3月15日 | 鉱業廃棄物指令 2006/21/EC。重大事故のおそれがある施設を「カテゴリーA」とし、重大事故防止方針などを求める（Seveso 指令の対象施設は除く）。加盟国の国内法化の期限は2008年5月1日だったが、ほぼすべての国が遅れた | 1998年 Aznalcóllar、2000年 Baia Mare | 欧州議会 実施報告 2017；欧州委員会 2016年報告；IEEP；ecologic（いずれも検索抜粋） | 【要旨】 |
| 中国 | 2006、2011 | 「尾矿库安全监督管理规定」（2006年制定、2011年改正）。安全現状評価を3年に1回以上。上流式の堤が最終設計高さの1/2〜2/3に達したら、堤体を全面調査し安定性を専門に評価する | 2008年 襄汾（277人）（2011年改正との結びつきは【推測】） | 司法部の法令ページ（検索抜粋） | 【要旨】 |
| 中国 | 2005 | 業界標準「尾矿库安全技术规程」AQ2006-2005 | ― | 検索結果の題名のみ | 【要確認】（本文未確認） |
| 中国 | 2020年3月 | 「防范化解尾矿库安全风险工作方案」（应急〔2020〕15号、応急管理部など7部門）。下流1 km以内に住民や重要施設がある「头顶库」を重点に、その新設と嵩上げを禁止。下流1 km以内に人の集まる施設を新しく置かない。新しい4等・5等の尾矿库は一度に堤を造る方式（一次建坝）に限る。総堤高200 m超の新設や長江・黄河の本流岸近くの新設も禁じる。尾矿库の総数を抑える | 2008年 襄汾など（【推測】） | 中国政府網・応急管理部の掲載ページ、同部の記者会見（いずれも検索抜粋） | 【要旨】。上流式そのものを全面禁止したかは確認できなかった |
| 中国 | 2025年11月 | 「尾矿库安全监督管理规定」改正の意見募集稿 | ― | 国家鉱山安全監察局（検索抜粋） | 【要旨】（1出典） |
| 国際（ICOLD） | 1982〜2022 | 尾鉱ダムの Bulletin を多数出している（下の表） | 各時代の決壊 | 下の表 | ― |
| 国際（GISTM） | 2020年8月 | 下の5節 | Brumadinho | 5節 | 【要旨】 |

### ICOLD の尾鉱ダム関係 Bulletin

| 番号 | 題名（要約） | 年 | 出典 | 確認度 |
|---|---|---|---|---|
| 44 | 尾鉱ダムの文献目録 | 未確認 | MDPI 総説、Scribd の索引（検索抜粋） | 【要旨】【要確認】（45番が目録とする資料もある） |
| 45 | 尾鉱ダムと捨石堆積の手引き | 1982（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 74 | 尾鉱ダムの安全の指針 | 1989（【推測】） | MDPI 総説（検索抜粋） | 【要旨】 |
| 97 | 尾鉱ダムの排水の設計 | 1994（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 98 | 尾鉱ダムと地震 | 1995（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 101 | 尾鉱ダムの輸送・放流・上澄み排水 | 1995（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 103 | 尾鉱ダムと環境 | 1996（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 104 | 尾鉱ダムの監視 | 1996（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 106 | 尾鉱ダムの設計・建設・利用・修復の手引き（UNEPと共同） | 1996（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 121 | 尾鉱ダム：危険な事象のリスク（過去の経験の教訓）。221件の事故を集め、対策例を示す（UNEPと共同） | 2001 | WISE 尾鉱ダム安全ページ | 【本文】 |
| 139 | 尾鉱ダムの安全の改善（管理・設計・運用・閉鎖の要点）。経営陣の役割を強調 | 2011 | 検索抜粋（複数） | 【要旨】 |
| 153 | 持続可能な設計と閉鎖後の性能 | 2013（【推測】） | tailings.info（検索抜粋） | 【要旨】 |
| 181 | 尾鉱ダムの設計：技術の更新。粒径と塑性による尾鉱の分類の枠組みを含む | 2020〜2023 | Klohn 掲載の B194 の引用（2021）、世界銀行（2020年の先行版）、Routledge（2023年） | 【要旨】【要確認】（年が資料で違う） |
| 194 | 尾鉱ダムの安全。計画から閉鎖までの安全な実務。各国の規則を補う位置づけ | 2022〜2024 | Klohn 掲載の先行版（2022年11月16日提出）、Routledge（2024年12月31日）、UNECE 2023 発表（検索抜粋） | 【要旨】【要確認】（年が資料で違う） |

ICOLD の公式出版一覧のページ（icold-cigb.org）は開けたが、一覧はスクリプトで読み込む作りで、番号と年を取り出せなかった。

---

## 5. GISTM の要点

- 名前：Global Industry Standard on Tailings Management（尾鉱施設管理の国際業界規格）。2020年8月に公表（【要旨】ICMM の GISTM ページ、Mongabay 2020、Wikipedia en「Tailings」）。
- 作った組織：国際金属・鉱業評議会（ICMM）、国連環境計画（UNEP）、責任投資原則（PRI）が共同で招集した Global Tailings Review（【要旨】ICMM、Wikipedia en「Tailings」）。
- きっかけ：2019年1月の Brumadinho（Feijão B1）の決壊（【要旨】JOGMEC 2020年8月の記事、Wikipedia en「Tailings」）。
- 構成：6つのトピック、15の原則、77の監査できる要求事項。付属書に用語集、決壊時の影響区分の表、役割と文書の一覧がある（【要旨】ICMM、GTMI 掲載の規格本文の抜粋、CASRAI）。JOGMEC の記事の抜粋は「8つのトピック」と読めるが、ほかの資料はすべて6つで、要約の誤りとみられる（【要確認】）。
- 6つのトピック：I 影響を受ける地域社会、II 統合された知識基盤、III 施設の設計・建設・運用・監視、IV 管理とガバナンス、V 緊急対応と長期の復旧、VI 情報公開とアクセス（【要旨】GISTM 本文の抜粋と解説ブログ。IV〜VI の名称は抜粋で一部しか確かめられていない）。
- 影響区分：要求事項4.1で、下流の条件から決壊時の影響区分を決め、最も重い区分を選ぶ。区分は Low から Extreme までの5段階とする資料がある。後でより上の区分に上げられることを示すよう求める（【要旨】GISTM 本文の抜粋、Knight Piésold 2021）。
- 体制：責任を負う経営幹部（Accountable Executive）、責任技術者（Engineer of Record）を置く。影響区分が Very High と Extreme の施設では、Accountable Executive に報告する独立尾鉱審査会（ITRB）を置く（要求事項10.6）（【要旨】GISTM 本文の抜粋）。
- 地域社会：人権のデュー・ディリジェンスで、施設とその決壊で最も危険にさらされる人を特定し対処する（【要旨】Wikipedia en「Tailings」が GISTM を引用）。
- 実施期限：ICMM 加盟企業は、Extreme と Very High の施設を2023年8月までに、規格に適合させると約束した（【要旨】解説ブログ）。それ以外の施設は2025年8月まで、という期限は検索抜粋では確かめられなかった（【推測】）。
- 適合の確認：2021年5月に ICMM が「適合性プロトコル」とグッドプラクティスガイドを公表（【要旨】JOGMEC 2021年5月の記事、ICMM）。
- 広がり：カナダ鉱業協会（MAC）は2021年4月に指針を改め、会員に GISTM と同等以上を求めた（【要旨】JOGMEC 2021年4月の記事）。Vale は Brumadinho のあと GISTM を採用（【本文】damfailures Feijão）。ANCOLD は GISTM を踏まえた改訂を進めている（【要旨】ANCOLD 年報 2024/25）。
- 批判：GISTM には上流式ダムの廃止や新設の禁止を促す仕組みがない（【要旨】Mongabay 2020）。
- 遵守の実績（2025年8月に Extreme・Very High の8割超が完全適合）は1つの二次資料だけで、裏が取れていない（【要確認】CASRAI）。

日本との関係（【推測】）：GISTM は業界の自主規格で、国内法令ではない。日本の技術指針の「レベル2地震動で下流に重大な被害を生じさせない」という考え方は、GISTM の影響区分の考え方と方向は近いが、区分の段階や独立審査会の仕組みは国内法令にない。

---

## 6. 【要確認】の一覧

| 項目 | 何と何が食い違うか・何が足りないか |
|---|---|
| 鉱さい・鉱滓の意味 | 法令は選鉱尾鉱も「鉱さい」と呼ぶ（金属鉱業等鉱害対策特別措置法）。EICネットの用語集は乾式製錬の溶融物（スラグ）と定義。Wikipedia ja「鉱滓ダム」は「スラグ（スライム）」と混ぜて書く |
| 中盛式 | 語の使用例が見つからない。TD研究所は「センターライン式」を使う |
| 内盛式＝上流式 | TD研究所と企業開示の使い方からの対応づけで、国の資料で明記したものは見つからない |
| 1954年基準の設計震度と1973年ごろの指針 | JAEA 資料は1954年の「捨石鉱さいたい積場建設基準」の設計震度を0.1〜0.15とする。USACE 1978 報告は1973年ごろの指針で地震係数0.15〜0.25 g とする。2012年指針は強震帯0.15・弱震帯0.12 |
| 金属鉱山等保安規則の制定年 | 1949年ごろと見られるが、省令番号と年を一次資料で確かめていない |
| 1980年の改正 | 「技術指針の改正」（安田 2023）、「昭和50年代に制定された建設基準」（kiso.co.jp）、「Japanese Design Code」（Ishihara 1984 の抜粋）と呼び方が違い、文書名と年月が特定できない |
| 2011年後の会の名称 | 「集積場管理対策検討会」（kiso.co.jp）と「集積場管理対策研究会」（安田 2023） |
| 2012年技術指針の数値 | 安全率1.20以上、設計震度0.15/0.12、液状化範囲（20 m以内・浸潤面以下・N値20未満）、降水量100年確率は、すべて検索抜粋による。原典で確かめていない |
| El Cobre の死者 | WISE「200人超」、二次資料「200〜350人」、Wikipedia「350〜400人」 |
| チリ DS86 の中身 | 上流式を全面禁止したとする資料と、例外つきの制限で全面禁止は DS248（2007）からとする資料 |
| ブラジルの廃止期限 | 連邦法14.066/2020 は2022年2月25日、ANM 決議13/2019 は量別に2022・2025・2027年 |
| ミナスジェライス州法の期限 | 公布から3年なら2022年2月25日、州の FEAM と広報は2021年2月25日 |
| ANCOLD と上流式 | 「上流式を禁止」とする二次資料の抜粋は文が崩れている。ANCOLD は指針で法令ではない |
| ICOLD Bulletin 44/45、181、194 の年と題名 | 資料で年と題名が違う |
| GISTM のトピック数 | JOGMEC 記事の抜粋は8、ほかは6 |
| GISTM の遵守実績 | 1つの二次資料だけ |

---

## 7. 参考文献

確認度は、その資料をどう読んだかを示す。

### 国内

- 荒木 1977：荒木忍（1977）「鉱山保安法成立の頃」『安全工学』16(6), 411. https://www.jstage.jst.go.jp/article/safety/16/6/16_411/_pdf 【本文】（スキャン版を自分でOCRし、1ページ目だけ読めた。年は本文の「鉱業条例から87年前」から推定）
- 武富 2012：武富（2012）「行政の立場から見た産業安全」『安全工学』51(6), 386. https://www.jstage.jst.go.jp/article/safety/51/6/51_386/_pdf/-char/ja 【本文】
- 青木 2015：青木達也（2015）「鉱山に関する法規の変遷と足尾銅山の堆積場の歴史的位置づけ」『土木史研究 講演集』35. http://library.jsce.or.jp/jsce/open/00902/2015/35-0031.pdf 【要旨】（開けなかった：library.jsce.or.jp）
- 技術基準省令：鉱業上使用する工作物等の技術基準を定める省令（平成16年経済産業省令第97号）。条文の抜粋は https://elaws.jp/416M60000400097 ほか 【要旨】（e-Gov は開けなかった）
- 技術指針 2012：経済産業省「鉱業上使用する工作物等の技術基準を定める省令の技術指針（内規）」（20121115商局第4号、2012年11月30日制定、最終改正2025年7月）. https://www.meti.go.jp/policy/tsutatsutou/tuuti1/aa814.pdf ／ https://www.meti.go.jp/policy/safety_security/industrial_safety/sangyo/mine/hourei/kouzan_gijutsushishin.pdf 【要旨】（開けなかった：www.meti.go.jp が403）
- 技術指針 2005：経済産業省「鉱業上使用する工作物等の技術基準を定める省令の技術指針」（2005年ごろ）. https://www.meti.go.jp/policy/safety_security/industrial_safety/oshirase/2005/files/170427-1.pdf 【要旨】（題名のみ）
- 工事計画関係：経済産業省「鉱山保安法第13条（工事計画）…」. https://www.meti.go.jp/policy/tsutatsutou/tuuti1/aa817.pdf 【要旨】
- 逐条解説：中国四国産業保安監督部「第2編 逐条解説」. https://www.safety-chugoku.meti.go.jp/mine/law/kaisetsu1.pdf 【要旨】（開けなかった）
- METI 手引書：経済産業省「鉱山保安マネジメントシステム導入の手引書」（2025年4月改訂）. https://www.meti.go.jp/policy/safety_security/industrial_safety/sangyo/mine/files/tebikisyo.pdf 【要旨】
- 衆議院 法律第94号：「鉱山保安法及び経済産業省設置法の一部を改正する法律」（2004）. https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15920040609094.htm 【要旨】（開けなかった）
- METI 基本方針資料：経済産業省「特定施設に係る鉱害防止事業の実施に関する基本方針」第5次答申（2012）、中間レビュー（2018）、第5次実施状況（2022）、第6次答申（2022）・概要（2023）、取組状況（2024〜2026）. https://www.meti.go.jp/shingikai/hoankyogikai/pdf/028_03_00.pdf ／ https://www.meti.go.jp/shingikai/hoankyogikai/pdf/032_02_01.pdf ／ https://www.meti.go.jp/policy/safety_security/industrial_safety/sangyo/mine/seisaku/pdf/20230417_01-1.pdf ほか 【要旨】
- METI 鉱山保安ページ：https://www.meti.go.jp/policy/safety_security/industrial_safety/sangyo/mine/2017_newpage/index.html 【要旨】
- 磯部 2010：磯部隆（2010）「我が国の鉱害防止施策について」JOGMEC 鉱害環境情報交換会. https://mric.jogmec.go.jp/kouenkai_index/2010/briefing_100824_1.pdf 【要旨】
- JICA 報告書：JICA「第4章 その他 4-1 日本の休廃止鉱山の鉱害防止施策」. https://openjicareport.jica.go.jp/pdf/11928710_02.pdf 【要旨】（開けなかった）
- 安田 2023：安田進（2023）「災害に学び防災に生かす（鉱さい集積場の被害調査ほか）」地盤工学会関東支部. https://jibankantou.jp/report/pdf/20230929jiotekukataribe.pdf 【要旨】（開けなかった）
- JAEA 2022：日本原子力研究開発機構（2022）「鉱さいたい積場措置に向けた取組み」第23回鉱山跡措置技術委員会資料. https://www.jaea.go.jp/04/zningyo/kou23-03.pdf 【要旨】
- kiso.co.jp：基礎地盤コンサルタンツ「休廃止鉱山集積場耐震化」. https://www.kiso.co.jp/services/earthquake-resistant/abolition-mine.html 【要旨】（開けなかった）
- JX金属：JX金属「休廃止鉱山の管理」. https://www.nmm.jx-group.co.jp/sustainability/social/mine.html 【要旨】
- TD研究所：TD研究所「かん止堤の築堤方法」「たい積場概要」ほか. https://tdlabo.com/summary/embankment/ 【要旨】（開けなかった：tdlabo.com）
- JIS M 0102：日本産業規格 JIS M 0102:2000「鉱山用語」（規格情報サイト）. https://kikakurui.com/m/M0102-2000-01.html 【要旨】（開けなかった）
- EIC：EICネット 環境用語集「鉱さい」. https://www.eic.or.jp/ecoterm/index.php?act=view&serial=794 【要旨】
- コトバンク「尾鉱」：https://kotobank.jp/word/%E5%B0%BE%E9%89%B1-119475 【要旨】
- Wikipedia ja：「鉱滓ダム」「鉱山保安法」「鉱山保安規則」「金属鉱業等鉱害対策特別措置法」「大谷鉱山 (宮城県)」. https://ja.wikipedia.org/ 【要旨】（本文は読んだが、ルールにより要旨扱い）
- 企業開示資料：国内鉱山会社のテーリングダム（鉱さい集積場）開示資料。嵩上げ方式の欄で「内盛式」「基礎堤のみ」を使用 【要旨】（施設名を含むため URL を記さない）
- USACE 1978：U.S. Army Corps of Engineers（1978）"Visit to Japan to observe damage which occurred during the Near Izu Oshima earthquakes, January 14 and 15, 1978". Wikimedia Commons 掲載 PDF 【要旨】（開けなかった：upload.wikimedia.org）
- Ishihara 1980：Ishihara, K., Troncoso, J., Kawase, Y., Takahashi, Y.（1980）"Cyclic strength characteristics of tailings materials", Soils and Foundations 20(4), 127–142. https://www.jstage.jst.go.jp/article/sandf1972/20/4/20_4_127/_article 【要旨】（PDFは取得したがスキャン版でOCRを打ち切った）
- Ishihara 1984：Ishihara, K. et al.（1984）"Post-earthquake failure of a tailings dam due to liquefaction of pond deposit", Int. Conf. Case Histories in Geotechnical Engineering. https://scholarsmine.mst.edu/cgi/viewcontent.cgi?article=1071&context=icchge 【要旨】（開けなかった）

### 海外・国際

- EPA 1994：U.S. EPA Office of Solid Waste（1994）"Technical Report: Design and Evaluation of Tailings Dams", EPA 530-R-94-038. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000EF89.txt 【本文】
- damfailures Mount Polley：ASDSO Lessons Learned "Mount Polley Tailings Storage Facility (Canada, 2014)". https://damfailures.org/case-study/mount-polley-tailings-storage-facility-canada-2014 【本文】
- damfailures Feijão：ASDSO Lessons Learned "Feijão Dam B-1 (Brazil, 2019)". https://damfailures.org/case-study/feijao-dam-b-1-brazil-2019 【本文】
- WISE 安全：WISE Uranium Project "Safety of Tailings Dams". https://www.wise-uranium.org/mdas.html 【本文】
- WISE 年表：WISE Uranium Project "Chronology of major tailings dam failures (from 1960)"（2026-12-10更新）. https://www.wise-uranium.org/mdaf.html 【本文】
- Morgenstern 2015：Morgenstern, N.R., Vick, S.G., Van Zyl, D.（2015）"Independent Expert Engineering Investigation and Review Panel: Report on Mount Polley Tailings Storage Facility Breach", Government of British Columbia, 147p. 【要旨】（damfailures の書誌と要約のみ）
- BC州実施表：Government of BC（2021改訂）"Update on Implementation of Recommendations"（Mount Polley）. https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/mineral-exploration-mining/documents/directives-alerts-incidents/mount-polley-incident-page/23_-_mp_recommendationstable_updated_august_2021.pdf 【要旨】
- Gowling WLG 2016："B.C.'s mining law undergoes significant changes". https://gowlingwlg.com/en/insights-resources/articles/2016/b-c-s-mining-law-undergoes-significant-changes 【要旨】
- MiningWatch：CSP2 "Comments on the Code Review Changes to Part 10". https://miningwatch.ca/sites/default/files/comments-on-the-code-review-changes-to-part-10-mine-health-safety-and-reclamation-code_0.pdf 【要旨】
- DS248：Ministerio de Minería de Chile, Decreto Supremo 248（2006、2007年4月11日公布）. https://consejominero.cl/wp-content/uploads/2019/11/DTO-248_11-ABR-2007.pdf 【要旨】（開けなかった）
- Espinace：Espinace, R. et al. "Failures of sand tailings dams in a highly seismic country". https://www.researchgate.net/publication/263247119 【要旨】
- Chile 2021 計画：Ministerio de Minería（2021）"Plan Nacional de Depósitos de Relaves para una Minería Sostenible". https://www.minmineria.gob.cl/media/2021/05/Plan_Nacional_de_Despositos_de_Relaves_para_una_Mineria_Sostenible_2021_old.pdf 【要旨】（開けなかった）
- BCN 2021・2024：Biblioteca del Congreso Nacional, Resolución 1295 EXENTA（2021）https://www.bcn.cl/leychile/navegar?i=1158494 ／ Resolución 1706 EXENTA（2024）https://www.bcn.cl/leychile/navegar?i=1204711 【要旨】
- ANM 4/2019・13/2019：Agência Nacional de Mineração, Resolução nº 4（2019-02-15）https://www.gov.br/anm/pt-br/assuntos/barragens/resolucao-no-4-de-15-de-fevereiro-de-2019 ／ Resolução nº 13（2019-08-08）https://www.gov.br/anm/pt-br/assuntos/barragens/resolucao-anm-no-13-de-8-de-agosto-de-2019.pdf 【要旨】
- ANM 四半期報告：ANM "Report trimestral descaracterização de barragens a montante"（2021-11、2023-02）. https://www.gov.br/anm/pt-br/assuntos/barragens/boletim-de-barragens-de-mineracao/arquivos/report-trimestral-fevereiro-2023.pdf 【要旨】
- Lei 14.066：Brasil, Lei nº 14.066, de 30 de setembro de 2020. https://www2.camara.leg.br/legin/fed/lei/2020/lei-14066-30-setembro-2020-790691-publicacaooriginal-161590-pl.html 【要旨】（開けなかった）
- Lei MG 23.291：Minas Gerais, Lei nº 23.291, de 25/02/2019. https://www.almg.gov.br/legislacao-mineira/texto/LEI/23291/2019/ 【要旨】
- FEAM 2.784：FEAM Resolução nº 2.784（2019-03-21）. https://www.snirh.gov.br/ 掲載 PDF 【要旨】
- Itabira Online 2026：「Minas Gerais conclui descaracterização de 29 barragens…」(2026-11-19) 【要旨】
- ANCOLD 2019 補遺：ANCOLD（2019）"Guidelines on Tailings Dams – Addendum July 2019". https://www.ancold.org.au/wp-content/uploads/2019/10/Tailings-Guideline-Addendum-July-2019_v2.pdf 【要旨】
- ANCOLD 年報：ANCOLD Annual Report 2018/19、2024/25. 【要旨】
- EU 指令：Directive 2006/21/EC on the management of waste from extractive industries. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32006L0021 【要旨】
- 欧州議会 2017：European Parliament "Report on implementation of the Mining Waste Directive (2006/21/EC)" A8-0071/2017. https://www.europarl.europa.eu/doceo/document/A-8-2017-0071_EN.html 【要旨】
- 欧州委員会 2016：COM(2016) 553. https://eur-lex.europa.eu/legal-content/en/ALL/?uri=CELEX:52016DC0553 【要旨】
- 中国 規定：国家安全生产监督管理总局「尾矿库安全监督管理规定」（2011改正）. https://www.moj.gov.cn/pub/sfbgw/flfggz/flfggzbmgz/201109/t20110920_145062.html 【要旨】
- 中国 2020 方案：应急管理部等「防范化解尾矿库安全风险工作方案」应急〔2020〕15号. https://www.gov.cn/zhengce/zhengceku/2020-03/24/content_5494834.htm ／ 記者会見 https://www.gov.cn/zhengce/2020-03/21/content_5493890.htm 【要旨】
- 中国 2025 意見稿：国家矿山安全监察局「尾矿库安全监督管理规定（征求意见稿）」. https://www.chinamine-safety.gov.cn/zfxxgk/fdzdgknr/zqyj_01/202511/W020251104695033450265.pdf 【要旨】
- GISTM：ICMM, UNEP, PRI（2020）"Global Industry Standard on Tailings Management". https://globaltailingsreview.org/wp-content/uploads/2020/08/global-industry-standard-on-tailings-management.pdf 【要旨】（開けなかった：globaltailingsreview.org が接続途中で切れた）
- ICMM GISTM ページ：https://www.icmm.com/our-principles/gistm 【要旨】
- Mongabay 2020："Mining industry releases first standard to improve safety of waste storage". https://news.mongabay.com/2020/08/industry-releases-first-standard-to-improve-safety-of-mine-waste-storage/ 【要旨】
- CASRAI：「GISTM Requirements, Audit & Compliance Guide」. https://casrai.org/guides/gistm 【要旨】
- Knight Piésold 2021：Grant-Stuart, D. et al.（2021）"Advances in ensuring tailings dam safety", SANCOLD. 【要旨】
- JOGMEC 記事：JOGMEC 金属資源情報 ニュース・フラッシュ（2020-08-12 GISTM、2021-04-12 MAC、2021-05-14 適合性プロトコル、2021-05-21 ブラジル ANM、2017-10-31 ANCOLD）. https://mric.jogmec.go.jp/news_flash/20200812/127016/ ほか 【要旨】（開けなかった：journal.jogmec.go.jp へ転送され拒否）
- ICOLD Bulletin 一覧：tailings.info "Tailings Storage Guidelines and Standards" https://www.tailings.info/knowledge/guidelines.htm ／ MDPI Minerals 14(6) 551（2024）"A Review of Tailings Dam Safety Monitoring Guidelines and Systems" https://www.mdpi.com/2075-163X/14/6/551 ／ ICOLD B194 先行版 https://klohn.com/wp-content/uploads/B194-ICOLD-Tailings-Dam-Safety.pdf 【要旨】（MDPI は Access Denied）
- Wikipedia en：「Tailings dam」「Tailings」「1965 La Ligua earthquake」「Brumadinho dam disaster」. https://en.wikipedia.org/ 【要旨】（本文は読んだが要旨扱い）

---

## 8. 埋まらなかったこと

| 項目 | 状況 | 手に入る場所 |
|---|---|---|
| 技術指針（内規）2012 の本文（第25章 集積場）と、内盛式・外盛式・基礎堤の公式の定義 | www.meti.go.jp が全ページ403、産業保安監督部のサイトも開けず、検索抜粋のみ | 経済産業省 鉱山保安ページ（ブラウザで開く）、各産業保安監督部の「鉱山保安法関係法令集」、セッションの通信設定で meti.go.jp と safety-*.meti.go.jp を許可する |
| 技術基準省令と鉱山保安法の条文 | e-Gov 法令（laws.e-gov.go.jp）が開けない | e-Gov 法令検索 |
| 金属鉱山等保安規則（1949ごろ）の条文と制定年 | 見つからなかった | 国立国会図書館（官報、鉱山保安法令集の旧版）、通商産業省『鉱山保安年報』 |
| 1954年「捨石鉱さいたい積場建設基準」の原文 | 見つからなかった。名称と設計震度は二次資料の抜粋のみ | 国立国会図書館（通商産業省の通達集、『鉱山保安法令集』昭和30年代版）、日本鉱業協会 |
| 1973年ごろの指針（福岡委員会）と1980年の液状化を入れた改正の原文 | 見つからなかった | 国立国会図書館、日本鉱業協会、『日本鉱業会誌』『資源と素材』の当時の記事、石原研而ほか（1981）の引用元 |
| 2011年後の検討会（研究会）報告書（2012） | 名称すら食い違い、報告書は開けず | 経済産業省 鉱山・火薬類監理官付、国立国会図書館 |
| 2013年以降の豪雨対策としての集積場基準の改正 | 一次資料は見つからず。第6次基本方針と2025年の通知のみ | 経済産業省 中央鉱山保安協議会の議事録・資料 |
| 「中盛式」の用例と定義 | 見つからなかった | 鉱山保安法関係法令集、日本鉱業協会の技術資料、大学の資源工学の教科書 |
| スライム・サンドの国内一次資料での定義 | TD研究所（開けず）と英語資料のみ | 技術指針本文、JIS M 0102（日本産業標準調査会の JIS 検索で閲覧） |
| JIS M 0102 鉱山用語の本文 | kikakurui.com が開けない | 日本産業標準調査会（JISC）の JIS 検索、図書館 |
| 青木 2015（土木史研究）の本文 | library.jsce.or.jp が開けない | 土木学会附属土木図書館のデジタルアーカイブ |
| チリ DS86 の原文 | 見つからなかった | チリ国会図書館 BCN（Ley Chile）、Sernageomin |
| チリ DS248 の本文と新規則の公布状況 | consejominero.cl、minmineria.gob.cl が開けない | BCN（Ley Chile）、チリ官報、Sernageomin |
| ブラジルの法令本文（14.066/2020、州法23.291/2019、ANM 決議） | camara.leg.br などが開けない | 大統領府 planalto.gov.br、ANM、ミナスジェライス州議会 |
| Mount Polley 専門家委員会報告の本文と BC 州規程第10部 | 開けず、damfailures の要約のみ | BC州政府サイト、mountpolleyreviewpanel.ca |
| ANCOLD 指針の本文 | 有料（ANCOLD で購入） | ANCOLD、大学図書館 |
| EU 指令 2006/21/EC の本文 | eur-lex は試していない（許可リスト外） | EUR-Lex |
| 中国の規定・AQ2006-2005 の本文 | 許可リスト外のため試していない | 応急管理部、国家鉱山安全監察局、国家標準の全文データベース |
| ICOLD Bulletin の正式な番号・題名・年 | ICOLD のページは開けたが一覧を取り出せず。本文は有料 | ICOLD 本部・日本大ダム会議（JCOLD）、Routledge/CRC の ICOLD Bulletins シリーズ |
| GISTM の本文 | globaltailingsreview.org が接続途中で切れた | globaltailingsreview.org、ICMM、GTMI（thegtmi.org） |

このセッションで開けなかったサイト（通信の設定で拒否、またはサーバー側で拒否）：www.meti.go.jp（403）、safety-hokkaido / safety-kyushu / safety-chugoku の各 meti.go.jp、laws.e-gov.go.jp、www.shugiin.go.jp、openjicareport.jica.go.jp、library.jsce.or.jp、journal.jogmec.go.jp（mric.jogmec.go.jp の転送先）、atomica.jaea.go.jp、rdreview.jaea.go.jp、kikakurui.com、tdlabo.com、jibankantou.jp、www.kiso.co.jp、www.tengas.gr.jp、globaltailingsreview.org（接続切れ）、www.mdpi.com（Access Denied）、archive.epa.gov、stacks.cdc.gov、apps.dtic.mil、scholarsmine.mst.edu、upload.wikimedia.org、consejominero.cl、www.minmineria.gob.cl、web.igme.es、www2.camara.leg.br。
