r"""Kvalitetslyft fas 5, Ma2c: linjara_ekvationssystem, första delen 1.25–1.351 (22 uppgifter, 2026-12-21).

Facit saknade rubriker och hade ⇒- och ⟺-kedjor, hakparenteser med punkt efter och tomma meningar. 1.281–1.284
hade bara ”Eliminera en variabel och lös sedan den återstående ekvationen. Lösningen blir …” och visar nu hela
lösningen. Sex uppgifter hade samma två mallar till ledtrådar och får egna. 1.198 säger ”Maja” i stället för
”eleven”. 1.306 och 1.351 har facit uppdelat i a), b) och c). Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-linjara-ekvationssystem-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'linjara_ekvationssystem'
ADD = 'Additionsmetoden'
SUB = 'Substitutionsmetoden'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def delar(g, *d, ledtrad=None, **ovr):
    ut = sla_ihop(delf(g, *d), ovr)
    if ledtrad is not None:
        ut['ledtrad'] = p(ledtrad)
    return ut


def system(e1, e2):
    return mt(rf'\begin{{cases}}{e1}\\{e2}\end{{cases}}')


# ---------------------------------------------------------------- lös systemet

def u_1_29(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', p(r'\(y\) och \(-y\) tar ut varandra.'),
            mt(r'(x+y)+(x-y)=11+1'), mt(r'2x=12'), mt(r'x=6')),
         li(r'Sätt in \(x=6\) i \(x+y=11\)', mt(r'6+y=11'), mt(r'y=5')),
         li(r'Kontroll i \(x-y=1\)', mt(r'6-5=1'))],
        r'\(x=6\) och \(y=5\).', r'Vad händer med \(y\)-termerna om du adderar ekvationerna?')


def u_1_59(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', mt(r'(2x+y)+(x-y)=10+2'), mt(r'3x=12'),
            mt(r'x=4')),
         li(r'Sätt in \(x=4\) i \(x-y=2\)', mt(r'4-y=2'), mt(r'y=2')),
         li(r'Kontroll i \(2x+y=10\)', mt(r'2\cdot4+2=10'))],
        r'\((x,\ y)=(4,\ 2)\)')


def u_1_92(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', mt(r'(2x+y)+(x-y)=11+1'), mt(r'3x=12'),
            mt(r'x=4')),
         li(r'Sätt in \(x=4\) i \(x-y=1\)', mt(r'4-y=1'), mt(r'y=3')),
         li(r'Kontroll i \(2x+y=11\)', mt(r'2\cdot4+3=11'))],
        r'\((x,\ y)=(4,\ 3)\)', r'\(y\)-termerna har motsatta tecken. Vad händer om du adderar ekvationerna?')


def u_1_127(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', p(r'\(2y\) och \(-2y\) tar ut varandra.'),
            mt(r'(3x+2y)+(x-2y)=7+1'), mt(r'4x=8'), mt(r'x=2')),
         li(r'Sätt in \(x=2\) i \(x-2y=1\)', mt(r'2-2y=1'), mt(r'-2y=-1'), mt(r'y=\dfrac12')),
         li(r'Kontroll i \(3x+2y=7\)', mt(r'3\cdot2+2\cdot\dfrac12=7'))],
        r'\((x,\ y)=\left(2,\ \dfrac12\right)\)',
        r'Välj additionsmetoden. \(y\)-termerna har redan motsatta koefficienter.')


def u_1_259(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', mt(r'(x+y)+(2x-y)=9+3'), mt(r'3x=12'),
            mt(r'x=4')),
         li(r'Sätt in \(x=4\) i \(x+y=9\)', mt(r'4+y=9'), mt(r'y=5')),
         li(r'Kontroll i \(2x-y=3\)', mt(r'2\cdot4-5=3'))],
        r'\((x,\ y)=(4,\ 5)\)', r'Addera ekvationerna direkt, så försvinner \(y\).')


def u_1_281(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', mt(r'(2x+y)+(x-y)=9+0'), mt(r'3x=9'),
            mt(r'x=3')),
         li(r'Sätt in \(x=3\) i \(x-y=0\)', mt(r'3-y=0'), mt(r'y=3')),
         li(r'Kontroll i \(2x+y=9\)', mt(r'2\cdot3+3=9'))],
        r'\((3,\ 3)\)', r'Den andra ekvationen säger att \(x=y\). Sätt in det i den första.')


def u_1_282(g):
    return en(
        [li(rf'{ADD}: subtrahera den andra ekvationen från den första', p(r'Båda har termen \(y\), som då försvinner.'),
            mt(r'(3x+y)-(x+y)=11-7'), mt(r'2x=4'), mt(r'x=2')),
         li(r'Sätt in \(x=2\) i \(x+y=7\)', mt(r'2+y=7'), mt(r'y=5')),
         li(r'Kontroll i \(3x+y=11\)', mt(r'3\cdot2+5=11'))],
        r'\((2,\ 5)\)', r'Båda ekvationerna har termen \(y\). Vad händer om du subtraherar dem?')


def u_1_283(g):
    return en(
        [li(rf'{ADD}: subtrahera den andra ekvationen från den första', p(r'Båda har termen \(x\), som då försvinner.'),
            mt(r'(x+2y)-(x-y)=8-2'), mt(r'3y=6'), mt(r'y=2')),
         li(r'Sätt in \(y=2\) i \(x-y=2\)', mt(r'x-2=2'), mt(r'x=4')),
         li(r'Kontroll i \(x+2y=8\)', mt(r'4+2\cdot2=8'))],
        r'\((4,\ 2)\)', r'Båda ekvationerna har termen \(x\). Vad händer om du subtraherar dem?')


def u_1_284(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', mt(r'(2x-y)+(x+y)=1+8'), mt(r'3x=9'),
            mt(r'x=3')),
         li(r'Sätt in \(x=3\) i \(x+y=8\)', mt(r'3+y=8'), mt(r'y=5')),
         li(r'Kontroll i \(2x-y=1\)', mt(r'2\cdot3-5=1'))],
        r'\((3,\ 5)\)', r'\(y\)-termerna har motsatta tecken. Addera ekvationerna.')


def u_1_25(g):
    return en(
        [li(r'Sätt in \((2,\ 3)\) i båda ekvationerna',
            p(r'Den andra ekvationen: \(2\cdot2+3=7\). Det stämmer.'),
            p(r'Den första ekvationen: \(4\cdot2-3\cdot3=-1\), inte 5.'),
            p(r'En lösning måste uppfylla båda ekvationerna, så Samirs svar är fel.')),
         li(rf'{SUB}: lös ut \(y\) ur den andra ekvationen', mt(r'y=7-2x')),
         li(r'Sätt in \(y=7-2x\) i den första ekvationen', mt(r'4x-3(7-2x)=5'), mt(r'4x-21+6x=5'),
            mt(r'10x=26'), mt(r'x=\dfrac{13}{5}')),
         li(r'Beräkna \(y\)', mt(r'y=7-2\cdot\dfrac{13}{5}=\dfrac{35-26}{5}=\dfrac95'))],
        r'\((x,\ y)=\left(\dfrac{13}{5},\ \dfrac95\right)\)',
        r'Kontrollera först punkten genom att sätta in \(x\)- och \(y\)-värdet i båda ekvationerna.')


def u_1_198(g):
    return en(
        [li(r'Sätt in \(x=3\) och \(y=2\) i den första ekvationen', mt(r'2\cdot3-2=4'), p('Det stämmer.')),
         li(r'Sätt in \(x=3\) och \(y=2\) i den andra ekvationen', mt(r'3+3\cdot2=9'), p('Det stämmer också.')),
         li('En lösning ska uppfylla båda ekvationerna', p(r'Punkten \((3,\ 2)\) gör det.'))],
        'Ja, Maja har rätt.')


def u_1_140(g):
    return en(
        [li('Översätt meningarna till ett ekvationssystem',
            p(r'Låt \(x\) vara det större talet och \(y\) det mindre.'), system(r'x+y=34', r'x-4=2y')),
         li(rf'{SUB}: lös ut \(x\) ur den andra ekvationen', mt(r'x=2y+4')),
         li(r'Sätt in \(x=2y+4\) i den första ekvationen', mt(r'2y+4+y=34'), mt(r'3y=30'), mt(r'y=10')),
         li(r'Beräkna \(x\) och kontrollera', mt(r'x=2\cdot10+4=24'), p(r'Kontroll: \(24+10=34\) och '
                                                                       r'\(24-4=20=2\cdot10\).'))],
        'Talen är 24 och 10.')


def u_1_258(g):
    return en(
        [li('Ställ upp ett ekvationssystem',
            p(r'Låt \(v\) vara antalet vuxenbiljetter och \(e\) antalet elevbiljetter.'),
            system(r'v+e=26', r'10v+6e=212')),
         li(rf'{ADD}: multiplicera den första ekvationen med 6', mt(r'6v+6e=156')),
         li(r'Subtrahera den från den andra ekvationen så att \(e\) försvinner', mt(r'10v-6v=212-156'),
            mt(r'4v=56'), mt(r'v=14')),
         li(r'Beräkna \(e\) och kontrollera', mt(r'e=26-14=12'),
            p(r'Kontroll: \(10\cdot14+6\cdot12=140+72=212\).'))],
        '14 vuxenbiljetter och 12 elevbiljetter.',
        r'Låt \(v\) och \(e\) vara antalen biljetter. Den ena ekvationen handlar om antalet, den andra om '
        r'intäkten.')


def u_1_335(g):
    return en(
        [li(r'Potenslagen \(a^{m+n}=a^m\cdot a^n\)', mt(r'2^{x+2}=4\cdot2^x'), mt(r'3^{y+1}=3\cdot3^y')),
         li(r'Inför \(u=2^x\) och \(v=3^y\)', p('Då blir systemet linjärt:'), system(r'u+v=17', r'4u-3v=5')),
         li(rf'{SUB}: sätt in \(v=17-u\) i den andra ekvationen', mt(r'4u-3(17-u)=5'), mt(r'7u-51=5'),
            mt(r'u=8'), p(r'Då är \(v=17-8=9\).')),
         li(r'Gå tillbaka till \(x\) och \(y\)', mt(r'2^x=8=2^3'), mt(r'x=3'), mt(r'3^y=9=3^2'), mt(r'y=2')),
         li(r'Kontroll i båda ekvationerna', p(r'\(8+9=17\) och \(2^5-3^3=32-27=5\).'))],
        r'\(x=3\) och \(y=2\).')


# ---------------------------------------------------------------- parametrar

def u_1_30(g):
    return en(
        [li('Oändligt många lösningar: ekvationerna beskriver samma linje',
            p('Då är den andra ekvationen den första multiplicerad med ett tal.')),
         li(r'Jämför \(x\)-termerna och högerleden', p(r'\(4x=2\cdot2x\) och \(14=2\cdot7\), så talet är 2.')),
         li(r'\(y\)-termerna ska också dubbleras', mt(r'2a=6'), mt(r'a=3'))],
        r'\(a=3\)')


def u_1_79(g):
    return en(
        [li('Oändligt många lösningar: ekvationerna beskriver samma linje',
            p(r'Jämför \(x\)-termerna och högerleden: \(3x=3\cdot x\) och \(15=3\cdot5\).')),
         li('Multiplicera den första ekvationen med 3', mt(r'3x+6y=15')),
         li(r'Jämför \(y\)-termerna', mt(r'k=6'))],
        r'\(k=6\)')


def u_1_260(g):
    return en(
        [li('Oändligt många lösningar: ekvationerna beskriver samma linje',
            p(r'Jämför \(x\)-termerna och högerleden: \(2x=2\cdot x\) och \(14=2\cdot7\).')),
         li('Multiplicera den första ekvationen med 2', mt(r'2x+4y=14')),
         li(r'Jämför \(y\)-termerna', mt(r'a=4'))],
        r'\(a=4\)')


def u_1_279(g):
    return en(
        [li('Ingen lösning: linjerna är parallella men olika',
            p('Vänsterleden ska vara proportionella, men inte högerleden.')),
         li('Multiplicera den första ekvationen med 2', mt(r'4x+2ay=8')),
         li(r'Samma vänsterled som \(4x+6y=10\) kräver', mt(r'2a=6'), mt(r'a=3')),
         li(r'Kontroll: \(a=3\) ger en motsägelse', p(r'Ekvationerna blir \(4x+6y=8\) och \(4x+6y=10\). Samma '
                                                      r'vänsterled kan inte vara både 8 och 10.'))],
        r'\(a=3\)')


def u_1_108(g):
    return en(
        [li(r'Sätt \(y=x\) i den andra ekvationen', mt(r'3x-x=4'), mt(r'2x=4'), mt(r'x=2'),
            p(r'Då är också \(y=2\).')),
         li(r'Sätt in \(x=y=2\) i den första ekvationen', mt(r'2(a+1)+2\cdot2=10'), mt(r'2a+6=10'), mt(r'a=2'))],
        r'\(a=2\)')


def u_1_257(g):
    return en(
        [li('Subtrahera den andra ekvationen från den första', mt(r'ax+y-x-ay=0'), mt(r'(a-1)x-(a-1)y=0'),
            mt(r'(a-1)(x-y)=0')),
         li(r'\(a=1\) ger oändligt många lösningar', p(r'Båda ekvationerna blir \(x+y=6\).')),
         li(r'\(a\ne1\) ger \(x=y\)', p(r'Sätt in \(y=x\) i den första ekvationen:'), mt(r'(a+1)x=6')),
         li(r'\(a=-1\) ger ingen lösning', p(r'Då blir ekvationen \(0\cdot x=6\), som saknar lösning.')),
         li(r'För övriga \(a\) finns exakt en lösning', mt(r'x=y=\dfrac{6}{a+1}'))],
        r'Exakt en lösning när \(a\ne1\) och \(a\ne-1\). Då är \(x=y=\dfrac{6}{a+1}\).',
        r'Subtrahera ekvationerna. Undersök sedan för sig de värden på \(a\) som gör \(a-1\) eller \(a+1\) '
        r'till noll.')


# ---------------------------------------------------------------- uppgifter i flera delar

def u_1_306(g):
    return delar(
        g,
        ([li(r'Omkretsen \(2(\text{bredd}+\text{höjd})\) ger tre ekvationer',
             p(r'Halva omkretsen är 10, 16 och 8 cm:'),
             mt(r'\begin{cases}a+c=10&amp;(1)\\b+c=16&amp;(2)\\a+d=8&amp;(3)\end{cases}'),
             p('Det är fyra obekanta men bara tre ekvationer, så alla sidor kan inte bestämmas.')),
          li(r'Den fjärde rektangelns omkrets är \(2(b+d)\)',
             p(r'Räkna \((2)+(3)-(1)\), så att \(a\) och \(c\) tar ut varandra:'),
             mt(r'(b+c)+(a+d)-(a+c)'), mt(r'=16+8-10'), mt(r'b+d=14'), mt(r'2(b+d)=28'),
             p(r'Sidorna är inte bestämda. Både \(a=3,\ b=9,\ c=7,\ d=5\) och \(a=4,\ b=10,\ c=6,\ d=4\) '
               r'fungerar, men \(b+d=14\) i båda fallen.'))],
         '28 cm.'),
        ([li(r'En kvadrat ger en fjärde ekvation', p(r'Bredden \(a+b\) är lika med höjden \(c+d\):'),
             mt(r'a+b=c+d')),
          li(r'Sätt in \(b=16-c\) och \(d=8-a\) från (2) och (3)', mt(r'a+16-c=c+8-a'), mt(r'2a-2c=-8'),
             mt(r'a-c=-4')),
          li(r'Addera \(a-c=-4\) och \(a+c=10\)', mt(r'2a=6'), mt(r'a=3'),
             p(r'Då är \(c=7\), \(b=16-7=9\) och \(d=8-3=5\).')),
          li(r'Den fjärde rektangelns area: \(b\cdot d\)', mt(r'9\cdot5=45'),
             p(r'Kontroll: \(a+b=12\) och \(c+d=12\).'))],
         '45 cm².'),
        ([li(r'Den fjärde rektangeln är en kvadrat: \(d=b\)', p(r'Sätt in \(d=b\) i (3):'), mt(r'a+b=8')),
          li(r'Subtrahera \(a+b=8\) från \(b+c=16\)', mt(r'c-a=8')),
          li(r'Addera \(c-a=8\) och \(a+c=10\)', mt(r'2c=18'), mt(r'c=9'),
             p(r'Då är \(a=1\) och \(b=d=16-9=7\).')),
          li('Kontroll av de tre omkretsarna', mt(r'2(1+9)=20'), mt(r'2(7+9)=32'), mt(r'2(1+7)=16'))],
         '7 cm.'),
        ledtrad=r'Skriv en ekvation för varje given omkrets. Du kan inte bestämma alla sidor, men pröva att '
                r'addera och subtrahera ekvationerna så att \(b+d\) blir kvar. I b) och c) ger den nya '
                r'informationen en fjärde ekvation.')


def u_1_351(g):
    return delar(
        g,
        ([li(r'Längden efter \(t\) timmar', mt(r'L_1=30-2t'), mt(r'L_2=20-0{,}8t'),
             p(r'Det första ljuset brinner ut efter \(30/2=15\) timmar.')),
          li('Ljusen är lika långa när uttrycken är lika', mt(r'30-2t=20-0{,}8t'), mt(r'10=1{,}2t'),
             mt(r't=\dfrac{10}{1{,}2}=\dfrac{25}{3}\approx8{,}33')),
          li('Kontroll: längden då', p(r'Båda är \(30-2\cdot\dfrac{25}{3}=\dfrac{40}{3}\approx13{,}3\) cm.'))],
         r'Efter cirka 8,33 timmar.'),
        ([li(r'Det andra ljuset är dubbelt så långt: \(L_2=2L_1\)', mt(r'20-0{,}8t=2(30-2t)'),
             mt(r'20-0{,}8t=60-4t'), mt(r'3{,}2t=40'), mt(r't=12{,}5')),
          li('Kontroll: det första ljuset brinner fortfarande',
             p(r'\(12{,}5\lt15\). Då är \(L_1=5\) cm och \(L_2=10\) cm.'))],
         'Efter 12,5 timmar.'),
        ledtrad=r'Skriv ett uttryck för varje ljus längd efter \(t\) timmar. Kontrollera att ljusen inte har '
                r'brunnit ut.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
