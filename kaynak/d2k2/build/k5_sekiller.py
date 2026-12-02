"""Kitap 5 (D2K2 fizyoloji) şemaları -> kitaplar/k5/svg/*.svg"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from svglib import SVG, NEU, CYAN, MAG  # noqa: E402

B = os.path.dirname(__file__)
OUT = os.path.join(B, "..", "kitaplar", "k5", "svg")
os.makedirs(OUT, exist_ok=True)


def line(s, d, color=NEU, width=2, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    s.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da}/>')


# 1. Ventrikül kası ve SA düğümü aksiyon potansiyeli
W, H = 660, 325
s = SVG(W, H, "Ventrikül kas lifi ve sinüs düğümü aksiyon potansiyelleri, evreler ve iyon kanalları", "ap")
# sol panel: ventrikül
ox, oy, pw, ph = 50, 40, 300, 200
Y = lambda mv: oy + ph - (mv + 100) / 130 * ph  # noqa: E731  (-100..+30 mV)
X = lambda ms: ox + ms / 400 * pw  # noqa: E731
s.text(ox, 18, "VENTRİKÜL KAS LİFİ", "cap")
s.arrow(ox, oy + ph, ox + pw + 6, oy + ph, width=1)
s.arrow(ox, oy + ph, ox, oy - 6, width=1)
for mv in (20, 0, -40, -90):
    s.text(ox - 6, Y(mv) + 4, f"{mv}", "small", "end")
s.text(ox + pw + 6, oy + ph + 14, "0,3 sn", "small", "end")
d = (f"M{X(0)},{Y(-90)} L{X(40)},{Y(-90)} L{X(46)},{Y(20)} L{X(56)},{Y(5)} "
     f"C{X(120)},{Y(0)} {X(200)},{Y(-5)} {X(250)},{Y(-20)} C{X(285)},{Y(-40)} {X(300)},{Y(-85)} {X(330)},{Y(-90)} L{X(400)},{Y(-90)}")
line(s, d, NEU, 2.2)
labels = [(X(30), Y(-15), "0"), (X(60), Y(28), "1"), (X(160), Y(12), "2 · plato"), (X(300), Y(-45), "3"), (X(370), Y(-82), "4")]
for x, y, t in labels:
    s.text(x, y, t, "cyanb", "middle", fs2=11.5)
s.box(ox + 6, oy + ph + 22, pw - 6, 34,
      [("0 hızlı Na açılır · 1 hızlı Na kapanır · 2 Ca açılır, hızlı K kapanır", "body"),
       ("3 Ca kapanır, yavaş K açılır · 4 dinlenim −90 mV", "body")], kind="none", align="start", pad_top=13, lh=14, fs2=10.5)
# sağ panel: SA düğüm
ox2 = 400
X2 = lambda ms: ox2 + ms / 1000 * 230  # noqa: E731
s.text(ox2, 18, "SİNÜS DÜĞÜMÜ LİFİ", "cap")
s.arrow(ox2, oy + ph, ox2 + 236, oy + ph, width=1)
s.arrow(ox2, oy + ph, ox2, oy - 6, width=1)
for mv in (0, -40, -55):
    s.text(ox2 - 6, Y(mv) + 4, f"{mv}", "small", "end")
line(s, f"M{ox2},{Y(-40)} L{ox2 + 230},{Y(-40)}", MAG, 1, "4 3")
s.text(ox2 + 232, Y(-40) - 4, "eşik", "mag", "end", fs2=10)
d2 = f"M{X2(0)},{Y(-58)}"
for k in range(3):
    t0 = k * 330
    d2 += (f" C{X2(t0 + 120)},{Y(-55)} {X2(t0 + 200)},{Y(-48)} {X2(t0 + 230)},{Y(-40)}"
           f" C{X2(t0 + 250)},{Y(-20)} {X2(t0 + 260)},{Y(5)} {X2(t0 + 275)},{Y(5)}"
           f" C{X2(t0 + 295)},{Y(0)} {X2(t0 + 310)},{Y(-50)} {X2(t0 + 330)},{Y(-58)}")
line(s, d2, CYAN, 2.2)
s.box(ox2, oy + ph + 22, 236, 46,
      [("Dinlenim −55 mV: hızlı Na kanalları inaktif", "body"),
       ("Na sızıntısı → −40 mV eşik → yavaş Na-Ca kanalları", "body"),
       ("K kanalları açılır → hiperpolarizasyon", "body")], kind="none", align="start", pad_top=13, lh=14, fs2=10.5)
s.save(os.path.join(OUT, "k5_ap.svg"))


# 2. Normal EKG ve süreler
W, H = 660, 230
s = SVG(W, H, "Normal elektrokardiyogram: P dalgası, QRS kompleksi, T dalgası, PR ve QT aralıkları", "ekg")
base = 150
X = lambda t: 40 + t / 0.9 * 580  # noqa: E731
Yv = lambda mv: base - mv * 70  # noqa: E731
pts = [(0, 0), (0.04, 0), (0.08, 0.15), (0.12, 0), (0.16, 0), (0.17, -0.1), (0.20, 1.2), (0.23, -0.3), (0.24, 0),
       (0.36, 0.02), (0.40, 0.3), (0.47, 0.3), (0.51, 0), (0.9, 0)]
d = f"M{X(0):.1f},{Yv(0):.1f}"
d += f" L{X(0.04):.1f},{Yv(0):.1f} Q{X(0.08):.1f},{Yv(0.32):.1f} {X(0.12):.1f},{Yv(0):.1f} L{X(0.16):.1f},{Yv(0):.1f}"
d += f" L{X(0.17):.1f},{Yv(-0.1):.1f} L{X(0.20):.1f},{Yv(1.25):.1f} L{X(0.23):.1f},{Yv(-0.3):.1f} L{X(0.245):.1f},{Yv(0):.1f}"
d += f" L{X(0.33):.1f},{Yv(0):.1f} C{X(0.38):.1f},{Yv(0.05):.1f} {X(0.40):.1f},{Yv(0.55):.1f} {X(0.44):.1f},{Yv(0.4):.1f}"
d += f" C{X(0.47):.1f},{Yv(0.25):.1f} {X(0.49):.1f},{Yv(0):.1f} {X(0.52):.1f},{Yv(0):.1f} L{X(0.9):.1f},{Yv(0):.1f}"
line(s, d, NEU, 2.2)
for t, y, lab in [(0.08, Yv(0.32) - 8, "P"), (0.20, Yv(1.25) - 8, "R"), (0.155, Yv(-0.1) + 16, "Q"), (0.235, Yv(-0.3) + 16, "S"),
                  (0.425, Yv(0.55) - 8, "T")]:
    s.text(X(t), y, lab, "title", "middle")


def span(t1, t2, y, text, color=CYAN):
    s.arrow(X(t1), y, X(t2), y, color=color, width=1.2)
    s.arrow(X(t2), y, X(t1), y, color=color, width=1.2)
    s.text((X(t1) + X(t2)) / 2, y + 14, text, "cyanb" if color == CYAN else "magb", "middle", fs2=10.5)


span(0.04, 0.17, 185, "PR ≈ 0,16 sn")
span(0.17, 0.51, 212, "QT ≈ 0,35 sn", MAG)
s.text(X(0.62), 40, "P: atriyum depolarizasyonu", "body", fs2=11)
s.text(X(0.62), 58, "QRS: ventrikül depolarizasyonu", "body", fs2=11)
s.text(X(0.62), 76, "T: ventrikül repolarizasyonu", "body", fs2=11)
s.text(X(0.62), 94, "(depolarizasyonun sona ermesi)", "sub", fs2=10.5)
s.text(X(0.62), 120, "QT: ventrikül depolarizasyonu +", "body", fs2=11)
s.text(X(0.62), 136, "repolarizasyonu = ventrikül kasılması", "body", fs2=11)
s.save(os.path.join(OUT, "k5_ekg.svg"))


# 3. Akciğer hacim ve kapasiteleri
W, H = 660, 262
s = SVG(W, H, "Akciğer hacimleri ve kapasiteleri: IRV, TV, ERV, RV ve bunlardan oluşan kapasiteler", "vol")
x0, wbar = 60, 120
scale = 0.032  # px / mL
yb = 225
vols = [("Rezidüel hacim (RV)", 1200, MAG), ("Ekspirasyon rezervi (ERV)", 1100, NEU), ("Soluk hacmi (TV)", 500, CYAN),
        ("İnspirasyon rezervi (IRV)", 3000, NEU)]
y = yb
mid = {}
for name, v, col in vols:
    h = v * scale
    s.add(f'<rect x="{x0}" y="{y - h:.1f}" width="{wbar}" height="{h:.1f}" fill="white" stroke="{col}" stroke-width="1.5"/>')
    s.text(x0 + wbar / 2, y - h / 2 + 4, f"{v} mL", "body", "middle", fs2=10.5)
    s.text(x0 - 6, y - h / 2 + 4, name.split(" (")[1][:-1], "cyanb" if col == CYAN else ("magb" if col == MAG else "title"), "end", fs1=11, fs2=10.5)
    mid[name] = (y - h, y)
    y -= h
top = y


def brace(x, y1, y2, text, sub):
    s.add(f'<path d="M{x},{y1:.1f} L{x + 8},{y1:.1f} L{x + 8},{y2:.1f} L{x},{y2:.1f}" fill="none" stroke="{NEU}" stroke-width="1"/>')
    s.text(x + 14, (y1 + y2) / 2 - 2, text, "title", fs1=11.5)
    s.text(x + 14, (y1 + y2) / 2 + 12, sub, "sub", fs2=10)


rv = mid["Rezidüel hacim (RV)"]
erv = mid["Ekspirasyon rezervi (ERV)"]
tv = mid["Soluk hacmi (TV)"]
irv = mid["İnspirasyon rezervi (IRV)"]
brace(x0 + wbar + 10, irv[0], tv[1], "İnsp. kapasitesi ≈ 3500", "IRV + TV")
brace(x0 + wbar + 10, erv[0], rv[1], "FRC ≈ 2300", "ERV + RV · RV = FRC − ERV")
brace(x0 + wbar + 180, irv[0], erv[1], "Vital kapasite ≈ 4600", "IRV + TV + ERV")
brace(x0 + wbar + 345, irv[0], rv[1], "TLC ≈ 5800", "VC + RV")
s.text(x0 + wbar + 24, H - 6, "RV, FRC ve TLC spirometreyle ölçülemez (helyum dilüsyonu, pletismografi)", "mag", fs2=10.5)
s.save(os.path.join(OUT, "k5_hacim.svg"))
print("ok")
