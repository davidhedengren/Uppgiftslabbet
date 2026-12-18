"""Fy2, temperaturstrålning. Torrkör först, skriv med --skriv."""
import sys
from a_uppgifter_hjalp import li, mt, p
from fas5_hjalp import andringar, enkel, har, kor


def wien(divisor):
    # nm och K. Alternativa tabellvärden för Wiens konstant.
    return dict(rättSvar=2.898e6/divisor, svarTabell=[[2.90e6/divisor, 2.897771955e6/divisor]],
                svarVardesiffror=3, tolerans=0.5)


def u_4_68(g):
    har(g, '4500 K')
    return enkel([
        li(r'Wiens förskjutningslag \(\lambda_{\max}T=b\)',
           mt(r'\lambda_{\max}=\frac{2{,}898\cdot10^{-3}}{4500}\,\mathrm m')),
        li('Från meter till nanometer',
           mt(r'6{,}44\cdot10^{-7}\,\mathrm m=644\,\mathrm{nm}'))],
        '644 nm.', 'Vilken lag kopplar temperaturen till läget för toppen i ett spektrum?',
        'En röd jättestjärna har yttemperaturen 4 500 K. Vid vilken våglängd har stjärnans spektrum sin topp om stjärnan strålar som en svartkropp?',
        **wien(4500))


def u_4_69(g):
    har(g, '7200 K')
    return enkel([
        li(r'Wiens förskjutningslag \(\lambda_1 T_1=\lambda_2 T_2\)',
           p('Den varmare stjärnan har sin topp vid en kortare våglängd.')),
        li('Temperaturerna ger förhållandet mellan våglängderna',
           mt(r'\lambda_2=604\cdot\frac{4800}{7200}\,\mathrm{nm}'))],
        '403 nm.', 'Vad händer med våglängden om temperaturen ökar och produkten av de två är konstant?',
        'Två stjärnor strålar som svartkroppar. Den ena har yttemperaturen 4 800 K och ett strålningsmaximum vid 604 nm. Vid vilken våglängd ligger maximum för den andra stjärnan som har yttemperaturen 7 200 K?',
        typ='jämföra toppvåglängder för två stjärnor', rättSvar=604*4800/7200, tolerans=1, svarVardesiffror=3, svarTabell=[[b/7200 for b in (2.898e6,2.90e6,2.897771955e6)]])


def u_4_321(g):
    har(g, '5800 K')
    return enkel([
        li('Solen som svartkropp',
           p(r'Enligt Wiens förskjutningslag är \(\lambda_{\max}=b/T\).'),
           mt(r'\lambda_{\max}=\frac{2{,}898\cdot10^{-3}}{5800}\,\mathrm m')),
        li('Toppen ligger i det synliga området',
           mt(r'\lambda_{\max}\approx 5{,}00\cdot10^{-7}\,\mathrm m'))],
        '500 nm.', 'Sök våglängden för solspektrumets topp. Vilken konstant i formelsamlingen har enheten meter gånger kelvin?',
        'Modellera solen som en svartkropp med yttemperaturen 5 800 K. Vid vilken våglängd är solens utstrålade effekt per våglängdsintervall störst?',
        **wien(5800))


def u_4_349(g):
    har(g, '5800 K')
    return enkel([
        li('Våglängden för strålningsmaximum',
           mt(r'966\,\mathrm{nm}=9{,}66\cdot10^{-7}\,\mathrm m')),
        li(r'Temperaturen ur Wiens förskjutningslag',
           mt(r'T=\frac{b}{\lambda_{\max}}'),
           mt(r'=\frac{2{,}898\cdot10^{-3}}{9{,}66\cdot10^{-7}}\,\mathrm K'))],
        '3 000 K.', 'Börja med att uttrycka våglängden i meter. Vilken storhet ska du lösa ut ur Wiens lag?',
        'En spektrometer visar att strålningen från en svartkropp har sitt maximum vid våglängden 966 nm. Vilken temperatur har svartkroppen?',
        typ='bestämma temperaturen ur en uppmätt toppvåglängd', svarEnhet='K', **wien(966))


def u_4_350(g):
    har(g, '3200 K')
    return enkel([
        li('Glödtrådens strålningsmaximum enligt Wiens förskjutningslag',
           mt(r'\lambda_{\max}=\frac{b}{T}'),
           mt(r'=\frac{2{,}898\cdot10^{-3}}{3200}\,\mathrm m')),
        li('Toppen ligger i det infraröda området',
           mt(r'\lambda_{\max}\approx9{,}06\cdot10^{-7}\,\mathrm m'))],
        '906 nm.', 'En lampa avger också strålning som ögat inte ser. Använd glödtrådens temperatur för att hitta toppen i hela spektrumet.',
        'Glödtråden i en studiolampa har temperaturen 3 200 K. Anta att glödtråden strålar som en svartkropp. Beräkna våglängden för strålningsmaximum.',
        **wien(3200))


def u_4_351(g):
    har(g, '10000 K')
    return enkel([
        li('Temperaturökningen i kelvin', mt(r'T_2=1{,}25\,T_1')),
        li('Våglängden enligt Wiens förskjutningslag',
           p('Produkten av toppvåglängd och absolut temperatur är konstant.'),
           mt(r'\lambda_2=\frac{\lambda_1}{1{,}25}=\frac{580}{1{,}25}\,\mathrm{nm}'))],
        '464 nm.', 'Skriv den nya temperaturen som en faktor gånger den gamla. Hur påverkar faktorn toppvåglängden?',
        'Strålningen från en svartkropp har sitt maximum vid 580 nm. Temperaturen i kelvin höjs med 25 %. Vid vilken våglängd ligger maximum efter uppvärmningen?',
        typ='bestämma toppvåglängden efter en procentuell temperaturökning',
        rättSvar=464, tolerans=0.5, svarVardesiffror=3)


def u_4_352(g):
    har(g, '450 K')
    return enkel([
        li('Utstrålad effekt per area enligt Stefan–Boltzmanns lag',
           mt(r'\frac{P}{A}=\sigma T^4')),
        li('Väggens absoluta temperatur',
           mt(r'\frac{P}{A}=5{,}67\cdot10^{-8}\cdot450^4\,\mathrm{W/m^2}'),
           mt(r'\approx 2325\,\mathrm{W/m^2}'))],
        '2 300 W/m².', 'Utgå från Stefan–Boltzmanns lag. Hur kan du få effekten per kvadratmeter utan att känna till väggens area?',
        'En ugns innervägg håller temperaturen 450 K. Hur stor effekt strålar väggen ut per kvadratmeter om den fungerar som en svartkropp?',
        svarVardesiffror=2, svarTabell=[[5.67e-8*450**4]])


def u_4_353(g):
    har(g, '900 K')
    return enkel([
        li('Stefan–Boltzmanns lag för samma yta',
           p('Effekten per kvadratmeter är proportionell mot den absoluta temperaturen upphöjd till fyra.')),
        li('Temperaturkvoten upphöjd till fyra',
           mt(r'\frac{P_2}{A}=7{,}35\cdot\left(\frac{900}{600}\right)^4\,\mathrm{kW/m^2}'),
           mt(r'\approx37{,}21\,\mathrm{kW/m^2}'))],
        '37,2 kW/m².', 'Börja med förhållandet mellan temperaturerna. Vilken exponent har temperaturen i Stefan–Boltzmanns lag?',
        'En svartkropp strålar ut 7,35 kW per kvadratmeter vid 600 K. Hur stor effekt strålar den ut per kvadratmeter när temperaturen har stigit till 900 K?',
        typ='bestämma utstrålad effekt per area med en temperaturkvot',
        rättSvar=7.35*1.5**4, svarEnhet='kW/m²', tolerans=0.05, svarVardesiffror=3,
        svarTabell=[[sigma*900**4/1000 for sigma in (5.67e-8,5.670374419e-8)]])


if __name__ == '__main__':
    kor('uppgifter2.js', 'temperaturstralning', andringar(globals()), '--skriv' in sys.argv)
