"""Kvalitetslyftet omgång 86: uppmaningen står en gång, villkoren före frågan och ledtråden räknar inte.

    python -X utf8 tools/en-uppmaning-racker-2026-12-23.py [--skriv]
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

GRADER = [('<p>Omvandla mellan grader och radianer.</p>', '')]
BYT = {
    'fy1': {
        # inledningen sa samma sak som varje del
        '5.503': [('<p>Beräkna rörelseenergin.</p>', '')],
        '7.31': [('<p>Omvandla temperaturen.</p>', '')],
        # förutsättningarna före frågan
        '4.410': [('<p>En bil accelererar framåt på en horisontell väg och luftmotståndet är märkbart.</p>',
                   '<p>En bil accelererar rakt fram på en horisontell väg. Luftmotståndet är märkbart, men bortse från rullmotståndet.</p>'),
                  ('<p>Bortse från rullmotståndet. Bilen rör sig rakt fram utan vertikal acceleration.</p>', '')],
        '4.411': [('<p>En cyklist slutar trampa på plan väg och farten minskar.</p>', '<p>En cyklist slutar trampa på en rak, horisontell väg och farten minskar.</p>'),
                  ('<p>Rita pilar som visar alla krafter. Åt vilket', '<p>Rita pilar som visar alla krafter på cykeln och cyklisten tillsammans. Låt en pil visa luft- och rullmotståndet. Åt vilket'),
                  ('<p>Visa krafterna på cykeln och cyklisten tillsammans på en rak, horisontell väg. Samla luft- och rullmotstånd i en kraft.</p>', '')],
        '4.412': [('<p>En person står på en våg i en hiss som accelererar nedåt.</p>',
                   r'<p>En person står på en våg i en hiss som accelererar nedåt. Accelerationen är mindre än tyngdaccelerationen \(g\). Personen rör inte hissens väggar.</p>'),
                  ('<p>Rita pilar som visar alla krafter. Åt vilket', '<p>Rita pilar som visar alla krafter på personen. Åt vilket'),
                  (r'<p>Visa bara krafterna på personen. Accelerationen nedåt är mindre än tyngdaccelerationen \(g\). Personen står på vågen och rör inte hissens väggar.</p>', '')],
        '3.75': [('<p>Diagrammet visar hastigheten hos en boll som kastas rakt uppåt.</p>',
                  r'<p>Diagrammet visar hastigheten hos en boll som kastas rakt uppåt. Där kan du läsa av att \(v(0)=19{,}6\) m/s och \(v(3)=-9{,}8\) m/s.</p>'),
                 (r' Figuren visar att \(v(0)=19{,}6\) m/s och \(v(3)=-9{,}8\) m/s.', '')],
    },
    'ma1': {
        '0.199': [('Vad är 400 delat med 20?', 'Vad blir 398 avrundat till hundratal? Vad blir 19 avrundat till tiotal?')],
        '0.923': [('Vad är 20 kWh gånger 2 kr? Hur många dagar är ett år?', 'Vilka runda tal ligger nära 18 och 1,95? Hur många dagar är ett år?')],
        '3.527': [('Vad är 120 000 delat med 8?', 'Hur många lika stora delar ska lånet betalas i?')],
        '4.525': [('Hur många kvadratmeter blir det på 4,5 gånger 2,0?', 'Hur räknar man ut arean av rabatten när längden och bredden är kända?')],
        '7.109': [('Vad är 7 gånger 50?', r'Vilka runda tal ligger nära 6,9 och 51?')],
        '7.415': [('Vad är 45 cm gånger 20? Hur många meter är det?', 'Hur många gånger längre än modellen är båten? Hur många meter blir det?')],
        '7.435': [('Vad får var och en om 6 000 kr delas på 10 personer?', 'Vilka runda tal ligger nära 6 070 och 11?')],
        '7.536': [('Hur mycket är 3 600 kg delat med 6?', 'Hur räknar man ut en sjättedel av brottlasten?')],
    },
    'matf1': {
        '2.689': [('<p>Omvandla mellan bas 2 och bas 10.</p>', '')],
        '2.690': [('<p>Omvandla mellan baserna.</p>', '')],
        # sista delen frågar efter en siffra, inte en rest
        '2.684': [('<p>Bestäm resten utan räknare.</p>', '<p>Använd inte räknare.</p>'),
                  (r'\(2^{101}\) divideras med 3.', r'Vilken rest får man när \(2^{101}\) divideras med 3?'),
                  (r'\(2^{101}\) divideras med 7.', r'Vilken rest får man när \(2^{101}\) divideras med 7?'),
                  (r'\(3^{456}\) divideras med 7.', r'Vilken rest får man när \(3^{456}\) divideras med 7?')],
    },
    'mato1': {},
    'mato2': {
        **{i: GRADER for i in ('1.27', '1.171', '1.286', '2.588')},
        '1.56': [('Svara i radianer. Svara med deras x-värden i radianer.', r'Svara med asymptoternas \(x\)-värden i radianer.')],
        # 1 + 7 är inte 3 + 4
        '4.728': [(r' Summan \(1+7=3+4\) säger inget om avståndet.', ' Det ligger längre bort från origo.')],
        '1.345': [('Vinkeln x mäts', r'Vinkeln \(x\) mäts'),
                  ('Svara i radianer. Svara med tre decimaler; x i radianer. Avrunda till tre decimaler.', 'Svara med tre decimaler.')],
    },
}
# kortets instruktion var delarnas instruktioner i en rad utan att säga vilken del de gällde
PER_DEL = {'mato1': ['2.780', '2.781', '2.783', '2.792', '2.793', '2.795', '2.796'], 'mato2': ['1.56', '2.266']}
FALT = ('t', 'spelIntro', 'fraga', 'spelDelar', 'ledtrad', 'kgInstruktion', 'kommentar', 'alternativ')


def strangar(x, a, b, falt=None):
    if isinstance(x, str):
        return x.replace(a, b) if falt in FALT else x
    if isinstance(x, list):
        return [strangar(v, a, b, falt) for v in x]
    if isinstance(x, dict):
        return {n: strangar(v, a, b, n) for n, v in x.items()}
    return x


if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Strangbyte(kurs)
        for i in PER_DEL.get(kurs, []):
            q = copy.deepcopy(k.kopia(i))
            grupper = {}
            for d in q['spelDelar']:
                if d.get('kgInstruktion'):
                    grupper.setdefault(d['kgInstruktion'], []).append(d['etikett'].rstrip(')') + ')')
            q['kgInstruktion'] = ' '.join('%s %s' % (' och '.join(e), v) for v, e in grupper.items())
            assert len(q['kgInstruktion']) < 320, i
            if q != k.kopia(i):
                k.byt(q)
        for i, par in kort.items():
            fore = k.kopia(i)
            ny = copy.deepcopy(fore)
            for a, b in par:
                if b and b in ny['t'] + ny.get('ledtrad', '') + ny.get('kgInstruktion', '') + str(ny.get('alternativ', '')):
                    continue
                ny2 = strangar(ny, a, b)
                if ny2 == ny and b:
                    print('  hittades inte:', kurs, i, a)
                ny = ny2
            if ny != fore:
                k.byt(ny)
        k.spara('--skriv' in sys.argv)
