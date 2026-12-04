"""Plockar ut själva uppgiftstexten ur NP-korpusen: textstycken som slutar med en poängmarkering (1/0/0)."""
import json, re, os
S = os.environ.get("KORPUS", os.path.dirname(os.path.abspath(__file__)))   # mapp med np.json, npuppg.json och larare.json
np_ = json.load(open(os.path.join(S, "np.json"), encoding="utf8"))
P = re.compile(r"\(\s*\d+\s*/\s*\d+\s*/\s*\d+\s*\)")
ut = []
for x in np_:
    t = x["text"]
    sist = 0
    segment = []
    for m in P.finditer(t):
        bit = t[sist:m.start()]
        sist = m.end()
        rader = []
        for r in bit.split("\n"):
            r = r.strip().strip("_").strip()
            if not r or "NpMa" in r or re.fullmatch(r"[\d\W]{0,4}|[a-zA-Z]\)?", r):
                continue
            if len(r.split()) < 2 and not r.endswith((".", "?")):
                continue
            if re.search(r"Delprov|Digitala verktyg|provhäftet|Skriv ditt namn|Provtid|Hjälpmedel|Bedömning|poäng|Kravgräns|Del [BCD]\b|Uppgift\s+\d", r):
                continue
            rader.append(r)
        s = " ".join(rader)
        s = re.sub(r"\s+", " ", s).strip()
        if len(s.split()) >= 3:
            segment.append(s)
    for s in segment:
        ut.append({"fil": x["fil"], "kurs": x["kurs"], "text": s})
BRUS = re.compile(r"bedömning|Allmän information|kunskapsnivå|Inledning \.|Godtagbart|eleven svarar|Eleven |redovis-|\.{6}|Provet består|minuter\.|Kursprov i|Formelblad|termi- nologi|Kravgräns|provbetyg", re.I)
ut = [u for u in ut if not BRUS.search(u["text"])]
json.dump(ut, open(os.path.join(S, "npuppg.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ut), "uppgiftsdelar", sum(len(u["text"].split()) for u in ut), "ord")
