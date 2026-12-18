"""Fy2, vagrorelselara. Torrkör först, skriv med --skriv."""
import sys
from a_uppgifter_hjalp import li, mt, p, svg, tt, linje
from fas5_hjalp import andringar, enkel, har, kor

from math import degrees, asin, radians, sin, tan, atan

GITTER = r'Gitterekvationen \(d\sin\theta=m\lambda\)'
BAND = r'Bandavstånd för små vinklar \(\Delta y\approx L\lambda/d\)'


def figur(g, text):
    start = g['t'].index('<span class="fig">')
    return p(text) + g['t'][start:]


def u_4_64(g):
    har(g, '600 nm')
    return enkel([
        li('Avståndet mellan två gitterlinjer', mt(r'd=\frac{1\,\mathrm{mm}}{500}=2\,000\,\mathrm{nm}')),
        li(GITTER, p('Första ordningen har ordningstalet 1.'),
           mt(r'\sin\theta=\frac{600}{2\,000}=0{,}300'),
           mt(r'\theta=\arcsin(0{,}300)'))],
        '17,5°.', 'Hur långt är det mellan två linjer om det går 500 linjer på en millimeter?',
        'Ljus med våglängden 600 nm faller vinkelrätt mot ett gitter med 500 linjer per millimeter. Beräkna vinkeln mellan centralmaximum och första ordningens maximum.',
        svarVardesiffror=3)


def u_4_65(g):
    har(g, '405 nm')
    return enkel([
        li('Gitterkonstanten i nanometer', mt(r'd=\frac{1\,\mathrm{mm}}{1\,000}=1\,000\,\mathrm{nm}')),
        li(GITTER, p('I första ordningen är våglängden lika med vägskillnaden mellan två intilliggande spalter.'),
           mt(r'\lambda=1\,000\sin(23{,}9^\circ)\,\mathrm{nm}'))],
        '405 nm.', 'Börja med att beräkna gitterkonstanten. Var i gitterekvationen ska du sätta in den uppmätta vinkeln?',
        'En violett laser lyser vinkelrätt mot ett gitter med 1 000 linjer per millimeter. Första ordningens maximum ligger 23,9° från centralmaximum. Vilken våglängd har laserljuset?',
        typ='bestämma våglängden ur en uppmätt gittervinkel', rättSvar=1000*sin(radians(23.9)),
        svarEnhet='nm', tolerans=0.5, svarVardesiffror=3)


def u_4_66(g):
    har(g, '650 nm')
    return enkel([
        li('Avståndet mellan spalterna', mt(r'd=\frac{10^6}{300}\,\mathrm{nm}')),
        li(GITTER, p('Den andra röda punkten efter mitten har ordningstalet 2.'),
           mt(r'\sin\theta=\frac{2\cdot650\cdot300}{10^6}=0{,}390'),
           mt(r'\theta=\arcsin(0{,}390)'))],
        '23,0°.', 'Börja räkna vid den ljusa punkten i mitten. Vilket ordningstal har den?',
        'En röd laser med våglängden 650 nm lyser vinkelrätt mot ett gitter med 300 linjer per millimeter. Hur stor är vinkeln från centralmaximum till den andra ljusa punkten till höger om mitten?',
        svarVardesiffror=3)


def u_4_318(g):
    har(g, '0,25 mm')
    return enkel([
        li('Skriv våglängden och spaltavståndet i meter',
           mt(r'\lambda=5{,}0\cdot10^{-7}\,\mathrm m'), mt(r'd=2{,}5\cdot10^{-4}\,\mathrm m')),
        li(BAND, mt(r'\Delta y\approx\frac{2{,}0\cdot5{,}0\cdot10^{-7}}{2{,}5\cdot10^{-4}}\,\mathrm m'),
           mt(r'=0{,}0040\,\mathrm m'))],
        '4,0 mm.', 'Nära mitten är avståndet mellan två ljusa band nästan konstant. Skilj på avståndet mellan spalterna och avståndet till skärmen.',
        figur(g, 'Laserljus med våglängden 500 nm passerar en dubbelspalt. Avståndet mellan spalterna är 0,25 mm och skärmen står 2,0 m bort. Hur långt är det mellan två intilliggande ljusa band nära mitten?'),
        svarVardesiffror=2, svarTabell=[[2000*tan(asin(.002))]])


def u_4_319(g):
    har(g, '600 nm')
    return enkel([
        li(GITTER, p('Sätt in ordningstalet 1 och lös ut avståndet mellan två linjer.'),
           mt(r'd=\frac{\lambda}{\sin\theta}')),
        li('Sätt in våglängden i mikrometer', mt(r'd=\frac{0{,}600}{\sin(17{,}5^\circ)}\,\mu\mathrm m'),
           mt(r'\approx1{,}995\,\mu\mathrm m'))],
        '2,00 µm.', 'Du känner vinkeln och våglängden. Vilken storhet i gitterekvationen beskriver avståndet mellan två linjer?',
        figur(g, 'Ett gitter belyses vinkelrätt med ljus av våglängden 600 nm. Vinkeln till första ordningens maximum mäts till 17,5°. Hur långt är det mellan två intilliggande linjer i gittret?'),
        rättSvar=.600/sin(radians(17.5)), svarEnhet='µm', tolerans=.005, svarVardesiffror=3)


def u_4_329(g):
    har(g, '20 μm')
    return enkel([
        li('Våglängd och spaltavstånd i samma enhet', mt(r'600\,\mathrm{nm}=0{,}60\,\mu\mathrm m')),
        li(BAND, p('Första ljusa bandet ligger ett bandavstånd från mitten.'),
           mt(r'y_1\approx1{,}5\cdot\frac{0{,}60}{20}\,\mathrm m'),
           mt(r'=0{,}045\,\mathrm m'))],
        '4,5 cm.', 'Peka ut centralmaximum i figuren. Det första ljusa bandet intill det ligger ett bandavstånd bort.',
        figur(g, 'I ett försök med en dubbelspalt är spaltavståndet 20 µm. En laser med våglängden 600 nm ger ett mönster på en skärm 1,5 m bort. Hur långt från mitten ligger det första ljusa bandet?'),
        svarVardesiffror=2, svarTabell=[[150*tan(asin(.03))]])


def skarm():
    bild = '<rect x="10" y="46" width="360" height="48" rx="4" fill="#152736"/>'
    for i in range(-2, 3):
        x = 190+72*i
        bild += f'<rect x="{x-5}" y="48" width="10" height="44" fill="#8aff8a"/>'
        bild += tt(x,116,str(i).replace('-', '−'),18)
    bild += tt(190,138,'Ordning',16)
    bild += linje(46,32,334,32)+linje(46,25,46,43)+linje(334,25,334,43)
    bild += tt(190,22,'Sökt avstånd',17,bold=True)
    return svg(380,146,bild,'Skärmen framifrån med ljusa band av ordning −2, −1, 0, 1 och 2. Avståndet mäts mellan de yttersta markerade bandens mittlinjer.')


def u_4_330(g):
    har(g, '520 nm')
    return enkel([
        li(BAND, mt(r'\Delta y\approx2{,}0\cdot\frac{0{,}520}{25}\,\mathrm m'),
           mt(r'=0{,}0416\,\mathrm m')),
        li('Två bandavstånd på varje sida om mitten', p('Från det ena maximumet till det andra är det fyra bandavstånd.'),
           mt(r'4\Delta y=4\cdot4{,}16\,\mathrm{cm}'))],
        '17 cm.', 'Markera ordningarna −2, −1, 0, 1 och 2. Hur många mellanrum finns det mellan de två yttersta markeringarna?',
        p('Grönt laserljus med våglängden 520 nm passerar en dubbelspalt med spaltavståndet 25 µm. Skärmen står 2,0 m från spalterna. Hur långt är det mellan andra ordningens båda maxima på var sin sida om mitten?')+skarm(),
        rättSvar=16.64, tolerans=.1, svarVardesiffror=2, svarTabell=[[400*tan(asin(.0416))]])


def u_4_331(g):
    har(g, '450 nm')
    return enkel([
        li(BAND, p('Lös ut våglängden ur sambandet för avståndet mellan ljusa band.'),
           mt(r'\lambda\approx d\frac{\Delta y}{L}')),
        li('Skärmavstånd och bandavstånd i centimeter',
           mt(r'\lambda\approx15\cdot\frac{3{,}6}{120}\,\mu\mathrm m'),
           mt(r'=0{,}45\,\mu\mathrm m'))],
        '450 nm.', 'Jämför bandavståndet med avståndet till skärmen. Ange de två avstånden i samma enhet.',
        figur(g, 'På en skärm 1,2 m från en dubbelspalt mäter Nora avståndet från centralmaximum till närmaste ljusa band. Hon får 3,6 cm. Vilken våglängd har ljuset om avståndet mellan spalterna är 15 µm?'),
        rättSvar=450, svarEnhet='nm', tolerans=1, svarVardesiffror=2, svarTabell=[[15000*sin(atan(.03))]])


def u_4_332(g):
    har(g, '632 nm')
    return enkel([
        li('Gitterkonstanten i nanometer', mt(r'd=2{,}00\,\mu\mathrm m=2\,000\,\mathrm{nm}')),
        li(GITTER, mt(r'\sin\theta=\frac{1\cdot632}{2\,000}=0{,}316'),
           mt(r'\theta=\arcsin(0{,}316)'))],
        '18,4°.', 'Här känner du redan avståndet mellan linjerna. Uttryck det i samma enhet som våglängden.',
        figur(g, 'En laserstråle med våglängden 632 nm träffar ett gitter vinkelrätt. Avståndet mellan två intilliggande linjer är 2,00 µm. Vid vilken vinkel ser du första ordningens maximum?'),
        svarVardesiffror=3)


def u_4_333(g):
    har(g, '450 nm')
    return enkel([
        li('Gitterkonstanten i nanometer', mt(r'd=\frac{10^6}{1\,200}\,\mathrm{nm}')),
        li(GITTER, mt(r'\sin\theta=\frac{450\cdot1\,200}{10^6}=0{,}540'),
           mt(r'\theta\approx32{,}68^\circ')),
        li('Vinkeln mellan de båda strålarna', p('Strålarna ligger symmetriskt kring centralmaximum.'),
           mt(r'2\theta\approx65{,}37^\circ'))],
        '65,4°.', 'Vinkeln i figuren mäts från mitten. Vilken vinkel får du om du går från den ena sidan till den andra?',
        figur(g, 'Blått ljus med våglängden 450 nm faller vinkelrätt mot ett gitter med 1 200 linjer per millimeter. Beräkna vinkeln mellan strålarna till första ordningens båda maxima.'),
        rättSvar=2*degrees(asin(.54)), tolerans=.1, svarVardesiffror=3)


if __name__ == '__main__':
    kor('uppgifter2.js', 'vagrorelselara', andringar(globals()), '--skriv' in sys.argv)
