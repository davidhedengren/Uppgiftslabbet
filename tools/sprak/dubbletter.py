"""Hitta dubbletter och drillserier i en bank, som underlag för lärarens beslut (kvalitetslyftet fas 5).

Användning: python -X utf8 tools/sprak/dubbletter.py mato1 > ut.json

Tre slag av fynd:
  samma_text   – samma huvudtext (utan html och figurer), oavsett område.
  samma_matte  – samma matematiska innehåll (alla formler lika, minst en formel på minst 8 tecken) och samma svar,
                 men annan text. Typfallet är samma uttryck i två områden.
  drillserie   – minst fyra uppgifter i samma område vars text blir likadan när talen ersätts med #.
"""
import sys, re, json, html, collections, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprakverktyg import Bank

def ren(t):
    t = re.sub(r'<span class="fig[^"]*">.*?</span>', ' [figur] ', t, flags=re.S)
    t = re.sub(r'<div class="fig[^"]*">.*?</div>', ' [figur] ', t, flags=re.S)
    t = re.sub(r'<svg.*?</svg>', ' [figur] ', t, flags=re.S)
    t = re.sub(r'<table.*?</table>', ' [tabell] ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()

def formler(t):
    f = re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', t, flags=re.S)
    return tuple(re.sub(r'\s+', '', (a or b_)).replace('dfrac', 'frac').rstrip('.') for a, b_ in f)

def mall(t):
    t = re.sub(r'\d+(?:[.,]\d+|\{,\}\d+)?', '#', ren(t))
    return t

def kort(u):
    return {"id": u["id"], "omr": u.get("omr"), "niva": u.get("traningsniva"), "figur": "[figur]" in ren(u["t"]),
            "text": ren(u["t"])[:220], "svar": u.get("rättSvar")}

def main(kod):
    b = Bank(kod)
    arr = [u for u in b.arr if u.get("t")]
    ut = {"bank": kod, "samma_text": [], "samma_matte": [], "drillserie": []}

    g = collections.defaultdict(list)
    for u in arr:
        g[ren(u["t"])].append(u)
    for k, us in g.items():
        if len(us) > 1:
            ut["samma_text"].append([kort(u) for u in us])

    sedda = {frozenset(u["id"] for u in us) for us in g.values() if len(us) > 1}
    g = collections.defaultdict(list)
    for u in arr:
        f = formler(u["t"])
        if f and max(len(x) for x in f) >= 8:
            g[(f, json.dumps(u.get("rättSvar"), ensure_ascii=False, sort_keys=True))].append(u)
    for k, us in g.items():
        if len(us) > 1 and frozenset(u["id"] for u in us) not in sedda and len({ren(u["t"]) for u in us}) > 1:
            ut["samma_matte"].append([kort(u) for u in us])

    g = collections.defaultdict(list)
    for u in arr:
        g[(u.get("omr"), mall(u["t"]))].append(u)
    for (omr, m), us in g.items():
        if len(us) >= 4 and len({ren(u["t"]) for u in us}) == len(us):
            ut["drillserie"].append({"omr": omr, "mall": m[:220], "antal": len(us),
                                     "nivaer": sorted({u.get("traningsniva") for u in us}),
                                     "kort": [kort(u) for u in us]})
    ut["drillserie"].sort(key=lambda d: (d["omr"] or "", -d["antal"]))
    json.dump(ut, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
