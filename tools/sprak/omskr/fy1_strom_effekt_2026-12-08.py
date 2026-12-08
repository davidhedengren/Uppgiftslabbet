# Fy1 ström och effekt: genomläsning 2026-12-08 av de 32 kort som tillkommit efter 2026-11-18.
# 24 kort lät redan som lärarens egna. Åtta skrivs om:
# - 8.827, 8.831, 5.761 och 5.763 avslutades med en svarsinstruktion (”, i coulomb?”, ”, i kC?”, ”, i kWh?”). Nu frågar de
#   ”Hur många coulomb/kC/kWh …?”, så enheten följer av frågan.
# - 8.830 frågade efter strömmen ”i medel” (nu ”i medeltal”), och 8.832 hade villkoret ”om det är tomt från början” sist.
# - 5.762 saknade sammanhang (nu en vinsch), och 5.772 frågade ”Vilken fart kan hissen högst ha uppåt med konstant fart?”.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '8.827': {'t': p('Ett batteri är märkt 2 400 mAh. Hur många coulomb laddning kan batteriet ge?')},
    '8.830': {'t': p('Ett blixtnedslag för över laddningen 15 C på 0,50 ms. Hur stor är strömmen i medeltal?')},
    '8.831': {'t': p('En elbil laddas med strömmen 32 A i 6,0 timmar. Hur många kilocoulomb (kC) laddning har passerat genom laddkabeln?')},
    '8.832': {'t': p('Ett tomt batteri med kapaciteten 4 500 mAh laddas med strömmen 1,5 A. Hur lång tid tar det att ladda det helt?')},
    '5.761': {'t': p('En LED-lampa med effekten 9,0 W lyser i 5,0 timmar. Hur många kWh energi använder den?')},
    '5.762': {'t': p('En vinsch har en motor med effekten 1,5 kW. Hur lång tid tar det för motorn att uträtta arbetet 45 kJ?')},
    '5.763': {'t': p('En dammsugare med effekten 1 200 W används 40 minuter i veckan. Hur många kWh använder den per vecka?')},
    '5.772': {'t': p('En hiss med massan 500 kg drivs av en motor med effekten 12 kW. Hur snabbt kan hissen som mest åka uppåt med '
                     'konstant fart? Bortse från förluster.')},
}
