r"""Kvalitetslyft fas 5, Ma1a kapitel 2, området `funktionsbegreppet`, första halvan: 2.01–2.95, 8.02 och 8.05
(2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker eller bara en svarsrad i delkorten (2.01, 2.04, 2.12–2.15, 2.23–2.25,
  2.56–2.62, 2.64, 2.65, 2.86, 2.88, 2.91, 2.94, 8.02 och 8.05) får steglistor. Rubrikerna säger var man läser av
  (”Gå lodrätt från \(x=2\) till grafen”, ”Rita den vågräta linjen \(y=3\)”) eller vilket värde som sätts in.
- Mallrubriken ”Sätt in x-värdet i funktionsuttrycket” säger vilket värde som sätts in (2.26, 2.87, 2.89, 2.95).
  Rader med `\quad\Rightarrow\quad` delas (2.90).
- Delkort som delade samma ledtråd får egna ledtrådar (2.12, 2.13, 2.14, 2.23, 2.24, 2.56, 2.57, 2.59, 2.60, 2.61,
  2.65, 2.86, 2.91 och 2.94). Huvudledtråden byggs av delarnas.
- Delkortet 2.94 b får raden ”Du kan använda att \(f(x)=-2x+9\).”, som andra delkort med mellanresultat.

Orden ”funktionsvärde” och ”funktionsuttryck” används inte i ny text (Ma1a, `ma1-funktionstermer-2026-12-18`).

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-funktionsbegreppet-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'funktionsbegreppet'
RAD = r'\]</div><div class="facit-matte">\['
SATT = 'Sätt in x-värdet i funktionsuttrycket'
PIL = r'\quad\Rightarrow\quad'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        x = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' ')
        return re.sub(r'\s+', ' ', x.replace('&lt;', '<').replace('&gt;', '>'))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def u_2_01(g):
    har(g, 'En maskin tar ett tal \\(x\\), multiplicerar med 4 och minskar sedan med 1.')
    return enkel([
        li(r'Först multipliceras \(x\) med 4', mt(r'4x')),
        li('Sedan minskas resultatet med 1', mt(r'4x-1')),
    ], r'\(f(x)=4x-1\)')


def u_2_04(g):
    har(g, 'Tabellen visar funktionen \\(p\\).')
    return enkel([
        li(r'Leta upp kolumnen där \(x=3\)', p(r'På \(p(x)\)-raden står \(-4\).'), mt(r'p(3)=-4')),
    ], r'\(p(3)=-4\)')


def u_2_12(g):
    har(g, 'Bestäm därefter \\(f(f(0))\\).')
    return delf(g, (
        [li(r'Grafen skär y-axeln där \(x=0\)', p('Skärningen ligger på höjden 2.'), mt(r'f(0)=2'))],
        r'\(f(0)=2\)',
        'Läs av var grafen skär y-axeln.'
    ), (
        [li(r'Den inre funktionen först: \(f(0)=2\)', mt(r'f(f(0))=f(2)')),
         li(r'Läs av grafens höjd där \(x=2\)', mt(r'f(2)=-1'))],
        r'\(f(f(0))=-1\)',
        r'Byt ut \(f(0)\) mot 2. Vilket värde har \(f(2)\)?'
    ))


def u_2_13(g):
    har(g, 'c) Lös \\(f(x)=3\\).')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=1\) till grafen', mt(r'f(1)=1'))],
        r'\(f(1)=1\)',
        r'Gå lodrätt från \(x=1\) till grafen. Hur högt ligger grafen där?'
    ), (
        [li(r'Gå lodrätt från \(x=4\) till grafen', mt(r'f(4)=4'))],
        r'\(f(4)=4\)',
        r'Vilket y-värde har grafen rakt ovanför \(x=4\)?'
    ), (
        [li(r'Rita den vågräta linjen \(y=3\)', p('Linjen skär grafen i två punkter.')),
         li('Läs av x-värdena i skärningspunkterna', mt(r'x=-1\ \text{eller}\ x=3'))],
        r'\(x=-1\) eller \(x=3\)',
        'Dra en vågrät linje på höjden 3. Var möter den grafen?'
    ))


def u_2_14(g):
    har(g, 'a) Bestäm \\(f(2)-f(0)\\).')
    return delf(g, (
        [li(r'Läs av \(f(2)\) och \(f(0)\) i grafen', mt(r'f(2)=2{,}5'), mt(r'f(0)=1{,}5')),
         li('Subtrahera värdena', mt(r'f(2)-f(0)=2{,}5-1{,}5=1'))],
        '1',
        r'Läs av grafens höjd vid \(x=2\) och vid \(x=0\) var för sig.'
    ), (
        [li(r'Rita den vågräta linjen \(y=2\)', p('Den möter grafen i en enda punkt.')),
         li('Läs av x-värdet i skärningspunkten', mt(r'x=1'))],
        r'\(x=1\)',
        'Var på grafen är höjden 2?'
    ))


def u_2_15(g):
    har(g, 'Vad krävs för att ett samband mellan \\(x\\) och \\(y\\) ska beskriva \\(y\\) som en funktion av \\(x\\)?')
    return enkel([
        li('En funktion ger exakt ett y-värde för varje tillåtet x',
           p('Om ett x-värde kan ge två olika y-värden går det inte att säga vilket som gäller, och då är sambandet '
             'ingen funktion.')),
        li('Olika x får ge samma y',
           p(r'Till exempel ger \(y=x^2\) värdet 4 både för \(x=2\) och för \(x=-2\), och ändå är det en funktion.')),
    ], r'Varje tillåtet \(x\)-värde får exakt ett \(y\)-värde.',
        ledtrad='Tänk på ett bestämt x-värde: får det exakt ett y-värde eller flera?')


def u_2_23(g):
    har(g, 'b) Bestäm alla \\(x\\) som uppfyller \\(f(f(x))=17\\).')
    return delf(g, (
        [li(r'Villkoret \(f(4)=17\) ger en ekvation för \(a\)', mt(r'4a+5=17')),
         li('Subtrahera 5 och dela med 4', mt(r'4a=12'), mt(r'a=3'))],
        r'\(a=3\)',
        r'Sätt in \(x=4\) i \(ax+5\) och sätt uttrycket lika med 17.'
    ), (
        [li(r'Med \(a=3\) är \(f(x)=3x+5\)', p('Formeln gäller för alla x, även när indata är ett uttryck.')),
         li(r'Sätt in \(3x+5\) i stället för \(x\) i \(f\)', mt(r'f(f(x))=3(3x+5)+5'), mt(r'=9x+20')),
         li(r'Sätt \(9x+20=17\), subtrahera 20 och dela med 9', mt(r'9x=-3'), mt(r'x=-\frac13')),
         li('Kontroll: räkna inifrån', mt(r'f\left(-\tfrac13\right)=-1+5=4'), mt(r'f(4)=12+5=17'))],
        r'\(x=-\frac13\)',
        r'Ersätt x i \(3x+5\) med hela uttrycket \(3x+5\). Sätt sedan resultatet lika med 17.'
    ))


def u_2_24(g):
    har(g, 'c) vilket \\(x\\) som ger \\(f(x)=1\\)')
    return delf(g, (
        [li(r'Leta upp kolumnen med \(x=0\)', p(r'Under den står 5 på \(f(x)\)-raden.'), mt(r'f(0)=5'))],
        r'\(f(0)=5\)',
        r'Leta upp \(x=0\) i den övre raden.'
    ), (
        [li(r'Leta upp kolumnen med \(x=5\)', p(r'Under den står \(-5\).'), mt(r'f(5)=-5'))],
        r'\(f(5)=-5\)',
        r'Vilket tal står under \(x=5\)?'
    ), (
        [li(r'Leta upp talet 1 på \(f(x)\)-raden', p(r'Talet 1 står i kolumnen med \(x=2\).'),
            mt(r'f(2)=1'))],
        r'\(x=2\)',
        r'Här är värdet på \(f(x)\) givet. Leta upp 1 i den nedre raden.'
    ))


def u_2_25(g):
    har(g, 'Det gäller att \\(g(g(x))=9x-8\\) för alla \\(x\\)')
    return enkel([
        li(r'Skriv \(g(g(x))\) med \(g(x)=ax+b\)', mt(r'g(g(x))=a(ax+b)+b'), mt(r'=a^2x+ab+b')),
        li(r'Jämför talen framför x med \(9x-8\)', mt(r'a^2=9'), p(r'Villkoret \(a\lt0\) ger \(a=-3\).')),
        li('Jämför konstanttermerna', mt(r'ab+b=-8'), mt(r'-3b+b=-8'), mt(r'-2b=-8'), mt(r'b=4')),
        li(r'Sätt in \(x=4\) i \(g(x)=-3x+4\)', mt(r'g(4)=-3\cdot4+4=-8')),
        li('Kontroll', mt(r'g(g(x))=-3(-3x+4)+4'), mt(r'=9x-8')),
    ], r'\(g(4)=-8\)')


def u_2_26(g):
    har(g, '\\(f(x)=2{,}5x-4\\). Bestäm \\(f(-2)\\).')
    return enkel([
        li(r'Sätt in \(x=-2\)', mt(r'f(-2)=2{,}5\cdot(-2)-4')),
        li('Multiplicera först och subtrahera sedan', mt(r'=-5-4=-9')),
    ], r'\(f(-2)=-9\)')


def u_2_56(g):
    har(g, 'a) Bestäm \\(f(1)\\) med grafen.')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=1\) till grafen', p('Grafen ligger på höjden −1 där.'), mt(r'f(1)=-1')),
         li('Kontroll med formeln', mt(r'1^2-2=-1'))],
        r'\(f(1)=-1\)',
        r'Gå lodrätt från \(x=1\) till grafen och läs av höjden.'
    ), (
        [li(r'\(x=4\) ligger utanför den ritade delen, så använd formeln', mt(r'f(4)=4^2-2=16-2=14'))],
        r'\(f(4)=14\)',
        r'Syns \(x=4\) i figuren? Om inte, sätt in 4 i formeln.'
    ), (
        [li(r'Sätt \(x^2-2=7\) och addera 2', mt(r'x^2=9')),
         li('Två tal har kvadraten 9', mt(r'x=-3\ \text{eller}\ x=3')),
         li('Kontroll', mt(r'(-3)^2-2=7'), mt(r'3^2-2=7'))],
        r'\(x=-3\) eller \(x=3\)',
        r'Sätt \(x^2-2\) lika med 7. Vilka tal har kvadraten 9?'
    ))


def u_2_57(g):
    har(g, 'c) För vilket \\(x\\) gäller \\(f(x)=g(x)\\)?')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=2\) till grafen till \(f\)', mt(r'f(2)=3'))],
        r'\(f(2)=3\)',
        r'Använd bara grafen till \(f\). Hur högt ligger den vid \(x=2\)?'
    ), (
        [li(r'Gå lodrätt från \(x=2\) till grafen till \(g\)', mt(r'g(2)=3'))],
        r'\(g(2)=3\)',
        r'Använd nu grafen till \(g\) vid samma x-värde.'
    ), (
        [li('Graferna har samma y-värde där de skär varandra', p(r'Skärningspunkten är \((2,\ 3)\).'), mt(r'x=2'))],
        r'\(x=2\)',
        'Var möts de två graferna?'
    ))


def u_2_58(g):
    har(g, 'c) Förklara varför formeln behövs i b).')
    return delf(g, (
        [li(r'Börja inifrån: \(f(0)\)', mt(r'f(0)=0^2-1=-1')),
         li(r'Sätt in \(-1\) i \(f\)', mt(r'f(-1)=(-1)^2-1=0'))],
        r'\(f(f(0))=0\)'
    ), (
        [li(r'Börja inifrån: \(f(2)\)', mt(r'f(2)=2^2-1=3')),
         li('Sätt in 3 med formeln', mt(r'f(3)=3^2-1=8'))],
        r'\(f(f(2))=8\)'
    ), (
        [li('Det andra värdet, 3, ligger utanför den ritade delen',
            p(r'Grafen visar bara \(-2\le x\le2\), så \(f(3)\) går inte att läsa av. Formeln gäller däremot för '
              'alla x.'))],
        r'Grafen räcker inte till \(x=3\), men formeln gäller för alla x.'
    ))


def u_2_59(g):
    har(g, 'a) Bestäm \\(f(0)\\). b) Bestäm \\(f(2)\\).')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=0\) till grafen', mt(r'f(0)=1'))],
        r'\(f(0)=1\)',
        r'Vilket y-värde har grafen där \(x=0\)?'
    ), (
        [li(r'Gå lodrätt från \(x=2\) till grafen', mt(r'f(2)=3'))],
        r'\(f(2)=3\)',
        r'Gå upp från \(x=2\) till grafen. Vilken höjd har den där?'
    ))


def u_2_60(g):
    har(g, 'c) Lös \\(f(g(x))=4\\).')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=2\) till grafen', mt(r'f(2)=3'))],
        r'\(f(2)=3\)',
        r'Läs av grafens höjd vid \(x=2\).'
    ), (
        [li(r'Den inre funktionen först: \(f(2)=3\)', mt(r'g(f(2))=g(3)')),
         li(r'Sätt in 3 i \(g(x)=2x-3\)', mt(r'g(3)=2\cdot3-3=3'))],
        r'\(g(f(2))=3\)',
        r'Byt ut \(f(2)\) mot värdet från grafen och sätt in det i \(g\).'
    ), (
        [li(r'Kalla \(g(x)\) för \(u\) och sök \(f(u)=4\)', p(r'Grafen har höjden 4 där \(u=3\).')),
         li(r'Lös \(g(x)=3\)', mt(r'2x-3=3'), mt(r'2x=6'), mt(r'x=3')),
         li('Kontroll: räkna inifrån', mt(r'g(3)=3'), mt(r'f(3)=4'))],
        r'\(x=3\)',
        r'Vilket tal \(u\) ger \(f(u)=4\)? Lös sedan \(2x-3=u\).'
    ))


def u_2_61(g):
    har(g, 'a) Bestäm \\(f(1)\\) med hjälp av grafen.')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=1\) till grafen', mt(r'f(1)=1')),
         li('Kontroll med formeln', mt(r'2\cdot1-1=1'))],
        r'\(f(1)=1\)',
        r'Den här punkten syns i grafen. Läs av höjden vid \(x=1\).'
    ), (
        [li(r'\(x=4\) syns inte i den ritade delen, så använd formeln', mt(r'f(4)=2\cdot4-1=7'))],
        r'\(f(4)=7\)',
        r'Räcker grafen ända till \(x=4\)? Annars kan du sätta in 4 i formeln.'
    ))


def u_2_62(g):
    har(g, 'Lös ekvationen \\(f(f(x))=1\\) med hjälp av grafen.')
    return enkel([
        li(r'Kalla \(f(x)\) för \(u\) och sök alla \(u\) med \(f(u)=1\)',
           p(r'Grafen har höjden 1 där \(u=-2\) och där \(u=2\).')),
        li(r'Då måste \(f(x)=-2\) eller \(f(x)=2\)', p(r'Grafen når aldrig höjden \(-2\), så det fallet ger ingen '
                                                        'lösning.')),
        li(r'Lös \(f(x)=2\) i grafen', p(r'Grafen har höjden 2 där \(x=-3\) och där \(x=3\).')),
    ], r'\(x=-3\) eller \(x=3\)')


def u_2_64(g):
    har(g, '”Klockan 08.45 är temperaturen 12 °C.”')
    return enkel([
        li('Räkna minuterna från 07.30 till 08.45',
           p('Från 07.30 till 08.30 är det 60 minuter, och till 08.45 ytterligare 15.'), mt(r't=75')),
        li(r'Temperaturen är 12 °C när \(t=75\)', mt(r'T(75)=12')),
    ], r'\(T(75)=12\)')


def u_2_65(g):
    har(g, 'a) Bestäm \\(f(0)\\). b) Lös \\(f(x)=3\\).')
    return delf(g, (
        [li(r'Grafen skär y-axeln där \(x=0\)', p('Skärningen ligger på höjden 1.'), mt(r'f(0)=1'))],
        r'\(f(0)=1\)',
        r'Börja på y-axeln: hur högt ligger grafen vid \(x=0\)?'
    ), (
        [li(r'Rita den vågräta linjen \(y=3\)', p('Den möter grafen i en enda punkt.')),
         li('Läs av x-värdet i skärningspunkten', mt(r'x=-1'))],
        r'\(x=-1\)',
        'Börja på höjden 3 och gå vågrätt till grafen. Vilket x hör till punkten?'
    ))


def u_2_86(g):
    har(g, 'b) Bestäm det \\(x\\) som ger \\(f(x)=x\\).')
    return delf(g, (
        [li(r'Sätt \(5-2x=13\) och subtrahera 5', mt(r'-2x=8')),
         li(r'Dela båda leden med \(-2\)', mt(r'x=-4')),
         li(r'Kontroll: \(f(-4)\) ska bli 13', mt(r'f(-4)=5+8=13'))],
        r'\(x=-4\)',
        r'Sätt uttrycket \(5-2x\) lika med 13.'
    ), (
        [li(r'\(f(x)=x\) betyder att utdata är lika med indata', mt(r'5-2x=x')),
         li(r'Addera \(2x\) och dela med 3', mt(r'5=3x'), mt(r'x=\frac53')),
         li(r'Kontroll: \(f\left(\tfrac53\right)\) ska bli \(\tfrac53\)', mt(r'f\left(\tfrac53\right)=5-\tfrac{10}3=\tfrac53'))],
        r'\(x=\frac53\)',
        r'Här ska \(f(x)\) vara lika med x. Sätt \(5-2x\) lika med \(x\).'
    ))


def u_2_87(g):
    har(g, 'Bestäm \\(f(6)\\) om \\(f(x)=0{,}5x+7\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=6\): halva 6 är 3')])


def u_2_88(g):
    har(g, 'Det gäller att \\(f(f(x))=4x+3\\) för alla \\(x\\)')
    return enkel([
        li(r'Skriv \(f(f(x))\) med \(f(x)=ax+b\)', mt(r'f(f(x))=a(ax+b)+b'), mt(r'=a^2x+ab+b')),
        li(r'Jämför talen framför x med \(4x+3\)', mt(r'a^2=4'), p(r'Villkoret \(a\gt0\) ger \(a=2\).')),
        li('Jämför konstanttermerna', mt(r'2b+b=3'), mt(r'3b=3'), mt(r'b=1')),
        li(r'Sätt in \(x=5\) i \(f(x)=2x+1\)', mt(r'f(5)=2\cdot5+1=11')),
        li('Kontroll', mt(r'f(f(x))=2(2x+1)+1'), mt(r'=4x+3')),
    ], r'\(f(5)=11\)')


def u_2_89(g):
    har(g, 'Funktionen \\(f\\) ges av \\(f(x)=4x-5\\). Beräkna \\(f(7)\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=7\) och multiplicera först')])


def u_2_90(g):
    har(g, 'Bestäm \\(a\\) så att')
    return ers(g, _=[rub(r'Lös ekvationen \(4a-1=11\)', r'Sätt \(4a-1=11\), addera 1 och dela med 4'), (PIL, RAD),
                     (r'f(a+1)-f(a)=(2a^2+a-1)-(2a^2-3a)\\', r'f(a+1)-f(a)\\=(2a^2+a-1)-(2a^2-3a)\\'),
                     (r'f(4)=2\cdot16-3\cdot4=20,\quad f(3)=2\cdot9-3\cdot3=9\\',
                      r'f(4)=2\cdot16-3\cdot4=20\\f(3)=2\cdot9-3\cdot3=9\\')])


def u_2_91(g):
    har(g, 'b) Tolka svaret i situationen.')
    return delf(g, (
        [li(r'Sätt in \(t=5\) i modellen', mt(r'T(5)=18-1{,}2\cdot5'), mt(r'=18-6=12'))],
        r'\(T(5)=12\)',
        r'Ersätt t med 5 i \(18-1{,}2t\).'
    ), (
        [li(r'\(T(t)\) är temperaturen i °C efter \(t\) minuter',
            p(r'\(T(5)=12\) betyder att temperaturen i kylboxen är 12 °C fem minuter efter start.'))],
        'Temperaturen är 12 °C efter 5 minuter.',
        'Vad står t för, och vad står T(t) för? Använd båda i en mening.'
    ))


def u_2_94(g):
    har(g, 'b) Bestäm skärningspunkten mellan grafen till \\(f\\) och linjen \\(y=x-5\\).')
    d = delf(g, (
        [li(r'Lutningen \(k=\frac{\Delta y}{\Delta x}\) från två tabellpunkter',
            p(r'När \(x\) ökar med 3 minskar \(f(x)\) med 6.'), mt(r'k=\frac{-6}{3}=-2')),
         li(r'Bestäm \(m\) med punkten \((1,\ 7)\)', mt(r'7=-2\cdot1+m'), mt(r'm=9')),
         li('Kontroll med den tredje punkten', mt(r'f(4)=-8+9=1'))],
        r'\(f(x)=-2x+9\)',
        r'Hur mycket ändras \(f(x)\) när x ökar med 3? Det ger lutningen.'
    ), (
        [li('I skärningspunkten är y-värdena lika', mt(r'-2x+9=x-5')),
         li(r'Addera \(2x\) och 5', mt(r'14=3x'), mt(r'x=\frac{14}3')),
         li(r'Sätt in \(x\) i \(y=x-5\)', mt(r'y=\frac{14}3-\frac{15}3=-\frac13'))],
        r'\(\left(\frac{14}3,\ -\frac13\right)\)',
        r'Sätt \(-2x+9\) lika med \(x-5\).'
    ))
    tb = g['spelDelar'][1]['t']
    assert 'Du kan använda' not in tb, g['id']
    d['delar'][1]['t'] = tb + r'<p><em>Du kan använda att \(f(x)=-2x+9\).</em></p>'
    return d


def u_2_95(g):
    har(g, 'Bestäm \\(f(5)\\) om \\(f(x)=3x+4\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=5\) i \(3x+4\)')])


def u_8_02(g):
    har(g, 'En tank innehåller \\(V(t)=24+3t\\) liter vatten')
    return enkel([
        li(r'Sätt in \(t=6\) i modellen', mt(r'V(6)=24+3\cdot6')),
        li('Multiplicera först och addera sedan', mt(r'=24+18=42')),
    ], '42 liter.')


def u_8_05(g):
    har(g, 'Grafen visar funktionen \\(f\\). Läs av \\(f(3)\\).')
    return enkel([
        li(r'Gå lodrätt från \(x=3\) till grafen', p(r'Där ligger grafen på höjden \(y=7\).'), mt(r'f(3)=7')),
    ], r'\(f(3)=7\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
