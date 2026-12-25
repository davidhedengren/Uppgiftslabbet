# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 336: fem Fy1-kort som bara skilde sig i talen från två andra har fått egna föremål.

5.325 och 5.331 (motorns verkningsgrad), 9.133 och 9.421 (gammal träbit), 7.169 (aluminiumbit i vatten). Alla tal och svar
är oförändrade. 7.169 hade redan typen "aluminiumkastrullens starttemperatur".

    python -X utf8 tools/egna-foremal-i-fysiken-2026-12-25.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TEXT = {
    '5.325': '<p>En borrmaskin tar emot effekten 800 W och har verkningsgraden 0,75. Hur stor är den nyttiga effekten?</p>',
    '5.331': '<p>Motorn i en liten varuhiss tar emot den elektriska effekten 2,0 kW. Verkningsgraden är 60 %. Hur stor är den nyttiga effekten?</p>',
    '7.169': '<p>En het kastrull av aluminium har massan 0,750 kg. Den sänks ned i 10,0 kg vatten vid 20,0 °C. Sluttemperaturen blir 24,0 °C.</p>'
             '<p>Vilken temperatur hade kastrullen från början? Bortse från eventuella värmeförluster till omgivningen.</p>',
    '9.133': '<p>En paddel av trä hittas i en mosse. Den har 40 % av kol-14-aktiviteten per gram kol i levande trä. Halveringstiden är 5 730 år. Hur gammal är paddeln?</p>',
    '9.421': '<p>Ett ben från en mammut har 4,5 % av kol-14-halten i ett levande djur. Halveringstiden är 5 730 år. Hur gammalt är benet?</p>',
}

if __name__ == '__main__':
    k = Kortbyte('fy1')
    for i, t in TEXT.items():
        q = k.kopia(i)
        if q['t'] != t:
            q['t'] = t
            k.byt(q)
    print('fy1', *k.spara('--skriv' in sys.argv))
