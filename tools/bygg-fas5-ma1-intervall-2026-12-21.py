r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `intervall` (2026-12-21).

Ändringar:
- Rått `<` i formler i facit (till exempel `\[1<x\le7\]`) tolkades av webbläsaren som början på en tagg, så formeln och
  svaret försvann. Facit i 1.06, 1.51, 1.53, 1.54, 1.122, 1.124, 1.126, 1.226, 1.231, 1.933, 1.935, 1.936, 1.938, 1.1068
  och 1.1069 är omskrivna med `\lt` och `\gt`, och den gemensamma regelrubriken är ersatt med en rubrik för varje gräns.
- Facit som var punktlistor utan rubriker får steglistor: en gräns i taget, om gränsen ingår och det sammansatta villkoret.
- Delade ledtrådar i 1.1064–1.1069 byts mot egna.
- ”han” och ”eleven” blir namnen i 1.123, 1.227 och 1.229.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-intervall-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'intervall'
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


def tva(rub1, olikhet1, rub2, olikhet2, hela):
    """Ett dubbelt villkor: en gräns i taget och sedan båda tillsammans."""
    return [li(rub1, mt(olikhet1)), li(rub2, mt(olikhet2)), li(r'Skriv båda gränserna i en olikhet', mt(hela))]


# Skriva intervall med olikhetstecken.

def u_1_06(g):
    har(g, r'Skriv ett villkor för alla tal x som är större än 1 och högst 7.')
    return enkel(tva(r'Större än 1: gränsen 1 ingår inte', r'x\gt1', r'Högst 7: gränsen 7 ingår', r'x\le7',
                     r'1\lt x\le7'), r'\(1\lt x\le7\)')


def u_1_51(g):
    har(g, r'x är minst −5 men mindre än 2.')
    return enkel(tva(r'Minst −5: gränsen −5 ingår', r'x\ge-5', r'Mindre än 2: gränsen 2 ingår inte', r'x\lt2',
                     r'-5\le x\lt2'), r'\(-5\le x\lt2\)')


def u_1_53(g):
    har(g, r'x är större än −4 och mindre än eller lika med 6.')
    return enkel(tva(r'Större än −4: gränsen −4 ingår inte', r'x\gt-4',
                     r'Mindre än eller lika med 6: gränsen 6 ingår', r'x\le6', r'-4\lt x\le6'), r'\(-4\lt x\le6\)')


def u_1_54(g):
    har(g, r'längre än 0 timmar men högst 12 timmar')
    return enkel(tva(r'Längre än 0 timmar: 0 ingår inte', r't\gt0', r'Högst 12 timmar: precis 12 timmar går bra',
                     r't\le12', r'0\lt t\le12'), r'\(0\lt t\le12\)')


def u_1_122(g):
    har(g, r'Vilken är den största tillåtna hastigheten?')
    return enkel([
        li(r'Tecknet \(\le\) vid 70 betyder att 70 ingår', mt(r'v\le70'),
           p(r'Hastigheten får vara precis 70 m/min men inte mer.')),
    ], r'70 m/min.')


def u_1_124(g):
    har(g, r'x ligger från och med −3 till och med 5.')
    return enkel(tva(r'Från och med −3: gränsen −3 ingår', r'x\ge-3', r'Till och med 5: gränsen 5 ingår', r'x\le5',
                     r'-3\le x\le5'), r'\(-3\le x\le5\)')


def u_1_126(g):
    har(g, r'Tallinjen har en öppen punkt vid 1 och en fylld punkt vid 10.')
    return enkel(tva(r'Öppen punkt vid 1: gränsen 1 ingår inte', r'x\gt1',
                     r'Fylld punkt vid 10: gränsen 10 ingår', r'x\le10', r'1\lt x\le10'), r'\(1\lt x\le10\)')


def u_1_226(g):
    har(g, r'x är större än 2 men högst 7.')
    return enkel(tva(r'Större än 2: talet 2 är inte med', r'x\gt2', r'Högst 7: talet 7 är med', r'x\le7',
                     r'2\lt x\le7'), r'\(2\lt x\le7\)')


def u_1_230(g):
    har(g, r'Beskriv alla tal x som ligger till höger om 4 på tallinjen.')
    return enkel([
        li(r'Till höger om 4 betyder större än 4', p(r'Punkten 4 ingår inte, så tecknet blir \(\gt\).'), mt(r'x\gt4')),
        li(r'Någon övre gräns finns inte', p(r'Alla tal som är större än 4 ligger till höger om 4.')),
    ], r'\(x\gt4\)')


def u_1_231(g):
    har(g, r'x är högst −2.')
    return enkel([li(r'Högst −2 betyder −2 eller mindre', mt(r'x\le-2'))], r'\(x\le-2\)')


def u_1_933(g):
    har(g, r'Vilken beskrivning betyder att x är minst 7?')
    return enkel([
        li(r'Minst 7 betyder 7 och alla större tal', mt(r'x\ge7'),
           p(r'Med ord: x är större än eller lika med 7. Alternativen med ”mindre än” pekar åt fel håll, och '
             r'”större än men inte lika med 7” utesluter själva talet 7.')),
    ], r'x är större än eller lika med 7.')


def u_1_935(g):
    har(g, r'x är större än 5.')
    return enkel([li(r'Större än 5: gränsen 5 ingår inte', mt(r'x\gt5'))], r'\(x\gt5\)')


def u_1_936(g):
    har(g, r'x är minst 10.')
    return enkel([li(r'Minst 10 betyder 10 eller mer', mt(r'x\ge10'))], r'\(x\ge10\)')


def u_1_938(g):
    har(g, r'x är negativt.')
    return enkel([
        li(r'Negativa tal är mindre än noll, och 0 är inte negativt', mt(r'x\lt0')),
    ], r'\(x\lt0\)')


def u_1_1068(g):
    har(g, r'Vilket villkor beskriver ”x är minst 10”?')
    return enkel([
        li(r'Minst 10: talet 10 och alla större tal', mt(r'x\ge10'),
           p(r'\(x\gt10\) skulle utesluta själva talet 10, och \(x\le10\) och \(x\lt10\) pekar åt fel håll.')),
    ], r'\(x\ge10\)', ledtrad=r'Får x vara precis 10 när x är minst 10? Ska x vara större eller mindre än 10?')


def u_1_1069(g):
    har(g, r'Vilket villkor beskriver ”t är högst 3 men större än 0”?')
    return enkel(tva(r'Större än 0: gränsen 0 ingår inte', r't\gt0', r'Högst 3: gränsen 3 ingår', r't\le3',
                     r'0\lt t\le3'), r'\(0\lt t\le3\)',
                 ledtrad=r'Vilken av gränserna 0 och 3 får t vara lika med?')


def u_1_55(g):
    har(g, r'Tallinjen visar ett intervall.')
    return enkel([
        li(r'Markeringen går från 2 till 7', p(r'x ligger mellan 2 och 7.')),
        li(r'Fyllda punkter: båda gränserna ingår', mt(r'2\le x\le7')),
    ], r'\(2\le x\le7\)')


def u_1_57(g):
    har(g, r'Ett batteri får användas från och med −15 °C')
    return enkel(tva(r'Från och med −15 °C: gränsen −15 ingår', r'T\ge-15',
                     r'Upp till, men inte inklusive, 45 °C: gränsen 45 ingår inte', r'T\lt45', r'-15\le T\lt45'),
                 r'\(-15\le T\lt45\)')


def u_1_121(g):
    har(g, r'En givare fungerar när')
    return enkel([
        li(r'Vid −20 står \(\lt\): −20 ingår inte', p(r'Givaren fungerar bara vid temperaturer över −20 °C.')),
        li(r'Vid 50 står \(\le\): 50 ingår', p(r'Givaren fungerar också vid precis 50 °C.')),
    ], r'50 °C är tillåtet men inte −20 °C.')


def u_1_125(g):
    har(g, r'Vilket villkor beskriver samma tal som ”x är minst −2 och mindre än 6”?')
    return enkel([
        li(r'Översätt orden till gränser', mt(r'\text{minst }-2:\ x\ge-2'), mt(r'\text{mindre än }6:\ x\lt6')),
        li(r'Läs olikheten från höger till vänster', p(r'\(6\gt x\) betyder samma sak som \(x\lt6\).'),
           mt(r'6\gt x\ge-2')),
    ], r'\(6\gt x\ge-2\)')


def u_1_934(g):
    har(g, r'Vilket tal ligger mitt emellan 2 och 8?')
    return enkel([
        li(r'Avståndet mellan 2 och 8', mt(r'8-2=6')),
        li(r'Gå halva avståndet från 2', mt(r'2+3=5'), p(r'Det är samma sak som medelvärdet \(\frac{2+8}{2}=5\).')),
    ], r'5')


def u_1_939(g):
    har(g, r'Du har fått lösningen')
    return enkel([
        li(r'Likhetsstrecket i \(\ge\) tar med 5', p(r'Talet 5 är en lösning.')),
        li(r'Tecknet pekar mot större tal', p(r'Alla tal som är större än 5 är också lösningar.')),
    ], r'Talet 5 och alla större tal är lösningar.')


# Tal i ett intervall.

def u_1_118(g):
    har(g, r'Vilka två av talen −2, 0, 5 och 7')
    return enkel([
        li(r'Pröva gränstalen −2 och 5',
           p(r'−2 ingår inte, eftersom tecknet vid −2 är \(\lt\). 5 ingår, eftersom tecknet vid 5 är \(\le\).')),
        li(r'Pröva 0 och 7', p(r'0 ligger mellan −2 och 5. 7 är större än 5.')),
    ], r'0 och 5.')


def u_1_228(g):
    har(g, r'Vilket är det största heltal som uppfyller')
    return enkel([
        li(r'Tecknet \(\lt\) vid 1: talet 1 ingår inte', p(r'Det sökta heltalet måste vara mindre än 1.')),
        li(r'Närmaste heltal under 1', p(r'0 är mindre än 1 och större än −6, så 0 ingår.')),
    ], r'0')


def u_1_232(g):
    har(g, r'Vilka två heltal uppfyller')
    return enkel([
        li(r'Gränserna 1,5 och 3,5 är inte heltal', p(r'Heltalen mellan dem är 2 och 3. 1,5 ingår men är inget heltal.')),
        li(r'Pröva heltalen just utanför', p(r'1 är mindre än 1,5 och 4 är större än 3,5.')),
    ], r'2 och 3.')


def u_1_1064(g):
    har(g, r'Hur många heltal uppfyller')
    return enkel([
        li(r'Vid −2 står \(\lt\), så −2 ingår inte', p(r'Det första heltalet är −1.')),
        li(r'Vid 3 står \(\le\), så 3 ingår', p(r'Det sista heltalet är 3.')),
        li(r'Räkna heltalen från −1 till 3', mt(r'-1,\ 0,\ 1,\ 2,\ 3')),
    ], r'5', ledtrad=r'Vilket är det minsta heltalet som är större än −2? Får x vara 3?')


def u_1_1065(g):
    har(g, r'Hur många heltal uppfyller')
    return enkel([
        li(r'Vid 0 står \(\le\), så 0 ingår', p(r'Det första heltalet är 0.')),
        li(r'Vid 4 står \(\lt\), så 4 ingår inte', p(r'Det sista heltalet är 3.')),
        li(r'Räkna heltalen från 0 till 3', mt(r'0,\ 1,\ 2,\ 3')),
    ], r'4', ledtrad=r'Börja med 0. Vilket är det sista heltalet före 4, och får x vara 4?')


def u_1_1066(g):
    har(g, r'Hur många heltal uppfyller')
    return enkel([
        li(r'Båda gränserna har tecknet \(\le\) och ingår', p(r'Både −3 och 1 räknas med.')),
        li(r'Räkna heltalen från −3 till 1, även 0', mt(r'-3,\ -2,\ -1,\ 0,\ 1')),
    ], r'5', ledtrad=r'Båda gränserna ingår. Glöm inte noll när du räknar från −3 till 1.')


def u_1_1067(g):
    har(g, r'Vilket av talen tillhör intervallet')
    return enkel([
        li(r'Villkoret: större än 2 och högst 5', p(r'2 ingår inte, men 5 ingår eftersom tecknet vid 5 är \(\le\).')),
        li(r'Pröva alternativen mot båda gränserna',
           p(r'2 är inte större än 2, 1,9 är mindre än 2 och 5,5 är större än 5. Bara 5 uppfyller båda villkoren.')),
    ], r'5', ledtrad=r'Pröva varje tal mot båda gränserna. Får x vara lika med 2? Får x vara lika med 5?')


# Kombinera intervall och villkor.

def u_1_50(g):
    har(g, r'Trycket p i en modell ska vara minst 12 bar')
    return enkel([
        li(r'Subtrahera 4 och dela med 3 i \(3p+4\lt52\)', mt(r'3p\lt48'), mt(r'p\lt16')),
        li(r'Trycket ska också vara minst 12 bar', mt(r'p\ge12')),
        li(r'Båda villkoren gäller samtidigt', mt(r'12\le p\lt16'),
           p(r'16 bar är inte tillåtet, eftersom \(3\cdot16+4=52\) och 52 inte är mindre än 52.')),
    ], r'\(12\le p\lt16\)')


def u_1_52(g):
    har(g, r'Bestäm alla möjliga x.')
    return enkel([
        li(r'Undre gräns: det strängaste av \(x\ge-3\) och \(x\gt1\)', p(r'Tal som är större än 1 är också minst −3.'),
           mt(r'x\gt1')),
        li(r'Övre gräns: det strängaste av \(x\lt5\) och \(x\le8\)', p(r'Tal som är mindre än 5 är också högst 8.'),
           mt(r'x\lt5')),
        li(r'Talen som finns i båda intervallen', mt(r'1\lt x\lt5'),
           p(r'1 uppfyller inte det andra villkoret och 5 inte det första.')),
    ], r'\(1\lt x\lt5\)')


def u_1_235(g):
    har(g, r'Bestäm alla möjliga x.')
    return enkel([
        li(r'Undre gräns: det strängaste av \(x\gt-7\) och \(x\ge-2\)', mt(r'x\ge-2')),
        li(r'Övre gräns: det strängaste av \(x\le3\) och \(x\lt8\)', mt(r'x\le3')),
        li(r'Gränspunkterna −2 och 3 ingår i båda intervallen', mt(r'-2\le x\le3')),
    ], r'\(-2\le x\le3\)')


def u_1_233(g):
    har(g, r'Vilket är det enda möjliga värdet?')
    return enkel([
        li(r'Det första villkoret ger \(x\le1\) och det andra \(x\ge1\)',
           p(r'Intervallen möts precis vid 1, och 1 ingår i båda.')),
        li(r'Bara talet 1 uppfyller båda', mt(r'x=1'), p(r'Ett gemensamt område kan alltså bestå av en enda punkt.')),
    ], r'1')


def u_1_234(g):
    har(g, r'Vilken slutsats stämmer?')
    return enkel([
        li(r'\(x\ge5\) och \(x\lt5\) ligger på var sin sida om 5',
           p(r'Ett tal kan inte samtidigt vara minst 5 och mindre än 5.')),
        li(r'Gränsen 5 själv', p(r'5 uppfyller \(x\ge5\) men inte \(x\lt5\).')),
    ], r'Inget reellt x fungerar.')


def u_1_117(g):
    har(g, r'Finns ett minsta respektive största värde?')
    return enkel([
        li(r'y minskar när x ökar', p(r'I \(y=3-2x\) multipliceras x med −2, så ett större x ger ett mindre y.')),
        li(r'Den undre gränsen \(x=-1\) ingår', mt(r'y=3-2\cdot(-1)=5'), p(r'Det största värdet 5 uppnås.')),
        li(r'Den övre gränsen \(x=4\) ingår inte', mt(r'3-2\cdot4=-5'),
           p(r'y kommer godtyckligt nära −5 men blir aldrig −5. Något minsta värde finns därför inte.')),
        li(r'Alla möjliga y', mt(r'-5\lt y\le5')),
    ], r'\(-5\lt y\le5\). Största värdet är 5, men något minsta värde finns inte.')


def u_1_123(g):
    har(g, r'Har han rätt?')
    return enkel([
        li(r'Massor utanför området kan ligga på två sidor',
           p(r'En massa under 80 g kan inte heller mätas tillförlitligt, till exempel 50 g. Påståendet stämmer alltså '
             r'inte.')),
        li(r'Gränserna 80 g och 600 g ingår i mätområdet', p(r'Tecknen är \(\le\), så 80 och 600 ligger inom området.')),
        li(r'Alla positiva massor utanför mätområdet', mt(r'0\lt m\lt80'), p('eller'), mt(r'm\gt600')),
    ], r'Nej. Massorna utanför mätområdet är \(0\lt m\lt80\) eller \(m\gt600\).',
        t=_t(g, ('Har han rätt?', 'Har Hampus rätt?')))


def u_1_227(g):
    har(g, r'Förklara vad som är fel')
    return enkel([
        li(r'Ett tal ligger utanför intervallet om det bryter mot en av gränserna', mt(r'x\lt-3'), p('eller'),
           mt(r'x\ge5')),
        li(r'Lisas kedja kräver båda samtidigt',
           p(r'\(-3\gt x\ge5\) betyder att x är mindre än −3 och samtidigt minst 5. Inget tal uppfyller det.')),
        li(r'Gränserna byter roll i motsatsen',
           p(r'−3 ingår i det första villkoret och ingår därför inte i motsatsen. 5 ingår inte i det första villkoret '
             r'och ingår därför i motsatsen.')),
    ], r'Talen som inte uppfyller villkoret är \(x\lt-3\) eller \(x\ge5\). Lisas kedja beskriver inga tal alls, '
       r'eftersom delarna ska bindas ihop med ”eller”.')


def u_1_229(g):
    har(g, r'När stämmer påståendet och när stämmer det inte?')
    return enkel([
        li(r'Heltalen i intervallet', p(r'Heltalen 0, 1, 2, …, 12 är 13 stycken.')),
        li(r'Intervallet innehåller också tal som inte är heltal',
           p(r'Till exempel 0,5 och 0,25. Talen \(\frac12,\ \frac13,\ \frac14,\ \ldots\) ligger alla i intervallet, '
             r'så det finns oändligt många tal.')),
    ], r'Påståendet stämmer bara om Viggo menar heltal. Intervallet innehåller oändligt många tal.',
        ledtrad=r'Vilken sorts tal har Viggo räknat? Finns det andra tal mellan 0 och 12?')


def u_1_449(g):
    har(g, r'förklara vad som händer med 3 och 5')
    return enkel([
        li(r'Ta bort talen mellan 3 och 5', p(r'Det förbjudna området \(3\lt x\lt5\) innehåller inte 3 och 5.')),
        li(r'Kvar blir två delar', mt(r'2\le x\le3'), p('eller'), mt(r'5\le x\le7')),
    ], r'\(2\le x\le3\) eller \(5\le x\le7\). Både 3 och 5 är tillåtna.')


def u_1_56(g):
    har(g, r'Motivera att indelningen täcker alla a.')
    return enkel([
        li(r'I ligger helt till vänster om J', mt(r'a+3\lt4'), mt(r'a\lt1')),
        li(r'I ligger helt till höger om J', mt(r'a-2\gt8'), mt(r'a\gt10')),
        li(r'Ändpunkterna möts: exakt en gemensam punkt',
           p(r'Vid \(a=1\) är I talen \(-1\le x\le4\), som bara har 4 gemensamt med J. Vid \(a=10\) är I talen '
             r'\(8\le x\le13\), som bara har 8 gemensamt med J.')),
        li(r'Annars överlappar intervallen',
           p(r'För \(1\lt a\lt10\) har I och J en gemensam sträcka, alltså oändligt många gemensamma punkter.')),
        li(r'Fallen täcker alla a',
           p(r'Varje reellt a är mindre än 1, lika med 1, mellan 1 och 10, lika med 10 eller större än 10.')),
    ], r'Ingen gemensam punkt för \(a\lt1\) eller \(a\gt10\), exakt en för \(a=1\) eller \(a=10\) och fler än en för '
       r'\(1\lt a\lt10\).')


def u_1_119(g):
    har(g, r'Bestäm alla möjliga a')
    return enkel([
        li(r'Heltalen 1 och 4 ska ingå', mt(r'a\le1'), mt(r'2a+3\ge4\ \Leftrightarrow\ a\ge\tfrac12')),
        li(r'Grannheltalen 0 och 5 ska inte ingå', mt(r'a\gt0'), mt(r'2a+3\lt5\ \Leftrightarrow\ a\lt1')),
        li(r'Alla villkor tillsammans', mt(r'\tfrac12\le a\lt1'), p(r'Villkoren \(a\le1\) och \(a\gt0\) ingår redan.')),
        li(r'Villkoren räcker',
           p(r'För sådana a ligger vänstra gränsen mellan 0 och 1, så 1 ingår men inte 0. Högra gränsen \(2a+3\) ligger '
             r'mellan 4 och 5, så 4 ingår men inte 5. Därför ingår precis heltalen 1, 2, 3 och 4.')),
    ], r'\(\frac12\le a\lt1\)')


def u_1_447(g):
    har(g, r'Beskriv alla möjliga a och b och motivera dina villkor.')
    return enkel([
        li(r'−3 ska ingå men inte −4', mt(r'-4\lt a\le-3')),
        li(r'4 ska ingå men inte 5', mt(r'4\le b\lt5')),
        li(r'Villkoren räcker',
           p(r'Med sådana ändpunkter ingår alla heltal från −3 till 4, medan −4 och 5 ligger utanför. Villkoret '
             r'\(a\lt b\) gäller då automatiskt.')),
    ], r'\(-4\lt a\le-3\) och \(4\le b\lt5\).')


def u_1_448(g):
    har(g, r'Bestäm alla möjliga k')
    return enkel([
        li(r'Negativt k fungerar inte',
           p(r'Om \(k\lt0\) blir \(kx\) hur stort som helst när x blir allt mer negativt, till exempel för '
             r'\(x=-1\,000\).')),
        li(r'\(k=0\) fungerar', mt(r'0\cdot x=0\le6')),
        li(r'Positivt k: kx är störst vid \(x=2\)', mt(r'2k\le6'), mt(r'k\le3'),
           p(r'För \(k\gt3\) ger \(x=2\) ett motexempel, eftersom \(2k\gt6\).')),
        li(r'Alla möjliga k', mt(r'0\le k\le3')),
    ], r'\(0\le k\le3\)')


def u_1_450(g):
    har(g, r'Kan de ha exakt en gemensam punkt?')
    return enkel([
        li(r'Gemensamma punkter med öppet J',
           p(r'J:s högra gräns ska ligga till höger om 0 och dess vänstra gräns till vänster om 4.'),
           mt(r'a+2\gt0\ \text{och}\ a\lt4'), mt(r'-2\lt a\lt4')),
        li(r'Exakt en gemensam punkt är omöjlig med öppet J',
           p(r'När intervallen överlappar gör de det på en sträcka. Vid \(a=-2\) och \(a=4\) möts de bara i en '
             r'ändpunkt som inte ingår i J.')),
        li(r'Om båda ändpunkterna i J ingår', mt(r'-2\le a\le4'),
           p(r'Vid \(a=-2\) är 0 den enda gemensamma punkten och vid \(a=4\) är det 4.')),
    ], r'Med öppet J finns gemensamma punkter för \(-2\lt a\lt4\), men aldrig exakt en. Med slutet J gäller '
       r'\(-2\le a\le4\), med exakt en punkt vid \(a=-2\) och \(a=4\).')


def u_1_1555(g):
    har(g, r'Tallinjerna visar intervallen A och B.')
    return ers(g, _=[(r'\[A:\ -3\lt x\le4,\qquad B:\ -1\le x\lt 6\]', r'\[A:\ -3\lt x\le4' + RAD + r'B:\ -1\le x\lt 6\]'),
                     rub(r'Skriv intervallen', r'Läs av intervallen: en ofylld ring utesluter talet')])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
