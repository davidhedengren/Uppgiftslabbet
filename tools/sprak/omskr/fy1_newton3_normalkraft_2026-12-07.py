# Fy1 newton3 och normalkraft: genomläsning 2026-12-07 av de 71 kort som tillkommit efter 2026-11-18.
# De flesta låter redan som lärarens egna prov. Fem kort ändras: två avslöjade tredje lagen i själva frågan
# (4.1044, 4.1349), ett hade omvänd ordföljd (4.1358) och två hade stela formuleringar (4.1330, 4.1331).


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '4.1044': {'t': p('Ett äpple med massan 0,20 kg faller från ett träd. Hur stor acceleration får jorden mot äpplet medan det faller?')},
    '4.1349': {'t': p('En helikopter med massan 1 600 kg står still i luften. Hur stor kraft trycker rotorn luften nedåt med?')},
    '4.1358': {'t': p('Ett glas med massan 0,35 kg står på en bricka. Alva bär brickan uppför en trappa med konstant fart.',
                      'Hur stor normalkraft verkar från brickan på glaset?')},
    '4.1330': {'t': p('Två likadana klossar A och B ligger tätt intill varandra på ett bord. Du skjuter på A så att båda '
                      'klossarna ökar farten åt höger. Bortse från friktionen.') + '[F1]'
                    + p('Rita A och B var för sig och sätt ut de horisontella krafterna på varje kloss med namn. '
                        'Vilka två krafter är kraft och motkraft? Vilken av krafterna på A är störst?')},
    '4.1331': {'t': p('En traktor drar ett släp på en plan väg och ökar farten. Rullmotståndet bromsar släpet. '
                      'Bortse från luftmotståndet och från rullmotståndet på traktorn.') + '[F1]'
                    + p('Rita traktorn och släpet var för sig och sätt ut de horisontella krafterna med namn. '
                        'Traktorn och släpet drar lika mycket i varandra. Hur kan de ändå öka farten?')},
}
