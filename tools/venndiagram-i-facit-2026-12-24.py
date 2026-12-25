r"""Kvalitetslyftet omgång 220: facitens figurer visar det som deluppgiften gäller.

I sex kort om venndiagram i Matf1 hade figuren till a) följt med till b), c) och d), så att fel område var markerat.
Varje del har nu sitt eget område, och antalen eller talen från frågan står i figuren. I Ma4 är lodräta asymptoter och en
maximipunkt inritade i facit till 2.14, 2.265 och 2.268. I Fy1 4.149 är krafternas index nedsänkta. I beskrivningarna
står ”venndiagram” som i texten.

    python -X utf8 tools/venndiagram-i-facit-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

FARG = '#E7B07A'
SVG = re.compile(r'<svg\b.*?</svg>', re.S)
TRE = {'A': '<circle cx="165" cy="118" r="82"', 'B': '<circle cx="265" cy="118" r="82"', 'C': '<circle cx="215" cy="184" r="72"',
       'U': '<rect x="15" y="15" width="400" height="250"'}
TVA = {'A': '<circle cx="170" cy="130" r="75"', 'B': '<circle cx="250" cy="130" r="75"', 'U': '<rect x="18" y="18" width="384" height="224"'}
TVA115 = {'A': '<circle cx="170" cy="138" r="86"', 'B': '<circle cx="250" cy="138" r="86"', 'U': TVA['U']}


def fyll(form, *delar):
    """Rita områdena i ordning: 'A' fylls, '-A' töms, 'A&B' är den del av B som ligger i A."""
    ut = ''
    for d in delar:
        farg = 'white' if d[0] == '-' else FARG
        *inom, sist = d.lstrip('-').split('&')
        figur = f'{form[sist]} fill="{farg}"/>'
        for m in inom:
            figur = f'<g clip-path="url(#KLIPP{m})">{figur}</g>'
        ut += figur
    return ut


def tal(*rader, storlek=16, mitt=True):
    ankare = ' text-anchor="middle"' if mitt else ''
    return ''.join(f'<text x="{x}" y="{y}" font-size="{storlek}"{ankare}>{t}</text>' for x, y, t in rader)


ANTAL105 = tal((130, 121, 10), (296, 121, 1), (215, 224, 9), (218, 96, 10), (173, 176, 6), (262, 176, 2), (215, 148, 2), storlek=17)
ANTAL166 = tal((130, 121, 12), (296, 121, 8), (215, 224, 10), (215, 96, 5), (173, 176, 6), (262, 176, 4), (215, 148, 3), storlek=17)
TAL161 = tal((125, 122, 1), (134, 163, 3), (210, 118, 5), (210, 158, 7), (290, 138, 9), (372, 226, 11), storlek=17)
KORT = {
    '1.05': (TRE, ANTAL105, [
        (['A&B'], 'Venndiagram där det gemensamma området för A och B är markerat, med antalen 10 och 2.'),
        (['A', 'C'], 'Venndiagram där hela A och hela C är markerade. Bara den del av B som ligger utanför A och C är omarkerad.'),
        (['A', '-B'], 'Venndiagram där den del av A som ligger utanför B är markerad, med antalen 10 och 6.')]),
    '1.07': (TRE, '', [
        (['A', 'B'], 'Venndiagram där hela A och hela B är markerade.'),
        (['A&B', 'A&C'], 'Venndiagram där de delar av A som också ligger i B eller C är markerade.'),
        (['U', '-A', 'B'], 'Venndiagram där allt utanför A är markerat och dessutom hela B.'),
        (['B', 'C', '-A'], 'Venndiagram där de delar av B och C som ligger utanför A är markerade.')]),
    '1.14': (TVA, '', [
        (['A', '-B'], 'Venndiagram där den del av A som ligger utanför B är markerad.'),
        (['U', '-A', '-B'], 'Venndiagram där området utanför både A och B är markerat.')]),
    '1.115': (TVA115, None, [
        (['A&B'], 'Venndiagram där det gemensamma området för A och B är markerat, med antalet 9.'),
        (['A', 'B'], 'Venndiagram där hela A och hela B är markerade, med antalen 14, 9 och 11.'),
        (['U', '-A', '-B'], 'Venndiagram där området utanför både A och B är markerat, med antalet 6.')]),
    '1.161': (TVA, TAL161, [
        (['A&B'], 'Venndiagram där det gemensamma området för A och B är markerat. Där står 5 och 7.'),
        (['A', '-B'], 'Venndiagram där den del av A som ligger utanför B är markerad. Där står 1 och 3.'),
        (['U', '-A', '-B'], 'Venndiagram där området utanför både A och B är markerat. Där står 11.')]),
    '1.166': (TRE, ANTAL166, [
        (['A&B', 'A&C', 'B&C', '-A&B&C'], 'Venndiagram där områdena som hör till exakt två mängder är markerade, med antalen 5, 6 och 4.'),
        (['A', 'B', 'C'], 'Venndiagram där alla tre mängderna är markerade, med antalen 12, 8, 10, 5, 6, 4 och 3.')]),
}


def venn(svg, uid, nr):
    form, siffror, delar = KORT[uid]
    omrade, text = delar[nr]
    namn = f'venn{uid.replace(".", "_")}_{nr + 1}'
    huvud = re.sub(r'aria-label="[^"]*"', f'aria-label="{text}"', svg[:svg.index('<defs>')])
    kontur = svg.index(form['A'] + ' fill="none"')
    klipp = ''.join(f'<clipPath id="{namn}{m}" clipPathUnits="userSpaceOnUse">{form[m]}/></clipPath>' for m in form if m != 'U')
    resten = svg[kontur:]
    if siffror and siffror not in resten:
        resten = resten.replace('</svg>', siffror + '\n</svg>')
    return f'{huvud}<defs>{klipp}</defs>\n{fyll(form, *omrade).replace("KLIPP", namn)}\n{resten}'


def linje(x, y1, y2, etikett, ty):
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="#6b7785" stroke-width="1.5" stroke-dasharray="6 4"/>'
            f'<text x="{x + 6}" y="{ty}" font-family="sans-serif" font-size="14" fill="#4a5563">{etikett}</text>')


def sammanskrivet(v):
    if isinstance(v, str):
        return v.replace('Venn-diagram', 'Venndiagram')
    if isinstance(v, list):
        return [sammanskrivet(x) for x in v]
    return {n: sammanskrivet(x) for n, x in v.items()} if isinstance(v, dict) else v


TILLAGG = {
    '2.14': '<circle cx="121" cy="87" r="4.5" fill="#b43123"/><text x="121" y="66" text-anchor="middle" font-family="sans-serif" '
            'font-size="14" fill="#b43123">(2, ln 2 − 1)</text>',
    '2.265': linje(98.57, 40, 210, 'x = 1', 203),
    '2.268': linje(135, 40, 210, 'x = 1', 203),
}


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Strangbyte('matf1')
    for uid, (_, _, delar) in KORT.items():
        q = k.kopia(uid)
        nr = iter(range(9))
        q['s'] = SVG.sub(lambda m: venn(m[0], uid, next(nr)), q['s'])
        assert next(nr) == len(delar), uid
        for i, d in enumerate(q.get('spelDelar') or []):
            if isinstance(d.get('s'), str):
                d['s'] = SVG.sub(lambda m: venn(m[0], uid, i), d['s'])
        if q != k.Q[uid]:
            k.byt(q)
    for uid in list(k.Q):
        rakod = repr(k.Q[uid])
        if 'Venn-diagram' in rakod:
            k.byt(sammanskrivet(k.kopia(uid)))
    k.spara(skriv)
    k = Strangbyte('mato2')
    for uid, nytt in TILLAGG.items():
        q = k.kopia(uid)

        def lagg(v):
            if isinstance(v, str):
                return SVG.sub(lambda m: m[0] if nytt in m[0] else m[0].replace('</svg>', nytt + '</svg>'), v)
            if isinstance(v, list):
                return [lagg(x) for x in v]
            return {n: lagg(x) if n in ('s', 'spelDelar') else x for n, x in v.items()} if isinstance(v, dict) else v
        ny = lagg(q)
        if ny != k.Q[uid]:
            k.byt(ny)
    k.spara(skriv)
    k = Strangbyte('fy1')
    q = k.kopia('4.149')
    q['s'] = re.sub(r'>Fg,([kv])</text>', r'>F<tspan baseline-shift="sub" font-size="12">g,\1</tspan></text>', q['s'])
    if q != k.Q['4.149']:
        k.byt(q)
    k.spara(skriv)
