# Fy1 rörelsemängd och v–t-diagram: genomläsning 2026-12-08 av de 35 kort som tillkommit efter 2026-11-18.
# 31 kort lät redan som lärarens egna. Fyra skrivs om:
# - 3.862 hade det lösa ”Se diagrammet.” och 3.870 ”Figuren visar dess hastighet”.
# - 5.805 var abstrakt (”En kraft på 25 N verkar på en låda”); nu drar du lådan.
# - 5.814 bytte från ”personen” till ”hon” mitt i texten; nu heter hon Maja.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


FIG = '<span class="fig">[F1]</span>'

R = {
    '3.862': {'t': p('En färja kör med konstant fart över en fjord. Diagrammet visar färjans fart.') + FIG
              + p('Hur långt kör färjan mellan t = 5 s och t = 20 s?')},
    '3.870': {'t': p('En robotgräsklippare kör rakt fram, stannar tvärt och backar sedan. Figuren visar gräsklipparens hastighet, '
                     'där framåt räknas positivt.') + FIG + p('Hur långt från startpunkten är gräsklipparen vid t = 15 s?')},
    '5.805': {'t': p('Du drar en låda med kraften 25 N i 0,40 s. Hur stor impuls ger du lådan?')},
    '5.814': {'t': p('Maja har massan 70 kg och hoppar ned från en mur som är 1,25 m hög. När hon landar böjer hon knäna, och '
                     'inbromsningen tar 0,25 s. Hur stor är medelkraften från marken på Maja?')},
}
