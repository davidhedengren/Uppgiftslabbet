r"""Kvalitetslyft fas 5, Ma2c: linjara_representationer, första delen 1.12–1.689 (23 uppgifter, 2026-12-21).

Facit saknade rubriker och hade ⇒-kedjor, hakparenteser med punkt efter och meningar utan innehåll (”Det ger
riktningskoefficienten och därefter kan konstanttermen bestämmas.” som första steg). Fyra uppgifter hade samma ledtråd
(”För en linjär funktion är förändringen i y proportionell mot förändringen i x …”), och delkorten i 1.12 och 1.123
saknade ledtrådar. 1.684–1.689 och 1.234 hade facit i löpande text. 1.233 löses med pq-formeln i stället för en
gissad faktorisering (Ma2-undantaget i FACITMALL), och 1.265 är kortare. Delfacit a) i 1.104 och 1.123 räknar inte
längre ut k, som ingår i svaret på b). Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-linjara-representationer-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'linjara_representationer'
K = r'Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
FORM = r'Räta linjens ekvation: \(y=kx+m\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def delar(g, *d, ledtrad=None, **ovr):
    ut = sla_ihop(delf(g, *d), ovr)
    if ledtrad is not None:
        ut['ledtrad'] = p(ledtrad)
    return ut


# ---------------------------------------------------------------- tabeller

def u_1_12(g):
    return delar(g, (
        [li(r'Läs av hur mycket \(f(x)\) ändras när \(x\) ökar',
            p(r'Från \(x=-2\) till \(x=0\) ökar \(x\) med 2, och \(f(x)\) minskar från 9 till 5, alltså med 4.'),
            mt(r'k=\dfrac{5-9}{0-(-2)}=\dfrac{-4}{2}=-2')),
         li(r'\(m\) är funktionsvärdet när \(x=0\)', p(r'Tabellen visar \(f(0)=5\), så \(m=5\).')),
         li(r'Kontroll med \(x=3\)', mt(r'-2\cdot3+5=-1'), p('Det stämmer med tabellen.'))],
        r'\(f(x)=-2x+5\)',
        r'Hur mycket ändras \(f(x)\) när \(x\) ökar från \(-2\) till 0? Vilket värde har \(f(x)\) när \(x=0\)?'), (
        [li(r'Sätt in \(x=8\) i \(f(x)=-2x+5\)', mt(r'f(8)=-2\cdot8+5'), mt(r'f(8)=-16+5=-11'))],
        r'\(f(8)=-11\)',
        r'Sätt in \(x=8\) i formeln. Tabellen räcker inte så långt.'))


def u_1_15(g):
    return en(
        [li(K, p(r'Tabellen ger punkterna \((-1,7)\) och \((1,3)\).'), mt(r'k=\dfrac{3-7}{1-(-1)}=\dfrac{-4}{2}=-2')),
         li(r'Sätt in punkten \((1,3)\) i \(y=-2x+m\)', mt(r'3=-2\cdot1+m'), mt(r'm=5')),
         li(r'Kontroll med \((3,-1)\)', mt(r'-2\cdot3+5=-1'))],
        r'\(y=-2x+5\)',
        r'Tabellen saknar \(x=0\). Räkna först ut \(k\) och sätt sedan in en punkt för att få \(m\).')


def u_1_207(g):
    return en(
        [li(r'\(m\) är \(y\)-värdet när \(x=0\)', p(r'Tabellen visar \(y=7\) när \(x=0\), så \(m=7\).')),
         li(K, mt(r'k=\dfrac{3-7}{2-0}=\dfrac{-4}{2}=-2'))],
        r'\(f(x)=-2x+7\)')


def u_1_232(g):
    return en(
        [li(K, p(r'Tabellen ger punkterna \((-1,7)\) och \((1,3)\).'), mt(r'k=\dfrac{3-7}{1-(-1)}=-2')),
         li(r'Sätt in punkten \((1,3)\) i \(f(x)=-2x+m\)', mt(r'3=-2\cdot1+m'), mt(r'm=5')),
         li(r'Kontroll med \((4,-3)\)', mt(r'-2\cdot4+5=-3'))],
        r'\(f(x)=-2x+5\)')


def u_1_266(g):
    return en(
        [li(K, mt(r'k=\dfrac{8-4}{2-0}=2')),
         li(r'\(m\) är funktionsvärdet när \(x=0\)', p(r'\(f(0)=4\), så \(m=4\).')),
         li(r'Kontroll med \(x=5\)', mt(r'2\cdot5+4=14'))],
        r'\(f(x)=2x+4\)',
        r'Använd två kolumner för att hitta lutningen. Tabellen innehåller \(x=0\), så \(m\) kan läsas av direkt.')


def u_1_267(g):
    return en(
        [li(r'Tabell A: ändringen i \(y\) per steg i \(x\)',
            mt(r'\dfrac{10-4}{2-0}=3'), mt(r'\dfrac{19-10}{5-2}=3'), mt(r'\dfrac{25-19}{7-5}=3'),
            p(r'Ökningen är 3 per \(x\)-enhet hela tiden, så tabell A är linjär.')),
         li(r'Tabell B: ändringen i \(y\) per steg i \(x\)',
            mt(r'\dfrac{10-4}{2-0}=3'), mt(r'\dfrac{18-10}{5-2}=\dfrac83'),
            p('Ökningen är inte densamma, så tabell B är inte linjär.')),
         li(FORM, p(r'Tabell A har \(k=3\) och \(y=4\) när \(x=0\), så \(m=4\).'), mt(r'y=3x+4'))],
        r'Tabell A är linjär och har formeln \(y=3x+4\).',
        r'En linjär tabell har samma ändring i \(y\) per \(x\)-enhet mellan alla par av punkter. Tänk på att '
        r'\(x\) inte ökar lika mycket varje steg.')


def u_1_340(g):
    return en(
        [li(r'Ändringen i \(y\) per \(x\)-enhet mellan närliggande punkter',
            mt(r'\dfrac{20-11}{5-2}=3'), mt(r'\dfrac{27-20}{7-5}=3{,}5'), mt(r'\dfrac{35-27}{10-7}\approx2{,}67'),
            mt(r'\dfrac{47-35}{14-10}=3')),
         li(r'De två avvikande värdena har punkten vid \(x=7\) gemensam',
            p(r'De övriga punkterna passar \(k=3\). Med \((2,11)\) blir \(m=11-6=5\).'), mt(r'y=3x+5'),
            p(r'Kontroll: \(3\cdot10+5=35\) och \(3\cdot14+5=47\).')),
         li(r'Rätt värde vid \(x=7\)', mt(r'y=3\cdot7+5=26'))],
        r'Vid \(x=7\), där \(y\) borde vara 26.')


def u_1_104(g):
    return delar(g, (
        [li(r'Ändringen i \(y\) i de tre första kolumnerna',
            p(r'När \(x\) ökar med 2 minskar \(y\) med 4: från 7 till 3 och från 3 till \(-1\).')),
         li(r'Samma ändring ett steg till', mt(r'-1-4=-5'), p(r'Vid \(x=4\) står \(-4\), men det ska vara \(-5\).'))],
        r'\(-5\)',
        r'Hur mycket ändras \(y\) när \(x\) ökar med 2 i de tre första kolumnerna?'), (
        [li(K, mt(r'k=\dfrac{3-7}{0-(-2)}=\dfrac{-4}{2}=-2')),
         li(r'\(m\) är \(y\)-värdet när \(x=0\)', p(r'Tabellen visar \(y=3\) när \(x=0\), så \(m=3\).'))],
        r'\(y=-2x+3\)',
        r'Använd de tre första kolumnerna för att bestämma riktningskoefficienten \(k\). Tabellen innehåller \(x=0\).'))


def u_1_123(g):
    return delar(g, (
        [li('Ändringen mellan de värden som passar ihop',
            p(r'\(x\) ökar med 3 i varje steg. Från 13 till 7 minskar funktionsvärdet med 6. Om \(-5\) vid '
              r'\(x=5\) stämmer ska värdet minska med 6 i varje steg.')),
         li(r'Rätta funktionsvärdet vid \(x=2\)', mt(r'7-6=1'), p(r'Kontroll: \(1-6=-5\), som står vid \(x=5\).'))],
        r'Funktionsvärdet vid \(x=2\) ska vara 1.',
        r'\(x\) ökar med 3 i varje steg. Hur mycket ska funktionsvärdet då ändras i varje steg?'), (
        [li(K, mt(r'k=\dfrac{7-13}{-1-(-4)}=\dfrac{-6}{3}=-2')),
         li(r'Sätt in punkten \((-1,7)\) i \(f(x)=-2x+m\)', mt(r'7=-2\cdot(-1)+m'), mt(r'm=5'))],
        r'\(f(x)=-2x+5\)',
        r'Räkna ut \(k\) med två värden som stämmer. Sätt sedan in en punkt för att få \(m\).'),
        ledtrad=r'Eftersom \(x\)-värdena ökar lika mycket varje steg ska funktionsvärdena också ändras lika mycket '
                r'varje steg.')


# ---------------------------------------------------------------- funktionsvärden och modeller

def u_1_13(g):
    return en(
        [li(K, p(r'\(f(-1)=8\) och \(f(5)=-4\) ger punkterna \((-1,8)\) och \((5,-4)\).'),
            mt(r'k=\dfrac{-4-8}{5-(-1)}=\dfrac{-12}{6}=-2')),
         li(r'Sätt in punkten \((-1,8)\) i \(f(x)=-2x+m\)', mt(r'8=-2\cdot(-1)+m'), mt(r'm=6')),
         li(r'Lös \(f(x)=2\)', mt(r'-2x+6=2'), mt(r'-2x=-4'), mt(r'x=2'))],
        r'\(x=2\)',
        r'Skriv funktionsvärdena som punkter. Bestäm \(k\) och \(m\), och lös sedan \(f(x)=2\).')


def u_1_112(g):
    return en(
        [li(K, p(r'Punkterna är \((2,9)\) och \((7,-1)\).'), mt(r'k=\dfrac{-1-9}{7-2}=\dfrac{-10}{5}=-2')),
         li(r'Sätt in punkten \((2,9)\) i \(f(x)=-2x+m\)', mt(r'9=-2\cdot2+m'), mt(r'm=13')),
         li(r'Lös \(f(x)=5\)', mt(r'-2x+13=5'), mt(r'-2x=-8'), mt(r'x=4'))],
        r'\(x=4\)')


def u_1_76(g):
    return delar(g, (
        [li(r'Startvärde och ändring per minut',
            p(r'Från början finns 850 liter, och varje minut minskar mängden med 32 liter.'), mt(r'V(t)=850-32t'))],
        r'\(V(t)=850-32t\)',
        r'Vilken mängd finns från början, och hur ändras mängden varje minut?'), (
        [li(r'Sätt \(V(t)=530\)', mt(r'850-32t=530')),
         li(r'Subtrahera 530 och addera \(32t\)', mt(r'320=32t'), mt(r't=10')),
         li('Kontroll', p(r'På 10 minuter tappas \(32\cdot10=320\) liter ut, och \(850-320=530\).'))],
        'Efter 10 minuter.',
        r'Sätt den återstående mängden lika med 530 liter och lös ut \(t\).'))


def u_1_234(g):
    return delar(g, (
        [li(r'Sätt in \(x=5\) i \(K(x)=45+12x\)', mt(r'K(5)=45+12\cdot5'), mt(r'K(5)=45+60=105'))],
        '105 kr',
        r'Sätt in \(x=5\) i formeln.'), (
        [li(r'45 är kostnaden när \(x=0\)',
            p('Talet 45 beror inte på hur många timmar cykeln hyrs. Det är en fast avgift, och till den kommer '
              '12 kr per timme.'))],
        'En fast avgift på 45 kr.',
        'Vilken del av formeln är oberoende av antalet timmar?'))


def u_1_216(g):
    return delar(g, (
        [li('Läs av punkterna', p(r'Punkterna är \((0,2)\), \((1,4)\), \((2,6)\), \((3,8)\) och \((4,10)\).')),
         li(r'\(k\): ändringen i \(y\) när \(x\) ökar med 1', p(r'\(y\) ökar med 2 för varje steg, så \(k=2\).')),
         li(r'\(m\) är \(y\)-värdet när \(x=0\)', p(r'\(m=2\)'), mt(r'y=2x+2'))],
        r'\(y=2x+2\)'), (
        [li(r'Sätt in \(x=12\) i \(y=2x+2\)', mt(r'y=2\cdot12+2=26'))],
        r'\(y=26\)'),
        ledtrad=r'Läs av hur mycket \(y\) ökar när \(x\) ökar med 1, och var punkterna börjar på \(y\)-axeln.')


def u_1_55(g):
    tabell = re.findall(r'<table.*?</table>', g['s'], re.S)
    assert len(tabell) == 1
    return delar(g, (
        [li('Läs av två punkter på linjen', p(r'Linjen går genom de markerade punkterna \((0,6)\) och \((2,3)\).')),
         li(K, mt(r'k=\dfrac{3-6}{2-0}=-\dfrac32=-1{,}5')),
         li(r'\(m\) är där linjen skär \(y\)-axeln', p(r'\(m=6\)'), mt(r'y=-1{,}5x+6'))],
        r'\(y=-1{,}5x+6\)'), (
        [li(r'Sätt in \(x=-2\), 0, 2 och 4 i \(y=-1{,}5x+6\)',
            mt(r'-1{,}5\cdot(-2)+6=9'), p(r'och på samma sätt 6, 3 och 0.'), tabell[0])],
        r'\(y=9\), 6, 3 och 0.'), (
        [li(r'\(k=-1{,}5\) i grafen', p('Linjen går 1,5 steg nedåt för varje steg åt höger.')),
         li(r'\(k=-1{,}5\) i tabellen', p(r'När \(x\) ökar med 2 minskar \(y\) med 3, alltså med 1,5 per steg.'))],
        r'I grafen sjunker linjen 1,5 enheter för varje steg åt höger, och i tabellen minskar \(y\) med 3 när \(x\) '
        r'ökar med 2.'),
        ledtrad=r'Läs av två punkter för att få \(k\). Lutningen syns i grafen som steg åt höger och nedåt, och i '
                r'tabellen som ändringen mellan kolumnerna.')


def u_1_233(g):
    return en(
        [li(r'Skriv \(k\) och \(m\) med \(a\) och \(b\)',
            p(r'Linjen går genom \((a,0)\) och \((0,b)\), så \(m=b\) och'), mt(r'k=\dfrac{b-0}{0-a}=-\dfrac ba')),
         li(r'Punkten \((3,2)\) och villkoret \(b=12-a\)',
            mt(r'2=-\dfrac ba\cdot3+b'), p(r'Multiplicera med \(a\):'), mt(r'2a=-3b+ab'),
            p(r'Sätt in \(b=12-a\):'), mt(r'2a=-3(12-a)+a(12-a)'), mt(r'2a=-36+3a+12a-a^2'), mt(r'a^2-13a+36=0')),
         li(r'pq-formeln: \(a=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)', p(r'Här är \(p=-13\) och \(q=36\).'),
            mt(r'a=6{,}5\pm\sqrt{42{,}25-36}'), mt(r'a=6{,}5\pm2{,}5'), p(r'\(a=4\) eller \(a=9\).')),
         li('Två linjer',
            p(r'\(a=4\) ger \(b=8\) och \(k=-2\): \(y=-2x+8\).'),
            p(r'\(a=9\) ger \(b=3\) och \(k=-\frac13\): \(y=-\frac13x+3\).'),
            p(r'Kontroll: \(-2\cdot3+8=2\) och \(-\frac13\cdot3+3=2\).'))],
        r'Linjerna är \(y=-2x+8\) och \(y=-\frac13x+3\).',
        r'Linjen skär axlarna i \((a,0)\) och \((0,b)\). Skriv \(k\) och \(m\) med \(a\) och \(b\), och använd '
        r'\(a+b=12\).')


def u_1_265(g):
    return en(
        [li(r'Första villkoret ger lutningen', mt(r'k=\dfrac{12}{3}=4'), p(r'Funktionen är alltså \(f(x)=4x+m\).')),
         li(r'Andra villkoret: sätt in punkten \((a,2a+5)\)', mt(r'2a+5=4a+m'), mt(r'm=5-2a')),
         li(r'\(m\) beror på \(a\)',
            p(r'\(m\) måste vara samma tal för alla \(a\), men \(5-2a\) ändras när \(a\) ändras. Punkterna '
              r'\((a,2a+5)\) ligger på linjen \(y=2x+5\), som har lutningen 2, inte 4.'))],
        'Nej. Villkoren går inte ihop, så ingen linjär funktion uppfyller båda.')


# ---------------------------------------------------------------- figurer

def u_1_684(g):
    return en(
        [li(r'\(m\) är där linjen skär \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i 3, så \(m=3\).')),
         li(K, p(r'Linjen går genom de markerade punkterna \((0,3)\) och \((2,2)\).'),
            mt(r'k=\dfrac{2-3}{2-0}=-\dfrac12=-0{,}5'))],
        r'\(k=-0{,}5\) och \(m=3\)',
        r'Var skär linjen \(y\)-axeln? Hur mycket ändras \(y\) när \(x\) ökar med 2?')


def u_1_685(g):
    return en(
        [li(r'Läs av \(k\) och \(m\) i \(y=-2x+1\)',
            p(r'\(m=1\): linjen skär \(y\)-axeln i 1. \(k=-2\): linjen går 2 steg nedåt för varje steg åt höger.')),
         li('Jämför med linjerna',
            p(r'B skär \(y\)-axeln i 1 men lutar uppåt. C lutar nedåt lika brant men skär \(y\)-axeln i \(-2\). '
              r'Bara A skär \(y\)-axeln i 1 och lutar nedåt med \(k=-2\).'))],
        'A', r'Kontrollera var linjen skär \(y\)-axeln och om den lutar uppåt eller nedåt.')


def u_1_686(g):
    return en(
        [li(K, p(r'Linjen går genom \((0,40)\) och \((5,100)\).'), mt(r'k=\dfrac{100-40}{5-0}=\dfrac{60}{5}=12')),
         li('Lutningen är priset per kilometer',
            p(r'Priset ökar med 12 kr för varje kilometer. Startavgiften är 40 kr, där linjen skär \(y\)-axeln.'))],
        '12 kr per kilometer.')


def u_1_687(g):
    return en(
        [li('Var linjerna skär varandra',
            p(r'Linjerna skär varandra vid 6 GB, där båda kostar 99 kr. B kostar \(39+10\cdot6=99\) kr.')),
         li('Vilken linje ligger lägst',
            p('Till vänster om skärningspunkten ligger B under A, och till höger ligger B över A.'))],
        'När man använder mindre än 6 GB per månad.')


def u_1_688(g):
    return en(
        [li(FORM, p(r'Linjen skär \(y\)-axeln i 1 och går genom \((4,3)\).'), mt(r'k=\dfrac{3-1}{4-0}=0{,}5'),
            mt(r'y=0{,}5x+1')),
         li(r'Sätt in \(x=20\)', mt(r'y=0{,}5\cdot20+1=11'))],
        r'\(y=11\)')


def u_1_689(g):
    return en(
        [li(K, p(r'Linjen i figuren går genom \((0,2)\) och \((2,5)\).'), mt(r'k=\dfrac{5-2}{2-0}=1{,}5')),
         li('Parallella linjer har samma riktningskoefficient',
            p(r'Den nya linjen har \(k=1{,}5\) och skär \(y\)-axeln i \(-1\), så \(m=-1\).'), mt(r'y=1{,}5x-1'))],
        r'\(y=1{,}5x-1\)', r'Parallella linjer har samma \(k\)-värde.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
