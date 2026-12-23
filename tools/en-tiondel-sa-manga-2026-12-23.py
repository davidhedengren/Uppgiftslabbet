# Omgång 75: påståenden som "tio gånger färre" och "fyra gånger svagare fält" sägs med bråkdelar:
# "en tiondel så många", "en fjärdedel så starkt fält". Frågor av typen "Hur många gånger mindre …?" står kvar.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'rättSvar'}
FARRE = [('alltså tio gånger färre', 'alltså en tiondel så många'), ('alltså hundra gånger färre', 'alltså en hundradel så många')]
NY = {
    'fy1': {
        '2.244': [('B:s minsta steg är fem gånger mindre.', 'B:s minsta steg är en femtedel så stort.')],
        '5.454': [('Massan 2,0 kg är 2,5 gånger mindre än 5,0 kg.', 'Massan 5,0 kg är 2,5 gånger så stor som 2,0 kg.')],
        '8.890': [(r'Dubbla avståndet ger \(2^2=4\) gånger svagare fält.', r'Dubbla avståndet ger ett fält som är en fjärdedel så starkt, eftersom \(2^2=4\).')],
        '9.764': [(r'Halva avståndet ger \(2^2=4\) gånger större kraft.', r'Halva avståndet ger \(2^2=4\) gånger så stor kraft.')],
        '9.797': [('eftersom månens massa är cirka 80 gånger mindre än jordens', 'eftersom jordens massa är cirka 80 gånger så stor som månens')],
        '9.813': [('Tre gånger längre bort ger nio gånger lägre dosrat.', 'Tre gånger så långt bort blir dosraten en niondel så hög.')],
        '4.1384': [('men det dubbla avståndet gör kraften fyra gånger mindre', 'men det dubbla avståndet gör kraften en fjärdedel så stor')],
        '9.894': [('blir båda krafterna fyra gånger mindre', 'blir båda krafterna en fjärdedel så stora'), ('Båda krafterna blir fyra gånger mindre', 'Båda krafterna blir en fjärdedel så stora')],
        '4.1392': [('av en tio gånger mindre tyngdkraft', 'av en tiondel så stor tyngdkraft')],
    },
    'fy2': {
        '2.104': [('blir intensiteten 16 gånger mindre, eftersom', 'blir intensiteten en sextondel så stor, eftersom')],
        '3.78': [(r'Spänningen är 20 gånger högre. Strömmen blir då 20 gånger mindre och förlusten \(20^2=400\) gånger mindre.',
                  r'Spänningen är 20 gånger så hög. Då delas strömmen med 20 och förlusten med \(20^2=400\).')],
        '4.369': [('Farten är 1,33 gånger mindre än i vakuum. Då blir även sträckan 1,33 gånger kortare.', 'Farten är farten i vakuum delad med 1,33. Sträckan ska alltså också delas med 1,33.'),
                  ('Farten är 2,42 gånger mindre än i vakuum. Då blir även sträckan 2,42 gånger kortare.', 'Farten är farten i vakuum delad med 2,42. Sträckan ska alltså också delas med 2,42.')],
        '6.354': [('I labbet ser paketet sju gånger kortare ut.', 'I labbet är paketet bara en sjundedel så långt.')],
        '4.520': [('Den tyngre har fyra gånger kortare våglängd', 'Den tyngre har en fjärdedel så lång våglängd')],
    },
    'matf1': {},
    'ma1': {
        '0.924': FARRE, '0.929': FARRE, '0.1058': FARRE,
        '7.177': [('alltså tio gånger mindre', 'alltså en tiondel så mycket'), ('alltså hundra gånger mindre', 'alltså en hundradel så mycket'), ('alltså tio gånger mer', 'alltså tio gånger så mycket')],
        '7.522': [('alltså omkring hundra gånger mindre', 'alltså omkring en hundradel så stort')],
        '7.94': [('Modellen i skala 1:20 är 20 gånger kortare', 'Skala 1:20: dela den verkliga längden med 20')],
        '7.207': [('På ritningen är allt 100 gånger kortare', 'Skala 1:100: dela den verkliga längden med 100')],
        '7.413': [('På ritningen är badkaret 20 gånger kortare', 'Skala 1:20: dela den verkliga längden med 20')],
        '7.703': [('Allt på ritningen är 50 gånger mindre.', 'Alla längder på ritningen är en femtiondel av de verkliga.')],
        '0.756': [('Mikro är tusen gånger mindre än milli.', 'Mikro är en tusendel av milli.')],
    },
}


def main(skriv, ex):
    for kurs, kort in NY.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q = k.kopia(uid)
            sedda = set()

            def ga(o):
                for n, v in (o.items() if isinstance(o, dict) else enumerate(o)):
                    if isinstance(v, str) and (n in FALT or isinstance(n, int)):
                        for a, b in par:
                            if a in v.replace('\u00a0', ' '):
                                sedda.add(a)
                                v = v.replace('\u00a0', ' ').replace(a, b) if a not in v else v.replace(a, b)
                        o[n] = v
                    elif isinstance(v, (dict, list)):
                        ga(v)
            ga(q)
            for a, b in par:
                if ex:
                    print(kurs, uid, 'OK' if a in sedda else 'SAKNAS', b)
            if sedda:
                k.byt(q)
        # Appen visar redan vilket alternativ som är rätt, så kommentaren börjar med förklaringen.
        for uid in list(k.Q):
            q = k.kopia(uid)
            for o in [q] + [d for d in q.get('spelDelar') or [] if isinstance(d, dict)]:
                for a in o.get('alternativ') or []:
                    if a.get('ratt') and str(a.get('kommentar') or '').startswith('Rätt. '):
                        a['kommentar'] = a['kommentar'][len('Rätt. '):]
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
