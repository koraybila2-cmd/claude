# Sorulari benzerlige gore kumeler -> yeni/kumeler.json  (python3 -I yeni/kumele.py [esik])
import json, re, math, collections, sys
d = json.load(open("yeni/sorular.json", encoding="utf-8"))
def tok(t):
    w = re.findall(r"[a-zçğıöşü0-9]+", t.replace("İ", "i").replace("I", "ı").lower())
    w = [x[:6] for x in w if len(x) > 2]
    return collections.Counter(w + [a + "_" + b for a, b in zip(w, w[1:])])
def metin(o):
    a = dict(o["sik"]).get(o["cevap"], "") if o["cevap"] else o["cevap_metin"]
    return " ".join(o["kok"]) + " || " + a
V = [tok(metin(o)) for o in d]
df = collections.Counter(); [df.update(set(v)) for v in V]; N = len(V)
def vec(c):
    v = {k: (1 + math.log(n)) * math.log((1 + N) / (1 + df[k])) for k, n in c.items()}; z = math.sqrt(sum(x * x for x in v.values())) or 1
    return {k: x / z for k, x in v.items()}
W = [vec(c) for c in V]
def sim(i, j): a, b = W[i], W[j]; return sum(x * b.get(k, 0) for k, x in a.items())
if __name__ == "__main__":
    esik = float(sys.argv[1]) if len(sys.argv) > 1 else 0.55
    par = list(range(N))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for i in range(N):
        if d[i]["bos"]: continue
        for j in range(i + 1, N):
            if d[j]["bos"]: continue
            if d[i]["sinav"] != d[j]["sinav"] and sim(i, j) >= esik: par[f(i)] = f(j)
    K = collections.defaultdict(list)
    for i in range(N):
        if not d[i]["bos"]: K[f(i)].append(i)
    out = [[f'{d[i]["yil"]}-{d[i]["no"]}' for i in sorted(g, key=lambda i: (d[i]["sinav"], d[i]["no"]))] for g in K.values()]
    out.sort(key=lambda g: (-len(g), g[0]))
    json.dump(out, open("yeni/kumeler.json", "w"), ensure_ascii=False, indent=0)
    print(len(out), "kume;", collections.Counter(len(g) for g in out))
