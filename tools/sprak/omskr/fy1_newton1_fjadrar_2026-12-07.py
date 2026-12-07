# Fy1 newton1 och fjädrar: genomläsning 2026-12-07 av de 58 kort som tillkommit efter 2026-11-18.
# 55 kort lät redan som lärarens egna. Tre fjäderkort skrivs om: 4.1211 hade svarsinstruktion och Hookes förbehåll
# i uppgiftstexten (Kunskapsgymmet skriver redan ”Svara i cm” vid svarsrutan), 4.1213 beskrev en felinställd våg
# omständligt (”visar 0,40 N när den är obelastad … ökar avläsningen”) och 4.1214 var lång med efterhängsna förbehåll.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '4.1211': {'t': p('En fjäder är 14,0 cm lång när den dras med kraften 1,5 N och 18,0 cm lång när den dras med kraften 3,5 N. '
                      'Hur lång är fjädern utan last?')},
    '4.1213': {'t': p('En fjädervåg är felinställd och visar 0,40 N fast ingenting hänger i den. För varje centimeter som fjädern '
                      'dras ut visar vågen 0,60 N mer. När du hänger en påse i vågen visar den 2,8 N. Hur mycket har fjädern dragits ut?')},
    '4.1214': {'t': p('En vagn står stilla på ett spår mellan två väggar. Mellan vagnen och varje vägg sitter en utdragen fjäder. '
                      'Den vänstra fjädern har fjäderkonstanten 24 N/m och den högra 36 N/m. Du flyttar vagnen en bit åt höger och '
                      'måste då dra med kraften 1,8 N åt höger för att hålla den stilla. Hur långt har du flyttat vagnen? Bortse från friktion.')},
}
