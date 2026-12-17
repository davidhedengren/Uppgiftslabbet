r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `komplementhandelse` (Komplementhändelse, 49 uppgifter).

Brister:
- Facit var steglistor utan rubriker. Tio inleddes med samma två mallmeningar (”Det är ofta enklast att räkna på
  motsatsen. Använd att sannolikheten för en händelse och dess komplement tillsammans är 1.”), och delkorten i 5.139
  hade dem som ledtråd. Nu har varje steg en rubrik för just uppgiften, och regeln står utskriven:
  \(P(\text{inte }A)=1-P(A)\) eller \(P(\text{minst en})=1-P(\text{ingen})\).
- Kloner:
  - 5.452 var samma uppgift som 5.148 (inte en sexa) och är nu ett lyckohjul.
  - 5.454 var samma som 5.403 (minst en sexa med två tärningar) och är nu ett lyckohjul som snurras två gånger.
  - 5.457 hade samma beräkning som 5.17 i beroende händelser (3 vinster av 10, två lotter) och har nu 4 vinstlappar
    av 12.
  - 5.460 hade samma tal som 5.254 (\(0{,}8^3\)), 8.08 samma som 5.18 (\(0{,}92^3\)) och 5.168 samma som 5.401
    (0,18). 5.19, 5.404 och 5.449 hade alla 35 %, och 5.404 och 5.453 handlade båda om regn.
  - 5.32 och 5.402 hade samma träffsannolikhet som grannuppgifterna. Nu har de egna tal och sammanhang.
- Serierna 5.449–5.451, 5.454–5.457, 5.458–5.461 och 5.462–5.463 hade gemensamma ledtrådar. Nu har alla egna.
- 5.147 b och 5.162 löstes med ”Digital lösning ger \(n\ge\) …”, men logaritmer ingår inte i Ma1. Nu prövas
  värden på \(n\) med miniräknare, som i 5.260 och 5.572.
- Svarsformat: ”Avrunda till tre decimaler.” i 5.458–5.460 togs bort, och svaren är exakta med formatet sannolikhet. 8.08
  har formatet procent. 5.452, 5.454, 5.455, 5.456 och 5.457 har inte längre ”Svara i bråkform.”, och alla bråksvar har
  formatet sannolikhet.
- Låsta: 5.618 och 5.619 (`tools/ma1-omgang-b-trad-2026-10-24.test.js`) behåller svar och instruktioner.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-komplementhandelse-2026-12-17.py [--skriv]
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'komplementhandelse'

KOMP = r'Komplementhändelsen: \(P(\text{inte }A)=1-P(A)\)'
KOMPP = r'Komplementhändelsen i procent: \(P(\text{inte }A)=100\,\%-P(A)\)'
MINST = r'Minst en: \(P(\text{minst en})=1-P(\text{ingen})\)'


def D(a, b):
    return rf'\(\dfrac{{{a}}}{{{b}}}\)'


# --- Ett steg: 1 − P(A) -------------------------------------------------------------------------------------------

def u_5_04(g):
    har(g, 'Sannolikheten att vinna är 0,27.')
    steg = [li('Vinna och inte vinna är varandras komplement', p('Antingen vinner du eller inte, så sannolikheterna blir '
                                                                 '1 tillsammans.')),
            li(KOMP, mt(r'P(\text{inte vinna})=1-0{,}27=0{,}73'))]
    return enkel(steg, '0,73')


def u_5_168(g):
    har(g, 'Sannolikheten att vinna är 0,18.')
    steg = [li('I tid och sen är varandras komplement', p('Bussen är antingen i tid eller sen.')),
            li(KOMP, mt(r'P(\text{sen})=1-0{,}86=0{,}14'))]
    return enkel(steg, '0,14', 'Bussen kan bara vara i tid eller inte i tid. Vad blir de två sannolikheterna tillsammans?',
                 t='Sannolikheten att skolbussen kommer i tid är 0,86. Hur stor är sannolikheten att den inte kommer i '
                   'tid?', rättSvar='0.14')


def u_5_401(g):
    har(g, 'Sannolikheten att en maskin stannar under ett pass är 0,18.')
    steg = [li('Stannar och stannar inte är varandras komplement', p('Under ett pass händer det ena eller det andra.')),
            li(KOMP, mt(r'P(\text{stannar inte})=1-0{,}18=0{,}82'))]
    return enkel(steg, '0,82', tolerans=1e-9)


def u_5_145(g):
    har(g, 'Sannolikheten att en maskin fungerar felfritt under en dag är 0,96.')
    steg = [li('Inte felfritt är komplementet till felfritt', p('Under en dag fungerar maskinen antingen felfritt eller '
                                                               'inte.')),
            li(KOMP, mt(r'P(\text{inte felfritt})=1-0{,}96=0{,}04'))]
    return enkel(steg, '0,04')


def u_5_19(g):
    har(g, 'Hur stor är sannolikheten för komplementhändelsen?')
    steg = [li('Komplementhändelsen är att händelsen inte inträffar', p('Tillsammans har de sannolikheten 100 %.')),
            li(KOMPP, mt(r'100\,\%-12\,\%=88\,\%'))]
    return enkel(steg, r'\(88\,\%\)', 'En händelse och dess komplement har tillsammans sannolikheten 100 %.',
                 t='En händelse har sannolikheten 12 %. Hur stor är sannolikheten för komplementhändelsen?',
                 rättSvar='88')


def u_5_404(g):
    har(g, 'Sannolikheten att det regnar i morgon anges till 35 %.')
    steg = [li('Regn och inget regn är varandras komplement', p('I morgon regnar det eller inte.')),
            li(KOMPP, mt(r'100\,\%-35\,\%=65\,\%'))]
    return enkel(steg, r'\(65\,\%\)')


def u_5_453(g):
    har(g, 'Prognosen säger 30 % risk för regn i morgon.')
    steg = [li('Försenat och i tid är varandras komplement', p('Tåget är antingen försenat eller i tid.')),
            li(KOMPP, mt(r'100\,\%-30\,\%=70\,\%'))]
    return enkel(steg, r'\(70\,\%\)', 'Tåget kan bara vara försenat eller i tid. Hur många procent blir det tillsammans?',
                 t='En reseapp anger 30 % risk att tåget blir försenat i morgon. Hur stor är sannolikheten att tåget går '
                   'i tid, enligt appen?')


def u_5_449(g):
    har(g, 'Sannolikheten för händelsen A är 0,35.')
    steg = [li(KOMP, mt(r'P(\text{inte }A)=1-0{,}41=0{,}59'))]
    return enkel(steg, '0,59', 'Antingen inträffar A eller inte. Vad blir de två sannolikheterna tillsammans?',
                 t='Sannolikheten för händelsen A är 0,41. Hur stor är sannolikheten att A inte inträffar?',
                 rättSvar=0.59)


def u_5_450(g):
    har(g, 'Sannolikheten för händelsen A är 0,08.')
    steg = [li(KOMP, mt(r'P(\text{inte }A)=1-0{,}08=0{,}92'))]
    return enkel(steg, '0,92', 'A inträffar sällan. Blir sannolikheten att A inte inträffar stor eller liten?',
                 t=r'För en händelse \(A\) gäller \(P(A)=0{,}08\). Bestäm \(P(\text{inte }A)\).')


def u_5_451(g):
    har(g, 'Sannolikheten för händelsen A är 0,625.')
    steg = [li('Cyklar och cyklar inte är varandras komplement', p('Varje elev cyklar eller gör det inte.')),
            li(KOMP, al(r'P(\text{cyklar inte})', r'=1-0{,}625=0{,}375'))]
    return enkel(steg, '0,375', 'Dra bort 0,625 från 1. Tänk på tusendelarna.',
                 t='På en skola är andelen elever som cyklar till skolan 0,625. En elev väljs slumpvis. Hur stor är '
                   'sannolikheten att eleven inte cyklar?')


def u_5_148(g):
    har(g, 'Hur stor är sannolikheten att resultatet inte är en sexa?')
    steg = [li('Sannolikheten för en sexa', mt(r'P(\text{sexa})=\frac16')),
            li(KOMP, mt(r'P(\text{inte sexa})=1-\frac16=\frac56'))]
    return enkel(steg, D(5, 6))


def u_5_452(g):
    har(g, 'visar en sexa?</p>')
    steg = [li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P(\text{vinst})=\frac3{12}=\frac14')),
            li(KOMP, mt(r'P(\text{ingen vinst})=1-\frac14=\frac34'))]
    return enkel(steg, D(3, 4), 'Hur stor är sannolikheten att vinna? Komplementet är att inte vinna.',
                 t='Ett lyckohjul har 12 lika stora fält, och 3 av dem ger vinst. Hur stor är sannolikheten att inte '
                   'vinna på ett snurr?', rättSvar='3/4', kgInstruktion=None)


def u_5_140(g):
    har(g, 'Vilken händelse är komplementet')
    steg = [li('Komplementet är att A inte inträffar', p('Det gäller samma försök: samma maskin och samma dag.')),
            li('Komplementet till ”får felet” är ”får inte felet”',
               p('Att maskinen får något annat fel säger inget om just detta fel. Två sådana fel ingår fortfarande i A.'))]
    return enkel(steg, 'Maskinen får inget sådant fel under dagen.')


def u_5_463(g):
    har(g, 'Lukas påstår att')
    steg = [li(KOMP, mt(r'P(\text{inte }A)=1-0{,}4=0{,}6')),
            li('Kontroll: tillsammans ska de bli 1', mt(r'0{,}4+0{,}6=1'),
               p(r'Lukas \(0{,}4+0{,}4=0{,}8\) blir inte 1.'))]
    return enkel(steg, r'Det är fel, eftersom \(P(\text{inte }A)=0{,}6\).',
                 'Vad ska \\(P(A)\\) och \\(P(\\text{inte }A)\\) bli tillsammans?')


def u_5_462(g):
    har(g, 'Vad är komplementhändelsen till')
    steg = [li('Dela upp alla utfall vid fyra kast', p('Antalet sexor kan vara 0, 1, 2, 3 eller 4.')),
            li('Minst en sexa är 1, 2, 3 eller 4 sexor', p('Det som återstår är 0 sexor, alltså ingen sexa.'))]
    return enkel(steg, 'Ingen sexa', 'Hur många sexor kan det bli på fyra kast? Vilka antal ingår inte i ”minst en”?')


def u_5_34(g):
    har(g, 'En kontroll hittar ett fel med sannolikheten 0,94.')
    lika(g['rättSvar'], [0.06, 6])
    a = [li('Missar och hittar är varandras komplement', mt(r'P(\text{missar})=1-0{,}94=0{,}06'))]
    b = [li('Missar och hittar är varandras komplement', mt(r'P(\text{missar})=1-0{,}94=0{,}06')),
         li('Skriv som procent: 1 = 100 %', mt(r'0{,}06=6\,\%'))]
    return flerdel([('', a, '0,06', 'Kontrollen hittar felet eller missar det. Tillsammans blir det 1.', ''),
                    ('', b, r'\(6\,\%\)', 'Räkna ut sannolikheten att missa och skriv den i procent.', '')])


def u_5_142(g):
    har(g, 'blir försenat är 0,92.')
    lika(g['rättSvar'], [0.08, 8])
    a = [li('Försenat och inte försenat är varandras komplement', mt(r'P(\text{försenat})=1-0{,}92=0{,}08'))]
    b = [li('Försenat och inte försenat är varandras komplement', mt(r'P(\text{försenat})=1-0{,}92=0{,}08')),
         li('Skriv som procent: 1 = 100 %', mt(r'0{,}08=8\,\%'))]
    return flerdel([('', a, '0,08', 'Paketet är antingen försenat eller inte. Tillsammans blir det 1.', ''),
                    ('', b, r'\(8\,\%\)', 'Hur många hundradelar är 0,08?', '')])


# --- Minst en: 1 − P(ingen) ---------------------------------------------------------------------------------------

def u_5_143(g):
    har(g, 'minst en av tärningarna visar 2.')
    steg = [li('Ingen tvåa: ingen av tärningarna visar 2',
               mt(r'P(\text{ingen tvåa})=\frac34\cdot\frac56=\frac{15}{24}')),
            li(MINST, mt(r'1-\frac{15}{24}=\frac9{24}=\frac38'))]
    return enkel(steg, D(3, 8))


def u_5_403(g):
    har(g, 'Två vanliga tärningar kastas.')
    steg = [li('Ingen sexa: båda visar något annat', mt(r'P(\text{ingen sexa})=\frac56\cdot\frac56=\frac{25}{36}')),
            li(MINST, mt(r'1-\frac{25}{36}=\frac{11}{36}\approx0{,}306'))]
    return enkel(steg, r'\(\dfrac{11}{36}\approx0{,}306\)', rättSvar=11 / 36, tolerans=1e-9)


def u_5_454(g):
    har(g, 'En tärning kastas två gånger.')
    steg = [li('Ingen vinst: båda snurren hamnar på ett nitfält', mt(r'P(\text{ingen vinst})=\frac34\cdot\frac34=\frac9{16}')),
            li(MINST, mt(r'1-\frac9{16}=\frac7{16}'))]
    return enkel(steg, D(7, 16), 'Motsatsen till minst en vinst är två nitar. Hur stor är sannolikheten för en nit?',
                 t='Ett lyckohjul har fyra lika stora fält, och ett av dem ger vinst. Hjulet snurras två gånger. Hur stor '
                   'är sannolikheten att vinna minst en gång?', rättSvar='7/16', kgInstruktion=None)


def u_5_455(g):
    har(g, 'En tärning kastas tre gånger.')
    steg = [li('Ingen sexa på tre kast', mt(r'P(\text{ingen sexa})=\left(\frac56\right)^3=\frac{125}{216}')),
            li(MINST, mt(r'1-\frac{125}{216}=\frac{91}{216}'))]
    return enkel(steg, D(91, 216), 'Varje kast ger ingen sexa med sannolikheten 5/6. Hur blir det för tre kast i rad?',
                 kgInstruktion=None)


def u_5_456(g):
    har(g, 'Ett mynt kastas tre gånger.')
    steg = [li('Ingen krona betyder tre klavar', mt(r'P(\text{tre klavar})=\left(\frac12\right)^3=\frac18')),
            li(MINST, mt(r'1-\frac18=\frac78'))]
    return enkel(steg, D(7, 8), 'Det finns bara ett utfall utan krona. Vilket?', kgInstruktion=None)


def u_5_457(g):
    har(g, 'I ett lotteri finns 10 lotter, varav 3 vinnande.')
    steg = [li('Ingen vinst: båda lapparna är nitar',
               p('Efter en nitlapp finns 7 nitar kvar av 11 lappar.'),
               al(r'P(\text{två nitar})', r'=\frac8{12}\cdot\frac7{11}=\frac{56}{132}=\frac{14}{33}')),
            li(MINST, mt(r'1-\frac{14}{33}=\frac{19}{33}'))]
    assert 1 - Fr(8, 12) * Fr(7, 11) == Fr(19, 33)
    return enkel(steg, D(19, 33), 'Räkna sannolikheten att båda lapparna är nitar. Den första lappen läggs inte tillbaka.',
                 t='I en burk ligger 12 lappar, och 4 av dem ger vinst. Du drar två lappar. Hur stor är sannolikheten att '
                   'minst en av dem ger vinst?', rättSvar='19/33', kgInstruktion=None)


def u_5_461(g):
    har(g, 'Två oberoende lampor fungerar var och en med sannolikheten 0,9.')
    steg = [li('Ingen fungerar: båda lamporna är trasiga', mt(r'P(\text{båda trasiga})=0{,}1\cdot0{,}1=0{,}01')),
            li(MINST, mt(r'1-0{,}01=0{,}99'))]
    return enkel(steg, '0,99', 'Det enda fallet där ingen lampa lyser är att båda är trasiga.')


def u_5_402(g):
    har(g, 'Sannolikheten för träff i ett försök är 0,20.')
    steg = [li('Ingen träff: två missar', mt(r'P(\text{två missar})=0{,}60\cdot0{,}60=0{,}36')),
            li(MINST, mt(r'1-0{,}36=0{,}64'))]
    return enkel(steg, '0,64', 'Räkna först sannolikheten för en miss och sedan för två missar i rad.',
                 t='En basketspelare sätter en trepoängare med sannolikheten 0,40. Hon skjuter två trepoängare, '
                   'oberoende av varandra. Hur stor är sannolikheten att minst en går i?', rättSvar=0.64,
                 tolerans=1e-9)


def u_5_254(g):
    har(g, 'Försöket görs tre gånger, oberoende av varandra.')
    steg = [li('Ingen träff: tre missar', mt(r'P(\text{tre missar})=0{,}8^3=0{,}512')),
            li(MINST, mt(r'1-0{,}512=0{,}488'))]
    return enkel(steg, r'0,488 (\(48{,}8\,\%\))')


def u_5_460(g):
    har(g, 'Sannolikheten att en blomma inte gror är 0,2.')
    steg = [li('Motsatsen: alla tre frön gror', mt(r'P(\text{alla gror})=0{,}75^3=0{,}421875')),
            li(r'Minst ett gror inte: \(P=1-P(\text{alla gror})\)', mt(r'1-0{,}421875=0{,}578125\approx0{,}58'))]
    return enkel(steg, r'\(0{,}578125\approx0{,}58\)', 'Motsatsen till att minst ett frö inte gror är att alla gror.',
                 t='Sannolikheten att ett frö inte gror är 0,25. Tre frön sås, oberoende av varandra. Hur stor är '
                   'sannolikheten att minst ett av fröna inte gror?',
                 rättSvar=0.578125, tolerans=1e-9, svarFormat='sannolikhet', kgInstruktion=None)


def u_5_458(g):
    har(g, 'Fem produkter kontrolleras.')
    steg = [li('Ingen felaktig: alla fem är hela', mt(r'P(\text{alla hela})=0{,}9^5=0{,}59049')),
            li(MINST, mt(r'1-0{,}59049=0{,}40951\approx0{,}41'))]
    return enkel(steg, r'\(0{,}40951\approx0{,}41\)', 'Hur stor är sannolikheten att en produkt är hel? Alla fem ska vara '
                                                      'hela i motsatsen.',
                 rättSvar=0.40951, tolerans=1e-9, svarFormat='sannolikhet', kgInstruktion=None)


def u_5_459(g):
    har(g, 'träffar minst en gång på fyra försök?')
    steg = [li('Ingen träff: fyra missar', mt(r'P(\text{fyra missar})=0{,}7^4=0{,}2401')),
            li(MINST, mt(r'1-0{,}2401=0{,}7599\approx0{,}76'))]
    return enkel(steg, r'\(0{,}7599\approx0{,}76\)', 'En miss har sannolikheten 0,7. Hur stor är sannolikheten för fyra '
                                                     'missar i rad?',
                 rättSvar=0.7599, tolerans=1e-9, svarFormat='sannolikhet', kgInstruktion=None)


def u_5_18(g):
    har(g, 'Ett system har tre komponenter.')
    steg = [li('Motsatsen: alla tre komponenter fungerar', mt(r'P(\text{alla fungerar})=0{,}92^3\approx0{,}7787')),
            li(r'Minst en fungerar inte: \(P=1-P(\text{alla fungerar})\)', mt(r'1-0{,}92^3\approx0{,}2213'))]
    return enkel(steg, r'\(\approx0{,}2213\)')


def u_8_08(g):
    har(g, 'Tre leveranser görs oberoende av varandra.')
    steg = [li('Motsatsen: alla fyra leveranser kommer i tid', mt(r'P(\text{alla i tid})=0{,}95^4\approx0{,}8145')),
            li(r'Minst en sen: \(P=1-P(\text{alla i tid})\)', mt(r'1-0{,}8145=0{,}1855\approx18{,}5\,\%'))]
    return enkel(steg, r'Ungefär \(18{,}5\,\%\)', 'Varje leverans kommer i tid med sannolikheten 0,95. Vad är motsatsen '
                                                  'till att minst en blir sen?',
                 t='Risken att en leverans från en webbutik blir försenad är 5 %. Du gör fyra beställningar, oberoende av '
                   'varandra. Hur stor är sannolikheten att minst en blir försenad?',
                 rättSvar=round((1 - 0.95 ** 4) * 100, 6), svarFormat='procent', svarEnhet=None, tolerans=0.006)


def u_5_32(g):
    har(g, 'Maskinen tillverkar fem detaljer.')
    steg = [li('Motsatsen: alla fem detaljer blir godkända', al(r'P(\text{alla godkända})', r'=0{,}97^5\approx0{,}8587')),
            li(r'Minst en underkänd: \(P=1-P(\text{alla godkända})\)', mt(r'1-0{,}97^5\approx0{,}1413=14{,}1\,\%'))]
    return enkel(steg, r'\(\approx0{,}1413\), alltså cirka \(14{,}1\,\%\)',
                 'Motsatsen till minst en underkänd är att alla fem blir godkända.',
                 t='En maskin tillverkar en godkänd detalj med sannolikheten 0,97, oberoende av tidigare detaljer. '
                   'Maskinen tillverkar fem detaljer. Hur stor är sannolikheten att minst en detalj blir underkänd?',
                 rättSvar=round(1 - 0.97 ** 5, 4))


def u_5_146(g):
    har(g, 'Fyra starter antas oberoende.')
    steg = [li('Motsatsen: alla fyra starter lyckas', mt(r'P(\text{alla lyckas})=0{,}80^4=0{,}4096')),
            li(r'Minst en misslyckas: \(P=1-P(\text{alla lyckas})\)', mt(r'1-0{,}4096=0{,}5904'))]
    return enkel(steg, '0,5904')


def u_5_156(g):
    har(g, 'En tärning kastas fem gånger.')
    steg = [li('Ingen sexa på fem kast', mt(r'P(\text{ingen sexa})=\left(\frac56\right)^5\approx0{,}4019')),
            li(MINST, mt(r'1-0{,}4019=0{,}5981'))]
    return enkel(steg, r'\(\approx0{,}5981\)')


def u_5_141(g):
    har(g, 'I ett område finns nio fågelbon.')
    steg = [li('En fågelmamma är inte i sitt bo', mt(r'1-0{,}25=0{,}75')),
            li('Ingen av de nio är i sitt bo', mt(r'P(\text{ingen})=0{,}75^9\approx0{,}0751')),
            li(MINST, mt(r'1-0{,}0751\approx0{,}925'))]
    return enkel(steg, r'Cirka \(0{,}925\), alltså \(92{,}5\,\%\)')


def u_5_619(g):
    har(g, 'En brandlarmscentral har fyra larm')
    steg = [li('Inget larm går: alla fyra missar', mt(r'P(\text{alla missar})=0{,}15^4\approx0{,}000506')),
            li(MINST, mt(r'1-0{,}000506\approx0{,}9995=99{,}95\,\%'))]
    return enkel(steg, r'Cirka \(99{,}95\,\%\)')


def u_5_618(g):
    har(g, 'Ungefär hur många elever kan man vänta sig får minst ett rätt?')
    steg = [li('En elev gissar fel på alla sex frågor', mt(r'P(\text{alla fel})=\left(\frac23\right)^6\approx0{,}088')),
            li(MINST, al(r'P(\text{minst ett rätt})', r'\approx1-0{,}088=0{,}912')),
            li(r'Förväntat antal: \(\text{sannolikhet}\cdot\text{antal elever}\)', mt(r'25\cdot0{,}912\approx22{,}8'))]
    return enkel(steg, 'Cirka 23 elever')


def u_5_139(g):
    har(g, 'Ett lyckohjul har 25 lika stora fält')
    lika(g['rättSvar'], ['1/625', 0.279])
    a = [li(r'Oberoende snurr: \(P(A\text{ och }B)=P(A)\cdot P(B)\)', mt(r'\frac1{25}\cdot\frac1{25}=\frac1{625}'))]
    b = [li('Ingen vinst på åtta spel', mt(r'P(\text{ingen vinst})=\left(\frac{24}{25}\right)^8\approx0{,}721')),
         li(MINST, mt(r'1-0{,}721\approx0{,}279'))]
    return flerdel([('', a, D(1, 625), 'Hjulet minns inte förra snurret. Båda snurren ska ge vinst.', ''),
                    ('', b, r'Cirka \(0{,}279\), alltså \(27{,}9\,\%\)',
                     'Det är enklare att räkna ingen vinst på åtta spel och ta 1 minus det.', '')],
                   svarFormat=['sannolikhet', 'sannolikhet'])


def u_5_144(g):
    har(g, 'Vid varje försök är sannolikheten för lyckat resultat 35 %.')
    lika(g['rättSvar'], [0.8839709375, '1-0.65^n'])
    a = [li('Ett misslyckat försök', mt(r'1-0{,}35=0{,}65')),
         li('Ingen lyckas på fem försök', mt(r'P(\text{ingen})=0{,}65^5\approx0{,}116')),
         li(MINST, mt(r'1-0{,}65^5\approx0{,}884=88{,}4\,\%'))]
    b = [li(r'Ingen lyckas på \(n\) försök', mt(r'P(\text{ingen})=0{,}65^n')),
         li(MINST, mt(r'P(\text{minst en})=1-0{,}65^n'))]
    return flerdel([('', a, r'\(\approx0{,}884\), alltså \(88{,}4\,\%\)',
                     'Räkna först sannolikheten att alla fem försöken misslyckas.', ''),
                    ('', b, r'\(1-0{,}65^n\)', r'Hur skrev du ”ingen lyckas” för fem försök? Byt 5 mot \(n\).', '')])


def u_5_261(g):
    har(g, 'Träffsannolikheten är 35 % i vart och ett av två oberoende försök.')
    lika(g['rättSvar'], [0.5775, 0.455, 0.1225])
    a = [li('Ingen träff: två missar', mt(r'P(\text{två missar})=0{,}65^2=0{,}4225')),
         li(MINST, mt(r'1-0{,}4225=0{,}5775'))]
    b = [li('Exakt en träff: träff–miss eller miss–träff',
            al(r'P(\text{T, M})=0{,}35\cdot0{,}65=0{,}2275', r'P(\text{M, T})=0{,}65\cdot0{,}35=0{,}2275')),
         li('Lägg ihop de två ordningarna', mt(r'0{,}2275+0{,}2275=0{,}455'))]
    c = [li('Två träffar', mt(r'P(\text{två träffar})=0{,}35^2=0{,}1225')),
         li('Minst en träff = exakt en träff eller två träffar', mt(r'0{,}455+0{,}1225=0{,}5775'),
            p('Skillnaden mellan a och b är just fallet med två träffar.'))]
    return flerdel([('', a, '0,5775', 'Motsatsen till minst en träff är två missar.', ''),
                    ('', b, '0,455', 'Den enda träffen kan komma i första eller andra försöket.', ''),
                    ('', c, '0,1225', 'Vilket fall ingår i ”minst en träff” men inte i ”exakt en träff”?', '')])


# --- Flerval om minst en ------------------------------------------------------------------------------------------

def u_5_256(g):
    har(g, 'Vilket uttryck ger sannolikheten för minst en träff?')
    steg = [li('Ingen träff: fyra missar', p('En miss har sannolikheten \\(1-0{,}25=0{,}75\\).'),
               mt(r'P(\text{fyra missar})=0{,}75^4')),
            li(MINST, mt(r'P(\text{minst en träff})=1-0{,}75^4'))]
    return enkel(steg, r'\(1-0{,}75^4\)')


def u_5_257(g):
    har(g, 'Noah säger:')
    steg = [li(MINST, mt(r'1-0{,}70^2=1-0{,}49=0{,}51=51\,\%')),
            li('Var kommer 60 % ifrån?', p('Summan 30 % + 30 % räknar fallet med träff i båda försöken två gånger, en gång '
                                           r'i varje term. Det fallet har sannolikheten \(0{,}3^2=9\,\%\), och '
                                           r'\(60\,\%-9\,\%=51\,\%\).'))]
    return enkel(steg, 'Rätt sannolikhet är 51 %, eftersom två träffar annars räknas dubbelt i summan 60 %.')


def u_5_258(g):
    har(g, 'Alva uppskattar sannolikheten för minst en träff')
    steg = [li('Ingen träff: fem missar', mt(r'P(\text{fem missar})=0{,}95^5\approx0{,}7738')),
            li(MINST, mt(r'1-0{,}7738\approx0{,}2262=22{,}6\,\%')),
            li('Varför blir 25 % för mycket?', p('Summan 5 · 5 % räknar utfall med två eller flera träffar flera gånger.'))]
    return enkel(steg, 'Den exakta sannolikheten är cirka 22,6 %, eftersom summan 25 % dubbelräknar utfall där flera '
                       'träffar inträffar.')


# --- Okänd sannolikhet --------------------------------------------------------------------------------------------

def u_5_255(g):
    har(g, 'Sannolikheten för minst en träff är 36 %.')
    lika(g['rättSvar'], 0.2)
    steg = [li(MINST, mt(r'1-(1-p)^2=0{,}36')),
            li('Lös ut sannolikheten för två missar', mt(r'(1-p)^2=0{,}64')),
            li('Dra roten ur, sannolikheten är positiv', al(r'1-p=\sqrt{0{,}64}=0{,}8', r'p=0{,}2')),
            li('Kontroll', mt(r'1-0{,}8^2=1-0{,}64=0{,}36'))]
    return enkel(steg, r'\(p=0{,}2\)')


def u_5_259(g):
    har(g, 'Sannolikheten för minst en träff är 78,4 %.')
    lika(g['rättSvar'], 0.4)
    steg = [li(MINST, mt(r'1-(1-p)^3=0{,}784')),
            li('Lös ut sannolikheten för tre missar', mt(r'(1-p)^3=0{,}216')),
            li('Vilket tal upphöjt till 3 är 0,216?', al(r'0{,}6^3=0{,}216', r'1-p=0{,}6', r'p=0{,}4'))]
    return enkel(steg, r'\(p=0{,}4\)')


def u_5_147(g):
    har(g, 'När två detaljer kontrolleras är sannolikheten att minst en är defekt 0,19.')
    lika(g['rättSvar'], [0.1, 22])
    a = [li(MINST, mt(r'1-(1-p)^2=0{,}19')),
         li('Lös ut sannolikheten för två hela detaljer', mt(r'(1-p)^2=0{,}81')),
         li('Dra roten ur, sannolikheten är positiv', al(r'1-p=\sqrt{0{,}81}=0{,}9', r'p=0{,}1'))]
    b = [li(MINST, p(r'Med \(n\) detaljer är \(P(\text{minst en defekt})=1-0{,}9^n\). Den ska vara minst 0,90, så '
                     r'\(0{,}9^n\) får vara högst 0,10.')),
         li(r'Pröva värden på \(n\) med miniräknare', al(r'0{,}9^{21}\approx0{,}109', r'0{,}9^{22}\approx0{,}098')),
         li('Minsta antal som räcker', p(r'21 detaljer ger \(1-0{,}109=0{,}891\), som är för lite. 22 detaljer ger '
                                         r'\(1-0{,}098=0{,}902\).'))]
    return flerdel([('', a, r'\(p=0{,}1\)', r'Uttryck sannolikheten att ingen av två detaljer är defekt med hjälp av \(p\).', ''),
                    ('', b, '22 detaljer', r'Skriv sannolikheten för ingen defekt bland \(n\) detaljer och pröva olika \(n\).', '')])


# --- Hur många försök? --------------------------------------------------------------------------------------------

def u_5_162(g):
    har(g, 'Hur många kontroller behövs minst')
    lika(g['rättSvar'], '21')
    steg = [li('En kontroll missar felet', mt(r'1-0{,}20=0{,}80')),
            li(MINST, p(r'Efter \(n\) kontroller är \(P(\text{minst en upptäckt})=1-0{,}8^n\). Den ska vara minst 0,99, så '
                        r'\(0{,}8^n\) får vara högst 0,01.')),
            li(r'Pröva värden på \(n\) med miniräknare', al(r'0{,}8^{20}\approx0{,}0115', r'0{,}8^{21}\approx0{,}0092')),
            li('Minsta antal som räcker', p(r'20 kontroller ger \(1-0{,}0115=0{,}9885\), som är för lite. 21 kontroller ger '
                                            r'\(1-0{,}0092=0{,}9908\).'))]
    return enkel(steg, 'Minst 21 kontroller', r'Skriv sannolikheten att alla \(n\) kontroller missar felet. Pröva sedan olika '
                                              r'\(n\) med miniräknaren.')


def u_5_260(g):
    har(g, 'Hur många försök behövs minst för att sannolikheten för minst en träff ska överstiga 50 %?')
    steg = [li(MINST, p(r'Efter \(n\) försök är \(P(\text{minst en träff})=1-0{,}85^n\).')),
            li(r'Pröva värden på \(n\) med miniräknare', al(r'n=4:\ 1-0{,}85^4\approx0{,}478', r'n=5:\ 1-0{,}85^5\approx0{,}556')),
            li('Minsta antal som räcker', p('Fyra försök ger under 50 %, fem försök ger över 50 %.'))]
    return enkel(steg, '5 försök')


def u_5_572(g):
    har(g, 'Hur många gånger måste man minst kasta en tärning')
    steg = [li(MINST, p(r'Efter \(n\) kast är \(P(\text{minst en sexa})=1-\left(\frac56\right)^n\). Den ska vara större än '
                        r'0,90, så \(\left(\frac56\right)^n\) ska vara mindre än 0,10.')),
            li(r'Pröva värden på \(n\) med miniräknare',
               al(r'n=12:\ \left(\frac56\right)^{12}\approx0{,}112', r'n=13:\ \left(\frac56\right)^{13}\approx0{,}093')),
            li('Minsta antal som räcker', p('Tolv kast räcker inte, men tretton gör det.'))]
    return enkel(steg, '13 kast')


ANDRINGAR = andringar(globals())


def med_format(fn):
    """Bråksvar får formatet sannolikhet, så att rätt avrundade decimaltal och procent också godtas."""
    def ny(g):
        d = fn(g)
        r = d.get('rättSvar', g.get('rättSvar'))
        if isinstance(r, str) and re.fullmatch(r'\d+/\d+', r):
            d['svarFormat'] = 'sannolikhet'
        if g.get('kgInstruktion') == 'Svara i bråkform.' and 'kgInstruktion' not in d:
            d['kgInstruktion'] = None
        return d
    return ny


ANDRINGAR = {k: med_format(f) for k, f in ANDRINGAR.items()}

if __name__ == '__main__':
    nara(1 - 0.97 ** 5, 0.14127, 1e-4)
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
