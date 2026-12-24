#!/usr/bin/env python3
r"""Omgång 208: flervalskort som frågade samma sak som grannkortet får en egen fråga.

Tre av elva kompasskort i Fy2 vänds: eleven ser kompassnålen och ska avgöra vilken ände av magneten som är nordpol.
Ett kort om kilopris i Ma1 handlar om bensinförbrukning, och tre teckenstudier i Ma3c har fått derivator av annan form.

Körs: python -X utf8 tools/tvillingkort-flerval-2026-12-24.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

spec = importlib.util.spec_from_file_location('tvilling', HAR / 'tvillingkort-2026-12-24.py')
tvilling = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tvilling)
steg, facit = tvilling.steg, tvilling.facit


def val(*rader):
    return [{'txt': t, 'ratt': r, 'kommentar': k} for t, r, k in rader]


def tabell(rad0, tecken, pilar):
    return (r'\begin{array}{c|' + 'c' * (len(tecken)) + '}x & ' + ' & '.join(rad0) + r' \\ \hline '
            + "f'(x) & " + ' & '.join(tecken) + r'\\ f(x) & ' + ' & '.join(pilar) + r'\end{array}')


def magnetfigur(ruta, rektar, texter, cx, cy, riktning, etikett):
    """Magnet med ändarna A och B i samma färg, och en kompass där nålens nordände är röd."""
    nal = {'höger': f'M{cx} {cy - 5}L{cx + 15} {cy}L{cx} {cy + 5}Z', 'vänster': f'M{cx} {cy - 5}L{cx - 15} {cy}L{cx} {cy + 5}Z',
           'uppåt': f'M{cx - 5} {cy}L{cx} {cy - 15}L{cx + 5} {cy}Z', 'nedåt': f'M{cx - 5} {cy}L{cx} {cy + 15}L{cx + 5} {cy}Z'}
    mot = {'höger': 'vänster', 'vänster': 'höger', 'uppåt': 'nedåt', 'nedåt': 'uppåt'}[riktning]
    x, y, b, h = rektar[0]
    x2, y2, b2, h2 = rektar[1]
    hel = (x, y, b + b2, h) if y == y2 else (x, y, b, h + h2)
    ram = ''.join(f'<rect x="{r[0]}" y="{r[1]}" width="{r[2]}" height="{r[3]}" fill="#66727f"/>' for r in rektar)
    ram += f'<rect x="{hel[0]}" y="{hel[1]}" width="{hel[2]}" height="{hel[3]}" fill="none" stroke="#243447" stroke-width="2"/>'
    ram += (f'<path d="M{x2} {y2}L{x2} {y2 + h2}" stroke="#243447" stroke-width="2"/>' if y == y2
            else f'<path d="M{x2} {y2}L{x2 + b2} {y2}" stroke="#243447" stroke-width="2"/>')
    ram += ''.join(f'<text x="{tx}" y="{ty}" font-family="Arial,sans-serif" font-size="22" text-anchor="middle" fill="white">{t}</text>' for t, tx, ty in texter)
    kompass = (f'<circle cx="{cx}" cy="{cy}" r="23" fill="#f5f8fc" stroke="#243447" stroke-width="2"/>'
               f'<path d="{nal[mot]}" fill="#ffffff" stroke="#243447" stroke-width="1.5"/><path d="{nal[riktning]}" fill="#b74738" stroke="#243447" stroke-width="1.5"/>'
               f'<text x="{cx + 32}" y="{cy + 6}" font-family="Arial,sans-serif" font-size="19" text-anchor="start" fill="#243447">P</text>')
    return (f'<span class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="{ruta}" role="img" aria-label="{etikett}" '
            f'style="width:100%;max-width:480px"><rect width="480" height="345" fill="white"/>{ram}{kompass}</svg></span>')


LIGGANDE = [(160, 135, 80, 40), (240, 135, 80, 40)]
LIGGTEXT = [('A', 200, 163), ('B', 280, 163)]


def polkort(lage, figur, riktning, s, komm_a, komm_b, a_ratt, ledtrad):
    return {
        't': (f'<p>En stavmagnet har ändarna A och B. {lage} Den röda änden av kompassnålen är nordänden och pekar {riktning}.</p>{figur}'
              '<p>Vilken ände av magneten är nordpol? Bortse från jordens magnetfält.</p>'),
        's': s, 'ledtrad': f'<p>{ledtrad}</p>',
        'alternativ': val(('A är nordpol och B är sydpol', a_ratt, komm_a), ('A är sydpol och B är nordpol', not a_ratt, komm_b),
                          ('A och B är båda nordpoler', False, 'En stavmagnet har alltid en nordpol och en sydpol.')),
    }


KORT = {
    'fy2': {
        '3.232': polkort('En kompass ligger i punkten P, mitt nedanför magneten i bilden.',
                         magnetfigur('0 120 480 190', LIGGANDE, LIGGTEXT, 240, 255, 'höger',
                                     'Stavmagnet med änden A till vänster och B till höger. Under magneten ligger en kompass i P. Nålens röda ände pekar åt höger.'),
                         'åt höger',
                         facit([steg('Nordänden pekar i fältets riktning', text='Fältet i P går åt höger, från A-sidan mot B-sidan.'),
                                steg('Fältet utanför en stavmagnet går från nordpol till sydpol', text='A är alltså nordpol och B är sydpol.')],
                               'A är nordpol.'),
                         'Fältet i P går åt höger, från A mot B. Utanför magneten går fältet från nordpol till sydpol.',
                         'Då skulle fältet nedanför magneten gå från B mot A, åt vänster.', True,
                         'Åt vilket håll går fältet i P? Går fältet utanför magneten från eller mot nordpolen?'),
        '3.236': polkort('En kompass ligger i punkten P, mitt nedanför magneten i bilden.',
                         magnetfigur('0 120 480 190', LIGGANDE, LIGGTEXT, 240, 255, 'vänster',
                                     'Stavmagnet med änden A till vänster och B till höger. Under magneten ligger en kompass i P. Nålens röda ände pekar åt vänster.'),
                         'åt vänster',
                         facit([steg('Nordänden pekar i fältets riktning', text='Fältet i P går åt vänster, från B-sidan mot A-sidan.'),
                                steg('Fältet utanför en stavmagnet går från nordpol till sydpol', text='B är alltså nordpol och A är sydpol.')],
                               'B är nordpol.'),
                         'Då skulle fältet nedanför magneten gå från A mot B, åt höger.',
                         'Fältet i P går åt vänster, från B mot A. Utanför magneten går fältet från nordpol till sydpol.', False,
                         'Vad visar nålens nordände om fältet i P? Från vilken pol kommer fältet?'),
        '3.238': polkort('En kompass ligger i punkten P, nedanför änden B.',
                         magnetfigur('0 75 480 245', [(220, 95, 40, 65), (220, 160, 40, 65)], [('A', 240, 135), ('B', 240, 201)], 240, 280, 'uppåt',
                                     'Stående stavmagnet med änden A överst och B nederst. Under B ligger en kompass i P. Nålens röda ände pekar uppåt, mot B.'),
                         'uppåt i bilden',
                         facit([steg('Nordänden pekar i fältets riktning', text='Fältet i P går uppåt, in mot änden B.'),
                                steg('Fältet går in i sydpolen och ut från nordpolen', text='B är alltså sydpol och A är nordpol.')],
                               'A är nordpol.'),
                         'Fältet i P går in mot B, så B är sydpol. Då är A nordpol.',
                         'Vid en nordpol går fältet ut från magneten. Då skulle nordänden peka bort från B.', True,
                         'Går fältet in mot änden B eller ut från den? Vid vilken pol gör fältet så?'),
    },
    'ma1': {
        '0.835': {
            't': '<p>Bil A drar 2,8 liter bensin på 40 km. Bil B drar 3,6 liter på 60 km. För båda bilarna är förbrukningen proportionell mot sträckan. Vilken bil drar minst bensin per mil?</p>',
            'ledtrad': '<p>Hur många mil är 40 km och 60 km? Hur mycket drar varje bil på en mil?</p>',
            's': facit([steg('Gör om sträckorna till mil', r'\begin{aligned}&40\ \text{km}=4\ \text{mil}\\&60\ \text{km}=6\ \text{mil}\end{aligned}'),
                        steg('Förbrukningen per mil för varje bil', [r'\text{A: }\frac{2{,}8}{4}=0{,}70\ \text{liter/mil}', r'\text{B: }\frac{3{,}6}{6}=0{,}60\ \text{liter/mil}'])],
                       'Bil B'),
            'alternativ': val(('Bil A', False, 'Bil A drar mindre totalt, men den har kört en kortare sträcka. På en mil drar den 0,70 liter.'),
                              ('Bil B', True, 'Bil B drar 0,60 liter per mil och bil A drar 0,70 liter per mil.')),
        },
    },
    'mato1': {
        '3.926': {
            't': r"<p>För en funktion \(f\) gäller \(f'(x)=x^2(x-6)\). Vilken sorts punkt har grafen där \(x=0\)?</p>",
            'ledtrad': r'<p>Vilket tecken har derivatan när \(x\) är lite mindre än 0? Vilket tecken har den när \(x\) är lite större än 0?</p>',
            's': facit([steg(r'\(x^2\) är aldrig negativ, så tecknet bestäms av \(x-6\)', tabell(['', '0', ''], ['-', '0', '-'], [r'\searrow', r'\text{terrass}', r'\searrow']),
                             r'Nära \(x=0\) är \(x-6\) negativ. Derivatan är därför negativ på båda sidor.'),
                        steg(r'Inget teckenbyte vid \(x=0\)', text='Funktionen avtar på båda sidor. Punkten har horisontell tangent men är ingen extrempunkt: en terrasspunkt.')],
                       'En terrasspunkt'),
            'alternativ': val(('En terrasspunkt', True, r'Faktorn \(x^2\) byter inte tecken vid \(x=0\), så derivatan är negativ både före och efter.'),
                              ('En maximipunkt', False, 'Derivatan är negativ på båda sidor, så den går inte från + till −.'),
                              ('En minimipunkt', False, r'Minimipunkten ligger där \(x=6\). Vid \(x=0\) är derivatan negativ på båda sidor.')),
        },
        '3.974': {
            't': r"<p>För en funktion gäller \(f'(x)=4x-12\). Har \(f\) ett lokalt maximum eller ett lokalt minimum där \(x=3\)?</p>",
            's': facit([steg(r'Derivatan är 0 när \(x=3\)', r'4\cdot3-12=0'),
                        steg('Teckentabell för den linjära derivatan', tabell(['', '3', ''], ['-', '0', '+'], [r'\searrow', r'\text{min}', r'\nearrow']))],
                       'Ett lokalt minimum'),
            'alternativ': val(('Ett lokalt minimum', True, r'Derivatan är negativ före \(x=3\) och positiv efter.'),
                              ('Ett lokalt maximum', False, r'Derivatan går från − till + vid \(x=3\), inte från + till −.'),
                              ('En terrasspunkt', False, r'Derivatan byter tecken vid \(x=3\), så det är ingen terrasspunkt.')),
        },
        '3.1086': {
            't': r"<p>För en funktion gäller \(f'(x)=18-3x\). Har \(f\) ett lokalt maximum eller ett lokalt minimum där \(x=6\)?</p>",
            's': facit([steg(r'Derivatan är 0 när \(x=6\)', r'18-3\cdot6=0'),
                        steg('Teckentabell för den linjära derivatan, som har negativ lutning', tabell(['', '6', ''], ['+', '0', '-'], [r'\nearrow', r'\text{max}', r'\searrow']))],
                       'Ett lokalt maximum'),
            'alternativ': val(('Ett lokalt minimum', False, r'Derivatan går från + till − vid \(x=6\), inte från − till +.'),
                              ('Ett lokalt maximum', True, r'Derivatan är positiv före \(x=6\) och negativ efter.'),
                              ('En terrasspunkt', False, r'Derivatan byter tecken vid \(x=6\), så det är ingen terrasspunkt.')),
        },
    },
}

if __name__ == '__main__':
    for kurs, kort in KORT.items():
        k = Kortbyte(kurs)
        for uid, falt in kort.items():
            q = k.kopia(uid)
            if any(q.get(f) != v for f, v in falt.items()):
                q.update(falt)
                k.byt(q)
        k.spara('--skriv' in sys.argv)
