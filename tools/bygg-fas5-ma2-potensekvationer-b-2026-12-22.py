r"""Kvalitetslyft fas 5, Ma2c: potensekvationer, andra delen 2.601–2.1158 (10 uppgifter, 2026-12-22).

Facit var stycken eller steg med ⇒, ⇔, \iff och \quad, och slutade med ”Ungefär”. Rubrikerna 2.695 och 2.1157 saknade
matematik. 2.656 hade tre ”Svar:”-rader mitt i lösningen, eftersom fallrubrikerna låg i svarsrader. 2.652 löste
andragradsekvationen genom att faktorisera, och 2.625 hade hela lösningen i en lång rad med ⇔. Nu skriver
rubrikerna ut metoden: roten vid udda och jämn exponent, \(u=x^{1/3}\) med pq-formeln, de tre fallen i 2.656 och
volymen som bevaras i 2.625. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensekvationer-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensekvationer'
KVAD = r'Kvadratrotsmetoden: \(x^2=a\) ger \(x=\pm\sqrt{a}\)'
PQ = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_601(g):
    return en(
        [li(r'Kvadratens area: \(x^2=72\)', p(r'Sidan är \(x\) m.')),
         li(r'\(x=\pm\sqrt{72}\), men en längd är positiv', mt(r'x=\sqrt{72}\approx8{,}5'))],
        '8,5 m')


def u_2_625(g):
    a = [li(r'Volymen bevaras: \(n\cdot\frac{4\pi r^3}{3}=\frac{4\pi R^3}{3}\)', mt(r'n\cdot r^3=R^3'),
            mt(r'r^3=\frac{R^3}{n}'), mt(r'r=\frac{R}{\sqrt[3]{n}}')),
         li(r'Sätt in \(n=8\)', mt(r'r=\frac{R}{\sqrt[3]{8}}=\frac{R}{2}'))]
    b = [li(r'Den sammanlagda ytan. Sätt in \(r=\frac{R}{\sqrt[3]{n}}\)', mt(r'n\cdot4\pi r^2=n\cdot\frac{4\pi R^2}{\left(\sqrt[3]{n}\right)^2}'),
            mt(r'=\sqrt[3]{n}\cdot4\pi R^2'),
            p(r'Ytan blir \(\sqrt[3]{n}\) gånger så stor som den stora kulans yta. Med 8 kulor blir den 2 gånger så '
              'stor.')),
         li(r'Ytan 3 gånger så stor: \(\sqrt[3]{n}=3\)', mt(r'n=3^3=27'))]
    c = [li(r'Ytan minst 2,5 gånger så stor: \(\sqrt[3]{n}\ge2{,}5\)', mt(r'n\ge2{,}5^3'), mt(r'n\ge15{,}625')),
         li('Antalet kulor är ett heltal', mt(r'\sqrt[3]{15}\approx2{,}47\lt2{,}5'), mt(r'\sqrt[3]{16}\approx2{,}52\ge2{,}5'))]
    return delf(g, (a, r'\(r=\dfrac{R}{2}\).'), (b, '27 kulor.'), (c, '16 kulor.'))


def u_2_652(g):
    return en(
        [li(r'Sätt \(u=x^{1/3}\). Då är \(x^{2/3}=\left(x^{1/3}\right)^2=u^2\)', mt(r'u^2-5u+6=0')),
         li(PQ.replace('x=', 'u='), p(r'Här är \(p=-5\) och \(q=6\).'), mt(r'u=2{,}5\pm\sqrt{6{,}25-6}'),
            mt(r'u=2{,}5\pm0{,}5'), mt(r'u=2\ \text{eller}\ u=3')),
         li(r'Gå tillbaka till \(x\): \(x^{1/3}=u\) ger \(x=u^3\)', mt(r'x=2^3=8'), mt(r'x=3^3=27'))],
        r'\(x=8\) eller \(x=27\).')


def u_2_656(g):
    return en(
        [li(r'En potens \(b^e\) blir 1 i tre fall', p(r'Basen är 1, exponenten är 0 (och basen inte 0), eller basen '
                                                      r'är \(-1\) och exponenten jämn.')),
         li(r'Basen är 1: \(x^2-5x+5=1\)', mt(r'x^2-5x+4=0'), p(r'Pq-formeln med \(p=-5\) och \(q=4\):'),
            mt(r'x=2{,}5\pm\sqrt{6{,}25-4}=2{,}5\pm1{,}5'), mt(r'x=1\ \text{eller}\ x=4')),
         li(r'Exponenten är 0: \(x-2=0\)', mt(r'x=2'), p(r'Basen blir \(4-10+5=-1\), och \((-1)^0=1\).')),
         li(r'Basen är \(-1\): \(x^2-5x+5=-1\)', mt(r'x^2-5x+6=0'), mt(r'x=2{,}5\pm\sqrt{6{,}25-6}=2{,}5\pm0{,}5'),
            p(r'\(x=2\) finns redan. \(x=3\) ger \((-1)^1=-1\), så det fungerar inte.'))],
        r'\(x=1,2,4\).')


def u_2_695(g):
    return en(
        [li('Dela båda leden med 2', mt(r'(x-3)^2=16')),
         li(KVAD, mt(r'x-3=\pm4')),
         li('Lös de två ekvationerna', mt(r'x=3+4=7'), mt(r'x=3-4=-1'))],
        r'\(x=7\) eller \(x=-1\).')


def u_2_700(g):
    return en(
        [li('Dela båda leden med 5', mt(r'x^7=50')),
         li(r'Udda exponent: \(x^7=a\) ger \(x=\sqrt[7]{a}\)', mt(r'x=\sqrt[7]{50}\approx1{,}7487'),
            p('Med udda exponent finns bara en reell lösning.'))],
        r'\(x\approx1{,}75\).')


def u_2_1155(g):
    return en(
        [li(r'Kanten förstoras \(k\) gånger, så volymen ändras med \(k^3\)', mt(r'(ka)^3=2a^3'), mt(r'k^3a^3=2a^3'),
            mt(r'k^3=2')),
         li(r'Udda exponent: \(k^3=2\) ger \(k=\sqrt[3]{2}\)', mt(r'k=\sqrt[3]{2}\approx1{,}26'))],
        'Cirka 1,26 gånger.',
        ledtrad=r'Kalla förstoringen \(k\). Volymen ändras med \(k^3\).')


def u_2_1156(g):
    return en(
        [li(r'Fyra år med samma förändringsfaktor \(a\)', mt(r'5\,000\cdot a^4=6\,000'), mt(r'a^4=1{,}2')),
         li(r'Jämn exponent: \(a^4=1{,}2\) ger \(a=\pm\sqrt[4]{1{,}2}\)', mt(r'a=1{,}2^{1/4}\approx1{,}047'),
            p('En förändringsfaktor är positiv, så den negativa lösningen används inte.'))],
        'Cirka 1,047')


def u_2_1157(g):
    return en(
        [li(r'Jämn exponent: \(x^4=a\) ger \(x=\pm\sqrt[4]{a}\)', p(r'Både 2 och \(-2\) upphöjt till 4 är 16.'),
            mt(r'x+2=\pm2')),
         li('Lös de två ekvationerna', mt(r'x=2-2=0'), mt(r'x=-2-2=-4'))],
        r'\(x=0\) eller \(x=-4\)')


def u_2_1158(g):
    return en(
        [li(r'Udda exponent: \(x^3=-8\) har en lösning', mt(r'(-2)^3=-8'), mt(r'x=-2')),
         li(r'Jämn exponent: \(x^4\ge0\) för alla \(x\)', p(r'\(x^4\) är aldrig negativt, så \(x^4=-16\) saknar '
                                                             'reella lösningar.'))],
        '1 respektive 0')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
