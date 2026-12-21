r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `algebraiska_uttryck` (2026-12-21).

Ändringar:
- Sjutton facit hade bara mallrubriken ”Ersätt variabeln med talet och räkna” och hela beräkningen på en rad. De får
  steg: sätt in talet (med parentes runt negativa tal), räkna potens och multiplikation först, och sist summan.
- Facit utan rubriker (1.145, 1.253, 1.257, 1.401, 1.1108–1.1110, 1.1120, 1.1121) och utan steg (1.188, 1.199) får
  steglistor. 1.1841 får en rubrik i ord i stället för bara \(3-2=1\).
- Delade ledtrådar i 1.1032–1.1034 och i delkorten 1.1661–1.1664 byts mot egna.
- Svaren är oförändrade. 1.461 och 1.1879 är samma uppgift med olika bokstav (ej ändrat, se loggen).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-algebraiska-uttryck-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, lt_delar, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'algebraiska_uttryck'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


# Värdet av ett uttryck: sätt in, räkna i rätt ordning.

def u_1_01(g):
    har(g, r'Bestäm värdet av \(5x+7\) då \(x=4\).')
    return enkel([
        li(r'\(5x\) betyder \(5\cdot x\): sätt in \(x=4\)', mt(r'5\cdot4+7')),
        li('Multiplikationen före additionen', mt(r'20+7=27')),
    ], '27')


def u_1_68(g):
    har(g, r'Bestäm värdet av \(18-4x\) då \(x=-3\).')
    return enkel([
        li(r'Sätt in \(x=-3\) med parentes', mt(r'18-4\cdot(-3)')),
        li(r'Multiplikationen först: \(4\cdot(-3)=-12\)', mt(r'18-(-12)')),
        li('Minus ett negativt tal blir plus', mt(r'18+12=30')),
    ], '30')


def u_1_140(g):
    har(g, r'Bestäm värdet av uttrycket \(5-3x\) då \(x=-4\).')
    return enkel([
        li(r'Sätt in \(x=-4\) med parentes', mt(r'5-3\cdot(-4)')),
        li(r'Multiplikationen först: \(3\cdot(-4)=-12\)', mt(r'5-(-12)=5+12=17')),
    ], '17')


def u_1_248(g):
    har(g, r'Beräkna \(2x+3y\) när \(x=4\) och \(y=-2\).')
    return enkel([
        li(r'Sätt in \(x=4\) och \(y=-2\)', mt(r'2\cdot4+3\cdot(-2)')),
        li('Räkna ut båda produkterna', mt(r'8+(-6)')),
        li('Plus ett negativt tal blir minus', mt(r'8-6=2')),
    ], '2')


def u_1_249(g):
    har(g, r'Beräkna \(a^2-2b\) när \(a=-3\) och \(b=5\).')
    return enkel([
        li(r'Sätt in \(a=-3\) och \(b=5\): hela \(-3\) kvadreras', mt(r'(-3)^2-2\cdot5')),
        li(r'\((-3)^2=(-3)\cdot(-3)=9\)', mt(r'9-10=-1')),
    ], r'\(-1\)')


def u_1_250(g):
    har(g, r'Beräkna \(\frac{x-y}{z}\) när \(x=7\), \(y=-5\) och \(z=4\).')
    return enkel([
        li(r'Sätt in värdena, med parentes runt \(-5\)', mt(r'\frac{7-(-5)}{4}')),
        li('Räkna ut täljaren först', mt(r'7-(-5)=7+5=12')),
        li('Dela med nämnaren', mt(r'\frac{12}{4}=3')),
    ], '3')


def u_1_251(g):
    har(g, r'Beräkna \(3ab-2a^2\) när \(a=-2\) och \(b=5\).')
    return enkel([
        li(r'Sätt in \(a=-2\) och \(b=5\)', mt(r'3\cdot(-2)\cdot5-2\cdot(-2)^2')),
        li(r'Första termen: \(3ab\)', mt(r'3\cdot(-2)\cdot5=-30')),
        li(r'Andra termen: potensen före multiplikationen', mt(r'2\cdot(-2)^2=2\cdot4=8')),
        li('Dra den andra termen från den första', mt(r'-30-8=-38')),
    ], r'\(-38\)')


def u_1_252(g):
    har(g, r'För \(x=2\) och \(y=3\), bestäm värdet av \(x^2y-xy^2\).')
    return enkel([
        li(r'Sätt in \(x=2\) och \(y=3\)', mt(r'2^2\cdot3-2\cdot3^2')),
        li('I första termen kvadreras 2, i andra termen 3', mt(r'4\cdot3-2\cdot9')),
        li('Räkna ut produkterna och subtrahera', mt(r'12-18=-6')),
    ], r'\(-6\)')


def u_1_461(g):
    har(g, r'Beräkna värdet av uttrycket \(2x^2-5x\) när \(x=-3\).')
    return enkel([
        li(r'Sätt in \(x=-3\) med parentes', mt(r'2\cdot(-3)^2-5\cdot(-3)')),
        li(r'Kvadraten gäller bara \(x\), inte 2', mt(r'2\cdot(-3)^2=2\cdot9=18')),
        li(r'Andra termen: \(-5\cdot(-3)=15\)', mt(r'18+15=33')),
    ], '33')


def u_1_904(g):
    har(g, r'Beräkna \(2x\) när \(x=5\).')
    return enkel([
        li(r'\(2x\) betyder \(2\cdot x\)', mt(r'2\cdot5=10')),
    ], '10')


def u_1_906(g):
    har(g, r'Beräkna \(5a-2\) när \(a=3\).')
    return enkel([
        li(r'Sätt in \(a=3\)', mt(r'5\cdot3-2')),
        li('Multiplikationen före subtraktionen', mt(r'15-2=13')),
    ], '13')


def u_1_1032(g):
    har(g, r'Bestäm värdet av \(3x-5\) då \(x=4\).')
    return enkel([
        li(r'Sätt in \(x=4\)', mt(r'3\cdot4-5')),
        li('Multiplikationen före subtraktionen', mt(r'12-5=7')),
    ], '7', r'Vad är \(3\cdot4\)? Dra sedan bort 5.')


def u_1_1033(g):
    har(g, r'Bestäm värdet av \(-2x+9\) då \(x=3\).')
    return enkel([
        li(r'Sätt in \(x=3\)', mt(r'-2\cdot3+9')),
        li(r'Multiplikationen först: \(-2\cdot3=-6\)', mt(r'-6+9=3')),
    ], '3', r'Termen \(-2x\) är negativ när \(x\) är positivt. Vad blir \(-2\cdot3\)?')


def u_1_1034(g):
    har(g, r'Bestäm värdet av \(6x+1\) då \(x=-2\).')
    return enkel([
        li(r'Sätt in \(x=-2\) med parentes', mt(r'6\cdot(-2)+1')),
        li(r'Multiplikationen först: \(6\cdot(-2)=-12\)', mt(r'-12+1=-11')),
    ], r'\(-11\)', r'Skriv \(6\cdot(-2)\). Positivt gånger negativt blir negativt.')


def u_1_1540(g):
    har(g, r'Bestäm värdet av \(7a-3\) då \(a=4\).')
    return enkel([
        li(r'Sätt in \(a=4\)', mt(r'7\cdot4-3')),
        li('Multiplikationen före subtraktionen', mt(r'28-3=25')),
    ], '25')


def u_1_1541(g):
    har(g, r'Bestäm värdet av \(x^2-2x\) då \(x=-2\).')
    return enkel([
        li(r'Sätt in \(x=-2\) med parentes', mt(r'(-2)^2-2\cdot(-2)')),
        li(r'Potensen och produkten: \((-2)^2=4\) och \(2\cdot(-2)=-4\)', mt(r'4-(-4)')),
        li('Minus ett negativt tal blir plus', mt(r'4+4=8')),
    ], '8')


def u_1_1550(g):
    har(g, r'Beräkna medelvärdet när \(a=9\) och \(b=-4\).')
    return enkel([
        li(r'Sätt in \(a=9\) och \(b=-4\) i \(\frac{a+b}2\)', mt(r'\frac{9+(-4)}{2}')),
        li('Räkna ut täljaren', mt(r'9+(-4)=9-4=5')),
        li('Dela med 2', mt(r'\frac52=2{,}5')),
    ], '2,5')


def u_1_1109(g):
    har(g, r'Beräkna värdet av \(3a^2-2ab\) när \(a=-2\) och \(b=3\).')
    return enkel([
        li(r'Sätt in \(a=-2\) och \(b=3\) med parenteser', mt(r'3\cdot(-2)^2-2\cdot(-2)\cdot3')),
        li(r'Första termen: \((-2)^2=4\)', mt(r'3\cdot4=12')),
        li(r'Andra termen: \(2\cdot(-2)\cdot3=-12\)', mt(r'12-(-12)=12+12=24')),
    ], '24')


def u_1_1841(g):
    har(g, r'Du vet att \(a=b+3\). Vad är då \(a-2\)?')
    return ers(g, _=[rub(r'\(3-2=1\)', r'Ta bort parentesen och räkna ihop talen: \(3-2=1\)')])


# Teckna och tolka uttryck.

def u_1_145(g):
    har(g, r'n − 5 är ett udda heltal.')
    return enkel([
        li('Två udda heltal som följer efter varandra skiljer sig med 2', p('Till exempel 7 och 9, eller 13 och 15.')),
        li(r'Lägg 2 till \(n-5\)', mt(r'(n-5)+2=n-3')),
    ], r'\(n-3\)')


def u_1_188(g):
    har(g, r'Vilken beskrivning motsvarar uttrycket 4(n − 5)?')
    return enkel([
        li('Parentesen räknas först', mt(r'n-5'), p(r'Först minskas \(n\) med fem.')),
        li('Hela parentesen multipliceras med 4', mt(r'4\cdot(n-5)'),
           p(r'”Fyra gånger \(n\), därefter minskat med fem” vore \(4n-5\), utan parentes.')),
    ], 'n minskat med fem, därefter gånger fyra.')


def u_1_199(g):
    har(g, r'Vilket uttryck beskriver ett tal som är 7 mer än en tredjedel av x?')
    return enkel([
        li(r'En tredjedel av \(x\)', mt(r'\frac x3')),
        li('7 mer: lägg till 7 efter divisionen', mt(r'\frac x3+7'),
           p(r'I \(\frac{x+7}{3}\) delas även 7 med 3, och \(3x\) är tre gånger \(x\).')),
    ], r'\(\frac{x}{3}+7\)')


def u_1_253(g):
    har(g, r'En taxi tar 55 kr i startavgift och 14 kr per kilometer.')
    return enkel([
        li(r'\(x\) km kostar 14 kr per kilometer', mt(r'14\cdot x=14x\,\text{kr}')),
        li('Startavgiften läggs till en gång', mt(r'55+14x'),
           p(r'Kontroll: 0 km kostar 55 kr, och 1 km kostar \(55+14=69\) kr.')),
    ], r'\(55+14x\)')


def u_1_257(g):
    har(g, r'En mängd minskas först med 12 och därefter multipliceras resultatet med 5.')
    return enkel([
        li('Först minskas mängden med 12', mt(r'x-12')),
        li('Hela resultatet multipliceras med 5: sätt parentes', mt(r'5(x-12)'),
           p(r'Utan parentes, \(5x-12\), multipliceras bara \(x\) med 5.')),
    ], r'\(5(x-12)\)')


def u_1_401(g):
    har(g, r'Taxibolag A tar 55 kr i startavgift och 18 kr per kilometer.')
    return enkel([
        li('Priset hos A för 16 km', mt(r'55+18\cdot16=55+288=343\,\text{kr}')),
        li('Priset hos B för 16 km', mt(r'85+15\cdot16=85+240=325\,\text{kr}')),
        li('Skillnaden', mt(r'343-325=18\,\text{kr}')),
    ], '18 kr')


def u_1_1108(g):
    har(g, r'Tre heltal följer direkt efter varandra. Det minsta talet är \(n\).')
    return enkel([
        li(r'Skriv talen med \(n\)', mt(r'n,\quad n+1,\quad n+2')),
        li('Summan av talen', mt(r'n+(n+1)+(n+2)=3n+3')),
        li('Medelvärdet är summan delad med 3', mt(r'\frac{3n+3}{3}=n+1'),
           p('Medelvärdet är alltid det mittersta talet.')),
    ], r'\(n+1\)')


def u_1_1110(g):
    har(g, r'Med tändstickor bygger man en rad av \(n\) kvadrater bredvid varandra.')
    return enkel([
        li(r'Vågräta stickor: tre linjer med \(n\) stickor var', p('Linjerna är överst, i mitten och nederst.'),
           mt(r'3n')),
        li(r'Lodräta stickor: \(n+1\) linjer med 2 stickor var', mt(r'2(n+1)=2n+2')),
        li('Lägg ihop', mt(r'3n+2n+2=5n+2')),
        li(r'Kontroll med \(n=1\)', p(r'Två kvadrater ovanpå varandra kräver 7 stickor, och \(5\cdot1+2=7\).')),
    ], r'\(5n+2\)')


def u_1_1120(g):
    har(g, r'Det gäller att \(a+b=7\) och \(ab=10\).')
    return enkel([
        li(r'Båda termerna innehåller \(ab\): bryt ut det', mt(r'a^2b+ab^2=ab(a+b)')),
        li(r'Sätt in \(ab=10\) och \(a+b=7\)', mt(r'10\cdot7=70')),
        li(r'Kontroll med \(a=2\) och \(b=5\)', p(r'De uppfyller villkoren, och \(4\cdot5+2\cdot25=20+50=70\).')),
    ], '70')


def u_1_1121(g):
    har(g, r'En barnbiljett är 40 % billigare.')
    return enkel([
        li('40 % billigare: man betalar 60 % av priset', mt(r'0{,}6x\,\text{kr}')),
        li('Två vuxenbiljetter och tre barnbiljetter', mt(r'2x+3\cdot0{,}6x=2x+1{,}8x=3{,}8x')),
    ], r'\(3{,}8x\) kr')


# Delkort med samma ledtråd får egna.

def u_1_1661(g):
    har(g, r'Beräkna värdet av \(20-2x\) då \(x=7\).')
    return lt_delar(g, b=r'Räkna ut \(2\cdot7\) först och dra sedan bort det från 20.',
                    c=r'Sätt in \(x=-2\) med parentes. Vad blir \(4\cdot(-2)\)?')


def u_1_1662(g):
    har(g, r'Beräkna värdet av \(6a-a\) då \(a=3\).')
    return lt_delar(g, a=r'\(6a\) är \(6\cdot3\). Dra sedan bort \(a\), alltså 3.',
                    b=r'Vad blir \(3\cdot(-4)\)? Tänk på att du sedan drar bort ett negativt tal.')


def u_1_1664(g):
    har(g, r'Beräkna värdet av \(4a-b\) då \(a=3\) och \(b=-6\).')
    return lt_delar(g, b=r'Sätt in \(b=-6\) med parentes. Vad blir \(12-(-6)\)?',
                    c=r'Termen \(ab\) är \((-3)\cdot4\). Räkna den och \(2b\) var för sig.')


# Rader med \qquad delas, så att de får plats på mobilen.
RAD = r'\]</div><div class="facit-matte">\['


def u_1_907(g):
    har(g, r'Vilket påstående om x² och 2x stämmer när x = 3?')
    return ers(g, _=[(r'=9,\qquad2x', '=9' + RAD + '2x')])


def u_1_1845(g):
    har(g, r'Vilket eller vilka av uttrycken ger alltid ett udda tal?')
    return ers(g, _=[(r'3\qquad n=2', '3' + RAD + 'n=2')])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
