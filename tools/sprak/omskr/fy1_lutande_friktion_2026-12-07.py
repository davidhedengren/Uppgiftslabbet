# Fy1 lutande plan och friktion: genomläsning 2026-12-07 av de 47 kort som tillkommit efter 2026-11-18.
# 42 kort lät redan som lärarens egna. Fem skrivs om: 4.1206 och 4.1208 hade ”släpps från vila” (”släpps” räcker),
# 4.1199 började med en bakvänd mening om komposanten, 4.1203 hade ”Hur stor kraft parallell med rampen skjuter du med?”
# och 4.1210 hade ”med lossad handbroms … En vajer parallell med backen håller bilen”.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '4.1199': {'t': p('En låda ligger på ett plan som lutar 25°. Tyngdkraftens komposant längs planet är 30 N. Vilken massa har lådan?')},
    '4.1203': {'t': p('Du skjuter en låda med massan 25 kg uppför en ramp som lutar 15°. Du skjuter parallellt med rampen, och lådan '
                      'rör sig med konstant fart. Friktionstalet är 0,30. Hur stor kraft skjuter du med?')},
    '4.1206': {'t': p('En leksaksbil släpps överst på en 2,5 m lång ramp som lutar 10°. Friktionen är försumbar. '
                      'Vilken fart har bilen när den når slutet av rampen?')},
    '4.1208': {'t': p('En låda släpps överst på ett 3,0 m långt plan som lutar 30°. Friktionstalet är 0,20. '
                      'Hur lång tid tar det för lådan att nå botten?')},
    '4.1210': {'t': p('En bil med massan 1 100 kg står i en backe som lutar 6,0°. Handbromsen är inte åtdragen, så bilen hålls kvar '
                      'av en vajer som går längs backen. Rullmotståndet håller också emot, med 150 N. Hur stor är kraften i vajern?')},
}
