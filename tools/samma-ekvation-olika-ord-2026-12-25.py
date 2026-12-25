# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 334: fem grafkort i Ma1 frågar med andra ord än "Lös ekvationen … med hjälp av grafen".

Nio kort (2.05, 2.458–2.462, 2.471–2.473) hade samma två meningar. Fem av dem frågar nu "för vilket x …" eller låter någon
annan ha börjat. Figurer, tal och svar är oförändrade. Matf1 2.713 motiverar varför bara 18 passar, och Matf1 4.684 har fått
en rakare fråga.

    python -X utf8 tools/samma-ekvation-olika-ord-2026-12-25.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402


def gammal(tal):
    return rf'Figuren visar grafen till \(f\) och den streckade linjen \(y={tal}\). Lös ekvationen \(f(x)={tal}\) med hjälp av grafen.'


BYTEN = {
    'ma1': {
        '2.459': [(gammal('1'), r'Den streckade linjen \(y=1\) skär grafen till \(f\) i en punkt. Vilken lösning har ekvationen \(f(x)=1\)?')],
        '2.460': [(gammal('3'), r'Figuren visar grafen till \(f\) och linjen \(y=3\). För vilket \(x\) är \(f(x)=3\)?')],
        '2.462': [(gammal('-1'), r'Ali ska lösa ekvationen \(f(x)=-1\) och har ritat den streckade linjen \(y=-1\) i figuren. Vilken lösning ska Ali få?')],
        '2.472': [(gammal('3'), r'Figuren visar grafen till \(f\) och linjen \(y=3\). För vilka \(x\) är \(f(x)=3\)?')],
        '2.473': [(gammal('3'), r'Parabeln i figuren är grafen till \(f\). Den streckade linjen \(y=3\) skär den i två punkter. '
                                r'Vilka lösningar har ekvationen \(f(x)=3\)?')],
    },
    'matf1': {
        '2.713': [(r'Den närmaste multipeln av 9 är 18.', r'Siffran \(x\) är mellan 0 och 9, så summan är mellan 13 och 22. Där är 18 den enda multipeln av 9.')],
        '4.684': [('Vad ska det rätta värdet vara?', 'Vilket värde ger ett rätt räknat Eulersteg?')],
    },
}

if __name__ == '__main__':
    for kurs, kort in BYTEN.items():
        k = Kortbyte(kurs)
        for i, par in kort.items():
            q = k.kopia(i)
            r = ersatt(q, par)
            if r is True:
                k.byt(q)
            elif r:
                print(kurs, i, r)
        print(kurs, *k.spara('--skriv' in sys.argv))
