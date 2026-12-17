"""Fy2, induktion. Torrkör först, skriv med --skriv."""
import sys
from a_uppgifter_hjalp import li, mt, p
from fas5_hjalp import andringar, enkel, har, kor

def u_3_130(g):
    har(g, '250 varv')
    return enkel([
        li('Flödesändringen genom ett varv', mt(r'|\Delta\Phi|=0{,}30\,\mathrm{mWb}'), mt(r'=3{,}0\cdot10^{-4}\,\mathrm{Wb}')),
        li(r'Faradays lag \(|e|=N\frac{|\Delta\Phi|}{\Delta t}\)',
           mt(r'|e|=250\cdot\frac{3{,}0\cdot10^{-4}}{0{,}040}\,\mathrm V'),
           mt(r'=1{,}875\,\mathrm V'))],
        '1,9 V.', 'Flödet anges i milliweber för ett varv. Hur många varv bidrar till spänningen?',
        'En magnet dras ut ur en spole med 250 varv. På 0,040 s minskar magnetflödet genom varje varv jämnt med 0,30 mWb. Hur stor spänning induceras i spolen?',
        svarVardesiffror=2)


def u_3_131(g):
    har(g, '500 varv')
    return enkel([
        li('Ökningen av flödet genom ett varv',
           mt(r'\Delta\Phi=(0{,}20-0{,}08)\,\mathrm{mWb}'),
           mt(r'=1{,}2\cdot10^{-4}\,\mathrm{Wb}')),
        li(r'Medelspänningens belopp enligt Faradays lag',
           mt(r'|\bar e|=N\frac{|\Delta\Phi|}{\Delta t}'),
           mt(r'=500\cdot\frac{1{,}2\cdot10^{-4}}{0{,}015}\,\mathrm V'))],
        '4,0 V.', 'Hur mycket har flödet ökat mellan de två mätningarna?',
        'Under 15 ms ökar magnetflödet genom varje varv i en spole från 0,08 mWb till 0,20 mWb. Beräkna den inducerade medelspänningens belopp om spolen har 500 varv.',
        typ='bestämma inducerad medelspänning ur två flödesvärden', svarVardesiffror=2)


def u_3_132(g):
    har(g, '120 varv')
    return enkel([
        li(r'Faradays lag \(|e|=N\frac{|\Delta\Phi|}{\Delta t}\)',
           p('Spolen och flödesändringen är desamma. Spänningen är därför omvänt proportionell mot tiden.')),
        li('Rörelsen tar dubbelt så lång tid',
           mt(r'|e_2|=2{,}4\cdot\frac{40}{80}\,\mathrm V'))],
        '1,2 V.', 'Jämför hur snabbt flödet ändras i de två försöken.',
        'När Amir för in en magnet i en spole på 40 ms induceras spänningen 2,4 V. Han upprepar rörelsen på 80 ms. Hur stor blir spänningen nu? Magnetflödet ändras jämnt mellan samma värden i båda försöken.',
        typ='jämföra inducerad spänning vid olika långa förlopp', svarVardesiffror=2)


if __name__ == '__main__':
    kor('uppgifter2.js', 'induktion', andringar(globals()), '--skriv' in sys.argv)
