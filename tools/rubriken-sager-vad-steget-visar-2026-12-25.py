# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 324: facitrubriker som säger vad steget visar.

"Tolka", "Tolka svaret", "Tolka och kontrollera" och "Motivera fullständigheten" sa bara att något skulle
göras. Rubriken namnger nu det som tolkningen ger. Fem Ma1-facit slutade dessutom med en checklista
("Kontrollera ditt resonemang …") som är borttagen. Raden "Kommunikation (1 A-poäng) …" står kvar: enligt
agent/PEDAGOGISKA_REGLER.md ska facit säga vad som krävs för K-poängen.

    python -X utf8 tools/rubriken-sager-vad-steget-visar-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from ersatt import ersatt  # noqa: E402

OKNING = 'Positiv derivata betyder ökning'
MINSKNING = 'Negativ derivata betyder minskning'
PROCENT = 'Från förändringsfaktor till procent'
RUBRIKER = {
    'fy1': {
        '2.79': ('Tolka medelvärdet', 'Jorden är tätare än sin berggrund'),
        '3.25': ('Bedöm påståendet', 'Inbromsning är också acceleration'),
        '5.6': ('Tolka minustecknet', 'Minustecknet visar riktningen'),
        '5.155': ('Tolka lösningarna', 'En lösning för läget före krocken och en för läget efter'),
        '8.633': ('Tolka resistansen', 'En hel säkring har nästan ingen resistans'),
        '8.861': ('Tolka mätningen', 'OL betyder avbrott'),
        '9.346': ('Tolka resultatet', 'Så låg aktivitet är i praktiken noll'),
        '9.914': ('Tolka svaret', 'Kvoten har ingen enhet'),
        '9.922': ('Tolka svaret', 'Jämför med en vardaglig tyngd'),
    },
    'fy2': {
        '1.23': ('Tolka tecknet', 'Minustecknet visar riktningen'),
        '6.355': ('Tolka svaret', 'Längdkontraktionen märks först vid mycket höga farter'),
    },
    'ma1': {
        '0.411': ('Förklara areafaktorn', 'Räkna rutorna i en kvadratmeter'),
        '0.864': ('Tolka svaret', 'Tecknet visar om resultatet är över eller under par'),
        '1.161': ('Kontrollera positivitet och fullständighet', 'Kontrollera sidorna och att inga fler finns'),
        '1.201': ('Avgränsa slutsatsen', r'Slutsatsen gäller bara uttryck av formen \(ax+b\)'),
        '2.271': ('Tolka i situationen', r'\(f(3)\) är vattenmängden efter 3 minuter'),
        '3.30': ('Tolka faktorn', PROCENT),
        '3.61': ('Tolka och kontrollera', r'Från decimaltalet \(r\) tillbaka till procent'),
        '3.63': ('Tolka faktorn', PROCENT),
        '3.152': ('Tolka och kontrollera', PROCENT),
        '3.160': ('Tolka och kontrollera', 'Lösningarna ger samma två ökningar'),
        '3.167': ('Tolka', 'Räkna i hela år'),
        '3.174': ('Tolka och kontrollera', PROCENT),
        '3.187': ('Tolka kvoten', 'Kvoten som ett förhållande'),
        '3.190': ('Bedöm påståendet', 'Procentsatserna kan inte adderas'),
        '3.218': ('Tolka förändringsfaktorn', PROCENT),
        '3.233': ('Tolka förändringsfaktorn', PROCENT),
        '3.478': ('Tolka faktorn', PROCENT),
        '3.479': ('Tolka faktorn', PROCENT),
        '3.650': ('Tolka den totala faktorn', 'Höjningen och sänkningen tar ut varandra'),
        '3.655': ('Tolka och kontrollera', PROCENT),
        '4.09': ('Tolka i figuren', 'Ett positivt tal behåller riktningen'),
        '4.26': ('Tolka svaret', 'Båda värdena fungerar'),
        '4.113': ('Tolka i figuren', 'Ett negativt tal vänder vektorn'),
        '4.130': ('Tolka i figuren', 'Skillnaden går mellan vektorernas spetsar'),
        '4.191': ('Tolka', 'Ett positivt tal behåller riktningen'),
        '4.226': ('Tolka kvoten', 'Cosinusvärdet som en andel av hypotenusan'),
        '4.446': ('Tolka kravet', 'Störst tillåten lutning ger kortast ramp'),
        '4.471': ('Tolka svaret', 'Komponenterna är förflyttningen längs axlarna'),
        '4.474': ('Tolka svaret', 'Komponenterna är förflyttningen längs axlarna'),
        '4.475': ('Tolka svaret', 'Lika stora komponenter med olika tecken'),
        '4.492': ('Tolka svaret', r'Jämför \(y\)-komponenterna'),
        '4.534': ('Tolka', 'Är svaret rimligt?'),
        '4.586': ('Tolka', 'Jordens radie spelar ingen roll'),
        '4.780': ('Tolka i figuren', 'Ett positivt tal behåller riktningen'),
        '5.568': ('Tolka', 'Lika många uppdelningar men olika sannolikhet'),
        '6.29': ('Förklara vilket behov som förändrades', 'Handel och vetenskap behövde gemensamma mått'),
    },
    'matf1': {
        '1.172': ('Tolka resultatet', 'Varje tal i unionen är nu räknat en gång'),
        '2.578': ('Tolka resultatet', 'En motsägelse visar att antagandet är falskt'),
        '2.608': ('Tolka resultatet', 'Den första termen är den första dagslönen'),
        '2.614': ('Tolka resultatet', 'Differensen är löneökningen per år'),
        '3.374': ('Tolka', 'Derivatan är förändringen per timme'),
        '4.466': ('Tolka modellvärdet', 'Ett antal fiskar är ett heltal'),
        '4.517': ('Tolka tiden', 'Avsvalningen går allt långsammare'),
        '4.635': ('Tolka rötterna', 'Realdelen \\(-1\\) dämpar och imaginärdelen 2 ger svängningar'),
        '4.646': ('Tolka', 'Vänsterledet blir 15 för alla \\(x\\)'),
        '4.659': ('Tolka', 'Tillväxten är noll vid bärförmågan'),
        '4.679': ('Tolka tecknet', MINSKNING),
    },
    'mato1': {
        '1.277': ('Tolka resultatet', 'Olika lutning på var sin sida om origo'),
        '1.1148': ('Tolka värdet', 'Höjden vid tiden noll är kasthöjden'),
        '1.1156': ('Tolka', 'Från modellens tal till exemplar och kronor'),
        '1.1215': ('Tolka tecknet', 'Minustecknet visar att linjen lutar nedåt'),
        '2.68': ('Tolka tecknet', OKNING),
        '2.72': ('Tolka tecknet', MINSKNING),
        '2.141': ('Tolka konstanten', 'En konstant flyttar grafen i höjdled'),
        '2.196': ('Tolka konstanten', r'Lutningen vid \(x=0\) är densamma för alla \(a\)'),
        '2.551': ('Tolka tecknet', 'Från kvot till minskning per dygn'),
        '2.1272': ('Tolka tecknet', 'Minustecknet betyder att det blir kallare'),
        '2.1276': ('Tolka derivatan', MINSKNING),
        '2.1300': ('Tolka', 'Derivatan är förändringen per minut'),
        '2.1306': ('Tolka', 'Derivatan är förändringen per timme'),
        '2.1322': ('Tolka tecknet', MINSKNING),
        '2.1681': (r'Tolka tecknet: \(\ln0{,}75\lt0\)', r'Derivatan är negativ: \(\ln0{,}75\lt0\)'),
        '3.203': (r"Tolka: \(h'(t)\) är hastigheten i m/s", r"\(h'(t)\) är hastigheten i m/s"),
        '3.557': (r"Tolka: \(V'(t)\) har enheten liter per minut", r"\(V'(t)\) har enheten liter per minut"),
        '3.559': (r"Tolka: \(f'(x)\) har enheten kronor per planta", r"\(f'(x)\) har enheten kronor per planta"),
        '3.1247': ('Tolka derivatan', 'Derivatan är förändringen per timme'),
        '3.1280': ('Tolka svaret', 'Derivatan är kostnaden per kilometer'),
        '3.1282': ('Tolka svaret', 'Sträckans derivata är farten'),
        '3.1284': ('Tolka tecknen', 'Tecknet visar om avståndet minskar eller ökar'),
        '3.1382': ('Tolka', 'Sträckans derivata är farten'),
        '3.1387': ('Tolka', 'Höjdens derivata är höjningen per minut'),
        '3.1412': ('Tolka', r'Andraderivatan byter tecken vid \(x=2\)'),
        '3.1415': ('Tolka', 'Andraderivatan visar hur lutningen ändras'),
        '3.1425': ('Tolka', 'Jämför med grafens form'),
        '3.1443': ('Tolka', 'Höjdens derivata är hastigheten uppåt'),
    },
    'mato2': {
        '2.79': ('Tolka tecknet', MINSKNING),
        '2.557': ('Tolka derivatans värde', OKNING),
        '2.671': ('Tolka', 'Nollstället följer med förskjutningen'),
        '2.672': ('Tolka', r'Jämför med \(y=\sin x\)'),
        '2.680': ('Tolka', 'Nollstället följer med förskjutningen'),
        '2.713': ('Tolka', r'\(f(0^\circ)\) är skärningen med \(y\)-axeln'),
        '2.743': ('Förklara felet', 'Vinkeln måste vara i radianer'),
        '2.785': ('Tolka', r'En extrempunkt kräver att \(f^{\prime}\) byter tecken'),
        '2.786': ('Tolka', 'Teckenbytena visar vilken sorts punkt det är'),
        '4.640': ('Granska graden', 'Resten har för hög grad'),
        '4.647': ('Granska rotregeln', 'Rotregeln gäller inte för negativa tal'),
        '4.707': ('Tolka', 'En sidlängd måste vara ett positivt reellt tal'),
    },
}
TEXTER = {
    'ma1': {
        '1.201': [(r'Två olika provvärden med exakt lika resultat räcker för uttryck av den givna formen \(ax+b\). '
                   r'För godtyckliga uttryck räcker de inte: exempelvis är \(x^2\) och \(x\) lika vid både 0 och 1 men olika vid 2.',
                   r'Andra uttryck kan vara lika för två värden utan att alltid vara lika. Till exempel är \(x^2\) och \(x\) lika för både 0 och 1 men olika för 2.')],
        '1.161': [('Alla dessa sidlängder är positiva för', 'Alla sidlängderna är positiva för')],
    },
}
RUB = '<p class="facit-rubrik">%s</p>'
CHECKLISTA = re.compile(r'\s*<p[^>]*>\s*(?:<strong>)?\s*Kontrollera ditt resonemang:(?:(?!</p>).)*</p>', re.S)
STEG = {
    '0.591': re.compile(r'<li[^>]*>\s*<p class="facit-rubrik">Kontrollera ditt resonemang</p>(?:(?!</li>).)*</li>\s*', re.S),
    '1.246': re.compile(r'<li[^>]*>\s*<p class="facit-rubrik">Motivera fullständigheten</p>(?:(?!</li>).)*</li>\s*', re.S),
}
BORT = {'0.558': [CHECKLISTA], '0.566': [CHECKLISTA], '0.588': [CHECKLISTA], '0.591': [STEG['0.591']],
        '0.592': [CHECKLISTA], '1.246': [STEG['1.246']]}

if __name__ == '__main__':
    for kurs, rubriker in RUBRIKER.items():
        k = Kortbyte(kurs)
        ids = list(rubriker) + [i for i in (BORT if kurs == 'ma1' else []) if i not in rubriker]
        for id_ in ids:
            q = k.kopia(id_)
            par = [(RUB % rubriker[id_][0], RUB % rubriker[id_][1])] if id_ in rubriker else []
            andrad = ersatt(q, par + TEXTER.get(kurs, {}).get(id_, [])) if par else False
            for m in (BORT.get(id_, []) if kurs == 'ma1' else []):
                ny = m.sub('', q['s'])
                andrad = andrad or ny != q['s']
                q['s'] = ny
            if andrad:
                k.byt(q)
        print(kurs, *k.spara('--skriv' in sys.argv), sep='\n')
