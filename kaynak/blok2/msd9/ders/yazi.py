# -*- coding: utf-8 -*-
# Tasarim kutuphanesi: yazi tipleri, palet, stiller, isaretleme (mk), kutular, tablolar, ayak izi bileseni.
# Tasarim: Crimson Text (govde) + Fira Sans (baslik/tablo); renkler ve olculer "ders-kitabi-tasarimi" becerisinden.
import os, re, html
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_CENTER, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, KeepTogether, CondPageBreak, PageBreak, Flowable

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "fontlar") + "/"
DJ = "/usr/share/fonts/truetype/dejavu/"

# ---------------- yazi tipleri (Crimson Text, Fira Sans; DejaVu yalnizca eksik simgeler icin yedek)
_F = {
    "Serif": G + "CrimsonText-Regular.ttf", "Serif-It": G + "CrimsonText-Italic.ttf",
    "Serif-Bd": G + "CrimsonText-Bold.ttf", "Serif-BdIt": G + "CrimsonText-BoldItalic.ttf",
    "Sans": G + "FiraSans-Regular.ttf", "Sans-It": G + "FiraSans-Italic.ttf", "Sans-Md": G + "FiraSans-Medium.ttf",
    "Sans-Sb": G + "FiraSans-SemiBold.ttf", "Sans-BdIt": G + "FiraSans-BoldItalic.ttf", "Sans-Lt": G + "FiraSans-Light.ttf",
    "Sym": DJ + "DejaVuSans.ttf", "Sym-Bd": DJ + "DejaVuSans-Bold.ttf",
    "SymSerif": DJ + "DejaVuSerif.ttf", "SymSerif-Bd": DJ + "DejaVuSerif-Bold.ttf",
}
for _k, _v in _F.items():
    pdfmetrics.registerFont(TTFont(_k, _v))
for _fam, _r, _i, _b, _bi in [("Serif", "Serif", "Serif-It", "Serif-Bd", "Serif-BdIt"),
                              ("Sans", "Sans", "Sans-It", "Sans-Sb", "Sans-BdIt"),
                              ("Sym", "Sym", "Sym", "Sym-Bd", "Sym-Bd"),
                              ("SymSerif", "SymSerif", "SymSerif", "SymSerif-Bd", "SymSerif-Bd")]:
    addMapping(_fam, 0, 0, _r); addMapping(_fam, 0, 1, _i); addMapping(_fam, 1, 0, _b); addMapping(_fam, 1, 1, _bi)

def _cov(names):
    return set.intersection(*[set(pdfmetrics.getFont(n).face.charToGlyph.keys()) for n in names])
COV = {"serif": _cov(["Serif", "Serif-It", "Serif-Bd", "Serif-BdIt"]),
       "sans": _cov(["Sans", "Sans-It", "Sans-Md", "Sans-Sb", "Sans-BdIt", "Sans-Lt"])}

# ---------------- palet
INK, INK2 = colors.HexColor("#1E2640"), colors.HexColor("#3A4466")
ACC, ACC_L = colors.HexColor("#B4513A"), colors.HexColor("#F6E9E4")
TEAL, TEAL_L = colors.HexColor("#2F6F73"), colors.HexColor("#E5F0F0")
SAND, RULE, GREY = colors.HexColor("#F5F1EA"), colors.HexColor("#D9D4CB"), colors.HexColor("#6B6B6B")
LAV = colors.HexColor("#E8EAF2")
GOLD = colors.HexColor("#B7862B")
HEX = lambda c: "#" + c.hexval()[2:]
BADGES = {"Y": ("#2E7D5B", "YÜKSEK"), "K": (HEX(TEAL), "KILAVUZ"), "O": ("#B7862B", "ORTA"),
          "D": ("#8A8F98", "DÜŞÜK"), "U": ("#9C3D54", "DOĞRULANAMADI")}

PW, PH = A4
LM = RM = 2.0 * cm
TM, BM = 2.2 * cm, 2.0 * cm
CW = PW - LM - RM

# ---------------- stiller
ST = {}
def S(n, **k):
    ST[n] = ParagraphStyle(n, **k)
S("body", fontName="Serif", fontSize=11.6, leading=15.6, alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#1B1B1B"), allowWidows=0, allowOrphans=0)
S("bodyL", parent=ST["body"], alignment=TA_LEFT)
S("bullet", parent=ST["body"], leftIndent=14, bulletIndent=2, spaceAfter=3.5, alignment=TA_LEFT)
S("num", parent=ST["body"], leftIndent=17, bulletIndent=0, spaceAfter=3.5, alignment=TA_LEFT)
S("h1", fontName="Sans-Sb", fontSize=20, leading=24, textColor=INK, spaceBefore=4, spaceAfter=10, keepWithNext=1)
S("h1num", fontName="Sans-Lt", fontSize=11, leading=13, textColor=ACC, spaceAfter=2, keepWithNext=1)
S("h2", fontName="Sans-Sb", fontSize=13.2, leading=16.5, textColor=INK, spaceBefore=13, spaceAfter=5, keepWithNext=1)
S("h3", fontName="Sans-Md", fontSize=11, leading=14, textColor=TEAL, spaceBefore=8, spaceAfter=3, keepWithNext=1)
S("quote", fontName="Serif-It", fontSize=12.4, leading=16.6, textColor=INK2)
S("quoteSrc", fontName="Sans", fontSize=8.6, leading=11, textColor=GREY, spaceBefore=4)
S("box", fontName="Serif", fontSize=11, leading=14.6, allowWidows=0, allowOrphans=0)
S("boxT", fontName="Sans-Sb", fontSize=9.6, leading=12.5, textColor=INK, spaceAfter=0)
S("boxB", parent=ST["box"], leftIndent=11, bulletIndent=1)
S("cell", fontName="Sans", fontSize=8.3, leading=10.6)
S("cellB", parent=ST["cell"], fontName="Sans-Sb")
S("cellH", fontName="Sans-Sb", fontSize=8.4, leading=10.6, textColor=colors.white)
S("cellS", fontName="Serif", fontSize=10.2, leading=12.8)   # kavram tablosu tanim hucresi
S("cap", fontName="Sans-It", fontSize=8.2, leading=10.4, textColor=GREY, spaceBefore=3, spaceAfter=9)
S("ref", fontName="Serif", fontSize=10.2, leading=13, leftIndent=14, firstLineIndent=-14, spaceAfter=3.2, alignment=TA_LEFT)
S("small", fontName="Sans", fontSize=8.4, leading=11, textColor=GREY)
S("toc1", fontName="Sans-Md", fontSize=10.4, leading=17, textColor=INK)
S("toc2", fontName="Sans", fontSize=8.8, leading=12.4, textColor=INK2, leftIndent=14)
S("q", parent=ST["bodyL"], fontName="Serif-Bd", spaceAfter=2)
S("cMeta", fontName="Sans", fontSize=7.4, leading=9.4, textColor=GREY)
S("cStem", fontName="Serif-Bd", fontSize=10.8, leading=13.6, textColor=colors.HexColor("#1B1B1B"))
S("cOpt", fontName="Serif", fontSize=10.3, leading=12.9, leftIndent=15, firstLineIndent=-15)
S("cOptOk", parent=ST["cOpt"], fontName="Serif-Bd", textColor=TEAL)
S("cVar", fontName="Serif-It", fontSize=9.6, leading=12.2, textColor=INK2)
S("cBody", fontName="Serif", fontSize=10.3, leading=13.4, alignment=TA_JUSTIFY, allowWidows=0, allowOrphans=0)

# ---------------- isaretleme: unicode alt/ust simge -> etiket, eksik glifler -> yedek font
_SUB = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9", "₊": "+", "₋": "−"}
_SUP = {"⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁺": "+", "⁻": "−"}
_SUBR = re.compile("[" + "".join(_SUB) + "]+")
_SUPR = re.compile("[" + "".join(_SUP) + "]+")
def _unisub(t):
    t = _SUBR.sub(lambda m: "<sub>" + "".join(_SUB[c] for c in m.group()) + "</sub>", t)
    return _SUPR.sub(lambda m: "<super>" + "".join(_SUP[c] for c in m.group()) + "</super>", t)

_TAG = re.compile(r"(<[^>]*>)")
_DJ = {f: set(pdfmetrics.getFont(f).face.charToGlyph.keys()) for f in ("Sym", "SymSerif")}
def _yedek(ch, kind):
    sira = ("SymSerif", "Sym") if kind == "serif" else ("Sym", "SymSerif")
    for f in sira:
        if ord(ch) in _DJ[f]:
            return f
    return sira[0]
def fb(t, kind):
    cov = COV[kind]
    out = []
    for tok in _TAG.split(t):
        if tok.startswith("<") and tok.endswith(">"):
            out.append(tok); continue
        buf = []
        for ch in tok:
            if ord(ch) < 128 or ord(ch) in cov or ch.isspace():
                buf.append(ch)
            else:
                buf.append(f'<font name="{_yedek(ch, kind)}">{ch}</font>')
        out.append("".join(buf))
    return "".join(out)

def badge(c, size=6.6):
    col, lab = BADGES[c]
    return f'<font name="Sans-Sb" size="{size}" color="white" backColor="{col}"> {lab} </font>'

HL_RENK = "#FBE7A1"      # "sinavda sorulan bilgi" vurgusu (==...==, sari)
HL2_RENK = "#F7C29B"     # "cikma ihtimali yuksek, henuz cikmamis bilgi" vurgusu (~~...~~, turuncu; yalniz 200 sayfalik surum kullanir)
_STAR = re.compile(r"\*\*\*|\*\*|\*|==|~~")
_ACIK = {"b": "<b>", "i": "<i>", "hl": f'<font backColor="{HL_RENK}">', "hl2": f'<font backColor="{HL2_RENK}">'}
_KAPA = {"b": "</b>", "i": "</i>", "hl": "</font>", "hl2": "</font>"}
def md_satir(t):
    """**kalin**, *italik*, ***ikisi***, ==sari vurgu==, ~~turuncu vurgu~~ -> <b>/<i>/<font backColor>; yanlis ic ice gecmeyi duzeltir."""
    out = []; acik = []
    def kapat(tag):
        ust = []
        while acik and acik[-1] != tag:
            x = acik.pop(); out.append(_KAPA[x]); ust.append(x)
        if acik:
            acik.pop(); out.append(_KAPA[tag])
        for x in reversed(ust):
            acik.append(x); out.append(_ACIK[x])
    def ac(tag):
        acik.append(tag); out.append(_ACIK[tag])
    pos = 0
    for m in _STAR.finditer(t):
        out.append(t[pos:m.start()]); pos = m.end(); k = m.group()
        if k == "***":
            if "b" in acik and "i" in acik:
                kapat("i"); kapat("b")
            elif "b" in acik:
                kapat("b"); ac("i")
            elif "i" in acik:
                kapat("i"); ac("b")
            else:
                ac("b"); ac("i")
        elif k == "**":
            kapat("b") if "b" in acik else ac("b")
        elif k == "==":
            kapat("hl") if "hl" in acik else ac("hl")
        elif k == "~~":
            kapat("hl2") if "hl2" in acik else ac("hl2")
        else:
            kapat("i") if "i" in acik else ac("i")
    out.append(t[pos:])
    while acik:
        x = acik.pop(); out.append(_KAPA[x])
    return "".join(out)

def mk(t, kind="serif"):
    t = html.escape(t, quote=False)
    for a, b in (("&lt;sub&gt;", "<sub>"), ("&lt;/sub&gt;", "</sub>"), ("&lt;sup&gt;", "<super>"), ("&lt;/sup&gt;", "</super>"), ("&lt;br&gt;", "<br/>")):
        t = t.replace(a, b)
    t = _unisub(t)
    t = md_satir(t)
    t = re.sub(r"\{([^{}]+)\}", lambda m: f'<font name="Sans" size="8.3" color="{HEX(ACC)}">({m.group(1)})</font>', t)
    t = re.sub(r" ?\[\[([YKODU])\]\]", lambda m: " " + badge(m.group(1)), t)
    return fb(t, kind)

def kind_of(style):
    return "serif" if ST[style].fontName.startswith("Serif") else "sans"
def P(t, st="body"):
    return Paragraph(mk(t, kind_of(st)), ST[st])
def B(items, st="bullet"):
    return [Paragraph(mk(i, kind_of(st)), ST[st], bulletText="•") for i in items]
def N(items, st="num"):
    return [Paragraph(mk(i, kind_of(st)), ST[st], bulletText=f"{k}.") for k, i in enumerate(items, 1)]
def Hh(t, st):
    return Paragraph(mk(t, "sans"), ST[st])

# ---------------- icindekiler icin baslik sinifları
class TocPara(Paragraph):
    """Seviye-0 baslik (bolum). """
    def __init__(self, text, key):
        Paragraph.__init__(self, mk(text, "sans"), ST["h1"]); self.toc_key, self.toc_text, self.toc_level = key, text, 0
class TocPara2(Paragraph):
    """Seviye-1 baslik (konu)."""
    def __init__(self, text, key):
        Paragraph.__init__(self, mk(text, "sans"), ST["h2"]); self.toc_key, self.toc_text, self.toc_level = key, text, 1

# ---------------- kutular (satir satir bolunebilir)
def _box_table(rows_flow, bg, edge, pad=9, widths=None):
    n = len(rows_flow)
    t = Table([[r] for r in rows_flow], colWidths=[CW])
    sty = [("BACKGROUND", (0, 0), (-1, -1), bg), ("LEFTPADDING", (0, 0), (-1, -1), pad + 3),
           ("RIGHTPADDING", (0, 0), (-1, -1), pad), ("TOPPADDING", (0, 0), (-1, -1), 1.5),
           ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5), ("TOPPADDING", (0, 0), (-1, 0), pad),
           ("BOTTOMPADDING", (0, n - 1), (-1, n - 1), pad)]
    if edge is not None:
        sty.append(("LINEBEFORE", (0, 0), (0, -1), 3, edge))
    if n >= 2:
        sty.append(("NOSPLIT", (0, 0), (-1, 1)))   # baslik satiri ilk madde olmadan sayfa sonunda yetim kalmasin
    t.setStyle(TableStyle(sty))
    t.spaceBefore = 4; t.spaceAfter = 9
    return t

def box(title, items, bg=SAND, edge=None, bullets=False):
    """items: str | Flowable listesi. bullets=True ise str ogeler madde imli."""
    rows = []
    if title:
        rows.append(Paragraph(mk(title, "sans"), ST["boxT"]))
    for c in items:
        if isinstance(c, str):
            rows.append(Paragraph(mk(c, "serif"), ST["boxB"], bulletText="•") if bullets else Paragraph(mk(c, "serif"), ST["box"]))
        else:
            rows.append(c)
    if not rows:
        rows = [Spacer(1, 1)]
    return _box_table(rows, bg, edge)

def hedefler(items): return box("Bu bölümün sonunda", items, bg=LAV, edge=INK2, bullets=True)
def ilginc(title, text): return box("Biliyor muydunuz? · " + title if title else "Biliyor muydunuz?", [text], bg=ACC_L, edge=ACC)
def klinik(title, items): return box("Klinik köşe · " + title if title else "Klinik köşe", items, bg=TEAL_L, edge=TEAL, bullets=True)
def dikkat(title, items): return box("Sınav tuzağı · " + title if title else "Sınav tuzağı", items, bg=ACC_L, edge=ACC, bullets=True)
def akilda(title, text): return box(title or "Akılda kalsın", [text], bg=SAND, edge=GREY)
def ezber(text): return box("Ezber ipucu", [text], bg=colors.HexColor("#F6EEDC"), edge=GOLD)
def ozet_kutusu(items): return box("Bölüm özeti", items, bg=LAV, edge=INK2, bullets=True)

def quote(text, src=""):
    rows = [Paragraph(mk(text, "serif"), ST["quote"])]
    if src:
        rows.append(Paragraph(mk(src, "sans"), ST["quoteSrc"]))
    t = Table([[r] for r in rows], colWidths=[CW])
    t.setStyle(TableStyle([("LINEBEFORE", (0, 0), (0, -1), 2.5, ACC), ("BACKGROUND", (0, 0), (-1, -1), ACC_L),
                           ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 11),
                           ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                           ("TOPPADDING", (0, 0), (-1, 0), 9), ("BOTTOMPADDING", (0, -1), (-1, -1), 9)]))
    t.spaceBefore = 2; t.spaceAfter = 9
    return t

# ---------------- tablolar
def _auto_widths(header, rows, total):
    n = len(header)
    ml = []
    for j in range(n):
        lens = [len(re.sub(r"[*{}\[\]]", "", header[j]))] + [len(re.sub(r"[*{}\[\]]", "", r[j])) for r in rows if j < len(r)]
        # ortalama ve en uzun hucre karisimi; cok uzun hucreler tavanlanir
        lens = sorted(lens)
        ml.append(max(6, min(70, 0.5 * lens[-1] + 0.5 * (sum(lens) / len(lens)))))
    s = sum(ml)
    w = [total * m / s for m in ml]
    mn = 1.5 * cm
    w = [max(x, mn) for x in w]
    s = sum(w)
    return [x * total / s for x in w]

def table(header, rows, widths=None, bold_first=True, total=None):
    total = total or CW
    n = len(header)
    rows = [list(r) + [""] * (n - len(r)) for r in rows]
    if widths is None:
        widths = _auto_widths(header, rows, total)
    bf = bold_first and max(len(r[0]) for r in rows) < 46
    data = [[Paragraph(mk(h, "sans"), ST["cellH"]) for h in header]]
    for r in rows:
        data.append([Paragraph(mk(c, "sans"), ST["cellB" if (bf and j == 0) else "cell"]) if isinstance(c, str) else c for j, c in enumerate(r)])
    t = Table(data, colWidths=widths, repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), INK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
           ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE)]
    sty += [("BACKGROUND", (0, i), (-1, i), SAND) for i in range(2, len(data), 2)]
    t.setStyle(TableStyle(sty))
    t.spaceBefore = 3; t.spaceAfter = 3
    return t

def kavram_tablosu(rows, baslik="Başlamadan önce: bu bölümün kavramları"):
    """rows: [(terim, tanim)] -- her terim, anlatim terimi kullanmadan ONCE tanimlanir."""
    w0 = 3.5 * cm
    data = [[Paragraph(mk(baslik, "sans"), ST["cellH"]), ""]]
    for term, d in rows:
        data.append([Paragraph(mk(term, "sans"), ST["cellB"]), Paragraph(mk(d, "serif"), ST["cellS"])])
    t = Table(data, colWidths=[w0, CW - w0], repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), TEAL), ("SPAN", (0, 0), (1, 0)), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
           ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE), ("BACKGROUND", (0, 1), (0, -1), TEAL_L)]
    t.setStyle(TableStyle(sty))
    t.spaceBefore = 4; t.spaceAfter = 9
    return t

def mit_gercek(rows):
    t = table(["Mit (sık yapılan yanlış)", "Gerçek"], rows, widths=[CW * 0.42, CW * 0.58], bold_first=False)
    return t

def caption(t): return Paragraph(mk(t, "sans"), ST["cap"])

# ---------------- ayak izi (konu basina "Sinavda bu konu")
YILS = ["2019-1", "2019-2", "2021", "2021-22", "2022-23", "2025", "2026"]   # kronolojik; 2021-22 yalniz cevapli ozet
NY = len(YILS)
NSINAV = f"{NY} sınav"
_YL = {"2019-1": "2019/1", "2019-2": "2019/2", "2021": "2021", "2021-22": "21-22", "2022-23": "22-23", "2025": "2025", "2026": "2026"}
def _yl(y): return _YL[y]

SUNUM_RENK = {"var": "#2F6F73", "kismen": "#9A6F1D", "yok": "#6B6B6B", "okunamadi": "#6B6B6B"}
def sunum_etiketi(sun):
    """sun: (durum, etiket) -> seritte gosterilecek kisa, renkli HTML parcasi ('' = veri yok)."""
    if not sun: return ""
    d, et = sun
    kisa = et.split(" (")[0]                       # parantez ici ayrinti yalniz 'kismen'de gosterilir
    metin = {"var": f"Sunumda var · {kisa}", "kismen": f"Sunumda kısmen · {et}",
             "yok": "Sunumda yok", "okunamadi": f"Sunum okunamadı · {kisa}" if kisa else "Sunum okunamadı"}[d]
    simge = {"var": "●", "kismen": "◐", "yok": "○", "okunamadi": "?"}[d]
    return (f'<font name="Sans-Sb" size="6.8" color="{SUNUM_RENK[d]}">SUNUM</font> '
            f'<font name="Sans" size="7.6" color="{SUNUM_RENK[d]}">{simge} {metin}</font>')

def ayak_kutusu(counts, nsoru, nfark, enfazla=0, sunum=None):
    """counts: {yil: sayi}. Sol: ozet metin + sunum etiketi; sag: yil sutunlari."""
    wl = 6.4 * cm
    wy = (CW - wl) / NY
    etk = sunum_etiketi(sunum)
    if nsoru:
        ana = (f'<font name="Sans-Sb" size="6.8" color="{HEX(ACC)}">SINAVDA BU KONU</font><br/>'
               f'<font name="Sans" size="9.4" color="{HEX(INK)}">{NSINAV}da <b>{nsoru} soru</b>'
               f'<font size="8" color="{HEX(GREY)}"> · {nfark} farklı soru' + (f' · en sık {enfazla} kez' if enfazla > 1 else "") + "</font></font>"
               + (f"<br/>{etk}" if etk else ""))
    else:
        ana = (f'<font name="Sans-Sb" size="6.8" color="{HEX(GREY)}">SINAVDA BU KONU</font>  '
               f'<font name="Sans" size="8.4" color="{HEX(GREY)}">{NSINAV}da bu başlıktan soru çıkmadı; konuyu bütün olarak öğrenmek ve yeni sorulara hazırlanmak için yazıldı.</font>'
               + (f"<br/>{etk}" if etk else ""))
        t0 = Table([[Paragraph(fb(ana, "sans"), ParagraphStyle("ayak0", fontName="Sans", fontSize=8.4, leading=11))]], colWidths=[CW])
        t0.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                                ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5)]))
        t0.keepWithNext = 1; t0.spaceBefore = 0; t0.spaceAfter = 7
        return t0
    left = Paragraph(fb(ana, "sans"), ParagraphStyle("ayakL", fontName="Sans", fontSize=9, leading=12.4))
    top = [left] + [Paragraph(fb(f'<font name="Sans" size="6.6" color="{HEX(GREY)}">{_yl(y)}</font>', "sans"), ParagraphStyle("ayakY", alignment=TA_CENTER, leading=8)) for y in YILS]
    bot = [""]
    for y in YILS:
        c = counts.get(y, 0)
        col = HEX(ACC) if c else "#B9B5AD"
        bot.append(Paragraph(f'<font name="Sans-Sb" size="10.5" color="{col}">{c if c else "·"}</font>', ParagraphStyle("ayakN", alignment=TA_CENTER, leading=12)))
    t = Table([top, bot], colWidths=[wl] + [wy] * NY, rowHeights=[None, None])
    sty = [("SPAN", (0, 0), (0, 1)), ("VALIGN", (0, 0), (0, 1), "MIDDLE"), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")),
           ("BOX", (0, 0), (-1, -1), 0.5, RULE), ("LEFTPADDING", (0, 0), (0, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 2.5),
           ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5), ("LINEBEFORE", (1, 0), (1, -1), 0.4, RULE)]
    for j, y in enumerate(YILS, 1):
        if counts.get(y, 0):
            sty.append(("BACKGROUND", (j, 0), (j, 1), ACC_L))
    t.setStyle(TableStyle(sty))
    t.keepWithNext = 1; t.spaceBefore = 0; t.spaceAfter = 7
    return t

def tr_lower(t): return t.replace("I", "ı").replace("İ", "i").lower()
