# Fy1 kretsar, andra språkgenomläsningen (2026-12-04). Logg: agent/FY1_SPRAK_ANDRA_2026-12-04.md
# 8.416 och 8.435: delkorten hade dubbla stycketaggar (<p><p>inledning</p>fråga</p>) och inledningen även i frågan.
TRAD = 'En tråd med resistansen 15,0 Ω delas i två delar. Den ena delen har tre gånger så stor resistans som den andra.'
STAV = 'En kopparstav och en järnstav har samma längd och tvärsnittsarea.'
def dubbel(inl, fr):
    return [('<p><p>' + inl + '</p>' + fr + '</p>', '<p>' + inl + '</p><p>' + fr + '</p>'),
            ('<p>' + inl + '</p>' + fr, fr)]
R = {
    '8.416': {'ers': dubbel(TRAD, 'Hur stor resistans har den längre delen?') + dubbel(TRAD, 'Hur stor resistans har den kortare delen?')},
    '8.435': {'ers': dubbel(STAV, 'Stavarna seriekopplas till 12 V. Hur stor spänning ligger över kopparstaven?')
                     + dubbel(STAV, 'Stavarna parallellkopplas. Den totala strömmen är 5,0 A. Hur stor ström går genom kopparstaven?')},
    '8.473': {'ers': [(r'Strömmen genom membranet består av natriumjoner, Na⁺. Jonerna är positiva och enkeljoniserade.',
                       r'Strömmen genom membranet består av natriumjoner, Na⁺, som var och en har laddningen +e.'),
                      (r'och består av natriumjoner, Na⁺. Jonerna är positiva och enkeljoniserade.',
                       r'och består av natriumjoner, Na⁺, som var och en har laddningen +e.')]},
    '8.431': {'ers': [(r'Den återstående tråden ger strömmen 3,1 A vid samma spänning. Resistiviteten är oförändrad.</p>',
                       r'Den återstående tråden ger strömmen 3,1 A vid samma spänning.</p>')]},
    '8.580': {'ers': [(r'<p>Amperemetern visar 2,5 A. Resistorn har resistansen 120 Ω.', r'<p>Amperemetern visar 2,5 A, och resistorn har resistansen 120 Ω.')]},
    '8.582': {'ers': [(r'<p>Voltmetern visar 24,0 V. Resistorn har resistansen 3,2 kΩ.', r'<p>Voltmetern visar 24,0 V, och resistorn har resistansen 3,2 kΩ.')]},
}
