# -*- coding: utf-8 -*-
"""Omgång 106: en modell i en fråga säger vad variabeln räknas i och vilken enhet värdet har.

Facit svarade "efter 2 h", "13 °C" eller "17 000 kr" fast frågan bara gav formeln.

Kör:  python -X utf8 tools/modellens-enheter-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

VINKEL = [('inkeln v ', 'inkeln \\(v\\) '), ('inkeln v.', 'inkeln \\(v\\).'), ('inkeln v?', 'inkeln \\(v\\)?'), ('inkeln v<', 'inkeln \\(v\\)<')]
VAXTHUS = ('<p>Under ett dygn modelleras temperaturen i ett växthus av</p>',
           '<p>Temperaturen i ett växthus är \\(T(t)\\) °C, \\(t\\) timmar efter midnatt. Under ett dygn gäller modellen</p>')

# kurs -> id -> (textbyten, nya fält)
BYT = {
    'fy1': {'4.251': ([('\\approx4195\\ \\mathrm{kg}\\approx4{,}19', '\\approx4\\,194{,}8\\ \\mathrm{kg}\\approx4{,}19')], {})},
    'ma1': {
        '4.174': (VINKEL, {}),
        '7.64': ([('bildar vinkeln θ med', 'bildar vinkeln \\(\\theta\\) med')], {}),
        '6.51': ([('Temperaturen mäts två gånger per dag.', 'Temperaturen mäts i °C två gånger per dag.')], {}),
        '2.36': ([('\\(P(t)=480\\cdot1{,}06^t\\).', '\\(P(t)=480\\cdot1{,}06^t\\), där \\(t\\) är tiden i år.')], {}),
        '2.522': ([('\\(P(t)=3\\,500\\cdot1{,}02^t\\).', '\\(P(t)=3\\,500\\cdot1{,}02^t\\), där \\(t\\) är tiden i år.')], {}),
        '2.524': ([('\\(V(t)=180\\,000\\cdot0{,}8^t\\) kr.', '\\(V(t)=180\\,000\\cdot0{,}8^t\\) kr, där \\(t\\) är tiden i år.')], {}),
        '6.55': ([('\\(V(t)=320\\,000\\cdot0{,}80^t\\).', '\\(V(t)=320\\,000\\cdot0{,}80^t\\) kr, där \\(t\\) är tiden i år.')],
                 {'svarEnhet': ['kr', 'kr', None]}),
        '3.662': ([('Tabellen är en del av en amorteringsplan.', 'Tabellen är en del av en amorteringsplan med belopp i kronor.')], {}),
        '6.58': ([('\\(P(t)=100\\,000\\cdot1{,}035^t\\).', '\\(P(t)=100\\,000\\cdot1{,}035^t\\), där \\(t\\) är tiden i år.')], {}),
        '6.60': ([('\\(E(t)=100\\cdot1{,}095^t\\).', '\\(E(t)=100\\cdot1{,}095^t\\),</p><p>där \\(t\\) är antalet veckor efter den första mätningen.')], {}),
        '6.84': ([('\\(E(t)=200\\cdot1{,}08^t\\).', '\\(E(t)=200\\cdot1{,}08^t\\), där \\(t\\) är dagens nummer i tabellen.')], {}),
        '2.111': ([('Två mobilabonnemang har kostnaderna</p>', 'Två mobilabonnemang kostar \\(A\\) kr och \\(B\\) kr per månad:</p>')], {}),
    },
    'mato1': {
        '2.29': ([('<p>En bils position längs en rak väg beskrivs av</p>', '<p>En bil kör längs en rak väg. Efter \\(t\\) sekunder är dess position \\(s(t)\\) meter, där</p>'),
                  ('</strong> \\(t=1\\) och \\(t=3\\)</p>', '</strong> Efter 1 s och efter 3 s.</p>')], {}),
        '3.439': ([('<p>Antalet djur i ett reservat modelleras under 12 år av</p>', '<p>Antalet djur i ett reservat efter \\(t\\) år modelleras av</p>')], {}),
        '3.521': ([('Ett företag modellerar kostnaden per producerad enhet med ', 'När ett företag tillverkar \\(x\\) enheter är kostnaden per enhet '),
                   ('+18x+1000\\) för \\(20', '+18x+1000\\) kr, för \\(20')], {}),
        '3.527': ([('En fabrik modellerar dagsvinsten med ', 'När en fabrik tillverkar \\(x\\) enheter på en dag är dagsvinsten '),
                   ('+120x-8000\\) för \\(0', '+120x-8000\\) kr, för \\(0')], {}),
        '3.542': ([('Figuren visar vattenflödet till en tank.', 'Figuren visar vattenflödet till en tank, i liter per minut.')], {}),
        '3.545': ([('Figuren visar inflödet av färg till en behållare.', 'Figuren visar inflödet av färg till en behållare, i liter per minut.')], {}),
        '4.222': ([('Ett företag tillverkar två produkter. Vinsten är \\(V=40x+30y\\).',
                    'Ett företag tillverkar \\(x\\) enheter av en produkt och \\(y\\) enheter av en annan. Vinsten är \\(V=40x+30y\\) kr.')], {}),
        '4.258': ([('Ett snickeri tillverkar bord \\(x\\) och hyllor \\(y\\).', 'Ett snickeri tillverkar \\(x\\) bord och \\(y\\) hyllor.'),
                   ('Vinsten är \\(V=700x+500y\\).', 'Vinsten är \\(V=700x+500y\\) kr.')], {}),
        '4.260': ([('Bestäm den minsta kostnaden \\(K=28x+24y\\) när', 'Kostnaden är \\(K=28x+24y\\) kr. Bestäm den minsta kostnaden när'),
                   ('</strong> 204</p>', '</strong> 204 kr</p>')], {'svarEnhet': 'kr'}),
        '4.39': ([('En linjär modell för antal bussar \\(x\\) och minibussar \\(y\\) ger den matematiska lösningen \\((x,y)=(3{,}6;\\ 7{,}2)\\).',
                   'I en linjär modell är \\(x\\) antalet bussar och \\(y\\) antalet minibussar. Den bästa lösningen enligt modellen är \\((x,y)=(3{,}6;\\ 7{,}2)\\).'),
                  ('Förklara varför detta inte kan användas direkt som praktiskt svar och beskriv hur man kan gå vidare.',
                   'Förklara varför lösningen inte går att använda direkt och beskriv hur man kan gå vidare.')], {}),
        '4.166': ([('säljer smörgåsar \\(x\\) och sallader \\(y\\).', 'säljer \\(x\\) smörgåsar och \\(y\\) sallader.')], {}),
        '4.220': ([('bakar bullar \\(x\\) och kakor \\(y\\).', 'bakar \\(x\\) bullar och \\(y\\) kakor.')], {}),
        '4.253': ([('Ett skolkök gör två rätter, \\(x\\) och \\(y\\).', 'En cateringfirma lagar \\(x\\) kg av en rätt och \\(y\\) kg av en annan.'),
                   ('Vinsten är \\(V=25x+30y\\).', 'Vinsten är \\(V=25x+30y\\) kr.'),
                   ('Den största vinsten är \\(V=1044\\), när \\(x=21{,}6\\) och \\(y=16{,}8\\).', 'Den största vinsten är 1044 kr, när \\(x=21{,}6\\) och \\(y=16{,}8\\).')], {}),
        '4.254': ([('Ett företag tillverkar två modeller, \\(x\\) och \\(y\\).', 'Ett företag tillverkar \\(x\\) bordslampor och \\(y\\) golvlampor.'),
                   ('Vinsten är \\(V=70x+55y\\). Lös problemet grafiskt.', 'Vinsten är \\(V=70x+55y\\) kr. Bestäm den största möjliga vinsten grafiskt.'),
                   ('Den största vinsten är \\(V=2350\\), när \\(x=10\\) och \\(y=30\\).', 'Den största vinsten är 2350 kr, när företaget tillverkar 10 bordslampor och 30 golvlampor.')], {}),
        '4.255': ([('En odlare planterar två grödor, \\(x\\) och \\(y\\).', 'En odlare har morötter på \\(x\\) ar och lök på \\(y\\) ar, där 1 ar är 100 m².'),
                   ('Intäkten är \\(I=400x+500y\\). Bestäm maximum.', 'Intäkten är \\(I=400x+500y\\) kr. Bestäm den största möjliga intäkten.'),
                   ('</strong> 16 200</p>', '</strong> 16 200 kr</p>')], {'svarEnhet': 'kr'}),
        '4.259': ([('En fabrik producerar två varor.', 'En fabrik tillverkar \\(x\\) ton av en vara och \\(y\\) ton av en annan varje vecka.'),
                   ('Resursutnyttjandet ska maximeras enligt \\(Z=5x+4y\\). Bestäm maximal nivå.', 'Vinsten är \\(Z=5x+4y\\) tusen kronor per vecka. Bestäm den största möjliga vinsten.'),
                   ('>\\(Z\\) i hörnen<', '>Vinsten \\(Z\\) i hörnen<'),
                   ('</strong> 111</p>', '</strong> 111 tusen kronor per vecka</p>')], {'svarEnhet': 'tkr'}),
        '4.266': ([('säljer smörgåsar \\(x\\) och sallader \\(y\\).', 'säljer \\(x\\) smörgåsar och \\(y\\) sallader.')], {}),
        '4.267': ([('tillverkar bord \\(x\\) och stolar \\(y\\).', 'tillverkar \\(x\\) bord och \\(y\\) stolar.')], {'svarEnhet': [None, None, 'kr']}),
        '4.268': ([('En odling använder två grödor \\(x\\) och \\(y\\). Intäkten är \\(8x+6y\\).',
                    'I ett växthus odlas tomater på \\(x\\) ar och gurkor på \\(y\\) ar, där 1 ar är 100 m². Intäkten är \\(8x+6y\\) tusen kronor.'),
                   ('Bestäm största intäkten.', 'Bestäm den största möjliga intäkten.'),
                   ('</strong> 108</p>', '</strong> 108 tusen kronor</p>')], {'svarEnhet': 'tkr'}),
        '4.269': ([('Ett företag kan producera produkter A och B. Bidraget är \\(70x+50y\\).',
                    'Ett företag tillverkar \\(x\\) enheter av produkt A och \\(y\\) enheter av produkt B. Vinsten är \\(70x+50y\\) kr.'),
                   ('Bestäm största bidraget.', 'Bestäm den största möjliga vinsten.'), ('Bidraget i hörnen', 'Vinsten i hörnen'),
                   ('</strong> 1800</p>', '</strong> 1800 kr</p>')], {'svarEnhet': 'kr'}),
        '4.307': ([('Kostnaden är \\(K=3x+4y\\).', 'Kostnaden är \\(K=3x+4y\\) kr.'), ('</strong> 18</p>', '</strong> 18 kr</p>')], {'svarEnhet': 'kr'}),
        **{u: (VINKEL, {}) for u in ('4.289', '4.312', '4.523', '4.590', '4.699', '4.955')},
    },
    'mato2': {
        '1.310': ([VAXTHUS], {}),
        '1.328': ([('Höjden modelleras av</p>', 'Efter \\(t\\) sekunder är höjden \\(h(t)\\) meter, där</p>'),
                   ('\\right)\\]</p><p>meter.</p>', '\\right).\\]</p>')], {}),
        '1.340': ([('<p>Våghöjden vid en boj beskrivs under 9 sekunder av modellen</p>', '<p>Våghöjden vid en boj är \\(H(t)\\) meter efter \\(t\\) sekunder. Under 9 sekunder gäller modellen</p>'),
                   ('Den största våghöjden är cirka 2,645, vid \\(t\\approx1{,}616\\) s.', 'Den största våghöjden är cirka 2,645 m, efter cirka 1,616 s.')],
                  {'svarEnhet': ['m', 's']}),
        '1.693': (VINKEL, {}),
        '1.698': (VINKEL, {}),
        '2.79': ([('\\(T(t)=18+6\\sin(0{,}4t)\\), där', '\\(T(t)=18+6\\sin(0{,}4t)\\) °C, där')], {}),
        '2.97': ([('<p>Mängden av ett ämne i blodet modelleras under några timmar av</p>', '<p>En patient tar en tablett. Efter \\(t\\) timmar finns \\(M(t)\\) mg av läkemedlet i blodet, där</p>'),
                  ('Den är då \\(\\frac{160}{e}\\approx58{,}9\\).', 'Den är då \\(\\frac{160}{e}\\approx58{,}9\\) mg.')], {}),
        '3.135': ([('<p>Temperaturen under 12 timmar modelleras av</p>', '<p>Under 12 timmar är temperaturen \\(T(t)\\) °C efter \\(t\\) timmar, där</p>')], {}),
        '4.631': ([(') kW under en sex timmar lång körning.', ') kW under en sex timmar lång körning, där \\(t\\) är tiden i timmar.')], {}),
    },
    'matf1': {
        '4.166': ([('\\[T(t)=20+50e^{-kt}.\\]</p>', '\\[T(t)=20+50e^{-kt},\\]</p><p>där \\(t\\) är tiden i minuter.</p>')], {}),
        '4.502': ([('\\(T\'=-0{,}08(T-18)\\).', '\\(T\'=-0{,}08(T-18)\\), där \\(T\\) är temperaturen i °C.')], {}),
        '4.504': ([('Kaffe följer modellen \\(T=20+70e^{-0{,}05t}\\).', 'Temperaturen hos en kopp kaffe är \\(T=20+70e^{-0{,}05t}\\) °C efter \\(t\\) minuter.')], {}),
    },
}
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'spelDelar')


def ga(o, par, sedda):
    if isinstance(o, str):
        for a, b in par:
            if b in o:
                sedda.add(a)
            elif a in o:
                sedda.add(a)
                o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [ga(x, par, sedda) for x in o]
    return {k: (ga(v, par, sedda) if k in FALT else v) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, (par, falt) in kort.items():
            sedda = set()
            q = ga(k.kopia(uid), par, sedda)
            if par is not VINKEL:
                assert len(sedda) == len(par), (kurs, uid, [a for a, _ in par if a not in sedda])
            q.update(falt)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
