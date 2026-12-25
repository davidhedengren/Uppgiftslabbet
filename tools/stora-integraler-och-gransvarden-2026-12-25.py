r"""Kvalitetslyftet omgång 284: integraler, summor och gränsvärden i löpande text skrivs i full storlek.

I ungefär hälften av fallen stod x → a som ett litet index efter lim och integraltecknet var lika lågt som texten. Nu
börjar formeln med \displaystyle, om den inte redan gör det eller använder \lim\limits. Binomialkoefficienter skrivs
med \dbinom.

    python -X utf8 tools/stora-integraler-och-gransvarden-2026-12-25.py [--skriv]
"""
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('textbrak', os.path.join(HAR, 'stora-brak-i-text-2026-12-25.py'))
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)
OPERATOR = re.compile(r'\\(?:i?i?int|sum|prod|lim)(?![a-zA-Z])')


def stor(f):
    """f är en formel i löpande text."""
    grund, i, tok = [], 0, T._mod.TOKEN.findall(f)
    while i < len(tok):  # hoppa över exponenter och index
        if tok[i] in '^_':
            i = T._mod.argument(tok, i + 1)
            continue
        grund.append(i)
        i += 1
    for j in grund:
        if tok[j] == r'\binom':
            tok[j] = r'\dbinom'
    f = ''.join(tok)
    bas = ' '.join(tok[j] for j in grund)
    if r'\displaystyle' in f:
        # tecknet före \displaystyle blir litet; flytta kommandot först
        fore, efter = f.split(r'\displaystyle', 1)
        if fore.strip() and OPERATOR.search(fore) and '{' not in fore:
            return r'\displaystyle ' + fore + efter.lstrip()
        return f
    if re.search(OPERATOR.pattern + r'(?!\s*\\limits)', bas):
        return r'\displaystyle ' + f
    return f


def text(v):
    if not re.search(r'\\(?:i?i?int|sum|prod|lim|binom)(?![a-zA-Z])', v):
        return v
    return T.FORMEL.sub(lambda m: m[0] if m[1] is None else r'\(' + stor(m[1]) + r'\)', v)


T.text = text

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = T.Kortbyte(kurs)
        for id_, kort in k.Q.items():
            if kort.get('historisk'):
                continue
            q = T.kortet(k.kopia(id_))
            if q != kort:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
