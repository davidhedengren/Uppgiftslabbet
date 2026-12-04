"""Fy1: alla delkort börjar med uppgiftens inledning (spelIntro), andra omgången (användarbeslut 2026-12-04).

Regeln sedan 2026-11-27 (agent/FY1_REVISION_2026-11-27.md): Kunskapsgymmets kedja a → b → c visar bara det som skiljer
delarna, så varje delkort ska vara spelIntro + delens fråga. Omgången 2026-11-27 gjorde om 242 uppgifter där kedjan
visade situationen igen. Här görs resten om: delkort som började med en egen, omskriven version av situationen.

Delkortets nya text är spelIntro + ett stycke med de meningar i delens egen text som tillför något (nya tal, till
exempel mellanresultat eller ändrade värden, eller ett nytt villkor) och delens fråga. En mening räknas som redan sagd
när alla dess tal står i inledningen och nästan alla dess innehållsord också gör det. Frågan (fraga) får samma stycke.
Hoppas över: HOPPA och EGEN_TEXT från 2026-11-27, delar med egen tabell eller lista, och delar med en egen figur när
inledningen redan har en figur (de listas för handgenomgång). Uppgifter med kgFristaendeDelar berörs inte.

python tools/sprak/fy1_kedjor_2026-12-04.py [--granska fil] [--skriv]"""
import html
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from objektredigering import Andringar  # noqa: E402

_s = importlib.util.spec_from_file_location('kj', os.path.join(HERE, 'omskr', 'fy1_kedjor_2026-11-27.py'))
KJ = importlib.util.module_from_spec(_s)
_s.loader.exec_module(KJ)

BLOCK = re.compile(r'(<p\b.*?</p>|<span class="fig">.*?</span>|<svg\b.*?</svg>|<table\b.*?</table>|<ol\b.*?</ol>|'
                   r'<ul\b.*?</ul>|<div\b.*?</div>|<figure\b.*?</figure>)', re.S)
FIG = re.compile(r'<span class="fig">.*?</span>|<svg\b.*?</svg>|<figure\b.*?</figure>|<img\b[^>]*>', re.S)
UPPMANING = re.compile(r'^(Bestäm|Beräkna|Ange|Visa|Förklara|Motivera|Rita|Uppskatta|Avgör|Jämför|Ta fram|Teckna|Läs av|'
                       r'Skriv|Hur|Vilken|Vilket|Vilka|Vad|När|Var|Varför|Kan|Är|Blir|Räcker|Ökar|Minskar|Får)\b')
NUM = re.compile(r'\d+(?:[  ]\d{3})*(?:[,.]\d+)?')
# Hand: delar som ska behålla hela sin egna text efter inledningen (fristående situationer).
HELA = set()
# Hand: uppgifter som inte ska göras om i den här omgången.
# Delkort som med flit bara visar sina egna data, skyddade av tester: inledningen beskriver ett senare läge eller
# andra delars värden (6.457 a frågar före träbiten, 4.207 c får inte visa 257 g, 4.44 b får inte visa dynamometern
# lodrätt uppåt, 5.55 a är ett omvandlingskort utan farten, 5.57 b utan mAh, 4.160 b/e, 4.130 d, 6.447 b, 4.249 a, 6.445 b).
HOPPA_NU = {'5.55', '5.57', '4.160', '4.207', '4.44', '4.130', '6.447', '6.457', '4.249', '6.445'}
# Hand: ord som måste bytas när delens text står efter inledningen (pronomen som annars syftar fel).
FRASFIX = {('4.558', 'a'): [('Den accelererar', 'Släden accelererar')]}


def block(h):
    h, ut, pos = h or '', [], 0
    for m in BLOCK.finditer(h):
        if h[pos:m.start()].strip():
            ut.append(h[pos:m.start()].strip())
        ut.append(m.group(0))
        pos = m.end()
    if h[pos:].strip():
        ut.append(h[pos:].strip())
    return ut


def ren(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', FIG.sub(' ', h or '')))).strip()


def meningar(h):
    """Meningar i textstyckena (HTML behålls inne i meningen)."""
    ut = []
    for b in block(FIG.sub('', h or '')):
        if re.match(r'<(table|ol|ul|div)\b', b):
            continue
        inre = re.sub(r'^<p[^>]*>|</p>$', '', b).strip()
        ut += [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=[A-ZÅÄÖ0-9\\(])', inre) if x.strip()]
    return ut


def tal(t):
    """Talen med ordet före och enheten efter, så att samma tal i ett annat sammanhang inte räknas som sagt."""
    r = ren(t)
    ut = set()
    for m in NUM.finditer(r):
        x = re.sub(r'[  ]', '', m.group(0)).replace('.', ',')
        fore = (re.findall(r'[A-Za-zÅÄÖåäö]+', r[:m.start()]) or [''])[-1].lower()[:5]
        efter = (re.match(r'\s*([^\s.,;:?!]+)', r[m.end():]) or [None, ''])[1]
        ut.add((x, fore, efter))
    return ut


def ord_(t):
    return {w.lower() for w in re.findall(r'[A-Za-zÅÄÖåäö]{3,}', ren(t))}


def ny_info(men, intro_tal, intro_ord, intro_ren):
    """En mening räknas som redan sagd bara om den står ordagrant i inledningen, eller om alla dess tal står i
    inledningen med samma ord före och samma enhet efter och minst 85 % av orden också gör det."""
    r = ren(men)
    if r.rstrip('.') in intro_ren:
        return False
    if tal(men) - intro_tal:
        return True
    w = ord_(men)
    return not w or len(w - intro_ord) / len(w) > 0.15


def gor(u, logg):
    id_ = u['id']
    intro = u.get('spelIntro') or ''
    delar = u.get('spelDelar') or []
    if id_ in KJ.HOPPA or id_ in HOPPA_NU or u.get('kgFristaendeDelar') or len(delar) < 2:
        return False
    if not ren(intro) and not FIG.search(intro):
        return False
    norm = lambda s: re.sub(r'\s+', ' ', s or '').strip()  # noqa: E731
    if all(norm(d.get('t')).startswith(norm(intro)) for d in delar if d.get('t')):
        return False
    intro_tal, intro_ord, intro_ren = tal(intro), ord_(intro), ren(intro)
    intro_fig = bool(FIG.search(intro))
    nya = {}
    for d in delar:
        et = d.get('etikett')
        t = d.get('t') or ''
        if not t or norm(t).startswith(norm(intro)) or (id_, et) in KJ.EGEN_TEXT:
            continue
        if any(re.match(r'<(table|ol|ul|div)\b', b) and ren(b) not in intro_ren for b in block(t)):
            logg['hand'].append((id_, et, 'tabell eller lista i delen'))
            return False
        egna_fig = [f for f in FIG.findall(t) if f not in intro]
        if egna_fig and intro_fig:
            logg['hand'].append((id_, et, 'egen figur och figur i inledningen'))
            return False
        men = meningar(t)
        if not men:
            logg['hand'].append((id_, et, 'ingen text'))
            return False
        if (id_, et) in HELA:
            behall = men
        else:
            # sista meningen och alla frågor/uppmaningar efter den sista datameningen behålls alltid
            behall = []
            for i, m in enumerate(men):
                fraga = m.rstrip().endswith('?') or (UPPMANING.match(ren(m)) and i >= len(men) - 2)
                if fraga or i == len(men) - 1 or ny_info(m, intro_tal, intro_ord, intro_ren):
                    behall.append(m)
        fr = ' '.join(behall)
        for gam, ny in FRASFIX.get((id_, et), []):
            assert gam in fr, (id_, et, gam)
            fr = fr.replace(gam, ny)
        nya[et] = (fr, egna_fig, [m for m in men if m not in behall])
    if not nya:
        return False
    for d in delar:
        et = d.get('etikett')
        if et not in nya:
            continue
        fr, figs, bort = nya[et]
        d['t'] = intro + ''.join(figs) + f'<p>{fr}</p>'
        if d.get('fraga') is not None:
            d['fraga'] = fr
        logg['gjort'].append((id_, et, fr, bort))
    return True


def main():
    a = Andringar('fy1')
    logg = {'gjort': [], 'hand': []}
    antal = 0
    for u0 in a.bank.arr:
        u = a.obj(u0['id'])
        if gor(u, logg):
            a.satt(u)
            antal += 1
    if '--granska' in sys.argv:
        fil = sys.argv[sys.argv.index('--granska') + 1]
        with open(fil, 'w', encoding='utf-8') as f:
            for id_, et, fr, bort in logg['gjort']:
                f.write(f'{id_} {et} | NY: {ren(fr)}\n')
                for b in bort:
                    f.write(f'        bort: {ren(b)}\n')
            f.write('\nFÖR HAND\n')
            for x in logg['hand']:
                f.write(f'{x}\n')
    skriv = '--skriv' in sys.argv
    print(antal, 'uppgifter,', len(logg['gjort']), 'delkort,', len(logg['hand']), 'för hand;', a.spara(skriv), 'objekt',
          'skrivna' if skriv else '(torrkörning)')


if __name__ == '__main__':
    main()
