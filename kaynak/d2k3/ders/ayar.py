# -*- coding: utf-8 -*-
# Etkin kitabin ayarlari. Kitap adi D2K3_KITAP ortam degiskeninden gelir; ayarlar <kitap>/ayar.json icindedir.
import json, os
KOK = os.path.dirname(os.path.abspath(__file__))
KITAP = os.environ["D2K3_KITAP"]
KDIZ = os.path.join(KOK, KITAP)
A = json.load(open(os.path.join(KDIZ, "ayar.json"), encoding="utf-8"))
