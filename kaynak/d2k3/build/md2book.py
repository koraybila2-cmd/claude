"""Kısa işaretleme dilinden kitap HTML'i üretir.
kullanım: md2book.py <src_dizini> <çıktı_dizini>

Satır başı işaretleri:
  #  kicker | başlık            bölüm başlığı (dosyada bir kez)
  >  metin                      bölüm girişi
  ## başlık                     alt bölüm (h3); ### başlık → h2 düzeyinde bölüm
  - / 1.                        listeler
  | a | b |                     tablo (ilk satır başlık; '|=' ile başlarsa split tablo)
  !F dosya w60 alt :: açıklama :: kaynak         tek şekil
  !P dosya esneklik alt :: açıklama :: kaynak    yan yana şekiller (ardışık !P satırları tek çift olur)
  !H ETİKET: metin              camgöbeği vurgu;  !K ETİKET: metin  ikinci renk vurgu
  =  madde                      "Akılda kalması gerekenler" kutusu
  !Y 1,2,3|etiket;etiket        yıl grafiği
  !Q                            çıkmış sorular bölümünü açar (## gibi)
  ? yıl | soru                  soru kartı; sonraki satırlar:
      * A) .. · B) ..           şıklar
      + B. açıklama             doğru cevap ("Doğru: B.")  ya da  +~ B. açıklama ("Önerilen cevap")
      ~ metin                   diğer şıkların açıklaması (birden çok olabilir)
      @ kaynak
  !RAW ... !END                 ham HTML
Satır içi: **kalın**, _{alt}, ^{üst}, [[kaynak]] → (kaynak)
"""
import html
import os
import re
import sys


def inl(s):
    s = s.strip()
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"_\{(.+?)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\^\{(.+?)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="cite">(\1)</span>', s)
    s = re.sub(r"&(?!\w+;|#\d+;)", "&amp;", s)
    s = re.sub(r"<(?!/?(strong|sub|sup|span|em|br|a)\b)", "&lt;", s)
    return s


def convert(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    base = os.path.basename(path)
    m = re.match(r"(\d+)", base)
    chap = int(m.group(1))
    out, st = [], {"sec": False, "fig": 0, "q": 0}

    def close():
        if st["sec"]:
            out.append("  </div>")
            st["sec"] = False

    def opensec(t, lvl):
        close()
        out.append('\n  <div class="book-section">')
        st["sec"] = True
        if t:
            out.append(f'    <h{lvl} class="book-h{lvl}">{inl(t)}</h{lvl}>')

    def fig(spec, flex=None):
        head, cap, ref = [x.strip() for x in (spec.split("::") + ["", ""])[:3]]
        parts = head.split(None, 2)
        f, w, alt = parts[0], parts[1], parts[2] if len(parts) > 2 else ""
        st["fig"] += 1
        no = f"Şekil {chap}.{st['fig']}."
        r = f' <span class="slide-ref">{inl(ref)}</span>' if ref else ""
        alt = html.escape(alt or cap[:60], quote=True)
        if flex is None:
            return (f'    <figure class="chart-figure">\n      <img class="fig-img {w}" src="img/{f}.jpg" alt="{alt}">\n'
                    f'      <figcaption class="chart-caption">{no} {inl(cap)}{r}</figcaption>\n    </figure>')
        return (f'      <figure class="chart-figure" style="flex:{w}">\n        <img class="fig-img w100" src="img/{f}.jpg" alt="{alt}">\n'
                f'        <figcaption class="chart-caption">{no} {inl(cap)}{r}</figcaption>\n      </figure>')

    i, n = 0, len(lines)
    while i < n:
        l = lines[i].rstrip()
        if not l.strip():
            i += 1
            continue
        if l.startswith("!RAW"):
            i += 1
            while lines[i].strip() != "!END":
                out.append(lines[i]); i += 1
            i += 1
            continue
        if l.startswith("# "):
            k, t = [x.strip() for x in l[2:].split("|", 1)]
            out += ['  <section class="chapter">', f'  <p class="chapter-kicker">{inl(k)}</p>', f'  <h2 class="chapter-title">{inl(t)}</h2>']
        elif l.startswith("> "):
            out.append(f'  <p class="chapter-lead">{inl(l[2:])}</p>')
        elif l.startswith("### "):
            opensec(l[4:], 2)
        elif l.startswith("## "):
            opensec(l[3:], 3)
        elif l.startswith("!Y "):
            opensec("Bu Bölümden Yıllara Göre Soru Sayısı", 2)
            v, lab = l[3:].split("|")
            out.append(f'    <figure class="chart-figure">\n      <!--YIL:{v.strip()}|{lab.strip()}|130-->\n    </figure>')
        elif l.startswith("!C "):
            nm, cap = l[3:].split("::")
            out.append(f'    <figure class="chart-figure">\n      <!--CHART:{nm.strip()}-->\n      <figcaption class="chart-caption">{inl(cap)}</figcaption>\n    </figure>')
        elif l.startswith("!Q"):
            t = l[2:].strip() or "Çıkmış Sorular ve Çözümleri"
            opensec(t, 2)
            i += 1
            while i < n and not lines[i].strip().startswith("?"):
                if lines[i].strip():
                    out.append(f'    <p class="book-p">{inl(lines[i])}</p>')
                i += 1
            out.append('    <div class="qa-list">')
            while i < n and (not lines[i].strip() or lines[i].startswith("?")):
                if not lines[i].strip():
                    i += 1
                    continue
                y, q = [x.strip() for x in lines[i][1:].split("|", 1)]
                st["q"] += 1
                if y == "YENİ":
                    y = '<span class="tag tag-new">YENİ SORU</span>'
                opts, body, src = "", [], ""
                i += 1
                while i < n and lines[i].strip() and lines[i][0] in "*+~@":
                    s = lines[i]
                    if s[0] == "*":
                        opts = f'<span class="opts">{inl(s[1:])}</span>'
                    elif s.startswith("+~"):
                        a, t = s[2:].strip().split(".", 1)
                        body.append(f'<p><span class="opt-correct">Önerilen cevap: {inl(a)}.</span> {inl(t)}</p>')
                    elif s[0] == "+":
                        a, t = s[1:].strip().split(".", 1)
                        body.append(f'<p><span class="opt-correct">Doğru: {inl(a)}.</span> {inl(t)}</p>')
                    elif s[0] == "~":
                        body.append(f"<p>{inl(s[1:])}</p>")
                    else:
                        src = inl(s[1:])
                    i += 1
                if not body:
                    raise SystemExit(f"{base}: soru {st['q']} cevapsız: {q[:60]}")
                out.append('      <div class="card">')
                out.append(f'        <div class="card-kicker">Soru {st["q"]} · {y}</div>')
                out.append(f'        <div class="card-title">{inl(q)}{opts}</div>')
                out.append('        <div class="card-body">\n          ' + "\n          ".join(body) + "\n        </div>")
                if src:
                    out.append(f'        <div class="card-source">{src}</div>')
                out.append("      </div>")
            out.append("    </div>")
            continue
        elif l.startswith("!F "):
            out.append(fig(l[3:]))
        elif l.startswith("!P "):
            fs = []
            while i < n and lines[i].startswith("!P "):
                fs.append(fig(lines[i][3:], True)); i += 1
            if len(fs) < 2:
                raise SystemExit(f"{base}: tek !P: {l[:60]}")
            out.append('    <div class="fig-pair">\n' + "\n".join(fs) + "\n    </div>")
            continue
        elif l.startswith("!H ") or l.startswith("!K "):
            tag, t = l[3:].split(":", 1)
            c = "tag-cyan" if l[1] == "H" else "tag-accent-2"
            out.append(f'    <div class="hl-block"><span class="tag {c} highlight-tag">{inl(tag)}</span>\n    <p class="book-p">{inl(t)}</p>\n    </div>')
        elif l.startswith("= "):
            it = []
            while i < n and lines[i].startswith("= "):
                it.append(f"        <li>{inl(lines[i][2:])}</li>"); i += 1
            out.append('    <div class="keybox"><div class="keybox-title">Akılda kalması gerekenler</div>\n      <ul>\n' + "\n".join(it) + "\n      </ul>\n    </div>")
            continue
        elif l.startswith("|"):
            split = l.startswith("|=")
            rows = []
            while i < n and lines[i].startswith("|"):
                r = lines[i].rstrip()
                r = r[2:] if r.startswith("|=") else r[1:]
                rows.append([c.strip() for c in r.rstrip("|").split("|")]); i += 1
            nc = len(rows[0])
            for r in rows:
                if len(r) != nc:
                    raise SystemExit(f"{base}: tablo sütun sayısı tutmuyor: {r}")
            out.append(f'    <table class="table compact{" split" if split else ""}">')
            out.append("      <thead><tr>" + "".join(f"<th>{inl(c)}</th>" for c in rows[0]) + "</tr></thead>\n      <tbody>")
            for r in rows[1:]:
                out.append("        <tr>" + "".join(f"<td>{inl(c)}</td>" for c in r) + "</tr>")
            out.append("      </tbody>\n    </table>")
            continue
        elif re.match(r"- ", l) or re.match(r"\d+\. (?![a-zçğıöşü])", l):
            ol = not l.startswith("- ")
            it = []
            while i < n and (lines[i].startswith("- ") if not ol else re.match(r"\d+\. (?![a-zçğıöşü])", lines[i])):
                it.append("      <li>" + inl(re.sub(r"^(- |\d+\. )", "", lines[i])) + "</li>"); i += 1
            t = "ol" if ol else "ul"
            out.append(f'    <{t} class="book-list">\n' + "\n".join(it) + f"\n    </{t}>")
            continue
        elif l[0] in "!+~@?" or l.startswith("* "):
            raise SystemExit(f"{base}:{i+1}: tanınmayan satır: {l[:80]}")
        else:
            if not st["sec"]:
                opensec("", 3)
            out.append(f'    <p class="book-p">{inl(l)}</p>')
        i += 1
    close()
    out.append("  </section>")
    return "\n".join(out) + "\n", st


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    for f in sorted(os.listdir(src)):
        if not f.endswith(".txt"):
            continue
        h, st = convert(os.path.join(src, f))
        for im in re.findall(r'src="(img/[^"]+)"', h):
            if not os.path.exists(os.path.join(dst, im)):
                raise SystemExit(f"{f}: görsel yok: {im}")
        open(os.path.join(dst, f[:-4] + ".html"), "w", encoding="utf-8").write(h)
        print(f, "şekil", st["fig"], "soru", st["q"])
