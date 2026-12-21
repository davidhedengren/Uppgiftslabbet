r"""Kvalitetslyft fas 5, Ma1a kapitel 2, området `funktionsbegreppet`, andra halvan: 2.226–2.519 (2026-12-21).

Ändringar:
- Facit som var löpande text, bara en svarsrad eller ”Metod: …” i delkorten får steglistor med rubriker som säger
  var man läser av eller vilket värde som sätts in (2.226, 2.228, 2.230, 2.232, 2.267, 2.268, 2.270–2.272,
  2.274–2.287, 2.290–2.292, 2.294–2.305 och 2.431).
- Mallrubrikerna ”Sätt in x-värdet i funktionsuttrycket”, ”Läs av i tabellen”, ”Läs av i grafen” och ”Lös
  ekvationen grafiskt: läs av x där grafen når den sökta nivån” säger vad som sätts in eller läses av. Rader med
  `\quad\Rightarrow\quad` och `\qquad` delas.
- Delkort som delade samma ledtråd får egna ledtrådar, och huvudledtråden byggs av delarnas. Fristående uppgifter
  som delade en allmän ledtråd (2.492–2.494, 2.496 och 2.514–2.519) får ledtrådar för just den uppgiften.
- 2.272 och 2.281: ”Har hon rätt?” blir ”Har Mira rätt?” och ”Har Linnea rätt?”. 2.277: ”Elevens fel” blir
  ”Omars fel”. Delkorten 2.274 b får raden ”Du kan använda att \(f(x)=3x+1\).”
- 2.294 löses med insättning i stället för subtraktion av ekvationer, eftersom uppgiften finns i Ma1a.

Orden ”funktionsvärde” och ”funktionsuttryck” används inte i ny text (`ma1-funktionstermer-2026-12-18`).

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-funktionsbegreppet-b-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, lt_delar, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'funktionsbegreppet'
RAD = r'\]</div><div class="facit-matte">\['
SATT = 'Sätt in x-värdet i funktionsuttrycket'
TAB = 'Läs av i tabellen'
PIL = r'\quad\Rightarrow\quad'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        x = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' ')
        return re.sub(r'\s+', ' ', x.replace('&lt;', '<').replace('&gt;', '>'))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def med_lt(d, ledtrad):
    d['ledtrad'] = p(ledtrad)
    return d


def u_2_226(g):
    har(g, 'a) Visa att \\(p=-(a+b)\\).')
    return delf(g, (
        [li(r'Skriv villkoret \(f(a)=f(b)\) med uttrycket', mt(r'a^2+pa+q=b^2+pb+q')),
         li(r'Ta bort \(q\) och samla allt i vänsterledet', mt(r'a^2-b^2+pa-pb=0')),
         li(r'Konjugatregeln: \(a^2-b^2=(a-b)(a+b)\)', mt(r'(a-b)(a+b)+p(a-b)=0'), mt(r'(a-b)(a+b+p)=0')),
         li(r'Eftersom \(a\ne b\) är \(a-b\ne0\)', p('Då måste den andra faktorn vara noll.'),
            mt(r'a+b+p=0'), mt(r'p=-(a+b)'))],
        r'\(p=-(a+b)\)'
    ), (
        [li(r'\(f(1)=f(5)\): använd a) med \(a=1\) och \(b=5\)', mt(r'p=-(1+5)=-6')),
         li(r'Bestäm \(q\) med \(f(2)=7\)', mt(r'2^2-6\cdot2+q=7'), mt(r'4-12+q=7'), mt(r'q=15')),
         li(r'Sätt in \(x=-2\) i \(f(x)=x^2-6x+15\)', mt(r'f(-2)=(-2)^2-6\cdot(-2)+15'), mt(r'=4+12+15=31'))],
        r'\(f(-2)=31\)'
    ))


def u_2_227(g):
    har(g, 'Funktionen \\(g\\) ges av \\(g(x)=2x^2+1\\). Beräkna \\(g(-3)\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=-3\): \((-3)^2=9\) räknas först'),
                     (r'^2+1=2\cdot9', r'^2+1' + RAD + r'=2\cdot9')])


def u_2_228(g):
    har(g, 'b) Visa algebraiskt att \\(q(-x)=q(x)\\) för alla \\(x\\).')
    return delf(g, (
        [li(r'Kvadrera först: \((-3)^2=9\)', mt(r'q(-3)=-2\cdot(-3)^2+5'), mt(r'=-2\cdot9+5')),
         li('Multiplicera och addera', mt(r'=-18+5=-13')),
         li('Var Leo gör fel', p(r'Leo får \(+18\) i stället för \(-18\), som om minustecknet framför 2 också hade '
                                 r'kvadrerats: \(18+5=23\).'))],
        r'Leo räknar \(-2\cdot9\) som \(+18\). Rätt värde är \(q(-3)=-13\).',
        r'Vad blir \((-3)^2\)? Multiplicera sedan med \(-2\).'
    ), (
        [li(r'Skriv \(-x\) i stället för \(x\)', mt(r'q(-x)=-2(-x)^2+5')),
         li(r'Använd att \((-x)^2=x^2\)', mt(r'q(-x)=-2x^2+5')),
         li(r'Jämför med \(q(x)=-2x^2+5\)', p('Uttrycken är lika för alla x.'), mt(r'q(-x)=q(x)'))],
        r'\(q(-x)=-2x^2+5=q(x)\)',
        r'Skriv \(-x\) i stället för x. Vad är \((-x)^2\)?'
    ))


def u_2_229(g):
    har(g, 'Bestäm \\(f(0{,}4)\\) då \\(f(x)=2{,}5x-0{,}3\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=0{,}4\): \(2{,}5\cdot0{,}4=1\)'),
                     (r'-0{,}3=1{,}0', r'-0{,}3' + RAD + r'=1{,}0')])


def u_2_230(g):
    har(g, 'Funktionerna är \\(f(x)=3x-4\\) och \\(g(x)=x^2+2\\). Bestäm \\(f(g(-2))\\).')
    return enkel([
        li(r'Börja inifrån: \(g(-2)\)', mt(r'g(-2)=(-2)^2+2=6')),
        li(r'Sätt in 6 i \(f\)', mt(r'f(g(-2))=f(6)'), mt(r'=3\cdot6-4=14')),
    ], r'\(f(g(-2))=14\)')


def u_2_231(g):
    har(g, '\\(g(t)=120-15t\\). Bestäm: a) \\(g(0)\\) b) \\(g(2)\\) c) \\(g(5)\\)')
    return sla_ihop(
        ers(g, a=[rub(SATT, r'Sätt in \(t=0\): \(15\cdot0=0\)')],
            b=[rub(SATT, r'Sätt in \(t=2\) i \(120-15t\)')],
            c=[rub(SATT, r'Sätt in \(t=5\) och multiplicera först')]),
        lt_delar(g, a=r'Vad blir \(15\cdot0\)?',
                 b=r'Ersätt t med 2 i \(120-15t\).',
                 c='Ersätt t med 5. Multiplicera först och subtrahera sedan.'))


def u_2_232(g):
    har(g, 'och \\(f(1)=1\\). Bestäm alla möjliga')
    return enkel([
        li(r'Skriv \(f(x)=ax+b\) och sätt in \(f(x)\) i \(f\)', mt(r'f(f(x))=a(ax+b)+b'), mt(r'=a^2x+ab+b')),
        li(r'Jämför med \(9x-8\): talen framför x', mt(r'a^2=9'), p(r'Det ger två fall: \(a=3\) eller \(a=-3\).')),
        li(r'Fall \(a=3\): använd \(f(1)=1\)', mt(r'3+b=1'), mt(r'b=-2'),
           p(r'Kontroll av konstanttermen: \(ab+b=-6-2=-8\).')),
        li(r'Fall \(a=-3\): använd \(f(1)=1\)', mt(r'-3+b=1'), mt(r'b=4'),
           p(r'Kontroll av konstanttermen: \(ab+b=-12+4=-8\).')),
    ], r'\(f(x)=3x-2\) eller \(f(x)=-3x+4\)')


def u_2_233(g):
    har(g, 'Funktionen \\(f\\) ges av \\(f(x)=4x-7\\).')
    return sla_ihop(
        ers(g, a=[rub(SATT, r'Sätt in \(x=0\): \(4\cdot0=0\)')],
            b=[rub(SATT, r'Sätt in \(x=3\) i \(4x-7\)')],
            c=[rub(SATT, r'Sätt in \(x=-2\) med parentes')]),
        lt_delar(g, a=r'Vad blir \(4\cdot0\)?',
                 b=r'Ersätt x med 3 i \(4x-7\).',
                 c=r'Skriv \(4\cdot(-2)\) med parentes. Vad blir produkten?'))


def u_2_234(g):
    har(g, 'Bestäm \\(f(4)\\) om \\(f(x)=-2x+9\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=4\): \(-2\cdot4=-8\)')])


def u_2_235(g):
    har(g, 'Beräkna \\(h(4)\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=4\) i täljaren och dividera med 3')])


def u_2_238(g):
    har(g, 'En funktion är \\(g(x)=2x^2-3\\). Bestäm \\(g(-2)\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=-2\): \((-2)^2=4\)')])


def u_2_245(g):
    har(g, 'b) Lös ekvationen \\(f(x)=f(3)\\).')
    return sla_ihop(
        ers(g, a=[rub('Läs av i grafen', r'Gå lodrätt från \(x=3\) till grafen')],
            b=[rub('Lös ekvationen grafiskt: läs av x där grafen når den sökta nivån',
                   r'Rita den vågräta linjen \(y=4\) och läs av skärningarna')]),
        lt_delar(g, a=r'Gå lodrätt upp från \(x=3\). På vilken höjd träffar du grafen?',
                 b=r'Vilken höjd har grafen vid \(x=3\)? Leta efter alla x där grafen har samma höjd.'))


def u_2_250(g):
    har(g, '\\(h(x)=\\frac{2x+5}{3}\\). Bestäm:')
    return sla_ihop(
        ers(g, a=[rub(SATT, r'Sätt in \(x=2\) i täljaren')],
            b=[rub(SATT, r'Sätt in \(x=-1\) i täljaren med parentes')],
            c=[rub(SATT, r'Sätt in \(x=5\) och förkorta \(\frac{15}3\)')]),
        lt_delar(g, a=r'Räkna först täljaren \(2\cdot2+5\).',
                 b=r'Vad blir \(2\cdot(-1)+5\)? Dela sedan med 3.',
                 c=r'Räkna täljaren \(2\cdot5+5\) och dela med 3.'))


def u_2_258(g):
    har(g, 'Funktionen \\(f\\) ges av \\(f(x)=-3x+8\\). Beräkna \\(f(-4)\\).')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=-4\): minus gånger minus blir plus'),
                     (r'+8=12+8', r'+8' + RAD + r'=12+8')])


def u_2_267(g):
    har(g, 'Funktionen \\(f\\) ges av \\(f(x)=5-3x\\).')
    return delf(g, (
        [li(r'Sätt in \(x=-2\) med parentes', mt(r'f(-2)=5-3\cdot(-2)'), mt(r'=5+6=11'))],
        r'\(f(-2)=11\)',
        r'Skriv \(-2\) med parentes. Vad blir \(-3\cdot(-2)\)?'
    ), (
        [li(r'Sätt in \(x=4\)', mt(r'f(4)=5-3\cdot4'), mt(r'=5-12=-7'))],
        r'\(f(4)=-7\)',
        r'Ersätt x med 4 i \(5-3x\).'
    ), (
        [li(r'Sätt \(5-3x\) lika med 2', mt(r'5-3x=2')),
         li(r'Subtrahera 5 och dela med \(-3\)', mt(r'-3x=-3'), mt(r'x=1'))],
        r'\(x=1\)',
        'Här är värdet 2 känt och x söks. Vilken ekvation får du?'
    ))


def u_2_268(g):
    har(g, 'Finns det något värde på \\(a\\) som gör relationen till en funktion')
    return enkel([
        li(r'Första koordinaten \(-1\) finns i två par',
           p(r'Paren \((-1,\ 2)\) och \((-1,\ a-1)\) måste ha samma andra koordinat.'), mt(r'a-1=2'), mt(r'a=3')),
        li(r'Sätt in \(a=3\) i de andra paren', p(r'Paren \((a,\ 5)\) och \((3,\ a+3)\) blir \((3,\ 5)\) och \((3,\ 6)\).')),
        li('Talet 3 får två olika andra koordinater',
           p('Samma första koordinat ger då två olika värden, och relationen är ingen funktion.')),
    ], r'Nej, det finns inget sådant värde på \(a\).')


def u_2_269(g):
    har(g, 'c) Vilken punkt på grafen motsvarar \\(f(-3)=6\\)?')
    return sla_ihop(
        ers(g, a=[rub('Läs av i tabellen där x = 2', r'Läs nedåt i kolumnen där \(x=2\)')],
            b=[rub('Leta upp funktionsvärdet 1 i tabellen', r'Leta upp 1 på \(f(x)\)-raden')]),
        lt_delar(g, a=r'Leta upp \(x=2\) i den översta raden. Vilket tal står under?',
                 b='Nu är värdet 1 givet. Leta efter 1 på den nedre raden och läs x ovanför.',
                 c=r'I \(f(-3)=6\) är \(-3\) x-koordinaten. Vilken är y-koordinaten?'))


def u_2_270(g):
    har(g, 'c) Lös \\(f(x+2)=5\\).')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=3\) till grafen', p('Grafen ligger på höjden 5 där.'), mt(r'f(3)=5'))],
        r'\(f(3)=5\)',
        r'Gå lodrätt från \(x=3\) till grafen. Hur högt ligger den där?'
    ), (
        [li(r'\(f(x)=f(3)\) betyder \(f(x)=5\)', p(r'Rita den vågräta linjen \(y=5\).')),
         li('Läs av skärningarna med grafen', mt(r'x=-1\ \text{eller}\ x=3'))],
        r'\(x=-1\) eller \(x=3\)',
        r'Var mer än vid \(x=3\) har grafen samma höjd som där?'
    ), (
        [li(r'Kalla det som står i parentesen för \(u\)', p(r'Grafen har höjden 5 när \(u=-1\) eller \(u=3\).')),
         li(r'Sätt \(x+2\) lika med vart och ett av värdena', mt(r'x+2=-1\ \text{ger}\ x=-3'),
            mt(r'x+2=3\ \text{ger}\ x=1'))],
        r'\(x=-3\) eller \(x=1\)',
        r'Vilka tal i parentesen ger värdet 5? Sätt \(x+2\) lika med vart och ett av dem.'
    ))


def u_2_271(g):
    har(g, 'En behållare innehåller \\(f(t)=120-15t\\) liter vatten')
    return delf(g, (
        [li(r'Sätt in \(t=3\)', mt(r'f(3)=120-15\cdot3'), mt(r'=120-45=75')),
         li('Tolka i situationen', p('Efter 3 minuter finns det 75 liter vatten i behållaren.'))],
        r'\(f(3)=75\). Efter 3 minuter finns 75 liter vatten kvar.',
        r'Ersätt t med 3. Vad står t för, och vad står \(f(t)\) för?'
    ), (
        [li(r'Sätt \(120-15t\) lika med 30', mt(r'120-15t=30')),
         li(r'Subtrahera 120 och dela med \(-15\)', mt(r'-15t=-90'), mt(r't=6'))],
        r'\(t=6\). Efter 6 minuter finns 30 liter kvar.',
        'Nu är mängden vatten känd och tiden söks. Vilken ekvation får du?'
    ))


def u_2_272(g):
    har(g, 'Har hon rätt?')
    assert g['t'].count('Har hon rätt?') == 1, g['id']
    return enkel([
        li('Två punkter räcker inte för vilken funktion som helst',
           p(r'Lägg till en term som blir 0 både när \(x=2\) och när \(x=4\), till exempel \((x-2)(x-4)\).')),
        li(r'Motexempel: \(f(x)=3x+(x-2)(x-4)\)', mt(r'f(2)=6+0\cdot(-2)=6'), mt(r'f(4)=12+2\cdot0=12'),
           p(r'Ändå är \(f(0)=0+8=8\), medan \(3\cdot0=0\).')),
        li('Om man vet att funktionen är linjär',
           p(r'En linjär funktion bestäms av två punkter. Linjen genom \((2,\ 6)\) och \((4,\ 12)\) har lutningen '
             r'\(k=\frac62=3\) och går genom origo, så då är \(f(x)=3x\).')),
    ], r'Nej, Mira har inte rätt. Om man också vet att \(f\) är linjär blir slutsatsen säker.',
        t=g['t'].replace('Har hon rätt?', 'Har Mira rätt?'))


def u_2_274(g):
    har(g, 'b) Bestäm \\(x\\) så att \\(f(2x)=f(x)+15\\).')
    d = delf(g, (
        [li('Ökar med 3 när x ökar med 1: lutningen är 3', mt(r'f(x)=3x+m')),
         li(r'Bestäm \(m\) med \(f(2)=7\)', mt(r'3\cdot2+m=7'), mt(r'm=1'))],
        r'\(f(x)=3x+1\)',
        'Vad säger ”ökar med 3 varje gång x ökar med 1” om talet framför x?'
    ), (
        [li(r'Skriv båda leden med \(f(x)=3x+1\)', mt(r'f(2x)=3\cdot2x+1=6x+1'), mt(r'f(x)+15=3x+16')),
         li('Sätt leden lika och lös', mt(r'6x+1=3x+16'), mt(r'3x=15'), mt(r'x=5'))],
        r'\(x=5\)',
        r'Ersätt x med \(2x\) i \(3x+1\). Vilken ekvation får du?'
    ))
    tb = g['spelDelar'][1]['t']
    assert 'Du kan använda' not in tb, g['id']
    d['delar'][1]['t'] = tb + r'<p><em>Du kan använda att \(f(x)=3x+1\).</em></p>'
    return d


def u_2_275(g):
    har(g, 'Är relationen en funktion av det första talet?')
    return enkel([
        li('Två indata får ge samma utdata', p('Både 1 och 2 ger 4. Det är tillåtet.')),
        li('Kontrollera att inget indata förekommer två gånger',
           p('Talen 1, 2, 3 och 4 förekommer en gång var och ger exakt ett värde var.')),
    ], 'Ja.')


def u_2_276(g):
    har(g, 'Lös ekvationen \\(f(g(x))=4\\) med hjälp av graferna.')
    return enkel([
        li(r'Kalla \(g(x)\) för \(u\) och lös \(f(u)=4\)',
           p(r'Linjen \(y=4\) skär grafen för \(f\) där \(u=-1\) och \(u=3\).')),
        li(r'Lös \(g(x)=-1\) i grafen för \(g\)', p(r'Grafen för \(g\) har höjden \(-1\) där \(x=0\).')),
        li(r'Lös \(g(x)=3\) i grafen för \(g\)', p(r'Grafen för \(g\) har höjden 3 där \(x=-4\) och \(x=4\).')),
    ], r'\(x=-4\), \(x=0\) eller \(x=4\)')


def u_2_277(g):
    har(g, 'Omar skriver att \\(f(-3)=-8\\).')
    return enkel([
        li(r'Sätt in \(x=-3\) med parentes', mt(r'f(-3)=(-3)^2+1')),
        li(r'\((-3)^2=(-3)\cdot(-3)=9\)', mt(r'f(-3)=9+1=10')),
        li('Omars fel', p(r'Omar har räknat \(-3^2+1=-9+1=-8\). Utan parentes kvadreras bara 3, och minustecknet '
                          r'hamnar utanför.')),
    ], r'Rätt värde är \(f(-3)=10\).')


def u_2_278(g):
    har(g, 'b) Bestäm alla \\(x\\) som uppfyller \\(f(x+1)=3\\).')
    return delf(g, (
        [li(r'Rita den vågräta linjen \(y=3\)', p(r'Linjen skär grafen där \(x=-2\) och \(x=2\).'))],
        r'\(a=-2\) eller \(a=2\)',
        'Var har grafen höjden 3? Det kan finnas mer än ett ställe.'
    ), (
        [li(r'Grafen har höjden 3 vid \(-2\) och 2',
            p(r'Det som står i parentesen, \(x+1\), måste vara ett av dessa tal.')),
         li(r'Lös \(x+1=-2\) och \(x+1=2\)', mt(r'x=-3\ \text{eller}\ x=1'))],
        r'\(x=-3\) eller \(x=1\)',
        r'Från a) vet du var grafen har höjden 3. Vad måste då \(x+1\) vara?'
    ))


def u_2_279(g):
    har(g, 'vilken variabel är oberoende variabel?')
    return enkel([
        li(r'I \(f(x)\) väljer man \(x\) fritt', p(r'Värdet \(f(x)=3x+2\) räknas ut från x och beror alltså på x.')),
    ], r'\(x\) är den oberoende variabeln.')


def u_2_280(g):
    har(g, 'c) Förklara kort hur du använder grafen')
    return delf(g, (
        [li(r'Kalla \(x+1\) för \(u\) och lös \(f(u)=2\)', p(r'Grafen har höjden 2 där \(u=2\).')),
         li(r'Sätt \(x+1=2\)', mt(r'x=1'))],
        r'\(x=1\)',
        'Var har grafen höjden 2? Det talet ska stå i parentesen.'
    ), (
        [li(r'Kalla \(2x\) för \(u\) och lös \(f(u)=0\)', p(r'Grafen skär x-axeln där \(u=4\).')),
         li(r'Sätt \(2x=4\)', mt(r'x=2'))],
        r'\(x=2\)',
        r'Var skär grafen x-axeln? Då vet du vad \(2x\) ska vara.'
    ), (
        [li('Läs först av vilket tal parentesen ska innehålla',
            p(r'Det som står i parentesen är indata till \(f\). Leta upp vilket indata som ger det sökta värdet.')),
         li('Lös sedan en enkel ekvation',
            p(r'Sätt uttrycket i parentesen, till exempel \(x+1\) eller \(2x\), lika med det avlästa talet och lös ut x.'))],
        'Läs först av vilket tal parentesen ska innehålla. Sätt sedan uttrycket i parentesen lika med det talet och '
        'lös ut x.',
        'Vad gjorde du i a) och b)? Beskriv de två stegen.'
    ))


def u_2_281(g):
    fras = 'Har hon rätt? Motivera ditt svar med hjälp av funktionsvärdena.'
    har(g, fras)
    return enkel([
        li('Jämför de två indata', p(r'\(f(-2)=4\) och \(f(2)=4\), men \(-2\ne2\).')),
        li('Vad kräver en funktion?', p('Varje indata får bara ge ett värde. Däremot får olika indata ge samma värde.')),
    ], r'Nej. \(f(-2)=f(2)\) fast \(-2\ne2\), så Linnea har fel.',
        t=g['t'].replace(fras, 'Har Linnea rätt? Motivera med hjälp av värdena ovan.'))


def u_2_282(g):
    har(g, 'Bestäm därefter alla möjliga värden på \\(f(2)\\).')
    return enkel([
        li(r'Sätt in \(f(x)=ax+b\) i \(f\)', mt(r'f(f(x))=a(ax+b)+b'), mt(r'=a^2x+ab+b')),
        li(r'Jämför talen framför x med \(9x-8\)', mt(r'a^2=9'), p(r'Alltså är \(a=3\) eller \(a=-3\).')),
        li(r'Fall \(a=3\): konstanttermen ska vara \(-8\)', mt(r'3b+b=-8'), mt(r'b=-2'),
           p(r'Det ger \(f(x)=3x-2\) och \(f(2)=4\).')),
        li(r'Fall \(a=-3\): konstanttermen ska vara \(-8\)', mt(r'-3b+b=-8'), mt(r'b=4'),
           p(r'Det ger \(f(x)=-3x+4\) och \(f(2)=-2\).')),
    ], r'\(f(x)=3x-2\) med \(f(2)=4\), eller \(f(x)=-3x+4\) med \(f(2)=-2\)')


def u_2_283(g):
    har(g, 'c) det värde på \\(x\\) som gör att \\(f(x)=5\\).')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=2\) till grafen', p('Grafen ligger på höjden 4 där.'), mt(r'f(2)=4'))],
        r'\(f(2)=4\)',
        r'Gå lodrätt från \(x=2\) till grafen. Hur högt ligger den?'
    ), (
        [li(r'Gå lodrätt nedåt från \(x=-3\) till grafen', p(r'Grafen ligger på höjden \(-1\) där.'),
            mt(r'f(-3)=-1'))],
        r'\(f(-3)=-1\)',
        r'Gå från \(x=-3\) till grafen. Ligger den över eller under x-axeln?'
    ), (
        [li(r'Rita den vågräta linjen \(y=5\)', p(r'Linjen skär grafen där \(x=3\).'))],
        r'\(x=3\)',
        'Nu är höjden 5 given. Var på grafen ligger höjden 5?'
    ))


def u_2_284(g):
    har(g, 'Bestäm \\(a\\) så att relationen blir en funktion av \\(x\\).')
    return enkel([
        li(r'Värdet \(x=1\) står två gånger i tabellen',
           p(r'En funktion får bara ge ett y-värde för \(x=1\). De två y-värdena måste därför vara lika.')),
        li(r'Sätt \(a+2\) lika med 7', mt(r'a+2=7'), mt(r'a=5')),
    ], r'\(a=5\)')


def u_2_285(g):
    har(g, 'anger priset i kronor för \\(n\\) biobiljetter.')
    return enkel([
        li('Priset beror på antalet biljetter',
           p(r'Man väljer antalet biljetter \(n\). Priset \(P(n)\) räknas sedan ut från \(n\).')),
    ], r'Priset \(P(n)\) är den beroende variabeln.')


def u_2_286(g):
    har(g, 'b) Lös ekvationen \\(f(x+2)=2{,}5\\).')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=2\) och \(x=-1\) till grafen', mt(r'f(2)=6'), mt(r'f(-1)=1{,}5')),
         li('Subtrahera', mt(r'f(2)-f(-1)=6-1{,}5=4{,}5'))],
        r'\(4{,}5\)',
        r'Läs av \(f(2)\) och \(f(-1)\) var för sig innan du subtraherar.'
    ), (
        [li(r'Var har grafen höjden \(2{,}5\)?',
            p(r'Den vågräta linjen \(y=2{,}5\) skär grafen där \(x=1\). Alltså är \(f(1)=2{,}5\).')),
         li(r'Sätt \(x+2=1\)', mt(r'x=-1'))],
        r'\(x=-1\)',
        r'Leta upp var grafen har höjden \(2{,}5\). Det talet ska stå i parentesen.'
    ))


def u_2_287(g):
    har(g, 'Punkten \\((-1,3)\\) ligger på grafen till \\(y=f(x)\\).')
    return enkel([
        li(r'I punkten \((x,\ y)\) är \(y=f(x)\)', p(r'Punkten \((-1,\ 3)\) har \(x=-1\) och \(y=3\).'), mt(r'f(-1)=3')),
    ], r'\(f(-1)=3\)')


def u_2_288(g):
    har(g, 'b) Lös \\(f(x)=18\\).')
    return sla_ihop(
        ers(g, a=[rub(SATT, r'Sätt in \(x=4\): \(4^2=16\)')],
            b=[rub('Sätt funktionsuttrycket lika med 18', r'Sätt \(x^2+2\) lika med 18'), (PIL, RAD)]),
        lt_delar(g, a=r'Ersätt x med 4. Vad är \(4^2\)?',
                 b=r'Skriv ekvationen \(x^2+2=18\). Ett positivt tal har två kvadratrötter.'))


def u_2_289(g):
    har(g, 'Kan motståndet i tabellen ses som en funktion av temperaturen?')
    return ers(g, _=[rub('En funktion ger exakt ett värde för varje x', 'Varje temperatur ska ge exakt ett motstånd')])


def u_2_290(g):
    har(g, 'Lös ekvationen \\(f(2x-1)=f(x+2)\\).')
    return enkel([
        li(r'Skriv båda leden med \(f(t)=(t-1)^2+1\)', mt(r'f(2x-1)=(2x-2)^2+1'), mt(r'f(x+2)=(x+1)^2+1')),
        li('Ta bort 1 i båda leden', mt(r'(2x-2)^2=(x+1)^2')),
        li('Två kvadrater är lika när talen är lika eller motsatta', mt(r'2x-2=x+1\ \text{ger}\ x=3'),
           mt(r'2x-2=-(x+1)'), mt(r'3x=1\ \text{ger}\ x=\frac13')),
        li(r'Grafiskt: parabeln är symmetrisk kring \(x=1\)',
           p(r'Två olika indata ger samma värde när de ligger lika långt från \(x=1\) på var sin sida. Med '
             r'\(x=\frac13\) är indata \(-\frac13\) och \(\frac73\), som båda ligger \(\frac43\) från 1.')),
    ], r'\(x=3\) eller \(x=\frac13\)')


def u_2_291(g):
    har(g, 'b) Vilket \\(x\\)-värde ger \\(f(x)=4\\)?')
    return delf(g, (
        [li(r'Leta upp \(x=3\) i den översta raden', p(r'Under 3 står \(-1\).'), mt(r'f(3)=-1'))],
        r'\(f(3)=-1\)',
        'Leta upp 3 på x-raden. Vilket tal står under?'
    ), (
        [li(r'Leta upp 4 på \(f(x)\)-raden', p(r'Över 4 står \(x=0\).'), mt(r'f(0)=4'))],
        r'\(x=0\)',
        'Här är värdet 4 givet. Leta efter 4 på den nedre raden.'
    ), (
        [li(r'\(f(5)\) betyder värdet när \(x=5\)', p('Värdet ska vara 6.'), mt(r'f(5)=6'))],
        r'\(f(5)=6\)',
        'Skriv f med x-värdet i parentesen och sätt det lika med värdet.'
    ))


def u_2_292(g):
    har(g, 'b) Bestäm alla tider då \\(H(t)=3\\).')
    return delf(g, (
        [li(r'\(t\) är tiden i sekunder och \(H(t)\) höjden i meter',
            p(r'\(H(3)=5\) betyder att föremålet är 5 meter högt 3 sekunder efter start.'))],
        'Efter 3 sekunder är föremålet på höjden 5 meter.',
        'Vilket av talen 3 och 5 är en tid, och vilket är en höjd?'
    ), (
        [li('Rita den vågräta linjen på höjden 3 meter', p(r'Linjen skär grafen där \(t=1\) och \(t=5\).'))],
        r'\(t=1\) s och \(t=5\) s',
        'Var har grafen höjden 3? Föremålet kan vara på samma höjd två gånger.'
    ))


def u_2_293(g):
    har(g, 'Bestäm \\(f(f(2))\\).')
    return ers(g, _=[rub('Börja med den inre funktionen', r'Börja inifrån: \(f(2)\) är givet'),
                     rub('Använd resultatet', r'Sätt in 5 i \(f\): \(f(5)\) är också givet')])


def u_2_294(g):
    har(g, 'Det gäller att \\(f(g(2))=11\\) och \\(g(f(1))=9\\).')
    return enkel([
        li(r'Börja inifrån: \(g(2)=2\cdot2-1=3\)', mt(r'f(g(2))=f(3)=3a+b'), mt(r'3a+b=11')),
        li(r'Skriv \(g(f(1))\) med \(f(1)=a+b\)', mt(r'g(f(1))=2(a+b)-1'), mt(r'2(a+b)-1=9'), mt(r'a+b=5')),
        li(r'Lös ut \(b\) och sätt in i \(3a+b=11\)', mt(r'b=5-a'), mt(r'3a+5-a=11'), mt(r'2a=6'), mt(r'a=3'),
           p(r'Då är \(b=5-3=2\).')),
        li(r'Beräkna \(f(g(5))\) med \(f(x)=3x+2\)', mt(r'g(5)=2\cdot5-1=9'), mt(r'f(9)=3\cdot9+2=29')),
    ], r'\(a=3\), \(b=2\) och \(f(g(5))=29\)')


def u_2_295(g):
    har(g, 'För en funktion gäller \\(f(3)=7\\).')
    return enkel([
        li(r'\(f(3)=7\) betyder att \(y=7\) när \(x=3\)', p('Punkten har x-koordinaten 3 och y-koordinaten 7.')),
    ], r'\((3,\ 7)\)')


def u_2_296(g):
    har(g, 'c) Lös \\(f(x+1)=g(x)\\).')
    return delf(g, (
        [li(r'Sätt in \(x=1\) i båda', mt(r'f(1)=2\cdot1-1=1'), mt(r'g(1)=-1+5=4')),
         li('Subtrahera', mt(r'f(1)-g(1)=1-4=-3'))],
        r'\(-3\)',
        r'Beräkna \(f(1)\) och \(g(1)\) var för sig.'
    ), (
        [li(r'Sätt \(2x-1\) lika med \(-x+5\)', mt(r'2x-1=-x+5')),
         li(r'Addera \(x\) och 1', mt(r'3x=6'), mt(r'x=2')),
         li('Kontroll i grafen', p(r'Linjerna skär varandra där \(x=2\), på höjden 3.'))],
        r'\(x=2\)',
        'Där graferna skär varandra har de samma höjd. Sätt uttrycken lika.'
    ), (
        [li(r'Ersätt \(x\) med \(x+1\) i \(f\)', mt(r'f(x+1)=2(x+1)-1=2x+1')),
         li(r'Sätt \(2x+1\) lika med \(-x+5\)', mt(r'2x+1=-x+5'), mt(r'3x=4'), mt(r'x=\frac43'))],
        r'\(x=\frac43\)',
        r'Skriv först \(f(x+1)\): byt varje x i \(2x-1\) mot \(x+1\).'
    ))


def u_2_297(g):
    har(g, 'Grafen visar bara en del av funktionen.')
    return delf(g, (
        [li(r'Gå lodrätt från \(x=1\) till grafen', p('Grafen ligger på höjden 2 där.'), mt(r'f(1)=2'))],
        r'\(f(1)=2\)',
        r'Gå lodrätt upp från \(x=1\). Vilken höjd har grafen där?'
    ), (
        [li(r'\(x=4\) ligger utanför den ritade delen', p('Grafen räcker inte dit, så använd formeln i stället.')),
         li(r'Sätt in \(x=4\) i \(3x-1\)', mt(r'f(4)=3\cdot4-1=11'))],
        r'\(f(4)=11\)',
        r'Grafen räcker inte till \(x=4\). Vad kan du använda i stället?'
    ))


def u_2_298(g):
    har(g, 'Lös ekvationen \\(f(f(x))=2\\).')
    return enkel([
        li(r'Kalla \(f(x)\) för \(u\) och lös \(f(u)=2\)',
           p(r'Linjen \(y=2\) skär grafen där \(u=-4\), \(u=0\) och \(u=2\).')),
        li(r'Lös \(f(x)=-4\)', p(r'Grafen når aldrig ner till \(-4\), så det ger inga lösningar.')),
        li(r'Lös \(f(x)=0\)', p(r'Grafen skär x-axeln där \(x=-2\) och \(x=4\).')),
        li(r'Lös \(f(x)=2\)', p(r'Det är samma avläsning som i första steget: \(x=-4\), \(x=0\) och \(x=2\).')),
    ], r'\(x=-4\), \(x=-2\), \(x=0\), \(x=2\) eller \(x=4\)')


def u_2_299(g):
    har(g, 'och dessutom är \\(f(0)=2\\).')
    return enkel([
        li(r'\(f(x+1)-f(x)=3\): värdet ökar med 3 när x ökar med 1',
           p('För en linjär funktion är det lutningen.'), mt(r'k=3')),
        li(r'\(f(0)=2\) ger konstanttermen', mt(r'm=2')),
    ], r'\(f(x)=3x+2\)')


def u_2_300(g):
    har(g, 'Noah påstår att en funktion kan ha en definitionsmängd med 4 tal')
    return enkel([
        li('Varje tal i definitionsmängden ger exakt ett värde', p('Fyra indata kan därför ge högst fyra olika värden.')),
        li('Värdemängden kan inte ha 5 tal',
           p('Ett femte värde skulle kräva att något indata gav två värden, och då är det ingen funktion.')),
        li(r'Allmänt med \(n\) tal i definitionsmängden',
           p(r'Värdemängden har högst \(n\) tal. Den blir mindre om olika indata ger samma värde.')),
    ], r'Nej, det är inte möjligt. Värdemängden kan som mest innehålla \(n\) tal.')


def u_2_301(g):
    har(g, 'c) alla lösningar till \\(f(x)=0\\).')
    return sla_ihop(
        ers(g, a=[rub('Läs av i grafen', r'Gå lodrätt från \(x=2\) till grafen')],
            b=[rub('Läs av i grafen', r'Gå lodrätt från \(x=-2\) till grafen')]),
        lt_delar(g, a=r'Hur högt ligger grafen rakt ovanför \(x=2\)?',
                 b=r'Hur högt ligger grafen rakt ovanför \(x=-2\)?',
                 c=r'Var skär grafen x-axeln? Där är \(y=0\).'))


def u_2_302(g):
    har(g, 'Elsa säger: ”Alla formler är funktioner.”')
    return enkel([
        li('Ett motexempel räcker', p('Det räcker med en formel där samma x ger två olika y.')),
        li(r'Formeln \(x=y^2\)', p(r'Om \(x=4\) kan \(y=2\) eller \(y=-2\), eftersom \(2^2=4\) och \((-2)^2=4\).')),
    ], r'Till exempel \(x=y^2\): \(x=4\) ger både \(y=2\) och \(y=-2\), så y är ingen funktion av x.')


def u_2_303(g):
    har(g, 'En tank innehåller 120 liter vatten och förlorar 6 liter per minut.')
    return delf(g, (
        [li(r'\(t\) är tiden i minuter och \(f(t)\) mängden vatten',
            p(r'\(f(5)\) är mängden vatten i liter som finns i tanken efter 5 minuter.'))],
        r'\(f(5)\) är mängden vatten i tanken efter 5 minuter.',
        'Vad står talet 5 för: liter eller minuter?'
    ), (
        [li('På 5 minuter rinner det ut', mt(r'6\cdot5=30\ \text{liter}')),
         li('Dra bort från 120 liter', mt(r'f(5)=120-30=90'))],
        r'\(f(5)=90\) liter',
        'Hur mycket vatten rinner ut på 5 minuter?'
    ))


def u_2_304(g):
    har(g, 'b) Är parkeringstiden en funktion av kostnaden?')
    return delf(g, (
        [li('Bestämd tid ger bestämd kostnad',
            p('Om man vet hur länge bilen står kan man räkna ut exakt en kostnad, till exempel 30 kr för '
              '45 minuter och 50 kr för 1,5 timmar.'))],
        'Ja, varje parkeringstid ger exakt en kostnad.',
        'Om du vet parkeringstiden, kan du då få två olika priser?'
    ), (
        [li('Samma kostnad kan höra till flera tider', p('Både 1 timme 10 minuter och 2 timmar kostar 50 kr.')),
         li('Då är tiden ingen funktion av kostnaden', p('Kostnaden 50 kr ger ingen bestämd parkeringstid.'))],
        'Nej, samma kostnad kan höra till flera olika parkeringstider.',
        'Kostar 1 timme 10 minuter lika mycket som 2 timmar?'
    ))


def u_2_305(g):
    har(g, 'b) Wilma säger att \\(f(x+2)=f(x)+2\\).')
    return delf(g, (
        [li(r'Ersätt x med hela \(x+2\)', mt(r'f(x+2)=4(x+2)+1')),
         li('Multiplicera in och förenkla', mt(r'=4x+8+1=4x+9'))],
        r'\(f(x+2)=4x+9\)',
        r'Sätt parentes runt \(x+2\) när du sätter in det i \(4x+1\).'
    ), (
        [li(r'Skriv \(f(x)+2\) och jämför med \(f(x+2)=4x+9\)', mt(r'f(x)+2=4x+1+2=4x+3'),
            p('Uttrycken är olika, så Wilmas samband stämmer inte.')),
         li('Lutningen är 4', p(r'När x ökar med 2 ökar värdet med \(4\cdot2=8\).'), mt(r'f(x+2)=f(x)+8'))],
        r'Wilma har fel. Rätt samband är \(f(x+2)=f(x)+8\).',
        'Hur mycket ökar \\(4x+1\\) när x ökar med 1? Med 2?'
    ))


def u_2_306(g):
    har(g, 'c) I a) räknar du först ut \\(g(3)\\)')
    return sla_ihop(
        ers(g, c=[(r'g(3)=10' + PIL + r' f(10)=25', r'g(3)=10' + RAD + r'f(10)=25'),
                  (r'f(3)=4' + PIL + r' g(4)=12', r'f(3)=4' + RAD + r'g(4)=12')]),
        lt_delar(g, a=r'Räkna först \(g(3)\). Vilket tal sätter du sedan in i \(f\)?',
                 b=r'Räkna först \(f(3)\). Vilket tal sätter du sedan in i \(g\)?'))


def u_2_376(g):
    har(g, 'Bestäm \\(f(3)\\).')
    return ers(g, _=[rub(TAB, r'Leta upp \(x=3\) på den översta raden')])


def u_2_377(g):
    har(g, 'För vilket \\(x\\)-värde är \\(g(x)=14\\)?')
    return ers(g, _=[rub(TAB, r'Leta upp 14 på \(g(x)\)-raden')])


def u_2_378(g):
    har(g, 'Beräkna \\(h(-1)+h(2)\\).')
    return ers(g, _=[rub(TAB, r'Läs av \(h(-1)=4\) och \(h(2)=-5\)')])


def u_2_379(g):
    har(g, 'Bestäm kvoten \\(f(3)/f(1)\\).')
    return ers(g, _=[rub(TAB, r'Läs av \(f(3)=54\) och \(f(1)=6\)')])


def u_2_380(g):
    har(g, 'Bestäm \\(p(-3)-p(4)\\).')
    return ers(g, _=[rub(TAB, r'Läs av \(p(-3)=10\) och \(p(4)=-4\)')])


def u_2_430(g):
    har(g, 'Beräkna \\(g(1)+g(4)\\).')
    return ers(g, _=[rub(TAB, r'Läs av \(g(1)=4\) och \(g(4)=-5\)')])


def u_2_431(g):
    har(g, 'Lös ekvationen \\(g(x)=1\\).')
    return enkel([
        li(r'Leta upp 1 på \(g(x)\)-raden', p(r'Värdet 1 står i kolumnen där \(x=2\).'), mt(r'g(2)=1')),
    ], r'\(x=2\)')


def u_2_492(g):
    har(g, 'Beräkna \\(f(4)\\).')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(x=4\) i \(3x-2\)')]), r'Ersätt x med 4 i \(3x-2\).')


def u_2_493(g):
    har(g, 'Beräkna \\(g(-3)\\).')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(x=-3\) med parentes och kvadrera')]),
                  r'Skriv \((-3)^2\) med parentes. Vad blir det?')


def u_2_494(g):
    har(g, 'Beräkna \\(h(2{,}5)\\).')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(t=2{,}5\): \(4\cdot2{,}5=10\)'),
                            (r'\cdot2{,}5=20-10', r'\cdot2{,}5' + RAD + r'=20-10')]),
                  r'Här heter variabeln t. Ersätt t med \(2{,}5\).')


def u_2_495(g):
    har(g, 'För vilket x är \\(f(x)=21\\)?')
    return ers(g, _=[rub('Sätt funktionsuttrycket lika med 21', r'Sätt \(5x+1\) lika med 21'),
                     rub('Gör samma sak i båda leden', 'Subtrahera 1 och dela med 5'), (PIL, RAD)])


def u_2_496(g):
    har(g, 'Beräkna \\(f(3)+f(0)\\).')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(x=3\) och \(x=0\)'), rub('Addera', r'Addera \(f(3)\) och \(f(0)\)'),
                            (r',\qquad f(0)=-7', RAD + r'f(0)=2\cdot0-7=-7')]),
                  r'Beräkna \(f(3)\) och \(f(0)\) var för sig och addera sedan.')


def u_2_497(g):
    har(g, 'För vilket x är \\(g(x)=0\\)?')
    return ers(g, _=[rub('Sätt funktionsuttrycket lika med 0', r'Sätt \(\frac x2+3\) lika med 0'),
                     rub('Gör samma sak i båda leden', 'Subtrahera 3 och multiplicera med 2'), (PIL, RAD)])


def u_2_514(g):
    har(g, 'Beräkna kostnaden för 6 besök.')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(x=6\) besök')]), 'x är antalet besök. Ersätt x med 6.')


def u_2_515(g):
    har(g, 'Hur hög är nivån efter 12 dygn?')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(t=12\) dygn'), (r'\cdot12=240-96', r'\cdot12' + RAD + r'=240-96')]),
                  'Ersätt t med 12 och multiplicera innan du subtraherar.')


def u_2_516(g):
    har(g, 'Funktionen \\(f(x)=x^2-4x\\) är given.')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(x=5\) i båda termerna')]),
                  'x finns på två ställen. Ersätt båda med 5.')


def u_2_517(g):
    har(g, 'Funktionen \\(f(x)=-2x^2+3\\) är given.')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(x=-2\): kvadrera först, multiplicera sedan'),
                            (r'+3=-8+3', r'+3' + RAD + r'=-8+3')]),
                  r'Räkna \((-2)^2\) först och multiplicera sedan med \(-2\).')


def u_2_518(g):
    har(g, 'Hur många bakterier finns efter 3 timmar?')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(t=3\): \(2^3=8\)')]),
                  r'Räkna potensen \(2^3\) först och multiplicera sedan med 500.')


def u_2_519(g):
    har(g, 'Beräkna \\(f(4)-f(6)\\).')
    return med_lt(ers(g, _=[rub(SATT, r'Sätt in \(x=4\) och \(x=6\)'), rub('Subtrahera', r'Subtrahera \(f(6)\) från \(f(4)\)'),
                            (r',\qquad f(6)', RAD + r'f(6)')]),
                  r'Beräkna \(f(4)\) och \(f(6)\) var för sig. Vad är \(\frac{12}4\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
