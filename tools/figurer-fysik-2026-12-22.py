#!/usr/bin/env python3
"""Kvalitetslyftet omgång 42: de 3 183 figurerna i Fy1 och Fy2 jämförda med uppgiftstexten. Figurer som visade svaret eller hade fel riktning
är rättade, kraftnamn har nedsänkta index, parallellkretsar slutar vid sista grenen och etiketter som låg på linjer är flyttade.
python -X utf8 tools/figurer-fysik-2026-12-22.py [--skriv]
Etiketterna flyttas enligt figur-etiketter-fysik-2026-12-22.json (figurens md5 -> gammal och ny text-tagg)."""
import hashlib
import json
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

SVG = re.compile(r'<svg[\s\S]*?</svg>')


def ga(v, f):
    if isinstance(v, str):
        return f(v)
    if isinstance(v, list):
        return [ga(x, f) for x in v]
    if isinstance(v, dict):
        return {k: ga(x, f) for k, x in v.items()}
    return v


def text(x, y, s, farg, ank='middle', st=17):
    return f'<text x="{x}" y="{y}" text-anchor="{ank}" font-family="Arial,sans-serif" font-size="{st}" fill="{farg}">{s}</text>'


def prampil(y1, dy):
    return (f'<line x1="240" y1="110" x2="361.2" y2="{110 + dy * 70}" stroke="#B43123" stroke-width="2.5"/>'
            f'<polygon points="370,{110 + dy * 75} 363.7,{110 + dy * 65.7} 358.7,{110 + dy * 74.3}" fill="#B43123"/>')


PRAM = ('<svg xmlns="http://www.w3.org/2000/svg" width="500" height="220" viewBox="0 0 500 220" style="max-width:100%;height:auto" role="img" '
        'aria-label="En pråm på 4000 kg sedd ovanifrån. Två linor drar i fören med 800 N var och bildar 30° med färdriktningen, åt var sin sida.">'
        '<rect width="500" height="220" fill="#DCE6F2"/>'
        '<path d="M60 78 H195 L240 110 L195 142 H60 Z" fill="#fff" stroke="#2B2527" stroke-width="2" stroke-linejoin="round"/>'
        + text(130, 116, '4000 kg', '#2B2527')
        + '<line x1="240" y1="110" x2="420" y2="110" stroke="#5C575E" stroke-width="1.4" stroke-dasharray="5 4"/>'
        '<path d="M290 110 A50 50 0 0 0 283.3 85 M290 110 A50 50 0 0 1 283.3 135" fill="none" stroke="#5C575E" stroke-width="1.4"/>'
        + prampil(110, -1) + prampil(110, 1)
        + text(312, 101, '30°', '#2B2527', st=15) + text(312, 130, '30°', '#2B2527', st=15)
        + text(380, 40, '800 N', '#B43123', 'start') + text(380, 192, '800 N', '#B43123', 'start')
        + '<line x1="70" y1="190" x2="150" y2="190" stroke="#2A5D9E" stroke-width="2.3"/><polygon points="160,190 150,185 150,195" fill="#2A5D9E"/>'
        + text(70, 178, 'färdriktning', '#2A5D9E', 'start', 15) + '</svg>')
HELA = {('fy1', '4.230'): PRAM}

_IBM = 'text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" fill="#2B2527">'
FJARDE = [('x="0" y="39" ' + _IBM + 'S₁', 'x="-24" y="4" ' + _IBM.replace('middle', 'end') + 'S₁'),
          ('x="0" y="39" ' + _IBM + 'S₂', 'x="24" y="4" ' + _IBM.replace('middle', 'start') + 'S₂')]
# (gammalt, nytt) i figurerna
BYT = {
    ('fy1', '9.7'): [('aria-label="Papper stoppar alfa, aluminium stoppar beta och bly dämpar gamma"', 'aria-label="Alfa-, beta- och gammastrålning riktas mot papper, aluminium och bly"'),
                     ('<title>Förenklad jämförelse av strålskydd</title>', '<title>Alfa-, beta- och gammastrålning riktas mot papper, aluminium och bly</title>'),
                     ('>Förenklad jämförelse av strålskydd</text>', '>Strålning mot tre material</text>'),
                     ('x2="292" y2="137"', 'x2="192" y2="137"'), ('points="302,137 292,132 292,142"', 'points="202,137 192,132 192,142"'),
                     ('x2="435" y2="194"', 'x2="192" y2="194"'), ('points="445,194 435,189 435,199"', 'points="202,194 192,189 192,199"'),
                     ('<line x1="460" y1="194" x2="520" y2="194" stroke="#526071" stroke-width="2" stroke-dasharray="4 5"/>', ''),
                     ('<text x="490" y="177" text-anchor="middle" font-family="Arial" font-size="17.23" fill="#334155">en del kvar</text>', '')],
    ('fy1', '4.90'): [('>+1040 g<', '>1040 g<'), ('>+1125 g<', '>1125 g<'), ('>+2055 g<', '>2055 g<')],
    ('fy1', '3.91'): [('M 40 106 L 40 28.5 L 90 28.5 L 105 41 L 125 41 L 125 106 Z', 'M 200 106 L 200 28.5 L 250 28.5 L 265 41 L 285 41 L 285 106 Z'),
                      ('<rect x="132.5" y="41"', '<rect x="40" y="41"'), ('<rect x="212.5" y="41"', '<rect x="120" y="41"'),
                      ('<circle cx="60" cy="106"', '<circle cx="220" cy="106"'), ('<circle cx="105" cy="106"', '<circle cx="265" cy="106"'),
                      ('<circle cx="147.5" cy="106"', '<circle cx="55" cy="106"'), ('<circle cx="190" cy="106"', '<circle cx="97.5" cy="106"'),
                      ('<circle cx="227.5" cy="106"', '<circle cx="135" cy="106"'), ('<circle cx="270" cy="106"', '<circle cx="177.5" cy="106"'),
                      ('Tåg på ett rakt spår.', 'Tåg på ett rakt spår med loket längst fram till höger.')],
    ('fy1', '4.133'): [('width="438" height="256" viewBox="0 0 438 256"', 'width="438" height="264" viewBox="0 0 438 264"'), ('<rect width="438" height="256"', '<rect width="438" height="264"')],
    ('fy1', '4.131'): [('>0,8 m<', '>0,80 m<')], ('fy1', '4.249'): [('>0,4 m<', '>0,40 m<')], ('fy1', '4.253'): [('>0,8 m<', '>0,80 m<')],
    ('fy1', '4.884'): [('<text x="140.0" y="140.0"', '<text x="198" y="86"')],
    ('fy1', '4.496'): [('<text x="183.0" y="99.0"', '<text x="183.0" y="76.0"')],
    ('fy1', '4.272'): [('<text x="220.0" y="208.0"', '<text x="170.0" y="208.0"')],
    ('fy1', '6.25'): [('<text x="365" y="230">vattenyta', '<text x="60" y="230">vattenyta')],
    ('fy1', '6.99'): [('font-size="18.38"', 'font-size="14.5"')],
    ('fy1', '7.3'): [('<text x="210" y="120" font-family="Arial" font-size="18"', '<text x="163" y="168" font-family="Arial" font-size="16"'), ('<text x="210" y="177" font-family="Arial" font-size="18"', '<text x="163" y="194" font-family="Arial" font-size="16"')],
    ('fy1', '7.46'): [('<text x="387" y="106" text-anchor="middle"', '<text x="387" y="146" text-anchor="middle"')],
    ('fy1', '5.198'): [('<text x="193" y="219" text-anchor="middle" font-family="Arial" font-size="14"', '<text x="186" y="219" text-anchor="middle" font-family="Arial" font-size="12"')],
    ('fy1', '5.237'): [('<text x="508" y="218" text-anchor="end"', '<text x="516" y="212" text-anchor="end"')],
    ('fy1', '5.123'): [('<text x="102" y="167"', '<text x="112" y="170.5"')],
    ('fy1', '6.249'): [('<text x="122" y="275" text-anchor="middle"', '<text x="150" y="120" text-anchor="start"')],
    ('fy1', '3.233'): [('<text font-size="15.8" x="196" y="145" text-anchor="middle" transform="rotate(-64 196 145)"', '<text font-size="15.8" x="186" y="141" text-anchor="middle" transform="rotate(-64 186 141)"')],
    ('fy1', '8.895'): [('<line x1="300.0" y1="120.0" x2="300.0" y2="83.0"', '<line x1="300.0" y1="150.0" x2="300.0" y2="83.0"')],
    ('fy1', '4.1331'): [('>S</text>', '>F<tspan baseline-shift="sub" font-size="70%">s</tspan></text>')],
    ('fy2', '1.16'): [('x="171.73" y="24.47"', 'x="181.73" y="24.47"'), ('x="178.63" y="27.65"', 'x="191.5" y="27.65"'), ('x="183.6" y="24.47"', 'x="196.5" y="24.47"')],
    ('fy2', '1.20'): [('<text x="130.00" y="210.00"', '<text x="150.00" y="219.00"')],
    ('fy2', '1.29'): [('<text x="71.93" y="86.60"', '<text x="78" y="81"')],
    ('fy2', '1.67'): [('<text x="230.00" y="247.00"', '<text x="290.00" y="247.00"')],
    ('fy2', '1.70'): [('<text x="138.194" y="152.866"', '<text x="152" y="164"')],
    ('fy2', '1.73'): [('<text x="99.5075" y="93.7426"', '<text x="117" y="93.7426"'), ('<text x="184" y="206.4"', '<text x="184" y="191"')],
    ('fy2', '1.75'): [('x="101.397" y="112.22"', 'x="119" y="114.5"'), ('<text x="182.5" y="196.75"', '<text x="182.5" y="181"')],
    ('fy2', '2.155'): [('<text x="0" y="42" text-anchor="middle"', '<text x="-5" y="4" text-anchor="middle"')],
    ('fy2', '2.157'): [('<text x="0" y="42" text-anchor="middle"', '<text x="-5" y="20" text-anchor="middle"')],
    ('fy2', '3.603'): [('<text x="396.0" y="102.0"', '<text x="400.0" y="130.0"')],
    ('fy2', '3.614'): [('viewBox="0 0 420 168"', 'viewBox="-10 0 430 168"')],
    ('fy2', '4.37'): [('<text x="180" y="91"', '<text x="174" y="103"')],
    ('fy2', '5.384'): [('<text x="450" y="249.0"', '<text x="450" y="294.0"')],
}
for _i in ('2.162', '2.163', '2.165', '2.166', '2.167', '2.168', '2.169', '2.170', '2.171'):
    BYT['fy2', _i] = FJARDE
# hela texten i frågan (inte deluppgift c, där resistansen är given)
FRAGA = {('fy1', '8.84'): [('aria-label="En spänningskälla på 12 V seriekopplad med lampans 6,0 ohm och kabelns 0,516 ohm"', 'aria-label="En spänningskälla på 12 V seriekopplad med en lampa och en kabel"'),
                           ('>Lampa: 6,0 Ω<', '>Lampa: 12 V, 24 W<'), ('>Kabel: 0,516 Ω<', '>Kabel: 15 m<')]}
TEXT = {('fy1', '4.1331'): [('Dragstången drar traktorn bakåt och släpet framåt.', 'Dragstången drar traktorn bakåt och släpet framåt med den lika stora kraften \\(F_s\\).'),
                            ('\\(f-S=m_{\\text{traktor}}a\\) och \\(S-F_{\\text{mot}}', '\\(f-F_s=m_{\\text{traktor}}a\\) och \\(F_s-F_{\\text{mot}}'),
                            ('friktionen framåt är större än S. Släpet accelererar eftersom S är', 'friktionen framåt är större än \\(F_s\\). Släpet accelererar eftersom \\(F_s\\) är'),
                            ('är större än S, och S är större än', 'är större än \\(F_s\\), och \\(F_s\\) är större än')]}

INDEX = re.compile(r'>F(g|A|B|E|h|mot|driv|luft|vind|magnet|fjäder)</text>')


def index(s):
    s = s.replace('>Flyft</text>', '>F<tspan baseline-shift="sub" font-size="70%">lyft</tspan></text>')
    s = re.sub(r'>Fg, (kärra|last)</text>', r'>F<tspan baseline-shift="sub" font-size="70%">g, \1</tspan></text>', s)
    return INDEX.sub(lambda m: f'>F<tspan baseline-shift="sub" font-size="70%">{m[1]}</tspan></text>', s)


VIT = re.compile(r'<text[^>]*paint-order="stroke"[^>]*>[^<]*(?:<tspan[^>]*>[^<]*</tspan>[^<]*)+</text>')


def nedsankt(s):
    """Den vita konturen runt ett nedsänkt index ska inte täcka bokstaven före."""
    return VIT.sub(lambda m: re.sub(r'<tspan baseline-shift="sub"(?! stroke)', '<tspan baseline-shift="sub" stroke="none"', m[0]), s)


LIN = re.compile(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#(?:374151|293747)"')


def rals(s):
    """Parallellkretsens ledningar slutar vid sista grenen."""
    if 'aria-label="Elektrisk krets"' not in s and 'aria-label="Kopplingsschema' not in s:
        return s
    L = [tuple(float(x) for x in m.groups()) for m in LIN.finditer(s)]
    lod = [x for x in L if x[0] == x[2]]
    if not lod:
        return s
    X = max(x[0] for x in lod)
    andra = [float(x) for x in re.findall(r'<(?:rect|circle)[^>]* c?x="([\d.]+)"', s)]
    if any(a > X + 1 for a in andra):
        return s

    def kort(m):
        x1, y1, x2, y2 = (float(x) for x in m.groups())
        if y1 == y2 and x1 < X < x2:
            return m[0].replace(f'x2="{m[3]}"', f'x2="{X:g}"')
        return m[0]
    return LIN.sub(kort, s)


def main():
    skriv = '--skriv' in sys.argv
    etik = json.loads((HAR / 'figur-etiketter-fysik-2026-12-22.json').read_text('utf8'))
    for bank in ('fy1', 'fy2'):
        k = Strangbyte(bank)
        andrade = {'index': set(), 'räls': set(), 'nedsänkt': set()}
        n = 0
        for q in k.Q.values():
            if q.get('historisk') or '<svg' not in json.dumps(q, ensure_ascii=False):
                continue
            nyckel = (bank, q['id'])

            def svg(s):
                for a, b in etik.get(hashlib.md5(s.encode()).hexdigest(), []):
                    assert s.count(a) == 1, (q['id'], a)
                    s = s.replace(a, b)
                for a, b in BYT.get(nyckel, []):
                    s = s.replace(a, b) if not b or b not in s else s
                for namn, f in (('index', index), ('räls', rals), ('nedsänkt', nedsankt)):
                    e = f(s)
                    if e != s:
                        andrade[namn].add(q['id'])
                        s = e
                return s

            forsta = SVG.search(q['t'])

            def hel(s):
                if nyckel in HELA and forsta:
                    s = s.replace(forsta[0], HELA[nyckel])
                s = SVG.sub(lambda m: svg(m[0]), s)
                for a, b in TEXT.get(nyckel, []):
                    s = s.replace(a, b)
                return s

            ny = k.kopia(q['id'])
            for falt, v in list(ny.items()):
                ny[falt] = ga(v, hel)
            for a, b in FRAGA.get(nyckel, []):
                ny['t'] = ny['t'].replace(a, b)
            allt = json.dumps(ny, ensure_ascii=False)
            for a, b in BYT.get(nyckel, []) + TEXT.get(nyckel, []):
                if (b and json.dumps(b, ensure_ascii=False)[1:-1] not in allt) or (not b and json.dumps(a, ensure_ascii=False)[1:-1] in allt):
                    print('  saknas', nyckel, b[:80])
            if ny != q:
                k.byt(ny)
                n += 1
        print(bank, 'ändrade kort', n, {a: sorted(b) for a, b in andrade.items()})
        k.spara(skriv)


if __name__ == '__main__':
    main()
