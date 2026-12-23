# -*- coding: utf-8 -*-
"""Omgång 104: personen i frågan heter samma sak i svaren, och variabler ser ut som variabler.

Frågan sade "Juni säger …" men svarsalternativet "Eleven har rätt". Variabler som x stod ibland som vanlig bokstav bredvid
formler, och på tre kort var enheten meter eller sekund satt som en kursiv variabel.

Kör:  python -X utf8 tools/namn-och-variabler-2026-12-23.py [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ')
BYT = {
    'fy1': {
        '2.34': [('Pröva elevens regel', 'Pröva Arvids regel')],
        '9.449': [('Ingen: elevens påstående', 'Ingen: Sagas påstående')],
        '3.132': [(r'10⁷ \(s\) per år', '10⁷ sekunder per år')],
        '8.463': [(r'10⁻⁴ \(m\)', '10⁻⁴ m')],
        '4.219': [('barnets läge x från', r'barnets läge \(x\) från')],
        '4.268': [('beskriver x i Hookes', r'beskriver \(x\) i Hookes')],
    },
    'fy2': {'4.403': [('markerat x i figuren', r'markerat \(x\) i figuren')]},
    'ma1': {
        '0.584': [('den första personens sträcka', 'Annas sträcka'), ('den andra personens sträcka', 'Bertils sträcka'),
                  (r'Den andra personen kommer \(10\,\mathrm{m}\) längre.', r'Bertil har gått \(10\,\mathrm{m}\) längre.')],
        '1.967': [('försvunnit i elevens förslag', 'försvunnit i Miras högerled')],
        '7.115': [('Vad har eleven lagt till', 'Vad har lärlingen lagt till')],
        '7.27': [(r'10⁻⁶ \(m\)', '10⁻⁶ m')],
        '1.117': [('Variabeln x uppfyller', r'Variabeln \(x\) uppfyller')],
        '2.138': [('Skriv x och y avrundade', r'Skriv \(x\) och \(y\) avrundade')],
        '2.548': [('det största x som', r'det största \(x\) som')],
        '6.52': [('Samla x på', r'Samla \(x\) på')],
        '6.126': [('Kostnad med x användningar', r'Kostnad med \(x\) användningar')],
        '1.1398': [('Termerna utan x måste', r'Termerna utan \(x\) måste')],
    },
    'mato1': {
        '3.617': [('Elevens term', 'Liams term'), ('i elevens förslag', 'i Liams förslag')],
        '2.785': [('Eleven söker när antalet celler är', 'Frågan gäller när antalet celler är'),
                  ('Eleven söker när antalet ökar', 'Frågan gäller när antalet ökar'),
                  (r'En annan elev löser \(0{,}8e^{0{,}4t}=20\). Vilken fråga om odlingen besvarar den eleven?',
                   r'Malte löser i stället \(0{,}8e^{0{,}4t}=20\). Vilken fråga om odlingen besvarar Malte?')],
        '2.1248': [('Eleven har rätt', 'Freja har rätt')],
        '2.1258': [('Eleven har rätt', 'Juni har rätt'), ('positiv före och efter ett. Funktionen fortsätter växa.', r'positiv på båda sidor om \(x=1\). Funktionen fortsätter växa.')],
        '1.183': [('Fyll i x och y för punkten med mindre x först', r'Fyll i \(x\) och \(y\) för punkten med mindre \(x\) först'), ('med större x.', r'med större \(x\).')],
        '3.38': [('(x hundra enheter)', r'(\(x\) hundra enheter)')],
        '3.131': [('Multiplicera in x<', r'Multiplicera in \(x\)<')],
        '2.824': [('Avrunda k till tre decimaler och x till', r'Avrunda \(k\) till tre decimaler och \(x\) till')],
        '4.920': [('Ange t i timmar', r'Ange \(t\) i timmar')],
    },
    'mato2': {
        '1.66': [('(x negativ', r'(\(x\) negativ'), ('(x positiv', r'(\(x\) positiv')],
        '1.559': [('(y positiv)', r'(\(y\) positiv)'), ('(y negativ)', r'(\(y\) negativ)')],
        '2.266': [('Ange x först och y sedan', r'Ange \(x\) först och \(y\) sedan')],
        '2.571': [('Ange först x och', r'Ange först \(x\) och')],
        '2.582': [('Ange först x och', r'Ange först \(x\) och')],
    },
    'matf1': {
        '3.54': [('Pröva elevens påstående', 'Pröva Hugos påstående')],
        '3.227': [('kräver x &gt; 0.', r'kräver \(x\gt0\).')],
    },
}
# Delar som inte är löptext: bilder, figurer, tabeller, kod, formler och taggar.
SKYDD = re.compile(r'(<img[^>]*>|<svg.*?</svg>|<(?:pre|code|table)\b.*?</(?:pre|code|table)>|\\\(.*?\\\)|\\\[.*?\\\]|<[^>]+>)', re.S)
AXEL = re.compile(r"(?<![\w\\).,'′-])([xyz])-(?=(?:axel|axl|koordinat|värde|led|enhet|riktning|komposant|riktad)| (?:och|eller) )")


def text(s):
    ut = SKYDD.split(s)
    return ''.join(x if i % 2 else AXEL.sub(r'\\(\1\\)-', x) for i, x in enumerate(ut))


def ga(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [ga(x, f) for x in o]
    return {k: (ga(v, f) if k in FALT else v) for k, v in o.items()} if isinstance(o, dict) else o


def nytt(q, par):
    def f(s):
        for a, b in par:
            s = s.replace(a, b)
        return text(s)
    ut = ga(q, f)
    # flervalskort har det rätta alternativets text också i rättSvar
    gamla = [a.get('txt') for a in q.get('alternativ') or [] if isinstance(a, dict)]
    if isinstance(q.get('rättSvar'), str) and q['rättSvar'] in gamla:
        ut['rättSvar'] = f(q['rättSvar'])
    return ut


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'mato1', 'mato2', 'matf1'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = nytt(k.kopia(uid), BYT[kurs].get(uid, []))
            if q != k.Q[uid]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
