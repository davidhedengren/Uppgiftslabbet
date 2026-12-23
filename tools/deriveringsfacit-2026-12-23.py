r"""Omgång 128: deriveringskort i Matematik 3c där facit förklarade steget efter räkningen.

I 2.202, 2.248, 2.26 och 2.301-2.304 stod omskrivningen som rubrik, derivatan som formel och samma omskrivning
en gång till i text under formeln. Nu är omskrivning och derivering två steg i ordning. I 2.181, 2.187, 2.287, 2.291,
2.295, 2.296, 2.299 och 2.300 stod "En konstant har derivatan 0" trots att funktionen inte har någon konstant term.

Fy2 3.346 hade kvar godkända alternativsvar (4,53 grader) från uppgiftens gamla tal, och ledtråden till Ma4 3.204 bad
eleven dela med 2 när den inre derivatan är 3.

Kör:  python -X utf8 tools/deriveringsfacit-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
LI = re.compile(r'<li><p class="facit-rubrik">(.*?)</p>.*?</li>', re.S)


def steg(rubrik, formel, text=''):
    return f'<li><p class="facit-rubrik">{rubrik}</p>{f"<p>{text}</p>" if text else ""}<div class="facit-matte">\\[{formel}\\]</div></li>'


ROT, BRAK, DERIV = 'Skriv roten som en potens', 'Skriv bråket som en potens', r"Potensregeln: \((ax^n)'=anx^{n-1}\)"
HALV = r'Exponenten \(\tfrac12\) blir faktor, och den nya exponenten är \(\tfrac12-1=-\tfrac12\).'
ETT = r'Exponenten \(-1\) blir faktor, och den nya exponenten är \(-1-1=-2\).'
MINUS = r'Exponenten \(-2\) blir faktor, och den nya exponenten är \(-2-1=-3\).'
BYT = {
    '2.202': {r'\(3\sqrt x=3x^{1/2}\)': [steg(ROT, r'g(x)=3x^{1/2}'), steg(DERIV, r"g'(x)=3\cdot\tfrac12x^{-1/2}=\frac{3}{2\sqrt x}", HALV)],
              r'\(\tfrac5{x^2}=5x^{-2}\)': [steg(BRAK, r'h(x)=5x^{-2}'), steg(DERIV, r"h'(x)=5\cdot(-2)x^{-3}=-\frac{10}{x^3}", MINUS)]},
    '2.248': {r'\(4\sqrt x=4x^{1/2}\)': [steg(ROT, r'g(x)=4x^{1/2}'), steg(DERIV, r"g'(x)=4\cdot\tfrac12x^{-1/2}=\frac2{\sqrt x}", HALV)],
              r'\(\tfrac3{x^2}=3x^{-2}\)': [steg(BRAK, r'h(x)=3x^{-2}'), steg(DERIV, r"h'(x)=3\cdot(-2)x^{-3}=-\frac6{x^3}", MINUS)]},
    '2.26': {r'Skriv \(2\sqrt x\) som \(2x^{1/2}\)': [steg(ROT, r'f_3(x)=x^{5/2}+2x^{1/2}', 'Då kan båda termerna deriveras med potensregeln.')]},
    '2.301': {r'\(\tfrac2x=2x^{-1}\)': [steg(BRAK, r'f(x)=2x^{-1}'), steg(DERIV, r"f'(x)=2\cdot(-1)x^{-2}=-\frac2{x^2}", ETT)]},
    '2.302': {r'Roten som potens': [steg(ROT, r'f(x)=3x^{1/2}'), steg(DERIV, r"f'(x)=3\cdot\tfrac12x^{-1/2}=\frac{3}{2\sqrt x}", HALV)],
              r'\(\tfrac1{x^2}=x^{-2}\)': [steg(BRAK, r'f(x)=2x+x^{-2}'), steg(DERIV, r"f'(x)=2+(-2)x^{-3}=2-\frac2{x^3}", MINUS)]},
    '2.303': {r'\(\tfrac{x^4}2=\tfrac12x^4\)': [steg('Skriv bråket som en koefficient', r'f(x)=\tfrac12x^4+7'),
                                               steg(DERIV, r"f'(x)=\tfrac12\cdot4x^3+0=2x^3", r'Koefficienten \(\tfrac12\) följer med, och konstanten 7 har derivatan 0.')],
              r'\(\tfrac5x=5x^{-1}\)': [steg(BRAK, r'f(x)=x+5x^{-1}'), steg(DERIV, r"f'(x)=1+5\cdot(-1)x^{-2}=1-\frac5{x^2}", ETT)],
              r'Exponenten \(\tfrac52\) blir faktor, ny exponent \(\tfrac32\)': [
                  steg(DERIV, r"f'(x)=\tfrac52x^{3/2}", r'Exponenten \(\tfrac52\) blir faktor, och den nya exponenten är \(\tfrac52-1=\tfrac32\).'),
                  steg('Skriv potensen med rottecken', r'x^{3/2}=x\sqrt x\quad\Rightarrow\quad f^{\prime}(x)=\frac{5x\sqrt x}{2}')]},
    '2.304': {r'\(4\sqrt x=4x^{1/2}\), konstanten försvinner': [
                  steg(ROT, r'f(x)=4x^{1/2}-3'), steg(DERIV, r"f'(x)=4\cdot\tfrac12x^{-1/2}=\frac{2}{\sqrt x}", HALV + r' Konstanten \(-3\) har derivatan 0.')],
              r'\(\tfrac3{x^3}=3x^{-3}\)': [steg(BRAK, r'f(x)=x^2+3x^{-3}'), steg(DERIV, r"f'(x)=2x+3\cdot(-3)x^{-4}=2x-\frac9{x^4}", r'Exponenten \(-3\) blir faktor, och den nya exponenten är \(-3-1=-4\).')]},
    '2.62': {r'Linjära termen ger \(-5\), konstanten 3 ger 0': [
        steg(r'Den linjära termen ger \(-5\) och konstanten 0', r"f'(x)=8x^3-3x^2+4x-5")]},
    '2.391': {'Linjära termen och konstanten': [steg('Den linjära termen och konstanten', r"(-2x)'=-2,\qquad (1)'=0")]},
}
UTAN_KONSTANT = ['2.181', '2.187', '2.287', '2.291', '2.295', '2.296', '2.299', '2.300']
LED = (r'<p>I c) behövs en inre faktor: dela med 2. Vilken funktion har derivatan \(\sin x\)?</p>',
       r'<p>Vilken inre derivata har \(e^{3x}\)? Vilken funktion har derivatan \(\sin x\)?</p>')


def main():
    k = Kortbyte('mato1')
    for uid in [*BYT, *UTAN_KONSTANT]:
        q = k.kopia(uid)

        def ny(s):
            s = LI.sub(lambda m: ''.join(BYT.get(uid, {}).get(m[1], [m[0]])), s)
            if uid in UTAN_KONSTANT:
                s = s.replace('<p>En konstant har derivatan 0.</p>', '')
                s = s.replace('Skriv bråken som potenser med negativ exponent', 'Skriv bråket som en potens med negativ exponent')
            return s
        for o in [q, *(q.get('spelDelar') or [])]:
            o['s'] = ny(o['s'])
        k.byt(q)
    print('mato1:', k.spara(SKRIV))
    k = Kortbyte('mato2')
    q = k.kopia('3.204')
    q['ledtrad'] = q['ledtrad'].replace(*LED)
    k.byt(q)
    print('mato2:', k.spara(SKRIV))
    for fil in Path(__file__).parent.glob('ledtradar-mato2-*2026-12-22.txt'):
        t = fil.read_bytes().decode('utf-8')
        n = t.replace(LED[0][3:-4], LED[1][3:-4])
        if n != t:
            print(' ', fil.name)
            if SKRIV:
                fil.write_bytes(n.encode('utf-8'))
    k = Kortbyte('fy2')
    q = k.kopia('3.346')
    q.pop('svarTabell', None)
    k.byt(q)
    print('fy2:', k.spara(SKRIV))


if __name__ == '__main__':
    main()
