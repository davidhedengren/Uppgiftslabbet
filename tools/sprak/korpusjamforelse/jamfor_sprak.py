"""Jämför språket i NP, lärarens egna filer och uppgiftsbankerna: frekvens per 10 000 ord."""
import json, re, sys, collections, os
S = os.environ.get("KORPUS", os.path.dirname(os.path.abspath(__file__)))   # mapp med np.json, npuppg.json och larare.json
UL = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))

def rens(t):
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\\\(|\\\)|\\\[|\\\]", " ", t)
    t = re.sub(r"\\(frac|cdot|text|mathrm|left|right|quad|qquad|,|;)", " ", t)
    t = t.replace("&lt;", "<").replace("&gt;", ">").replace("&nbsp;", " ").replace("\u00ad", "")
    return re.sub(r"\s+", " ", t).strip()

def bank(fil):
    s = open(os.path.join(UL, fil), encoding="utf8").read()
    L = json.loads(s[s.index("["):s.rindex("]") + 1])
    ut = []
    for u in L:
        ut.append(rens(u.get("t") or ""))
    return ut

np_ = json.load(open(os.path.join(S, "npuppg.json"), encoding="utf8"))
lar = json.load(open(os.path.join(S, "larare.json"), encoding="utf8"))
K = {
    "NP matte": [rens(x["text"]) for x in np_ if x["fil"].startswith("Matematik")],
    "NP fysik": [rens(x["text"]) for x in np_ if x["fil"].startswith("Fysik")],
    "Lärare matte": [rens(" ".join(x["text"])) for x in lar if not x["kurs"].startswith("Fysik")],
    "Lärare fysik": [rens(" ".join(x["text"])) for x in lar if x["kurs"].startswith("Fysik")],
    "Bank matte": sum((bank(f) for f in ["uppgifterma1.js", "uppgifterma2.js", "uppgiftermato1.js", "uppgiftermato2.js", "uppgiftermatf1.js"]), []),
    "Bank fysik": sum((bank(f) for f in ["uppgifter.js", "uppgifter2.js"]), []),
}
ORD = {k: sum(len(t.split()) for t in v) for k, v in K.items()}
TXT = {k: "\n".join(v) for k, v in K.items()}

def tabell(fraser, titel):
    print("\n##", titel)
    print("fras".ljust(46) + "".join(k[:12].rjust(13) for k in K))
    for f in fraser:
        r = re.compile(f)
        rad = f[:45].ljust(46)
        for k in K:
            n = len(r.findall(TXT[k]))
            rad += f"{1e4 * n / ORD[k]:13.1f}"
        print(rad)

if __name__ == "__main__":
    print({k: ORD[k] for k in K})
    import importlib.util
    spec = importlib.util.spec_from_file_location("fr", os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1]))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for titel, fr in m.GRUPPER:
        tabell(fr, titel)
