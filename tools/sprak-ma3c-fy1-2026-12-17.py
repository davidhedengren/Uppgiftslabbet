r"""Språk: AI-mönster i klara områden i Ma3c och Fy1 (2026-12-17).

tools/sprak-2026-11-17.test.js stoppar ord som lärarens prov inte använder (agent/SPRAKGRANSKNING_2026-11-17.md):
”Välj ett alternativ”, ”sammanlagd”, ”vågrät/lodrät” och ”positiv riktning”. 31 kort tillagda efter språkpasset
hade dem. Reglerna i agent/SPRAKOMSKRIVNING_INSTRUKTION.md:
- krafter och fält: ”resulterande”, inte ”sammanlagd”
- annars ”total” eller ”tillsammans”
- ”horisontell”, inte ”vågrät”
- ”Välj ett alternativ.” stryks; alternativen syns ändå.

Samma ord i Matf1 (2.540, 2.546, 2.548, 2.576) och Ma4 (2.738) rättas också.

Dessutom saknade figuren i Fy1 4.1005 bredd (tools/svg-bredd-2026-10-21.test.js): utan bredd fyller en inbäddad
SVG hela uppgiftens bredd i Kunskapsgymmet. Den får width="340" som viewBox. Samma gäller Ma2 3.2116 och Matf1 3.362.

  python -X utf8 tools/sprak-ma3c-fy1-2026-12-17.py [--skriv]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

VALJ = [('<p>Välj ett alternativ.</p>', ''), (' Välj ett alternativ.', ''), ('Välj ett alternativ.', '')]
MATO1 = {
    '1.164': VALJ, '3.912': VALJ, '3.1026': VALJ, '3.1027': VALJ, '3.1115': VALJ,
    '3.1114': [('den sammanlagda energiåtgången', 'den totala energiåtgången')],
    '3.1117': [('när uppåt räknas som positiv riktning', 'när riktningen uppåt räknas som positiv')],
    '3.1278': [('den sammanlagda kostnaden', 'den totala kostnaden')],
    '1.1624': [('Hur lång är den sammanlagda sträcka där mottagaren är inom', 'Hur lång sträcka totalt är mottagaren inom')],
    '3.1600': [('den sammanlagda arean', 'den totala arean')],
    '3.1601': [('den sammanlagda arean', 'den totala arean')],
}
VAGRAT = [('vågräta', 'horisontella'), ('Vågräta', 'Horisontella'), ('vågrät ', 'horisontell ')]
FY1 = {
    '9.228': [('de fria nukleonernas sammanlagda massa', 'de fria nukleonernas totala massa')],
    '9.172': [('den sammanlagda ekvivalenta dosen', 'den totala ekvivalenta dosen')],
    '9.388': [('den sammanlagda massdefekten', 'den totala massdefekten'),
              ('deras sammanlagda bindningsenergi', 'deras totala bindningsenergi'),
              ('nukleonernas sammanlagda massa', 'nukleonernas totala massa')],
    '4.927': [('barnens sammanlagda dragkraft', 'barnens resulterande dragkraft')],
    '4.928': [('den sammanlagda kraften', 'den resulterande kraften')],
    '4.930': VAGRAT,
    '4.932': [('repens sammanlagda kraft', 'repens resulterande kraft')],
    '4.937': VAGRAT,
    '4.938': [('Vilken sammanlagd dragkraft', 'Vilken resulterande dragkraft')] + VAGRAT,
    '4.939': [('den sammanlagda kraften', 'den resulterande kraften')],
    '4.940': [('den sammanlagda dragkraften', 'den resulterande dragkraften')],
    '4.943': VAGRAT,
    '4.944': [('linornas sammanlagda kraft', 'linornas resulterande kraft')] + VAGRAT,
    '4.947': [('hundarnas sammanlagda dragkraft', 'hundarnas resulterande dragkraft')],
    '4.949': [('elevernas sammanlagda dragkraft', 'elevernas resulterande dragkraft')],
    '4.951': VAGRAT,
    '4.952': [('den sammanlagda magnetiska kraften', 'den resulterande magnetiska kraften')],
    '4.955': VAGRAT,
    '4.957': [('deras sammanlagda kraft', 'deras resulterande kraft')] + VAGRAT,
    '8.989': [('den sammanlagda elektriska fältstyrkan', 'den resulterande elektriska fältstyrkan')],
}
FORBJUDET = re.compile(r'[Vv]älj ett alternativ|[Ss]ammanlagd|[Vv]ågrät|[Ll]odrät|[Pp]ositiva? riktning')


def falt(q):
    """Frågefälten: helkortets text, inledningen och delkortens text och fråga."""
    yield q, 't'
    if q.get('spelIntro'):
        yield q, 'spelIntro'
    for d in q.get('spelDelar') or []:
        for f in ('t', 'fraga'):
            if d.get(f):
                yield d, f


def kor(kod, regler, skriv):
    k = Kortbyte(kod)
    for uid, par in regler.items():
        q = k.kopia(uid)
        andrat = False
        for obj, f in falt(q):
            v = obj[f]
            for a, b in par:
                v = v.replace(a, b)
            if v != obj[f]:
                obj[f] = v
                andrat = True
            synlig = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg[\s\S]*?</svg>', ' ', v))
            assert not FORBJUDET.search(synlig), (uid, f, FORBJUDET.search(synlig).group(0))
        assert andrat, uid
        k.byt(q)
    k.spara(skriv)


def bredd(skriv):
    k = Kortbyte('fy1')
    q = k.kopia('4.1005')
    a = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 130" role="img"'
    if a in q['t']:
        assert q['t'].count(a) == 1
        q['t'] = q['t'].replace(a, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 130" width="340" role="img"')
        k.byt(q)
    k.spara(skriv)


MATF1 = {'2.540': VALJ, '2.546': VALJ, '2.548': VALJ, '2.576': VALJ}
MATO2 = {'2.738': [('Positiv riktning är moturs.', 'Vridning moturs räknas som positiv.')]}


def bredd_ovriga(skriv):
    """Två figurer i Ma2 och Matf1 utan bredd får bredden från sin viewBox."""
    # Ma2-banken står på en rad och kan inte skrivas med Kortbyte; där byts den unika taggen direkt i filen.
    fil = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgifterma2.js')
    src = open(fil, encoding='utf8', newline='').read()
    gam = r'viewBox=\"0 0 360 240\" role=\"img\" aria-label=\"Triangel ABC med D på BC och AD som delar vinkeln vid A'
    if src.count(gam) == 1 and skriv:
        open(fil, 'w', encoding='utf8', newline='').write(src.replace(gam, gam.replace('role=', 'width=\\"360\\" role=')))
    for kod, uid, vb, w in (('matf1', '3.362', '0 0 432 218', '432'),):
        k = Kortbyte(kod)
        q = k.kopia(uid)
        a = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img"'
        hittad = False
        for obj, f in [(q, 't'), (q, 's')] + [(d, f) for d in q.get('spelDelar') or [] for f in ('t', 's')]:
            if a in (obj.get(f) or ''):
                obj[f] = obj[f].replace(a, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" role="img"')
                hittad = True
        if hittad:
            k.byt(q)
        k.spara(skriv)


skriv = '--skriv' in sys.argv
kor('mato1', MATO1, skriv)
kor('fy1', FY1, skriv)
bredd(skriv)
kor('matf1', MATF1, skriv)
kor('mato2', MATO2, skriv)
bredd_ovriga(skriv)
