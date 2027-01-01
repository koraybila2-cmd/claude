# -*- coding: utf-8 -*-
# Sekiller: ReportLab Drawing. Koordinatlar ust-sol orijinli (SVG gibi), y asagi dogru.
# Zengin metin: H_{2}S -> alt simge, Na^{+} -> ust simge; eksik glifler DejaVu'ya duser.
import re, math
from reportlab.graphics.shapes import Drawing, Rect, String, Line, PolyLine, Polygon, Circle, Ellipse, Path
from yazi import *

W = CW
FIG = {}
def fig(f):
    FIG[f.__name__] = f
    return f

TEAL_D = TEAL; ACC_D = ACC
C_TEAL, C_ACC, C_INK, C_GOLD, C_PLUM, C_GREEN = TEAL, ACC, INK2, GOLD, colors.HexColor("#9C3D54"), colors.HexColor("#2E7D5B")
SOFT = {"teal": TEAL_L, "acc": ACC_L, "ink": LAV, "gold": colors.HexColor("#F6EEDC"), "plum": colors.HexColor("#F3E3E8"), "green": colors.HexColor("#E3F0EA"), "sand": SAND, "white": colors.white}
STRONG = {"teal": C_TEAL, "acc": C_ACC, "ink": C_INK, "gold": C_GOLD, "plum": C_PLUM, "green": C_GREEN, "sand": GREY, "white": INK2}

_SUBR_ = re.compile("[" + "".join(k for k in "₀₁₂₃₄₅₆₇₈₉₊₋") + "]+")
_SUPR_ = re.compile("[" + "".join(k for k in "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻") + "]+")
_SUBM = dict(zip("₀₁₂₃₄₅₆₇₈₉₊₋", "0123456789+−"))
_SUPM = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+−"))
_COVF = {}
def _cov(font):
    if font not in _COVF:
        _COVF[font] = set(pdfmetrics.getFont(font).face.charToGlyph.keys())
    return _COVF[font]

def _tok(s):
    s = _SUBR_.sub(lambda m: "_{" + "".join(_SUBM[c] for c in m.group()) + "}", s)
    s = _SUPR_.sub(lambda m: "^{" + "".join(_SUPM[c] for c in m.group()) + "}", s)
    out = []
    for part in re.split(r"(_\{[^}]*\}|\^\{[^}]*\})", s):
        if not part: continue
        if part.startswith("_{"): out.append((part[2:-1], "sub"))
        elif part.startswith("^{"): out.append((part[2:-1], "sup"))
        else: out.append((part, "n"))
    return out

def _runs(txt, font):
    """metni tek yazi tipiyle cizilebilen parcalara boler (eksik glif -> DejaVu)."""
    cov = _cov(font); runs = []; cur = ""; curf = font
    for ch in txt:
        f = font if (ord(ch) < 128 or ord(ch) in cov or ch.isspace()) else ("Sym-Bd" if "Sb" in font else "Sym")
        if f != curf and cur:
            runs.append((cur, curf)); cur = ""
        curf = f; cur += ch
    if cur: runs.append((cur, curf))
    return runs

def zwidth(s, font, size):
    w = 0
    for txt, mode in _tok(s):
        sz = size * (0.72 if mode != "n" else 1)
        for r, f in _runs(txt, font): w += pdfmetrics.stringWidth(r, f, sz)
    return w

def wrap(s, font, size, maxw):
    words = s.split(" "); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if zwidth(t, font, size) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

class Sekil:
    def __init__(self, h, w=W):
        self.w, self.h = w, h
        self.d = Drawing(w, h)
    def Y(self, y): return self.h - y
    # ---- ilkeller
    def rect(self, x, y, w, h, fill=None, stroke=None, sw=0.8, r=3, dash=None, op=None):
        e = Rect(x, self.Y(y + h), w, h, rx=r, ry=r, fillColor=fill, strokeColor=stroke, strokeWidth=sw, strokeDashArray=dash)
        if op is not None: e.fillOpacity = op
        self.d.add(e); return e
    def line(self, x1, y1, x2, y2, stroke=GREY, sw=0.8, dash=None):
        self.d.add(Line(x1, self.Y(y1), x2, self.Y(y2), strokeColor=stroke, strokeWidth=sw, strokeDashArray=dash))
    def poly(self, pts, fill=None, stroke=None, sw=0.8):
        self.d.add(Polygon([c for p in pts for c in (p[0], self.Y(p[1]))], fillColor=fill, strokeColor=stroke, strokeWidth=sw))
    def circle(self, x, y, r, fill=None, stroke=None, sw=0.8):
        self.d.add(Circle(x, self.Y(y), r, fillColor=fill, strokeColor=stroke, strokeWidth=sw))
    def ellipse(self, x, y, rx, ry, fill=None, stroke=None, sw=0.8):
        self.d.add(Ellipse(x, self.Y(y), rx, ry, fillColor=fill, strokeColor=stroke, strokeWidth=sw))
    def path(self, cmds, fill=None, stroke=None, sw=0.8, dash=None, close=False):
        """cmds: [('M',x,y),('L',x,y),('Q',cx,cy,x,y)] (Q -> kubik egriye cevrilir)"""
        p = Path(fillColor=fill, strokeColor=stroke, strokeWidth=sw, strokeDashArray=dash)
        cur = (0, 0)
        for c in cmds:
            if c[0] == "M": p.moveTo(c[1], self.Y(c[2])); cur = (c[1], c[2])
            elif c[0] == "L": p.lineTo(c[1], self.Y(c[2])); cur = (c[1], c[2])
            elif c[0] == "Q":
                cx, cy, x, y = c[1:]
                p.curveTo(cur[0] + 2 / 3 * (cx - cur[0]), self.Y(cur[1] + 2 / 3 * (cy - cur[1])), x + 2 / 3 * (cx - x), self.Y(y + 2 / 3 * (cy - y)), x, self.Y(y)); cur = (x, y)
        if close: p.closePath()
        self.d.add(p)
    # ---- metin (y = taban cizgisi)
    def text(self, x, y, s, size=8.4, font="Sans", anchor="middle", fill=INK):
        w = zwidth(s, font, size)
        x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
        for txt, mode in _tok(s):
            sz = size * (0.72 if mode != "n" else 1)
            rise = {"n": 0, "sub": -0.2 * size, "sup": 0.4 * size}[mode]
            for r, f in _runs(txt, font):
                self.d.add(String(x0, self.Y(y) + rise, r, fontName=f, fontSize=sz, fillColor=fill))
                x0 += pdfmetrics.stringWidth(r, f, sz)
    def para(self, x, y, s, maxw, size=8.4, font="Sans", anchor="start", fill=INK, lead=None):
        lead = lead or size * 1.28
        ls = wrap(s, font, size, maxw)
        for i, l in enumerate(ls):
            self.text(x, y + i * lead, l, size, font, anchor, fill)
        return y + len(ls) * lead
    def box(self, x, y, w, h, title="", body=(), tone="white", tsize=8.8, bsize=7.8, r=4, sw=1.0, dash=None, tfont="Sans-Sb"):
        self.rect(x, y, w, h, SOFT[tone], STRONG[tone], sw, r, dash)
        lines = []
        for l in ([title] if title else []):
            for w_ in wrap(l, tfont, tsize, w - 10): lines.append((w_, tfont, tsize, INK))
        for b in body:
            for w_ in wrap(b, "Sans", bsize, w - 10): lines.append((w_, "Sans", bsize, INK2))
        tot = sum(l[2] * 1.25 for l in lines)
        y0 = y + (h - tot) / 2 + lines[0][2] * 0.95 if lines else y
        for t, f, sz, col in lines:
            self.text(x + w / 2, y0, t, sz, f, "middle", col); y0 += sz * 1.25
    def arrow(self, x1, y1, x2, y2, color=INK2, sw=1.2, head=6, dash=None):
        ang = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
        self.line(x1, y1, bx, by, color, sw, dash)
        self.poly([(x2, y2), (bx - head * 0.45 * math.sin(ang), by + head * 0.45 * math.cos(ang)), (bx + head * 0.45 * math.sin(ang), by - head * 0.45 * math.cos(ang))], color, color, 0.3)
    def elbow(self, pts, color=INK2, sw=1.2, head=6, dash=None):
        for a, b in zip(pts[:-2], pts[1:-1]): self.line(a[0], a[1], b[0], b[1], color, sw, dash)
        self.arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], color, sw, head, dash)
    def title(self, s, y=11):
        self.text(self.w / 2, y, s, 10.4, "Sans-Sb", "middle", INK)
    def done(self):
        return self.d
