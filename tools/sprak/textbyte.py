"""Delsträngsbyten i hela uppgiftsobjekt (kvalitetslyftet fas 5, 2026-12-17).

    from textbyte import kor
    ERS = {'4.52': [('Om lådan väger 8,0 kg', 'Om lådan har massan 8,0 kg')]}
    kor('fy1', ERS, '--skriv' in sys.argv)

Varje byte görs i alla strängfält i objektet (t, s, spelIntro, spelDelar …) utom id. Ett byte som inte träffar
godtas bara om den nya texten redan finns (omkörning). Filen skrivs med kortbyte, som behåller radslut och
listor som stod på en rad.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kortbyte import Kortbyte


def ers_overallt(v, a, c, traff):
    if isinstance(v, str):
        if a in v:
            traff[0] += v.count(a)
            return v.replace(a, c)
        return v
    if isinstance(v, list):
        return [ers_overallt(x, a, c, traff) for x in v]
    if isinstance(v, dict):
        return {k: (x if k == 'id' else ers_overallt(x, a, c, traff)) for k, x in v.items()}
    return v


def innehaller(v, c):
    if isinstance(v, str):
        return c in v
    if isinstance(v, list):
        return any(innehaller(x, c) for x in v)
    if isinstance(v, dict):
        return any(innehaller(x, c) for x in v.values())
    return False


def byt_i(k, uid, par):
    q = k.kopia(uid)
    for a, c in par:
        if a == c:
            continue
        tr = [0]
        q = ers_overallt(q, a, c, tr)
        if not tr[0]:
            assert innehaller(q, c), (uid, a[:60])
    k.byt(q)
    return q


def kor(kod, ERS, skriv, k=None):
    k = k or Kortbyte(kod)
    for uid, par in ERS.items():
        byt_i(k, uid, par)
    return k.spara(skriv)
