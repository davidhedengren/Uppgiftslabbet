r"""Delfrågor som presenterade samma föremål en gång till pekar nu tillbaka på det (kvalitetslyftet fas 5, omgång 23, 2026-12-22). Idempotent.

  python -X utf8 tools/delfragor-samma-foremal-2026-12-22.py [--skriv]
"""
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# (kurs, id, del, [(gammalt, nytt) i delfrågans text])
FRAGOR = [
    ('fy1', '5.152', 'a', [('2,5 liter vatten faller 1,8 m. Hur mycket lägesenergi förlorar vattnet?', 'Hur mycket lägesenergi förlorar vattnet varje sekund?')]),
    ('fy1', '6.42', 'b', [('Hur många gånger behöver pumpkolven tryckas ned 25 cm för att bilen ska höjas 15 cm?', 'Hur många gånger behöver pumpkolven tryckas ned för att bilen ska komma så högt?')]),
    ('fy1', '6.65', 'b', [('Vattnet i en sjö har densiteten 998 kg/m³. Lufttrycket vid ytan är 101,3 kPa. På vilket djup är det totala trycket tre gånger lufttrycket vid ytan?', 'På vilket djup i en sjö är det totala trycket tre gånger så stort som lufttrycket?')]),
    ('fy1', '6.107', 'b', [(' Lufttrycket vid ytan är också 101,3 kPa.', '')]),
    ('fy1', '7.36', 'b', [('Luften i bastun har massan 14,4 kg och värms 60 K.', 'Luften har massan 14,4 kg.')]),
    ('fy1', '6.88', 'a', [('En instängd gas har volymen', 'Gasen har volymen')]),
    ('fy1', '6.88', 'c', [('En instängd gas har volymen', 'Gasen har volymen'), (' Trycken är absoluta.', '')]),
    ('fy1', '6.95', 'c', [('Trycket under en klack är 5,401 MPa. Under en elefants fötter är trycket 491 kPa. Hur många gånger större är trycket under klacken än under elefantens fötter?',
                           'Trycket är 5,401 MPa under klacken och 491 kPa under elefantens fötter. Hur många gånger så stort är trycket under klacken som under elefantens fötter?')]),
    ('fy1', '8.21', 'c', [('Kraften mellan två laddade kulor är 0,24 mN när avståndet är 3,0 cm.', 'Kraften mellan kulorna är 0,24 mN.')]),
    ('fy1', '8.28', 'c', [('En tråd har resistansen', 'Tråden har resistansen')]),
    ('fy1', '8.61', 'b', [('En tråd har resistansen', 'Tråden har resistansen')]),
    ('fy1', '8.58', 'c', [('En positiv laddning q uppfyller', 'Varje kula har den positiva laddningen q, där')]),
    ('fy1', '8.58', 'd', [('En kula har laddningen +14 nC. Hur många elektroner saknas jämfört med en oladdad kula?', 'Varje kula har laddningen +14 nC. Hur många elektroner saknas på en av kulorna, jämfört med när den är oladdad?')]),
    ('fy1', '8.67', 'c', [('Två metallkulor har vardera laddningen +4,0 µC. Dras kulorna mot varandra eller stöter de bort varandra?', 'Efter kontakten har kulorna laddningen +4,0 µC var. Dras de mot varandra eller stöter de bort varandra?')]),
    ('fy1', '8.84', 'c', [('En lampa med resistansen 6,0 Ω är seriekopplad med en kabel som har resistansen 0,516 Ω. Spänningskällan ger 12 V.', 'Lampan har resistansen 6,0 Ω och är seriekopplad med kabeln, som har resistansen 0,516 Ω.')]),
    ('fy1', '8.124', 'c', [('Spänningen över en krets är', 'Spänningen över kretsen är')]),
    ('fy1', '8.159', 'c', [('Två laddade partiklar påverkar varandra med kraften', 'Partiklarna påverkar varandra med kraften'), ('Avståndet mellan dem fördubblas. Hur stor blir kraften när avståndet fördubblas?', 'Hur stor blir kraften om avståndet fördubblas?')]),
    ('fy1', '8.161', 'c', [('Efter kontakten har två kulor laddningen +5,0 µC vardera. Hur stor är kraften efter kontakten?', 'Efter kontakten har kulorna laddningen +5,0 µC var. Hur stor är kraften mellan dem då?')]),
    ('fy1', '8.163', 'c', [('Ett batteri har ems', 'Batteriet har ems')]),
    ('fy1', '8.170', 'c', [('Den elektriska kraften på en kula är', 'Den elektriska kraften på kulan är')]),
    ('fy1', '9.3', 'c', [('Ett preparat med jod-131 får inget mer jod.', 'Inget nytt jod-131 tillförs.')]),
    ('fy1', '9.31', 'c', [('En deuteriumkärna har massdefekten', 'Deuteriumatomens kärna har massdefekten')]),
    ('fy1', '9.31', 'd', [('En deuteriumkärna har 2 nukleoner', 'Deuteriumatomens kärna har 2 nukleoner')]),
    ('fy1', '9.35', 'a', [('En atom har 2 protoner, 2 neutroner och atommassan 4,002602 u.', 'Helium-4 har 2 protoner och 2 neutroner.')]),
    ('fy1', '9.35', 'b', [('En atom har 92 protoner, 146 neutroner och atommassan 238,050788 u.', 'Uran-238 har 92 protoner och 146 neutroner.')]),
    ('fy1', '9.66', 'b', [('En järnkärnas massa uppskattas till 55,935 u och volymen är', 'Kärnans volym är')]),
    ('fy1', '9.66', 'c', [('En järnkärna har densiteten', 'Järnkärnan har densiteten'), ('Hur många gånger större är kärnans densitet?', 'Hur många gånger så stor är den som densiteten hos vanligt järn?')]),
    ('fy1', '9.69', 'c', [('Vid ett radioaktivt sönderfall frigörs energi.', 'Vid sönderfallet frigörs energi.')]),
    ('fy1', '9.95', 'c', [('Gamma och alfa ger samma absorberade dos i en vävnad. Varför kan alfa ge större', 'Den absorberade dosen är lika stor i båda fallen. Varför kan alfa ändå ge större')]),
    ('fy1', '8.436', 'b', [('En kabel har två delar i serie: en koppardel på 0,0552 Ω och en aluminiumdel på 0,0877 Ω. Hur stor spänning ligger över aluminiumdelen?', 'Koppardelen har resistansen 0,0552 Ω och aluminiumdelen 0,0877 Ω. Hur stor är spänningen över aluminiumdelen?')]),
    ('fy1', '8.449', 'b', [('Ett batteri kan ge 660 Wh. Två strålkastare använder 36 W vardera. Hur länge kan de lysa med denna energi?', 'Batteriet kan ge energin 660 Wh. Hur länge räcker den till strålkastarna?')]),
    ('fy1', '8.452', 'b', [('Ett batteri med massan 15 g tar upp värmen 221 J. Dess specifika värmekapacitet är 975 J/(kg·°C). Hur mycket ökar temperaturen?', 'Batteriet tar upp värmen 221 J. Hur mycket ökar batteriets temperatur?')]),
    ('fy1', '8.445', 'a', [('Hur mycket energi använder den?', 'Hur mycket energi använder torktumlaren?')]),
    ('fy1', '8.445', 'b', [('Hur länge kan den användas med energin 9,9 MJ?', 'Hur länge kan datorn användas med energin 9,9 MJ?')]),
    ('fy1', '8.409', 'b', [('Ett batteri har ems 9,0 V och inre resistans 2,0 Ω. Två yttre resistorer på 10,9 Ω och 30 Ω är parallellkopplade. Bestäm polspänningen.', 'Den anslutna resistorn har resistansen 10,9 Ω. En resistor på 30 Ω kopplas parallellt med den. Bestäm den nya polspänningen.')]),
    ('fy1', '8.461', 'a', [('Ωm och strömmen 18 A.', 'Ωm.')]),
    ('fy1', '8.461', 'b', [('I en kabel blir 18,5 W värme. Den används under 360 timmar.', 'I kabeln blir 18,5 W värme. Den används under 360 timmar.')]),
    ('fy1', '8.446', 'c', [('Varje blixt ger 4,7 GJ och det sker 45 blixtar per sekund.', 'Varje blixt ger energin 4,7 GJ.')]),
    ('fy1', '8.94', 'b', [('Ett lampbyte sparar', 'Bytet sparar')]),
    ('fy1', '5.552', 'd', [('En hiss utan motvikt har en korg med massan 900 kg.', 'En hiss har en korg med massan 900 kg.')]),
    ('fy1', '9.389', 'c', [('En kärna har massdefekten', 'Kärnan har massdefekten')]),
    ('fy1', '9.394', 'b', [('En kärna har 6 nukleoner', 'Kärnan har 6 nukleoner')]),
    ('fy1', '9.395', 'b', [('En kärna har 206 nukleoner', 'Kärnan har 206 nukleoner')]),
    ('fy1', '9.411', 'b', [('En reserv innehåller', 'Reserven innehåller')]),
    ('fy1', '9.345', 'c', [('Ett prov har', 'Provet har')]),
    ('fy1', '9.359', 'b', [('En källa har aktiviteten 622 Bq. Hur stor blir värmeeffekten om all denna energi blir värme?', 'Tallriken har aktiviteten 622 Bq. Hur stor blir värmeeffekten om all energi från sönderfallen blir värme?')]),
    ('fy1', '9.360', 'b', [('En källa har aktiviteten', 'Värmekällan har aktiviteten'), ('om all denna energi blir värme?', 'om all energi från sönderfallen blir värme?')]),
    ('fy1', '9.380', 'b', [('En tumör har massan 0,15 kg och får dosen 14 Gy. Hur mycket strålningsenergi absorberar den?', 'Dosen är 14 Gy. Hur mycket strålningsenergi absorberar den andra tumören?')]),
    ('fy1', '9.385', 'c', [('En tumör behöver absorbera energin 0,257 J. Alla protonerna tas upp i tumören. Hur lång tid behövs?', 'Tumören behöver absorbera energin 0,257 J. Hur lång tid behöver den bestrålas?')]),
    ('fy1', '6.443', 'a', [('Övertrycket i en ven, ett blodkärl, är', 'Övertrycket i en ven är')]),
    ('fy1', '6.443', 'b', [('En droppvätska med densiteten 1,02 g/cm³ har sin yta 0,610 m över en ven, ett blodkärl.', 'Droppvätskan har sin yta 0,610 m över en ven.')]),
    ('fy1', '6.469', 'a', [('En metallbit hänger i en kraftmätare. Mätaren visar 0,624 N i luft och 0,544 N när föremålet är helt under vatten. Vilken densitet har föremålet?', 'För en metallbit visar mätaren 0,624 N i luft och 0,544 N i vatten. Vilken densitet har metallbiten?')]),
    ('fy1', '6.469', 'b', [('En månsten hänger i en kraftmätare. Mätaren visar 91,1 N i luft och 60,1 N när föremålet är helt under vatten. Vilken densitet har föremålet?', 'För en månsten visar mätaren 91,1 N i luft och 60,1 N i vatten. Vilken densitet har månstenen?')]),
    ('fy1', '6.469', 'c', [('En krona hänger i en kraftmätare. Mätaren visar 144 N i luft och 132 N när föremålet är helt under vatten. Vilken densitet har föremålet?', 'För en krona visar mätaren 144 N i luft och 132 N i vatten. Vilken densitet har kronan?')]),
    ('fy1', '6.470', 'a', [('Ett stålblock med massan 18 ton lyfts med konstant fart helt under vatten.', 'Stålblocket har massan 18 ton och är helt under vatten.')]),
    ('fy1', '6.470', 'b', [('En staty med massan 70 kg och volymen 30 liter lyfts med konstant fart helt under vatten.', 'Statyn har massan 70 kg och volymen 30 liter och är helt under vatten.')]),
    ('fy1', '6.470', 'c', [('En staty med massan 70 kg hänger stilla i en vajer ovanför vattenytan.', 'Statyn har massan 70 kg. Den hänger stilla i vajern ovanför vattenytan.')]),
    ('fy1', '6.496', 'a', [('Ett föremål hänger stilla i en kraftmätare. Mätaren visar 300 N i luft och 200 N när föremålet är helt under alkohol med densiteten 700 kg/m³. Vilken densitet har föremålet?', 'För en sten visar mätaren 300 N i luft och 200 N i alkohol med densiteten 700 kg/m³. Vilken densitet har stenen?')]),
    ('fy1', '6.496', 'b', [('En kloss hänger stilla i en kraftmätare. Mätaren visar 300 N i luft, 265 N när klossen är helt under vatten och 275 N helt under olja.', 'För en kloss visar mätaren 300 N i luft, 265 N i vatten och 275 N i olja.')]),
    ('fy1', '6.496', 'c', [('En kula hänger stilla i en kraftmätare. Mätaren visar 15,2 N när kulan är helt under etanol och 13,7 N helt under vatten.', 'För en kula visar mätaren 15,2 N i etanol och 13,7 N i vatten.')]),
    ('fy1', '5.523', 'b', [('En kraft på 140 N i rörelseriktningen uträttar arbetet 462 J. Hur långt flyttas föremålet?', 'En annan gång är kraften 140 N och arbetet 462 J. Hur långt flyttas kärran då?')]),
    ('fy1', '5.523', 'c', [('En kraft i rörelseriktningen uträttar arbetet 462 J på 1,8 m. Hur stor är kraften?', 'En annan gång flyttas kärran 1,8 m och arbetet är 462 J. Hur stor är kraften då?')]),
    ('fy1', '5.423', 'b', [('En astronaut rör sig rakt mot ett rymdskepp med farten', 'Därefter rör sig astronauten rakt mot skeppet med farten')]),
    ('fy1', '5.426', 'b', [('Två skridskoåkare glider tillsammans med farten 0,167 m/s. Hur lång tid tar det innan de stannar?', 'Direkt efter krocken är åkarnas fart 0,167 m/s. Hur lång tid tar det innan de stannar?')]),
    ('fy1', '8.486', 'b', [('En plastkula med massan 2,0 g påverkas av en elektrisk kraft på 0,056 N. Hur många gånger större är den elektriska kraften än tyngdkraften?', 'Den elektriska kraften på varje kula är 0,056 N. Hur många gånger så stor är den som tyngdkraften på kulan?')]),
    ('fy1', '8.488', 'b', [('Två kulor har tillsammans +25 nC. Den större av deras laddningar är +15 nC. Hur stor är den mindre laddningen?', 'Den större av kulornas laddningar är +15 nC. Hur stor är den mindre?')]),
    ('fy2', '4.487', 'b', [('Hur många fotoner innehåller en puls?', 'Hur många fotoner är det?')]),
    ('ma1', '2.149', 'b', [('Vem får högst lön vid en försäljning större än cirka 23 333 kr?</p><p><em>De två lönerna är lika vid en försäljning på cirka 23 333 kr.</em>', 'De två lönerna är lika vid en försäljning på cirka 23\u00a0333 kr. Vem får högst lön om försäljningen är större än så?')]),
    ('matf1', '2.629', 'c', [('Ett träd har 1 093 grenar. Hur många blommor har det?', 'Ett visst år har trädet 1 093 grenar. Hur många blommor har det då?')]),
    ('mato2', '4.131', 'b', [('Ett polynom med reella koefficienter har rötterna \\(2+3i\\) och \\(2-3i\\). Bilda', 'Polynomet har också roten \\(2-3i\\). Bilda')]),
]
# samma byten i delfrågans facit och, där det står, i kortets
FACIT = [
    ('fy1', '7.36', 'b', [('Luftens massa är 1,2 · 12 = 14,4 kg.', 'Luftens massa är 14,4 kg.')]),
    ('fy1', '2.12', 'b', [('I detta kort är 19,8 bildpunkter per mm det givna värdet. En bildpunkt', 'Skärmen har 19,8 bildpunkter per mm. En bildpunkt')]),
    ('fy1', '8.3', 'b', [('Kortet ger både spänning och ström.', 'Både spänningen och strömmen är givna.')]),
    ('fy1', '8.97', 'c', [('Kortet ger redan det totala energibehovet 20,5 kWh per 100 km.', 'Det totala energibehovet är 20,5 kWh per 100 km.')]),
    ('fy1', '8.446', 'c', [('Kortet ger energin 4,7 GJ per blixt.', 'Varje blixt ger energin 4,7 GJ.')]),
    ('fy1', '5.16', 'b', [('</strong> 3,35.</p>', '</strong> 3,35. Rörelsemängden är alltså 3,35 · 10⁻²¹ kg·m/s.</p>')]),
]

INSTRUKTION = {('6.65', 'b'): 'Vattnets densitet är 998 kg/m³.'}


def sp(s):
    return s.replace('\u00a0', ' ').replace('\u202f', ' ')


def byt(s, a, b):
    ut, i, plan = [], 0, sp(s)
    while (j := plan.find(sp(a), i)) >= 0:
        ut += [s[i:j], b]
        i = j + len(a)
    return ''.join(ut) + s[i:]


def main():
    kurser, varn = {}, []
    for lista, falt in ((FRAGOR, ('t', 'fraga')), (FACIT, ('s',))):
        for kurs, uid, etikett, par in lista:
            k = kurser.setdefault(kurs, Kortbyte(kurs))
            q = k.nya.get(uid) or k.kopia(uid)
            d = next(x for x in q['spelDelar'] if x['etikett'] == etikett)
            for a, b in par:
                if any(b and sp(b) in sp(str(d.get(f) or '')) and sp(a) not in sp(str(d.get(f) or '')) for f in falt):
                    continue
                n = 0
                for f in falt:
                    if isinstance(d.get(f), str) and sp(a) in sp(d[f]):
                        d[f] = byt(d[f], a, b)
                        n += 1
                if not n and b:
                    varn.append((uid, etikett, a[:90], str(d.get('fraga') or d.get('t') if falt[0] != 's' else d['s'])[-330:]))
            if (uid, etikett) in INSTRUKTION:  # tabellvärdet stod i frågetexten; nu står det i rutan
                d['kgInstruktion'] = INSTRUKTION[uid, etikett]
            k.byt(q)
    return kurser, varn


if __name__ == '__main__':
    kurser, varningar = main()
    for v in varningar:
        print(v)
    if varningar and '--skriv' in sys.argv:
        sys.exit('avbryter')
    for k in kurser.values():
        k.spara('--skriv' in sys.argv)
