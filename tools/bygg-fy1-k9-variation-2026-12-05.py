"""Fy1 kapitel 9: nya varierade kort i elektromagnetisk strålning, sönderfall och fusion (2026-12-05, omgång 13).

Användaren 2026-12-05: ”fortsätt, men skippa mätnoggrannhet också”. Standardmodellen, medicinska metoder och
strålning–materia fylls inte på. Konstanter (h, c, e, u, elektronmassan, 931,5 MeV/u) står inte i frågor eller
ledtrådar. Svaren har så få värdesiffror att h = 6,63·10⁻³⁴ / 6,626·10⁻³⁴ och c = 3,00·10⁸ / 2,998·10⁸ ger samma
avrundade svar (kontrolleras nedan). Testerna fysik1-stralning, fysik1-sonderfall och fysik1-fusion jämför rättSvar
exakt med oberoende uttryck, så rättSvar lagras oavrundat. Hjälpfunktionerna kommer från
bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_K9_VARIATION_2026-12-05.md.
python tools/bygg-fy1-k9-variation-2026-12-05.py [--skriv]"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
facit, A, NY = NV.facit, NV.A, NV.NY
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL, BP_ = ['procedur'], ['begrepp'], ['procedur', 'problemlösning'], ['begrepp', 'problemlösning']

h, c, e = 6.63e-34, 3e8, 1.602e-19      # värden i facit
H2, C2 = 6.626e-34, 2.998e8            # andra vanliga värden ur formelsamlingen

FE = ('Fotonenergi', None)
SP = ('Det elektromagnetiska spektrumet', None)
BM = ('Beta-minus-sönderfall', 'karnreaktioner__beta_minus_sonderfall')
BMM = ('Beta-minus-sönderfall', 'karnreaktioner__karnreaktioner_massa_och_energi')
BPF = ('Beta-plus-sönderfall, elektroninfångning och gamma', 'karnreaktioner__beta_plus_sonderfall')
FU = ('Fusion och energi', 'fusion__fusion_och_energi')

CFL = r'Vågekvationen: \(c=f\lambda\)'
EHF = r'Fotonens energi: \(E=hf=\dfrac{hc}{\lambda}\)'
EV = r'Elektronvolt: \(1\ \mathrm{eV}=1{,}602\cdot10^{-19}\ \mathrm J\)'
EMC = r'Massa och energi: \(E=mc^2\)'
UMEV = r'Massa och energi: \(E=\Delta m\cdot931{,}5\ \mathrm{MeV/u}\)'
DM = r'Massminskning: \(\Delta m=m_{\text{före}}-m_{\text{efter}}\)'
BMI = r'Beta-minus-sönderfall: \(\mathrm n\to\mathrm p+\mathrm e^-+\bar\nu\)'
BPL = r'Beta-plus-sönderfall: \(\mathrm p\to\mathrm n+\mathrm e^++\nu\)'
ECF = r'Elektroninfångning: \(\mathrm p+\mathrm e^-\to\mathrm n+\nu\)'
NAZ = r'Antal neutroner: \(N=A-Z\)'
BEV = r'Bevarade tal: summan av \(A\) och summan av \(Z\) är lika före och efter'
CWAT = 'Vattnets specifika värmekapacitet är 4180 J/(kg·K).'

ROBUST = []

# Givet och sökt (agent/FACITMALL.md) först i facit för flerstegsuppgifterna; läggs in av kort().
GS = {
    '9.716': [r'P_A=P_B', r'\lambda_A=2\lambda_B', r'\text{Sökt: }\dfrac{N_A}{N_B}'],
    '9.726': [r'\text{Fluor-18: }A=18,\quad Z=9', r'\text{Sökt: antalet neutroner i dotterkärnan}'],
    '9.727': [r'\text{Magnesium-27: }A=27,\quad Z=12', r'\text{Sökt: antalet protoner och neutroner i dotterkärnan}'],
    '9.733': [r'\text{Radon-222: }A=222,\quad Z=86', r'\text{tre alfasönderfall och två beta-minus-sönderfall}', r'\text{Sökt: }A\text{ och }Z\text{ för slutkärnan}'],
    '9.708': [r'\lambda=600\ \mathrm{nm}=600\cdot10^{-9}\ \mathrm m', r'E=1{,}0\ \mathrm J', r'\text{Sökt: antalet fotoner }N'],
    '9.709': [r't=0{,}40\ \mathrm{ms}=0{,}40\cdot10^{-3}\ \mathrm s\ \text{(fram och tillbaka)}', r'\text{Sökt: avståndet }d'],
    '9.710': [r'E_{\min}=1{,}1\ \mathrm{eV}', r'\text{Sökt: längsta våglängden }\lambda_{\max}'],
    '9.712': [r'N=3{,}0\cdot10^{16}\ \text{fotoner per sekund}', r'E_{\text{foton}}=4{,}9\ \mathrm{eV}', r'\text{Sökt: effekten }P'],
    '9.713': [r'P=20\ \mathrm W', r'f=900\ \mathrm{MHz}=900\cdot10^{6}\ \mathrm{Hz}', r'\text{Sökt: fotoner per sekund }N'],
    '9.714': [r'P=1{,}0\ \mathrm{mW}=1{,}0\cdot10^{-3}\ \mathrm W', r'N=3{,}0\cdot10^{15}\ \text{fotoner per sekund}', r'\text{Sökt: våglängden }\lambda'],
    '9.715': [r'E_\gamma=1{,}0\ \mathrm{MeV}', r'\lambda_{\text{ljus}}=500\ \mathrm{nm}=500\cdot10^{-9}\ \mathrm m', r'\text{Sökt: }\dfrac{f_\gamma}{f_{\text{ljus}}}'],
    '9.728': [r'E=0{,}156\ \mathrm{MeV}', r'E_{\bar\nu}=0{,}100\ \mathrm{MeV}', r'\text{Sökt: elektronens energi }E_{\mathrm e}'],
    '9.729': [r'm_{\text{före}}=59{,}933822\ \mathrm u\ \text{(kobolt-60)}', r'm_{\text{efter}}=59{,}930786\ \mathrm u\ \text{(nickel-60)}', r'\text{Sökt: frigjord energi }E'],
    '9.731': [r'm_{\text{före}}=40{,}962278\ \mathrm u\ \text{(kalcium-41)}', r'm_{\text{efter}}=40{,}961826\ \mathrm u\ \text{(kalium-41)}', r'\text{Sökt: frigjord energi }E'],
    '9.732': [r'm_{\text{före}}=11{,}011434\ \mathrm u\ \text{(kol-11)}', r'm_{\text{efter}}=11{,}009305\ \mathrm u\ \text{(bor-11)}', r'\text{Sökt: frigjord energi }E'],
    '9.734': [r'm_{\text{före}}=31{,}973907\ \mathrm u,\quad m_{\text{efter}}=31{,}972071\ \mathrm u', r'E_{\mathrm e}=0{,}85\ \mathrm{MeV}', r'\text{Sökt: antineutrinons energi }E_{\bar\nu}'],
    '9.744': [r'\Delta m=4{,}3\cdot10^{9}\ \mathrm{kg}\ \text{varje sekund}', r'\text{Sökt: effekten }P'],
    '9.745': [r'E_{\text{reaktion}}=17{,}6\ \mathrm{MeV}', r'm=1{,}0\ \mathrm{kg},\quad\Delta T=1{,}0\ \mathrm K', r'\text{Sökt: antalet reaktioner }N'],
    '9.746': [r'm_{\text{före}}:\ 6{,}015123\ \mathrm u\ \text{och}\ 1{,}008665\ \mathrm u', r'm_{\text{efter}}:\ 4{,}002603\ \mathrm u\ \text{och}\ 3{,}016049\ \mathrm u', r'\text{Sökt: frigjord energi }E'],
    '9.747': [r'm=1{,}0\ \mathrm{kg}', r'0{,}7\,\%\ \text{av massan blir energi}', r'\text{Sökt: energin }E'],
    '9.748': [r'm_{\text{före}}:\ 3{,}016029\ \mathrm u\ \text{och}\ 4{,}002603\ \mathrm u', r'm_{\text{efter}}=7{,}016929\ \mathrm u', r'\text{Sökt: frigjord energi }E'],
    '9.749': [r'm_{\text{före}}:\ 12{,}000000\ \mathrm u\ \text{och}\ 1{,}007825\ \mathrm u', r'm_{\text{efter}}=13{,}005739\ \mathrm u', r'\text{Sökt: frigjord energi }E'],
    '9.750': [r'P=2{,}0\ \mathrm{GW}=2{,}0\cdot10^{9}\ \mathrm W', r't=24\ \mathrm h=24\cdot3600\ \mathrm s', r'\text{Sökt: massminskningen }m'],
    '9.751': [r'P=500\ \mathrm{MW}=500\cdot10^{6}\ \mathrm W,\quad t=24\cdot3600\ \mathrm s', r'E_{\text{reaktion}}=17{,}6\ \mathrm{MeV},\quad m_{\text{tritium}}=3{,}016049\ \mathrm u', r'\text{Sökt: massan tritium }m'],
    '9.752': [r'P=3{,}85\cdot10^{26}\ \mathrm W', r'm_{\mathrm H}=1{,}007825\ \mathrm u,\quad m_{\mathrm{He}}=4{,}002603\ \mathrm u', r'\text{Sökt: väte som förbrukas varje sekund}'],
    '9.754': [r'\text{fission: }200\ \mathrm{MeV}\ \text{och}\ 236\ \text{nukleoner}', r'\text{fusion: }17{,}6\ \mathrm{MeV}\ \text{och}\ 5\ \text{nukleoner}', r'\text{Sökt: kvoten mellan energierna per nukleon}'],
}


def kort(id_, omr, fam, typ, tn, t, s, hl, formaga, svar=None, alt=None, kg=None, delar=None, rob=None):
    if id_ in GS:
        rad = '\\\\'.join(GS[id_])
        s = s.replace('<ol class="facit-steglista" role="list">', '<ol class="facit-steglista" role="list"><li><p class="facit-rubrik">Givet och sökt</p>'
                      f'<div class="facit-matte">\\[\\begin{{gathered}}{rad}\\end{{gathered}}\\]</div></li>', 1)
    NV.kort(id_, omr, fam[0], fam[1], typ, tn, t, s, hl, formaga, svar=svar, alt=alt, kg=kg, delar=delar)
    u = NY[-1]
    u['kap'] = 9
    if u['familjNyckel'] is None:
        del u['familjNyckel']
    if svar:
        u['rättSvar'] = svar[0]  # oavrundat: testerna jämför exakt
        if svar[2] is None:
            u['rättSvar'] = int(svar[0])
    if delar:
        u['rättSvar'] = [int(d[0]) for d in delar]
        u['tolerans'] = [0] * len(delar)
        del u['svarVardesiffror']
    if rob is not None:
        ROBUST.append((id_, svar[0], rob, svar[2]))


# ======================== Elektromagnetisk strålning ========================
kort('9.700', 'em_stralning', SP, 'trådlös dörrklocka', 1,
     '<p>En trådlös dörrklocka sänder radiovågor med frekvensen 433 MHz. Beräkna våglängden.</p>',
     facit([(CFL + r', lös ut \(\lambda\)', r'$$\lambda=\frac{c}{f}=\frac{3{,}00\cdot10^{8}}{433\cdot10^{6}}\ \mathrm m\approx0{,}69\ \mathrm m')], '0,69 m.'),
     '<p>Radiovågor rör sig med ljusets fart. Gör om MHz till Hz.</p>', P, svar=(c / 433e6, 'm', 2), rob=C2 / 433e6)
kort('9.701', 'em_stralning', SP, 'fjärrkontrollens infraröda strålning', 1,
     '<p>En fjärrkontroll sänder infraröd strålning med våglängden 940 nm. Vilken frekvens har strålningen?</p>',
     facit([(CFL + r', lös ut \(f\)', r'$$f=\frac{c}{\lambda}=\frac{3{,}00\cdot10^{8}}{940\cdot10^{-9}}\ \mathrm{Hz}\approx3{,}2\cdot10^{14}\ \mathrm{Hz}')], '3,2·10¹⁴ Hz.'),
     '<p>Gör om nm till m innan du sätter in.</p>', P, svar=(c / 940e-9, 'Hz', 2), rob=C2 / 940e-9)
kort('9.702', 'em_stralning', SP, 'värmekamera', 1,
     '<p>En värmekamera visar var ett hus läcker värme. Vilken sorts elektromagnetisk strålning registrerar kameran?</p>',
     facit([(r'Strålning från föremål i rumstemperatur: mest kring \(\lambda\approx10\ \mu\mathrm m\)',
             'Väggar, fönster och människor har temperaturer mellan ungefär 0 °C och 40 °C. Vid sådana temperaturer sänds nästan all strålning ut som infraröd strålning, och det är den som kameran registrerar. Varmare ytor strålar mer.')],
           'Infraröd strålning.'),
     '<p>Vilken strålning sänder föremål i rumstemperatur ut?</p>', B,
     alt=[A('Ultraviolett strålning', False, 'UV-strålning sänds ut av mycket heta föremål, till exempel solen, inte av en husvägg.'),
          A('Infraröd strålning', True, 'Rätt. Föremål i rumstemperatur sänder ut infraröd strålning.'),
          A('Röntgenstrålning', False, 'Röntgenstrålning bildas inte av varma väggar.'),
          A('Mikrovågor', False, 'Väggen sänder ut mycket lite mikrovågor. Det mesta är infraröd strålning.')])
kort('9.703', 'em_stralning', FE, 'elektronvolt till joule', 1,
     '<p>En foton har energin 3,0 eV. Hur stor är energin i joule?</p>',
     facit([(EV, r'$$E=3{,}0\cdot1{,}602\cdot10^{-19}\ \mathrm J\approx4{,}8\cdot10^{-19}\ \mathrm J')], '4,8·10⁻¹⁹ J.'),
     '<p>Slå upp hur många joule en elektronvolt är.</p>', P, svar=(3.0 * e, 'J', 2))
kort('9.704', 'em_stralning', FE, 'gatlampans gula ljus', 1,
     '<p>Gatlampor med natrium ger gult ljus med våglängden 589 nm. Hur stor energi har en foton av det ljuset?</p>',
     facit([(EHF, r'$$E=\frac{hc}{\lambda}=\frac{6{,}63\cdot10^{-34}\cdot3{,}00\cdot10^{8}}{589\cdot10^{-9}}\ \mathrm J\approx3{,}4\cdot10^{-19}\ \mathrm J')], '3,4·10⁻¹⁹ J.'),
     '<p>Använd sambandet mellan fotonens energi och våglängden.</p>', P, svar=(h * c / 589e-9, 'J', 2), rob=H2 * C2 / 589e-9)
kort('9.705', 'em_stralning', FE, 'frekvens ur fotonenergi', 1,
     '<p>En foton har energin 4,0·10⁻¹⁹ J. Vilken frekvens har den?</p>',
     facit([(EHF + r', lös ut \(f\)', r'$$f=\frac{E}{h}=\frac{4{,}0\cdot10^{-19}}{6{,}63\cdot10^{-34}}\ \mathrm{Hz}\approx6{,}0\cdot10^{14}\ \mathrm{Hz}')], '6,0·10¹⁴ Hz.'),
     r'<p>Lös ut frekvensen ur \(E=hf\).</p>', P, svar=(4.0e-19 / h, 'Hz', 2), rob=4.0e-19 / H2)
kort('9.706', 'em_stralning', SP, 'solljusets väg till jorden', 1,
     '<p>Avståndet mellan solen och jorden är 1,50·10¹¹ m. Hur lång tid tar det för solljuset att nå jorden?</p>',
     facit([(r'Ljuset rör sig med farten \(c\): \(t=\dfrac{s}{c}\)', r'$$t=\frac{1{,}50\cdot10^{11}}{3{,}00\cdot10^{8}}\ \mathrm s=500\ \mathrm s')],
           '500 s, drygt 8 minuter.'),
     '<p>Ljuset rör sig med konstant fart genom rymden.</p>', P, svar=(1.5e11 / c, 's', 2), rob=1.5e11 / C2)
kort('9.707', 'em_stralning', FE, 'starkare ljus av samma färg', 1,
     '<p>En lampa med grönt ljus ställs om så att den lyser starkare, men färgen är densamma. Vad händer med energin hos varje foton?</p>',
     facit([(EHF, 'Fotonens energi beror bara på frekvensen, alltså på färgen. Samma färg ger samma energi per foton. Att ljuset är starkare betyder att lampan sänder ut fler fotoner varje sekund.')],
           'Energin hos varje foton är oförändrad.'),
     '<p>Vad bestämmer energin hos en foton?</p>', B,
     alt=[A('Den ökar', False, 'Det är antalet fotoner per sekund som ökar, inte energin hos varje foton.'),
          A('Den minskar', False, 'Färgen är densamma, så frekvensen och fotonenergin ändras inte.'),
          A('Den är oförändrad', True, 'Rätt. Samma färg ger samma frekvens och samma fotonenergi.')])
kort('9.708', 'em_stralning', FE, 'antal fotoner i en joule', 2,
     '<p>Hur många fotoner med våglängden 600 nm behövs för att de tillsammans ska ha energin 1,0 J?</p>',
     facit([(EHF, r'$$E_{\text{foton}}=\frac{6{,}63\cdot10^{-34}\cdot3{,}00\cdot10^{8}}{600\cdot10^{-9}}\ \mathrm J\approx3{,}315\cdot10^{-19}\ \mathrm J'),
            (r'Antal fotoner: \(N=\dfrac{E}{E_{\text{foton}}}\)', r'$$N=\frac{1{,}0}{3{,}315\cdot10^{-19}}\approx3{,}0\cdot10^{18}')],
           '3,0·10¹⁸ fotoner.'),
     '<p>Bestäm först energin hos en foton.</p>', PL, svar=(1 / (h * c / 600e-9), None, 2), rob=1 / (H2 * C2 / 600e-9))
kort('9.709', 'em_stralning', SP, 'radar och flygplan', 2,
     '<p>En radar sänder ut en kort puls av radiovågor. Pulsen reflekteras mot ett flygplan och kommer tillbaka till radarn efter 0,40 ms. Hur långt bort är flygplanet?</p>',
     facit([(r'Sträcka vid konstant fart: \(s=ct\)', ['Pulsen går fram och tillbaka, alltså dubbla avståndet.',
                                                      r'$$2d=3{,}00\cdot10^{8}\cdot0{,}40\cdot10^{-3}\ \mathrm m=1{,}2\cdot10^{5}\ \mathrm m']),
            (r'Avståndet är halva sträckan: \(d=\dfrac{s}{2}\)', r'$$d=\frac{1{,}2\cdot10^{5}}{2}\ \mathrm m=6{,}0\cdot10^{4}\ \mathrm m=60\ \mathrm{km}')],
           '60 km.'),
     '<p>Pulsen går både fram och tillbaka.</p>', PL, svar=(c * 0.40e-3 / 2 / 1e3, 'km', 2), rob=C2 * 0.40e-3 / 2 / 1e3)
kort('9.710', 'em_stralning', FE, 'solcell av kisel', 2,
     '<p>En foton måste ha minst energin 1,1 eV för att en solcell av kisel ska ge ström. Vilken är den längsta våglängd ljuset kan ha för att solcellen ska fungera?</p>',
     facit([(EV, r'$$E=1{,}1\cdot1{,}602\cdot10^{-19}\ \mathrm J\approx1{,}762\cdot10^{-19}\ \mathrm J'),
            (EHF + r', lös ut \(\lambda\)', ['Längre våglängd ger mindre energi, så den längsta våglängden hör till den minsta energin.',
                                              r'$$\lambda=\frac{hc}{E}=\frac{6{,}63\cdot10^{-34}\cdot3{,}00\cdot10^{8}}{1{,}762\cdot10^{-19}}\ \mathrm m\approx1{,}1\cdot10^{-6}\ \mathrm m'])],
           '1,1·10⁻⁶ m, alltså ungefär 1100 nm (infraröd strålning).'),
     '<p>Längre våglängd ger mindre energi per foton.</p>', PL, svar=(h * c / (1.1 * e), 'm', 2), rob=H2 * C2 / (1.1 * e))
kort('9.711', 'em_stralning', SP, 'radioteleskop och vätgas', 2,
     '<p>Ett radioteleskop tar emot strålning från vätgas i rymden. Strålningen har våglängden 21 cm. Beräkna frekvensen i MHz.</p>',
     facit([(CFL + r', lös ut \(f\)', r'$$f=\frac{c}{\lambda}=\frac{3{,}00\cdot10^{8}}{0{,}21}\ \mathrm{Hz}\approx1{,}4\cdot10^{9}\ \mathrm{Hz}=1{,}4\cdot10^{3}\ \mathrm{MHz}')],
           '1,4·10³ MHz.'),
     '<p>Gör om våglängden till meter.</p>', P, svar=(c / 0.21 / 1e6, 'MHz', 2), rob=C2 / 0.21 / 1e6)
kort('9.712', 'em_stralning', FE, 'UV-lampans strålningseffekt', 2,
     '<p>En UV-lampa sänder ut 3,0·10¹⁶ fotoner per sekund. Varje foton har energin 4,9 eV. Hur stor strålningseffekt sänder lampan ut?</p>',
     facit([(EV, r'$$E_{\text{foton}}=4{,}9\cdot1{,}602\cdot10^{-19}\ \mathrm J\approx7{,}85\cdot10^{-19}\ \mathrm J'),
            (r'Effekt: \(P=\dfrac{E}{t}\), energin som sänds ut på en sekund', r'$$P=3{,}0\cdot10^{16}\cdot7{,}85\cdot10^{-19}\ \mathrm W\approx0{,}024\ \mathrm W')],
           '0,024 W, alltså 24 mW.'),
     '<p>Effekten är energin som sänds ut varje sekund.</p>', PL, svar=(3.0e16 * 4.9 * e, 'W', 2))
kort('9.713', 'em_stralning', FE, 'fotoner från en mobilmast', 3,
     '<p>En mobilmast sänder ut radiovågor med effekten 20 W och frekvensen 900 MHz. Hur många fotoner sänder masten ut varje sekund?</p>',
     facit([(r'Fotonens energi: \(E=hf\)', r'$$E_{\text{foton}}=6{,}63\cdot10^{-34}\cdot900\cdot10^{6}\ \mathrm J\approx5{,}97\cdot10^{-25}\ \mathrm J'),
            (r'Antal fotoner per sekund: \(N=\dfrac{P}{E_{\text{foton}}}\)', [r'$$N=\frac{20}{5{,}97\cdot10^{-25}}\approx3{,}4\cdot10^{25}',
                                                                              'Varje foton har mycket liten energi, så det krävs väldigt många.'])],
           '3,4·10²⁵ fotoner per sekund.'),
     '<p>Bestäm energin hos en foton och jämför med energin som sänds ut på en sekund.</p>', PL,
     svar=(20 / (h * 900e6), None, 2), rob=20 / (H2 * 900e6))
kort('9.714', 'em_stralning', FE, 'våglängd ur antalet fotoner', 3,
     '<p>En laser har effekten 1,0 mW och sänder ut 3,0·10¹⁵ fotoner per sekund. Vilken våglängd har ljuset?</p>',
     facit([(r'Energi per foton: \(E_{\text{foton}}=\dfrac{P}{N}\)', r'$$E_{\text{foton}}=\frac{1{,}0\cdot10^{-3}}{3{,}0\cdot10^{15}}\ \mathrm J\approx3{,}33\cdot10^{-19}\ \mathrm J'),
            (EHF + r', lös ut \(\lambda\)', r'$$\lambda=\frac{hc}{E}=\frac{6{,}63\cdot10^{-34}\cdot3{,}00\cdot10^{8}}{3{,}33\cdot10^{-19}}\ \mathrm m\approx6{,}0\cdot10^{-7}\ \mathrm m')],
           '6,0·10⁻⁷ m, alltså 600 nm (orange ljus).'),
     '<p>Hur mycket energi har varje foton?</p>', PL, svar=(3.0e15 * h * c / 1.0e-3, 'm', 2), rob=3.0e15 * H2 * C2 / 1.0e-3)
kort('9.715', 'em_stralning', SP, 'gammastrålning jämförd med synligt ljus', 3,
     '<p>En gammafoton har energin 1,0 MeV. Synligt ljus har våglängden 500 nm. Hur många gånger högre frekvens har gammastrålningen än ljuset?</p>',
     facit([(EV, r'$$E=1{,}0\cdot10^{6}\cdot1{,}602\cdot10^{-19}\ \mathrm J=1{,}602\cdot10^{-13}\ \mathrm J'),
            (r'Fotonens energi: \(E=hf\)', r'$$f_\gamma=\frac{E}{h}=\frac{1{,}602\cdot10^{-13}}{6{,}63\cdot10^{-34}}\ \mathrm{Hz}\approx2{,}42\cdot10^{20}\ \mathrm{Hz}'),
            (CFL, r'$$f_{\text{ljus}}=\frac{c}{\lambda}=\frac{3{,}00\cdot10^{8}}{500\cdot10^{-9}}\ \mathrm{Hz}=6{,}0\cdot10^{14}\ \mathrm{Hz}'),
            ('Jämför frekvenserna', r'$$\frac{2{,}42\cdot10^{20}}{6{,}0\cdot10^{14}}\approx4{,}0\cdot10^{5}')],
           '4,0·10⁵ gånger.'),
     '<p>Bestäm båda frekvenserna.</p>', PL,
     svar=((1.0e6 * e / h) / (c / 500e-9), None, 2), rob=(1.0e6 * e / H2) / (C2 / 500e-9))
kort('9.716', 'em_stralning', FE, 'två lampor med samma effekt', 3,
     '<p>Lampa A och lampa B sänder ut lika stor ljuseffekt. Ljuset från A har dubbelt så lång våglängd som ljuset från B. Hur många gånger fler fotoner per sekund sänder lampa A ut än lampa B?</p>',
     facit([(EHF, 'Dubbelt så lång våglängd ger hälften så stor energi per foton.'),
            (r'Antal fotoner per sekund: \(N=\dfrac{P}{E_{\text{foton}}}\)', 'Samma effekt och hälften så stor energi per foton betyder att lampa A sänder ut dubbelt så många fotoner varje sekund.')],
           '2 gånger fler.'),
     '<p>Hur påverkar våglängden energin hos varje foton?</p>', BP_, svar=(2, None, None))

# ======================== Sönderfall ========================
kort('9.720', 'sonderfall', BM, 'vilket grundämne natrium-24 blir', 1,
     '<p>Natrium-24 har atomnumret 11 och beta-minus-sönderfaller. Vilket grundämne bildas?</p>',
     facit([(BMI, ['En neutron blir en proton. Masstalet är kvar 24 och atomnumret ökar till 12. Grundämnet med atomnumret 12 är magnesium.',
                   r'$${}^{24}_{11}\mathrm{Na}\to{}^{24}_{12}\mathrm{Mg}+\mathrm e^-+\bar\nu'])],
           'Magnesium.'),
     '<p>Ökar eller minskar atomnumret vid beta-minus-sönderfall? Använd periodiska systemet.</p>', B,
     alt=[A('Neon', False, 'Atomnumret minskar vid beta-plus-sönderfall, inte vid beta-minus.'),
          A('Natrium', False, 'Atomnumret ändras vid beta-minus-sönderfall, så det blir ett nytt grundämne.'),
          A('Magnesium', True, 'Rätt. Atomnumret ökar från 11 till 12.'),
          A('Aluminium', False, 'Atomnumret ökar bara med 1, inte med 2.')])
kort('9.721', 'sonderfall', BPF, 'gammafoton från teknetium', 1,
     '<p>En exciterad teknetiumkärna sänder ut en gammafoton med energin 140 keV. Hur stor är fotonens energi i joule?</p>',
     facit([(EV, r'$$E=140\cdot10^{3}\cdot1{,}602\cdot10^{-19}\ \mathrm J\approx2{,}2\cdot10^{-14}\ \mathrm J')], '2,2·10⁻¹⁴ J.'),
     '<p>1 keV är 1000 eV.</p>', P, svar=(140e3 * e, 'J', 2))
kort('9.722', 'sonderfall', BM, 'kalium-40 blir kalcium-40', 1,
     '<p>Kalium-40 (atomnummer 19) sönderfaller till kalcium-40 (atomnummer 20). Vilket sönderfall är det?</p>',
     facit([(r'Jämför före och efter: \(A=40\) i båda, \(Z\) ökar från 19 till 20',
             ['Masstalet är oförändrat och atomnumret ökar med 1. En neutron har blivit en proton, och det är ett beta-minus-sönderfall.',
              r'$${}^{40}_{19}\mathrm K\to{}^{40}_{20}\mathrm{Ca}+\mathrm e^-+\bar\nu'])],
           'Beta-minus-sönderfall.'),
     '<p>Hur ändras masstalet och atomnumret?</p>', B,
     alt=[A('Alfasönderfall', False, 'Vid alfasönderfall minskar masstalet med 4.'),
          A('Beta-minus-sönderfall', True, 'Rätt. Atomnumret ökar med 1 och masstalet är oförändrat.'),
          A('Beta-plus-sönderfall', False, 'Vid beta-plus-sönderfall minskar atomnumret.'),
          A('Gammasönderfall', False, 'Gammasönderfall ändrar inte atomnumret.')])
kort('9.723', 'sonderfall', BMM, 'massminskning ur frigjord energi', 1,
     '<p>Vid ett beta-minus-sönderfall frigörs energin 2,2 MeV. Hur mycket minskar massan?</p>',
     facit([(UMEV + r', lös ut \(\Delta m\)', r'$$\Delta m=\frac{2{,}2}{931{,}5}\ \mathrm u\approx0{,}0024\ \mathrm u')], '0,0024 u.'),
     '<p>Använd sambandet mellan massa i u och energi i MeV.</p>', P, svar=(2.2 / 931.5, 'u', 2), rob=2.2 / 931.49)
kort('9.724', 'sonderfall', BPF, 'vilket grundämne syre-15 blir', 1,
     '<p>Syre-15 har atomnumret 8 och beta-plus-sönderfaller. Vilket grundämne bildas?</p>',
     facit([(BPL, ['En proton blir en neutron. Masstalet är kvar 15 och atomnumret minskar till 7. Grundämnet med atomnumret 7 är kväve.',
                   r'$${}^{15}_{8}\mathrm O\to{}^{15}_{7}\mathrm N+\mathrm e^++\nu'])],
           'Kväve.'),
     '<p>Ökar eller minskar atomnumret vid beta-plus-sönderfall?</p>', B,
     alt=[A('Kol', False, 'Atomnumret minskar bara med 1, inte med 2.'),
          A('Kväve', True, 'Rätt. Atomnumret minskar från 8 till 7.'),
          A('Syre', False, 'Atomnumret ändras vid beta-plus-sönderfall, så det blir ett nytt grundämne.'),
          A('Fluor', False, 'Atomnumret ökar vid beta-minus-sönderfall, inte vid beta-plus.')])
kort('9.725', 'sonderfall', BPF, 'två gammafotoner från nickel-60', 1,
     '<p>En exciterad nickel-60-kärna går till grundtillståndet genom att sända ut två gammafotoner efter varandra. Fotonerna har energierna 1,17 MeV och 1,33 MeV. Hur mycket energi har kärnan gett ifrån sig?</p>',
     facit([(r'Energins bevarande: \(E=E_1+E_2\)', r'$$E=1{,}17+1{,}33=2{,}50\ \mathrm{MeV}'),
            ('Kärnan är fortfarande nickel-60', 'Gammasönderfall ändrar varken masstalet eller atomnumret, bara kärnans energi.')],
           '2,50 MeV.'),
     '<p>Varje foton tar med sig energi från kärnan.</p>', P, svar=(1.17 + 1.33, 'MeV', 3))
kort('9.726', 'sonderfall', BPF, 'neutroner efter beta-plus', 2,
     '<p>Fluor-18 har atomnumret 9 och beta-plus-sönderfaller. Hur många neutroner har dotterkärnan?</p>',
     facit([(BPL, 'Masstalet är kvar 18 och atomnumret minskar till 8 (syre-18).'),
            (NAZ, r'$$N=18-8=10')],
           '10 neutroner.'),
     '<p>Bestäm dotterkärnans masstal och atomnummer först.</p>', P, svar=(18 - (9 - 1), None, None))
kort('9.727', 'sonderfall', BM, 'protoner och neutroner efter beta-minus', 2,
     '<p>Magnesium-27 har atomnumret 12 och beta-minus-sönderfaller. Hur många protoner och hur många neutroner har dotterkärnan?</p>',
     facit([(BMI, 'En neutron blir en proton. Masstalet är kvar 27 och atomnumret blir 13 (aluminium-27).'),
            (NAZ, r'$$N=27-13=14')],
           '13 protoner och 14 neutroner.'),
     '<p>Vilken partikel i kärnan omvandlas till vilken?</p>', P,
     delar=[(13, None, None, 'Protoner'), (14, None, None, 'Neutroner')])
kort('9.728', 'sonderfall', BM, 'elektronens energi vid kol-14-sönderfall', 2,
     '<p>När kol-14 beta-minus-sönderfaller frigörs 0,156 MeV, som delas mellan elektronen och antineutrinon. I ett visst sönderfall får antineutrinon 0,100 MeV. Hur stor rörelseenergi får elektronen? Bortse från dotterkärnans rörelseenergi.</p>',
     facit([(r'Energins bevarande: \(E=E_{\mathrm e}+E_{\bar\nu}\)', r'$$E_{\mathrm e}=0{,}156-0{,}100=0{,}056\ \mathrm{MeV}')],
           '0,056 MeV.'),
     '<p>Den frigjorda energin delas mellan de två partiklarna.</p>', P, svar=(0.156 - 0.100, 'MeV', 2))
kort('9.729', 'sonderfall', BM, 'energi vid kobolt-60-sönderfall', 2,
     '<p>Kobolt-60 beta-minus-sönderfaller till nickel-60. De neutrala atommassorna är 59,933822 u och 59,930786 u. Hur mycket energi frigörs?</p>',
     facit([(DM, ['Vid beta-minus tar elektronmassorna ut varandra när man räknar med neutrala atommassor.',
                  r'$$\Delta m=59{,}933822-59{,}930786=0{,}003036\ \mathrm u']),
            (UMEV, r'$$E=0{,}003036\cdot931{,}5\ \mathrm{MeV}\approx2{,}83\ \mathrm{MeV}')],
           '2,83 MeV.'),
     '<p>Räkna ut hur mycket massan minskar.</p>', P,
     svar=((59.933822 - 59.930786) * 931.5, 'MeV', 3), rob=(59.933822 - 59.930786) * 931.49)
kort('9.730', 'sonderfall', BM, 'två beta-minus-sönderfall i rad', 2,
     '<p>Bly-214 (atomnummer 82) beta-minus-sönderfaller två gånger i rad. Vilket atomnummer får slutkärnan?</p>',
     facit([(BMI, ['Varje beta-minus-sönderfall ökar atomnumret med 1. Masstalet är kvar 214.', r'$$Z=82+1+1=84'])],
           'Atomnumret 84 (polonium-214).'),
     '<p>Ta ett sönderfall i taget.</p>', P, svar=(82 + 2, None, None))
kort('9.731', 'sonderfall', BPF, 'elektroninfångning i kalcium-41', 2,
     '<p>Kalcium-41 sönderfaller genom elektroninfångning till kalium-41. De neutrala atommassorna är 40,962278 u och 40,961826 u. Hur mycket energi frigörs?</p>',
     facit([(ECF, ['Elektronen som fångas in kommer från atomens eget elektronskal. Med neutrala atommassor tar elektronmassorna därför ut varandra.',
                   r'$$\Delta m=40{,}962278-40{,}961826=0{,}000452\ \mathrm u']),
            (UMEV, r'$$E=0{,}000452\cdot931{,}5\ \mathrm{MeV}\approx0{,}421\ \mathrm{MeV}')],
           '0,421 MeV.'),
     '<p>Varifrån kommer elektronen som kärnan fångar in?</p>', P,
     svar=((40.962278 - 40.961826) * 931.5, 'MeV', 3), rob=(40.962278 - 40.961826) * 931.49)
kort('9.732', 'sonderfall', BPF, 'energi vid beta-plus i kol-11', 3,
     '<p>Kol-11 beta-plus-sönderfaller till bor-11. De neutrala atommassorna är 11,011434 u och 11,009305 u. Hur mycket energi frigörs?</p>',
     facit([(BPL, 'Med neutrala atommassor ska två elektronmassor dras bort: dotteratomen har en elektron för mycket, och dessutom bildas en positron.'),
            (r'Massminskning: \(\Delta m=m_{\text{före}}-m_{\text{efter}}-2m_{\mathrm e}\)',
             r'$$\begin{gathered}\Delta m=11{,}011434-11{,}009305\\-2\cdot0{,}000549=0{,}001031\ \mathrm u\end{gathered}'),
            (UMEV, r'$$E=0{,}001031\cdot931{,}5\ \mathrm{MeV}\approx0{,}96\ \mathrm{MeV}')],
           '0,96 MeV.'),
     '<p>Hur många elektronmassor ska dras bort vid beta-plus-sönderfall?</p>', PL,
     svar=((11.011434 - 11.009305 - 2 * 0.000549) * 931.5, 'MeV', 2), rob=(11.011434 - 11.009305 - 2 * 0.00054858) * 931.49)
kort('9.733', 'sonderfall', BM, 'radon-222 i flera steg', 3,
     '<p>Radon-222 (atomnummer 86) sönderfaller genom tre alfasönderfall och två beta-minus-sönderfall. Vilket masstal och vilket atomnummer får slutkärnan?</p>',
     facit([(r'Alfasönderfall: \(A\) minskar med 4 och \(Z\) minskar med 2', r'$$A=222-3\cdot4=210'),
            (r'Beta-minus-sönderfall: \(A\) är oförändrat och \(Z\) ökar med 1', r'$$Z=86-3\cdot2+2\cdot1=82')],
           'Bly-210: masstal 210 och atomnummer 82.'),
     '<p>Räkna masstalet och atomnumret var för sig.</p>', PL,
     delar=[(222 - 12, None, None, 'Masstal'), (86 - 6 + 2, None, None, 'Atomnummer')])
kort('9.734', 'sonderfall', BM, 'antineutrinons energi vid fosfor-32', 3,
     '<p>Fosfor-32 beta-minus-sönderfaller till svavel-32. De neutrala atommassorna är 31,973907 u och 31,972071 u. I ett visst sönderfall får elektronen rörelseenergin 0,85 MeV. Hur mycket energi får antineutrinon? Bortse från dotterkärnans rörelseenergi.</p>',
     facit([(DM, r'$$\Delta m=31{,}973907-31{,}972071=0{,}001836\ \mathrm u'),
            (UMEV, r'$$E=0{,}001836\cdot931{,}5\ \mathrm{MeV}\approx1{,}710\ \mathrm{MeV}'),
            (r'Energins bevarande: \(E=E_{\mathrm e}+E_{\bar\nu}\)', r'$$E_{\bar\nu}=1{,}710-0{,}85\approx0{,}86\ \mathrm{MeV}')],
           '0,86 MeV.'),
     '<p>Bestäm först hur mycket energi som frigörs totalt.</p>', PL,
     svar=((31.973907 - 31.972071) * 931.5 - 0.85, 'MeV', 2), rob=(31.973907 - 31.972071) * 931.49 - 0.85)

# ======================== Fusion ========================
kort('9.740', 'fusion', FU, 'okänd partikel vid deuteriumfusion', 1,
     r'<p>Två deuteriumkärnor kan reagera på flera sätt. Ett av dem är \[{}^{2}_{1}\mathrm H+{}^{2}_{1}\mathrm H\rightarrow{}^{3}_{1}\mathrm H+X.\] Vilken partikel är \(X\)?</p>',
     facit([(BEV, [r'$$A_X=2+2-3=1,\qquad Z_X=1+1-1=1', 'Masstalet 1 och laddningen 1 ger en proton.'])], 'En proton.'),
     '<p>Summan av masstalen och summan av atomnumren är desamma före och efter.</p>', B,
     alt=[A('En neutron', False, 'En neutron har laddningen 0, men här behövs laddningen 1.'),
          A('En proton', True, 'Rätt. Masstal 1 och atomnummer 1.'),
          A('En elektron', False, 'En elektron har masstalet 0.'),
          A('En alfapartikel', False, 'En alfapartikel har masstalet 4.')])
kort('9.741', 'fusion', FU, 'massa som blir energi i ett fusionsförsök', 1,
     '<p>Ett fusionsförsök frigör energin 5,0 MJ. Hur mycket massa har omvandlats till energi?</p>',
     facit([(EMC + r', lös ut \(m\)', r'$$m=\frac{E}{c^2}=\frac{5{,}0\cdot10^{6}}{(3{,}00\cdot10^{8})^2}\ \mathrm{kg}\approx5{,}6\cdot10^{-11}\ \mathrm{kg}')],
           '5,6·10⁻¹¹ kg.'),
     '<p>Lös ut massan ur sambandet mellan massa och energi.</p>', P, svar=(5.0e6 / c ** 2, 'kg', 2), rob=5.0e6 / C2 ** 2)
kort('9.742', 'fusion', FU, 'vilken reaktion som är fusion', 1,
     '<p>Vilken av reaktionerna är en fusion?</p>',
     facit([(r'Fusion: lätta kärnor slås ihop, \({}^{2}\mathrm H+{}^{3}\mathrm H\rightarrow{}^{4}\mathrm{He}+\mathrm n\)',
             'Deuterium och tritium är två lätta kärnor som slås ihop till en heliumkärna. De andra reaktionerna är fission (en tung kärna klyvs), beta-minus-sönderfall och alfasönderfall.')],
           r'\({}^{2}\mathrm H+{}^{3}\mathrm H\rightarrow{}^{4}\mathrm{He}+\mathrm n\).'),
     '<p>Vid fusion slås kärnor ihop.</p>', B,
     alt=[A(r'\({}^{2}\mathrm H+{}^{3}\mathrm H\rightarrow{}^{4}\mathrm{He}+\mathrm n\)', True, 'Rätt. Två lätta kärnor slås ihop till en tyngre.'),
          A(r'\({}^{235}\mathrm U+\mathrm n\rightarrow{}^{141}\mathrm{Ba}+{}^{92}\mathrm{Kr}+3\,\mathrm n\)', False, 'Här klyvs en tung kärna. Det är fission.'),
          A(r'\({}^{14}\mathrm C\rightarrow{}^{14}\mathrm N+\mathrm e^-+\bar\nu\)', False, 'Det är ett beta-minus-sönderfall. Bara en kärna finns med från början.'),
          A(r'\({}^{226}\mathrm{Ra}\rightarrow{}^{222}\mathrm{Rn}+{}^{4}\mathrm{He}\)', False, 'Det är ett alfasönderfall, där en kärna delar sig.')])
kort('9.743', 'fusion', FU, 'heliumkärnans energi vid D–T-fusion', 1,
     '<p>Vid en D–T-fusion frigörs 17,6 MeV, som blir rörelseenergi hos heliumkärnan och neutronen som bildas. Neutronen får 14,1 MeV. Hur stor rörelseenergi får heliumkärnan?</p>',
     facit([(r'Energins bevarande: \(E=E_{\mathrm{He}}+E_{\mathrm n}\)', r'$$E_{\mathrm{He}}=17{,}6-14{,}1=3{,}5\ \mathrm{MeV}'),
            ('Den lätta neutronen får mest', 'Neutronen har ungefär en fjärdedel av heliumkärnans massa och får ungefär fyra femtedelar av energin.')],
           '3,5 MeV.'),
     '<p>All frigjord energi delas mellan de två partiklarna.</p>', P, svar=(17.6 - 14.1, 'MeV', 2))
kort('9.744', 'fusion', FU, 'solens effekt ur massförlusten', 2,
     '<p>Solen omvandlar 4,3·10⁹ kg massa till energi varje sekund. Hur stor effekt strålar solen ut?</p>',
     facit([(EMC, r'$$E=4{,}3\cdot10^{9}\cdot(3{,}00\cdot10^{8})^2\ \mathrm J\approx3{,}9\cdot10^{26}\ \mathrm J'),
            (r'Effekt: \(P=\dfrac{E}{t}\)', r'$$P=\frac{3{,}9\cdot10^{26}\ \mathrm J}{1\ \mathrm s}=3{,}9\cdot10^{26}\ \mathrm W')],
           '3,9·10²⁶ W.'),
     '<p>Hur mycket energi frigörs på en sekund?</p>', P, svar=(4.3e9 * c ** 2, 'W', 2), rob=4.3e9 * C2 ** 2)
kort('9.745', 'fusion', FU, 'fusionsreaktioner som värmer vatten', 2,
     '<p>En D–T-reaktion frigör 17,6 MeV. Hur många reaktioner behövs för att värma 1,0 kg vatten så att temperaturen ökar 1,0 °C?</p>',
     facit([(r'Energi vid temperaturändring: \(E=cm\Delta T\)', r'$$E=4180\cdot1{,}0\cdot1{,}0\ \mathrm J=4180\ \mathrm J'),
            (EV, r'$$E_{\text{reaktion}}=17{,}6\cdot10^{6}\cdot1{,}602\cdot10^{-19}\ \mathrm J\approx2{,}82\cdot10^{-12}\ \mathrm J'),
            (r'Antal reaktioner: \(N=\dfrac{E}{E_{\text{reaktion}}}\)', r'$$N=\frac{4180}{2{,}82\cdot10^{-12}}\approx1{,}5\cdot10^{15}')],
           '1,5·10¹⁵ reaktioner.'),
     '<p>Bestäm energin som vattnet behöver och energin från en reaktion i joule.</p>', PL,
     svar=(4180 / (17.6e6 * e), None, 2), kg=CWAT)
kort('9.746', 'fusion', FU, 'tritium tillverkas ur litium', 2,
     r'<p>I en fusionsreaktor kan tritium tillverkas när neutroner träffar litium: \[{}^{6}\mathrm{Li}+\mathrm n\rightarrow{}^{4}\mathrm{He}+{}^{3}\mathrm H.\] Atommassorna är 6,015123 u för litium-6, 1,008665 u för neutronen, 4,002603 u för helium-4 och 3,016049 u för tritium. Hur mycket energi frigörs?</p>',
     facit([(DM, r'$$\begin{gathered}\Delta m=(6{,}015123+1{,}008665)\\-(4{,}002603+3{,}016049)\ \mathrm u\\=0{,}005136\ \mathrm u\end{gathered}'),
            (UMEV, r'$$E=0{,}005136\cdot931{,}5\ \mathrm{MeV}\approx4{,}78\ \mathrm{MeV}')],
           '4,78 MeV.'),
     '<p>Jämför massan före och efter reaktionen.</p>', P,
     svar=((6.015123 + 1.008665 - 4.002603 - 3.016049) * 931.5, 'MeV', 3), rob=(6.015123 + 1.008665 - 4.002603 - 3.016049) * 931.49)
kort('9.747', 'fusion', FU, 'energi ur ett kilogram väte', 2,
     '<p>När väte fusionerar till helium i solen omvandlas 0,7 % av vätets massa till energi. Hur mycket energi frigörs när 1,0 kg väte fusionerar?</p>',
     facit([('Massan som omvandlas till energi', r'$$\Delta m=0{,}007\cdot1{,}0\ \mathrm{kg}=0{,}007\ \mathrm{kg}'),
            (EMC, r'$$E=0{,}007\cdot(3{,}00\cdot10^{8})^2\ \mathrm J\approx6{,}3\cdot10^{14}\ \mathrm J')],
           '6,3·10¹⁴ J.'),
     '<p>Hur stor massa blir energi?</p>', P, svar=(0.007 * c ** 2, 'J', 2), rob=0.007 * C2 ** 2)
kort('9.748', 'fusion', FU, 'beryllium-7 bildas i solen', 2,
     r'<p>I solen kan helium-3 och helium-4 slås ihop: \[{}^{3}\mathrm{He}+{}^{4}\mathrm{He}\rightarrow{}^{7}\mathrm{Be}+\gamma.\] Atommassorna är 3,016029 u för helium-3, 4,002603 u för helium-4 och 7,016929 u för beryllium-7. Hur mycket energi frigörs?</p>',
     facit([(DM, r'$$\Delta m=3{,}016029+4{,}002603-7{,}016929=0{,}001703\ \mathrm u'),
            (UMEV, r'$$E=0{,}001703\cdot931{,}5\ \mathrm{MeV}\approx1{,}59\ \mathrm{MeV}')],
           '1,59 MeV.'),
     '<p>Gammafotonen har ingen massa.</p>', P,
     svar=((3.016029 + 4.002603 - 7.016929) * 931.5, 'MeV', 3), rob=(3.016029 + 4.002603 - 7.016929) * 931.49)
kort('9.749', 'fusion', FU, 'kol och väte i stora stjärnor', 2,
     r'<p>I stora stjärnor sker bland annat reaktionen \[{}^{12}\mathrm C+{}^{1}\mathrm H\rightarrow{}^{13}\mathrm N+\gamma.\] Kol-12 har atommassan 12,000000 u, väte 1,007825 u och kväve-13 13,005739 u. Beräkna den energi som frigörs.</p>',
     facit([(DM, r'$$\Delta m=12{,}000000+1{,}007825-13{,}005739=0{,}002086\ \mathrm u'),
            (UMEV, r'$$E=0{,}002086\cdot931{,}5\ \mathrm{MeV}\approx1{,}94\ \mathrm{MeV}')],
           '1,94 MeV.'),
     '<p>Räkna massan före minus massan efter.</p>', P,
     svar=((12 + 1.007825 - 13.005739) * 931.5, 'MeV', 3), rob=(12 + 1.007825 - 13.005739) * 931.49)
kort('9.750', 'fusion', FU, 'fusionsreaktorns massminskning per dygn', 2,
     '<p>En fusionsreaktor ger värmeeffekten 2,0 GW under ett dygn. Hur mycket minskar bränslets massa under dygnet?</p>',
     facit([(r'Energi: \(E=Pt\)', r'$$E=2{,}0\cdot10^{9}\cdot24\cdot3600\ \mathrm J\approx1{,}73\cdot10^{14}\ \mathrm J'),
            (EMC + r', lös ut \(m\)', r'$$m=\frac{E}{c^2}=\frac{1{,}73\cdot10^{14}}{(3{,}00\cdot10^{8})^2}\ \mathrm{kg}\approx1{,}9\cdot10^{-3}\ \mathrm{kg}')],
           '1,9·10⁻³ kg, alltså ungefär 2 gram.'),
     '<p>Bestäm först hur mycket energi reaktorn ger under ett dygn.</p>', PL,
     svar=(2.0e9 * 86400 / c ** 2, 'kg', 2), rob=2.0e9 * 86400 / C2 ** 2)
NT = 500e6 * 86400 / (17.6e6 * e)
kort('9.751', 'fusion', FU, 'tritium som går åt i ett kraftverk', 3,
     '<p>Ett fusionskraftverk ska ge värmeeffekten 500 MW med D–T-reaktioner. Varje reaktion frigör 17,6 MeV och förbrukar en tritiumkärna med massan 3,016049 u. Hur stor massa tritium går åt under ett dygn?</p>',
     facit([(EV, r'$$E_{\text{reaktion}}=17{,}6\cdot10^{6}\cdot1{,}602\cdot10^{-19}\ \mathrm J\approx2{,}82\cdot10^{-12}\ \mathrm J'),
            (r'Antal reaktioner på ett dygn: \(N=\dfrac{Pt}{E_{\text{reaktion}}}\)',
             r'$$N=\frac{500\cdot10^{6}\cdot24\cdot3600}{2{,}82\cdot10^{-12}}\approx1{,}53\cdot10^{25}'),
            (r'Massa: \(m=N\cdot m_{\text{tritium}}\)',
             r'$$\begin{gathered}m=1{,}53\cdot10^{25}\cdot3{,}016049\cdot1{,}6605\cdot10^{-27}\ \mathrm{kg}\\\approx0{,}077\ \mathrm{kg}\end{gathered}')],
           '0,077 kg, alltså ungefär 77 g.'),
     '<p>Hur många reaktioner sker under ett dygn?</p>', PL,
     svar=(NT * 3.016049 * 1.6605e-27, 'kg', 2), rob=NT * 3.016049 * 1.66054e-27)
DMS = 4 * 1.007825 - 4.002603
kort('9.752', 'fusion', FU, 'solens väteförbrukning', 3,
     '<p>I solen omvandlas fyra väteatomer till en heliumatom. Atommassan är 1,007825 u för väte och 4,002603 u för helium-4. Solen strålar ut effekten 3,85·10²⁶ W. Hur mycket väte förbrukar solen varje sekund?</p>',
     facit([(r'Massminskning: \(\Delta m=4m_{\mathrm H}-m_{\mathrm{He}}\)', r'$$\Delta m=4\cdot1{,}007825-4{,}002603=0{,}028697\ \mathrm u'),
            ('Andel av vätets massa som blir energi', r'$$\frac{0{,}028697}{4\cdot1{,}007825}\approx0{,}00712'),
            (EMC + ', massan som blir energi varje sekund', r'$$\Delta m=\frac{P\cdot1\ \mathrm s}{c^2}=\frac{3{,}85\cdot10^{26}}{(3{,}00\cdot10^{8})^2}\ \mathrm{kg}\approx4{,}28\cdot10^{9}\ \mathrm{kg}'),
            ('Väte som förbrukas varje sekund', r'$$m_{\mathrm H}=\frac{4{,}28\cdot10^{9}}{0{,}00712}\ \mathrm{kg}\approx6{,}0\cdot10^{11}\ \mathrm{kg}')],
           '6,0·10¹¹ kg per sekund.'),
     '<p>Hur stor del av vätets massa blir energi?</p>', PL,
     svar=(3.85e26 / c ** 2 / (DMS / (4 * 1.007825)), 'kg/s', 2), rob=3.85e26 / C2 ** 2 / (DMS / (4 * 1.007825)))
kort('9.753', 'fusion', FU, 'kraften som måste övervinnas vid fusion', 1,
     '<p>Två väteisotoper ska slås ihop i en fusionsreaktor. Vilken kraft gör att det är svårt att få kärnorna tillräckligt nära varandra?</p>',
     facit([(r'Coulombs lag: \(F=k\dfrac{Q_1Q_2}{r^2}\)',
             'Båda kärnorna är positivt laddade och stöter bort varandra. De måste ha mycket hög fart för att komma så nära att den starka kärnkraften tar över. Därför krävs mycket hög temperatur.')],
           'Den elektriska kraften mellan de positivt laddade kärnorna.'),
     '<p>Vilken laddning har kärnorna?</p>', B,
     alt=[A('Den elektriska kraften mellan de positiva kärnorna', True, 'Rätt. Lika laddningar stöter bort varandra.'),
          A('Gravitationen mellan kärnorna', False, 'Gravitationen drar ihop kärnorna och är dessutom mycket svag.'),
          A('Den starka kärnkraften', False, 'Den starka kraften drar ihop nukleonerna när de väl är mycket nära varandra.'),
          A('Den magnetiska kraften', False, 'Kärnorna stöter bort varandra för att de har positiv laddning, inte på grund av magnetism.')])
kort('9.754', 'fusion', FU, 'energi per nukleon i fission och fusion', 2,
     '<p>Vid en fission av uran-235 frigörs 200 MeV, och 236 nukleoner är med i reaktionen. Vid en D–T-fusion frigörs 17,6 MeV, och 5 nukleoner är med. Hur många gånger mer energi per nukleon ger fusionen?</p>',
     facit([(r'Energi per nukleon: \(\dfrac{E}{A}\)', r'$$\begin{gathered}\text{fission: }\frac{200}{236}\approx0{,}847\ \mathrm{MeV}\\\text{fusion: }\frac{17{,}6}{5}=3{,}52\ \mathrm{MeV}\end{gathered}'),
            ('Jämför', r'$$\frac{3{,}52}{0{,}847}\approx4{,}2')],
           'Ungefär 4,2 gånger mer.'),
     '<p>Dela energin med antalet nukleoner i båda fallen.</p>', PL, svar=((17.6 / 5) / (200 / 236), None, 2))

for id_, v1, v2, vs in ROBUST:
    assert float(f'{v1:.{vs}g}') == float(f'{v2:.{vs}g}'), (id_, v1, v2)
OMR = ('em_stralning', 'sonderfall', 'fusion')


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    arr = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    sist = {}
    for u in arr:
        sist[u['omr']] = u['id']
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    dec = json.JSONDecoder()
    for omr in OMR:
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in OMR},
          'nivå:', {o: [sum(1 for u in NY if u['omr'] == o and u['traningsniva'] == t) for t in (1, 2, 3)] for o in OMR})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_K9_VARIATION_2026-12-05.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
