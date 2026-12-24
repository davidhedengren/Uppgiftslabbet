# -*- coding: utf-8 -*-
r"""Omgång 201: "en vikt" och "en låda" blir föremål som eleven kan se framför sig

28 av 84 svängningskort i Fy2 började med "En vikt" och 31 av 129 friktionskort i Fy1 med "En låda". Tjugoett av dem får ett
bestämt föremål med rimlig massa. Kort där figuren visar en låda är kvar. Tal och svar är oförändrade.

Kör:  python -X utf8 tools/fler-foremal-2-2026-12-24.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

# id: (obestämd form, bestämd form)
BYT = {
    'fy2': ('vikt', 'vikten', {
        '2.24': ('ficklampa', 'ficklampan'), '2.304': ('melon', 'melonen'), '2.305': ('väska', 'väskan'),
        '2.306': ('fågelmatare', 'fågelmataren'), '2.307': ('leksaksapa', 'leksaksapan'), '2.313': ('apelsin', 'apelsinen'),
        '2.314': ('ryggsäck', 'ryggsäcken'), '2.317': ('docka', 'dockan'), '2.466': ('vattenflaska', 'vattenflaskan'),
        '2.471': ('hink', 'hinken'), '2.508': ('lampa', 'lampan'), '2.509': ('mobil', 'mobilen'),
        '2.511': ('leksaksfågel', 'leksaksfågeln'), '2.521': ('mugg', 'muggen')}),
    'fy1': ('låda', 'lådan', {
        '4.28': ('tvättkorg', 'tvättkorgen'), '4.30': ('resväska', 'resväskan'), '4.119': ('koffert', 'kofferten'),
        '4.519': ('maskin', 'maskinen'), '4.541': ('soffa', 'soffan'), '4.551': ('frys', 'frysen'), '4.552': ('byrå', 'byrån')}),
}
FALT = {'t', 's', 'ledtrad', 'spelIntro', 'fraga', 'txt', 'kommentar', 'miss', 'sist'}


def byt_ord(text, gammal, ny):
    r"""Byter orden men låter det allmänna uttrycket "en vikt i en fjäder" i en ledtråd stå kvar."""
    def ers(m):
        ord_ = m.group(1)
        bas = ny[1] if ord_.lower() == gammal[1] else ny[0]
        return (bas[0].upper() + bas[1:] if ord_[0].isupper() else bas) + (m.group(2) or '')
    return re.sub(rf'(?<!för en )\b({gammal[1]}|{gammal[0]})(s)?\b', ers, text, flags=re.I)


def rek(o, gammal, ny):
    andrad = False
    for k, v in (o.items() if isinstance(o, dict) else enumerate(o)):
        if isinstance(v, (dict, list)):
            andrad |= rek(v, gammal, ny)
        elif isinstance(v, str) and k in FALT:
            n = byt_ord(v, gammal, ny)
            if n != v:
                o[k] = n
                andrad = True
    return andrad


if __name__ == '__main__':
    for kurs, (ob, be, kort) in BYT.items():
        k = Kortbyte(kurs)
        for uid, ny in kort.items():
            q = k.kopia(uid)
            andrad = rek(q, (ob, be), ny)
            if uid == '4.541':      # soffan skjuts, så kraften är ingen dragkraft
                andrad |= ersatt(q, [('Sedan upphör dragkraften', 'Sedan upphör kraften')])
            if andrad:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
