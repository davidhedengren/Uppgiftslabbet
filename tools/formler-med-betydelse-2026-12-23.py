# -*- coding: utf-8 -*-
"""Omgång 107: en formel presenteras med det den beskriver, inte med "Formeln … är given".

Kör:  python -X utf8 tools/formler-med-betydelse-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def given(formel, ny):
    return [('Formeln \\(' + formel + '\\) är given.', ny)]


RAD = [('med v i radianer', 'med \\(v\\) i radianer')]
BYT = {
    'fy1': {'8.195': [('Arean ingår inte kvadratiskt i sambandet när arean redan är given.',
                       'Arean står i nämnaren i \\(R=\\rho\\frac{l}{A}\\). En större area ger därför en mindre resistans.')]},
    'fy2': {'5.369': [('Stjärnans tyngd balanseras av fusionen. Den drar inte ihop sig hela tiden.',
                       'Trycket från den heta gasen balanserar tyngdkraften inåt, så stjärnan drar inte ihop sig under huvudserien.')]},
    'ma1': {
        '2.149': [('Två säljare har olika löneavtal för en månad.', 'Två säljare arbetar extra en lördag. De har olika löneavtal.')],
        '1.1668': given('P=2l+2b', 'En rektangel med längden \\(l\\) och bredden \\(b\\) har omkretsen \\(P=2l+2b\\).'),
        '1.1669': given('A=\\frac{bh}{2}', 'En triangel med basen \\(b\\) och höjden \\(h\\) har arean \\(A=\\frac{bh}{2}\\).'),
        '1.1670': given('s=vt', 'En bil med farten \\(v\\) km/h kör sträckan \\(s=vt\\) km på \\(t\\) timmar.'),
        '1.1671': given('K=45+12n', 'En fotobok med \\(n\\) sidor kostar \\(K=45+12n\\) kr.'),
        '1.1672': given('F=1{,}8C+32', 'Temperaturen \\(C\\) grader Celsius är samma som \\(F=1{,}8C+32\\) grader Fahrenheit.'),
        '1.1673': given('y=3x-7', 'För talen \\(x\\) och \\(y\\) gäller att \\(y=3x-7\\).'),
        '1.1674': given('V=lbh', 'Ett rätblock med längden \\(l\\), bredden \\(b\\) och höjden \\(h\\) har volymen \\(V=lbh\\).'),
        '2.516': [('Funktionen \\(f(x)=x^2-4x\\) är given. Beräkna \\(f(5)\\).', 'Beräkna \\(f(5)\\) då \\(f(x)=x^2-4x\\).')],
        '2.517': [('Funktionen \\(f(x)=-2x^2+3\\) är given. Beräkna \\(f(-2)\\).', 'Beräkna \\(f(-2)\\) då \\(f(x)=-2x^2+3\\).')],
        '1.105': [('Du kan använda s = vt.', 'Du kan använda \\(s=vt\\).')],
        '1.194': [('Använd s = vt och', 'Använd \\(s=vt\\) och')],
        '1.208': [('där P mäts i watt', 'där \\(P\\) mäts i watt')],
        '1.442': [('Anta att A, \\(b\\)', 'Anta att \\(A\\), \\(b\\)')],
    },
    'matf1': {'2.443': [('Två lönemodeller ger årslöner som är aritmetiska talföljder.', 'Två avtal för ett extrajobb ger årslöner som är aritmetiska talföljder.'),
                        ('Modell A börjar', 'Avtal A börjar'), ('Modell B börjar', 'Avtal B börjar'), ('i båda modellerna', 'i båda avtalen')]},
    'mato1': {'2.24': [('Modell med t = timmar efter kl. 08.00', 'Modell med \\(t\\) timmar efter kl. 08.00')]},
    'mato2': {
        '1.637': [('Funktionen \\(y=2\\sin(x-45^\\circ)+1\\) är given. Bestäm funktionens största värde och det minsta \\(x\\ge0^\\circ\\) där värdet antas.',
                   'Bestäm det största värdet för \\(y=2\\sin(x-45^\\circ)+1\\) och det minsta \\(x\\ge0^\\circ\\) där värdet antas.')],
        **{u: RAD for u in ('1.454', '1.462', '1.465', '1.471', '1.596')},
    },
}
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'spelDelar', 'alternativ', 'kommentar')


def ga(o, par, sedda):
    if isinstance(o, str):
        for a, b in par:
            if a in o or b in o:
                sedda.add(a)
            o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [ga(x, par, sedda) for x in o]
    return {k: (ga(v, par, sedda) if k in FALT else v) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            sedda = set()
            q = ga(k.kopia(uid), par, sedda)
            assert len(sedda) == len(par), (kurs, uid)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
