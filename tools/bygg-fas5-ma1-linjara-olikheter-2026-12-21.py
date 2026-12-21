r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `linjara_olikheter` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker får steglistor, och mallrubrikerna ”Gör samma sak i båda leden”, ”Samla
  variabeltermerna för sig och konstanterna för sig” och ”Multiplicera in faktorn i varje term i parentesen” byts mot
  rubriker som säger vad som görs i just den olikheten. Där tecknet vänds står det i rubriken (”Dela med −3: tecknet
  vänds”) i stället för den allmänna regeln.
- Rått `<` och `>` i formler skrivs `\lt` och `\gt`. I 1.278 och 1.280 försvann formeln och svaret i webbläsaren, eftersom
  `<x` lästes som en tagg.
- Den delade ledtråden i 1.1070–1.1075 byts mot egna.
- Rader med `\qquad` i 1.951 och 1.958 delas.
- ”han”, ”hon”, ”hans”, ”hennes” och ”eleven” blir namnen i 1.60, 1.66, 1.245, 1.247, 1.956 och 1.958.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-linjara-olikheter-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'linjara_olikheter'
RAD = r'\]</div><div class="facit-matte">\['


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


# Lösa linjära olikheter: ett eller två steg.

def u_1_07(g):
    har(g, r'Lös \(8-x\le2\).')
    return enkel([
        li(r'Subtrahera 8 från båda leden', mt(r'-x\le-6')),
        li(r'Multiplicera med −1: tecknet vänds', mt(r'x\ge6'),
           p(r'Alternativ: addera \(x\) och subtrahera 2 i båda leden, så får du \(6\le x\) utan att vända tecknet.')),
    ], r'\(x\ge6\)')


def u_1_61(g):
    har(g, r'Lös \(7x-2>3x+10\).')
    return enkel([
        li(r'Subtrahera \(3x\) från båda leden', mt(r'4x-2\gt10')),
        li(r'Addera 2 och dela med 4', mt(r'4x\gt12'), mt(r'x\gt3'),
           p(r'Vid \(x=3\) är båda leden 19, och likhet räcker inte.')),
    ], r'\(x\gt3\)')


def u_1_62(g):
    har(g, r'Lös \(4-3(2x-1)\le13\).')
    return enkel([
        li(r'Multiplicera in −3 i parentesen', mt(r'4-6x+3\le13'), mt(r'7-6x\le13')),
        li(r'Subtrahera 7', mt(r'-6x\le6')),
        li(r'Dela med −6: tecknet vänds', mt(r'x\ge-1'),
           p(r'Kontroll: vid \(x=-1\) är vänsterledet \(4-3\cdot(-3)=13\).')),
    ], r'\(x\ge-1\)')


def u_1_63(g):
    har(g, r'Lös \(4x-3<17\).')
    return enkel([li(r'Addera 3 till båda leden', mt(r'4x\lt20')), li(r'Dela med 4', mt(r'x\lt5'))], r'\(x\lt5\)')


def u_1_65(g):
    har(g, r'Lös \(9x+2<2\).')
    return enkel([li(r'Subtrahera 2 från båda leden', mt(r'9x\lt0')), li(r'Dela med 9', mt(r'x\lt0'))], r'\(x\lt0\)')


def u_1_127(g):
    har(g, r'Lös \(7x+4<-10\).')
    return enkel([
        li(r'Subtrahera 4 från båda leden', mt(r'7x\lt-14')),
        li(r'Dela med det positiva talet 7: tecknet står kvar', mt(r'x\lt-2'),
           p(r'Att högerledet är negativt spelar ingen roll. Det är talet man delar med som avgör.')),
    ], r'\(x\lt-2\)')


def u_1_129(g):
    har(g, r'Lös \(-5x>20\).')
    return enkel([
        li(r'Dela med −5: tecknet vänds', mt(r'x\lt-4')),
        li(r'Kontroll med två tal', p(r'\(x=-5\) ger \(25\gt20\), som stämmer. \(x=0\) ger \(0\gt20\), som inte stämmer.')),
    ], r'\(x\lt-4\)')


def u_1_131(g):
    har(g, r'Lös \(-4(x+1)\ge12\).')
    return enkel([
        li(r'Dela båda leden med −4: tecknet vänds', mt(r'x+1\le-3')),
        li(r'Subtrahera 1', mt(r'x\le-4')),
    ], r'\(x\le-4\)')


def u_1_133(g):
    har(g, r'Lös \(x+7\ge1\).')
    return enkel([li(r'Subtrahera 7 från båda leden', mt(r'x\ge1-7'), mt(r'x\ge-6'))], r'\(x\ge-6\)')


def u_1_192(g):
    har(g, r'Lös \(x/2\ge7\).')
    return enkel([
        li(r'Multiplicera båda leden med det positiva talet 2', mt(r'x\ge14'),
           p(r'Multiplikation med ett positivt tal behåller olikhetens riktning.')),
    ], r'\(x\ge14\)')


def u_1_221(g):
    har(g, r'bevarar exakt samma lösningar?')
    return enkel([
        li(r'Dela båda leden med det positiva talet 3', mt(r'2-x\le3'),
           p(r'Tecknet står kvar eftersom 3 är positivt, så lösningarna är desamma. Båda leden ska delas, även 9.')),
        li(r'Lös vidare för att se lösningarna', mt(r'-x\le1'), mt(r'x\ge-1')),
    ], r'\(2-x\le3\)')


def u_1_236(g):
    har(g, r'Lös \(3x+5<20\).')
    return enkel([li(r'Subtrahera 5 från båda leden', mt(r'3x\lt15')), li(r'Dela med 3', mt(r'x\lt5'))], r'\(x\lt5\)')


def u_1_237(g):
    har(g, r'Lös \(4x-7\ge9\).')
    return enkel([li(r'Addera 7 till båda leden', mt(r'4x\ge16')), li(r'Dela med 4', mt(r'x\ge4'))], r'\(x\ge4\)')


def u_1_239(g):
    har(g, r'Lös \(5x+2\le3x+14\).')
    return enkel([li(r'Subtrahera \(3x\) och 2 från båda leden', mt(r'2x\le12')), li(r'Dela med 2', mt(r'x\le6'))],
                 r'\(x\le6\)')


def u_1_240(g):
    har(g, r'Lös \(7-3x\le16\).')
    return enkel([li(r'Subtrahera 7 från båda leden', mt(r'-3x\le9')),
                  li(r'Dela med −3: tecknet vänds', mt(r'x\ge-3'))], r'\(x\ge-3\)')


def u_1_241(g):
    har(g, r'Lös \(2(x+4)>14\).')
    return enkel([li(r'Dela båda leden med 2', mt(r'x+4\gt7')), li(r'Subtrahera 4', mt(r'x\gt3'))], r'\(x\gt3\)')


def u_1_243(g):
    har(g, r'Lös \(3(x-2)<2x+5\).')
    return enkel([li(r'Multiplicera in 3', mt(r'3x-6\lt2x+5')),
                  li(r'Subtrahera \(2x\) och addera 6', mt(r'x\lt11'))], r'\(x\lt11\)')


def u_1_244(g):
    har(g, r'Lös \(4(2x-1)\ge3x+11\).')
    return enkel([li(r'Multiplicera in 4', mt(r'8x-4\ge3x+11')),
                  li(r'Subtrahera \(3x\) och addera 4', mt(r'5x\ge15')), li(r'Dela med 5', mt(r'x\ge3'))], r'\(x\ge3\)')


def u_1_1070(g):
    har(g, r'Lös \(2x+3>11\).')
    return enkel([li(r'Subtrahera 3 från båda leden', mt(r'2x\gt8')), li(r'Dela med 2', mt(r'x\gt4'))], r'\(x\gt4\)',
                 ledtrad=r'Vilket tal ska bort från vänsterledet först?')


def u_1_1071(g):
    har(g, r'Lös \(x-7\le2\).')
    return enkel([li(r'Addera 7 till båda leden', mt(r'x\le9'))], r'\(x\le9\)',
                 ledtrad=r'Vilken operation tar bort −7 i vänsterledet?')


def u_1_1072(g):
    har(g, r'Lös \(5x\ge-15\).')
    return enkel([li(r'Dela med det positiva talet 5: tecknet står kvar', mt(r'x\ge-3'))], r'\(x\ge-3\)',
                 ledtrad=r'Ändras tecknet när du delar med ett positivt tal, även om högerledet är negativt?')


def u_1_1073(g):
    har(g, r'Lös \(-3x<12\).')
    return enkel([li(r'Dela med −3: tecknet vänds', mt(r'x\gt-4'), p(r'Kontroll: \(x=0\) ger \(0\lt12\), som stämmer.'))],
                 r'\(x\gt-4\)', ledtrad=r'Vad händer med olikhetstecknet när du delar båda leden med −3?')


def u_1_1074(g):
    har(g, r'Lös \(4x-1\le2x+9\).')
    return enkel([li(r'Subtrahera \(2x\) och addera 1', mt(r'2x\le10')), li(r'Dela med 2', mt(r'x\le5'))],
                 r'\(x\le5\)', ledtrad=r'Samla x-termerna i vänsterledet och talen i högerledet.')


def u_1_1075(g):
    har(g, r'Lös \(6-2x>0\).')
    return enkel([li(r'Subtrahera 6 från båda leden', mt(r'-2x\gt-6')),
                  li(r'Dela med −2: tecknet vänds', mt(r'x\lt3'))], r'\(x\lt3\)',
                 ledtrad=r'Du kan också addera \(2x\) i båda leden. Vilket sätt ger en positiv x-term?')


def u_1_278(g):
    har(g, r'Lös \(-2<x+3\le7\).')
    return enkel([li(r'Subtrahera 3 i alla tre led', mt(r'-2-3\lt x\le7-3'), mt(r'-5\lt x\le4'))],
                 r'\(-5\lt x\le4\)')


def u_1_279(g):
    har(g, r'Lös \(1\le2x-3<9\).')
    return enkel([li(r'Addera 3 i alla tre led', mt(r'4\le2x\lt12')), li(r'Dela alla led med 2', mt(r'2\le x\lt6'))],
                 r'\(2\le x\lt6\)')


def u_1_280(g):
    har(g, r'Lös \(-7<3x+2\le11\).')
    return enkel([li(r'Subtrahera 2 i alla tre led', mt(r'-9\lt3x\le9')),
                  li(r'Dela alla led med 3', mt(r'-3\lt x\le3'))], r'\(-3\lt x\le3\)')


def u_1_950(g):
    har(g, r'Vilken olikhet är sann?')
    return enkel([
        li(r'Det tal som ligger längst till höger på tallinjen är störst',
           p(r'−3 ligger närmare noll än −8, alltså till höger om −8. Ett positivt tal är alltid större än ett negativt.'),
           mt(r'-3\gt-8')),
    ], r'\(-3\gt-8\)')


def u_1_957(g):
    har(g, r'Skriv villkoret för åldern x.')
    return enkel([li(r'Den som har fyllt 18 får delta, så 18 ingår', mt(r'x\ge18'))], r'\(x\ge18\)')


def u_1_282(g):
    har(g, r'Ett tal x ligger högst 4 enheter från 3 på tallinjen.')
    return enkel([
        li(r'Fyra enheter åt båda hållen från 3', mt(r'3-4=-1'), mt(r'3+4=7')),
        li(r'Högst 4 enheter: båda gränserna ingår', mt(r'-1\le x\le7')),
    ], r'\(-1\le x\le7\)')


def u_1_59(g):
    har(g, r'Vilka tre av talen 1, 2, 3, 4 och 5 uppfyller inte')
    return enkel([
        li(r'Addera 2 och dela med 3', mt(r'3x\gt9'), mt(r'x\gt3')),
        li(r'Talen som inte uppfyller olikheten',
           p(r'4 och 5 är större än 3, men 1, 2 och 3 är det inte. Vid \(x=3\) blir vänsterledet 7, och 7 är inte '
             r'större än 7.')),
    ], r'1, 2 och 3.')


def u_1_64(g):
    har(g, r'Bestäm a så att')
    return enkel([
        li(r'Lös olikheten med a kvar', mt(r'3x\lt8+a'), mt(r'x\lt\frac{8+a}{3}')),
        li(r'Gränsen ska vara 5', mt(r'\frac{8+a}{3}=5'), mt(r'8+a=15'), mt(r'a=7')),
        li(r'Kontroll med \(a=7\)', mt(r'3x-7\lt8'), mt(r'3x\lt15\ \Rightarrow\ x\lt5')),
    ], r'\(a=7\)')


def u_1_128(g):
    har(g, r'har exakt lösningsmängden')
    return enkel([
        li(r'Multiplicera in 3 och samla x-termerna i vänsterledet', mt(r'ax+4\le3x-6'), mt(r'(a-3)x\le-10')),
        li(r'Lösningen \(x\ge5\) kräver att tecknet vänds',
           p(r'Tecknet vänds bara när man delar med ett negativt tal, så \(a-3\lt0\), alltså \(a\lt3\).'),
           mt(r'x\ge\frac{-10}{a-3}')),
        li(r'Gränsen ska vara 5', mt(r'\frac{-10}{a-3}=5'), mt(r'a-3=-2'), mt(r'a=1'),
           p(r'\(a=1\) uppfyller \(a\lt3\), så både gränsen och riktningen stämmer.')),
        li(r'Kontroll med \(a=1\)', mt(r'x+4\le3x-6'), mt(r'10\le2x\ \Rightarrow\ x\ge5')),
    ], r'\(a=1\)')


def u_1_130(g):
    har(g, r'Bestäm minsta möjliga värdet av')
    return enkel([
        li(r'Termen \(4x\) är minst när x är minst', mt(r'x\ge3\ \Rightarrow\ 4x\ge12')),
        li(r'En kvadrat är minst 0',
           p(r'\(y=0\) är tillåtet eftersom \(0\ge-2\), och då är \(y^2=0\). Med \(y=-2\) blir \(y^2=4\), som är '
             r'större.')),
        li(r'Det minsta värdet, vid \(x=3\) och \(y=0\)', mt(r'4\cdot3+0^2=12')),
    ], r'12')


def u_1_135(g):
    har(g, r'på två sätt')
    return enkel([
        li(r'Första sättet: dela med −4 och vänd tecknet', mt(r'-4x\le12'), mt(r'x\ge-3')),
        li(r'Andra sättet: addera \(4x\) så att x-termen blir positiv', mt(r'3\le15+4x'), mt(r'-12\le4x'),
           mt(r'-3\le x')),
        li(r'Båda sätten ger samma villkor',
           p(r'\(-3\le x\) och \(x\ge-3\) betyder samma sak. Varje steg behåller lösningarna när tecknet vänds vid '
             r'division med ett negativt tal, så svaren måste bli lika.')),
    ], r'\(x\ge-3\) med båda sätten.')


def u_1_136(g):
    har(g, r'för alla reella a')
    return enkel([
        li(r'Om \(a\gt2\): faktorn \(a-2\) är positiv och tecknet står kvar', mt(r'x\lt1')),
        li(r'Om \(a\lt2\): faktorn är negativ och tecknet vänds', mt(r'x\gt1')),
        li(r'Om \(a=2\): båda leden blir 0', mt(r'0\lt0'), p(r'Det är falskt, så ingen lösning finns.')),
        li(r'Med \(\le\) i stället för \(\lt\)',
           p(r'Då blir svaren \(x\le1\) för \(a\gt2\) och \(x\ge1\) för \(a\lt2\). För \(a=2\) blir det \(0\le0\), '
             r'som är sant, så alla reella x är lösningar.')),
    ], r'\(a\gt2\): \(x\lt1\). \(a\lt2\): \(x\gt1\). \(a=2\): ingen lösning. Med \(\le\) blir det \(x\le1\), '
       r'\(x\ge1\) respektive alla x.')


def u_1_211(g):
    har(g, r'gäller för alla x i intervallet')
    return enkel([
        li(r'Samla x-termerna i vänsterledet', mt(r'(a-1)x\le4')),
        li(r'Ett linjärt uttryck är störst i en ändpunkt',
           p(r'\((a-1)x\) är linjärt i x. Gäller olikheten i båda ändpunkterna \(x=-2\) och \(x=4\), gäller den i '
             r'hela intervallet.')),
        li(r'Ändpunkten \(x=4\)', mt(r'4(a-1)\le4\ \Rightarrow\ a\le2')),
        li(r'Ändpunkten \(x=-2\)', mt(r'-2(a-1)\le4\ \Rightarrow\ a\ge-1')),
        li(r'Båda villkoren behövs och räcker', mt(r'-1\le a\le2'),
           p(r'Bryter a mot ett av villkoren är olikheten falsk i den ändpunkten.')),
    ], r'\(-1\le a\le2\)')


# Olikheter i vardagsproblem.

def u_1_58(g):
    har(g, r'Hur många åk kan du som mest köpa?')
    return enkel([
        li(r'Det som finns kvar till åken efter inträdet', mt(r'300-90=210\,\mathrm{kr}')),
        li(r'Åken får kosta högst 210 kr', p(r'Kalla antalet åk \(x\).'), mt(r'35x\le210'), mt(r'x\le6')),
        li(r'Kontroll: sex och sju åk', mt(r'90+6\cdot35=300\,\mathrm{kr}'), mt(r'90+7\cdot35=335\,\mathrm{kr}')),
    ], r'6 åk.')


def u_1_60(g):
    har(g, r'Mira har fått 12 och 17 poäng på två prov.')
    return enkel([
        li(r'Medelvärdet av de tre proven', p(r'Kalla poängen på det tredje provet \(x\).'),
           mt(r'\frac{12+17+x}{3}=\frac{29+x}{3}')),
        li(r'Minst 15 men mindre än 18', mt(r'15\le\frac{29+x}{3}\lt18')),
        li(r'Multiplicera alla led med 3 och subtrahera 29', mt(r'45\le29+x\lt54'), mt(r'16\le x\lt25')),
        li(r'Poängen är ett heltal',
           p(r'Den lägsta poängen är 16 och den högsta 24. Med 25 poäng blir medelvärdet precis 18, och det är inte '
             r'tillåtet.')),
    ], r'Lägst 16 och högst 24 poäng.',
        t=_t(g, ('kan hon få ett helt antal', 'kan Mira få ett helt antal'), ('poäng hon kan få', 'poäng Mira kan få')))


def u_1_132(g):
    har(g, r'Hur många deltagare kan det som minst och som mest vara?')
    return enkel([
        li(r'A är billigare än B', mt(r'90+6x\lt30+9x'), mt(r'60\lt3x\ \Rightarrow\ x\gt20')),
        li(r'A kostar högst 270 kr', mt(r'90+6x\le270\ \Rightarrow\ x\le30')),
        li(r'B kostar högst 270 kr', mt(r'30+9x\le270'), mt(r'9x\le240\ \Rightarrow\ x\le26{,}7')),
        li(r'Alla villkor gäller, och antalet är ett heltal',
           p(r'Antalet deltagare är 21–26. Vid 20 deltagare kostar båda 210 kr, och vid 27 kostar B 273 kr.')),
    ], r'Minst 21 och högst 26 deltagare.')


def u_1_134(g):
    har(g, r'Hur tungt får paketet som mest vara?')
    return enkel([
        li(r'Fast avgift plus 12 kr per kilogram', p(r'Kalla massan \(m\) kg.'), mt(r'85+12m\le265')),
        li(r'Subtrahera 85 och dela med 12', mt(r'12m\le180'), mt(r'm\le15'),
           p(r'Ett paket på 15 kg kostar precis 265 kr.')),
    ], r'15 kg.')


def u_1_212(g):
    har(g, r'Bestäm den minsta och största möjliga fasta avgiften.')
    return enkel([
        li(r'Åtta varor ska rymmas i budgeten', p(r'Kalla den fasta avgiften \(f\) kr.'), mt(r'f+8\cdot28\le299'),
           mt(r'f\le75')),
        li(r'Nio varor ska inte rymmas', mt(r'f+9\cdot28\gt299'), mt(r'f\gt47')),
        li(r'Avgiften är ett helt antal kronor',
           p(r'Minsta avgiften är 48 kr och största 75 kr. Med 47 kr kostar nio varor precis 299 kr och går att köpa.')),
    ], r'Minst 48 kr och högst 75 kr.')


def u_1_214(g):
    har(g, r'Hur många biljetter måste säljas minst')
    return ers(g, _=[rub(r'Skriv vinsten och kravet', r'Vinsten är intäkten minus kostnaden'),
                     rub(r'Lös olikheten', r'Addera 1 200 och dela med det positiva talet 85'),
                     (r'<p>Addera 1 200 och dividera med det positiva talet 85:</p>', ''),
                     (r'\[85x\ge3700\quad\Rightarrow\quad x\ge\frac{3700}{85}\approx43{,}53.\]',
                      r'\[85x\ge3700' + RAD + r'x\ge\frac{3700}{85}\approx43{,}53\]')])


def u_1_283(g):
    har(g, r'Hur många hela timmar kan du som mest delta?')
    return enkel([
        li(r'Det som finns kvar efter den fasta avgiften', mt(r'350-80=270\,\mathrm{kr}')),
        li(r'Timmarna får kosta högst 270 kr', p(r'Kalla antalet timmar \(t\).'), mt(r'45t\le270'), mt(r't\le6'),
           p(r'Sex timmar kostar totalt \(80+270=350\) kr.')),
    ], r'6 timmar.')


def u_1_284(g):
    har(g, r'Hur många hela grupper om fyra personer kan som mest stiga på?')
    return enkel([
        li(r'Lediga platser', mt(r'52-19=33')),
        li(r'Grupperna får ta högst 33 platser', p(r'Kalla antalet grupper \(g\).'), mt(r'4g\le33'),
           mt(r'g\le8{,}25')),
        li(r'Bara hela grupper', p(r'Åtta grupper tar 32 platser. Nio grupper skulle behöva 36 platser.')),
    ], r'8 grupper.')


def u_1_285(g):
    har(g, r'Hur många behöver du minst lägga till?')
    return enkel([
        li(r'Varuvärdet ska bli minst 500 kr', p(r'Kalla antalet varor \(x\).'), mt(r'275+45x\ge500')),
        li(r'Subtrahera 275 och dela med 45', mt(r'45x\ge225'), mt(r'x\ge5')),
    ], r'5 varor.')


def u_1_286(g):
    har(g, r'Hur många hela timmar från klockan 9 kan batteriet som mest användas')
    return enkel([
        li(r'Minskningen per timme', mt(r'\frac{92-78}{2}=7\ \text{procentenheter}')),
        li(r'Laddningen \(t\) timmar efter klockan 9', mt(r'92-7t')),
        li(r'Minst 50 % ska vara kvar', mt(r'92-7t\ge50'), mt(r'-7t\ge-42'), mt(r't\le6'),
           p(r'Tecknet vänds vid division med −7.')),
        li(r'Kontroll: laddningen efter 6 och 7 timmar', p(r'Efter 6 timmar är den 50 % och efter 7 timmar 43 %.')),
    ], r'6 timmar, alltså till klockan 15.')


def u_1_287(g):
    har(g, r'Hur många biljetter måste säljas minst för att kassan ska nå 4 500 kr?')
    return enkel([
        li(r'Det som behövs utöver det kassan redan har', mt(r'4\,500-1\,500=3\,000\,\mathrm{kr}')),
        li(r'Biljetterna ska ge minst 3 000 kr', p(r'Kalla antalet biljetter \(x\).'), mt(r'120x\ge3\,000'),
           mt(r'x\ge25')),
    ], r'Minst 25 biljetter.')


def u_8_14(g):
    har(g, r'Hur många hela timmar kan du som mest hyra vagnen?')
    return enkel([
        li(r'Avgiften plus 18 kr per timme får vara högst 240 kr', mt(r'95+18t\le240')),
        li(r'Subtrahera 95 och dela med 18', mt(r'18t\le145'), mt(r't\le8{,}06')),
        li(r'Bara hela timmar', mt(r'95+18\cdot8=239\,\mathrm{kr}'), mt(r'95+18\cdot9=257\,\mathrm{kr}')),
    ], r'8 timmar.')


# Resonemang om olikheter.

def u_1_66(g):
    har(g, r'Elsa löser')
    return enkel([
        li(r'Vid division med −3 ska tecknet vändas', mt(r'-3x\lt12'), mt(r'x\gt-4')),
        li(r'Pröva ett tal i Elsas svar',
           p(r'\(x=-5\) uppfyller \(x\lt-4\), men \(-3\cdot(-5)=15\) är inte mindre än 12.')),
        li(r'Pröva ett tal utanför Elsas svar',
           p(r'\(x=0\) uppfyller olikheten, eftersom \(0\lt12\), men finns inte med i Elsas svar.')),
    ], r'Tecknet ska vändas vid division med −3, så lösningen är \(x\gt-4\). Till exempel \(x=-5\) ingår i Elsas svar '
       r'men uppfyller inte olikheten.',
       ledtrad=r'Vad händer med olikhetstecknet när båda leden delas med ett negativt tal? Pröva sedan \(x=-5\) i \(-3x\lt12\).')


def u_1_245(g):
    har(g, r'Han testar x = 0 och säger att testet bevisar svaret.')
    return enkel([
        li(r'Multiplicera in −2 och förenkla', mt(r'6-6x-2\gt-8'), mt(r'4-6x\gt-8')),
        li(r'Subtrahera 4 och dela med −6: tecknet vänds', mt(r'-6x\gt-12'), mt(r'x\lt2')),
        li(r'Vad Olivers test visar',
           p(r'x = 0 visar att ett tal fungerar. Det visar inte att alla tal mindre än 2 fungerar, och inte heller att '
             r'inga andra tal gör det.')),
    ], r'Svaret \(x\lt2\) är rätt, men motiveringen räcker inte. Ett enda provvärde bevisar inte hela lösningsmängden.',
        t=_t(g, ('Han testar x = 0', 'Oliver testar x = 0'),
             ('Bedöm både hans svar och hans motivering.', 'Bedöm både svaret och motiveringen.')))


def u_1_247(g):
    har(g, r'Bedöm båda delarna av hennes lösning.')
    return enkel([
        li(r'Multiplicera in −4 och förenkla', mt(r'3-4x+4\ge2x-11'), mt(r'7-4x\ge2x-11')),
        li(r'Samla x-termerna i högerledet', mt(r'18\ge6x'), mt(r'x\le3'), p(r'Olikhetslösningen är alltså rätt.')),
        li(r'Gränsen 3 ingår, eftersom tecknet är \(\le\)', p(r'Vid \(x=3\) är båda leden −5, och likhet är tillåten.')),
    ], r'Lösningen \(x\le3\) är rätt, men det största tillåtna talet är 3, inte 2.',
        t=_t(g, ('Sedan skriver hon att', 'Sedan skriver Tindra att'),
             ('Bedöm båda delarna av hennes lösning.', 'Bedöm båda delarna av Tindras lösning.')))


def u_1_956(g):
    har(g, r'Vad visar hennes prövning?')
    return enkel([
        li(r'Vad Ruts prövning visar', mt(r'2\cdot6+1=13\gt9'),
           p(r'6 är en lösning, men prövningen visar inte att inga andra tal fungerar.')),
        li(r'Subtrahera 1 och dela med det positiva talet 2', mt(r'2x\gt8'), mt(r'x\gt4')),
    ], r'Alla tal \(x\gt4\) är lösningar. Talet 6 är bara ett exempel.',
        t=_t(g, ('Vad visar hennes prövning?', 'Vad visar Ruts prövning?')))


def u_1_951(g):
    har(g, r'Malte säger')
    return dict(s=_rader(g['s']))


def u_1_958(g):
    har(g, r'Har han rätt om x är ett heltal?')
    return dict(s=_rader(g['s']),
                t=_t(g, ('Har han rätt om x är ett heltal? Har han rätt om x får vara',
                         'Har Arvid rätt om x är ett heltal? Har Arvid rätt om x får vara')))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
