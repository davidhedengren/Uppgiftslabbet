r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `forenkla_uttryck` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker får steglistor. Mallrubrikerna ”Samla variabeltermerna för sig och
  konstanterna för sig” och ”Multiplicera in faktorn i varje term i parentesen” byts mot rubriker som säger vilka termer
  som samlas eller vilket tal som multipliceras in i just den uppgiften.
- Delade ledtrådar (1.14, 1.144/1.146, 1.1035–1.1037 och delkorten i 1.1645–1.1652) byts mot egna.
- Breda rader och rader med `\qquad` delas.
- ”han”, ”hon”, ”hans”, ”hennes” och ”eleven” blir namnen i 1.198, 1.201, 1.223 och 1.1151, och ”Eleven använder” i
  bedömningsraden blir ”Lösningen använder” (som i tidigare områden).

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-forenkla-uttryck-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, lt_delar, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'forenkla_uttryck'
RAD = r'\]</div><div class="facit-matte">\['
KOMM = ('<p><strong>Kommunikation (1 A-poäng).</strong> Lösningen använder tydliga beteckningar och redovisar hur de '
        'avgörande leden leder fram till slutsatsen.</p>')
SAMLA = 'Samla variabeltermerna för sig och konstanterna för sig'
MULT = 'Multiplicera in faktorn i varje term i parentesen'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        x = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' ')
        return re.sub(r'\s+', ' ', x.replace('&lt;', '<').replace('&gt;', '>'))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def _t(g, *byten):
    t = g['t']
    for o, n in byten:
        assert t.count(o) == 1, (g['id'], o)
        t = t.replace(o, n)
    assert not g.get('spelDelar'), g['id']
    return t


def _rader(s):
    for m in re.finditer(r'\\qquad', s):
        fore = s[:m.start()]
        assert fore.rfind(r'\[') > fore.rfind(r'\]'), 'qquad utanför display-matematik'
    return re.sub(r',?\\qquad\s*', lambda _: RAD, s)


# Samla termer och skriva enkla uttryck.

def u_1_08(g):
    har(g, 'Tre på varandra följande heltal har det minsta talet n.')
    return enkel([
        li('Nästa heltal är ett större, och det därpå två större', p(r'Talen är \(n\), \(n+1\) och \(n+2\).')),
        li('Lägg ihop: tre n och talen 1 och 2', mt(r'n+(n+1)+(n+2)=3n+3')),
    ], r'\(3n+3\)')


def u_1_09(g):
    har(g, r'Förenkla \(4y+8-2y+3-y\)')
    d = delf(g,
                ([li(r'Samla x-termerna: \(7x+3x\)', mt(r'7x+3x=10x')),
                  li(r'Samla talen: \(5-2\)', mt(r'5-2=3'))], r'\(10x+3\)'),
                ([li(r'Samla a-termerna: \(9a-4a\)', mt(r'9a-4a=5a')),
                  li(r'Samla talen: \(6-11\) blir negativt', mt(r'6-11=-5'))], r'\(5a-5\)'),
                ([li(r'Samla y-termerna: ett ensamt \(y\) är \(1y\)', mt(r'4y-2y-y=(4-2-1)y=y')),
                  li(r'Samla talen: \(8+3\)', mt(r'8+3=11'))], r'\(y+11\)'))
    d['ledtrad'] = lt_delar(g)['ledtrad']
    return d


def u_1_10(g):
    har(g, 'Bestäm \\(x\\) om de två figurerna har samma omkrets.')
    return enkel([
        li('Rektangelns omkrets: två längder och två bredder', mt(r'2(2x+3)+2(x-1)'), mt(r'=4x+6+2x-2=6x+4')),
        li('Kvadratens omkrets: fyra lika sidor', mt(r'4(x+2)=4x+8')),
        li('Sätt omkretsarna lika och lös ut x', mt(r'6x+4=4x+8'), mt(r'2x=4'), mt(r'x=2')),
        li(r'Sätt in \(x=2\) i sidlängderna',
           p(r'Rektangeln: \(2\cdot2+3=7\) cm och \(2-1=1\) cm. Kvadraten: \(2+2=4\) cm.')),
        li('Båda omkretsarna blir 16 cm', mt(r'2(7+1)=16'), mt(r'4\cdot4=16')),
    ], r'\(x=2\). Rektangelns sidor är 7 cm och 1 cm, kvadratens sida är 4 cm, och omkretsen är 16 cm.')


def u_1_11(g):
    har(g, 'Med en kupong får de 10 kr rabatt per smörgås')
    return enkel([
        li(r'Rabatten gäller bara smörgåsarna: var och en kostar \(x-10\) kr', mt(r'4(x-10)=4x-40')),
        li('Dryckerna kostar 22 kr styck', mt(r'3\cdot22=66')),
        li('Lägg ihop och samla talen', mt(r'4x-40+66=4x+26')),
    ], r'\(4x+26\) kr')


def u_1_12(g):
    har(g, r'Bestäm \(xy^2\).')
    return enkel([
        li(r'Bestäm y med \(x=3\) i \(xy=-12\)', mt(r'3y=-12'), mt(r'y=-4')),
        li(r'Kvadraten i \(xy^2\) gäller bara y', mt(r'xy^2=3\cdot(-4)^2=3\cdot16=48')),
        li(r'Kortare: \(xy^2=(xy)\cdot y\)', mt(r'(-12)\cdot(-4)=48')),
    ], '48')


def u_1_14(g):
    har(g, r'Låt \(E(x)=4(2x-3)-3(x-(2-x))\).')
    return delf(g,
                ([li(r'Minustecknet framför \((2-x)\) byter tecken på båda termerna', mt(r'x-(2-x)=x-2+x=2x-2')),
                  li(r'Multiplicera in 4 och \(-3\)', mt(r'E(x)=4(2x-3)-3(2x-2)'), mt(r'=8x-12-6x+6')),
                  li('Samla x-termerna och talen', mt(r'8x-6x=2x'), mt(r'-12+6=-6'))], r'\(E(x)=2x-6\)',
                 'Börja med den innersta parentesen. Vad händer med −x när hela parentesen subtraheras?'),
                ([li(r'Förenkla \(E(x)\) först', mt(r'E(x)=8x-12-3(2x-2)=2x-6')),
                  li(r'Sätt \(E(x)\) lika med \(5x+9\)', mt(r'2x-6=5x+9')),
                  li(r'Subtrahera \(2x\) och 9 från båda leden', mt(r'-15=3x'), mt(r'x=-5')),
                  li(r'Båda leden blir \(-16\)', mt(r'2\cdot(-5)-6=-16'), mt(r'5\cdot(-5)+9=-16'))], r'\(x=-5\)',
                 'Förenkla E(x) så att det blir en x-term och ett tal. Samla sedan x-termerna i det led där de blir '
                 'positiva.'))


def u_1_15(g):
    har(g, 'Vilket uttryck är lika med 5x + 3 för alla x?')
    return enkel([
        li('Termerna i en summa får byta plats', mt(r'5x+3=3+5x')),
        li(r'\(5x\) och 3 kan inte slås ihop',
           p(r'\(5x\) är en x-term och 3 är ett tal. Därför är \(8x\) och \(15x\) fel, och '
             r'\(5(x+3)=5x+15\) är ett annat uttryck.')),
    ], r'\(3+5x\)')


def u_1_67(g):
    har(g, 'Skriv ett förenklat uttryck för a − b i x och y.')
    return enkel([
        li('Sätt in uttrycken, med parentes runt b', mt(r'a-b=(x+y)-(x-y)')),
        li(r'Minustecknet byter tecken på både \(x\) och \(-y\)', mt(r'=x+y-x+y')),
        li(r'\(x\) och \(-x\) tar ut varandra', mt(r'=2y')),
    ], r'\(2y\)')


def u_1_69(g):
    har(g, r'Bestäm exakt värdet av \((x-y)^2\)')
    return enkel([
        li('Skriv differensens kvadrat med summan och produkten', mt(r'(x-y)^2=x^2-2xy+y^2'),
           mt(r'=(x^2+2xy+y^2)-4xy'), mt(r'=(x+y)^2-4xy')),
        li(r'Sätt in \(x+y=12\) och \(xy=20\)', mt(r'(x-y)^2=12^2-4\cdot20'), mt(r'=144-80=64')),
        li('Skillnaden mellan det större och det mindre talet är positiv', mt(r'\sqrt{64}=8'),
           p('Talen är 10 och 2: summan är 12 och produkten 20.')),
    ], r'\((x-y)^2=64\), och skillnaden mellan det större och det mindre talet är 8.')


def u_1_71(g):
    har(g, 'Ett mönster byggs av kvadrater i en rad.')
    return enkel([
        li('Räkna kvadrat för kvadrat',
           p(r'Den första kvadraten kräver 4 stickor och var och en av de övriga \(n-1\) kvadraterna 3 nya stickor.'),
           mt(r'4+3(n-1)')),
        li('Multiplicera in 3 och samla talen', mt(r'4+3n-3=3n+1')),
        li('Räkna vågräta och lodräta stickor var för sig',
           p(r'Överst och nederst ligger \(n\) stickor vardera, och det finns \(n+1\) lodräta stickor.'),
           mt(r'n+n+(n+1)=3n+1')),
    ], r'\(3n+1\) stickor. Uttrycken beskriver samma mönster, eftersom \(4+3(n-1)\) förenklas till \(3n+1\). '
       r'Båda sätten räknar varje sticka en gång.')


def u_1_72(g):
    har(g, 'Vilket tal d gör att A + d = B för alla x?')
    return enkel([
        li(r'Förenkla A: \(7x-3x=4x\) och \(4+2=6\)', mt(r'A=4x+6')),
        li('A och B har samma x-term, så d är skillnaden mellan talen', mt(r'4x+6+d=4x+9'), mt(r'd=9-6=3')),
    ], r'\(d=3\)')


def u_1_73(g):
    har(g, r'Låt \(A(B)=\frac{B+2}{B}\)')
    return enkel([
        li('Dela upp bråket i två termer', mt(r'A(B)=\frac{B+2}{B}=1+\frac2B')),
        li('Ersätt B med 2B', mt(r'A(2B)=1+\frac2{2B}=1+\frac1B')),
        li('Undersök skillnaden mellan nytt och gammalt värde', mt(r'A(2B)-A(B)=\frac1B-\frac2B=-\frac1B')),
        li(r'Tecknet på \(-\frac1B\) beror på B',
           p(r'För \(B\gt0\) är \(-\frac1B\lt0\), så A minskar. För \(B\lt0\) är \(-\frac1B\gt0\), så A ökar. '
             r'Skillnaden är aldrig noll, så A är aldrig oförändrat.')),
    ], r'A minskar när \(B\gt0\) och ökar när \(B\lt0\).')


def u_1_75(g):
    har(g, 'Antalet ungdomsbiljetter är 35 fler än dubbla antalet vuxenbiljetter.')
    return enkel([
        li('Antalet ungdomsbiljetter: dubbla antalet plus 35', mt(r'2x+35')),
        li('Intäkten är antal gånger pris för varje sort', mt(r'140x+85(2x+35)')),
        li('Multiplicera in 85 och samla x-termerna', mt(r'140x+170x+2975'), mt(r'=310x+2975')),
    ], r'\(310x+2975\) kr')


def u_1_76(g):
    har(g, r'Förenkla \(4m+n-m-6n\)')
    d = delf(g,
                ([li(r'Samla a-termerna: \(3a+5a\)', mt(r'3a+5a=8a')),
                  li(r'Samla b-termerna: ett ensamt \(b\) är \(1b\)', mt(r'2b-b=b'))], r'\(8a+b\)'),
                ([li(r'Samla x-termerna: \(7x-3x\)', mt(r'7x-3x=4x')),
                  li(r'Samla y-termerna: minustecknet hör till \(2y\)', mt(r'-2y+5y=3y'))], r'\(4x+3y\)'),
                ([li(r'Samla m-termerna: \(4m-m\)', mt(r'4m-m=3m')),
                  li(r'Samla n-termerna: \(n-6n\)', mt(r'n-6n=-5n'))], r'\(3m-5n\)'))
    d['ledtrad'] = lt_delar(g)['ledtrad']
    return d


def u_1_139(g):
    har(g, r'Bestäm talet \(k\) så att uttrycken')
    return enkel([
        li(r'Båda uttrycken har x-termen \(4x\)', p('Då är uttrycken lika för alla x bara om talen också är lika.')),
        li('Sätt talen lika', mt(r'3k-2=19'), mt(r'3k=21'), mt(r'k=7')),
        li(r'Med \(k=7\) blir det första uttrycket \(4x+19\)', mt(r'4x+3\cdot7-2=4x+19')),
    ], r'\(k=7\)')


def u_1_141(g):
    har(g, 'Det ursprungliga talet är 27 större än det omvända.')
    d = enkel([
        li('Skriv talen med platsvärden',
           p(r'Det ursprungliga talet är \(10a+b\) och det omvända \(10b+a\). Båda är tvåsiffriga, så a och b är '
             r'heltal från 1 till 9.')),
        li('Differensen ska vara 27', mt(r'(10a+b)-(10b+a)=9a-9b'), mt(r'9(a-b)=27'), mt(r'a-b=3')),
        li('Siffervillkoren ger sex tal',
           p(r'\(a=b+3\) och \(a\le9\) ger \(b\le6\). Med \(b=1,2,\ldots,6\) blir talen 41, 52, 63, 74, 85 och 96.')),
        li('Det finns inga fler',
           p(r'Varje tal med differensen 27 har \(a-b=3\). \(b=7\), 8 eller 9 skulle ge \(a=10\), 11 eller 12, som '
             r'inte är siffror. Kontroll: \(41-14=27\) och \(96-69=27\).')),
    ], '41, 52, 63, 74, 85 och 96.')
    d['s'] += KOMM
    return d


def u_1_142(g):
    har(g, 'Skriv ett förenklat uttryck för omkretsen.')
    return ers(g, _=[rub(MULT, r'Multiplicera in 2 i \(x+4\) och samla x-termerna')])


def u_1_143(g):
    har(g, r'Låt \(E(x)=a(x+2)-b(2x-1)\).')
    return enkel([
        li('Multiplicera in a och b och samla', mt(r'E(x)=ax+2a-2bx+b'), mt(r'=(a-2b)x+(2a+b)')),
        li(r'I \(E(x)-E(-x)\) tar talen ut varandra', mt(r'E(x)-E(-x)=2(a-2b)x'),
           p(r'Detta ska vara \(10x\) för alla x, så'), mt(r'a-2b=5')),
        li(r'Använd \(E(3)=20\)', mt(r'3(a-2b)+2a+b=20'), mt(r'15+2a+b=20'), mt(r'2a+b=5')),
        li('Lös de två villkoren', p(r'Det första villkoret ger \(a=5+2b\). Sätt in i det andra:'),
           mt(r'2(5+2b)+b=5'), mt(r'10+5b=5'), mt(r'b=-1'), mt(r'a=5+2\cdot(-1)=3')),
        li('Sätt in a och b', mt(r'E(x)=(3+2)x+(6-1)=5x+5'), p(r'Kontroll: \(E(3)=15+5=20\).')),
    ], r'\(a=3\), \(b=-1\) och \(E(x)=5x+5\).')


def u_1_144(g):
    har(g, r'Förenkla \(5a+4b-8a-4b\)')
    d = delf(g,
                ([li('Ställ a-termerna och b-termerna bredvid varandra', mt(r'7a-3a-2b+5b')),
                  li('Räkna ihop varje sort', mt(r'7a-3a=4a'), mt(r'-2b+5b=3b'))], r'\(4a+3b\)'),
                ([li(r'Samla a-termerna: \(5a-8a\)', mt(r'5a-8a=-3a')),
                  li(r'\(4b\) och \(-4b\) tar ut varandra', mt(r'4b-4b=0'))], r'\(-3a\)'))
    d['ledtrad'] = lt_delar(g)['ledtrad']
    return d


def u_1_146(g):
    har(g, r'Förenkla \(4x-9-4x+9\)')
    d = delf(g,
                ([li(r'Samla x-termerna: \(6x+3x\)', mt(r'6x+3x=9x')),
                  li(r'Samla talen: \(-4+9\)', mt(r'-4+9=5'))], r'\(9x+5\)'),
                ([li(r'Samla x-termerna: \(2x-5x\) blir negativt', mt(r'2x-5x=-3x')),
                  li(r'Samla talen: \(7-3\)', mt(r'7-3=4'))], r'\(-3x+4\)'),
                ([li(r'\(4x\) och \(-4x\) tar ut varandra', mt(r'4x-4x=0')),
                  li(r'\(-9\) och 9 tar också ut varandra', mt(r'-9+9=0'))], '0'))
    d['ledtrad'] = lt_delar(g)['ledtrad']
    return d


def u_1_187(g):
    har(g, 'Visa att A = B för alla x.')
    return enkel([
        li('Förenkla A och B', mt(r'A=5x-2x+4=3x+4'), mt(r'B=2x+6+x-2=3x+4'),
           p('A och B är samma uttryck, så A = B för alla x.')),
        li('Multiplicera in k i C och samla x-termerna', mt(r'C=kx+k+2x=(k+2)x+k')),
        li('Både x-termen och talet måste stämma med A', mt(r'k+2=3'), mt(r'k=4'),
           p(r'Det första villkoret ger \(k=1\) och det andra \(k=4\). Inget k uppfyller båda.')),
    ], 'A = B för alla x. Det finns inget tal k som gör C lika med A för alla x.')


def u_1_190(g):
    har(g, 'En kvadratisk ram av plattor')
    return enkel([
        li('Sätt 1: hela kvadraten minus hålet', mt(r'(n+2)^2-n^2=n^2+4n+4-n^2'), mt(r'=4n+4')),
        li('Sätt 2: fyra sidor och fyra hörn',
           p(r'Längs varje sida ligger \(n\) plattor mellan hörnen, och hörnen är 4 plattor.'), mt(r'4n+4')),
        li('Ramen har 60 plattor', mt(r'4n+4=60'), mt(r'4n=56'), mt(r'n=14')),
        li(r'Med \(n=14\) är ytterkvadraten \(16\times16\)', mt(r'16^2-14^2=256-196=60')),
    ], r'a) \(4n+4\) b) \(n=14\)')


def u_1_198(g):
    har(g, 'Skriv ett förenklat uttryck för Elias lön.')
    return enkel([
        li('3 000 kr mer än Elias lön är 1,4x kr', p('Kalla Elias lön L. Då gäller'), mt(r'L+3000=1{,}4x')),
        li('Dra bort 3 000 kr', mt(r'L=1{,}4x-3000')),
    ], r'\(1{,}4x-3000\) kr', t=_t(g, ('skulle hans lön vara', 'skulle Elias lön vara')))


def u_1_201(g):
    har(g, 'Elvira vill att')
    return dict(
        s=ers(g, _=[rub('Bedöm elevens argument', 'Ett provvärde räcker inte som bevis'),
                    ('trots att elevens argument inte räcker', 'trots att Elviras argument inte räcker'),
                    ('<p><strong>Kommunikation (1 A-poäng).</strong> Eleven använder tydliga beteckningar och '
                     'redovisar hur de avgörande leden leder fram till slutsatsen.</p>', KOMM)])['s'],
        t=_t(g, ('Hon testar x = 0', 'Elvira testar x = 0'), ('Har hon rätt?', 'Har Elvira rätt?')))


def u_1_205(g):
    har(g, 'Hur mycket ökar uttryckets värde när p ökar med 2?')
    return enkel([
        li('Samla p-termerna och talen', mt(r'12p-3p-7+5=9p-2')),
        li(r'Bara \(9p\) ändras när p ökar', p('När p ökar med 2 ökar 9p med'), mt(r'9\cdot2=18'),
           p(r'Talet \(-2\) ändras inte.')),
    ], '18')


def u_1_210(g):
    har(g, 'Tre på varandra följande heltal är')
    return dict(s=_rader(g['s']))


def u_1_213(g):
    har(g, 'Leo skriver 7x + 4 − 2x = 5x.')
    return enkel([
        li(r'Samla x-termerna: \(7x-2x\)', mt(r'7x-2x=5x')),
        li('Talet 4 har inget x och står kvar', mt(r'7x+4-2x=5x+4')),
    ], r'Konstanten 4 ska vara kvar, så svaret är \(5x+4\).')


def u_1_216(g):
    har(g, 'Det gäller att a + b = 11 och a − b = 3.')
    return enkel([
        li(r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)', mt(r'a^2-b^2=(a+b)(a-b)')),
        li('Sätt in de givna värdena', mt(r'a^2-b^2=11\cdot3=33')),
        li('a och b behövs inte var för sig',
           p(r'Båda faktorerna är givna, så produkten kan räknas direkt. Kontroll med \(a=7\) och \(b=4\): '
             r'\(49-16=33\).')),
    ], '33')


def u_1_222(g):
    har(g, 'Uttrycket 9y − 4 + ky + 7 ska vara lika med 3 för alla y.')
    return ers(g, _=[rub(SAMLA, 'Samla y-termerna och talen')])


def u_1_223(g):
    har(g, 'Max skriver 5x + 2 + 4x − 7 = 9x + 9.')
    return enkel([
        li(r'x-termerna stämmer: \(5x+4x\)', mt(r'5x+4x=9x')),
        li(r'Talen: \(2-7\) blir \(-5\), inte \(+9\)', mt(r'2-7=-5')),
    ], r'Konstanterna har räknats ihop fel; de ska ge −5. Rätt uttryck är \(9x-5\).',
        t=_t(g, ('har han gjort', 'har Max gjort')))


def u_1_225(g):
    har(g, r'Förenkla \(4a+3b-2a+5b-6\).')
    return ers(g, _=[rub(SAMLA, r'Samla a-termerna och b-termerna; talet \(-6\) står kvar')])


def u_1_402(g):
    har(g, 'Har rektanglarna samma omkrets för alla tillåtna x?')
    return enkel([
        li('Den första rektangelns omkrets', mt(r'2(x+3)+2x=4x+6')),
        li('Den andra rektangelns omkrets', mt(r'2(x+5)+2(x-2)'), mt(r'=2x+10+2x-4=4x+6')),
        li('Omkretsarna är lika för alla tillåtna x',
           p(r'Båda blir \(4x+6\) cm. Längd plus bredd är \(2x+3\) i båda rektanglarna.')),
        li(r'Bredden \(x-2\) måste vara positiv',
           p(r'För \(x=2\) blir bredden noll och för \(x\lt2\) negativ. Då finns ingen rektangel.')),
    ], r'Ja, båda omkretsarna är \((4x+6)\) cm. Villkoret \(x\gt2\) behövs för att bredden \(x-2\) ska vara positiv.')


def u_1_403(g):
    har(g, 'Hur många kronor sparar du på att boka gemensamt?')
    return dict(s=_rader(g['s']))


def u_1_404(g):
    har(g, 'Ett tal x minskas med 4.')
    return ers(g, _=[rub(MULT, 'Multiplicera in 3 i båda termerna')])


def u_1_431(g):
    har(g, 'Alva är \\(x\\) år.')
    return enkel([
        li('Åldrarna om tre år', p(r'Bea är \(x+4\) år nu.'), mt(r'\text{Alva: }x+3'), mt(r'\text{Bea: }x+4+3=x+7')),
        li('Lägg ihop åldrarna', mt(r'(x+3)+(x+7)=2x+10')),
    ], r'\(2x+10\) år')


def u_1_433(g):
    har(g, 'Agnes gissar')
    return enkel([
        li('Tre på varandra följande heltal', mt(r'n+(n+1)+(n+2)=3n+3'), mt(r'=3(n+1)'),
           p(r'Summan är 3 gånger heltalet \(n+1\) och alltså delbar med 3.')),
        li('Fyra på varandra följande heltal', mt(r'n+(n+1)+(n+2)+(n+3)'), mt(r'=4n+6=4(n+1)+2'),
           p(r'Summan ger alltid resten 2 vid division med 4. Till exempel är \(1+2+3+4=10\).')),
        li('Summan är antalet tal gånger medelvärdet',
           p(r'För tre tal är medelvärdet det mittersta talet \(n+1\), ett heltal. För fyra tal är medelvärdet '
             r'\(n+1{,}5\), mitt mellan två heltal.')),
    ], 'Påståendet om tre tal stämmer. Agnes gissning stämmer inte: summan av fyra på varandra följande heltal ger '
       'alltid resten 2 vid division med 4.')


def u_1_462(g):
    har(g, 'Hur stor är skillnaden?')
    return enkel([
        li('Multiplicera in 3', mt(r'3(x+2)=3x+6')),
        li(r'Subtrahera hela \(3x+2\)', mt(r'(3x+6)-(3x+2)'), mt(r'=3x+6-3x-2=4')),
    ], 'Skillnaden är 4.')


def u_1_463(g):
    har(g, 'För vilka reella x är 4(x − 1) större än 2(x + 3)?')
    return enkel([
        li('Bilda differensen och multiplicera in', mt(r'4(x-1)-2(x+3)'), mt(r'=4x-4-2x-6=2x-10')),
        li('Differensens tecken avgör',
           p(r'\(2x-10\) är noll när \(x=5\), positiv när \(x\gt5\) och negativ när \(x\lt5\).')),
    ], r'\(4(x-1)\) är större när \(x\gt5\), lika stort när \(x=5\) och mindre när \(x\lt5\).')


def u_1_900(g):
    har(g, r'Förenkla \(3x+5x\).')
    return ers(g, _=[rub(SAMLA, 'Tre x och fem x')])


def u_1_901(g):
    har(g, r'Förenkla \(7a-2a\).')
    return ers(g, _=[rub(SAMLA, 'Sju a minus två a')])


def u_1_902(g):
    har(g, r'Förenkla \(4x+3+2x+1\).')
    return ers(g, _=[rub(SAMLA, r'Samla x-termerna \(4x+2x\) och talen \(3+1\)')])


def u_1_903(g):
    har(g, r'Förenkla \(9y-y\).')
    return ers(g, _=[rub(SAMLA, r'Ett ensamt \(y\) är \(1y\)')])


def u_1_905(g):
    har(g, 'Vilket uttryck har värdet 11 när x = 4')
    return enkel([
        li(r'Pröva \(x=4\)', p('Alla fyra uttrycken ger 11, så det värdet skiljer dem inte åt.')),
        li(r'Pröva \(x=5\)',
           p(r'\(2\cdot5+3=13\), \(3\cdot5-1=14\), \(5+7=12\) och \(15-5=10\). Bara \(x+7\) ger 12.')),
    ], r'\(x+7\)')


def u_1_1035(g):
    har(g, r'Förenkla \(5x+3-2x+4\).')
    return dict(ers(g, _=[rub(SAMLA, r'Samla x-termerna \(5x-2x\) och talen \(3+4\)')]),
                ledtrad=p('Ställ x-termerna bredvid varandra. Vilka två tal är kvar?'))


def u_1_1036(g):
    har(g, r'Förenkla \(4a-7+a-2\).')
    return dict(ers(g, _=[rub(SAMLA, r'Samla \(4a+a\), där a är \(1a\), och talen \(-7-2\)')]),
                ledtrad=p('Hur många a blir 4a och ett a till? Minustecknen hör till talen 7 och 2.'))


def u_1_1037(g):
    har(g, r'Förenkla \(2y+8-6y-3\).')
    return dict(ers(g, _=[rub(SAMLA, r'Samla y-termerna \(2y-6y\) och talen \(8-3\)')]),
                ledtrad=p('Vilket tecken får y-termen när du tar 2y − 6y?'))


# Delkort i 1.1645–1.1652 hade samma ledtråd.

def u_1_1645(g):
    har(g, r'd) \(5x-9+x-3x+4\)')
    return lt_delar(g, a='Båda termerna är x-termer. Hur många x blir det?',
                    b='Vilka två termer innehåller x? Talet 4 har inget x.',
                    c='Samla a-termerna och talen var för sig. Tecknet framför en term hör till termen.',
                    d='Ett ensamt x är 1x. Hur många x blir 5x + x − 3x?')


def u_1_1646(g):
    har(g, r'b) \(4x-7-6x+2\)')
    return lt_delar(g, a='Samla y-termerna för sig. Vad blir −3 + 10?',
                    b='Vilket tecken får x-termen när du tar 4x − 6x?')


def u_1_1647(g):
    har(g, r'Förenkla uttrycket \(2x^{2}+3x+x^{2}-5x\).')
    return dict(ledtrad=p(r'Vilka termer innehåller \(x^2\) och vilka bara x? Samla varje sort för sig.'))


def u_1_1648(g):
    har(g, r'b) \(x+x+x-4\)')
    return lt_delar(g, a='Ställ x-termerna −4x och 2x bredvid varandra, och talen 9 och −1.',
                    b='Hur många x står det? Talet −4 står kvar.')


def u_1_1649(g):
    har(g, r'd) \(2x-(5-3x)+7\)')
    return lt_delar(g, b=r'Minustecknet framför parentesen gäller både \(3x\) och 2.',
                    c=r'Vilket tecken får \(-x\) när parentesen tas bort?',
                    d=r'Byt tecken på båda termerna i parentesen. Samla sedan x-termerna och talen.')


def u_1_1650(g):
    har(g, r'b) \(4(2x-1)-3(x+2)\)')
    return lt_delar(g, a='Multiplicera in 3 och 2 i sina parenteser. Samla sedan x-termerna och talen.',
                    b=r'Multiplicera in \(-3\) i den andra parentesen. Vad blir \((-3)\cdot2\)?')


def u_1_1652(g):
    har(g, r'c) \(5(a-2)-(3a+4)\)')
    return lt_delar(g, c=r'Multiplicera in 5. Minustecknet framför \((3a+4)\) byter tecken på båda termerna.')


# Uttryck med parenteser.

def u_1_1136(g):
    har(g, r'Förenkla \(4(x+5)\).')
    return ers(g, _=[rub(MULT, r'Multiplicera 4 med både \(x\) och 5')])


def u_1_1137(g):
    har(g, r'Förenkla \(6(a-2)\).')
    return ers(g, _=[rub(MULT, r'Multiplicera 6 med både \(a\) och 2; minustecknet står kvar')])


def u_1_1138(g):
    har(g, r'Förenkla \(3x+(2x-7)\).')
    return enkel([
        li('Plustecken framför parentesen: tecknen inuti ändras inte', mt(r'3x+(2x-7)=3x+2x-7')),
        li(r'Samla x-termerna: \(3x+2x\)', mt(r'=5x-7')),
    ], r'\(5x-7\)')


def u_1_1139(g):
    har(g, r'Förenkla \(5(1-2x)\).')
    return ers(g, _=[rub(MULT, r'Multiplicera 5 med både 1 och \(2x\)')])


def u_1_1140(g):
    har(g, r'Förenkla \(-(4-3m)\).')
    return enkel([
        li(r'Minustecknet framför parentesen är \(-1\) gånger parentesen', mt(r'-(4-3m)=-4+3m')),
        li('Skriv m-termen först', mt(r'=3m-4')),
    ], r'\(3m-4\)')


def u_1_1141(g):
    har(g, r'Förenkla \(-3(x+4)\).')
    return ers(g, _=[rub(MULT, r'Multiplicera \(-3\) med både \(x\) och 4')])


def u_1_1142(g):
    har(g, r'Förenkla \(-5(2a-3)\).')
    return enkel([
        li(r'Multiplicera \(-5\) med båda termerna', mt(r'-5(2a-3)=(-5)\cdot2a+(-5)\cdot(-3)')),
        li('Minus gånger minus blir plus', mt(r'=-10a+15')),
    ], r'\(-10a+15\)')


def u_1_1143(g):
    har(g, r'Förenkla \(10-(4-x)\).')
    return enkel([
        li(r'Minustecknet byter tecken på både 4 och \(-x\)', mt(r'10-(4-x)=10-4+x')),
        li(r'Samla talen: \(10-4\)', mt(r'=x+6')),
    ], r'\(x+6\)')


def u_1_1144(g):
    har(g, r'Förenkla \(3(2x-1)+4\).')
    return ers(g, _=[rub(MULT, r'Multiplicera 3 med både \(2x\) och \(-1\)'),
                     rub(SAMLA, r'Samla talen: \(-3+4\)')])


def u_1_1145(g):
    har(g, r'Förenkla \(5y-2(y-6)\).')
    return enkel([
        li(r'Multiplicera in \(-2\): \((-2)\cdot(-6)=+12\)', mt(r'5y-2(y-6)=5y-2y+12')),
        li(r'Samla y-termerna: \(5y-2y\)', mt(r'=3y+12')),
    ], r'\(3y+12\)')


def u_1_1146(g):
    har(g, r'Förenkla \(2(x+3)-(x-5)\).')
    return ers(g, _=[rub('Multiplicera in faktorn i varje term i parentesen; ett minustecken framför en parentes byter '
                         'tecken på alla termer i den',
                         r'Multiplicera in 2 och byt tecken på båda termerna i \((x-5)\)'),
                     rub(SAMLA, r'Samla x-termerna \(2x-x\) och talen \(6+5\)')])


def u_1_1147(g):
    har(g, r'Förenkla \(-(3x-2)-(x+4)\).')
    return ers(g, _=[rub('Ett minustecken framför en parentes byter tecken på alla termer i den',
                         'Båda parenteserna har minus framför: alla fyra termerna byter tecken'),
                     rub(SAMLA, r'Samla x-termerna \(-3x-x\) och talen \(2-4\)')])


def u_1_1148(g):
    har(g, r'Förenkla \(4(a+2b)-3(a-b)\).')
    return ers(g, _=[rub(MULT, r'Multiplicera in 4 och \(-3\); \((-3)\cdot(-b)=+3b\)'),
                     rub(SAMLA, r'Samla a-termerna \(4a-3a\) och b-termerna \(8b+3b\)')])


def u_1_1149(g):
    har(g, r'Förenkla \(-2(x-1)-3(1-x)\).')
    return ers(g, _=[rub(MULT, r'Multiplicera in \(-2\) och \(-3\); minus gånger minus ger plus'),
                     rub(SAMLA, r'Samla x-termerna \(-2x+3x\) och talen \(2-3\)')])


def u_1_1150(g):
    har(g, r'Vilket uttryck är lika med \(-2(x-3)\) för alla \(x\)?')
    return enkel([
        li(r'Multiplicera \(-2\) med båda termerna', mt(r'-2(x-3)=(-2)\cdot x+(-2)\cdot(-3)'), mt(r'=-2x+6')),
        li('Felen i de andra alternativen',
           p(r'\(-2x-3\): trean har inte multiplicerats med \(-2\). \(-2x-6\): minus gånger minus blir plus. '
             r'\(2x-6\): båda tecknen är fel.')),
    ], r'\(-2x+6\)')


def u_1_1151(g):
    har(g, 'Moa förenklar ett uttryck så här')
    alt = []
    for a in g['alternativ']:
        a = dict(a)
        if a['txt'].startswith('Hon skulle'):
            a['txt'] = a['txt'].replace('Hon skulle', 'Moa skulle', 1)
        alt.append(a)
    assert sum(a['txt'].startswith('Moa skulle') for a in alt) == 1
    return enkel([
        li(r'Faktorn framför parentesen är \(-2\), med minustecknet',
           p(r'Den ska multipliceras med både \(x\) och \(-3\).'), mt(r'(-2)\cdot(-3)=+6')),
        li(r'Med \(+6\) blir svaret \(13-2x\)', mt(r'7-2(x-3)=7-2x+6=13-2x')),
        li('Moas fel',
           p(r'Moa skrev \(-6\) i stället för \(+6\). Att först räkna \(7-2=5\) bryter mot räkneordningen, eftersom '
             r'multiplikationen ska göras före subtraktionen.')),
    ], r'\((-2)\cdot(-3)\) blir \(+6\), så svaret är \(13-2x\).',
        t=_t(g, ('Vilken förklaring rättar hennes fel?', 'Vilken förklaring rättar Moas fel?')), alternativ=alt)


def u_1_1152(g):
    har(g, r'Bestäm talet \(a\) så att \(a(2x-3)=-8x+12\)')
    return enkel([
        li(r'Multiplicera in \(a\)', mt(r'a(2x-3)=2ax-3a')),
        li('x-termerna ska vara lika', mt(r'2a=-8'), mt(r'a=-4')),
        li(r'Talet stämmer också: \(-3\cdot(-4)=12\)', mt(r'-4(2x-3)=-8x+12')),
    ], r'\(a=-4\)')


def u_1_1153(g):
    har(g, 'De betalar tillsammans med 500 kr.')
    return enkel([
        li(r'En person betalar \(x+15\) kr, tre personer tre gånger så mycket', mt(r'3(x+15)')),
        li('Dra kostnaden från 500 kr', mt(r'500-3(x+15)')),
        li(r'Multiplicera in \(-3\) och samla talen', mt(r'=500-3x-45'), mt(r'=455-3x')),
    ], r'\(455-3x\) kr')


def u_1_1154(g):
    har(g, 'Den skuggade figuren är en rektangel där ett hörn har klippts bort.')
    return enkel([
        li('Hela rektangeln minus den bortklippta delen', mt(r'5(x+3)-2(x-1)')),
        li(r'Multiplicera in 5 och \(-2\)', mt(r'=5x+15-2x+2')),
        li(r'Samla x-termerna och talen', mt(r'=3x+17')),
    ], r'\((3x+17)\) cm²')


def u_1_1155(g):
    har(g, r'Förenkla \(2\big(3x-(x+4)\big)\).')
    return enkel([
        li(r'Inre parentesen: minustecknet byter tecken på \(x\) och 4', mt(r'3x-(x+4)=3x-x-4=2x-4')),
        li('Multiplicera in 2', mt(r'2(2x-4)=4x-8')),
    ], r'\(4x-8\)')


def u_1_1156(g):
    har(g, r'Uttrycket \(3(x+4)-2(x+6)\) är givet.')
    d = delf(g,
                ([li(r'Multiplicera in 3 och \(-2\)', mt(r'3(x+4)-2(x+6)=3x+12-2x-12')),
                  li(r'12 och \(-12\) tar ut varandra', mt(r'=x'))], r'\(x\)'),
                ([li('Förenkla först', mt(r'3(x+4)-2(x+6)=3x+12-2x-12=x')),
                  li(r'Uttrycket är lika med \(x\), så sätt in \(x=2026\)',
                     p('Genom att förenkla först slipper man räkna med stora tal.'))], '2026'))
    d['ledtrad'] = lt_delar(g)['ledtrad']
    return d


def u_1_1157(g):
    har(g, r'Ett tal saknas i rutan')
    return enkel([
        li(r'Kalla talet k och multiplicera in', mt(r'4(x+3)-k(x-2)=4x+12-kx+2k'), mt(r'=(4-k)x+(12+2k)')),
        li(r'Det ska bli \(1x\)', mt(r'4-k=1'), mt(r'k=3')),
        li(r'Talet stämmer också: \(12+2\cdot3=18\)', mt(r'4(x+3)-3(x-2)=x+18')),
    ], '3')


def u_1_1158(g):
    har(g, r'Bestäm talen \(a\) och \(b\) så att \(a(x+2)-b(x-1)=5x+4\)')
    return enkel([
        li(r'Välj \(x=1\): den andra parentesen blir noll', mt(r'a\cdot3-b\cdot0=5+4'), mt(r'3a=9'), mt(r'a=3')),
        li(r'Välj \(x=-2\): den första parentesen blir noll', mt(r'a\cdot0-b\cdot(-3)=-10+4'), mt(r'3b=-6'),
           mt(r'b=-2')),
        li(r'Sätt in \(a=3\) och \(b=-2\)', mt(r'3(x+2)+2(x-1)'), mt(r'=3x+6+2x-2=5x+4')),
        li('Annat sätt: jämför x-termer och tal',
           p(r'Multiplicera in: \((a-b)x+(2a+b)=5x+4\). Det ger \(a-b=5\) och \(2a+b=4\), med samma lösning.')),
    ], r'\(a=3\) och \(b=-2\)')


def u_1_1159(g):
    har(g, 'En trädgårdsrabatt består av två rektangulära delar')
    return enkel([
        li(r'Varje del: höjden 3 gånger delens bredd', mt(r'3(2x+7)=3\cdot2x+3\cdot7')),
        li('Räkna ut produkterna', mt(r'=6x+21')),
    ], r'\((6x+21)\) m²')


def u_1_1160(g):
    har(g, 'Sexhörningen är regelbunden')
    return ers(g, _=[rub(MULT, r'Multiplicera 6 med både \(2r\) och 3')])


def u_1_1161(g):
    har(g, r'Rektangeln har sidorna \((3t-2)\) cm och \((t+5)\) cm.')
    return enkel([
        li('Två sidor av varje sort', mt(r'2(3t-2)+2(t+5)')),
        li('Multiplicera in 2 i båda parenteserna', mt(r'=6t-4+2t+10')),
        li(r'Samla t-termerna och talen', mt(r'=8t+6')),
    ], r'\((8t+6)\) cm')


def u_1_1162(g):
    har(g, 'En list sågas i fyra delar.')
    return enkel([
        li('Tre lika delar och en del på 7 cm', mt(r'3(2z-5)+7')),
        li('Multiplicera in 3 och samla talen', mt(r'=6z-15+7'), mt(r'=6z-8')),
    ], r'\((6z-8)\) cm')


def u_1_1163(g):
    har(g, 'En hage byggs mot en husvägg.')
    return enkel([
        li(r'Två sidor på \((w+1)\) m och en på \((3w-4)\) m; väggsidan räknas inte', mt(r'2(w+1)+(3w-4)')),
        li('Multiplicera in 2 och ta bort plusparentesen', mt(r'=2w+2+3w-4')),
        li(r'Samla w-termerna och talen', mt(r'=5w-2')),
    ], r'\((5w-2)\) m')


def u_1_1164(g):
    har(g, 'En skylt består av två rektanglar som sitter ihop.')
    return enkel([
        li('Varje rektangel: höjd gånger bredd', mt(r'6(p-1)+4(2p+3)')),
        li('Multiplicera in 6 och 4', mt(r'=6p-6+8p+12')),
        li('Samla p-termerna och talen', mt(r'=14p+6')),
    ], r'\((14p+6)\) dm²')


def u_1_1165(g):
    har(g, 'Hur mycket längre är rektangelns omkrets än kvadratens omkrets?')
    return enkel([
        li('Rektangelns omkrets', mt(r'2(x+5)+2\cdot2x=6x+10')),
        li('Kvadratens omkrets', mt(r'4(x+2)=4x+8')),
        li('Subtrahera hela kvadratomkretsen', mt(r'(6x+10)-(4x+8)'), mt(r'=6x+10-4x-8=2x+2')),
    ], r'\((2x+2)\) cm')


def u_1_1166(g):
    har(g, 'Noah springer tre varv runt en rektangulär bana.')
    return enkel([
        li('Ett varv är banans omkrets', mt(r'2(2d+15)+2d'), mt(r'=4d+30+2d=6d+30')),
        li('Tre varv', mt(r'3(6d+30)=18d+90')),
    ], r'\((18d+90)\) m')


def u_1_1167(g):
    har(g, r'En rektangel har omkretsen \(6(x+4)\) cm.')
    return enkel([
        li('En sida av varje sort är halva omkretsen', mt(r'6(x+4)=6x+24'), mt(r'\frac{6x+24}{2}=3x+12')),
        li(r'Dra bort den kända sidan \(x+5\)', mt(r'(3x+12)-(x+5)'), mt(r'=3x+12-x-5=2x+7')),
        li('Omkretsen stämmer med den sidan', mt(r'2(x+5)+2(2x+7)'), mt(r'=6x+24=6(x+4)')),
    ], r'\((2x+7)\) cm')


def u_1_1168(g):
    har(g, r'Förenkla \(\tfrac{1}{2}(8x+6)\).')
    return enkel([
        li(r'Att multiplicera med \(\tfrac12\) är att dela med 2', mt(r'\tfrac12\cdot8x+\tfrac12\cdot6')),
        li('Dela båda termerna med 2', mt(r'=4x+3')),
    ], r'\(4x+3\)')


def u_1_1169(g):
    har(g, r'Förenkla \(0{,}2(15n+40)\).')
    return enkel([
        li(r'\(0{,}2\) är en femtedel: dela båda termerna med 5', mt(r'0{,}2\cdot15n+0{,}2\cdot40')),
        li(r'\(15n/5\) och \(40/5\)', mt(r'=3n+8')),
    ], r'\(3n+8\)')


def u_1_1170(g):
    har(g, r'Förenkla \(-2(3p-q+4)\).')
    return enkel([
        li(r'Alla tre termerna multipliceras med \(-2\)', mt(r'(-2)\cdot3p+(-2)\cdot(-q)+(-2)\cdot4')),
        li(r'Bara \((-2)\cdot(-q)\) blir positivt', mt(r'=-6p+2q-8')),
    ], r'\(-6p+2q-8\)')


def u_1_1171(g):
    har(g, r'Förenkla \(12-(5w-3+2w)\).')
    return enkel([
        li('Minustecknet byter tecken på alla tre termerna', mt(r'12-(5w-3+2w)=12-5w+3-2w')),
        li(r'Samla talen \(12+3\) och w-termerna \(-5w-2w\)', mt(r'=15-7w')),
    ], r'\(15-7w\)')


def u_1_1172(g):
    har(g, r'\(6(x+\square)=6x-30\)')
    return enkel([
        li(r'6 gånger talet i rutan ska bli \(-30\)', mt(r'6\cdot\square=-30'), mt(r'\square=-5')),
        li('Sätt in och multiplicera in', mt(r'6(x-5)=6x-30')),
    ], r'\(-5\)')


def u_1_1173(g):
    har(g, r'\(\square\,(5-2n)=-15+6n\)')
    return enkel([
        li(r'Talet gånger 5 ska bli \(-15\)', mt(r'\square\cdot5=-15'), mt(r'\square=-3')),
        li(r'n-termen stämmer också', mt(r'(-3)\cdot(-2n)=6n')),
    ], r'\(-3\)')


def u_1_1174(g):
    har(g, r'Tre av uttrycken är lika med \(6-3(x-2)\)')
    return enkel([
        li(r'Multiplicera in \(-3\): \((-3)\cdot(-2)=+6\)', mt(r'6-3(x-2)=6-3x+6'), mt(r'=12-3x')),
        li('Jämför med alternativen',
           p(r'\(12-3x\), \(6-3x+6\) och \(-3x+12\) är samma uttryck skrivet på olika sätt. \(3x-12\) har motsatt '
             r'tecken på båda termerna.')),
    ], r'\(3x-12\)')


def u_1_1175(g):
    har(g, 'Ali förenklar ett uttryck så här')
    return enkel([
        li(r'Minustecknet byter tecken på både \(6y\) och \(-4\)', mt(r'-(6y-4)=-6y+4')),
        li(r'\(2y\) står utanför parentesen och ändras inte', mt(r'-6y+4+2y=-4y+4')),
    ], r'Rätt svar är \(-4y+4\), eftersom minustecknet byter tecken även på \(-4\).')


def u_1_1176(g):
    har(g, r'Beräkna värdet av \(4(3-n)+3(2n-1)\) när \(n=-5\).')
    return enkel([
        li('Multiplicera in 4 och 3', mt(r'4(3-n)+3(2n-1)=12-4n+6n-3')),
        li('Samla n-termerna och talen', mt(r'=2n+9')),
        li(r'Sätt in \(n=-5\)', mt(r'2\cdot(-5)+9=-1')),
    ], r'\(-1\)')


def u_1_1177(g):
    har(g, r'Visa att \(A\) alltid är lika mycket större än \(B\)')
    return enkel([
        li('Multiplicera in i A och B', mt(r'A=10c+15'), mt(r'B=10c-2')),
        li('Subtrahera hela B', mt(r'A-B=(10c+15)-(10c-2)'), mt(r'=10c+15-10c+2=17')),
        li('c-termerna tar ut varandra', p('Skillnaden är 17 vilket värde c än har.')),
    ], '17')


def u_1_1178(g):
    har(g, 'I ett frågesportspel får man 5 poäng')
    return enkel([
        li(r'Antalet fel är \(20-r\)', mt(r'5r-2(20-r)')),
        li(r'Multiplicera in \(-2\): \((-2)\cdot(-r)=+2r\)', mt(r'=5r-40+2r'), mt(r'=7r-40')),
        li('Pröva med 15 rätt', mt(r'5\cdot15-2\cdot5=65'), mt(r'7\cdot15-40=65')),
    ], r'\(7r-40\)')


def u_1_1179(g):
    har(g, 'Under en rea sänks priset på varje plagg med 50 kr.')
    return enkel([
        li('Reapriserna', p(r'En tröja: \(p-50\) kr. Ett par byxor: \(p+150-50=p+100\) kr.')),
        li('Två tröjor och tre par byxor', mt(r'2(p-50)+3(p+100)')),
        li('Multiplicera in och samla', mt(r'=2p-100+3p+300'), mt(r'=5p+200')),
    ], r'\((5p+200)\) kr')


def u_1_1180(g):
    har(g, r'Förenkla \(15-2\big(4-(x-3)\big)\).')
    return ers(g, _=[rub(MULT, r'Multiplicera in \(-2\) i \((7-x)\)')])


def u_1_1181(g):
    har(g, r'Bestäm ett förenklat uttryck \(C\)')
    return ers(g, _=[rub(MULT, r'Multiplicera in 2 och 3 och lägg ihop A och B')])


def u_1_1182(g):
    har(g, 'Två positiva heltal ska stå i rutorna')
    return enkel([
        li('Kalla talen a och b och multiplicera in', mt(r'a(2x-b)=2ax-ab')),
        li(r'x-termen: \(2a=6\)', mt(r'a=3')),
        li(r'Talet: \(ab=15\)', mt(r'3b=15'), mt(r'b=5')),
        li('Sätt in båda talen', mt(r'3(2x-5)=6x-15')),
    ], 'Första rutan 3, andra rutan 5')


def u_1_1183(g):
    har(g, r'Uttrycket \(4(ax-3)-3(2x-a)\) innehåller talet \(a\).')
    return enkel([
        li(r'Multiplicera in 4 och \(-3\)', mt(r'4(ax-3)-3(2x-a)=4ax-12-6x+3a'), mt(r'=(4a-6)x+(3a-12)')),
        li('x-termen måste försvinna', mt(r'4a-6=0'), mt(r'a=1{,}5')),
        li('Uttryckets värde är talet som blir kvar', mt(r'3\cdot1{,}5-12=-7{,}5')),
    ], r'\(a=1{,}5\), och uttrycket är då \(-7{,}5\).')


def u_8_03(g):
    har(g, r'Förenkla uttrycket \(4(2x-3)-3(x+2)\)')
    return enkel([
        li(r'Multiplicera in 4 och \(-3\)', mt(r'4(2x-3)-3(x+2)=8x-12-3x-6')),
        li(r'Samla x-termerna \(8x-3x\) och talen \(-12-6\)', mt(r'=5x-18')),
    ], r'\(5x-18\)')


def u_1_1718(g):
    har(g, r'f) \(-3x-4+7x-2-5x+9\)')
    return ers(g, f=[rub('Sätt ihop resultaten', r'\(-x\) och 3 är olika sorters termer och står kvar')])


# Rader som var för breda på mobil delas vid ett likhetstecken.
BRYT = {
    '1.1139': [r'5(1-2x)=5\cdot1-5\cdot2x|=5-10x'],
    '1.1141': [r'-3(x+4)|=(-3)\cdot x+(-3)\cdot4|=-3x-12'],
    '1.1142': [r'-5(2a-3)|=(-5)\cdot2a+(-5)\cdot(-3)'],
    '1.1146': [r'2(x+3)-(x-5)|=2x+6-x+5'],
    '1.1147': [r'-(3x-2)-(x+4)|=-3x+2-x-4'],
    '1.1148': [r'4(a+2b)-3(a-b)|=4a+8b-3a+3b'],
    '1.1149': [r'-2(x-1)-3(1-x)|=-2x+2-3+3x'],
    '1.1150': [r'-2(x-3)|=(-2)\cdot x+(-2)\cdot(-3)'],
    '1.1151': [r'7-2(x-3)|=7-2x+6=13-2x'],
    '1.1155': [r'3x-(x+4)|=3x-x-4=2x-4'],
    '1.1156': [r'3(x+4)-2(x+6)|=3x+12-2x-12', r'3(x+4)-2(x+6)|=3x+12-2x-12=x'],
    '1.1157': [r'4(x+3)-k(x-2)|=4x+12-kx+2k'],
    '1.1171': [r'12-(5w-3+2w)|=12-5w+3-2w'],
    '1.1176': [r'4(3-n)+3(2n-1)|=12-4n+6n-3'],
    '1.1180': [r'15-2(7-x)|=15-14+2x=2x+1'],
    '1.1181': [r'A+B=2x+10+3x-3|=5x+7'],
    '1.1183': [r'4(ax-3)-3(2x-a)|=4ax-12-6x+3a'],
    '1.143': [r'E(x)=(3+2)x+(6-1)|=5x+5'],
    '1.14': [r'E(x)=8x-12-3(2x-2)|=2x-6'],
    '1.201': [r'(3\cdot4-2)x-6-2\cdot4|=10x-14.', r'3(px-2)-2(x+p)|=(3p-2)x-6-2p.'],
    '1.210': [r'(n-1)^2+n^2+(n+1)^2|=3n^2+2.'],
    '1.225': [r'4a-2a+3b+5b-6|=2a+8b-6'],
    '1.902': [r'4x+3+2x+1|=(4+2)x+(3+1)|=6x+4'],
    '8.03': [r'4(2x-3)-3(x+2)|=8x-12-3x-6'],
}


def _bryt(s, rader):
    for r in rader:
        gammal = r'\[' + r.replace('|', '') + r'\]'
        assert gammal in s, r
        s = s.replace(gammal, r'\[' + r.replace('|', RAD) + r'\]')
    return s


def _med_brytning(uid, fn):
    def ny(g):
        d = fn(g)
        if 's' not in d:
            d['s'] = g['s']
        d['s'] = _bryt(d['s'], [r for r in BRYT[uid] if r'\[' + r.replace('|', '') + r'\]' in d['s']])
        if g.get('spelDelar'):
            delar = d.get('delar') or [{} for _ in g['spelDelar']]
            for dd, gd in zip(delar, g['spelDelar']):
                s = dd.get('s', gd['s'])
                dd['s'] = _bryt(s, [r for r in BRYT[uid] if r'\[' + r.replace('|', '') + r'\]' in s])
            d['delar'] = delar
        return d
    return ny


ANDRINGAR = andringar(globals())
for _id in BRYT:
    ANDRINGAR[_id] = _med_brytning(_id, ANDRINGAR[_id])

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
