import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b14.txt")
f.sil(3)
f.yeni_sorular(["Uyku hastalığı ilaçları", "İlaç–hastalık yanlışı", "Gebelikte toksoplazmoz"])
f.yaz()
