r"""Kvalitetslyft fas 5, Ma1 kapitel 2, området `representationer`, första delen: 2.02–2.650 och 6.10–6.82
(50 uppgifter, 2026-12-21).

Ändringar:
- Facit med löpande text får steglistor med rubriker som säger vad som görs (2.16, 2.18, 2.19, 2.67, 2.71–2.74, 2.246,
  2.262, 2.330–2.339, 2.445, 2.446, 2.448, 2.501–2.503, 2.552, 6.11, 6.73–6.77 och 6.79–6.82). Värdetabeller i facit
  visas som tabeller.
- Mallrubriker säger vad som sätts in eller läses av (2.02, 2.75, 2.443, 2.550, 2.551, 6.10, 6.78). 6.31 fick en
  hel mening i stället för ”Därför gäller”, och raden med `\qquad` delas.
- Delkort och fristående uppgifter som delade samma ledtråd får egna (2.16, 2.18, 2.73, 2.445, 2.446, 2.498–2.503,
  2.550, 2.551 och 2.552).
- Namn i stället för pronomen: 2.74 (Hugo), 2.445 (Ali), 6.81 (Ella) och 2.648 (Moa i stället för ”en elev”).
- Delkorten 2.446 b får raden ”Du kan använda att \(s(t)=40+70t\).”
- Svarsraderna i 2.646–2.650 får kolon efter ”Svar”.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-representationer-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, lt_delar, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'representationer'
RAD = r'\]</div><div class="facit-matte">\['
SATT = 'Sätt in x-värdet i funktionsuttrycket'
GRAF = 'Lös ekvationen grafiskt: läs av x där graferna skär varandra'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        x = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' ')
        return re.sub(r'\s+', ' ', x.replace('&lt;', '<').replace('&gt;', '>'))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def tabell(xnamn, xs, ynamn, ys):
    rad = lambda namn, v: f'<tr><th>{namn}</th>' + ''.join(f'<td>{a}</td>' for a in v) + '</tr>'
    return f'<table class="data">{rad(xnamn, xs)}{rad(ynamn, ys)}</table>'


def byt_t(t, gammal, ny):
    assert t.count(gammal) == 1, gammal
    return t.replace(gammal, ny)


def u_2_02(g):
    har(g, 'Ett gymkort kostar 240 kr per månad och dessutom 35 kr per besök.')
    return ers(g, _=[rub('Addera kostnaderna', r'Fast avgift plus \(35x\)')])


def u_2_16(g):
    har(g, 'b) Gör en tabell för \\(n=0,3,8\\).')
    return delf(g, (
        [li('Tre böcker utan frakt', mt(r'3\cdot38=114\ \text{kr}')),
         li('Frakten är skillnaden mot 174 kr', mt(r'174-114=60\ \text{kr}')),
         li('Fast frakt plus 38 kr per bok', mt(r'K(n)=38n+60'))],
        r'\(K(n)=38n+60\)',
        'Vad kostar tre böcker utan frakt? Hur mycket mer blev det?'
    ), (
        [li(r'Sätt in \(n=0\), 3 och 8 i \(K(n)=38n+60\)', mt(r'K(0)=60'), mt(r'K(3)=38\cdot3+60=174'),
            mt(r'K(8)=38\cdot8+60=364')),
         li('Skriv värdena i en tabell', tabell(r'\(n\)', [0, 3, 8], r'\(K(n)\)', [60, 174, 364]))],
        r'\(K(0)=60\), \(K(3)=174\) och \(K(8)=364\)',
        r'Sätt in \(n=0\), \(n=3\) och \(n=8\). Vilket värde bör \(K(3)\) få enligt texten?'
    ))


def u_2_18(g):
    har(g, 'b) Beskriv geometriskt vad kvoten pris/vikt motsvarar.')
    return delf(g, (
        [li('Pris per viktenhet är kvoten pris/vikt', p(r'För en punkt \((x,\ y)\) är kvoten \(\frac yx\).')),
         li('Dra en linje från origo till varje punkt',
            p('Ju större kvot, desto brantare linje. Paketet vars linje från origo är brantast har högst pris per '
              'viktenhet.'))],
        'Dra linjer från origo till punkterna. Den brantaste linjen hör till paketet med högst pris per viktenhet.',
        'Hur räknar man ut pris per viktenhet för ett paket? Hur kan det synas i diagrammet?'
    ), (
        [li(r'Linjen från origo till punkten \((x,\ y)\)', p(r'Linjen går \(y\) steg uppåt på \(x\) steg åt höger.')),
         li(r'Lutningen är \(k=\frac{\Delta y}{\Delta x}\)', mt(r'k=\frac{y-0}{x-0}=\frac yx'))],
        'Kvoten pris/vikt är lutningen för linjen från origo till punkten.',
        r'Hur många steg uppåt och hur många steg åt höger går linjen från origo till punkten \((x,\ y)\)?'
    ))


def u_2_19(g):
    har(g, 'Vad betyder talen 1 200 och 75 i situationen?')
    return enkel([
        li(r'Sätt in \(t=0\)', mt(r'E(0)=1200-75\cdot0=1200'), p('1 200 Wh är energin i batteriet från början.')),
        li(r'Talet framför \(t\) är \(-75\)', p('För varje timme minskar energin med 75 Wh.')),
    ], '1 200 Wh är energin från början, och energin minskar med 75 Wh per timme.')


def u_2_67(g):
    har(g, 'Beräkna \\(f(-1)\\), \\(f(0)\\), \\(f(2)\\) och \\(f(4)\\).')
    return enkel([
        li(r'Sätt in \(x=-1\) och \(x=0\)', mt(r'f(-1)=2\cdot(-1)-1=-3'), mt(r'f(0)=2\cdot0-1=-1')),
        li(r'Sätt in \(x=2\) och \(x=4\)', mt(r'f(2)=2\cdot2-1=3'), mt(r'f(4)=2\cdot4-1=7')),
    ], r'\(f(-1)=-3\), \(f(0)=-1\), \(f(2)=3\) och \(f(4)=7\)')


def u_2_71(g):
    har(g, 'Beskriv förändringen med ord.')
    return enkel([
        li('Minskningen på 2 minuter', mt(r'90-78=12\ \text{liter}'), p('Samma minskning gäller mellan alla kolumner.')),
        li('Minskningen per minut', mt(r'\frac{12}{2}=6\ \text{liter per minut}')),
    ], 'Tanken innehåller 90 liter från början och förlorar 6 liter per minut.')


def u_2_72(g):
    har(g, 'En av tabellens uppgifter stämmer inte.')
    return enkel([
        li(r'Kontrollera \(x=0\) och \(x=2\) med \(f(x)=4x-3\)', mt(r'f(0)=-3'), mt(r'f(2)=4\cdot2-3=5'),
           p('Båda stämmer med tabellen.')),
        li(r'Kontrollera \(x=5\)', mt(r'f(5)=4\cdot5-3=17'), p('Tabellen visar 18, så det värdet är fel.')),
        li('Kontroll med beskrivningen i ord', p(r'Från \(-3\) ökar värdet med 4 fem gånger: \(-3+5\cdot4=17\).')),
    ], 'Värdet 18 är fel. Det ska vara 17.')


def u_2_73(g):
    har(g, 'b) Hur många gånger snabbare stiger den?')
    return delf(g, (
        [li('Samma volym varje sekund',
            p('Vattnet som rinner in fördelas över bottenytan. Ju mindre yta, desto högre blir lagret.')),
         li('Jämför ytorna', p('Kärl B har ytan 20 cm², som är mindre än A:s 40 cm².'))],
        'I kärl B, eftersom samma volym fördelas på en mindre yta.',
        'Om samma mängd vatten hälls i ett smalt och ett brett kärl, var blir vattnet högst?'
    ), (
        [li('Höjdökningen är volymen delad med ytan', p('Med samma volym blir höjdökningen större ju mindre ytan är.')),
         li('Hur många gånger större är ytan i A?', mt(r'\frac{40}{20}=2'), p('B har halva ytan, så vattnet stiger dubbelt så snabbt där.'))],
        'Dubbelt så snabbt.',
        'Hur många gånger större är bottenytan i A än i B?'
    ))


def u_2_74(g):
    fras = 'Visa att han inte kan vara säker'
    har(g, fras)
    return enkel([
        li('Tabellen visar bara tre värden',
           p(r'\(f(x)=2x+1\) passar, men andra funktioner kan ge samma tre värden.')),
        li(r'Lägg till en term som är 0 för \(x=0\), 1 och 2', mt(r'g(x)=2x+1+x(x-1)(x-2)'),
           p(r'För \(x=0\), 1 och 2 är en av faktorerna 0, så \(g\) ger också 1, 3 och 5.')),
        li(r'Jämför vid \(x=3\)', mt(r'g(3)=7+3\cdot2\cdot1=13'), p(r'Men \(2\cdot3+1=7\).')),
    ], r'Till exempel \(g(x)=2x+1+x(x-1)(x-2)\), som ger samma tabell men \(g(3)=13\).',
        t=byt_t(g['t'], fras, 'Visa att Hugo inte kan vara säker'))


def u_2_75(g):
    har(g, 'Hur mycket ökar \\(y\\) när \\(x\\) ökar med 1?')
    return ers(g, _=[rub('Läs av i tabellen', 'Jämför två y-värden som står bredvid varandra')])


def u_2_246(g):
    har(g, 'Vilket uttryck passar till tabellen?')
    return enkel([
        li(r'Värdet när \(x=0\)', p(r'Tabellen ger \(y=6\) när \(x=0\). Det är konstanttermen.')),
        li('Ökningen per steg', p(r'\(y\) ökar med 4 när \(x\) ökar med 1: 6, 10, 14, 18.')),
    ], r'\(y=4x+6\)')


def u_2_262(g):
    har(g, 'En cykeluthyrning kostar 80 kr i startavgift och 45 kr per timme.')
    return enkel([
        li(r'Startavgiften gäller redan vid \(t=0\)', p('80 kr betalas en gång.')),
        li('Timpriset gånger antalet timmar', mt(r'45t')),
    ], r'\(K(t)=80+45t\)')


def u_2_330(g):
    har(g, 'Startvärdet är 5 och värdet ökar med 3 för varje steg.')
    return enkel([
        li(r'Startvärdet är \(y\) när \(x=0\)', mt(r'm=5')),
        li(r'Ökningen per steg står framför \(x\)', mt(r'k=3')),
    ], r'\(y=3x+5\)')


def u_2_331(g):
    har(g, 'Sambandet mellan \\(x\\) och \\(y\\) är \\(y=12-2x\\).')
    return enkel([
        li(r'Sätt in \(x=0\)', mt(r'y=12-2\cdot0=12')),
        li(r'Talet framför \(x\) är \(-2\)', p(r'När \(x\) ökar med 1 minskar \(y\) med 2.')),
    ], r'Startvärdet är 12, och \(y\) minskar med 2 när \(x\) ökar med 1.')


def u_2_334(g):
    har(g, 'En taxiresa kostar 40 kr i fast avgift och 6 kr per kilometer.')
    return enkel([
        li('Den fasta avgiften betalas en gång per resa', p(r'Den är 40 kr, även när \(x=0\).')),
        li('6 kr för varje kilometer', mt(r'6x')),
    ], r'\(y=40+6x\)')


def u_2_335(g):
    har(g, 'Vad betyder talet \\(-15\\) i modellen?')
    return enkel([
        li(r'Talet framför \(t\) är förändringen per minut', p('Enheten är liter per minut.')),
        li('Minustecknet', p('Vattenmängden minskar.')),
    ], 'Vattenmängden minskar med 15 liter per minut.')


def u_2_337(g):
    har(g, 'Vilka värden har \\(y\\) när \\(x=0\\), 1 och 2?')
    return enkel([
        li(r'Sätt in \(x=0\)', mt(r'y=-0+5=5')),
        li(r'Sätt in \(x=1\) och \(x=2\)', mt(r'y=-1+5=4'), mt(r'y=-2+5=3')),
    ], '5, 4 och 3')


def u_2_339(g):
    har(g, 'Är sambandet linjärt?')
    return enkel([
        li('Skillnaderna mellan y-värdena', mt(r'4-2=2'), mt(r'8-4=4'), mt(r'16-8=8'),
           p('Skillnaderna är inte lika, så sambandet är inte linjärt.')),
        li('Kvoterna mellan y-värdena', p('Värdet fördubblas varje steg. Det är typiskt för ett exponentiellt samband.')),
    ], 'Nej, eftersom skillnaden mellan y-värdena inte är konstant.')


def u_2_443(g):
    har(g, 'En modell ges av \\(y=4x-1\\). Vilket värde saknas i tabellen?')
    return ers(g, _=[rub(SATT, r'Sätt in \(x=2\) i \(4x-1\)')])


def u_2_445(g):
    fras = 'Har han rätt?'
    har(g, fras)
    d = delf(g, (
        [li('Skillnaderna mellan y-värdena', mt(r'6-3=3'), mt(r'12-6=6'), mt(r'24-12=12'),
            p('Skillnaderna är inte lika, så sambandet är inte linjärt.')),
         li('Kvoterna mellan y-värdena', mt(r'\frac63=\frac{12}6=\frac{24}{12}=2'),
            p('Värdet fördubblas varje steg. Sambandet är exponentiellt.'))],
        'Nej. Skillnaderna är inte lika, så sambandet är inte linjärt.',
        'Är ökningen lika stor i varje steg?'
    ), (
        [li('Förändringsfaktorn är 2', p(r'\(y\) fördubblas när \(x\) ökar med 1.')),
         li(r'Gå ett steg bakåt till \(x=0\)', mt(r'C=\frac32=1{,}5')),
         li(r'Exponentialfunktion: \(y=C\cdot a^x\)', mt(r'y=1{,}5\cdot2^x'))],
        r'\(y=1{,}5\cdot2^x\)',
        r'y fördubblas varje steg. Vad är y när \(x=0\)?'
    ))
    d['t'] = byt_t(g['t'], fras, 'Har Ali rätt?')
    d['delar'][0]['t'] = byt_t(g['spelDelar'][0]['t'], fras, 'Har Ali rätt?')
    return d


def u_2_446(g):
    har(g, 'b) Gör en värdetabell för \\(t=0\\), \\(t=2\\) och \\(t=4\\).')
    d = delf(g, (
        [li('Startavståndet är 40 km', p(r'När \(t=0\) är bilen 40 km från hemmet.')),
         li('70 km tillkommer varje timme', mt(r's(t)=40+70t'))],
        r'\(s(t)=40+70t\)',
        'Hur långt hemifrån är bilen vid start, och hur mycket ökar avståndet per timme?'
    ), (
        [li(r'Sätt in \(t=0\), 2 och 4', mt(r's(0)=40'), mt(r's(2)=40+70\cdot2=180'), mt(r's(4)=40+70\cdot4=320')),
         li('Skriv värdena i en tabell', tabell(r'\(t\) (h)', [0, 2, 4], r'\(s\) (km)', [40, 180, 320]))],
        r'\(s(0)=40\), \(s(2)=180\) och \(s(4)=320\)',
        r'Sätt in \(t=2\) och \(t=4\) i formeln. Multiplicera först.'
    ))
    tb = g['spelDelar'][1]['t']
    assert 'Du kan använda' not in tb, g['id']
    d['delar'][1]['t'] = tb + r'<p><em>Du kan använda att \(s(t)=40+70t\).</em></p>'
    return d


def u_2_448(g):
    har(g, 'Startpriset är 500 kr.')
    return enkel([
        li(r'8 % per år: förändringsfaktorn \(1{,}08\)', mt(r'500\cdot1{,}08^{10}\approx1\,079\ \text{kr}')),
        li('40 kr per år: lika stort tillägg varje år', mt(r'500+40\cdot10=900\ \text{kr}')),
        li('Varför skillnaden växer',
           p('Första året är 8 % av 500 kr precis 40 kr. Sedan räknas 8 % på ett allt högre pris, medan den linjära '
             'modellen alltid lägger till 40 kr.')),
    ], 'Ökningen med 8 % per år ger högst pris, cirka 1 079 kr mot 900 kr.')


def u_2_498(g):
    har(g, 'En taxiresa kostar 40 kr i grundavgift och 12 kr per km.')
    return dict(ledtrad=p('Vilken del betalar man en gång, och vilken del betalar man för varje kilometer?'))


def u_2_499(g):
    har(g, 'Ett ljus är 20 cm och brinner ned 1,5 cm per timme.')
    return dict(ledtrad=p('Hur långt är ljuset från början? Blir det längre eller kortare för varje timme?'))


def u_2_500(g):
    har(g, 'Ett abonnemang kostar 99 kr per månad oavsett användning.')
    return dict(ledtrad=p('Ändras kostnaden när antalet minuter ökar?'))


def u_2_501(g):
    har(g, 'Vilket värde har y när x = 7?')
    return enkel([
        li('Ökningen per steg', p(r'När \(x\) ökar med 1 ökar \(y\) med 7.')),
        li(r'Fortsätt från \(x=4\) till \(x=7\)', p('Det är tre steg till.'), mt(r'y=33+3\cdot7=54')),
    ], r'\(y=54\)', ledtrad='Hur mycket ökar y när x ökar med 1? Hur många steg är det från x = 4 till x = 7?')


def u_2_502(g):
    har(g, 'Vilket värde har y när x = 14?')
    return enkel([
        li('Jämför y med x i varje kolumn', p(r'Kvoten \(\frac yx\) är \(2{,}5\) i alla kolumner.')),
        li(r'Proportionellt samband: \(y=2{,}5x\)', mt(r'y=2{,}5\cdot14=35')),
    ], r'\(y=35\)', ledtrad='Jämför y med x i varje kolumn. Vilket tal multipliceras x med?')


def u_2_503(g):
    har(g, 'Vilket värde har y när x = 30?')
    return enkel([
        li('Minskningen per steg', p(r'När \(x\) ökar med 5 minskar \(y\) med 15, alltså med 3 per enhet.')),
        li('Formel med startvärdet 60', mt(r'y=60-3x')),
        li(r'Sätt in \(x=30\)', mt(r'y=60-3\cdot30=-30')),
    ], r'\(y=-30\)', ledtrad='y är 60 när x är 0. Hur mycket minskar y för varje enhet i x?')


def u_6_10(g):
    har(g, 'Använd grafen för att lösa \\(3x+2=14\\).')
    return ers(g, _=[rub(GRAF, r'Rita \(y=14\) och läs av var den skär \(y=3x+2\)')])


def u_6_11(g):
    har(g, 'Vilket alternativ beskriver lösningen till')
    return enkel([
        li(r'Skärningen med linjen \(y=180\)', p(r'Graferna skär varandra vid ungefär \(x=7{,}04\).')),
        li('Grafen minskar', p(r'Till höger om skärningen ligger grafen under linjen, alltså är \(f(x)\lt180\) där.')),
    ], r'\(x\gt7{,}04\)')


def u_6_31(g):
    har(g, 'Du ritar graferna till \\(y=2x+1\\) och \\(y=7-x\\) i GeoGebra.')
    return ers(g, _=[('Båda funktionerna ger alltså samma y-värde för samma x. Därför gäller',
                      'Båda funktionerna ger alltså samma y-värde för samma x. Därför kan uttrycken sättas lika.'),
                     (r'=5,\qquad 7-2=5', r'=5' + RAD + r'7-2=5')])


def u_6_73(g):
    har(g, 'Du ska lösa ekvationen \\(1{,}5^x=6\\) med ett grafritande verktyg.')
    return enkel([
        li('Gör vänster- och högerledet till var sin graf', mt(r'y=1{,}5^x'), mt(r'y=6')),
        li('Bestäm skärningspunkten med verktyget', p(r'Skärningen ligger vid \(x\approx4{,}42\).')),
        li('Varför metoden fungerar', p(r'I skärningspunkten har graferna samma y-värde. Där är \(1{,}5^x\) precis 6.')),
    ], r'Rita \(y=1{,}5^x\) och \(y=6\) och läs av skärningens x-koordinat, \(x\approx4{,}42\).')


def u_6_74(g):
    har(g, 'Grafen visar \\(f(x)=-2x+6\\). Lös grafiskt \\(f(x)=0\\).')
    return enkel([
        li(r'\(f(x)=0\) där grafen skär x-axeln', p(r'Grafen skär x-axeln där \(x=3\).')),
        li('Kontroll med formeln', mt(r'f(3)=-2\cdot3+6=0')),
    ], r'\(x=3\)')


def u_6_75(g):
    har(g, 'Felix tycker att funktionen ser konstant ut.')
    return enkel([
        li('Hur mycket ändras värdet i fönstret?', mt(r'f(0)=1000'), mt(r'f(10)=1000+20=1020')),
        li('Jämför med fönstrets höjd',
           p('Värdet ändras 20 enheter, men y-axeln är 2 000 enheter hög. Ändringen blir bara 1 % av höjden, så '
             'linjen ser vågrät ut.')),
        li('Välj ett y-fönster nära värdena', p(r'Till exempel \(995\le y\le1025\). Då syns lutningen tydligt.')),
    ], r'Ändringen är liten jämfört med fönstrets höjd. Ett bättre fönster är till exempel \(995\le y\le1025\).')


def u_6_76(g):
    har(g, 'Vilken grafisk metod löser \\(3x+2=20\\)?')
    return enkel([
        li('Vänsterled och högerled som var sin graf', mt(r'y=3x+2'), mt(r'y=20')),
        li('Läs av skärningens x-koordinat',
           p(r'Graferna skär varandra där \(x=6\), eftersom \(3\cdot6+2=20\).')),
    ], r'Rita \(y=3x+2\) och \(y=20\) och läs av skärningens x-koordinat.')


def u_6_77(g):
    har(g, 'För vilka \\(x\\) har respektive modell störst värde?')
    return enkel([
        li('Skärningar två och två (digitalt)',
           p(r'A och C: \(x\approx4{,}29\). B och C: \(x\approx6{,}09\). A och B: \(x=0\) och \(x\approx8{,}89\).')),
        li(r'Från \(x=0\) till \(4{,}29\)', p(r'\(C(0)=130\) är störst från början, och C ligger högst tills A går förbi.')),
        li(r'Från \(4{,}29\) till \(8{,}89\)',
           p(r'A ligger över C. B går förbi C vid \(x\approx6{,}09\) men ligger fortfarande under A.')),
        li(r'Efter \(8{,}89\)', p('B växer exponentiellt och går förbi A.')),
    ], r'C för \(0\le x\lt4{,}29\), A för \(4{,}29\lt x\lt8{,}89\) och B för \(x\gt8{,}89\).')


def u_6_78(g):
    har(g, 'Läs av skärningspunkten.')
    return ers(g, _=[rub(GRAF, r'Graferna möts där \(x=2\) och \(y=5\)')])


def u_6_79(g):
    har(g, 'Vilket alternativ beskriver deras skärning och ordning bäst?')
    return enkel([
        li('Skärningen (digitalt)', p(r'\(L(x)=E(x)\) vid ungefär \(x=11{,}77\).')),
        li(r'Jämför vid \(x=0\)', mt(r'L(0)=100'), mt(r'E(0)=80'), p('L är störst före skärningen.')),
        li('Efter skärningen', p('Den exponentiella modellen växer allt snabbare och går förbi L.')),
    ], r'De är lika vid ungefär \(x=11{,}77\); \(L\) är störst före och \(E\) efter.')


def u_6_80(g):
    har(g, 'Läs av startvärdet och avgör om funktionen ökar eller minskar.')
    return enkel([
        li(r'Startvärdet är y-värdet där \(x=0\)', p('Grafen skär y-axeln vid 50.')),
        li('Följ grafen åt höger', p('Grafen stiger, så funktionen ökar.')),
    ], 'Startvärde 50 och funktionen ökar.')


def u_6_81(g):
    har(g, 'Hon drar slutsatsen att modellerna bara är lika en gång.')
    t = byt_t(g['t'], 'Hon drar slutsatsen', 'Ella drar slutsatsen')
    t = byt_t(t, 'vad hon har missat', 'vad Ella har missat')
    return enkel([
        li(r'Fönstret \(0\le x\le20\)', p(r'Där syns bara skärningen vid \(x\approx11{,}22\).')),
        li(r'Fönstret \(0\le x\le40\)',
           p(r'Där syns en andra skärning vid \(x\approx29{,}43\). Den exponentiella modellen växer till slut snabbare '
             r'och går förbi igen.')),
        li('Det Ella har missat', p('Ett för litet fönster kan dölja lösningar.')),
    ], r'Modellerna är lika vid \(x\approx11{,}22\) och \(x\approx29{,}43\). Fönstret var för litet för att visa den '
       r'andra skärningen.', t=t)


def u_6_82(g):
    har(g, 'Läs av ungefär var graferna \\(y=10-2x\\) och \\(y=x+1\\) skär varandra.')
    return enkel([
        li('Läs av där linjerna möts', p(r'Linjerna möts ungefär i \((3,\ 4)\).')),
        li('Kontroll i båda formlerna', mt(r'10-2\cdot3=4'), mt(r'3+1=4')),
    ], r'\((3,\ 4)\)')


def u_2_550(g):
    har(g, 'b) Hur många minuter efter starten finns 180 liter i tanken?')
    return sla_ihop(
        ers(g, a=[rub('Jämför volymen med tiden', r'Kvoten \(\frac{1{,}5}{10}\) är densamma i varje kolumn')]),
        lt_delar(g, a='Räkna ut volym/tid i några kolumner. Hur mycket vatten finns vid tiden 0?',
                 b='Hur många liter per sekund ger kranen? Hur många sekunder tar 180 liter?'))


def u_2_551(g):
    har(g, 'b) Hur många minuter efter starten finns 72 liter i tanken?')
    return sla_ihop(
        ers(g, a=[rub('Jämför volymen med tiden', r'Kvoten \(\frac{1{,}2}{10}\) är densamma i varje kolumn')]),
        lt_delar(g, a='Jämför kvoten volym/tid i kolumnerna. Börjar tanken tom?',
                 b='Räkna ut flödet i liter per sekund. Hur många sekunder tar 72 liter?'))


def u_2_552(g):
    har(g, 'b) Hur många minuter efter starten finns 60 liter i tanken?')
    return delf(g, (
        [li('Volymen vid tiden 0', p('Vid starten finns redan 6 liter i tanken.')),
         li('Ett proportionellt samband går genom origo',
            p('Volymen kan inte skrivas som ett tal gånger tiden, eftersom den inte är 0 när tiden är 0.'))],
        'Nej. Det finns redan 6 liter vid tiden 0.'
    ), (
        [li('Flödet i liter per sekund', mt(r'\frac{10-6}{20}=0{,}2\ \text{liter/s}')),
         li('Vatten som ska tillkomma', mt(r'60-6=54\ \text{liter}')),
         li('Tiden i sekunder och minuter', mt(r'\frac{54}{0{,}2}=270\ \text{s}'), mt(r'\frac{270}{60}=4{,}5\ \text{min}'))],
        r'\(4{,}5\) minuter',
        'Tanken har redan 6 liter. Hur mycket vatten ska tillkomma, och hur snabbt kommer det?'
    ))


def svar_kolon(g):
    return ers(g, _=[('<strong>Svar</strong> ', '<strong>Svar:</strong> ')])


def u_2_646(g):
    har(g, 'Hur stor är den fasta avgiften?')
    return svar_kolon(g)


def u_2_647(g):
    har(g, 'Vilken modell passar alla tre?')
    return svar_kolon(g)


def u_2_648(g):
    har(g, 'En elev använder modellen')
    d = svar_kolon(g)
    t = byt_t(g['t'], 'En elev använder modellen', 'Moa använder modellen')
    d['t'] = byt_t(t, 'med elevens modell', 'med Moas modell')
    return d


def u_2_649(g):
    har(g, 'En anteckning i tabellen har skrivits av fel.')
    return svar_kolon(g)


def u_2_650(g):
    har(g, 'Hur många turer behövs minst?')
    return svar_kolon(g)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
