r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `procent`, andra omgången.

Kontrollen av breda formler på mobilen (se agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md) hittade fem lösningar i
procentområdet som lämnades i första omgången: 3.03, 3.66, 3.129, 3.187 och 3.216. Formlerna var kedjor med ⇒ på en
rad, och lösningarna hade inga rubriker (”Steg 1:”). De har nu rubriker för uppgiften, formler på flera rader och en
kontroll. Svaren är oförändrade. 3.03 säger ”vinkeln A” i stället för bara ”A”.

  python tools/bygg-fas5-ma1-procent-del2-2026-12-16.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'procent'


def u_3_03(g):
    har(g, 'I en triangel är \\(B\\) 65 % mindre än \\(A\\), och \\(C\\) är 50 % större än \\(A\\).')
    A = 180 / 2.85
    nara(A, 63.16, 0.01)
    nara(0.35 * A, 22.11, 0.01)
    nara(1.5 * A, 94.74, 0.01)
    return enkel([li(r'Vinkeln \(B\) är 65 % mindre än \(A\), alltså 35 % av \(A\)', mt(r'B=0{,}35A')),
                  li(r'Vinkeln \(C\) är 50 % större än \(A\)', mt(r'C=1{,}5A')),
                  li('Vinkelsumman i en triangel är 180°',
                     al(r'A+0{,}35A+1{,}5A=180', r'2{,}85A=180', r'A=\frac{180}{2{,}85}\approx63{,}2^\circ')),
                  li('Beräkna de andra vinklarna', al(r'B=0{,}35\cdot63{,}16\approx22{,}1^\circ',
                                                      r'C=1{,}5\cdot63{,}16\approx94{,}7^\circ'),
                     p('Kontroll: 63,2 + 22,1 + 94,7 = 180,0.'))],
                 r'\(A\approx63{,}2^\circ\), \(B\approx22{,}1^\circ\) och \(C\approx94{,}7^\circ\)',
                 t=r'I en triangel är vinkeln \(B\) 65 % mindre än vinkeln \(A\), och vinkeln \(C\) är 50 % större än '
                   r'\(A\). Bestäm triangelns tre vinklar.')


def u_3_66(g):
    har(g, 'Tre personer ska dela 285 000 kr.')
    lika(60000 + Fr(3, 2) * 60000 + Fr(9, 4) * 60000, 285000)
    return enkel([li(r'Låt den första få \(x\) kr',
                     p(r'Den andra får 50 % mer, alltså \(1{,}5x\). Den tredje får 50 % mer än den andra, alltså '
                       r'\(1{,}5\cdot1{,}5x=2{,}25x\).')),
                  li('Tillsammans är det 285 000 kr', al(r'x+1{,}5x+2{,}25x=285\,000', r'4{,}75x=285\,000',
                                                         r'x=60\,000')),
                  li('Beräkna de andras delar', al(r'1{,}5\cdot60\,000=90\,000', r'2{,}25\cdot60\,000=135\,000'),
                     p('Kontroll: 60 000 + 90 000 + 135 000 = 285 000 kr.'))],
                 '60 000 kr, 90 000 kr och 135 000 kr')


def u_3_129(g):
    har(g, 'Talet är \\(p\\) % större än 18 och samtidigt \\(p\\) % mindre än 30.')
    lika(18 * Fr(5, 4), 30 * Fr(3, 4))
    return enkel([li(r'Skriv \(p\) % som decimaltalet \(r\)',
                     p(r'”\(p\) % större än 18” är \(18(1+r)\) och ”\(p\) % mindre än 30” är \(30(1-r)\).')),
                  li(r'Båda uttrycken är samma tal \(x\)', al(r'18(1+r)=30(1-r)', r'18+18r=30-30r', r'48r=12',
                                                               r'r=0{,}25')),
                  li(r'Beräkna \(x\)', mt(r'x=18\cdot1{,}25=22{,}5'), p('Kontroll: 30 · 0,75 = 22,5.'))],
                 r'\(x=22{,}5\)',
                 ledtrad=r'Skriv \(p\) % som decimaltalet \(r\). Uttryck sedan \(x\) på två sätt: ett med 18 och '
                         r'ett med 30.')


def u_3_187(g):
    har(g, 'Lisa får 2,5 % löneökning och Amir får 4 % löneökning.')
    lika(Fr(4, 100) / Fr(25, 1000), Fr(8, 5))
    lika(40000 * Fr(25, 1000), 25000 * Fr(4, 100))
    return enkel([li(r'Kalla Lisas lön \(L\) och Amirs lön \(A\)', p('Löneökningarna i kronor är lika stora:'),
                     mt(r'0{,}025L=0{,}04A')),
                  li(r'Dela båda leden med \(0{,}025A\)', al(r'\frac{L}{A}=\frac{0{,}04}{0{,}025}', r'=1{,}6=\frac85')),
                  li('Tolka kvoten', p('Lisas lön var 1,6 gånger Amirs, alltså i förhållandet 8 : 5. En lägre '
                                       'procentsats på en högre lön kan ge lika många kronor. Exempel: 2,5 % av '
                                       '40 000 kr och 4 % av 25 000 kr är båda 1 000 kr.'))],
                 'Förhållandet Lisa : Amir var 8 : 5, och Lisa hade högst lön.',
                 ledtrad=r'Kalla lönerna \(L\) och \(A\). Ökningarna i kronor är lika stora. Vilken ekvation ger '
                         r'det, och vad blir kvoten \(\frac{L}{A}\)?')


def u_3_216(g):
    har(g, 'Under rean var rabatten 20 %.')
    a = [li('Rean ger förändringsfaktorn 0,80',
            p(r'Höjningen behöver en faktor \(k\) så att priset blir som från början:'),
            al(r'0{,}80\cdot k=1', r'k=\frac{1}{0{,}80}=1{,}25'))]
    b = [li('Procenten räknas på olika priser',
            p('Rabatten räknas på det ursprungliga, högre priset, men höjningen räknas på det lägre reapriset. Samma '
              'procentsats ger därför färre kronor.')),
         li('Exempel med 100 kr', p('100 kr blir 80 kr på rean. En höjning med 20 % ger 80 · 1,2 = 96 kr, alltså 4 kr '
                                    'för lite.'))]
    c = [li(r'Rabatten \(p\) % ger faktorn \(1-\frac{p}{100}\)', p('Faktorn som tar priset tillbaka blir'),
            mt(r'k=\frac{1}{1-\frac{p}{100}}')),
         li('Skriv faktorn som en höjning i procent', mt(r'\left(\frac{1}{1-\frac{p}{100}}-1\right)\cdot100')),
         li(r'Kontroll med \(p=20\)', p(r'\(\frac{1}{0{,}8}-1=0{,}25\), alltså 25 %.'))]
    return dict(s=delad([facit(a, 'Priset måste höjas med 25\u00a0%.'),
                         facit(b, 'Höjningen räknas på ett lägre pris än rabatten.'),
                         facit(c, r'\(\left(\frac{1}{1-\frac{p}{100}}-1\right)\cdot100\) procent')]))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
