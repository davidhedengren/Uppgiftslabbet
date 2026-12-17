r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `kalkylprogram` (Kalkylprogram och privatekonomi, 41 uppgifter).

Brister:
- Facit var en eller två rader utan rubrik. 6.45 och 6.123 hade mallfacit och mallledtrådar (”Metod: Identifiera först
  vilka celler …”, ”Dela först upp kostnaden i sina delar …”). Nu har varje steg en rubrik med regeln eller formeln:
  ”Procentuell förändring: (nytt − gammalt)/gammalt”, ”När formeln kopieras nedåt ökar radnumren lika mycket”,
  ”Dollartecken låser en referens” osv.
- Delkorten i flerdelsuppgifterna delade huvudledtråden. Nu har varje delkort en egen ledtråd som pekar mot just den
  delen.
- Kloner och nästan-kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 6.04, 6.127 | andel som återstår av budgeten (6.123 c, 6.125) | hyreshöjning (42 %), mat och resor (25 %) |
  | 6.129 | 6.01 (240 → 264, 10 %) | elräkning 1 250 → 1 400 kr (12 %) |
  | 6.131 | 6.47 (25 % rabatt) | cykel för 4 800 kr på rea, 15 % (4 080 kr) |
  | 6.20 | 6.132 (spara en procent av lönen) | 20 % av studiebidraget (250 kr) |
  | 6.125 | abstrakt | Noahs resekassa |

- 6.123: figuren visade ”övrigt: 9 600 kr”, alltså svaret på a). Etiketten är nu ”kvar”.
- 6.50 a: alternativen A–D stod i texten och svaret var bokstaven B. Delkortet är nu ett flervalskort och pappersfrågan
  en öppen fråga.
- 6.128: den onödiga variabeln \(p\) i texten är borttagen, svaret lagras oavrundat och avrundningskravet i
  KG är borttaget.
- Svar i kronor och procent har svarEnhet (6.04, 6.20, 6.37, 6.125, 6.127–6.129, 6.131, 6.132).
- Låsta värden behålls: 6.450–6.458 (omgång F, 6.457 utan rått dollartecken) och 6.419 (verktyg).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-kalkylprogram-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'kalkylprogram'

KOP = 'När formeln kopieras nedåt ökar radnumren lika mycket'
FORAND = r'Procentuell förändring: \(\dfrac{\text{nytt}-\text{gammalt}}{\text{gammalt}}\)'
ANDEL = r'Andel: \(\dfrac{\text{delen}}{\text{det hela}}\)'
FF = 'Nytt värde = förändringsfaktor · gammalt värde'
DEL = 'Del = andel · det hela'


def k(f):
    return f'<code>{f}</code>'


def ratt(g):
    r = [a['txt'] for a in g['alternativ'] if a['ratt']]
    assert len(r) == 1, g['id']
    return r[0]


# --- Formler i kalkylprogram --------------------------------------------------------------------------------------

def u_6_01(g):
    har(g, 'Föreningen vill beräkna den procentuella förändringen från 2025 till 2026.')
    steg = [li(FORAND, mt(r'\frac{264-240}{240}=\frac{24}{240}=0{,}10')),
            li('Samma beräkning med cellreferenser', p('Det gamla antalet står i B2 och det nya i B3.'), p(k('=(B3-B2)/B2')),
               p('Utan parentes räknar programmet =B3-B2/B2, alltså B3 − 1.')),
            li('Decimaltal till procent', mt(r'0{,}10=10\,\%'), p('Talet är positivt, så antalet medlemmar har ökat.'))]
    return enkel(steg, f'Formel i C3: {k("=(B3-B2)/B2")}. Förändringen är en ökning med 10 %.')


def u_6_08(g):
    har(g, 'Taxi A tar 55 kr i startavgift och 17 kr/km.')
    a = [li('Pris = startavgift + kilometerpris · sträcka', p('Sträckan står i kolumn A.')),
         li('Formler för rad 2', p('B2: ' + k('=55+17*A2')), p('C2: ' + k('=95+13*A2')),
            p('När formlerna kopieras ned blir A2 till A3, A4 och A5.'))]
    b = [li('Räkna ut priserna för 5 och 10 km', al(r'\text{A}(5)=55+17\cdot5=140', r'\text{B}(5)=95+13\cdot5=160',
                                                    r'\text{A}(10)=55+17\cdot10=225', r'\text{B}(10)=95+13\cdot10=225')),
         li('Samma pris vid 10 km', p('Båda bolagen tar 225 kr.'))]
    c = [li('Taxi B har lägre kilometerpris', p('Efter 10 km ökar priset med 13 kr per km för B men med 17 kr per km för '
                                                'A.')),
         li('Kontroll vid 15 km', al(r'\text{A}(15)=55+17\cdot15=310', r'\text{B}(15)=95+13\cdot15=290'))]
    return flerdel([('', a, f'B2: {k("=55+17*A2")}, C2: {k("=95+13*A2")}', 'Vad betalar man vid 0 km, och vad kostar '
                                                                            'varje kilometer?', ''),
                    ('', b, '10 km', 'Räkna ut båda priserna för 5 km och för 10 km.', ''),
                    ('', c, 'Taxi B', 'Vilket bolag tar minst betalt för varje extra kilometer?', '')], g=g)


def u_6_09(g):
    har(g, 'I ett kalkylblad står lånebeloppet 24')
    a = [li('Månadsbetalning = ränta + amortering', p('Räntan räknas på skulden i B2.')),
         li('Räntan första månaden', mt(r'24\,000\cdot0{,}025=600\text{ kr}')),
         li('Lägg till amorteringen', mt(r'600+1\,200=1\,800\text{ kr}'))]
    b = [li('Skulden minskar med amorteringen', p('Nästa månads lånebelopp är skulden i B2 minus amorteringen i D2.'),
            p(k('=B2-D2')))]
    c = [li('Betalning = ränta på den nya skulden + amortering', p('Den nya skulden står i B3, räntan i C3 och '
                                                                    'amorteringen i D3.'), p(k('=B3*C3+D3')))]
    return flerdel([('', a, '1 800 kr', 'Räkna först räntan på 24 000 kr. Vad ska läggas till?', ''),
                    ('', b, k('=B2-D2'), 'Vilken del av betalningen minskar skulden?', ''),
                    ('', c, k('=B3*C3+D3'), 'Räntan räknas på skulden som står på samma rad. Vilka celler på rad 3 '
                                            'behövs?', '')], g=g)


def u_6_30(g):
    har(g, 'I ett kalkylblad står startkapitalet 20')
    a = [li(FF, p('Kapitalet ökar med 3 % per år, så förändringsfaktorn är 1 + räntesatsen.')),
         li('Formeln i B3', p('Föregående kapital står i B2 och räntesatsen i C2.'), p(k('=B2*(1+C2)')),
            p('Kopierad till B4 blir den =B3*(1+C3), och C3 innehåller också 0,03.'))]
    b = [li(r'Fem år med förändringsfaktorn 1,03: \(20\,000\cdot1{,}03^5\)', mt(r'20\,000\cdot1{,}03^5\approx23\,185{,}48')),
         li('Samma sak i kalkylbladet', p('Kopiera formeln ned till år 5 och läs av kapitalet där.'))]
    c = [li('Kopiera formeln tills kapitalet passerar 25 000 kr', al(r'20\,000\cdot1{,}03^7\approx24\,597',
                                                                     r'20\,000\cdot1{,}03^8\approx25\,335')),
         li('Första året över 25 000 kr', p('Efter 7 år räcker det inte, efter 8 år gör det det.'))]
    return flerdel([('', a, k('=B2*(1+C2)'), 'Med vilket tal multipliceras kapitalet varje år när räntan är 3 %?', ''),
                    ('', b, '23 185,48 kr', 'Hur många gånger ska 20 000 multipliceras med 1,03?', ''),
                    ('', c, '8 år', 'Räkna år för år, eller kopiera formeln längre ned. Vilket är första året över '
                                    '25 000 kr?', '')], g=g)


def u_6_43(g):
    har(g, 'En klass säljer muggar och T-shirts.')
    a = [li('Intäkt = pris · antal', p('Priset för muggarna står i B2 och antalet i C2.'), p(k('=B2*C2')))]
    b = [li(KOP, p(k('=B2*C2') + ' blir ' + k('=B3*C3') + '.')),
         li('Intäkten för T-shirts', mt(r'149\cdot8=1\,192\text{ kr}'))]
    return flerdel([('', a, k('=B2*C2'), 'Intäkt = pris · antal. Vilka två celler på rad 2 innehåller dessa värden?', ''),
                    ('', b, '1 192 kr', 'Vilka celler pekar formeln på när den står på rad 3?', '')], g=g)


def u_6_44(g):
    har(g, 'En klass planerar en skolresa.')
    a = [li('Summa för en rad = antal · pris/st', p('Antalet står i B2 och priset i C2.'), p(k('=B2*C2')))]
    b = [li('SUMMA adderar ett område av celler', p('Radernas summor står i D2, D3 och D4.'), p(k('=SUMMA(D2:D4)')))]
    c = [li('Kostnad för varje rad', al(r'1\cdot6\,800=6\,800', r'28\cdot95=2\,660', r'28\cdot85=2\,380')),
         li('Totalkostnad', mt(r'6\,800+2\,660+2\,380=11\,840\text{ kr}')),
         li('Jämför med 12 000 kr', mt(r'12\,000-11\,840=160\text{ kr}'))]
    return flerdel([('', a, k('=B2*C2'), 'Hur räknar man ut vad bussen kostar med cellerna på rad 2?', ''),
                    ('', b, k('=SUMMA(D2:D4)'), 'Vilka celler ska läggas ihop?', ''),
                    ('', c, 'Ja. Det blir 160 kr över.', 'Räkna ut kostnaden för varje rad och lägg ihop.', '')], g=g)


def u_6_45(g):
    har(g, 'Kalkylbladet används för att beräkna lön.')
    a = [li('Lön = timmar · timlön', p('Miras timmar står i B2 och hennes timlön i C2.'), p(k('=B2*C2')))]
    b = [li('Miras lön', mt(r'18\cdot145=2\,610\text{ kr}')),
         li('Samma formel för Omar', p('Kopierad till D3 blir den =B3*C3, alltså 23 · 145 = 3 335 kr.'))]
    return flerdel([('', a, k('=B2*C2'), 'Hur räknar man ut lönen när man vet antalet timmar och timlönen?', ''),
                    ('', b, '2 610 kr', 'Vilka tal står på Miras rad?', '')], g=g)


def u_6_46(g):
    har(g, 'En dator kostar 15')
    a = [li('Värdet nästa år = värdet året före · förändringsfaktorn', p('Föregående värde står i B2 och faktorn för '
                                                                          'rad 3 i C3.'), p(k('=B2*C3'))),
         li(KOP, p('I B4 blir formeln =B3*C4, och så vidare.'))]
    b = [li(r'Tre år med förändringsfaktorn 0,82: \(15\,000\cdot0{,}82^3\)', mt(r'15\,000\cdot0{,}82^3=8\,270{,}52'))]
    c = [li('En relativ referens flyttas när formeln kopieras', p('=B2*C2 i B3 blir =B3*C3 i B4. Om C3 är tom räknar '
                                                                  'programmet med 0.')),
         li('Lås cellen med dollartecken', p(k('=B2*&#36;C&#36;2') + ' pekar alltid på C2, hur långt formeln än '
                                                                      'kopieras.'))]
    return flerdel([('', a, k('=B2*C3'), 'Vilket värde ska multipliceras, och med vilken cell på samma rad?', ''),
                    ('', b, '8 270,52 kr', 'Värdet minskar med 18 % tre gånger. Vilken förändringsfaktor används varje '
                                           'år?', ''),
                    ('', c, 'Referensen flyttas till C3, C4 … när formeln kopieras. Om faktorn bara står i C2 måste den '
                            'låsas: =B2*&#36;C&#36;2.', 'Vad händer med referensen C2 när formeln kopieras en rad ned?',
                     '')], g=g)


def u_6_47(g):
    har(g, 'I kolumn C är rabatten inskriven som procent.')
    a = [li('Pris efter rabatt = ordinarie pris · (1 − rabatten)', p('Med rabatten 25 % betalar man 75 % av priset. '
                                                                     'Cellen C2 innehåller 25 %, alltså 0,25.'),
            p(k('=B2*(1-C2)')))]
    b = [li('Hörlurarna: 800 kr och 25 % rabatt', al(r'800\cdot(1-0{,}25)', r'=800\cdot0{,}75', r'=600\text{ kr}'))]
    return flerdel([('', a, k('=B2*(1-C2)'), 'Hur stor andel av priset betalar man när rabatten är 25 %?', ''),
                    ('', b, '600 kr', 'Vilken andel av 800 kr återstår efter rabatten?', '')], g=g,
                   ledtrad='Hur stor andel av priset betalar man när rabatten är 25 %? Hur skrivs den andelen med cellen '
                           'C2?')


def u_6_48(g):
    har(g, 'Lea har 5')
    a = [li('Insättning först: saldo före ränta', p('B3: ' + k('=D2+600'))),
         li('Ränta på hela saldot', p('C3: ' + k('=B3*0,004'))),
         li('Saldo efter ränta', p('D3: ' + k('=B3+C3')), p('Kopiera de tre formlerna ned till rad 5.'))]
    b = [li('Månad för månad: (saldo + 600) · 1,004', al(r'(5\,000+600)\cdot1{,}004=5\,622{,}40',
                                                         r'(5\,622{,}40+600)\cdot1{,}004\approx6\,247{,}29',
                                                         r'(6\,247{,}29+600)\cdot1{,}004\approx6\,874{,}68'))]
    c = [li('Elevens modell ger ränta bara på startkapitalet', mt(r'5\,000\cdot1{,}004^3+3\cdot600\approx6\,860{,}24')),
         li('Insättningarna ska också få ränta', p('Den första insättningen får ränta i tre månader, den andra i två och '
                                                   'den tredje i en. Därför blir det riktiga saldot högre.'))]
    return dict(s=delad([facit(a, f'B3: {k("=D2+600")}, C3: {k("=B3*0,004")}, D3: {k("=B3+C3")}'),
                         facit(b, 'Cirka 6 874,68 kr'),
                         facit(c, 'Modellen ger ingen ränta på de tre insättningarna.')]))


def u_6_49(g):
    har(g, 'Vilken formel beräknar totalsumman i D2?')
    steg = [li('Totalt = pris · antal', p('Priset står i B2 och antalet i C2.')),
            li('Formeln i D2', p(k('=B2*C2')), p('Med värdena i bladet: 45 · 6 = 270 kr.'))]
    return enkel(steg, '=B2*C2')


ABCD = ('<p>A. Den absoluta prisökningen<br>B. Den relativa förändringen från rad 4 till rad 5<br>C. Medelvärdet av de '
        'två priserna<br>D. Det nya priset efter en fast rabatt</p>')
RELATIV = 'Den relativa förändringen från rad 4 till rad 5'


def u_6_50(g):
    har(g, 'I cell C5 skrivs formeln')
    a = [li(FORAND, p('Täljaren B5 − B4 är ökningen och nämnaren B4 är det gamla priset.')),
         li('Resultatet är en relativ förändring', p('Formeln ger förändringen från rad 4 till rad 5 som decimaltal.'))]
    b = [li(FORAND, mt(r'\frac{27-24}{24}=\frac{3}{24}=0{,}125')),
         li('Decimaltal till procent', mt(r'0{,}125=12{,}5\,\%'))]
    alternativ = [{'txt': RELATIV, 'ratt': True},
                  {'txt': 'Den absoluta prisökningen', 'ratt': False,
                   'kommentar': 'Den absoluta ökningen är bara B5 − B4. Formeln dividerar dessutom med B4.'},
                  {'txt': 'Medelvärdet av de två priserna', 'ratt': False,
                   'kommentar': 'Medelvärdet vore (B4 + B5)/2. Här subtraheras priserna i stället.'},
                  {'txt': 'Det nya priset efter en fast rabatt', 'ratt': False,
                   'kommentar': 'Formeln ger ett decimaltal som jämför två priser, inte ett pris i kronor.'}]
    d = flerdel([('', a, RELATIV, 'Titta på nämnaren: vilket värde jämförs ökningen med?', '', {'alternativ': alternativ}),
                 ('', b, '12,5 %', 'Sätt in B4 = 24 och B5 = 27 i formeln.', '')], g=g, byt=[(ABCD, '')])
    d.update(rättSvar=[RELATIV, 12.5], svarFormat=[None, 'numeriskt'], svarEnhet=[None, '%'],
             svarEtiketter=['a) vad formeln beräknar', 'b) procent'])
    return d


def u_6_51(g):
    har(g, 'Temperaturen mäts två gånger per dag.')
    a = [li('MEDEL beräknar medelvärdet av ett område', p('Måndagens temperaturer står i B2 och C2, alltså området '
                                                          'B2:C2.'), p(k('=MEDEL(B2:C2)')))]
    b = [li('Medelvärde = summan / antalet', mt(r'\frac{8+14}{2}=\frac{22}{2}=11'))]
    return flerdel([('', a, k('=MEDEL(B2:C2)'), 'Vilka två celler innehåller måndagens temperaturer?', ''),
                    ('', b, '11 °C', 'Lägg ihop de två temperaturerna och dela med antalet mätningar.', '')], g=g)


def u_6_52(g):
    har(g, 'Abonnemang A kostar 119 kr per månad plus 8 kr per GB.')
    a = [li('Kostnad = månadsavgift + pris per GB · antal GB', p('Antalet GB står i kolumn A.')),
         li('Formler för rad 2', p('B2: ' + k('=119+8*A2')), p('C2: ' + k('=199+3*A2')))]
    b = [li('Sätt kostnaderna lika', mt(r'119+8x=199+3x')),
         li('Samla x på ena sidan', al(r'8x-3x=199-119', r'5x=80', r'x=16'))]
    c = [li('B är billigare efter brytpunkten', p('B har lägre pris per GB, så B blir billigare när antalet GB är större '
                                                  'än 16.')),
         li('Första hela antalet efter 16', al(r'\text{A}(17)=119+8\cdot17=255', r'\text{B}(17)=199+3\cdot17=250')),
         li('Kontroll i kalkylbladet', p('Skriv 16 och 17 i kolumn A och jämför kolumnerna B och C. Vid 16 GB kostar '
                                         'båda 247 kr, vid 17 GB är B billigast.'))]
    return flerdel([('', a, f'B2: {k("=119+8*A2")}, C2: {k("=199+3*A2")}', 'Vad kostar abonnemanget vid 0 GB, och vad '
                                                                           'kostar varje GB?', ''),
                    ('', b, '16 GB', 'Kalla antalet GB för x och sätt de två kostnaderna lika.', ''),
                    ('', c, '17 GB', 'Vid hur många GB kostar de lika mycket? Vilket abonnemang har lägst pris per GB?',
                     '')], g=g)


def u_6_138(g):
    har(g, 'Ett kalkylblad har lånebelopp i B2, räntesats i C2 och amortering i D2.')
    steg = [li('Betalning = ränta + amortering', p('Räntan är lånebeloppet gånger räntesatsen, B2*C2. Amorteringen står '
                                                   'i D2.')),
            li('Formeln i E2', p(k('=B2*C2+D2')), p('Med värdena i bladet: 20 000 · 0,03 + 1 000 = 1 600 kr.'))]
    return enkel(steg, k('=B2*C2+D2'))


def u_6_142(g):
    har(g, 'I ett kalkylblad står ett lånebelopp i B2 och amorteringen i D2.')
    steg = [li('Skulden minskar med amorteringen', p('Lånebeloppet står i B2 och amorteringen i D2.')),
            li('Formeln i B3', p(k('=B2-D2')), p('Med värdena i bladet: 20 000 − 1 000 = 19 000 kr.'))]
    return enkel(steg, k('=B2-D2'))


def u_6_450(g):
    har(g, 'Vilken formel med funktionen SUMMA ska stå i B6')
    steg = [li('SUMMA(första:sista) adderar ett område', p('Kostnaderna står i B2 till B5.')),
            li('Formeln i B6', p(k('=SUMMA(B2:B5)')), p('Den visar 1 240 + 980 + 1 115 + 1 302 = 4 637 kr.'))]
    return enkel(steg, '=SUMMA(B2:B5)', 'Vilken är den första och den sista cellen med en kostnad?')


def u_6_451(g):
    har(g, 'I C2 står formeln')
    steg = [li('* betyder multiplikation', p('C2 räknar A2 · B2.')),
            li('Sätt in värdena', mt(r'12\cdot35=420'))]
    return enkel(steg, '420', 'Vilka tal står i A2 och B2, och vad betyder *?')


def u_6_452(g):
    har(g, 'Ordinarie pris står i B2 och rabatten i kronor i C2.')
    steg = [li('Nytt pris = ordinarie pris − rabatt', p('Priset står i B2 och rabatten i kronor i C2.')),
            li('Formeln i D2', p(k('=B2-C2')), p('Jackan kostar då 899 − 150 = 749 kr.'))]
    return enkel(steg, '=B2-C2', 'Rabatten är i kronor. Ska den dras bort eller multipliceras?')


def u_6_453(g):
    har(g, 'Kalkylbladet visar antalet besökare på en hemsida.')
    steg = [li(KOP, p('C3 innehåller =B3-B2. På rad 5 blir formeln =B5-B4.')),
            li('Sätt in värdena', mt(r'298-231=67'))]
    return enkel(steg, '67', 'Formeln i C3 jämför rad 3 med rad 2. Vilka rader jämför den på rad 5?')


def u_6_454(g):
    har(g, 'Kalkylbladet visar fem provresultat.')
    steg = [li('Området B2:B6 har fem celler', p('Poängen är 18, 23, 15, 27 och 22.')),
            li('MEDEL = summan / antalet', al(r'\frac{18+23+15+27+22}{5}', r'=\frac{105}{5}=21'))]
    return enkel(steg, '21', 'Hur många celler ingår i B2:B6?')


def u_6_455(g):
    har(g, 'Kalkylbladet visar temperaturen kl. 12 under fem dagar.')
    steg = [li('MAX ger största och MIN minsta värdet', p('Den högsta temperaturen är 7 °C och den lägsta −4 °C.')),
            li('Skillnaden mellan största och minsta värdet', mt(r'7-(-4)=7+4=11'))]
    return enkel(steg, '11', 'Leta upp högsta och lägsta temperaturen. Tänk på minustecknet.')


def u_6_456(g):
    har(g, 'Formeln kopieras till C3.')
    steg = [li(KOP, p('A2 blir A3 och B2 blir B3. Kolumnerna ändras inte, eftersom formeln kopieras rakt nedåt.'))]
    return enkel(steg, '=A3*B3')


def u_6_457(g):
    har(g, 'I E1 står momssatsen 0,25.')
    steg = [li(KOP, p('B2 blir B3.')),
            li('Dollartecken låser en referens', p('&#36;E&#36;1 pekar alltid på E1, där momssatsen står. Den ändras inte '
                                                   'när formeln kopieras.'))]
    return enkel(steg, '=B3*(1+&#36;E&#36;1)', 'Vilken referens har dollartecken, och vad gör dollartecknen?')


def u_6_458(g):
    har(g, 'Ett sparande räknas i ett kalkylblad.')
    steg = [li('Varje rad multiplicerar raden ovanför med 1,05', p('Från B2 till B6 är det fyra steg.')),
            li(r'Fyra ökningar med 5 %: \(1\,000\cdot1{,}05^4\)', mt(r'1\,000\cdot1{,}05^4\approx1\,215{,}51'))]
    return enkel(steg, '1 215,51', 'Hur många gånger multipliceras 1 000 med 1,05 från B2 till B6?')


def u_6_459(g):
    har(g, 'I B2 står ett provresultat.')
    steg = [li('OM(villkor; om sant; om falskt)', p('Villkoret är B2 ≥ 50.')),
            li('Pröva villkoret med B2 = 47', p('47 ≥ 50 är falskt, så C2 visar det sista alternativet.'))]
    return enkel(steg, ratt(g))


# --- Privatekonomi ------------------------------------------------------------------------------------------------

def u_6_04(g):
    har(g, 'Hur stor andel av budgeten återstår efter dessa utgifter?')
    steg = [li(ANDEL, mt(r'\frac{7\,770}{18\,500}=0{,}42')),
            li('Decimaltal till procent', mt(r'0{,}42=42\,\%'), p('Före höjningen var andelen 7 400/18 500 = 40 %.'))]
    return enkel(steg, '42 %', 'Andelen är den nya hyran delad med hela budgeten.',
                 t='En familj har en månadsbudget på 18 500 kr. Hyran höjs från 7 400 kr till 7 770 kr. Hur stor andel av '
                   'budgeten går till hyran efter höjningen?',
                 rättSvar=42, tolerans=1e-9, svarEnhet='%')


def u_6_19(g):
    har(g, 'Ett lån på 120')
    a = [li('Amorteringarna minskar skulden', mt(r'12\cdot2\,500=30\,000\text{ kr}')),
         li('Skulden efter tolv amorteringar', mt(r'120\,000-30\,000=90\,000\text{ kr}'),
            p('Räntan påverkar inte skulden. Den betalas separat.'))]
    b = [li('Årsräntan på hela skulden', mt(r'120\,000\cdot0{,}04=4\,800\text{ kr}')),
         li('En månad är en tolftedel av året', mt(r'\frac{4\,800}{12}=400\text{ kr}'))]
    c = [li('Första månadens ränta', mt(r'\frac{120\,000\cdot0{,}04}{12}=400\text{ kr}')),
         li('Betalning = amortering + ränta', mt(r'2\,500+400=2\,900\text{ kr}'))]
    return flerdel([('', a, '90 000 kr', 'Hur mycket har låntagaren amorterat efter 12 månader?', ''),
                    ('', b, '400 kr', 'Hur mycket ränta skulle skulden ge på ett helt år? Hur stor del av det blir en '
                                      'månad?', ''),
                    ('', c, '2 900 kr', 'Lägg ihop amorteringen och den första månadens ränta.', '')], g=g)


def u_6_20(g):
    har(g, 'Du får 1')
    steg = [li(DEL, mt(r'0{,}20\cdot1\,250=250\text{ kr}')),
            li('Kontroll', p('20 % är en femtedel, och 1 250/5 = 250.'))]
    return enkel(steg, '250 kr', 'Skriv 20 % som ett decimaltal.',
                 t='Studiebidraget är 1 250 kr i månaden. Elin sparar 20 % av det. Hur mycket sparar hon varje månad?',
                 rättSvar=250, tolerans=1e-9, svarEnhet='kr')


def u_6_37(g):
    har(g, 'En hushållsutgift är 4')
    steg = [li('Kostnad = pris · användning, så förändringsfaktorerna multipliceras', al(r'\text{pris: }1{,}06',
                                                                                         r'\text{användning: }0{,}92')),
            li('Total förändringsfaktor', mt(r'1{,}06\cdot0{,}92=0{,}9752')),
            li('Från förändringsfaktor till procent', mt(r'1-0{,}9752=0{,}0248=2{,}48\,\%'),
               p('Kontroll: 4 200 · 0,9752 ≈ 4 096 kr, alltså lägre än förut.'))]
    return enkel(steg, 'Kostnaden minskar med 2,48 %.', rättSvar=2.48, tolerans=1e-9, svarEnhet='%')


def u_6_123(g):
    har(g, 'En månadsbudget är 24')
    a = [li('Dra bort alla utgifter från budgeten', al(r'24\,000-9\,000-3\,600-1\,800', r'=9\,600\text{ kr}'))]
    b = [li(ANDEL, mt(r'\frac{9\,000}{24\,000}=0{,}375=37{,}5\,\%'))]
    c = [li('Det som återstår', al(r'24\,000-9\,000-3\,600-1\,800', r'=9\,600\text{ kr}')),
         li(ANDEL, mt(r'\frac{9\,600}{24\,000}=0{,}40=40\,\%'))]
    gammal = re.search(r'4 = övrigt: 9.600 kr', g['t']).group(0)
    return flerdel([('', a, '9 600 kr', 'Hur mycket kostar boende, mat och resor tillsammans?', ''),
                    ('', b, '37,5 %', 'Dela boendekostnaden med hela budgeten.', ''),
                    ('', c, '40 %', 'Räkna först ut hur mycket som återstår. Dela sedan med hela budgeten.', '')],
                   g=g, byt=[(gammal, '4 = kvar')])


def u_6_124(g):
    har(g, 'Två betalningsplaner gäller i högst 24 månader.')
    a = [li('Kostnad efter m månader', al(r'\text{A}=690m', r'\text{B}=2\,400+540m')),
         li('Brytpunkt: kostnaderna lika', al(r'690m=2\,400+540m', r'150m=2\,400', r'm=16')),
         li('B har lägre månadskostnad', p('Efter 16 månader blir B billigare, alltså från månad 17.'))]
    b = [li('Kostnaderna vid 12 och 24 månader', al(r'\text{A}(12)=690\cdot12=8\,280', r'\text{A}(24)=690\cdot24=16\,560',
                                                    r'\text{B}(12)=2\,400+540\cdot12=8\,880',
                                                    r'\text{B}(24)=2\,400+540\cdot24=15\,360')),
         li('Förväntad kostnad: väg varje kostnad med sin sannolikhet',
            al(r'\text{A}:\;0{,}6\cdot8\,280+0{,}4\cdot16\,560', r'\quad=11\,592', r'\text{B}:\;0{,}6\cdot8\,880+0{,}4\cdot15\,360', r'\quad=11\,472')),
         li('Jämför', p('B har 120 kr lägre förväntad kostnad.'))]
    return flerdel([('', a, 'Från månad 17', 'Skriv kostnaden för varje plan efter m månader och sätt dem lika.', ''),
                    ('', b, 'Plan B', 'Räkna ut vad varje plan kostar efter 12 och efter 24 månader. Väg sedan med '
                                      'sannolikheterna.', '')], g=g)


def u_6_125(g):
    har(g, 'Hur många procent av pengarna har du kvar?')
    steg = [li('Pengar kvar', mt(r'5\,000-1\,350=3\,650\text{ kr}')),
            li(ANDEL, mt(r'\frac{3\,650}{5\,000}=0{,}73=73\,\%'))]
    return enkel(steg, '73 %', 'Räkna först ut hur många kronor som är kvar.',
                 t='Noah har sparat 5 000 kr till en resa. Tågbiljetten kostar 1 350 kr. Hur många procent av pengarna har '
                   'han kvar när biljetten är betald?',
                 rättSvar=73, tolerans=1e-9, svarEnhet='%')


def u_6_126(g):
    har(g, 'Med abonnemang A betalar du 180 kr per månad')
    steg = [li('Kostnad med x användningar', al(r'\text{A}=180+12x', r'\text{B}=360')),
            li('B billigare när A kostar mer än 360 kr', al(r'180+12x\gt360', r'12x\gt180', r'x\gt15')),
            li('Första heltalet över 15', p('Vid 15 användningar kostar båda 360 kr. Vid 16 kostar A 372 kr.'))]
    return enkel(steg, 'Från 16 användningar')


def u_6_127(g):
    har(g, 'Hur stor andel av budgeten återstår?')
    steg = [li('Mat och resor tillsammans', mt(r'3\,600+1\,900=5\,500\text{ kr}')),
            li(ANDEL, mt(r'\frac{5\,500}{22\,000}=0{,}25=25\,\%'))]
    d = enkel(steg, '25 %', 'Lägg ihop mat och resor. Dela sedan med hela budgeten.',
              rättSvar=25, tolerans=1e-9, svarEnhet='%')
    d['t'] = g['t'].replace('Hur stor andel av budgeten återstår?', 'Hur stor andel av budgeten går till mat och resor '
                                                                    'tillsammans?')
    return d


def u_6_128(g):
    har(g, 'Den övriga konsumtionen förändras med \\(p\\) %.')
    steg = [li('Nästa månads nettolön och sparmål', al(r'32\,000\cdot1{,}03=32\,960', r'0{,}15\cdot32\,960=4\,944')),
            li('Nya fasta utgifter', mt(r'18\,400\cdot1{,}04=19\,136')),
            li('Högsta tillåtna övriga konsumtion', mt(r'32\,960-4\,944-19\,136=8\,880')),
            li(FORAND, mt(r'\frac{8\,880-10\,200}{10\,200}\approx-0{,}1294'))]
    d = enkel(steg, 'Den övriga konsumtionen måste minska med minst cirka 12,94 %.',
              rättSvar=(10200 - 8880) / 10200 * 100, tolerans=1e-9, svarEnhet='%', kgInstruktion=None)
    d['t'] = g['t'].replace(' Den övriga konsumtionen förändras med \\(p\\) %.', '')
    return d


def u_6_129(g):
    har(g, 'En utgift ökar från 2')
    steg = [li('Ökningen i kronor', mt(r'1\,400-1\,250=150\text{ kr}')),
            li(FORAND, mt(r'\frac{150}{1\,250}=0{,}12=12\,\%'))]
    return enkel(steg, '12 %', 'Jämför ökningen med det gamla beloppet.',
                 t='Elräkningen ökar från 1 250 kr till 1 400 kr i månaden. Med hur många procent ökar den?',
                 rättSvar=12, tolerans=1e-9, svarEnhet='%')


def u_6_130(g):
    har(g, 'En persons nettolön är 23')
    a = [li('Sparkrav: 20 % av nettolönen', mt(r'0{,}20\cdot23\,500=4\,700')),
         li('Det som blir kvar till övrig konsumtion', mt(r'23\,500-13\,200-4\,700=5\,600\text{ kr}'))]
    b = [li('Nästa månads fasta utgifter och sparkrav', al(r'13\,200\cdot1{,}06=13\,992', r'0{,}25\cdot23\,500=5\,875')),
         li('Högsta övriga konsumtion nästa månad', mt(r'23\,500-13\,992-5\,875=3\,633\text{ kr}')),
         li('Jämför med denna månad', p('Denna månad får övrig konsumtion vara högst 23 500 − 13 200 − 4 700 = 5 600 kr.'),
            mt(r'5\,600-3\,633=1\,967\text{ kr}'))]
    return flerdel([('', a, '5 600 kr', 'Räkna först ut hur mycket som ska sparas.', ''),
                    ('', b, '1 967 kr', 'Gör samma budgetberäkning för nästa månad och jämför med denna månad.', '')],
                   g=g)


def u_6_131(g):
    har(g, 'och priset sänks med 25 %')
    steg = [li(FF, p('Priset sänks med 15 %, så 85 % återstår. Förändringsfaktorn är 0,85.')),
            li('Nytt pris', mt(r'4\,800\cdot0{,}85=4\,080\text{ kr}'))]
    return enkel(steg, '4 080 kr', 'Hur många procent av priset återstår efter sänkningen?',
                 t='En cykel kostar 4 800 kr. I en rea sänks priset med 15 %. Vad blir det nya priset?',
                 rättSvar=4080, tolerans=1e-9, svarEnhet='kr')


def u_6_132(g):
    har(g, 'sparar 12 %. Hur mycket sparar du?')
    steg = [li(DEL, mt(r'0{,}12\cdot18\,500=2\,220\text{ kr}')),
            li('Överslag', p('10 % är 1 850 kr och 2 % är 370 kr, tillsammans 2 220 kr.'))]
    return enkel(steg, '2 220 kr', rättSvar=2220, tolerans=1e-9, svarEnhet='kr')


def u_6_419(g):
    har(g, 'Ett sparkonto ger 5 % ränta per år')
    a = [li('Formeln lägger på 5 % och drar sedan bort 500 kr', p('A11 ligger tio rader under A1, alltså tio år senare. '
                                                                  'Kalkylbladet visar 13 257,79.')),
         li('Kontroll: räntan på 10 000 kr täcker precis uttaget', p('Det som ligger över 10 000 kr växer därför med 5 % '
                                                                     'per år.'),
            al(r'12\,000-10\,000=2\,000', r'10\,000+2\,000\cdot1{,}05^{10}\approx13\,258'))]
    b = [li('Värdet ändras inte när räntan precis täcker uttaget', mt(r'0{,}05x=500')),
         li('Lös ekvationen', mt(r'x=\frac{500}{0{,}05}=10\,000')),
         li('Kontroll', mt(r'10\,000\cdot1{,}05-500=10\,000'))]
    return dict(s=delad([facit(a, 'Cirka 13 258 kr'), facit(b, '10 000 kr')]))


def _procent(v):
    """Hårt mellanslag före % i löptext, så att ”60 %” inte bryts på mobilen. Formler rörs inte."""
    if isinstance(v, str):
        return ''.join(d if d.startswith(('\\(', '\\[')) else re.sub(r'(?<=\d) %', '\u00a0%', d)
                       for d in re.split(r'(\\\(.*?\\\)|\\\[.*?\\\])', v))
    if isinstance(v, list):
        return [_procent(x) for x in v]
    if isinstance(v, dict):
        return {k: _procent(x) if k in ('t', 's', 'ledtrad', 'txt', 'kommentar', 'delar') else x for k, x in v.items()}
    return v


def _med_procent(fn):
    return lambda g: _procent(fn(g))


ANDRINGAR = {k: _med_procent(v) for k, v in andringar(globals()).items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
