#!/usr/bin/env python3
r"""Omgång 139: fysikens svarsrader säger vad talet är, inte bara "0,24.".

"Svar: 0,24." blir "Svar: Glidfriktionstalet är 0,24.". Kvoter, masstal, atomnummer och faktorer får
samma behandling. Talen är oförändrade. Avrundningsövningarna 2.230 och 2.231 behåller sitt bara tal.
Fy2: enheter efter prefixet µ i formler är raka, \mu\mathrm T i stället för kursivt \mu T.

Körs: python -X utf8 tools/fysiksvar-namnger-storheten-2026-12-23.py [--skriv]
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv
RAD = re.compile(r'(<strong>Svar:</strong>\s*)((?:\\\()?[−-]?\d[\d\s,{}\\]*(?:\\\))?)(\.?)\s*</p>')
KVAR = {'2.230', '2.231'}

EGNA = {
    'fy1': {
        '2.259': 'Skjutmåttets minsta mätsteg är § gånger mindre.',
        '2.56a': 'Aluminiumklotets radie är § gånger så stor.',
        '2.73c': 'Sidoytans area ökar med faktorn §.', '2.73d': 'Volymen ökar med faktorn §.',
        '3.72': 'Fallet tar § gånger längre tid på månen.',
        '3.248': 'Körsträckan är § gånger så lång.',
        '4.351': 'Avståndet ska multipliceras med §.',
        '4.127d': 'Momentet ändras med faktorn §.',
        '4.190b': 'Tyngdkraften är § gånger större på jorden.',
        '4.703': r'\(\dfrac{m_A}{m_B}=0{,}6\).',
        '8.1': 'Guldtrådens diameter behöver vara § gånger så stor.',
        '9.229': 'Skillnaden är § neutroner.', '9.86a': '§ halveringstider.',
        '9.176': 'Viktfaktorn är §.', '7.141': 'Förhållandet är §.',
        '3.202c': 'Medelaccelerationen under starten är § \\(g\\).',
        '3.202d': 'Medelaccelerationen under stoppet är § \\(g\\).',
        '6.208': r'\(a\approx1{,}12\).', '6.209': r'\(a\approx4{,}14\).', '6.210': r'\(a\approx1{,}34\).', '6.348': r'\(a=1{,}505\).',
        '5.507': 'Det lättare föremålet har § gånger större fart.',
        '6.448d': 'Kvoten mellan areorna är §.', '6.534': 'Gasens volym blir § gånger så stor.',
        '4.590b': 'Kvoten är §.', '4.617': r'\(\mu\approx0{,}0176\).',
        '9.262': 'Neutronens laddning är §.', '9.270': '§ kvarkar.',
        '5.498a': 'Lyftarbetet motsvarar § glas mjölk.',
        '4.761': 'Tyngdkraften är § gånger större på planet B.',
        '9.562': '§ beta-minus-sönderfall.', '9.573': 'Det genomsnittliga masstalet är §.',
    },
    'fy2': {
        '5.354': 'Den absoluta magnituden är §.', '4.387': 'Vätskans brytningsindex är §.',
        '4.391': 'Mediets brytningsindex är §.', '4.411': 'Vätskans brytningsindex är högst §.',
        '4.485': '§ AM-fotoner.',
    },
}
# övriga får sin mening av ordet i frågan
ORD = [
    (r'vilofriktionstal\w*[^.?]*minst|minsta vilofriktionstal', 'Vilofriktionstalet måste vara minst §.'),
    (r'(?:Bestäm|är|stort är) (?:det )?statiska friktionstal', 'Det statiska friktionstalet är §.'),
    (r'(?:Bestäm|är) vilofriktionstal', 'Vilofriktionstalet är §.'),
    (r'(?:Bestäm|är|[Vv]ilket)(?: annat)? glidfriktionstal', 'Glidfriktionstalet är §.'),
    (r'(?:Bestäm|är) friktionstal', 'Friktionstalet är §.'),
    (r'verkningsgrad', 'Verkningsgraden är §.'),
    (r'kvoten', 'Kvoten är §.'),
    (r'[Vv]ilket atomnummer', 'Atomnumret är §.'),
    (r'masstal', 'Masstalet är §.'),
]


def sista(text):
    t = re.sub(r'<svg[\s\S]*?</svg>', ' ', text)
    t = re.sub(r'<[^>]+>', ' ', t).strip()
    return ' '.join(re.split(r'(?<=[.?])\s+', t)[-2:])


def mening(kurs, nyckel, fraga):
    if nyckel in EGNA[kurs]:
        return EGNA[kurs][nyckel]
    for mal in (re.split(r'(?<=[.?])\s+', sista(fraga))[-1], sista(fraga)):
        for monster, ny in ORD:
            if re.search(monster, mal):
                return ny
    return None


def main():
    for kurs in ('fy1', 'fy2'):
        k, n, saknas = Kortbyte(kurs), [], []
        for uid in list(k.Q):
            q0 = k.Q[uid]
            if q0.get('historisk') or q0.get('alternativ') or uid in KVAR:
                continue
            q = k.kopia(uid)
            fore = json.dumps(q, ensure_ascii=False)
            if kurs == 'fy2':
                def rak(v):
                    if isinstance(v, str):
                        return re.sub(r'~\\mu ([TFNm])(?![A-Za-z])', r'\\,\\mu\\mathrm \1', v)
                    return v
                q['s'] = rak(q['s'])
                for d in q.get('spelDelar') or []:
                    if d.get('s'):
                        d['s'] = rak(d['s'])
            delar = q.get('spelDelar') or []
            if delar:
                for d in delar:
                    m = RAD.search(d.get('s') or '')
                    if not m:
                        continue
                    nyckel = uid + d['etikett'][0]
                    ny = mening(kurs, nyckel, d.get('t') or d.get('fraga') or '')
                    if not ny:
                        saknas.append(nyckel)
                        continue
                    rad = m.group(1) + ny.replace('§', m.group(2)) + '</p>'
                    d['s'] = d['s'].replace(m.group(0), rad)
                    # samma rad i hela kortets facit, i den del som har samma bokstav
                    stycken = re.split(r'(?=<div class="facit-del">)', q['s'])
                    for i, st in enumerate(stycken):
                        if f'<span class="facit-mark">{d["etikett"][0]})</span>' in st:
                            stycken[i] = RAD.sub(lambda x: x.group(1) + ny.replace('§', x.group(2)) + '</p>', st, count=1)
                    q['s'] = ''.join(stycken)
            else:
                m = RAD.search(q['s'])
                if m:
                    ny = mening(kurs, uid, q['t'])
                    if ny:
                        q['s'] = q['s'].replace(m.group(0), m.group(1) + ny.replace('§', m.group(2)) + '</p>')
                    else:
                        saknas.append(uid)
            if kurs == 'fy1' and uid == '9.321':
                q['s'] = q['s'].replace('</strong> 1. X är', '</strong> Atomnumret är 1. X är')
            if kurs == 'fy1' and uid == '5.16':
                q['s'] = q['s'].replace('</strong> 3,3 · 10⁻²¹', '</strong> 3,35 · 10⁻²¹')
                delar[1]['s'] = delar[1]['s'].replace('</strong> 3,35 · 10⁻²¹', '</strong> 3,35. Rörelsemängden är alltså 3,35 · 10⁻²¹')
            if json.dumps(q, ensure_ascii=False) != fore:
                k.byt(q)
                n.append(uid)
        k.spara(SKRIV)
        print(kurs, len(n), 'utan mening:', saknas)


main()
