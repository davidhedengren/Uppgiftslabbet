"""Kvalitetslyftet omgång 53: riktningsfrågor som upprepade exakt samma situation ställs på nya sätt.

    python -X utf8 tools/riktningsfragor-2026-12-23.py [--skriv]

Fy2 3.145–3.160 var åtta situationer (ström in/ut, P på fyra sidor) som kom två gånger var. 3.153–3.160 frågar nu
efter strömmens riktning, efter rätt punkt, efter två punkter eller efter vad som händer när strömmen vänds.
Fy2 3.464 var samma situation som 3.165, Fy1 4.1052 samma fråga som 4.469.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BLÅ, MÖRK, GRÅ, RÖD = '#205c9d', '#263748', '#8293a5', '#b5453c'
LÄGE = {'ovan': (0, -62), 'höger': (80, 0), 'under': (0, 62), 'vänster': (-80, 0)}
RIKT = {'uppåt': (0, -1), 'nedåt': (0, 1), 'höger': (1, 0), 'vänster': (-1, 0)}


def text(x, y, s, farg=MÖRK, kursiv=False):
    return (f'<text x="{x}" y="{y}" fill="{farg}" font-family="Arial,sans-serif" font-size="20" text-anchor="middle"'
            + (' font-style="italic"' if kursiv else '') + f'>{s}</text>')


def pil(x, y, rikt, langd, farg, bredd=3):
    dx, dy = RIKT[rikt]
    x2, y2 = x + dx * langd, y + dy * langd
    bx, by = x2 - dx * 12, y2 - dy * 12
    return (f'<line x1="{x}" y1="{y}" x2="{bx}" y2="{by}" stroke="{farg}" stroke-width="{bredd}"/>'
            f'<polygon points="{x2},{y2} {bx + dy * 6},{by + dx * 6} {bx - dy * 6},{by - dx * 6}" fill="{farg}"/>')


def ledare(strom, x=210, y=100):
    d = f'<circle cx="{x}" cy="{y}" r="15" fill="white"/><circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{BLÅ}" stroke-width="2"/>'
    if strom == 'in':
        d += f'<line x1="{x - 5}" y1="{y - 5}" x2="{x + 5}" y2="{y + 5}" stroke="{BLÅ}" stroke-width="2"/><line x1="{x - 5}" y1="{y + 5}" x2="{x + 5}" y2="{y - 5}" stroke="{BLÅ}" stroke-width="2"/>'
    elif strom == 'ut':
        d += f'<circle cx="{x}" cy="{y}" r="4" fill="{BLÅ}"/>'
    else:
        d += text(x, y + 7, '?', BLÅ)
    return d


def fig(alt, strom, punkter, falt=None):
    """punkter: {namn: läge}. falt: (namn, riktning) ritar flödestätheten som en pil i punkten."""
    d = [f'<span class="fig smal"><svg xmlns="http://www.w3.org/2000/svg" width="420" height="200" viewBox="0 0 420 200" role="img" aria-label="{alt}"><title>{alt}</title>']
    for namn, lage in punkter.items():
        dx, dy = LÄGE[lage]
        d.append(f'<line x1="210" y1="100" x2="{210 + dx}" y2="{100 + dy}" stroke="{GRÅ}" stroke-width="1.5" stroke-dasharray="5 5"/>')
    d.append(ledare(strom))
    if strom in ('in', 'ut'):
        d.append(text(234, 82, 'I', MÖRK, True))
    for namn, lage in punkter.items():
        dx, dy = LÄGE[lage]
        x, y = 210 + dx, 100 + dy
        if falt and falt[0] == namn:
            d.append(pil(x, y, falt[1], 52, RÖD))
            fx, fy = RIKT[falt[1]]
            d.append(text(x + fx * 66 + (16 if fy else 0), y + fy * 44 + (7 if fx else 6), 'B', RÖD, True))
        d.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{MÖRK}"/>')
        d.append(text(x + {'höger': 22, 'vänster': -22, 'ovan': 22, 'under': 22}[lage], y + {'höger': 7, 'vänster': 7, 'ovan': 4, 'under': 12}[lage], namn))
    return ''.join(d) + '</svg></span>'


def facit(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            + ''.join(f'<li><p class="facit-rubrik">{r}</p>' + ''.join(d if d.startswith('<') else f'<p>{d}</p>' for d in delar) + '</li>' for r, *delar in steg)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def alt(*rader):
    return [{'txt': t, 'ratt': k is None, **({'kommentar': k} if k else {})} for t, k in rader]


VARV = {'in': 'medurs', 'ut': 'moturs'}
PAPPER = {'in': 'in i pappret', 'ut': 'ut ur pappret'}
HAND = {s: ('Högerhandsregeln', f'Tummen pekar {PAPPER[s]} längs strömmen. Fingrarna böjer sig då {VARV[s]} runt ledaren.') for s in VARV}


def strom_fraga(q, inledning, lage, falt, strom):
    """Fältet i P är givet, strömmen söks."""
    andra = 'ut' if strom == 'in' else 'in'
    var = {'ovan': 'ovanför', 'under': 'under', 'höger': 'till höger om', 'vänster': 'till vänster om'}[lage]
    at = falt if falt in ('uppåt', 'nedåt') else 'åt ' + falt
    q['t'] = (f'<p>{inledning} Punkten P ligger {var} ledaren. Där pekar magnetfältet {at}.</p>'
              + fig(f'Ledare sedd från änden, strömmen är okänd. I punkten P {var} ledaren pekar magnetfältet {at}.', '?', {'P': lage}, ('P', falt))
              + '<p>Åt vilket håll går strömmen i ledaren?</p>')
    q['s'] = facit([(f'Fältet går {VARV[strom]} runt ledaren', f'{var[0].upper() + var[1:]} ledaren pekar ett {VARV[strom]} fält {at}.'),
                    ('Högerhandsregeln', f'När fingrarna böjer sig {VARV[strom]} runt ledaren pekar tummen {PAPPER[strom]}. Tummen visar strömmens riktning.')],
                   f'Strömmen går {PAPPER[strom]}.')
    vinkelratt = 'Ledaren är vinkelrät mot pappret, så strömmen kan bara gå in i eller ut ur pappret.'
    rader = {PAPPER[strom]: None, PAPPER[andra]: f'Då går fältet {VARV[andra]} runt ledaren, och i P pekar det åt motsatt håll.',
             'uppåt': vinkelratt, 'nedåt': vinkelratt}
    q['alternativ'] = alt(*rader.items())
    q['ledtrad'] = '<p>Går fältet medurs eller moturs runt ledaren? Vart pekar då höger tumme?</p>'


def punkt_fraga(q, inledning, strom, riktning, ratt):
    """Fyra punkter runt ledaren. I vilken pekar fältet åt det givna hållet?"""
    pos = {'A': 'ovan', 'B': 'höger', 'C': 'under', 'D': 'vänster'}
    if strom == 'in':
        falt = {'A': 'åt höger', 'B': 'nedåt', 'C': 'åt vänster', 'D': 'uppåt'}
    else:
        falt = {'A': 'åt vänster', 'B': 'uppåt', 'C': 'åt höger', 'D': 'nedåt'}
    assert falt[ratt] == riktning
    q['t'] = (f'<p>{inledning} Punkterna A, B, C och D ligger runt ledaren.</p>'
              + fig(f'Ledare med ström {PAPPER[strom]}. A ligger ovanför, B till höger om, C under och D till vänster om ledaren.', strom, pos)
              + f'<p>I vilken av punkterna pekar magnetfältet {riktning}?</p>')
    var = {'A': 'Ovanför ledaren', 'B': 'Till höger om ledaren', 'C': 'Under ledaren', 'D': 'Till vänster om ledaren'}
    q['s'] = facit([HAND[strom], ('Följ fältet runt ledaren', f'{var[ratt]} går ett {VARV[strom]} fält {riktning}.')], f'I punkten {ratt}.')
    q['alternativ'] = alt(*[(p, None if p == ratt else f'I {p} pekar fältet {falt[p]}. Med strömmen {PAPPER[strom]} går fältet {VARV[strom]} runt ledaren.') for p in 'ABCD'])
    q['ledtrad'] = '<p>Åt vilket håll går fältet runt ledaren, medurs eller moturs? Vilken väg pekar det i var och en av punkterna?</p>'


def tva_punkter(q, inledning, strom, lagen, svar):
    (lp, lq), (sp, sq) = lagen, svar
    namn = {'ovan': 'ovanför', 'under': 'under', 'höger': 'till höger om', 'vänster': 'till vänster om'}
    q['t'] = (f'<p>{inledning} Punkten P ligger {namn[lp]} ledaren och punkten Q lika långt {namn[lq]} ledaren.</p>'
              + fig(f'Ledare med ström {PAPPER[strom]}. P ligger {namn[lp]} ledaren och Q {namn[lq]} ledaren.', strom, {'P': lp, 'Q': lq})
              + '<p>Åt vilket håll pekar magnetfältet i P och i Q?</p>')
    q['s'] = facit([HAND[strom], ('Fältet i punkterna P och Q', f'I P går ett {VARV[strom]} fält {sp}. På andra sidan av ledaren, i Q, går det {sq}.')],
                   f'Magnetfältet pekar {sp} i P och {sq} i Q.')
    runt = 'Fältet går runt ledaren. På motsatta sidor av ledaren pekar det därför åt motsatta håll.'
    q['alternativ'] = alt((f'{sp} i P och {sq} i Q', None),
                          (f'{sq} i P och {sp} i Q', f'Det är motsatta riktningar. Med strömmen {PAPPER[strom]} går fältet {VARV[strom]} runt ledaren.'),
                          (f'{sp} i både P och Q', runt), (f'{sq} i både P och Q', runt))
    q['ledtrad'] = '<p>Åt vilket håll går fältet runt ledaren? Kan det peka åt samma håll på båda sidor?</p>'


def fig_kraft():
    a = 'Ledare med strömmen åt höger. Den magnetiska kraften på ledaren pekar nedåt.'
    return (f'<span class="fig smal"><svg xmlns="http://www.w3.org/2000/svg" width="420" height="200" viewBox="0 0 420 200" role="img" aria-label="{a}"><title>{a}</title>'
            '<line x1="70" y1="80" x2="350" y2="80" stroke="#b87333" stroke-width="8" stroke-linecap="round"/>'
            '<polygon points="142,80 124,70 124,90" fill="#7a2f1d"/><polygon points="308,80 290,70 290,90" fill="#7a2f1d"/>'
            + text(300, 58, 'I', MÖRK, True) + pil(210, 84, 'nedåt', 70, RÖD, 4) + text(230, 146, 'F', RÖD, True) + '</svg></span>')


def main(skriv):
    k = Kortbyte('fy2')

    def kort(uid, f, *a):
        q = k.kopia(uid)
        f(q, *a)
        assert sum(x['ratt'] for x in q['alternativ']) == 1
        k.byt(q)

    kort('3.153', strom_fraga, 'Du ser en rak ledare från änden.', 'ovan', 'vänster', 'ut')
    kort('3.154', punkt_fraga, 'En rak tråd leder ström in i pappret.', 'in', 'uppåt', 'D')
    kort('3.155', tva_punkter, 'En rak tråd leder ström ut ur pappret.', 'ut', ('vänster', 'höger'), ('nedåt', 'uppåt'))
    kort('3.156', strom_fraga, 'En rak ledare går vinkelrätt genom pappret.', 'höger', 'nedåt', 'in')
    kort('3.157', punkt_fraga, 'En kabel leder ström ut ur pappret.', 'ut', 'åt höger', 'C')
    kort('3.158', tva_punkter, 'En rak ledare leder ström in i pappret.', 'in', ('ovan', 'under'), ('åt höger', 'åt vänster'))
    kort('3.159', strom_fraga, 'En metalltråd går vinkelrätt genom pappret.', 'vänster', 'nedåt', 'ut')

    q = k.kopia('3.160')
    q['t'] = ('<p>En rak ledare leder ström in i pappret. Punkten P ligger ovanför ledaren. Sedan vänds strömmen, så att den går ut ur pappret i stället.</p>'
              + fig('Ledare med ström in i pappret innan strömmen vänds. P ligger ovanför ledaren.', 'in', {'P': 'ovan'})
              + '<p>Vad händer med magnetfältet i P när strömmen vänds?</p>')
    q['s'] = facit([('Före: strömmen in i pappret', 'Med tummen in i pappret böjer sig fingrarna medurs. Ovanför ledaren pekar fältet då åt höger.'),
                    ('Efter: strömmen ut ur pappret', 'Med tummen ut ur pappret böjer sig fingrarna moturs. Ovanför ledaren pekar fältet då åt vänster.')],
                   'Magnetfältet byter riktning, från höger till vänster.')
    q['alternativ'] = alt(('Det ändras från höger till vänster.', None),
                          ('Det ändras från vänster till höger.', 'Med strömmen in i pappret går fältet medurs runt ledaren. Då pekar det åt höger ovanför ledaren från början.'),
                          ('Det pekar åt höger hela tiden.', 'När strömmen vänds byter även fältet riktning. Tummen pekar då åt andra hållet.'),
                          ('Det ändras från uppåt till nedåt.', 'Fältet går runt ledaren, inte mot den eller bort från den. Ovanför ledaren pekar det åt sidan.'))
    q['ledtrad'] = '<p>Åt vilket håll pekar fältet i P innan strömmen vänds? Vad händer när höger tumme pekar åt andra hållet?</p>'
    k.byt(q)

    q = k.kopia('3.464')
    q['t'] = ('<p>En ledare för ström åt höger. Den ligger i ett magnetfält som är vinkelrätt mot pappret. Den magnetiska kraften på ledaren pekar nedåt i figuren.</p>'
              + fig_kraft() + '<p>Vilken riktning har magnetfältet?</p>')
    q['s'] = facit([('Pröva fält in i pappret med högerhandsregeln', 'Med tummen åt höger och fingrarna in i pappret är handflatan vänd uppåt. Kraften skulle då peka uppåt.'),
                    ('Kraften pekar nedåt, så fältet har motsatt riktning', 'Med tummen åt höger och fingrarna ut ur pappret är handflatan vänd nedåt. Det stämmer med figuren.')],
                   'Magnetfältet är riktat ut ur pappret.')
    q['alternativ'] = alt(('ut ur pappret', None), ('in i pappret', 'Med fältet in i pappret pekar kraften uppåt när strömmen går åt höger.'),
                          ('uppåt', 'Magnetfältet är vinkelrätt mot pappret. Det kan bara vara riktat in i eller ut ur pappret.'),
                          ('nedåt', 'Kraften är vinkelrät mot magnetfältet. De kan inte ha samma riktning.'))
    q['alternativ'][0]['kommentar'] = 'Tummen följer strömmen åt höger. När fingrarna pekar ut mot dig är handflatan vänd nedåt, precis som kraften i figuren.'
    q['ledtrad'] = '<p>Pröva med högerhandsregeln. Åt vilket håll skulle kraften peka om fältet gick in i pappret?</p>'
    k.byt(q)
    k.spara(skriv)

    f = Kortbyte('fy1')
    q = f.kopia('4.1052')
    q['t'] = '<p>En astronaut har massan 80 kg på jorden och reser till månen.</p><p>Vilken massa och vilken tyngd har astronauten på månen?</p>'
    q['kgInstruktion'] = 'Tyngdaccelerationen på månen är 1,62 m/s².'
    q['s'] = facit([('Massan är mängden materia', 'Den är densamma var astronauten än befinner sig, 80 kg.'),
                    (r'Tyngdkraft: \(F_g=mg\)', r'<div class="facit-matte">\[F_g=80\cdot1{,}62\approx130\ \mathrm N\]</div>')],
                   'Massan är 80 kg och tyngden är 130 N.')
    q['alternativ'] = alt(('80 kg och 130 N', None), ('13 kg och 130 N', 'Tyngden stämmer, men massan ändras inte när man reser till månen.'),
                          ('80 kg och 790 N', 'Massan stämmer, men 790 N är tyngden på jorden. På månen är tyngdaccelerationen mindre.'),
                          ('13 kg och 790 N', 'Du har bytt plats på massa och tyngd. Det är tyngden som blir mindre på månen.'))
    q['alternativ'][0]['kommentar'] = r'Mängden materia är lika stor överallt. På månen är tyngdkraften \(80\cdot1{,}62\approx130\ \mathrm N\), ungefär en sjättedel av värdet på jorden.'
    q['ledtrad'] = '<p>Vilken av storheterna beror på var man är? Vilken formel ger den andra?</p>'.replace('den andra', 'tyngden')
    f.byt(q)
    f.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
