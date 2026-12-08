# Fy1 fasändring och värme: genomläsning 2026-12-08 av de 36 kort som tillkommit efter 2026-11-18.
# 28 kort lät redan som lärarens egna. Åtta skrivs om:
# - 7.262, 7.242 och 7.246 var abstrakta (”Is med temperaturen 0 °C tar upp 50 kJ”, ”Vatten med massan 0,50 kg tar upp …”,
#   ”Hur stor massa vatten kan värmas …”); nu finns ett sammanhang eller en direkt fråga.
# - 7.265 hade passivt ”tillförs 1,13 MJ”, och 7.264 började med ”Ett ämne med massan 0,20 kg är vid sin smältpunkt”.
# - 7.240 och 7.249 började med ”Man värmer/blandar”.
# - 7.252 frågade efter effekten ”i medel” (nu ”i medeltal”).


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '7.262': {'t': p('En isklump med temperaturen 0 °C ligger i solen och tar upp 50 kJ. Hur mycket av isen smälter?')},
    '7.264': {'t': p('I ett försök värms 0,20 kg av ett okänt ämne som redan har nått sin smältpunkt. Ämnet har smält helt när det '
                     'har tagit upp 18 kJ. Hur stort är ämnets smältvärme?')},
    '7.265': {'t': p('Vatten med temperaturen 100 °C kokar i en kastrull och får 1,13 MJ från spisen. Hur mycket vatten kokar bort?')},
    '7.240': {'t': p('Du värmer 2,0 kg vatten i en kastrull från 20 °C till 70 °C. Hur mycket energi tar vattnet upp?')},
    '7.249': {'t': p('Du häller 3,0 kg vatten med temperaturen 60 °C och 1,0 kg vatten med temperaturen 20 °C i en balja. '
                     'Ingen värme går förlorad. Vilken temperatur får vattnet i baljan?')},
    '7.242': {'t': p('En kastrull med 0,50 kg vatten står på spisen. Vattnet tar upp 20,9 kJ. Hur mycket ökar vattnets temperatur?')},
    '7.246': {'t': p('Hur mycket vatten kan du värma 30 K med energin 250 kJ?')},
    '7.252': {'t': p('Ett akvarium innehåller 60 kg vatten. Under en timme blir vattnet 2,0 °C varmare. Hur stor effekt tar vattnet '
                     'upp i medeltal?')},
}
