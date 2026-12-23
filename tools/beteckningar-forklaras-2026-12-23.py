#!/usr/bin/env python3
r"""Omgång 136: beteckningar i facit förklaras innan de används.

Facit skrev "SGD" och "MGM" utan att säga vad de står för, och sträckorna AP, BP och BF
utan att punkten fanns i frågan. Nu namnges storheten först:

  Största gemensamma delaren (SGD) / Ta de gemensamma primfaktorerna med minsta exponenten.
  Kalla båtens plats P. Sträckan AP ligger mitt emot 67°.

Matf1 2.685 hade samma tal som 2.566 och räknar nu med 4, 5 och 7 (svaret är 141).

Körs: python -X utf8 tools/beteckningar-forklaras-2026-12-23.py [--skriv]
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'spelDelar')

SGDR = ('<p class="facit-rubrik">SGD: gemensamma primfaktorer med minsta exponenten</p>',
        '<p class="facit-rubrik">Största gemensamma delaren (SGD)</p><p>Ta de gemensamma primfaktorerna med minsta exponenten.</p>')
MGMR = ('<p class="facit-rubrik">MGM: alla primfaktorer med största exponenten</p>',
        '<p class="facit-rubrik">Minsta gemensamma multipeln (MGM)</p><p>Ta alla primfaktorer med största exponenten.</p>')
SOKER = ('Vi söker alltså SGD för', 'Vi söker alltså den största gemensamma delaren (SGD) för')
RUTIN = {'2.35': [SOKER, (SGDR[0] + '<p>Bara 7 finns i alla tre talen.</p>',
                          '<p class="facit-rubrik">Största gemensamma delaren (SGD)</p><p>Ta de gemensamma primfaktorerna med minsta exponenten. Bara 7 finns i alla tre talen.</p>')],
         '2.163': [SOKER], '2.218': [SOKER]}
for uid in '2.61 2.80 2.82 2.161 2.210 2.214 2.515 2.657 2.664'.split():
    RUTIN[uid] = [SGDR]
for uid in '2.81 2.159 2.208 2.211 2.215 2.556 2.585 2.654 2.658 2.659 2.660 2.663'.split():
    RUTIN[uid] = [MGMR]
for uid, tal in {'2.114': 23, '2.158': 84, '2.207': 315, '2.212': 42}.items():
    RUTIN[uid] = [(f'Den sista resten som inte är 0 är {tal}.</p>',
                   f'Den sista resten som inte är 0 är {tal}. Det är den största gemensamma delaren.</p>')]
RUTIN['2.81'].append(('Bestäm minsta positiva tal som', 'Bestäm det minsta positiva tal som'))
RUTIN['2.520'] = [('Talen är multipler av MGM', 'Talen är multipler av minsta gemensamma multipeln (MGM)')]
RUTIN['2.66'] = [(r'är delbart med }\text{MGM}(3, 6, 9)=18\]', r'är delbart med 3, 6 och 9, alltså med 18}\]')]
RUTIN['2.661'] = [('<p class="facit-rubrik">Utan gemensamma faktorer är MGM produkten av talen</p>',
                   '<p class="facit-rubrik">Minsta gemensamma multipeln (MGM)</p><p>Talen saknar gemensamma faktorer, så MGM är produkten av dem.</p>')]
RUTIN['2.665'] = [('när \\(N\\) är så litet som möjligt.</p>', 'när \\(N\\) är så litet som möjligt, alltså den minsta gemensamma multipeln (MGM).</p>')]
RUTIN['2.666'] = [('<p>SGD är alltid en delare', '<p>Den största gemensamma delaren (SGD) är alltid en delare')]
MINST = '<p>Det minsta positiva talet med den egenskapen är den minsta gemensamma multipeln (MGM).</p>'
RUTIN['2.566'] = [('är delbart med 3, 5 och 7</p><div', 'är delbart med 3, 5 och 7</p>' + MINST + '<div')]
RUTIN['2.681'] = [('är delbart med 3, 12 och 18</p><div', 'är delbart med 3, 12 och 18</p>' + MINST + '<div')]
RUTIN['2.685'] = [
    ('vid division med 3, med 5 och med 7. Vilket är det minsta sådant tal?', 'vid division med 4, 5 och 7. Vilket är det minsta möjliga värdet på \\(a\\)?'),
    ('är delbart med 3, 5 och 7</p><div', 'är delbart med 4, 5 och 7</p>' + MINST + '<div'),
    (r'\text{MGM}(3,5,7)=105', r'\text{MGM}(4, 5, 7)=4\cdot5\cdot7=140'),
    (r'a-1=105\quad\Rightarrow\quad a=106', r'a-1=140\quad\Rightarrow\quad a=141'),
    ('Minsta \\(a>1\\)</p>', 'Det minsta \\(a\\) som är större än 1</p>'),
    ('</strong> 106</p>', '</strong> 141</p>')]

STRACKA = {
    '4.58': [('AP ligger mitt emot 67°.', 'Kalla båtens plats \\(P\\). Sträckan \\(AP\\) ligger mitt emot 67°.')],
    '4.73': [('AP ligger mitt emot 58°.', 'Kalla bojens plats \\(P\\). Sträckan \\(AP\\) ligger mitt emot 58°.'),
             ('<p>AP är hypotenusa', '<p>Sträckan \\(AP\\) är hypotenusa')],
    '4.106': [('BP ligger mitt emot 51°.', 'Kalla bojens plats \\(P\\). Sträckan \\(BP\\) ligger mitt emot 51°.')],
    '4.126': [('AP ligger mitt emot 65°.', 'Kalla flaggstångens plats \\(P\\). Sträckan \\(AP\\) ligger mitt emot 65°.')],
    '4.757': [('Sträckan \\(BF\\) ligger mitt emot \\(35^\\circ\\), och \\(AB\\) mitt emot \\(25^\\circ\\)</p>',
               'Sinussatsen: \\(\\dfrac{a}{\\sin A}=\\dfrac{b}{\\sin B}\\)</p><p>Kalla fyrens plats \\(F\\). Sträckan \\(BF\\) ligger mitt emot \\(35^\\circ\\), och \\(AB\\) mitt emot \\(25^\\circ\\).</p>')],
    '4.823': [('<p class="facit-rubrik">Fotpunkten för höjden delar strålen</p>',
               '<p class="facit-rubrik">Höjden från \\(C\\): \\(h=b\\cdot\\sin A\\) och \\(AF=b\\cos A\\)</p><p>Kalla höjdens fotpunkt \\(F\\).</p>')],
    '4.825': [('\\(\\frac{c_1}{c_2}\\).</p>', '\\(\\frac{c_1}{c_2}\\). Kalla höjdens fotpunkt \\(F\\).</p>')],
}


def kor(kurs, regler, ratt=None):
    k = Kortbyte(kurs)
    n = []
    for uid, par in regler.items():
        q = k.kopia(uid)
        fore = json.dumps(q, ensure_ascii=False)
        for gammal, ny in par:
            traff = 0

            def byt(v):
                nonlocal traff
                if isinstance(v, str):
                    if ny in v:
                        traff += 1
                        return v
                    if gammal in v:
                        traff += 1
                        return v.replace(gammal, ny)
                    return v
                if isinstance(v, list):
                    return [byt(x) for x in v]
                if isinstance(v, dict):
                    return {a: byt(b) if a in FALT or a == 'etikett' else b for a, b in v.items()}
                return v
            q = byt(q)
            if not traff:
                sys.exit(f'SAKNAS {kurs} {uid}: {gammal}')
        if ratt and uid in ratt:
            q['rättSvar'] = ratt[uid]
        if json.dumps(q, ensure_ascii=False) != fore:
            k.byt(q)
            n.append(uid)
    k.spara(SKRIV)
    print(kurs, len(n), ' '.join(n))


kor('matf1', RUTIN, {'2.685': 141})
kor('mato1', STRACKA)
