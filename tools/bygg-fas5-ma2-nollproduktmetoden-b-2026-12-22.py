r"""Kvalitetslyft fas 5, Ma2c: nollproduktmetoden, andra delen 2.1139–2.1148, 2.1235–2.1236 och 2.1326–2.1335 (22 uppgifter, 2026-12-22).

Facit hade aligned-block med ⇒ (2.1235, 2.1236, 2.1326, 2.1328, 2.1330–2.1332, 2.1334, 2.1335), \quad-rader och
allmänna rubriker (”Nollproduktmetoden” utan regel, ”Lös varje enkel ekvation”, ”Tolka lösningarna”, ett ensamt
”Kontroll”). Nollproduktmetoden ger nu en rad per faktor (”\(x+7=0\) ger \(x=-7\).”), och det förkastade värdet i
2.1145 och tiden \(t=0\) i 2.1144 och 2.1332 förklaras i en mening. Svarsraderna säger ”eller” om lösningar.
Figuren i facit till 2.1236 står kvar. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-nollproduktmetoden-b-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'nollproduktmetoden'
NOLL = 'Nollproduktmetoden: produkten är noll bara om någon faktor är noll'
PQ = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def noll(*par, v='x'):
    return [p(r'\(' + f + r'=0\) ger \(' + v + '=' + w + r'\).') for f, w in par]


def u_2_1139(g):
    return en(
        [li(r'Samla allt i vänsterledet: subtrahera \(7x\)', mt(r'x^2-x=0'),
            p(r'Dela inte med \(x\), för då försvinner lösningen \(x=0\).')),
         li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x(x-1)=0')),
         li(NOLL, *noll(('x', '0'), ('x-1', '1'))),
         li(r'Kontroll med \(x=1\)', mt(r'1^2+6\cdot1=7'), mt(r'7\cdot1=7'))],
        r'\(x=0\) eller \(x=1\)')


def u_2_1140(g):
    return en(
        [li(NOLL, p('Vänsterledet är redan en produkt av två faktorer.')),
         li(r'Faktorn \(3x-6=0\)', *rader(r'3x=6', r'x=2')),
         li(r'Faktorn \(x+2=0\)', mt(r'x=-2')),
         li(r'Kontroll med \(x=2\)', mt(r'(3\cdot2-6)(2+2)=0\cdot4=0'))],
        r'\(x=2\) eller \(x=-2\)')


def u_2_1141(g):
    return en(
        [li(r'Samla allt i vänsterledet: subtrahera \(7x^2\)', mt(r'x^3-7x^2=0'),
            p(r'Dela inte med \(x^2\), för då försvinner lösningen \(x=0\).')),
         li(r'Bryt ut \(x^2\), som finns i båda termerna', mt(r'x^2(x-7)=0')),
         li(NOLL, p(r'\(x^2=0\) ger \(x=0\).'), p(r'\(x-7=0\) ger \(x=7\).')),
         li(r'Kontroll med \(x=7\)', mt(r'7^3=343'), mt(r'7\cdot7^2=343'))],
        r'\(x=0\) eller \(x=7\)')


def u_2_1142(g):
    return en(
        [li(r'Samla allt i vänsterledet utan att utveckla', mt(r'(x-2)(x+3)'), mt(r'-(x-2)(2x-1)=0')),
         li(r'Bryt ut den gemensamma faktorn \(x-2\)', mt(r'(x-2)\big((x+3)-(2x-1)\big)=0')),
         li(r'Förenkla den andra faktorn: \(x+3-2x+1=4-x\)', mt(r'(x-2)(4-x)=0')),
         li(NOLL, *noll(('x-2', '2'), ('4-x', '4')),
            p(r'Den som delar med \(x-2\) tappar lösningen \(x=2\).'))],
        r'\(x=2\) eller \(x=4\)')


def u_2_1143(g):
    return en(
        [li(NOLL + ', här tre faktorer', *noll(('x', '0'), ('x-3', '3'))),
         li(r'Den tredje faktorn: \(2x+1=0\)', *rader(r'2x=-1', r'x=-\frac12')),
         li(r'Kontroll med \(x=-\frac12\)', p(r'Faktorn \(2x+1\) blir \(2\cdot\left(-\frac12\right)+1=0\).'))],
        r'\(x=0\), \(x=3\) eller \(x=-\frac12\)')


def u_2_1144(g):
    return en(
        [li(r'Bollen är på marken när \(h(t)=0\)', mt(r'20t-5t^2=0')),
         li(r'Bryt ut \(5t\), som finns i båda termerna', mt(r'5t(4-t)=0')),
         li(NOLL, *noll(('5t', '0'), ('4-t', '4'), v='t')),
         li(r'\(t=0\) är när bollen sparkas iväg', p(r'Bollen är tillbaka på marken när \(t=4\).'))],
        'Efter 4 s')


def u_2_1145(g):
    return en(
        [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', mt(r'2x(x-3)=4x')),
         li(r'Samla allt i vänsterledet och bryt ut \(2x\)', mt(r'2x(x-3)-4x=0'), mt(r'2x\big((x-3)-2\big)=0'),
            mt(r'2x(x-5)=0')),
         li(NOLL, *noll(('2x', '0'), ('x-5', '5'))),
         li(r'Villkoret \(x\gt3\) utesluter \(x=0\)', p(r'Kontroll med \(x=5\): \(10\cdot2=20\) och \(4\cdot5=20\).'))],
        r'\(x=5\)')


def u_2_1146(g):
    return en(
        [li(r'Lös båda ekvationerna med nollproduktmetoden',
            p(r'\(x(x-a)=0\) har lösningarna \(x=0\) och \(x=a\).'),
            p(r'\((x-4)(x+1)=0\) har lösningarna \(x=4\) och \(x=-1\).')),
         li(r'Den gemensamma lösningen är inte 0, så den måste vara \(x=a\)',
            p(r'\(a\) måste då vara en lösning till den andra ekvationen, 4 eller \(-1\).'), mt(r'a=4'), mt(r'a=-1'))],
        r'\(a=4\) eller \(a=-1\)')


def u_2_1147(g):
    return en(
        [li(NOLL, mt(r'x^2-4=0'), mt(r'x^2-9=0')),
         li(r'Kvadratrotsmetoden: \(x^2=a\) ger \(x=\pm\sqrt{a}\)', mt(r'x^2=4\ \text{ ger }\ x=\pm2'),
            mt(r'x^2=9\ \text{ ger }\ x=\pm3')),
         li(r'Kontroll med \(x=-3\)', mt(r'(9-4)(9-9)=5\cdot0=0'))],
        r'\(x=\pm2\) eller \(x=\pm3\)')


def u_2_1148(g):
    return en(
        [li(r'Nollproduktmetoden: \(uv=0\) ger \(u=0\) eller \(v=0\)',
            p('Det fungerar bara för noll: en produkt är noll om och endast om minst en faktor är noll.')),
         li('En produkt som är 5 följer inte samma regel',
            p(r'Till exempel är \(2\cdot2{,}5=5\), fast ingen faktor är 5.')),
         li(r'Saras \(x-3=5\) ger \(x=8\), som inte är en lösning', mt(r'(8+1)(8-3)=9\cdot5=45'),
            p(r'Vänsterledet blir 45, inte 5.'))],
        'Nollproduktmetoden kräver att produkten är 0.')


def u_2_1235(g):
    return en(
        [li(NOLL, p(r'För \(x=-2\) är första faktorn \(-2-3=-5\), som inte är noll. Då måste andra faktorn vara noll.')),
         li(r'Sätt in \(x=-2\) i \(x^2+px+8\)', mt(r'(-2)^2+p\cdot(-2)+8=0'), mt(r'12-2p=0'), mt(r'p=6')),
         li(r'Lös \(x^2+6x+8=0\) med pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
            mt(r'x=-3\pm\sqrt{9-8}'), mt(r'x=-3\pm1'), mt(r'x_1=-2'), mt(r'x_2=-4')),
         li(r'Första faktorn: \(x-3=0\) ger \(x=3\)', p('Ekvationen har tre lösningar.'))],
        r'\(x=3\), \(x=-2\) eller \(x=-4\)')


def u_2_1236(g):
    m = re.search(r'<span class="fig"><svg.*?</svg></span>', g['s'], re.S)
    fig = [m.group(0)] if m else []
    return en(
        [li(r'Kalla lösningarna \(a\) och \(3a\): nollproduktmetoden baklänges',
            p('En andragradsekvation med lösningarna \\(a\\) och \\(3a\\) kan skrivas som en produkt:'), mt(r'(x-a)(x-3a)=0')),
         li('Multiplicera ihop parenteserna', mt(r'x^2-3ax-ax+3a^2'), mt(r'=x^2-4ax+3a^2')),
         li(r'Jämför med \(x^2-8x+q\): \(x\)-termerna ska vara lika', *rader(r'-4a=-8', r'a=2')),
         li(r'Konstanttermerna ger \(q=3a^2\)', mt(r'q=3\cdot2^2=12')),
         li(r'Kontroll med pq-formeln på \(x^2-8x+12=0\)', mt(r'x=4\pm\sqrt{16-12}=4\pm2'),
            p(r'Lösningarna är 2 och 6, och 6 är tre gånger så stort som 2.'), *fig)],
        r'\(q=12\)')


def u_2_1326(g):
    return en(
        [li(r'Roten \(x=r\) hör till faktorn \(x-r\)',
            p(r'\(x=3\) ger faktorn \(x-3\), och \(x=-4\) ger faktorn \(x-(-4)=x+4\).')),
         li(r'Kontroll med \((x-3)(x+4)=0\)', mt(r'(3-3)(3+4)=0\cdot7=0'), mt(r'(-4-3)(-4+4)=-7\cdot0=0'))],
        r'\((x-3)(x+4)=0\)')


def u_2_1327(g):
    return en(
        [li(r'Ett nollställe är ett \(x\) där \(f(x)=0\)', p(r'I tabellen är \(f(-1)=0\) och \(f(2)=0\).')),
         li('En andragradsfunktion har högst två nollställen',
            p(r'Därför finns inga fler. Funktionen kan skrivas \(f(x)=(x+1)(x-2)\), och nollproduktmetoden ger samma två tal.'))],
        r'\(x=-1\) eller \(x=2\).')


def u_2_1328(g):
    return en(
        [li(r'Faktorn \(-2\) kan aldrig bli 0', p('Bara parenteserna kan göra produkten lika med 0.')),
         li(NOLL, *noll(('x+7', '-7'), ('x-1', '1'))),
         li(r'Kontroll med \(x=1\)', mt(r'-2\cdot8\cdot0=0'))],
        r'\(x=-7\) eller \(x=1\).')


def u_2_1329(g):
    return en(
        [li(r'Skriv kvadraten som en produkt: \((x+3)^2=(x+3)(x+3)\)', p('Båda faktorerna är likadana.')),
         li(NOLL, *noll(('x+3', '-3')), p('Båda faktorerna ger samma lösning, så ekvationen har bara en lösning.')),
         li(r'Kontroll med \(x=-3\)', mt(r'(-3+3)^2=0^2=0'))],
        r'\(x=-3\) (ekvationen har bara en lösning).')


def u_2_1330(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x(7+x)=0')),
         li(NOLL, *noll(('x', '0'), ('7+x', '-7'))),
         li(r'Kontroll med \(x=-7\)', mt(r'7\cdot(-7)+(-7)^2=-49+49=0'))],
        r'\(x=0\) eller \(x=-7\).')


def u_2_1331(g):
    return en(
        [li(r'Kalla talet \(x\): \(x^2=8x\)', p(r'Dela inte med \(x\), för då försvinner lösningen \(x=0\).')),
         li(r'Samla allt i vänsterledet och bryt ut \(x\)', mt(r'x^2-8x=0'), mt(r'x(x-8)=0')),
         li(NOLL, *noll(('x', '0'), ('x-8', '8'))),
         li('Kontroll av båda talen', p(r'\(8^2=64\) och \(8\cdot8=64\).'), p(r'\(0^2=0\) och \(8\cdot0=0\).'))],
        'Talet är 0 eller 8.')


def u_2_1332(g):
    return en(
        [li(r'Stenen är på marken när \(h(t)=0\)', mt(r'5t(3-t)=0')),
         li(NOLL, *noll(('5t', '0'), ('3-t', '3'), v='t')),
         li(r'\(t=0\) är när stenen kastas', p(r'Stenen slår i marken när \(t=3\).'))],
        'Efter 3 s.')


def u_2_1333(g):
    return en(
        [li(NOLL, *noll(('x-4', '4'), ('x+9', '-9'))),
         li(r'Kontroll med \(x=4\)', mt(r'(4-4)(4+9)=0\cdot13=0'),
            p(r'Den andra lösningen, \(x=-9\), finns inte bland alternativen.'))],
        r'\(x=4\)')


def u_2_1334(g):
    return en(
        [li(r'Nollställena är lösningarna till \(f(x)=0\)', mt(r'(x-1{,}5)(x+2{,}5)=0')),
         li(NOLL, *noll(('x-1{,}5', '1{,}5'), ('x+2{,}5', '-2{,}5')))],
        r'\(x=1{,}5\) eller \(x=-2{,}5\).')


def u_2_1335(g):
    return en(
        [li(r'Nollställena är lösningarna till \(p(x)=0\)', mt(r'(x-5)(x+1)(x+3)=0')),
         li(NOLL + ', här tre faktorer', *noll(('x-5', '5'), ('x+1', '-1'), ('x+3', '-3'))),
         li(r'Kontroll med \(x=-3\)', mt(r'(-8)\cdot(-2)\cdot0=0'))],
        r'\(x=5\), \(x=-1\) eller \(x=-3\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
