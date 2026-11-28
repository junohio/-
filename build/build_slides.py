# -*- coding: utf-8 -*-
"""slides.pptx を作る。ノートは 原稿.md から読み込む。
使い方: python3 build/build_slides.py
"""
import re, sys, zipfile, shutil, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "slides.pptx")
FONT = "ＭＳ ゴシック"

BLACK = RGBColor(0, 0, 0)
DARK = RGBColor(0x40, 0x40, 0x40)
GRAY = RGBColor(0x80, 0x80, 0x80)
LINE = RGBColor(0xA6, 0xA6, 0xA6)
FRAME_FILL = RGBColor(0xF2, 0xF2, 0xF2)
HEAD_FILL = RGBColor(0xD9, 0xD9, 0xD9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

# 文字の大きさ（pt）
S_TITLE = 22
S_KEY = 22      # 言いたいことの一文
S_BODY = 18
S_TABLE = 16
S_FRAME = 16
S_SRC = 12
S_PAGE = 20

W, H = 13.333, 7.5
L, R = 0.5, 12.833          # 左右の端
CW = R - L                  # 中身の幅
TOP = 1.2                   # 中身の上端
BOT = 6.75                  # 中身の下端

prs = Presentation()
prs.slide_width = Inches(W)
prs.slide_height = Inches(H)
BLANK = prs.slide_layouts[6]


# ---------- 文字の基本 ----------
def set_font(run, size, bold=False, color=BLACK):
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.color.rgb = color
    f.name = FONT
    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", "ja-JP")
    rPr.set("altLang", "en-US")
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", FONT)


def textbox(slide, x, y, w, h, paras, size=S_BODY, anchor="top", align="left",
            space_after=8, line=1.1, margin=0.05, name=None):
    """paras: 段落のリスト。段落は文字列か、(文字列, bold) の組のリスト。"""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(margin))
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE,
                          "bottom": MSO_ANCHOR.BOTTOM}[anchor]
    first = True
    for p in paras:
        para = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        para.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER,
                          "right": PP_ALIGN.RIGHT}[align]
        para.space_after = Pt(space_after)
        para.line_spacing = line
        runs = p if isinstance(p, list) else [(p, False)]
        runs = [(it, False) if isinstance(it, str) else it for it in runs]
        for item in runs:
            text, bold = item[0], item[1]
            psize = item[2] if len(item) > 2 else size
            color = item[3] if len(item) > 3 else BLACK
            r = para.add_run()
            r.text = text
            set_font(r, psize, bold, color)
    return tb


def label_para(label, text):
    """太字の見出しの後ろに本文を続ける段落"""
    return [(label + "　", True), (text, False)]


# ---------- 共通の枠 ----------
def add_title(slide, text):
    textbox(slide, L, 0.32, CW, 0.62, [[(text, True, S_TITLE)]], anchor="middle",
            margin=0.0, name="タイトル")
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(L), Inches(1.0),
                                    Inches(R), Inches(1.0))
    ln.line.color.rgb = LINE
    ln.line.width = Pt(0.75)
    ln.name = "区切り線"


def add_page_number(slide, num):
    tb = slide.shapes.add_textbox(Inches(R - 1.2), Inches(6.88), Inches(1.2), Inches(0.5))
    tb.name = "ページ番号"
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    # スライド番号のフィールド（表紙を0とする設定と組み合わせる）
    fld = etree.SubElement(p._p, qn("a:fld"))
    fld.set("id", "{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}")
    fld.set("type", "slidenum")
    rPr = etree.SubElement(fld, qn("a:rPr"))
    rPr.set("lang", "ja-JP")
    rPr.set("sz", str(S_PAGE * 100))
    rPr.set("b", "1")
    sf = etree.SubElement(rPr, qn("a:solidFill"))
    c = etree.SubElement(sf, qn("a:srgbClr"))
    c.set("val", "000000")
    for tag in ("a:latin", "a:ea", "a:cs"):
        e = etree.SubElement(rPr, qn(tag))
        e.set("typeface", FONT)
    t = etree.SubElement(fld, qn("a:t"))
    t.text = str(num)


def frame(slide, x, y, w, h, title, desc_lines):
    """図の置き場所を示す枠。中身は発表者が入れる。"""
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.name = "図の枠：" + title
    shp.fill.solid()
    shp.fill.fore_color.rgb = FRAME_FILL
    shp.line.color.rgb = GRAY
    shp.line.width = Pt(1)
    shp.line.dash_style = 4  # 破線
    shp.shadow.inherit = False
    tf = shp.text_frame
    tf.word_wrap = True
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(0.15))
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run(); r.text = "［図］" + title
    set_font(r, S_FRAME, True, DARK)
    p.space_after = Pt(6)
    for d in desc_lines:
        p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(4)
        r = p.add_run(); r.text = d
        set_font(r, S_FRAME - 2, False, DARK)
    return shp


def table(slide, x, y, w, rows, col_w, size=S_TABLE, row_h=0.42, header=True, bold_first_col=False):
    nr, nc = len(rows), len(rows[0])
    gs = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
    tbl = gs.table
    # 既定の表のスタイルを外す
    tblPr = tbl._tbl.tblPr
    tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")
    style = tblPr.find(qn("a:tableStyleId"))
    if style is None:
        style = etree.SubElement(tblPr, qn("a:tableStyleId"))
    style.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # 表のスタイルなし、罫線あり
    for i, cw in enumerate(col_w):
        tbl.columns[i].width = Inches(cw)
    for ri, row in enumerate(rows):
        tbl.rows[ri].height = Inches(row_h)
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            is_head = header and ri == 0
            for li, line in enumerate(val.split("\n")):
                p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
                r = p.add_run(); r.text = line
                set_font(r, size, is_head or (bold_first_col and ci == 0), BLACK)
            cell.fill.solid()
            cell.fill.fore_color.rgb = HEAD_FILL if is_head else WHITE
            # 罫線：細いグレー
            tcPr = cell._tc.get_or_add_tcPr()
            for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                ln = tcPr.find(qn(tag))
                if ln is not None:
                    tcPr.remove(ln)
                ln = etree.Element(qn(tag), w="9525", cap="flat", cmpd="sng", algn="ctr")
                sf = etree.SubElement(ln, qn("a:solidFill"))
                etree.SubElement(sf, qn("a:srgbClr"), val="A6A6A6")
                etree.SubElement(ln, qn("a:prstDash"), val="solid")
                tcPr.insert(0, ln) if False else tcPr.append(ln)
            # lnX は塗りより前に置く必要がある
            fill = tcPr.find(qn("a:solidFill"))
            if fill is not None:
                tcPr.remove(fill); tcPr.append(fill)
    gs.name = "表"
    return gs


def flow(slide, x, y, w, h, items, bold_idx=(), gap=0.45, size=S_TABLE, gray_idx=()):
    """箱と矢印で順番を示す（文字の図）"""
    n = len(items)
    bw = (w - gap * (n - 1)) / n
    for i, it in enumerate(items):
        bx = x + i * (bw + gap)
        shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(bx), Inches(y), Inches(bw), Inches(h))
        shp.name = "流れの箱"
        shp.fill.solid(); shp.fill.fore_color.rgb = WHITE
        shp.shadow.inherit = False
        strong = i in bold_idx
        shp.line.color.rgb = BLACK if strong else (LINE if i in gray_idx else GRAY)
        shp.line.width = Pt(3 if strong else 1)
        tf = shp.text_frame; tf.word_wrap = True
        for side in ("left", "right", "top", "bottom"):
            setattr(tf, f"margin_{side}", Inches(0.08))
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        lines = it if isinstance(it, list) else [it]
        for li, line in enumerate(lines):
            p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            p.space_after = Pt(2)
            r = p.add_run(); r.text = line
            col = DARK if i in gray_idx else BLACK
            set_font(r, size, strong and li == 0 or (li == 0 and not gray_idx), col)
        if i < n - 1:
            ax = bx + bw + 0.07
            c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(ax), Inches(y + h / 2),
                                           Inches(ax + gap - 0.14), Inches(y + h / 2))
            c.line.color.rgb = BLACK; c.line.width = Pt(1.5)
            ln = c.line._get_or_add_ln()
            tail = etree.SubElement(ln, qn("a:tailEnd")); tail.set("type", "triangle")
            c.name = "矢印"


# ---------- ノート ----------
def load_notes():
    path = os.path.join(ROOT, "原稿.md")
    text = open(path, encoding="utf-8").read()
    notes = {}
    for m in re.finditer(r"^## (\d+|補\d+)　[^\n]*\n(.*?)(?=^## |^---|\Z)", text, re.S | re.M):
        key = m.group(1)
        body = [ln for ln in m.group(2).strip().splitlines() if ln.strip() and not ln.startswith(">")]
        notes[key] = "\n".join(body)
    return notes


NOTES = load_notes()
SLIDES = []


def new_slide(key, title=None):
    s = prs.slides.add_slide(BLANK)
    idx = len(prs.slides) - 1
    if title:
        add_title(s, title)
    if idx > 0:
        add_page_number(s, idx)
    if key in NOTES:
        s.notes_slide.notes_text_frame.text = NOTES[key]
    else:
        print("ノートなし:", key, file=sys.stderr)
    return s


# =====================================================================
# 0 表紙
s = new_slide("0")
textbox(s, 1.0, 1.9, W - 2.0, 1.0, [[("既存の鉱さい堆積場の地盤工学的な分析", True, 32)]],
        align="center", anchor="middle")
textbox(s, 1.0, 2.95, W - 2.0, 0.7, [[("―金・銀と銅の堆積場の粒度の違いと、ボーリングの位置の整理―", False, 24)]],
        align="center", anchor="middle")
textbox(s, 1.0, 4.4, W - 2.0, 1.6, [
    [("長岡技術科学大学　大学院（研究室名・学年は発表者が入れる）", False, 20)],
    [("（氏名は発表者が入れる）", False, 20)],
    [("（発表日は発表者が入れる）", False, 18)],
], align="center", space_after=10)

# 1 研究の目的と今日の話
s = new_slide("1", "研究の目的と今日の話")
textbox(s, L, 1.35, CW, 4.0, [
    label_para("研究の目的", "堆積場の安定性を評価する前段として、限られた既存の調査データから、堆積場の中の鉱さいの状態を、鉱種や位置で分けて整理する"),
    label_para("今日の話", "調べると、鉱さいの粒度は、堆積場ごとに、また同じ堆積場の中でも違うことがあった。そこで、位置をそろえて比べるために、ボーリングの位置を数字で押さえ、比べてよいボーリングの並び（断面）を決めた"),
], size=S_KEY, space_after=28, line=1.25)
textbox(s, L, 4.95, CW, 0.4, [[("話の順番", True)]], margin=0.0)
flow(s, L, 5.45, CW, 1.05, [["背景"], ["データ"], ["段階1", "鉱種で比べる"], ["段階2", "ボーリングの住所付け"], ["まとめと今後"]],
     size=S_BODY)

# 2 鉱さいと鉱さい堆積場
s = new_slide("2", "背景　鉱さいと鉱さい堆積場")
frame(s, L, TOP + 0.15, 6.1, 5.3, "鉱さいを堆積場に溜める仕組み",
      ["選鉱場、配管、堤体の側から谷に流し込む様子", "新潟会のイラストか、文献の図を発表者が入れる"])
textbox(s, 6.95, TOP + 0.15, R - 6.95, 5.3, [
    label_para("鉱さい", "鉱山で採った鉱石を選鉱場で細かく砕き、欲しい金属を取り出した残りの粉（人が砕いた粒で、自然の土とは成り立ちが違う）"),
    label_para("溜め方", "水と混ぜて泥水にし、配管で運び、堤体の側から谷に流し込む"),
    label_para("鉱さい堆積場", "こうして鉱さいを溜めた場所。鉱さいは水を多く含んだまま、緩く積もる"),
], space_after=22, line=1.25, anchor="middle")

# 3 上流式の堆積場と地震の被害
s = new_slide("3", "背景　上流式の堆積場と地震の被害")
frame(s, L, TOP + 0.1, 5.6, 2.45, "上流式の堆積場の構造",
      ["鉱さいを土台に堤体をかさ上げする様子", "文献の図を発表者が入れる"])
frame(s, L, TOP + 2.7, 5.6, 2.45, "1978年伊豆大島近海の地震で決壊した堆積場の写真", [])
textbox(s, L, TOP + 5.18, 5.6, 0.35,
        [[("写真：安田進「災害に学び防災に生かす」地盤工学会関東支部の講演資料（2023）", False, S_SRC)]],
        margin=0.0)
textbox(s, 6.45, TOP + 0.1, R - 6.45, 5.45, [
    label_para("上流式（内盛式）", "鉱さい自体を土台にして、堤体をかさ上げしていく造り方。事故が多く、主な原因は斜面の不安定、地震、越流（ICOLD 2001）。国内に残された堆積場の約3分の1が上流式（Yasuda et al. 2017）"),
    label_para("1978年伊豆大島近海の地震", "上流式の堆積場が決壊し、有害物質を含む鉱さいが下流の川へ流れ出した（Ishihara et al. 1990）"),
    label_para("平成23年（2011年）東北地方太平洋沖地震", "上流式の堆積場で、鉱さいで造った上部の斜面が崩れた（Yasuda et al. 2017）"),
], space_after=20, line=1.2, anchor="middle")

# 4 なぜ今、安定性の評価が要るか
s = new_slide("4", "背景　なぜ今、安定性の評価が要るか")
rows4 = [
    ("造った当時", "工学的な考えも基準もないまま、堆積場が数多く造られた"),
    ("鉱山が閉じた後", "多くは安定化されないまま残っている。会社がなくなり、責任は国や自治体に移った。費用をかけ続けにくく、対策が進みにくい"),
    ("今", "造った当時のことは推測するしかない。ただし、今の物理的な状態は、データで調べられる"),
]
y = TOP + 0.25
for i, (lab, txt) in enumerate(rows4):
    textbox(s, L, y, 2.6, 1.05, [[(lab, True)]], margin=0.0)
    textbox(s, L + 2.7, y, CW - 2.7, 1.05, [txt], line=1.2, margin=0.0)
    if i < len(rows4) - 1:
        textbox(s, L + 0.6, y + 0.78, 1.0, 0.45, [[("↓", True, 22)]], margin=0.0)
    y += 1.3
textbox(s, L, 5.35, CW, 1.3, [
    [("昔はよくても、今がだめなら安全とは言えない。今の状態から、安全かどうかを評価する必要がある", True, S_KEY)]
], line=1.25, margin=0.0, anchor="middle")

# 5 研究の目的と今日の範囲
s = new_slide("5", "研究の目的と今日の範囲")
textbox(s, L, 1.25, CW, 1.9, [
    label_para("目標", "堆積場の中の位置などの条件が、鉱さいの力学的な性質にどう効くかを見て、安定性の評価につなげる"),
    label_para("この研究の目的", "その前段として、限られた既存の調査データから、堆積場の中の鉱さいの状態を、鉱種や位置で分けて整理する"),
], size=S_BODY + 2, line=1.2, space_after=12, margin=0.0)
textbox(s, L, 3.2, 6.0, 0.4, [[("研究全体の流れ（今日の話は太い枠）", True)]], margin=0.0)
flow(s, L, 3.7, CW, 2.45, [
    ["段階1", "鉱種で粒度を", "比べる", "済み（新潟会）"],
    ["段階2", "堆積場の中の", "位置で粒度を", "比べる", "住所付けまで済み"],
    ["段階3", "深さ方向で", "比べる", "これから"],
    ["段階4", "N値などの強度と", "合わせる", "これから"],
    ["段階5", "安定性の評価に", "つなげる", "将来"],
], bold_idx=(0, 1), gray_idx=(2, 3, 4), size=S_BODY, gap=0.3)
textbox(s, L, 6.35, CW, 0.5, [["まず、全試料で求まる粒度で中の状態を分け、その後、N値などの強度と合わせる"]], margin=0.0, anchor="middle")

# 6 データ
s = new_slide("6", "データ　19地点の既存の地盤調査報告書")
colw = (CW - 0.5) / 2
textbox(s, L, TOP + 0.15, colw, 4.4, [
    [("使うデータ", True)],
    ["国の事業で行われた、休廃止鉱山の堆積場の地盤調査報告書（3か年分）。ボーリング、土質試験、平面図、地質断面図を含む"],
    ["対象は19地点の堆積場で、すべて上流式。地点はS1〜S19で表す（施設名と場所は公表しない約束）"],
    ["主な鉱種は金・銀5地点、銅6地点、複合鉱などのその他8地点"],
], space_after=14, line=1.2)
textbox(s, L + colw + 0.5, TOP + 0.15, colw, 4.4, [
    [("データの限界", True)],
    ["1地点のボーリングは3〜9本で、堆積場の一部しか調べていない"],
    ["座標は一部の地点にしかなく、精度も地点でばらばら"],
    ["調べた位置が、堆積場全体のどこに当たるかが、まだ分かっていない"],
], space_after=14, line=1.2)
textbox(s, L, 5.6, CW, 0.9, [[("限られたデータなので、比べる条件をそろえて使う", True, S_KEY)]],
        anchor="middle", margin=0.0)

# 7 段階1 二つの問いと比べ方
s = new_slide("7", "段階1　二つの問いと比べ方")
textbox(s, L, 1.15, CW, 0.5, [["鉱さいは人が砕いて流し込んだ粒なので、粒度に二つの見方ができる"]], margin=0.0, anchor="middle")
colw = (CW - 0.4) / 2
textbox(s, L, 1.75, colw, 1.3, [
    label_para("問い1　砕く細かさは鉱種で違うか", "砕く目安は、金鉱石が約0.2〜0.045 mm、銅鉱石が約0.85〜0.075 mm（U.S. EPA 1994）"),
], line=1.15, margin=0.0)
textbox(s, L + colw + 0.4, 1.75, colw, 1.3, [
    label_para("問い2　同じ堆積場の中でも位置で違うか", "流れる間に粗い粒ほど早く沈み、近くに粗い粒、遠くに細かい粒が積もる（分級）"),
], line=1.15, margin=0.0)
frame(s, L, 3.1, colw, 1.85, "鉱石を砕く細かさの目安", ["金と銅の範囲（新潟会の図）"])
frame(s, L + colw + 0.4, 3.1, colw, 1.85, "分級", ["堤体の側から流し込み、粗い粒は近く、細かい粒は遠くに積もる（新潟会のイラスト）"])
textbox(s, L, 5.1, CW, 1.6, [
    label_para("比べ方", "一つの鉱種を採る鉱山の堆積場に絞った（金・銀5地点103試料、銅6地点118試料）。指標はD50（粒度分布の代表値）。堆積場の中の試料のそろい具合はσ（試料どうしのlog10 D50の標準偏差。小さいほどそろう）"),
], line=1.2, margin=0.0)

# 8 段階1 結果1
s = new_slide("8", "段階1　結果1　金・銀と銅でD50の分布の形が違う")
frame(s, L, TOP + 0.1, 6.3, 4.75, "金・銀と銅のD50（新潟会の図。地点はS番号に直す）",
      ["横軸：D50（mm）、対数軸", "縦軸：堆積場（1行が1堆積場。上に金・銀5地点、下に銅6地点）", "1点が1試料"])
textbox(s, L, TOP + 4.95, 6.3, 0.5, [[("点の上下のずれは、重なりを避けるためで、意味はない", True)]], margin=0.0)
textbox(s, 7.2, TOP + 0.1, R - 7.2, 5.4, [
    label_para("金・銀", "D50は約0.005〜0.12 mmに一つにまとまり、103試料中100でD50が0.075 mm未満。σは0.07〜0.40"),
    label_para("銅", "0.02 mm付近に試料の少ない谷があり、粗いグループ78試料（中央値約0.11 mm）と細かいグループ40試料（中央値約0.004 mm）に分かれる（境目は計算で決めた）。σは6地点中5地点で0.5以上"),
    label_para("銅の堆積場の中", "同じ堆積場の中に、両方のグループが混ざる所がある"),
], space_after=16, line=1.2, anchor="middle")

# 9 段階1 結果2
s = new_slide("9", "段階1　結果2　位置による違いは堆積場で出方が違う")
frame(s, L, TOP + 0.1, 6.3, 5.35, "堆積場の中の位置とD50（新潟会の図。地点はS番号に直す）",
      ["縦軸：D50（mm）、対数軸（0.02と0.075に目盛り）",
       "横軸：S5とS3は堤体からの距離（m）、ほかは堤体から近い順（間隔は実際と違う）",
       "上の段：金・銀3地点、下の段：銅3地点", "1点が1試料"])
textbox(s, 7.2, TOP + 0.1, R - 7.2, 5.4, [
    label_para("対象", "地質断面図で鉱さいの層が斜めに積もっていた金・銀3地点（S6、S7、S11）と銅3地点（S3、S5、S8）。分級が起きていれば、堤体に近いほど粗い"),
    label_para("S5（銅）", "鉱さいの全長約200 mのほぼ全体を調べた。堤体から約30 mは粗いグループだけ、最も遠い約170 mでは細かいグループも混ざる"),
    label_para("S3（銅）", "どの位置にも両方のグループ（調べた範囲が手前に偏るので参考）"),
    label_para("金・銀", "どの位置も、D50の中央値が0.007〜0.03 mm"),
], space_after=14, line=1.2, anchor="middle")

# 10 段階1 分かったことと残った課題
s = new_slide("10", "段階1　分かったことと残った課題")
colw = (CW - 0.5) / 2
textbox(s, L, TOP + 0.1, colw, 4.2, [
    [("分かったこと", True)],
    ["1　金・銀の堆積場と銅の堆積場は、D50の分布の形が違い、一つにはまとめられない"],
    ["2　銅は、同じ堆積場の中に粗いグループと細かいグループが混ざり、一つの代表値では表せない"],
    ["3　位置による違いは、出る堆積場と出ない堆積場があり、堆積場ごとに扱う必要がある"],
], space_after=12, line=1.2)
textbox(s, L + colw + 0.5, TOP + 0.1, colw, 4.2, [
    [("残った課題", True)],
    ["位置の比べ方が粗い（多くは堤体から近い順で、間隔は実際と違う）"],
    ["位置の差と深さの差を分けていない"],
    ["差があるかを、統計的な数値で示していない"],
], space_after=12, line=1.2)
textbox(s, L, 5.45, CW, 1.2, [
    [("鉱さいの粒度は、堆積場ごとに、また同じ堆積場の中でも違うことがある。比べるには、試料の位置をそろえる物差しが要る", True, S_KEY)]
], anchor="middle", line=1.25, margin=0.0)

# 11 段階2 ボーリングに住所を付ける
s = new_slide("11", "段階2　ボーリングに住所を付ける")
textbox(s, L, 1.3, CW, 0.9, [label_para("住所付け", "ボーリングが堆積場のどこにあるかを、数字で押さえること")],
        size=S_KEY, margin=0.0, anchor="middle")
textbox(s, L, 2.25, CW, 2.55, [
    label_para("断面", "地質断面図の、ボーリングを結んだ線（A断面、B断面など）"),
    label_para("なぜ要るか", "ボーリングの位置が違えば、粒度などに、比べたい要因以外の違いが入る。例えば、堤体から奥への方向を比べたいのに、ボーリングが一直線に並んでいないと、断面と直交する方向のずれまで、同じ線に押し付けてしまう"),
    label_para("使える資料", "柱状図の座標は一部の地点だけ。平面図と地質断面図は、全19地点にある"),
], space_after=10, line=1.2, margin=0.0)
textbox(s, L, 4.85, CW, 0.4, [[("進め方", True)]], margin=0.0)
flow(s, L, 5.35, CW, 1.15, [["位置を出す", "座標か平面図"], ["並びがまっすぐかを判定"], ["比べられるかを判定"]],
     size=S_BODY, gap=0.6)

# 12 段階2 位置を出す
s = new_slide("12", "段階2　位置を出す　座標と平面図")
colw = (CW - 0.5) / 2
xr = L + colw + 0.5
textbox(s, L, TOP + 0.05, colw, 0.45, [[("座標（柱状図の緯度経度）", True)]], margin=0.0)
table(s, L, TOP + 0.55, colw, [
    ["秒の最小桁", "南北の1目盛り", "地点"],
    ["1秒", "約31 m", "S11、S12、S13、S18、S19"],
    ["0.01秒", "約0.3 m", "S17"],
    ["0.001秒", "約3 cm", "S14"],
    ["0.0001秒", "約3 mm", "S1"],
], [1.45, 1.7, colw - 3.15], row_h=0.5)
textbox(s, L, 4.5, colw, 1.0, [
    ["秒の小数2桁以上の座標を採用（S1、S14、S17）。秒が整数だと、ボーリングの間隔（10〜40 m程度）と同じくらいずれる"],
], line=1.2, margin=0.0)
textbox(s, xr, TOP + 0.05, colw, 0.45, [[("平面図（座標がない地点、秒が整数の地点）", True)]], margin=0.0)
table(s, xr, TOP + 0.55, colw, [
    ["項目", "やり方と値"],
    ["読み方", "PDFを画像にし、ImageJで画素を読む"],
    ["1画素の長さ", "縮尺バーの長さ÷バーの画素数（3回の平均）。0.13〜0.52 m"],
    ["位置", "ボーリングの記号の中心の画素"],
    ["誤差", "2画素の読み違えで0.3〜1.0 m（調べた範囲の0.2〜1.5%）"],
], [1.55, colw - 1.55], row_h=0.5)
textbox(s, xr, 4.5, colw, 1.0, [
    ["目盛りのない縮尺（1対1000など）は使わない（図が縮小されている場合がある）"],
], line=1.2, margin=0.0)
textbox(s, L, 5.65, CW, 0.9, [
    ["座標と平面図は、両方ある地点（S13、S14）で照合し、大きくずれないことを確かめた（補足3）"],
], line=1.2, margin=0.0, anchor="middle")

# 13 段階2 並びがまっすぐかの判定
s = new_slide("13", "段階2　並びがまっすぐかの判定")
frame(s, L, TOP + 0.1, 5.4, 5.4, "直交回帰の説明",
      ["点5つと1本の直線、点から直線への直角の線（報告会で使った図。実データではない）"])
textbox(s, 6.3, TOP + 0.1, R - 6.3, 5.45, [
    label_para("順番", "地質断面図の断面ごとに、堤体側からボーリングに順番を付けた"),
    label_para("直線", "直交回帰で引く。全ボーリングから直線への直角の距離の二乗和が最小になる線（普通の回帰直線と違い、東西と南北を同じように扱える）"),
    label_para("判定", "直線から一番離れたボーリングの直角の距離を、直線に沿った並びの長さで割り、3%未満ならまっすぐ（3%は目安。平面図を目でも確かめた）"),
    label_para("例", "S8のA断面は2.21 m÷79.4 m＝2.78%でまっすぐ。S4は5.81%で3%を超える（1本だけがずれる）"),
], space_after=14, line=1.2)

# 14 段階2 比べられる断面を決めた
s = new_slide("14", "段階2　金・銀・銅の堆積場で比べられる断面は6つ")
lw = 4.8
rw = CW - lw - 0.4
textbox(s, L, TOP + 0.05, lw, 0.45, [[("判定の条件", True)]], margin=0.0)
table(s, L, TOP + 0.55, lw, [
    ["判定", "条件"],
    ["比べられない", "試料のあるボーリングが1本以下"],
    ["参考どまり", "距離が出ない（並び順だけ）、試料のあるボーリングが2本、並びが曲がる（3%以上）"],
    ["比べられる", "上のどれにも当たらない"],
], [1.65, lw - 1.65], row_h=0.6, bold_first_col=True)
xr = L + lw + 0.4
textbox(s, xr, TOP + 0.05, rw, 0.45, [[("金・銀・銅の堆積場（11地点）の結果", True)]], margin=0.0)
table(s, xr, TOP + 0.55, rw, [
    ["判定", "断面"],
    ["比べられる", "S1、S5、S8、S18のA・B・C（4地点の6断面）\nS1は座標の取り込み後に確定"],
    ["参考どまり", "S3、S4、S11（1本ずれる）\nS2、S6、S7（距離が出ない）\nS16のA・B（曲がる）、S18のE（試料2本）"],
    ["比べられない", "S18のD"],
], [1.55, rw - 1.55], row_h=0.6, bold_first_col=True)
textbox(s, L, 5.0, CW, 1.75, [
    ["段階1の結果2で使った6地点のうち、比べられるのはS5とS8（S3、S6、S7、S11は参考どまり）。結果2は、比べられる断面で確かめ直す"],
    ["次は、この6断面で水平位置と粒度の関係を出す。ただし、堆積場全体の傾向と言うには、堆積場ごとの形と大きさをそろえる物差しが要る"],
], space_after=14, line=1.2, margin=0.0)

# 15 次の物差し
s = new_slide("15", "段階2　次の物差し　位置を0〜1で表す")
textbox(s, L, 1.15, CW, 0.55, [["形も大きさも違う堆積場を、同じ物差しで比べるための考え方"]],
        margin=0.0, anchor="middle")
frame(s, L, 1.85, 5.4, 4.7, "堆積範囲と中心線、X・Yの取り方",
      ["ポリゴン、縁までの距離、中心線、X・Y", "先生の説明をもとに発表者が入れる"])
textbox(s, 6.3, 1.85, R - 6.3, 4.75, [
    ["1　堆積範囲をポリゴンで描く（地形データや平面図から）"],
    ["2　ポリゴンをマス目に分け、マスごとに縁までの最短距離を求める（距離変換）"],
    ["3　縁までの距離が一番大きい所をつないだ線（距離の尾根）を、曲がった中心線とする"],
    ["4　中心線に沿った位置をXとする（堤体側0、奥1）"],
    ["5　中心線からの横の位置をYとする（中心線0、縁1。等高線に直交する線で測る）"],
    [("Xで堤体から奥への位置、Yで谷の軸からの離れを表し、それぞれで粒度を整理する", True)],
], space_after=12, line=1.2, margin=0.0)

# 16 まとめと今後
s = new_slide("16", "まとめと今後")
textbox(s, L, 1.2, CW, 1.25, [
    [("鉱さいの粒度は、堆積場ごとに、また同じ堆積場の中でも違うことがある。そこで、安定性の評価に向けて、ボーリングに住所を付け、位置をそろえて比べられる断面を決めた", True, S_KEY)]
], line=1.25, margin=0.0, anchor="middle")
colw = (CW - 0.5) / 2
textbox(s, L, 2.65, colw, 4.0, [
    [("分かったこと", True)],
    ["金・銀の堆積場と銅の堆積場でD50の分布の形が違い、銅は同じ堆積場の中に二つのグループが混ざる"],
    ["位置による違いは、比べられる断面のS5で、堤体側が粗いグループだけ"],
    ["住所付けで、比べられる断面を6つ決めた（4地点）"],
    ["新潟会からの変化：比べてよいかを、位置の数字と判定の基準で決められるようになった"],
], space_after=12, line=1.2, margin=0.0)
textbox(s, L + colw + 0.5, 2.65, colw, 4.0, [
    [("これから", True)],
    ["1　比べられる6断面で、水平位置と粒度の関係を統計的な数値で示す"],
    ["2　堆積範囲と堤体を決め、ポリゴンを描く（QGISで準備中）"],
    ["3　位置を0〜1に直し、地点どうしを比べる"],
    ["4　深さ方向の位置を付け、位置の差と深さの差を分ける"],
    ["5　N値などの強度と合わせ、安定性の検討へ進む"],
], space_after=8, line=1.2, margin=0.0)

# ---------- 補足 ----------
s = new_slide("補1", "補足1　地点の番号とσ")
table(s, 2.2, TOP + 0.05, CW - 3.4, [
    ["地点", "新潟会の番号", "鉱種", "σ"],
    ["S1", "G1", "金・銀", "0.35"],
    ["S6", "G2", "金・銀", "0.40"],
    ["S7", "G3", "金・銀", "0.33"],
    ["S11", "G4", "金・銀", "0.29"],
    ["S18", "G5", "金・銀", "0.07"],
    ["S2", "C1", "銅", "0.50"],
    ["S3", "C2", "銅", "0.65"],
    ["S4", "C3", "銅", "0.60"],
    ["S5", "C4", "銅", "0.73"],
    ["S8", "C5", "銅", "0.52"],
    ["S16", "C6", "銅", "0.42"],
], [2.0, 2.4, 2.5, CW - 3.4 - 6.9], row_h=0.38)
textbox(s, L, 6.3, CW, 0.5, [["σ：堆積場の中の試料どうしのlog10 D50の標準偏差（全体では金・銀0.32、銅0.67）"]], margin=0.0)

s = new_slide("補2", "補足2　銅の二つのグループの境目")
textbox(s, L, TOP + 0.15, CW, 5.4, [
    label_para("前提", "二つに分かれるという前提だけを置き、境目の位置は計算で決めた"),
    label_para("決め方", "log10 D50を小さい順に並べ、切る位置を全部試し、二つのグループのばらつき（平均からのずれの2乗の和）の合計が一番小さくなる位置を境目にした（Jenksの自然分類、大津の方法と同じ考え方）"),
    label_para("境目", "0.0205 mm（0.018〜0.03 mmのどこで切っても、ばらつきの合計はほとんど変わらない、試料の少ない谷）"),
    label_para("谷の確かめ", "境目の半分〜2倍の範囲に入る試料の割合は、銅8%、金・銀56%"),
    label_para("安定性", "堆積場を一つずつ抜いても境目は0.020〜0.021 mm（S5を抜いたときだけ0.036 mm）"),
    label_para("グループ", "細かいグループ40試料（半数が0.003〜0.008 mm）、粗いグループ78試料（半数が0.08〜0.15 mm）"),
], space_after=12, line=1.2, margin=0.0)

s = new_slide("補3", "補足3　平面図の読み取りと照合")
frame(s, L, TOP + 0.1, 6.0, 5.3, "ImageJの画面",
      ["平面図の画像の上で、縮尺バーの長さを読む線と、ボーリングの記号に打った点（報告会用の画像）"])
xr = 6.9
textbox(s, xr, TOP + 0.1, R - xr, 0.45, [[("座標と平面図の照合（たどった長さ）", True)]], margin=0.0)
table(s, xr, TOP + 0.6, R - xr, [
    ["地点", "座標から", "平面図から"],
    ["S13", "342.6 m", "336.4 m"],
    ["S14", "75.0 m", "75.1 m"],
], [1.2, (R - xr - 1.2) / 2, (R - xr - 1.2) / 2])
textbox(s, xr, TOP + 2.0, R - xr, 3.4, [
    ["S13の差約2%は、秒が整数の座標の粗さの範囲に収まる"],
    ["1画素の長さ：縮尺バーを3回読んだ平均。3回のばらつきは0〜0.5画素"],
    ["誤差：2画素の読み違えで0.3〜1.0 m（1画素0.13〜0.52 mの2倍）、調べた範囲の0.2〜1.5%"],
    ["平面図のプロット自体がずれていれば、その分はずれる"],
], space_after=12, line=1.2, margin=0.0)

s = new_slide("補4", "補足4　全28断面の判定（19地点）")
table(s, L, TOP + 0.2, CW, [
    ["判定", "断面の数", "断面"],
    ["比べられる", "12", "S1、S5、S8、S9、S10、S13のA、S15のA、S17、S18のA・B・C、S19のA"],
    ["参考どまり", "14", "S2、S3、S4、S6、S7、S11、S12のA・B、S14、S15のB、S16のA・B、S18のE、S19のB"],
    ["比べられない", "2", "S13のB、S18のD"],
], [1.9, 1.4, CW - 3.3], row_h=0.75, bold_first_col=True)
textbox(s, L, 4.6, CW, 1.9, [
    ["19地点全体では、28断面中12断面が比べられる見込み（座標を取り込んだ後に確定。3%の判定で計算）"],
    ["判定の条件には、本編の三つのほかに「座標が粗い」がある（金・銀・銅の11地点では、当たる断面はない）"],
    ["目で見た判断と食い違う所：S14は目ではまっすぐだが3.21%、S19のBは目ではまっすぐだが7.57%（3本だけ）"],
], space_after=12, line=1.2, margin=0.0)

s = new_slide("補5", "補足5　断面ごとの数字")
table(s, L, TOP + 0.1, CW, [
    ["断面", "ボーリング", "試料のある本数", "試料数", "調べた範囲の長さ", "一番大きいずれ", "ずれ÷並びの長さ"],
    ["S1のA", "3", "3", "18", "約45 m（座標）", "座標の取り込み後", "画素では0.0%"],
    ["S5のA", "4", "4", "55", "139.9 m", "0.68 m", "0.49%"],
    ["S8のA", "4", "3", "6", "79.8 m", "2.21 m", "2.78%"],
    ["S18のA", "4", "4", "28", "52.0 m", "0.38 m", "0.73%"],
    ["S18のB", "4", "4", "26", "63.6 m", "0.70 m", "1.11%"],
    ["S18のC", "3", "3", "15", "62.9 m", "0.19 m", "0.30%"],
], [1.25, 1.45, 1.9, 1.1, 2.3, 2.15, CW - 10.15], size=15, row_h=0.42)
textbox(s, L, 4.3, CW, 0.4, [[("調べた範囲の長さは、1番から最後のボーリングまでたどった長さ。並びの長さは直線に沿った両端の間（S8のAは79.4 m）", False, 14)]], margin=0.0)
textbox(s, L, 4.75, CW, 0.45, [[("1本だけずれる断面", True)]], margin=0.0)
table(s, L, 5.2, CW, [
    ["地点", "外す候補", "外した場合"],
    ["S3", "KY-4", "調べた範囲が147 mから90 mに。奥側が抜け、堤体側だけが残る"],
    ["S4", "TG-3", "146 mから60 mに。奥側が抜け、堤体側だけが残る"],
    ["S11", "No.1", "堤体側の1本が抜ける"],
], [1.25, 1.45, CW - 2.7], size=15, row_h=0.42)

s = new_slide("補6", "補足6　堆積場ごとの粒径加積曲線（新潟会の図）")
frame(s, L, TOP + 0.1, CW, 5.45, "堆積場ごとの粒径加積曲線（金・銀5枚、銅6枚。地点はS番号に直す）",
      ["横軸：粒径（mm）、対数軸", "縦軸：通過質量百分率（%）", "1本が1試料。0.075 mmの縦線。各図の右上にσと試料数"])

prs.save(OUT)

# ---------- 後処理：表紙を0ページにする、テーマのフォント ----------
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "ppt/presentation.xml":
            s_ = data.decode("utf-8")
            s_ = re.sub(r"<p:presentation\b", '<p:presentation firstSlideNum="0"', s_, count=1)
            data = s_.encode("utf-8")
        elif item.filename.startswith("ppt/theme/theme"):
            s_ = data.decode("utf-8")
            s_ = re.sub(r'(<a:(?:latin|ea)) typeface="[^"]*"', r'\1 typeface="%s"' % FONT, s_)
            data = s_.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT, "slides:", len(prs.slides))
