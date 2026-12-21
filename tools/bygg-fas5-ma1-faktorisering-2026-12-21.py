r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `faktorisering` (2026-12-21).

Ändringar:
- Facit utan rubriker eller utan steg (1.26–1.28, 1.88, 1.89, 1.91–1.93, 1.95, 1.96, 1.157–1.159, 1.163, 1.166, 1.258,
  1.261, 1.265, 1.267, 1.405, 1.435–1.437 och 1.910) får steglistor. Raden ”Kontrollera ditt resonemang: …” är borta.
- De byggda utbrytningsfacit (största gemensamma faktor, dividera varje term, skriv som produkt, kontroll) behåller sina
  steg. Två saker ändras deterministiskt: raden med båda talens faktorer, till exempel \(6=6\cdot1\qquad18=6\cdot3\),
  delas i två rader, och kontrollrubriken kortas till ”Kontroll: multiplicera in …”, med meningen om att inget mer går
  att bryta ut som ett eget stycke efter kontrollraden.
- Delade ledtrådar i 1.1044–1.1049, 1.1688–1.1704, 1.1813 och 1.1859 byts mot egna.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-faktorisering-2026-12-21.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, delad  # noqa: E402
from fas5_hjalp import enkel, lt_delar, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'faktorisering'
RAD = r'\]</div><div class="facit-matte">\['
KONTROLL = (r'(<p class="facit-rubrik">Kontroll: multiplicera in [^<]*?)\. Termerna i parentesen har ingen gemensam faktor '
            r'kvar, så det finns inget mer att bryta ut</p>(<div class="facit-matte">.*?</div>)',
            r'\1</p>\2<p>Termerna i parentesen har ingen gemensam faktor kvar, så det finns inget mer att bryta ut.</p>')


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def _rader(s):
    """Dela rader med \\qquad i display-matematik och korta kontrollrubriken."""
    for m in re.finditer(r'\\qquad', s):
        fore = s[:m.start()]
        assert fore.rfind(r'\[') > fore.rfind(r'\]'), 'qquad utanför display-matematik'
    s = re.sub(r'\\qquad\s*', lambda _: RAD, s)
    s = re.sub(KONTROLL[0], KONTROLL[1], s)
    assert 'inget mer att bryta ut</p>' not in s.replace('bryta ut.</p>', '')
    return s


def form(g):
    """Formändringen ovan för en uppgift med eller utan delkort."""
    if not g.get('spelDelar'):
        return dict(s=_rader(g['s']))
    nya = [_rader(d['s']) for d in g['spelDelar']]
    return dict(s=delad(nya), delar=[dict(s=n) for n in nya])


def behover_form(g):
    return any(_rader(d['s']) != d['s'] for d in [g] + (g.get('spelDelar') or []))


# Utbrytning och tolkning.

def u_1_26(g):
    har(g, r'Rektangeln har arean \(6x+24\) cm² och ena sidan är 6 cm.')
    return enkel([
        li(r'Bryt ut 6 ur arean: \(24=6\cdot4\)', mt(r'6x+24=6(x+4)')),
        li('Arean är ena sidan gånger den andra', p(r'Den ena sidan är 6 cm, så den andra är \(x+4\) cm. Den är positiv när '
                                                     r'\(x\gt-4\).')),
    ], r'\(x+4\) cm')


def u_1_27(g):
    har(g, r'Bryt ut 3x ur 12x² − 9x.')
    return enkel([
        li(r'Dividera varje term med \(3x\)', mt(r'\frac{12x^2}{3x}=4x'), mt(r'\frac{-9x}{3x}=-3')),
        li('Skriv som produkt och kontrollera', mt(r'12x^2-9x=3x(4x-3)'), p(r'I parentesen står \(4x-3\).')),
    ], r'\(4x-3\)')


def u_1_28(g):
    har(g, r'Uttrycken är \(A=30x^2-45x\) och \(B=20x^2-30x\).')
    return enkel([
        li(r'Bryt ut \(15x\) ur \(A\) och \(10x\) ur \(B\)', mt(r'A=15x(2x-3)'), mt(r'B=10x(2x-3)')),
        li(r'Förkorta med de gemensamma faktorerna \(5x\) och \((2x-3)\)', mt(r'\frac AB=\frac{15x(2x-3)}{10x(2x-3)}=\frac32')),
        li('Kvoten är inte definierad där nämnaren är noll', mt(r'10x(2x-3)=0'), mt(r'x=0\ \text{eller}\ x=\frac32')),
    ], r'a) \(A=15x(2x-3)\), \(B=10x(2x-3)\) b) \(\frac AB=\frac32\) c) \(x=0\) och \(x=\frac32\)')


def u_1_88(g):
    har(g, r'I likheten \(18x^2+6x=6x(3x+1)\), vad är den utbrutna faktorn?')
    return enkel([
        li('Den utbrutna faktorn står framför parentesen', mt(r'6x(3x+1)'),
           p(r'Både talet 6 och bokstaven \(x\) har brutits ut.')),
        li('Kontroll: multiplicera in', mt(r'6x\cdot3x+6x\cdot1=18x^2+6x')),
    ], r'\(6x\)')


def u_1_89(g):
    har(g, r'Leila skriver \(24x^2y+18xy^2=6xy(4x+3y).\)')
    return enkel([
        li(r'Multiplicera in \(6xy\)', mt(r'6xy\cdot4x=24x^2y'), mt(r'6xy\cdot3y=18xy^2'), p('Likheten stämmer.')),
        li('Finns det någon gemensam faktor kvar i parentesen?',
           p(r'4 och 3 har ingen gemensam faktor större än 1, och \(4x\) och \(3y\) har ingen gemensam bokstav. '
             r'Uttrycket är faktoriserat så långt som möjligt.')),
    ], 'Ja, faktoriseringen är rätt och kan inte drivas längre.')


def u_1_91(g):
    har(g, r'En rektangel har arean 15x + 25 cm² och ena sidan 5 cm.')
    return enkel([
        li('Bryt ut 5 ur arean: den andra sidan är det som står i parentesen', mt(r'15x+25=5(3x+5)'),
           p(r'Den andra sidan är \(3x+5\) cm.')),
        li('Omkretsen är två gånger varje sida', mt(r'2\cdot5+2(3x+5)'), mt(r'=10+6x+10=6x+20')),
    ], r'\(6x+20\) cm')


def u_1_92(g):
    har(g, r'Uttrycket 18x + 24 kan skrivas som d(ax + b)')
    return enkel([
        li(r'\(d\) måste dela både 18 och 24', p('Delare till 18: 1, 2, 3, 6, 9, 18. Delare till 24: 1, 2, 3, 4, 6, 8, 12, 24.')),
        li('Gemensamma delare', p(r'1, 2, 3 och 6. Till exempel ger \(d=6\) uttrycket \(6(3x+4)\).')),
    ], '4')


def u_1_93(g):
    har(g, r'är delbart med 6 för varje heltal')
    return enkel([
        li(r'Bryt ut \(n\)', mt(r'n^3+3n^2+2n=n(n^2+3n+2)')),
        li(r'Faktorisera parentesen: \(1\cdot2=2\) och \(1+2=3\)', mt(r'n(n+1)(n+2)')),
        li('Tre heltal i följd', p('Bland tre tal som följer efter varandra är minst ett jämnt och precis ett delbart med 3. '
                                   'Produkten är därför delbar med både 2 och 3, alltså med 6. Det gäller även för negativa '
                                   'tal och noll.')),
    ], r'\(n(n+1)(n+2)\) är en produkt av tre heltal i följd och därför delbar med 6.')


def u_1_95(g):
    har(g, r'Bestäm alla heltal \(n\) som samtidigt uppfyller följande två villkor')
    return enkel([
        li('Första villkoret: bryt ut 6', mt(r'12n+18=6(2n+3)'),
           p(r'Produkten är delbar med 30 när \(2n+3\) är delbart med 5. Eftersom \(2n+3=2(n-1)+5\) gäller det när '
             r'\(n-1\) är delbart med 5.')),
        li('Andra villkoret: bryt ut 7', mt(r'14n+7=7(2n+1)'),
           p(r'Produkten är delbar med 21 när \(2n+1=2(n-1)+3\) är delbart med 3, alltså när \(n-1\) är delbart med 3.')),
        li(r'Båda villkoren: \(n-1\) delbart med 15', mt(r'n=15k+1,\ k\ \text{heltal}')),
        li('Kontroll', mt(r'12(15k+1)+18=30(6k+1)'), mt(r'14(15k+1)+7=21(10k+1)')),
    ], r'\(n=15k+1\), där \(k\) är ett heltal.')


def u_1_96(g):
    har(g, r'I vilket alternativ är uttrycket \(16x^2+12x\) korrekt faktoriserat så långt som möjligt?')
    return enkel([
        li(r'Största gemensamma faktorn: 4 och \(x\)', mt(r'16x^2+12x=4x(4x+3)')),
        li(r'Ingen gemensam faktor kvar i \(4x+3\)',
           p('De andra alternativen ger också rätt produkt, men har en gemensam faktor kvar i parentesen.')),
    ], r'\(4x(4x+3)\)')


def u_1_157(g):
    har(g, r'Vilken beräkning visar att 3x(3x + 2) är lika med 9x² + 6x för alla x?')
    return enkel([
        li(r'Multiplicera \(3x\) med båda termerna', mt(r'3x\cdot3x+3x\cdot2')),
        li(r'\(x\cdot x=x^2\)', mt(r'9x^2+6x'), p(r'Beräkningen gäller för alla \(x\), inte bara för ett prövat värde.')),
    ], r'\(3x(3x+2)=3x\cdot3x+3x\cdot2=9x^2+6x\)')


def u_1_158(g):
    har(g, r'Vilket alternativ är en korrekt faktorisering av \(6x+18\)?')
    return enkel([
        li(r'Båda termerna innehåller 6: \(18=6\cdot3\)', mt(r'6x+18=6(x+3)')),
        li('Kontrollera alternativen genom att multiplicera in', p(r'De andra alternativen ger \(6x+54\) och \(6x+108\).')),
    ], r'\(6(x+3)\)')


def u_1_159(g):
    har(g, r'Sam skriver 12x + 8 = 4(3x + 8).')
    return enkel([
        li('Multiplicera in för att hitta felet', mt(r'4(3x+8)=12x+32')),
        li(r'Konstanten ska delas med 4: \(8\div4=2\)', mt(r'12x+8=4(3x+2)')),
    ], 'Åttan ska delas med 4, så parentesen blir 3x + 2.')


def u_1_163(g):
    har(g, r'Visa att produkten \((n^2-n)(n^2+n)\) är delbar med 12')
    return enkel([
        li(r'Bryt ut \(n\) ur båda parenteserna', mt(r'n(n-1)\cdot n(n+1)=n^2(n-1)(n+1)')),
        li(r'Faktorn 3: \(n-1\), \(n\) och \(n+1\) är tre heltal i följd', p('Ett av dem är delbart med 3.')),
        li('Faktorn 4: dela upp i jämna och udda n',
           p(r'Om \(n\) är jämnt är \(n^2\) delbart med 4. Om \(n\) är udda är både \(n-1\) och \(n+1\) jämna, så deras '
             r'produkt är delbar med 4.')),
        li('Slutsats', p('Produkten är delbar med både 3 och 4 och därför med 12, även för noll och negativa heltal.')),
    ], 'Produkten är delbar med 12 för varje heltal n.')


def u_1_166(g):
    har(g, r'För heltal \(n\) är \(E_n=18n+30\).')
    return enkel([
        li('Bryt ut 6', mt(r'18n+30=6(3n+5)')),
        li(r'Delbart med 12 när \(3n+5\) är jämnt', p(r'\(3n\) är udda när \(n\) är udda, och udda plus 5 är jämnt. När '
                                                     r'\(n\) är jämnt är \(3n+5\) udda.')),
        li(r'Svaret: alla udda \(n\)', mt(r'n=2k+1'), mt(r'18(2k+1)+30=36k+48=12(3k+4)')),
    ], r'\(n=2k+1\), där \(k\) är ett heltal.')


def u_1_258(g):
    har(g, r'Sixten bryter ut 3 ur 18x + 30 och får 3(6x + 10).')
    return enkel([
        li('Är svaret rätt? Multiplicera in', mt(r'3(6x+10)=18x+30'), p('Likheten stämmer.')),
        li('Är det den största faktorn? Titta i parentesen', p(r'\(6x+10\) har den gemensamma faktorn 2 kvar, så den största '
                                                               r'gemensamma faktorn är \(3\cdot2=6\).'), mt(r'18x+30=6(3x+5)')),
    ], r'Svaret är rätt men inte fullständigt. Den största gemensamma faktorn är 6: \(6(3x+5)\).')


def u_1_261(g):
    har(g, r'Bryt ut en faktor ur −14x² + 21x så att den första termen i parentesen blir 2x.')
    return enkel([
        li(r'Vilken faktor gånger \(2x\) ger \(-14x^2\)?', mt(r'-7x\cdot2x=-14x^2')),
        li(r'Andra termen: \(-7x\) gånger vad ger \(21x\)?', mt(r'-7x\cdot(-3)=21x')),
        li('Skriv som produkt', mt(r'-14x^2+21x=-7x(2x-3)')),
    ], r'\(-7x(2x-3)\)')


def u_1_265(g):
    har(g, r'Vilken kontroll visar att 15a − 25 = 5(3a − 5) är en identitet?')
    return enkel([
        li('Multiplicera in femman i båda termerna', mt(r'5\cdot3a+5\cdot(-5)=15a-25')),
    ], r'\(5(3a-5)=15a-25\)')


def u_1_267(g):
    har(g, r'Varför är 18n + 30 delbart med 6 för varje heltal n?')
    return enkel([
        li('Bryt ut 6', mt(r'18n+30=6(3n+5)')),
        li(r'\(3n+5\) är ett heltal', p('Talet är sex gånger ett heltal och därför delbart med 6.')),
    ], 'Det är 6(3n + 5), där 3n + 5 alltid är ett heltal.')


def u_1_405(g):
    har(g, r'Två uttryck är A = 12x + 18 och B = 2x + 3.')
    return enkel([
        li(r'Bryt ut 6 ur \(A\)', mt(r'A=6(2x+3)=6B')),
        li(r'\(B\neq0\) när \(x\neq-1{,}5\)', mt(r'\frac AB=6')),
    ], r'\(k=6\)')


def u_1_435(g):
    har(g, r'Det gäller att 5a(x − 2) + 3(x − 2) = 0.')
    return enkel([
        li(r'Bryt ut den gemensamma faktorn \(x-2\)', mt(r'(x-2)(5a+3)=0')),
        li(r'Med \(a=1\) är den andra faktorn 8', mt(r'8(x-2)=0'), mt(r'x=2')),
    ], r'\(x=2\)')


def u_1_436(g):
    har(g, r'Faktorisera 2x³ − 8x fullständigt med heltalskoefficienter.')
    return enkel([
        li(r'Bryt ut \(2x\)', mt(r'2x^3-8x=2x(x^2-4)')),
        li(r'Konjugatregeln: \(x^2-4=(x-2)(x+2)\)', mt(r'2x(x-2)(x+2)')),
        li('Tecken nära noll', p(r'För \(-2\lt x\lt0\) har faktorerna tecknen −, − och +, så produkten är positiv. För '
                                 r'\(0\lt x\lt2\) är tecknen +, − och +, så produkten är negativ. Uttrycket byter tecken vid 0.')),
        li('Positiva x', p(r'Uttrycket är negativt för \(0\lt x\lt2\), noll vid \(x=2\) och positivt för \(x\gt2\).')),
    ], r'\(2x(x-2)(x+2)\). Uttrycket byter tecken vid 0 och är negativt för \(0\lt x\lt2\).')


def u_1_437(g):
    har(g, r'Lös ekvationen 6x² = 9x')
    return enkel([
        li(r'Samla allt i vänsterledet och bryt ut \(3x\)', mt(r'6x^2-9x=0'), mt(r'3x(2x-3)=0')),
        li('En produkt är noll när någon faktor är noll', mt(r'3x=0\ \Rightarrow\ x=0'), mt(r'2x-3=0\ \Rightarrow\ x=1{,}5')),
        li('Kontroll', p(r'\(x=0\) ger \(0=0\) och \(x=1{,}5\) ger \(13{,}5=13{,}5\). Att dividera med \(x\) direkt skulle '
                         r'tappa lösningen 0.')),
    ], r'\(3x(2x-3)\), \(x=0\) och \(x=1{,}5\)')


def u_1_910(g):
    har(g, r'Vilket är det största tal som både 6 och 9 är jämnt delbara med?')
    return enkel([
        li('Delarna till 6 och 9', p('6: 1, 2, 3, 6. 9: 1, 3, 9.')),
        li('Den största gemensamma delaren', p('De gemensamma är 1 och 3.')),
    ], '3')


# Egna ledtrådar. Formändringen görs också i dessa uppgifter.

def _lt(g, text):
    return sla_ihop(form(g), dict(ledtrad=p(text)))


def u_1_1044(g):
    har(g, r'Faktorisera \(6x+18\)')
    return _lt(g, 'Går 18 att dela med 6?')


def u_1_1045(g):
    har(g, r'Faktorisera \(8a-12\)')
    return _lt(g, 'Vilket är det största tal som både 8 och 12 är delbara med?')


def u_1_1046(g):
    har(g, r'Faktorisera \(x^2+7x\)')
    return _lt(g, r'Talen 1 och 7 har ingen gemensam faktor. Vilken bokstav finns i båda termerna, och i vilken potens?')


def u_1_1047(g):
    har(g, r'Faktorisera \(15y+10\)')
    return _lt(g, 'Vilket är det största tal som både 15 och 10 är delbara med?')


def u_1_1048(g):
    har(g, r'Faktorisera \(12x^2-4x\)')
    return _lt(g, r'Vilket tal delar både 12 och 4, och vilken bokstav finns i båda termerna?')


def u_1_1049(g):
    har(g, r'Faktorisera \(9b-9\)')
    return _lt(g, r'Båda termerna innehåller 9. Vad blir kvar av \(-9\) när du delar med 9?')


def u_1_1690(g):
    har(g, r'Bryt ut största möjliga faktor ur \(3x^{2}-x\).')
    return _lt(g, r'Vilken bokstav finns i båda termerna? Vad blir kvar av \(-x\) när du bryter ut den?')


def u_1_1699(g):
    har(g, r'Bryt ut största möjliga faktor ur \(x^{2}-7x\).')
    return _lt(g, r'Vilken bokstav finns i båda termerna, och vad blir kvar av \(-7x\) när du bryter ut den?')


def u_1_1704(g):
    har(g, r'Bryt ut största möjliga faktor ur \(ab+ab^{2}\).')
    return _lt(g, r'Varje bokstav finns i båda termerna. Vilken är den lägsta potensen av \(b\)?')


def u_1_1813(g):
    har(g, r'Faktorisera \(3x^2y-9xy\) så långt som möjligt.')
    return _lt(g, r'Vilket är det största tal som 3 och 9 är delbara med? Vilka bokstäver finns i båda termerna?')


def u_1_1859(g):
    har(g, r'Faktorisera \(6x^2y-9xy\) så långt som möjligt.')
    return _lt(g, r'Börja med det största tal som 6 och 9 är delbara med. Vilken bokstav finns sedan i båda termerna?')


def _delar(g, **lt):
    return sla_ihop(form(g), lt_delar(g, **lt))


def u_1_1688(g):
    har(g, r'\(6x^{2}+9x\)')
    return _delar(g, b=r'Talen 1 och 5 har ingen gemensam faktor. Vilken bokstav finns i båda termerna, och i vilken potens?',
                  c=r'Vilket är det största tal som både 6 och 9 är delbara med? Vilken potens av \(x\) finns i båda termerna?')


def u_1_1693(g):
    har(g, r'\(x^{3}-4x^{2}\)')
    return _delar(g, b=r'Vilken bokstav finns i båda termerna, och vilken är dess lägsta potens där?')


def u_1_1694(g):
    har(g, r'\(6ab+9a\)')
    return _delar(g, a=r'Vilket är det största tal som både 6 och 9 är delbara med? Finns \(b\) i båda termerna?')


def u_1_1702(g):
    har(g, r'\(-6x^{2}-9x\)')
    return _delar(g, b='Vilket är det största tal som 6 och 9 är delbara med? Båda termerna är negativa, så bryt ut en negativ faktor.')


ANDRINGAR = andringar(globals())

# Övriga uppgifter i området som bara behöver formändringen.
_src = (Path(__file__).parent.parent / FIL).read_text(encoding='utf-8')
for _g in json.loads(_src[_src.index('['):_src.rindex(']') + 1]):
    if _g['omr'] == OMR and _g['id'] not in ANDRINGAR and behover_form(_g):
        ANDRINGAR[_g['id']] = form

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
