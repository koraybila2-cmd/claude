# Crimson Text ve Fira Sans (SIL OFL) icin Turkce karakterli TTF uretir.
# Girdi: npm "@fontsource/crimson-text" ve "@fontsource/fira-sans" paketlerinin woff dosyalari (latin + latin-ext [+ greek]).
# Cikti: ders/fontlar/*.ttf   Kullanim: python3 -I font_hazirla.py <crimson_files_dir> <fira_files_dir>
import sys, os
from fontTools.ttLib import TTFont
from fontTools import merge
ct, fs = sys.argv[1:3]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontlar")
os.makedirs(OUT, exist_ok=True)
DROP = ["GSUB", "GPOS", "GDEF", "kern", "BASE", "JSTF", "MATH", "DSIG", "hdmx", "LTSH", "VDMX", "gasp", "prep", "fpgm", "cvt ", "STAT", "meta", "morx", "mort"]
def birlestir(dosyalar, cikti):
    m = merge.Merger(options=merge.Options(drop_tables=DROP))
    f = m.merge(dosyalar)
    f.flavor = None
    f.save(cikti)
    print("yazildi", cikti, len(f.getGlyphOrder()), "glif")
# (cikti adi, klasor, aile, agirlik, stil, altkumeler)
ISLER = [
    ("CrimsonText-Regular", ct, "crimson-text", 400, "normal", ["latin", "latin-ext"]),
    ("CrimsonText-Italic", ct, "crimson-text", 400, "italic", ["latin", "latin-ext"]),
    ("CrimsonText-Bold", ct, "crimson-text", 700, "normal", ["latin", "latin-ext"]),
    ("CrimsonText-BoldItalic", ct, "crimson-text", 700, "italic", ["latin", "latin-ext"]),
    ("FiraSans-Light", fs, "fira-sans", 300, "normal", ["latin", "latin-ext", "greek"]),
    ("FiraSans-Regular", fs, "fira-sans", 400, "normal", ["latin", "latin-ext", "greek"]),
    ("FiraSans-Italic", fs, "fira-sans", 400, "italic", ["latin", "latin-ext", "greek"]),
    ("FiraSans-Medium", fs, "fira-sans", 500, "normal", ["latin", "latin-ext", "greek"]),
    ("FiraSans-SemiBold", fs, "fira-sans", 600, "normal", ["latin", "latin-ext", "greek"]),
    ("FiraSans-BoldItalic", fs, "fira-sans", 700, "italic", ["latin", "latin-ext", "greek"]),
]
for ad, klasor, aile, w, st, alt in ISLER:
    yollar = [os.path.join(klasor, f"{aile}-{a}-{w}-{st}.woff") for a in alt]
    birlestir(yollar, os.path.join(OUT, ad + ".ttf"))
