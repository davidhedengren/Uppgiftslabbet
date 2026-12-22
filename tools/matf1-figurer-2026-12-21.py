r"""Matf1: figurer till facit och ändrade uppgiftstexter (kvalitetslyftet fas 5, 2026-12-22).

FACIT: figurer som bara visas i lösningen. De hämtas av tools/matf1-rubriker-2026-12-21.py med raden [G <id>].
NYA:   figurer som byts ut i uppgiftstexten.
TEXT:  byten i uppgiftstexten. De görs även i delkortens kopior av texten.

  python -X utf8 tools/matf1-figurer-2026-12-21.py [--skriv]     (körs före rubrikskriptet)
"""
import importlib.util
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma4figurer', os.path.join(HÄR, 'ma4-figurer-2026-12-21.py'))
ma4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma4)
ma3 = ma4.ma3

FACIT = {
}
NYA = {
}
TEXT = {
    # Inledning till talföljder: samma räkning på flera kort
    '2.421': [(r'\sum_{k=1}^{9}k^2', r'\sum_{k=4}^{9}k^2')],
    '2.430': [(r'\sum_{k=1}^{10}(2+3(k-1))', r'\sum_{k=1}^{6}3\cdot2^{k-1}')],
    '2.438': [('Vilket tal står på plats 17?', 'På vilken plats står talet 54?')],
    '2.699': [(' Avrunda till fyra decimaler.', ''), (' Avrunda till två värdesiffror.', '')],
    # Talföljder: samma talföljd på två kort
    '2.181': [('a_1=7', 'a_1=50'), ('d=4', 'd=-4')],
    '2.183': [('a_1=3', 'a_1=2'), ('kvoten \\(q=2\\)', 'kvoten \\(k=5\\)'), ('a_8', 'a_6')],
    '2.185': [('160,80,40,20', '162,54,18,6')],
    '2.03': [('<p>Svara med numren i stigande ordning, separerade med kommatecken.</p>', '')],
    # Fyra kort handlade om läktare, och två av dem hade samma tal
    '2.186': [('En läktare har 25 rader. Första raden har 18 platser och varje ny rad har 2 platser fler än föregående rad.',
               'Nora sparar 18 kr den första dagen. Varje ny dag sparar hon 2 kr mer än dagen före.'),
              ('Hur många sittplatser finns totalt?', 'Hur mycket har hon sparat totalt efter 25 dagar?')],
    '2.441': [('En läktare har 14 rader. Första raden har 12 platser och varje följande rad har 4 fler platser än föregående.',
               'Emil simtränar. Det första passet simmar han 12 längder, och varje nytt pass simmar han 4 längder mer än passet före.'),
              ('Hur många platser finns totalt?', 'Hur många längder simmar han totalt under 14 pass?')],
    '2.442': [('En storhet är 1500 första året och ökar med 7 % per år.', 'År 1 finns det 1 500 elbilar i en kommun. Antalet ökar med 7 % per år.'),
              ('Bestäm värdet år 11 enligt den geometriska modellen.', 'Hur många elbilar finns det år 11?')],
    # En månadslön ökade med 5 % varje månad, från 22 000 kr till 90 555 kr
    '2.617': [('Frans arbetade 30 månader på ett företag. Första månadslönen var 22 000 kr, och varje följande månad ökade lönen med 5,0 %.',
               'Frans öppnar en webbutik. Den första månaden säljer han för 22 000 kr. Därefter ökar försäljningen med 5,0 % varje månad.'),
              ('Hur stor var månadslönen den sista månaden?', 'Hur mycket säljer han för den trettionde månaden?'),
              ('Hur mycket tjänade Frans sammanlagt under de 30 månaderna?', 'Hur mycket säljer han för totalt under de 30 första månaderna?')],
    '2.640': [('Hur mycket vatten finns kvar efter den \\(n\\):te påfyllningen? Svara med ett uttryck i \\(n\\).',
               'Skriv ett uttryck för hur mycket vatten som finns kvar efter den \\(n\\):te påfyllningen.')],
}


def main():
    k = ma3.Strangbyte('matf1')
    for uid, svg in NYA.items():
        q = k.kopia(uid)
        q['t'], n = re.subn(r'<svg.*?</svg>', lambda _: svg, q['t'], count=1, flags=re.S)
        assert n == 1, uid
        k.byt(q)
    for uid, byten in TEXT.items():
        q = k.kopia(uid)
        for a, b in byten:
            assert a in q['t'] or b in q['t'], (uid, a)
            assert not (b and a in b), (uid, a)
            q['t'] = q['t'].replace(a, b)
            for d in q.get('spelDelar') or []:
                for f in ('t', 'fraga'):
                    if d.get(f):
                        d[f] = d[f].replace(a, b)
            if q.get('spelIntro'):
                q['spelIntro'] = q['spelIntro'].replace(a, b)
        k.byt(q)
    # Delkorten och deras inledning ska ha samma figur som uppgiften
    svg = re.compile(r'<svg.*?</svg>', re.S)
    for uid in NYA:
        q = k.kopia(uid)
        ny = svg.findall(q['t'])[0]
        for d in [q] + (q.get('spelDelar') or []):
            for f in ('t', 'spelIntro'):
                if d.get(f):
                    d[f] = svg.sub(lambda _: ny, d[f], count=1)
        k.byt(q)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
