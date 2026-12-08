# Fy1 fusion, densitet och potential: genomläsning 2026-12-08 av de 30 kort som tillkommit efter 2026-11-18.
# 26 kort lät redan som lärarens egna. Fyra skrivs om:
# - 8.813 slutade med ”Ange tecknet.” och 8.816 med ”Svara med tecken i nanocoulomb.”, som är förbjudet i uppgiftstexten.
#   Frågorna slutar nu med själva frågan. Att svaret kan vara negativt står i `kgInstruktion`, och för 8.816 även enheten nC.
# - 9.749 hade ”Beräkna den energi som frigörs.” i stället för en fråga som i 9.746 och 9.748.
# - 2.374 hade ett mellanslag före </li> i b-frågan.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '8.813': {'t': p('En laddad kula flyttas i ett statiskt elektriskt fält från A till B, vidare till C och sedan tillbaka '
                     'till A. Fältet utför arbetet +12 μJ från A till B och −5 μJ från B till C. Vilket arbete utför fältet '
                     'på den sista sträckan, från C till A?'),
              'kg': 'Arbetet kan vara positivt eller negativt.'},
    '8.816': {'t': p('Mellan två punkter ökar den elektriska potentialen med 12 V. En liten droppe som flyttas mellan '
                     'punkterna får då 36 nJ lägre elektrisk lägesenergi. Vilken laddning har droppen?'),
              'kg': 'Svara i nC. Laddningen kan vara positiv eller negativ.'},
    '9.749': {'t': p('I stora stjärnor sker bland annat reaktionen '
                     '\\[{}^{12}\\mathrm C+{}^{1}\\mathrm H\\rightarrow{}^{13}\\mathrm N+\\gamma.\\] Kol-12 har atommassan '
                     '12,000000 u, väte 1,007825 u och kväve-13 13,005739 u. Hur mycket energi frigörs?')},
    '2.374': {'t': '<p>Ett block av lättbetong är 60 cm långt, 25 cm brett och 20 cm högt och väger 15,0 kg. Lättbetong är '
                   'full av små luftfyllda porer. Det fasta materialet mellan porerna har densiteten 2,40 g/cm³.</p>'
                   '<ol type="a"><li>Hur många procent av blockets volym är luft?</li><li>Blocket blir liggande ute i '
                   'regnet. Vatten tränger in och fyller 30 % av porerna. Vilken densitet får blocket då?</li></ol>'},
}
