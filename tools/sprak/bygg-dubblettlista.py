"""Bygg granskningslistan över Ma3c-dubbletter (kvalitetslyftet fas 5, 2026-12-17).

Användning: python -X utf8 tools/sprak/bygg-dubblettlista.py
Skriver granskning/2026-12-16/fas5/ma3c-dubbletter.md och .json.

Underlag: automatisk sökning (samma text, samma formler och svar, drillmallar med minst fyra kort i samma område)
och de par och serier som noterades vid genomläsningen ("Fråga läraren" i agent/SPRAK_TOPPKLASS_2026-12-16.md).
"""
import sys, re, json, os, collections
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HÄR)
from sprakverktyg import Bank
from dubbletter import ren, formler, mall

ROT = os.path.dirname(os.path.dirname(HÄR))
b = Bank('mato1')
ID = {u['id']: u for u in b.arr}


def generisk(f):
    return re.fullmatch(r"(?:[fgh]|\^\{\\prime\}|'|\(x\)|\\prime|[{}^]|derivatan)*", f) is not None

def ratt_svar(u):
    if u.get("alternativ"):
        return [a.get("txt") for a in u["alternativ"] if isinstance(a, dict) and a.get("ratt")]
    return u.get("rättSvar")

def kort(i):
    u = ID[i]
    return {"id": i, "omr": u.get("omr"), "niva": int(u.get("traningsniva") or 0), "text": ren(u["t"]),
            "svar": ratt_svar(u)}

# --- Samma uppgift -------------------------------------------------------------------------------------------
grupper = []
g = collections.defaultdict(list)
for u in b.arr:
    if u.get("t"):
        g[ren(u["t"])].append(u["id"])
grupper += [ids for ids in g.values() if len(ids) > 1]
g = collections.defaultdict(list)
for u in b.arr:
    if not u.get("t"):
        continue
    f = tuple(x for x in formler(u["t"]) if not generisk(x))
    if f and max(len(x) for x in f) >= 8:
        g[(f, json.dumps(u.get("rättSvar"), ensure_ascii=False, sort_keys=True))].append(u["id"])
grupper += [ids for ids in g.values() if len(ids) > 1]
NOTERADE = [
    ['2.109', '2.408'], ['2.427', '2.707'], ['2.806', '2.817'], ['2.237', '2.253'], ['2.11', '2.400'],
    ['2.15', '2.402'], ['2.23', '2.403'], ['2.218', '2.260'], ['2.568', '3.210'], ['2.629', '2.764'],
    ['2.742', '3.1094'], ['3.211', '2.567'], ['2.691', '2.718'], ['1.260', '1.278', '1.133'],
    ['1.118', '1.157', '3.39'], ['1.1452', '1.1616'], ['3.864', '3.922', '3.997'], ['3.1068', '3.1069'],
    ['1.471', '1.560'], ['1.102', '1.287'], ['1.23', '1.98'], ['1.68', '1.533'], ['4.17', '4.125'],
    ['4.03', '4.248'], ['4.23', '4.108'], ['4.83', '4.110'], ['4.73', '4.106'],
]
grupper += [[i for i in p if i in ID] for p in NOTERADE]
# slå ihop grupper som delar kort
sammanslagna = []
for ids in grupper:
    s = set(ids)
    for m in [m for m in sammanslagna if m & s]:
        s |= m
        sammanslagna.remove(m)
    sammanslagna.append(s)

def nyckel(i):
    a, _, c = i.partition('.')
    return (int(a), int(c))

def forslag_par(ks):
    """Byt tal där samma uppgift står två gånger i samma område; behåll upprepning i ett nytt område."""
    per_omr = collections.defaultdict(list)
    for k in ks:
        per_omr[k["omr"]].append(k)
    inom = max(per_omr.values(), key=len)
    if len(inom) < 2:
        return "Behåll båda (repetition i ett nytt område)"
    if len({k["niva"] for k in inom}) == 1:
        mal = max((k["id"] for k in inom), key=nyckel)
        return f"Ändra {mal} (byt tal eller fråga)"
    mal = min(inom, key=lambda k: (k["niva"], nyckel(k["id"])))["id"]
    return f"Ändra {mal}, den på lägst nivå (byt tal eller fråga)"

par = []
for s in sammanslagna:
    ids = sorted(s, key=nyckel)
    if len(ids) < 2:
        continue
    ks = [kort(i) for i in ids]
    # samma figurfråga i olika områden räknas inte som dubblett
    if len({k["text"] for k in ks}) == 1 and "[figur]" in ks[0]["text"] and len({k["omr"] for k in ks}) > 1:
        continue
    par.append({"kort": ks, "forslag": forslag_par(ks)})
par.sort(key=lambda p: (p["kort"][0]["omr"], nyckel(p["kort"][0]["id"])))

# --- Drillserier ---------------------------------------------------------------------------------------------
serier = {}
g = collections.defaultdict(list)
for u in b.arr:
    if u.get("t"):
        g[(u.get("omr"), mall(u["t"]))].append(u["id"])
for (omr, m), ids in g.items():
    if len(ids) >= 4 and len({ren(ID[i]["t"]) for i in ids}) == len(ids):
        serier[frozenset(ids)] = m

def regexserie(omr, mönster):
    return [u["id"] for u in b.arr if u.get("omr") == omr and re.search(mönster, ren(u.get("t", "")))]

NOTERADE_SERIER = [
    ("Rektangel med given omkrets", ['2.689', '3.868', '3.879', '3.883', '3.933', '3.935', '3.1049']),
    ("Rektangulär hage mot en vägg", ['3.345', '3.885', '3.911', '3.1065']),
    ("Förenkla f(x + h) − f(x)", [f'1.{n}' for n in range(1129, 1145)]),
    ("Flöde i liter per minut, hur mycket passerar", ['3.902', '3.903', '3.904', '3.1023', '3.1024', '3.1036', '3.1037',
                                                       '3.1041', '3.1047', '3.1051', '3.1061', '3.1095', '3.1118']),
    ("Primitiv funktion med F(0) given, bestäm F(1)", regexserie('primitiva_villkor', r'F\(0\)=.*Bestäm \\\(F\(1\)')),
    ("Hur många nollställen har derivatan?", ['3.829', '3.835', '3.837', '3.844', '3.854', '3.866', '3.873', '3.881', '3.915']),
    ("Samma polynom, två koefficienter byts", ['2.62', '2.66', '2.70', '2.74', '2.78']),
]
namn = {}
for rubrik, ids in NOTERADE_SERIER:
    ids = [i for i in ids if i in ID]
    if len(ids) >= 3:
        s = frozenset(ids)
        for k in [k for k in serier if k & s]:
            s |= k
            del serier[k]
        serier[s] = rubrik
        namn[s] = rubrik
drill = []
for s, m in serier.items():
    ks = [kort(i) for i in sorted(s, key=nyckel)]
    niv = sorted({k["niva"] for k in ks})
    rubrik = namn.get(s) or m[:90]
    svar = {json.dumps(k["svar"], ensure_ascii=False, sort_keys=True) for k in ks}
    if len(svar) == 1 and len(ks) >= 4:
        f = f"Alla {len(ks)} kort har samma svar: variera så att svaret skiljer sig" + (
            " (till exempel dubbelrot eller ingen rot)" if "nollställen" in rubrik else "")
    elif max(niv) <= 2 and len(ks) >= 7:
        f = "Behåll 4–5 som mängdträning, variera frågan i resten"
    elif max(niv) <= 2:
        f = "Behåll som mängdträning (nivå 1–2, beslutet om variationsprofil)"
    else:
        f = "Behåll 3–4 kort, variera frågan i resten (granska baklänges, tolka, jämför)"
    drill.append({"rubrik": rubrik, "omr": ks[0]["omr"], "antal": len(ks), "nivaer": niv, "kort": ks, "forslag": f})
drill.sort(key=lambda d: (d["omr"], -d["antal"]))

FEL_OMRADE = [i for i in ['2.85', '2.90', '2.95', '2.100', '2.105', '2.110', '2.115', '2.120', '2.266', '2.273',
                          '2.374', '2.380', '2.418', '3.221', '3.245', '3.611', '3.612'] if i in ID]

# --- Skriv --------------------------------------------------------------------------------------------------
ut = os.path.join(ROT, 'granskning', '2026-12-16', 'fas5')
os.makedirs(ut, exist_ok=True)
json.dump({"par": par, "drillserier": drill, "fel_omrade": FEL_OMRADE}, open(os.path.join(ut, 'ma3c-dubbletter.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

def kortad(t, n=110):
    t = t.replace('|', '\\|')
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'

L = []
L.append('# Ma3c: dubbletter och drillserier att besluta om')
L.append('')
L.append('Byggd 2026-12-17 med `python -X utf8 tools/sprak/bygg-dubblettlista.py` ur `uppgiftermato1.js`, efter att hela Ma3c')
L.append('lästs område för område i kvalitetslyftets fas 5. Ingenting här är ändrat i banken: listan väntar på dina beslut.')
L.append('')
L.append('**Så fyller du i:** skriv i kolumnen Beslut, till exempel *ok*, *byt tal*, *ta bort 3.886* eller *variera*. ')
L.append('Förslaget är mitt. *Byt tal* behåller kortets id och dess plats i nivåer och pass. ')
L.append('*Ta bort* gör banken mindre, men elevernas tidigare resultat på kortet kan då sluta synas.')
L.append('')
L.append(f'- Samma uppgift två eller flera gånger: **{len(par)} grupper** ({sum(len(p["kort"]) for p in par)} kort).')
L.append(f'- Drillserier med nästan likadana kort: **{len(drill)} serier** ({sum(d["antal"] for d in drill)} kort).')
L.append(f'- Kort som ligger i fel område: **{len(FEL_OMRADE)} kort** i `andraderivatan`.')
L.append('')
L.append('## 1. Samma uppgift')
L.append('')
L.append('Samma formler och samma svar, eller par som noterades vid läsningen. Texten är förkortad.')
L.append('')
L.append('| # | Kort | Område | Nivå | Uppgift | Förslag | Beslut |')
L.append('|---:|---|---|---|---|---|---|')
for n, p in enumerate(par, 1):
    for j, k in enumerate(p["kort"]):
        L.append(f'| {n if j == 0 else ""} | {k["id"]} | {k["omr"]} | {k["niva"]} | {kortad(k["text"])} | '
                 f'{p["forslag"] if j == 0 else ""} | |')
L.append('')
L.append('## 2. Drillserier')
L.append('')
L.append('Enligt beslutet om variationsprofilen (fas 3) är upprepning bra på nivå 1–2. Serierna på högre nivå föreslås ')
L.append('bli kortare eller varierade.')
L.append('')
L.append('| # | Serie | Område | Kort | Nivå | Förslag | Beslut |')
L.append('|---:|---|---|---|---|---|---|')
for n, d in enumerate(drill, 1):
    niv = '–'.join(str(x) for x in (d["nivaer"][0], d["nivaer"][-1])) if len(d["nivaer"]) > 1 else str(d["nivaer"][0])
    L.append(f'| {n} | {kortad(d["rubrik"], 80)} | {d["omr"]} | {", ".join(k["id"] for k in d["kort"])} ({d["antal"]}) | '
             f'{niv} | {d["forslag"]} | |')
L.append('')
L.append('## 3. Kort i fel område')
L.append('')
L.append('De här korten i `andraderivatan` handlar om växande, avtagande och extrempunkter utifrån f′, inte om andraderivatan. ')
L.append('Förslag: flytta dem till `extrempunkter` eller `derivatan_och_grafen` (bara områdesfältet ändras, inte texten).')
L.append('')
L.append('| Kort | Nivå | Uppgift | Beslut |')
L.append('|---|---|---|---|')
for i in FEL_OMRADE:
    k = kort(i)
    L.append(f'| {i} | {k["niva"]} | {kortad(k["text"])} | |')
L.append('')
open(os.path.join(ut, 'ma3c-dubbletter.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
print(len(par), 'grupper,', len(drill), 'serier,', len(FEL_OMRADE), 'fel område')
