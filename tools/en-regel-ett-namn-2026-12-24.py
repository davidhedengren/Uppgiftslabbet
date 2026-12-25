r"""Kvalitetslyftet omgång 268: samma regel har samma namn i hela kursen.

I Ma3c hette potensregeln också "deriveringsregeln", "deriveringsregeln för potenser" och bara "derivera", och den skrevs
på fem sätt. Ändringskvoten hette också förändringskvot och differenskvot. I Ma4 hade potensregeln fem namn, och
"potensregeln" stod dessutom som rubrik för de Moivres formel. I Fy2 hette vågekvationen också "vågsambandet". Listorna med rubriker och ledtrådar ändras samtidigt.

    python -X utf8 tools/en-regel-ett-namn-2026-12-24.py [--skriv]
"""
import glob
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion')
POTENS = r'Potensregeln: \(D(x^n)=nx^{n-1}\)'
BYT = {
    'fy1': [
        (r'Cirkulär area: \(A', r'Cirkelns area: \(A'), (r'Cirkelarea: \(A', r'Cirkelns area: \(A'),
        ('Cirkelarea med diameter: ', 'Cirkelns area med diametern: '), ('Diameter från cirkelarea: ', 'Diametern ur cirkelns area: '),
        ('uppåt positivt: ', 'uppåt positiv: '), ('nedåt positivt: ', 'nedåt positiv: '),
    ],
    'fy2': [
        ('Vågsambandet', 'Vågekvationen'), ('Vågformeln: ', 'Vågekvationen: '), ('vågsambandet', 'vågekvationen'), (r'Vågekvationen för ljus: \(c', r'Vågekvationen: \(c'),
        ('Induktiv reaktans', 'Spolens reaktans'), (r'Vinkelhastigheten: \(\omega=2\pi f', r'Vinkelhastighet: \(\omega=2\pi f'),
    ],
    'mato1': [
        ('Förändringskvot', 'Ändringskvot'), ('förändringskvot', 'ändringskvot'),
        ('Central differenskvot', 'Symmetrisk differenskvot'), ('central differenskvot', 'symmetrisk differenskvot'),
        ('Symmetrisk ändringskvot', 'Symmetrisk differenskvot'), ('symmetrisk ändringskvot', 'symmetrisk differenskvot'),
        (r'Ändringskvot: \(', r'Ändringskvoten: \('), (r'Differenskvot: \(\frac{\Delta y}', r'Ändringskvoten: \(\frac{\Delta y}'),
        (r'D\,x^n=nx^{n-1}', 'D(x^n)=nx^{n-1}'), (r'\dfrac{d}{dx}x^n=nx^{n-1}', 'D(x^n)=nx^{n-1}'),
        (r'\frac{d}{dx}x^n=nx^{n-1}', 'D(x^n)=nx^{n-1}'),
        (r"Deriveringsregeln för potenser: \(f(x)=x^n\ \Rightarrow\ f'(x)=nx^{n-1}\)", POTENS),
        (r'Deriveringsregeln för potenser: \(D', r'Potensregeln: \(D'), (r'Deriveringsregeln: \(D', r'Potensregeln: \(D'),
        (r'Derivera: \(D(x^n)', r'Potensregeln: \(D(x^n)'), (r'Potensregeln: \(x^n\) har derivatan \(nx^{n-1}\)', POTENS),
        (r'Kontinuitet vid \(x=a\): ', r'Kontinuerlig i \(x=a\): '), (r'Kontinuitet: \(\lim_{x\to a}', r'Kontinuerlig i \(x=a\): \(\lim_{x\to a}'),
        (r'Kontinuerlig: \(\lim_{x\to a}', r'Kontinuerlig i \(x=a\): \(\lim_{x\to a}'),
        (r'Kontinuerlig: \(f(a)=\lim_{x\to a}f(x)\)', r'Kontinuerlig i \(x=a\): \(\lim_{x\to a}f(x)=f(a)\)'),
        (r'Samma sinus: \(', r'Samma sinusvärde: \('), ('Supplementvinkeln har samma sinusvärde: ', 'Samma sinusvärde: '),
        (r'Geometrisk summa: \(S_n', r'Summaformeln: \(S_n'), (r'Roten som potens: ', 'Skriv roten som en potens: '),
    ],
    'mato2': [
        (r'D\,x^n=nx^{n-1}', 'D(x^n)=nx^{n-1}'), (r"Derivera: \(\left(x^n\right)'=nx^{n-1}\)", POTENS),
        (r'Deriveringsregeln för potenser: \(D', r'Potensregeln: \(D'), (r'Derivatan av en potensfunktion: \(D', r'Potensregeln: \(D'),
        (r'Derivatan av en potens: \(D', r'Potensregeln: \(D'), (r'Deriveringsregeln: \(D(x^n)', r'Potensregeln: \(D(x^n)'),
        (r'Potensregeln: \(\left(re^{iv}\right)^n', r'De Moivres formel: \(\left(re^{iv}\right)^n'),
        (r'Absolutbelopp: \(|a+bi|', r'Absolutbeloppet: \(|a+bi|'), ('Första kvadreringsregeln: ', 'Kvadreringsregeln: '),
        (r'Additionsformeln: \(\cos(', r'Additionsformeln för cosinus: \(\cos('), (r'Additionsformeln: \(\sin(', r'Additionsformeln för sinus: \(\sin('),
        (r'Subtraktionsformeln: \(\cos(', r'Subtraktionsformeln för cosinus: \(\cos('),
        (r'Subtraktionsformeln: \(\sin(', r'Subtraktionsformeln för sinus: \(\sin('),
        (r'Formeln för dubbla vinkeln: \(', r'Dubbla vinkeln: \('),
        (r'Dubbla vinkeln: \(\sin2', r'Dubbla vinkeln för sinus: \(\sin2'), (r'Dubbla vinkeln: \(\cos2', r'Dubbla vinkeln för cosinus: \(\cos2'),
        (r'Tangens: \(\tan', r'Tangens är kvoten: \(\tan'),
    ],
}


def ny_text(text, par):
    for gammalt, nytt in par:
        text = text.replace(gammalt, nytt)
    return text


def ga(obj, par):
    n = 0
    for falt in FALT:
        if isinstance(obj.get(falt), str) and (ny := ny_text(obj[falt], par)) != obj[falt]:
            obj[falt] = ny
            n += 1
    for lista in ('spelDelar', 'alternativ'):
        n += sum(ga(del_, par) for del_ in obj.get(lista) or [])
    return n


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, par in BYT.items():
        k = Kortbyte(kurs)
        for id_ in list(k.Q):
            if not k.Q[id_].get('historisk'):
                q = k.kopia(id_)
                if ga(q, par):
                    k.byt(q)
        k.spara(skriv)
        monster = {'fy1': ('fy1-rubriker-*.txt',), 'fy2': ('fy2-rubriker-*.txt',), 'mato1': ('ma3-rubriker-*.txt', '*mato1*.txt'), 'mato2': ('ma4-rubriker-*.txt', '*mato2*.txt')}[kurs]
        for namn in sorted({n for m in monster for n in glob.glob(os.path.join(HAR, m))}):
            with open(namn, encoding='utf-8', newline='') as f:
                text = f.read()
            if (ny := ny_text(text, par)) != text:
                print('  lista:', os.path.basename(namn))
                if skriv:
                    with open(namn, 'w', encoding='utf-8', newline='') as f:
                        f.write(ny)
