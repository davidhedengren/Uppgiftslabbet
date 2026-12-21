r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `multiplicera_uttryck` (2026-12-21).

Del 1:
- Ett fyrtiotal facit utan rubriker eller utan steg får steglistor: multiplicera in, samla termer, jämför koefficienter
  (”x-termerna måste vara lika: \(2k-3=7\)”) och kontroll. Raden ”Kontrollera ditt resonemang: …” i 1.155 och 1.460
  är borta; den hör hemma i en bedömningsmall, inte i ett facit.
- 1.1038–1.1043 hade samma två meningar som facit, även när det inte fanns något minustecken framför parentesen. De får
  facit med uttryckets egna produkter och egna ledtrådar.
- Delade ledtrådar mellan 1.02 och 1.17 och mellan 1.20 och 1.20b byts mot egna.

Del 2:
- Mallrubrikerna ”Multiplicera in faktorn i varje term i parentesen”, ”Multiplicera varje term i den första parentesen
  med varje term i den andra”, ”Samla variabeltermerna för sig och konstanterna för sig” och ”Skriv kvadraten som en
  produkt” byts mot rubriker med uppgiftens egen faktor och egna termer.
- Delkorten 1.1653–1.1660, 1.1748, 1.1788 och 1.1795–1.1796 som delade ledtråd får egna.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-multiplicera-uttryck-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, lt_delar, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'multiplicera_uttryck'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


# Multiplicera in i en eller flera parenteser.

def u_1_02(g):
    har(g, r'Förenkla \(4(x-3)-2(x+5)\).')
    return delf(g, (
        [li('Multiplicera in 3 och 2 i sina parenteser', mt(r'3(x+2)+2(x-1)'), mt(r'=3x+6+2x-2')),
         li('Samla x-termerna och talen', mt(r'3x+2x+6-2=5x+4'))],
        r'\(5x+4\)', 'Multiplicera varje faktor med båda termerna i sin parentes.'), (
        [li(r'Multiplicera in 4 och \(-2\): \((-2)\cdot5=-10\)', mt(r'4(x-3)-2(x+5)'), mt(r'=4x-12-2x-10')),
         li(r'Samla: \(4x-2x=2x\) och \(-12-10=-22\)', mt(r'4x-2x-12-10=2x-22'))],
        r'\(2x-22\)'), (
        [li(r'Multiplicera in 5 och 3: \(3\cdot(-x)=-3x\)', mt(r'5(2x+1)+3(1-x)'), mt(r'=10x+5+3-3x')),
         li(r'Samla: \(10x-3x=7x\) och \(5+3=8\)', mt(r'10x-3x+5+3=7x+8'))],
        r'\(7x+8\)'))




def u_1_84(g):
    har(g, r'Förenkla \(-(5a-2)\).')
    return delf(g, (
        [li(r'Multiplicera \(-3\) med båda termerna', mt(r'-3\cdot2a+(-3)\cdot5=-6a-15'))], r'\(-6a-15\)'), (
        [li(r'Multiplicera \(-2\) med båda termerna: minus gånger minus blir plus', mt(r'-2\cdot4a+(-2)\cdot(-3)=-8a+6'))],
        r'\(-8a+6\)'), (
        [li(r'Ett ensamt minus framför parentesen är faktorn \(-1\)', mt(r'-1\cdot5a+(-1)\cdot(-2)=-5a+2'))],
        r'\(-5a+2\)'))


def u_1_156(g):
    har(g, r'Förenkla \(5a\cdot2b\).')
    return delf(g, (
        [li('Multiplicera talen för sig', mt(r'3x\cdot4=(3\cdot4)x=12x'))], r'\(12x\)'), (
        [li('Multiplicera talen för sig och bokstäverna för sig', mt(r'5a\cdot2b=(5\cdot2)\cdot ab=10ab'))],
        r'\(10ab\)'), (
        [li(r'Talen för sig och \(x\cdot x=x^2\)', mt(r'-2x\cdot6x=(-2\cdot6)\cdot x\cdot x=-12x^2'))],
        r'\(-12x^2\)'))


def u_1_963(g):
    har(g, r'En penna kostar \(x\) kr.')
    return enkel([
        li('Fyra pennor kostar fyra gånger så mycket som en', mt(r'4\cdot x=4x'),
           p('Multiplikationstecknet mellan ett tal och en bokstav kan utelämnas.')),
    ], r'\(4x\) kr.')


def _in(uttryck, rubrik, rader, svar, lt):
    return enkel([li(rubrik, *[mt(r) for r in rader])], svar, lt)


def u_1_1038(g):
    har(g, r'Multiplicera in och förenkla \(4(x+3)\).')
    return enkel([li(r'Multiplicera 4 med både \(x\) och 3', mt(r'4\cdot x+4\cdot3=4x+12'))], r'\(4x+12\)',
                 r'Fyra gånger \(x+3\) är fyra \(x\) och fyra treor.')


def u_1_1039(g):
    har(g, r'Multiplicera in och förenkla \(-2(3x-5)\).')
    return enkel([li(r'Multiplicera \(-2\) med båda termerna: minus gånger minus blir plus',
                     mt(r'-2\cdot3x+(-2)\cdot(-5)=-6x+10'))], r'\(-6x+10\)',
                 r'Vad blir \((-2)\cdot(-5)\)?')


def u_1_1040(g):
    har(g, r'Multiplicera in och förenkla \(x(x+5)\).')
    return enkel([li(r'Multiplicera \(x\) med båda termerna: \(x\cdot x=x^2\)', mt(r'x\cdot x+x\cdot5=x^2+5x'))],
                 r'\(x^2+5x\)', r'Vad blir \(x\) gånger \(x\)?')


def u_1_1041(g):
    har(g, r'Multiplicera in och förenkla \(7-(2x-4)\).')
    return enkel([
        li('Minustecknet framför parentesen byter tecken på båda termerna', mt(r'7-(2x-4)=7-2x+4')),
        li('Samla talen', mt(r'-2x+7+4=-2x+11')),
    ], r'\(-2x+11\)', r'Minustecknet framför parentesen gör \(-4\) till \(+4\).')


def u_1_1042(g):
    har(g, r'Multiplicera in och förenkla \(3(x+2)+2(x-4)\).')
    return enkel([
        li('Multiplicera in 3 och 2 i sina parenteser', mt(r'3x+6+2x-8')),
        li('Samla x-termerna och talen', mt(r'3x+2x+6-8=5x-2')),
    ], r'\(5x-2\)', 'Ta bort en parentes i taget. Samla sedan x-termerna för sig och talen för sig.')


def u_1_1043(g):
    har(g, r'Multiplicera in och förenkla \(5(2a-1)\).')
    return enkel([li(r'Multiplicera 5 med både \(2a\) och \(-1\)', mt(r'5\cdot2a+5\cdot(-1)=10a-5'))], r'\(10a-5\)',
                 r'Femman multiplicerar både \(2a\) och \(-1\).')


# Rätta och förklara fel.

def u_1_19(g):
    har(g, r'Jamal skriver 4(x + 3) = 4x + 3.')
    return enkel([
        li(r'\(4(x+3)\) är fyra hela summor', mt(r'(x+3)+(x+3)+(x+3)+(x+3)')),
        li('Både x och 3 ska multipliceras med 4', mt(r'4\cdot x+4\cdot3=4x+12'), p('Jamal har bara multiplicerat x.')),
    ], 'Båda termerna ska multipliceras med 4, vilket ger 4x + 12.')


def u_1_82(g):
    har(g, r'Vilket påstående om \(5x-3(x-2)\) stämmer för alla x?')
    return enkel([
        li(r'Multiplicera in \(-3\): \((-3)\cdot(-2)=6\)', mt(r'5x-3(x-2)=5x-3x+6')),
        li('Samla x-termerna', mt(r'2x+6'), p(r'Uttrycket är alltid 6 större än \(2x\).')),
    ], 'Det är 6 större än 2x.')


def u_1_86(g):
    har(g, r'Två elever förenklar \(-3(x-2)-(x+4)\).')
    return enkel([
        li(r'Multiplicera in \(-3\) och ta bort parentesen efter minustecknet', mt(r'-3x+6-x-4')),
        li('Samla termerna', mt(r'-4x+2'), p(r'Svaret \(-4x+2\) är rätt.')),
        li('Teckenfelet i det andra svaret', p(r'Med \(-(x+4)=-x+4\) blir det \(-3x+6-x+4=-4x+10\). Minustecknet ska '
                                               r'byta tecken på både \(x\) och 4.')),
    ], r'\(-4x+2\) är rätt. \(-4x+10\) får man om minustecknet bara byter tecken på \(x\).')


def u_1_148(g):
    har(g, r'Nora skriver −2(x − 6) = −2x − 12.')
    return enkel([
        li(r'Multiplicera \(-2\) med båda termerna', mt(r'-2\cdot x+(-2)\cdot(-6)')),
        li('Minus gånger minus blir plus', mt(r'-2x+12'), p(r'Nora har fel tecken på konstanten.')),
    ], 'Nora har fel; −2 multiplicerat med −6 är +12.')


def u_1_966(g):
    har(g, r'Sam faktoriserar −3x + 6 som −3(x + 2).')
    return enkel([
        li('Kontrollera en faktorisering genom att multiplicera in', mt(r'-3(x+2)=-3x-6')),
        li('Jämför med det ursprungliga uttrycket', p(r'Konstanten blir \(-6\), inte \(+6\). Rätt faktorisering är '
                                                      r'\(-3(x-2)\).')),
    ], r'\(-3(x+2)=-3x-6\)')


def u_1_196(g):
    har(g, r'Lova utvecklar k(2x − 1) till 10x − 1.')
    return enkel([
        li(r'Multiplicera in \(k\)', mt(r'k(2x-1)=2kx-k')),
        li('x-termerna och konstanterna måste vara lika var för sig', mt(r'2k=10\ \Rightarrow\ k=5'),
           mt(r'-k=-1\ \Rightarrow\ k=1')),
        li('Villkoren motsäger varandra', p(r'Inget tal \(k\) kan vara både 5 och 1.')),
    ], r'Nej. x-termen kräver \(k=5\) men konstanten \(k=1\), så inget \(k\) fungerar för alla \(x\).')


# Bestäm en konstant så att uttrycken är lika för alla x.

def u_1_22(g):
    har(g, r'Bestäm \(k\) så att \(2(kx-3)-3(x+4)=7x-18\)')
    return enkel([
        li('Multiplicera in och samla', mt(r'2kx-6-3x-12=(2k-3)x-18')),
        li(r'Konstanten är redan \(-18\). x-termerna måste vara lika', mt(r'2k-3=7'), mt(r'k=5')),
    ], r'\(k=5\)')


def u_1_23(g):
    har(g, r'Bestäm k så att \(6(2a-3)-ka\) har samma värde för alla a.')
    return enkel([
        li('Multiplicera in 6 och samla a-termerna', mt(r'12a-18-ka=(12-k)a-18')),
        li('a-termen måste försvinna', mt(r'12-k=0\ \Rightarrow\ k=12')),
        li('Det som blir kvar är konstanten', mt(r'-18')),
    ], r'\(k=12\), och uttrycket har värdet \(-18\).')


def u_1_81(g):
    har(g, r'Bestäm k så att \(4(x-2)-k(2-x)\) är lika med 7x − 14 för alla x.')
    return enkel([
        li(r'Multiplicera in 4 och \(-k\)', mt(r'4x-8-2k+kx=(4+k)x-8-2k')),
        li('x-termerna måste vara lika', mt(r'4+k=7\ \Rightarrow\ k=3')),
        li('Kontrollera konstanten', mt(r'-8-2\cdot3=-14')),
    ], r'\(k=3\)')


def u_1_83(g):
    har(g, r'\(a(2x-3)+b(x+1)\) och \(7x-8\)')
    return enkel([
        li(r'Multiplicera in \(a\) och \(b\)', mt(r'2ax-3a+bx+b=(2a+b)x-3a+b')),
        li('x-termerna och konstanterna ger två villkor', mt(r'2a+b=7'), mt(r'-3a+b=-8')),
        li(r'Dra den andra ekvationen från den första', mt(r'5a=15\ \Rightarrow\ a=3'), mt(r'b=7-2\cdot3=1')),
        li('Kontroll', mt(r'3(2x-3)+(x+1)=7x-8')),
    ], r'\(a=3\) och \(b=1\)')


def u_1_85(g):
    har(g, r'Skriv ett förenklat uttryck i parentesen')
    return enkel([
        li('Multiplicera in 5 i vänsterledet', mt(r'5(3x-8)=15x-40')),
        li('Varje term i parentesen ska bli hälften så stor', mt(r'\frac{15x}{2}=7{,}5x'), mt(r'\frac{-40}{2}=-20')),
        li('Kontroll', mt(r'2(7{,}5x-20)=15x-40')),
    ], r'\(7{,}5x-20\)')


def u_1_147(g):
    har(g, r'Uttrycket \(F(x)=p(3x-2)-q(x+4)\) ska ha samma värde för alla \(x\)')
    return enkel([
        li(r'Multiplicera in \(p\) och \(-q\)', mt(r'F(x)=3px-2p-qx-4q=(3p-q)x-2p-4q')),
        li('x-termen måste försvinna', mt(r'3p-q=0\ \Rightarrow\ q=3p')),
        li(r'Konstanten ska vara 14: sätt in \(q=3p\)', mt(r'-2p-4\cdot3p=14'), mt(r'-14p=14\ \Rightarrow\ p=-1'),
           mt(r'q=3\cdot(-1)=-3')),
        li('Kontroll', mt(r'-(3x-2)+3(x+4)=-3x+2+3x+12=14')),
    ], r'\(p=-1\) och \(q=-3\)')


def u_1_203(g):
    har(g, r'Bestäm k så att \(4(3x-2)+kx\) blir lika med 9x − 8 för alla x.')
    return enkel([
        li('Multiplicera in 4 och samla x-termerna', mt(r'12x-8+kx=(12+k)x-8')),
        li(r'Konstanten är redan \(-8\). x-termerna måste vara lika', mt(r'12+k=9\ \Rightarrow\ k=-3')),
    ], r'\(k=-3\)')


def u_1_451(g):
    har(g, r'Vilket tal ska stå i rutan')
    return enkel([
        li('Konstanten kommer från 6 gånger talet i rutan', mt(r'6\cdot\square=30\ \Rightarrow\ \square=5')),
        li('Kontroll', mt(r'6(2x-5)=12x-30')),
    ], '5')


def u_1_418(g):
    har(g, r'Utveckling av (x + 4)(x − 7) ger x² + kx − 28.')
    return enkel([
        li(r'x-termerna kommer från \(x\cdot(-7)\) och \(4\cdot x\)', mt(r'-7x+4x=-3x')),
        li(r'Koefficienten för \(x\) är \(k\)', mt(r'k=-3'),
           p(r'De övriga produkterna, \(x\cdot x=x^2\) och \(4\cdot(-7)=-28\), stämmer med uttrycket.')),
    ], r'\(k=-3\)')


def u_1_458(g):
    har(g, r'Arean är x² + 8x + 15 för alla x')
    return enkel([
        li('Multiplicera parenteserna', mt(r'(x+a)(x+b)=x^2+(a+b)x+ab')),
        li(r'Jämför med \(x^2+8x+15\)', mt(r'a+b=8'), mt(r'ab=15')),
        li('Pröva positiva faktorpar till 15', p('1 och 15 har summan 16. 3 och 5 har summan 8.')),
    ], r'\(a=3\) och \(b=5\)')


# Areor och omkretsar med parenteser.

def u_1_16(g):
    har(g, r'För vilket positivt \(x\) är den andra rektangelns area exakt 8 cm² större än den första?')
    return enkel([
        li('Areorna', mt(r'A_1=3(x+4)=3x+12'), mt(r'A_2=5x')),
        li('Den andra arean ska vara 8 cm² större', mt(r'5x-(3x+12)=8'), mt(r'2x-12=8\ \Rightarrow\ x=10')),
        li(r'Areorna när \(x=10\)', mt(r'A_1=3\cdot14=42\,\text{cm}^2'), mt(r'A_2=5\cdot10=50\,\text{cm}^2'),
           p('Skillnaden är 8 cm².')),
    ], r'\(x=10\). Areorna är 42 cm² och 50 cm².')


def u_1_18(g):
    har(g, r'Ur ett hörn klipps en rektangel med sidorna x + 3 cm och x cm.')
    return enkel([
        li('Hela rektangeln minus urklippet', mt(r'(x+5)(x+2)-x(x+3)')),
        li('Multiplicera ut båda produkterna', mt(r'(x+5)(x+2)=x^2+7x+10'), mt(r'x(x+3)=x^2+3x')),
        li(r'Dra bort: \(x^2\) tar ut varandra', mt(r'x^2+7x+10-x^2-3x=4x+10')),
    ], r'\(4x+10\) cm²')


def u_1_21(g):
    har(g, r'Majken skriver att arean är 4x + 5 cm².')
    return enkel([
        li('Rätt area: 4 gånger hela längden', mt(r'4(x+5)=4x+20\,\text{cm}^2')),
        li('Skillnaden mot Majkens area', mt(r'(4x+20)-(4x+5)=15\,\text{cm}^2'),
           p(r'Majken har bara multiplicerat \(x\) med 4, inte 5.')),
    ], '15 cm²')


def u_1_79(g):
    har(g, r'Båda sidlängderna ökas med 2 cm.')
    return enkel([
        li('Nya sidlängder', mt(r'(3x-2)+2=3x'), mt(r'(x+4)+2=x+6')),
        li('Ny och gammal area', mt(r'3x(x+6)=3x^2+18x'), mt(r'(3x-2)(x+4)=3x^2+12x-2x-8=3x^2+10x-8')),
        li('Ökningen är skillnaden', mt(r'3x^2+18x-(3x^2+10x-8)'), mt(r'=8x+8')),
    ], r'\(8x+8\) cm²')


def u_1_80(g):
    har(g, r'Bestäm det minsta x som gör den andra rektangelns area mer än 8 cm² större än den första.')
    return enkel([
        li('Areaskillnaden', mt(r'5x-3(x+4)=5x-3x-12=2x-12')),
        li('Skillnaden ska vara mer än 8', mt(r'2x-12\gt8'), mt(r'x\gt10')),
        li('Minsta heltal som är större än 10', p(r'\(x=10\) ger exakt 8 cm², vilket inte räcker. \(x=11\) ger 10 cm².')),
    ], '11')


def u_1_149(g):
    har(g, r'Rektangel A har sidorna x + 2 cm och x + 5 cm.')
    return enkel([
        li('Areorna', mt(r'A=(x+2)(x+5)=x^2+7x+10'), mt(r'B=(x+1)(x+6)=x^2+7x+6')),
        li('Skillnaden', mt(r'(x^2+7x+10)-(x^2+7x+6)=4'),
           p(r'\(x^2\) och \(7x\) finns i båda areorna och tar ut varandra, så skillnaden beror inte på \(x\).')),
    ], 'A har alltid 4 cm² större area än B.')


def u_1_150(g):
    har(g, r'Längden ökas från x cm till x + 5 cm')
    return enkel([
        li('Ny area minus gammal area', mt(r'3(x+5)-3x=3x+15-3x=15\,\text{cm}^2')),
        li('Tolkning', p('Den tillagda delen är en remsa som är 3 cm bred och 5 cm lång.')),
    ], '15 cm²')


def u_1_154(g):
    har(g, r'Isak skriver att omkretsen är 4x + 2 cm.')
    return enkel([
        li('Verklig omkrets', mt(r'4(x+2)=4x+8')),
        li('Isaks omkrets är hälften: dubbla den', mt(r'2(4x+2)=4x+8'), mt(r'8x+4=4x+8'), mt(r'4x=4\ \Rightarrow\ x=1')),
        li('Kontroll', p('Den verkliga omkretsen är 12 cm och Isaks 6 cm.')),
    ], r'\(x=1\)')


# Förenkla och jämför uttryck.

def u_1_20(g):
    har(g, r'Låt \(E(a)=2(a+3(a-2))-4(a-1)\)')
    return delf(g, (
        [li('Börja med den innersta parentesen', mt(r'a+3(a-2)=a+3a-6=4a-6')),
         li(r'Multiplicera in 2 och \(-4\)', mt(r'E(a)=2(4a-6)-4(a-1)=8a-12-4a+4')),
         li('Samla termerna', mt(r'E(a)=4a-8'))],
        r'\(E(a)=4a-8\)'), (
        [li(r'Förenkla \(E(a)\) och sätt den lika med \(F(a)\)', mt(r'4a-8=a+10')),
         li('Lös ekvationen', mt(r'3a=18\ \Rightarrow\ a=6'))],
        r'\(a=6\)', r'Förenkla \(E(a)\) först. Sätt sedan \(E(a)\) lika med \(a+10\).'), (
        [li(r'Sätt in \(a=6\) i det enklare uttrycket \(F(a)\)', mt(r'F(6)=6+10=16'))],
        '16'))


def u_1_151(g):
    har(g, r'Låt \(A=3(2x-5)-2(x+4)\)')
    return enkel([
        li(r'Förenkla \(A\)', mt(r'A=6x-15-2x-8=4x-23')),
        li(r'Förenkla den inre parentesen i \(B\) först', mt(r'2x-(3-x)=2x-3+x=3x-3')),
        li(r'Förenkla \(B\)', mt(r'B=5x-5-(3x-3)=5x-5-3x+3=2x-2')),
        li(r'Sätt \(A=B\) och lös', mt(r'4x-23=2x-2'), mt(r'2x=21\ \Rightarrow\ x=10{,}5')),
    ], r'\(A=4x-23\), \(B=2x-2\) och \(x=10{,}5\)')


def u_1_155(g):
    har(g, r'Bestäm alla tal k som gör att \(5(2y+1)-3(y-4)\) är större än ky − 16')
    return enkel([
        li('Förenkla det första uttrycket', mt(r'5(2y+1)-3(y-4)=10y+5-3y+12=7y+17')),
        li('Skillnaden mellan uttrycken ska vara positiv', mt(r'7y+17-(ky-16)=(7-k)y+33')),
        li(r'Alla reella \(y\): \(y\)-termen måste försvinna', p(r'Om \(k=7\) är skillnaden alltid 33. Om \(k\neq7\) ger '
                                                              r'\(y=\frac{-34}{7-k}\) skillnaden \(-1\), så kravet bryts.'),
           mt(r'k=7')),
        li(r'Bara \(y\ge0\): koefficienten får inte vara negativ',
           p(r'Om \(k\le7\) är \((7-k)y\ge0\), så skillnaden är minst 33. Om \(k\gt7\) blir skillnaden negativ när '
             r'\(y\gt\frac{33}{k-7}\).'), mt(r'k\le7')),
    ], r'För alla reella \(y\) fungerar bara \(k=7\). För \(y\ge0\) fungerar alla \(k\le7\).')


def u_1_460(g):
    har(g, r'Låt D = (x + a)² − (x − a)²')
    return enkel([
        li(r'Kvadreringsreglerna: \((x\pm a)^2=x^2\pm2ax+a^2\)', mt(r'D=x^2+2ax+a^2-(x^2-2ax+a^2)')),
        li(r'\(x^2\) och \(a^2\) tar ut varandra', mt(r'D=4ax')),
        li(r'Tecknet på \(D\) är tecknet på produkten \(ax\)',
           p(r'\(D\gt0\) när \(a\) och \(x\) har samma tecken, \(D\lt0\) när de har olika tecken och \(D=0\) när '
             r'\(a=0\) eller \(x=0\).')),
        li(r'Oberoende av \(x\)', p(r'För ett fast \(a\) beror \(4ax\) inte av \(x\) bara när \(a=0\). Då är \(D=0\) '
                                     r'för alla \(x\).')),
    ], r'\(D=4ax\). Positivt vid samma tecken, negativt vid olika tecken, noll när \(a=0\) eller \(x=0\). Oberoende av '
       r'\(x\) bara när \(a=0\).')


# Del 2: mallrubriker byts mot rubriker med uppgiftens egna termer.
MI = 'Multiplicera in faktorn i varje term i parentesen'
MF = 'Multiplicera varje term i den första parentesen med varje term i den andra'
SV = 'Samla variabeltermerna för sig och konstanterna för sig'
SK = 'Skriv kvadraten som en produkt'


def u_1_17(g):
    har(g, r'Förenkla \(-4(x-6)\).')
    return sla_ihop(lt_delar(g, a='Sjuan multiplicerar både x och −4.'), ers(
        g, a=[rub(MI, r'Multiplicera 7 med både \(x\) och \(-4\)')], b=[rub(MI, r'Multiplicera 9 med både \(x\) och 3')],
        c=[rub(MI, r'Multiplicera \(-4\) med båda termerna: minus gånger minus blir plus'),
           (r'=-4x+(-4)\cdot(-6)=-4x+24', r'=-4x+(-4)\cdot(-6)' + RAD + '=-4x+24')]))


RAD = r'\]</div><div class="facit-matte">\['


def u_1_78(g):
    har(g, r'Förenkla \(-5(2-x)\).')
    return ers(g, a=[rub(MI, r'Multiplicera \(-2\) med både \(3x\) och \(-4\)')],
               b=[rub(MI, r'Multiplicera \(-5\) med både 2 och \(-x\)')])


def _en(rubrik):
    return lambda g: ers(g, _=[rub(MI, rubrik)])


u_1_410 = _en(r'Multiplicera 3 med både \(x\) och \(-5\)')
u_1_411 = _en(r'Multiplicera \(-4\) med både \(2x\) och 3')
u_1_412 = _en(r'Multiplicera 5 med både \(3a\) och \(-2\)')
u_1_452 = _en(r'Multiplicera \(-4\) med båda termerna: \((-4)\cdot(-2a)=8a\)')
u_1_453 = _en(r'Multiplicera \(2x\) med båda termerna: \(2x\cdot x=2x^2\)')
u_1_960 = _en(r'Multiplicera 2 med både \(x\) och 3')
u_1_961 = _en(r'Multiplicera 5 med både \(x\) och 1')
u_1_962 = _en(r'Multiplicera 3 med både \(2x\) och 4')
u_1_965 = _en(r'Multiplicera \(-2\) med både \(x\) och 1')
u_1_413 = _en(r'Multiplicera \(-2\) med både \(4y\) och \(-7\)')


def u_1_152(g):
    har(g, r'Förenkla \(3x^2+2x(x+4)\).')
    return ers(g, _=[rub(MI, r'Multiplicera in \(2x\): \(2x\cdot x=2x^2\)'), rub(SV, r'Samla \(x^2\)-termerna: \(3x^2+2x^2\)')])


def _tva(rubrik1, rubrik2):
    return lambda g: ers(g, _=[rub(MF, rubrik1), rub(SV, rubrik2)])


u_1_153 = _tva(r'Multiplicera \(2x\) och 1 med både \(x\) och \(-4\)', r'Samla x-termerna: \(-8x+x=-7x\)')
u_1_408 = _tva(r'Multiplicera \(x\) och 3 med både \(x\) och \(-5\)', r'Samla x-termerna: \(-5x+3x=-2x\)')
u_1_419 = _tva(r'Multiplicera \(2x\) och \(-3\) med både \(x\) och 5', r'Samla x-termerna: \(10x-3x=7x\)')
u_1_969 = _tva(r'Multiplicera \(x\) och 1 med både \(x\) och 2', r'Samla x-termerna: \(2x+x=3x\)')


def _kvadrat(par, rubrik):
    return lambda g: ers(g, _=[rub(SK, rf'\({par}^2\) är \({par}\) gånger sig själv'), rub(MF, rubrik)])


u_1_409 = _kvadrat('(2x-1)', r'Fyra produkter, och de två mittersta är båda \(-2x\)')
u_1_420 = _kvadrat('(3a+2)', r'Fyra produkter, och de två mittersta är båda \(6a\)')
u_1_459 = _kvadrat('(2x-3)', r'Fyra produkter, och de två mittersta är båda \(-6x\)')


def u_1_421(g):
    har(g, r'Bestäm värdet av 49 · 51.')
    return ers(g, _=[rub(MF, r'Multiplicera parenteserna: \(50\) och \(-50\) tar ut varandra')])


def u_1_454(g):
    har(g, r'Förenkla \(x(3x-2)+2(x^2+x)\).')
    return ers(g, _=[rub(MI, r'Multiplicera in \(x\) och 2 i sina parenteser'),
                     rub(SV, r'Samla: \(3x^2+2x^2=5x^2\) och \(-2x+2x=0\)')])


def u_1_455(g):
    har(g, r'Förenkla \(5-2(3x-4)\).')
    return ers(g, _=[rub(MI, r'Multiplicera in \(-2\): \((-2)\cdot(-4)=8\)'), rub(SV, r'Samla talen: \(5+8=13\)')])


def u_1_456(g):
    har(g, r'Förenkla \(-(2x-7)-(3-x)\).')
    return ers(g, _=[rub(SV, r'Samla: \(-2x+x=-x\) och \(7-3=4\)')])


def u_1_457(g):
    har(g, r'Förenkla \(-2(x-3)+x(4-x)\).')
    return ers(g, _=[rub(MI, r'Multiplicera in \(-2\) och \(x\) i sina parenteser'),
                     rub(SV, r'Samla x-termerna: \(-2x+4x=2x\)')])


# Delkort med samma ledtråd får egna.

def u_1_1653(g):
    har(g, r'\(x(x+6)\)')
    return lt_delar(g, d=r'Vad blir \(x\cdot x\)? Och \(x\cdot6\)?')


def u_1_1656(g):
    har(g, r'\(x(4-x)+2x\)')
    return lt_delar(g, c=r'Multiplicera in \(x\) och samla sedan med \(2x\) som står utanför parentesen.')


def u_1_1658(g):
    har(g, r'\((2x+1)(x+3)\)')
    return lt_delar(g, a='Två termer gånger två termer ger fyra produkter. Samla sedan x-termerna.',
                    b=r'Tänk på tecknet när du multiplicerar med \(-1\).',
                    c=r'Båda parenteserna har en negativ term. Vilket tecken får \((-4)\cdot(-2)\)?',
                    d=r'Börja med \(2x\cdot x\). Vilka produkter ger x-termer?')


def u_1_1659(g):
    har(g, r'Multiplicera in och förenkla \((x+4)(x+1)\).')
    return dict(ledtrad=p(r'Multiplicera \(x\) med båda termerna i \((x+1)\), och sedan 4 med båda.'))


def u_1_1660(g):
    har(g, r'\((3x-2)(x-1)\)')
    return lt_delar(g, a=r'Vilket tecken får produkten \(-3\cdot6\)?',
                    b=r'Fyra produkter. Vad blir \((-2)\cdot(-1)\)?')


def u_1_1748(g):
    har(g, r'Förenkla uttrycket \(x(x+2)-x(x-3)\) så långt som möjligt.')
    return dict(ledtrad=p(r'Multiplicera in \(x\) och \(-x\) var för sig. Vad blir \(-x\cdot(-3)\)?'))


def u_1_1788(g):
    har(g, r'\(3(2+x)-x(3+2x)\)')
    return lt_delar(g, b=r'Multiplicera in 3 och \(-x\). Vilka x-termer tar ut varandra?')


def u_1_1795(g):
    har(g, r'\((x+3)^2-6x\)')
    return lt_delar(g)


def u_1_1796(g):
    har(g, r'\((x-3)^2-9\)')
    return lt_delar(g)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
