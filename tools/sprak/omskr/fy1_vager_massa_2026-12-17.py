# Fy1, hela banken: ”väger 50 g” om massa och ”Grafen/Tabellen visar” i meningens början (kvalitetslyftet fas 5, 2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_vager_massa_2026-12-17.py [--visa N] [--skriv]
#
# Kapitel 4 ändrades för hand (fy1_newton*, fy1_normalkraft_friktion_lutande, fy1_kap4_rest). Resten av banken,
# framför allt kapitel 5 (energi och rörelsemängd, cirka 330 kort), skriver ”en kula som väger 50 g” om massan.
# I fysik är det tyngdkraften som mäts i newton, så frågorna säger nu ”med massan”/”har massan”:
#   ”en kula som väger 50 g släpps”        -> ”en kula med massan 50 g släpps”
#   ”en vagn som väger 2,0 kg och rullar”   -> ”en vagn som har massan 2,0 kg och rullar” (bisatsen fortsätter)
#   ”delen, som väger 1200 kg, får”         -> ”delen, som har massan 1200 kg, får”
#   ”Bil A väger 1000 kg”                   -> ”Bil A har massan 1000 kg”
#   ”väger tillsammans 97 kg”               -> ”har tillsammans massan 97 kg”
#   ”Två vikter som väger 4,0 kg och 2,0 kg” -> ”Två vikter med massorna 4,0 kg och 2,0 kg”
# Bara massenheter (kg, g, hg, mg, ton, gram); ”väger 20 N” lämnas. Gäller alla textfält utom id och nycklar.
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte

TAL = r'(?:cirka |ungefär |omkring )?\d[\d  ,.]*(?: |&nbsp;| )?(?:kg|g|hg|mg|ton|gram)\b'
SOM = re.compile(r'(,?) som (tillsammans |sammanlagt )?väger (' + TAL + r')(?=( och| men| eller)?)')
ANNAN = re.compile(r'\bväger (tillsammans |sammanlagt |vardera |var för sig )?(?=' + TAL + ')')
GRAF = [(re.compile(r'(?:(?<=<p>)|(?<=<li>)|(?<=[.?!] ))Grafen visar'), 'Figuren visar'),
        (re.compile(r'(?:(?<=<p>)|(?<=<li>)|(?<=[.?!] ))Tabellen visar'), 'I tabellen visas')]
# Två föremål: ”Två vikter som väger 4,00 kg och 2,00 kg hänger” gav först ”som har massan … och …”; plural blir
# ”Två vikter med massorna 4,00 kg och 2,00 kg hänger”.
TVA = re.compile(r'\b([Tt]vå \w+) som har massan (' + TAL + r') och (' + TAL + ')')
HOPPA = {'id', 'omr', 'familjNyckel', 'familjNyckelTidigare', 'svarstyp', 'svarFormat'}


def som(m):
    komma, tills, tal, konj = m.group(1), m.group(2), m.group(3), m.group(4)
    if tills:
        return f'{komma} som tillsammans har massan {tal}'
    if komma or konj:
        return f'{komma} som har massan {tal}'
    return f' med massan {tal}'


def annan(m):
    tillagg = m.group(1) or ''
    return f'har {tillagg}massan '


def text(s):
    s = SOM.sub(som, s)
    s = ANNAN.sub(annan, s)
    s = TVA.sub(r'\1 med massorna \2 och \3', s)
    for rx, ny in GRAF:
        s = rx.sub(ny, s)
    return s


def gaa(v, nyckel=None):
    if isinstance(v, str):
        return v if nyckel in HOPPA else text(v)
    if isinstance(v, list):
        return [gaa(x, nyckel) for x in v]
    if isinstance(v, dict):
        return {k: gaa(x, k) for k, x in v.items()}
    return v


def main():
    k = Kortbyte('fy1')
    andr = []
    for uid in list(k.Q):
        q = k.kopia(uid)
        ny = gaa(q)
        if ny != q:
            k.byt(ny)
            andr.append(uid)
    print(len(andr), 'kort; per kapitel:',
          {kap: sum(1 for u in andr if k.Q[u].get('kap') == kap) for kap in sorted({k.Q[u].get('kap') for u in andr}, key=str)})
    if '--visa' in sys.argv:
        import random
        n = int(sys.argv[sys.argv.index('--visa') + 1])
        random.seed(1)
        for uid in random.sample(andr, min(n, len(andr))):
            gam = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '', k.Q[uid]['t'], flags=re.S))
            ny = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '', k.kopia(uid)['t'], flags=re.S))
            for a, b in zip(re.split(r'(?<=[.?!]) ', gam), re.split(r'(?<=[.?!]) ', ny)):
                if a != b:
                    print(uid, '|', b.strip()[:200])
    k.spara('--skriv' in sys.argv)


main()
