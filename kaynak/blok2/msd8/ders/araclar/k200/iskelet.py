# Bolum iskeleti: baslik/tablo satirlari + paragrafin baslangici + sari bilgiler (==...==)
import re, sys
ad = sys.argv[1]; a = int(sys.argv[2]) if len(sys.argv) > 2 else 1; b = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
kok = int(sys.argv[4]) if len(sys.argv) > 4 else 110
L = open("/home/user/claude/kaynak/blok2/msd8/ders/icerik/" + ad, encoding="utf-8").read().split("\n")
for i, s in enumerate(L, 1):
    if i < a or i > b or not s.strip(): continue
    sari = re.findall(r"==(.+?)==", s)
    if s.startswith(("#", "|=", "|%")) :
        print(f"{i}: {s[:140]}")
    elif s.startswith("|"):
        print(f"{i}: {s[:150]}{'…' if len(s) > 150 else ''}" + (f"  [S: {' / '.join(x[:60] for x in sari)}]" if sari else ""))
    else:
        y = f"  [S: {' / '.join(x[:70] for x in sari)}]" if sari else ""
        print(f"{i}: {s[:kok]}{'…' if len(s) > kok else ''}{y}   ({len(s)})")
