# Fy1 blandade krafter och blandad energi: genomläsning 2026-12-08 av de 34 kort som tillkommit efter 2026-11-18.
# 31 kort lät redan som lärarens egna. Tre skrivs om:
# - 4.1274 och 4.1286 frågade efter kraften ”i medel”. Nu frågar de efter medelkraften och luftmotståndet i genomsnitt.
# - 5.752 frågade hur stor del av rörelseenergin som ”försvinner”. Energin omvandlas, så nu frågar kortet hur stor del som
#   omvandlas till andra energiformer.
# - Sökningen efter ”i medel” i hela Fy1 gav fyra kort till (4.894, 8.834, 5.715 och 5.716). De har ”i genomsnitt”.

FIG = '<span class="fig">[F1]</span>'


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '4.1274': {'t': p('En sprinter med massan 65 kg ökar farten från 0 till 8,0 m/s på 2,0 s efter starten. Hur stor är den '
                      'resulterande medelkraften på sprintern?')},
    '4.1286': {'t': p('En fallskärmshoppare med massan 80 kg faller med farten 50 m/s. När skärmen vecklas ut bromsas farten '
                      'till 6,0 m/s på 2,0 s. Hur stort är luftmotståndet i genomsnitt under inbromsningen?')},
    '5.752': {'t': p('En vagn med massan 2,0 kg och farten 3,0 m/s krockar med en stillastående vagn med massan 1,0 kg. '
                     'Vagnarna fastnar i varandra. Hur många procent av rörelseenergin omvandlas till andra energiformer '
                     'vid stöten?')},
    '4.894': {'t': p('En lastbil (12 ton) och en personbil (1,2 ton) krockar. Under krocken är kraften från lastbilen på '
                    'personbilen i genomsnitt 60 kN.') + FIG + p('Hur stor medelacceleration får lastbilen respektive '
                                                             'personbilen under krocken?')},
    '8.834': {'t': p('En pacemaker drar i genomsnitt strömmen 8,0 µA. Batteriet har kapaciteten 1,0 Ah. Hur många år '
                    'räcker batteriet?')},
    '5.715': {'t': p('En cyklist rullar utan att trampa nedför en 150 m lång backe med höjdskillnaden 12 m. Cyklisten och '
                    'cykeln har massan 85 kg. Farten ökar från 4,0 m/s till 13 m/s. Hur stor är motståndskraften i '
                    'genomsnitt?')},
    '5.716': {'t': p('En stålkula med massan 0,20 kg släpps från höjden 2,0 m ovanför en sandlåda. Den tränger 5,0 cm ned i '
                    'sanden. Hur stor är sandens bromsande kraft i genomsnitt?')},
}
