# Fy1 s-t- och a-t-diagram: genomläsning 2026-12-08 av de 29 kort som tillkommit efter 2026-11-18.
# 26 kort lät redan som lärarens egna. Tre skrivs om:
# - 3.801 hade bara ”Se diagrammet.” och 3.804 ”I figuren visas dess läge.”. Nu säger inledningen vad diagrammet visar.
# - 3.828 frågade ”Vad kan du säga om vagnens rörelse?”. Nu frågar kortet vad grafen betyder för rörelsen.

FIG = '<span class="fig">[F1]</span>'


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '3.801': {'t': p('En katt smyger längs en rak häck. Diagrammet visar kattens läge.') + FIG
              + p('Vilket läge har katten vid t = 6 s?')},
    '3.804': {'t': p('En elsparkcykel kör på en rak cykelbana. Figuren visar elsparkcykelns läge.') + FIG
              + p('Hur lång tid tar det för elsparkcykeln att köra de första 100 m?')},
    '3.828': {'t': p('En vagns a-t-graf ligger på t-axeln under hela mätningen. Vad betyder det för vagnens rörelse?')},
}
