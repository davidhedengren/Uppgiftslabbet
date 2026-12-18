"""Språkfynd i Fy2 och två givna standardvärden för g. Skriv med --skriv."""
import sys
from fas5_hjalp import kor


def byt(*par, **extra):
    def justera(g):
        text, svg, figur = g['t'].partition('<svg')
        for gammal, ny in par:
            assert text.count(gammal) == 1, (g['id'], gammal)
            text = text.replace(gammal, ny)
        assert not any(g.get(k) for k in extra), g['id']
        return dict(t=text + svg + figur, **extra)
    return justera


val = (' Välj ett alternativ.', '')
horisontell = ('vågrät ', 'horisontell ')
kraft = ('sammanlagda magnetiska kraften', 'resulterande magnetiska kraften')
tyngd = (' Använd g = 9,82 m/s².', '')

omraden = {
    'magnetism': {
        '3.568': byt(val),
        '3.569': byt(val),
        '3.570': byt(horisontell, ('är vågrätt mot norr', 'är riktat horisontellt mot norr')),
        '3.572': byt(horisontell, ('Vilken kraft verkar på ledaren? Välj storlek och riktning.',
                                   'Hur stor är den magnetiska kraften på ledaren och åt vilket håll verkar den?')),
        '3.573': byt(kraft),
        '3.575': byt(horisontell, tyngd, ('Strömmen ökas långsamt åt höger.',
                                        'Strömmen går åt höger och ökas långsamt.'),
                     svarTabell=[[.00102*9.81/(.032*.080)]]),
        '3.576': byt(horisontell, (' Ange svaret i mT.', '')),
        '3.579': byt(kraft),
        '3.580': byt(tyngd),
    },
    'orsted': {'3.583': byt(('sammanlagda magnetfältet', 'resulterande magnetfältet'))},
    'kosmologi': {
        '5.487': byt((' Ange hastigheten med tecken och välj riktningen bort från oss som positiv.', ''),
                     kgInstruktion='Riktningen bort från oss räknas som positiv.')
    }
}

if __name__ == '__main__':
    for omrade, poster in omraden.items():
        kor('uppgifter2.js', omrade, poster, '--skriv' in sys.argv)
