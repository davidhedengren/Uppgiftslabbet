r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `programmering` (Programmering som matematiskt verktyg, 34
uppgifter).

Brister:
- Tolv facit hade samma mallrubrik, ”Följ programmet rad för rad och håll reda på variablernas värden”, och 6.422–6.427
  hade facit utan steg. Nu beskriver varje rubrik vad som händer i just det programmet: ”range(1, 6) ger talen 1–5”,
  ”Pröva villkoren uppifrån”, ”Varje år: först räntan, sedan uttaget” osv.
- 6.435: formeln i facit saknade sitt avslutande \], så steget visades som rå LaTeX.
- Kloner och nästan-kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 6.33 | 6.420 (1 000 kr · 1,07 tills 2 000 kr, svar 11) | läkemedel 500 mg · 0,8 så länge mängden är över 100 mg (8) |
  | 6.403 | 6.421 (1 + 2 + … + 5 = 15) | Majas sparande 10 + 20 + … + 50 (150) |
  | 6.418 | 6.433 (x = 2x ± 1 från 5 tre gånger) | x = x/2 + 10 från 80 (27,5) |
  | 6.423 | 6.440 (räkna tal delbara med 3 eller 4) | summan av de jämna talen 1–10 (30) |
  | 6.427 | 6.441 (insättning och 5 % ränta i tre år) | konto med 4 % ränta och uttag 300 kr per år (1313) |

- Sammanhang: 6.13 (sparkapital), 6.401 (pris som höjs), 6.402 (planta som växer).
- 6.14 c: svaret lagras oavrundat och ”Avrunda till två decimaler.” är borttaget ur KG. Delkorten har egna ledtrådar.
- Låsta värden behålls: 6.430–6.441 (tools/ma1-omgang-d-2026-10-24.test.js) och alternativen i 6.405
  (tools/saknat-underlag-2026-11-06.test.js). 6.34, 6.405, 6.406 och 6.439 hade redan bra facit och är orörda.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-programmering-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor, nara  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'programmering'
IN = '&nbsp;' * 4


def k(f):
    return f'<code>{f}</code>'


def kod(*rader):
    return '<p>' + '<br>'.join(k(r) for r in rader) + '</p>'


def ratt(g):
    r = [a['txt'] for a in g['alternativ'] if a['ratt']]
    assert len(r) == 1, g['id']
    return r[0]


def val(g, steg, ledtrad=None, **o):
    return enkel(steg, ratt(g), ledtrad, **o)


# --- Förändringsfaktorer i program --------------------------------------------------------------------------------

def u_6_13(g):
    har(g, 'Ett program upprepar instruktionen')
    steg = [li('Förändringsfaktor = 1 + förändringen i decimalform', mt(r'1{,}05=1+0{,}05'),
               p('Det nya värdet är 105 % av det gamla.')),
            li('Decimaltal till procent', mt(r'0{,}05=5\,\%'))]
    return enkel(steg, 'Värdet ökar med 5 % varje år.', 'Tolka 1,05 som 100 % plus något.',
                 t=f'Ett program räknar ut hur ett sparkapital växer. Det upprepar instruktionen '
                   f'{k("värde = värde * 1.05")} en gång per år. Med hur många procent ändras värdet varje år?')


def u_6_14(g):
    har(g, 'Ett program ska beräkna ett kapital som börjar på 1 000 kr')
    a = [li('En ökning med 7 % ger förändringsfaktorn 1,07', mt(r'1+0{,}07=1{,}07')),
         li('Samma multiplikation görs varje varv', p('Programmet multiplicerar det senaste värdet med 1,07: '
                                                      + k('värde = värde * 1.07') + '.'))]
    b = [li('Fyra varv ger fyra multiplikationer med 1,07', mt(r'1\,000\cdot1{,}07\cdot1{,}07\cdot1{,}07\cdot1{,}07')),
         li('Upprepad multiplikation skrivs som en potens', mt(r'1\,000\cdot1{,}07^4'))]
    c = [li('Beräkna potensen och multiplicera', mt(r'1\,000\cdot1{,}07^4\approx1\,310{,}80'))]
    d = flerdel([('', a, k('värde = värde * 1.07'),
                  'Vilken förändringsfaktor hör till en ökning med 7 %? Programmet ska använda det senaste värdet '
                  'varje år.', ''),
                 ('', b, r'\(1\,000\cdot1{,}07^4\)',
                  'Hur många gånger multipliceras startvärdet med 1,07? Skriv det som en potens.', ''),
                 ('', c, 'Kapitalet är cirka 1 310,80 kr.',
                  'Beräkna 1,07 upphöjt till 4 och multiplicera med 1 000.', '', {'kgInstruktion': None})],
                g=g, ledtrad=r'En loop med samma procentuella förändring gör samma multiplikation varje varv, till '
                             r'exempel \(\cdot1{,}07\).')
    rs = list(g['rättSvar'])
    rs[2] = 1000 * 1.07 ** 4
    d.update(rättSvar=rs, tolerans=[None, None, 1e-9], kgInstruktion=None)
    return d


def u_6_407(g):
    har(g, 'Ett program uppdaterar ett värde med')
    steg = [li('Faktorn 0,9 betyder att 90 % av värdet finns kvar', mt(r'100\,\%-90\,\%=10\,\%'),
               p('Faktorn är mindre än 1, så värdet minskar.'))]
    return val(g, steg)


def u_6_401(g):
    har(g, 'Följ algoritmen: starta med')
    steg = [li('Varje varv multiplicerar värdet med 1,02', al(r'100\cdot1{,}02=102', r'102\cdot1{,}02=104{,}04',
                                                              r'104{,}04\cdot1{,}02=106{,}1208')),
            li('Tre varv kan skrivas som en potens', mt(r'100\cdot1{,}02^3=106{,}1208'))]
    return enkel(steg, 'Variabeln får värdet 106,1208.', 'Varje varv använder det nya värdet från varvet före.',
                 t=f'Ett program räknar ut hur ett pris på 100 kr ändras när det höjs med 2 % per år. Programmet '
                   f'startar med {k("värde = 100")} och kör {k("värde = värde * 1.02")} tre gånger. Vilket värde har '
                   f'variabeln efter tredje gången?', tolerans=1e-9)


def u_6_33(g):
    har(g, 'Ett program startar med <code>kapital = 1000</code>')
    nara(500 * 0.8 ** 7, 104.86, 0.01)
    nara(500 * 0.8 ** 8, 83.89, 0.01)
    steg = [li('Varje varv minskar mängden med 20 %', mt(r'\text{mängd}=500\cdot0{,}8^{\,\text{timmar}}')),
            li('Pröva värdena runt gränsen 100 mg', al(r'500\cdot0{,}8^7\approx104{,}9\gt100',
                                                       r'500\cdot0{,}8^8\approx83{,}9\le100')),
            li('Loopen slutar när villkoret blir falskt', p('Efter 7 varv är mängden fortfarande större än 100 mg, så '
                                                            'loopen fortsätter. Efter 8 varv är villkoret falskt.'))]
    return enkel(steg, f'{k("timmar")} har värdet 8 när loopen avslutas.',
                 r'Efter \(n\) varv är mängden \(500\cdot0{,}8^n\). Pröva två hela tal i rad kring gränsen 100 mg.',
                 t=f'Ett program beräknar hur mängden av ett läkemedel i kroppen minskar. Programmet startar med '
                   f'{k("mängd = 500")} och {k("timmar = 0")}. Så länge mängden är större än 100 mg multipliceras '
                   f'mängden med 0,8 och {k("timmar")} ökas med 1.</p><p>Vilket värde har {k("timmar")} när loopen '
                   f'avslutas? Motivera med värdena precis före och efter gränsen.', rättSvar=8)


def u_6_420(g):
    har(g, 'Beskriv också vad programmet beräknar.')
    steg = [li('Varje varv är ett år med 7 % ränta', p('Programmet räknar hur många år det tar för 1 000 kr att växa '
                                                       'till minst 2 000 kr, alltså hur lång tid det tar att fördubbla '
                                                       'beloppet.')),
            li('Pröva värdena runt gränsen 2 000 kr', al(r'1\,000\cdot1{,}07^{10}\approx1\,967\lt2\,000',
                                                         r'1\,000\cdot1{,}07^{11}\approx2\,105\ge2\,000')),
            li('Loopen slutar efter 11 varv', p(f'Efter 11 varv är {k("k &lt; 2000")} falskt, och {k("ar")} är 11.'))]
    return enkel(steg, 'Programmet skriver ut 11. Det är antalet år tills 1 000 kr har fördubblats.')


def u_6_435(g):
    har(g, 'Programmet räknar hur många år det tar innan ett pris har passerat 200 kr')
    steg = [li('Följ priset varv för varv', al(r'100\cdot1{,}2=120', r'120\cdot1{,}2=144', r'144\cdot1{,}2=172{,}8',
                                               r'172{,}8\cdot1{,}2=207{,}36')),
            li('Loopen slutar när priset är minst 200 kr', p('Efter tre varv är priset 172,8 kr, så loopen fortsätter. '
                                                             r'Efter fyra varv är det 207,36 kr, och '
                                                             r'\(207{,}36\lt200\) är falskt.'))]
    return enkel(steg, 'Programmet skriver ut 4.')


def u_6_427(g):
    har(g, 'Programmet beskriver ett sparande. Vad skriver programmet ut?')
    s = 2000
    for _ in range(3):
        s = s * 1.04 - 300
    nara(s, 1313.248, 1e-6)
    steg = [li('Varje år: först räntan, sedan uttaget', p('Räntan räknas på saldot före uttaget.')),
            li('Följ saldot år för år', p('En rad per år:'),
               al(r'2\,000\cdot1{,}04-300=1\,780', r'1\,780\cdot1{,}04-300=1\,551{,}2',
                  r'1\,551{,}2\cdot1{,}04-300=1\,313{,}248')),
            li(f'{k("round")} avrundar till heltal', mt(r'1\,313{,}248\approx1\,313'))]
    t = (p('Programmet beskriver ett konto som får 4 % ränta varje år, och sedan tas 300 kr ut. Vad skriver '
           'programmet ut?')
         + kod('saldo = 2000', 'for ar in range(3):', IN + 'saldo = saldo * 1.04', IN + 'saldo = saldo - 300',
               'print(round(saldo))'))
    d = enkel(steg, 'Programmet skriver ut 1313.', 'Gå igenom loopen ett år i taget. Räntan läggs till före uttaget.',
              rättSvar=1313)
    d['t'] = t
    return d


def u_6_441(g):
    har(g, 'Programmet beskriver ett sparande där man sätter in pengar i början av varje år')
    steg = [li('Varje år: insättning först, sedan ränta', p(f'Raden {k("saldo = (saldo + 500) * 1.05")} lägger till '
                                                            '500 kr och räknar sedan räntan på hela beloppet.')),
            li('Följ saldot år för år', al(r'\text{År 1: }(0+500)\cdot1{,}05=525',
                                           r'\text{År 2: }(525+500)\cdot1{,}05=1\,076{,}25',
                                           r'\text{År 3: }(1\,076{,}25+500)\cdot1{,}05',
                                           r'\phantom{\text{År 3: }}=1\,655{,}0625')),
            li(f'{k("round(saldo, 2)")} avrundar till två decimaler', mt(r'1\,655{,}0625\approx1\,655{,}06'))]
    return enkel(steg, 'Programmet skriver ut 1655.06.')


# --- Loopar och summor --------------------------------------------------------------------------------------------

def u_6_402(g):
    har(g, 'En loop startar med <code>tal = 3</code>')
    steg = [li('Varje varv lägger till 4', mt(r'3\to7\to11\to15\to19\to23')),
            li('Fem varv ger fem tillägg', mt(r'3+5\cdot4=23'))]
    return enkel(steg, f'{k("höjd")} har värdet 23, alltså 23 cm.',
                 'Varje varv lägger till 4 cm. Hur mycket har lagts till efter fem varv?',
                 t=f'Ett program simulerar hur en planta växer. Plantan är 3 cm hög och växer 4 cm i veckan. Programmet '
                   f'startar med {k("höjd = 3")} och kör {k("höjd = höjd + 4")} fem gånger. Vilket värde har '
                   f'{k("höjd")} sedan?')


def u_6_403(g):
    har(g, 'I fem steg adderas först 1, sedan 2, 3, 4 och 5')
    steg = [li('Skriv summan efter varje vecka', al(r'0+10=10', r'10+20=30', r'30+30=60', r'60+40=100',
                                                    r'100+50=150'))]
    return enkel(steg, f'{k("summa")} har värdet 150.', f'Skriv upp värdet på {k("summa")} efter varje vecka.',
                 t=f'Ett program räknar ut hur mycket Maja har sparat. Variabeln {k("summa")} börjar på 0. Vecka 1 '
                   'adderas 10, vecka 2 adderas 20 och så vidare, så att 50 adderas vecka 5. Vilket värde har '
                   f'{k("summa")} efter vecka 5?', rättSvar=150)


def u_6_404(g):
    har(g, 'En while-loop startar med <code>värde = 3</code>')
    steg = [li('Kontrollera villkoret före varje varv', al(r'3\lt20:\ \text{värde blir }6',
                                                           r'6\lt20:\ \text{värde blir }12',
                                                           r'12\lt20:\ \text{värde blir }24')),
            li('Villkoret är falskt för 24', p(r'\(24\lt20\) är falskt, så loopen stannar.'))]
    return enkel(steg, 'Loopen körs 3 varv.')


def u_6_408(g):
    har(g, 'Så länge <code>tal &lt; 6</code> ökas tal med 1.')
    steg = [li('Lista värdena som uppfyller villkoret', p(r'\(\text{tal}\lt6\) gäller för 1, 2, 3, 4 och 5. För vart '
                                                          'och ett av dem körs instruktionen en gång.')),
            li('Loopen stannar när tal blir 6', p(r'Då är \(6\lt6\) falskt.'))]
    return enkel(steg, 'Instruktionen körs 5 gånger.',
                 f'Skriv upp vilka värden {k("tal")} har när villkoret prövas, och räkna hur många av dem som är mindre '
                 'än 6.')


def u_6_417(g):
    har(g, '<code>&nbsp;&nbsp;&nbsp;&nbsp;s = s + n*n</code>')
    nara(sum(i * i for i in range(1, 14)), 819, 0)
    steg = [li('Programmet adderar kvadrattal tills summan är minst 1 000', p(f'{k("n")} räknar hur många kvadrattal '
                                                                             'som har lagts till.')),
            li('Summan efter 13 varv', al(r'1+4+9+16+25', r'+36+49+64+81', r'+100+121+144+169=819')),
            li('Ett varv till, eftersom 819 är mindre än 1 000', mt(r'819+14^2=819+196=1\,015')),
            li('Nu är villkoret falskt', p(r'\(1\,015\lt1\,000\) är falskt, så loopen slutar och skriver ut n och s.'))]
    return enkel(steg, 'Programmet skriver ut 14 och 1015.')


def u_6_418(g):
    har(g, '<code>&nbsp;&nbsp;&nbsp;&nbsp;x = 2*x - 1</code>')
    steg = [li(f'{k("range(3)")} ger tre varv'),
            li('Halvera x och lägg till 10 varje varv', al(r'80/2+10=50', r'50/2+10=35', r'35/2+10=27{,}5'))]
    t = p('Programmet halverar ett tal och lägger till 10, tre gånger i rad. Vilket tal skrivs ut?') + kod('x = 80', 'for i in range(3):', IN + 'x = x/2 + 10', 'print(x)')
    d = enkel(steg, 'Programmet skriver ut 27.5, alltså 27,5.', 'Halvera x och lägg till 10, tre gånger.',
              rättSvar=27.5, tolerans=1e-9, svarFormat='numeriskt')
    d['t'] = t
    return d


def u_6_421(g):
    har(g, '<code>for k in range(1, 6):</code>')
    steg = [li(f'{k("range(1, 6)")} ger talen 1–5', p('Det sista talet, 6, ingår inte.')),
            li('Summan av talen', mt(r'1+2+3+4+5=15'))]
    assert g['t'].startswith('<p>Vad skriver programmet ut?</p>'), g['id']
    return dict(enkel(steg, 'Programmet skriver ut 15.'),
                t=g['t'].replace('<p>Vad skriver programmet ut?</p>', p('Vilket tal skriver programmet ut när loopen är klar?'), 1))


def u_6_423(g):
    har(g, '<code>&nbsp;&nbsp;&nbsp;&nbsp;if x % 4 == 0:</code>')
    steg = [li(f'{k("x % 2 == 0")} är sant för jämna tal', p('Bland talen 1–10 är det 2, 4, 6, 8 och 10.')),
            li('Bara de jämna talen adderas', mt(r'2+4+6+8+10=30'))]
    t = (p(f'Programmet lägger ihop en del av talen 1–10. Vilket tal skrivs ut? ({k("x % 2")} är resten när \\(x\\) delas med 2, och {k("range(1, 11)")} ger '
           'talen 1 till 10.)')
         + kod('summa = 0', 'for x in range(1, 11):', IN + 'if x % 2 == 0:', IN * 2 + 'summa = summa + x',
               'print(summa)'))
    d = enkel(steg, 'Programmet skriver ut 30.', 'Vilka tal mellan 1 och 10 ger resten 0 vid division med 2?',
              rättSvar=30)
    d['t'] = t
    return d


def u_6_424(g):
    har(g, 'Programmet söker en lösning till en ekvation genom att öka')
    x, n = 0, 0
    while x * x < 50:
        x, n = x + 0.1, n + 1
    assert round(x, 1) == 7.1, x
    steg = [li(r'Loopen fortsätter så länge \(x^2\lt50\)', al(r'7{,}0^2=49\lt50', r'7{,}1^2=50{,}41\ge50')),
            li(r'Programmet stannar vid första tiondelen med \(x^2\ge50\)', p(r'Det är \(x=7{,}1\), ett närmevärde till '
                                                                              r'\(\sqrt{50}\approx7{,}07\).'))]
    return enkel(steg, 'Programmet skriver ut 7.1, alltså 7,1.',
                 f'När slutar villkoret {k("x*x &lt; 50")} att vara sant? Pröva x = 7,0 och x = 7,1.')


def u_6_438(g):
    har(g, 'Programmet ska beräkna summan')
    steg = [li(f'{k("range(1, 10)")} ger talen 1–9', p('Talet 10 kommer aldrig med.')),
            li('Summan som programmet räknar ut', mt(r'1+2+\dots+9=45')),
            li('Så rättas programmet', p(f'Med {k("range(1, 11)")} kommer 10 med, och då blir summan 55.'))]
    return enkel(steg, 'Programmet skriver ut 45.')


def u_6_440(g):
    har(g, '<code>&nbsp;&nbsp;&nbsp;&nbsp;if x % 3 == 0:</code>')
    steg = [li(f'{k("x % 3 == 0")} är sant när talet är delbart med 3', p('Programmet räknar sådana tal bland 1–20.')),
            li('Talen 1–20 som är delbara med 3', mt(r'3,\ 6,\ 9,\ 12,\ 15,\ 18'), p('Det är 6 tal.'))]
    return enkel(steg, 'Programmet skriver ut 6.')


# --- Villkor, funktioner och uttryck ------------------------------------------------------------------------------

def u_6_422(g):
    har(g, 'Programmet räknar ut priset på en biobiljett.')
    steg = [li('Pröva villkoren uppifrån', p(r'\(15\lt12\) är falskt, så första grenen hoppas över.')),
            li('Det första sanna villkoret bestämmer priset', p(r'\(15\lt18\) är sant, så ' + k('pris = 60') + '.'))]
    return enkel(steg, 'Programmet skriver ut 60.')


def u_6_425(g):
    har(g, 'Programmet ska beräkna medelvärdet av talen i listan')
    steg = [li('Medelvärde = summan / antalet', p(f'Listan har fyra tal, men raden {k("medel = summa / 3")} delar med '
                                                  '3.')),
            li('Rätta raden', p(f'Skriv {k("medel = summa / 4")} eller {k("medel = summa / len(tal)")}.'),
               mt(r'\frac{4+8+6+2}{4}=\frac{20}{4}=5'))]
    return enkel(steg, f'Raden {k("medel = summa / 3")} är fel. Den ska dela med 4.')


def u_6_426(g):
    har(g, 'I Python betyder <code>**</code> upphöjt till.')
    steg = [li(f'{k("** 0.5")} betyder kvadratroten', mt(r'x^{0{,}5}=\sqrt{x}')),
            li(r'Pythagoras sats: \(c=\sqrt{a^2+b^2}\)', al(r'c=\sqrt{6^2+8^2}=\sqrt{36+64}', r'\phantom{c}=\sqrt{100}=10'),
               p('Programmet räknar ut hypotenusan i en rätvinklig triangel med kateterna 6 och 8.'))]
    return enkel(steg, 'Programmet skriver ut 10 (i Python 10.0).')


def u_6_430(g):
    har(g, '<code>b = a * 4</code>')
    steg = [li(f'Räkna ut {k("b")} först', mt(r'b=3\cdot4=12')),
            li(f'{k("print")} skriver ut värdet av uttrycket', mt(r'b+5=12+5=17'))]
    assert g['t'].startswith('<p>Vad skriver programmet ut?</p>'), g['id']
    return dict(enkel(steg, 'Programmet skriver ut 17.'),
                t=g['t'].replace('<p>Vad skriver programmet ut?</p>', p('Följ programmet rad för rad. Vilket tal skrivs ut?'), 1))


def u_6_431(g):
    har(g, 'Flödesschemat beskriver en algoritm.')
    steg = [li('Startvärdet ökas med 6', mt(r'x=10+6=16')),
            li('Sedan multipliceras x med 3', mt(r'x=3\cdot16=48'))]
    return enkel(steg, '48 skrivs ut.')


def u_6_432(g):
    har(g, '<code>s = 2</code>')
    steg = [li(f'{k("range(4)")} ger fyra varv', p(f'Varje varv lägger till 3 till {k("s")}.')),
            li('Startvärdet plus fyra tillägg', mt(r'2+4\cdot3=14'))]
    assert g['t'].startswith('<p>Vad skriver programmet ut?</p>'), g['id']
    return dict(enkel(steg, 'Programmet skriver ut 14.'),
                t=g['t'].replace('<p>Vad skriver programmet ut?</p>', p('Variabeln s ökar lika mycket varje varv. Vilket tal skrivs ut till sist?'), 1))


def u_6_433(g):
    har(g, 'tabellen visar värdet på <code>x</code> efter varje varv')
    steg = [li('Använd regeln på värdet efter varv 2', mt(r'x=2\cdot23+1=47')),
            li('Kontrollera de tidigare varven', al(r'2\cdot5+1=11', r'2\cdot11+1=23'))]
    return enkel(steg, 'Frågetecknet ska ersättas med 47.')


def u_6_434(g):
    har(g, '<code>temp = -3</code>')
    steg = [li(f'Pröva villkoret {k("temp &lt; 0")}', p('−3 är mindre än 0, så villkoret är sant.')),
            li(f'När villkoret är sant körs raden under {k("if")}', p(f'Programmet skriver ut ordet is, och '
                                                                      f'{k("else")}-grenen hoppas över.'))]
    return val(g, steg)


def u_6_436(g):
    har(g, '<code>def f(x):</code>')
    steg = [li(f'{k("**")} betyder upphöjt till', p(r'Funktionen beräknar \(x^2-3\).')),
            li('Sätt in x = 5', mt(r'f(5)=5^2-3=25-3=22'))]
    return enkel(steg, 'Programmet skriver ut 22.')


def u_6_437(g):
    har(g, 'Ett program ska beräkna arean av en rektangel')
    steg = [li('Rektangelns area = längd · bredd', mt(r'6\cdot4=24\text{ cm}^2'),
               p(f'{k("*")} betyder gånger i programmet, och {k("**")} betyder upphöjt till.'))]
    return val(g, steg)


def _procent(v):
    """Hårt mellanslag före % i löptext, så att ”60 %” inte bryts på mobilen. Formler och taggar rörs inte."""
    if isinstance(v, str):
        return ''.join(d if d.startswith(('\\(', '\\[', '<svg')) else re.sub(r'(?<=\d) %', '\u00a0%', d)
                       for d in re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|<svg[\s\S]*?</svg>)', v))
    if isinstance(v, list):
        return [_procent(x) for x in v]
    if isinstance(v, dict):
        return {k: _procent(x) if k in ('t', 's', 'ledtrad', 'txt', 'kommentar', 'delar', 'alternativ') else x
                for k, x in v.items()}
    return v


def _med_procent(fn):
    return lambda g: _procent(fn(g))


ANDRINGAR = {k: _med_procent(v) for k, v in andringar(globals()).items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
