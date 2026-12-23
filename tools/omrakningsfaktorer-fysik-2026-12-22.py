#!/usr/bin/env python3
r"""Kvalitetslyftet omgång 48: ovanliga omräkningsfaktorer (hk, kcal, atm, mmHg) är givna och har samma värde i hela Fy1.
Värdet står i kgInstruktion, både på kortet och på de delfrågor som behöver det.
1 hk = 735,5 W, 1 kcal = 4 186 J, 1 atm = 101,3 kPa, 1 mmHg = 133,3 Pa. Svar med 4 184 J/kcal och 735 W/hk godtas som förut (svarTabell).
python -X utf8 tools/omrakningsfaktorer-fysik-2026-12-22.py [--skriv]   Idempotent."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

HK, KCAL, ATM, MMHG = '1 hk = 735,5 W.', '1 kcal = 4 186 J.', '1 atm = 101,3 kPa.', '1 mmHg = 133,3 Pa.'
# id: (text, delfrågor som behöver värdet)
GE = {'2.29': (KCAL, 'ab'), '2.33': (KCAL, 'f'), '5.498': (KCAL, 'abc'), '5.561': (KCAL, ''), '2.32': (HK, 'd'), '5.555': (HK, 'abc'), '5.559': (HK, 'b'),
      '5.562': (HK, 'b'), '5.565': (HK, 'ab'), '5.568': (HK, ''), '5.587': (HK, ''), '6.210': (ATM, ''), '6.547': (ATM, 'c'), '6.63': (MMHG, 'abc'), '6.110': (MMHG, 'ab')}
R = r'\mathrm '
BYT = {
    '2.29': [(r'1\ \mathrm{kcal}=4184\ \mathrm J', r'1\ \mathrm{kcal}=4186\ \mathrm J'),
             ('<p>Med tabellvärdet 4186 J/kcal blir svaret 8 372 000 J. Båda omvandlingsfaktorerna godtas.</p>', ''),
             (r'2000\cdot4184', r'2000\cdot4186'), (r'8\,368\,000', r'8\,372\,000'), (r'\approx2{,}32\ ', r'\approx2{,}33\ '),
             ('<p>Med 4186 J/kcal blir det i stället cirka 2,33 kWh. Skillnaden beror på tabellvärdet.</p>', ''), ('Cirka 2,32 kWh (2,33 kWh med 4186 J/kcal).', 'Cirka 2,33 kWh.')],
    '2.33': [(r'1\ \mathrm{kcal}=4184\ \mathrm J', r'1\ \mathrm{kcal}=4186\ \mathrm J'),
             ('<p>Med tabellvärdet 4186 J/kcal blir resultatet 2 093 000 J. Skillnaden kommer från omvandlingsfaktorn.</p>', ''),
             (r'500\cdot4184', r'500\cdot4186'), (r'2\,092\,000', r'2\,093\,000')],
    '2.32': [(r'1\ \mathrm{hk}\approx735\ \mathrm W', r'1\ \mathrm{hk}=735{,}5\ \mathrm W'),
             ('<p>Med tabellvärdet 735,5 W/hk blir resultatet 1103,25 W. Båda tabellvärdena ger cirka 1,10 kW.</p>', ''),
             (r'1{,}5\ \mathrm{hk}\approx1{,}5\cdot735\ \mathrm W=1102{,}5\ \mathrm W', r'1{,}5\ \mathrm{hk}=1{,}5\cdot735{,}5\ \mathrm W\approx1103\ \mathrm W'),
             (r'\(1102{,}5\ \mathrm W\)', r'\(1103\ \mathrm W\)'), ('Vilken effekt motsvarar en hästkraft enligt uppgiften?', 'Hur många watt är en hästkraft? Hur många hästkrafter ska du räkna om?')],
    '5.498': [('26 046 lyft räcker inte riktigt. Avrunda uppåt. Med 1 kcal = 4184 J blir svaret 26 034, som också godkänns.', '26 046 lyft räcker inte riktigt. Avrunda uppåt.')],
    '6.210': [(r'1\ \text{atm}=101\,325\ \text{Pa}', r'1\ \text{atm}=101\,300\ \text{Pa}'), (r'\cdot101\,325\approx506\,600', r'\cdot101\,300=506\,500'), (r'\frac{506\,600\cdot', r'\frac{506\,500\cdot')],
}


def ga(o, par, traff):
    if isinstance(o, str):
        for i, (a, b) in enumerate(par):
            if a in o:
                traff.add(i)
                o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [ga(x, par, traff) for x in o]
    if isinstance(o, dict):
        return {a: ga(b, par, traff) for a, b in o.items()}
    return o


def lagg(o, text):
    nu = o.get('kgInstruktion') or ''
    if text not in nu:
        o['kgInstruktion'] = (text + ' ' + nu).strip()


def main():
    k = Kortbyte('fy1')
    n = 0
    for i, (text, delar) in GE.items():
        q = k.kopia(i)
        traff = set()
        ny = ga(q, BYT.get(i, []), traff)
        if ny != q and len(traff) != len(BYT.get(i, [])):
            sys.exit(f'{i}: {[p[0] for j, p in enumerate(BYT[i]) if j not in traff]}')
        lagg(ny, text)
        for d in ny.get('spelDelar') or []:
            if d['etikett'] in delar:
                lagg(d, text)
        if i == '2.29':
            ny['rättSvar'][0], ny['rättSvar'][1] = 2000 * 4186, 2000 * 4186 / 3.6e6
            ny['svarTabell'].update({'0': [2000 * 4184], '1': [2000 * 4184 / 3.6e6]})
        if i == '2.33':
            ny['rättSvar'][5] = 500 * 4186
            ny['svarTabell']['5'] = [500 * 4184]
        if i == '2.32':
            ny['rättSvar'][3], ny['tolerans'][3] = 1.5 * 735.5, 1
            ny['svarTabell']['3'] = [1.5 * 735]
        if i == '6.210':
            ny['rättSvar'] = 506500 * 6.02e23 / (8.31 * 273) / 1e26
        if ny != q:
            k.byt(ny)
            n += 1
    print('fy1', n)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
