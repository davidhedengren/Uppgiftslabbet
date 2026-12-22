r"""Varierade frågor till Ma3c-kort om primitiva funktioner och tangenter (kvalitetslyftet fas 5, 2026-12-22).

Primitiva funktioner: nio kort frågade "F är en primitiv funktion till f och F(a)=b. Bestäm F(c)". Fyra av dem har nu ett
verkligt sammanhang och fyra utgår från grafen. Tangenter: 26 kort sa "tangentens ekvation till f(x)=…"; en tangent
har en ekvation och dras till en graf, så meningen är omskriven och varierad. Tal och svar är oförändrade.

  python -X utf8 tools/primitiva-tangenter-varianter-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

GRAF = {
    '3.861': (r"Grafen till en primitiv funktion \(F\) till \(f(x)=2x\) skär \(y\)-axeln där \(y=2\). Bestäm \(F(1)\).",
              r"Vilket villkor på \(F\) ger skärningen med \(y\)-axeln? Vad säger det om konstanten?"),
    '3.862': (r"Punkten \((0,-1)\) ligger på grafen till \(F\), som är en primitiv funktion till \(f(x)=9x^2\). Vilken \(y\)-koordinat har grafen där \(x=1\)?",
              r"Vilka funktioner har derivatan \(9x^2\)? Vad säger punkten \((0,-1)\) om konstanten?"),
    '3.1012': (r"Funktionen \(F\) är en primitiv funktion till \(f(x)=6x^2-2x\). Punkterna \((1,2)\) och \((2,a)\) ligger på grafen till \(F\). Bestäm \(a\).",
               r"Vilka funktioner har \(f\) som derivata? Vilken av punkterna kan du använda för att bestämma konstanten?"),
    '3.1010': (r"För funktionen \(F\) gäller att \(F'(x)=4x^3\) och \(F(1)=5\). Bestäm \(F(2)\).", None),
}

# (funktionens namn, derivatans namn, fråga, ledtråd, enhet, svar)
SAMMANHANG = {
    '3.1074': ('h', r"h'", r"En planta är 2 cm hög när den planteras om. Den växer så att \(h'(t)=2t\), där \(h(t)\) är höjden i centimeter efter \(t\) veckor. Hur hög är plantan efter 2 veckor?",
               r"Vilka funktioner har \(2t\) som derivata? Hur hög är plantan när \(t=0\)?", 'cm', '6 cm'),
    '3.945': ('V', r"V'", r"Du öppnar sakta kranen över en hink där det redan finns 2 liter vatten. Volymen \(V(t)\) liter ökar så att \(V'(t)=9t^2\), där \(t\) är tiden i minuter. Hur mycket vatten finns i hinken efter 1 minut?",
              r"Vilken funktion har derivatan \(9t^2\)? Hur mycket vatten finns när \(t=0\)?", 'liter', '5 liter'),
    '3.1013': ('G', r"G'", r"Ett klipp sprids snabbt. Antalet visningar är \(G(t)\) tusen efter \(t\) timmar, och \(G'(t)=4t^3\) när \(1\le t\le3\). Efter 1 timme har klippet 3 tusen visningar. Hur många tusen visningar har det efter 2 timmar?",
               r"Vilka funktioner har \(4t^3\) som derivata? Vilket villkor ger antalet efter 1 timme?", None, '18 tusen visningar'),
    '3.875': ('V', r"V'", r"En skolklass startar en kiosk. Vid starten har klassen ett underskott på 1 tusen kronor. Den totala vinsten \(V(t)\) tusen kronor ändras så att \(V'(t)=3t^2\), där \(t\) är tiden i månader. Hur stor är den totala vinsten efter 2 månader?",
              r"Skriv \(V(t)=t^3+C\). Vad är \(V(0)\) när klassen börjar med ett underskott?", 'tkr', '7 tusen kronor'),
}

# F ersätts med funktionen, X med punktens x-koordinat
TANGENT = {
    '2.55': r"Grafen till F har en tangent i punkten där X. Bestäm tangentens ekvation.",
    '2.59': r"Grafen till F skär \(y\)-axeln i punkten \(P\). Bestäm ekvationen för tangenten i \(P\).",
    '2.63': r"Figuren visar grafen till F. Bestäm ekvationen för tangenten i punkten \(P\), där X.",
    '2.64': r"Bestäm ekvationen för tangenten till grafen för F i punkten där X.",
    '2.67': r"En rät linje tangerar grafen till F i punkten där X. Bestäm linjens ekvation.",
    '2.71': r"Bestäm ekvationen för tangenten till grafen för F i punkten där X.",
    '2.75': r"Vilken ekvation har tangenten till grafen för F i den punkt där grafen skär \(y\)-axeln?",
    '2.79': r"För funktionen \(f\) gäller att F. Punkten \(P\) på grafen har \(x\)-koordinaten 1. Bestäm ekvationen för tangenten i \(P\).",
    '2.83': r"Figuren visar parabeln F. Bestäm ekvationen för den linje som tangerar parabeln i punkten där X.",
    '2.88': r"Vilken ekvation har tangenten till grafen för F i punkten där X?",
    '2.93': r"Linjen \(L\) tangerar grafen till F i punkten där X. Bestäm en ekvation för \(L\).",
    '2.98': r"För funktionen \(f\) gäller att F. Bestäm ekvationen för tangenten till grafen i punkten där X.",
    '2.103': r"Punkten \(P\) på grafen till F har \(x\)-koordinaten 2. Bestäm ekvationen för tangenten i \(P\).",
    '2.108': r"Grafen till F har en tangent i punkten där X. Vilken ekvation har tangenten?",
    '2.113': r"Bestäm ekvationen för tangenten till grafen för F i punkten där X.",
    '2.118': r"Bestäm ekvationen för den linje som tangerar grafen till F i punkten där X.",
    '2.123': r"För funktionen \(f\) gäller att F. En tangent dras till grafen i punkten där X. Bestäm tangentens ekvation.",
    '2.128': r"Figuren visar en del av grafen till F. Bestäm ekvationen för tangenten i punkten där X.",
    '2.426': r"En linje tangerar grafen till F i punkten där X. Vilken ekvation har linjen?",
    '2.148': r"Bestäm ekvationen för tangenten till grafen för F i punkten där X.",
    '2.215': r"Vilken ekvation har tangenten till grafen för F i punkten där X?",
    '3.871': r"Tangenten till grafen för F i punkten där X har ekvationen \(y=kx+m\). Bestäm \(k\) och \(m\).",
    '3.1089': r"I punkten där X har grafen till F tangenten \(y=kx+m\). Bestäm \(k\) och \(m\).",
    '3.1093': r"För funktionen \(f\) gäller att F. Tangenten i punkten där X kan skrivas \(y=kx+m\). Bestäm \(k\) och \(m\).",
    '2.1488': r"Bestäm ekvationen för tangenten till kurvan F i punkten där X.",
}


def byt_namn(s, f, ny, d):
    """F(x) och x i facits formler byts mot den nya funktionen av t."""
    def formel(m):
        x = m[0].replace('F(', ny + '(')
        return re.sub(r'(?<![a-zA-Z\\])x(?![a-zA-Z])', 't', x)
    return re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', formel, s, flags=re.S)


def grafen(k):
    """En tangent har en ekvation och dras till en graf eller en kurva, inte till f(x)=…"""
    for u in k.bank:
        q = k.kopia(u['id'])
        for d in [q] + [d for d in q.get('spelDelar') or [] if isinstance(d, dict)]:
            for falt in ('t', 'fraga', 'spelIntro'):
                if not isinstance(d.get(falt), str):
                    continue
                x = re.sub(r'(B|b)estäm tangentens ekvation till ', r'\1estäm ekvationen för tangenten till ', d[falt])
                x = re.sub(r'([Tt]angenten till)( |</p><p>)(\\[(\[]f\(x\)=)', r'\1 grafen för\2\3', x)
                x = re.sub(r'(ekvationen för tangenten till )(\\\(y=)', r'\1kurvan \2', x)
                if x != d[falt]:
                    x = re.sub(r'(?<=\)) vid (?=\\\(x=)', ' i punkten där ', x)
                    d[falt] = x
        if q != k.Q[u['id']] and u['id'] not in k.nya:
            k.byt(q)
        elif u['id'] in k.nya:
            k.byt(q)


def main():
    k = Kortbyte('mato1')
    for uid, (fraga, ledtrad) in GRAF.items():
        q = k.kopia(uid)
        q['t'] = f'<p>{fraga}</p>'
        if ledtrad:
            q['ledtrad'] = f'<p>{ledtrad}</p>'
        k.byt(q)
    for uid, (ny, d, fraga, ledtrad, enhet, svar) in SAMMANHANG.items():
        q = k.kopia(uid)
        if f'{d}(t)' not in q['t']:
            q['s'] = byt_namn(q['s'], None, ny, d)
            q['s'] = re.sub(r'(<strong>Svar:</strong>).*?</p>', lambda m: f'{m[1]} {svar}.</p>', q['s'])
        q['t'] = f'<p>{fraga}</p>'
        q['ledtrad'] = f'<p>{ledtrad}</p>'
        if enhet:
            q['svarEnhet'] = enhet
        k.byt(q)
    for uid, fraga in TANGENT.items():
        q = k.kopia(uid)
        forsta, rest = re.match(r'(<p>.*?</p>)(.*)', q['t'], re.S).groups()
        if 'ekvation till' in forsta or 'Bestäm tangenten till' in forsta:
            formler = re.findall(r'\\\(.*?\\\)', forsta)
            q['t'] = '<p>' + re.sub(r'\b[FX]\b', lambda m: formler['FX'.index(m[0])], fraga) + '</p>' + rest
        k.byt(q)
    grafen(k)
    k.spara('--skriv' in sys.argv)
    return k


if __name__ == '__main__':
    main()
    for kurs in ('mato2', 'matf1'):
        k = Kortbyte(kurs)
        grafen(k)
        k.spara('--skriv' in sys.argv)
