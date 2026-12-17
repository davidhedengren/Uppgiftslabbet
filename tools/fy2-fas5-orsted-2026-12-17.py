"""Fy2, orsted. Torrkör först, skriv med --skriv."""
import sys
from a_uppgifter_hjalp import li, mt, p
from fas5_hjalp import andringar, enkel, har, kor

def u_3_123(g):
    har(g, '8 A')
    return enkel([
        li('Avståndet från ledaren', mt(r'r=4{,}0\,\mathrm{cm}=0{,}040\,\mathrm m')),
        li(r'Fältet från en lång rak ledare \(B=\frac{\mu_0 I}{2\pi r}\)',
           mt(r'B=\frac{2\cdot10^{-7}\cdot8{,}0}{0{,}040}\,\mathrm T'),
           mt(r'B=4{,}0\cdot10^{-5}\,\mathrm T'))],
        '40 µT.', 'Mät avståndet från ledarens mitt och räkna om det till meter innan du sätter in värdena.',
        'Maja placerar en givare 4,0 cm från en lång rak ledare. Hur stort magnetfält ger ledaren vid givaren när strömmen är 8,0 A?',
        svarVardesiffror=2)


def u_3_124(g):
    har(g, '25 A')
    return enkel([
        li(r'Fältet avtar med avståndet \(B=\frac{\mu_0 I}{2\pi r}\)',
           p('Strömmen är konstant. När avståndet fördubblas halveras fältet.')),
        li('Givaren flyttas från 5,0 cm till 10 cm',
           mt(r'B_2=100\cdot\frac{5{,}0}{10}\,\mu\mathrm T'))],
        '50 µT.', 'Vilken storhet i uttrycket för magnetfältet ändras när du flyttar givaren?',
        'På avståndet 5,0 cm från en lång rak ledare är ledarens magnetfält 100 µT. Hur stort är det 10 cm från ledaren om strömmen är oförändrad?',
        typ='jämföra magnetfält på två avstånd från samma ledare', svarVardesiffror=2)


def u_3_125(g):
    har(g, '15 A')
    return enkel([
        li(r'Fältet är proportionellt mot strömmen \(B=\frac{\mu_0 I}{2\pi r}\)',
           p('Givaren står kvar. Både strömmen och fältet ökar med samma faktor.')),
        li('Strömmen ökar från 6,0 A till 15 A',
           mt(r'B_2=40\cdot\frac{15}{6{,}0}\,\mu\mathrm T'))],
        '100 µT.', 'Avståndet är konstant. Hur många gånger så stor blir strömmen?',
        'En lång rak ledare ger ett magnetfält på 40 µT vid en givare när strömmen är 6,0 A. Strömmen ökas till 15 A. Hur stort blir ledarens magnetfält vid givaren?',
        typ='beräkna magnetfält när strömmen ändras', svarVardesiffror=2)


def u_3_126(g):
    har(g, '60 μT')
    return enkel([
        li(r'Lös ut strömmen ur \(B=\frac{\mu_0 I}{2\pi r}\)', mt(r'I=\frac{2\pi rB}{\mu_0}')),
        li('Sätt in avståndet i meter och fältet i tesla',
           mt(r'I=\frac{0{,}050\cdot60\cdot10^{-6}}{2\cdot10^{-7}}\,\mathrm A'))],
        '15 A.', 'Utgå från fältet kring en lång rak ledare. Vilken ström behövs för att skapa det uppmätta fältet?',
        'En tekniker mäter magnetfältet 5,0 cm från en lång rak ledare. Ledarens bidrag till fältet är 60 µT. Hur stor ström går genom ledaren?',
        svarVardesiffror=2)


if __name__ == '__main__':
    kor('uppgifter2.js', 'orsted', andringar(globals()), '--skriv' in sys.argv)
